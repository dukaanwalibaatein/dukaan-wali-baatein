"""Episode 19: Rakesh bhai, mobile shop, Kanpur. The Psychology of Money (Morgan Housel). One hero, 3 changes.
Owner request (13 Dec): the first line and first scene ARE the hook: intense, dramatic, punchy.
Hook = phone-camera REC frame, red tint, Nikhil shouting into the lens, slam on the glass counter (crack, flash,
heavy shake, boom + glass SFX), crowd filming outside. Narration 82.2 s (Anvi). No music, SFX 50%, no brand names.
All characters new (e19_*, charcheck OK). Sets: engine/world11.py (RAKESH MOBILES, EMI poster old/new)."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world11 as X, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble
W, H = 1080, 1920

TOTAL = 82.4
SLAM = 6.28          # "de MAARA"
P = [(0.16, 3.2, "₹20,000 ka phone… ₹32,000 mein bech diya?!"),
     (3.74, 7.36, "Aur Joshi uncle ke bete ne phone counter pe de maara."),
     (7.42, 9.78, "Poora bazaar video bana raha tha."),
     (9.82, 12.4, "Kanpur, Rakesh bhai ki mobile dukaan."),
     (12.96, 17.4, "Board pe likha tha: \"Zero down payment, sirf ₹1,000 mahina.\""),
     (17.46, 20.94, "Kisi ne nahi bataya… ki 32 mahine tak dena hai."),
     (21.0, 23.3, "Video mohalle ke group mein phail gaya."),
     (23.34, 26.0, "Kamaai ₹40,000 se gir ke ₹15,000."),
     (26.66, 29.5, "Us raat Rakesh bhai ne khud hisaab lagaya…"),
     (29.54, 33.0, "galti phone mein nahi, chhupe hue hisaab mein thi."),
     (33.08, 35.24, "Agle din se 3 cheezein badli."),
     (35.26, 39.98, "Pehla: board pe ab poori keemat, aur EMI mein kul kitna."),
     (40.04, 42.78, "Doosra: har EMI se pehle ek parchi."),
     (43.3, 46.94, "Daam, kul dena, aur fark… bade number mein."),
     (46.98, 48.98, "Teesra: bachat card."),
     (49.02, 52.8, "3 mahine jama karo, phir phone le jao, bina byaaj."),
     (52.9, 56.04, "6 mahine baad, wahi aawaaz phir aayi. Nikhil."),
     (56.58, 60.96, "Is baar haath mein bachat card… aur saath mein office ke 5 log."),
     (61.04, 63.02, "\"Yahan hisaab saaf milta hai.\""),
     (63.06, 65.44, "Kamaai ₹15,000 se ₹55,000."),
     (65.98, 69.22, "Morgan Housel ki kitaab \"The Psychology of Money\" kehti hai:"),
     (69.74, 73.18, "paisa samajhdaari se nahi, vyavhaar se bachta hai."),
     (73.22, 77.9, "Kyunki grahak sasti EMI se nahi… saaf hisaab se wapas aata hai."),
     (78.14, 80.18, "Aap grahak ko poora hisaab batate ho?"),
     (80.66, 82.1, "Comment mein \"HISAAB\" likho.")]
D.set_captions(P, ["₹32,000", "de maara.", "video", "Rakesh bhai", "₹1,000", "32 mahine", "phail gaya.", "₹15,000.", "hisaab",
                   "chhupe hue hisaab", "3 cheezein", "Pehla:", "kul kitna.", "Doosra:", "fark…", "Teesra:", "bina byaaj.",
                   "wahi aawaaz", "bachat card…", "saaf", "₹55,000.", "Psychology of Money\"", "vyavhaar", "saaf hisaab", "HISAAB"])
TALK = [("e19_nikhil", 0.16, 3.2), ("e19_nikhil", 61.04, 63.02)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
SHOP = lambda poster="old": cache(f"shop{poster}", lambda: X.shop("day", poster))
FRONT = lambda: cache("front", X.bazaar_front)
NIGHT = lambda: cache("night", X.night_desk)
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#DDEAF3", "#CFDFEA"))
DARKRED = lambda: cache("dr", lambda: W2.plain("#3A1418", "#2A0E12"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ hook effects
def shake(t):
    dx = dy = 0.0
    for t0, amp, dec in ((1.86, 16, 0.45), (SLAM, 46, 0.8), (54.08, 12, 0.4)):
        if t0 <= t < t0 + dec:
            k = 1 - (t - t0) / dec
            dx += amp * k * math.sin((t - t0) * 70); dy += amp * 0.7 * k * math.cos((t - t0) * 83)
    return dx, dy

def red_grade(img, t, strength):
    if strength <= 0: return
    img.alpha_composite(Image.new("RGBA", img.size, (170, 20, 30, int(60 * strength))))
    vg = cache("vgred", lambda: _vignette((60, 0, 8)))
    a = vg.copy(); a.putalpha(a.getchannel("A").point(lambda v: int(v * strength)))
    img.alpha_composite(a)

def _vignette(rgb):
    v = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(v)
    for k in range(40):
        a = int(255 * (k / 40) ** 2.2)
        d.ellipse((-W // 8 + k * 3, -H // 10 + k * 5, W // 4 + W // 8 - k * 3, H // 4 + H // 10 - k * 5), outline=255 - a, width=4)
    v = v.filter(ImageFilter.GaussianBlur(18)).resize((W, H))
    out = Image.new("RGBA", (W, H), rgb + (0,)); out.putalpha(v.point(lambda x: int(x * 0.85))); return out

def rec_frame(img, t):
    """Phone-camera viewfinder: corner brackets + blinking REC + timer: the hook is 'someone's video'."""
    d = ImageDraw.Draw(img); c = (255, 255, 255, 230); L, m, w = 90, 60, 8
    for x, y, sx, sy in ((m, 300, 1, 1), (W - m, 300, -1, 1), (m, H - 330, 1, -1), (W - m, H - 330, -1, -1)):
        d.line((x, y, x + sx * L, y), fill=c, width=w); d.line((x, y, x, y + sy * L), fill=c, width=w)
    if int(t * 2.5) % 2 == 0: d.ellipse((m + 6, 150, m + 42, 186), fill="#FF2D2D")
    d.text((m + 56, 168), f"REC  00:00:0{int(t)}", font=F(40), fill="#FFFFFF", anchor="lm", stroke_width=3, stroke_fill="#000000")

