"""Check the public distribution before creating a GitHub release."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import tarfile


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def verify(directory, version):
    require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version), "Expected X.Y.Z")
    root = f"glimtop-{version}"
    arches = {"x86_64": "amd64", "aarch64": "arm64"}
    names = {f"{root}-linux-{a}.tar.gz" for a in arches}
    names.update(f"glimtop_{version}_{a}.deb" for a in arches.values())
    require(not directory.is_symlink(), "Unexpected directory link")
    entries = list(directory.iterdir())
    require({p.name for p in entries} == names | {"SHA256SUMS"}, "Unexpected or missing assets")
    require(all(not p.is_symlink() and p.is_file() for p in entries), "Invalid asset type")
    lines = (directory / "SHA256SUMS").read_text().splitlines()
    expected = [hashlib.sha256((directory / n).read_bytes()).hexdigest() + "  " + n for n in names]
    require(sorted(lines) == sorted(expected), "Checksum mismatch")
    for arch, deb in arches.items():
        filename = directory / f"glimtop_{version}_{deb}.deb"
        for field, value in [("Package", "glimtop"), ("Architecture", deb), ("Version", version)]:
            actual = subprocess.check_output(["dpkg-deb", "-f", filename, field], text=True).strip()
            require(value == actual, f"{filename} has invalid {field}")
        data = subprocess.check_output(["dpkg-deb", "--fsys-tarfile", filename])
        from io import BytesIO
        with tarfile.open(fileobj=BytesIO(data)) as package:
            exe = package.extractfile("./usr/bin/glimtop").read()
        require(exe[:6] == b"\x7fELF\x02\x01" and int.from_bytes(exe[18:20],"little") ==
                {"amd64": 62, "arm64": 183}[deb], "Incorrect ELF architecture")
        with tarfile.open(directory / f"{root}-linux-{arch}.tar.gz") as bundle:
            member = bundle.getmember(f"{root}/glimtop")
            require(member.isfile() and member.mode & 0o111, "Missing executable")
            require(bundle.extractfile(member).read() == exe, "Binary mismatch")
            alias = bundle.getmember(f"{root}/gtop")
            require(alias.issym() and alias.linkname == "glimtop", "Invalid gtop link")
        print(f"Verified {arch} and {deb}")


if __name__ == "__main__":
    version = Path("VERSION").read_text().strip()
    require(len(sys.argv) == 2 and sys.argv[1] == "v" + version, "Tag must match VERSION")
    verify(Path("dist") / sys.argv[1], version)
    notes = Path("releases") / (sys.argv[1] + ".md")
    require(notes.is_file() and notes.read_text().strip(), "Missing release notes")
    for name in ["README.md", "README.zh-TW.md"]:
        text = Path(name).read_text()
        require(f"dist/v{version}/" in text, "Update download links in " + name)
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if not link.startswith(("https://", "#")):
                require(Path(link).is_file(), f"Broken link: {link}")
