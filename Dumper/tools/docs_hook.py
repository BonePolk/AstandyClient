"""Build navigable API docs from versioned runtime metadata, without game dumps."""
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
        "# Service and method index", "",
        "Find a current method, RPC code, or legacy alias below. Each service links to its own request/response examples.", "",
        "Looking for **helloV2** (sometimes typed **hellV2**)? Read [helloV2 and connection initialization](connection.md). "
        "It is sent by `client.hello()`, not by a generated raw `helloV2` method.", "",
        "[Migration from 0.3 to 0.4](migration.md) · [Event reference](events-reference.md)", "",
        "## Services", "", "| Service | Methods |", "| --- | ---: |",
    ]
    navigation = []
    for service, records in sorted(services.items()):
        page = f"api/{service}.md"
        index.append(f"| [{service}]({page}) | {len(records)} |")
        navigation.append({service: page})
    index.extend(["", "## Methods and aliases", ""])
    for service, records in sorted(services.items()):
        page = f"api/{service}.md"
        index.extend([f"### {service}", "", "| Method | RPC code | Legacy aliases |", "| --- | ---: | --- |"])
        overview = [f"# {service}", "", "[All services](../raw.md) · [Migration to 0.4](../migration.md)", ""]
        if service == "HelloRemoteService":
            overview.extend([
                "**Legacy generated greeting:** this page describes RPC code `1`, `hello`. "
                "The current client sends **helloV2**, code `2`, through `client.hello()`. "
                "See [helloV2 and connection initialization](../connection.md).", "",
            ])
        overview.extend(["## Method overview", "", "| Method | RPC code | Legacy aliases |", "| --- | ---: | --- |"])
        for record in records:
            name = record['rpc_method']
            anchor = generator['markdown_anchor'](name)
            aliases = ', '.join(f"`{a}`" for a in record.get('aliases', [])) or '—'
            code = record['rpc_code']
            index.append(f"| [{name}]({page}#{anchor}) | `{code}` | {aliases} |")
            overview.append(f"| [{name}](#{anchor}) | `{code}` | {aliases} |")
        index.append('')
        overview.extend(['', 'Examples belong inside an async function with a connected client. Replace `args_here` with the fields required by your operation. Generated calls also accept `timeout=`.', ''])
        rendered = generator['generate_raw_docs'](records, [])
        body = rendered.split(f"## {service}\n", 1)[1].split('## Generated Events', 1)[0]
        (docs / page).write_text('\n'.join(overview) + '\n' + body, encoding='utf-8')
    (docs / 'raw.md').write_text('\n'.join(index) + '\n', encoding='utf-8')
    rendered = generator['generate_raw_docs']([], events)
    body = rendered.split('## Generated Events', 1)[1]
    (docs / 'events-reference.md').write_text('# Event reference\n\n[Service index](raw.md) · [Handler examples](examples.md#event-listener)\n' + body, encoding='utf-8')
    for entry in config.get('nav', []):
        if 'API reference' in entry:
            entries = entry['API reference']
            entries[:] = [item for item in entries if 'Services' not in item]
            entries.append({'Services': navigation})
