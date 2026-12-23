"""Build and read back only the addon files, preserving existing music bytes."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

root = Path(__file__).resolve().parents[1]
toc = (root / "500miles.toc").read_text()
version = re.search(r"^## Version: ([0-9]+\.[0-9]+\.[0-9]+)$", toc, re.M).group(1)
interfaces = set(map(int, re.search(r"^## Interface: (.+)$", toc, re.M).group(1).split(",")))
targets = json.loads((root / ".github/wow-targets.json").read_text())
assert interfaces == {target["interface"] for target in targets}, "TOC must cover every reviewed live client"
assert [line.strip() for line in toc.splitlines() if line.strip() and not line.startswith("#")] == ["500miles.lua"]
files = ["500miles.toc", "500miles.lua", "icon.tga", "music1.mp3", "music2.mp3", "music3.mp3", "README.MD", "COMPATIBILITY.md"]
contents = {name: (root / name).read_bytes() for name in files}
for name in files:
    if not name.endswith((".mp3", ".tga")):
        contents[name] = contents[name].replace(b"\r\n", b"\n")
dist = root / "dist"
dist.mkdir(exist_ok=True)
archive = dist / f"500miles-{version}.zip"
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as package:
    for name in files:
        data = contents[name]
        assert data, f"Empty distribution file: {name}"
        info = zipfile.ZipInfo("500miles/" + name, (2026, 1, 1, 0, 0, 0))
        info.create_system = 3
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        package.writestr(info, data)
with zipfile.ZipFile(archive) as package:
    assert package.testzip() is None
    assert package.namelist() == ["500miles/" + name for name in files]
    for name in files:
        assert package.read("500miles/" + name) == contents[name], f"Changed bytes: {name}"
# Addon managers such as WowUp read from this file which game versions the ZIP is for.
flavors = {1: "classic", 2: "bcc", 3: "wrath", 4: "cata", 5: "mists"}
metadata = [{"flavor": flavors.get(i // 10000, "mainline"), "interface": i} for i in sorted(interfaces)]
release = {"releases": [{"name": "500miles", "version": version, "filename": archive.name, "nolib": False, "metadata": metadata}]}
(dist / "release.json").write_text(json.dumps(release, indent=2) + "\n")
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(dist / (archive.name + ".sha256")).write_text(digest + "  " + archive.name + "\n")
print(f"PASS: {archive.name}, {len(files)} files, {archive.stat().st_size} bytes, SHA256 {digest}")
