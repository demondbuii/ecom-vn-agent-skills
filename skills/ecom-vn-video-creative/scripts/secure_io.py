"""Security boundaries for the optional video renderer. Standard library only."""
import contextlib
import http.client
import io
import ipaddress
import ntpath
import os
from pathlib import Path
import re
import socket
import ssl
import urllib.error
import urllib.parse

AUTH_SPECS = {"mock":{},"ark":{"type":"bearer","env":"ARK_API_KEY"},"dashscope":{"type":"bearer","env":"DASHSCOPE_API_KEY"},"kling":{"type":"jwt","env_ak":"KLING_ACCESS_KEY","env_sk":"KLING_SECRET_KEY","ttl":1800},"kling-i2v":{"type":"jwt","env_ak":"KLING_ACCESS_KEY","env_sk":"KLING_SECRET_KEY","ttl":1800},"minimax":{"type":"bearer","env":"MINIMAX_API_KEY"},"gemini":{"type":"header","env":"GEMINI_API_KEY","header":"x-goog-api-key"},"openai":{"type":"bearer","env":"OPENAI_API_KEY"},"runway":{"type":"bearer","env":"RUNWAY_API_KEY"},"luma":{"type":"bearer","env":"LUMA_API_KEY"},"replicate":{"type":"bearer","env":"REPLICATE_API_TOKEN"},"fal":{"type":"header","env":"FAL_KEY","header":"Authorization","prefix":"Key "}}

MAX_JSON_BYTES = 8 * 1024 * 1024
MAX_VIDEO_BYTES = 1024 * 1024 * 1024
API_HOSTS = {
    "ark": {"ark.cn-beijing.volces.com"},
    "dashscope": {"dashscope.aliyuncs.com"},
    "kling": {"api.klingai.com"},
    "kling-i2v": {"api.klingai.com"},
    "minimax": {"api.minimaxi.com"},
    "gemini": {"generativelanguage.googleapis.com"},
    "openai": {"api.openai.com"},
    "runway": {"api.dev.runwayml.com"},
    "luma": {"api.lumalabs.ai"},
    "replicate": {"api.replicate.com"},
    "fal": {"queue.fal.run"},
    "mock": set(),
}


class SecurityError(ValueError):
    pass


def https_target(url):
    """Parse without connecting. Never accept credentials, fragments or non-HTTPS."""
    if not isinstance(url, str) or any(ord(c) <= 32 for c in url) or "\\" in url:
        raise SecurityError("Invalid HTTPS URL")
    try:
        parts = urllib.parse.urlsplit(url)
        port = parts.port
    except ValueError as exc:
        raise SecurityError("Invalid URL/port") from exc
    if (parts.scheme != "https" or not parts.hostname or parts.username is not None
            or parts.password is not None or parts.fragment or port not in (None, 443)):
        raise SecurityError("Only HTTPS port 443 without URL credentials is permitted")
    host = parts.hostname.lower()
    # Explicitly reject literals and local/reserved names before any DNS lookup.
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        if "." not in host or host.endswith((".localhost", ".local", ".internal")):
            raise SecurityError("Local host is not permitted")
    else:
        if not address.is_global:
            raise SecurityError("Non-public IP address is not permitted")
    target = urllib.parse.urlunsplit(("", "", parts.path or "/", parts.query, ""))
    return host, target


