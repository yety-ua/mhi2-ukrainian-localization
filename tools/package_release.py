#!/usr/bin/env python3
"""Validate the reviewed SD overlay and create a fresh release ZIP.

Usage: python3 tools/package_release.py
Output: dist/mhi2-ukrainian-localization-k3344-k3346-v1.1.3-rc.6.zip
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CARD = ROOT / 'sd-card'
PACKAGE = CARD / 'mod' / 'uk-localization'


def validated_sources():
    metadata = json.loads((PACKAGE / 'package.json').read_text())
    result = {}
    lines = (PACKAGE / 'SHA1SUMS').read_text().splitlines()
    if len(lines) != 16:
        raise ValueError('Incomplete manifest')
    seen = set()
    for line in lines:
        expected, name = line.split()
        path = Path(name)
        if path.is_absolute() or '..' in path.parts or name in seen:
            raise ValueError('Unsafe or duplicate manifest path')
        seen.add(name)
        data = (PACKAGE / path).read_bytes()
        if hashlib.sha1(data).hexdigest() != expected or hashlib.sha256(data).hexdigest() != metadata['sha256'][name]:
            raise ValueError('Unreviewed package change: ' + name)
        if name.endswith(('.zip', '.jar')):
            with zipfile.ZipFile(PACKAGE / path) as archive:
                if archive.testzip() or len(set(archive.namelist())) != len(archive.namelist()):
                    raise ValueError('Invalid archive: ' + name)
        if name.endswith(('.sh', '.awk')) and (b'\r' in data or data.startswith(b'\xef\xbb\xbf')):
            raise ValueError('LF/no BOM required: ' + name)
        result[name] = data
    if seen != set(metadata['sha256']):
        raise ValueError('Manifest and SHA-256 metadata disagree')
    if (PACKAGE / 'ACTION.txt').read_bytes() != b'CHECK\n':
        raise ValueError('Release action must be CHECK')
    for name in ('mod/custom.sh', 'mod/command.sh'):
        wrapper = (CARD / name).read_bytes()
        if b'\r' in wrapper or wrapper.startswith(b'\xef\xbb\xbf'):
            raise ValueError('Wrapper requires LF/no BOM: ' + name)
    return result


RELEASE_PATHS = ('sd-card', 'README.md', 'docs')


def release_files(root=ROOT, *, preview=False):
    """Use HEAD paths only. Local previews may include edits to those paths."""
    def git(*args):
        return subprocess.run(['git', '-C', str(root), *args], check=True, capture_output=True).stdout
    if not preview and git('status', '--porcelain', '--untracked-files=no', '--', *RELEASE_PATHS).strip():
        raise ValueError('Uncommitted changes in release files; commit them first')
    names = [n for n in git('ls-tree', '-r', '--name-only', '-z', 'HEAD', '--', *RELEASE_PATHS).decode().split('\0') if n]
    if 'README.md' not in names:
        raise ValueError('README.md is not committed')
    return sorted(names)


def build(output, *, preview=False):
    if preview and not output.name.endswith('.preview.zip'):
        raise ValueError('Local previews require a .preview.zip filename')
    names = release_files(preview=preview)
    sources = validated_sources()
    required = {'mod/uk-localization/' + name for name in sources}
    required.update({'mod/custom.sh', 'mod/command.sh', 'mod/uk-localization/ACTION.txt',
                     'mod/uk-localization/package.json', 'mod/uk-localization/SHA1SUMS'})
    files = {}
    for name in names:
        parts = Path(name).parts
        if any(part in {'logs', 'backups', '__pycache__', '.DS_Store'} for part in parts):
            continue
        source = ROOT / name
        if source.is_symlink() or not source.is_file() or source.resolve() != source:
            raise ValueError('Unsafe release source: ' + name)
        dest = Path(*parts[1:]).as_posix() if parts[0] == 'sd-card' else name
        if dest in files or (parts[0] == 'sd-card' and dest not in required):
            raise ValueError('Unexpected package file: ' + name)
        files[dest] = source
    if not required.issubset(files):
        raise ValueError('Required SD files missing from HEAD')
    if output.exists() or output.with_name(output.name + '.sha256').exists():
        raise ValueError('Output exists; use --output with a fresh filename')
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED) as archive:
        for dest, source in files.items():
            archive.write(source, dest)
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() or archive.read('mod/uk-localization/ACTION.txt') != b'CHECK\n':
            raise ValueError('Release ZIP CRC or default action failed')
        for name, data in sources.items():
            if archive.read('mod/uk-localization/' + name) != data:
                raise ValueError('Package changed during build: ' + name)
    checksum = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_name(output.name + '.sha256').write_text(checksum + '  ' + output.name + '\n', encoding='ascii')
    print(output)
    print('SHA-256: ' + checksum)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'dist/mhi2-ukrainian-localization-k3344-k3346-v1.1.3-rc.6.zip')
    parser.add_argument('--preview', action='store_true', help='Local .preview.zip from edited HEAD paths')
    args = parser.parse_args()
    build(args.output.resolve(), preview=args.preview)
