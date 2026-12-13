"""Vietnamese video workflow regression tests; no live video/API use."""
import contextlib
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills/ecom-vn-video-creative"
sys.path.insert(0,str(SKILL/"scripts"))
import video_render as render


class VietnamVideoTests(unittest.TestCase):
    def test_captions_are_separate_by_default(self):
        shot={"visual_prompt":"A product on a table.","caption":"Đúng sản phẩm, đúng nhu cầu",
              "language":"vi-VN"}
        prompt=render.compose_prompt(shot,"Soft daylight.","Keep the label unchanged.")
        self.assertNotIn(shot["caption"],prompt)
        self.assertIn("Soft daylight.",prompt)
        self.assertIn("Keep the label unchanged.",prompt)

    def test_explicit_baked_caption_preserves_vietnamese(self):
        shot={"visual_prompt":"A product on a table.","caption":"Đúng sản phẩm, đúng nhu cầu",
              "language":"vi-VN"}
        prompt=render.compose_prompt(shot,"","",True)
        self.assertIn("On-screen text (vi-VN): Đúng sản phẩm, đúng nhu cầu",prompt)

    def test_cli_bake_flag_is_wired_without_network_or_keys(self):
        for baked in (False,True):
            output=io.StringIO()
            args=[str(SKILL/"assets/storyboard-demo.csv"),"--provider","openai","--print-request"]
            if baked:args.append("--bake-captions")
            with self.subTest(baked=baked), \
                 patch.object(render,"auth_headers",side_effect=AssertionError("Read key")), \
                 patch.object(render.NETWORK_POLICY,"open",side_effect=AssertionError("Network")), \
                 contextlib.redirect_stdout(output),contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(render.main(args),0)
            self.assertEqual("Xem chi tiết sản phẩm" in output.getvalue(),baked)

    def test_demo_uses_vietnamese_and_stable_per_platform_id(self):
        rows=render.load_shots(str(SKILL/"assets/storyboard-demo.csv"),1,1,{})
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["language"],"vi-VN")
        self.assertEqual(rows[0]["site"],"VN")
        self.assertIn("SHOPEE_PDP",rows[0]["asset_name"])
        self.assertEqual(rows[0]["first_frame"],"")

    def test_metadata_local_links_and_preserved_helper_dependencies(self):
        text=(SKILL/"SKILL.md").read_text(encoding="utf-8")
        match=re.match(r'---\nname: ([a-z0-9-]+)\ndescription: ("[^"\n<>]+")\n---',text)
        self.assertIsNotNone(match)
        self.assertEqual(match[1],SKILL.name)
        self.assertLessEqual(len(match[1]),64)
        self.assertLessEqual(len(json.loads(match[2])),1024)
        for doc in [SKILL/"SKILL.md",*sorted((SKILL/"references").glob("*.md"))]:
            body=doc.read_text(encoding="utf-8")
            self.assertNotIn("[TODO:",body)
            for target in re.findall(r'\]\(([^)]+)\)',body):
                if not target.startswith(("https://","http://","#")):
                    self.assertTrue((doc.parent/target).is_file(),(doc,target))
        self.assertEqual({p.name for p in (SKILL/"scripts").glob("*") if p.is_file()},
                         {"video_render.py","secure_io.py","sheetio.py","providers.json"})
        self.assertTrue((SKILL/"LICENSE").is_file())
        meta=(SKILL/"agents/openai.yaml").read_text(encoding="utf-8")
        short=re.search(r'short_description: "([^"]+)"',meta)[1]
        self.assertTrue(25<=len(short)<=64)

    def test_creation_request_is_not_automatically_retried(self):
        providers=render.load_providers([])
        context={"prompt":"A product.","model":"test-model","duration":5}
        with patch.object(render,"http_json",return_value={"id":"test-job"}) as request:
            result=render.submit(providers["openai"],context,{"Authorization":"Bearer test"},60)
        request.assert_called_once()
        self.assertEqual(request.call_args.kwargs["retries"],0)
        self.assertEqual(result["task_id"],"test-job")

    def test_resume_does_not_create_completed_clip_again(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            directory=Path(tmp)
            args=[str(SKILL/"assets/storyboard-demo.csv"),"--provider","mock","--confirm",
                  "--outdir",str(directory/"renders"),"--out",str(directory/"ledger.csv")]
            with patch.object(render,"mock_submit",wraps=render.mock_submit) as create, \
                 patch.object(render.NETWORK_POLICY,"open",side_effect=AssertionError("Network")), \
                 contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(render.main(args),0)
                self.assertEqual(render.main(args),0)
                self.assertEqual(create.call_count,1)


if __name__=="__main__":
    unittest.main(verbosity=2)
