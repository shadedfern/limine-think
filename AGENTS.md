# Think for Limine

Think is a visual theme for the Limine boot menu. Run checks from the repository root. Start with [the installation instructions](README.md#installation) and inspect `git status --short` before editing.

## Scope

- Keep [appearance.conf](appearance.conf) limited to global display options. Leave boot entries, kernel arguments, snapshots, timeouts, default selection and security settings to the user.
- Work inside the checkout. Use a disposable UEFI virtual machine for boot tests. Only modify a live boot partition when the user explicitly requests installation.
- Preserve unrelated edits. Keep commits local unless publication is requested. Use a single Conventional Commits subject without a body.

## Theme changes

- [think.png](think.png) is the original wallpaper. Its dimensions and tiled placement put the wordmark near the lower right at 1920 × 1080. Check that long entries and help text remain readable.
- If the image changes, run `b2sum think.png` and update the digest after `#` in the wallpaper directive. Keep the path in sync with both installation guides.
- [preview.png](preview.png) is a real menu capture. For visual changes, use sample entries in a VM, check both selection states and expand the snapshots submenu. Keep personal identifiers, disk UUIDs and host boot configurations out of the repository.
- Keep [README.md](README.md) and [README.ru.md](README.ru.md) aligned. Document the Limine version and resolution actually tested.

## Verification

Run the following checks with Python 3 and Git. The script checks the theme boundaries, asset references and wallpaper digest. A VM boot is still needed to verify rendering.

```sh
python3 - <<'PY'
from hashlib import blake2b
from pathlib import Path

options = {}
for line in Path("appearance.conf").read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    key, value = map(str.strip, line.split(":", 1))
    assert key.startswith(("interface_", "term_")) or key in {"wallpaper", "wallpaper_style", "backdrop"}, key
    assert key not in options, key
    options[key] = value

digest = blake2b(Path("think.png").read_bytes()).hexdigest()
assert options["wallpaper"] == "boot():/think.png#" + digest
for filename in ("think.png", "preview.png"):
    assert Path(filename).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), filename
for doc in ("README.md", "README.ru.md"):
    text = Path(doc).read_text()
    for asset in ("appearance.conf", "think.png", "preview.png"):
        assert f"]({asset})" in text, (doc, asset)
PY
git diff --check
git diff --cached --check
```

Report what changed, which checks ran and any unverified display modes. Distinguish VM results from physical hardware tests.
