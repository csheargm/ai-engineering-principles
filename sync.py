"""Copy this edition into one project. Requires Python 3.9+ only at upgrade time."""
import hashlib
import sys
from pathlib import Path

source = Path(__file__).resolve().parent
files = ['AGENTS.md', 'LICENSE', 'guides/boundaries.md', 'guides/evidence.md']
entry = ('Read docs/ai-engineering/AGENTS.md once per task. Load its guides only '
         'when relevant. Preserve project requirements and release checks.')

def fingerprint(data):
    digest = hashlib.sha256()
    for name in files:
        digest.update(name.encode() + b'\0' + data[name])
    return digest.hexdigest()

def sync(root):
    dest = root / 'docs/ai-engineering'
    instructions = root / 'AGENTS.md'
    paths = [instructions, dest.parent, dest, dest/'guides', dest/'VERSION']
    if any(p.is_symlink() for p in paths + [dest/f for f in files]):
        raise SystemExit('Refusing to follow project symlinks')
    original = instructions.read_bytes() if instructions.exists() else b''
    if dest.exists():
        version = dest/'VERSION'
        if not version.is_file() or not all((dest/f).is_file() for f in files):
            raise SystemExit('Unmanaged or incomplete installation')
        previous = fingerprint({f:(dest/f).read_bytes() for f in files})
        if version.read_text().splitlines()[1:] != [previous]:
            raise SystemExit('Local guidance changed. Review before upgrading.')
    data = {f:(source/f).read_bytes() for f in files}
    data['VERSION'] = ('v0.2\n' + fingerprint(data) + '\n').encode()
    for name, content in data.items():
        path = dest/name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_bytes() != content:
            path.write_bytes(content)
    if b'docs/ai-engineering/AGENTS.md' not in original:
        with instructions.open('ab') as out:
            out.write((b'\n\n' if original else b'') + entry.encode() + b'\n')

if __name__ == '__main__':
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        raise SystemExit('Usage: python3 sync.py PROJECT_ROOT')
    sync(Path(sys.argv[1]).resolve())
