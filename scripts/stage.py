"""Prepare a new binary release locally. No network access or git changes."""
import argparse
from pathlib import Path
import hashlib
import re
import shutil
import tempfile

from verify import require, verify

parser = argparse.ArgumentParser()
parser.add_argument("version", help="new version, for example 0.9.2")
parser.add_argument("directory", type=Path, help="directory holding the four built packages")
parser.add_argument("notes", type=Path, help="bilingual release notes in Markdown")
args = parser.parse_args()
v = args.version
old = Path("VERSION").read_text().strip()
require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", v), "Expected X.Y.Z")
require(tuple(map(int, v.split("."))) > tuple(map(int, old.split("."))), "Choose a newer version")
target = Path("dist") / ("v" + v)
notes = Path("releases") / ("v" + v + ".md")
require(not target.exists() and not notes.exists(), "Version already staged")
body = args.notes.read_text(encoding="utf-8")
require(body.strip(), "Empty release notes")
docs = {p: p.read_text(encoding="utf-8") for p in [Path("README.md"), Path("README.zh-TW.md")]}
require(all("dist/v" + old + "/" in s for s in docs.values()), "Unexpected README version")
with tempfile.TemporaryDirectory(dir="dist") as tmp:
    sums = []
    for a, b in [("x86_64", "amd64"), ("aarch64", "arm64")]:
        for n in [f"glimtop-{v}-linux-{a}.tar.gz", f"glimtop_{v}_{b}.deb"]:
            p = Path(tmp) / n
            shutil.copyfile(args.directory / n, p)
            sums.append(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + n + "\n")
    (Path(tmp) / "SHA256SUMS").write_text("".join(sorted(sums)), encoding="ascii")
    verify(Path(tmp), v)
    shutil.copytree(tmp, target)
notes.write_text(body, encoding="utf-8")
for p, s in docs.items():
    p.write_text(s.replace(old, v), encoding="utf-8")
Path("VERSION").write_text(v + "\n")
print(f"Staged v{v}. Review git diff and run python3 scripts/verify.py v{v}.")
