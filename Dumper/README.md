# Dumper

Development tools for extracting game metadata and generating the Astandy runtime.

See the [generation guide](../docs/generation.md) for setup, input requirements, staging, validation, and installation.

- `assets/`: local DLL and IL2CPP inputs.
- `dump/`: extracted metadata, protobuf schemas, descriptors, and recovery reports.
- `tools/`: extraction helpers and offline validation/installation tools.
- `staging/`: candidate runtime and installation snapshot.
- `.archive/`: compressed historical generated output and backups.
- `.venv/`: local dumper Python environment.
- `protoc`: bundled Python-code compiler (25.8).

The current entry points are `dump_assets.py`, `dump_protos.py`, and `generate_generated.py`. Run descriptor recovery from this directory; run generation commands as shown in the guide. Generated production files live in `../Astandy/generated/`.
