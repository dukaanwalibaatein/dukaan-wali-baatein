"""Episode 17: Rekha didi ki bakery (Bhopal). The ONE Thing (Gary Keller). One-hero emotional story, 2 changes.
Full narration 79.5 s. No music, SFX 50%, no brand names. All characters new (e17_*, charcheck OK).
Set look: Rekha Bakery rose/marble/walnut, glass display counter (many -> one), bakery front with queue, close-ups."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world8 as W8, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 80.0
P = [(1.12, 4.76, "Roz ₹3,000 ka cake… kooday mein."), (4.80, 9.38, "Bhopal mein Rekha didi ki bakery mein 25 flavour ke cake bante the."),
     (9.48, 13.54, "Sab kuch thoda-thoda. Aur roz shaam, aadha bach jaata."),
     (13.58, 18.34, "8 saal ka Chintu har birthday pe ek hi cake leta tha: chocolate walnut."),
     (18.78, 21.14, "Us saal, pehla bite lete hi bola:"), (21.82, 24.18, "\"Didi… pichli baar jaisa nahi hai.\""),
     (24.68, 26.78, "Rekha didi ke haath ruk gaye."), (26.80, 30.58, "25 cake banate-banate… ek bhi dil se nahi bana tha."),
     (31.14, 34.52, "Us raat unhone menu card se 20 naam kaat diye."), (34.56, 37.70, "Pehla: har hafte sirf ek signature cake."),
     (38.16, 40.36, "Poora dhyaan, ek recipe pe."), (40.42, 45.94, "Doosra: Sunday ko chhote tukde chakhao… aur grahak hi agle hafte ka cake chune."),
     (46.00, 47.80, "Agle mahine, Chintu ka birthday."), (48.28, 52.00, "Signature cake: chocolate walnut. Dukaan ke bahar line."),
     (52.48, 56.84, "Chintu ne ek bite liya… aur aankhein band karke muskuraaya."), (56.92, 59.58, "Roz ka waste ₹3,000 se ₹200."),
     (60.10, 62.54, "Aur bikri 40% upar."), (62.58, 65.60, "Gary Keller ki kitaab \"The ONE Thing\" poochti hai:"),
     (66.14, 70.06, "woh ek kaam kya hai, jisse baaki sab aasaan ho jaaye?"), (70.10, 74.94, "Kyunki dukaan zyada cheezon se nahi, ek yaadgaar cheez se chalti hai."),
     (75.02, 77.20, "Aapki dukaan ki woh ek cheez kya hai?"), (77.70, 79.36, "Comment mein \"EK\" likho.")]
D.set_captions(P, ["₹3,000", "kooday", "25 flavour", "aadha", "Chintu", "chocolate walnut.", "pichli baar", "ruk gaye.", "dil se",
                   "20 naam", "Pehla", "ek signature cake.", "ek recipe", "Doosra", "grahak hi", "birthday.", "line.", "muskuraaya.",
                   "₹200.", "40%", "The ONE Thing", "aasaan", "ek yaadgaar cheez", "EK"])
TALK = [("e17_chintu", 21.82, 24.18)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
SHOP = lambda m="day": cache(f"s{m}", lambda: W2.room("REKHA BAKERY", "#C2185B", "bakery", seed=11, mode=m, theme="rose", floor="marble", wood="walnut"))
CNT = lambda mode="many": cache(f"c{mode}", lambda: W8.bakery_counter_fg(1380, mode))
FRONT = lambda: cache("front", W8.bakery_front)
PLAIN = lambda: cache("pl", lambda: W2.plain("#F6DDE2", "#EDCDD4"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#F7ECC9", "#EEDFB5"))
BIN = lambda: cache("bin", W8.dustbin)
TRAY = lambda: cache("tray", W8.tasting_tray)
CAKE = lambda: cache("cake", W8.cake_closeup)

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    blink = kw.pop("blink", None)
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    if blink: a["blink"] = True   # eyes closed (Chintu savouring the cake)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ props / inserts
def slice_plate(img, x, y, s=1.0, bitten=False):
    d = ImageDraw.Draw(img)
    d.ellipse((x - 130 * s, y - 30 * s, x + 130 * s, y + 30 * s), fill="#FFFFFF", outline="#4A3A30", width=4)
    pts = [(x - 80 * s, y - 4 * s), (x + 60 * s, y - 40 * s), (x + 80 * s, y + 6 * s), (x - 60 * s, y + 20 * s)]
    d.polygon(pts, fill="#5A3624", outline="#4A3A30")
    d.polygon([(x - 80 * s, y - 4 * s), (x + 60 * s, y - 40 * s), (x + 62 * s, y - 26 * s), (x - 78 * s, y + 10 * s)], fill="#F4E1C1", outline="#4A3A30")
    for k in range(3): d.ellipse((x - 40 * s + k * 30 * s, y - 34 * s + k * -6 * s, x - 22 * s + k * 30 * s, y - 22 * s + k * -6 * s), fill="#A8692E", outline="#4A3A30")
    if bitten: d.ellipse((x + 40 * s, y - 34 * s, x + 90 * s, y + 6 * s), fill="#FFFFFF")

def menu_board(img, t, t0, strike_from=31.6, strike_to=34.4):
    names = ["Chocolate Walnut", "Black Forest", "Pineapple", "Butterscotch", "Red Velvet", "Mango", "Strawberry", "Rasmalai",
             "Kesar Pista", "Blueberry", "Coffee", "Vanilla", "Orange", "Choco Chip", "Fruit", "Gulkand", "Paan", "Kitkat-style",
             "Honey Almond", "Coconut", "Lemon", "Caramel", "Truffle", "Cheese", "Rainbow"]
    names[17] = "Choco Wafer"
    if t < t0: return
    c = D.panel(900, 760, 26, "#2E3A36"); d = ImageDraw.Draw(c)
    d.text((450, 52), "MENU · 25 FLAVOUR", font=F(48), fill="#F2C14E", anchor="mm")
    n_str = 0 if t < strike_from else int(min(20, (t - strike_from) / (strike_to - strike_from) * 20 + 1))
    keep = {0, 1, 3, 10, 11}
    order = [i for i in range(25) if i not in keep]
    for i, nm in enumerate(names):
        col, row = i // 13, i % 13
        x, y = 60 + col * 430, 110 + row * 48
        d.text((x, y), nm, font=F(32, "Semi"), fill="#FFF8EC")
        if i in order[:n_str]:
            w = d.textlength(nm, font=F(32, "Semi"))
            d.line((x - 6, y + 20, x + w + 6, y + 18), fill="#E25D5D", width=6)
    D.paste_pop(img, c, t, t0, 540, 640, -1)

def rule_card(img, t, t0, label, txt, y, col, rot=-1):
    if t < t0: return
    c = D.panel(940, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 260, 140), 22, fill=col)
    d.text((141, 86), label, font=F(46), fill="#FFFFFF", anchor="mm")
    size = 50
    while d.textlength(txt, font=F(size)) > 640: size -= 2
    d.text((284, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def stat_card(img, t, t0, big, small, y, col, rot=-2):
    if t < t0: return
    c = D.panel(700, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((350, 90), big, font=F(108), fill=col, anchor="mm"); d.text((350, 172), small, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def counter_card(img, t, t0, n_from, n_to, label, y, col, dur=1.4, pre="₹"):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    stat_card(img, t, t0, f"{pre}{n:,}", label, y, col)

def keyword_card(img, t, t0, word):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((230, 112, 590, 228), 24, fill="#C2185B")
    d.text((410, 170), f"\"{word}\"", font=F(92), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 1100, -2)

# ------------------------------------------------------------------ scenes
def s_bin(t):
    img = PLAIN().copy()
    put(img, "e17_rekha", 0.95, 860, 1820, t, "show" if t < 3.0 else "facepalm", "sad", 0.4)
    img.alpha_composite(BIN(), (-190, 120)); return img

def s_shop(t):
    img = SHOP().copy()
    put(img, "e17_rekha", 0.95, 540, 1400, t, cyc(t, ["explain", "show", "point"], 2.3), "happy" if t < 9.5 else "worried", 0.4)
    img.alpha_composite(CNT("many")); return img

def s_chintu(t):
    img = SHOP().copy()
    put(img, "e17_rekha", 0.85, 720, 1380, t, "show" if t < 16 else "explain", "happy", 0.4)
    img.alpha_composite(CNT("many"))
    put(img, "e17_maa", 0.95, 830, 1980, t, "rest", "happy", 2.0, back=True)
    put(img, "e17_chintu", 0.8, 330, 1900, t, "cheer" if t > 15.0 else "explain", "happy", 1.3)
    return img

def s_bite(t):
    img = PLAIN2().copy()
    put(img, "e17_chintu", 1.35, 540, 2100, t, "rest" if t < 21.8 else "show", "happy" if t < 20.8 else "sad", 1.3)
    slice_plate(img, 540, 1500, 1.6, bitten=t > 20.0)
    return img

def s_rekha(t):
    img = SHOP().copy()
    img = img.filter(ImageFilter.GaussianBlur(5))
    put(img, "e17_rekha", 1.35, 540, 2080, t, "rest", "sad" if t < 28 else "tired", 0.4)
    return img

def s_night(t):
    img = SHOP("night").copy()
    put(img, "e17_rekha", 1.0, 780, 2060, t, "write", "neutral" if t < 33 else "happy", 0.4)   # below the menu board
    return img

def s_one(t):
    img = SHOP().copy()
    put(img, "e17_rekha", 0.9, 300, 1400, t, cyc(t, ["show", "point"], 2.4), "happy", 0.4)
    img.alpha_composite(CNT("one")); return img

def s_taste(t):
    img = PLAIN().copy()
    put(img, "e17_rekha", 0.85, 540, 1350, t, cyc(t, ["explain", "show"], 2.2), "happy", 0.4)
    put(img, "e17_cust1", 0.95, 190, 1780, t, cyc(t, ["think", "cheer"], 2.6), "happy", 1.6)
    put(img, "e17_cust2", 0.95, 890, 1780, t, cyc(t, ["cheer", "point"], 2.6, 1.0), "happy", 2.6)
    img.alpha_composite(TRAY(), (0, 120)); return img

def s_queue(t):
    img = FRONT().copy()
    put(img, "e17_cust2", 0.62, 860, 1640, t, "wave", "happy", 2.6)
    put(img, "e17_cust1", 0.66, 700, 1680, t, "rest", "happy", 1.6)
    put(img, "e17_maa", 0.78, 470, 1780, t, "rest", "happy", 2.0)
    put(img, "e17_chintu", 0.72, 250, 1850, t, "cheer" if t > 48.3 else "wave", "happy", 1.3)
    return img

def s_smile(t):
    img = PLAIN2().copy()
    img.alpha_composite(CAKE(), (0, 380))
    put(img, "e17_chintu", 1.3, 540, 2120, t, "rest" if t < 54.3 else "cheer", "happy", 1.3, blink=(54.4 < t < 56.6))
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e17_rekha", 0.95, 540, 2060, t, "cheer" if t > 60 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 62.7, "THE ONE", "THING", "Gary Keller",
                [("Woh ek kaam kya hai,", "Bold"), ("jisse baaki sab aasaan ho jaaye?", "Bold")], c1="#C2185B", c2="#E9A23B")
    return img

def s_end(t):
    img = SHOP().copy()
    put(img, "e17_rekha", 0.9, 760, 1400, t, cyc(t, ["wave", "explain"], 2.4), "happy", 0.4)
    img.alpha_composite(CNT("one"))
    put(img, "e17_chintu", 0.8, 230, 1840, t, cyc(t, ["wave", "cheer"], 2.2, 1.0), "happy", 1.3)
    return img

SHOTS = [(0.0, s_bin, 1.0, 1.1, 540, 540, 980, 1000), (4.8, s_shop, 1.12, 1.0, 540, 540, 1000, 960),
         (13.56, s_chintu, 1.0, 1.08, 540, 500, 960, 980), (18.7, s_bite, 1.0, 1.1, 540, 540, 980, 960),
         (24.6, s_rekha, 1.08, 1.0, 540, 540, 960, 960), (31.1, s_night, 1.0, 1.06, 540, 540, 960, 940),
         (34.55, s_one, 1.1, 1.0, 560, 540, 980, 960), (40.4, s_taste, 1.0, 1.06, 540, 540, 960, 980),
         (46.0, s_queue, 1.08, 1.0, 540, 540, 1000, 960), (52.45, s_smile, 1.0, 1.1, 540, 540, 980, 960),
         (56.9, s_result, 1.0, 1.04, 540, 540, 960, 940), (62.55, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (70.1, s_end, 1.1, 1.0, 540, 540, 1000, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [1.68, 7.16, 12.38, 17.32, 21.82, 26.8, 33.06, 34.56, 40.42, 51.64, 55.7, 59.22, 61.0, 72.6]

def overlays(img, t):
    if t < 4.8:
        counter_card(img, t, 1.2, 0, 3000, "ROZ KA CAKE · KOODAY MEIN", 330, "#E25D5D", 1.4)
    if 4.8 <= t < 13.56:
        D.label(img, "BHOPAL · REKHA BAKERY", t, 4.9, y=300)
        if 7.16 <= t < 12.3: stat_card(img, t, 7.18, "25", "FLAVOUR, ROZ", 1160, "#C2185B", 3)
        if t >= 12.38: D.stamp(img, t, 12.4, "AADHA BACH JAATA", 1180, 2.0, x=540, size=74, col="#FFFFFF", bgc="#E25D5D")
    if 13.56 <= t < 18.7:
        D.label(img, "CHINTU · 8 SAAL", t, 13.7, y=300)
        if t >= 17.32: stat_card(img, t, 17.34, "CHOCOLATE", "WALNUT · HAR BIRTHDAY", 1120, "#5A3624", 2)
    if 18.7 <= t < 24.6 and t >= 21.82: bubble(img, t, 21.85, "Didi… pichli baar jaisa nahi hai.", 540, 420, "#FFFFFF", tail="left")
    if 24.6 <= t < 31.1 and t >= 26.8:
        c = D.panel(900, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
        d.text((450, 74), "25 CAKE BANAYE…", font=F(64), fill="#C2185B", anchor="mm"); d.text((450, 150), "EK BHI DIL SE NAHI", font=F(64), fill="#3A2C24", anchor="mm")
        D.paste_pop(img, c, t, 26.85, 540, 380, -2)
    if 31.1 <= t < 34.55: menu_board(img, t, 31.2)
    if 34.55 <= t < 40.4:
        D.label(img, "REKHA DIDI KA NAYA TAREEKA", t, 34.6, y=300)
        rule_card(img, t, 34.6, "PEHLA", "Har hafte sirf 1 signature cake", 470, "#C2185B")
    if 40.4 <= t < 46.0:
        rule_card(img, t, 40.45, "DOOSRA", "Sunday tasting: grahak chunega", 300, "#E9A23B")
    if 46.0 <= t < 52.45:
        D.label(img, "AGLE MAHINE · CHINTU KA BIRTHDAY", t, 46.1, y=120)
        if t >= 51.64: D.stamp(img, t, 51.66, "BAHAR LINE!", 470, 2.0, x=540, size=86, col="#FFFFFF", bgc="#2E8B57")
    if 52.45 <= t < 56.9 and t >= 54.3: D.hearts_rise(img, t, 54.4, 760, 1000)
    if 56.9 <= t < 62.55:
        counter_card(img, t, 58.0, 3000, 200, "ROZ KA WASTE", 330, "#2E8B57", 1.2)
        if t >= 61.0: stat_card(img, t, 61.02, "+40%", "BIKRI", 600, "#C2185B", 2)
    if t >= 70.1:
        D.big_text(img, t, 70.5, "ZYADA SE NAHI,", 300, 100, "#FFFFFF")
        if t >= 72.6: D.big_text(img, t, 72.62, "EK YAADGAAR SE.", 420, 110, "#FFD54A")
        if t >= 75.0: keyword_card(img, t, 75.05, "EK")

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

SFX_POPS = [1.2, 4.9, 7.18, 12.4, 13.7, 17.34, 20.0, 21.85, 26.85, 31.2, 34.6, 40.45, 46.1, 51.66, 54.4, 58.0, 61.02, 62.7, 70.5, 72.62, 75.05]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
