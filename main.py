import sys

import colors
import files

path_img = sys.argv[1]

if len(sys.argv) >= 3:
    files.set_colors_path(sys.argv[2])


files.ensure_dir()

colors_info = colors.get_colors(path_img)

# Lua
files.save_file("colors.lua", colors_info.to_lua())
files.save_file("colors.rasi", colors_info.to_rasi())
files.save_file("colors.css", colors_info.to_css())
print("Saved!")
