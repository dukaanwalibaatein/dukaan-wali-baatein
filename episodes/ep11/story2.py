"""Episode 11: Resin artists Kavya vs Riya. Show Your Work! (Austin Kleon). New formula: ₹ loss line on frame 1,
3 numbered rules, either/or comment question. Owner rules: no music, SFX 50%, no brand / app names ("DM" ok).
Set look: Kavya studio peach/checker/light (dusty cupboard), Riya studio mint/terrazzo/white (ring light), lilac + peach plain cards,
bride in living room."""
import sys, os, math, importlib.util, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, world4 as W4, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 72.6
P = [(0.10, 1.74, "₹25,000 ka resin…"), (2.44, 4.24, "aur ek bhi order nahi."), (4.28, 5.40, "Do resin artist,"), (5.74, 6.36, "ek hi shehar."),
     (6.82, 8.32, "Kavya aur Riya."), (8.36, 11.24, "Kavya din bhar trays aur clocks banati…"), (11.28, 13.60, "phir sirf ek final photo daal deti."),
     (13.62, 14.96, "\"Price DM karo.\""), (15.04, 15.84, "Log like karte…"), (16.26, 17.46, "aur chale jaate."),
     (17.52, 19.78, "Almaari mein ₹25,000 ka maal"), (20.30, 21.72, "dhool kha raha tha."), (21.78, 23.44, "Riya ne kuch alag kiya."),
     (23.50, 25.56, "Usne banane ka process dikhaya…"), (25.60, 26.64, "resin ka daalna,"), (26.84, 27.74, "bubbles nikaalna,"),
     (28.20, 30.02, "rang ka lehron mein ghulna."), (30.10, 31.68, "Riya ke 3 niyam."), (31.78, 34.80, "1… sirf product nahi, process dikhao."),
     (34.84, 37.98, "2… roz ek chhoti video, galti bhi."), (38.02, 41.22, "3… ek khaas kaam chuno, jo yaad rahe."),
     (41.28, 44.32, "Riya ka khaas kaam… shaadi ki varmala ke phoolon ko"), (44.62, 47.06, "resin mein hamesha ke liye sambhaal dena."),
     (47.14, 48.92, "Ek dulhan ne video dekha…"), (48.92, 51.10, "\"Didi, meri varmala bhi sambhaal do na!\""),
     (51.54, 53.78, "Ek varmala frame… ₹5,000."), (54.18, 55.40, "Mahine mein 10 order…"), (55.74, 56.80, "₹50,000!"),
     (57.20, 60.18, "Austin Kleon ki kitaab \"Show Your Work\" kehti hai…"), (60.60, 62.40, "apna kaam chhupao mat."),
     (62.46, 66.50, "Log sirf cheez nahi, uske peeche ki kahani khareedte hain."), (66.56, 67.92, "Aap Kavya ho ya Riya?"),
     (68.34, 69.42, "Comment mein likho…"), (69.46, 71.62, "kal milte hain, ek nayi dukaan ke saath.")]
D.set_captions(P, ["₹25,000", "Kavya", "Riya", "final photo", "DM", "dhool", "process", "3 niyam", "varmala", "₹5,000", "10 order",
                   "₹50,000", "Show Your Work", "kahani"])
