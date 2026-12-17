#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline) — salmon writing desk."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SALMON = (250, 128, 114)
ORANGE = (251, 146, 60)
CREAM = (255, 248, 239)
INK = (58, 33, 26)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = f"/usr/share/fonts/truetype/dejavu/{name}"
    return ImageFont.truetype(path, size) if os.path.exists(path) else ImageFont.load_default()


def sheet(w, h, label, lines, big=False):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([6, 14, w - 6, h - 6], 8, fill=CREAM + (255,))
    for y in range(78, h - 18, 30):
        d.line([(28, y), (w - 28, y)], fill=(243, 221, 200, 255), width=2)
    d.rectangle([w // 2 - 55, 2, w // 2 + 55, 26], fill=SALMON + (150,))
    d.text((28, 34), label, font=font(15, True), fill=(194, 80, 63))
    y = 66
    for line in lines:
        d.text((28, y), line, font=font(27 if big else 21, big), fill=INK)
        y += 40 if big else 34
    return img


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (26, 14, 12))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(26 + int(16 * y / H), 14 + int(6 * y / H), 12))
    d.ellipse([-220, -260, 460, 340], fill=(124, 45, 36, 90))
    d.ellipse([840, 430, 1400, 940], fill=(91, 35, 51, 80))
    d.rounded_rectangle([48, 36, 470, 92], 28, fill=(255, 241, 236, 20),
                        outline=SALMON + (110,))
    d.text((74, 50), "ARA 1334 · Literature Atelier", font=font(24, True), fill=(255, 241, 236))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=SALMON if i == 0 else (255, 241, 236, 26))
        d.text((x + 15, 52), lab, font=font(20, True),
               fill=(42, 16, 12) if i == 0 else (255, 217, 210))
    d.text((52, 116), "The writing desk — overlapping sheets", font=font(29, True),
           fill=(255, 241, 236))
    # desk panel
    d.rounded_rectangle([48, 172, 760, 700], 30, fill=(255, 241, 236, 14),
                        outline=SALMON + (90,), width=2)
    lift = int(10 * math.sin(t * math.pi))
    s2 = sheet(335, 260, "STRUCTURE AT A GLANCE",
               ["1 Hook · 2 Inciting", "3 Escalation · 4 Midpoint",
                "5 Complication · 6 Crisis", "7 Climax · 8 Coda"])
    img.paste(s2.rotate(2.6, expand=True, resample=Image.BICUBIC), (398, 250), 
              s2.rotate(2.6, expand=True, resample=Image.BICUBIC))
    s1 = sheet(360, 250, "WORKING TITLE",
               ["The Last Jealousy and", "unreliable memory",
                "of the Season", "Dom Casmurro · Machado"], big=False)
    r1 = s1.rotate(-3.5, expand=True, resample=Image.BICUBIC)
    img.paste(r1, (56, 196 - lift), r1)
    shown = max(1, int(3 * t) + 1)
    lines = ["Day 1 · Explore · 1,339 words",
             "List 10 concrete details to",
             "transform — not copy."][:shown]
    s3 = sheet(460, 195, "TODAY'S PROMPT", lines)
    r3 = s3.rotate(-1.2, expand=True, resample=Image.BICUBIC)
    img.paste(r3, (118, 486), r3)
    # side KPI cards
    d = ImageDraw.Draw(img, "RGBA")
    cards = [("TOTAL WORDS", "30,000"), ("WORDS / DAY", "2,143"), ("CHAPTERS", "8")]
    for i, (lab, val) in enumerate(cards):
        y = 172 + i * 150
        d.rounded_rectangle([792, y, 1152, y + 128], 26, fill=(255, 241, 236, 16),
                            outline=SALMON + (80,))
        d.text((822, y + 20), lab, font=font(18, True), fill=SALMON)
        d.text((822, y + 52), val, font=font(42, True), fill=(255, 241, 236))
    # word-goal bars under cards
    for i in range(14):
        x = 800 + i * 24
        h = 34 + int(46 * (0.45 + 0.55 * math.sin(i / 2.4) ** 2) * (0.4 + 0.6 * t))
        d.rounded_rectangle([x, 700 - h, x + 16, 700], 5,
                            fill=ORANGE if 2 <= i <= 8 else SALMON)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.6).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=150, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
