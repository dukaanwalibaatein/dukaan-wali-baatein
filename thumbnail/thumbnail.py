"""Dukaan Wali Baatein — thumbnail / cover generator (1080x1920, key content in the 4:5 centre).

Colour rule: episodes 1-3 share palette 0, 4-6 palette 1, 7-9 palette 2 ... cycling.
Usage:
    python3 thumbnail.py spec.json out.png
spec = {
  "episode": 1,
  "tag": "SAMOSA SHOP",                      # small pill, top-right
  "eyebrow": "Ek gali, ek daam... phir ek dukaan band kyun?",
  "headline": "Machine nahi,\\n[ROZ 1%] behtar\\nbano.",   # [..] = highlighted words, \\n = line break
  "icon": "growth",                          # see ICONS
  "stat": "1% x 365",  "stat_caption": "= saal ke end tak 37 guna behtar",
  "stat_icon": "arrow",
  "book": "Atomic Habits"
}
"""
import io, json, re, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
Y0 = 285                       # top of 4:5 safe zone (1080x1350)
import os
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + "/"
HEAD_FONT = os.environ.get("DWB_HEAD", "bricolage-grotesque-800.ttf")
FMAP = {"InterDisplay-Black.otf": None, "Inter-SemiBold.otf": "dm-sans-700.ttf", "Inter-Medium.otf": "dm-sans-500.ttf"}
def F(name, size):
    n = FMAP.get(name, name) or HEAD_FONT
    return ImageFont.truetype(FD + n, size)

