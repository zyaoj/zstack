"""Raise the minor version in both plugin.json files. CI runs this after each merge to main.

Run from anywhere: python3 scripts/bump.py [repo-root]
"""

import json
import re
import sys
from pathlib import Path

MANIFESTS = (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json")


def next_version(version):
    major, minor, _ = (int(part) for part in version.split("."))
    return f"{major}.{minor + 1}.0"


def bump(root):
    new = next_version(json.loads((root / MANIFESTS[0]).read_text())["version"])
    for rel in MANIFESTS:
        path = root / rel
        path.write_text(re.sub(r'("version":\s*")[^"]*(")', rf"\g<1>{new}\g<2>", path.read_text(), count=1))
    return new


if __name__ == "__main__":
    print(bump(Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)))
