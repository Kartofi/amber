# amber

Generate a color theme from an image and write it for waybar, rofi, swaync and hyprland.

## Install (Arch Linux)

From this folder:

```sh
makepkg -si
```

This builds and installs the `amber` package and its dependencies (`python`, `python-numpy`, `python-pillow`).

## Usage

```sh
amber /path/to/image.jpg
```

Colors are written to `~/.config/amber-colors/` (`colors.css`, `colors.rasi`, `colors.lua`).
