"""Episode 23: Nitin's pet shop, Ludhiana. The Automatic Customer (John Warrillow). One hero, 3 changes.
Hook: 11 PM, rain, shutter down, Kapoor aunty with Bruno and an empty bowl. Ending: question + "COMMENT mein likhiye!".
Narration 84.6 s. All characters new (e23_*, charcheck OK). Sets: engine/world15.py (with Bruno the dog)."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw
import dwb as D, world2 as W2, world15 as X, char2 as C, ending as EN
from dwb import ease, F
_sp = importlib.util.spec_from_file_location("E19", os.path.join(HERE, "..", "ep19", "story2.py")); E19 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E19)
_sp3 = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp3); _sp3.loader.exec_module(E3)
bubble = E3.bubble
W, H = 1080, 1920

TOTAL = 84.9
P = [(0.1, 5.0, "Raat 11 baje… Bruno bhookha tha… aur dukaan band!"),
     (5.26, 14.3, "Kapoor aunty, Nitin ki sabse purani grahak. Har mahine ₹4,000 ka khaana. Us raat ke baad, woh kabhi wapas nahi aayi."),
     (14.58, 25.8, "Ludhiana mein Nitin ki pet shop. Saaf, sasti, achhi. Par grahak tabhi aata jab khaana khatam ho jaata. Aur kabhi kabhi… woh raat ko khatam hota."),
     (26.04, 31.8, "Us mahine Nitin ne ginti ki. 25 purane grahak. 11 gayab."),
     (32.0, 35.3, "Phir Nitin ne bechna nahi, yaad rakhna shuru kiya."),
     (35.52, 41.8, "Pehla: har grahak ke kutte ka naam, khaana, aur kitne din chalta hai, ek register mein."),
     (42.02, 47.8, "Doosra: khaana khatam hone se 5 din pehle ek phone. \"Bruno ka khaana bhej doon?\""),
     (48.02, 53.1, "Teesra: mahine ka plan. Ghar pe delivery, har mahine apne aap."),
     (53.3, 59.5, "2 mahine baad Nitin ne khud Kapoor aunty ko phone kiya. \"Aunty, Bruno ka khaana kal pahunch jayega.\""),
     (59.7, 64.0, "Aunty ki aawaaz bhar aayi. Aur unhone apni behen ka number bhi de diya."),
     (64.26, 67.7, "Mahine ki kamaai: ₹30,000 se ₹55,000."),
     (67.94, 75.3, "John Warrillow ki kitaab \"The Automatic Customer\" kehti hai: grahak ko yaad mat dilao, uska kaam pehle kar do."),
     (75.48, 80.3, "Kyunki grahak sasti cheez se nahi… bharose ke intezaam se rukta hai.")]
P = EN.split_captions(P)
D.set_captions(P, ["Bruno", "dukaan band!", "₹4,000", "wapas nahi", "raat ko", "11 gayab.", "yaad rakhna", "register", "5 din pehle",
                   "apne aap.", "khud", "bhar aayi.", "₹55,000.", "pehle kar do.", "bharose"])
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
SHOP = lambda: cache("s", X.shop)
NSHOP = lambda: cache("ns", lambda: X.shop("night"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#E2F0E6", "#D3E6DA"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=False, seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def bruno(img, t, x, y, scale=1.0, mood="happy"):
    d = X.dog(scale, mood, t); img.alpha_composite(d, (int(x - d.width / 2), int(y - d.height)))

def counter(img, top=1460):
    img.alpha_composite(cache("cnt", lambda: W2.svg(f'<rect x="-10" y="{top}" width="1100" height="{1920-top}" fill="#6E8C5E" stroke="#2B2B2E" stroke-width="4"/><rect x="-10" y="{top}" width="1100" height="24" fill="#8AA878" stroke="#2B2B2E" stroke-width="4"/>', W, H)))

def s_hook(t):
    img = X.shutter_night(t)
    put(img, "e23_kapoor", 1.1, 330, 1900, t, "show" if t < 3.7 else "facepalm", "sad", 1.4)
    img.alpha_composite(cache("bowl", X.bowl), (190, 1560))
    bruno(img, t, 780, 1760, 1.05, "sad")
    return img

def s_kapoor(t):
    img = SHOP().copy()
    put(img, "e23_nitin", 0.9, 760, 1520, t, "show", "happy", 0.4)
    counter(img)
    gone = t > 11.2
    x = 300 if not gone else 300 - (t - 11.2) * 240
    put(img, "e23_kapoor", 1.0, x, 1980, t, "rest", "happy" if not gone else "sad", 1.4, back=gone)
    bruno(img, t, x + 260, 1960, 0.8, "happy" if not gone else "sad")
    return img

def s_shop(t):
    img = SHOP().copy() if t < 22.8 else NSHOP().copy()
    put(img, "e23_nitin", 0.95, 540, 1560, t, cyc(t, ["show", "explain", "rest"], 2.0), "happy" if t < 19.3 else "worried", 0.4)
    counter(img)
    return img

def s_count(t):
    img = NSHOP().copy()
    put(img, "e23_nitin", 1.0, 540, 1620, t, "write" if t < 29 else "facepalm", "tired", 0.4)
    counter(img)
    return img

def s_turn(t):
    img = PLAIN2().copy()
    put(img, "e23_nitin", 1.35, 540, 2120, t, "think" if t < 33.5 else "explain", "neutral" if t < 33.5 else "happy", 0.4)
    return img

def s_p1(t):
    img = SHOP().copy()
    put(img, "e23_nitin", 0.95, 780, 1560, t, "write", "happy", 0.4)
    counter(img)
    return img

def s_p2(t):
    img = SHOP().copy()
    put(img, "e23_nitin", 1.0, 540, 1620, t, "phone", "happy", 0.4, rprop="phone")
    counter(img)
    return img

def s_p3(t):
    img = PLAIN().copy()
    put(img, "e23_nitin", 1.1, 540, 2180, t, "show", "happy", 0.4)
    return img

def s_return(t):
    img = Image.new("RGBA", (W, H), "#FBE3D2")
    top = cache("top", lambda: SHOP().crop((0, 400, W, 1360)).resize((W, 960)))
    img.alpha_composite(top, (0, 0))
    put(img, "e23_nitin", 0.75, 540, 1100, t, "phone", "happy", 0.4, rprop="phone")
    bot = cache("bot", lambda: W2.plain("#F6DDE2", "#EDCDD4").crop((0, 0, W, 960)))
    img.alpha_composite(bot, (0, 960))
    d = ImageDraw.Draw(img); d.rectangle((0, 952, W, 968), fill="#FFFFFF")
    put(img, "e23_kapoor", 0.8, 380, 1830, t, "phone" if t < 59.6 else "facepalm", "happy" if t < 59.6 else "sad", 1.4, rprop="phone" if t < 59.6 else "")
    bruno(img, t, 780, 1900, 0.8, "happy")
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e23_nitin", 0.95, 540, 1880, t, "cheer" if t > 66 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 68.0, "THE AUTOMATIC", "CUSTOMER", "John Warrillow", [("Grahak ko yaad mat dilao,", "Bold"), ("uska kaam pehle kar do.", "Bold")], c1="#1F7A6E", c2="#C8323A")
    return img

def s_end(t):
    img = SHOP().copy()
    put(img, "e23_kapoor", 0.9, 280, 1760, t, cyc(t, ["wave", "explain"], 2.4, 1.0), "happy", 1.4)
    put(img, "e23_nitin", 0.92, 790, 1760, t, cyc(t, ["explain", "wave"], 2.6), "happy", 0.4)
    bruno(img, t, 520, 1900, 0.75, "happy")
    return img

SHOTS = [(0.0, s_hook, 1.0, 1.08, 540, 540, 980, 960), (5.2, s_kapoor, 1.08, 1.0, 540, 540, 980, 960),
         (14.5, s_shop, 1.0, 1.06, 540, 540, 960, 960), (26.0, s_count, 1.0, 1.06, 540, 540, 960, 960),
         (32.0, s_turn, 1.0, 1.05, 540, 540, 960, 960), (35.5, s_p1, 1.0, 1.05, 540, 540, 960, 940),
         (42.0, s_p2, 1.05, 1.0, 540, 540, 960, 960), (48.0, s_p3, 1.0, 1.05, 540, 540, 960, 960),
         (53.3, s_return, 1.0, 1.0, 540, 540, 960, 960), (64.2, s_result, 1.0, 1.04, 540, 540, 960, 940),
         (67.9, s_book, 1.0, 1.04, 540, 540, 960, 940), (75.4, s_end, 1.08, 1.0, 540, 540, 980, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [3.78, 8.74, 11.24, 30.4, 35.52, 42.02, 48.02, 56.74, 62.9, 65.4, 77.96]

def overlays(img, t):
    if t < 5.2:
        E19.slam_text(img, t, 0.1, "RAAT 11 BAJE…", 330, 96, "#FFFFFF")
        E19.slam_text(img, t, 3.78, "DUKAAN BAND!", 470, 124, "#FF3B30", "#FFFFFF")
    if 5.2 <= t < 14.5:
        D.label(img, "KAPOOR AUNTY · SABSE PURANI GRAHAK", t, 5.3, y=300)
        if 8.74 <= t < 11.2: E19.counter_card(img, t, 8.76, 0, 4000, "HAR MAHINE KA KHAANA", 520, "#1F7A6E", 0.8)
        if t >= 11.24: D.stamp(img, t, 11.26, "KABHI WAPAS NAHI AAYI", 520, 2.0, x=540, size=62, col="#FFFFFF", bgc="#C8323A")
    if 14.5 <= t < 26.0:
        if t < 19.2: D.name_tag(img, t, 14.6, "Nitin · Pet shop, Ludhiana", 540, 1150, "#1F7A6E")
        if t >= 22.82: D.stamp(img, t, 22.84, "KHAANA KHATAM… RAAT KO", 520, 1.4, x=540, size=60, col="#FFFFFF", bgc="#3E3A44")
    if 26.0 <= t < 32.0:
        if t >= 28.32:
            c = D.panel(820, 230, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
            d.text((410, 74), "25 PURANE GRAHAK", font=F(66), fill="#3A2C24", anchor="mm")
            if t >= 30.4: d.text((410, 166), "11 GAYAB", font=F(86), fill="#E0312B", anchor="mm")
            D.paste_pop(img, c, t, 28.34, 540, 420, -2)
    if 32.0 <= t < 35.5:
        D.label(img, "BECHNA NAHI · YAAD RAKHNA", t, 32.1, y=300)
    if 35.5 <= t < 42.0:
        E19.rule_card(img, t, 35.6, "PEHLA", "Har kutte ka naam + khaana", 300, "#1F7A6E")
        if t >= 37.0: D.paste_pop(img, cache("reg", X.register), t, 37.0, 470, 720, -2)
    if 42.0 <= t < 48.0:
        E19.rule_card(img, t, 42.1, "DOOSRA", "Khatam hone se 5 din pehle phone", 300, "#2E8B57")
        if t >= 45.44: bubble(img, t, 45.46, "Bruno ka khaana bhej doon?", 560, 640, "#FFFFFF", tail="left")
    if 48.0 <= t < 53.3:
        E19.rule_card(img, t, 48.1, "TEESRA", "Mahine ka plan, ghar pe delivery", 300, "#E9A23B")
        if t >= 49.0: D.paste_pop(img, X.plan_calendar(min(4, int((t - 49.4) / 0.6) + 1) if t > 49.4 else 0), t, 49.0, 540, 760, -2)
    if 53.3 <= t < 64.2:
        if t < 56.7: D.label(img, "2 MAHINE BAAD", t, 53.4, y=300)
        if 56.74 <= t < 59.6: bubble(img, t, 56.76, "Aunty, Bruno ka khaana kal pahunch jayega.", 560, 560, "#FFFFFF", tail="left")
        if t >= 62.9: D.stamp(img, t, 62.92, "+ BEHEN KA NUMBER", 1240, 1.4, x=540, size=66, col="#FFFFFF", bgc="#2E8B57")
    if 64.2 <= t < 67.9:
        E19.counter_card(img, t, 64.3, 30000, 55000, "MAHINE KI KAMAAI", 420, "#2E8B57", 1.8)
    if 75.4 <= t < 80.54:
        D.big_text(img, t, 75.6, "SASTI CHEEZ SE NAHI,", 300, 86, "#FFFFFF")
        if t >= 77.96: D.big_text(img, t, 77.98, "BHAROSE SE.", 420, 120, "#FFD54A")
    if t >= 80.54:
        EN.end_card(img, t, 80.54, ["Aapka grahak har mahine", "kaun sa *KAAM*", "bhool jaata hai?"], 83.76)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    sx = sy = 0
    for t0, amp, dec in ((3.78, 22, 0.6), (11.24, 10, 0.35)):
        if t0 <= t < t0 + dec:
            k = 1 - (t - t0) / dec; sx += amp * k * math.sin((t - t0) * 70); sy += amp * 0.7 * k * math.cos((t - t0) * 83)
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [5.3, 8.76, 11.26, 14.6, 22.84, 28.34, 30.4, 32.1, 35.6, 37.0, 42.1, 45.46, 48.1, 49.0, 53.4, 56.76, 62.92, 64.3,
            68.0, 75.6, 77.98, 80.54, 83.76]
HITS = [("riser", 3.78), ("boom", 3.78), ("boom", 11.26)]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), hits=HITS)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
