"""
generate_placeholder_images.py

Creates clean, industrial-styled placeholder JPGs for every product category
so the site looks complete immediately. These are NOT real product photos.

>>> HOW TO REPLACE WITH REAL / HD PHOTOS <<<
Just drop a real photo into public/images/products/ using the EXACT SAME
filename this script created (e.g. heavy-duty-racks-1.jpg) and it will
appear on the site automatically. No code changes needed.

Run:  python3 generate_placeholder_images.py
"""

import os
import random
from PIL import Image, ImageDraw, ImageFont

from site_data import CATEGORIES, COMPANY

OUT_DIR = os.path.join("public", "images", "products")
HERO_DIR = os.path.join("public", "images")
W, H = 1200, 800

STEEL_DARK = (28, 31, 36)
STEEL_MID = (60, 68, 78)
STEEL_LIGHT = (148, 158, 168)
SAFETY_ORANGE = (255, 107, 26)
OFFWHITE = (240, 240, 236)


def _font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def diagonal_gradient(w, h, c1, c2):
    base = Image.new("RGB", (w, h), c1)
    top = Image.new("RGB", (w, h), c2)
    mask = Image.new("L", (w, h))
    mask_data = []
    for y in range(h):
        for x in range(w):
            mask_data.append(int(255 * ((x + y) / (w + h))))
    mask.putdata(mask_data)
    base.paste(top, (0, 0), mask)
    return base


def draw_grid(draw, w, h, spacing=40, color=(255, 255, 255, 18)):
    overlay_color = tuple(list(STEEL_MID))
    for x in range(0, w, spacing):
        draw.line([(x, 0), (x, h)], fill=(255, 255, 255, 12), width=1)
    for y in range(0, h, spacing):
        draw.line([(0, y), (w, y)], fill=(255, 255, 255, 12), width=1)


def make_image(label, subtitle, seed, path):
    random.seed(seed)
    img = diagonal_gradient(W, H, STEEL_DARK, STEEL_MID)
    draw = ImageDraw.Draw(img, "RGBA")

    # faint grid to suggest engineering / blueprint feel
    for x in range(0, W, 48):
        draw.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=1)
    for y in range(0, H, 48):
        draw.line([(0, y), (W, y)], fill=(255, 255, 255, 10), width=1)

    # a few abstract "rack shelf" bars to suggest the product without
    # claiming to be a real photo
    n_bars = random.randint(4, 6)
    bar_w = W * 0.62
    x0 = (W - bar_w) / 2
    top = H * 0.30
    gap = (H * 0.46) / n_bars
    for i in range(n_bars):
        y = top + i * gap
        draw.rectangle(
            [x0, y, x0 + bar_w, y + 14],
            fill=(255, 255, 255, 235 - i * 10),
        )
        # uprights
    draw.rectangle([x0 - 10, top - 10, x0 + 2, top + n_bars * gap + 10],
                    fill=SAFETY_ORANGE)
    draw.rectangle([x0 + bar_w - 2, top - 10, x0 + bar_w + 10, top + n_bars * gap + 10],
                    fill=SAFETY_ORANGE)

    # bottom label plate
    plate_h = 130
    draw.rectangle([0, H - plate_h, W, H], fill=(20, 22, 25, 235))
    draw.rectangle([0, H - plate_h, 10, H], fill=SAFETY_ORANGE)

    f_title = _font(44, bold=True)
    f_sub = _font(24)
    draw.text((48, H - plate_h + 22), label, font=f_title, fill=OFFWHITE)
    draw.text((48, H - plate_h + 76), subtitle, font=f_sub, fill=STEEL_LIGHT)

    # watermark corner tag = placeholder reminder
    f_tag = _font(18)
    tag = "PLACEHOLDER IMAGE — replace in public/images/products/"
    draw.text((48, 24), tag, font=f_tag, fill=(255, 255, 255, 140))

    img.save(path, "JPEG", quality=88)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    total = 0
    for cat in CATEGORIES:
        n = cat.get("images", 3)
        for i in range(1, n + 1):
            fname = f"{cat['slug']}-{i}.jpg"
            path = os.path.join(OUT_DIR, fname)
            make_image(cat["name"], f"MS Construction · {COMPANY['name']}",
                       seed=f"{cat['slug']}{i}", path=path)
            total += 1
    # a generic hero/banner image for the homepage
    make_image("Supermarket Display Racks", "Featured Category", seed="hero",
                path=os.path.join(HERO_DIR, "hero-banner.jpg"))
    make_image(COMPANY["name"], "MS Rack Manufacturers", seed="logo-card",
                path=os.path.join(HERO_DIR, "about-banner.jpg"))
    print(f"Generated {total} product placeholder images + 2 banners in "
          f"{OUT_DIR} and {HERO_DIR}")


if __name__ == "__main__":
    main()
