"""Episode 6: Trend ki copy vs apna 'mor'. Boutique. Purple Cow (Seth Godin).
Owner rules: no music, SFX 50% (dwb defaults), no brand names, new set looks (sky/terrazzo/light + rose/checker/white)."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble, tick = E3.bubble, E3.tick

TOTAL = 91.2
P = [(0.13, 2.20, "\"Didi, yeh wahi dress hai na…"), (2.40, 4.48, "jo kal phone pe trend kar rahi thi?\""),
     (4.56, 7.56, "Simran ki boutique mein har hafte naya trend aata…"), (8.56, 10.76, "aur har hafte wahi sawaal."),
     (11.12, 13.20, "Simran ka formula simple tha…"), (13.28, 15.52, "jo bhi viral dikhe, turant copy karo."),
     (15.98, 17.84, "Par jab tak uska maal aata…"), (18.24, 19.36, "trend badal jaata."), (19.76, 21.52, "Aur market ki 10 dukaanon mein"),
     (21.68, 23.28, "wahi design, wahi rang."), (23.68, 25.84, "Customer aate, daam poochte…"), (25.92, 28.64, "aur sabse sasti dukaan pe chale jaate."),
     (28.72, 31.84, "Godown mein ₹50,000 ka purana stock…"), (31.92, 34.68, "aur Simran ke paas sirf discount ka sahara."),
     (35.03, 38.24, "Usi market mein Anjali ki chhoti si boutique thi."), (38.28, 40.32, "Uske yahan trend nahi milta tha…"),
     (40.40, 42.88, "sirf haath ki block printing wale kurte,"), (42.96, 45.52, "aur har kurte pe ek chhota sa mor."),
     (45.68, 47.60, "Log door se pehchaan lete…"), (47.63, 50.00, "\"Arre, yeh toh Anjali waala kurta hai!\""),
     (50.08, 51.68, "Shaadi ho ya office…"), (51.76, 54.40, "log khaas uske kurte maangne aate."), (54.48, 56.08, "Daam Simran se double…"),
     (56.16, 57.68, "phir bhi waiting list."), (57.76, 60.08, "Anjali ne kabhi discount nahi diya."), (60.16, 62.16, "Har mahine bas ek naya rang…"),
     (62.20, 63.36, "aur wahi mor."), (63.44, 65.20, "Ek din Simran ne poocha…"), (65.24, 67.44, "\"Tum trend follow kyun nahi karti?\""),
     (67.52, 68.88, "Anjali muskuraayi…"), (68.92, 71.04, "\"Trend sabke paas hai, Simran."), (71.24, 73.36, "Mor sirf mere paas hai.\""),
     (73.44, 75.52, "Yahi baat Seth Godin ki kitaab,"), (75.68, 77.12, "Purple Cow kehti hai…"), (77.16, 79.28, "khet mein 100 bhoori gaayein hon,"),
     (79.31, 82.00, "toh nazar sirf baingani gaay pe jaati hai."), (82.04, 84.40, "Kuch aisa banao ki log rukein…"),
     (84.44, 86.16, "aur doosron ko bataayein."), (86.29, 87.36, "Comment kijiye…"), (87.39, 89.76, "kya aapne bhi kabhi aisa kuch try kiya hai?")]
D.set_captions(P, ["₹50,000", "Simran", "Anjali", "trend", "mor", "copy", "double", "waiting list", "discount", "Seth Godin", "Purple Cow",
                   "baingani gaay", "10 dukaanon"])
TALK = [("anjali", 68.92, 73.36)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

LOOK_S = dict(theme="sky", floor="terrazzo", wood="light")
LOOK_A = dict(theme="rose", floor="checker", wood="white")
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
S_ROOM = lambda: cache("sr", lambda: W2.room("SIMRAN FASHIONS", "#5B7FD8", "cloth", seed=21, back_items="rail", **LOOK_S))
S_BLUR = lambda: cache("sb", lambda: S_ROOM().filter(ImageFilter.GaussianBlur(7)))
S_EVE = lambda: cache("se", lambda: W2.room("SIMRAN FASHIONS", "#5B7FD8", "cloth", seed=21, back_items="rail", mode="evening", **LOOK_S))
S_FG = lambda: cache("sfg", lambda: W2.boutique_fg(1300, "light"))
S_FG_SALE = lambda: cache("sfgs", lambda: W2.boutique_fg(1300, "light", sale=True))
S_FG_LOW = lambda: cache("sfgl", lambda: W2.boutique_fg(1640, "light"))
A_ROOM = lambda: cache("ar", lambda: W2.room("ANJALI ARTS", "#3E7A72", "cloth", seed=22, back_items="rail", **LOOK_A))
A_BLUR = lambda: cache("ab", lambda: A_ROOM().filter(ImageFilter.GaussianBlur(7)))
A_FG = lambda: cache("afg", lambda: W2.boutique_fg(1300, "white"))
A_FG_LOW = lambda: cache("afgl", lambda: W2.boutique_fg(1640, "white"))
A_FRONT = lambda m="day": cache("af" + m, lambda: W2.storefront_bg("ANJALI ARTS", "#3E7A72", "Haath ki block printing", stock="cloth", mode=m, seed=22,
                                                                   back_items="rail", left_neighbor=("SIMRAN", "#5B7FD8"), right_neighbor=("TAILOR", "#D9774B"), **LOOK_A))
A_FRAME = lambda: cache("afr", lambda: W2.facade_frame(("#3E7A72", "#FBF6EC"), garland=True))
PLAIN = lambda: cache("plain", lambda: W2.plain("#EAF1F7", "#DCE7EF"))
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#F8E8EC", "#F0D8DE"))
FIELD = lambda: cache("field", lambda: W2.plain("#DDEFF6", "#CFE3B0", floor_y=760))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def peacock(d, cx, cy, s=1.0):
    d.ellipse((cx - 14 * s, cy - 10 * s, cx + 14 * s, cy + 16 * s), fill="#3F6FD0", outline="#2B211C", width=max(1, int(2 * s)))
    d.ellipse((cx - 7 * s, cy - 26 * s, cx + 7 * s, cy - 12 * s), fill="#3F6FD0", outline="#2B211C", width=max(1, int(2 * s)))
    for k in range(5):
        a = math.radians(200 + k * 35); ex, ey = cx + 34 * s * math.cos(a) + 18 * s, cy + 34 * s * math.sin(a) + 14 * s
        d.line((cx + 8 * s, cy + 6 * s, ex, ey), fill="#2E8B57", width=max(1, int(4 * s)))
        d.ellipse((ex - 6 * s, ey - 6 * s, ex + 6 * s, ey + 6 * s), fill="#E9B44C", outline="#2E8B57", width=max(1, int(2 * s)))
    d.polygon([(cx - 7 * s, cy - 20 * s), (cx - 16 * s, cy - 17 * s), (cx - 7 * s, cy - 15 * s)], fill="#E9B44C")

def kurta_card(img, t, t0, col="#3E7A72", cx=540, cy=700, label=None, s=1.0, rot=-2):
    c = D.panel(int(520 * s), int(640 * s), 30, "#FFFBF0"); d = ImageDraw.Draw(c)
    W_, H_ = 520 * s, 640 * s; x0 = W_ / 2
    body = [(x0 - 120 * s, 90 * s), (x0 + 120 * s, 90 * s), (x0 + 200 * s, 190 * s), (x0 + 160 * s, 220 * s), (x0 + 130 * s, 180 * s),
            (x0 + 140 * s, 580 * s), (x0 - 140 * s, 580 * s), (x0 - 130 * s, 180 * s), (x0 - 160 * s, 220 * s), (x0 - 200 * s, 190 * s)]
    d.polygon(body, fill=col, outline="#2B211C")
    d.line((x0 - 140 * s, 545 * s, x0 + 140 * s, 545 * s), fill="#E9B44C", width=int(12 * s))
    for r in range(6):
        for q in range(4):
            bx = x0 - 90 * s + q * 60 * s; by = 260 * s + r * 48 * s
            d.ellipse((bx - 6 * s, by - 6 * s, bx + 6 * s, by + 6 * s), fill="#F4E3C8")
    d.polygon([(x0 - 30 * s, 90 * s), (x0 + 30 * s, 90 * s), (x0, 150 * s)], fill="#F4E3C8", outline="#2B211C")
    peacock(d, x0 + 4 * s, 220 * s, 1.6 * s)
    if label: d.text((W_ / 2, 616 * s), label, font=F(int(40 * s)), fill="#2B211C", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, rot)

def trend_phone(img, t, t0, cx=760, cy=640):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    c = Image.new("RGBA", (340, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 339, 599), 44, fill="#26262E", outline="#2B211C", width=5)
    d.rounded_rectangle((16, 44, 323, 556), 26, fill="#FCE4EC")
    d.rounded_rectangle((36, 64, 200, 104), 20, fill="#D8423A"); d.text((118, 85), "TRENDING", font=F(24), fill="#FFFFFF", anchor="mm")
    d.polygon([(170, 150), (230, 150), (260, 200), (240, 210), (250, 420), (150, 420), (160, 210), (140, 200)], fill="#E59AA8", outline="#2B211C")
    d.polygon([(150, 300), (250, 300), (280, 460), (120, 460)], fill="#E59AA8", outline="#2B211C")
    for k in range(3): d.ellipse((60 + k * 90, 490, 100 + k * 90, 530), fill="#FFFFFF", outline="#C2185B", width=3)
    s = max(0.05, a); c = c.resize((int(c.width * s), int(c.height * s))).rotate(4, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

def formula(img, t, t0):
    c = D.panel(900, 420); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 30, 650, 92), 31, fill="#3F3A37"); d.text((450, 62), "SIMRAN KA FORMULA", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    if t >= 13.28:
        d.rounded_rectangle((60, 160, 380, 340), 24, fill="#FCE4EC", outline="#C2185B", width=5); d.text((220, 250), "VIRAL", font=F(66), fill="#C2185B", anchor="mm")
    if t >= 14.2:
        d.polygon([(410, 230), (490, 230), (490, 200), (540, 250), (490, 300), (490, 270), (410, 270)], fill="#3A2C24")
    if t >= 14.6:
        d.rounded_rectangle((560, 160, 860, 340), 24, fill="#E8F0FA", outline="#5B7FD8", width=5); d.text((710, 250), "COPY", font=F(66), fill="#3F5FB0", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 560)

def timeline(img, t, t0):
    c = D.panel(900, 520); d = ImageDraw.Draw(c)
    d.line((90, 260, 810, 260), fill="#3A2C24", width=6)
    pts = [(130, "Trend aaya", "Din 1", t0, "#2E8B57"), (450, "Maal aaya", "Din 15", 17.3, "#E9A23B"), (770, "Trend gaya", "", 18.24, "#D8423A")]
    for x, a_, b_, ts, col in pts:
        if t < ts: continue
        d.ellipse((x - 26, 234, x + 26, 286), fill=col, outline="#3A2C24", width=4)
        d.text((x, 170), a_, font=F(44), fill="#3A2C24", anchor="mm")
        if b_: d.text((x, 350), b_, font=F(40, "Medium"), fill="#6A5A4E", anchor="mm")
    if t >= 18.5:
        d.line((740, 330, 800, 390), fill="#D8423A", width=10); d.line((800, 330, 740, 390), fill="#D8423A", width=10)
    D.paste_pop(img, c, t, t0, 540, 620)

def same_ten(img, t, t0):
    c = D.panel(900, 640); d = ImageDraw.Draw(c)
    d.text((450, 60), "10 dukaanein, 1 hi design", font=F(50), fill="#3A2C24", anchor="mm")
    for k in range(10):
        if t < t0 + 0.1 + k * 0.12: break
        x = 110 + (k % 5) * 170; y = 220 + (k // 5) * 230
        d.rounded_rectangle((x - 70, y - 90, x + 70, y + 100), 16, fill="#F4F1EA", outline="#C9BFAF", width=3)
        d.polygon([(x - 26, y - 70), (x + 26, y - 70), (x + 44, y - 40), (x + 30, y - 34), (x + 40, y + 80), (x - 40, y + 80), (x - 30, y - 34), (x - 44, y - 40)], fill="#E59AA8", outline="#2B211C")
    if t >= 22.0: D.stamp(img, t, 22.0, "WAHI DESIGN, WAHI RANG", 1180, 1.3, size=52, col="#FFFFFF", bgc="#5B7FD8")
    D.paste_pop(img, c, t, t0, 540, 640)

def stock_card(img, t, t0):
    c = D.panel(700, 300); d = ImageDraw.Draw(c)
    d.rounded_rectangle((180, 24, 520, 84), 30, fill="#3F3A37"); d.text((350, 54), "GODOWN", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    for k in range(6):
        d.rounded_rectangle((60 + k * 100, 120, 140 + k * 100, 200), 8, fill="#C8A878", outline="#3A2C24", width=3)
    d.text((350, 250), "Purana stock: ₹50,000", font=F(52), fill="#D8423A", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 380, 2)

def discount_card(img, t, t0):
    c = D.panel(900, 700); d = ImageDraw.Draw(c)
    d.rounded_rectangle((60, 40, 840, 200), 26, fill="#FBE3DC")
    d.text((450, 120), "DISCOUNT", font=F(90), fill="#9A8B7C", anchor="mm")
    if t >= t0 + 0.6:
        d.line((90, 70, 810, 170), fill="#D8423A", width=14); d.line((90, 170, 810, 70), fill="#D8423A", width=14)
    if t >= 60.16:
        d.text((450, 270), "Har mahine: naya rang, wahi mor", font=F(44, "Semi"), fill="#3A2C24", anchor="mm")
        for k, (m, col) in enumerate([("Jan", "#3E7A72"), ("Feb", "#B5477A"), ("Mar", "#E9A23B")]):
            if t < 60.4 + k * 0.5: continue
            x = 180 + k * 270
            d.rounded_rectangle((x - 100, 330, x + 100, 640), 20, fill=col, outline="#3A2C24", width=4)
            peacock(d, x, 470, 1.3); d.text((x, 600), m, font=F(44), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 640)

def cows(img, t, t0):
    d = ImageDraw.Draw(img)
    rng = __import__("random").Random(4)
    pts = []
    for r in range(6):
        for q in range(5):
            x = 120 + q * 205 + (r % 2) * 60 + rng.uniform(-14, 14); y = 860 + r * 118 + rng.uniform(-10, 10)
            pts.append((x, y))
    special = 17
    for k, (x, y) in enumerate(pts):
        if t < t0 + k * 0.03: continue
        sp = k == special and t >= 79.3
        x += 6 * math.sin(t * 0.8 + k); y += 2 * math.sin(t * 1.7 + k * 1.3)
        col = "#8E7CC3" if sp else rng.choice(["#A67C52", "#8E6B4E", "#B98A5E"])
        sc = 1.6 + (0.45 + 0.06 * math.sin(t * 6) if sp else 0)
        bw, bh = 46 * sc, 26 * sc
        for lx in (-28, -12, 12, 28): d.line((x + lx * sc, y + 10 * sc, x + lx * sc, y + 34 * sc), fill="#4A3A30", width=max(3, int(5 * sc)))
        d.ellipse((x - bw, y - bh, x + bw, y + bh), fill=col, outline="#3A2C24", width=3)
        hb = 8 * sc * max(0.0, math.sin(t * 2.2 + k * 0.9))  # grazing head bob
        d.ellipse((x + 30 * sc, y - 36 * sc + hb, x + 62 * sc, y - 6 * sc + hb), fill=col, outline="#3A2C24", width=3)
        d.line((x + 40 * sc, y - 34 * sc + hb, x + 36 * sc, y - 46 * sc + hb), fill="#F4E3C8", width=max(2, int(4 * sc)))
        d.line((x + 54 * sc, y - 34 * sc + hb, x + 58 * sc, y - 46 * sc + hb), fill="#F4E3C8", width=max(2, int(4 * sc)))
        d.ellipse((x + 48 * sc, y - 26 * sc + hb, x + 54 * sc, y - 20 * sc + hb), fill="#3A2C24")
        d.line((x - bw, y - 4 * sc, x - bw - 14 * sc, y + (10 + 6 * math.sin(t * 4 + k)) * sc), fill="#3A2C24", width=max(2, int(3 * sc)))
        d.ellipse((x - 14 * sc, y - 10 * sc, x + 6 * sc, y + 6 * sc), fill="#FFFFFF" if not sp else "#F4E3F8")
    if t >= 79.3:
        x, y = pts[special]
        r = 150 + 10 * math.sin(t * 5)
        d.ellipse((x - r, y - r, x + r, y + r), outline="#FFD54A", width=10)

# ------------------------------------------------------------------ scenes
def s_open(t):
    img = S_ROOM().copy()
    put(img, "simran", 1.05, 600, 1420, t, "hold" if t < 2.3 else "show", "happy", 0.5, rprop="kurta" if t >= 2.3 else "")
    img.alpha_composite(S_FG())
    put(img, "cust2", 1.45, 180, 2090, t, back=True, seed=0.2)
    return img

def s_simran_cu(t):
    img = S_BLUR().copy()
    put(img, "simran", 1.5, 540, 1930, t, "explain" if t < 8.5 else "facepalm", "happy" if t < 8.5 else "tired", 0.5)
    img.alpha_composite(S_FG_LOW())
    return img

def s_formula(t):
    img = PLAIN().copy(); formula(img, t, 11.12)
    put(img, "simran", 0.62, 540, 1620, t, "point", "smug", 0.5)
    return img

def s_timeline(t):
    img = PLAIN().copy(); timeline(img, t, 15.98)
    put(img, "simran", 0.62, 540, 1620, t, "shrug" if t > 18.3 else "rest", "worried", 0.5)
    return img

def s_same(t):
    img = PLAIN2().copy(); same_ten(img, t, 19.76)
    return img

def s_leave(t):
    img = S_ROOM().copy()
    put(img, "simran", 1.0, 620, 1420, t, "show", "worried" if t > 26 else "neutral", 0.5, rprop="kurta")
    img.alpha_composite(S_FG())
    x = 200 if t < 26.0 else 200 - 700 * ease((t - 26.0) / 2.2)
    put(img, "cust6", 1.45, x, 2090, t, back=True, seed=0.7)
    return img

def s_godown(t):
    img = S_EVE().copy()
    put(img, "simran", 1.0, 560, 1420, t, "facepalm" if t > 32 else "rest", "sad", 0.5)
    img.alpha_composite(S_FG_SALE())
    return img

def s_anjali_front(t):
    img = A_FRONT().copy()
    put(img, "anjali", 0.92, 540, 1440, t, "wave", "happy", 0.9)
    img.alpha_composite(A_FRAME())
    return img

def s_anjali_kurta(t):
    img = A_ROOM().copy()
    put(img, "anjali", 1.0, 760, 1420, t, "show", "happy", 0.9, rprop="kurta")
    img.alpha_composite(A_FG())
    return img

def s_recognize(t):
    img = A_FRONT().copy(); img.alpha_composite(A_FRAME())
    img = img.filter(ImageFilter.GaussianBlur(5))
    put(img, "cust1", 1.2, 280, 1900, t, "point", "happy", 0.3)
    put(img, "cust7", 1.2, 790, 1900, t, "rest", "happy", 1.4)
    d = ImageDraw.Draw(img); peacock(d, 790 + 10, 1350 + 4 * math.sin(t * 2.2 + 1.4), 1.6)
    return img

def s_queue(t):
    img = A_ROOM().copy()
    put(img, "anjali", 1.0, 560, 1420, t, "show", "happy", 0.9, rprop="kurta")
    img.alpha_composite(A_FG())
    for k, (nm, x) in enumerate([("cust2", 150), ("cust6", 520), ("cust3", 900)]):
        put(img, nm, 1.3, x, 2120, t, back=True, seed=k)
    return img

def s_discount(t):
    img = PLAIN2().copy(); discount_card(img, t, 57.76)
    return img

def s_ask(t):
    img = A_ROOM().copy()
    put(img, "anjali", 1.0, 620, 1420, t, "counter", "happy", 0.9)
    img.alpha_composite(A_FG())
    put(img, "simran", 1.45, 190, 2090, t, back=True, seed=0.5)
    return img

def s_anjali_cu(t):
    img = A_BLUR().copy()
    put(img, "anjali", 1.5, 540, 1930, t, "explain" if t > 68.9 else "rest", "happy" if t < 71.2 else "smug", 0.9)
    img.alpha_composite(A_FG_LOW())
    if t >= 68.92: D.big_text(img, t, 69.0, "TREND SABKE PAAS,", 300, 92, "#FFFFFF")
    if t >= 71.24: D.big_text(img, t, 71.3, "MOR SIRF MERE PAAS!", 430, 96, "#FFD54A")
    return img

def s_cows(t):
    img = FIELD().copy()
    cows(img, t, 73.5)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 82.04, "PURPLE COW", "Alag bano", "Seth Godin",
                [("Bheed mein copy mat bano.", "Medium"), ("Kuch aisa banao jo yaad rahe.", "Medium"), ("", ""),
                 ("Log rukein, dekhein,", "Bold"), ("aur doosron ko bataayein.", "Bold")], c1="#7E78C8", c2="#3E7A72")
    return img

def s_comment(t):
    img = A_FRONT("morning").copy(); img.alpha_composite(A_FRAME())
    for k, (nm, x) in enumerate([("simran", 200), ("anjali", 540), ("cust7", 880)]):
        put(img, nm, 0.9, x, 1940, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 86.4, y=640)
    return img

SHOTS = [(0.0, s_open, 1.0, 1.1, 560, 600, 900, 880), (4.5, s_simran_cu, 1.08, 1.0, 540, 540, 820, 860),
         (11.05, s_formula, 1.0, 1.04, 540, 540, 960, 930), (15.9, s_timeline, 1.0, 1.04, 540, 540, 960, 930),
         (19.7, s_same, 1.0, 1.05, 540, 540, 960, 940), (23.6, s_leave, 1.0, 1.08, 600, 560, 900, 900),
         (28.66, s_godown, 1.06, 1.0, 560, 540, 900, 940), (34.97, s_anjali_front, 1.12, 1.0, 540, 540, 1000, 960),
         (38.22, s_anjali_kurta, 1.0, 1.06, 600, 640, 900, 880), (45.6, s_recognize, 1.06, 1.0, 540, 540, 1000, 960),
         (50.02, s_queue, 1.0, 1.08, 560, 560, 900, 880), (57.7, s_discount, 1.0, 1.04, 540, 540, 960, 930),
         (63.38, s_ask, 1.0, 1.08, 580, 620, 900, 900), (67.46, s_anjali_cu, 1.1, 1.0, 540, 540, 800, 860),
         (73.38, s_cows, 1.0, 1.06, 540, 540, 960, 1000), (81.98, s_book, 1.0, 1.0, 540, 540, 960, 960),
         (86.24, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.15, 14.6, 18.24, 22.0, 31.0, 42.96, 54.48, 58.4, 71.24, 79.31]

def overlays(img, t):
    if t < 4.5:
        bubble(img, t, 0.2, "Yeh wahi dress hai na?", 400, 300, "#FFFFFF", tail="left")
        if t >= 2.4: trend_phone(img, t, 2.5, 260, 760)
    if 4.5 <= t < 11.05:
        D.label(img, "SIMRAN", t, 4.6, y=380)
        for k in range(3):
            ts = 5.9 + k * 0.9
            if t >= ts:
                c = D.panel(250, 90, 22, ["#FCE4EC", "#E8F0FA", "#FFF1C9"][k]); d = ImageDraw.Draw(c)
                d.text((125, 46), f"Hafta {k + 1}: NAYA!", font=F(30), fill="#3A2C24", anchor="mm")
                D.paste_pop(img, c, t, ts, 170 + k * 370 if k != 1 else 540, 520 + (k % 2) * 90, -3 + 3 * k)
        if t >= 8.6: D.icon(img, "sweat", 820, 600, t, 8.6, 1.3)
    if 23.6 <= t < 28.66:
        bubble(img, t, 24.8, "Kitne ka hai?", 330, 330, "#FFFFFF", tail="left")
        if t >= 26.0: D.stamp(img, t, 26.1, "SAAMNE SASTA HAI!", 520, 2.3, size=58, col="#FFFFFF", bgc="#3F3A37")
    if 28.66 <= t < 34.97:
        stock_card(img, t, 28.8)
        if t >= 33.36: D.stamp(img, t, 33.4, "SIRF DISCOUNT…", 760, 1.5, size=60, col="#FFFFFF", bgc="#D8423A")
    if 34.97 <= t < 38.22:
        D.name_tag(img, t, 36.0, "Anjali", 540, 700, "#3E7A72")
    if 38.22 <= t < 45.6:
        if t >= 38.3 and t < 40.4: D.label(img, "TREND NAHI…", t, 38.3, y=300)
        if t >= 40.4: kurta_card(img, t, 40.4, "#3E7A72", 360, 760, "Haath ki block printing", 0.9)
        if t >= 43.0: D.sparkle(img, t, [(330, 500), (420, 470)], 26)
        if t >= 44.88: D.stamp(img, t, 44.9, "HAR KURTE PE MOR", 1150, 0.7, x=380, size=46, col="#FFFFFF", bgc="#3F6FD0")
    if 45.6 <= t < 50.02:
        if t >= 47.63: bubble(img, t, 47.7, "Yeh toh Anjali waala kurta hai!", 540, 420, "#FFFFFF", tail="left")
    if 50.02 <= t < 57.7:
        if t >= 51.8: D.label(img, "SHAADI • OFFICE • TYOHAAR", t, 51.8, y=300)
        if t >= 54.48:
            c = D.panel(420, 160, 26); d = ImageDraw.Draw(c); d.text((210, 52), "Daam", font=F(40, "Semi"), fill="#6A5A4E", anchor="mm"); d.text((210, 112), "2x", font=F(76), fill="#2E8B57", anchor="mm")
            D.paste_pop(img, c, t, 54.48, 270, 560, -3)
        if t >= 56.16:
            c = D.panel(420, 160, 26, "#FFF8E8"); d = ImageDraw.Draw(c); d.text((210, 52), "Phir bhi", font=F(40, "Semi"), fill="#6A5A4E", anchor="mm"); d.text((210, 112), "WAITING LIST", font=F(54), fill="#B5452E", anchor="mm")
            D.paste_pop(img, c, t, 56.16, 810, 600, 3)
    if 63.38 <= t < 67.46 and t >= 65.24:
        bubble(img, t, 65.3, "Trend follow kyun nahi karti?", 520, 330, "#E8F0FA", tail="left")
    if 73.38 <= t < 81.98:
        if t < 77.1:
            c = D.panel(620, 150, 26, "#FFFFFF"); d = ImageDraw.Draw(c)
            d.text((310, 52), "PURPLE COW", font=F(56), fill="#7E78C8", anchor="mm"); d.text((310, 112), "Seth Godin", font=F(36, "Medium"), fill="#6A5A4E", anchor="mm")
            D.paste_pop(img, c, t, 75.6, 540, 400, -2)
        elif t < 79.3: D.label(img, "100 BHOORI GAAYEIN…", t, 77.2, y=380)
        else: D.label(img, "…AUR EK BAINGANI!", t, 79.3, y=380)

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

SFX_POPS = [0.2, 2.5, 5.9, 6.8, 7.7, 13.28, 14.6, 16.0, 17.3, 18.24, 19.9, 22.0, 24.8, 26.1, 28.8, 33.4, 36.0, 40.4, 44.9, 47.7, 54.48,
            56.16, 58.4, 60.4, 60.9, 61.4, 65.3, 69.0, 71.3, 79.31, 86.4]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
