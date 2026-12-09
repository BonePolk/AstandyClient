# Dumper guide

The dumper reads game files and creates the API code in `Astandy/generated/`. You only need these tools to update the API. You do not need them to use the client.

## Files and folders

| Path under `Dumper/` | Used for |
| --- | --- |
| `assets/dump.cs` | C# declarations and RPC/event attributes |
| `assets/Bolt.Api.dll` or `assets/DummyDll/Bolt.Api.dll` | DLL types; uses `DummyDll` if the first path is missing |
| `assets/libunity.so`, `assets/script.json`, `assets/stringliteral.json` | Files used to get protobuf message types |
| `dump/api_methods.json`, `dump/event_listeners.json` | Method and event data used by the generator |
| `dump/descriptors.pb`, `dump/protos/` | Protobuf descriptors and `.proto` files |
| `dump/legacy_api_methods.json` | Optional old method data used to keep old names working |
| `dump/protobuf-work/` | Temporary files used to recover protobuf types |
| `staging/` | New generated files to review before installing |
| `protoc` | Compiler included with the project to create Python code |

Use files from the same game build. Dumping methods and events does not update protobuf types. You must update those too.

## Set up the tools

Run these commands from the project folder:

```bash
python3 -m venv Dumper/.venv
Dumper/.venv/bin/python -m pip install -e . -r Dumper/requirements.txt pytest
```

Install both the package and the dumper requirements to use the supported protobuf version: `protobuf<7.0.0`.

## Dump methods and events

From the project folder:

```bash
Dumper/.venv/bin/python Dumper/dump_assets.py
```

This creates `Dumper/dump/api_methods.json`, `event_listeners.json`, and `manifest.json`. Use `--assets` and `--output` to choose other input and output folders.

The second argument in new RPC and event attributes is `OldMethodId`. It does not say whether a request is encrypted. The dump leaves encryption as unknown (`null`).

A method name in the DLL may differ from the name sent to the server. The generator rejects RPC methods with code zero. Check `manifest.json` for known dump limits and source file hashes.

## Update protobuf types when game files change

You need a JDK, unidbg installed in `~/.m2/repository`, and `protoc` version 36 or newer on `PATH`. The Python requirements file does not install these tools.

Run this step from `Dumper/`. The scripts look for files relative to this folder:

```bash
cd Dumper
.venv/bin/python dump_protos.py
cd ..
```

The tools read the code that sets up protobuf messages. They recover descriptors and create `.proto` files. Then they use the system `protoc` to check that these files produce the same descriptors. They do not run the game. Check `dump/protobuf_sources.json`, `dump/protobuf_manifest.json`, and `dump/protobuf_validation.json`.

This process uses two versions of `protoc`. The system version checks the `.proto` files. `Dumper/protoc` (25.8) creates Python code that works with the supported protobuf library. Keep each version for its own step.

## Generate files for review

Start here if `dump/` already has matching method data, descriptors, and `.proto` files. Run from the project folder:

```bash
Dumper/.venv/bin/python Dumper/generate_generated.py \
  --output-dir Dumper/staging/Astandy/generated \
  --docs-output Dumper/staging/raw.md
```

Review the new files before installing them. The generator replaces the output `protos/` folder and rewrites generated files. Any changes you made by hand will be lost.

To write straight to `Astandy/generated/` and `docs/raw.md`, run:

```bash
Dumper/.venv/bin/python Dumper/generate_generated.py
```

Check the Git diff for new files and old files that are no longer needed. The generator does not update service code written by hand.

## Check without a server

From the project folder, check the installed API code:

```bash
PYTHONPATH=. Dumper/.venv/bin/python -m pytest Dumper/tools/test_runtime_generation.py
```

These tests check generated methods, protobuf types, event matching, and some service code. They read event data from `Dumper/staging/Astandy/generated/event_listeners.json`. Keep that file in sync with the API code you are testing. These tests do not check login or calls to a live server.

To check a full test package in `staging/`, run from `Dumper/` with `PYTHONPATH=staging`:

```bash
cd Dumper
PYTHONPATH=staging .venv/bin/python -m pytest tools/test_runtime_generation.py
cd ..
```

The generator only creates `staging/Astandy/generated/`. To test the full package, copy the other `Astandy` package files into staging too.

## Install the reviewed files

`tools/install_runtime.py` installs files from staging. Before running it, add `staging/Astandy/generated/`, `staging/raw.md`, and copies of these files under `staging/`: `Astandy/services/bolt.py`, `Astandy/services/player.py`, and `Astandy/types/rpc_target.py`.

Review the staged files. Then save a record of the files to install. Run from the project folder:

```bash
Dumper/.venv/bin/python Dumper/tools/install_runtime.py --prepare
```

Then install the files:

```bash
Dumper/.venv/bin/python Dumper/tools/install_runtime.py
```

The helper stops if any recorded file has changed. It saves backups in `staging/backup-<timestamp>/`. If copying fails, it tries to restore the old files. It records the generated API and the listed files written by hand. It does not record the whole project.

## Backups and old tools

`Dumper/.archive/` holds compressed old output and backups. The generator does not read them. Use `tar -tzf <archive>` to list files in a backup. Extract it into a separate folder to compare old files.

`compiler.py`, `api_methods_dumper.py`, and `event_listeners.json` at the top of `Dumper/` are old files. Use `dump_assets.py`, `dump_protos.py`, and `generate_generated.py` now. They read method and event data from `dump/`. The old `Dumper/generated/` output is in the archives.

## Files kept in Git

Git ignores `Dumper/assets/`, `Dumper/dump/`, staging folders, and the old JSON data files at the top of `Dumper/`. After cloning the project, add matching game files and run the dump steps. Git includes `Dumper/protoc` and the tool source code.

Git includes `Astandy/generated/`, and these files are part of the library package. Git ignores `docs/raw.md` and the built `site/`. During a docs build, `Dumper/tools/docs_hook.py` creates the API pages from the JSON data and protobuf files in the library. You do not need game dumps or recovery tools to build the docs.
