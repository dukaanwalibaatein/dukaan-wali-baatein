"""Episode 14: Kishan ki noodles rehdi, Mussoorie viewpoint. Contagious (Jonah Berger). One-hero emotional story.
Full narration 104.6 s (owner: keep full audio). No music, SFX 50%, no brand names.
Set look: Mussoorie viewpoint (hills, deodars, stone parapet, cobbles) day / evening / night, Hilltop cafe front, sky/peach cards."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, world6 as W6, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 105.4
P = [(0.90, 3.44, "₹3,000 roz se… ₹900."), (4.22, 7.06, "Ek saal mein Kishan ki noodles ki rehdi ki kamaai"),
     (7.54, 8.74, "aadhi se bhi kam ho gayi."), (9.34, 12.24, "Mussoorie ke viewpoint pe, 12 saal se,"),
     (12.64, 16.16, "Kishan ₹40 mein garam masala noodles bechta tha."), (16.20, 18.40, "Phir saamne ek naya cafe khula."),
     (18.48, 22.46, "Fairy lights, gaane… aur ₹180 ki plate."), (22.96, 26.44, "Tanya aur uske dost 3 saal se har Sunday aate the."),
     (26.48, 28.08, "\"Kishan bhaiya, extra masala!\""), (28.68, 31.06, "Us Sunday Tanya ka birthday tha."),
     (31.10, 34.30, "Kishan ne uske liye alag se makkhan bacha ke rakha tha."), (34.34, 36.58, "Par woh log seedha cafe mein gaye."),
     (36.64, 40.46, "Kaanch ke us paar, Kishan ne unhe cake kaat-te dekha."), (40.52, 42.56, "Raat ko rehdi dhote hue usne socha…"),
     (43.18, 45.40, "\"Main sirf ₹40 ki plate de raha tha."), (46.10, 49.20, "Na baithne ki jagah… na koi yaad.\""),
     (49.26, 51.62, "Kishan ne cafe se ladna nahi chuna."), (51.66, 55.88, "Usne rehdi ko woh banaya, jo cafe kabhi nahi ban sakta."),
     (55.92, 58.74, "Pehla: rehdi ke peeche, khaai ki taraf,"), (59.16, 61.80, "6 lakdi ke stool aur ek laaltain."),
     (61.88, 63.92, "Naam rakha… \"Sunset wali seat\"."), (64.50, 68.26, "Doosra: har plate pe, chalk se, grahak ka naam."),
     (68.74, 71.94, "Aur birthday walon ko free makkhan wala \"Kishan special\"."),
     (72.44, 76.98, "3 Sunday baad Tanya phir aayi, is baar 8 doston ke saath."), (77.02, 79.62, "\"Bhaiya, farewell photo… yahin lenge!\""),
     (79.70, 82.74, "Sunday ki kamaai ₹900 se ₹4,200."), (83.18, 87.18, "Aur Kishan ki rehdi, college ke 2,000 bachchon ke phone mein."),
     (87.26, 90.12, "Jonah Berger ki kitaab \"Contagious\" kehti hai:"), (90.62, 94.68, "log wahi cheez share karte hain, jo unhe achha mehsoos karaaye."),
     (94.72, 98.36, "Kyunki grahak daam se nahi, yaadon se judta hai."),
     (98.42, 102.26, "Aapki dukaan mein aisa kya hai, jo koi bada store nahi de sakta?"), (102.78, 104.50, "Comment mein \"YAAD\" likho.")]
D.set_captions(P, ["₹3,000", "₹900.", "aadhi", "12 saal", "₹40", "naya cafe", "₹180", "har Sunday", "extra masala!", "birthday",
                   "makkhan", "cafe", "Kaanch", "na koi yaad.", "ladna nahi", "Pehla", "6", "Sunset wali seat", "Doosra", "naam",
                   "Kishan special", "8 doston", "yahin", "₹4,200.", "2,000", "Contagious", "share", "yaadon", "YAAD"])
TALK = [("tanya", 26.48, 28.08), ("kishan", 43.18, 49.20), ("tanya", 77.02, 79.62)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
HILL = lambda m="day", seats=False: cache(f"h{m}{seats}", lambda: W6.hill_view(m, seats=seats))
HILLBLUR = lambda: cache("hb", lambda: W6.hill_view("evening").filter(ImageFilter.GaussianBlur(8)))
CART = lambda x=540, top=1430, k=1.15, m="day": cache(f"c{x}{top}{k}{m}", lambda: W6.rehdi_fg(x, top, k, m))
CAFE = lambda m="evening": cache(f"cf{m}", lambda: W6.cafe_front(m))
GLASS = lambda: cache("gl", W6.cafe_glass)
PLATE = lambda: cache("pt", lambda: W6.plate_closeup("TANYA"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#DDEAF3", "#CFDFEA"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#FBE3D2", "#F3D3BE"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def loss_banner(img, t):
    sh = 3 * math.sin(t * 40) if t < 1.2 else 0
    c = D.panel(900, 250, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((450, 96), "₹3,000 SE ₹900", font=F(92), fill="#D8423A", anchor="mm")
    if t >= 4.2: d.text((450, 192), "roz ki kamaai, 1 saal mein", font=F(48, "Semi"), fill="#3A2C24", anchor="mm")
    img.alpha_composite(c.rotate(-2, expand=True, resample=Image.BICUBIC), (int(70 + sh), 230))

def price_tag(img, t, t0, text, sub, x, y, col, rot=-4):
    if t < t0: return
    c = D.panel(380, 190, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((190, 80), text, font=F(96), fill=col, anchor="mm"); d.text((190, 152), sub, font=F(38, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, x, y, rot)

def butter_card(img, t, t0):
    if t < t0: return
    c = D.panel(560, 230, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.polygon([(60, 150), (170, 118), (200, 140), (90, 174)], fill="#FFE9A0", outline="#4A3A30")
    d.polygon([(60, 150), (170, 118), (170, 80), (60, 110)], fill="#FFF3C4", outline="#4A3A30")
    d.polygon([(170, 118), (200, 140), (200, 102), (170, 80)], fill="#F2D57A", outline="#4A3A30")
    d.text((370, 88), "MAKKHAN", font=F(56), fill="#C98A2E", anchor="mm")
    d.text((370, 158), "Tanya ke liye", font=F(42, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 560, -2)

def cake(img, t):
    s = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rectangle((470, 1040, 610, 1100), fill="#F7D0DA", outline="#4A3A30", width=3)
    d.ellipse((470, 1025, 610, 1055), fill="#FFF3F6", outline="#4A3A30", width=3)
    for k in range(4):
        x = 492 + k * 32; d.rectangle((x, 1000, x + 6, 1035), fill=["#7FB8B0", "#E9B44C", "#E59AA8", "#8E7CC3"][k])
        fl = 6 + 2 * math.sin(t * 20 + k)
        d.ellipse((x - 3, 990 - fl, x + 9, 1002), fill="#FFB347")
    img.alpha_composite(s)

def rule_card(img, t, t0, label, txt, y, col, rot=-1):
    if t < t0: return
    c = D.panel(920, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 250, 140), 22, fill=col)
    d.text((136, 86), label, font=F(46), fill="#FFFFFF", anchor="mm")
    size = 50
    while d.textlength(txt, font=F(size)) > 630: size -= 2
    d.text((274, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def counter_card(img, t, t0, n_from, n_to, label, y, col="#2E8B57", dur=1.6, pre="₹"):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    c = D.panel(700, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((350, 90), f"{pre}{n:,}", font=F(112), fill=col, anchor="mm")
    d.text((350, 172), label, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def phones_card(img, t, t0):
    if t < t0: return
    c = D.panel(820, 300, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    for k in range(5):
        x = 90 + k * 160
        d.rounded_rectangle((x - 46, 34, x + 46, 190), 14, fill="#2B2B33", outline="#4A3A30", width=3)
        d.rounded_rectangle((x - 38, 46, x + 38, 176), 8, fill=["#F6C98A", "#FBD39A", "#F08A5D", "#F6C98A", "#FBD39A"][k])
        d.ellipse((x - 16, 96, x + 16, 128), fill="#C8323A")
        if (t - t0) * 3 > k: d.text((x, 160), "♥", font=F(30), fill="#D8423A", anchor="mm")
    d.text((410, 248), "2,000 BACHCHON KE PHONE MEIN", font=F(46), fill="#3E7A72", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 800, 2)

def keyword_card(img, t, t0, word):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((150, 112, 670, 228), 24, fill="#E0803E")
    d.text((410, 170), f"\"{word}\"", font=F(92), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 720, -2)

# ------------------------------------------------------------------ scenes
def s_loss(t):
    img = HILLBLUR().copy()
    put(img, "kishan", 1.5, 600, 2000, t, "facepalm" if t > 4.2 else "rest", "sad", 0.4)
    return img

def s_cart(t):
    img = HILL("day").copy()
    put(img, "kishan", 0.92, 470, 1470, t, "explain" if t < 12.6 else "wave", "happy", 0.4)
    img.alpha_composite(CART()); W3.steam(img, t, 395, 1360, 200, 140)
    return img

def s_cafe(t):
    img = CAFE("day" if t < 18.48 else "evening").copy()
    img.alpha_composite(GLASS())
    put(img, "kishan", 1.0, 230, 2050, t, "rest", "worried", 0.4, back=True)
    return img

def s_sunday(t):
    img = HILL("day").copy()
    put(img, "kishan", 0.8, 730, 1480, t, "explain", "happy", 0.4)
    img.alpha_composite(CART(780, 1460, 0.86)); W3.steam(img, t, 676, 1410, 170, 140)
    put(img, "dost1", 0.68, 150, 1690, t, "cheer" if t > 26.4 else "rest", "happy", 1.1)
    put(img, "dost2", 0.72, 470, 1770, t, "rest", "happy", 2.1)
    put(img, "tanya", 0.86, 280, 1860, t, "wave" if t > 26.4 else "explain", "happy", 0.9)
    return img

def s_butter(t):
    img = HILLBLUR().copy()
    put(img, "kishan", 1.4, 540, 2080, t, "show", "happy" if t < 34.0 else "neutral", 0.4)
    return img

def s_glass(t):
    img = CAFE("evening").copy()
    put(img, "dost1", 0.5, 330, 1150, t, "cheer", "happy", 1.1)
    put(img, "tanya", 0.55, 540, 1140, t, "cheer" if t > 38.8 else "explain", "happy", 0.9)
    put(img, "dost2", 0.5, 750, 1150, t, "wave", "happy", 2.1)
    cake(img, t)
    img.alpha_composite(GLASS())
    put(img, "kishan", 1.15, 240, 2150, t, "rest", "sad", 0.4, back=True)
    return img

def s_night(t):
    img = HILL("night").copy()
    put(img, "kishan", 0.92, 470, 1470, t, "write" if t < 43 else "think", "sad" if t < 46 else "tired", 0.4)
    img.alpha_composite(CART(m="night"))
    W3.glow(img, 540, 1300, 260, (255, 210, 140), 0.6)
    return img

def s_turn(t):
    img = PLAIN().copy()
    put(img, "kishan", 1.35, 540, 2140, t, "think" if t < 51.6 else "explain", "neutral" if t < 51.6 else "happy", 0.4)
    return img

def s_seats(t):
    img = HILL("evening", True).copy()
    put(img, "kishan", 0.95, 300, 1830, t, "show" if t < 61.8 else "point", "happy", 0.4)
    return img

def s_plate(t):
    img = PLAIN2().copy()
    put(img, "kishan", 1.05, 830, 1960, t, "write", "happy", 0.4)
    pl = PLATE()
    img.alpha_composite(pl, (0, 260))
    if t >= 68.74: D.hearts_rise(img, t, 68.8, 700, 1180)
    return img

def s_return(t):
    img = HILL("evening", True).copy()
    for i, (n, x) in enumerate((("pihu", 160), ("sahil", 340), ("rohit", 740), ("pinky", 920))):
        put(img, n, 0.6, x, 1560, t, "wave" if t > 74 else "rest", "happy", 0.3 + i)
    put(img, "dost1", 0.78, 120, 1800, t, "cheer", "happy", 1.1)
    put(img, "dost3", 0.78, 960, 1800, t, "cheer" if t > 78 else "rest", "happy", 3.1)
    put(img, "dost2", 0.8, 760, 1840, t, "wave", "happy", 2.1)
    put(img, "tanya", 0.92, 430, 1880, t, "phone" if t > 77 else "wave", "happy", 0.9, rprop="phone" if t > 77 else "")
    return img

def s_result(t):
    img = PLAIN2().copy()
    put(img, "kishan", 0.95, 540, 2040, t, "cheer" if t > 82 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 87.3, "CONTAGIOUS", "", "Jonah Berger",
                [("Log wahi share karte hain", "Bold"), ("jo unhe achha mehsoos karaaye.", "Bold")], c1="#E0803E", c2="#3E86B8")
    return img

def s_end(t):
    img = HILL("evening", True).copy()
    put(img, "dost1", 0.66, 170, 1660, t, "wave", "happy", 1.1)
    put(img, "dost2", 0.66, 910, 1660, t, "wave", "happy", 2.1)
    put(img, "tanya", 0.86, 330, 1840, t, "wave", "happy", 0.9)
    put(img, "kishan", 0.92, 730, 1820, t, "wave", "happy", 0.4)
    return img

SHOTS = [(0.0, s_loss, 1.0, 1.08, 540, 540, 980, 1000), (9.2, s_cart, 1.12, 1.0, 540, 540, 1000, 960),
         (16.2, s_cafe, 1.0, 1.08, 540, 540, 960, 960), (22.9, s_sunday, 1.08, 1.0, 520, 540, 1060, 1000),
         (28.6, s_butter, 1.0, 1.08, 540, 540, 980, 1000), (34.3, s_glass, 1.0, 1.16, 540, 540, 960, 900),
         (40.5, s_night, 1.12, 1.0, 540, 540, 1000, 960), (49.2, s_turn, 1.0, 1.06, 540, 540, 960, 960),
         (55.9, s_seats, 1.1, 1.0, 540, 540, 1000, 960), (64.4, s_plate, 1.0, 1.06, 540, 540, 960, 940),
         (72.3, s_return, 1.08, 1.0, 540, 540, 1040, 980), (79.7, s_result, 1.0, 1.05, 540, 540, 960, 940),
         (87.2, s_book, 1.0, 1.04, 540, 540, 960, 940), (94.7, s_end, 1.1, 1.0, 540, 540, 1000, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [2.98, 18.48, 20.8, 26.48, 38.08, 48.32, 51.66, 56.0, 64.5, 75.56, 82.04, 96.82]

def overlays(img, t):
    if t < 9.2: loss_banner(img, t)
    if 9.2 <= t < 16.2:
        D.name_tag(img, t, 9.4, "Kishan · noodles rehdi, Mussoorie", 540, 250, "#3E86B8")
        price_tag(img, t, 11.2, "12 SAAL", "isi viewpoint pe", 300, 470, "#3E86B8", -4)
        price_tag(img, t, 13.0, "₹40", "garam plate", 780, 470, "#2E8B57", 4)
    if 16.2 <= t < 22.9:
        D.label(img, "SAAMNE NAYA CAFE", t, 16.4, y=120)
        if t >= 18.48: D.flash(img, t, 18.48)
        price_tag(img, t, 20.8, "₹180", "ek plate", 780, 1200, "#D8423A", 4)
    if 22.9 <= t < 28.6:
        D.label(img, "HAR SUNDAY · 3 SAAL SE", t, 23.0, y=300)
        if t >= 26.48: bubble(img, t, 26.5, "Kishan bhaiya, extra masala!", 420, 520, "#FFF1C9", tail="left")
    if 28.6 <= t < 34.3:
        D.label(img, "TANYA KA BIRTHDAY", t, 28.7, y=300)
        butter_card(img, t, 31.4)
    if 34.3 <= t < 40.5 and t >= 38.08: D.hearts_rise(img, t, 38.1, 540, 900)
    if 40.5 <= t < 49.2:
        D.label(img, "US RAAT", t, 40.6, y=300)
        if 43.18 <= t < 46.1: bubble(img, t, 43.2, "Main sirf ₹40 ki plate de raha tha…", 540, 470, "#FFFFFF", tail="left")
        if t >= 46.1: bubble(img, t, 46.12, "Na baithne ki jagah… na koi yaad.", 540, 470, "#FFF1C9", tail="left")
    if 49.2 <= t < 55.9:
        D.label(img, "CAFE SE LADNA NAHI", t, 49.3, y=300)
        if t >= 51.66:
            c = D.panel(860, 200, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
            d.text((430, 74), "JO CAFE KABHI", font=F(70), fill="#3E86B8", anchor="mm"); d.text((430, 150), "NAHI BAN SAKTA", font=F(70), fill="#E0803E", anchor="mm")
            D.paste_pop(img, c, t, 51.7, 540, 520, -2)
    if 55.9 <= t < 64.4:
        D.label(img, "KISHAN KA NAYA TAREEKA", t, 56.0, y=300)
        rule_card(img, t, 56.0, "PEHLA", "6 stool + laaltain: SUNSET WALI SEAT", 470, "#E0803E")
    if 64.4 <= t < 72.3:
        rule_card(img, t, 64.5, "DOOSRA", "Plate pe chalk se naam", 250, "#3E86B8")
        if t >= 68.74:
            c = D.panel(700, 140, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
            d.text((350, 70), "Birthday? FREE makkhan!", font=F(56), fill="#C98A2E", anchor="mm")
            D.paste_pop(img, c, t, 68.8, 540, 460, 2)
    if 72.3 <= t < 79.7:
        D.label(img, "3 SUNDAY BAAD", t, 72.45, y=300)
        if t >= 75.56: price_tag(img, t, 75.56, "+8", "dost saath", 820, 520, "#E0803E", 4)
        if t >= 77.02: bubble(img, t, 77.05, "Bhaiya, farewell photo… yahin lenge!", 470, 760, "#FFFFFF", tail="left")
        if t >= 78.6: D.flash(img, t, 78.6, 0.3)
    if 79.7 <= t < 87.2:
        counter_card(img, t, 80.0, 900, 4200, "SUNDAY KI KAMAAI", 420)
        phones_card(img, t, 83.2)
    if t >= 94.7:
        D.big_text(img, t, 95.5, "DAAM SE NAHI,", 300, 104, "#FFFFFF")
        if t >= 96.82: D.big_text(img, t, 96.84, "YAADON SE.", 420, 124, "#FFD54A")
        if t >= 100.5: keyword_card(img, t, 100.5, "YAAD")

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

SFX_POPS = [0.9, 2.98, 9.4, 11.2, 13.0, 16.4, 18.48, 20.8, 23.0, 26.5, 28.7, 31.4, 38.1, 40.6, 43.2, 46.12, 49.3, 51.7, 56.0,
            64.5, 68.8, 72.45, 75.56, 77.05, 78.6, 80.0, 83.2, 87.3, 95.5, 96.84, 100.5]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
