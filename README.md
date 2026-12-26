# amber

Generate a color theme from an image and write it for waybar, rofi, swaync, hyprland, kitty and yazi.

## Install (Arch Linux)

From this folder:

```sh
makepkg -si
```

This builds and installs the `amber` package and its dependencies (`python`, `python-numpy`, `python-pillow`).

## Usage

```sh
amber /path/to/image.jpg [white|dark]
```

The `white` (alias `light`) or `dark` argument forces the theme. Without it the image brightness decides.

Colors are written to `~/.config/amber-colors/`:

- `colors.css` — waybar, swaync
- `colors.rasi` — rofi
- `colors.lua` — hyprland
- `colors.conf` — kitty (`include ~/.config/amber-colors/colors.conf` in `kitty.conf`, or symlink `~/.config/kitty/current-theme.conf` to it)
- `colors.toml` — yazi (symlink `~/.config/yazi/theme.toml` to it)

Kitty and yazi also get a 6-hue palette (red, green, yellow, blue, magenta, cyan plus bright variants) extracted from the image and adjusted for contrast against the background.
