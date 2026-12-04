"""Documentation must build from versioned runtime files without local dumps."""
import json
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
                "Astandy/generated/protos/hello_message_pb2.py",
            ):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, target)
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
