"""Generate the raster brand assets used by the blog.

Run with a Python environment that has Pillow installed:
    python scripts/generate-assets.py
Fonts are loaded from the Windows font directory when available and fall back
to Pillow's default fonts elsewhere.
"""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
FONTS = Path("C:/Windows/Fonts")


def font(name: str, size: int, fallback: str | None = None) -> ImageFont.FreeTypeFont:
    candidates = [FONTS / name]
    if fallback:
        candidates.append(FONTS / fallback)
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size)


def radial_glow(size: tuple[int, int], color: tuple[int, int, int], alpha: int, cx: float, cy: float, rx: float, ry: float) -> Image.Image:
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.ellipse(
        (cx - rx, cy - ry, cx + rx, cy + ry),
        fill=(color[0], color[1], color[2], alpha),
    )
    return layer.filter(ImageFilter.GaussianBlur(150))


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius=radius, fill=255)
    return mask


def make_icon(size: int, out: Path) -> None:
    scale = 4
    canvas = Image.new("RGBA", (size * scale, size * scale), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    s = size * scale
    draw.rounded_rectangle((0, 0, s - 1, s - 1), radius=int(s * 0.22), fill="#0d0d0d")

    # Letter H, italicised with a small shear.
    hw = int(s * 0.085)
    hh = int(s * 0.47)
    left = int(s * 0.29)
    top = int(s * 0.265)
    gap = int(s * 0.23)
    for dx in (0, gap):
        draw.rounded_rectangle((left + dx, top, left + dx + hw, top + hh), radius=hw // 2, fill="#ffffff")
    bar_y = top + int(hh * 0.41)
    draw.rounded_rectangle((left + int(hw * 0.45), bar_y, left + gap + int(hw * 0.55), bar_y + hw), radius=hw // 2, fill="#ffffff")

    r = int(s * 0.077)
    dot_x, dot_y = int(s * 0.735), int(s * 0.24)
    dot = Image.new("RGBA", (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0))
    ImageDraw.Draw(dot).ellipse((4, 4, r * 2 + 4, r * 2 + 4), fill="#ee6a5b")
    canvas.alpha_composite(dot, (dot_x - r, dot_y - r))

    canvas.resize((size, size), Image.LANCZOS).save(out)


def make_og(out: Path) -> None:
    W, H = 1200, 630
    base = Image.new("RGB", (W, H), "#fbfaf8")
    base = Image.alpha_composite(
        base.convert("RGBA"),
        radial_glow((W, H), (255, 183, 168), 175, 1010, 125, 430, 330),
    )
    base = Image.alpha_composite(
        base,
        radial_glow((W, H), (255, 221, 198), 150, 760, 560, 360, 250),
    )
    img = base.convert("RGB")
    draw = ImageDraw.Draw(img)

    ink = "#0d0d0d"
    muted = "#716a65"
    coral = "#ee6a5b"

    # Top-left badge
    badge_font = font("msyh.ttc", 23, "segoeui.ttf")
    label = "DB·Hand 的个人博客"
    tw = draw.textlength(label, font=badge_font)
    x0, y0 = 78, 72
    draw.rounded_rectangle((x0, y0, x0 + tw + 60, y0 + 50), radius=25, fill="#f1ece7")
    draw.ellipse((x0 + 20, y0 + 20, x0 + 30, y0 + 30), fill=ink)
    draw.text((x0 + 42, y0 + 11), label, font=badge_font, fill="#2d2926")

    # Headline
    title_font = font("msyhbd.ttc", 84, "segoeuib.ttf")
    serif_font = font("simsun.ttc", 100, "georgiai.ttf")
    draw.text((74, 178), "把想法，慢慢写成", font=title_font, fill=ink)
    draw.text((70, 292), "自己的样子。", font=serif_font, fill="#514b47")

    # Supporting copy
    copy_font = font("msyh.ttc", 27, "segoeui.ttf")
    draw.text((78, 444), "关于学习、自由职业与日常思考的双语手记。", font=copy_font, fill=muted)
    small = font("msyh.ttc", 21, "segoeui.ttf")
    draw.text((80, 548), "DB·Hand  /  Notes on learning, work & everyday life", font=small, fill="#9a928c")

    # Portrait card
    card_w, card_h = 338, 438
    card_x, card_y = 790, 92
    card = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    card_draw = ImageDraw.Draw(card)
    for i in range(card_h):
        t = i / max(card_h - 1, 1)
        r = int(255 + (255 - 255) * t)
        g = int(250 + (200 - 250) * t)
        b = int(246 + (188 - 246) * t)
        card_draw.line((0, i, card_w, i), fill=(r, g, b, 255))
    card.putalpha(rounded_mask((card_w, card_h), 36))
    img.paste(card, (card_x, card_y), card)

    card_draw = ImageDraw.Draw(img)
    small_caps = font("segoeuib.ttf", 14)
    card_draw.text((card_x + 28, card_y + 28), "DB·HAND", font=small_caps, fill="#7a5548")
    avatar_path = PUBLIC / "images" / "db-hand-avatar.jpg"
    avatar = Image.open(avatar_path).convert("RGB").resize((228, 228), Image.LANCZOS)
    mask = Image.new("L", (228, 228), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 227, 227), fill=255)
    av_x = card_x + (card_w - 228) // 2
    av_y = card_y + 78
    # White rim
    card_draw.ellipse((av_x - 9, av_y - 9, av_x + 228 + 9, av_y + 228 + 9), fill="#fffaf5")
    img.paste(avatar, (av_x, av_y), mask)

    caption = font("georgiai.ttf", 43)
    card_draw.text((card_x + 30, card_y + 334), "two hands,", font=caption, fill="#3f2a22")
    cap_small = font("seguisb.ttf", 14)
    card_draw.text((card_x + 32, card_y + 392), "STILL LEARNING.", font=cap_small, fill="#8a5c4d")

    # Seal on top of the card
    seal_r = 47
    seal_cx, seal_cy = card_x + card_w - 30, card_y + 22
    card_draw.ellipse((seal_cx - seal_r, seal_cy - seal_r, seal_cx + seal_r, seal_cy + seal_r), fill=ink)
    seal_font = font("msyh.ttc", 15, "segoeui.ttf")
    for i, line in enumerate(("正在学习", "编程")):
        lw = card_draw.textlength(line, font=seal_font)
        card_draw.text((seal_cx - lw / 2, seal_cy - 21 + i * 22), line, font=seal_font, fill="#ffffff")

    draw = ImageDraw.Draw(img)
    draw.line((78, 592, 1122, 592), fill=(13, 13, 13, 22), width=1)
    draw.ellipse((78, 607, 86, 615), fill=coral)
    draw.text((96, 599), "Personal blog · Astro · GitHub · Vercel", font=font("seguisb.ttf", 14), fill="#9a928c")

    img.save(out, "PNG", optimize=True)


def main() -> None:
    PUBLIC.mkdir(exist_ok=True)
    make_icon(192, PUBLIC / "icon-192.png")
    make_icon(512, PUBLIC / "icon-512.png")
    Image.open(PUBLIC / "icon-512.png").save(
        PUBLIC / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48), (64, 64)],
    )
    make_og(PUBLIC / "images" / "og-default.png")
    print("Generated icon-192.png, icon-512.png, favicon.ico, images/og-default.png")


if __name__ == "__main__":
    main()
