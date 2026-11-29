import json, math, subprocess, sys, random, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import rig as RG
import sets as S

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(size, w="Bold"):
    k = (size, w)
    if k not in _fc:
        wt = {"Bold": "800", "Semi": "700", "Medium": "600"}[w]
        _fc[k] = ImageFont.truetype(f"/root/.fonts/Baloo2-{wt}.ttf", size)
    return _fc[k]

TM = json.load(open("timing.json"))
def st(i): return TM[i]["start"]
def en(i): return TM[i]["end"]
def ph(i, k): return TM[i]["phr"][k][0]
TOTAL = round(en(len(TM) - 1) + 1.4, 2)
CUT = [0.0] + [(en(i - 1) + st(i)) / 2 for i in range(1, len(TM))]   # cut points between sentences

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def pop(t, t0, d=0.3):
    x = (t - t0) / d
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2   # ease-out-back

# ---------------- static layers ----------------
BG = {}
def bg(key):
    if key not in BG:
        k = key.split(":")
        if k[0] == "street":
            BG[key] = S.street2(k[1], float(k[2]), k[3] == "1", k[4] == "1")
        elif k[0] == "front":
            BG[key] = S.street2_front(k[1] == "1")
        elif k[0] == "cu":
            BG[key] = S.interior(k[1], k[2]).filter(ImageFilter.GaussianBlur(9))
        elif k[0] == "cufront":
            BG[key] = S.svg(S.counter2(60, 1020, 1440, 1990))
    return BG[key]

