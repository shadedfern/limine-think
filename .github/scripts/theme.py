"""Validate the visual-only preset before bundling it."""

from hashlib import blake2b, sha256
from pathlib import Path
from subprocess import check_output
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

options = {}
for line in Path("appearance.conf").read_text().splitlines():
    if not line.strip() or line.lstrip().startswith("#"):
        continue
    key, value = map(str.strip, line.split(":", 1))
    if key in options or not (
        key.startswith(("interface_", "term_"))
        or key in {"wallpaper", "wallpaper_style", "backdrop"}
    ):
        raise ValueError(key)
    options[key] = value
digest = blake2b(Path("think.png").read_bytes()).hexdigest()
if options["wallpaper"] != "boot():/think.png#" + digest:
    raise ValueError("Wallpaper hash mismatch")
files = [
    "think.png",
    "preview.png",
    "appearance.conf",
    "README.md",
    "README.ru.md",
    "AGENTS.md",
]
data = {p: Path(p).read_bytes() for p in files}
for p in files[:2]:
    if not data[p].startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(p)
for doc in files[3:5]:
    for p in files[:3]:
        if f"]({p})" not in data[doc].decode():
            raise ValueError(f"{doc}: missing {p}")
data["REVISION"] = check_output(["git", "rev-parse", "HEAD"]).strip() + b"\n"
data["SHA256SUMS"] = "".join(
    f"{sha256(b).hexdigest()}  {n}\n" for n, b in sorted(data.items())
).encode()
target = Path("dist/limine-think.zip")
target.parent.mkdir(exist_ok=True)
with ZipFile(target, "w") as archive:
    for name, content in data.items():
        archive.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
(target.parent / "SHA256SUMS").write_bytes(
    f"{sha256(target.read_bytes()).hexdigest()}  {target.name}\n".encode()
)
