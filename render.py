#!/usr/bin/env python3
"""Render the innocent-cat scene (flat illustration, 2x supersampled)."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024


def pt(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size * S)


def ellipse(d, xy, **kw):
    d.ellipse(box(*xy), **kw)


def line(d, pts, fill, width):
    d.line([pt(x, y) for x, y in pts], fill=fill, width=width * S, joint="curve")


def room(d):
    d.rectangle(box(0, 0, W, 700), fill=(254, 243, 199))
    for x in range(0, W, 128):  # kitchen tiles
        line(d, [(x, 0), (x, 700)], (253, 224, 171), 3)
    for y in range(0, 701, 128):
        line(d, [(0, y), (W, y)], (253, 224, 171), 3)
    # window with morning light, upper left
    d.rounded_rectangle(box(60, 60, 360, 360), radius=18 * S, fill=(186, 230, 253),
                        outline=(146, 64, 14), width=10 * S)
    ellipse(d, (105, 95, 185, 175), fill=(250, 204, 21))
    for xy in [(190, 130, 330, 185), (90, 250, 250, 305)]:
        ellipse(d, xy, fill=(255, 255, 255))
    line(d, [(210, 60), (210, 360)], (146, 64, 14), 8)
    line(d, [(60, 210), (360, 210)], (146, 64, 14), 8)
    # wall clock, stopped at the moment of the crime
    ellipse(d, (830, 70, 980, 220), fill=(255, 255, 255), outline=(71, 85, 105), width=8 * S)
    line(d, [(905, 145), (905, 95)], (30, 41, 59), 8)
    line(d, [(905, 145), (945, 165)], (30, 41, 59), 8)
    ellipse(d, (896, 136, 914, 154), fill=(220, 38, 38))
    # table
    d.rectangle(box(0, 700, W, W), fill=(180, 83, 9))
    d.rectangle(box(0, 700, W, 736), fill=(217, 119, 6))
    for y in (790, 880, 960):
        line(d, [(0, y), (W, y)], (146, 64, 14), 4)


def cat(d):
    fur, cream, dark = (249, 115, 22), (255, 237, 213), (67, 30, 10)
    stripe = (194, 65, 12)
    # tail curled primly around the paws, tip twitching
    d.arc(box(120, 640, 560, 940), start=300, end=95, fill=fur, width=58 * S)
    d.arc(box(120, 640, 560, 940), start=300, end=95, fill=stripe, width=58 * S)
    d.arc(box(150, 670, 530, 910), start=300, end=95, fill=fur, width=52 * S)
    ellipse(d, (470, 845, 565, 925), fill=cream, outline=dark, width=5 * S)
    # sitting body
    ellipse(d, (235, 470, 585, 905), fill=fur, outline=dark, width=6 * S)
    ellipse(d, (320, 590, 505, 880), fill=cream)
    for x in (285, 330, 490, 535):
        line(d, [(x, 540), (x - 12, 640)], stripe, 13)
    # front legs, perfectly together like a statue
    for xy in [(345, 720, 415, 905), (425, 720, 495, 905)]:
        d.rounded_rectangle(box(*xy), radius=32 * S, fill=fur, outline=dark, width=5 * S)
        ellipse(d, (xy[0] - 6, 855, xy[2] + 6, 912), fill=cream, outline=dark, width=5 * S)
    # the guilty paw, still wet with coffee, held up in protest
    line(d, [(545, 620), (665, 520)], fur, 64)
    ellipse(d, (625, 455, 725, 560), fill=cream, outline=dark, width=6 * S)
    for x, y in [(648, 478), (678, 468), (704, 482)]:
        ellipse(d, (x - 15, y - 15, x + 15, y + 15), fill=(251, 207, 232))
    ellipse(d, (660, 505, 700, 545), fill=(251, 207, 232))
    ellipse(d, (672, 545, 700, 590), fill=(120, 53, 15))  # coffee drip
    ellipse(d, (682, 600, 696, 630), fill=(120, 53, 15))
    # ears
    for pts in [[(265, 330), (240, 165), (390, 245)], [(465, 245), (600, 160), (575, 335)]]:
        d.polygon([pt(x, y) for x, y in pts], fill=fur, outline=dark, width=6 * S)
    d.polygon([pt(282, 300), pt(272, 212), pt(355, 258)], fill=(251, 207, 232))
    d.polygon([pt(492, 258), pt(565, 208), pt(552, 302)], fill=(251, 207, 232))
    # head
    ellipse(d, (235, 235, 610, 585), fill=fur, outline=dark, width=6 * S)
    for x in (360, 422, 484):
        line(d, [(x, 252), (x, 318)], stripe, 14)
    ellipse(d, (325, 420, 525, 580), fill=cream)
    # enormous innocent eyes, looking pointedly away from the mug
    for cx in (345, 500):
        ellipse(d, (cx - 58, 340, cx + 58, 465), fill=(255, 255, 255),
                outline=dark, width=5 * S)
        ellipse(d, (cx - 52, 368, cx + 8, 448), fill=(34, 197, 94))
        ellipse(d, (cx - 40, 382, cx - 8, 438), fill=(15, 23, 42))
        ellipse(d, (cx - 34, 388, cx - 16, 410), fill=(255, 255, 255))
    # raised brows of pure innocence
    d.arc(box(285, 300, 405, 370), start=200, end=330, fill=dark, width=8 * S)
    d.arc(box(445, 300, 565, 370), start=210, end=340, fill=dark, width=8 * S)
    # tiny mouth, mid-whistle
    ellipse(d, (405, 500, 445, 540), fill=(255, 255, 255), outline=dark, width=5 * S)
    d.polygon([pt(422, 462), pt(452, 462), pt(437, 488)], fill=(236, 72, 153),
              outline=dark, width=4 * S)
    for sx, ex, y in [(300, 165, 470), (300, 175, 515), (545, 685, 470), (545, 675, 515)]:
        line(d, [(sx, y), (ex, y + (18 if y > 490 else -14))], (100, 116, 139), 4)
    # halo, slightly crooked
    d.ellipse(box(330, 108, 530, 168), outline=(250, 204, 21), width=13 * S)


def mug_and_spill(d):
    coffee = (120, 53, 15)
    # coffee spill puddle with a drip trail
    ellipse(d, (600, 830, 1010, 955), fill=coffee)
    ellipse(d, (655, 805, 940, 905), fill=(146, 64, 14))
    ellipse(d, (700, 845, 880, 910), fill=(180, 83, 9))
    for x, y, r in [(585, 905, 22), (985, 800, 16), (620, 965, 14), (930, 965, 18)]:
        ellipse(d, (x - r, y - r // 2, x + r, y + r // 2), fill=coffee)
    # coffee paw prints leading straight back to the cat
    for x, y, s in [(655, 945, 1.0), (585, 970, 0.9), (520, 945, 0.85)]:
        ellipse(d, (x - 20 * s, y - 14 * s, x + 20 * s, y + 16 * s), fill=(69, 26, 3))
        for dx in (-24, -8, 8, 24):
            ellipse(d, (x + dx * s - 7 * s, y - 34 * s, x + dx * s + 7 * s, y - 18 * s),
                    fill=(69, 26, 3))
    # tipped mug on its side, handle up
    d.polygon([pt(700, 700), pt(905, 735), pt(880, 880), pt(690, 845)],
              fill=(14, 165, 183), outline=(8, 145, 178), width=6 * S)
    ellipse(d, (660, 685, 745, 855), fill=(224, 242, 254), outline=(8, 145, 178), width=7 * S)
    ellipse(d, (682, 715, 728, 825), fill=coffee)
    d.arc(box(800, 640, 945, 790), start=285, end=130, fill=(8, 145, 178), width=26 * S)
    d.text(pt(812, 800), "NOT ME", font=font(34), fill=(255, 255, 255), anchor="mm")
    # steam curls still rising from the spill
    for x0 in (740, 830):
        pts = [(x0 + 26 * math.sin(i / 3.2), 800 - i * 13) for i in range(11)]
        line(d, pts, (203, 213, 225), 9)
    # a single sugar cube, untouched, for scale of the tragedy
    d.rounded_rectangle(box(905, 905, 965, 960), radius=8 * S, fill=(255, 255, 255),
                        outline=(203, 213, 225), width=4 * S)


def main():
    img = Image.new("RGB", (W * S, W * S), (254, 243, 199))
    d = ImageDraw.Draw(img, "RGBA")
    room(d)
    mug_and_spill(d)
    cat(d)
    img = img.resize((W, W), Image.LANCZOS)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scene.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