import wave as _wave, numpy as _np
_w = _wave.open("narration.wav"); _a = _np.frombuffer(_w.readframes(_w.getnframes()), _np.int16).astype(float) / 32768; _sr = _w.getframerate()
_hop = _sr // 30
ENV = _np.array([_np.sqrt(_np.mean(_a[k*_hop:(k+1)*_hop] ** 2)) for k in range(len(_a) // _hop)]); ENV = ENV / ENV.max()
def pend(i, k): return TM[i]["phr"][k][1]
TALK = [("pappu", ph(5, 1), en(5)), ("pappu", ph(7, 1), en(7)), ("pappu", ph(18, 1), en(18)),
        ("munna", ph(10, 1), en(10)), ("munna", ph(19, 1), en(19))]
CUR = {"t": 0.0}
def talk_mouth(name, t):
    for who, a, b in TALK:
        if who == name and a <= t <= b:
            k = int(t * 30)
            v = ENV[k] if k < len(ENV) else 0
            if v < 0.08: return "smile"
            return ["talk1", "talk2", "talk3"][min(2, int(v * 3.2))] if (k % 5) != 4 else "talk1"
    return None

def put_char(img, name, scale, fx, fy, shadow=True, crop_y=None, **pose):
    tm = talk_mouth(name, CUR["t"])
    if tm: pose["mth"] = tm
    im = RG.render(name, scale, **pose)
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

def camera(img, z, cx, cy):
    w, h = W / z, H / z
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)

def face(t, off, mood="happy"):
    m = {"happy": dict(mth="smile", brow="happy"), "grin": dict(mth="grin", brow="happy"),
         "sad": dict(mth="sad", brow="sad", eye="sad"), "worried": dict(mth="flat", brow="sad"),
         "dream": dict(mth="grin", brow="up", eye="happy"), "neutral": dict(mth="smile", brow="neutral"),
         "shy": dict(mth="smirk", brow="sad")}[mood].copy()
    if "eye" not in m: m["eye"] = "blink" if RG.blink(t, off) else "open"
    return m

def idle(t, seed=0.0):
    return RG.idle(t, seed)

def flies(img, t, cx, cy, n=3):
    d = ImageDraw.Draw(img)
    for k in range(n):
        a = t * (3 + k) + k * 2.1
        x = cx + math.cos(a) * (60 + 25 * k); y = cy + math.sin(a * 1.3) * (40 + 10 * k)
        d.ellipse((x - 14, y - 22, x - 1, y - 8), fill="#E3ECF0", outline="#2B211C", width=2)
        d.ellipse((x + 1, y - 22, x + 14, y - 8), fill="#E3ECF0", outline="#2B211C", width=2)
        d.ellipse((x - 10, y - 8, x + 10, y + 8), fill="#1E1A18")

# ---------------- overlays ----------------
def label(img, text, t, t0):
    a = ease((t - t0) / 0.25)
    if a <= 0: return
    f = F(40, "Semi"); d = ImageDraw.Draw(img)
    tw = d.textlength(text, font=f)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    y = 236 - (1 - a) * 20
    od.rounded_rectangle((540 - tw / 2 - 30, y - 34, 540 + tw / 2 + 30, y + 34), 34, fill=(63, 58, 55, int(225 * a)))
    od.text((540, y + 4), text, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    img.alpha_composite(ov)

def card(img, t, t0, title, big, sub=None, y=560, col="#D8423A", w=860):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    hgt = 300 if sub else 230
    c = Image.new("RGBA", (w + 20, hgt + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    shd = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle((8, 14, w + 8, hgt + 14), 30, fill=(70, 50, 30, 70))
    c.alpha_composite(shd.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, hgt), 30, fill="#FFFFFF", outline="#E2D6C6", width=3)
    tw_ = d.textlength(title, font=F(34, "Semi"))
    d.rounded_rectangle((w / 2 - tw_ / 2 - 24, 30, w / 2 + tw_ / 2 + 24, 86), 28, fill=col)
    d.text((w / 2, 61), title, font=F(34, "Semi"), fill="#FFFFFF", anchor="mm")
    d.text((w / 2, 150), big, font=F(66), fill="#3A2C24", anchor="mm")
    if sub: d.text((w / 2, 232), sub, font=F(44, "Medium"), fill="#8A7766", anchor="mm")
    s = max(0.05, a)
    c2 = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    c2 = c2.rotate(-2, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c2, (int(540 - c2.width / 2), int(y - c2.height / 2)))

def stamp(img, t, t0, text, y=520, dur=2.3):
    if t < t0 or t > t0 + dur: return
    a = ease((t - t0) / 0.22); out = ease((t0 + dur - t) / 0.25)
    s = Image.new("RGBA", (820, 210), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((0, 0, 819, 209), 104, fill="#3F3A37")
    d.text((410, 116), text, font=F(84), fill="#FFC83D", anchor="mm")
    s = s.rotate(-5, expand=True, resample=Image.BICUBIC)
    k = (1.5 - 0.5 * a) * (0.6 + 0.4 * out)
    s = s.resize((int(s.width * k), int(s.height * k)))
    if out < 1:
        s.putalpha(s.getchannel("A").point(lambda v: int(v * out)))
    img.alpha_composite(s, (int(540 - s.width / 2), int(y - s.height / 2)))

def big_text(img, t, t0, text, y, size=150, col="#FFD54A"):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    f = F(size); tmp = Image.new("RGBA", (W, size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    d.text((540, size), text, font=f, fill=col, anchor="mm", stroke_width=max(6, size // 11), stroke_fill="#2E2622")
    s = max(0.05, a); tmp = tmp.resize((int(W * s), int(tmp.height * s)))
    img.alpha_composite(tmp, (int(540 - tmp.width / 2), int(y - tmp.height / 2)))

def name_tag(img, t, t0, text, x, y, col="#2F7FCF"):
    a = pop(t, t0, 0.3)
    if a <= 0: return
    f = F(40); d = ImageDraw.Draw(img); tw = d.textlength(text, font=f)
    c = Image.new("RGBA", (int(tw + 60), 110), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, c.width - 1, 76), 20, fill=col, outline="#2B211C", width=5)
    cd.polygon([(c.width / 2 - 16, 74), (c.width / 2 + 16, 74), (c.width / 2, 104)], fill=col, outline="#2B211C")
    cd.text((c.width / 2, 39), text, font=f, fill="#FFFFFF", anchor="mm")
    s = max(0.05, a); c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    img.alpha_composite(c, (int(x - c.width / 2), int(y - c.height)))

MACH = S.svg('<g transform="translate(150,160) scale(0.9)">'
             '<rect x="-120" y="-110" width="240" height="220" rx="24" fill="#C9D3DB" stroke="#2B211C" stroke-width="7"/>'
             '<rect x="-90" y="-80" width="120" height="80" rx="10" fill="#8FD3FF" stroke="#2B211C" stroke-width="5"/>'
             '<circle cx="70" cy="-55" r="22" fill="#D8423A" stroke="#2B211C" stroke-width="5"/><circle cx="70" cy="5" r="16" fill="#F2C230" stroke="#2B211C" stroke-width="5"/>'
             '<rect x="-100" y="30" width="200" height="50" rx="10" fill="#8B98A3" stroke="#2B211C" stroke-width="5"/></g>', 300, 330)
def thought(img, t, t0, x, y, q=False):
    a = pop(t, t0, 0.4)
    if a <= 0: return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for dx, dy, r in [(-200, 280, 20), (-150, 215, 32)]:
        d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill="#FFFFFF", outline="#2B211C", width=5)
    R = 220 * a
    d.ellipse((x - R, y - R * 0.86, x + R, y + R * 0.86), fill="#FFFFFF", outline="#2B211C", width=6)
    img.alpha_composite(ov)
    if a > 0.5:
        m = MACH.resize((int(300 * a), int(330 * a)))
        img.alpha_composite(m, (int(x - m.width / 2), int(y - m.height / 2 + 6 * math.sin(t * 3))))
        sparkle(img, t, [(x - 150 + k * 150, y - 150 + 10 * math.sin(t * 4 + k)) for k in range(3)], 22)

def sparkle(img, t, pts, r0=36):
    d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(pts):
        r = r0 * (0.45 + 0.55 * abs(math.sin(t * 4 + k)))
        d.polygon([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)],
                  fill="#FFFFFF", outline="#F2C230")

def hearts(img, t, t0, x, y):
    d = ImageDraw.Draw(img)
    for k in range(6):
        p = ((t - t0) * 0.7 + k / 6) % 1.0
        hx = x + 70 * math.sin(k * 2.1 + p * 3); hy = y - p * 420; r = 26 * (1 - p * 0.4); al = int(255 * (1 - p))
        col = [(255, 90, 120, al), (255, 200, 60, al), (90, 170, 255, al)][k % 3]
        d.ellipse((hx - r, hy - r, hx, hy), fill=col); d.ellipse((hx, hy - r, hx + r, hy), fill=col)
        d.polygon([(hx - r, hy - r / 2), (hx + r, hy - r / 2), (hx, hy + r * 0.9)], fill=col)

def graph(img, t, t0):
    a = pop(t, t0, 0.4)
    if a <= 0: return
    c = Image.new("RGBA", (920, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    shd = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle((8, 14, 908, 754), 32, fill=(70, 50, 30, 70))
    c.alpha_composite(shd.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 900, 740), 32, fill="#FFFFFF", outline="#E2D6C6", width=3)
    d.rounded_rectangle((270, 30, 630, 96), 33, fill="#3F3A37"); d.text((450, 66), "1 SAAL KA HISAAB", font=F(40, "Semi"), fill="#FFC83D", anchor="mm")
    x0, y0, x1, y1 = 100, 600, 780, 170
    d.line((x0, y0, x1, y0), fill="#2B211C", width=5); d.line((x0, y0, x0, y1 - 20), fill="#2B211C", width=5)
    pu = ease((t - st(21)) / 2.6); pd = ease((t - st(22)) / 2.0)
    up, dn = [], []
    for i in range(101):
        f = i / 100
        if f <= pu: up.append((x0 + (x1 - x0) * f, y0 - (y0 - y1) * (1.01 ** (365 * f)) / 37.78))
        if f <= pd: dn.append((x0 + (x1 - x0) * f, y0 - (y0 - y1) * (0.99 ** (365 * f)) / 37.78))
    d.line((x0, y0 - (y0 - y1) / 37.78, x1, y0 - (y0 - y1) / 37.78), fill="#B9AFA4", width=3)
    d.text((x0 + 10, y0 - (y0 - y1) / 37.78 - 30), "Aaj: 1x", font=F(30, "Medium"), fill="#8A7E74")
    if len(up) > 1: d.line(up, fill="#2E8B57", width=13, joint="curve")
    if len(dn) > 1: d.line(dn, fill="#D8423A", width=13, joint="curve")
    if pu > 0.97:
        d.rounded_rectangle((560, 120, 880, 220), 20, fill="#2E8B57"); d.text((720, 170), "+1% = 37x", font=F(50), fill="#FFF8E8", anchor="mm")
    if pd > 0.97:
        d.rounded_rectangle((560, 470, 880, 566), 20, fill="#D8423A"); d.text((720, 518), "-1% = 0.03x", font=F(46), fill="#FFF8E8", anchor="mm")
    d.text((x0 + 10, y0 + 46), "Din 1", font=F(32, "Medium"), fill="#6A5A4E", anchor="lm")
    d.text((x1, y0 + 46), "Din 365", font=F(32, "Medium"), fill="#6A5A4E", anchor="rm")
    s = 0.6 + 0.4 * a; c = c.resize((int(c.width * s), int(c.height * s)))
    img.alpha_composite(c, (int(540 - c.width / 2), int(1000 - c.height / 2)))

def book_scene(t, t0):
    img = S.svg(S.stripes("#F2E3D2", "#EAD6C0", 44, 0, 1920)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    random.seed(7)
    for _ in range(80):
        x, y, r = random.randint(0, W), random.randint(0, H), random.randint(3, 11)
        tw = 0.5 + 0.5 * math.sin(t * 2 + x)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(30 + 90 * tw)))
    img.alpha_composite(ov)
    a = ease((t - t0) / 0.5)
    c = Image.new("RGBA", (900, 1080), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    shd = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle((10, 16, 894, 1076), 34, fill=(70, 50, 30, 80))
    c.alpha_composite(shd.filter(ImageFilter.GaussianBlur(10))); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, 884, 1060), 34, fill="#FFFFFF", outline="#E2D6C6", width=3)
    cd.rounded_rectangle((262, 60, 622, 132), 36, fill="#3F3A37"); cd.text((442, 98), "AAJ KI KITAAB", font=F(44, "Semi"), fill="#FFC83D", anchor="mm")
    cd.line((210, 162, 674, 162), fill="#8B5E3C", width=4)
    cd.text((442, 280), "ATOMIC", font=F(124), fill="#D9653B", anchor="mm")
    cd.text((442, 400), "HABITS", font=F(124), fill="#2F8F80", anchor="mm")
    cd.text((442, 500), "— James Clear", font=F(44, "Medium"), fill="#5A4636", anchor="mm")
    lines = [("Roz 1% behtar = 1 saal mein 37x", "Bold"), ("Roz 1% peechhe = lagbhag zero", "Bold"), ("", ""),
             ("Sahi waqt ka intezaar mat karo —", "Medium"), ("aaj ek chhoti cheez behtar karo.", "Medium")]
    for i, (l, wgt) in enumerate(lines):
        if not l: continue
        la = ease((t - t0 - 0.6 - i * 0.45) / 0.3)
        if la > 0: cd.text((442, 630 + i * 78), l, font=F(48, wgt), fill=(43, 33, 28, int(255 * la)), anchor="mm")
    c = c.rotate(-1.5, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c, (int(540 - c.width / 2), int(900 - c.height / 2 + (1 - a) * 320)))
    return img

def comment_card(img, t, t0):
    a = pop(t, t0, 0.45)
    if a <= 0: return
    c = Image.new("RGBA", (940, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    shd = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle((8, 14, 932, 464), 36, fill=(70, 50, 30, 80))
    c.alpha_composite(shd.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 924, 450), 36, fill="#FFFFFF", outline="#E2D6C6", width=3)
    # comment bubble icon
    d.rounded_rectangle((50, 50, 190, 150), 26, fill="#2F7FCF", outline="#2B211C", width=5)
    d.polygon([(80, 146), (120, 146), (76, 186)], fill="#2F7FCF", outline="#2B211C")
    for k in range(3): d.ellipse((82 + k * 34, 92, 100 + k * 34, 110), fill="#FFFFFF")
    d.text((230, 104), "Comment kijiye", font=F(70), fill="#3A2C24", anchor="lm")
    d.text((462, 255), "Kya aapne bhi kabhi", font=F(52, "Medium"), fill="#4A3A30", anchor="mm")
    d.text((462, 330), "aisa kuch try kiya hai?", font=F(52, "Medium"), fill="#4A3A30", anchor="mm")
    pulse = 1 + 0.03 * math.sin(t * 6)
    s = max(0.05, a) * pulse; c = c.resize((int(c.width * s), int(c.height * s)))
    img.alpha_composite(c, (int(540 - c.width / 2), int(560 - c.height / 2)))

# ---------------- watermark ----------------
def _wm():
    f = F(34); d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    w1 = d.textlength("Dukaan", font=f); w2 = d.textlength("WaliBaatein", font=f)
    pad = 30; wd = int(pad + w1 + w2 + pad); im = Image.new("RGBA", (wd, 74), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((0, 0, wd - 1, 73), 37, fill=(63, 58, 55, 220))
    dd.text((pad, 40), "Dukaan", font=f, fill="#FFFFFF", anchor="lm")
    dd.text((pad + w1, 40), "WaliBaatein", font=f, fill="#FFC83D", anchor="lm")
    return im
WM = _wm()

# ---------------- captions (phrase-synced) ----------------
HL = re.compile(r"(\d+%?|Pappu|Munna|Sharma ji|37|zero|1%|Atomic Habits)")
CAPS = []
for o in TM:
    words = o["rom"].split()
    rparts = [p.strip() for p in re.split(r'(?<=[…,.?])\s+', o["rom"]) if p.strip()]
    if len(rparts) == len(o["phr"]):
        chunks_ = rparts
    else:
        durs = [b - a for a, b in o["phr"]]; tot = sum(durs); n = len(words)
        cuts = []; acc = 0
        for d_ in durs[:-1]:
            acc += d_; cuts.append(round(n * acc / tot))
        idx = [0] + cuts + [n]
        chunks_ = [" ".join(words[idx[k]:idx[k + 1]]) for k in range(len(o["phr"]))]
    for k, (a, b) in enumerate(o["phr"]):
        chunk = chunks_[k]
        if not chunk: continue
        # long chunk -> split in two
        if len(chunk) > 34:
            ws = chunk.split(); h = len(ws) // 2; mid = a + (b - a) * len(" ".join(ws[:h])) / len(chunk)
            CAPS.append((a, mid, " ".join(ws[:h]), o["i"])); CAPS.append((mid, b + 0.15, " ".join(ws[h:]), o["i"]))
        else:
            CAPS.append((a, b + 0.15, chunk, o["i"]))
# merge very short chunks with the next one, only inside the same sentence
merged = []
for c in CAPS:
    if merged and merged[-1][3] == c[3] and (merged[-1][1] - merged[-1][0] < 0.45) and len(merged[-1][2]) + len(c[2]) < 34:
        p = merged.pop(); merged.append((p[0], c[1], p[2] + " " + c[2], c[3]))
    else: merged.append(c)
# minimum on-screen time 0.6 s, never overlapping the next caption
for k in range(len(merged)):
    a_, b_, txt, si = merged[k]
    nxt = merged[k + 1][0] if k + 1 < len(merged) else b_ + 1
    merged[k] = (a_, min(max(b_, a_ + 0.6), nxt - 0.02), txt)
CAPS = merged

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
    y = 1585 + (1 - k) * 12
    x = 540 - tw / 2
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.text((540 - tw / 2 + 4, y + 10), text, font=f, fill=(40, 25, 15, int(110 * k)), anchor="lm", stroke_width=9, stroke_fill=(40, 25, 15, int(110 * k)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    for p in parts:
        col = (255, 200, 61, int(255 * k)) if HL.fullmatch(p) else (255, 255, 255, int(255 * k))
        od.text((x, y), p, font=f, fill=col, anchor="lm", stroke_width=9, stroke_fill=(46, 38, 34, int(255 * k))); x += d.textlength(p, font=f)
    img.alpha_composite(ov)

def icon(img, kind, x, y, t, t0, size=1.0):
    a = pop(t, t0, 0.3)
    if a <= 0: return
    s = size * max(0.05, a); d = ImageDraw.Draw(img); bob = 6 * math.sin(t * 5)
    y = y + bob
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

def steam(img, t, x, y, sc=1.0):
    d = ImageDraw.Draw(img)
    for k in range(3):
        off = (t * 60 + k * 30) % 90
        al = int(170 * max(0, 1 - off / 90)); xx = x + (k - 1) * 40 * sc
        pts = [(xx + 12 * sc * math.sin((yy + t * 120) / 18), y - off * sc - yy * sc) for yy in range(0, 70, 6)]
        d.line(pts, fill=(255, 255, 255, al), width=int(7 * sc), joint="curve")

PUNCH = []  # filled after timing known
def punch(t):
    z = 1.0
    for t0 in PUNCH:
        x = (t - t0) / 0.55
        if 0 <= x <= 1: z = max(z, 1 + 0.07 * math.sin(math.pi * x) ** 0.8)
    return z

# ---------------- scenes ----------------
def street_scene(t, mode="day", shutter=0.0, garland=False, dirty=False, keepers=True, pappu_pose=None, munna_pose=None,
                 pappu_mood="neutral", munna_mood="happy", extra=None, behind=None, hide_pappu=False):
    img = bg(f"street:{mode}:{shutter:.2f}:{int(garland)}:{int(dirty)}").copy()
    if behind: behind(img)
    if keepers:
        pp = idle(t, 0.3); pp.update(face(t, 0.2, pappu_mood)); pp.update(pappu_pose or {})
        mp = idle(t, 1.1); mp.update(face(t, 1.7, munna_mood)); mp.update(munna_pose or {})
        if shutter < 0.6 and not hide_pappu:
            put_char(img, "pappu", 0.6, 270, 1520, shadow=False, crop_y=1440, **pp)
        put_char(img, "munna", 0.6, 810, 1520, shadow=False, crop_y=1440, **mp)
    img.alpha_composite(bg(f"front:{int(dirty)}"))
    if extra: extra(img)
    return img

def walker(img, name, t, t0, x0, x1, dur, fy=1830, scale=0.7, mood="happy", seed=0.0, **extra_pose):
    p = max(0.0, min(1.0, (t - t0) / dur))
    x = lerp(x0, x1, p)
    if 0 < p < 1:
        ph_ = (t + seed) * 2 * math.pi * 1.5
        bob = -abs(math.sin(ph_)) * 10 * scale / 0.7
        fac = 1 if x1 > x0 else -1
        sm = {"sad": "sad", "worried": "worried"}.get(mood, "happy")
        im = RG.render_side(name, scale, ph_, fac, sm, RG.blink(t, seed), 0, extra_pose.get("lprop", ""))
        sh = Image.new("RGBA", (int(220 * scale), int(36 * scale)), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((0, 0, sh.width - 1, sh.height - 1), fill=(40, 25, 15, 60))
        img.alpha_composite(sh, (int(x - sh.width / 2), int(fy - sh.height / 2 + 6 * scale)))
        img.alpha_composite(im, (int(x - 400 * scale), int(fy + bob - 1150 * scale)))
        return
    pose = idle(t, seed)
    pose.update(face(t, seed, mood)); pose.update(extra_pose)
    put_char(img, name, scale, x, fy, **pose)

def closeup(t, who, mood, pose=None, mode="day", bgkey=None, scale=1.9, fx=540, fy=2100):
    img = bg(bgkey or f"cu:{ 'pappu' if who=='pappu' else 'munna'}:{mode}").copy()
    p = idle(t, 0.5); p.update(face(t, 0.9, mood)); p.update(pose or {})
    put_char(img, who, scale, fx, fy + 4 * math.sin(t * 2), shadow=False, **p)
    img.alpha_composite(bg("cufront"))
    steam(img, t, 250, 1380, 1.2)
    return img

def queue(img, t, n=4, x0=640, eating=True):
    names = ["x_red", "x_green", "x_yellow", "x_woman"]
    for k in range(n):
        pose = idle(t, k); pose.update(face(t, k * 0.7, "grin" if k % 2 else "happy"))
        if eating:
            bite = (math.sin(t * 3 + k * 1.7) > 0.3)
            pose.update(dict(la1=18, la2=100, lprop="plate", ra1=25 if bite else 8, ra2=140 if bite else 10, mth="grin" if not bite else "o"))
        put_char(img, names[k], 0.64, x0 + k * 125, 1800 + (k % 2) * 25, **pose)
        if k % 2 == 0: icon(img, "hearts", x0 + k * 125, 1230, t, 0)

def frame(t):
    CUR["t"] = t
    if not PUNCH:
        PUNCH.extend([st(2) + 0.3, st(3), ph(19, 3), TM[21]["phr"][1][0], TM[22]["phr"][1][0], st(25) + 0.2])
    i = max(k for k in range(len(CUT)) if CUT[k] <= t)
    a0 = CUT[i]; a1 = CUT[i + 1] if i + 1 < len(CUT) else TOTAL; p = (t - a0) / (a1 - a0)
    lab = None
    if i == 0:
        def ex(im):
            walker(im, "x_blue", t, 0.0, -120, 1200, 3.6, fy=1840, seed=0.3)
            walker(im, "x_woman", t, 0.2, 1200, -150, 3.8, fy=1790, seed=1.1)
        img = camera(street_scene(t, extra=ex), lerp(1.12, 1.0, ease(p)), 540, 1150)
        big_text(img, t, 0.05, "Ek hi samosa, ek hi daam…", 330, 70, "#FFFFFF"); big_text(img, t, ph(0, 2) - 0.1 if len(TM[0]["phr"]) > 2 else 1.6, "phir FARAK kyun?", 430, 92, "#FFC83D")
    elif i == 1:
        img = street_scene(t, extra=lambda im: queue(im, t))
        img = camera(img, lerp(1.25, 1.4, p), 800, 1300); lab = ("Munna ki dukaan · Lambi line", a0 + 0.1)
    elif i in (2, 3):
        img = street_scene(t, shutter=0.55, dirty=True, keepers=False, extra=lambda im: (
            put_char(im, "pappu", 0.7, 300, 1810, **{**idle(t, .3), **face(t, .2, "sad"), "tilt": -5}), flies(im, t, 300, 1150)))
        img = camera(img, lerp(1.35, 1.45, ease((t - a0) / 3)), 290, 1300); lab = ("Pappu ki dukaan · Taala lagne wala", a0 + 0.1)
        if i == 3: big_text(img, t, st(3) - 0.05, "?", 700, 300, "#FFFFFF")
    elif i == 4:
        def ex(im):
            for who, x, k in (("pappu", 270, 2), ("munna", 810, 3)):
                wave = 110 + 25 * math.sin(t * 7)
                pose = {**idle(t, k), **face(t, k, "grin"), "ra1": wave if t > ph(4, k) else 8, "ra2": 15}
                put_char(im, who, 0.7, x, 1800, **pose)
        img = street_scene(t, garland=True, keepers=False, extra=ex)
        img = camera(img, 1.0, 540, 960)
        stamp(img, t, a0 + 0.05, "6 MAHINE PEHLE", y=480)
        name_tag(img, t, ph(4, 2), "PAPPU", 270, 1140, "#E8743B"); name_tag(img, t, ph(4, 3), "MUNNA", 810, 1140, "#2E9E96")
    elif i == 5:
        arm = dict(ra1=150 + 8 * math.sin(t * 5), ra2=-45) if t > ph(5, 1) else {}
        img = closeup(t, "pappu", "dream", pose=arm); thought(img, t, ph(5, 1) - 0.1, 790, 420)
        img = camera(img, lerp(1.0, 1.05, p), 540, 900); lab = ("Pappu ka plan", a0 + 0.1)
    elif i == 6:
        img = S.plates(t, dirty=True); img = camera(img, lerp(1.0, 1.06, p), 540, 1000)
        card(img, t, a0 + 0.05, "PROBLEM", "Plate gandi?", y=420, col="#D8423A")
        big_text(img, t, ph(6, 1), "Machine aane do!", 1250, 84, "#FFFFFF")
    elif i == 7:
        def ex(im):
            walker(im, "x_green", t, a0, -150, 1250, 2.4, fy=1830, seed=.5)
            walker(im, "x_yellow", t, a0 + 0.4, -150, 1250, 2.4, fy=1790, seed=1.4)
            put_char(im, "pappu", 0.7, 300, 1810, **{**idle(t), **face(t, .4, "neutral"), "la1": 40, "la2": -40, "ra1": 40, "ra2": -40})
        img = street_scene(t, keepers=False, dirty=True, extra=ex); img = camera(img, 1.3, 420, 1300)
        card(img, t, a0 + 0.05, "PROBLEM", "Grahak kam?", y=430)
        big_text(img, t, ph(7, 1), "Machine aane do!", 820, 84, "#FFFFFF")
    elif i == 8:
        pose = dict(ra1=30, ra2=118, rprop="phone", look=-3)
        img = closeup(t, "pappu", "grin", pose=pose); hearts(img, t, a0, 760, 1150)
        img = camera(img, lerp(1.0, 1.08, p), 540, 900); lab = ("Din bhar: Reels", a0 + 0.1)
    elif i == 9:
        pose = dict(la1=12 + 3 * math.sin(t * 3), la2=-55, ra1=12 + 3 * math.sin(t * 3), ra2=-55)
        img = closeup(t, "munna", "shy", pose=pose); img = camera(img, lerp(1.06, 1.0, p), 540, 900)
        lab = ("Munna: Na machine, na paise", a0 + 0.1)
    elif i == 10:
        img = closeup(t, "munna", "happy", pose=dict(ra1=150, ra2=-45))
        img = img.filter(ImageFilter.GaussianBlur(6)) if t > ph(10, 1) - 0.2 else img
        if t > ph(10, 1) - 0.2:
            card(img, t, ph(10, 1) - 0.2, "MUNNA KA NIYAM", "Roz 1 sudhaar", sub="Kharcha: ₹0", y=1080, col="#2E8B57")
        lab = ("Munna ka niyam", a0 + 0.1)
    elif i == 11:
        img = camera(S.plates(t), lerp(1.0, 1.06, p), 540, 1000); card(img, t, a0 + 0.05, "SUDHAAR #1", "Chamchamaati plates", y=420, col="#2E8B57")
    elif i == 12:
        img = camera(S.chutney(t), lerp(1.0, 1.06, p), 540, 1000); card(img, t, a0 + 0.05, "SUDHAAR #2", "Thodi teekhi chutney", y=420, col="#2E8B57")
    elif i == 13:
        def ex(im):
            for k, (nm, x, tag) in enumerate([("x_woman", 640, "Neha didi"), ("x_red", 830, "Rinku"), ("x_purple", 1010, "Bablu")]):
                put_char(im, nm, 0.64, x, 1800 + (k % 2) * 25, **{**idle(t, k), **face(t, k, "grin")})
                name_tag(im, t, a0 + 0.3 + k * 0.45, tag, x, 1150 - (k % 2) * 70, ["#E85D8F", "#E0453A", "#7B4FB8"][k])
        img = street_scene(t, extra=ex, munna_pose=dict(ra1=120 + 25 * math.sin(t * 7), ra2=15), munna_mood="grin")
        img = camera(img, 1.38, 810, 1250)
        card(img, t, a0 + 0.05, "SUDHAAR #3", "Har grahak ka naam", y=470, col="#2E8B57")
    elif i == 14:
        arr = st(14) + 1.6
        def ex(im):
            walker(im, "sharma", t, a0, -120, 690, 1.7, fy=1830, mood="grin", seed=.2, la1=4, lprop="bag")
        mp = dict(ra1=75, ra2=10, rprop="plate") if t > ph(14, 1) - 0.3 else {}
        img = street_scene(t, extra=ex, munna_pose=mp, munna_mood="grin"); img = camera(img, 1.3, 760, 1280)
        if t > ph(14, 1):
            card(img, t, ph(14, 1), "SHARMA JI KA ORDER", "2 samose + chutney", sub="Bina bole ready!", y=470, col="#2F7FCF")
    elif i == 15:
        img = camera(S.clock(t), lerp(1.0, 1.06, p), 540, 1000); card(img, t, a0 + 0.05, "SUDHAAR #4", "15 minute pehle", sub="dukaan khulna", y=400, col="#2E8B57")
    elif i == 16:
        if t < ph(16, 2) - 0.1:
            img = closeup(t, "pappu", "worried", mode="day"); img = camera(img, lerp(1.0, 1.06, p), 540, 900)
            stamp(img, t, a0 + 0.05, "6 MAHINE BAAD", y=470, dur=1.9)
            tq = max(ph(16, 1), a0 + 2.0)
            thought(img, t, tq, 790, 420)
            if t > tq + 0.4: big_text(img, t, tq + 0.4, "X", 420, 300, "#D8423A")
        else:
            img = S.rent_notice(t - ph(16, 2)); img = camera(img, lerp(1.0, 1.08, (t - ph(16, 2)) / 2.5), 540, 920)
    elif i == 17:
        sh = ease((t - a0 - 0.2) / 1.6) * 0.55
        walk_t0 = ph(17, 1)
        def ex(im):
            if t < walk_t0:
                put_char(im, "pappu", 0.7, 300, 1810, **{**idle(t), **face(t, .3, "sad"), "ra1": 150 if t < a0 + 1.6 else 8, "ra2": 10, "tilt": -4})
            else:
                walker(im, "pappu", t, walk_t0, 300, 640, 2.6, fy=1810, mood="sad", seed=.1)
        img = street_scene(t, mode="evening", shutter=round(sh, 2), dirty=True, extra=ex, munna_mood="happy", hide_pappu=True)
        img = camera(img, lerp(1.3, 1.15, p), lerp(320, 560, ease((t - walk_t0) / 2.6)), 1250)
        lab = ("Us shaam…", a0 + 0.1)
    elif i == 18 or i == 19:
        img = bg("cu:munna:evening").copy()
        pp = {**idle(t, .2), **face(t, .3, "sad" if i == 18 else "worried"), "tilt": -6 if i == 18 else -2}
        mp = {**idle(t, 1.2), **face(t, 1.4, "happy" if i == 18 else "grin")}
        if i == 19 and t > ph(19, 0) + 0.3:
            mp.update(dict(la1=70, la2=10, lprop="plate"))
        put_char(img, "pappu", 1.4, 300, 1830, shadow=False, **pp)
        put_char(img, "munna", 1.4, 790, 1830, shadow=False, **mp)
        img.alpha_composite(bg("cufront"))
        img = camera(img, 1.02, 540, 960)
        if i == 19: big_text(img, t, ph(19, 3), "ROZ 1% BEHTAR", 380, 96, "#FFD54A")
    elif 20 <= i <= 22:
        img = bg("cu:munna:day").copy().filter(ImageFilter.GaussianBlur(4))
        graph(img, t, st(20) - 0.1)
        lab = ("Chhota sudhaar · Bada fark", st(20))
    elif i == 23:
        top = closeup(t, "pappu", "worried", pose=dict(ra1=30, ra2=118, rprop="phone"), mode="evening")
        bot = closeup(t, "munna", "grin", pose=dict(ra1=60 + 30 * math.sin(t * 5), ra2=70, rprop="rag"))
        img = Image.new("RGBA", (W, H))
        img.alpha_composite(top.crop((0, 300, 1080, 1260)), (0, 0)); img.alpha_composite(bot.crop((0, 300, 1080, 1260)), (0, 960))
        d = ImageDraw.Draw(img); d.rectangle((0, 952, 1080, 968), fill="#2B211C")
        for (yy, txt, col) in ((880, "PAPPU: Intezaar…", "#D8423A"), (1040, "MUNNA: Roz thoda aage", "#2E8B57")):
            tw = d.textlength(txt, font=F(44))
            d.rounded_rectangle((540 - tw / 2 - 26, yy - 36, 540 + tw / 2 + 26, yy + 36), 30, fill=col); d.text((540, yy), txt, font=F(44), fill="#FFFFFF", anchor="mm")
    elif i == 24:
        in_pocket = t > ph(24, 1)
        pose = {"pocket_phone": True, "ra1": 55 + 35 * math.sin(t * 9), "ra2": 85, "rprop": "rag"} if in_pocket else {"ra1": 30, "ra2": 118, "rprop": "phone"}
        img = street_scene(t, mode="morning", pappu_pose=pose, pappu_mood="happy" if in_pocket else "neutral")
        if in_pocket: sparkle(img, t, [(120, 1190), (300, 1200), (470, 1185)])
        img = camera(img, lerp(1.6, 1.75, p), 280, 1100)
        card(img, t, ph(24, 2) + 0.2, "PAPPU", "Din 1 · Shuruaat!", y=420, col="#2E8B57")
        lab = ("Agli subah", a0 + 0.1)
    elif i == 25:
        img = closeup(t, "pappu", "shy", pose=dict(ra1=165, ra2=-95 + 6 * math.sin(t * 8))); img = camera(img, lerp(1.0, 1.06, p), 540, 900)
        big_text(img, t, ph(25, 1), "Hum sab mein", 300, 80, "#FFFFFF"); big_text(img, t, ph(25, 1) + 0.35, "ek PAPPU hai", 410, 96, "#FFD54A")
    elif i == 26:
        img = S.mirror_icons(t, a0 + 0.05)
    elif i == 27:
        img = book_scene(t, a0)
    else:
        def ex(im):
            for who, x, k in (("pappu", 270, 2), ("munna", 810, 3)):
                wave = 115 + 25 * math.sin(t * 7 + k)
                put_char(im, who, 0.7, x, 1810, **{**idle(t, k), **face(t, k, "grin"), "ra1": wave, "ra2": 15})
        img = street_scene(t, mode="morning", keepers=False, extra=ex)
        comment_card(img, t, a0 + 0.1)
    # reaction icons (screen space)
    if i in (2, 3): icon(img, "sweat", 540, 930, t, a0 + 0.4, 1.5)
    if i == 3: pass
    if i == 7: icon(img, "?", 470, 900, t, a0 + 0.6, 1.3)
    if i == 9: icon(img, "sweat", 770, 420, t, a0 + 0.3, 1.8)
    if i == 10: icon(img, "bulb", 800, 330, t, a0 + 0.2, 1.3)
    if i == 13:
        for k, x in enumerate((640, 830, 1010)): icon(img, "hearts", x * 1.38 - 810 * 0.38, 760, t, a0 + 0.6 + k * 0.45, 1.1)
    if i == 16 and t < ph(16, 2) - 0.1: icon(img, "sweat", 770, 560, t, a0 + 2.0, 1.8)
    if i == 18: icon(img, "sweat", 440, 600, t, a0 + 0.3, 1.6)
    if i == 19: icon(img, "!", 300, 470, t, ph(19, 3) - 0.1, 1.2)
    if i == 23: icon(img, "sweat", 720, 260, t, a0 + 0.3, 1.1)
    if i == 24: icon(img, "bulb", 600, 790, t, ph(24, 1), 1.3)
    if i == 25: icon(img, "sweat", 770, 560, t, a0 + 0.2, 1.8)
    # snap zoom on every cut + punch-ins on key words
    z = 1.0 + 0.06 * (1 - ease((t - a0) / 0.28)) if t - a0 < 0.28 and i > 0 else 1.0
    z = max(z, punch(t))
    if z > 1.001: img = camera(img, z, 540, 900)
    if lab and i < 27: label(img, lab[0], t, lab[1])
    img.alpha_composite(WM, (W - WM.width - 36, 44))
    caption(img, t)
    return img.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "full":
        for ts in sys.argv[1:]:
            frame(float(ts)).save(f"prev_{ts}.jpg", quality=85)
        sys.exit()
    n = int(TOTAL * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "video_noaudio.mp4"], stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(frame(k / FPS).tobytes())
        if k % 300 == 0: print(k, n, flush=True)
    p.stdin.close(); p.wait()
    print("TOTAL", TOTAL)
