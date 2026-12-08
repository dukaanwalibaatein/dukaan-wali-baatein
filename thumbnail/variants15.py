"""5 cover variations for Ep15 (owner request 9 Dec). Sticker-style characters (thick white outline + shadow) on bold clean backgrounds.
V1 clock / V2 empty reserved seat / V3 big 365 / V4 Aarav close-up / V5 happy-ending curiosity.  Bricolage only."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import char2 as C, world7 as W7

W, H = 1080, 1920
FD = os.path.join(HERE, "fonts") + "/"
def B(n): return ImageFont.truetype(FD + "bricolage-grotesque-800.ttf", n)
def S(n, w="700"): return ImageFont.truetype(FD + f"dm-sans-{w}.ttf", n)

def grad(c1, c2, radial=False):
    img = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img)
    a, b = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (c1, c2)]
    if radial:
        for k in range(60, 0, -1):
            t = k / 60; r = int(1300 * t)
            d.ellipse((W / 2 - r, H * 0.48 - r, W / 2 + r, H * 0.48 + r), fill=tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    else:
        for y in range(H):
            t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return img

def rays(img, cx, cy, col, n=18, a=40):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        t0 = k * 2 * math.pi / n; t1 = t0 + math.pi / n
        d.polygon([(cx, cy), (cx + 2400 * math.cos(t0), cy + 2400 * math.sin(t0)), (cx + 2400 * math.cos(t1), cy + 2400 * math.sin(t1))], fill=col + (a,))
    img.alpha_composite(lay)

def sticker(name, gesture, mood, scale, look=None, stroke=16):
    a = C.act(name, 0.6, gesture, mood, False, 0.0)
    if look is not None: a["look"] = look
    ch = C.render(name, scale, **a)
    al = ch.getchannel("A")
    pad = Image.new("RGBA", ch.size, (0, 0, 0, 0))
    edge = al.filter(ImageFilter.MaxFilter(stroke * 2 + 1))
    white = Image.new("RGBA", ch.size, (255, 255, 255, 255)); white.putalpha(edge)
    sh = Image.new("RGBA", ch.size, (0, 0, 0, 255)); sh.putalpha(edge.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.45)))
    pad.alpha_composite(sh, (10, 16)); pad.alpha_composite(white); pad.alpha_composite(ch)
    return pad

def place(img, st, cx, waist, scale):
    img.alpha_composite(st, (int(cx - 400 * scale), int(waist - 1000 * scale)))

def txt(d, xy, s, size, fill, anchor="mm", stroke=10, sc="#111111"):
    d.text(xy, s, font=B(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)

def band(d, cx, cy, s, size, bg, fg, padx=40, pady=22, rot=0):
    f = B(size); w = f.getlength(s)
    d.rounded_rectangle((cx - w / 2 - padx, cy - size / 2 - pady, cx + w / 2 + padx, cy + size / 2 + pady), 24, fill=bg, outline="#111111", width=7)
    d.text((cx, cy), s, font=f, fill=fg, anchor="mm")

def footer(img, y=1600):
    d = ImageDraw.Draw(img); t = "DukaanWaliBaatein  ·  Kitaab: Clockwork"; f = S(30)
    w = f.getlength(t) + 60
    d.rounded_rectangle((W / 2 - w / 2, y, W / 2 + w / 2, y + 60), 30, fill=(17, 17, 17, 230))
    d.text((W / 2, y + 30), t, font=f, fill="#FFD54A", anchor="mm")

def crown(d, x, y, s):
    pts = [(x - 70 * s, y + 40 * s), (x - 70 * s, y - 20 * s), (x - 35 * s, y + 10 * s), (x, y - 40 * s), (x + 35 * s, y + 10 * s), (x + 70 * s, y - 20 * s), (x + 70 * s, y + 40 * s)]
    d.polygon(pts, fill="#F5C543", outline="#111111"); d.line(pts + [pts[0]], fill="#111111", width=int(5 * s))
    for k, c in enumerate(("#E25D5D", "#3E86B8", "#2E8B57")):
        cx = x - 40 * s + k * 40 * s; d.ellipse((cx - 9 * s, y - 2 * s, cx + 9 * s, y + 16 * s), fill=c, outline="#111111", width=3)

def clock(d, x, y, r, hh=9.0):
    d.ellipse((x - r - 14, y - r - 14, x + r + 14, y + r + 14), fill="#111111")
    d.ellipse((x - r, y - r, x + r, y + r), fill="#FFFFFF")
    for k in range(12):
        a = k * math.pi / 6; d.line((x + r * 0.8 * math.sin(a), y - r * 0.8 * math.cos(a), x + r * 0.92 * math.sin(a), y - r * 0.92 * math.cos(a)), fill="#111111", width=8)
    ah = hh / 12 * 2 * math.pi; d.line((x, y, x + r * 0.5 * math.sin(ah), y - r * 0.5 * math.cos(ah)), fill="#111111", width=18)
    d.line((x, y, x, y - r * 0.78), fill="#E25D5D", width=10); d.ellipse((x - 16, y - 16, x + 16, y + 16), fill="#111111")

def v1(out):  # CLOCK: hero vs time
    img = grad("#0E3B43", "#062126", radial=True); rays(img, 540, 1000, (255, 213, 74), 20, 22)
    d = ImageDraw.Draw(img); clock(d, 790, 800, 210, 9.5)
    place(img, sticker("e15_harish", "think", "worried", 1.45, look=8), 420, 2050, 1.45)
    d = ImageDraw.Draw(img)
    txt(d, (540, 330), "\"BAS 1 GHANTA", 108, "#FFFFFF"); txt(d, (540, 450), "AUR…\"", 130, "#FFD54A")
    footer(img); img.convert("RGB").save(out, quality=93)

def v2(out):  # EMPTY RESERVED SEAT
    hall = W7.school_hall().filter(ImageFilter.GaussianBlur(6)); img = hall.copy()
    img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 40, 130)))
    d = ImageDraw.Draw(img)
    # spotlight on one front-row seat
    sp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
    sd.polygon([(430, 0), (650, 0), (820, 1500), (260, 1500)], fill=(255, 236, 180, 70)); img.alpha_composite(sp.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(img)
    x, y = 540, 1240
    d.rounded_rectangle((x - 150, y - 260, x + 150, y), 30, fill="#E25D5D", outline="#111111", width=8)
    d.rounded_rectangle((x - 170, y - 10, x + 170, y + 60), 18, fill="#E25D5D", outline="#111111", width=8)
    d.line((x - 140, y + 60, x - 160, y + 260), fill="#111111", width=14); d.line((x + 140, y + 60, x + 160, y + 260), fill="#111111", width=14)
    d.rounded_rectangle((x - 120, y - 200, x + 120, y - 100), 12, fill="#FFFFFF", outline="#111111", width=5)
    d.text((x, y - 166), "RESERVED", font=S(30), fill="#E25D5D", anchor="mm"); d.text((x, y - 126), "PAPA", font=B(44), fill="#111111", anchor="mm")
    place(img, sticker("e15_aarav", "rest", "sad", 0.9, look=6), 200, 1850, 0.9)
    d = ImageDraw.Draw(img)
    crown(d, 200, 1052, 0.8)
    txt(d, (540, 330), "YEH SEAT", 130, "#FFFFFF"); txt(d, (540, 470), "KHAALI RAHI", 130, "#FFD54A")
    footer(img); img.convert("RGB").save(out, quality=93)

def v3(out):  # BIG 365
    img = grad("#FFD54A", "#F2A93B"); d = ImageDraw.Draw(img)
    d.text((540, 560), "365", font=B(420), fill="#111111", anchor="mm")
    d.text((540, 800), "DIN DUKAAN", font=B(96), fill="#111111", anchor="mm")
    band(d, 540, 930, "0 DIN BETA", 96, "#E25D5D", "#FFFFFF")
    place(img, sticker("e15_harish", "facepalm", "sad", 1.15), 330, 2000, 1.15)
    place(img, sticker("e15_aarav", "rest", "sad", 0.85, look=-8), 800, 2000, 0.85)
    footer(img, 1640); img.convert("RGB").save(out, quality=93)

def v4(out):  # AARAV CLOSE-UP (strongest emotion)
    img = grad("#3E86B8", "#173B63", radial=True); rays(img, 540, 900, (255, 255, 255), 16, 18)
    st = sticker("e15_aarav", "rest", "sad", 2.2, look=-6)
    place(img, st, 540, 2900, 2.2)
    d = ImageDraw.Draw(img)
    # tear
    tx, ty = 540 - 400 * 2.2 + 342 * 2.2, 2900 - 1000 * 2.2 + 300 * 2.2
    d.polygon([(tx, ty), (tx - 22, ty + 50), (tx + 22, ty + 50)], fill="#BFE6FF"); d.ellipse((tx - 22, ty + 30, tx + 22, ty + 74), fill="#BFE6FF", outline="#3E86B8", width=3)
    crown(d, 540, 905, 2.1)
    txt(d, (540, 300), "PAPA, AAOGE NA?", 112, "#FFFFFF")
    footer(img); img.convert("RGB").save(out, quality=93)

def v5(out):  # HAPPY ENDING CURIOSITY
    img = W7.sports_ground().filter(ImageFilter.GaussianBlur(5)); img.alpha_composite(Image.new("RGBA", img.size, (255, 200, 80, 40)))
    rays(img, 540, 1100, (255, 255, 255), 18, 30)
    place(img, sticker("e15_aarav", "cheer", "happy", 1.0), 720, 1820, 1.0)
    place(img, sticker("e15_harish", "explain", "happy", 1.2), 330, 1960, 1.2)
    d = ImageDraw.Draw(img)
    txt(d, (540, 330), "15 SAAL BAAD", 112, "#FFFFFF"); band(d, 540, 480, "PEHLI CHHUTTI", 108, "#2E8B57", "#FFFFFF")
    footer(img); img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    for i, f in enumerate((v1, v2, v3, v4, v5), 1): f(os.path.join(od, f"cover_v{i}.jpg"))
