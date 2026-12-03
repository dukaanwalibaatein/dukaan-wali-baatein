"""Scene cover (owner request, 3 Dec): episode set as background + the episode's characters large, with the
Bricolage headline and Patta/Chandan colours on the text panels. No episode number.
usage: python3 thumbnail/scene_cover.py episodes/epNN/cover.json media/epNN/cover.jpg"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter
import thumbnail as T
import char2 as C

W, H = 1080, 1920

def scene_bg(name):
    import world2 as W2, world4 as W4
    if name == "gali":
        img = W4.gali_bg("evening"); img.alpha_composite(W4.carts_fg("₹10 = 8", "₹5 = 6", top=1380, scale=0.86)); return img
    if name == "gali_night": img = W4.gali_bg("night"); img.alpha_composite(W4.lamp_post()); return img
    if name in ("kavya", "riya"): return W4.resin_room(name)
    if name == "party": return W4.party_bg()
    return W2.plain()

def put(img, name, gesture, mood, cx, waist, scale, prop="", lprop="", back=False):
    a = C.act(name, 0.6, gesture, mood, False, 0.0, lprop=lprop, rprop=prop)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist - 1000 * scale)))

def shadow_panel(img, box, r, fill, blur=18, off=10, alpha=90):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + off, x1, y1 + off), r, fill=(20, 20, 20, alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(img).rounded_rectangle(box, r, fill=fill)

def make(spec, out):
    ep = int(spec.get("episode", 1)); P = T.palette_for(ep)
    img = scene_bg(spec.get("scene", "plain")).convert("RGBA")
    if spec.get("blur_bg", 3): img = img.filter(ImageFilter.GaussianBlur(spec.get("blur_bg", 3)))
    for c in spec.get("chars", []):
        put(img, c["name"], c.get("gesture", "rest"), c.get("mood", "neutral"), c["x"], c["waist"], c["scale"], c.get("prop", ""), c.get("lprop", ""))
    # darken bottom a touch so the stat box reads
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(1200, H): gd.line([(0, y), (W, y)], fill=(16, 24, 20, int(120 * (y - 1200) / (H - 1200))))
    img.alpha_composite(g)
    d = ImageDraw.Draw(img)
    L, R = 70, W - 70

    # header pills (brand + tag) in the 4:5 safe zone
    y = 300; fb = T.F("Inter-SemiBold.otf", 30)
    brand = "DukaanWaliBaatein"; bw = fb.getlength(brand) + 86
    shadow_panel(img, (L, y, L + bw, y + 58), 29, P["card"] if P["hl"] == "ink" else P["bg"], 10, 4, 60)
    gi = T.icon_img("shop", P["ctext"] if P["hl"] == "ink" else P["text"], 40, 16); img.alpha_composite(gi, (int(L + 16), int(y + 9)))
    d = ImageDraw.Draw(img); d.text((L + 64, y + 29), brand, font=fb, fill=P["ctext"] if P["hl"] == "ink" else P["text"], anchor="lm")
    tag = spec.get("tag", "").upper() + "  •  CASE STUDY"; ft = T.F("Inter-SemiBold.otf", 24); tw = ft.getlength(tag) + 48
    shadow_panel(img, (R - tw, y + 4, R, y + 54), 25, "#FFFFFF", 10, 4, 50)
    d = ImageDraw.Draw(img); d.text((R - tw / 2, y + 29), tag, font=ft, fill="#3A2C24", anchor="mm")

    # headline panel (palette bg), Bricolage, [highlight] word on the card colour
    lines = spec["headline"].split("\n")
    size = 118; fh = T.F("bricolage", size) if False else ImageFont_head(size)
    while max(fh.getlength(re.sub(r"[\[\]]", "", l)) for l in lines) > R - L - 90: size -= 4; fh = ImageFont_head(size)
    lh = int(size * 1.05)
    fe = T.F("Inter-Medium.otf", 34)
    top = 390; ph = 60 + 50 + lh * len(lines) + 40
    shadow_panel(img, (L, top, R, top + ph), 34, P["bg"])
    d = ImageDraw.Draw(img)
    d.text((L + 44, top + 34), spec.get("eyebrow", ""), font=fe, fill=P["muted"])
    ty = top + 100
    for l in lines:
        m = re.match(r"^\[(.*)\]$", l.strip())
        if m:
            txt = m.group(1); w_ = fh.getlength(txt)
            d.rounded_rectangle((L + 34, ty + 4, L + 54 + w_ + 20, ty + lh), 12, fill=P["accent"])
            d.text((L + 54, ty + lh * 0.52), txt, font=fh, fill="#FFFFFF", anchor="lm")
        else:
            d.text((L + 44, ty + lh * 0.52), l, font=fh, fill=P["text"], anchor="lm")
        ty += lh

    # stat box bottom-left (inside 4:5 safe zone, above platform UI)
    sb = (L, 1390, L + 470, 1560)
    shadow_panel(img, sb, 26, P["card"] if P["hl"] == "ink" else P["bg"])
    d = ImageDraw.Draw(img)
    d.text((sb[0] + 34, sb[1] + 62), spec["stat"], font=ImageFont_head(86), fill=P["accent"], anchor="lm")
    d.text((sb[0] + 36, sb[1] + 128), spec["stat_caption"], font=T.F("Inter-SemiBold.otf", 32), fill="#FFFFFF" if P["hl"] == "ink" else P["text"], anchor="lm")
    # book line
    fk = T.F("Inter-SemiBold.otf", 28); kt = "Kitaab: " + spec.get("book", "")
    kw = fk.getlength(kt) + 44
    shadow_panel(img, (L, 1584, L + kw, 1634), 25, "#FFFFFF", 8, 3, 50)
    d = ImageDraw.Draw(img); d.text((L + 22, 1609), kt, font=fk, fill="#3A2C24", anchor="lm")
    img.convert("RGB").save(out, quality=92)

def ImageFont_head(size):
    from PIL import ImageFont
    return ImageFont.truetype(T.FD + T.HEAD_FONT, size)

if __name__ == "__main__":
    make(json.load(open(sys.argv[1])), sys.argv[2])
