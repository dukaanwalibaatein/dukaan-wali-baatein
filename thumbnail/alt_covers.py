"""Two fully different cover concepts for Ep15 (owner: 'change the full thumbnail', 9 Dec). Bricolage font only.
A = split story (top: Aarav alone in the empty hall with his crown; bottom: Harish at the counter watching the clock)
B = big face (Harish's face fills the frame, giant 15 SAAL / 0 CHHUTTI, round inset of Aarav waiting)
usage: python3 thumbnail/alt_covers.py outA.jpg outB.jpg"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import char2 as C, world2 as W2, world7 as W7

W, H = 1080, 1920
FD = os.path.join(HERE, "fonts") + "/"
def B(n): return ImageFont.truetype(FD + "bricolage-grotesque-800.ttf", n)
def S(n, w="700"): return ImageFont.truetype(FD + f"dm-sans-{w}.ttf", n)

def ch(name, gesture, mood, scale):
    return C.render(name, scale, **C.act(name, 0.6, gesture, mood, False, 0.0))
def put(img, name, gesture, mood, cx, waist, scale):
    img.alpha_composite(ch(name, gesture, mood, scale), (int(cx - 400 * scale), int(waist - 1000 * scale)))

def outlined(d, xy, text, font, fill, stroke="#111111", sw=10, anchor="la"):
    d.text(xy, text, font=font, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)

def crown(d, x, y, s):
    pts = [(x - 70 * s, y + 40 * s), (x - 70 * s, y - 20 * s), (x - 35 * s, y + 10 * s), (x, y - 40 * s), (x + 35 * s, y + 10 * s), (x + 70 * s, y - 20 * s), (x + 70 * s, y + 40 * s)]
    d.polygon(pts, fill="#F2C14E", outline="#4A3A30"); d.line(pts + [pts[0]], fill="#4A3A30", width=4)

def clock(d, x, y, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill="#FFFFFF", outline="#111111", width=10)
    d.line((x, y, x, y - r * 0.7), fill="#111111", width=10); d.line((x, y, x + r * 0.55, y + r * 0.2), fill="#C8323A", width=10)
    for k in range(12):
        a = k * math.pi / 6; d.line((x + r * 0.82 * math.sin(a), y - r * 0.82 * math.cos(a), x + r * 0.92 * math.sin(a), y - r * 0.92 * math.cos(a)), fill="#111111", width=5)

def brand(img, y=60):
    d = ImageDraw.Draw(img); t = "DukaanWaliBaatein"; f = S(30); w = f.getlength(t) + 48
    d.rounded_rectangle((W / 2 - w / 2, y, W / 2 + w / 2, y + 56), 28, fill="#111111")
    d.text((W / 2, y + 28), t, font=f, fill="#FFD54A", anchor="mm")

def concept_a(out):
    img = Image.new("RGBA", (W, H), "#111111")
    # top: empty hall, Aarav alone with crown (cool, sad tint)
    top = W7.school_hall().copy()
    put(top, "e15_aarav", "rest", "sad", 540, 1900, 0.9)
    crown(ImageDraw.Draw(top), 540, 1078, 0.82)
    top = top.crop((0, 700, 1080, 1700)).resize((1080, 1000))
    top.alpha_composite(Image.new("RGBA", top.size, (40, 60, 120, 60)))
    img.alpha_composite(top.crop((0, 0, 1080, 960)), (0, 0))
    # bottom: shop, Harish watching the clock (warm, rushed)
    bot = W2.room("HARISH HARDWARE", "#C8323A", "hardware", seed=7, back_items="pegboard", theme="sage", floor="stone", wood="red")
    put(bot, "e15_harish", "think", "worried", 600, 1480, 1.15)
    bot.alpha_composite(W7.hw_counter_fg(1500))
    bot = bot.crop((0, 560, 1080, 1520)).resize((1080, 960))
    img.alpha_composite(bot, (0, 960))
    d = ImageDraw.Draw(img)
    # diagonal yellow tear between the halves
    d.polygon([(0, 930), (W, 990), (W, 1010), (0, 950)], fill="#FFD54A")
    d.line([(0, 940), (W, 1000)], fill="#111111", width=4)
    clock(d, 880, 1190, 110)
    # text
    outlined(d, (W / 2, 210), "PAPA NAHI AAYE…", B(104), "#FFFFFF", anchor="mm")
    outlined(d, (W / 2, 1720), "\"BAS 1 GHANTA AUR\"", B(92), "#FFD54A", anchor="mm")
    # small stat + kitaab
    d.rounded_rectangle((70, 1080, 470, 1180), 20, fill="#C8323A", outline="#111111", width=5)
    d.text((270, 1130), "15 saal · 0 chhutti", font=S(40), fill="#FFFFFF", anchor="mm")
    brand(img, 60)
    d.rounded_rectangle((W / 2 - 170, 1810, W / 2 + 170, 1866), 28, fill="#FFFFFF")
    d.text((W / 2, 1838), "Kitaab: Clockwork", font=S(30), fill="#111111", anchor="mm")
    img.convert("RGB").save(out, quality=93)

def concept_b(out):
    bg = W2.room("HARISH HARDWARE", "#C8323A", "hardware", seed=7, back_items="pegboard", theme="sage", floor="stone", wood="red").filter(ImageFilter.GaussianBlur(10))
    img = bg.convert("RGBA"); img.alpha_composite(Image.new("RGBA", img.size, (120, 20, 20, 120)))
    # huge face
    put(img, "e15_harish", "facepalm", "sad", 560, 2700, 2.5)
    # dark gradient at top for text
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(0, 760): gd.line([(0, y), (W, y)], fill=(0, 0, 0, int(200 * (1 - y / 760))))
    img.alpha_composite(g)
    d = ImageDraw.Draw(img)
    outlined(d, (W / 2, 250), "15 SAAL", B(190), "#FFFFFF", sw=12, anchor="mm")
    d.rounded_rectangle((110, 360, 970, 560), 30, fill="#C8323A", outline="#111111", width=8)
    d.text((W / 2, 462), "0 CHHUTTI", font=B(160), fill="#FFD54A", anchor="mm")
    # round inset of Aarav waiting, with arrow
    inset = Image.new("RGBA", (440, 440), (0, 0, 0, 0))
    hall = W7.school_hall().crop((300, 900, 780, 1380)).resize((440, 440))
    a = ch("e15_aarav", "rest", "sad", 0.62); hall.alpha_composite(a, (int(220 - 400 * 0.62), int(560 - 1000 * 0.62)))
    mask = Image.new("L", (440, 440), 0); ImageDraw.Draw(mask).ellipse((0, 0, 439, 439), fill=255)
    inset.paste(hall, (0, 0), mask)
    ring = ImageDraw.Draw(inset); ring.ellipse((4, 4, 436, 436), outline="#FFD54A", width=14)
    img.alpha_composite(inset, (60, 1300))
    d = ImageDraw.Draw(img)
    d.line([(520, 1380), (420, 1440)], fill="#FFD54A", width=18); d.polygon([(400, 1410), (440, 1480), (380, 1470)], fill="#FFD54A")
    outlined(d, (290, 1790), "beta intezaar mein…", S(50), "#FFFFFF", sw=6, anchor="mm")
    brand(img, 60)
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    concept_a(sys.argv[1]); concept_b(sys.argv[2])
