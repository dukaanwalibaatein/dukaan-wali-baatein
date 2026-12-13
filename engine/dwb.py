"""Dukaan Wali Baatein: reusable animation library.

An episode is a small Python file (episodes/epNN/story.py) that:
  1. defines PHRASES = [(start, end, "caption text"), ...] taken from the narration's word timings,
  2. defines TALK = [(character, start, end), ...] for lip movement while a character's quoted line plays,
  3. defines frame(t) -> PIL.Image using the helpers below,
  4. calls dwb.run(frame, total, PHRASES, sfx_times, out_path).
The narration itself is NOT mixed here: the rendered MP4 carries music + SFX only (ducked under speech),
and the narration is attached afterwards (Creative Claw add_audio_to_video, mix mode).
"""
import math, random, re, subprocess, wave, os, io
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import rig as RG
import world as WD

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
_fc = {}
def F(size, w="Bold"):
    k = (size, w)
    if k not in _fc:
        wt = {"Bold": "800", "Semi": "700", "Medium": "600"}[w]
        _fc[k] = ImageFont.truetype(os.path.join(HERE, "fonts", f"Baloo2-{wt}.ttf"), size)
    return _fc[k]

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def pop(t, t0, d=0.3):
    x = (t - t0) / d
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2

# ------------------------------------------------------------ cached backgrounds
_BG = {}
def bg(key, fn):
    if key not in _BG: _BG[key] = fn()
    return _BG[key]

# ------------------------------------------------------------ characters
TALK = []      # (name, start, end) set by the episode
def talk_mouth(name, t):
    for who, a, b in TALK:
        if who == name and a <= t <= b:
            k = int(t * 30)
            return ["talk1", "talk2", "talk3", "talk2", "talk1", "smile"][(k // 2 + int(5 * math.sin(k * 0.7))) % 6]
    return None

def face(t, off, mood="happy"):
    m = {"happy": dict(mth="smile", brow="happy"), "grin": dict(mth="grin", brow="happy"),
         "sad": dict(mth="sad", brow="sad", eye="sad"), "worried": dict(mth="flat", brow="sad"),
         "angry": dict(mth="flat", brow="angry"), "shock": dict(mth="o", brow="up"),
         "dream": dict(mth="grin", brow="up", eye="happy"), "neutral": dict(mth="smile", brow="neutral"),
         "shy": dict(mth="smirk", brow="sad"), "smirk": dict(mth="smirk", brow="happy")}[mood].copy()
    if "eye" not in m: m["eye"] = "blink" if RG.blink(t, off) else "open"
    return m

def pose(t, seed, mood="happy", **extra):
    p = RG.idle(t, seed); p.update(face(t, seed * 1.3, mood)); p.update(extra)
    return p

def put(img, name, scale, fx, fy, t, shadow=True, crop_y=None, **p):
    tm = talk_mouth(name, t)
    if tm: p["mth"] = tm
    im = RG.render(name, scale, **p)
    x = fx - 400 * scale; y = fy - 1158 * scale
    if shadow:
        sh = Image.new("RGBA", (int(260 * scale), int(40 * scale)), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((0, 0, sh.width - 1, sh.height - 1), fill=(40, 25, 15, 60))
        img.alpha_composite(sh, (int(fx - sh.width / 2), int(fy - sh.height / 2 + 6 * scale)))
    if crop_y is not None:
        cut = int(crop_y - y)
        if cut <= 0: return
        im = im.crop((0, 0, im.width, min(im.height, cut)))
    img.alpha_composite(im, (int(x), int(y)))

def walker(img, name, t, t0, x0, x1, dur, fy=1700, scale=0.62, mood="happy", seed=0.0, lprop="", **rest):
    p = max(0.0, min(1.0, (t - t0) / dur)); x = lerp(x0, x1, ease(p) if rest.get("smooth") else p)
    if 0 < p < 1:
        ph = (t + seed) * 2 * math.pi * 1.5
        bob = -abs(math.sin(ph)) * 10 * scale / 0.7
        fac = 1 if x1 > x0 else -1
        sm = {"sad": "sad", "worried": "worried"}.get(mood, "happy")
        im = RG.render_side(name, scale, ph, fac, sm, RG.blink(t, seed), 0, lprop)
        sh = Image.new("RGBA", (int(220 * scale), int(36 * scale)), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((0, 0, sh.width - 1, sh.height - 1), fill=(40, 25, 15, 60))
        img.alpha_composite(sh, (int(x - sh.width / 2), int(fy - sh.height / 2 + 6 * scale)))
        img.alpha_composite(im, (int(x - 400 * scale), int(fy + bob - 1150 * scale)))
        return x
    put(img, name, scale, x, fy, t, **pose(t, seed, mood, **{k: v for k, v in rest.items() if k != "smooth"}))
    return x

def camera(img, z, cx, cy):
    w, h = W / z, H / z
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)

# ------------------------------------------------------------ overlays
def _shadowed(c, w, h, r=30):
    shd = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(shd).rounded_rectangle((8, 14, w + 8, h + 14), r, fill=(70, 50, 30, 70))
    c.alpha_composite(shd.filter(ImageFilter.GaussianBlur(8)))

def card(img, t, t0, title, big, sub=None, y=560, col="#D8423A", w=860, big_col="#3A2C24", rot=-2):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    hgt = 300 if sub else 230
    c = Image.new("RGBA", (w + 20, hgt + 24), (0, 0, 0, 0)); _shadowed(c, w, hgt); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, hgt), 30, fill="#FFFFFF", outline="#E2D6C6", width=3)
    tw_ = d.textlength(title, font=F(34, "Semi"))
    d.rounded_rectangle((w / 2 - tw_ / 2 - 24, 30, w / 2 + tw_ / 2 + 24, 86), 28, fill=col)
    d.text((w / 2, 61), title, font=F(34, "Semi"), fill="#FFFFFF", anchor="mm")
    d.text((w / 2, 150), big, font=F(66), fill=big_col, anchor="mm")
    if sub: d.text((w / 2, 232), sub, font=F(44, "Medium"), fill="#8A7766", anchor="mm")
    s = max(0.05, a); c2 = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    c2 = c2.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c2, (int(540 - c2.width / 2), int(y - c2.height / 2)))

