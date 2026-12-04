"""Install the verified staging tree, retaining a local backup and guarding edits."""
from pathlib import Path
import hashlib
import json
import shutil
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT.parent
STAGING = ROOT / 'staging'
FILES = ['Astandy/services/bolt.py', 'Astandy/services/player.py',
         'Astandy/types/rpc_target.py', 'docs/raw.md']
MANIFEST = STAGING / 'install_snapshot.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot():
    paths = [p for p in (TARGET / 'Astandy/generated').rglob('*')
             if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc']
    paths += [TARGET / f for f in FILES if (TARGET / f).exists()]
    return {str(p.relative_to(TARGET)): digest(p) for p in paths}


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    args = parser.parse_args()
    if args.prepare:
        MANIFEST.write_text(json.dumps(snapshot(), indent=2) + '\n')
        print('Prepared installation snapshot')
        return
    if snapshot() != json.loads(MANIFEST.read_text()):
        raise RuntimeError('Library changed since staging; review changes before installing')
    backup = STAGING / ('backup-' + datetime.now().strftime('%Y%m%d-%H%M%S'))
    backup.mkdir()
    generated = TARGET / 'Astandy/generated'
    shutil.copytree(generated, backup / 'Astandy/generated')
    for name in FILES:
        target = TARGET / name
        if target.exists():
            saved = backup / name
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, saved)
    try:
        # Replacing the generated directory removes obsolete schema modules.
        shutil.rmtree(generated)
        shutil.copytree(STAGING / 'Astandy/generated', generated,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        for name in FILES:
            source = STAGING / ('raw.md' if name == 'docs/raw.md' else name)
            shutil.copy2(source, TARGET / name)
    except Exception:
        shutil.rmtree(generated, ignore_errors=True)
        shutil.copytree(backup / 'Astandy/generated', generated)
        for name in FILES:
            if (backup / name).exists():
                shutil.copy2(backup / name, TARGET / name)
        raise
    print(f'Updated {generated}; backup: {backup}')


if __name__ == '__main__':
    main()
