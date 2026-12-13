# Think for Limine

[RU](README.ru.md) · [Installation](#installation) · [Appearance](appearance.conf) · [Wallpaper](think.png)

A minimalist ThinkPad-inspired theme for the Limine bootloader with a black background, red accents and large, readable text.

[![Limine with a centered boot menu and the THINK wordmark in the lower right](preview.png)](preview.png)

I designed this layout for my ThinkPad T480s. The preview shows Limine 12.11.3 running in a UEFI virtual machine at 1920 × 1080. The boot entries and ten-second countdown belong to the demo configuration. The theme leaves your boot entries, snapshots, default selection and timeout alone.

## Installation

**Keep your existing limine.conf.** [appearance.conf](appearance.conf) contains only global display settings.

1. Locate your active Limine configuration and back it up. If your distribution generates it, identify the source of its global settings first.
2. Copy [think.png](think.png) to the root of the partition that contains the active configuration. For example, if that partition is mounted at `/boot`, use `/boot/think.png`. Back up any existing file with the same name.
3. Merge the settings from [appearance.conf](appearance.conf) above the first menu entry. Replace matching keys and any previous wallpaper lines. Keep unrelated options and the entire menu tree intact.
4. Review the diff before rebooting. If your setup uses configuration hash enrollment, follow your distribution’s enrollment procedure after editing or restoring the file.

The wallpaper uses Limine’s tiled mode to place the lettering near the bottom right at 1920 × 1080. Other resolutions can shift, crop or repeat it. The suffix after `#` in the wallpaper path is the image’s BLAKE2b checksum. Update it with `b2sum think.png` if you change the image.

To revert, restore the original settings and wallpaper. See the [Limine configuration reference](https://github.com/Limine-Bootloader/Limine/blob/v12.11.3/CONFIG.md) for path and display options.

## See also

**Solstice** · [Desktop](https://github.com/shadedfern/solstice-dots) · [Vesktop](https://github.com/shadedfern/solstice-vesktop) · [Telegram](https://github.com/shadedfern/solstice-telegram) · [Zen](https://github.com/shadedfern/solstice-zen) · [Editors](https://github.com/shadedfern/solstice-editors) · [Obsidian](https://github.com/shadedfern/solstice-obsidian) · **Think** · [Moonstice](https://github.com/shadedfern/moonstice-windots)
