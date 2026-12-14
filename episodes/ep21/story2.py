"""Episode 21: Kamla ben's saree shop, Surat. Never Split the Difference (Chris Voss). One hero, 3 changes.
Hook: 3 hours, 40 sarees opened, the customer walks out. Ending: question + "COMMENT mein likhiye!" (engine/ending.py).
Narration 82.3 s. All characters new (e21_*, charcheck OK). Sets: engine/world13.py."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw
import dwb as D, world2 as W2, world13 as X, char2 as C, ending as EN
from dwb import ease, F
_sp = importlib.util.spec_from_file_location("E19", os.path.join(HERE, "..", "ep19", "story2.py")); E19 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E19)
_sp3 = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp3); _sp3.loader.exec_module(E3)
bubble = E3.bubble
W, H = 1080, 1920

TOTAL = 82.6
P = [(0.12, 5.1, "3 ghante… 40 saree khol di… aur grahak bina kuch liye chali gayi!"),
     (5.34, 11.8, "Surat ki saree dukaan. Diwali ka season. Aur galle mein pichhle saal se aadha paisa."),
     (11.96, 17.2, "Kamla ben bolti bahut achha thi. \"Yeh dekho, yeh bhi dekho, yeh naya aaya hai.\""),
     (17.38, 20.6, "Par grahak jitna dekhta, utna uljhta."),
     (20.82, 26.8, "Nisha apni shaadi ke liye saree dhoondhne aayi thi. 3 baar aayi. Teeno baar khaali haath gayi."),
     (27.0, 33.4, "Us raat Kamla ben ne ginti ki. Mahine mein 10 mein se sirf 3 grahak kuch le kar gaye."),
     (33.66, 38.3, "Agle din se Kamla ben ne bolna kam kiya, aur poochhna shuru kiya."),
     (38.54, 45.5, "Pehla: saree kholne se pehle 3 sawaal. Mauka kya hai? Budget kitna? Kaun sa rang pasand hai?"),
     (45.7, 49.6, "Doosra: ek baar mein sirf 3 saree. Zyada nahi."),
     (49.86, 55.8, "Teesra: grahak ki baat dohrana. \"Toh aapko halki, par chamakti hui chahiye?\""),
     (56.06, 63.8, "Agle hafte Nisha phir aayi. 3 saree dekhi. Doosri pe ruk gayi. Aur apni maa, bhabhi, dono ko saath le aayi."),
     (64.06, 68.2, "Diwali ki bikri: ₹50,000 se ₹1,10,000."),
     (68.46, 74.5, "Chris Voss ki kitaab \"Never Split the Difference\" kehti hai: jo sunta hai, wahi jeetta hai."),
     (74.7, 78.6, "Kyunki grahak dikhane se nahi… samajhne se kharidta hai.")]
P = EN.split_captions(P)
D.set_captions(P, ["bina kuch liye", "aadha paisa.", "\"Yeh dekho,", "uljhta.", "khaali haath", "10 mein se", "poochhna", "3 sawaal.",
                   "sirf 3 saree.", "dohrana.", "ruk gayi.", "₹1,10,000.", "sunta hai,", "samajhne se"])
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
SHOP = lambda: cache("s", X.shop)
NIGHT = lambda: cache("n", lambda: X.shop("night"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#ECE3F4", "#E0D4EC"))
GAD = lambda n: cache(f"g{n}", lambda: X.gaddi_fg(pile=n))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=False, seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def chip(img, t, t0, text, x, y, col):
    if t < t0: return
    c = D.panel(300, 110, 26, col); d = ImageDraw.Draw(c)
    d.text((150, 55), text, font=F(54), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, x, y, -2)

def s_hook(t):
    img = SHOP().copy()
    put(img, "e21_kamla", 1.25, 700, 1960, t, "show", "worried" if t < 3 else "shock", 0.4)
    img.alpha_composite(GAD(40))
    x = 260 - max(0, t - 2.9) * 220
    put(img, "e21_nisha", 1.15, x, 2240, t, "rest", "neutral", 2.2, back=t > 2.9)
    return img

def s_shop(t):
    img = SHOP().copy()
    put(img, "e21_kamla", 0.95, 540, 1560, t, cyc(t, ["rest", "think"], 2.4), "worried", 0.4)
    img.alpha_composite(GAD(6))
    return img

def s_talk(t):
    img = SHOP().copy()
    put(img, "e21_kamla", 0.95, 740, 1560, t, cyc(t, ["show", "explain", "point"], 1.3), "happy", 0.4)
    img.alpha_composite(GAD(int(8 + (t - 11.9) * 3)))
    put(img, "e21_nisha", 1.05, 270, 2060, t, "think" if t > 17.3 else "rest", "worried" if t > 17.3 else "neutral", 2.2)
    return img

def s_nisha(t):
    img = SHOP().copy()
    put(img, "e21_kamla", 0.9, 740, 1520, t, "rest", "sad", 0.4)
    img.alpha_composite(GAD(30))
    put(img, "e21_nisha", 1.05, 300 - max(0, t - 24.5) * 200, 2060, t, "rest", "sad", 2.2, back=t > 24.5)
    return img

def s_night(t):
    img = NIGHT().copy()
    put(img, "e21_kamla", 1.05, 540, 1660, t, "write" if t < 30.2 else "facepalm", "tired", 0.4)
    img.alpha_composite(GAD(0))
    return img

def s_turn(t):
    img = PLAIN2().copy()
    put(img, "e21_kamla", 1.35, 540, 2120, t, "think" if t < 36 else "explain", "neutral" if t < 36 else "happy", 0.4)
    return img

def s_p1(t):
    img = SHOP().copy()
    put(img, "e21_kamla", 0.95, 760, 1560, t, cyc(t, ["explain", "point"], 1.8), "happy", 0.4)
    img.alpha_composite(GAD(0))
    put(img, "e21_maa", 1.0, 270, 2000, t, "think", "neutral", 3.1)
    return img

def s_p2(t):
    img = SHOP().copy()
    img.alpha_composite(cache("st", lambda: X.three_stand(-1)))
    put(img, "e21_kamla", 0.85, 860, 1700, t, "show", "happy", 0.4)
    return img

def s_p3(t):
    img = SHOP().copy()
    put(img, "e21_kamla", 0.95, 760, 1560, t, "explain", "happy", 0.4)
    img.alpha_composite(GAD(3))
    put(img, "e21_maa", 1.0, 270, 2000, t, "rest" if t < 54 else "cheer", "happy", 3.1)
    return img

def s_return(t):
    img = SHOP().copy()
    img.alpha_composite(cache("st1" if t > 59.3 else "st", lambda: X.three_stand(1 if t > 59.3 else -1)))
    put(img, "e21_kamla", 0.8, 900, 1700, t, "show", "happy", 0.4)
    if t > 61.3: put(img, "e21_maa", 0.85, 160, 1900, t, "cheer", "happy", 3.1)
    put(img, "e21_nisha", 1.0, 440, 2000, t, "point" if t > 59.3 else "think", "happy", 2.2)
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e21_kamla", 0.95, 540, 1880, t, "cheer" if t > 66 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 68.5, "NEVER SPLIT", "THE DIFFERENCE", "Chris Voss", [("Jo sunta hai,", "Bold"), ("wahi jeetta hai.", "Bold")], c1="#7A1F5E", c2="#2E8B57")
    return img

def s_end(t):
    img = SHOP().copy()
    put(img, "e21_nisha", 0.9, 300, 1760, t, cyc(t, ["wave", "explain"], 2.4, 1.0), "happy", 2.2)
    put(img, "e21_kamla", 0.92, 790, 1760, t, cyc(t, ["explain", "wave"], 2.6), "happy", 0.4)
    return img

SHOTS = [(0.0, s_hook, 1.0, 1.1, 540, 540, 960, 940), (5.3, s_shop, 1.1, 1.0, 540, 540, 960, 960),
         (11.9, s_talk, 1.0, 1.06, 540, 540, 980, 960), (20.8, s_nisha, 1.06, 1.0, 540, 540, 980, 960),
         (27.0, s_night, 1.0, 1.06, 540, 540, 960, 960), (33.66, s_turn, 1.0, 1.05, 540, 540, 960, 960),
         (38.54, s_p1, 1.0, 1.05, 540, 540, 980, 960), (45.7, s_p2, 1.05, 1.0, 540, 540, 960, 960),
         (49.86, s_p3, 1.0, 1.05, 540, 540, 980, 960), (56.06, s_return, 1.0, 1.06, 540, 540, 980, 960),
         (64.06, s_result, 1.0, 1.04, 540, 540, 960, 940), (68.46, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (74.7, s_end, 1.08, 1.0, 540, 540, 980, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [2.92, 10.48, 14.28, 23.72, 30.28, 38.54, 45.7, 49.86, 59.34, 65.36, 76.86]

def overlays(img, t):
    if t < 5.3:
        E19.red_grade(img, t, 0.55)
        E19.slam_text(img, t, 0.12, "3 GHANTE… 40 SAREE…", 300, 74, "#FFFFFF")
        E19.slam_text(img, t, 2.92, "BINA KUCH LIYE!", 430, 112, "#FF3B30", "#FFFFFF")
    if 5.3 <= t < 11.9:
        D.label(img, "SURAT · DIWALI SEASON", t, 5.4, y=300)
        if t >= 10.48: D.stamp(img, t, 10.5, "GALLA: AADHA", 560, 1.4, x=540, size=78, col="#FFFFFF", bgc="#C8323A")
    if 11.9 <= t < 20.8:
        if t < 13.9: D.name_tag(img, t, 12.0, "Kamla ben · Saree dukaan, Surat", 540, 1150, "#7A1F5E")
        if t >= 14.28: bubble(img, t, 14.3, "Yeh dekho, yeh bhi dekho!", 620, 640, "#FFFFFF", tail="right")
    if 20.8 <= t < 27.0:
        if t >= 23.72: D.stamp(img, t, 23.74, "3 BAAR · KHAALI HAATH", 520, 2.0, x=540, size=64, col="#FFFFFF", bgc="#7A1F5E")
    if 27.0 <= t < 33.66:
        if t >= 30.28: D.paste_pop(img, cache("reg", X.register_card), t, 30.3, 540, 560, -2)
    if 33.66 <= t < 38.54:
        D.label(img, "BOLNA KAM · POOCHHNA ZYADA", t, 33.8, y=300)
    if 38.54 <= t < 45.7:
        E19.rule_card(img, t, 38.6, "PEHLA", "Saree se pehle 3 sawaal", 300, "#7A1F5E")
        chip(img, t, 41.94, "MAUKA?", 540, 520, "#2E8B57"); chip(img, t, 43.0, "BUDGET?", 540, 650, "#E9A23B"); chip(img, t, 44.06, "RANG?", 540, 780, "#2E6FB5")
    if 45.7 <= t < 49.86:
        E19.rule_card(img, t, 45.75, "DOOSRA", "Ek baar mein sirf 3 saree", 300, "#2E8B57")
    if 49.86 <= t < 56.06:
        E19.rule_card(img, t, 49.9, "TEESRA", "Grahak ki baat dohrao", 300, "#E9A23B")
        if t >= 52.66: bubble(img, t, 52.7, "Toh aapko halki, par chamakti hui?", 620, 640, "#FFF1C9", tail="right")
    if 56.06 <= t < 64.06:
        D.label(img, "AGLE HAFTE", t, 56.1, y=300)
        if t >= 61.32: D.stamp(img, t, 61.34, "+ MAA + BHABHI", 520, 2.0, x=540, size=70, col="#FFFFFF", bgc="#2E8B57")
    if 64.06 <= t < 68.46:
        E19.counter_card(img, t, 65.36, 50000, 110000, "DIWALI KI BIKRI", 420, "#2E8B57", 1.8)
    if 74.7 <= t < 78.88:
        D.big_text(img, t, 74.9, "DIKHANE SE NAHI,", 300, 96, "#FFFFFF")
        if t >= 76.86: D.big_text(img, t, 76.88, "SAMAJHNE SE.", 420, 120, "#FFD54A")
    if t >= 78.88:
        EN.end_card(img, t, 78.88, ["Aapka grahak asal mein", "kya *DHOONDH*", "raha hai?"], 81.52)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    sx = sy = 0
    for t0, amp, dec in ((2.92, 24, 0.6), (10.48, 10, 0.35)):
        if t0 <= t < t0 + dec:
            k = 1 - (t - t0) / dec; sx += amp * k * math.sin((t - t0) * 70); sy += amp * 0.7 * k * math.cos((t - t0) * 83)
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [5.4, 10.5, 12.0, 14.3, 23.74, 30.3, 33.8, 38.6, 41.94, 43.0, 44.06, 45.75, 49.9, 52.7, 56.1, 61.34, 65.36, 68.5,
            74.9, 76.88, 78.88, 81.52]
HITS = [("riser", 2.92), ("boom", 2.92), ("boom", 10.5)]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), hits=HITS)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
