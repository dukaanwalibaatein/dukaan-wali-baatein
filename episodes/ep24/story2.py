"""Episode 24: Suresh bhai, auto driver, Lucknow. The Richest Man in Babylon (George S. Clason). One hero, 3 changes.
Hook: school office, ₹18,000 fee slip due tomorrow, wallet with ₹1,400, Gudiya looks down. Ending: question + COMMENT.
Narration 79.8 s (re-recorded: 20,000 -> 50,000). All characters new (e24_*). Sets: engine/world16.py."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw
import dwb as D, world2 as W2, world16 as X, char2 as C, ending as EN
from dwb import ease, F
_sp = importlib.util.spec_from_file_location("E19", os.path.join(HERE, "..", "ep19", "story2.py")); E19 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E19)
_sp3 = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp3); _sp3.loader.exec_module(E3)
bubble = E3.bubble
W, H = 1080, 1920

TOTAL = 80.1
P = [(0.1, 4.9, "12 saal auto chalaya… aur jeb mein sirf ₹1,400!"),
     (5.06, 8.8, "Gudiya ki school fees: ₹18,000. Kal tak."),
     (8.98, 21.0, "Lucknow mein Suresh bhai roz ₹800, ₹900 kamaate the. Par shaam tak sab kharch. Chai, CNG, kiraya, udhaar. Paisa aata tha… par rukta nahi tha."),
     (21.2, 27.5, "Us raat Gudiya ne poochha: \"Papa, main school chhod doon?\" Suresh bhai kuch bol nahi paaye."),
     (27.76, 29.8, "Agle din se 3 cheezein badli."),
     (29.92, 37.2, "Pehla: har din ki kamaai ka 10%, sabse pehle, ek alag dabbe mein. Chahe ₹100 hi kyun na ho."),
     (37.38, 41.8, "Doosra: udhaar band. Har sawari ka paisa usi waqt."),
     (41.94, 49.4, "Teesra: dabbe ka paisa kharch nahi, kaam pe lagaya. 2 saal baad, ek purana auto kiraye pe chalane ke liye."),
     (49.62, 58.4, "3 saal baad, wahi school. Gudiya ki fees poore saal ki, ek saath. Aur bahar khade the 2 auto. Dono Suresh bhai ke."),
     (58.62, 61.9, "Mahine ki kamaai: ₹20,000 se ₹50,000."),
     (62.14, 69.5, "George Clason ki kitaab \"The Richest Man in Babylon\" kehti hai: jo kamao, uska ek hissa pehle khud ko do."),
     (69.7, 74.0, "Kyunki amir kamaai se nahi… bachat ki aadat se bante hain.")]
P = EN.split_captions(P)
D.set_captions(P, ["₹1,400!", "₹18,000.", "Kal tak.", "sab kharch.", "rukta nahi", "school chhod doon?", "10%,", "udhaar band.",
                   "kaam pe lagaya.", "ek saath.", "Dono", "₹50,000.", "khud ko do.", "bachat ki aadat"])
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
OFF = lambda: cache("o", X.office)
DESK = lambda: cache("d", X.desk_fg)
EVE = lambda: cache("e", lambda: X.street("eve"))
DAY = lambda: cache("dy", lambda: X.street("day"))
NIGHT = lambda: cache("n", lambda: W2.plain("#2A2D4A", "#22253E"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#E2ECF6", "#D2E0EE"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=False, seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def pop(img, key, fn, t, t0, x, y, rot=-2):
    D.paste_pop(img, cache(key, fn), t, t0, x, y, rot)

def s_hook(t):
    img = OFF().copy()
    put(img, "e24_clerk", 0.85, 820, 1480, t, "show", "neutral", 2.1)
    put(img, "e24_suresh", 1.05, 320, 1800, t, "show" if t < 3.0 else "facepalm", "worried" if t < 3.0 else "sad", 0.7)
    put(img, "e24_gudiya", 0.8, 620, 1830, t, "rest", "sad", 1.9)
    img.alpha_composite(DESK())
    return img

def s_fee(t):
    img = OFF().copy()
    put(img, "e24_clerk", 1.0, 540, 1560, t, "explain", "neutral", 2.1)
    img.alpha_composite(DESK())
    return img

def s_road(t):
    img = EVE().copy() if t < 12.7 else cache("e2", lambda: X.street("night")).copy()
    a = X.auto(1.25); x = int(-60 + ((t - 8.98) * 60) % 200)
    img.alpha_composite(a, (x, 1230))
    put(img, "e24_suresh", 0.85, 760, 1700, t, cyc(t, ["explain", "show", "rest"], 2.2), "happy" if t < 12.7 else "tired", 0.7)
    return img

def s_night(t):
    img = NIGHT().copy()
    d = ImageDraw.Draw(img); d.ellipse((780, 200, 920, 340), fill="#F4E7B8")
    put(img, "e24_gudiya", 1.0, 330, 1980, t, "rest", "sad", 1.9)
    put(img, "e24_suresh", 1.05, 760, 1980, t, "rest" if t < 25.5 else "facepalm", "sad", 0.7)
    return img

def s_turn(t):
    img = PLAIN2().copy()
    put(img, "e24_suresh", 1.35, 540, 2120, t, "think", "neutral", 0.7)
    return img

def s_p1(t):
    img = DAY().copy()
    img.alpha_composite(cache("au", lambda: X.auto(1.25)), (-80, 1230))
    put(img, "e24_suresh", 0.95, 640, 1780, t, "show", "happy", 0.7)
    return img

def s_p2(t):
    img = DAY().copy()
    img.alpha_composite(cache("au", lambda: X.auto(1.25)), (-80, 1230))
    put(img, "e24_suresh", 0.95, 700, 1780, t, cyc(t, ["explain", "show"], 2.0), "happy", 0.7)
    return img

def s_p3(t):
    img = PLAIN().copy()
    put(img, "e24_suresh", 1.0, 700, 2000, t, "show", "happy", 0.7)
    return img

def s_return(t):
    img = DAY().copy() if t >= 55.0 else OFF().copy()
    if t >= 55.0:
        img.alpha_composite(cache("au2", lambda: X.auto(1.0, "#E9A23B")), (40, 1330))
        img.alpha_composite(cache("au3", lambda: X.auto(1.0)), (480, 1330))
        put(img, "e24_suresh", 0.9, 540, 1760, t, "cheer", "happy", 0.7)
        put(img, "e24_gudiya", 0.75, 300, 1900, t, "wave", "happy", 1.9)
    else:
        put(img, "e24_clerk", 0.85, 820, 1480, t, "rest", "happy", 2.1)
        put(img, "e24_suresh", 1.0, 320, 1800, t, "show", "happy", 0.7)
        put(img, "e24_gudiya", 0.8, 620, 1830, t, "cheer" if t > 51.9 else "rest", "happy", 1.9)
        img.alpha_composite(DESK())
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e24_suresh", 0.95, 540, 1880, t, "cheer" if t > 60.5 else "explain", "happy", 0.7)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 62.2, "THE RICHEST MAN", "IN BABYLON", "George S. Clason", [("Jo kamao, uska ek hissa", "Bold"), ("pehle khud ko do.", "Bold")], c1="#2E4A8C", c2="#C8323A")
    return img

def s_end(t):
    img = DAY().copy()
    img.alpha_composite(cache("au3", lambda: X.auto(1.0)), (520, 1330))
    put(img, "e24_gudiya", 0.8, 300, 1900, t, cyc(t, ["wave", "explain"], 2.4, 1.0), "happy", 1.9)
    put(img, "e24_suresh", 0.92, 640, 1780, t, cyc(t, ["explain", "wave"], 2.6), "happy", 0.7)
    return img

SHOTS = [(0.0, s_hook, 1.0, 1.08, 540, 540, 980, 960), (5.0, s_fee, 1.06, 1.0, 540, 540, 960, 960),
         (8.9, s_road, 1.0, 1.05, 540, 540, 960, 960), (21.1, s_night, 1.0, 1.08, 540, 540, 980, 980),
         (27.7, s_turn, 1.0, 1.04, 540, 540, 960, 960), (29.9, s_p1, 1.0, 1.05, 540, 540, 960, 940),
         (37.3, s_p2, 1.05, 1.0, 540, 540, 960, 960), (41.9, s_p3, 1.0, 1.05, 540, 540, 960, 960),
         (49.6, s_return, 1.0, 1.0, 540, 540, 960, 960), (58.6, s_result, 1.0, 1.04, 540, 540, 960, 940),
         (62.1, s_book, 1.0, 1.04, 540, 540, 960, 940), (69.6, s_end, 1.08, 1.0, 540, 540, 980, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [2.78, 6.54, 18.18, 23.06, 29.92, 31.98, 37.38, 41.94, 45.88, 49.62, 55.06, 57.02, 59.94, 71.86]

def overlays(img, t):
    if t < 5.0:
        E19.slam_text(img, t, 0.1, "12 SAAL AUTO…", 330, 96, "#FFFFFF")
        if t >= 2.78:
            pop(img, "wal", X.wallet, t, 2.8, 540, 760, 3)
            E19.slam_text(img, t, 2.8, "SIRF ₹1,400!", 470, 120, "#FF3B30", "#FFFFFF")
    if 5.0 <= t < 8.9:
        pop(img, "slip", X.fee_slip, t, 5.1, 540, 620)
        if t >= 7.88: D.stamp(img, t, 7.9, "KAL TAK!", 900, 1.0, x=540, size=86, col="#FFFFFF", bgc="#C8323A")
    if 8.9 <= t < 21.1:
        if t < 12.6: D.name_tag(img, t, 9.0, "Suresh bhai · Auto driver, Lucknow", 540, 420, "#2E8B57")
        if 12.78 <= t < 18.1:
            c = D.panel(820, 300, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
            items = ["Chai", "CNG", "Kiraya", "Udhaar"]
            n = min(4, int((t - 14.8) / 0.7) + 1) if t >= 14.86 else 0
            d.text((410, 70), "₹900 KAHAN GAYA?", font=F(58), fill="#3A2C24", anchor="mm")
            for i in range(n): d.text((110 + i * 200, 190), items[i], font=F(48), fill="#E0312B", anchor="mm")
            D.paste_pop(img, c, t, 12.8, 540, 460, -2)
        if t >= 18.18: D.stamp(img, t, 18.2, "PAISA RUKTA NAHI", 520, 1.4, x=540, size=66, col="#FFFFFF", bgc="#3E3A44")
    if 21.1 <= t < 27.7:
        if t >= 23.06: bubble(img, t, 23.08, "Papa, main school chhod doon?", 540, 700, "#FFFFFF", tail="left")
    if 27.7 <= t < 29.9:
        D.label(img, "AGLE DIN SE 3 BADLAAV", t, 27.8, y=300)
    if 29.9 <= t < 37.3:
        E19.rule_card(img, t, 30.0, "PEHLA", "10% sabse pehle, alag dabbe mein", 300, "#2E8B57")
        if t >= 31.98: D.paste_pop(img, X.dabba(min(1.0, (t - 32.0) / 4.0)), t, 32.0, 760, 760, -3)
        if t >= 35.4: D.stamp(img, t, 35.42, "CHAHE ₹100 HI HO", 1140, 1.4, x=540, size=60, col="#FFFFFF", bgc="#2E4A8C")
    if 37.3 <= t < 41.9:
        E19.rule_card(img, t, 37.4, "DOOSRA", "Udhaar band, paisa usi waqt", 300, "#C8323A")
    if 41.9 <= t < 49.6:
        E19.rule_card(img, t, 42.0, "TEESRA", "Dabbe ka paisa kaam pe", 300, "#E9A23B")
        if t >= 43.0: D.paste_pop(img, cache("db1", lambda: X.dabba(1.0)), t, 43.0, 300, 900, -3)
        if t >= 45.88:
            D.paste_pop(img, cache("aus", lambda: X.auto(0.7, "#E9A23B")), t, 45.9, 300, 1240, 0)
            D.label(img, "2 SAAL BAAD · AUTO KIRAYE PE", t, 46.0, y=560)
    if 49.6 <= t < 58.6:
        if t < 52.0: D.label(img, "3 SAAL BAAD", t, 49.7, y=300)
        if t >= 51.92 and t < 55.0: D.stamp(img, t, 52.0, "POORE SAAL KI FEES · EK SAATH", 520, 1.2, x=540, size=52, col="#FFFFFF", bgc="#2E8B57")
        if t >= 55.06: D.stamp(img, t, 55.1, "2 AUTO · DONO APNE", 520, 1.4, x=540, size=66, col="#FFFFFF", bgc="#E9A23B")
    if 58.6 <= t < 62.1:
        E19.counter_card(img, t, 58.7, 20000, 50000, "MAHINE KI KAMAAI", 420, "#2E8B57", 1.8)
    if 69.6 <= t < 74.06:
        D.big_text(img, t, 69.8, "KAMAAI SE NAHI,", 300, 92, "#FFFFFF")
        if t >= 71.86: D.big_text(img, t, 71.88, "BACHAT KI AADAT SE.", 420, 96, "#FFD54A")
    if t >= 74.06:
        EN.end_card(img, t, 74.06, ["Kamaai ka pehla hissa", "kise dete ho?", "*KHUD* ko ya kharche ko?"], 78.88)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    sx = sy = 0
    for t0, amp, dec in ((2.8, 22, 0.6), (7.9, 12, 0.4)):
        if t0 <= t < t0 + dec:
            k = 1 - (t - t0) / dec; sx += amp * k * math.sin((t - t0) * 70); sy += amp * 0.7 * k * math.cos((t - t0) * 83)
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [2.8, 5.1, 7.9, 9.0, 12.8, 18.2, 23.08, 27.8, 30.0, 32.0, 35.42, 37.4, 42.0, 43.0, 45.9, 49.7, 52.0, 55.1,
            58.7, 62.2, 69.8, 71.88, 74.06, 78.88]
HITS = [("riser", 2.78), ("boom", 2.8), ("boom", 7.9)]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), hits=HITS)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