def stamp(img, t, t0, text, y=520, dur=2.3, x=540, col="#FFC83D", bgc="#3F3A37", size=84, rot=-5):
    if t < t0 or t > t0 + dur: return
    a = ease((t - t0) / 0.22); out = ease((t0 + dur - t) / 0.25)
    f = F(size); tw = ImageDraw.Draw(img).textlength(text, font=f)
    s = Image.new("RGBA", (int(tw + 110), int(size * 2.4)), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((0, 0, s.width - 1, s.height - 1), s.height // 2, fill=bgc)
    d.text((s.width / 2, s.height / 2 + size * 0.07), text, font=f, fill=col, anchor="mm")
    s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    k = (1.5 - 0.5 * a) * (0.6 + 0.4 * out)
    s = s.resize((max(1, int(s.width * k)), max(1, int(s.height * k))))
    if out < 1: s.putalpha(s.getchannel("A").point(lambda v: int(v * out)))
    img.alpha_composite(s, (int(x - s.width / 2), int(y - s.height / 2)))

def big_text(img, t, t0, text, y, size=150, col="#FFD54A", x=540):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    f = F(size); tmp = Image.new("RGBA", (W, int(size * 2)), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    d.text((540, size), text, font=f, fill=col, anchor="mm", stroke_width=max(6, size // 11), stroke_fill="#2E2622")
    s = max(0.05, a); tmp = tmp.resize((max(1, int(W * s)), max(1, int(tmp.height * s))))
    img.alpha_composite(tmp, (int(x - tmp.width / 2), int(y - tmp.height / 2)))

def name_tag(img, t, t0, text, x, y, col="#2F7FCF", dur=None):
    if dur and t > t0 + dur: return
    a = pop(t, t0, 0.3)
    if a <= 0: return
    f = F(40); tw = ImageDraw.Draw(img).textlength(text, font=f)
    c = Image.new("RGBA", (int(tw + 60), 110), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, c.width - 1, 76), 20, fill=col, outline="#2B211C", width=5)
    cd.polygon([(c.width / 2 - 16, 74), (c.width / 2 + 16, 74), (c.width / 2, 104)], fill=col, outline="#2B211C")
    cd.text((c.width / 2, 39), text, font=f, fill="#FFFFFF", anchor="mm")
    s = max(0.05, a); c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    img.alpha_composite(c, (int(x - c.width / 2), int(y - c.height)))

def label(img, text, t, t0, y=236):
    a = ease((t - t0) / 0.25)
    if a <= 0: return
    f = F(40, "Semi"); tw = ImageDraw.Draw(img).textlength(text, font=f)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    yy = y - (1 - a) * 20
    od.rounded_rectangle((540 - tw / 2 - 30, yy - 34, 540 + tw / 2 + 30, yy + 34), 34, fill=(63, 58, 55, int(225 * a)))
    od.text((540, yy + 4), text, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    img.alpha_composite(ov)

def sparkle(img, t, pts, r0=36):
    d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(pts):
        r = r0 * (0.45 + 0.55 * abs(math.sin(t * 4 + k)))
        d.polygon([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)],
                  fill="#FFFFFF", outline="#F2C230")

def icon(img, kind, x, y, t, t0, size=1.0, dur=None):
    if dur and t > t0 + dur: return
    a = pop(t, t0, 0.3)
    if a <= 0: return
    s = size * max(0.05, a); d = ImageDraw.Draw(img); y = y + 6 * math.sin(t * 5)
    if kind == "sweat":
        r = 30 * s; yy = y + ((t - t0) * 40) % 30
        d.polygon([(x, yy - r * 1.6), (x - r, yy), (x + r, yy)], fill="#8FD3FF")
        d.ellipse((x - r, yy - r, x + r, yy + r), fill="#8FD3FF", outline="#3A6E8F", width=3)
        d.ellipse((x - r * 0.4, yy - r * 0.5, x - r * 0.05, yy - r * 0.1), fill="#FFFFFF")
    elif kind in ("?", "!"):
        r = 46 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill="#FFFFFF", outline="#3A2C24", width=5)
        d.text((x, y + 4 * s), kind, font=F(int(70 * s) + 1), fill="#E8573A" if kind == "!" else "#2F7FCF", anchor="mm")
    elif kind == "hearts":
        for k in range(3):
            p = ((t - t0) * 0.8 + k / 3) % 1.0
            hx = x + (k - 1) * 34 + 10 * math.sin(p * 6 + k); hy = y - p * 140; r = 18 * s * (1 - p * 0.3); al = int(255 * (1 - p))
            col = (240, 86, 110, al)
            d.ellipse((hx - r, hy - r, hx, hy), fill=col); d.ellipse((hx, hy - r, hx + r, hy), fill=col)
            d.polygon([(hx - r, hy - r / 2), (hx + r, hy - r / 2), (hx, hy + r * 0.9)], fill=col)
    elif kind == "bulb":
        r = 40 * s
        for k in range(8):
            ang = k * math.pi / 4; l1, l2 = r * 1.25, r * (1.6 + 0.15 * math.sin(t * 8))
            d.line((x + l1 * math.cos(ang), y + l1 * math.sin(ang), x + l2 * math.cos(ang), y + l2 * math.sin(ang)), fill="#FFC83D", width=5)
        d.ellipse((x - r, y - r, x + r, y + r), fill="#FFE27A", outline="#3A2C24", width=5)
        d.rectangle((x - r * 0.45, y + r * 0.8, x + r * 0.45, y + r * 1.3), fill="#9AA3A8", outline="#3A2C24", width=4)
    elif kind == "zzz":
        for k in range(3):
            p = ((t - t0) * 0.6 + k / 3) % 1.0
            d.text((x + k * 30 + p * 40, y - p * 120), "z", font=F(int((40 + k * 10) * s)), fill=(91, 127, 216, int(255 * (1 - p))), stroke_width=4, stroke_fill="#FFFFFF")
    elif kind == "check":
        r = 46 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill="#2E8B57", outline="#3A2C24", width=5)
        d.line([(x - r * 0.45, y), (x - r * 0.1, y + r * 0.35), (x + r * 0.5, y - r * 0.35)], fill="#FFFFFF", width=int(10 * s) + 1)
    elif kind == "cross":
        r = 46 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill="#D8423A", outline="#3A2C24", width=5)
        d.line([(x - r * 0.4, y - r * 0.4), (x + r * 0.4, y + r * 0.4)], fill="#FFFFFF", width=int(10 * s) + 1)
        d.line([(x + r * 0.4, y - r * 0.4), (x - r * 0.4, y + r * 0.4)], fill="#FFFFFF", width=int(10 * s) + 1)

def hearts_rise(img, t, t0, x, y):
    d = ImageDraw.Draw(img)
    for k in range(6):
        p = ((t - t0) * 0.7 + k / 6) % 1.0
        hx = x + 70 * math.sin(k * 2.1 + p * 3); hy = y - p * 420; r = 26 * (1 - p * 0.4); al = int(255 * (1 - p))
        col = [(255, 90, 120, al), (255, 200, 60, al), (90, 170, 255, al)][k % 3]
        d.ellipse((hx - r, hy - r, hx, hy), fill=col); d.ellipse((hx, hy - r, hx + r, hy), fill=col)
        d.polygon([(hx - r, hy - r / 2), (hx + r, hy - r / 2), (hx, hy + r * 0.9)], fill=col)

def flash(img, t, t0, dur=0.25):
    if t0 <= t < t0 + dur:
        a = int(200 * (1 - (t - t0) / dur))
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, a)))