TALK = [("dulhan", 48.92, 51.10)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
KROOM = lambda: cache("k", lambda: W4.resin_room("kavya"))
RROOM = lambda: cache("r", lambda: W4.resin_room("riya"))
KTAB = lambda: cache("kt", lambda: W4.worktable_fg(1440, "kavya"))
RTAB = lambda: cache("rt", lambda: W4.worktable_fg(1440, "riya"))
KBLUR = lambda: cache("kb", lambda: KROOM().filter(ImageFilter.GaussianBlur(8)))
HOME = lambda: cache("home", lambda: W2.living_room("day"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#E7E0F3", "#DAD1EC"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#F8E1D2", "#F0D2C0"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def loss_banner(img, t):
    sh = 3 * math.sin(t * 40) if t < 1.2 else 0
    c = D.panel(920, 250, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((460, 100), "₹25,000 KA MAAL", font=F(92), fill="#D8423A", anchor="mm")
    if t >= 2.4: d.text((460, 196), "aur 0 order", font=F(58, "Semi"), fill="#3A2C24", anchor="mm")
    img.alpha_composite(c.rotate(-2, expand=True, resample=Image.BICUBIC), (int(60 + sh), 230))

def pour_screen(w, h, t, t0):
    """Resin making process on a phone screen: pour (t0), bubbles (+1.24), waves swirl (+2.6)."""
    s = Image.new("RGBA", (w, h), "#2B2B33"); d = ImageDraw.Draw(s)
    tray = (40, int(h * 0.55), w - 40, int(h * 0.88))
    d.rounded_rectangle(tray, 18, fill="#F4EEE2", outline="#FFFFFF", width=4)
    e = t - t0
    fill = min(1.0, max(0.0, e / 1.4))
    if e > 0:
        top = tray[3] - (tray[3] - tray[1] - 12) * fill
        top = min(top, tray[3] - 34)
        d.rounded_rectangle((tray[0] + 8, top, tray[2] - 8, tray[3] - 8), 12, fill="#3E86B8")
        if e < 1.4:  # cup + stream
            cx = w * 0.6
            d.polygon([(cx - 60, 60), (cx + 60, 60), (cx + 40, 200), (cx - 40, 200)], fill="#EAF2F2", outline="#FFFFFF")
            d.line((cx - 10, 200, cx - 10, top), fill="#3E86B8", width=16)
    if e > 1.24:  # bubbles rising and popping (heat gun)
        rng = random.Random(3)
        for k in range(14):
            ph = (e * 1.3 + rng.random()) % 1
            x = rng.uniform(tray[0] + 30, tray[2] - 30); y = tray[3] - 20 - ph * (tray[3] - tray[1] - 30)
            if e < 2.6 or ph < 0.4: d.ellipse((x - 9, y - 9, x + 9, y + 9), outline="#FFFFFF", width=3)
        d.polygon([(w * 0.3, 150), (w * 0.5, 120), (w * 0.52, 200), (w * 0.34, 230)], fill="#E9B44C", outline="#3A2C24")
    if e > 2.6:  # pink + white swirling into waves
        a = min(1.0, (e - 2.6) / 1.0)
        for k in range(3):
            pts = [(x, tray[1] + 40 + k * 46 + 14 * math.sin(x * 0.03 + e * 2 + k)) for x in range(tray[0] + 12, tray[2] - 10, 10)]
            d.line(pts, fill=["#FFFFFF", "#E59AA8", "#7FC4E8"][k], width=int(10 * a) + 1)
    return s

def phone(img, t, t0, cx, cy, screen_fn, scale=1.0, rot=0):
    w, h = int(520 * scale), int(940 * scale)
    c = Image.new("RGBA", (w + 30, h + 40), (0, 0, 0, 0)); D._shadowed(c, w, h, int(56 * scale)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, h), int(56 * scale), fill="#2B2B33", outline="#3A2C24", width=5)
    sc = screen_fn(w - int(40 * scale), h - int(110 * scale))
    c.alpha_composite(sc, (int(20 * scale), int(60 * scale)))
    d.rounded_rectangle((w / 2 - 60 * scale, 22 * scale, w / 2 + 60 * scale, 40 * scale), 9, fill="#14141A")
    D.paste_pop(img, c, t, t0, cx, cy, rot)

def post_screen(t):
    def fn(w, h):
        s = Image.new("RGBA", (w, h), "#FFFFFF"); d = ImageDraw.Draw(s)
        d.ellipse((24, 20, 84, 80), fill="#F2B48E"); d.text((100, 50), "kavya.arts", font=F(34), fill="#3A2C24", anchor="lm")
        d.rectangle((0, 100, w, 100 + w), fill="#F4EEE2")
        d.rounded_rectangle((60, 180, w - 60, w + 20), 20, fill="#FBF6EC", outline="#3A2C24", width=4)
        d.polygon([(70, w * 0.6), (w * 0.4, w * 0.5), (w * 0.7, w * 0.62), (w - 70, w * 0.55), (w - 70, w + 10), (70, w + 10)], fill="#3E86B8")
        y = 120 + w
        d.polygon([(30, y + 26), (42, y + 14), (54, y + 22), (66, y + 14), (78, y + 26), (54, y + 50)], fill="#D8423A")
        likes = 0 if t < 15.04 else min(120, int((t - 15.04) * 160))
        d.text((84, y + 30), f"{likes} likes", font=F(40), fill="#D8423A", anchor="lm")
        d.text((24, y + 96), "Price DM karo", font=F(40, "Semi"), fill="#3A2C24", anchor="lm")
        if t >= 16.26:
            d.rounded_rectangle((24, y + 150, w - 24, y + 240), 20, fill="#FDE8E6", outline="#D8423A", width=4)
            d.text((w / 2, y + 196), "ORDERS: 0", font=F(48), fill="#D8423A", anchor="mm")
        return s
    return fn

def rule_card(img, t, t0, n, txt, y, col):
    c = D.panel(900, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.ellipse((24, 25, 144, 145), fill=col, outline="#3A2C24", width=4); d.text((84, 88), str(n), font=F(84), fill="#FFFFFF", anchor="mm")
    size = 58
    while d.textlength(txt, font=F(size)) > 700: size -= 2
    d.text((176, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, -1 + n)

def varmala_card(img, t, t0):
    """Garland flowers drop into a clear resin frame and get sealed (glint)."""
    c = D.panel(760, 760, 30, "#FFFDF4"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((130, 130, 630, 690), 26, fill="#EAF4F6", outline="#C9A27A", width=16)
    e = t - t0; rng = random.Random(8)
    for k in range(16):
        fx = 200 + (k % 4) * 110 + rng.uniform(-20, 20); fy_end = 220 + (k // 4) * 115
        dly = k * 0.08; p = ease(min(1, max(0, (e - dly) / 0.6)))
        fy = -60 + (fy_end + 60) * p
        col = ["#E9B44C", "#D8423A", "#F2F0E8", "#E59AA8"][k % 4]
        for j in range(6):
            ang = j * math.pi / 3 + k
            d.ellipse((fx + 22 * math.cos(ang) - 18, fy + 22 * math.sin(ang) - 18, fx + 22 * math.cos(ang) + 18, fy + 22 * math.sin(ang) + 18), fill=col, outline="#3A2C24")
        d.ellipse((fx - 12, fy - 12, fx + 12, fy + 12), fill="#8DB27C")
    if e > 2.4:  # resin seal + glint
        a = min(1, (e - 2.4) / 0.6)
        ov = Image.new("RGBA", c.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle((146, 146, 614, 674), 18, fill=(160, 210, 230, int(70 * a)))
        gx = 146 + ((e - 2.4) * 500) % 700
        od.polygon([(gx, 146), (gx + 60, 146), (gx - 140, 674), (gx - 200, 674)], fill=(255, 255, 255, int(110 * a)))
        c.alpha_composite(ov)
        d.rounded_rectangle((130, 130, 630, 690), 26, outline="#C9A27A", width=16)
    D.paste_pop(img, c, t, t0, 540, 760, -1)

def money_card(img, t, t0):
    c = D.panel(880, 700, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 30, 630, 96), 33, fill="#3F3A37"); d.text((440, 64), "VARMALA FRAME", font=F(40, "Semi"), fill="#FFC83D", anchor="mm")
    d.text((440, 200), "₹5,000", font=F(130), fill="#2E8B57", anchor="mm"); d.text((440, 290), "ek frame", font=F(48, "Semi"), fill="#6A5A4E", anchor="mm")
    if t >= 54.18: d.text((440, 400), "× 10 order", font=F(78), fill="#3E7A72", anchor="mm")
    if t >= 55.74:
        d.line((140, 470, 740, 470), fill="#3A2C24", width=5)
        d.text((440, 560), "= ₹50,000", font=F(112), fill="#2E8B57", anchor="mm")
        d.text((440, 650), "har mahine", font=F(48, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 720, -1)

# ------------------------------------------------------------------ scenes
def kavya_room(t, ges="rest", mood="neutral", prop="", scale=1.0, x=420, waist=1560):
    img = KROOM().copy()
    put(img, "kavya", scale, x, waist, t, ges, mood, 0.3, rprop=prop)
    img.alpha_composite(KTAB()); return img

def riya_room(t, ges="rest", mood="happy", prop="", scale=1.0, x=460, waist=1560):
    img = RROOM().copy()
    put(img, "riya", scale, x, waist, t, ges, mood, 0.9, rprop=prop)
    img.alpha_composite(RTAB()); return img

def s_loss(t):
    img = KBLUR().copy()
    put(img, "kavya", 1.55, 540, 2040, t, "facepalm" if t > 2.44 else "rest", "sad", 0.3)
    return img

def s_split(t):
    a = kavya_room(t, "stir", "neutral").crop((0, 560, 1080, 1520))
    b = riya_room(t, "stir", "happy").crop((0, 560, 1080, 1520))
    img = Image.new("RGBA", (1080, 1920)); img.paste(a, (0, 0)); img.paste(b, (0, 960))
    ImageDraw.Draw(img).rectangle((0, 952, 1080, 968), fill="#FFFDF4")
    return img

def s_kavya_work(t): return kavya_room(t, "stir" if t < 11.28 else "phone", "neutral" if t < 13.6 else "worried", "" if t < 11.28 else "phone")
def s_kavya_sad(t): return kavya_room(t, "think" if t < 20.3 else "facepalm", "worried" if t < 17.5 else "sad", x=360)
def s_riya_film(t): return riya_room(t, "show" if t < 25.6 else "stir", "happy", x=360)

def s_rules(t):
    img = PLAIN().copy()
    put(img, "riya", 1.15, 800, 2080, t, "explain", "happy", 0.9)
    return img

def s_varmala(t): return riya_room(t, "show", "happy", x=260, scale=0.95, waist=1580)

def s_bride(t):
    img = HOME().copy()
    put(img, "dulhan", 1.2, 520, 1780, t, "phone", "happy" if t > 48.9 else "neutral", 0.5, rprop="phone")
    return img

def s_money(t):
    img = PLAIN2().copy()
    put(img, "riya", 0.95, 540, 2000, t, "cheer" if t >= 55.74 else "explain", "happy", 0.9)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 57.2, "SHOW YOUR", "WORK!", "Austin Kleon",
                [("Apna kaam chhupao mat,", "Bold"), ("process share karo.", "Bold")], c1="#D9774B", c2="#3E7A72")
    return img

def s_phones(t):
    img = Image.new("RGBA", (1080, 1920), "#F4ECDD")
    for k, (x, y, r) in enumerate([(260, 760, -6), (820, 720, 5), (540, 1080, 0), (230, 1300, 4), (850, 1320, -4)]):
        phone(img, t, 60.7 + k * 0.25, x, y, lambda w, h, k=k: pour_screen(w, h, t + k * 0.7, 60.0), 0.5, r)
        if t > 61.5 + k * 0.25: D.hearts_rise(img, t, 61.5 + k * 0.25, x, y - 200)
    return img

def s_end(t):
    img = PLAIN2().copy()
    put(img, "kavya", 1.05, 290, 2000, t, "shrug", "worried", 0.3)
    put(img, "riya", 1.05, 800, 2000, t, "wave" if t < 68 else "point", "happy", 0.9)
    D.comment_card(img, t, 66.6, y=560, lines=("Aap Kavya ho", "ya Riya?"))
    if t >= 67.0: D.big_text(img, t, 67.02, "KAVYA ya RIYA?", 900, 100, "#D9774B")
    return img

SHOTS = [(0.0, s_loss, 1.0, 1.08, 540, 540, 980, 1000), (4.28, s_split, 1.04, 1.0, 540, 540, 960, 960),
         (8.36, s_kavya_work, 1.0, 1.12, 540, 480, 960, 1000), (15.0, s_kavya_sad, 1.1, 1.22, 600, 760, 960, 900),
         (21.78, s_riya_film, 1.12, 1.0, 460, 540, 940, 960), (30.06, s_rules, 1.0, 1.04, 540, 560, 960, 960),
         (41.24, s_varmala, 1.0, 1.06, 540, 560, 960, 940), (47.1, s_bride, 1.0, 1.1, 540, 520, 960, 900),
         (51.5, s_money, 1.0, 1.05, 540, 540, 960, 940), (57.16, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (60.56, s_phones, 1.06, 1.0, 540, 540, 960, 980), (66.52, s_end, 1.06, 1.0, 540, 540, 960, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [2.44, 13.62, 16.26, 20.3, 31.78, 34.84, 38.02, 48.92, 52.86, 55.74]

def overlays(img, t):
    if t < 4.28: loss_banner(img, t)
    if 4.28 <= t < 8.36:
        D.label(img, "EK SHEHAR, DO RESIN ARTIST", t, 4.3, y=960)
        D.name_tag(img, t, 6.82, "Kavya", 300, 820, "#D9774B"); D.name_tag(img, t, 7.48, "Riya", 300, 1780, "#3E7A72")
    if 8.36 <= t < 15.0:
        D.label(img, "DIN BHAR: TRAYS, CLOCKS", t, 8.4, y=300)
        if t >= 11.28: phone(img, t, 11.3, 820, 900, post_screen(t), 0.8, 3)
    if 15.0 <= t < 21.78:
        if t < 17.52: phone(img, t, 15.0, 380, 820, post_screen(t), 0.75, -3)
        else:
            D.big_text(img, t, 17.55, "₹25,000 KA MAAL", 330, 110, "#D8423A")
            if t >= 20.3: D.stamp(img, t, 20.32, "DHOOL!", 520, 1.5, x=760, size=90, col="#FFFFFF", bgc="#7A6A5E")
    if 21.78 <= t < 30.06:
        D.label(img, "RIYA: PROCESS DIKHAYA", t, 21.82, y=300)
        if t >= 23.5: phone(img, t, 23.5, 790, 880, lambda w, h: pour_screen(w, h, t, 25.6), 0.75, 3)
        for ts, txt in ((25.6, "RESIN DAALNA"), (26.84, "BUBBLES NIKAALNA"), (28.2, "RANG KI LEHREIN")):
            nxt = {25.6: 26.84, 26.84: 28.2, 28.2: 30.06}[ts]
            if ts <= t < nxt: D.label(img, txt, t, ts + 0.02, y=420)
    if 30.06 <= t < 41.24:
        D.label(img, "RIYA KE 3 NIYAM", t, 30.1, y=300)
        if t >= 31.78: rule_card(img, t, 31.78, 1, "Product nahi, process dikhao", 470, "#D9774B")
        if t >= 34.84: rule_card(img, t, 34.84, 2, "Roz ek video, galti bhi", 670, "#3E7A72")
        if t >= 38.02: rule_card(img, t, 38.02, 3, "Ek khaas kaam chuno", 870, "#8E7CC3")
    if 41.24 <= t < 47.1:
        D.label(img, "RIYA KA KHAAS KAAM", t, 41.3, y=300)
        if t >= 42.62: varmala_card(img, t, 42.62)
        if t >= 44.62: D.big_text(img, t, 44.64, "VARMALA, HAMESHA KE LIYE", 1240, 70, "#FFD54A")
    if 47.1 <= t < 51.5:
        D.name_tag(img, t, 47.6, "Ek dulhan", 540, 560, "#C8323A", dur=1.3)
        if t >= 48.92: bubble(img, t, 48.95, "Didi, meri varmala bhi sambhaal do na!", 540, 400, "#FFF1C9", tail="left")
    if 51.5 <= t < 57.16: money_card(img, t, 51.54)
    if 60.56 <= t < 66.52:
        if t >= 62.46: D.big_text(img, t, 62.5, "LOG KAHANI", 300, 120, "#D8423A")
        if t >= 64.0: D.big_text(img, t, 64.02, "KHAREEDTE HAIN", 440, 110, "#D9774B")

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

SFX_POPS = [0.1, 2.44, 4.3, 6.82, 7.48, 8.4, 11.3, 13.62, 15.04, 16.26, 17.55, 20.32, 21.82, 23.5, 25.6, 26.84, 28.2, 30.1, 31.78, 34.84,
            38.02, 41.3, 42.62, 44.64, 47.6, 48.95, 51.54, 54.18, 55.74, 57.2, 60.7, 62.5, 64.02, 66.6]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
