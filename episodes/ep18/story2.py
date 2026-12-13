"""Episode 18: Arjun, freelance video editor (Indore). Million Dollar Weekend (Noah Kagan). One-hero emotional story, 3 changes.
Narration 76.8 s (Anvi). No music, SFX 50%, no brand names. All characters new (e18_*, charcheck OK).
Set look: ARJUN EDITS lilac/terrazzo/light (day / night / evening, media shelves, cork board, client calendar),
Shobha ka Achaar house front (Diwali lights / Holi buntings + gulaal), close-ups on plain cards."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world10 as X, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 78.0
P = [(0.08, 5.76, "₹500 ke ek video ne… Shobha aunty ki ₹15,000 ki sale dubo di."),
     (5.88, 9.6, "Indore ka editor Arjun kehta tha: \"500 mein ho jayega.\""),
     (9.72, 15.68, "Mahine ke 40 video, raat 3 baje tak, haath mein sirf ₹20,000."),
     (15.72, 20.08, "Pehli client Shobha aunty ko Diwali sale ka video Friday tak chahiye tha."),
     (20.16, 23.84, "12 saste kaamon ke beech, video Sunday ko pahuncha."),
     (23.92, 24.8, "Aunty ne kaha:"), (25.36, 27.92, "\"Beta… tum pe bharosa tha.\""),
     (28.0, 30.96, "Us raat Arjun ne apni rate-list phaad di."),
     (31.0, 36.0, "Pehla: mahine ka plan. 8 video, ₹6,000, advance mein."),
     (36.08, 40.4, "Doosra: sirf 6 client, har ek ka din calendar pe."),
     (40.44, 44.56, "Teesra, ek sawaal: \"Aapka sabse bada din kaunsa hai?\""),
     (44.64, 46.48, "Aunty boli: Holi."),
     (46.64, 51.68, "Video 5 din pehle ready, aur pehle hi din 120 bottle achaar bik gaye."),
     (51.72, 52.8, "Aunty hansi:"), (52.84, 55.2, "\"Ab har mahine tum hi banaoge.\""),
     (55.28, 61.12, "Aaj 6 client, ₹36,000 mahina, aur raat 10 baje laptop band."),
     (61.2, 64.24, "Noah Kagan ki \"Million Dollar Weekend\" kehti hai:"),
     (64.28, 67.76, "pehle poochho, pehle paisa lo, phir banao."),
     (67.82, 72.4, "Kyunki kamaai saste kaam se nahi, waqt pe diye kaam se badhti hai."),
     (72.48, 75.12, "Aapne kabhi sasta kaam lekar pachhtaaya?"), (75.2, 76.8, "Comment mein \"PLAN\" likho.")]
D.set_captions(P, ["₹500", "₹15,000", "dubo di.", "\"500 mein ho jayega.\"", "40 video,", "3 baje", "₹20,000.", "Friday", "12", "Sunday",
                   "bharosa", "rate-list", "Pehla:", "8 video,", "₹6,000,", "advance", "Doosra:", "6 client,", "calendar", "Teesra,",
                   "sabse bada din", "Holi.", "5 din pehle", "120 bottle", "har mahine", "₹36,000", "10 baje", "\"Million Dollar Weekend\"",
                   "pehle poochho,", "pehle paisa lo,", "saste kaam", "waqt pe", "\"PLAN\""])
TALK = [("e18_arjun", 8.03, 9.6), ("e18_shobha", 25.36, 27.92), ("e18_arjun", 42.36, 44.56), ("e18_shobha", 45.68, 46.48), ("e18_shobha", 52.84, 55.2)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
ROOM = lambda m="day": cache(f"r{m}", lambda: X.editor_room(m))
ROOMC = lambda m="day": cache(f"rc{m}", lambda: X.editor_room_cal(m))
DESK = lambda m="messy": cache(f"d{m}", lambda: X.desk_fg(1420, m))
FRONT = lambda f="diwali": cache(f"f{f}", lambda: X.achaar_front(f))
TABLE = lambda k="diwali": cache(f"t{k}", lambda: {"diwali": X.achaar_table_fg(1500, 12, "DIWALI|SALE", cx=560, rows=[4, 3, 2]),
                                                      "holi": X.achaar_table_fg(1500, 12, "HOLI|SPECIAL", "#C2185B", cx=560, rows=[4, 3, 2]),
                                                      "sold": X.achaar_table_fg(1500, 12, "HOLI|SPECIAL", "#C2185B", sold=True, cx=560)}[k])
PLAIN = lambda: cache("pl", lambda: W2.plain("#ECE3F4", "#E0D4EC"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#F8E2D3", "#F0D3C1"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ cards / inserts
def card_text(img, t, t0, l1, l2, y, c1="#D8452E", c2="#3A2C24", rot=-2, w=900, bg="#FFFFFF"):
    if t < t0: return
    c = D.panel(w, 210, 30, bg); d = ImageDraw.Draw(c)
    for txt, yy, col in ((l1, 74, c1), (l2, 150, c2)):
        size = 64
        while d.textlength(txt, font=F(size)) > w - 60: size -= 2
        d.text((w / 2, yy), txt, font=F(size), fill=col, anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def stat_card(img, t, t0, big, small, y, col, rot=-2, x=540):
    if t < t0: return
    c = D.panel(700, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    size = 108
    while d.textlength(big, font=F(size)) > 640: size -= 4
    d.text((350, 90), big, font=F(size), fill=col, anchor="mm"); d.text((350, 172), small, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, x, y, rot)

def counter_card(img, t, t0, n_from, n_to, label, y, col, dur=1.3, pre="₹", x=540):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    stat_card(img, t, t0, f"{pre}{n:,}", label, y, col, x=x)

def rule_card(img, t, t0, label, txt, y, col, rot=-1):
    if t < t0: return
    c = D.panel(940, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 270, 140), 22, fill=col)
    d.text((146, 86), label, font=F(44), fill="#FFFFFF", anchor="mm")
    size = 48
    while d.textlength(txt, font=F(size)) > 620: size -= 2
    d.text((294, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def clock_card(img, t, t0, hh, mm, label, y, col="#2E3A56", x=540):
    if t < t0: return
    c = D.panel(560, 300, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    cx, cy, r = 130, 150, 100
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="#FFFBF0", outline="#3A2C24", width=6)
    for k in range(12):
        a = k * math.pi / 6; d.line((cx + 80 * math.sin(a), cy - 80 * math.cos(a), cx + 90 * math.sin(a), cy - 90 * math.cos(a)), fill="#3A2C24", width=4)
    am = mm / 60 * 2 * math.pi + (t - t0) * 0.6; ah = ((hh % 12) + mm / 60) / 12 * 2 * math.pi
    d.line((cx, cy, cx + 50 * math.sin(ah), cy - 50 * math.cos(ah)), fill="#3A2C24", width=9)
    d.line((cx, cy, cx + 78 * math.sin(am), cy - 78 * math.cos(am)), fill="#D8452E", width=5)
    d.text((390, 120), label[0], font=F(70), fill=col, anchor="mm"); d.text((390, 200), label[1], font=F(38, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, x, y, -2)

def phone_card(img, t, t0, x, y, mode="jobs", n=12):
    """Unbranded phone. mode 'jobs': notifications stacking up (1..n cheap jobs); 'paid': ₹6,000 advance received."""
    if t < t0: return
    c = Image.new("RGBA", (420, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 410, 750), 50, fill="#2B2B33", outline="#3A2C24", width=5)
    d.rounded_rectangle((20, 50, 390, 720), 28, fill="#F4F1EA")
    d.rounded_rectangle((20, 50, 390, 140), 28, fill="#3E7A72"); d.rectangle((20, 110, 390, 140), fill="#3E7A72")
    if mode == "jobs":
        d.text((205, 96), "NAYE KAAM", font=F(40), fill="#FFFFFF", anchor="mm")
        k = min(n, int((t - t0) / 0.14) + 1)
        jobs = ["Reel · ₹500", "Birthday video · ₹500", "Shop ad · ₹500", "Intro · ₹500", "Reel · ₹500", "Teaser · ₹500"]
        for i in range(min(k, 6)):
            yy = 160 + i * 90
            d.rounded_rectangle((36, yy, 374, yy + 76), 16, fill="#FFFFFF", outline="#D9D1C6", width=2)
            d.text((56, yy + 38), jobs[(k - 1 - i) % 6], font=F(30, "Semi"), fill="#3A2C24", anchor="lm")
        d.ellipse((300, 20, 400, 120), fill="#D8452E", outline="#FFFFFF", width=5)
        d.text((350, 72), str(k), font=F(48), fill="#FFFFFF", anchor="mm")
    else:
        d.text((205, 96), "PAYMENT", font=F(40), fill="#FFFFFF", anchor="mm")
        d.ellipse((125, 200, 285, 360), fill="#2E8B57")
        d.line((165, 282, 198, 316, 250, 246), fill="#FFFFFF", width=16)
        d.text((205, 430), "₹6,000", font=F(76), fill="#2E8B57", anchor="mm")
        d.text((205, 510), "ADVANCE MILA", font=F(38), fill="#3A2C24", anchor="mm")
        d.text((205, 570), "Shobha aunty · plan", font=F(30, "Semi"), fill="#7A6A5E", anchor="mm")
    c = c.rotate(3 * math.sin(t * 1.3), expand=True, resample=Image.BICUBIC)
    D.paste_pop(img, c, t, t0, x, y)

def ratelist(img, t, t0, t_tear, x, y):
    """Paper rate list; at t_tear it rips down the middle and the halves fall apart."""
    if t < t0: return
    w, h = 460, 600
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, w - 1, h - 1), fill="#FFFBF0", outline="#3A2C24", width=5)
    d.text((w / 2, 60), "RATE LIST", font=F(60), fill="#D8452E", anchor="mm")
    for i, (a, b) in enumerate([("Reel", "₹500"), ("Shaadi teaser", "₹500"), ("Shop ad", "₹500"), ("Birthday", "₹500"), ("Kuch bhi", "₹500")]):
        d.text((40, 150 + i * 84), a, font=F(40, "Semi"), fill="#3A2C24", anchor="lm"); d.text((w - 40, 150 + i * 84), b, font=F(40), fill="#C8323A", anchor="rm")
    if t < t_tear:
        D.paste_pop(img, c.rotate(-3 + 2 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), t, t0, x, y); return
    p = ease((t - t_tear) / 0.9)
    zig = [(w / 2 + (14 if k % 2 else -14), k * h / 12) for k in range(13)]
    mL = Image.new("L", (w, h), 0); ImageDraw.Draw(mL).polygon([(0, 0)] + zig + [(0, h)], fill=255)
    L = c.copy(); L.putalpha(Image.composite(c.getchannel("A"), Image.new("L", (w, h), 0), mL))
    R = c.copy(); R.putalpha(Image.composite(Image.new("L", (w, h), 0), c.getchannel("A"), mL))
    L = L.rotate(14 * p, expand=True, resample=Image.BICUBIC); R = R.rotate(-14 * p, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(x - L.width / 2 - 70 * p), int(y - L.height / 2 + 160 * p * p)))
    img.alpha_composite(R, (int(x - R.width / 2 + 70 * p), int(y - R.height / 2 + 200 * p * p)))

def calendar_card(img, t, t0, x, y):
    if t < t0: return
    w, h = 520, 640
    c = D.panel(w, h, 24, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 90), 24, fill="#D8452E"); d.rectangle((0, 60, w, 90), fill="#D8452E")
    d.text((w / 2, 48), "CLIENT CALENDAR", font=F(46), fill="#FFFFFF", anchor="mm")
    rows = [("SOM", "Shobha Achaar", "#F2B632"), ("MANGAL", "Verma Sweets", "#7FB8B0"), ("BUDH", "Pooja Florist", "#E59AA8"),
            ("GURU", "Dr. Joshi Dental", "#8E7CC3"), ("SHUKRA", "Lakshmi Saree", "#7EA6D8"), ("SHANI", "Bablu Momos", "#8DB27C")]
    for i, (day, nm, col) in enumerate(rows):
        if t < t0 + 0.4 + i * 0.28: continue
        yy = 110 + i * 86
        d.rounded_rectangle((20, yy, w - 20, yy + 74), 14, fill=col)
        d.text((40, yy + 37), day, font=F(30), fill="#FFFFFF", anchor="lm"); d.text((190, yy + 37), nm, font=F(34, "Semi"), fill="#2E2622", anchor="lm")
    D.paste_pop(img, c.rotate(2 * math.sin(t * 1.1), expand=True, resample=Image.BICUBIC), t, t0, x, y)

def keyword_card(img, t, t0, word, y=1200):
    if t < t0: return
    c = D.panel(820, 260, 34, "#2E3A56"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((230, 112, 590, 228), 24, fill="#D8452E")
    d.text((410, 170), f"\"{word}\"", font=F(92), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def jar(img, x, y, col="#D8452E", s=1.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 40 * s, y - 50 * s, x + 40 * s, y + 50 * s), int(12 * s), fill=col, outline="#4A3A30", width=3)
    d.rounded_rectangle((x - 36 * s, y - 66 * s, x + 36 * s, y - 46 * s), 5, fill="#C9CED3", outline="#4A3A30", width=3)
    d.rounded_rectangle((x - 28 * s, y - 14 * s, x + 28 * s, y + 22 * s), 4, fill="#FFF8EC", outline="#4A3A30", width=2)

# ------------------------------------------------------------------ scenes
def s_hook(t):
    img = FRONT("diwali").copy()
    put(img, "e18_shobha", 0.92, 860, 1600, t, "rest" if t < 2.9 else "facepalm", "worried" if t < 2.9 else "sad", 0.4)
    img.alpha_composite(TABLE("diwali")); return img

def s_arjun(t):
    img = ROOM().copy()
    g = "phone" if t < 8.0 else ("explain" if t < 9.0 else "show")
    put(img, "e18_arjun", 0.95, 540, 1640, t, g, "happy", 0.7, rprop="phone" if g == "phone" else "")
    img.alpha_composite(DESK("messy")); return img

def s_grind(t):
    img = ROOM("night").copy()
    g = "type" if t < 12.4 else ("facepalm" if t < 14.1 else "rest")
    put(img, "e18_arjun", 0.95, 540, 1640, t, g, "tired" if t < 14.1 else "sad", 0.7)
    img.alpha_composite(DESK("messy")); return img

def s_request(t):
    img = FRONT("diwali").copy()
    put(img, "e18_shobha", 0.92, 860, 1600, t, "phone" if t < 18.3 else "explain", "happy", 0.4, rprop="phone" if t < 18.3 else "")
    img.alpha_composite(TABLE("diwali")); return img

def s_stuck(t):
    img = PLAIN().copy()
    late = t >= 22.4
    put(img, "e18_arjun", 1.3, 720, 2120, t, "facepalm" if late else "phone", "shock" if late else "worried", 0.7, rprop="" if late else "phone")
    phone_card(img, t, 20.2, 270, 1000, "jobs", 12); return img

def s_aunty(t):
    img = PLAIN2().copy()
    g = "rest" if t < 25.3 else ("show" if t < 27.0 else "cross")
    put(img, "e18_shobha", 1.3, 540, 2120, t, g, "sad", 0.4); return img

def s_tear(t):
    img = ROOM("night").copy()
    put(img, "e18_arjun", 0.95, 770, 1640, t, "think" if t < 29.9 else "show", "sad" if t < 29.9 else "angry", 0.7)
    img.alpha_composite(DESK("messy"))
    ratelist(img, t, 28.1, 30.0, 300, 900); return img

def s_plan(t):
    img = ROOM().copy()
    g = "phone" if t < 34.9 else "cheer"
    put(img, "e18_arjun", 0.95, 770, 1640, t, g, "neutral" if t < 33.8 else "happy", 0.7, rprop="phone" if g == "phone" else "")
    img.alpha_composite(DESK("tidy"))
    phone_card(img, t, 33.8, 290, 960, "paid"); return img

def s_cal(t):
    img = ROOMC().copy()
    put(img, "e18_arjun", 0.95, 300, 1640, t, "point" if t < 39.0 else "explain", "happy", 0.7)
    img.alpha_composite(DESK("tidy"))
    calendar_card(img, t, 37.3, 760, 920); return img

def s_ask(t):
    img = PLAIN().copy()
    d = ImageDraw.Draw(img); d.line((540, 620, 540, 1500), fill="#FFFFFF", width=10)
    put(img, "e18_arjun", 1.0, 290, 1780, t, "phone" if t < 44.6 else "think", "neutral" if t < 44.6 else "happy", 0.7, rprop="phone" if t < 44.6 else "")
    put(img, "e18_shobha", 1.0, 780, 1780, t, "phone" if t < 45.6 else "cheer", "worried" if t < 42.4 else ("neutral" if t < 45.6 else "happy"), 0.4, rprop="phone" if t < 45.6 else "")
    return img

def s_holi(t):
    img = FRONT("holi").copy()
    sold = t >= 49.4
    put(img, "e18_shobha", 0.86, 760, 1580, t, "show" if t < 49.4 else "cheer", "happy", 0.4)
    img.alpha_composite(TABLE("sold" if sold else "holi"))
    g1 = "wave" if t < 48.4 else ("show" if t < 50.6 else "cheer")
    put(img, "e18_cust1", 0.95, 210, 1960, t, g1, "happy", 1.6)
    if sold and g1 == "show": jar(img, 446, 1556, "#F2B632", 0.8)      # jar sits in her hand
    if sold and g1 == "cheer": jar(img, 426, 1110, "#F2B632", 0.8)
    put(img, "e18_cust2", 0.88, 620, 2060, t, "rest", "happy", 2.6, back=True)
    return img

def s_smile(t):
    img = PLAIN2().copy()
    put(img, "e18_shobha", 1.3, 540, 2120, t, "rest" if t < 52.8 else ("explain" if t < 54.4 else "cheer"), "happy", 0.4); return img

def s_result(t):
    img = ROOMC("evening").copy()
    put(img, "e18_arjun", 0.95, 400, 1640, t, "rest" if t < 56.6 else ("cheer" if t < 59.0 else "wave"), "happy", 0.7)
    img.alpha_composite(DESK("closed")); return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 61.3, "MILLION DOLLAR", "WEEKEND", "Noah Kagan",
                [("Pehle poochho,", "Bold"), ("pehle paisa lo,", "Bold"), ("phir banao.", "Bold")], c1="#D8452E", c2="#6B7F3A")
    return img

def s_end(t):
    img = ROOMC().copy()
    put(img, "e18_shobha", 0.85, 250, 1620, t, cyc(t, ["show", "cheer"], 2.6, 1.0), "happy", 0.4)
    put(img, "e18_arjun", 0.95, 790, 1640, t, cyc(t, ["explain", "wave", "point"], 2.4), "happy", 0.7)
    img.alpha_composite(DESK("tidy")); return img

SHOTS = [(0.0, s_hook, 1.0, 1.1, 540, 600, 1000, 1020), (5.86, s_arjun, 1.12, 1.0, 540, 540, 1000, 960),
         (9.7, s_grind, 1.0, 1.1, 540, 540, 960, 980), (15.7, s_request, 1.1, 1.0, 600, 540, 1000, 960),
         (20.12, s_stuck, 1.0, 1.08, 540, 560, 960, 980), (23.9, s_aunty, 1.08, 1.0, 540, 540, 960, 960),
         (27.96, s_tear, 1.0, 1.08, 520, 540, 960, 940), (30.98, s_plan, 1.08, 1.0, 540, 540, 980, 960),
         (36.05, s_cal, 1.0, 1.06, 540, 560, 960, 960), (40.42, s_ask, 1.06, 1.0, 540, 540, 1000, 960),
         (46.6, s_holi, 1.0, 1.08, 540, 520, 1000, 1000), (51.7, s_smile, 1.08, 1.0, 540, 540, 980, 960),
         (55.25, s_result, 1.0, 1.06, 540, 520, 960, 960), (61.15, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (67.8, s_end, 1.1, 1.0, 540, 540, 1000, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [3.1, 8.05, 10.4, 14.2, 18.5, 22.4, 26.8, 30.0, 37.4, 45.7, 49.5, 54.0, 56.7, 70.2]

def overlays(img, t):
    if t < 5.86:
        stat_card(img, t, 0.0, "₹500", "KA EK VIDEO", 330, "#3A2C24", 2)
        if t >= 3.0: counter_card(img, t, 3.0, 0, 15000, "DIWALI SALE · DOOB GAYI", 590, "#D8452E", 1.0)
    if 5.86 <= t < 9.7:
        D.label(img, "INDORE · ARJUN EDITS", t, 5.95, y=300)
        if t >= 8.05: bubble(img, t, 8.05, "500 mein ho jayega!", 640, 520, "#FFFFFF", tail="left")
    if 9.7 <= t < 15.7:
        if t < 11.9: stat_card(img, t, 10.4, "40 VIDEO", "HAR MAHINE", 330, "#8E7CC3", 2)
        elif t < 14.1: clock_card(img, t, 12.0, 3, 0, ("3:00 AM", "ABHI BHI KAAM"), 400)
        else: counter_card(img, t, 14.15, 0, 20000, "HAATH MEIN · MAHINA", 360, "#D8452E", 1.1)
    if 15.7 <= t < 20.12:
        D.label(img, "PEHLI CLIENT · SHOBHA AUNTY", t, 15.8, y=130)
        if t >= 18.5: card_text(img, t, 18.5, "DIWALI SALE VIDEO", "FRIDAY TAK CHAHIYE", 560, "#D8452E", "#3A2C24", -2)
    if 20.12 <= t < 23.9 and t >= 22.4:
        D.stamp(img, t, 22.42, "VIDEO PAHUNCHA: SUNDAY", 380, 1.6, x=540, size=64, col="#FFFFFF", bgc="#D8452E")
    if 23.9 <= t < 27.96 and t >= 25.38: bubble(img, t, 25.4, "Beta… tum pe bharosa tha.", 540, 640, "#FFFFFF", tail="left")
    if 27.96 <= t < 30.98: D.label(img, "US RAAT", t, 28.05, y=300)
    if 30.98 <= t < 36.05:
        rule_card(img, t, 31.05, "PEHLA", "Mahine ka plan: 8 video", 300, "#D8452E")
        if t >= 33.0: card_text(img, t, 33.0, "₹6,000 / MAHINA", "ADVANCE MEIN", 1400, "#2E8B57", "#3A2C24", 2, w=620)
    if 36.05 <= t < 40.42:
        rule_card(img, t, 36.1, "DOOSRA", "Sirf 6 client, har ek ka din", 300, "#6B7F3A")
    if 40.42 <= t < 46.6:
        rule_card(img, t, 40.5, "TEESRA", "Kaam se pehle 1 sawaal", 300, "#8E7CC3")
        if 42.36 <= t < 45.6: bubble(img, t, 42.4, "Aapka sabse bada din?", 340, 760, "#FFFFFF", tail="left")
        if t >= 45.65: bubble(img, t, 45.7, "HOLI!", 800, 760, "#FFE57A", tail="right")
    if 46.6 <= t < 51.7:
        D.label(img, "HOLI · VIDEO 5 DIN PEHLE READY", t, 46.7, y=130)
        if t >= 49.4: counter_card(img, t, 49.45, 0, 120, "BOTTLE · PEHLE HI DIN", 560, "#2E8B57", 1.2, pre="")
    if 51.7 <= t < 55.25:
        if t >= 52.86: bubble(img, t, 52.9, "Ab har mahine tum hi banaoge!", 540, 640, "#FFFFFF", tail="left")
        if t >= 54.0: D.hearts_rise(img, t, 54.0, 900, 1250)
    if 55.25 <= t < 61.15:
        if t < 58.6:
            stat_card(img, t, 55.6, "6 CLIENT", "SIRF", 330, "#6B7F3A", 2)
            if t >= 56.7: counter_card(img, t, 56.72, 20000, 36000, "HAR MAHINA", 590, "#2E8B57", 1.2)
        else: clock_card(img, t, 58.7, 10, 0, ("10:00 PM", "LAPTOP BAND"), 420, "#2E8B57")
    if t >= 67.8:
        D.big_text(img, t, 68.6, "SASTE KAAM SE NAHI,", 300, 92, "#FFFFFF")
        if t >= 70.15: D.big_text(img, t, 70.17, "WAQT PE KAAM SE.", 420, 100, "#FFD54A")
        if t >= 74.6: keyword_card(img, t, 74.62, "PLAN", 1415)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9), y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3))
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [0.05, 3.0, 5.95, 8.05, 10.4, 12.0, 14.15, 15.8, 18.5, 20.2, 22.42, 25.4, 28.05, 30.0, 31.05, 33.0, 33.8, 36.1, 37.3,
            40.5, 42.4, 45.7, 46.7, 49.45, 52.9, 54.0, 55.6, 56.72, 58.7, 61.3, 68.6, 70.17, 74.62]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
