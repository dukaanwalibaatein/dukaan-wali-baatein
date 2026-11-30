"""Episode 4 (v2 style): Kirana udhaar, ₹40,000 stuck in the khaata. Profit First (Mike Michalowicz).
Audio: NO background music, SFX at 50% (owner request)."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble, tick, clock_card = E3.bubble, E3.tick, E3.clock_card

TOTAL = 98.6
P = [(0.13, 1.68, "\"Lalit bhai, likh lo na…"), (1.84, 3.32, "mahine ke end mein de dunga!\""), (3.60, 5.88, "Har roz koi na koi yahi bolta…"),
     (6.88, 9.68, "aur Lalit bhai khaata khol ke likh dete."), (9.76, 13.28, "Lalit bhai ki kirana dukaan mohalle mein sabse badi thi."),
     (13.36, 15.68, "Sale achhi, bheed achhi…"), (15.80, 18.28, "par galle mein paisa kabhi nahi hota."), (19.00, 20.24, "Supplier ka bill aata,"),
     (20.28, 21.84, "toh khud udhaar maangna padta."), (22.61, 24.96, "Ek din beta Bittu ne khaata uthaaya…"), (25.04, 26.40, "aur jodne baitha."),
     (26.48, 28.56, "₹40,000!"), (28.64, 30.48, "Mohalle ke paas phanse hue…"), (30.52, 32.40, "kuch toh 6 mahine purane."),
     (32.72, 33.76, "Lalit bhai bole…"), (34.00, 36.00, "\"Arre, apne hi log hain."), (36.08, 37.76, "Maangunga toh bura maanenge.\""),
     (38.08, 39.04, "Bittu ne kaha…"), (39.28, 41.92, "\"Papa, maangna bura nahi hai."), (42.00, 43.60, "Bina niyam ke dena bura hai.\""),
     (44.16, 46.08, "Bittu ne 3 niyam banaaye."), (46.16, 46.96, "Pehla…"), (47.04, 48.48, "har ghar ki udhaar limit,"), (48.56, 50.00, "sirf ₹2,000."),
     (50.08, 50.96, "Doosra…"), (51.04, 54.24, "har mahine ki 5 tareekh tak hisaab saaf."), (54.28, 55.20, "Teesra…"),
     (55.24, 57.04, "tareekh se 1 din pehle,"), (57.20, 59.44, "ek pyaara sa WhatsApp reminder."), (59.51, 60.72, "\"Namaste aunty!"),
     (60.80, 63.28, "Is mahine ka hisaab: ₹1,200."), (63.32, 65.76, "Kal tak bhej dijiyega. Dhanyavaad!\""),
     (65.84, 68.40, "Aur ek niyam Lalit bhai ke liye…"), (68.48, 71.92, "roz shaam, galle se sabse pehle 10%,"), (71.96, 73.13, "alag gullak mein."),
     (73.20, 77.04, "3 mahine mein ₹40,000 mein se ₹30,000 wapas aa gaye."), (77.08, 79.92, "Aur gullak mein ₹15,000 alag jud gaye!"),
     (80.00, 82.32, "Yahi baat Mike Michalowicz ki kitaab,"), (82.52, 84.24, "Profit First kehti hai…"), (84.32, 86.72, "sale kitni hui, yeh mat dekho."),
     (86.80, 88.48, "Haath mein kitna bacha,"), (88.52, 90.16, "wahi asli kamaai hai."), (90.20, 92.00, "Pehle apna hissa nikaalo…"),
     (92.04, 93.44, "phir baaki kharcha."), (93.71, 94.56, "Comment kijiye…"), (94.60, 97.12, "kya aapne bhi kabhi aisa kuch try kiya hai?")]
D.set_captions(P, ["₹40,000", "₹30,000", "₹15,000", "₹2,000", "₹1,200", "10%", "Lalit bhai", "Bittu", "WhatsApp", "6 mahine", "5 tareekh",
                   "3 niyam", "gullak", "Mike Michalowicz", "Profit First", "asli kamaai", "udhaar"])
TALK = [("lalit", 34.0, 37.76), ("bittu", 39.28, 43.6)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
ROOM = lambda: cache("room", lambda: W2.room("LALIT KIRANA", "#7EA6D8", "kirana", seed=7, back_items="frames"))
BLUR = lambda: cache("blur", lambda: ROOM().filter(ImageFilter.GaussianBlur(7)))
EVE = lambda: cache("eve", lambda: W2.room("LALIT KIRANA", "#7EA6D8", "kirana", seed=7, mode="evening"))
CNT = lambda: cache("cnt", lambda: W2.kirana_fg(1300))
CNT_E = lambda: cache("cnte", lambda: W2.kirana_fg(1300, busy=False))
CNT_LOW = lambda: cache("cntl", lambda: W2.kirana_fg(1600, busy=False))
SACKS = lambda: cache("sacks", lambda: W2.sacks_fg(1700))
FRONT = lambda m="day": cache("fr" + m, lambda: W2.storefront_bg("LALIT KIRANA STORE", "#7EA6D8", "Atta • Dal • Chawal • Masale", stock="kirana",
                                                                 mode=m, seed=7, left_neighbor=("CHAI", "#D9774B"), right_neighbor=("DAWA", "#8DB27C")))
FRAME = lambda: cache("frame", lambda: W2.facade_frame(("#7EA6D8", "#FBF6EC"), garland=False))
PLAIN = lambda: cache("plain", lambda: W2.plain())
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#E6EEF2", "#D6E2E8"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
LEDGER = [("Sharma ji", "₹4,200"), ("Verma aunty", "₹6,800"), ("Gupta ji", "₹3,500"), ("Kapoor family", "₹9,100"),
          ("Hostel boys", "₹7,400"), ("Iyer sir", "₹2,900"), ("Mehra ji", "₹6,100")]
def ledger(img, t, t0, cx, cy, n_show=None, total_t=None, scale=1.0):
    c = D.panel(760, 760, 24, "#FFF8E8"); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, 760, 90), fill="#C8323A"); d.rounded_rectangle((0, 0, 760, 60), 24, fill="#C8323A")
    d.text((380, 48), "UDHAAR KHAATA", font=F(48), fill="#FFFFFF", anchor="mm")
    for k in range(12): d.line((40, 150 + k * 52, 720, 150 + k * 52), fill="#E2D2B8", width=2)
    d.line((90, 100, 90, 740), fill="#E59AA8", width=3)
    for k, (nm, amt) in enumerate(LEDGER):
        if n_show is not None and k >= n_show: break
        if t < t0 + 0.2 + k * 0.25: break
        y = 140 + k * 70
        d.text((110, y), nm, font=F(42, "Medium"), fill="#2B3A6B", anchor="lm"); d.text((700, y), amt, font=F(44), fill="#D8423A", anchor="rm")
    if total_t is not None and t >= total_t:
        d.line((110, 650, 700, 650), fill="#3A2C24", width=5)
        d.text((110, 700), "TOTAL", font=F(50), fill="#3A2C24", anchor="lm"); d.text((700, 700), "₹40,000", font=F(66), fill="#D8423A", anchor="rm")
    if scale != 1: c = c.resize((int(c.width * scale), int(c.height * scale)))
    D.paste_pop(img, c, t, t0, cx, cy, -2)

def galla(img, t, t0, cx, cy):
    c = D.panel(520, 300); d = ImageDraw.Draw(c)
    d.text((260, 50), "GALLA", font=F(46), fill="#3A2C24", anchor="mm")
    d.rounded_rectangle((60, 100, 460, 260), 16, fill="#8E5F3C", outline="#3A2C24", width=5)
    for k in range(4): d.rounded_rectangle((80 + k * 96, 120, 160 + k * 96, 240), 8, fill="#6B4630", outline="#3A2C24", width=3)
    d.text((260, 180), "₹0", font=F(84), fill="#FFD54A", anchor="mm", stroke_width=6, stroke_fill="#3A2C24")
    fx = 380 + 40 * math.sin(t * 6); fy = 90 + 16 * math.sin(t * 9)  # a fly
    d.ellipse((fx - 8, fy - 6, fx + 8, fy + 6), fill="#3A2C24"); d.ellipse((fx - 14, fy - 16, fx, fy - 4), fill="#CFE3EA"); d.ellipse((fx, fy - 16, fx + 14, fy - 4), fill="#CFE3EA")
    D.paste_pop(img, c, t, t0, cx, cy, 2)

def rule_card(img, t, t0, y, num, title, val, col):
    c = D.panel(900, 200, 28); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 180, 200), 28, fill=col); d.text((90, 100), num, font=F(96), fill="#FFFFFF", anchor="mm")
    d.text((220, 62), title, font=F(44, "Semi"), fill="#6A5A4E", anchor="lm"); d.text((220, 140), val, font=F(60), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, -1.5 if num == "2" else 1.2)

def reminder_phone(img, t, t0):
    a = pop(t, t0, 0.4)
    if a <= 0: return
    c = Image.new("RGBA", (560, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 559, 899), 64, fill="#26262E", outline="#2B211C", width=6)
    d.rounded_rectangle((22, 60, 537, 840), 36, fill="#EFE6DA")
    d.rectangle((22, 60, 537, 160), fill="#2E7D4F"); d.rounded_rectangle((22, 60, 537, 100), 36, fill="#2E7D4F")
    d.ellipse((44, 82, 104, 142), fill="#7EA6D8", outline="#FFFFFF", width=3)
    d.text((124, 112), "Lalit Kirana Store", font=F(36), fill="#FFFFFF", anchor="lm")
    if t >= t0 + 0.2:
        d.rounded_rectangle((44, 200, 500, 520), 24, fill="#FFFFFF", outline="#D5C8B8", width=2)
        lines = [("Namaste aunty! 🙏", "#3A2C24", t0 + 0.2), ("Is mahine ka hisaab:", "#3A2C24", 60.8), ("₹1,200", "#2E7D4F", 62.2),
                 ("Kal tak bhej dijiyega.", "#3A2C24", 63.32), ("Dhanyavaad!", "#3A2C24", 64.76)]
        for k, (txt, col, ts) in enumerate(lines):
            if t >= ts:
                txt = txt.replace(" 🙏", "")
                d.text((70, 250 + k * 56), txt, font=F(52 if txt.startswith("₹") else 38, "Semi"), fill=col, anchor="lm")
    if t >= 65.9:
        d.rounded_rectangle((150, 560, 515, 680), 24, fill="#DCF8C6", outline="#BFD9A8", width=2)
        d.text((176, 600), "Haan beta, kal", font=F(38, "Semi"), fill="#3A2C24", anchor="lm"); d.text((176, 648), "bhej dungi!", font=F(38, "Semi"), fill="#3A2C24", anchor="lm")
    s = max(0.05, a); c = c.resize((int(c.width * s), int(c.height * s))).rotate(-3, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c, (int(360 - c.width / 2), int(820 - c.height / 2)))

def gullak(img, t, t0, cx, cy, amount=None):
    d = ImageDraw.Draw(img)
    a = pop(t, t0, 0.35)
    if a <= 0: return
    r = 130 * a
    d.ellipse((cx - r, cy - r * 0.95, cx + r, cy + r * 0.95), fill="#C8693B", outline="#3A2C24", width=6)
    d.rounded_rectangle((cx - 40 * a, cy + r * 0.8, cx + 40 * a, cy + r * 1.05), 8, fill="#A9542C", outline="#3A2C24", width=4)
    d.ellipse((cx - 50 * a, cy - r * 1.05, cx + 50 * a, cy - r * 0.8), fill="#D9804E", outline="#3A2C24", width=4)
    d.rounded_rectangle((cx - 30 * a, cy - r * 0.98, cx + 30 * a, cy - r * 0.9), 4, fill="#3A2C24")
    d.arc((cx - r * 0.7, cy - r * 0.6, cx + r * 0.2, cy + r * 0.3), 200, 260, fill="#F2A87A", width=8)
    for k in range(4):  # coins dropping in
        p = ((t - t0) * 1.2 + k / 4) % 1.0
        y = cy - r * 2.2 + p * r * 1.3
        if p < 0.95: d.ellipse((cx - 22, y - 22, cx + 22, y + 22), fill="#F2C230", outline="#B5651D", width=4); d.text((cx, y), "₹", font=F(30), fill="#B5651D", anchor="mm")
    if amount: d.text((cx, cy + 10), amount, font=F(54), fill="#FFFFFF", anchor="mm", stroke_width=5, stroke_fill="#3A2C24")

def result(img, t, t0):
    c = D.panel(900, 600); d = ImageDraw.Draw(c)
    d.rounded_rectangle((280, 30, 620, 92), 31, fill="#3F3A37"); d.text((450, 62), "3 MAHINE BAAD", font=F(40, "Semi"), fill="#FFC83D", anchor="mm")
    d.text((70, 160), "Udhaar baaki", font=F(44, "Semi"), fill="#4A3A30", anchor="lm")
    p = ease((t - 75.0) / 1.6)
    w = 760 * (1 - 0.75 * p)
    d.rounded_rectangle((70, 200, 70 + w, 270), 16, fill="#D8423A")
    d.text((80 + w, 235), "₹" + format(int(40000 - 30000 * p), ","), font=F(50), fill="#D8423A", anchor="lm")
    if t >= 75.6:
        d.text((70, 330), "₹30,000 wapas aaye", font=F(56), fill="#2E7D4F", anchor="lm"); tick(d, 640, 330, 26)
    if t >= 77.28:
        d.line((70, 400, 830, 400), fill="#E2D6C6", width=3)
        d.text((70, 470), "Gullak mein", font=F(52, "Semi"), fill="#4A3A30", anchor="lm"); d.text((830, 470), "+₹15,000", font=F(72), fill="#C8693B", anchor="rm")
    D.paste_pop(img, c, t, t0, 540, 600)

# ------------------------------------------------------------------ scenes
def s_ots_cust(t):
    img = ROOM().copy()
    put(img, "lalit", 1.05, 560, 1420, t, "write", "happy", 0.2, rprop="pen")
    img.alpha_composite(CNT())
    put(img, "cust1", 1.45, 190, 2090, t, back=True, seed=0.3)
    return img

def s_cu_lalit(t):
    img = BLUR().copy()
    put(img, "lalit", 1.55, 640, 1920, t, "write", "neutral" if t < 6.8 else "happy", 0.2, rprop="pen")
    img.alpha_composite(CNT_LOW())
    return img

def s_front(t):
    img = FRONT().copy()
    put(img, "lalit", 0.92, 540, 1440, t, "wave" if t < 15.7 else "shrug", "happy" if t < 15.7 else "worried", 0.2)
    img.alpha_composite(FRAME())
    put(img, "cust2", 1.0, 180, 2060, t, back=True, seed=0.5); put(img, "cust3", 1.0, 900, 2080, t, back=True, seed=1.1)
    return img

def s_supplier(t):
    img = BLUR().copy()
    put(img, "lalit", 1.5, 640, 1940, t, "phone", "worried", 0.2, rprop="phone")
    img.alpha_composite(CNT_LOW())
    return img

def s_bittu(t):
    img = ROOM().copy()
    put(img, "bittu", 1.0, 600, 1420, t, "hold" if t < 25.0 else "write", "neutral" if t < 25.0 else "worried", 1.0, rprop="khata" if t < 25.0 else "pen")
    img.alpha_composite(CNT_E())
    put(img, "lalit", 1.45, 180, 2090, t, back=True, seed=0.2)
    return img

def s_total(t):
    img = PLAIN().copy()
    ledger(img, t, 26.48, 540, 720, total_t=27.6)
    put(img, "bittu", 0.6, 840, 1600, t, "facepalm" if t > 30.5 else "rest", "shock", 1.0)
    return img

def s_cu_lalit_talk(t):
    img = BLUR().copy()
    put(img, "lalit", 1.5, 540, 1920, t, "shrug" if t > 33.9 else "rest", "worried", 0.2)
    img.alpha_composite(CNT_LOW())
    return img

def s_cu_bittu(t):
    img = BLUR().copy()
    put(img, "bittu", 1.5, 540, 1920, t, "explain" if t > 39.2 else "rest", "neutral" if t < 42 else "smug", 1.0)
    img.alpha_composite(CNT_LOW())
    if t >= 42.0:
        D.big_text(img, t, 42.0, "BINA NIYAM", 300, 110, "#FFFFFF")
        D.big_text(img, t, 42.9, "= NUKSAAN", 440, 130, "#FFD54A")
    return img

def s_rules(t):
    img = PLAIN2().copy()
    if t >= 46.16: rule_card(img, t, 46.16, 360, "1", "Udhaar limit", "₹2,000 / ghar", "#D9774B")
    if t >= 50.08: rule_card(img, t, 50.08, 600, "2", "Hisaab saaf", "Har 5 tareekh", "#7E78C8")
    if t >= 54.28: rule_card(img, t, 54.28, 840, "3", "Reminder", "1 din pehle", "#2E7D4F")
    if t >= 57.4: D.stamp(img, t, 57.5, "WHATSAPP PE!", 1040, 1.8, size=60, col="#FFFFFF", bgc="#2E7D4F")
    put(img, "bittu", 0.62, 540, 1590 if t >= 46 else 1590, t, "point" if t > 46 else "explain", "happy", 1.0)
    return img

def s_whatsapp(t):
    img = ROOM().filter(ImageFilter.GaussianBlur(8))
    img.alpha_composite(Image.new("RGBA", img.size, (30, 40, 30, 50)))
    put(img, "cust5", 1.05, 820, 1900, t, "phone" if t < 65.8 else "rest", "neutral" if t < 62 else "happy", 0.6, rprop="phone" if t < 65.8 else "")
    reminder_phone(img, t, 59.51)
    return img

def s_gullak(t):
    img = EVE().copy()
    put(img, "lalit", 1.0, 420, 1420, t, "show" if t > 68.4 else "counter", "neutral" if t < 70 else "happy", 0.2, rprop="money" if t > 68.4 else "")
    img.alpha_composite(CNT_E())
    gullak(img, t, 68.6, 820, 1150)
    return img

def s_result(t):
    img = PLAIN().copy()
    result(img, t, 73.2)
    put(img, "lalit", 0.62, 270, 1610, t, "cheer" if t > 75.6 else "rest", "happy", 0.2)
    put(img, "bittu", 0.62, 810, 1610, t, "cheer" if t > 77.3 else "rest", "happy", 1.0)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 80.0, "PROFIT", "FIRST", "Mike Michalowicz",
                [("Sale kitni hui, mat dekho.", "Medium"), ("Haath mein bacha = asli kamaai.", "Medium"), ("", ""),
                 ("Pehle apna hissa nikaalo,", "Bold"), ("phir baaki kharcha.", "Bold")])
    return img

def s_comment(t):
    img = FRONT("morning").copy()
    img.alpha_composite(FRAME())
    for k, (nm, x) in enumerate([("bittu", 200), ("lalit", 540), ("cust5", 880)]):
        put(img, nm, 0.9, x, 1990, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 93.8, y=640)
    return img

SHOTS = [(0.0, s_ots_cust, 1.0, 1.1, 520, 580, 900, 880), (3.5, s_cu_lalit, 1.08, 1.0, 600, 560, 820, 840),
         (9.7, s_front, 1.12, 1.0, 540, 540, 1000, 960), (18.9, s_supplier, 1.0, 1.08, 560, 600, 860, 840),
         (22.5, s_bittu, 1.0, 1.1, 580, 620, 900, 900), (26.44, s_total, 1.0, 1.04, 540, 540, 960, 930),
         (32.66, s_cu_lalit_talk, 1.0, 1.1, 540, 540, 840, 800), (38.0, s_cu_bittu, 1.1, 1.0, 540, 540, 800, 860),
         (44.1, s_rules, 1.0, 1.04, 540, 540, 960, 940), (59.45, s_whatsapp, 1.06, 1.0, 500, 540, 900, 960),
         (65.8, s_gullak, 1.0, 1.08, 560, 620, 900, 880), (73.15, s_result, 1.0, 1.0, 540, 540, 960, 960),
         (79.95, s_book, 1.0, 1.0, 540, 540, 960, 960), (93.65, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.15, 15.8, 26.48, 42.0, 48.56, 62.2, 71.1, 75.6, 77.28]

def overlays(img, t):
    if t < 3.5:
        bubble(img, t, 0.2, "Likh lo na, Lalit bhai!", 560, 300, "#FFFFFF", tail="left")
    if 3.5 <= t < 9.7:
        D.label(img, "LALIT BHAI", t, 3.6, y=380)
        if t >= 6.88: ledger(img, t, 6.9, 300, 760, n_show=4, scale=0.62)
    if 9.7 <= t < 18.9:
        D.name_tag(img, t, 10.0, "Lalit bhai", 540, 700, "#4E7FB8")
        if t >= 13.36 and t < 15.8:
            for k, (ts, txt) in enumerate([(13.36, "SALE ACHHI"), (14.44, "BHEED ACHHI")]):
                if t >= ts:
                    c = D.panel(470, 100, 26); d = ImageDraw.Draw(c); tick(d, 50, 50, 24); d.text((90, 52), txt, font=F(48), fill="#3A2C24", anchor="lm")
                    D.paste_pop(img, c, t, ts, 540, 300 + k * 130, -2 + 4 * k)
        if t >= 15.8: galla(img, t, 15.8, 540, 350)
    if 18.9 <= t < 22.5:
        c = D.panel(500, 230, 26); d = ImageDraw.Draw(c)
        d.rounded_rectangle((120, 22, 380, 76), 27, fill="#3F3A37"); d.text((250, 50), "SUPPLIER BILL", font=F(32, "Semi"), fill="#FFC83D", anchor="mm")
        d.text((250, 150), "₹25,000 DUE", font=F(60), fill="#D8423A", anchor="mm")
        D.paste_pop(img, c, t, 19.0, 300, 420, -3)
        if t >= 20.76: D.stamp(img, t, 20.8, "KHUD UDHAAR!", 640, 1.0, x=330, size=54, col="#FFFFFF", bgc="#D8423A")
    if 22.5 <= t < 26.44:
        D.name_tag(img, t, 23.4, "Bittu (beta)", 600, 640, "#3A827A")
        if t >= 25.04:
            for k in range(3):
                D.icon(img, "!" if k == 1 else "?", 330 + k * 190, 420 - (k % 2) * 40, t, 25.1 + k * 0.25, 0.8)
    if 26.44 <= t < 32.66 and t >= 30.52:
        D.stamp(img, t, 30.6, "6 MAHINE PURANE!", 1240, 1.8, size=58, col="#FFFFFF", bgc="#D8423A")
    if 32.66 <= t < 38.0:
        if t >= 34.0: bubble(img, t, 34.0, "Apne hi log hain…", 540, 330, "#FFF1C9", tail="left")
    if 65.8 <= t < 73.15:
        clock_card(img, t, 66.0, "ROZ SHAAM", 540, 300, "sabse pehle")
        if t >= 71.0: D.stamp(img, t, 71.1, "10% PEHLE!", 860, 2.0, x=820, size=64, col="#FFFFFF", bgc="#C8693B")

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

SFX_POPS = [0.2, 6.9, 10.0, 13.36, 14.44, 15.8, 19.0, 20.8, 23.4, 26.48, 27.6, 30.6, 34.0, 42.0, 42.9, 46.16, 50.08, 54.28, 57.5,
            59.6, 62.2, 65.9, 66.0, 68.6, 71.1, 75.6, 77.28, 93.8]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), music_gain=0.0, sfx_gain=0.5)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
