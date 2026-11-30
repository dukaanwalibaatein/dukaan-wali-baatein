"""Episode 5 (v2 style): Pehle chakhiye! Mithai shop, free taste. Influence (Robert Cialdini), reciprocity.
Audio: NO background music, SFX at 50% (owner request)."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble, tick, clock_card = E3.bubble, E3.tick, E3.clock_card

TOTAL = 93.2
P = [(0.08, 2.28, "\"Bhaiya, kaju katli kitne ki hai?\""), (2.53, 4.72, "\"Pehle chakh ke dekhiye na, aunty!\""),
     (4.84, 7.60, "Ek hi bazaar, do mithai ki dukaanein…"), (7.68, 9.84, "aur Diwali se ek hafta pehle,"), (9.92, 12.24, "dono ke counter pe bheed."),
     (12.28, 14.40, "Gupta ji ki dukaan purani thi."), (14.44, 16.16, "Unka ek hi niyam tha…"), (16.68, 18.16, "\"Chakhna mana hai."),
     (18.24, 19.84, "Lena hai toh lo.\""), (19.92, 22.32, "Log aate, rate poochte,"), (22.36, 23.92, "mol-bhaav karte…"),
     (24.00, 26.96, "aur aadhe log khaali haath laut jaate."), (27.04, 29.36, "Saamne Neha ki nayi dukaan thi."),
     (29.44, 32.08, "Aur Neha ka tareeka bilkul alag tha."), (32.16, 34.24, "Har customer ko, bina pooche,"), (34.36, 35.84, "ek chhota sa tukda…"),
     (35.88, 38.56, "\"Aunty, aaj ki taaza kaju katli hai."), (38.61, 39.60, "Chakh ke batao.\""), (39.64, 42.00, "Gupta ji ne dekha aur hans diye…"),
     (42.04, 44.40, "\"Muft mein baantegi, toh kamaayegi kya?\""), (44.93, 46.56, "Par Neha jaanti thi…"),
     (46.64, 48.96, "jab koi aapko pehle kuch deta hai,"), (49.04, 52.00, "toh mann karta hai ki badle mein kuch lautaayein."),
     (52.08, 54.40, "Aunty ne chakha… muskuraayi…"), (54.52, 56.00, "aur aadha kilo ki jagah,"), (56.08, 57.68, "do kilo pack karwa liya."),
     (57.76, 59.12, "Ek tukde ki keemat?"), (59.20, 60.56, "Sirf ₹5."), (60.60, 62.00, "Aur us aunty ka bill?"), (62.08, 63.60, "₹2,000!"),
     (63.68, 66.88, "Diwali ke hafte mein Neha ki sale double ho gayi."), (66.96, 68.08, "Aur Gupta ji?"),
     (68.16, 70.56, "Unki dukaan pe wahi purana board…"), (70.59, 72.24, "\"Chakhna mana hai.\""), (72.32, 73.36, "Agle saal…"),
     (73.44, 76.96, "Gupta ji ke counter pe bhi ek chhoti si plate rakhi thi…"), (77.00, 78.32, "\"Pehle chakhiye.\""),
     (78.40, 80.72, "Yahi baat Robert Cialdini ki kitaab,"), (80.80, 82.32, "Influence kehti hai…"), (82.40, 84.64, "isse reciprocity kehte hain."),
     (84.68, 86.00, "Pehle kuch do…"), (86.08, 88.08, "log khud lautaana chahte hain."), (88.16, 89.28, "Comment kijiye…"),
     (89.36, 91.76, "kya aapne bhi kabhi aisa kuch try kiya hai?")]
D.set_captions(P, ["₹5", "₹2,000", "Gupta ji", "Neha", "Chakhna mana hai", "kaju katli", "do kilo", "double", "Robert Cialdini", "Influence",
                   "reciprocity", "Pehle chakhiye", "Diwali", "muft"])
TALK = [("neha", 2.53, 4.72), ("gupta", 16.68, 19.84), ("neha", 35.88, 39.6), ("gupta", 42.04, 44.4)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
N_ROOM = lambda: cache("nr", lambda: W2.room("NEHA SWEETS", "#D96C9A", "mithai", seed=11))
N_BLUR = lambda: cache("nb", lambda: N_ROOM().filter(ImageFilter.GaussianBlur(7)))
G_ROOM = lambda: cache("gr", lambda: W2.room("GUPTA MISHTHAN", "#8E2F5C", "mithai", seed=9, back_items="none"))
G_BLUR = lambda: cache("gb", lambda: G_ROOM().filter(ImageFilter.GaussianBlur(7)))
G_EVE = lambda: cache("ge", lambda: W2.room("GUPTA MISHTHAN", "#8E2F5C", "mithai", seed=9, back_items="none", mode="evening"))
MFG = lambda: cache("mfg", lambda: W2.mithai_fg(1300))
MFG_PLATE = lambda: cache("mfgp", lambda: W2.mithai_fg(1300, plate=True))
MFG_LOW = lambda: cache("mfgl", lambda: W2.mithai_fg(1640))
N_FRONT = lambda m="day": cache("nf" + m, lambda: W2.storefront_bg("NEHA SWEETS", "#D96C9A", "Taaza mithai • Roz", stock="mithai", mode=m, seed=11,
                                                                   left_neighbor=("GUPTA", "#8E2F5C"), right_neighbor=("PAAN", "#8DB27C")))
G_FRONT = lambda m="day": cache("gf" + m, lambda: W2.storefront_bg("GUPTA MISHTHAN", "#8E2F5C", "Since 1985", stock="mithai", mode=m, seed=9,
                                                                   left_neighbor=("DOODH", "#7EA6D8"), right_neighbor=("NEHA", "#D96C9A")))
N_FRAME = lambda: cache("nfr", lambda: W2.facade_frame(("#D96C9A", "#FBF6EC"), garland=True))
G_FRAME = lambda: cache("gfr", lambda: W2.facade_frame(("#8E2F5C", "#F4E3C8"), garland=False))
PLAIN = lambda: cache("plain", lambda: W2.plain())
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#F6E4E8", "#EED2D8"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def board(img, t, t0, text, cx, cy, col="#D8423A", sub=None, rot=-3):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    w = int(max(600, ImageDraw.Draw(img).textlength(text, font=F(64)) + 90)); h = 200 if sub else 150
    c = Image.new("RGBA", (w + 40, h + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.line((w * 0.25 + 20, 0, w * 0.5 + 20, 60, w * 0.75 + 20, 0), fill="#3A2C24", width=5); d.ellipse((w * 0.5 + 8, 50, w * 0.5 + 32, 74), fill="#B5651D")
    d.rounded_rectangle((20, 70, w + 20, 70 + h), 16, fill="#FBF6EC", outline=col, width=10)
    d.text((w / 2 + 20, 70 + (h / 2 if not sub else 70)), text, font=F(64), fill=col, anchor="mm")
    if sub: d.text((w / 2 + 20, 70 + 145), sub, font=F(40, "Semi"), fill="#4A3A30", anchor="mm")
    sw = 2.5 * math.sin((t - t0) * 2.2) * math.exp(-(t - t0) * 0.6)
    s = max(0.05, a); c = c.resize((int(c.width * s), int(c.height * s))).rotate(rot + sw, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

def recip(img, t, t0):
    c = D.panel(900, 720); d = ImageDraw.Draw(c)
    d.text((450, 64), "Mann ka hisaab", font=F(54), fill="#3A2C24", anchor="mm")
    if t >= 46.64:
        d.rounded_rectangle((60, 130, 840, 280), 26, fill="#FCE4EC", outline="#D96C9A", width=5)
        d.text((450, 180), "Neha ne pehle diya", font=F(50), fill="#B5477A", anchor="mm")
        d.text((450, 240), "1 tukda kaju katli", font=F(38, "Medium"), fill="#6A5A4E", anchor="mm")
    if t >= 48.2:
        p = ease((t - 48.2) / 0.5)
        d.line((450, 300, 450, 300 + 110 * p), fill="#3A2C24", width=8)
        if p > 0.9: d.polygon([(425, 400), (475, 400), (450, 432)], fill="#3A2C24")
    if t >= 49.04:
        d.rounded_rectangle((60, 450, 840, 640), 26, fill="#E8F6E9", outline="#2E8B57", width=5)
        d.text((450, 510), "Aunty ka mann:", font=F(44, "Semi"), fill="#2E7D4F", anchor="mm")
        d.text((450, 580), "\"Badle mein kuch lautaun\"", font=F(50), fill="#2E7D4F", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 620)

def kilo_card(img, t, t0):
    c = D.panel(620, 220); d = ImageDraw.Draw(c)
    d.text((170, 110), "½ kg", font=F(90), fill="#9A8B7C", anchor="mm")
    if t >= 55.3: d.line((60, 150, 290, 70), fill="#D8423A", width=12)
    if t >= 56.08:
        d.text((360, 110), "→", font=F(80), fill="#3A2C24", anchor="mm") if False else d.polygon([(330, 95), (380, 95), (380, 75), (420, 110), (380, 145), (380, 125), (330, 125)], fill="#3A2C24")
        d.text((520, 110), "2 kg", font=F(96), fill="#2E8B57", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 330, -2)

def math_card(img, t, t0):
    c = D.panel(880, 640); d = ImageDraw.Draw(c)
    d.rounded_rectangle((260, 30, 620, 92), 31, fill="#3F3A37"); d.text((440, 62), "EK TUKDE KA HISAAB", font=F(36, "Semi"), fill="#FFC83D", anchor="mm")
    if t >= 59.2:
        for j in range(3):
            cx = 140 + j * 44; d.polygon([(cx, 170), (cx + 34, 204), (cx, 238), (cx - 34, 204)], fill="#EFE3CF", outline="#3A2C24")
        d.text((330, 204), "Free tukda", font=F(50, "Semi"), fill="#4A3A30", anchor="lm"); d.text((820, 204), "₹5", font=F(72), fill="#D8423A", anchor="rm")
    if t >= 62.08:
        d.line((70, 300, 810, 300), fill="#E2D6C6", width=3)
        d.rounded_rectangle((90, 340, 200, 440), 14, fill="#E59AA8", outline="#3A2C24", width=4); d.rectangle((137, 340, 153, 440), fill="#C8323A")
        d.text((240, 390), "Aunty ka bill", font=F(50, "Semi"), fill="#4A3A30", anchor="lm"); d.text((820, 390), "₹2,000", font=F(80), fill="#2E8B57", anchor="rm")
    if t >= 62.9:
        d.rounded_rectangle((170, 500, 710, 590), 45, fill="#2E8B57"); d.text((440, 546), "₹5 diye, ₹2,000 aaye!", font=F(46), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 640)

def sales_card(img, t, t0):
    c = D.panel(900, 700); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 30, 650, 92), 31, fill="#3F3A37"); d.text((450, 62), "DIWALI HAFTE KI SALE", font=F(36, "Semi"), fill="#FFC83D", anchor="mm")
    for i, (nm, col, k, ts) in enumerate([("Gupta ji", "#8E2F5C", 1.0, t0), ("Neha", "#D96C9A", 2.0, t0 + 1.4)]):
        if t < ts: continue
        x = 260 + i * 380; p = ease((t - ts) / 0.9); hgt = 210 * k * p
        d.rounded_rectangle((x - 95, 600 - hgt, x + 95, 600), 16, fill=col)
        d.text((x, 650), nm, font=F(50), fill=col, anchor="mm")
        if p > 0.9: d.text((x, 600 - hgt - 44), "1x" if i == 0 else "2x", font=F(64), fill=col, anchor="mm")
    d.line((100, 602, 800, 602), fill="#3A2C24", width=5)
    D.paste_pop(img, c, t, t0, 540, 620)

def two_shops(t):
    """Bazaar: Gupta's and Neha's storefronts side by side, crowds in front."""
    img = Image.new("RGBA", (1080, 1920), "#F4ECDD")
    sky = PLAIN().copy()
    img.alpha_composite(sky)
    for k, (front, frame, nm, g, m) in enumerate([(G_FRONT, G_FRAME, "gupta", "cross", "smug"), (N_FRONT, N_FRAME, "neha", "show", "happy")]):
        f = front().copy()
        put(f, nm, 0.92, 540, 1440, t, g, m, 0.3 + k, rprop="katli" if nm == "neha" else "")
        f.alpha_composite(frame())
        f = f.resize((540, 960))
        img.alpha_composite(f, (k * 540, 260))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1220, 1080, 1920), fill="#D9C8AC"); d.rectangle((0, 1220, 1080, 1236), fill="#C4B08F")
    for nm, x, s in [("cust1", 120, 0.95), ("cust3", 390, 1.0), ("cust2", 680, 0.95), ("cust4", 950, 1.0)]:
        put(img, nm, s, x + 10 * math.sin(t * 1.3 + x), 2020, t, back=True, seed=x / 100)
    return img

# ------------------------------------------------------------------ scenes
def s_ots_open(t):
    img = N_ROOM().copy()
    put(img, "neha", 1.05, 600, 1420, t, "show", "happy", 1.0, rprop="katli")
    img.alpha_composite(MFG())
    put(img, "cust5", 1.45, 190, 2090, t, back=True, seed=0.6)
    return img

def s_bazaar(t): return two_shops(t)

def s_gupta(t):
    img = G_ROOM().copy()
    put(img, "gupta", 1.05, 560, 1420, t, "cross" if t < 16.6 else "explain", "smug" if t < 16.6 else "angry", 0.3)
    img.alpha_composite(MFG())
    return img

def s_gupta_cust(t):
    img = G_ROOM().copy()
    put(img, "gupta", 1.0, 620, 1420, t, "cross", "bored", 0.3)
    img.alpha_composite(MFG())
    x = 200 if t < 24.0 else 200 - 700 * ease((t - 24.2) / 2.0)
    put(img, "cust3", 1.45, x, 2090, t, back=True, seed=0.4)
    return img

def s_neha_front(t):
    img = N_FRONT().copy()
    put(img, "neha", 0.92, 540, 1440, t, "wave", "happy", 1.0)
    img.alpha_composite(N_FRAME())
    return img

def s_neha_offer(t):
    img = N_ROOM().copy()
    put(img, "neha", 1.0, 620, 1420, t, "show", "happy", 1.0, rprop="katli")
    img.alpha_composite(MFG())
    put(img, "cust5", 1.45, 180, 2090, t, back=True, seed=0.6)
    return img

def s_gupta_laugh(t):
    img = G_BLUR().copy()
    put(img, "gupta", 1.5, 540, 1920, t, "explain" if t > 42 else "cross", "happy" if t < 42 else "smug", 0.3)
    img.alpha_composite(MFG_LOW())
    if t >= 42.04: D.big_text(img, t, 42.1, "MUFT MEIN?", 320, 120, "#FFFFFF")
    return img

def s_recip(t):
    img = PLAIN2().copy()
    recip(img, t, 44.93)
    put(img, "neha", 0.6, 840, 1590, t, "point", "smug", 1.0)
    return img

def s_aunty(t):
    img = N_BLUR().copy()
    put(img, "cust5", 1.5, 540, 1920, t, "hold" if t < 56 else "show", "happy", 0.6, rprop="katli" if t < 56 else "box")
    img.alpha_composite(MFG_LOW())
    if t >= 54.52: kilo_card(img, t, 54.52)
    return img

def s_math(t):
    img = PLAIN().copy()
    math_card(img, t, 57.76)
    put(img, "neha", 0.62, 540, 1640, t, "cheer" if t > 62.9 else "rest", "happy", 1.0)
    return img

def s_sales(t):
    img = PLAIN().copy()
    sales_card(img, t, 63.7)
    return img

def s_gupta_alone(t):
    img = G_EVE().copy()
    put(img, "gupta", 1.0, 560, 1420, t, "counter", "bored", 0.3)
    img.alpha_composite(MFG())
    board(img, t, 68.4, "CHAKHNA MANA HAI", 540, 330, "#D8423A")
    if t > 70.6: D.icon(img, "zzz", 760, 760, t, 70.6, 1.1)
    return img

def s_next_year(t):
    img = G_ROOM().copy()
    put(img, "gupta", 1.0, 480, 1420, t, "show" if t > 74 else "counter", "happy", 0.3, rprop="katli" if t > 74 else "")
    img.alpha_composite(MFG_PLATE())
    if t >= 77.0: board(img, t, 77.0, "PEHLE CHAKHIYE!", 540, 330, "#2E8B57", rot=2)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 78.4, "INFLUENCE", "Reciprocity", "Robert Cialdini",
                [("Pehle kuch do…", "Bold"), ("log khud lautaana chahte hain.", "Bold"), ("", ""),
                 ("Chhota sa tohfa,", "Medium"), ("bada sa bharosa.", "Medium")])
    return img

def s_comment(t):
    img = N_FRONT("morning").copy()
    img.alpha_composite(N_FRAME())
    for k, (nm, x) in enumerate([("gupta", 200), ("neha", 540), ("cust5", 880)]):
        put(img, nm, 0.9, x, 1990, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 88.3, y=640)
    return img

SHOTS = [(0.0, s_ots_open, 1.0, 1.1, 520, 600, 900, 880), (4.8, s_bazaar, 1.08, 1.0, 540, 540, 960, 960),
         (12.24, s_gupta, 1.0, 1.1, 540, 560, 880, 860), (19.88, s_gupta_cust, 1.0, 1.08, 600, 560, 900, 900),
         (27.0, s_neha_front, 1.12, 1.0, 540, 540, 1000, 960), (32.1, s_neha_offer, 1.0, 1.1, 580, 620, 900, 880),
         (39.6, s_gupta_laugh, 1.1, 1.0, 540, 540, 800, 860), (44.88, s_recip, 1.0, 1.04, 540, 540, 960, 930),
         (52.04, s_aunty, 1.0, 1.1, 540, 540, 840, 800), (57.72, s_math, 1.0, 1.03, 540, 540, 960, 940),
         (63.64, s_sales, 1.0, 1.04, 540, 540, 960, 930), (66.92, s_gupta_alone, 1.06, 1.0, 560, 540, 900, 940),
         (72.28, s_next_year, 1.0, 1.08, 520, 540, 900, 880), (78.36, s_book, 1.0, 1.0, 540, 540, 960, 960),
         (88.12, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.12, 16.7, 24.0, 42.1, 56.08, 62.08, 65.96, 77.0]

def overlays(img, t):
    if t < 4.8:
        bubble(img, t, 0.15, "Kaju katli kitne ki?", 330, 300, "#FFFFFF", tail="left")
        if t >= 2.53: bubble(img, t, 2.6, "Pehle chakh ke dekhiye!", 690, 440, "#FCE4EC", tail="right")
    if 4.8 <= t < 12.24:
        if t >= 7.84: D.label(img, "DIWALI SE 1 HAFTA PEHLE", t, 7.9, y=180)
        if t >= 9.92: D.stamp(img, t, 10.0, "BHEED!", 1500, 2.0, size=70, col="#FFFFFF", bgc="#D8423A")
    if 12.24 <= t < 19.88:
        D.name_tag(img, t, 12.6, "Gupta ji", 840, 760, "#8E2F5C")
        if t >= 16.68: board(img, t, 16.7, "CHAKHNA MANA HAI", 540, 260, "#D8423A")
    if 19.88 <= t < 27.0:
        if t < 24.0:
            bubble(img, t, 21.1, "Rate kya hai?", 330, 330, "#FFFFFF", tail="left")
            if t >= 22.36: bubble(img, t, 22.4, "Thoda kam karo!", 600, 470, "#FFF1C9", tail="left")
        else:
            D.icon(img, "cross", 760, 560, t, 24.3, 1.2)
            if t >= 25.0: D.stamp(img, t, 25.0, "KHAALI HAATH", 330, 1.9, size=62, col="#FFFFFF", bgc="#3F3A37")
    if 27.0 <= t < 32.1:
        D.name_tag(img, t, 27.6, "Neha", 540, 700, "#D96C9A")
        if t >= 29.44: D.stamp(img, t, 29.5, "NAYA TAREEKA", 330, 2.4, size=64, col="#FFFFFF", bgc="#D96C9A")
    if 32.1 <= t < 39.6:
        if 32.3 <= t < 35.8: D.label(img, "BINA POOCHE, SABKO", t, 32.3, y=300)
        if t >= 35.88: bubble(img, t, 35.9, "Chakh ke batao!", 520, 320, "#FCE4EC", tail="right")
    if 39.6 <= t < 44.88 and t >= 40.3 and t < 42.0: D.label(img, "GUPTA JI HANS DIYE", t, 40.3, y=300)
    if 52.04 <= t < 57.72 and t < 54.5:
        D.hearts_rise(img, t, 52.6, 540, 900)
    if 66.92 <= t < 72.28 and t >= 67.0 and t < 68.4: D.label(img, "AUR GUPTA JI?", t, 67.0, y=330)
    if 72.28 <= t < 78.36 and t < 77.0: D.label(img, "AGLE SAAL…", t, 72.4, y=300)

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

SFX_POPS = [0.15, 2.6, 7.9, 10.0, 12.6, 16.7, 21.1, 22.4, 24.3, 25.0, 27.6, 29.5, 35.9, 42.1, 46.64, 49.04, 54.52, 56.08, 59.2, 62.08,
            62.9, 63.7, 65.1, 68.4, 77.0, 88.3]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), music_gain=0.0, sfx_gain=0.5)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
