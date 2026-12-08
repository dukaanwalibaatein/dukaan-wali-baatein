"""Story cover (owner: 'make it from the start, research YouTube + Instagram', 9 Dec). Research-led rules:
- ONE big image, one focal point (no split layouts); clean blurred background
- the hero's emotional face, ~30% of the frame width, on one side, eyes toward the story object
- a story object that creates the curiosity gap (what's missing / left behind), lit by a soft spotlight
- 3-5 words of bold Bricolage text, high contrast, never over a face
- everything important inside the Instagram 3:4 grid crop (y 240-1680) and the 4:5 feed crop (y 285-1635)
usage: python3 thumbnail/story_cover.py out.jpg"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import char2 as C, world2 as W2, world7 as W7

W, H = 1080, 1920
FD = os.path.join(HERE, "fonts") + "/"
def B(n): return ImageFont.truetype(FD + "bricolage-grotesque-800.ttf", n)
def S(n, w="700"): return ImageFont.truetype(FD + f"dm-sans-{w}.ttf", n)

def glow(size, cx, cy, r, col, a0):
    m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    for k in range(30, 0, -1):
        rr = r * k / 30; d.ellipse((cx - rr, cy - rr * 0.8, cx + rr, cy + rr * 0.8), fill=int(a0 * (1 - k / 30)))
    lay = Image.new("RGBA", size, col); lay.putalpha(m.filter(ImageFilter.GaussianBlur(40))); return lay

def crown(img, x, y, s):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = [(x - 70 * s, y + 40 * s), (x - 70 * s, y - 20 * s), (x - 35 * s, y + 10 * s), (x, y - 40 * s), (x + 35 * s, y + 10 * s), (x + 70 * s, y - 20 * s), (x + 70 * s, y + 40 * s)]
    d.polygon([(px + 10, py + 14) for px, py in pts], fill=(0, 0, 0, 90))
    lay = lay.filter(ImageFilter.GaussianBlur(8)); d = ImageDraw.Draw(lay)
    d.polygon(pts, fill="#F5C543"); d.line(pts + [pts[0]], fill="#4A3A30", width=max(3, int(4 * s)))
    d.polygon([(x - 70 * s, y + 22 * s), (x + 70 * s, y + 22 * s), (x + 70 * s, y + 40 * s), (x - 70 * s, y + 40 * s)], fill="#E3A92C")
    for k, c in enumerate(("#E25D5D", "#3E86B8", "#2E8B57")):
        cx = x - 40 * s + k * 40 * s; d.ellipse((cx - 9 * s, y - 2 * s, cx + 9 * s, y + 16 * s), fill=c, outline="#4A3A30", width=2)
    d.text((x, y + 31 * s), "AARAV", font=S(int(16 * s)), fill="#7A4A12", anchor="mm")
    img.alpha_composite(lay)

def make(out):
    shop = W2.room("HARISH HARDWARE", "#C8323A", "hardware", seed=7, back_items="pegboard", theme="sage", floor="stone", wood="red")
    img = shop.filter(ImageFilter.GaussianBlur(14)).convert("RGBA")
    img.alpha_composite(Image.new("RGBA", img.size, (24, 18, 30, 150)))           # evening, quiet shop
    img.alpha_composite(glow(img.size, 760, 900, 520, (255, 190, 110, 255), 120))  # warm key light on Harish
    # hero: big, right third, guilty/sad, eyes down-left toward the crown
    a = C.act("e15_harish", 0.6, "rest", "sad", False, 0.0)
    a["look"] = -9   # eyes toward the crown (left)
    hero = C.render("e15_harish", 1.55, **a)
    rim = hero.getchannel("A").filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(9))
    rl = Image.new("RGBA", hero.size, (255, 200, 120, 255)); rl.putalpha(rim.point(lambda v: min(150, v)))
    pos = (int(730 - 400 * 1.55), int(1980 - 1000 * 1.55))
    img.alpha_composite(rl, pos); img.alpha_composite(hero, pos)
    # clean dark-wood counter top (no busy glass trays)
    top = 1400
    ct = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(ct)
    cd.rectangle((0, top, W, top + 26), fill="#5A3624")
    for y in range(top + 26, H):
        t = (y - top) / (H - top); cd.line([(0, y), (W, y)], fill=(int(122 - 50 * t), int(74 - 34 * t), int(48 - 22 * t), 255))
    for k in range(9):
        cd.line([(0, top + 60 + k * 52), (W, top + 50 + k * 52)], fill=(70, 40, 24, 90), width=3)
    img.alpha_composite(ct)
    # spotlight + crown left on the counter (the story object)
    img.alpha_composite(glow(img.size, 290, 1350, 300, (255, 226, 150, 255), 170))
    crown(img, 290, 1345, 2.0)
    # top darkening for the text
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(0, 720): gd.line([(0, y), (W, y)], fill=(10, 8, 16, int(210 * (1 - y / 720) ** 0.9)))
    img.alpha_composite(g)
    d = ImageDraw.Draw(img)
    # 3 words, high contrast, left-aligned in the safe zone, clear of the face
    d.text((70, 300), "PAPA", font=B(150), fill="#FFFFFF", stroke_width=8, stroke_fill="#120E16")
    d.text((70, 455), "NAHI AAYE…", font=B(150), fill="#FFD54A", stroke_width=8, stroke_fill="#120E16")
    # tiny context + brand, inside the 4:5 / 3:4 safe zone
    tag = "15 saal · 0 chhutti"; f = S(38); tw = f.getlength(tag) + 50
    d.rounded_rectangle((70, 1500, 70 + tw, 1566), 33, fill="#C8323A")
    d.text((95, 1533), tag, font=f, fill="#FFFFFF", anchor="lm")
    bt = "DukaanWaliBaatein  ·  Kitaab: Clockwork"; f2 = S(28, "500")
    d.text((70, 1610), bt, font=f2, fill="#F2E6D0", anchor="lm")
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    make(sys.argv[1])
