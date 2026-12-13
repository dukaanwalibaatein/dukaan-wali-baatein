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
    import world5 as W5
    if name == "tailor": img = W5.tailor_room("evening", True); img.alpha_composite(W5.sewing_fg(1400, 18, True, True, "evening")); return img
    if name == "pharmacy": img = W5.pharmacy_room("day", gap=True); img.alpha_composite(W5.pharmacy_counter_fg(1420)); return img
    if name == "hardware":
        import world2 as W2b, world7 as W7
        img = W2b.room("HARISH HARDWARE", "#C8323A", "hardware", seed=7, back_items="pegboard", theme="sage", floor="stone", wood="red"); img.alpha_composite(W7.hw_counter_fg(1500, True)); return img
    if name == "hill":
        import world6 as W6
        img = W6.hill_view("evening", seats=True); img.alpha_composite(W6.rehdi_fg(700, 1500, 1.1, "evening")); return img
    if name == "editor":
        import world10 as W10
        img = W10.editor_room("night"); img.alpha_composite(W10.desk_fg(1420, "messy")); return img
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
    lay = spec.get("layout", "top")
    if lay == "bottom": return make_bottom(spec, out)
    if lay == "vs": return make_vs(spec, out)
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

def _base(spec):
    img = scene_bg(spec.get("scene", "plain")).convert("RGBA")
    img = img.filter(ImageFilter.GaussianBlur(spec.get("blur_bg", 3)))
    for c in spec.get("chars", []):
        put(img, c["name"], c.get("gesture", "rest"), c.get("mood", "neutral"), c["x"], c["waist"], c["scale"], c.get("prop", ""), c.get("lprop", ""))
    return img

def _headline(d, lines, x, ty, size, col, hl_fill, hl_txt, maxw, outline=None):
    fh = ImageFont_head(size)
    while max(fh.getlength(re.sub(r"[\[\]]", "", l)) for l in lines) > maxw: size -= 4; fh = ImageFont_head(size)
    lh = int(size * 1.05)
    for l in lines:
        m = re.match(r"^\[(.*)\]$", l.strip())
        if m:
            txt = m.group(1); w_ = fh.getlength(txt)
            d.rounded_rectangle((x - 12, ty + 4, x + w_ + 20, ty + lh), 12, fill=hl_fill)
            d.text((x + 4, ty + lh * 0.52), txt, font=fh, fill=hl_txt, anchor="lm")
        else:
            kw = dict(stroke_width=10, stroke_fill=outline) if outline else {}
            d.text((x, ty + lh * 0.52), l, font=fh, fill=col, anchor="lm", **kw)
        ty += lh
    return ty

def _pills(img, P, spec, y=300, dark=True):
    L, R = 70, W - 70
    fb = T.F("Inter-SemiBold.otf", 30); brand = "DukaanWaliBaatein"; bw = fb.getlength(brand) + 86
    shadow_panel(img, (L, y, L + bw, y + 58), 29, "#16302B", 10, 4, 60)
    img.alpha_composite(T.icon_img("shop", "#FFF8EC", 40, 16), (int(L + 16), int(y + 9)))
    d = ImageDraw.Draw(img); d.text((L + 64, y + 29), brand, font=fb, fill="#FFF8EC", anchor="lm")
    tag = spec.get("tag", "").upper() + "  •  CASE STUDY"; ft = T.F("Inter-SemiBold.otf", 24); tw = ft.getlength(tag) + 48
    shadow_panel(img, (R - tw, y + 4, R, y + 54), 25, "#FFFFFF", 10, 4, 50)
    d = ImageDraw.Draw(img); d.text((R - tw / 2, y + 29), tag, font=ft, fill="#3A2C24", anchor="mm")

def make_bottom(spec, out):
    """Version B: character fills the top, dark Patta headline card across the bottom of the 4:5 zone, stat as a tilted sticker."""
    P = T.NAMED["patta"]
    img = _base(spec); _pills(img, P, spec)
    L, R = 70, W - 70
    top = 1040; bot = 1630
    shadow_panel(img, (L, top, R, bot), 34, P["bg"])
    d = ImageDraw.Draw(img)
    d.text((L + 44, top + 40), spec.get("eyebrow", ""), font=T.F("Inter-Medium.otf", 32), fill=P["muted"])
    ty = _headline(d, spec["headline"].split("\n"), L + 44, top + 96, 112, P["text"], P["accent"], "#FFFFFF", R - L - 90)
    fk = T.F("Inter-SemiBold.otf", 28); d.text((L + 44, bot - 44), "Kitaab: " + spec.get("book", ""), font=fk, fill=P["muted"], anchor="lm")
    # sticker
    st = Image.new("RGBA", (420, 190), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 414, 184), 28, fill="#E0803E", outline="#FFF8EC", width=6)
    sd.text((210, 80), spec["stat"], font=ImageFont_head(84), fill="#FFFFFF", anchor="mm")
    sd.text((210, 146), spec["stat_caption"], font=T.F("Inter-SemiBold.otf", 30), fill="#FFF8EC", anchor="mm")
    st = st.rotate(6, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(st, (R - st.width + 10, 430))
    img.convert("RGB").save(out, quality=92)

def make_vs(spec, out):
    """Version C: two-character VS split (left loses, right wins), big outlined headline straight on the scene, no panel."""
    img = _base(spec)
    d = ImageDraw.Draw(img)
    # split tint: left cool/red-ish, right warm/green
    tint = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tint)
    td.polygon([(0, 0), (600, 0), (480, H), (0, H)], fill=(200, 60, 50, 40)); td.polygon([(600, 0), (W, 0), (W, H), (480, H)], fill=(40, 140, 90, 40))
    img.alpha_composite(tint)
    _pills(img, None, spec)
    d = ImageDraw.Draw(img)
    d.line([(600, 380), (480, 1640)], fill="#FFF8EC", width=10)
    vs = Image.new("RGBA", (170, 170), (0, 0, 0, 0)); vd = ImageDraw.Draw(vs)
    vd.ellipse((5, 5, 165, 165), fill="#16302B", outline="#FFF8EC", width=8); vd.text((85, 88), "VS", font=ImageFont_head(70), fill="#E0803E", anchor="mm")
    img.alpha_composite(vs, (455, 930))
    lines = spec.get("vs_headline", spec["headline"]).split("\n")
    _headline(d, lines, 70, 400, 124, "#FFF8EC", "#E0803E", "#FFFFFF", W - 160, outline="#16302B")
    for (lab, x, col) in spec.get("vs_labels", []):
        f = T.F("Inter-SemiBold.otf", 34); w_ = f.getlength(lab) + 50
        shadow_panel(img, (x - w_ / 2, 1430, x + w_ / 2, 1500), 35, col, 10, 4, 60)
        ImageDraw.Draw(img).text((x, 1465), lab, font=f, fill="#FFFFFF", anchor="mm")
    d = ImageDraw.Draw(img)
    fk = T.F("Inter-SemiBold.otf", 28); kt = "Kitaab: " + spec.get("book", ""); kw = fk.getlength(kt) + 44
    shadow_panel(img, (70, 1570, 70 + kw, 1620), 25, "#FFFFFF", 8, 3, 50)
    ImageDraw.Draw(img).text((92, 1595), kt, font=fk, fill="#3A2C24", anchor="lm")
    img.convert("RGB").save(out, quality=92)

def ImageFont_head(size):
    from PIL import ImageFont
    return ImageFont.truetype(T.FD + T.HEAD_FONT, size)

if __name__ == "__main__":
    make(json.load(open(sys.argv[1])), sys.argv[2])
