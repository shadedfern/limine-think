# Think for Limine

[RU](README.ru.md) · [Installation](#installation) · [Verification](#verification-and-rollback) · [Development](#development)

A minimalist ThinkPad-inspired theme for the Limine bootloader with a black background, red accents and large, readable text.

First run `b2sum think.png` in the project directory. Compare the digest with the value after `#` in the `wallpaper` line of [appearance.conf](appearance.conf).

[![Limine with a centered boot menu and the THINK wordmark in the lower right](preview.png)](preview.png)

## Design

I designed this layout for my ThinkPad T480s. The preview shows Limine 12.11.3 running in a UEFI virtual machine at 1920 × 1080. The boot entries and ten-second countdown belong to the demo configuration. The theme leaves your boot entries, snapshots, default selection and timeout alone.

## Components

| File | Purpose |
| --- | --- |
| [appearance.conf](appearance.conf) | Global Limine settings for 1920 × 1080, 2×2 font scaling, 80-pixel margins and visible help |
| [think.png](think.png) | Boot menu wallpaper with the THINK wordmark |
| [preview.png](preview.png) | Reference image for visual comparison |

## Installation

**Keep your existing limine.conf.** [appearance.conf](appearance.conf) contains only global display settings.

1. Locate your active Limine configuration and back it up. If your distribution generates it, identify the source of its global settings first.
2. Copy [think.png](think.png) to the root of the partition that contains the active configuration. For example, if that partition is mounted at `/boot`, use `/boot/think.png`. Back up any existing file with the same name.
3. Merge the settings from [appearance.conf](appearance.conf) above the first menu entry. Replace matching keys and any previous wallpaper lines. Keep unrelated options and the entire menu tree intact.
4. Review the diff before rebooting. If your setup uses configuration hash enrollment, follow your distribution’s enrollment procedure after editing or restoring the file.

## Verification and rollback

Before rebooting, check that boot entries, kernel arguments and snapshot submenus are intact. At first startup, check both selected and unselected text.

The wallpaper uses Limine’s tiled mode to place the lettering near the bottom right at 1920 × 1080. Other resolutions can shift, crop or repeat it. The suffix after `#` in the wallpaper path is the image’s BLAKE2b checksum. Update it with `b2sum think.png` if you change the image.

To revert, restore the original settings and wallpaper. See the [Limine configuration reference](https://github.com/Limine-Bootloader/Limine/blob/v12.11.3/CONFIG.md) for path and display options.

## Development

After editing the wallpaper, update its digest and run the [asset checks](AGENTS.md#verification). Test rendering in a disposable UEFI virtual machine. Include the Limine version, resolution and results for long menu entries in your report.

## Releases

[GitHub Actions](https://github.com/shadedfern/limine-think/blob/main/.github/workflows/theme.yml) checks the global options, digest and images, then builds `limine-think.zip` and `SHA256SUMS`. Pushes and manual runs on main stage a draft. Check the menu in UEFI and verify provenance before publishing.

```sh
gh attestation verify limine-think.zip --repo shadedfern/limine-think --signer-workflow shadedfern/limine-think/.github/workflows/theme.yml --source-ref refs/heads/main
```

## See also

[Solstice](https://github.com/shadedfern/solstice-dots) · **Think** · [Moonstice](https://github.com/shadedfern/moonstice-windots)
