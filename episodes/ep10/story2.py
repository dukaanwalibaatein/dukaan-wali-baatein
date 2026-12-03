"""Episode 10: Golgappa price war. Blue Ocean Strategy (W. Chan Kim, Renée Mauborgne). New formula (owner plan, 3 Dec):
₹ loss line on frame 1, 3 numbered rules on screen, either/or comment question.
Owner rules: no music, SFX 50% (dwb defaults), no brand names.
Set look: exterior market lane (world4.gali_bg) with redoxide ground, night lamp-post lane, birthday-party living room,
sky-blue / blush plain cards."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, world4 as W4, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 76.6
P = [(0.10, 1.82, "₹30,000 ka ghaata…"), (2.46, 4.34, "sirf ek price war mein."), (4.42, 5.02, "Ek hi gali,"), (5.46, 6.42, "do golgappe wale."),
     (6.92, 8.04, "Raju aur Bunty."), (8.50, 9.62, "Bunty ne board lagaaya…"), (10.08, 11.34, "\"10 ke 6!\""), (11.40, 12.36, "Raju ne jawab diya…"),
     (12.82, 14.12, "\"10 ke 8!\""), (14.18, 14.82, "Bunty phir…"), (15.26, 16.12, "\"5 mein 6!\""), (16.68, 17.42, "3 mahine."),
     (18.12, 19.38, "Dono ki thaali bhari…"), (19.78, 21.22, "par galla khaali."), (21.28, 22.06, "Mehnat double,"), (22.44, 23.72, "kamaai aadhi."),
     (23.80, 25.98, "Raju ke ₹30,000 doob gaye."), (26.06, 27.50, "Ek raat Raju ne socha…"), (28.06, 30.88, "poori gali ek hi grahak ke liye lad rahi hai."),
     (30.90, 32.04, "Par woh grahak kahan hai…"), (32.46, 34.26, "jisse koi bech hi nahi raha?"), (34.34, 36.28, "Raju ne 3 niyam banaaye."),
     (36.38, 38.40, "1… daam nahi giraunga."), (38.46, 40.10, "2… woh grahak dhoondunga"), (40.18, 41.58, "jise koi serve nahi karta."),
     (42.06, 45.38, "3… ek cheez jodunga jo koi nahi deta."), (45.46, 48.54, "Aaj Raju ghar pe \"Golgappa Party\" lagaata hai…"),
     (48.56, 50.60, "birthday, kitty party, mehendi."), (51.12, 53.44, "Saath mein 5 flavour ka paani."), (53.52, 55.66, "Ek booking… ₹1,500."),
     (55.72, 56.98, "Mahine mein 20 booking."), (57.42, 58.74, "Jo ₹30,000 doobe the…"), (59.10, 60.86, "ab har mahine aate hain!"),
     (60.88, 62.88, "Blue Ocean Strategy kitaab kehti hai…"), (63.38, 66.32, "laal samundar mein sab ek doosre ko kaatte hain."),
     (66.36, 67.88, "Apna neela samundar banao…"), (68.32, 70.02, "jahan competition hi na ho."), (70.08, 71.58, "Aap Raju ho ya Bunty?"),
     (72.06, 73.24, "Comment mein likho…"), (73.28, 75.64, "kal milte hain, ek nayi dukaan ke saath.")]
D.set_captions(P, ["₹30,000", "Raju", "Bunty", "10 ke 6", "10 ke 8", "5 mein 6", "3 mahine", "galla khaali", "double", "aadhi",
                   "3 niyam", "Golgappa Party", "₹1,500", "20 booking", "har mahine", "Blue Ocean Strategy", "laal", "neela"])
TALK = [("bunty", 10.08, 11.34), ("raju", 12.82, 14.12), ("bunty", 15.26, 16.12), ("raju", 70.08, 71.58)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
GALI = lambda m="day": cache("g" + m, lambda: W4.gali_bg(m))
GALI_BLUR = lambda m="evening": cache("gb" + m, lambda: GALI(m).filter(ImageFilter.GaussianBlur(8)))
LAMP = lambda: cache("lamp", W4.lamp_post)
CARTS = lambda lb, rb: cache("c" + lb + rb, lambda: W4.carts_fg(lb, rb, top=1380, scale=0.86))
ONE = lambda board, party=False, empty=False: cache("one" + board + str(party) + str(empty),
                                                    lambda: W4.single_cart_fg(board, 540, 1460, 1.25, party, empty))
PARTY = lambda: cache("party", W4.party_bg)
PTABLE = lambda: cache("ptable", W4.party_table_fg)
PLAIN = lambda: cache("plain", lambda: W2.plain("#DDEAF3", "#CFDFEA"))
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#F6DDE2", "#EDCDD4"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def galla(img, cx, cy, t, t0, empty=True, scale=1.0):
    c = Image.new("RGBA", (int(360 * scale), int(260 * scale)), (0, 0, 0, 0)); d = ImageDraw.Draw(c); k = scale
    d.polygon([(20 * k, 90 * k), (340 * k, 90 * k), (310 * k, 250 * k), (50 * k, 250 * k)], fill="#8E5F3C", outline="#3A2C24")
    d.polygon([(20 * k, 90 * k), (340 * k, 90 * k), (300 * k, 10 * k), (60 * k, 10 * k)], fill="#A8744B", outline="#3A2C24")
    d.rectangle((70 * k, 110 * k, 290 * k, 230 * k), fill="#5E3E28", outline="#3A2C24", width=3)
    if not empty:
        for j in range(4): d.rectangle(((90 + j * 48) * k, 130 * k, (128 + j * 48) * k, 210 * k), fill="#8FCB8A", outline="#3A2C24", width=2)
    D.paste_pop(img, c, t, t0, cx, cy)

def loss_banner(img, t):
    """Frame-1 loss line: visible from the very first frame (no pop-in), shakes slightly."""
    sh = 3 * math.sin(t * 40) if t < 1.2 else 0
    c = D.panel(900, 250, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((450, 100), "₹30,000 DOOB GAYE", font=F(92), fill="#D8423A", anchor="mm")
    if t >= 2.4: d.text((450, 196), "sirf ek price war mein", font=F(50, "Semi"), fill="#3A2C24", anchor="mm")
    img.alpha_composite(c.rotate(-2, expand=True, resample=Image.BICUBIC), (int(70 + sh), 230))

def price_flip(img, t, t0, txt, cx, cy, col):
    """Big price card that flips in (scaleY 0->1)."""
    if t < t0: return
    p = min(1.0, (t - t0) / 0.28)
    c = D.panel(420, 170, 26, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((6, 6, 414, 164), 22, outline=col, width=10); d.text((210, 88), txt, font=F(96), fill=col, anchor="mm")
    hh = max(2, int(c.height * abs(math.cos((1 - p) * math.pi / 2))))
    c2 = c.resize((c.width, hh))
    img.alpha_composite(c2, (int(cx - c.width / 2), int(cy - hh / 2)))

def rule_card(img, t, t0, n, txt, y, col):
    c = D.panel(880, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.ellipse((24, 25, 144, 145), fill=col, outline="#3A2C24", width=4); d.text((84, 88), str(n), font=F(84), fill="#FFFFFF", anchor="mm")
    size = 60
    while d.textlength(txt, font=F(size)) > 680: size -= 2
    d.text((176, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, -1 + n)

def chip(img, t, t0, txt, cx, cy, col, rot=0):
    f = F(46); w = int(ImageDraw.Draw(img).textlength(txt, font=f) + 70)
    c = D.panel(w, 96, 48, col); d = ImageDraw.Draw(c); d.text((w / 2, 50), txt, font=f, fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, rot)

def money_card(img, t, t0):
    c = D.panel(880, 700, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 30, 630, 96), 33, fill="#3F3A37"); d.text((440, 64), "GOLGAPPA PARTY", font=F(40, "Semi"), fill="#FFC83D", anchor="mm")
    d.text((440, 200), "₹1,500", font=F(130), fill="#2E8B57", anchor="mm"); d.text((440, 290), "ek booking", font=F(48, "Semi"), fill="#6A5A4E", anchor="mm")
    if t >= 56.36: d.text((440, 400), "× 20 booking", font=F(78), fill="#3E7A72", anchor="mm")
    if t >= 57.42:
        d.line((140, 470, 740, 470), fill="#3A2C24", width=5)
        d.text((440, 560), "= ₹30,000", font=F(112), fill="#D8423A" if t < 59.1 else "#2E8B57", anchor="mm")
        d.text((440, 650), "har mahine" if t >= 59.1 else "jo doobe the…", font=F(48, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 720, -1)

def sea(img, t, t0):
    """Red ocean (many carts fighting) vs blue ocean (one calm cart)."""
    d = ImageDraw.Draw(img)
    # red sea
    for y in range(260, 900, 8):
        ph = t * 3 + y * 0.05
        col = (196, 74, 64) if (y // 8) % 2 else (214, 96, 82)
        d.line([(x, y + 10 * math.sin(ph + x * 0.02)) for x in range(0, 1081, 40)], fill=col, width=9)
    for k in range(9):
        x = 110 + (k % 5) * 210 + (60 if k >= 5 else 0); y = 470 + (k // 5) * 230 + 8 * math.sin(t * 6 + k)
        cc = Image.new("RGBA", (150, 110), (0, 0, 0, 0)); cd = ImageDraw.Draw(cc)
        cd.rectangle((10, 30, 140, 80), fill="#D9774B", outline="#3A2C24", width=3); cd.ellipse((22, 70, 52, 100), fill="#4A4442"); cd.ellipse((98, 70, 128, 100), fill="#4A4442")
        cd.rounded_rectangle((30, 0, 120, 28), 6, fill="#FFFBF0", outline="#D8423A", width=3); cd.text((75, 14), "₹5", font=F(24), fill="#D8423A", anchor="mm")
        img.alpha_composite(cc.rotate(6 * math.sin(t * 5 + k), expand=True), (int(x - 75), int(y - 55)))
    # blue sea (appears at 66.36)
    if t >= 66.2:
        a = ease((t - 66.2) / 0.6)
        ov = Image.new("RGBA", (1080, 760), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for y in range(0, 760, 10):
            od.line([(x, y + 6 * math.sin(t * 1.5 + y * 0.03 + x * 0.01)) for x in range(0, 1081, 40)], fill=(70, 140, 200, int(255 * a)) if (y // 10) % 2 else (96, 164, 214, int(255 * a)), width=11)
        img.alpha_composite(ov, (0, 980))
        cc = Image.new("RGBA", (360, 260), (0, 0, 0, 0)); cd = ImageDraw.Draw(cc)
        cd.rectangle((20, 80, 340, 190), fill="#B5477A", outline="#3A2C24", width=4); cd.ellipse((40, 170, 110, 240), fill="#4A4442"); cd.ellipse((250, 170, 320, 240), fill="#4A4442")
        cd.text((180, 136), "PARTY", font=F(54), fill="#FFF3DA", anchor="mm")
        for j in range(5): cd.ellipse((40 + j * 60, 20, 90 + j * 60, 80), fill=["#7FB8B0", "#E9B44C", "#D9774B", "#8E7CC3", "#8DB27C"][j], outline="#3A2C24", width=3)
        img.alpha_composite(cc, (360, int(1250 + 10 * math.sin(t * 1.5))))
    D.label(img, "LAAL SAMUNDAR: sab ek doosre ko kaatte", t, t0 + 0.1, y=200)
    if t >= 66.36: D.label(img, "NEELA SAMUNDAR: competition hi nahi", t, 66.4, y=940)

# ------------------------------------------------------------------ scenes
def s_loss(t):
    img = GALI_BLUR("evening").copy()
    put(img, "raju", 1.6, 560, 1900, t, "counter", "tired", 0.4)
    galla(img, 540, 1500, t, -1, True, 1.5)
    return img

def two_carts(t, lb, rb, rmood="angry", bmood="angry", rges="counter", bges="cross"):
    img = GALI("day").copy()
    put(img, "raju", 0.8, 330, 1440, t, rges, rmood, 0.4)
    put(img, "bunty", 0.8, 760, 1440, t, bges, bmood, 1.2)
    img.alpha_composite(CARTS(lb, rb))
    return img

def s_carts(t): return two_carts(t, "₹10 = 5", "₹10 = 5", "neutral", "smug")
def s_war1(t): return two_carts(t, "₹10 = 5", "₹10 = 6" if t >= 10.08 else "₹10 = 5", "worried", "smug", "counter", "point" if t >= 10.08 else "cross")
def s_war2(t): return two_carts(t, "₹10 = 8" if t >= 12.82 else "₹10 = 5", "₹10 = 6", "angry", "shock" if t >= 13.0 else "smug", "point" if t >= 12.82 else "counter", "cross")
def s_war3(t): return two_carts(t, "₹10 = 8", "₹5 = 6" if t >= 15.26 else "₹10 = 6", "shock" if t >= 15.4 else "angry", "angry", "facepalm" if t >= 15.4 else "counter", "point" if t >= 15.26 else "cross")

def s_tired(t):
    img = GALI("evening").copy()
    put(img, "raju", 1.0, 560, 1500, t, "show", "tired", 0.4, rprop="plate")
    img.alpha_composite(ONE("₹5 = 6"))
    put(img, "cust2", 1.35, 170, 2120, t, back=True, seed=0.2)
    put(img, "cust3", 1.35, 930, 2140, t, back=True, seed=0.7)
    return img

def s_raju_cu(t):
    img = GALI_BLUR("evening").copy()
    put(img, "raju", 1.6, 540, 2020, t, "facepalm" if t >= 23.8 else "counter", "sad" if t >= 23.8 else "tired", 0.4)
    return img

def s_night(t):
    img = GALI("night").copy(); img.alpha_composite(LAMP())
    W3.glow(img, 730, 440, 420, strength=0.9)
    put(img, "raju", 1.25, 470, 1800, t, "think", "worried", 0.4)
    return img

def s_rules(t):
    img = PLAIN().copy()
    put(img, "raju", 1.15, 800, 2080, t, "explain", "happy" if t > 36.3 else "neutral", 0.4)
    return img

def s_party(t):
    img = PARTY().copy()
    put(img, "raju", 1.0, 560, 1500, t, "show", "happy", 0.4, rprop="plate")
    img.alpha_composite(ONE("", True))
    for k, (nm, x, ges) in enumerate([("cust2", 150, "cheer"), ("cust5", 930, "wave"), ("neha", 960, "cheer")][:2]):
        put(img, nm, 1.0, x, 1960, t, ges, "happy", k * 0.6)
    return img

def s_money(t):
    img = PLAIN2().copy()
    put(img, "raju", 0.95, 540, 2000, t, "cheer" if t >= 59.1 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 60.9, "BLUE OCEAN", "STRATEGY", "W. Chan Kim, Renée Mauborgne",
                [("Competition se lado mat,", "Bold"), ("apna naya bazaar banao.", "Bold")], c1="#3E86B8", c2="#2F8F80")
    return img

def s_sea(t):
    img = Image.new("RGBA", (1080, 1920), "#F4ECDD")
    sea(img, t, 63.3)
    return img

def s_end(t):
    img = GALI("day").copy()
    put(img, "raju", 1.05, 290, 2000, t, "wave" if t < 72 else "point", "happy", 0.4)
    put(img, "bunty", 1.05, 800, 2000, t, "shrug", "worried", 1.2)
    D.comment_card(img, t, 70.1, y=560, lines=("Aap Raju ho", "ya Bunty?"))
    if t >= 70.9: D.big_text(img, t, 70.92, "RAJU ya BUNTY?", 900, 100, "#FFD54A")
    return img

# (start, fn, z0, z1, x0, x1, y0, y1)
SHOTS = [(0.0, s_loss, 1.0, 1.08, 540, 540, 980, 1000), (4.4, s_carts, 1.12, 1.0, 540, 540, 1000, 980),
         (8.4, s_war1, 1.3, 1.36, 740, 790, 1000, 1000), (11.38, s_war2, 1.36, 1.3, 330, 290, 1000, 1000),
         (14.16, s_war3, 1.18, 1.1, 640, 540, 1000, 980), (16.6, s_tired, 1.0, 1.08, 540, 560, 960, 940),
         (21.24, s_raju_cu, 1.06, 1.0, 520, 560, 820, 860), (26.0, s_night, 1.0, 1.1, 520, 560, 960, 900),
         (34.3, s_rules, 1.0, 1.04, 540, 560, 960, 960), (45.4, s_party, 1.1, 1.0, 560, 520, 960, 960),
         (53.48, s_money, 1.0, 1.05, 540, 540, 960, 940), (60.86, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (63.3, s_sea, 1.04, 1.0, 540, 540, 960, 980), (70.0, s_end, 1.06, 1.0, 540, 540, 960, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [10.08, 12.82, 15.26, 19.78, 23.8, 36.38, 38.46, 42.06, 53.52, 57.42]

def overlays(img, t):
    if t < 4.4: loss_banner(img, t)
    if 4.4 <= t < 8.4:
        D.label(img, "EK GALI, DO GOLGAPPE WALE", t, 4.45, y=300)
        D.name_tag(img, t, 6.92, "Raju", 330, 760, "#3E7A72"); D.name_tag(img, t, 7.62, "Bunty", 760, 760, "#E07B45")
    if 8.4 <= t < 11.38:
        if t >= 10.08:
            price_flip(img, t, 10.08, "₹10 = 6", 540, 520, "#D8423A"); bubble(img, t, 10.1, "10 ke 6!", 700, 320, "#FFF1C9", tail="right")
    if 11.38 <= t < 14.16 and t >= 12.82:
        price_flip(img, t, 12.82, "₹10 = 8", 540, 520, "#3E7A72"); bubble(img, t, 12.84, "10 ke 8!", 380, 320, "#FFFFFF", tail="left")
    if 14.16 <= t < 16.6 and t >= 15.26:
        price_flip(img, t, 15.26, "₹5 = 6", 540, 480, "#D8423A"); bubble(img, t, 15.28, "5 mein 6!", 700, 300, "#FFF1C9", tail="right")
    if 16.6 <= t < 21.24:
        D.label(img, "3 MAHINE BAAD", t, 16.68, y=300)
        if t >= 18.12: chip(img, t, 18.12, "THAALI BHARI", 300, 470, "#2E8B57", -3)
        if t >= 19.78:
            chip(img, t, 19.78, "GALLA KHAALI", 780, 470, "#D8423A", 3); galla(img, 780, 640, t, 19.8, True, 0.8)
    if 21.24 <= t < 26.0:
        c = D.panel(840, 200, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
        d.text((220, 100), "MEHNAT ×2", font=F(64), fill="#3E7A72", anchor="mm")
        if t >= 22.44: d.text((630, 100), "KAMAAI ÷2", font=F(64), fill="#D8423A", anchor="mm")
        D.paste_pop(img, c, t, 21.3, 540, 300, -1)
        if t >= 23.8: D.big_text(img, t, 23.82, "−₹30,000", 500, 130, "#D8423A")
    if 26.0 <= t < 34.3:
        if t >= 28.06: D.label(img, "POORI GALI, EK HI GRAHAK", t, 28.1, y=300)
        if t >= 30.9: D.big_text(img, t, 30.92, "WOH GRAHAK KAHAN HAI?", 470, 78, "#FFD54A")
        if t >= 31.2: D.icon(img, "?", 760, 760, t, 31.3, 1.3)
    if 34.3 <= t < 45.4:
        D.label(img, "RAJU KE 3 NIYAM", t, 34.4, y=300)
        if t >= 36.38: rule_card(img, t, 36.38, 1, "Daam nahi giraunga", 470, "#D8423A")
        if t >= 38.46: rule_card(img, t, 38.46, 2, "Naya grahak dhoondunga", 670, "#3E7A72")
        if t >= 42.06: rule_card(img, t, 42.06, 3, "Ek nayi cheez jodunga", 870, "#8E7CC3")
    if 45.4 <= t < 53.48:
        if t >= 46.6: D.big_text(img, t, 46.62, "GOLGAPPA PARTY", 400, 110, "#B5477A")
        for k, (ts, txt, col) in enumerate([(48.56, "BIRTHDAY", "#3E86B8"), (49.32, "KITTY PARTY", "#8E7CC3"), (50.2, "MEHENDI", "#2E8B57")]):
            if t >= ts: chip(img, t, ts, txt, [220, 540, 860][k], 560, col, [-4, 0, 4][k])
        if t >= 51.84: chip(img, t, 51.86, "5 FLAVOUR KA PAANI", 540, 690, "#D9774B", -2)
    if 53.48 <= t < 60.86: money_card(img, t, 53.52)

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

SFX_POPS = [0.1, 2.46, 4.45, 6.92, 7.62, 10.08, 12.82, 15.26, 16.68, 18.12, 19.78, 21.3, 22.44, 23.82, 28.1, 30.92, 34.4, 36.38, 38.46,
            42.06, 46.62, 48.56, 49.32, 50.2, 51.86, 53.52, 56.36, 57.42, 59.1, 63.4, 66.4, 70.1]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
