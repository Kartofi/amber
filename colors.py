from PIL import Image
import numpy as np
import colorsys

from color import Color
from formats import ColorsInfo

HUES = {
    "red": 0,
    "yellow": 60,
    "green": 120,
    "cyan": 180,
    "blue": 240,
    "magenta": 300,
}


def get_colors(path, theme=None) -> ColorsInfo:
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
    if theme is not None:
        dark = theme.lower() == "dark"

    # bg is the darkest (dark theme) or lightest (light theme) color
    bg_idx = int(lum.argmin() if dark else lum.argmax())

    # if the dark bg would be black, use the light theme instead
    if theme is None and dark and lum[bg_idx] < 0.05 and lum.max() > 0.5:
        dark = False
        bg_idx = int(lum.argmax())

    bg_color = Color(r[bg_idx], g[bg_idx], b[bg_idx])
    bg_lum = lum[bg_idx]

    if dark:
        # make the background darker so the dark theme actually stays dark
        scale = min(0.5, 0.08 / max(bg_lum, 1e-6))
        bg_color = Color(bg_color.r * scale, bg_color.g * scale, bg_color.b * scale)
    else:
        # lighten the background so the white theme actually stays light
        t = max(0.0, (0.85 - bg_lum) / max(1 - bg_lum, 1e-6))
        bg_color = Color(
            bg_color.r + (255 - bg_color.r) * t,
            bg_color.g + (255 - bg_color.g) * t,
            bg_color.b + (255 - bg_color.b) * t,
        )
    bg_lum = (0.299 * bg_color.r + 0.587 * bg_color.g + 0.114 * bg_color.b) / 255

    # accent must go past bg2 (the midpoint): brightest vivid color for
    # dark themes, darkest vivid color for light themes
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

    # build a readable 6-hue palette from the image, falling back to accent
    target_lum = (font_lum + bg_lum) / 2
    _, acc_s, _ = colorsys.rgb_to_hsv(
        accent_color.r / 255, accent_color.g / 255, accent_color.b / 255
    )
    hue_cands = []
    for i in range(len(codes)):
        h, s, v = colorsys.rgb_to_hsv(r[i] / 255, g[i] / 255, b[i] / 255)
        if s >= 0.25 and v >= 0.2:
            hue_cands.append((h * 360, s, v, i))

    def fit(c):
        l = (0.299 * c.r + 0.587 * c.g + 0.114 * c.b) / 255
        if dark and l < target_lum:
            t = (target_lum - l) / max(1 - l, 1e-6)
            return Color(
                c.r + (255 - c.r) * t,
                c.g + (255 - c.g) * t,
                c.b + (255 - c.b) * t,
            )
        if not dark and l > target_lum:
            t = target_lum / max(l, 1e-6)
            return Color(c.r * t, c.g * t, c.b * t)
        return c

    def mix(c, other, t):
        return Color(
            c.r + (other.r - c.r) * t,
            c.g + (other.g - c.g) * t,
            c.b + (other.b - c.b) * t,
        )

    palette = {}
    for name, hue in HUES.items():
        best_h = None
        best_score = None
        for ch, cs, cv, i in hue_cands:
            d = abs(ch - hue)
            d = min(d, 360 - d)
            if d > 45:
                continue
            score = d - 25 * cs - 10 * cv
            if best_score is None or score < best_score:
                best_score = score
                best_h = i
        if best_h is not None:
            base = Color(r[best_h], g[best_h], b[best_h])
        else:
            sat = acc_s if acc_s >= 0.3 else 0.65
            nr, ng, nb = colorsys.hsv_to_rgb(hue / 360, sat, 1.0)
            base = Color(nr * 255, ng * 255, nb * 255)
        base = fit(base)
        palette[name] = base
        palette["bright_" + name] = fit(mix(base, font_color, 0.3))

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
        palette=palette,
    )
