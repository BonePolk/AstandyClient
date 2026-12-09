"""Documentation must build from versioned runtime files without local dumps."""
import json
import re
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DocumentationGenerationTests(unittest.TestCase):
    def test_hook_without_dump_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in (
                "Dumper/generate_generated.py", "Dumper/tools/docs_hook.py",
                "Astandy/generated/api_methods.json", "Astandy/generated/event_listeners.json",
            ):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, target)
            shutil.copytree(ROOT / "Astandy/generated/protos", root / "Astandy/generated/protos")
            docs = root / "docs"
            docs.mkdir()
            self.assertFalse((root / "Dumper/dump").exists())
            hook = runpy.run_path(str(root / "Dumper/tools/docs_hook.py"))
            hook["on_pre_build"]({"docs_dir": str(docs)})
            content = (docs / "raw.md").read_text()
            self.assertIn("api/HelloRemoteService.md", content)
            self.assertNotIn("helloV2", content)
            self.assertNotIn("helloV2", (docs / "api/HelloRemoteService.md").read_text())
            self.assertTrue((docs / "events-reference.md").is_file())
            methods = json.loads((root / "Astandy/generated/api_methods.json").read_text())
            for record in methods:
                self.assertTrue((docs / "api" / (record["service"] + ".md")).is_file())
                self.assertIn("[" + record["rpc_method"] + "]", content)
                self.assertIn("### " + record["rpc_method"], (docs / "api" / (record["service"] + ".md")).read_text())
            marketplace = (docs / "api/MarketplaceRemoteService.md").read_text()
            self.assertNotIn("args_here", marketplace)
            self.assertIn("`itemDefinitionId`", marketplace)
            self.assertIn("itemDefinitionId=0", marketplace)
            self.assertIn("### com.axlebolt.bolt.OpenRequest", marketplace)
            events = (docs / "events-reference.md").read_text()
            self.assertIn("`update.data.request`", events)
            self.assertIn("@client.MarketplaceRemoteEventListenerOnTradeRequestOpened()", events)
            self.assertIn("### com.axlebolt.bolt.OpenRequest", events)
            for page in [*(docs / "api").glob("*.md"), docs / "events-reference.md"]:
                for snippet in re.findall(r"```python\n(.*?)```", page.read_text(), re.S):
                    wrapped = "async def example():\n" + "\n".join("    " + line for line in snippet.splitlines()) + "\n    pass"
                    compile(wrapped, str(page), "exec")
            hook["on_pre_build"]({"docs_dir": str(docs)})
            self.assertEqual(content, (docs / "raw.md").read_text())

    def test_missing_schemas_report_path(self):
        module = runpy.run_path(str(ROOT / "Dumper/generate_generated.py"))
        resolve = module["proto_source_dir"]
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing"
            resolve.__globals__["PROTO_SOURCE_CANDIDATES"] = missing
            with self.assertRaisesRegex(RuntimeError, "no .proto files found in:"):
                resolve()


if __name__ == "__main__":
    unittest.main()