def slam_text(img, t, t0, text, y, size, col, stroke="#1A0A0A"):
    """Text that slams in from 2.4x scale to 1x in 0.14 s, then holds with a tiny tremble."""
    if t < t0: return
    p = min(1.0, (t - t0) / 0.14); s = 2.4 - 1.4 * p
    f = F(size); tmp = Image.new("RGBA", (W, int(size * 1.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    d.text((540, size * 0.95), text, font=f, fill=col, anchor="mm", stroke_width=max(8, size // 9), stroke_fill=stroke)
    tmp = tmp.resize((int(W * s), int(tmp.height * s)))
    if p < 1: tmp.putalpha(tmp.getchannel("A").point(lambda v: int(v * (0.4 + 0.6 * p))))
    jx = 4 * math.sin(t * 40) if t - t0 < 1.2 else 0
    img.alpha_composite(tmp, (int(540 - tmp.width / 2 + jx), int(y - tmp.height / 2)))

def burst(img, t, t0, text, x, y, dur=1.0):
    """Comic impact star with text (CRACK!)."""
    if not (t0 <= t < t0 + dur): return
    p = min(1, (t - t0) / 0.12); out = min(1, (t0 + dur - t) / 0.2)
    r1, r2, n = 230 * p, 140 * p, 14
    pts = []
    for k in range(n * 2):
        r = r1 if k % 2 == 0 else r2; a = k / (n * 2) * 2 * math.pi + 0.2
        pts.append((x + r * math.cos(a), y + r * 0.8 * math.sin(a)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.polygon(pts, fill=(255, 214, 64, int(255 * out)), outline=(26, 10, 10, int(255 * out)), width=8)
    d.text((x, y), text, font=F(int(96 * p) + 1), fill=(224, 49, 43, int(255 * out)), anchor="mm", stroke_width=6, stroke_fill=(255, 255, 255, int(255 * out)))
    img.alpha_composite(ov)

# ------------------------------------------------------------------ inserts
def _inr(n):
    s = str(int(n))
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ",".join(parts) + "," + tail

def counter_card(img, t, t0, n_from, n_to, label, y, col, dur=1.4, pre="₹"):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    c = D.panel(720, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((360, 90), f"{pre}{_inr(n)}", font=F(108), fill=col, anchor="mm"); d.text((360, 172), label, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def rule_card(img, t, t0, label, txt, y, col, rot=-1):
    if t < t0: return
    c = D.panel(960, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 290, 140), 22, fill=col)
    d.text((156, 86), label, font=F(44), fill="#FFFFFF", anchor="mm")
    size = 48
    while d.textlength(txt, font=F(size)) > 630: size -= 2
    d.text((312, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def keyword_card(img, t, t0, word):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((150, 112, 670, 228), 24, fill="#E0312B")
    d.text((410, 170), f"\"{word}\"", font=F(88), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 660, -2)

def math_card(img, t, t0):
    if t < t0: return
    c = D.panel(900, 330, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((450, 80), "₹1,000 × 32 MAHINE", font=F(72), fill="#3A2C24", anchor="mm")
    if t > t0 + 0.9:
        d.text((450, 200), "= ₹32,000", font=F(110), fill="#E0312B", anchor="mm")
    if t > t0 + 1.8:
        d.text((450, 292), "(phone sirf ₹20,000 ka)", font=F(40, "Semi"), fill="#6B5E4E", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 620, -2)

# ------------------------------------------------------------------ scenes
def s_hook1(t):
    """Nikhil shouting straight into the phone camera, red-graded shop behind him."""
    img = SHOP().copy()
    img = img.filter(ImageFilter.GaussianBlur(6))
    put(img, "e19_nikhil", 1.75, 540, 2380, t, "show" if t < 1.8 else "point", "angry", 1.0, rprop="phone" if t < 1.8 else "")
    return img

def s_hook2(t):
    img = SHOP().copy()
    put(img, "e19_rakesh", 0.92, 720, 1520, t, "rest" if t < SLAM else "shrug", "worried" if t < SLAM else "shock", 0.4)
    img.alpha_composite(cache(f"gc{t >= SLAM}", lambda: X.glass_counter_fg(1380, 0.0, (660, 1420), phone_on_top=False)) if t < SLAM else
                        X.glass_counter_fg(1380, ease((t - SLAM) / 0.22), (660, 1420), phone_on_top=True))
    put(img, "e19_joshi", 0.85, 170, 1900, t, "rest", "worried" if t < SLAM else "shock", 2.1)
    # Nikhil, back to camera, arm up with the phone, then slams it down
    g = "show" if t < SLAM - 0.5 else ("cheer" if t < SLAM - 0.08 else "counter")
    put(img, "e19_nikhil", 1.2, 330, 2300, t, g, "angry", 1.0, back=True, rprop="phone" if t < SLAM - 0.08 else "")
    return img

def s_hook3(t):
    img = FRONT().copy()
    put(img, "e19_rakesh", 0.72, 540, 1330, t, "rest", "shock", 0.4)
    img.alpha_composite(X.crowd_fg(t, 1960, 7, seed=4))
    return img

def s_intro(t):
    img = SHOP().copy()
    img.alpha_composite(cache("gc0", lambda: X.glass_counter_fg(1380, 0.0)))
    put(img, "e19_rakesh", 0.95, 560, 1560, t, cyc(t, ["explain", "show", "rest"], 2.0), "happy", 0.4)
    return img

def s_board(t):
    img = SHOP().copy()
    put(img, "e19_joshi", 0.95, 280, 1900, t, "point" if t < 16.0 else "rest", "happy" if t < 17.4 else "neutral", 2.1, back=False)
    return img

def s_math(t):
    img = DARKRED().copy()
    put(img, "e19_joshi", 1.1, 540, 2120, t, "rest", "shock" if t > 19.2 else "worried", 2.1)
    return img

def s_group(t):
    img, (x0, y0, w, h) = cache("chat", X.group_chat)
    img = img.copy()
    thumb = cache("thumb", lambda: s_hook1(1.0).resize((w - 240, int((w - 240) * 1920 / 1080))).crop((0, 300, w - 240, 600)))
    img.alpha_composite(thumb, (x0 + 80, y0 + 250))
    d = ImageDraw.Draw(img)
    cx, cy = x0 + 80 + (w - 240) / 2, y0 + 400
    d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(255, 255, 255, 220)); d.polygon([(cx - 16, cy - 26), (cx + 28, cy), (cx - 16, cy + 26)], fill="#4A3A44")
    n = int(12 + (t - 21.0) * 180)
    d.rounded_rectangle((x0 + w - 300, y0 + 250, x0 + w - 70, y0 + 330), 30, fill="#E0312B")
    d.text((x0 + w - 185, y0 + 290), f"{n} forwards", font=F(34), fill="#FFFFFF", anchor="mm")
    return img

def s_drop(t):
    img = SHOP().copy()
    img.alpha_composite(Image.new("RGBA", img.size, (40, 40, 70, 60)))
    img.alpha_composite(cache("gc0", lambda: X.glass_counter_fg(1380, 0.0)))
    put(img, "e19_rakesh", 0.95, 560, 1560, t, "facepalm" if t > 24.6 else "rest", "sad", 0.4)
    return img

def s_night(t):
    img = NIGHT().copy()
    put(img, "e19_rakesh", 1.0, 540, 1500, t, "write" if t < 29.4 else "think", "tired" if t < 29.4 else "sad", 0.4)
    img.alpha_composite(cache("nightfg", lambda: X.night_desk().crop((0, 1400, W, H))), (0, 1400))
    return img

def s_turn(t):
    img = PLAIN2().copy()
    put(img, "e19_rakesh", 1.35, 540, 2120, t, "think" if t < 33.9 else "explain", "neutral" if t < 33.9 else "happy", 0.4)
    return img

def s_p1(t):
    img = SHOP("new").copy()
    img.alpha_composite(cache("gc0", lambda: X.glass_counter_fg(1380, 0.0)))
    put(img, "e19_rakesh", 0.95, 800, 1560, t, "point", "happy", 0.4)
    return img

def s_p2(t):
    img = SHOP("new").copy()
    put(img, "e19_rakesh", 0.9, 760, 1520, t, cyc(t, ["show", "explain"], 2.2), "happy", 0.4)
    img.alpha_composite(cache("gc0", lambda: X.glass_counter_fg(1380, 0.0)))
    put(img, "e19_cust", 1.05, 260, 2060, t, "think" if t < 44.5 else "rest", "neutral" if t < 44.5 else "happy", 3.3)
    return img

def s_p3(t):
    img = PLAIN().copy()
    put(img, "e19_cust", 1.05, 280, 2120, t, "rest" if t < 51.5 else "cheer", "happy", 3.3)
    put(img, "e19_rakesh", 1.0, 790, 2120, t, "show", "happy", 0.4)
    return img

def s_return(t):
    img = SHOP("new").copy()
    if t < 55.6:   # echo of the hook: red flash, empty doorway feeling, Rakesh freezes
        img.alpha_composite(cache("gc0", lambda: X.glass_counter_fg(1380, 0.0)))
        put(img, "e19_rakesh", 0.95, 560, 1560, t, "rest", "worried", 0.4)
        return img
    put(img, "e19_off1", 0.78, 250, 1640, t, "wave" if t > 59.3 else "rest", "happy", 4.1)
    put(img, "e19_off2", 0.8, 830, 1640, t, "cheer" if t > 59.8 else "rest", "happy", 5.2)
    put(img, "e19_nikhil", 1.02, 540, 1880, t, "show", "happy", 1.0)
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e19_rakesh", 0.95, 540, 1880, t, "cheer" if t > 64.6 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 66.0, "THE PSYCHOLOGY", "OF MONEY", "Morgan Housel",
                [("Paisa samajhdaari se nahi,", "Bold"), ("vyavhaar se bachta hai.", "Bold")], c1="#2E8B57", c2="#E0312B")
    return img

def s_end(t):
    img = SHOP("new").copy()
    put(img, "e19_nikhil", 0.92, 290, 1780, t, cyc(t, ["wave", "explain"], 2.4, 1.0), "happy", 1.0)
    put(img, "e19_rakesh", 0.95, 790, 1780, t, cyc(t, ["explain", "wave"], 2.6), "happy", 0.4)
    return img

SHOTS = [(0.0, s_hook1, 1.0, 1.12, 540, 540, 900, 880), (3.6, s_hook2, 1.08, 1.0, 520, 540, 1000, 960),
         (7.4, s_hook3, 1.12, 1.0, 540, 540, 940, 960), (9.8, s_intro, 1.0, 1.06, 540, 540, 960, 960),
         (12.9, s_board, 1.0, 1.14, 540, 540, 900, 800), (18.8, s_math, 1.0, 1.05, 540, 540, 960, 960),
         (21.0, s_group, 1.0, 1.08, 540, 540, 960, 900), (23.3, s_drop, 1.06, 1.0, 540, 540, 960, 960),
         (26.6, s_night, 1.0, 1.08, 540, 540, 1000, 1000), (33.0, s_turn, 1.0, 1.06, 540, 540, 960, 960),
         (35.2, s_p1, 1.0, 1.06, 540, 560, 900, 880), (40.0, s_p2, 1.06, 1.0, 540, 540, 980, 960),
         (46.9, s_p3, 1.0, 1.05, 540, 540, 960, 960), (52.9, s_return, 1.0, 1.08, 540, 540, 960, 980),
         (63.0, s_result, 1.0, 1.04, 540, 540, 960, 940), (65.9, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (73.2, s_end, 1.1, 1.0, 540, 540, 1000, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [1.86, 9.82, 15.88, 19.06, 23.82, 31.12, 35.26, 40.04, 45.1, 46.98, 57.62, 64.64, 70.18, 75.82]

def overlays(img, t):
    if t < 9.8:
        red_grade(img, t, 1.0 if t < 7.4 else 0.6)
        rec_frame(img, t)
    if t < 3.6:
        slam_text(img, t, 0.16, "₹20,000 KA PHONE…", 430, 82, "#FFFFFF")
        slam_text(img, t, 1.86, "₹32,000 MEIN?!", 570, 124, "#FF3B30", "#FFFFFF")
    if 3.6 <= t < 7.4:
        D.flash(img, t, SLAM, 0.3)
        burst(img, t, SLAM + 0.02, "CRACK!", 700, 1530, 1.1)
    if 7.4 <= t < 9.8:
        D.stamp(img, t, 7.5, "POORA BAZAAR DEKH RAHA THA", 470, 2.2, x=540, size=56, col="#FFFFFF", bgc="#E0312B")
    if 9.8 <= t < 12.9:
        D.name_tag(img, t, 10.8, "Rakesh bhai · Mobile dukaan, 12 saal", 540, 1150, "#E0312B")
    if 12.9 <= t < 18.8 and t >= 17.46:
        D.stamp(img, t, 17.5, "KISI NE NAHI BATAYA", 1180, 1.4, x=540, size=62, col="#FFFFFF", bgc="#3F3A37")
    if 18.8 <= t < 21.0:
        math_card(img, t, 19.0)
    if 23.3 <= t < 26.6:
        counter_card(img, t, 23.4, 40000, 15000, "MAHINE KI KAMAAI", 400, "#E25D5D", 2.2)
    if 26.6 <= t < 33.0:
        if t >= 29.54:
            c = D.panel(860, 230, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
            d.text((430, 70), "GALTI PHONE MEIN NAHI", font=F(58), fill="#3A2C24", anchor="mm")
            if t >= 31.1: d.text((430, 165), "CHHUPE HISAAB MEIN", font=F(72), fill="#E0312B", anchor="mm")
            D.paste_pop(img, c, t, 29.56, 540, 420, -2)
    if 33.0 <= t < 35.2:
        D.label(img, "3 BADLAAV", t, 33.1, y=300)
    if 35.2 <= t < 40.0:
        rule_card(img, t, 35.3, "PEHLA", "Board pe poori keemat + EMI mein kul", 300, "#2E8B57")
    if 40.0 <= t < 46.9:
        rule_card(img, t, 40.1, "DOOSRA", "Har EMI se pehle ek parchi", 300, "#3E7A72")
        if t >= 42.3: D.paste_pop(img, cache("parchi", lambda: X.card_insert("parchi")), t, 42.3, 600, 780, 3)
    if 46.9 <= t < 52.9:
        rule_card(img, t, 47.0, "TEESRA", "Bachat card: 3 mahine jama, bina byaaj", 300, "#E9A23B")
        if t >= 47.8:
            card = cache("bachat", lambda: X.card_insert("bachat")).copy()
            n = (t >= 49.2) + (t >= 49.62) + (t >= 50.1)
            card.alpha_composite(cache(f"stm{n}", lambda: X.stamp_mark(n)))
            D.paste_pop(img, card, t, 47.8, 540, 720, -2)
    if 52.9 <= t < 63.0:
        if 54.08 <= t < 55.6:
            red_grade(img, t, 0.8 * (1 - (t - 54.08) / 1.5))
            D.stamp(img, t, 54.1, "WAHI AAWAAZ…", 470, 1.4, x=540, size=74, col="#FFFFFF", bgc="#E0312B")
        if 56.6 <= t < 61.0: D.name_tag(img, t, 56.7, "Nikhil + office ke dost", 540, 1000, "#2E8B57")
        if t >= 61.04: bubble(img, t, 61.06, "Yahan hisaab saaf milta hai.", 540, 700, "#FFFFFF", tail="left")
    if 63.0 <= t < 65.9:
        counter_card(img, t, 63.1, 15000, 55000, "MAHINE KI KAMAAI", 400, "#2E8B57", 2.0)
    if t >= 73.2:
        D.big_text(img, t, 73.4, "SASTI EMI SE NAHI,", 300, 94, "#FFFFFF")
        if t >= 75.82: D.big_text(img, t, 75.84, "SAAF HISAAB SE.", 420, 110, "#FFD54A")
        if t >= 78.14: keyword_card(img, t, 78.2, "HISAAB")

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    if SLAM <= t < SLAM + 0.5: z += 0.12 * (1 - (t - SLAM) / 0.5)      # crash zoom on the slam
    sx, sy = shake(t)
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [10.8, 17.5, 19.0, 23.4, 29.56, 33.1, 35.3, 40.1, 42.3, 47.0, 47.8, 49.2, 49.62, 50.1, 56.7, 61.06, 63.1, 66.0,
            73.4, 75.84, 78.2]
HITS = [("riser", 1.86), ("boom", 1.86), ("glass", SLAM), ("boom", SLAM), ("boom", 7.5), ("boom", 54.08)]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), hits=HITS)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
