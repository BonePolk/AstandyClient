"""Build the API reference from versioned runtime metadata, without game dumps."""
import json
from pathlib import Path
import runpy


def on_pre_build(config):
    root = Path(__file__).resolve().parents[2]
    runtime = root / "Astandy" / "generated"
    generator = runpy.run_path(str(root / "Dumper" / "generate_generated.py"))
    methods = json.loads((runtime / "api_methods.json").read_text(encoding="utf-8"))
    events = json.loads((runtime / "event_listeners.json").read_text(encoding="utf-8"))
    output = Path(config["docs_dir"]) / "raw.md"
    output.write_text(generator["generate_raw_docs"](methods, events), encoding="utf-8")
