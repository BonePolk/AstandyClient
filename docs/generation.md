# Generating the API

The dumper reads local game metadata and writes the runtime wrappers in `Astandy/generated/`. Ordinary client use does not require this toolchain.

## Inputs and outputs

| Path under `Dumper/` | Role |
| --- | --- |
| `assets/dump.cs` | C# declarations and RPC/event attributes |
| `assets/Bolt.Api.dll` or `assets/DummyDll/Bolt.Api.dll` | DLL type signatures; the dumper falls back to `DummyDll` |
| `assets/libunity.so`, `assets/script.json`, `assets/stringliteral.json` | Inputs for protobuf descriptor recovery |
| `dump/api_methods.json`, `dump/event_listeners.json` | Current metadata consumed by the generator |
| `dump/descriptors.pb`, `dump/protos/` | Protobuf descriptors and rendered schemas |
| `dump/legacy_api_methods.json` | Optional old metadata used to derive compatible method aliases |
| `dump/protobuf-work/` | Intermediate disassembly and recovery files |
| `staging/` | Candidate output and installation support files |
| `protoc` | Bundled compiler used for Python runtime generation |

Keep inputs from the same game build together. Metadata extraction alone does not refresh protobuf schemas.

## Environment

Run these commands from the repository root:

```bash
python3 -m venv Dumper/.venv
Dumper/.venv/bin/python -m pip install -e . -r Dumper/requirements.txt pytest
```

Installing the package alongside dumper requirements applies the runtime constraint `protobuf<7.0.0`.

## Extract RPC metadata

From the repository root:

```bash
Dumper/.venv/bin/python Dumper/dump_assets.py
```

This writes `Dumper/dump/api_methods.json`, `event_listeners.json`, and `manifest.json`. Override input and output directories with `--assets` and `--output`.

The second modern RPC/event attribute argument is `OldMethodId`, not the legacy encryption flag. Encryption remains unknown (`null`) in the extracted metadata. CLR method names do not establish wire method names; the generator rejects RPC records with code zero. Review `manifest.json` for extraction limitations and source hashes.

## Recover protobuf schemas when inputs change

This step needs a JDK, unidbg installed in the local Maven repository (`~/.m2/repository`), and a system `protoc` version 36 or newer on `PATH`. These tools are not installed by the Python requirements file.

Run from `Dumper/`, because the recovery scripts use relative paths:

```bash
cd Dumper
.venv/bin/python dump_protos.py
cd ..
```

The pipeline disassembles descriptor initialization code, extracts descriptors, renders `.proto` files, and checks their round trip through the system `protoc`. It does not execute the game. Review `dump/protobuf_sources.json`, `dump/protobuf_manifest.json`, and `dump/protobuf_validation.json`.

There are two compiler requirements: schema validation uses the system `protoc`, while runtime generation explicitly uses the bundled `Dumper/protoc` (25.8) for compatibility with the supported Python protobuf runtime. Do not substitute one for the other.

## Generate a candidate runtime

If `dump/` already contains consistent metadata, descriptors, and schemas, start here. From the repository root:

```bash
Dumper/.venv/bin/python Dumper/generate_generated.py \
  --output-dir Dumper/staging/Astandy/generated \
  --docs-output Dumper/staging/raw.md
```

Inspect candidate changes before installation. Generation replaces the destination's `protos/` directory and rewrites generated files. Hand edits to generated files will be overwritten.

The default command writes directly to `Astandy/generated/` and `docs/raw.md`:

```bash
Dumper/.venv/bin/python Dumper/generate_generated.py
```

For direct generation, review the Git diff for obsolete files as well as additions. The generator does not update handwritten service wrappers.

## Offline validation

From the repository root, validate the installed runtime:

```bash
PYTHONPATH=. Dumper/.venv/bin/python -m pytest Dumper/tools/test_runtime_generation.py
```

The checks cover generated methods, protobuf descriptors, event resolution, and selected service wrappers. They still read event metadata from `Dumper/staging/Astandy/generated/event_listeners.json`, so keep staging aligned with the runtime being checked. Passing these checks does not verify authentication or compatibility with a live server.

To validate the existing full staged package, run from `Dumper/` with `PYTHONPATH=staging`:

```bash
cd Dumper
PYTHONPATH=staging .venv/bin/python -m pytest tools/test_runtime_generation.py
cd ..
```

Generating only `staging/Astandy/generated/` does not create a full staged package. A staged check needs the supporting `Astandy` package files as well.

## Installation helper

`tools/install_runtime.py` supports a prepared staging tree. It requires `staging/Astandy/generated/`, staged copies of `Astandy/services/bolt.py`, `Astandy/services/player.py`, `Astandy/types/rpc_target.py`, and `staging/raw.md`.

After reviewing the staged files, create the installation snapshot from the repository root:

```bash
Dumper/.venv/bin/python Dumper/tools/install_runtime.py --prepare
```

Then install the reviewed tree:

```bash
Dumper/.venv/bin/python Dumper/tools/install_runtime.py
```

The helper refuses installation if the files covered by its snapshot have changed. It backs up the replaced files under `staging/backup-<timestamp>/` and attempts to restore them if copying fails. The snapshot covers the generated runtime and selected handwritten files, not the entire repository.

## Local archives and legacy files

`Dumper/.archive/` contains compressed previous output and backups retained during cleanup. These archives are not generator inputs. Inspect an archive with `tar -tzf <archive>` and extract into a separate directory when comparing old files.

`compiler.py`, `api_methods_dumper.py`, and the root-level `event_listeners.json` are legacy tooling/data. The current pipeline uses `dump_assets.py`, `dump_protos.py`, and `generate_generated.py`; it reads metadata from `dump/`. The old `Dumper/generated/` output has been archived.

## Version control

Game inputs in `Dumper/assets/`, extracted output in `Dumper/dump/`, staging trees, and root-level metadata JSON files are local artifacts ignored by Git. Obtain matching game inputs and run the extraction steps to populate a fresh checkout. The bundled `protoc` and tool sources remain versioned.

The generated runtime under `Astandy/generated/` remains versioned and ships with the library. `docs/raw.md` and the built `site/` are ignored. The MkDocs hook in `Dumper/tools/docs_hook.py` renders the API reference from the library's metadata JSON files, so documentation builds do not need game dumps or protobuf extraction tools.