class NetworkPolicy:
    def __init__(self):
        self.hosts = set()

    def configure(self, provider_id, provider):
        if provider_id not in API_HOSTS:
            raise SecurityError("Unknown provider: review API_HOSTS in code before enabling")
        expected = API_HOSTS[provider_id]
        if (provider.get("auth") or {}) != AUTH_SPECS[provider_id]:
            raise SecurityError("Provider authentication mapping was changed; review it in code")
        if provider_id == "mock":
            if provider.get("engine") != "mock":
                raise SecurityError("Mock provider cannot enable networking")
        else:
            if provider.get("engine") != "http":
                raise SecurityError("Unexpected provider engine")
            for section in ("create", "poll"):
                url = (provider.get(section) or {}).get("url", "")
                # Placeholder substitution is checked again on each actual request.
                host, _ = https_target(url)
                if host not in expected:
                    raise SecurityError("Provider URL is outside its fixed API origin")
        self.hosts = set(expected)

    def is_api_url(self, url):
        host, _ = https_target(url)
        return host in self.hosts

    @contextlib.contextmanager
    def open(self, url, headers=None, data=None, method="GET", timeout=60, api=False):
        host, target = https_target(url)
        if api:
            if host not in self.hosts:
                raise SecurityError("Authenticated request outside provider API origin")
        elif headers:
            raise SecurityError("Downloads must not carry API headers")
        # Reject every private/non-global result; connect to that same checked IP.
        # This avoids a second DNS lookup between validation and TLS connection.
        answers = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
        addresses = list(dict.fromkeys(answer[4][0] for answer in answers))
        if not addresses or any(not ipaddress.ip_address(a).is_global for a in addresses):
            raise SecurityError("Destination DNS includes a non-public address")
        conn = http.client.HTTPSConnection(host, 443, timeout=timeout)
        raw = None
        try:
            last_error = None
            for address in addresses:
                try:
                    raw = socket.create_connection((address, 443), timeout=timeout)
                    break
                except OSError as exc:
                    last_error = exc
            if raw is None:
                raise last_error or SecurityError("No usable public address")
            conn.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
            raw = None  # HTTPSConnection owns it now.
            conn.request(method, target, body=data, headers=dict(headers or {}))
            response = conn.getresponse()
            # No automatic redirects, including redirects to another public CDN.
            if 300 <= response.status < 400:
                raise SecurityError("HTTP redirect blocked; review the destination explicitly")
            if response.status >= 400:
                body = response.read(MAX_JSON_BYTES + 1)[:MAX_JSON_BYTES]
                raise urllib.error.HTTPError(url, response.status, response.reason,
                                             response.headers, io.BytesIO(body))
            yield response
        finally:
            if raw is not None:
                raw.close()
            conn.close()


def safe_output_path(directory, filename):
    if (not filename or filename in (".", "..") or filename[-1:] in (".", " ")
            or re.search(r'[\x00-\x1f/\\:*?"<>|]', filename)
            or ntpath.splitdrive(filename)[0]):
        raise SecurityError("Unsafe output filename")
    if filename.split(".", 1)[0].upper() in {"CON", "PRN", "AUX", "NUL"} | {
            f"{prefix}{n}" for prefix in ("COM", "LPT") for n in range(1, 10)}:
        raise SecurityError("Reserved Windows filename")
    root = Path(directory).resolve()
    candidate = (root / filename).resolve()
    if candidate.parent != root:
        raise SecurityError("Output path escapes the selected directory")
    return str(candidate)


def image_mime(payload):
    """Whitelist raster containers; never treat an arbitrary file as image/png."""
    if (payload.startswith(b"\x89PNG\r\n\x1a\n") and len(payload) >= 45
            and payload[12:16] == b"IHDR" and payload[-8:-4] == b"IEND"):
        return "image/png"
    if payload.startswith(b"\xff\xd8\xff") and payload.endswith(b"\xff\xd9"):
        return "image/jpeg"
    if (len(payload) >= 16 and payload[:4] == b"RIFF" and payload[8:12] == b"WEBP"
            and int.from_bytes(payload[4:8], "little") + 8 == len(payload)):
        return "image/webp"
    raise SecurityError("Only recognized PNG, JPEG and WebP image files are accepted")


def local_image(path, directory, max_bytes):
    if not directory:
        raise SecurityError("Local images require an explicit --first-frame-dir")
    root = Path(directory).resolve(strict=True)
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = root / candidate
    candidate = candidate.resolve(strict=True)
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise SecurityError("Input image is outside --first-frame-dir") from exc
    if not candidate.is_file():
        raise SecurityError("Input image is not a regular file")
    # Deny Windows alternate data streams as well as unexpected file types.
    if ":" in candidate.name or candidate.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
        raise SecurityError("Unsupported input image extension")
    with candidate.open("rb") as handle:
        data = handle.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise SecurityError("Input image exceeds configured size limit")
    return data, image_mime(data)
