#!/usr/bin/env python3
"""ホーム画面用アイコンを描く（トップの浅間山の絵柄）。
使い方: python3 make_icons.py  → icons/ に PNG を出力（Pillow が必要）
"""
import pathlib, random
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).parent
OUT = HERE / "icons"
S = 1024


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def draw():
    im = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(im)
    top, bot = hexc("#173025"), hexc("#3d5f4c")
    for y in range(S):  # 空のグラデーション
        d.line([(0, y), (S, y)], fill=lerp(top, bot, y / S))

    # 銅色の陽
    d.ellipse([650, 170, 790, 310], fill=hexc("#e7a874"))

    # 噴煙
    smoke = Image.new("L", (S, S), 0)
    sd = ImageDraw.Draw(smoke)
    sd.line([(520, 400), (500, 330), (540, 270), (520, 190)], fill=150, width=46, joint="curve")
    smoke = smoke.filter(ImageFilter.GaussianBlur(18))
    im.paste(Image.new("RGB", (S, S), hexc("#c9d1c4")), (0, 0), smoke.point(lambda v: v * 0.55))

    # 浅間山（本体・山頂の明るい面・影）
    d.polygon([(0, 760), (220, 690), (390, 610), (488, 430), (536, 430), (650, 600), (830, 670), (S, 720), (S, S), (0, S)], fill=hexc("#58765f"))
    d.polygon([(488, 430), (536, 430), (580, 490), (512, 478), (440, 492)], fill=hexc("#8aa392"))
    d.polygon([(512, 478), (536, 430), (650, 600), (830, 670), (S, 720), (S, S), (640, S)], fill=hexc("#4a6752"))

    # 手前の丘
    d.polygon([(0, 800), (300, 770), (620, 790), (S, 770), (S, S), (0, S)], fill=hexc("#2f4f3d"))
    d.polygon([(0, 870), (360, 850), (700, 868), (S, 852), (S, S), (0, S)], fill=hexc("#203b2d"))

    # 草と花
    rnd = random.Random(7)
    x = -10
    while x < S + 10:
        h = 120 + rnd.random() * 150
        b = (rnd.random() - 0.5) * 60
        d.line([(x, S), (x + b / 2, S - h / 2), (x + b, S - h)], fill=hexc("#a8b88f"), width=5, joint="curve")
        if rnd.random() < 0.22:
            r = 9 + rnd.random() * 7
            c = hexc("#e7a874") if rnd.random() < 0.55 else hexc("#efe9da")
            d.ellipse([x + b - r, S - h - r, x + b + r, S - h + r], fill=c)
        x += 16 + rnd.random() * 22
    return im


def main():
    OUT.mkdir(exist_ok=True)
    big = draw()
    for name, size in [("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512), ("favicon-32.png", 32)]:
        big.resize((size, size), Image.LANCZOS).save(OUT / name, optimize=True)
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
