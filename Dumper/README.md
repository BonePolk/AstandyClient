# Dumper

Tools to read game files and generate the Astandy API code.

See the [Dumper guide](../docs/generation.md) to set up the tools, dump game data, check the output, and install it.

- `assets/`: local DLL and IL2CPP inputs.
- `dump/`: dumped method data, protobuf types, and check results.
- `tools/`: helper scripts, tests that run without a server, and install tools.
- `staging/`: new API code for review and a record of files to install.
- `.archive/`: compressed old generated files and backups.
- `.venv/`: local dumper Python environment.
- `protoc`: compiler included with the project to create Python code (25.8).

Use `dump_assets.py`, `dump_protos.py`, and `generate_generated.py`. Run `dump_protos.py` from this folder. Follow the guide for the other commands. The API code used by the library is in `../Astandy/generated/`.
