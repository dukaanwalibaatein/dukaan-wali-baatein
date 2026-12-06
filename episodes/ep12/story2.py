"""Episode 12: Mohan Darzi aur Pari ki frock. Essentialism (Greg McKeown). One-hero emotional story (owner rule 5 Dec).
Owner rules: no music, SFX 50%, no brand names. Set look: Mohan Tailors lilac/planks/walnut (day, Diwali evening, night)
+ lilac/blush plain cards + bazaar evening lane."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, world5 as W5, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 86.8
P = [(0.12, 2.32, "₹40,000 ka advance wapas karna pada…"), (3.32, 6.14, "par Mohan ko sabse zyada dukh 1 frock ka tha."),
     (6.98, 9.56, "Mohan darzi 30 saal se silaai kar raha tha."), (10.34, 12.20, "Usse \"na\" bolna aata hi nahi tha."),
     (12.88, 15.18, "Us Diwali usne 120 order le liye."), (15.80, 18.58, "Har customer ko ek hi waada: \"Diwali tak pakka.\""),
     (19.66, 22.50, "Diwali ki shaam, chhoti Pari apni maa ke saath aayi."), (23.34, 25.74, "Saal bhar mein uski 1 hi nayi frock banti thi…"),
     (26.52, 28.52, "aur woh kapda ab tak kata bhi nahi tha."), (29.26, 29.86, "Pari roi nahi."),
     (30.68, 33.00, "Bas chupchaap apna kapda utha ke chali gayi."), (34.16, 36.24, "Us raat Mohan ne dukaan band nahi ki."),
     (36.94, 38.40, "Bas machine ke saamne baitha raha."), (39.18, 42.16, "Pari ki woh khaamoshi Mohan ko 3 baatein sikha gayi."),
     (42.82, 45.48, "Pehla… jitna kar sako, utna hi lo."), (46.12, 47.58, "Ek din mein 4 kapde, bas."),
     (48.52, 52.52, "Doosra… har parchi pe date likho, aur 2 din pehle de do."), (53.18, 55.76, "Teesra… \"na\" bolo, par pyaar se."),
     (56.40, 57.86, "Aur waiting list mein naam likh lo."), (58.54, 61.28, "Agli Diwali, 1 din pehle, Pari phir aayi."),
     (61.94, 62.72, "Frock tayyar thi."), (63.34, 64.82, "Usne wahin dukaan mein ghoom ke dikhaya."),
     (65.68, 67.92, "Aur Mohan ki waiting list mein? 80 naam."), (68.80, 71.30, "Greg McKeown ki kitaab \"Essentialism\" kehti hai:"),
     (71.98, 75.70, "har cheez ko haan bologe, toh kisi ke saath insaaf nahi kar paoge."),
     (76.60, 80.42, "Kyunki… customer daam se nahi, waade se judta hai."), (81.24, 83.76, "Aapne kabhi aisa waada kiya jo poora nahi hua?"),
     (84.48, 85.68, "Comment mein \"WAADA\" likho.")]
D.set_captions(P, ["₹40,000", "1 frock", "30 saal", "\"na\"", "120 order", "Diwali tak pakka", "Pari", "1 hi", "kata bhi nahi",
                   "chupchaap", "3 baatein", "Pehla", "Doosra", "Teesra", "4 kapde", "2 din pehle", "waiting list", "tayyar",
                   "80 naam", "Essentialism", "waade", "WAADA"])
TALK = [("mohan", 17.84, 18.58)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
ROOM = lambda m="day", dw=False: cache(f"r{m}{dw}", lambda: W5.tailor_room(m, dw))
ROOMBLUR = lambda: cache("rb", lambda: ROOM("day").filter(ImageFilter.GaussianBlur(8)))
FG = lambda slips=0, frock=False, m="day": cache(f"fg{slips}{frock}{m}", lambda: W5.sewing_fg(1400, slips, True, frock, m))
FROCK = lambda: cache("frock", lambda: W5.frock_icon(300, 300))
PLAIN = lambda: cache("pl", lambda: W2.plain("#ECE4F6", "#E0D6F0"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#F8E1E6", "#F0D0D8"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def loss_banner(img, t):
    sh = 3 * math.sin(t * 40) if t < 1.2 else 0
    c = D.panel(900, 200, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((450, 100), "₹40,000 ADVANCE WAPAS", font=F(80), fill="#D8423A", anchor="mm")
    img.alpha_composite(c.rotate(-2, expand=True, resample=Image.BICUBIC), (int(70 + sh), 230))

def rule_card(img, t, t0, label, txt, y, col):
    c = D.panel(900, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 230, 140), 22, fill=col)
    d.text((126, 86), label, font=F(46), fill="#FFFFFF", anchor="mm")
    size = 52
    while d.textlength(txt, font=F(size)) > 630: size -= 2
    d.text((256, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, [-1, 1, -1][["PEHLA", "DOOSRA", "TEESRA"].index(label)])

def counter_card(img, t, t0, n_from, n_to, label, y=360, col="#D8423A", dur=2.0):
    if t < t0: return
    p = min(1.0, (t - t0) / dur)
    n = int(n_from + (n_to - n_from) * ease(p))
    c = D.panel(560, 190, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((280, 82), f"{n}", font=F(110), fill=col, anchor="mm")
    d.text((280, 156), label, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def list_card(img, t, t0):
    c = D.panel(760, 720, 30, "#FFFDF4"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((200, 30, 560, 96), 33, fill="#3F3A37"); d.text((380, 64), "WAITING LIST", font=F(42, "Semi"), fill="#FFC83D", anchor="mm")
    e = t - t0
    for i in range(9):
        if e > 0.12 * i:
            y = 140 + i * 56
            d.line((80, y + 30, 680, y + 30), fill="#E0D6C8", width=2)
            d.text((80, y + 10), f"{i+1}.", font=F(34), fill="#8E7CC3")
            d.rounded_rectangle((140, y + 8, 140 + 180 + (i * 53) % 260, y + 26), 9, fill="#D8CDE8")
    n = min(80, int(80 * ease(min(1, e / 1.6))))
    d.text((380, 670), f"{n} NAAM", font=F(64), fill="#2E8B57", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 760, -1)

def keyword_card(img, t, t0, word="WAADA"):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((170, 112, 650, 228), 24, fill="#E0803E")
    d.text((410, 170), f"\"{word}\"", font=F(96), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 620, -2)

# ------------------------------------------------------------------ scenes
def s_loss(t):
    img = ROOMBLUR().copy()
    put(img, "mohan", 1.55, 560, 2040, t, "show" if t < 3.3 else "think", "sad", 0.4, rprop="money" if t < 3.3 else "")
    if t >= 3.32:
        fr = FROCK(); D.paste_pop(img, fr, t, 3.4, 830, 1040, 6)
    return img

def s_shop(t):
    img = ROOM("day").copy()
    put(img, "mohan", 1.0, 560, 1560, t, "write" if t < 10.3 else "wave", "happy", 0.4)
    img.alpha_composite(FG(4)); return img

def s_orders(t):
    img = ROOM("day").copy()
    put(img, "mohan", 1.0, 540, 1560, t, "cheer" if t < 15.8 else "point", "happy", 0.4)
    slips = min(18, 4 + int((t - 12.8) * 3))
    img.alpha_composite(FG(slips)); return img

def s_pari(t):
    img = ROOM("evening", True).copy()
    put(img, "mohan", 0.95, 760, 1560, t, "facepalm" if t > 26.6 else "rest", "worried" if t < 26.5 else "sad", 0.4)
    put(img, "parimaa", 0.95, 300, 1580, t, "rest" if t < 23.3 else "explain", "neutral" if t < 26.5 else "sad", 0.9)
    put(img, "pari", 0.6, 470, 1620, t, "rest", "happy" if t < 23.3 else ("neutral" if t < 26.5 else "sad"), 1.6)
    img.alpha_composite(FG(18, True, "evening")); return img

def s_leave(t):
    img = ROOM("evening", True).copy()
    put(img, "parimaa", 0.85, 430, 1600, t, "rest", "sad", 0.9, back=True)
    put(img, "pari", 0.56, 610, 1640, t, "hold", "sad", 1.6, back=True)
    img.alpha_composite(FG(18, False, "evening")); return img

def s_night(t):
    img = ROOM("night").copy()
    put(img, "mohan", 1.15, 520, 1720, t, "think", "sad", 0.4)
    img.alpha_composite(FG(18, False, "night")); return img

def s_rules(t):
    img = PLAIN().copy()
    put(img, "mohan", 1.35, 760, 2140, t, "explain", "neutral" if t < 42.8 else "happy", 0.4)
    return img

def s_payoff(t):
    img = ROOM("evening", True).copy()
    put(img, "mohan", 0.95, 790, 1560, t, "cheer" if t > 63.3 else "show", "happy", 0.4)
    spin = 0.0 if t < 63.34 else math.sin((t - 63.34) * 7) * 0.5 + 0.5
    put(img, "pari", 0.62, 400, 1620, t, "cheer" if t > 63.3 else "wave", "happy", 1.6, back=(t > 63.6 and spin < 0.3))
    img.alpha_composite(FG(4, False, "evening")); return img

def s_list(t):
    img = PLAIN2().copy()
    put(img, "mohan", 0.95, 540, 2010, t, "cheer", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 68.8, "ESSENTIAL-", "ISM", "Greg McKeown",
                [("Har cheez ko haan =", "Bold"), ("kisi ke saath insaaf nahi.", "Bold")], c1="#8E7CC3", c2="#D9774B")
    return img

def s_end(t):
    img = ROOM("evening", True).copy()
    put(img, "mohan", 1.0, 700, 1580, t, "wave", "happy", 0.4)
    put(img, "pari", 0.6, 330, 1640, t, "wave", "happy", 1.6)
    img.alpha_composite(FG(4, False, "evening"))
    return img

SHOTS = [(0.0, s_loss, 1.0, 1.08, 540, 540, 980, 1000), (6.9, s_shop, 1.12, 1.0, 560, 540, 960, 960),
         (12.82, s_orders, 1.0, 1.14, 540, 560, 960, 920), (19.6, s_pari, 1.06, 1.18, 540, 460, 960, 960),
         (29.2, s_leave, 1.1, 1.3, 540, 520, 980, 1020), (34.1, s_night, 1.25, 1.06, 520, 540, 900, 940),
         (39.1, s_rules, 1.0, 1.04, 540, 560, 960, 960), (58.48, s_payoff, 1.0, 1.12, 540, 520, 960, 940),
         (65.6, s_list, 1.0, 1.04, 540, 540, 960, 940), (68.76, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (76.5, s_end, 1.12, 1.0, 540, 540, 940, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [3.32, 14.0, 17.84, 26.52, 42.82, 48.52, 53.18, 61.94, 67.5, 79.5]

def overlays(img, t):
    if t < 6.9: loss_banner(img, t)
    if 6.9 <= t < 12.82:
        D.name_tag(img, t, 7.0, "Mohan · 30 saal ka darzi", 540, 250, "#8E7CC3")
        if t >= 10.34: bubble(img, t, 10.4, "Haan haan, ho jayega!", 700, 380, "#FFFFFF", tail="right")
    if 12.82 <= t < 19.6:
        counter_card(img, t, 13.0, 0, 120, "ORDER", 330, "#D8423A", 1.8)
        if t >= 15.8: bubble(img, t, 15.85, "Diwali tak pakka!", 680, 580, "#FFF1C9", tail="left")
    if 19.6 <= t < 29.2:
        D.label(img, "DIWALI KI SHAAM", t, 19.7, y=300)
        if t >= 23.34: D.label(img, "SAAL KI 1 HI NAYI FROCK", t, 23.4, y=420)
        if t >= 26.52: D.stamp(img, t, 26.55, "KATA BHI NAHI", 560, 1.3, x=560, size=70, col="#FFFFFF", bgc="#D8423A")
    if 39.1 <= t < 58.48:
        D.label(img, "PARI KI KHAAMOSHI, 3 BAATEIN", t, 39.2, y=300)
        if t >= 42.82: rule_card(img, t, 42.82, "PEHLA", "Jitna kar sako, utna lo · 4 kapde/din", 470, "#8E7CC3")
        if t >= 48.52: rule_card(img, t, 48.52, "DOOSRA", "Parchi pe date · 2 din pehle", 670, "#D9774B")
        if t >= 53.18: rule_card(img, t, 53.18, "TEESRA", "Pyaar se \"na\" + waiting list", 870, "#2E8B57")
    if 58.48 <= t < 65.6:
        D.label(img, "AGLI DIWALI · 1 DIN PEHLE", t, 58.55, y=300)
        if t >= 61.94: D.stamp(img, t, 61.96, "FROCK TAYYAR!", 520, 1.4, x=540, size=80, col="#FFFFFF", bgc="#2E8B57")
        if t >= 63.4: D.hearts_rise(img, t, 63.4, 400, 980)
    if 65.6 <= t < 68.76: list_card(img, t, 65.7)
    if 76.5 <= t:
        D.big_text(img, t, 76.62, "DAAM SE NAHI,", 300, 104, "#FFFFFF")
        if t >= 79.5: D.big_text(img, t, 79.52, "WAADE SE.", 420, 120, "#FFD54A")
        if t >= 81.24: keyword_card(img, t, 81.3, "WAADA")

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

SFX_POPS = [0.12, 3.4, 7.0, 10.4, 13.0, 15.85, 19.7, 23.4, 26.55, 39.2, 42.82, 48.52, 53.18, 58.55, 61.96, 65.7, 68.8, 76.62, 79.52, 81.3]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
