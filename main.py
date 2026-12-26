import sys

import colors
import files

path_img = sys.argv[1]
theme = None

for arg in sys.argv[2:]:
    option = arg.lower().lstrip("-")
    if option in ("dark", "white", "light"):
        theme = option
    else:
        files.set_colors_path(arg)

files.ensure_dir()

colors_info = colors.get_colors(path_img, theme)

files.save_file("colors.lua", colors_info.to_lua())
files.save_file("colors.rasi", colors_info.to_rasi())
files.save_file("colors.css", colors_info.to_css())
files.save_file("colors.conf", colors_info.to_kitty())
files.save_file("colors.toml", colors_info.to_yazi())

print("Saved!")