def book_card(img, t, t0, line1, line2, author, points, c1="#D9653B", c2="#2F8F80", y=900):
    a = ease((t - t0) / 0.5)
    c = Image.new("RGBA", (900, 1080), (0, 0, 0, 0)); _shadowed(c, 884, 1060, 34); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 884, 1060), 34, fill="#FFFFFF", outline="#E2D6C6", width=3)
    cd.rounded_rectangle((262, 60, 622, 132), 36, fill="#3F3A37"); cd.text((442, 98), "AAJ KI KITAAB", font=F(44, "Semi"), fill="#FFC83D", anchor="mm")
    cd.line((210, 162, 674, 162), fill="#8B5E3C", width=4)
    for txt, yy, col in ((line1, 280, c1), (line2, 400, c2)):
        size = 124
        while cd.textlength(txt, font=F(size)) > 800: size -= 6
        cd.text((442, yy), txt, font=F(size), fill=col, anchor="mm")
    cd.text((442, 500), "— " + author, font=F(44, "Medium"), fill="#5A4636", anchor="mm")
    for i, (l, wgt) in enumerate(points):
        la = ease((t - t0 - 0.6 - i * 0.45) / 0.3)
        if la > 0 and l: cd.text((442, 630 + i * 78), l, font=F(48, wgt), fill=(43, 33, 28, int(255 * la)), anchor="mm")
    c = c.rotate(-1.5 + 0.8 * math.sin(t * 1.1), expand=True, resample=Image.BICUBIC)   # gentle sway: never a frozen card
    img.alpha_composite(c, (int(540 - c.width / 2), int(y - c.height / 2 + (1 - a) * 320 + 8 * math.sin(t * 1.6))))

