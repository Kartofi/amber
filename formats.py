from string import Template

from color import Color


class ColorsInfo:
    def __init__(
        self,
        accent_color: Color,
        font_color: Color,
        bg_color: Color,
        bg2_color: Color,
        palette=None,
    ):
        self.accent = accent_color
        self.font_color = font_color
        self.bg_color = bg_color
        self.bg2_color = bg2_color
        self.palette = palette or {}

    def _tmpl_colors(self):
        colors = {
            "accent": self.accent.to_hex(),
            "font": self.font_color.to_hex(),
            "bg": self.bg_color.to_hex(),
            "bg2": self.bg2_color.to_hex(),
        }
        for name in ("red", "green", "yellow", "blue", "magenta", "cyan"):
            c = self.palette.get(name, self.accent)
            colors[name] = c.to_hex()
            colors["bright_" + name] = self.palette.get("bright_" + name, c).to_hex()
        return colors

    def to_lua(self):
        return "\n".join(
            [
                self.accent.to_lua("accent_color"),
                self.font_color.to_lua("font_color"),
                self.bg_color.to_lua("bg_color"),
                self.bg2_color.to_lua("bg2_color"),
            ]
        )

    def to_rasi(self):
        return f"""* {{
    {self.accent.to_rasi("accent-color")}
    {self.font_color.to_rasi("font-color")}
    {self.bg_color.to_rasi("bg-color")}
    {self.bg2_color.to_rasi("bg2-color")}
}}"""

    def to_css(self):
        return "\n".join(
            [
                self.accent.to_css("accent_color"),
                self.font_color.to_css("font_color"),
                self.bg_color.to_css("bg_color"),
                self.bg2_color.to_css("bg2_color"),
            ]
        )

    def to_kitty(self):
        return Template(
            """background $bg
foreground $font
selection_foreground $font
selection_background $bg2
cursor $accent
cursor_text_color $bg
url_color $cyan
active_border_color $accent
inactive_border_color $bg2
bell_border_color $yellow
active_tab_foreground $bg
active_tab_background $accent
inactive_tab_foreground $font
inactive_tab_background $bg2
tab_bar_background $bg2
color0 $bg
color1 $red
color2 $green
color3 $yellow
color4 $blue
color5 $magenta
color6 $cyan
color7 $font
color8 $bg2
color9 $bright_red
color10 $bright_green
color11 $bright_yellow
color12 $bright_blue
color13 $bright_magenta
color14 $bright_cyan
color15 $font
"""
        ).substitute(self._tmpl_colors())

    def to_yazi(self):
        return Template(
            """[mgr]
cwd = { fg = "$blue" }
hovered = { fg = "$bg", bg = "$accent" }
preview_hovered = { underline = true }
find_keyword = { fg = "$yellow", bold = true }
find_position = { fg = "$yellow", bold = true }
symlink_target = { italic = true }
marker_copied = { fg = "$bg", bg = "$green" }
marker_cut = { fg = "$bg", bg = "$red" }
marker_marked = { fg = "$bg", bg = "$blue" }
marker_selected = { fg = "$bg", bg = "$accent" }
count_copied = { fg = "$bg", bg = "$green" }
count_cut = { fg = "$bg", bg = "$red" }
count_selected = { fg = "$bg", bg = "$accent" }
border_symbol = " "
border_style = { fg = "$bg2" }

[tabs]
active = { fg = "$bg", bg = "$accent", bold = true }
inactive = { fg = "$font", bg = "$bg2" }

[mode]
normal_main = { fg = "$bg", bg = "$accent", bold = true }
normal_alt = { fg = "$cyan", bg = "$bg2", bold = true }
select_main = { fg = "$bg", bg = "$blue", bold = true }
select_alt = { fg = "$bg", bg = "$blue", bold = true }
unset_main = { fg = "$bg", bg = "$red", bold = true }
unset_alt = { fg = "$bg", bg = "$red", bold = true }

[status]
overall = {}
progress_label = { fg = "$bg", bold = true }
progress_normal = { fg = "$accent", bg = "$bg" }
progress_error = { fg = "$red", bg = "$bg" }
perm_type = { fg = "$font" }
perm_write = { fg = "$red" }
perm_exec = { fg = "$green" }
perm_read = { fg = "$blue" }
perm_sep = { fg = "$bg2" }

[select]
border = { fg = "$accent" }
active = { fg = "$accent", bold = true }
inactive = { fg = "$bg2", bg = "$bg" }

[input]
border = { fg = "$accent" }
value = { fg = "$font" }

[cmp]
border = { fg = "$accent", bg = "$bg" }
active = { fg = "$accent", bold = true }
inactive = { fg = "$font" }

[tasks]
border = { fg = "$accent" }
title = { fg = "$font" }
hovered = { fg = "$accent", underline = true }

[which]
mask = { bg = "$bg" }
cand = { fg = "$accent" }
rest = { fg = "$font" }
desc = { fg = "$bg2" }
separator = " ⯈ "
separator_style = { fg = "$bg2" }

[help]
on = { fg = "$accent" }
run = { fg = "$green" }
footer = { fg = "$bg", bg = "$bg2" }

[notify]
title_info = { fg = "$green" }
title_warn = { fg = "$yellow" }
title_error = { fg = "$red" }

[filetype]
rules = [
    { url = "*/", fg = "$blue" },
    { url = "*", is = "exec", fg = "$green" },
    { mime = "image/*", fg = "$magenta" },
    { mime = "{audio,video}/*", fg = "$cyan" },
    { mime = "application/{,g}zip", fg = "$red" },
    { mime = "application/x-{tar,bzip*,7z-compressed,xz,rar}", fg = "$red" },
    { mime = "application/{pdf,doc,rtf,vnd.*}", fg = "$blue" },
    { mime = "application/{x-shellscript,x-python,x-ruby,x-javascript}", fg = "$yellow" },
    { mime = "text/x-{c,c++}", fg = "$yellow" },
    { url = "*.json", fg = "$green" },
    { url = "*.yml", fg = "$cyan" },
    { url = "*.toml", fg = "$magenta" },
    { url = "*", is = "orphan", bg = "$bg" },
    { url = "*", is = "dummy", bg = "$bg" },
]
"""
        ).substitute(self._tmpl_colors())