PALETTES = [
    # 1-3  Hari Mirchi green
    dict(bg="#123B2C", bg2="#0C2C20", text="#FFF7E6", accent="#F6C431", muted="#BFD8C9", card="#F6C431", ctext="#123B2C", cacc="#123B2C", hl="box"),
    # 4-6  Kesar (saffron)
    dict(bg="#F39A1E", bg2="#E98712", text="#2B1407", accent="#FFFFFF", muted="#5A2E0D", card="#2B1407", ctext="#FCE7C8", cacc="#F6C431", hl="ink"),
    # 7-9  Jamun (plum)
    dict(bg="#3D1638", bg2="#2E0F2A", text="#FFF1F5", accent="#FF8FB1", muted="#E7C6D8", card="#FFF1F5", ctext="#3D1638", cacc="#C2185B", hl="text"),
    # 10-12 Neela (turquoise)
    dict(bg="#0A6E78", bg2="#075860", text="#FFFFFF", accent="#FFD166", muted="#C8ECEE", card="#FFFFFF", ctext="#0A6E78", cacc="#0A6E78", hl="underline"),
    # 13-15 Mitti (terracotta)
    dict(bg="#A9442A", bg2="#8F3720", text="#FFF4E4", accent="#FFE29A", muted="#F6D0BE", card="#FFF4E4", ctext="#8F3720", cacc="#8F3720", hl="box"),
    # 16-18 Kagaz (paper cream + ink)
    dict(bg="#FBF4E4", bg2="#F3E8CF", text="#1F2340", accent="#1E8C7E", muted="#6E6A60", card="#1F2340", ctext="#FBF4E4", cacc="#F6C431", hl="underline"),
]
NAMED = {
 "mirchi": dict(bg="#123B2C", bg2="#0C2C20", text="#FFF7E6", accent="#F6C431", muted="#BFD8C9", card="#F6C431", ctext="#123B2C", cacc="#123B2C", hl="box"),
 "kesar":  dict(bg="#F39A1E", bg2="#E98712", text="#2B1407", accent="#FFFFFF", muted="#5A2E0D", card="#123B2C", ctext="#FFF7E6", cacc="#F6C431", hl="ink"),
 "ink":    dict(bg="#14213D", bg2="#0E1830", text="#FFFFFF", accent="#FCA311", muted="#C5CCDB", card="#FCA311", ctext="#14213D", cacc="#14213D", hl="box"),
 "kagaz":  dict(bg="#F7F0E1", bg2="#EFE4CC", text="#14213D", accent="#FCA311", muted="#5C6275", card="#14213D", ctext="#F7F0E1", cacc="#FCA311", hl="ink"),
 "kattha": dict(bg="#4A1426", bg2="#3A0F1E", text="#FFF4EC", accent="#F4B63F", muted="#E9C9CF", card="#F4B63F", ctext="#4A1426", cacc="#4A1426", hl="box"),
 "gulabi": dict(bg="#FBEDE6", bg2="#F5DFD4", text="#4A1426", accent="#F4B63F", muted="#7A4B55", card="#4A1426", ctext="#FBEDE6", cacc="#F4B63F", hl="ink"),
 "patta":  dict(bg="#16302B", bg2="#102521", text="#FFF8EC", accent="#E0803E", muted="#C3D3CB", card="#E0803E", ctext="#16302B", cacc="#16302B", hl="box"),
 "chandan":dict(bg="#F3E6CC", bg2="#EAD9B8", text="#16302B", accent="#E0803E", muted="#5E6B60", card="#16302B", ctext="#F3E6CC", cacc="#E0803E", hl="ink"),
 "baingan":dict(bg="#2D1B3D", bg2="#22142F", text="#FFFFFF", accent="#FFB703", muted="#D3C8E0", card="#FFB703", ctext="#2D1B3D", cacc="#2D1B3D", hl="box"),
 "lassi":  dict(bg="#F6F1EA", bg2="#ECE4D8", text="#2D1B3D", accent="#FFB703", muted="#6A5F74", card="#2D1B3D", ctext="#F6F1EA", cacc="#FFB703", hl="ink"),
 "kulhad": dict(bg="#2B1D17", bg2="#211611", text="#FFF3E2", accent="#E4572E", muted="#D9C6B1", card="#E4572E", ctext="#FFF3E2", cacc="#FFF3E2", hl="box"),
 "chai":   dict(bg="#F3E3CC", bg2="#EAD5B6", text="#2B1D17", accent="#E4572E", muted="#6E5848", card="#2B1D17", ctext="#F3E3CC", cacc="#E4572E", hl="ink"),
 "pine":   dict(bg="#0F3B33", bg2="#0A2E28", text="#FFFFFF", accent="#F2C14E", muted="#BFD6CF", card="#F2C14E", ctext="#0F3B33", cacc="#0F3B33", hl="box"),
 "sand":   dict(bg="#EFE2C6", bg2="#E5D3AE", text="#0F3B33", accent="#C8553D", muted="#5D6A63", card="#0F3B33", ctext="#EFE2C6", cacc="#F2C14E", hl="ink"),
 "moss":   dict(bg="#2F3B26", bg2="#252F1E", text="#FBF6EA", accent="#D96C3F", muted="#CDD3C0", card="#FBF6EA", ctext="#2F3B26", cacc="#D96C3F", hl="box"),
 "ivory":  dict(bg="#FBF6EA", bg2="#F1E9D6", text="#2F3B26", accent="#D96C3F", muted="#6B6F5F", card="#2F3B26", ctext="#FBF6EA", cacc="#F0B44C", hl="ink"),
 "neela":  dict(bg="#0E5E5A", bg2="#0A4C49", text="#FFFFFF", accent="#FFB4A2", muted="#CBE6E3", card="#FFE3D8", ctext="#0E5E5A", cacc="#E8573A", hl="box"),
 "coral":  dict(bg="#F26B4E", bg2="#E85A3D", text="#1E2B2A", accent="#FFFFFF", muted="#4A1F14", card="#0E5E5A", ctext="#FFFFFF", cacc="#FFD2C4", hl="ink"),
}
PAIR = os.environ.get("DWB_PAIR", "patta,chandan").split(",")
def palette_for(ep):
    return NAMED[PAIR[((ep - 1) // 3) % len(PAIR)]]

# ---------- simple line icons (stroke = currentColor) ----------
ICONS = {
 "growth": '<path d="M20 170 L80 110 L120 140 L200 50"/><path d="M160 50 H200 V90"/><path d="M20 200 H220"/>',
 "samosa": '<path d="M120 30 L210 180 Q120 205 30 180 Z"/><path d="M85 130 q10 8 20 0 M130 150 q10 8 20 0"/><path d="M60 215 H180"/>',
 "shop": '<path d="M30 80 L50 30 H190 L210 80 Z"/><path d="M30 80 q30 30 60 0 q30 30 60 0 q30 30 60 0"/><path d="M45 100 V200 H195 V100"/><path d="M95 200 V140 H145 V200"/>',
 "book": '<path d="M120 60 Q80 35 25 45 V185 Q80 175 120 200 Q160 175 215 185 V45 Q160 35 120 60 Z"/><path d="M120 60 V200"/>',
 "rupee": '<circle cx="120" cy="120" r="90"/><path d="M85 75 H155 M85 105 H155 M100 75 q55 0 45 40 q-10 25 -45 25 L150 170"/>',
 "clock": '<circle cx="120" cy="120" r="90"/><path d="M120 65 V120 L160 145"/>',
 "people": '<circle cx="85" cy="85" r="32"/><path d="M30 200 q55 -95 110 0"/><circle cx="165" cy="95" r="26"/><path d="M150 140 q50 -10 70 60"/>',
 "calendar": '<rect x="35" y="55" width="170" height="150" rx="16"/><path d="M35 100 H205 M80 35 V75 M160 35 V75"/><path d="M95 150 l20 20 l35 -40"/>',
 "bulb": '<path d="M120 30 a65 65 0 0 1 40 115 V175 H80 V145 a65 65 0 0 1 40 -115 Z"/><path d="M90 200 H150 M100 222 H140"/>',
 "target": '<circle cx="120" cy="120" r="90"/><circle cx="120" cy="120" r="55"/><circle cx="120" cy="120" r="18"/><path d="M120 120 L205 35 M175 35 H205 V65"/>',
 "chat": '<path d="M30 50 H210 V160 H110 L70 200 V160 H30 Z"/><path d="M70 95 H170 M70 125 H140"/>',
 "lock": '<rect x="45" y="105" width="150" height="110" rx="14"/><path d="M80 105 V75 a40 40 0 0 1 80 0 V105"/><circle cx="120" cy="160" r="12"/>',
 "camera": '<rect x="25" y="75" width="190" height="130" rx="18"/><path d="M80 75 L95 45 H145 L160 75"/><circle cx="120" cy="140" r="40"/><circle cx="120" cy="140" r="16"/><circle cx="185" cy="100" r="6"/>',
 "arrow": '<path d="M30 120 H200 M150 70 L200 120 L150 170"/>',
 "tiffin": '<rect x="60" y="70" width="120" height="40" rx="10"/><rect x="60" y="115" width="120" height="40" rx="10"/><rect x="60" y="160" width="120" height="40" rx="10"/><path d="M75 70 Q120 10 165 70"/><path d="M40 215 H200"/>',
 "mithai": '<path d="M30 150 H210 L195 205 H45 Z"/><circle cx="80" cy="120" r="30"/><circle cx="160" cy="120" r="30"/><path d="M120 55 L150 90 L120 125 L90 90 Z"/>',
 "gullak": '<ellipse cx="120" cy="135" rx="85" ry="75"/><path d="M95 62 H145"/><path d="M90 210 H150"/><circle cx="120" cy="25" r="14"/>',
 "loop": '<path d="M60 120 a60 60 0 1 1 30 52"/><path d="M60 175 L90 172 L84 142"/>',
}
def icon_img(name, color, size, sw=9):
    body = ICONS.get(name, ICONS["bulb"])
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 240 240">'
           f'<g fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")

FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def mixed_text(d, xy, text, font, fill):
    """Draw text, swapping in DejaVu for glyphs the display font lacks (e.g. arrows)."""
    from fontTools.ttLib import TTFont
    cmap = _cmap(font.path)
    x, y = xy
    for ch in text:
        f = font if (ord(ch) in cmap or ch == " ") else ImageFont.truetype(FALLBACK, int(font.size * 0.8))
        dy = 0 if f is font else int(font.size * 0.18)
        d.text((x, y + dy), ch, font=f, fill=fill); x += f.getlength(ch)
_CM = {}
def _cmap(path):
    if path not in _CM:
        from fontTools.ttLib import TTFont
        _CM[path] = set(TTFont(path).getBestCmap())
    return _CM[path]

def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def parse_line(line):
    """'Machine nahi, [ROZ 1%] behtar' -> [(text, highlighted)]"""
    out = []
    for part in re.split(r"(\[[^\]]+\])", line):
        if not part: continue
        if part.startswith("["): out.append((part[1:-1], True))
        else: out.append((part, False))
    return out

def fit_headline(lines, maxw, start=124, minsize=78):
    for size in range(start, minsize - 1, -2):
        f = F("InterDisplay-Black.otf", size)
        if all(f.getlength("".join(t for t, _ in parse_line(l))) <= maxw for l in lines):
            return f, size
    return F("InterDisplay-Black.otf", minsize), minsize

def make(spec, out):
    ep = int(spec.get("episode", 1)); P = palette_for(ep)
    img = Image.new("RGBA", (W, H), P["bg"]); d = ImageDraw.Draw(img)
    # soft vertical gradient
    c1, c2 = hexrgb(P["bg"]), hexrgb(P["bg2"])
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3)))
    L, R = 78, W - 78

    # ---- header: brand pill + tag pill ----
    y = Y0 + 44
    fb = F("Inter-SemiBold.otf", 30)
    brand = "DukaanWaliBaatein"
    bw = fb.getlength(brand) + 86
    d.rounded_rectangle([L, y, L + bw, y + 58], 29, fill=P["card"])
    # tiny shop glyph
    gi = icon_img("shop", P["ctext"], 40, 16)
    img.alpha_composite(gi, (int(L + 16), int(y + 9)))
    d.text((L + 64, y + 29), brand, font=fb, fill=P["ctext"], anchor="lm")
    tag = (spec.get("tag", "CASE STUDY").upper() + "  •  CASE STUDY")
    ft = F("Inter-SemiBold.otf", 24)
    tw = ft.getlength(tag) + 48
    d.rounded_rectangle([R - tw, y + 4, R, y + 54], 25, outline=P["muted"], width=3)
    d.text((R - tw / 2, y + 29), tag, font=ft, fill=P["muted"], anchor="mm")

    # ---- eyebrow ----
    y = Y0 + 190
    fe = F("Inter-Medium.otf", 36)
    d.text((L, y), spec.get("eyebrow", ""), font=fe, fill=P["muted"])

    # ---- headline ----
    lines = spec["headline"].split("\n")
    fh, size = fit_headline(lines, R - L)
    lh = int(size * 1.06)
    y = Y0 + 262
    for line in lines:
        x = L
        for text, hl in parse_line(line):
            w = fh.getlength(text)
            if hl:
                if P["hl"] in ("box", "boxmint"):
                    bxc = P["accent"]
                    d.rectangle([x - 8, y + size * 0.16, x + w + 8, y + size * 1.02], fill=bxc)
                    d.text((x, y), text, font=fh, fill=P["bg"])
                elif P["hl"] == "ink":
                    d.rectangle([x - 8, y + size * 0.16, x + w + 8, y + size * 1.02], fill=P["text"])
                    d.text((x, y), text, font=fh, fill=P["bg"])
                elif P["hl"] == "underline":
                    d.text((x, y), text, font=fh, fill=P["accent"])
                    d.rectangle([x, y + size * 0.97, x + w, y + size * 1.06], fill=P["accent"])
                else:
                    d.text((x, y), text, font=fh, fill=P["accent"])
            else:
                d.text((x, y), text, font=fh, fill=P["text"])
            x += w
        y += lh
    head_end = y

    # ---- big line icon (right) ----
    ic = icon_img(spec.get("icon", "bulb"), P["text"], 250, 8)
    iy = max(head_end + 20, Y0 + 760)
    img.alpha_composite(ic, (R - 250, int(iy)))
    # accent dot like a highlight on the icon
    d.ellipse([R - 52, iy + 168, R - 22, iy + 198], outline=P["accent"], width=6)

    # ---- stat card ----
    cy0, cy1 = Y0 + 1030, Y0 + 1232
    d.rounded_rectangle([L, cy0, R, cy1], 22, fill=P["card"])
    fs = F("InterDisplay-Black.otf", 96)
    mixed_text(d, (L + 40, cy0 + 22), spec.get("stat", ""), fs, P["cacc"])
    fc = F("Inter-Medium.otf", 28)
    d.text((L + 42, cy1 - 30), spec.get("stat_caption", ""), font=fc, fill=P["ctext"], anchor="ls")
    si = icon_img(spec.get("stat_icon", "arrow"), P["cacc"], 92, 12)
    img.alpha_composite(si, (R - 130, cy0 + 44))

    # ---- footer ----
    ff = F("Inter-SemiBold.otf", 26)
    fy = Y0 + 1300
    d.line([(L, fy - 22), (R, fy - 22)], fill=P["muted"], width=2)
    d.text((L, fy), "Kitaab: " + spec.get("book", ""), font=ff, fill=P["muted"], anchor="lm")
    d.text((R - 46, fy), "Poori kahani reel mein", font=ff, fill=P["muted"], anchor="rm")
    d.line([(R - 34, fy), (R - 2, fy)], fill=P["muted"], width=4); d.line([(R - 14, fy - 11), (R - 2, fy), (R - 14, fy + 11)], fill=P["muted"], width=4)

    # ---- outside 4:5 zone (visible on YouTube / full-screen): quiet branding ----
    fw = F("InterDisplay-Black.otf", 40)
    d.text((W / 2, 150), "Dukaan ki kahani  •  Kitaab ka sabak", font=F("Inter-SemiBold.otf", 32), fill=P["muted"], anchor="mm")
    d.text((W / 2, H - 150), f"EP {ep:02d}", font=fw, fill=P["text"], anchor="mm")
    img.convert("RGB").save(out, quality=95)
    return out

if __name__ == "__main__":
    make(json.load(open(sys.argv[1])), sys.argv[2])