def comment_card(img, t, t0, y=560, lines=("Kya aapne bhi kabhi", "aisa kuch try kiya hai?")):
    a = pop(t, t0, 0.45)
    if a <= 0: return
    c = Image.new("RGBA", (940, 470), (0, 0, 0, 0)); _shadowed(c, 924, 450, 36); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 924, 450), 36, fill="#FFFFFF", outline="#E2D6C6", width=3)
    d.rounded_rectangle((50, 50, 190, 150), 26, fill="#2F7FCF", outline="#2B211C", width=5)
    d.polygon([(80, 146), (120, 146), (76, 186)], fill="#2F7FCF", outline="#2B211C")
    for k in range(3): d.ellipse((82 + k * 34, 92, 100 + k * 34, 110), fill="#FFFFFF")
    d.text((230, 104), "Comment kijiye", font=F(70), fill="#3A2C24", anchor="lm")
    for k, ln in enumerate(lines):
        d.text((462, 255 + k * 75 - (len(lines) - 2) * 30), ln, font=F(52, "Medium"), fill="#4A3A30", anchor="mm")
    s = max(0.05, a) * (1 + 0.03 * math.sin(t * 6)); c = c.resize((int(c.width * s), int(c.height * s)))
    img.alpha_composite(c, (int(540 - c.width / 2), int(y - c.height / 2)))

def panel(w, h, r=30, fill="#FFFFFF"):
    c = Image.new("RGBA", (w + 24, h + 28), (0, 0, 0, 0)); _shadowed(c, w, h, r)
    ImageDraw.Draw(c).rounded_rectangle((0, 0, w, h), r, fill=fill, outline="#E2D6C6", width=3)
    return c

def paste_pop(img, c, t, t0, cx, cy, rot=0.0):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    s = max(0.05, a); c2 = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    if rot: c2 = c2.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c2, (int(cx - c2.width / 2), int(cy - c2.height / 2)))

