"""Luxury scene cover (owner request 9 Dec): dark cinematic set + gold spotlight, characters with gold rim light,
Bricolage headline (gold second line), black-glass stat card with gold border, gold-outline Kitaab pill, vignette + grain.
usage: python3 thumbnail/luxury_cover.py episodes/epNN/cover.json media/epNN/cover_lux.jpg
cover.json may add "lux_headline": ["line 1", "gold line 2", ...]; otherwise the headline is used without [ ]."""
import os, sys, json, re, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import char2 as C
from scene_cover import scene_bg

W, H = 1080, 1920
GOLD, GOLD2, CREAM, INK = "#E8C77A", "#B98E3E", "#F6EEDC", "#0B1220"
FD = os.path.join(HERE, "fonts") + "/"
def serif(n, w="900"):
    """Headline font: Bricolage (channel font; owner did not like the Playfair serif, 9 Dec)."""
    return ImageFont.truetype(FD + "bricolage-grotesque-800.ttf", n)
def sans(n, w="700"): return ImageFont.truetype(FD + f"dm-sans-{w}.ttf", n)

def radial(size, cx, cy, r, col, a0):
    g = Image.new("L", size, 0); d = ImageDraw.Draw(g)
    for k in range(40, 0, -1):
        rr = r * k / 40; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=int(a0 * (1 - k / 40) ** 1.3))
    layer = Image.new("RGBA", size, col); layer.putalpha(g.filter(ImageFilter.GaussianBlur(30))); return layer

def rim(char_img, col=GOLD, width=10, blur=10, alpha=200):
    a = char_img.getchannel("A")
    big = a.filter(ImageFilter.MaxFilter(width * 2 + 1)).filter(ImageFilter.GaussianBlur(blur))
    layer = Image.new("RGBA", char_img.size, col); layer.putalpha(big.point(lambda v: min(alpha, v))); return layer

def put(img, name, gesture, mood, cx, waist, scale):
    a = C.act(name, 0.6, gesture, mood, False, 0.0)
    ch = C.render(name, scale, **a)
    pos = (int(cx - 400 * scale), int(waist - 1000 * scale))
    img.alpha_composite(rim(ch), pos); img.alpha_composite(ch, pos)

def gold_text(img, xy, text, font, anchor="la"):
    """Gold gradient text with a soft dark shadow."""
    x, y = xy
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).text((x, y), text, font=font, fill=255, anchor=anchor)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * 0.7)))
    img.alpha_composite(sh, (4, 6))
    grad = Image.new("RGBA", img.size)
    gd = ImageDraw.Draw(grad)
    bb = m.getbbox() or (0, 0, W, H)
    for yy in range(bb[1], bb[3] + 1):
        t = (yy - bb[1]) / max(1, bb[3] - bb[1])
        c1, c2 = (246, 226, 168), (196, 150, 70)
        gd.line([(0, yy), (W, yy)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)) + (255,))
    grad.putalpha(m); img.alpha_composite(grad)

def make(spec, out):
    img = scene_bg(spec.get("scene", "plain")).convert("RGBA").filter(ImageFilter.GaussianBlur(9))
    img.alpha_composite(Image.new("RGBA", img.size, (11, 18, 32, 200)))
    img.alpha_composite(radial(img.size, 600, 1350, 720, (232, 170, 80, 255), 150))
    for c in spec.get("chars", []):
        put(img, c["name"], c.get("gesture", "rest"), c.get("mood", "neutral"), c["x"], c["waist"], c["scale"])
    # top + bottom dark gradients for text
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(0, 1000): gd.line([(0, y), (W, y)], fill=(8, 12, 22, int(235 * max(0, 1 - y / 1000) ** 0.8)))
    for y in range(1350, H): gd.line([(0, y), (W, y)], fill=(8, 12, 22, int(220 * ((y - 1350) / (H - 1350)) ** 1.2)))
    img.alpha_composite(g)
    d = ImageDraw.Draw(img); L = 80
    # brand line
    d.line([(L, 300), (L + 60, 300)], fill=GOLD, width=3)
    d.text((L + 78, 300), "DUKAAN WALI BAATEIN", font=sans(30), fill=GOLD, anchor="lm")
    tag = spec.get("tag", "").upper() + "  ·  CASE STUDY"
    d.text((W - L, 300), tag, font=sans(24, "500"), fill=CREAM, anchor="rm")
    # eyebrow + headline
    d.text((L, 380), spec.get("eyebrow", ""), font=sans(36, "500"), fill="#C9BFAE")
    lines = spec.get("lux_headline") or [re.sub(r"[\[\]]", "", l) for l in spec["headline"].split("\n")]
    size = 132
    while max(serif(size).getlength(l) for l in lines) > W - 2 * L: size -= 4
    y = 450
    for i, l in enumerate(lines):
        if i == 0: d.text((L, y), l, font=serif(size), fill=CREAM)
        else: gold_text(img, (L, y), l, serif(size)); d = ImageDraw.Draw(img)
        y += int(size * 1.08)
    d.line([(L, y + 56), (L + 220, y + 56)], fill=GOLD, width=4)
    # stat card: black glass + gold border
    sb = (L, 1430, L + 520, 1610)
    glass = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glass).rounded_rectangle(sb, 28, fill=(8, 12, 22, 215))
    img.alpha_composite(glass); d = ImageDraw.Draw(img)
    d.rounded_rectangle(sb, 28, outline=GOLD, width=3)
    stat = spec["stat"]; num = stat.lstrip("₹")
    x0 = sb[0] + 36
    if stat.startswith("₹"):
        d.text((x0, sb[1] + 82), "₹", font=sans(84), fill=GOLD, anchor="lm"); x0 += int(sans(84).getlength("₹")) + 6
    gold_text(img, (x0, sb[1] + 84), num, serif(96), anchor="lm"); d = ImageDraw.Draw(img)
    d.text((sb[0] + 38, sb[1] + 146), spec["stat_caption"], font=sans(32, "500"), fill=CREAM, anchor="lm")
    # kitaab pill (gold outline)
    kt = "KITAAB  ·  " + spec.get("book", "").upper(); f = sans(28)
    kw = f.getlength(kt) + 56
    d.rounded_rectangle((L, 1640, L + kw, 1700), 30, outline=GOLD, width=3)
    d.text((L + 28, 1670), kt, font=f, fill=GOLD, anchor="lm")
    # vignette + grain
    v = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(v); vd.ellipse((-300, -200, W + 300, H + 200), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 170)); dark.putalpha(ImageChops.invert(v).point(lambda p: int(p * 0.7)))
    img.alpha_composite(dark)
    rng = random.Random(3); noise = Image.effect_noise((W, H), 18).convert("L")
    gr = Image.new("RGBA", (W, H), (255, 255, 255, 0)); gr.putalpha(noise.point(lambda p: int(abs(p - 128) * 0.12)))
    img.alpha_composite(gr)
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    make(json.load(open(sys.argv[1])), sys.argv[2])
