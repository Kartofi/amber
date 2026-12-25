from PIL import Image
import numpy as np
import colorsys


class Color:
    def __init__(self, r, g, b):
        self.r = int(r)
        self.g = int(g)
        self.b = int(b)

    def to_hex(self):
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"

    def to_lua(self, name):
        return f'{name}="{self.to_hex()}"'

    def to_rasi(self, name):
        return f"{name}: {self.to_hex()};"

    def to_css(self, name):
        return f"@define-color {name} {self.to_hex()};"



class ColorsInfo:
    def __init__(
        self,
        accent_color: Color,
        font_color: Color,
        bg_color: Color,
        bg2_color: Color,
    ):
        self.accent = accent_color
        self.font_color = font_color
        self.bg_color = bg_color
        self.bg2_color = bg2_color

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


def get_colors(path) -> ColorsInfo:
    img = Image.open(path).convert("RGB")
    arr = np.asarray(img, dtype=np.uint32)

    packed = (arr[..., 0] << 16) | (arr[..., 1] << 8) | arr[..., 2]
    codes, counts = np.unique(packed.ravel(), return_counts=True)

    # drop JPEG noise
    mask = counts >= 10
    codes, counts = codes[mask], counts[mask]

    r = (codes >> 16) & 0xFF
    g = (codes >> 8) & 0xFF
    b = codes & 0xFF
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255

    # overall image brightness decides dark or light theme
    dark = np.average(lum, weights=counts) < 0.5

    # bg is the darkest (dark theme) or lightest (light theme) color
    bg_idx = int(lum.argmin() if dark else lum.argmax())

    # if the dark bg would be black, use the light theme instead
    if dark and lum[bg_idx] < 0.05 and lum.max() > 0.5:
        dark = False
        bg_idx = int(lum.argmax())

    bg_color = Color(r[bg_idx], g[bg_idx], b[bg_idx])

    # accent must go past bg2 (the midpoint): brightest vivid color for
    # dark themes, darkest vivid color for light themes
    bg_lum = lum[bg_idx]
    font_lum = 1.0 if dark else 0.0
    need = abs(font_lum - bg_lum) / 2
    best = None
    best_lum = 0.0
    for v_min in (0.45, 0.2):  # fall back to darker colors if needed
        for i in range(len(codes)):
            h, s, v = colorsys.rgb_to_hsv(r[i] / 255, g[i] / 255, b[i] / 255)
            if s < 0.3 or v < v_min:
                continue
            contrast = lum[i] - bg_lum if dark else bg_lum - lum[i]
            if contrast < need:
                continue
            if best is None or (lum[i] > best_lum if dark else lum[i] < best_lum):
                best = Color(r[i], g[i], b[i])
                best_lum = lum[i]
        if best is not None:
            break

    # font is the opposite of bg; accent falls back to font if no vivid color
    font_color = Color(255, 255, 255) if dark else Color(0, 0, 0)
    accent_color = best if best is not None else font_color
    # bg2 sits halfway between bg and font
    bg2_color = Color(
        (bg_color.r + font_color.r) // 2,
        (bg_color.g + font_color.g) // 2,
        (bg_color.b + font_color.b) // 2,
    )

    return ColorsInfo(
        accent_color=accent_color,
        font_color=font_color,
        bg_color=bg_color,
        bg2_color=bg2_color,
    )
