"""Offline security regression tests. No real HTTP/API calls."""
import base64
import contextlib
import csv
import io
import json
from pathlib import Path
import socket
import sys
import tempfile
import unittest
from unittest.mock import patch, Mock
import urllib.error

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/ecom-vn-video-creative/scripts"
sys.path.insert(0, str(SCRIPTS))
import secure_io as guard
import video_render as render

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/l9sAAAAASUVORK5CYII=")


class SecurityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT)
        self.root = Path(self.tmp.name)
        self.providers = render.load_providers([])
        self.policy = guard.NetworkPolicy()
        self.policy.configure("openai", self.providers["openai"])
        self.no_dns = patch("socket.getaddrinfo", side_effect=AssertionError("Unexpected DNS"))
        self.no_connect = patch("socket.create_connection", side_effect=AssertionError("Unexpected connection"))
        self.no_dns.start()
        self.no_connect.start()

    def tearDown(self):
        patch.stopall()
        self.tmp.cleanup()

    def shot_file(self, frame="", asset="demo"):
        path = self.root / "shots.csv"
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["asset_name", "shot_index", "visual_prompt", "first_frame"])
            writer.writerow([asset, 1, "A product on a table", frame])
        return path

    def test_offline_dry_run_does_not_read_keys_images_or_network(self):
        shots = self.shot_file("https://example.com/private.png")
        with patch.object(render, "auth_headers", side_effect=AssertionError("Read credentials")), \
             patch.object(render, "local_image", side_effect=AssertionError("Read image")), \
             contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(render.main([str(shots), "--provider", "kling-i2v", "--print-request"]), 0)

    def test_check_requires_explicit_network_confirmation(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as caught:
                render.main([str(self.shot_file()), "--provider", "openai", "--check"])
        self.assertEqual(caught.exception.code, 2)

    def test_provider_cannot_change_api_origin(self):
        for url in ("https://evil.example/v1/tasks", "http://api.openai.com/v1/tasks",
                    "https://api.openai.com.evil.example/v1/tasks"):
            provider = dict(self.providers["openai"])
            provider["create"] = {"url": url}
            with self.subTest(url=url), self.assertRaises(guard.SecurityError):
                self.policy.configure("openai", provider)

    def test_provider_cannot_change_credential_variable(self):
        provider = dict(self.providers["openai"])
        provider["auth"] = {"type": "bearer", "env": "SOME_OTHER_SECRET"}
        with self.assertRaises(guard.SecurityError):
            self.policy.configure("openai", provider)

    def test_unknown_provider_rejected(self):
        with self.assertRaises(guard.SecurityError):
            self.policy.configure("new-provider", {"engine": "http"})

    def test_untrusted_poll_url_rejected_before_dns(self):
        with self.assertRaises(guard.SecurityError):
            with self.policy.open("https://evil.example/jobs", {"Authorization": "Bearer test"}, api=True):
                self.fail("Request should not open")

    def test_private_urls_and_unsafe_schemes_rejected(self):
        for url in ("http://example.com/x", "file:///C:/secret", "https://127.0.0.1/x",
                    "https://[::1]/x", "https://10.0.0.1/x", "https://user:pass@example.com/x",
                    "https://example.com:8443/x", "https://example.com/x#fragment",
                    "https://example.com/a\r\nb", "https://localhost/x"):
            with self.subTest(url=url), self.assertRaises(guard.SecurityError):
                guard.https_target(url)

    def test_private_dns_answers_rejected_before_connect(self):
        answers = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("10.0.0.2", 443))]
        with patch("socket.getaddrinfo", return_value=answers), self.assertRaises(guard.SecurityError):
            with self.policy.open("https://api.openai.com/v1/test", api=True):
                pass

    def test_download_cannot_accept_api_headers_directly(self):
        with self.assertRaises(guard.SecurityError):
            with self.policy.open("https://cdn.example.com/video", {"Authorization": "secret"}):
                pass

    def fake_response(self, status=200):
        response = Mock(status=status, reason="test", headers={})
        response.read.return_value = b""
        return response

    def test_redirect_is_blocked_and_verified_dns_ip_is_used(self):
        raw, tls = Mock(), Mock()
        conn = Mock()
        conn.getresponse.return_value = self.fake_response(302)
        context = Mock()
        context.wrap_socket.return_value = tls
        answers = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 443))]
        with patch("socket.getaddrinfo", return_value=answers), \
             patch("socket.create_connection", return_value=raw) as connect, \
             patch("http.client.HTTPSConnection", return_value=conn), \
             patch("ssl.create_default_context", return_value=context):
            with self.assertRaises(guard.SecurityError):
                with self.policy.open("https://api.openai.com/v1/test",
                                      {"Authorization": "Bearer test"}, api=True):
                    pass
        connect.assert_called_once_with(("93.184.216.34", 443), timeout=60)
        context.wrap_socket.assert_called_once_with(raw, server_hostname="api.openai.com")
        conn.request.assert_called_once()
        conn.close.assert_called_once()

    def test_download_strips_auth_for_cdn_and_keeps_it_for_exact_api(self):
        policy = guard.NetworkPolicy()
        policy.configure("openai", self.providers["openai"])
        calls = []

        @contextlib.contextmanager
        def fake_open(url, headers=None, **kw):
            calls.append((url, headers, kw))
            yield io.BytesIO(b"video")

        dest = str(self.root / "clip.mp4")
        with patch.object(render, "NETWORK_POLICY", policy), patch.object(policy, "open", fake_open):
            render.http_download("https://cdn.example.com/v.mp4", dest, {"Authorization": "Bearer test"})
            self.assertEqual(Path(dest).read_bytes(), b"video")
            render.http_download("https://api.openai.com/v1/videos/test/content",
                                 dest, {"Authorization": "Bearer test"})
        self.assertEqual(calls[0][1], {})
        self.assertFalse(calls[0][2]["api"])
        self.assertEqual(calls[1][1], {"Authorization": "Bearer test"})
        self.assertTrue(calls[1][2]["api"])

    def test_failed_download_does_not_clobber_existing_file(self):
        policy = guard.NetworkPolicy()
        policy.configure("openai", self.providers["openai"])

        @contextlib.contextmanager
        def fake_open(*args, **kwargs):
            yield io.BytesIO(b"too-large")

        dest = self.root / "clip.mp4"
        dest.write_bytes(b"original")
        with patch.object(render, "NETWORK_POLICY", policy), patch.object(policy, "open", fake_open), \
             patch.object(render, "MAX_VIDEO_BYTES", 2), self.assertRaises(guard.SecurityError):
            render.http_download("https://cdn.example.com/v.mp4", str(dest), {"Authorization": "secret"})
        self.assertEqual(dest.read_bytes(), b"original")
        self.assertEqual([p.name for p in self.root.iterdir()], ["clip.mp4"])

    def test_image_inside_root_works(self):
        photo = self.root / "product.png"
        photo.write_bytes(PNG)
        data, mime = guard.local_image("product.png", self.root, 1024)
        self.assertEqual(data, PNG)
        self.assertEqual(mime, "image/png")

    def test_fake_image_and_oversized_file_rejected(self):
        photo = self.root / "fake.png"
        photo.write_text("SECRET=example")
        with self.assertRaises(guard.SecurityError):
            guard.local_image(photo, self.root, 1024)
        photo.write_bytes(PNG)
        with self.assertRaises(guard.SecurityError):
            guard.local_image(photo, self.root, 8)

    def test_image_requires_explicit_directory(self):
        with self.assertRaises(guard.SecurityError):
            guard.local_image(self.root / "anything.png", "", 1024)

    def test_image_outside_root_rejected(self):
        allowed = self.root / "allowed"
        allowed.mkdir()
        photo = self.root / "secret.png"
        photo.write_bytes(PNG)
        for path in (photo, "../secret.png"):
            with self.subTest(path=str(path)), self.assertRaises(guard.SecurityError):
                guard.local_image(path, allowed, 1024)

    def test_symlink_escape_rejected(self):
        allowed = self.root / "allowed"
        allowed.mkdir()
        secret = self.root / "secret.png"
        secret.write_bytes(PNG)
        alias = allowed / "alias.png"
        try:
            alias.symlink_to(secret)
        except OSError:
            self.skipTest("Creating symlinks requires a Windows privilege")
        with self.assertRaises(guard.SecurityError):
            guard.local_image(alias, allowed, 1024)
        with self.assertRaises(guard.SecurityError):
            guard.safe_output_path(allowed, "alias.png")

    def test_remote_inline_input_not_accepted_even_for_confirmed_run(self):
        for value in ("https://example.com/image.png", "data:image/png;base64,abc",
                      "file:///C:/secret.png"):
            with self.subTest(value=value), self.assertRaises(guard.SecurityError):
                render.first_frame_for({"first_frame": value}, self.root, 1024)

    def test_output_traversal_and_windows_special_names_rejected(self):
        for name in ("../escape.mp4", r"..\escape.mp4", "C:escape.mp4", "/abs.mp4",
                     "folder/file.mp4", "name.mp4:stream", "CON.mp4", "clip."):
            with self.subTest(name=name), self.assertRaises(guard.SecurityError):
                guard.safe_output_path(self.root, name)

    def test_malicious_asset_rejected_before_submission(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            status = render.main([str(self.shot_file(asset="../escape")), "--confirm"])
        self.assertEqual(status, 2)
        self.assertFalse((self.root.parent / "escape_1.mock.txt").exists())

    def test_mock_pipeline_still_produces_local_artifacts_without_network(self):
        out = self.root / "renders"
        ledger = self.root / "ledger.csv"
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            status = render.main([str(self.shot_file()), "--provider", "mock", "--confirm",
                                  "--outdir", str(out), "--out", str(ledger)])
        self.assertEqual(status, 0)
        self.assertTrue((out / "demo_1.mock.txt").is_file())
        self.assertTrue(ledger.is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
