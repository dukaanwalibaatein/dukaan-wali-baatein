"""Episode 9: Saadhe chaar baje se. Grit (Angela Duckworth).
Owner rules: no music, SFX 50% (dwb defaults), no brand names. Set look: new exterior bus-depot tapri (engine/world3.py),
stone (kota) ground, lilac-tinted plain cards; night home room."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble, tick = E3.bubble, E3.tick

TOTAL = 103.6
P = [(0.07, 1.48, "\"Aurat chai banayegi?\""), (1.68, 3.04, "\"Do din mein band!\""), (3.49, 6.12, "Sabse zor se hasa tha driver Jaggi."),
     (6.47, 7.76, "6 mahine baad…"), (8.0, 10.8, "wahi Jaggi, subah 4:30 baje,"), (10.84, 13.84, "us tapri ki line mein sabse aage khada tha."),
     (13.92, 14.32, "Lata."), (14.8, 16.56, "Pichhle saal pati gaye…"), (16.6, 19.52, "peeche chhod gaye ek tapri, ek kettle,"),
     (19.56, 21.92, "aur do bachchon ki fees ka kaagaz."), (22.72, 25.2, "Pehle hafte din bhar mein 10 cup."), (25.44, 27.12, "Raat ko bachche so jaate…"),
     (27.2, 29.44, "aur Lata hisaab ki diary pe roti."), (29.72, 31.92, "Ek raat beti ne neend mein poocha,"), (32.0, 34.24, "\"Maa… school chhodna padega kya?\""),
     (34.93, 36.8, "Us raat Lata soyi nahi."), (36.88, 38.64, "Depot ke bahar baithi rahi…"), (38.68, 41.52, "aur dekha: pehli bus 5 baje."),
     (41.6, 43.44, "Drivers thand mein kaanpte…"), (43.52, 46.0, "aur saari dukaanein 7 baje khulti."), (46.08, 48.16, "Agli subah 4:30 baje…"),
     (48.2, 50.24, "kohre mein ek lau jali."), (50.32, 53.2, "Baarish ho, kohra ho, bukhaar ho…"), (53.28, 55.2, "wo lau kabhi nahi bujhi."),
     (55.24, 56.96, "Aur pehla cup kisne liya?"), (57.04, 58.16, "Wahi Jaggi…"), (58.24, 60.64, "kaanpte haath, nazrein neeche."),
     (60.72, 62.32, "Lata ne kuch nahi kaha…"), (62.4, 64.56, "bas adrak thoda zyada daala."), (64.71, 66.72, "Doosre din Jaggi saathi laaya."),
     (66.76, 68.64, "Teesre din poori shift."), (68.72, 70.72, "6 mahine baad depot manager:"), (70.76, 72.96, "\"Lata ji… roz 200 cup."),
     (73.12, 74.12, "Payment advance.\""), (74.4, 76.08, "Beti ki fees bhar gayi."), (76.12, 78.72, "Aur ek din Jaggi ne dheere se kaha,"),
     (78.76, 82.08, "\"Didi… us din hasne ke liye maafi.\""), (82.16, 83.44, "Lata muskurayi,"), (83.52, 85.44, "\"Bhaiya… aap hase the,"),
     (85.52, 87.2, "isiliye toh main roz jaldi uthi.\""), (87.88, 90.96, "Angela Duckworth ki kitaab, Grit, kehti hai…"),
     (91.08, 93.84, "talent se zyada maayne rakhti hai lagan…"), (93.92, 96.88, "jo har baar girne ke baad phir khada kar de."),
     (97.15, 98.08, "Comment kijiye…"), (98.16, 100.8, "kisne aapse kaha tha \"tumse nahi hoga\"?"), (100.84, 103.12, "Aur aapne unhe kya jawab diya?")]
D.set_captions(P, ["Jaggi", "Lata", "6 mahine", "4:30", "10 cup", "5 baje", "7 baje", "lau", "adrak", "200 cup", "maafi", "jaldi uthi",
                   "Angela Duckworth", "Grit", "lagan", "tumse nahi hoga", "band!"])
TALK = [("jaggi", 0.07, 3.04), ("pihu", 32.0, 34.24), ("manager", 70.76, 74.12), ("jaggi", 78.76, 82.08), ("lata", 83.52, 87.2)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
DEP = lambda m="day", board="CHAI": cache("dep" + m + board, lambda: W3.depot_bg(m, board))
DEP_BLUR = lambda m="day", board="CHAI": cache("depb" + m + board, lambda: DEP(m, board).filter(ImageFilter.GaussianBlur(8)))
DEP_OPEN = lambda m="night": cache("depo" + m, lambda: W3.depot_bg(m, None, bus_lights=True, tapri=False))
FG = lambda flame=False: cache("fg%d" % flame, lambda: W3.tapri_fg(1300, flame))
HOME = lambda: cache("home", W3.home_bg)
HOME_BLUR = lambda: cache("homeb", lambda: HOME().filter(ImageFilter.GaussianBlur(7)))
TABLE = lambda: cache("table", W3.home_table_fg)
QUILT = lambda: cache("quilt", W3.quilt_fg)
PLAIN = lambda: cache("plain", lambda: W2.plain("#ECE3F4", "#E0D4EC"))
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#F8E2D3", "#F0D3C1"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def shiver(t, amp=3): return amp * math.sin(t * 47)

def tears(img, t, t0, cx, waist_y, scale):
    if t < t0: return
    d = ImageDraw.Draw(img)
    for side in (-1, 1):
        p = ((t - t0) * 0.7 + (0.5 if side > 0 else 0)) % 1.0
        x = cx + side * 58 * scale; y = waist_y - (1000 - 345) * scale + p * 90 * scale
        r = 9 * scale
        d.ellipse((x - r, y - r, x + r, y + r * 1.3), fill="#8FD3FF", outline="#3A6E8F", width=2)

def clock_card(img, t, t0, txt, sub, cx, cy, col="#3E7A72"):
    c = D.panel(300, 180, 26, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.ellipse((24, 40, 124, 140), fill="#FFFFFF", outline="#3A2C24", width=5)
    d.line((74, 90, 74, 56), fill="#3A2C24", width=6); d.line((74, 90, 100, 100), fill="#3A2C24", width=6)
    d.text((210, 76), txt, font=F(52), fill=col, anchor="mm"); d.text((210, 132), sub, font=F(28, "Semi"), fill="#6A5A4E", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, -2)

# ------------------------------------------------------------------ inserts
def items_row(img, t):
    for k, (ts, nm, col) in enumerate([(17.84, "Ek tapri", "#D9774B"), (18.72, "Ek kettle", "#7EA6D8"), (20.96, "Fees ka kaagaz", "#B5477A")]):
        if t < ts: continue
        w = 300 if k < 2 else 380
        c = D.panel(w, 96, 24, "#FFFBF0"); d = ImageDraw.Draw(c)
        d.ellipse((18, 20, 74, 76), fill=col, outline="#3A2C24", width=3)
        d.text((w / 2 + 28, 50), nm, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
        D.paste_pop(img, c, t, ts, [190, 890, 540][k], [330, 330, 470][k], [-3, 3, -1][k])

def photo_frame(img, t, t0):
    if t > 16.5: return
    c = D.panel(240, 280, 12, "#8E5F3C"); d = ImageDraw.Draw(c)
    d.rectangle((18, 18, 222, 262), fill="#E6D8C1")
    d.ellipse((80, 60, 160, 140), fill="#B9825E", outline="#3A2C24", width=3); d.pieslice((50, 150, 190, 300), 180, 360, fill="#7EA6D8", outline="#3A2C24")
    d.rectangle((18, 230, 222, 262), fill="#E6D8C1")
    for k in range(13):
        x = 20 + k * 17; y = 14 + 20 * math.sin(k / 12 * math.pi)
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=["#F28C28", "#F6C445"][k % 2], outline="#B5651D")
    D.paste_pop(img, c, t, t0, 540, 360, 2)

def cups_card(img, t, t0):
    c = D.panel(860, 640); d = ImageDraw.Draw(c)
    d.rounded_rectangle((270, 30, 590, 92), 31, fill="#3F3A37"); d.text((430, 62), "PEHLA HAFTA", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    d.text((430, 190), "10 cup / din", font=F(96), fill="#D8423A", anchor="mm")
    for k in range(10):
        if t < t0 + 0.3 + k * 0.12: continue
        x = 110 + (k % 5) * 160; y = 340 + (k // 5) * 140
        d.polygon([(x - 34, y - 46), (x + 34, y - 46), (x + 26, y + 40), (x - 26, y + 40)], fill="#F7EAD2", outline="#3A2C24")
        d.polygon([(x - 30, y - 20), (x + 30, y - 20), (x + 26, y + 40), (x - 26, y + 40)], fill="#C98E4C")
    D.paste_pop(img, c, t, t0, 540, 640, -1.5)

def timeline_card(img, t, t0):
    c = D.panel(880, 900, 26, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.text((440, 70), "SUBAH KA HISAAB", font=F(54), fill="#3A2C24", anchor="mm"); d.line((140, 112, 740, 112), fill="#3A2C24", width=3)
    d.line((170, 180, 170, 820), fill="#B9A27E", width=10)
    rows = [(t0, 250, "4:30", "?", "#8E7CC3"), (t0 + 0.4, 450, "5:00", "Pehli bus", "#3E7A72"), (44.6, 750, "7:00", "Dukaanein khulti", "#D9774B")]
    for ts, y, tm, txt, col in rows:
        if t < ts: continue
        d.ellipse((140, y - 30, 200, y + 30), fill=col, outline="#3A2C24", width=4)
        d.text((230, y), tm, font=F(64), fill=col, anchor="lm"); d.text((420, y), txt, font=F(48, "Semi"), fill="#3A2C24", anchor="lm")
    if t >= 45.1:
        d.rounded_rectangle((400, 520, 840, 680), 24, fill="#FBE3DC", outline="#D8423A", width=4)
        d.text((620, 572), "2 ghante", font=F(54), fill="#D8423A", anchor="mm"); d.text((620, 636), "koi chai nahi!", font=F(40, "Semi"), fill="#B5452E", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 760, -1)

def ginger_card(img, t, t0):
    c = D.panel(560, 300, 26, "#FFFBF0"); d = ImageDraw.Draw(c)
    for (x, y, rx, ry, a) in ((150, 150, 90, 40, 0), (220, 110, 50, 30, 0), (100, 100, 40, 26, 0), (240, 180, 50, 28, 0)):
        d.ellipse((x - rx, y - ry, x + rx, y + ry), fill="#E0B070", outline="#8E5F3C", width=4)
    d.text((410, 120), "ADRAK", font=F(56), fill="#8E5F3C", anchor="mm"); d.text((410, 190), "thoda zyada", font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 380, -3)

def order_card(img, t, t0):
    c = D.panel(780, 300, 26, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 24, 530, 82), 29, fill="#3E7A72"); d.text((390, 54), "DEPOT ORDER", font=F(36, "Semi"), fill="#FFFFFF", anchor="mm")
    d.text((390, 150), "Roz 200 cup", font=F(78), fill="#3A2C24", anchor="mm")
    if t >= 73.12: d.text((390, 240), "Payment: ADVANCE", font=F(46, "Semi"), fill="#2E8B57", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 360, -2)

def fees_card(img, t, t0):
    c = D.panel(760, 560, 24, "#FFFDF4"); d = ImageDraw.Draw(c)
    d.text((380, 70), "SCHOOL FEES", font=F(60), fill="#3A2C24", anchor="mm"); d.line((120, 112, 640, 112), fill="#3A2C24", width=3)
    for k, (a_, b_) in enumerate([("Naam:", "Pihu"), ("Class:", "5"), ("Mahina:", "Poora saal")]):
        d.text((110, 190 + k * 80), a_, font=F(44, "Semi"), fill="#6A5A4E", anchor="lm"); d.text((330, 190 + k * 80), b_, font=F(46, "Medium"), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, 640, 1.5)

def dark_flame(img, t, t0):
    """Stove flame on the tapri counter igniting at t0 + glow ramp."""
    if t < t0: return
    a = ease((t - t0) / 0.6)
    W3.glow(img, 740, 1250, 420, strength=a)
    d = ImageDraw.Draw(img)
    for k in range(5):
        fx = 702 + k * 19; hh = (30 + 10 * math.sin(t * 20 + k)) * a
        d.polygon([(fx - 8, 1252), (fx, 1252 - hh), (fx + 8, 1252)], fill="#7EA6D8", outline="#3E6FD0")

# ------------------------------------------------------------------ scenes
def tapri(t, mode, gesture="stir", mood="neutral", board="CHAI", flame=True, prop="glass", lata=True, scale=0.95):
    img = DEP(mode, board).copy()
    if lata: put(img, "lata", scale, 540, 1420, t, gesture, mood, 0.4, rprop=prop)
    img.alpha_composite(FG(flame))
    return img

def s_mock(t):
    img = tapri(t, "day", "hold", "worried", flame=True)
    put(img, "jaggi", 1.0, 250, 1960, t, "point", "happy", 0.2)
    put(img, "driver2", 0.95, 840, 1980, t, "shrug", "happy", 1.1)
    W3.steam(img, t, 740, 1140)
    return img

def s_jaggi_cu(t):
    img = DEP_BLUR("day").copy()
    put(img, "jaggi", 1.5, 540, 1930, t, "shrug", "happy", 0.2)
    return img

def s_fog_line(t):
    img = tapri(t, "fog", "stir", "happy", flame=True)
    put(img, "driver3", 0.88, 960, 1900, t + 0.5, "hold", "neutral", 2.1, rprop="glass")
    put(img, "driver2", 0.92, 760, 1930, t, "rest", "neutral", 1.1)
    put(img, "jaggi", 1.0, 270, 1960, t, "hold", "happy", 0.2, rprop="glass")
    W3.grade(img, "fog"); W3.glow(img, 740, 1250, 380); W3.glow(img, 940, 360, 200, (255, 230, 160)); W3.fog(img, t, 0.8)
    W3.steam(img, t, 740, 1140)
    return img

def s_lata_sad(t):
    img = DEP_BLUR("dawn").copy()
    put(img, "lata", 1.5, 540, 1930, t, "rest", "sad", 0.4)
    W3.grade(img, "dawn")
    return img

def s_cups(t):
    img = PLAIN().copy(); cups_card(img, t, 22.3)
    put(img, "lata", 0.6, 860, 1680, t, "rest", "sad", 0.4)
    return img

def s_diary(t):
    img = HOME().copy()
    put(img, "lata", 0.95, 640, 1520, t, "write", "sad", 0.4, rprop="pen")
    img.alpha_composite(TABLE())
    W3.grade(img, "home"); W3.glow(img, 855, 1310, 320); W3.glow(img, 300, 250, 160, (255, 230, 160))
    tears(img, t, 27.5, 640, 1520, 0.95)
    return img

def s_pihu(t):
    img = HOME_BLUR().copy()
    put(img, "pihu", 1.35, 540, 1900, t, "rest", "tired", 0.6)
    img.alpha_composite(QUILT())
    W3.grade(img, "home"); W3.glow(img, 820, 500, 300, (190, 200, 255), 0.6)
    return img

def bus_out(img, t, t0):
    p = ease((t - t0) / 2.2)
    if p <= 0: return
    x = 560 + p * 700; y = 880 - p * 30; s = 1 + p * 0.6
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 90 * s, y - 120 * s, x + 90 * s, y), int(18 * s), fill="#E07B45", outline="#3A2C24", width=4)
    d.rounded_rectangle((x - 74 * s, y - 104 * s, x + 74 * s, y - 56 * s), 8, fill="#FFE7A0", outline="#3A2C24", width=3)
    for hx in (x - 66 * s, x + 66 * s): d.ellipse((hx - 12 * s, y - 34 * s, hx + 12 * s, y - 10 * s), fill="#FFF3C8", outline="#3A2C24", width=3)

def s_depot_night(t):
    img = DEP_OPEN("night").copy()
    bus_out(img, t, 39.6)
    if t >= 41.6:
        put(img, "driver2", 0.62, 760 + shiver(t), 1540, t, "cross", "worried", 1.1)
        put(img, "driver3", 0.6, 940 + shiver(t + 1), 1560, t, "cross", "worried", 2.1)
    put(img, "lata", 1.25, 300, 2080, t, back=True, seed=0.4)
    W3.grade(img, "night"); W3.glow(img, 940, 360, 260, (255, 230, 160))
    if t >= 39.6: W3.glow(img, 560 + ease((t - 39.6) / 2.2) * 700, 860, 200, (255, 240, 190), 0.8)
    return img

def s_timeline(t):
    img = PLAIN().copy(); timeline_card(img, t, 43.45)
    return img

def s_flame(t):
    img = tapri(t, "fog", "rest" if t < 48.6 else "stir", "neutral", flame=False, prop="")
    W3.grade(img, "night"); W3.glow(img, 940, 360, 200, (255, 230, 160), 0.7)
    dark_flame(img, t, 49.36)
    W3.fog(img, t, 0.9)
    if t >= 49.6: W3.steam(img, t, 740, 1140, a=110)
    return img

def s_rain(t):
    img = tapri(t, "fog", "stir", "neutral"); W3.grade(img, "fog"); W3.rain(img, t); W3.glow(img, 740, 1250, 300)
    return img
def s_fogm(t):
    img = tapri(t, "fog", "stir", "neutral"); W3.grade(img, "fog"); W3.glow(img, 740, 1250, 300); W3.fog(img, t, 1.0)
    return img
def s_fever(t):
    img = tapri(t, "dawn", "stir", "worried"); W3.grade(img, "fever"); W3.glow(img, 740, 1250, 300)
    D.icon(img, "sweat", 700, 560, t, 52.3, 0.9)
    return img
def s_steady(t):
    img = tapri(t, "dawn", "stir", "happy"); W3.grade(img, "dawn"); W3.glow(img, 740, 1250, 300); W3.steam(img, t, 740, 1140)
    return img

def s_first_cup(t):
    img = tapri(t, "dawn", "show" if t >= 58.2 else "stir", "neutral", prop="glass")
    put(img, "jaggi", 1.05, 270 + shiver(t, 2.5), 1960, t, "cross", "tired", 0.2, look=-6)
    W3.grade(img, "fog"); W3.glow(img, 740, 1250, 300); W3.fog(img, t, 0.5); W3.steam(img, t, 740, 1140)
    return img

def s_adrak(t):
    img = DEP_BLUR("dawn").copy()
    put(img, "lata", 1.45, 540, 1950, t, "stir", "neutral" if t < 63.0 else "happy", 0.4, rprop="glass")
    W3.grade(img, "dawn")
    if t >= 62.4: ginger_card(img, t, 62.45)
    return img

def s_growth(t):
    img = tapri(t, "dawn", "stir", "happy")
    crowd = [(66.76, "cust3", 0.66, 150, 1760, 3.1), (66.9, "driver3", 0.66, 930, 1760, 2.1), (67.1, "cust1", 0.66, 560, 1740, 4.2),
             (64.6, "jaggi", 0.78, 330, 1960, 0.2), (65.68, "driver2", 0.78, 760, 1970, 1.1)]
    for ts, nm, sc, x, y, sd in crowd:
        if t >= ts: put(img, nm, sc, x, y, t, "hold", "happy", sd, rprop="glass")
    W3.grade(img, "dawn"); W3.steam(img, t, 740, 1140)
    return img

def s_manager(t):
    img = DEP_BLUR("dawn").copy()
    put(img, "manager", 1.35, 540, 1960, t, "explain" if talking("manager", t) else "rest", "happy", 0.9)
    W3.grade(img, "dawn")
    return img

def s_paid(t):
    img = PLAIN2().copy(); fees_card(img, t, 74.4)
    put(img, "pihu", 0.62, 860, 1720, t, "cheer" if t > 75.4 else "rest", "happy", 0.6)
    return img

def s_sorry(t):
    img = DEP_BLUR("sunrise").copy()
    put(img, "jaggi", 1.5, 540, 1930, t, "rest", "worried", 0.2)
    W3.grade(img, "sunrise")
    return img

def s_reply(t):
    img = DEP("sunrise", "LATA CHAI · 4:30 SE").copy()
    put(img, "lata", 1.0, 540, 1440, t, "explain" if talking("lata", t) else "hold", "happy", 0.4, rprop="glass" if not talking("lata", t) else "")
    img.alpha_composite(FG(True))
    W3.grade(img, "sunrise"); W3.glow(img, 230, 760, 260, (255, 220, 150), 0.8); W3.steam(img, t, 740, 1140)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 87.85, "GRIT", "Passion + Perseverance", "Angela Duckworth",
                [("Talent se zyada", "Medium"), ("maayne rakhti hai lagan.", "Medium"), ("", ""),
                 ("Har baar giro,", "Bold"), ("phir khade ho jao.", "Bold")], c1="#D9774B", c2="#8E7CC3")
    return img

def s_comment(t):
    img = DEP("sunrise", "LATA CHAI · 4:30 SE").copy(); img.alpha_composite(FG(True))
    for k, (nm, x, sc) in enumerate([("jaggi", 200, 0.82), ("lata", 540, 0.86), ("pihu", 870, 0.72)]):
        put(img, nm, sc, x, 1960, t, "wave", "happy", k * 0.7)
    W3.grade(img, "sunrise")
    D.comment_card(img, t, 97.2, y=640, lines=("Kisne aapse kaha tha", "\"tumse nahi hoga\"?", "Aapne kya jawab diya?"))
    return img

SHOTS = [(0.0, s_mock, 1.0, 1.06, 540, 540, 960, 940), (3.4, s_jaggi_cu, 1.1, 1.0, 540, 540, 900, 960),
         (6.4, s_fog_line, 1.12, 1.0, 540, 540, 1000, 960), (13.88, s_lata_sad, 1.0, 1.07, 540, 540, 900, 880),
         (22.3, s_cups, 1.0, 1.05, 540, 540, 960, 930), (25.4, s_diary, 1.0, 1.08, 600, 620, 1000, 980),
         (29.6, s_pihu, 1.08, 1.0, 540, 540, 880, 940), (34.88, s_depot_night, 1.0, 1.08, 500, 560, 960, 920),
         (43.45, s_timeline, 1.0, 1.04, 540, 540, 960, 940), (46.02, s_flame, 1.0, 1.12, 560, 680, 980, 1060),
         (50.28, s_rain, 1.0, 1.05, 540, 540, 960, 940), (51.24, s_fogm, 1.05, 1.0, 540, 540, 940, 960),
         (52.1, s_fever, 1.0, 1.06, 540, 540, 940, 920), (53.24, s_steady, 1.06, 1.0, 540, 540, 920, 960),
         (55.2, s_first_cup, 1.0, 1.07, 480, 500, 1000, 980), (60.68, s_adrak, 1.0, 1.06, 540, 540, 900, 880),
         (64.62, s_growth, 1.08, 1.0, 540, 540, 1000, 960), (68.68, s_manager, 1.0, 1.06, 540, 540, 920, 900),
         (74.34, s_paid, 1.0, 1.04, 540, 540, 960, 940), (76.1, s_sorry, 1.0, 1.08, 540, 540, 900, 880),
         (82.1, s_reply, 1.06, 1.0, 540, 540, 900, 940), (87.82, s_book, 1.0, 1.03, 540, 540, 960, 950),
         (97.1, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.1, 6.47, 22.72, 32.0, 39.6, 49.36, 53.28, 58.3, 66.76, 71.68, 75.4, 79.6, 85.52]

def overlays(img, t):
    if t < 3.4:
        bubble(img, t, 0.15, "Aurat chai banayegi?", 560, 220, "#FFFFFF", tail="left")
        if t >= 1.68: bubble(img, t, 1.72, "Do din mein band!", 540, 345, "#FFF1C9", tail="left")
    if 3.4 <= t < 6.4:
        D.name_tag(img, t, 3.8, "Driver Jaggi", 540, 660, "#9E8550")
        D.stamp(img, t, 4.5, "HA HA HA!", 400, 1.6, size=70, col="#FFFFFF", bgc="#D8423A")
    if 6.4 <= t < 13.88:
        D.label(img, "6 MAHINE BAAD", t, 6.5, y=300)
        if t >= 9.5: clock_card(img, t, 9.55, "4:30", "subah", 790, 470)
        if t >= 8.0: D.name_tag(img, t, 8.1, "Jaggi", 270, 1020, "#9E8550")
    if 13.88 <= t < 22.3:
        if t >= 13.92: D.name_tag(img, t, 14.0, "Lata", 540, 660, "#8E7CC3", dur=0.8)
        if t >= 14.8: photo_frame(img, t, 14.85)
        items_row(img, t)
    if 29.6 <= t < 34.88 and t >= 32.0:
        bubble(img, t, 32.05, "Maa… school chhodna padega kya?", 540, 380, "#FFF1C9", tail="left")
    if 34.88 <= t < 43.45:
        if t >= 39.6: clock_card(img, t, 39.65, "5:00", "pehli bus", 760, 360)
        if t >= 41.6: D.label(img, "THAND MEIN KAANPTE DRIVERS", t, 41.65, y=560)
    if 46.02 <= t < 50.28:
        clock_card(img, t, 46.3, "4:30", "agli subah", 540, 330)
    if 50.28 <= t < 51.24: D.label(img, "BAARISH", t, 50.32, y=300)
    if 51.24 <= t < 52.1: D.label(img, "KOHRA", t, 51.28, y=300)
    if 52.1 <= t < 53.24: D.label(img, "BUKHAAR", t, 52.13, y=300)
    if 53.24 <= t < 55.2: D.stamp(img, t, 53.3, "LAU KABHI NAHI BUJHI", 330, 2.0, size=58, col="#FFFFFF", bgc="#D9774B")
    if 55.2 <= t < 60.68:
        if t < 57.0: D.big_text(img, t, 55.3, "PEHLA CUP?", 330, 110, "#FFD54A")
        else: D.name_tag(img, t, 57.05, "Wahi Jaggi", 270, 1000, "#9E8550")
    if 64.62 <= t < 68.68:
        D.label(img, "DIN 1" if t < 64.71 else ("DIN 2: SAATHI BHI" if t < 66.76 else "DIN 3: POORI SHIFT"), t, 64.7, y=300)
    if 68.68 <= t < 74.34:
        D.name_tag(img, t, 68.9, "Depot manager", 540, 640, "#3E7A72", dur=2.6)
        if t >= 71.68: order_card(img, t, 71.7)
    if 74.34 <= t < 76.1 and t >= 75.3:
        D.stamp(img, t, 75.35, "PAID", 900, 1.0, x=760, size=110, col="#FFFFFF", bgc="#2E8B57", rot=-12)
    if 76.1 <= t < 82.1 and t >= 78.76:
        bubble(img, t, 78.8, "Didi… us din hasne ke liye maafi.", 540, 420, "#FFFFFF", tail="left")
    if 82.1 <= t < 87.82 and t >= 83.52:
        bubble(img, t, 83.55, "Aap hase the… isiliye roz jaldi uthi!", 540, 300, "#FFF1C9", tail="left")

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

SFX_POPS = [0.15, 1.72, 3.8, 4.5, 6.5, 8.1, 9.55, 14.0, 14.85, 17.84, 18.72, 20.96, 22.3, 32.05, 39.65, 41.65, 46.3, 50.32, 51.28, 52.13,
            53.3, 55.3, 57.05, 62.45, 64.7, 65.68, 66.76, 68.9, 71.7, 75.35, 78.8, 83.55, 97.2]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
