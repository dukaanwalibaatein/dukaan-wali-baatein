"""Episode 15: Harish bhai ki chhutti (Harish Hardware, Pune). Clockwork (Mike Michalowicz). One-hero emotional story.
Full narration 95.0 s. No music, SFX 50%, no brand names. ALL characters new (e15_*, charcheck OK).
Set look: Harish Hardware sage/stone/red + pegboard, shop front with Tuesday board, school hall, sports ground, home night."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world5 as W5, world7 as W7, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 95.2
P = [(0.10, 3.08, "15 saal… 365 din."), (3.84, 7.80, "Harish bhai ki hardware dukaan ek din bhi band nahi hui."),
     (7.86, 10.88, "Pune ki market mein, chaabi se lekar pipe tak,"), (11.26, 13.62, "har cheez Harish bhai khud dete the."),
     (13.66, 16.16, "Helper Sonu bas saaman uthata tha."), (16.20, 19.54, "Us Saturday, bete Aarav ka school function tha."),
     (19.60, 21.56, "Pehli baar stage pe."), (21.60, 23.04, "\"Papa… aap aaoge na?\""), (23.76, 25.40, "Dukaan pe bheed thi."),
     (25.44, 28.74, "Harish bhai ne socha… \"Bas 1 ghanta aur.\""), (28.80, 31.88, "Jab pahunche, hall khaali ho chuka tha."),
     (31.96, 35.36, "Aarav ne chupchaap apna crown bag mein rakh diya."), (35.40, 37.96, "Us raat BP 180 tha."),
     (38.00, 41.08, "Doctor bole: \"Jo dukaan aapke bina nahi chalti…"), (41.50, 43.98, "woh dukaan nahi, naukri hai.\""),
     (44.02, 45.68, "Harish bhai ne pehli baar socha…"), (46.30, 49.28, "dukaan ko mere bina chalna seekhna hoga."),
     (49.32, 52.18, "Pehla: har kaam ki ek chhoti copy."), (52.24, 54.82, "Kaunsa saaman kahan, kaunsa daam kitna."),
     (55.40, 58.72, "Doosra: roz 1 ghanta, Sonu counter pe."), (58.76, 61.82, "Harish bhai sirf dekhte… bolte nahi."),
     (61.86, 64.24, "Teesra: dukaan pe board laga:"), (64.28, 67.46, "\"Har Tuesday, Sonu bhaiya aapki seva mein.\""),
     (67.52, 69.80, "3 mahine baad, Aarav ka sports day."), (70.20, 73.54, "Harish bhai sabse aage… sabse zor se taali!"),
     (73.60, 74.12, "Aur dukaan?"), (74.64, 77.80, "Us Tuesday ki bikri ₹18,000."), (77.84, 78.90, "Bina Harish bhai ke."),
     (79.46, 82.40, "Mike Michalowicz ki kitaab \"Clockwork\" kehti hai:"), (82.90, 87.02, "jo dukaan sirf malik se chale, woh malik ko kha jaati hai."),
     (87.06, 90.84, "Kyunki dukaan mehnat se nahi, system se badhti hai."), (90.90, 92.66, "Aapne aakhri chhutti kab li thi?"),
     (93.14, 94.78, "Comment mein \"CHHUTTI\" likho.")]
D.set_captions(P, ["15 saal…", "365 din.", "ek din bhi", "khud", "Sonu", "Aarav", "stage", "aaoge na?", "bheed", "1 ghanta aur.",
                   "khaali", "crown", "BP 180", "naukri hai.", "mere bina", "Pehla", "copy.", "Doosra", "1 ghanta,", "bolte nahi.",
                   "Teesra", "Har Tuesday,", "sports day.", "sabse aage…", "taali!", "₹18,000.", "Bina", "Clockwork", "kha jaati hai.",
                   "system se", "chhutti", "CHHUTTI"])
TALK = [("e15_aarav", 21.60, 23.04), ("e15_harish", 25.44, 28.74), ("e15_doctor", 38.00, 43.98), ("e15_sonu", 55.40, 61.82)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)
def cyc(t, opts, per=2.8, off=0.0):
    """Change gesture/mood every ~per seconds so nobody freezes (owner rule: react every ~3 s)."""
    return opts[int((t + off) / per) % len(opts)]

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
SHOP = lambda m="day": cache(f"s{m}", lambda: W2.room("HARISH HARDWARE", "#C8323A", "hardware", seed=7, mode=m, back_items="pegboard", theme="sage", floor="stone", wood="red"))
CNT = lambda copy=False: cache(f"c{copy}", lambda: W7.hw_counter_fg(1400, copy))
FRONT = lambda: cache("front", W7.shop_front)
HALL = lambda: cache("hall", W7.school_hall)
GROUND = lambda: cache("gr", W7.sports_ground)
HOME = lambda: cache("home", W5.home_night)
PLAIN = lambda: cache("pl", lambda: W2.plain("#E5E9D6", "#D8DEC5"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#F7ECC9", "#EEDFB5"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ props / inserts
def crown(img, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    pts = [(x - 70 * s, y + 40 * s), (x - 70 * s, y - 20 * s), (x - 35 * s, y + 10 * s), (x, y - 40 * s), (x + 35 * s, y + 10 * s), (x + 70 * s, y - 20 * s), (x + 70 * s, y + 40 * s)]
    d.polygon(pts, fill="#F2C14E", outline="#4A3A30"); d.line(pts + [pts[0]], fill="#4A3A30", width=4)
    for k, c in enumerate(("#E25D5D", "#3E86B8", "#2E8B57")):
        d.ellipse((x - 45 * s + k * 40 * s, y + 14 * s, x - 31 * s + k * 40 * s, y + 28 * s), fill=c)

def school_bag(img, x, y, open_=True):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 90, y - 70, x + 90, y + 110), 24, fill="#2E6FB5", outline="#4A3A30", width=5)
    d.rounded_rectangle((x - 60, y + 10, x + 60, y + 80), 14, fill="#3E86B8", outline="#4A3A30", width=3)
    if open_: d.rectangle((x - 80, y - 72, x + 80, y - 60), fill="#1F4E8C")

def clock_card(img, t, t0):
    if t < t0: return
    c = D.panel(260, 260, 130, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.ellipse((20, 20, 240, 240), outline="#4A3A30", width=8)
    a = (t - t0) * 6.0
    d.line((130, 130, 130 + 80 * math.sin(a), 130 - 80 * math.cos(a)), fill="#C8323A", width=8)
    d.line((130, 130, 130 + 50 * math.sin(a / 12), 130 - 50 * math.cos(a / 12)), fill="#4A3A30", width=10)
    D.paste_pop(img, c, t, t0, 880, 560, 0)

def bp_card(img, t, t0):
    if t < t0: return
    c = D.panel(420, 230, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((24, 24, 396, 150), 16, fill="#2E3A36")
    blink = int(t * 3) % 2 == 0
    d.text((210, 88), "BP 180", font=F(96), fill="#FF6B5E" if blink else "#E25D5D", anchor="mm")
    d.text((210, 192), "khatre ka nishaan", font=F(38, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 420, -3)

def rule_card(img, t, t0, label, txt, y, col, rot=-1):
    if t < t0: return
    c = D.panel(940, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 260, 140), 22, fill=col)
    d.text((141, 86), label, font=F(46), fill="#FFFFFF", anchor="mm")
    size = 50
    while d.textlength(txt, font=F(size)) > 640: size -= 2
    d.text((284, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def counter_card(img, t, t0, n_from, n_to, label, y, col="#2E8B57", dur=1.4, pre="₹", fmt="{:,}"):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    c = D.panel(720, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((360, 90), pre + fmt.format(n), font=F(112), fill=col, anchor="mm")
    d.text((360, 172), label, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def keyword_card(img, t, t0, word):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((120, 112, 700, 228), 24, fill="#E0803E")
    d.text((410, 170), f"\"{word}\"", font=F(88), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 720, -2)

# ------------------------------------------------------------------ scenes
def s_open(t):
    img = SHOP().copy()
    put(img, "e15_harish", 1.0, 540, 1420, t, cyc(t, ["rest", "write", "think"], 2.6), "tired", 0.4)
    img.alpha_composite(CNT()); return img

def s_busy(t):
    img = SHOP().copy()
    put(img, "e15_sonu", 0.62, 250, 1230, t, cyc(t, ["hold", "rest"], 2.4), "neutral", 2.2)
    put(img, "e15_harish", 0.95, 600, 1420, t, cyc(t, ["explain", "show", "point", "explain"], 2.2), cyc(t, ["happy", "neutral"], 3.0), 0.4)
    img.alpha_composite(CNT())
    put(img, "e15_cust1", 1.1, 210, 1960, t, "rest", "neutral", 1.4, back=True)
    put(img, "e15_cust2", 1.0, 880, 1940, t, "rest", "neutral", 3.1, back=True)
    return img

def s_aarav(t):
    img = HOME().copy()
    put(img, "e15_harish", 1.05, 790, 1600, t, "phone", "neutral" if t < 21.6 else "worried", 0.4, rprop="phone")
    put(img, "e15_aarav", 0.82, 340, 1760, t, "show" if t < 21.6 else "explain", "happy" if t < 21.6 else "worried", 1.7)
    crown(img, 340, 1010 + 4 * math.sin(t * 3), 0.72)
    return img

def s_rush(t):
    img = SHOP().copy()
    put(img, "e15_harish", 0.95, 560, 1420, t, cyc(t, ["show", "think", "explain"], 1.8), "worried", 0.4)
    img.alpha_composite(CNT())
    put(img, "e15_cust2", 1.0, 190, 1960, t, "rest", "neutral", 3.1, back=True)
    put(img, "e15_cust1", 1.05, 900, 1980, t, "rest", "neutral", 1.4, back=True)
    return img

def s_hall(t):
    img = HALL().copy()
    put(img, "e15_aarav", 0.78, 560, 1640, t, "rest" if t < 32.4 else ("show" if t < 34.2 else "hold"), "sad", 1.7)
    if t < 32.4: crown(img, 560, 930, 0.7)   # still wearing it
    else:   # lifted off to the side (never across the face), then down into the bag
        p = min(1.0, (t - 32.4) / 1.8)
        if p < 0.4: x, y = 560 + 270 * ease(p / 0.4), 930 - 60 * math.sin(p / 0.4 * math.pi)
        else: x, y = 830, 930 + 470 * ease((p - 0.4) / 0.6)
        crown(img, x, y, 0.7 - 0.25 * p)
    school_bag(img, 830, 1430)
    put(img, "e15_harish", 1.2, 230, 2120, t, "rest", "sad", 0.4, back=True)
    return img

def s_bp(t):
    img = HOME().copy()
    put(img, "e15_harish", 1.0, 330, 1680, t, cyc(t, ["rest", "facepalm"], 2.8), "tired" if t < 41.5 else "sad", 0.4)
    put(img, "e15_doctor", 1.0, 770, 1660, t, cyc(t, ["explain", "point"], 2.4, 0.6) if t >= 38 else "rest", "worried", 2.6)
    return img

def s_think(t):
    img = SHOP("night").copy()
    put(img, "e15_harish", 1.0, 540, 1420, t, "think", "neutral" if t < 46.3 else "happy", 0.4)
    img.alpha_composite(CNT()); return img

def s_copy(t):
    img = SHOP().copy()
    put(img, "e15_harish", 1.0, 620, 1420, t, cyc(t, ["write", "write", "point"], 2.2), "happy", 0.4)
    img.alpha_composite(CNT(True)); return img

def s_sonu(t):
    img = SHOP().copy()
    put(img, "e15_harish", 0.8, 880, 1330, t, cyc(t, ["cross", "rest", "cross"], 2.6), cyc(t, ["neutral", "happy"], 3.0), 0.4)
    put(img, "e15_sonu", 1.0, 470, 1420, t, cyc(t, ["explain", "show", "point"], 2.0), "happy", 2.2)
    img.alpha_composite(CNT(True))
    put(img, "e15_cust2", 1.05, 200, 1980, t, "rest", "happy", 3.1, back=True)
    return img

def s_board(t):
    img = FRONT().copy()
    put(img, "e15_harish", 1.0, 830, 1880, t, "point" if t < 64.3 else "wave", "happy", 0.4)
    return img

def s_sports(t):
    img = GROUND().copy()
    put(img, "e15_kid2", 0.6, 760, 1370, t, "cheer", "happy", 4.1)
    put(img, "e15_aarav", 0.72, 540, 1470, t, "cheer" if t > 69 else "wave", "happy", 1.7)
    put(img, "e15_harish", 1.15, 250, 2050, t, "cheer" if t > 70.2 else "wave", "happy", 0.4)
    return img

def s_tuesday(t):
    img = SHOP().copy()
    put(img, "e15_sonu", 1.0, 520, 1420, t, cyc(t, ["show", "explain", "cheer"], 1.9), "happy", 2.2)
    img.alpha_composite(CNT(True))
    put(img, "e15_cust1", 1.05, 860, 1980, t, "rest", "happy", 1.4, back=True)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 79.5, "CLOCKWORK", "", "Mike Michalowicz",
                [("Jo dukaan sirf malik se chale,", "Bold"), ("woh malik ko kha jaati hai.", "Bold")], c1="#C8323A", c2="#2E8B57")
    return img

def s_end(t):
    img = GROUND().copy()
    put(img, "e15_aarav", 0.82, 680, 1860, t, cyc(t, ["wave", "cheer"], 2.4), "happy", 1.7)
    put(img, "e15_harish", 1.0, 360, 1880, t, cyc(t, ["wave", "explain"], 2.8, 1.0), "happy", 0.4)
    return img

SHOTS = [(0.0, s_open, 1.0, 1.1, 540, 540, 960, 920), (7.85, s_busy, 1.12, 1.0, 540, 540, 1000, 960),
         (16.2, s_aarav, 1.0, 1.1, 540, 520, 960, 980), (23.7, s_rush, 1.0, 1.12, 540, 560, 960, 920),
         (28.8, s_hall, 1.06, 1.0, 560, 540, 1000, 960), (35.4, s_bp, 1.0, 1.08, 540, 540, 960, 960),
         (44.0, s_think, 1.18, 1.04, 540, 540, 900, 940), (49.3, s_copy, 1.0, 1.06, 540, 560, 960, 960),
         (55.4, s_sonu, 1.06, 1.0, 540, 540, 960, 960), (61.9, s_board, 1.0, 1.06, 540, 520, 960, 960),
         (67.5, s_sports, 1.08, 1.0, 540, 540, 1000, 960), (73.6, s_tuesday, 1.0, 1.06, 540, 540, 960, 940),
         (79.4, s_book, 1.0, 1.04, 540, 540, 960, 940), (87.0, s_end, 1.1, 1.0, 540, 540, 1000, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [1.64, 6.18, 21.6, 25.44, 30.04, 36.52, 42.82, 49.32, 55.4, 61.86, 70.2, 76.16, 89.16]

def overlays(img, t):
    if t < 7.85:
        counter_card(img, t, 0.1, 0, 365, "DIN, 15 SAAL SE", 240, "#C8323A", 2.6, pre="")
        if t >= 5.82: D.stamp(img, t, 5.84, "0 CHHUTTI", 1150, 2.0, x=540, size=90, col="#FFFFFF", bgc="#C8323A")
    if 7.85 <= t < 16.2:
        D.label(img, "PUNE · HARISH HARDWARE", t, 8.0, y=300)
        if t >= 11.26: D.icon(img, "!", 860, 520, t, 11.3)
    if 16.2 <= t < 23.7:
        D.label(img, "SATURDAY · AARAV KA ANNUAL DAY", t, 16.35, y=300)
        if t >= 21.6: bubble(img, t, 21.62, "Papa… aap aaoge na?", 380, 700, "#FFF1C9", tail="left")
    if 23.7 <= t < 28.8:
        clock_card(img, t, 24.0)
        if t >= 25.44: bubble(img, t, 25.46, "Bas 1 ghanta aur…", 460, 470, "#FFFFFF", tail="left")
    if 28.8 <= t < 35.4: D.label(img, "JAB PAHUNCHE…", t, 28.95, y=640)
    if 35.4 <= t < 44.0:
        bp_card(img, t, 36.5)
        if t >= 38.0: bubble(img, t, 38.05, "Jo dukaan aapke bina nahi chalti…", 640, 680 if t < 41.5 else 9999, "#FFFFFF", tail="right")
        if t >= 41.5: bubble(img, t, 41.52, "…woh dukaan nahi, NAUKRI hai.", 640, 680, "#FFF1C9", tail="right")
    if 44.0 <= t < 49.3 and t >= 46.3:
        c = D.panel(900, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
        d.text((450, 74), "DUKAAN KO MERE BINA", font=F(64), fill="#2E8B57", anchor="mm"); d.text((450, 150), "CHALNA SEEKHNA HOGA", font=F(64), fill="#C8323A", anchor="mm")
        D.paste_pop(img, c, t, 46.35, 540, 400, -2)
    if 49.3 <= t < 55.4:
        D.label(img, "HARISH BHAI KA NAYA SYSTEM", t, 49.4, y=300)
        rule_card(img, t, 49.4, "PEHLA", "Kaam ki copy: saaman kahan, daam kitna", 470, "#2E8B57")
    if 55.4 <= t < 61.9:
        rule_card(img, t, 55.45, "DOOSRA", "Roz 1 ghanta: Sonu counter pe", 300, "#3E86B8")
        if t >= 58.76: bubble(img, t, 58.8, "Main sirf dekhunga…", 830, 560, "#FFF1C9", tail="right")
    if 61.9 <= t < 67.5: rule_card(img, t, 61.95, "TEESRA", "Board: HAR TUESDAY, Sonu bhaiya", 520, "#E0803E")
    if 67.5 <= t < 73.6:
        D.label(img, "3 MAHINE BAAD · SPORTS DAY", t, 67.6, y=300)
        if t >= 70.2: D.hearts_rise(img, t, 70.3, 300, 900)
    if 73.6 <= t < 79.4:
        D.label(img, "TUESDAY · HARISH BHAI CHHUTTI PE", t, 73.7, y=300)
        counter_card(img, t, 76.16, 0, 18000, "BINA HARISH BHAI KE", 1180)
    if t >= 87.0:
        D.big_text(img, t, 87.4, "MEHNAT SE NAHI,", 300, 100, "#FFFFFF")
        if t >= 89.16: D.big_text(img, t, 89.18, "SYSTEM SE.", 420, 128, "#FFD54A")
        if t >= 90.9: keyword_card(img, t, 90.95, "CHHUTTI")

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

SFX_POPS = [0.1, 5.84, 8.0, 11.3, 16.35, 21.62, 24.0, 25.46, 28.95, 33.3, 36.5, 38.05, 41.52, 46.35, 49.4, 55.45, 58.8, 61.95,
            67.6, 70.3, 73.7, 76.16, 79.5, 87.4, 89.18, 90.95]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
