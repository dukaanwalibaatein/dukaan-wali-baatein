"""Episode 20: Manoj bhai's printing press, Jaipur. Rework (Jason Fried). One hero, 3 changes.
Hook = first line + first scene: 2 AM, red warning lamp, 500 wedding cards with the wrong date, cards spill.
Ending (owner rule 14 Dec): question + "COMMENT mein likhiye!" card (engine/ending.py), no keyword.
Narration 77.3 s. All characters new (e20_*, charcheck OK). Sets: engine/world12.py."""
import sys, os, math, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw
import dwb as D, world2 as W2, world12 as X, char2 as C, ending as EN
from dwb import ease, F
_sp = importlib.util.spec_from_file_location("E19", os.path.join(HERE, "..", "ep19", "story2.py")); E19 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E19)
_sp3 = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp3); _sp3.loader.exec_module(E3)
bubble = E3.bubble
W, H = 1080, 1920

TOTAL = 77.6
P = [(0.12, 4.2, "500 shaadi ke card… aur sab pe galat tareekh!"),
     (4.36, 10.1, "Raat ke 2 baje, Jaipur ki ek printing press mein, Manoj bhai ka haath kaanp raha tha."),
     (10.26, 14.92, "Dobara chhapai ka kharcha: ₹18,000. Aur shaadi parson thi."),
     (15.88, 21.2, "15 saal se Manoj bhai har kaam ko haan kehte the. \"Kal subah tak ho jayega.\""),
     (21.38, 24.6, "Din mein 20 order, raat mein 3 ghante neend."),
     (24.84, 29.8, "Sharma ji, unke sabse purane grahak, beti ki shaadi ke card lene aaye…"),
     (29.88, 33.3, "aur galat card dekh ke kuch bole hi nahi. Bas chale gaye."),
     (33.46, 37.8, "Us raat Manoj bhai ne machine band ki, aur pehli baar socha."),
     (38.0, 40.0, "Agle din se 3 cheezein badli."),
     (40.2, 43.7, "Pehla: \"kal tak chahiye\" wala kaam ab double rate pe."),
     (43.86, 48.0, "Doosra: har card chhapne se pehle grahak ka sign, proof pe."),
     (48.22, 52.8, "Teesra: raat 9 baje machine band. Chahe kuch bhi ho."),
     (53.04, 58.0, "2 mahine baad, Sharma ji wapas aaye. Bhatiji ki shaadi. 3 hafte pehle."),
     (58.2, 59.9, "Proof pe khud sign kiya."),
     (60.12, 64.4, "Order aadhe hue… par kamaai ₹25,000 se ₹40,000."),
     (64.64, 69.4, "Jason Fried ki kitaab \"Rework\" kehti hai: har kaam urgent nahi hota."),
     (69.64, 73.9, "Kyunki dukaan zyada haan se nahi… sahi na se chalti hai.")]
P = EN.split_captions(P)
D.set_captions(P, ["galat tareekh!", "2 baje,", "₹18,000.", "haan", "3 ghante", "Sharma ji,", "kuch bole hi nahi.", "pehli baar",
                   "3 cheezein", "double rate", "sign,", "9 baje", "wapas aaye.", "khud sign", "₹40,000.", "\"Rework\"", "sahi na"])
