"""Episode 3 (v2 style): 40 dishes ka menu, phir bhi ghaata? Home tiffin service, Essentialism (Greg McKeown)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, char2 as C
from dwb import ease, pop, F

TOTAL = 96.6
P = [(0.07, 2.60, "\"Aunty, aaj paneer butter masala milega?"), (2.80, 4.28, "Aur mujhe aloo paratha…"), (4.32, 5.76, "aur inke liye chhole!\""),
     (5.84, 7.60, "Sunita aunty ke phone pe roz"), (7.68, 9.24, "aise hi order aate the…"), (10.0, 12.64, "aur woh har baar haan bol deti thi."),
     (12.72, 14.72, "Unki ghar se tiffin service thi."), (14.76, 15.92, "Aur menu mein…"), (16.0, 17.36, "40 dishes!"),
     (17.74, 20.08, "Subah 5 baje se kitchen mein…"), (20.16, 21.44, "har dabba alag,"), (21.52, 23.04, "har sabzi alag."),
     (23.08, 25.20, "Aadhi sabzi bach ke fenk di jaati,"), (25.28, 26.80, "gas ka bill badhta gaya,"), (26.88, 28.72, "aur dabbe der se pahunchte."),
     (28.80, 30.16, "Upar se complaint…"), (30.20, 32.32, "\"Aunty, dal thandi thi.\""), (32.40, 33.68, "30 customers…"),
     (33.76, 35.28, "aur mahine ke end mein bachte"), (35.52, 37.52, "sirf ₹8,000."), (37.66, 40.80, "Ek din beti Pinky ne orders ki copy kholi…"),
     (40.92, 42.80, "aur ek cheez notice ki."), (42.88, 45.28, "40 mein se sirf 5 dishes…"), (45.44, 47.36, "80% orders la rahi thi."),
     (47.43, 49.12, "Pinky ne menu kaat diya."), (49.20, 50.56, "Sirf 5 dishes…"), (50.76, 53.12, "plus har Wednesday ek special:"),
     (53.20, 54.48, "rajma chawal."), (54.60, 56.08, "Sabzi ek saath kati,"), (56.12, 58.00, "dabbe ek line mein pack hue,"),
     (58.16, 60.24, "aur 1 baje sharp delivery."), (60.32, 62.00, "Sunita aunty ghabraayi…"), (62.08, 63.44, "\"Itni kam dishes?"),
     (63.56, 64.80, "Log chale jaayenge!\""), (64.88, 66.24, "Pinky muskuraayi…"), (66.32, 68.48, "\"Maa, log variety nahi…"),
     (68.56, 70.24, "bharosa khareedte hain.\""), (70.31, 71.52, "Teen mahine baad…"), (71.56, 73.52, "30 se 80 customers!"),
     (73.60, 76.40, "Wednesday special ki toh waiting list lagne lagi."), (76.44, 77.28, "Aur aunty?"),
     (77.40, 80.40, "Ab shaam ko apna serial bhi aaram se dekhti hain."), (80.48, 82.56, "Yahi baat Greg McKeown ki kitaab,"),
     (82.68, 84.40, "Essentialism kehti hai…"), (84.56, 86.40, "sab kuch karne ki koshish mein,"), (86.48, 88.24, "kuch bhi achha nahi hota."),
     (88.32, 89.60, "Kam cheezein chuno…"), (89.64, 91.52, "par unhe behtareen banao."), (91.60, 92.72, "Comment kijiye…"),
     (92.80, 95.20, "kya aapne bhi kabhi aisa kuch try kiya hai?")]
D.set_captions(P, ["₹8,000", "40 dishes", "5 dishes", "80%", "30", "80 customers", "Sunita aunty", "Pinky", "Wednesday", "rajma chawal",
                   "1 baje", "bharosa", "variety", "Greg McKeown", "Essentialism", "behtareen", "5 baje", "complaint"])
TALK = [("sunita", 62.08, 64.8), ("pinky", 66.32, 70.24)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
KIT = lambda: cache("kit", lambda: W2.room("SUNITA KI RASOI", "#D9774B", "jars", seed=3, back_items="kitchen"))
KIT_BLUR = lambda: cache("kitb", lambda: KIT().filter(ImageFilter.GaussianBlur(7)))
KIT_EVE = lambda: cache("kite", lambda: W2.room("SUNITA KI RASOI", "#D9774B", "jars", seed=3, back_items="kitchen", mode="evening"))
KFG = lambda: cache("kfg", lambda: W2.kitchen_fg(1300))
KFG_EMPTY = lambda: cache("kfge", lambda: W2.kitchen_fg(1300, busy=False))
KFG_LOW = lambda: cache("kfgl", lambda: W2.kitchen_fg(1600, busy=False))
FRONT = lambda m="day": cache("fr" + m, lambda: W2.storefront_bg("SUNITA KI RASOI", "#D9774B", "Ghar ka khana • Tiffin service", stock="jars",
                                                                 mode=m, seed=4, left_neighbor=("DOODH", "#7EA6D8"), right_neighbor=("KIRANA", "#8DB27C")))
FRAME = lambda: cache("frame", lambda: W2.facade_frame(("#D9774B", "#FBF6EC"), garland=True))
PLAIN = lambda: cache("plain", lambda: W2.plain())
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#F3E6D6", "#EAD6C0"))
LIV = lambda: cache("liv", lambda: W2.living_room())
SOFA = lambda: cache("sofa", lambda: W2.sofa_fg(1500))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    im = C.render(name, scale, back=back, **a)
    img.alpha_composite(im, (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
DISHES = ["Dal Tadka", "Dal Makhani", "Rajma", "Chhole", "Kadhi", "Paneer Butter Masala", "Shahi Paneer", "Palak Paneer", "Matar Paneer",
          "Kadai Paneer", "Aloo Gobi", "Aloo Matar", "Bhindi", "Baingan Bharta", "Lauki", "Tinda", "Mix Veg", "Malai Kofta", "Dum Aloo",
          "Jeera Aloo", "Aloo Paratha", "Gobi Paratha", "Methi Thepla", "Poori Bhaji", "Pulao", "Jeera Rice", "Veg Biryani", "Khichdi",
          "Pav Bhaji", "Chole Bhature", "Idli", "Dosa", "Upma", "Poha", "Sambar", "Kheer", "Halwa", "Raita", "Salad", "Papad"]

def bubble(img, t, t0, text, cx, cy, col="#FFFFFF", tail="left"):
    f = F(46); tw = ImageDraw.Draw(img).textlength(text, font=f)
    w, h = int(tw + 70), 104
    c = Image.new("RGBA", (w + 30, h + 50), (0, 0, 0, 0)); D._shadowed(c, w, h, 30); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, h), 30, fill=col, outline="#3A2C24", width=4)
    tx = 50 if tail == "left" else w - 50
    d.polygon([(tx - 18, h - 3), (tx + 18, h - 3), (tx + (-26 if tail == "left" else 26), h + 34)], fill=col, outline="#3A2C24")
    d.line((tx - 16, h - 2, tx + 16, h - 2), fill=col, width=6)
    d.text((w / 2, h / 2 + 2), text, font=f, fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy)

def menu_card(img, t, t0, cx=540, cy=760, scale=1.0, cut_t=None):
    a = pop(t, t0, 0.4)
    if a <= 0: return
    w, h = 700, 900
    c = D.panel(w, h, 28, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((200, 26, 500, 96), 35, fill="#D9774B"); d.text((350, 62), "MENU", font=F(48), fill="#FFFFFF", anchor="mm")
    for k, nm in enumerate(DISHES):
        col, row = k // 20, k % 20
        x = 40 + col * 340; y = 130 + row * 37
        if cut_t is not None or t >= t0 + 0.15 + k * 0.02:
            d.text((x, y), f"{k + 1}. {nm}", font=F(27, "Medium"), fill="#4A3A30", anchor="lm")
    if cut_t is not None and t >= cut_t:
        p = ease((t - cut_t) / 0.35)
        d.line((40, 120, 40 + (w - 80) * p, 120 + (h - 160) * p), fill="#D8423A", width=18)
        if t >= cut_t + 0.25:
            p2 = ease((t - cut_t - 0.25) / 0.35)
            d.line((w - 40, 120, w - 40 - (w - 80) * p2, 120 + (h - 160) * p2), fill="#D8423A", width=18)
    if scale != 1.0: c = c.resize((int(c.width * scale), int(c.height * scale)))
    D.paste_pop(img, c, t, t0, cx, cy, -2)

def clock_card(img, t, t0, text, cx, cy, sub=None):
    c = D.panel(560, 190); d = ImageDraw.Draw(c)
    d.ellipse((30, 35, 150, 155), fill="#FFFFFF", outline="#3A2C24", width=6)
    ang = (t * 3) % (2 * math.pi)
    d.line((90, 95, 90 + 42 * math.sin(ang), 95 - 42 * math.cos(ang)), fill="#D8423A", width=6); d.line((90, 95, 90, 66), fill="#3A2C24", width=7)
    d.text((350, 80 if sub else 95), text, font=F(64), fill="#3A2C24", anchor="mm")
    if sub: d.text((350, 145), sub, font=F(34, "Medium"), fill="#8A7766", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, -2)

def problem_row(img, t, t0, y, kind, text, sub):
    c = D.panel(860, 190, 28); d = ImageDraw.Draw(c)
    d.rounded_rectangle((20, 20, 170, 170), 24, fill="#FBE3DC")
    if kind == "bin":
        d.polygon([(55, 70), (135, 70), (125, 155), (65, 155)], fill="#9AA3A8", outline="#3A2C24"); d.rectangle((48, 58, 142, 72), fill="#7E868C", outline="#3A2C24")
        for k, col in enumerate(["#8DB27C", "#D9453B", "#E9B44C"]): d.ellipse((62 + k * 22, 40 - k * 4, 86 + k * 22, 64 - k * 4), fill=col, outline="#3A2C24")
    elif kind == "gas":
        d.rounded_rectangle((62, 50, 128, 158), 20, fill="#D8423A", outline="#3A2C24", width=4); d.rectangle((82, 34, 108, 52), fill="#555", outline="#3A2C24")
        d.polygon([(150, 48), (166, 80), (156, 80), (156, 110), (144, 110), (144, 80), (134, 80)], fill="#D8423A")
    else:
        d.ellipse((40, 40, 150, 150), fill="#FFFFFF", outline="#3A2C24", width=6); d.line((95, 95, 95, 58), fill="#3A2C24", width=7)
        d.line((95, 95, 126, 110), fill="#D8423A", width=7)
    d.text((200, 70), text, font=F(56), fill="#3A2C24", anchor="lm"); d.text((202, 138), sub, font=F(36, "Medium"), fill="#D8423A", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, -1.5 if y % 2 else 1.5)

def phone_msg(img, t, t0):
    a = pop(t, t0, 0.4)
    if a <= 0: return
    c = Image.new("RGBA", (520, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 519, 859), 64, fill="#26262E", outline="#2B211C", width=6)
    d.rounded_rectangle((22, 60, 497, 800), 36, fill="#EFE6DA")
    d.rectangle((22, 60, 497, 160), fill="#3E7A72"); d.rounded_rectangle((22, 60, 497, 100), 36, fill="#3E7A72")
    d.ellipse((44, 82, 104, 142), fill="#C98E66", outline="#FFFFFF", width=3)
    d.text((124, 112), "Sharma ji (Tiffin)", font=F(36), fill="#FFFFFF", anchor="lm")
    msgs = [(t0 + 0.3, "Aunty, aaj phir", "late!"), (t0 + 0.9, "Dal thandi thi", "😠"), (t0 + 1.6, "Kal se cancel.", "")]
    y = 210
    for ts, l1, l2 in msgs:
        if t < ts: continue
        d.rounded_rectangle((44, y, 420, y + 120), 24, fill="#FFFFFF", outline="#D5C8B8", width=2)
        d.text((70, y + 40), l1, font=F(40, "Semi"), fill="#3A2C24", anchor="lm")
        if l2 and l2 != "😠": d.text((70, y + 88), l2, font=F(40, "Semi"), fill="#D8423A", anchor="lm")
        if l2 == "😠":
            d.ellipse((70, y + 66, 110, y + 106), fill="#F2A33A", outline="#3A2C24", width=3); d.line((80, y + 98, 100, y + 94), fill="#3A2C24", width=3)
            d.line((78, y + 78, 88, y + 82), fill="#3A2C24", width=3); d.line((102, y + 78, 92, y + 82), fill="#3A2C24", width=3)
        y += 150
    s = max(0.05, a); c = c.resize((int(c.width * s), int(c.height * s))).rotate(3, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(c, (int(330 - c.width / 2), int(780 - c.height / 2)))

def money_card(img, t, t0):
    c = D.panel(840, 520); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 28, 590, 90), 31, fill="#3F3A37"); d.text((420, 60), "MAHINE KA HISAAB", font=F(36, "Semi"), fill="#FFC83D", anchor="mm")
    rows = [("Customers", "30", "#2E7D4F", t0), ("Sabzi + gas", "bahut", "#D8423A", 33.8), ("Mehnat", "14 ghante/din", "#D8423A", 34.5)]
    for i, (a, b, col, ts) in enumerate(rows):
        if t >= ts:
            yy = 140 + i * 78
            d.text((90, yy), a, font=F(46, "Medium"), fill="#4A3A30", anchor="lm"); d.text((750, yy), b, font=F(50), fill=col, anchor="rm")
    if t >= 35.52:
        d.line((90, 384, 750, 384), fill="#3A2C24", width=5)
        d.text((90, 445), "Bacha", font=F(54), fill="#3A2C24", anchor="lm"); d.text((750, 445), "₹8,000", font=F(72), fill="#D8423A", anchor="rm")
    D.paste_pop(img, c, t, t0, 540, 640, -1.5)

def pareto(img, t, t0):
    c = D.panel(900, 900); d = ImageDraw.Draw(c)
    d.text((450, 66), "40 DISHES ka sach", font=F(56), fill="#3A2C24", anchor="mm")
    TOP = {0, 3, 5, 20, 4}
    for k in range(40):
        x = 70 + (k % 8) * 98; y = 130 + (k // 8) * 98
        hot = k in TOP and t >= t0 + 1.0
        dim = (not hot) and t >= t0 + 1.0
        col = "#D9774B" if hot else ("#E6DCCF" if dim else "#C9B9A6")
        d.rounded_rectangle((x, y, x + 82, y + 82), 16, fill=col, outline="#3A2C24", width=3)
        if hot: d.ellipse((x + 22, y + 22, x + 60, y + 60), fill="#FFE2A8", outline="#3A2C24", width=3)
    if t >= 45.44:
        p = ease((t - 45.44) / 0.8)
        d.text((70, 660), "5 dishes", font=F(44), fill="#D9774B", anchor="lm")
        d.rounded_rectangle((280, 636, 280 + 520 * 0.8 * p, 686), 14, fill="#D9774B")
        if p > 0.9: d.text((290 + 520 * 0.8 * p, 661), "80%", font=F(44), fill="#D9774B", anchor="lm")
        d.text((70, 770), "35 dishes", font=F(44), fill="#9A8B7C", anchor="lm")
        d.rounded_rectangle((280, 746, 280 + 520 * 0.2 * p, 796), 14, fill="#B9AFA4")
        if p > 0.9: d.text((290 + 520 * 0.2 * p, 771), "20%", font=F(44), fill="#9A8B7C", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, 700)

NEW_MENU = ["Dal Chawal", "Aloo Paratha", "Paneer Butter Masala", "Chhole", "Kadhi Chawal"]
def tick(d, x, y, r=22, col="#2E8B57"):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline="#3A2C24", width=3)
    d.line([(x - r * 0.45, y), (x - r * 0.1, y + r * 0.38), (x + r * 0.5, y - r * 0.38)], fill="#FFFFFF", width=6)

def new_menu(img, t, t0):
    c = D.panel(760, 820, 30, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((200, 26, 560, 98), 36, fill="#2E8B57"); d.text((380, 63), "NAYA MENU", font=F(48), fill="#FFFFFF", anchor="mm")
    for k, nm in enumerate(NEW_MENU):
        if t >= t0 + 0.2 + k * 0.22:
            y = 160 + k * 84; tick(d, 80, y); d.text((124, y), nm, font=F(50), fill="#3A2C24", anchor="lm")
    if t >= 50.76:
        a = ease((t - 50.76) / 0.3)
        d.rounded_rectangle((40, 600, 720, 790), 26, fill="#FFF1C9", outline="#E0A83A", width=7)
        d.text((380, 650), "★ HAR WEDNESDAY SPECIAL ★" if False else "HAR WEDNESDAY SPECIAL", font=F(40, "Semi"), fill="#B5651D", anchor="mm")
        if t >= 53.2: d.text((380, 726), "RAJMA CHAWAL", font=F(66), fill="#B5452E", anchor="mm")
        for sx in (70, 690):
            r = 18 * (0.6 + 0.4 * abs(math.sin(t * 4 + sx)))
            d.polygon([(sx, 650 - r), (sx + r * .3, 650 - r * .3), (sx + r, 650), (sx + r * .3, 650 + r * .3), (sx, 650 + r), (sx - r * .3, 650 + r * .3), (sx - r, 650), (sx - r * .3, 650 - r * .3)], fill="#F2C230")
    D.paste_pop(img, c, t, t0, 470, 640, 1.5)

def checklist(img, t):
    c = D.panel(860, 330); d = ImageDraw.Draw(c)
    for k, (ts, txt) in enumerate([(54.6, "Sabzi ek saath kati"), (56.12, "Dabbe ek line mein"), (58.16, "1 baje sharp delivery")]):
        if t >= ts:
            y = 70 + k * 96; tick(d, 70, y, 26); d.text((120, y), txt, font=F(54), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, 54.6, 540, 330, -1)

def tiffin_line(img, t):
    d = ImageDraw.Draw(img)
    for k in range(7):
        ts = 56.2 + k * 0.22
        if t < ts: continue
        a = max(0.25, pop(t, ts, 0.25)); x = 110 + k * 145; base = 1300
        for j in range(3):
            hh = 34 * a; y = base - (j + 1) * hh
            d.rounded_rectangle((x - 50 * a, y, x + 50 * a, y + hh - 3), 8, fill="#C9CED3", outline="#3A2C24", width=3)
        d.arc((x - 40 * a, base - 3 * 34 * a - 40 * a, x + 40 * a, base - 3 * 34 * a + 30 * a), 200, 340, fill="#8C949B", width=6)
        if t >= 58.16 + k * 0.12: tick(d, x + 40, base - 120, 18)

def growth(img, t, t0):
    c = D.panel(900, 640); d = ImageDraw.Draw(c)
    d.rounded_rectangle((280, 30, 620, 92), 31, fill="#3F3A37"); d.text((450, 62), "3 MAHINE BAAD", font=F(40, "Semi"), fill="#FFC83D", anchor="mm")
    for i, (lbl, val, col, ts) in enumerate([("Pehle", 30, "#B9AFA4", 70.5), ("Ab", 80, "#2E8B57", 71.56)]):
        if t < ts: continue
        x = 280 + i * 340; p = ease((t - ts) / 0.8); hgt = 4.6 * val * p
        d.rounded_rectangle((x - 90, 560 - hgt, x + 90, 560), 16, fill=col)
        d.text((x, 600), lbl, font=F(44), fill="#4A3A30", anchor="mm")
        if p > 0.85: d.text((x, 560 - hgt - 44), str(val), font=F(72), fill=col, anchor="mm")
    d.line((120, 562, 780, 562), fill="#3A2C24", width=5)
    D.paste_pop(img, c, t, t0, 540, 560)

def waitlist(img, t, t0):
    c = D.panel(760, 470, 26, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((300, -10, 460, 40), 14, fill="#8E6B4E")
    d.text((380, 80), "WEDNESDAY: WAITING LIST", font=F(42), fill="#B5452E", anchor="mm")
    names = ["Mehra ji", "Kapoor family", "Hostel Room 12", "Iyer sir", "Office (6 dabbe)"]
    for k, nm in enumerate(names):
        if t >= t0 + 0.2 + k * 0.22:
            y = 150 + k * 62; d.text((60, y), f"{k + 1}. {nm}", font=F(40, "Medium"), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, 1110, 2)

# ------------------------------------------------------------------ scenes
def s_phone(t):
    img = KIT().copy()
    put(img, "sunita", 1.05, 560, 1420, t, "phone", "neutral", 0.4, rprop="phone")
    img.alpha_composite(KFG())
    return img

def s_cu_sunita(t):
    img = KIT_BLUR().copy()
    mood = "worried" if t < 10.0 else "happy"
    put(img, "sunita", 1.6, 540, 1900, t, "phone", mood, 0.4, rprop="phone")
    img.alpha_composite(KFG_LOW())
    return img

def s_front(t):
    img = FRONT().copy()
    put(img, "sunita", 0.92, 540, 1440, t, "wave" if t < 14.7 else "show", "happy", 0.4, rprop="" if t < 14.7 else "tiffin")
    img.alpha_composite(FRAME())
    return img

def s_kitchen_busy(t):
    img = KIT().copy()
    x = 560 + 70 * math.sin((t - 17.7) * 1.6)
    put(img, "sunita", 1.05, x, 1420, t, "stir", "tired" if t > 20 else "worried", 0.4, rprop="ladle")
    img.alpha_composite(KFG())
    return img

def s_costs(t):
    img = PLAIN2().copy()
    problem_row(img, t, 23.08, 420, "bin", "Sabzi waste", "aadhi fenk di")
    problem_row(img, t, 25.28, 660, "gas", "Gas ka bill", "har mahine upar")
    problem_row(img, t, 26.88, 900, "clock", "Delivery late", "dabbe der se")
    put(img, "sunita", 0.62, 540, 1540, t, "facepalm" if t > 26.9 else "rest", "tired", 0.4)
    return img

def s_complaint(t):
    img = KIT_EVE().filter(ImageFilter.GaussianBlur(6))
    img.alpha_composite(Image.new("RGBA", img.size, (40, 20, 20, 70)))
    put(img, "sunita", 1.15, 780, 1960, t, "rest", "sad", 0.4)
    phone_msg(img, t, 29.0)
    return img

def s_money(t):
    img = PLAIN().copy()
    money_card(img, t, 32.4)
    put(img, "sunita", 0.75, 540, 1800, t, "rest", "tired", 0.4)
    if t > 35.6: D.icon(img, "sweat", 700, 1150, t, 35.6, 1.3)
    return img

def s_pinky(t):
    img = KIT().copy()
    put(img, "pinky", 1.0, 600, 1420, t, "hold" if t < 40.9 else "point", "neutral" if t < 40.9 else "happy", 1.2, lprop="", rprop="file" if t < 40.9 else "")
    img.alpha_composite(KFG_EMPTY())
    put(img, "sunita", 1.45, 190, 2090, t, back=True, seed=0.4)
    return img

def s_pareto(t):
    img = PLAIN2().copy()
    pareto(img, t, 42.88)
    put(img, "pinky", 0.6, 860, 1590, t, "point", "happy", 1.2)
    return img

def s_menu_cut(t):
    img = KIT_BLUR().copy()
    put(img, "pinky", 1.1, 830, 2060, t, "point" if t < 49.2 else "cheer" if 53.2 < t < 54.4 else "explain", "smug" if t < 49.2 else "happy", 1.2)
    if t < 49.2: menu_card(img, t, 47.43, 440, 660, 0.95, cut_t=48.24)
    else: new_menu(img, t, 49.2)
    return img

def s_assembly(t):
    img = KIT().copy()
    put(img, "sunita", 0.88, 330, 1360, t, "stir", "neutral", 0.4, rprop="ladle")
    put(img, "pinky", 0.85, 770, 1370, t, "show" if t < 58.1 else "cheer", "happy", 1.2, rprop="tiffin" if t < 58.1 else "")
    img.alpha_composite(KFG_EMPTY())
    tiffin_line(img, t)
    checklist(img, t)
    return img

def s_cu_sunita_worry(t):
    img = KIT_BLUR().copy()
    put(img, "sunita", 1.55, 540, 1920, t, "explain" if t > 62 else "think", "worried" if t < 63.5 else "shock", 0.4)
    img.alpha_composite(KFG_LOW())
    return img

def s_cu_pinky(t):
    img = KIT_BLUR().copy()
    put(img, "pinky", 1.5, 540, 1920, t, "explain" if t > 66.3 else "rest", "happy" if t < 66.3 else "smug" if t < 68.5 else "happy", 1.2)
    img.alpha_composite(KFG_LOW())
    if t >= 66.32: D.big_text(img, t, 66.4, "VARIETY NAHI,", 300, 104, "#FFFFFF")
    if t >= 68.56:
        D.big_text(img, t, 68.6, "BHAROSA!", 450, 150, "#FFD54A")
        D.sparkle(img, t, [(170, 450), (910, 430)], 30)
    return img

def s_growth(t):
    img = PLAIN().copy()
    growth(img, t, 70.31)
    if t >= 73.6: waitlist(img, t, 73.6)
    put(img, "sunita", 0.6, 250, 1860, t, "cheer" if t > 72.2 else "rest", "happy", 0.4)
    put(img, "pinky", 0.6, 830, 1860, t, "cheer" if t > 72.2 else "rest", "happy", 1.2)
    return img

def s_relax(t):
    img = LIV().copy()
    put(img, "sunita", 1.05, 330, 1720, t, "hold", "happy", 0.4, rprop="cup", look=6)
    img.alpha_composite(SOFA())
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 80.48, "ESSENTIALISM", "Less, but better", "Greg McKeown",
                [("Sab kuch karne ki koshish mein", "Medium"), ("kuch bhi achha nahi hota.", "Medium"), ("", ""),
                 ("Kam cheezein chuno,", "Bold"), ("unhe behtareen banao.", "Bold")])
    return img

def s_comment(t):
    img = FRONT("morning").copy()
    img.alpha_composite(FRAME())
    for k, (nm, x) in enumerate([("pinky", 200), ("sunita", 540), ("cust4", 880)]):
        put(img, nm, 0.9, x, 1990, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 91.7, y=640)
    return img

# (start, fn, z0, z1, x0, x1, y0, y1)
SHOTS = [(0.0, s_phone, 1.0, 1.1, 520, 580, 900, 880), (5.8, s_cu_sunita, 1.08, 1.0, 560, 520, 820, 840),
         (12.7, s_front, 1.12, 1.0, 540, 540, 1000, 960), (17.7, s_kitchen_busy, 1.0, 1.08, 480, 600, 900, 900),
         (23.0, s_costs, 1.0, 1.05, 540, 540, 900, 880), (28.8, s_complaint, 1.08, 1.0, 500, 540, 900, 960),
         (32.36, s_money, 1.0, 1.0, 540, 540, 960, 960), (37.6, s_pinky, 1.0, 1.1, 580, 620, 900, 900),
         (42.84, s_pareto, 1.0, 1.04, 540, 540, 960, 920), (47.4, s_menu_cut, 1.06, 1.0, 520, 540, 900, 960),
         (54.56, s_assembly, 1.0, 1.08, 520, 560, 920, 900), (60.28, s_cu_sunita_worry, 1.0, 1.1, 540, 540, 840, 800),
         (64.84, s_cu_pinky, 1.1, 1.0, 540, 540, 800, 860), (70.28, s_growth, 1.0, 1.0, 540, 540, 960, 960),
         (76.4, s_relax, 1.12, 1.0, 420, 540, 900, 960), (80.44, s_book, 1.0, 1.0, 540, 540, 960, 960),
         (91.56, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.12, 11.12, 16.0, 30.2, 35.52, 45.44, 48.24, 58.16, 68.56, 71.56]

def overlays(img, t):
    if t < 5.8:
        bubble(img, t, 0.3, "Paneer butter masala?", 380, 250, tail="left")
        if t >= 2.8: bubble(img, t, 2.9, "Aloo paratha!", 760, 380, "#E8F6E9", tail="right")
        if t >= 4.32: bubble(img, t, 4.4, "Aur chhole!", 250, 500, "#FFF1C9", tail="left")
    if 5.8 <= t < 12.7:
        D.label(img, "SUNITA AUNTY", t, 5.9, y=380)
        if t > 7.7: D.icon(img, "sweat", 800, 560, t, 7.7, 1.4)
        if t >= 11.12: D.stamp(img, t, 11.12, "HAAN JI, BANA DUNGI!", 1180, 1.6, size=64)
    if 12.7 <= t < 17.7:
        D.name_tag(img, t, 13.0, "Sunita aunty", 540, 700, "#D9774B")
        if t >= 14.76: menu_card(img, t, 14.76, 540, 900, 0.85)
        if t >= 16.0: D.stamp(img, t, 16.0, "40 DISHES!", 380, 1.7, size=80, col="#FFFFFF", bgc="#D8423A")
    if 17.7 <= t < 23.0:
        clock_card(img, t, 17.8, "5:00 AM", 540, 330, "roz subah")
        if t >= 20.16:
            for k, nm in enumerate(["Paneer", "Chhole", "Kadhi", "Dosa", "Poha"]):
                ts = 20.2 + k * 0.45
                if t >= ts:
                    c = D.panel(190, 64, 20, ["#FFF1C9", "#E8F6E9", "#FBE3DC"][k % 3]); d = ImageDraw.Draw(c)
                    d.text((95, 33), nm, font=F(36), fill="#3A2C24", anchor="mm")
                    D.paste_pop(img, c, t, ts, 140 if k % 2 == 0 else 940, 620 + k * 120, -4 + k * 2)
        if t > 21.6: D.icon(img, "sweat", 820, 640, t, 21.6, 1.3)
    if 32.36 <= t < 37.6 and t < 33.7: D.label(img, "30 CUSTOMERS", t, 32.4, y=300)
    if 37.6 <= t < 42.84:
        D.name_tag(img, t, 38.4, "Pinky (beti)", 600, 640, "#4E8F87")
        if t >= 41.1: D.icon(img, "bulb", 800, 600, t, 41.1, 1.1)
    if 60.28 <= t < 64.84:
        if t > 62.1: D.icon(img, "?", 830, 620, t, 62.1, 1.2)
    if 76.4 <= t < 80.44:
        clock_card(img, t, 77.4, "7:00 PM", 540, 320, "serial time")
        D.hearts_rise(img, t, 78.5, 790, 760)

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

SFX_POPS = [0.3, 2.9, 4.4, 11.12, 13.0, 14.76, 16.0, 17.8, 20.2, 20.65, 21.1, 21.55, 22.0, 23.08, 25.28, 26.88, 29.3, 29.9, 30.6, 32.4,
            35.52, 38.4, 41.1, 43.9, 45.44, 48.24, 48.5, 49.2, 50.76, 53.2, 54.6, 56.12, 58.16, 62.1, 66.4, 68.6, 71.56, 73.6, 77.4, 91.7]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
