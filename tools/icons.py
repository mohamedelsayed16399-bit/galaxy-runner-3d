#!/usr/bin/env python3
"""Generate missing PWA icons (manifest referenced icon-192/512/maskable, 404 before)."""
import os, math, random
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
random.seed(7)

def make(size, pad_frac, path):
    S = 1024
    img = Image.new("RGB", (S, S), (3, 6, 15))
    g = ImageDraw.Draw(img, "RGBA")
    for y in range(S):
        t = y / S
        g.line([(0, y), (S, y)], fill=(int(3 + 10 * t), int(6 + 14 * t), int(15 + 42 * t)))
    for _ in range(160):
        x, y, r = random.random() * S, random.random() * S, random.choice([2, 2, 3, 4])
        g.ellipse([x - r, y - r, x + r, y + r], fill=(210, 232, 255, 200))
    pad = S * pad_frac
    cx, cy, R = S / 2, S * 0.56, S * 0.30 * (1 - pad_frac)
    # orbit ring behind
    g.ellipse([cx - R * 1.55, cy - R * 0.52, cx + R * 1.55, cy + R * 0.52], outline=(169, 139, 255, 160), width=10)
    # planet with bands
    planet = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pg = ImageDraw.Draw(planet)
    pg.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(43, 95, 192, 255))
    for i, col in enumerate([(122, 75, 208), (77, 216, 255), (155, 107, 255), (43, 95, 192)]):
        yy = cy - R + (i + 0.5) * (2 * R / 4)
        pg.ellipse([cx - R, yy - R * 0.34, cx + R, yy + R * 0.34], fill=col + (150,))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    img.paste(Image.composite(planet, Image.new("RGBA", (S, S), (0, 0, 0, 0)), mask), (0, 0), mask)
    g = ImageDraw.Draw(img, "RGBA")
    g.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(127, 214, 255, 255), width=8)
    g.arc([cx - R * 1.55, cy - R * 0.52, cx + R * 1.55, cy + R * 0.52], start=15, end=165, fill=(169, 139, 255, 255), width=12)
    # pilot head + ship on orbit
    hx, hy = cx + R * 1.05, cy - R * 1.32
    g.polygon([(hx - 95, hy + 120), (hx - 18, hy + 52), (hx + 30, hy + 52), (hx + 105, hy + 125), (hx + 8, hy + 100)], fill=(255, 122, 38, 255))
    g.rounded_rectangle([hx - 34, hy + 44, hx + 34, hy + 118], radius=26, fill=(244, 246, 251, 255))
    g.ellipse([hx - 62, hy - 62, hx + 62, hy + 62], fill=(239, 167, 111, 255), outline=(185, 234, 255, 255), width=9)
    g.pieslice([hx - 62, hy - 70, hx + 62, hy + 30], start=180, end=360, fill=(43, 28, 18, 255))
    for ex in (-26, 26):
        g.ellipse([hx + ex - 11, hy - 6, hx + ex + 11, hy + 20], fill=(20, 30, 50, 255))
        g.ellipse([hx + ex - 4, hy - 2, hx + ex + 3, hy + 6], fill=(255, 255, 255, 255))
    g.arc([hx - 24, hy + 12, hx + 24, hy + 48], start=20, end=160, fill=(138, 59, 42, 255), width=8)
    img.resize((size, size), Image.LANCZOS).save(path)
    print(path, size)

make(192, 0.0, os.path.join(ROOT, "icon-192.png"))
make(512, 0.0, os.path.join(ROOT, "icon-512.png"))
make(512, 0.18, os.path.join(ROOT, "icon-maskable-512.png"))
