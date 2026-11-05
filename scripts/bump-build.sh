#!/bin/sh
# Bump the local test number: MAJOR.MINOR.BUILD → BUILD + 1.
# The first two numbers stay unchanged.
# Called once each time caldbg-tsc-ag runs.
# Packaging uses Cursor /build and does not call this script.
# Release bumps go through /upgrade-version and keep this number.
set -eu
root="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
exec python3 - "$root" << 'PY'
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
init_path = root / '__init__.py'
src = init_path.read_text(encoding='utf-8')
match = re.search(
    r'PLUGIN_VERSION_TUPLE = \(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)',
    src,
)
if match is None:
    sys.exit('PLUGIN_VERSION_TUPLE not found in __init__.py')
major, minor, build = (int(part) for part in match.groups())
build += 1
new = '%d.%d.%d' % (major, minor, build)
updated, count = re.subn(
    r'PLUGIN_VERSION_TUPLE = \(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\)',
    'PLUGIN_VERSION_TUPLE = (%d, %d, %d)' % (major, minor, build),
    src,
    count=1,
)
updated, ver_count = re.subn(
    r"PLUGIN_VERSION = '\d+\.\d+\.\d+'",
    "PLUGIN_VERSION = '%s'" % new,
    updated,
    count=1,
)
if count != 1 or ver_count != 1:
    sys.exit('PLUGIN_VERSION_TUPLE or PLUGIN_VERSION not found in __init__.py')
init_path.write_text(updated, encoding='utf-8')

readme_edits = (
    (root / 'README.md', r'\*\*Current version: \d+\.\d+\.\d+\*\*', '**Current version: %s**' % new),
    (root / 'README.zh-CN.md', r'\*\*当前版本：\d+\.\d+\.\d+\*\*', '**当前版本：%s**' % new),
    (root / 'README.zh-TW.md', r'\*\*目前版本：\d+\.\d+\.\d+\*\*', '**目前版本：%s**' % new),
)
for path, pattern, replacement in readme_edits:
    text = path.read_text(encoding='utf-8')
    text, n = re.subn(pattern, replacement, text, count=1)
    if n != 1:
        sys.exit('version banner not found in %s' % path.name)
    path.write_text(text, encoding='utf-8')
print(new)
PY