# ------------------------------------------------------------ watermark + captions
def _wm():
    f = F(34); d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    w1 = d.textlength("Dukaan", font=f); w2 = d.textlength("WaliBaatein", font=f)
    pad = 30; wd = int(pad + w1 + w2 + pad); im = Image.new("RGBA", (wd, 74), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((0, 0, wd - 1, 73), 37, fill=(63, 58, 55, 220))
    dd.text((pad, 40), "Dukaan", font=f, fill="#FFFFFF", anchor="lm")
    dd.text((pad + w1, 40), "WaliBaatein", font=f, fill="#FFC83D", anchor="lm")
    return im
WM = None
CAPS = []; HL = re.compile(r"(?!)")
def set_captions(phrases, highlight_words):
    """phrases: [(start, end, text)]; long ones split in two; min 0.6 s; never overlapping."""
    global CAPS, HL
    HL = re.compile("(" + "|".join(re.escape(w) for w in sorted(highlight_words, key=len, reverse=True)) + ")") if highlight_words else re.compile(r"(?!)")
    out = []
    for a, b, txt in phrases:
        if len(txt) > 30:
            ws = txt.split(); h = len(ws) // 2
            mid = a + (b - a) * len(" ".join(ws[:h])) / len(txt)
            out += [(a, mid, " ".join(ws[:h])), (mid, b, " ".join(ws[h:]))]
        else:
            out.append((a, b, txt))
    for k in range(len(out)):
        a, b, txt = out[k]; nxt = out[k + 1][0] if k + 1 < len(out) else b + 1
        out[k] = (a, min(max(b + 0.15, a + 0.6), nxt - 0.02), txt)
    CAPS = out

def caption(img, t):
    cur = None
    for a, b, c in CAPS:
        if a - 0.05 <= t < b: cur = (a, c)
    if not cur: return
    a0, text = cur
    f = F(68); d = ImageDraw.Draw(img)
    parts = [p for p in HL.split(text) if p]
    tw = sum(d.textlength(p, font=f) for p in parts)
    k = ease((t - a0 + 0.05) / 0.12)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    y = 1585 + (1 - k) * 12; x = 540 - tw / 2
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.text((540 - tw / 2 + 4, y + 10), text, font=f, fill=(40, 25, 15, int(110 * k)), anchor="lm", stroke_width=9, stroke_fill=(40, 25, 15, int(110 * k)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    for p in parts:
        col = (255, 200, 61, int(255 * k)) if HL.fullmatch(p) else (255, 255, 255, int(255 * k))
        od.text((x, y), p, font=f, fill=col, anchor="lm", stroke_width=9, stroke_fill=(46, 38, 34, int(255 * k))); x += d.textlength(p, font=f)
    img.alpha_composite(ov)

def finish(img, t, cut_t=None, punch_times=()):
    """Snap-zoom on cuts + punch-ins, watermark, caption."""
    global WM
    if WM is None: WM = _wm()
    z = 1.0
    if cut_t is not None and t - cut_t < 0.28 and cut_t > 0.1: z = 1.0 + 0.06 * (1 - ease((t - cut_t) / 0.28))
    for p0 in punch_times:
        x = (t - p0) / 0.55
        if 0 <= x <= 1: z = max(z, 1 + 0.07 * math.sin(math.pi * x) ** 0.8)
    if z > 1.001: img = camera(img, z, 540, 900)
    img.alpha_composite(WM, (W - WM.width - 36, 44))
    caption(img, t)
    return img.convert("RGB")

# ------------------------------------------------------------ audio bed (music + sfx, ducked under speech)
SR = 44100
def audio_bed(total, speech, pops, whooshes, out_wav, seed=3, base=146.83, bpm=98, music_gain=0.0, sfx_gain=0.5, hits=()):
    """Owner rule: NO background music (music_gain=0) and SFX at half volume (sfx_gain=0.5) by default."""
    N = int((total + 0.3) * SR); rng = np.random.default_rng(seed); t = np.arange(N) / SR
    music = np.zeros(N); sfx = np.zeros(N)
    def add(buf, sig, t0, g):
        i = int(max(0, t0) * SR); e = min(N, i + len(sig))
        if e > i: buf[i:e] += g * sig[:e - i]
    def ks(freq, dur, decay=0.996):
        n = int(SR / freq); b = rng.uniform(-1, 1, n); L = int(SR * dur); y = np.zeros(L)
        for k in range(L): y[k] = b[k % n]; b[k % n] = decay * 0.5 * (b[k % n] + b[(k + 1) % n])
        return y
    f = lambda st: base * 2 ** (st / 12)
    for st, a in [(0, 0.04), (7, 0.028), (12, 0.022)]:
        fr = f(st); music += a * (np.sin(2 * np.pi * fr * t) + 0.35 * np.sin(4 * np.pi * fr * t)) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.2 * t))
    beat = 60 / bpm; pat = [12, 9, 7, 9, 12, 14, 16, 14, 12, 9, 7, 4, 7, 9, 7, 4]; cache = {}
    k = 0; tt = 0.4
    while tt < total - 1.5:
        s = pat[k % 16]
        if k % 8 != 7:
            if s not in cache: cache[s] = ks(f(s) * 2, 1.0)
            add(music, cache[s], tt, 0.16)
        L = int(0.25 * SR); tl = np.arange(L) / SR
        th = (np.sin(2 * np.pi * (120 * np.exp(-tl * 9) + 55) * tl) * np.exp(-tl * 13) * 0.3) if k % 4 in (0, 2) else (np.sin(2 * np.pi * 560 * tl) * np.exp(-tl * 45) * 0.09)
        add(music, th, tt, 1.0); k += 1; tt += beat / 2
    fade = np.ones(N); fl = int(SR * 1.2); fade[:fl] = np.linspace(0, 1, fl); fade[-int(SR * 1.8):] = np.linspace(1, 0, int(SR * 1.8))
    music *= fade; music = music / np.abs(music).max() * 0.8
    # duck under speech windows (no narration in this file, so we automate the gain)
    g = np.ones(N)
    for a, b in speech:
        i0, i1 = int(max(0, a - 0.08) * SR), int(min(total, b + 0.15) * SR); g[i0:i1] = 0.42
    from numpy.lib.stride_tricks import sliding_window_view
    ker = int(0.12 * SR); g = np.convolve(g, np.ones(ker) / ker, "same")
    music *= g
    L = int(0.09 * SR); tl = np.arange(L) / SR
    popsig = np.sin(2 * np.pi * (500 + 5000 * tl) * tl) * np.exp(-tl * 45)
    Wn = int(0.28 * SR); tw = np.arange(Wn) / SR
    noise = rng.normal(0, 1, Wn); noise = np.convolve(noise, np.ones(30) / 30, "same"); whoosh = noise * np.sin(np.pi * tw / 0.28) ** 2
    for p in pops: add(sfx, popsig, p, 0.22)
    for c in whooshes: add(sfx, whoosh, max(0, c - 0.12), 0.05)
    # dramatic hits for hooks: ("boom", t) low sub-drop, ("glass", t) smash, ("riser", t) noise swell ending at t
    for kind, ht in hits:
        if kind == "boom":
            L = int(1.2 * SR); tl = np.arange(L) / SR
            sig = np.sin(2 * np.pi * (38 + 90 * np.exp(-tl * 7)) * tl) * np.exp(-tl * 3.2) * 0.9
            sig[:int(0.012 * SR)] += rng.normal(0, 0.6, int(0.012 * SR))
            add(sfx, sig, ht, 1.0)
        elif kind == "glass":
            L = int(0.9 * SR); tl = np.arange(L) / SR
            n = rng.normal(0, 1, L); hp = n - np.convolve(n, np.ones(6) / 6, "same")
            sig = hp * np.exp(-tl * 6) * 0.7
            for k in range(26):
                f0 = rng.uniform(2500, 7500); t0 = rng.uniform(0, 0.5); i0 = int(t0 * SR); Lk = int(0.12 * SR)
                tk = np.arange(Lk) / SR; tink = np.sin(2 * np.pi * f0 * tk) * np.exp(-tk * 40) * rng.uniform(0.15, 0.4)
                sig[i0:i0 + Lk] += tink[:len(sig[i0:i0 + Lk])]
            tb = np.arange(int(0.5 * SR)) / SR; sig[:len(tb)] += np.sin(2 * np.pi * (60 + 80 * np.exp(-tb * 10)) * tb) * np.exp(-tb * 7) * 0.8
            add(sfx, sig, ht, 1.0)
        elif kind == "riser":
            L = int(1.0 * SR); tl = np.arange(L) / SR
            n = rng.normal(0, 1, L); n = np.convolve(n, np.ones(8) / 8, "same")
            add(sfx, n * (tl / tl[-1]) ** 2 * 0.35, ht - 1.0, 1.0)
    mix = 0.30 * music_gain * music + 0.55 * sfx_gain * sfx
    w = wave.open(out_wav, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

def run(frame, total, out_mp4, bed_wav, preview=None):
    if preview:
        for ts in preview: frame(float(ts)).save(f"prev_{ts}.jpg", quality=85)
        return
    n = int(total * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", bed_wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(frame(k / FPS).tobytes())
        if k % 300 == 0: print(k, n, flush=True)
    p.stdin.close(); p.wait()
