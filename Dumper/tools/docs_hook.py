"""Build API docs from library files. No game dumps are needed."""
import json
from pathlib import Path
import runpy


def on_pre_build(config):
    root = Path(__file__).resolve().parents[2]
    runtime = root / "Astandy" / "generated"
    generator = runpy.run_path(str(root / "Dumper" / "generate_generated.py"))
    methods = json.loads((runtime / "api_methods.json").read_text(encoding="utf-8"))
    events = json.loads((runtime / "event_listeners.json").read_text(encoding="utf-8"))
    methods = generator["generated_service_records"](
        methods, has_hello_proto=(runtime / "protos" / "hello_message_pb2.py").is_file()
    )
    docs = Path(config["docs_dir"])
    pages = docs / "api"
    pages.mkdir(exist_ok=True)
    services = {}
    for record in methods:
        services.setdefault(record["service"], []).append(record)
    index = [
        "# Services and methods", "",
        "Find a method, RPC code, or old method name below. Open a service to see its arguments and examples.", "",
        "[Update from 0.3 to 0.4](migration.md) · [Events](events-reference.md)", "",
        "## Services", "", "| Service | Methods |", "| --- | ---: |",
    ]
    navigation = []
    for service, records in sorted(services.items()):
        page = f"api/{service}.md"
        index.append(f"| [{service}]({page}) | {len(records)} |")
        navigation.append({service: page})
    index.extend(["", "## Methods and old names", ""])
    for service, records in sorted(services.items()):
        page = f"api/{service}.md"
        index.extend([f"### {service}", "", "| Method | RPC code | Old names |", "| --- | ---: | --- |"])
        overview = [f"# {service}", "", "[All services](../raw.md) · [Update to 0.4](../migration.md)", ""]
        overview.extend(["## Methods", "", "| Method | RPC code | Old names |", "| --- | ---: | --- |"])
        for record in records:
            name = record['rpc_method']
            anchor = generator['markdown_anchor'](name)
            aliases = ', '.join(f"`{a}`" for a in record.get('aliases', [])) or '—'
            code = record['rpc_code']
            index.append(f"| [{name}]({page}#{anchor}) | `{code}` | {aliases} |")
            overview.append(f"| [{name}](#{anchor}) | `{code}` | {aliases} |")
        index.append('')
        overview.extend(['', 'Run examples in an async function after the client connects. The tables show request fields. Follow type links to see fields inside an object or allowed enum values. You can also pass `timeout=`.', ''])
        rendered = generator['generate_raw_docs'](records, [])
        body = rendered.split(f"## {service}\n", 1)[1].split('## Generated Events', 1)[0]
        (docs / page).write_text('\n'.join(overview) + '\n' + body, encoding='utf-8')
    (docs / 'raw.md').write_text('\n'.join(index) + '\n', encoding='utf-8')
    rendered = generator['generate_raw_docs']([], events)
    body = rendered.split('## Generated Events', 1)[1]
    (docs / 'events-reference.md').write_text('# Events\n\n[Methods](raw.md) · [Event examples](examples.md#event-listener)\n' + body, encoding='utf-8')
    for entry in config.get('nav', []):
        if 'API reference' in entry:
            entries = entry['API reference']
            entries[:] = [item for item in entries if 'Services' not in item]
            entries.append({'Services': navigation})