TALK = []
def talking(name, t): return False
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
NIGHT = lambda: cache("n", lambda: X.press("night", lamp=True))
NIGHTOFF = lambda: cache("no", lambda: X.press("night", lamp=False))
DAY = lambda: cache("d", lambda: X.press("day"))
DAYB = lambda: cache("db", lambda: X.press("day", board=True))
FG = lambda: cache("fg", X.counter_fg)
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#DDEAF3", "#CFDFEA"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=False, seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def falling_cards(img, t, t0, n=26):
    if t < t0: return
    rng = random.Random(4); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(n):
        x = rng.uniform(80, 1000); v = rng.uniform(700, 1300); r = rng.uniform(-3, 3)
        y = 700 + (t - t0) * v * (0.6 + 0.4 * (i % 3)) - rng.uniform(0, 200)
        if y > H + 100: continue
        a = r * (t - t0) * 2
        cx, cy, w2, h2 = x, y, 70, 46
        pts = [(cx + w2 * math.cos(a) * sx - h2 * math.sin(a) * sy, cy + w2 * math.sin(a) * sx + h2 * math.cos(a) * sy) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        d.polygon(pts, fill="#FFF6E0", outline="#B8860B", width=4)
    img.alpha_composite(ov)

def ins(img, t, t0, im, x, y, rot=0):
    if t >= t0: D.paste_pop(img, im, t, t0, x, y, rot)

# ------------------------------------------------------------------ scenes
def s_hook(t):
    img = NIGHT().copy()
    put(img, "e20_manoj", 1.5, 540, 2180, t, "show", "shock", 0.4)
    img.alpha_composite(FG())
    falling_cards(img, t, 2.8)
    return img

def s_night(t):
    img = NIGHT().copy()
    put(img, "e20_manoj", 1.0, 380, 1560, t, "facepalm" if t > 8 else "rest", "worried", 0.4)
    img.alpha_composite(FG())
    return img

def s_yes(t):
    img = DAY().copy()
    put(img, "e20_manoj", 1.0, 420, 1560, t, cyc(t, ["phone", "explain", "phone"], 1.6), "happy" if t < 21 else "tired", 0.4, rprop="phone")
    img.alpha_composite(FG())
    return img

def s_sharma(t):
    img = DAY().copy()
    put(img, "e20_manoj", 0.9, 760, 1500, t, "show" if t < 29.8 else "rest", "neutral" if t < 29.8 else "worried", 0.4, back=False)
    img.alpha_composite(FG())
    x = 300 if t < 30.6 else 300 - (t - 30.6) * 260
    put(img, "e20_sharma", 1.05, x, 2000, t, "rest", "happy" if t < 29.8 else "sad", 1.7, back=t > 30.6)
    return img

def s_think(t):
    img = NIGHTOFF().copy()
    put(img, "e20_manoj", 1.15, 540, 1760, t, "think", "sad", 0.4)
    img.alpha_composite(FG())
    return img

def s_turn(t):
    img = PLAIN2().copy()
    put(img, "e20_manoj", 1.35, 540, 2120, t, "explain", "happy", 0.4)
    return img

def s_p1(t):
    img = DAYB().copy()
    put(img, "e20_manoj", 0.95, 300, 1540, t, "point", "happy", 0.4)
    img.alpha_composite(FG())
    return img

def s_p2(t):
    img = PLAIN().copy()
    put(img, "e20_manoj", 1.1, 540, 2180, t, "show", "happy", 0.4)
    return img

def s_p3(t):
    img = NIGHTOFF().copy()
    put(img, "e20_manoj", 1.0, 540 + max(0, t - 50.5) * 120, 1560, t, "wave" if t > 50.5 else "point", "happy", 0.4)
    img.alpha_composite(FG())
    return img

def s_return(t):
    img = DAY().copy()
    put(img, "e20_manoj", 0.9, 760, 1500, t, "show", "happy", 0.4)
    img.alpha_composite(FG())
    put(img, "e20_sharma", 1.05, 300, 2000, t, "write" if t > 58.0 else "wave", "happy", 1.7)
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e20_manoj", 0.95, 540, 1880, t, "cheer" if t > 62.5 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 64.7, "REWORK", "", "Jason Fried", [("Har kaam", "Bold"), ("urgent nahi hota.", "Bold")], c1="#C2185B", c2="#2E8B57")
    return img

def s_end(t):
    img = DAY().copy()
    put(img, "e20_sharma", 0.9, 300, 1760, t, cyc(t, ["wave", "explain"], 2.4, 1.0), "happy", 1.7)
    put(img, "e20_manoj", 0.95, 790, 1760, t, cyc(t, ["explain", "wave"], 2.6), "happy", 0.4)
    return img

SHOTS = [(0.0, s_hook, 1.0, 1.1, 540, 540, 920, 900), (4.3, s_night, 1.08, 1.0, 520, 540, 980, 960),
         (15.0, s_yes, 1.0, 1.06, 540, 540, 960, 960), (24.8, s_sharma, 1.0, 1.06, 540, 540, 980, 960),
         (33.4, s_think, 1.06, 1.0, 540, 540, 960, 960), (38.0, s_turn, 1.0, 1.05, 540, 540, 960, 960),
         (40.2, s_p1, 1.0, 1.06, 540, 540, 940, 920), (43.86, s_p2, 1.05, 1.0, 540, 540, 960, 960),
         (48.22, s_p3, 1.0, 1.05, 540, 540, 960, 960), (53.0, s_return, 1.0, 1.06, 540, 540, 980, 960),
         (60.1, s_result, 1.0, 1.04, 540, 540, 960, 940), (64.6, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (69.6, s_end, 1.08, 1.0, 540, 540, 980, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [2.8, 12.1, 15.88, 29.88, 38.0, 40.2, 43.86, 48.22, 53.04, 61.66, 71.98]

def overlays(img, t):
    if t < 4.3:
        E19.red_grade(img, t, 0.9)
        ins(img, t, 0.6, cache("wc", lambda: X.wedding_card("12 FEB", True)), 540, 560, -4)
        E19.slam_text(img, t, 0.12, "500 SHAADI KE CARD…", 300, 74, "#FFFFFF")
        E19.slam_text(img, t, 2.8, "GALAT TAREEKH!", 960, 120, "#FF3B30", "#FFFFFF")
    if 4.3 <= t < 15.0:
        if t >= 7.68: D.name_tag(img, t, 7.7, "Manoj bhai · Printing press, Jaipur", 540, 1150, "#C2185B")
        if t >= 12.1: E19.counter_card(img, t, 12.1, 0, 18000, "DOBARA CHHAPAI", 380, "#E25D5D", 1.0)
        if t >= 14.52: D.stamp(img, t, 14.55, "SHAADI PARSON!", 600, 1.4, x=540, size=72, col="#FFFFFF", bgc="#C8323A")
    if 15.0 <= t < 24.8:
        if t >= 19.64: bubble(img, t, 19.66, "Kal subah tak ho jayega!", 560, 700, "#FFFFFF", tail="left")
        if t >= 21.38:
            c = D.panel(760, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
            d.text((380, 74), "20 ORDER / DIN", font=F(66), fill="#3A2C24", anchor="mm"); d.text((380, 158), "3 GHANTE NEEND", font=F(66), fill="#E0312B", anchor="mm")
            D.paste_pop(img, c, t, 21.4, 540, 420, -2)
    if 24.8 <= t < 33.4:
        D.label(img, "SHARMA JI · SABSE PURANE GRAHAK", t, 24.9, y=300)
        if t >= 29.88: ins(img, t, 29.9, cache("wc", lambda: X.wedding_card("12 FEB", True)), 540, 640, 3)
    if 33.4 <= t < 38.0:
        D.label(img, "RAAT · MACHINE BAND", t, 33.5, y=300)
    if 38.0 <= t < 40.2:
        D.label(img, "3 BADLAAV", t, 38.1, y=300)
    if 40.2 <= t < 43.86:
        E19.rule_card(img, t, 40.25, "PEHLA", "Rush kaam = double rate", 300, "#C2185B")
    if 43.86 <= t < 48.22:
        E19.rule_card(img, t, 43.9, "DOOSRA", "Chhapne se pehle proof pe sign", 300, "#2E8B57")
        if t >= 44.6: ins(img, t, 44.6, X.proof_slip(min(1, (t - 46.4) / 1.2) if t > 46.4 else 0), 540, 700, -2)
    if 48.22 <= t < 53.0:
        E19.rule_card(img, t, 48.3, "TEESRA", "Raat 9 baje machine band", 300, "#E9A23B")
        if t >= 49.5: ins(img, t, 49.52, cache("clk", X.clock_card), 540, 640, 0)
    if 53.0 <= t < 60.1:
        if t >= 55.6: D.label(img, "BHATIJI KI SHAADI · 3 HAFTE PEHLE", t, 55.62, y=300)
        if t >= 58.2: ins(img, t, 58.2, X.proof_slip(min(1, (t - 58.5) / 1.0) if t > 58.5 else 0), 540, 720, 2)
    if 60.1 <= t < 64.6:
        if t < 61.6: D.label(img, "ORDER AADHE", t, 60.15, y=300)
        E19.counter_card(img, t, 61.66, 25000, 40000, "MAHINE KI KAMAAI", 420, "#2E8B57", 1.8)
    if 69.6 <= t < 74.0:
        D.big_text(img, t, 69.8, "ZYADA HAAN SE NAHI,", 300, 90, "#FFFFFF")
        if t >= 71.98: D.big_text(img, t, 72.0, "SAHI NA SE.", 420, 120, "#FFD54A")
    if t >= 74.0:
        EN.end_card(img, t, 74.0, ["Aap kis kaam ko", "*NA* kehna", "seekh rahe ho?"], 76.34)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    sx, sy = (0, 0)
    for t0, amp, dec in ((2.8, 30, 0.7), (12.1, 10, 0.35)):
        if t0 <= t < t0 + dec:
            k = 1 - (t - t0) / dec; sx += amp * k * math.sin((t - t0) * 70); sy += amp * 0.7 * k * math.cos((t - t0) * 83)
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [0.6, 7.7, 12.1, 14.55, 19.66, 21.4, 24.9, 29.9, 33.5, 38.1, 40.25, 43.9, 44.6, 48.3, 49.52, 55.62, 58.2, 61.66,
            64.7, 69.8, 72.0, 74.0, 76.34]
HITS = [("riser", 2.8), ("boom", 2.8), ("boom", 12.1), ("boom", 14.55)]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), hits=HITS)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
