"""Episode 7: Dosti, cafe aur ek kaagaz. The E-Myth Revisited (Michael Gerber).
Owner rules: no music, SFX 50% (dwb defaults), no brand names, new set looks (butter/planks/walnut + mint/redoxide/teal)."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble, tick = E3.bubble, E3.tick

TOTAL = 95.6
P = [(0.08, 2.32, "\"Bhai, aaj cash kisne gina?\""), (2.61, 3.92, "\"Mujhe laga tu ginega!\""), (4.40, 7.20, "Aman aur Sahil, bachpan ke dost…"),
     (7.24, 10.08, "dono ne milke khola ek chhota sa cafe."), (10.16, 11.84, "Shuru mein sab mast tha."), (11.92, 13.44, "Dono milke chai banate…"),
     (13.52, 15.68, "aur dono milke gappe maarte."), (15.76, 18.56, "Par koi kaam kisi ke naam nahi tha."), (18.64, 19.52, "Doodh khatam?"),
     (19.56, 21.12, "\"Mujhe laga tu laayega.\""), (21.36, 22.56, "Supplier ka payment?"), (22.60, 24.40, "\"Mujhe laga tune de diya.\""),
     (24.48, 27.52, "6 mahine mein ₹50,000 ka ghaata…"), (27.60, 29.00, "aur dosti mein daraar."), (30.16, 32.56, "Ek shaam jhagda itna bada hua…"),
     (32.60, 34.48, "ki cafe pe taala lag gaya."), (34.62, 37.68, "Usi road pe Zoya aur Meher ne bhi cafe khola tha."),
     (37.80, 41.04, "Par shuru se pehle, ek kaagaz pe sab likh liya."), (41.12, 43.12, "Zoya… kitchen aur menu."),
     (43.20, 46.00, "Meher… counter, hisaab aur supplier."), (46.08, 48.48, "Har mahine ka profit? Aadha-aadha."), (48.56, 49.52, "Har Sunday?"),
     (49.56, 52.24, "15 minute ki meeting, sirf kaam ki baat."), (52.28, 53.44, "Aur ek checklist…"), (53.52, 56.72, "kholne se band karne tak, har kaam likha hua."),
     (56.80, 58.64, "Ek din Meher beemar padi…"), (58.72, 60.40, "naye ladke ne checklist padhi,"), (60.48, 62.48, "aur cafe waise hi chalta raha."),
     (62.56, 66.16, "Ek saal baad… Zoya aur Meher ne doosri branch kholi."), (66.20, 67.20, "Aur dosti?"), (67.24, 68.64, "Pehle se bhi pakki."),
     (68.68, 69.84, "Aman ne poocha…"), (69.88, 71.60, "\"Tum dono kabhi ladte nahi?\""), (71.68, 72.72, "Meher hansi…"), (72.80, 73.92, "\"Ladte hain…"),
     (74.04, 76.88, "par kaagaz pe likha hai ki faisla kiska hai.\""), (76.96, 79.12, "Yahi baat Michael Gerber ki kitaab,"),
     (79.20, 81.44, "The E-Myth Revisited kehti hai…"), (81.48, 83.12, "business ke andar hi nahi,"), (83.20, 85.20, "business pe bhi kaam karo."),
     (85.22, 87.36, "Zimmedaari aur system likh do…"), (87.41, 90.48, "taaki dukaan aap par nahi, system par chale."), (90.61, 91.68, "Comment kijiye…"),
     (91.70, 94.16, "kya aapne bhi kabhi aisa kuch try kiya hai?")]
D.set_captions(P, ["₹50,000", "Aman", "Sahil", "Zoya", "Meher", "checklist", "kaagaz", "Aadha-aadha", "15 minute", "doosri branch", "Michael Gerber",
                   "The E-Myth Revisited", "system", "taala", "6 mahine"])
TALK = [("sahil", 0.08, 2.32), ("aman", 2.61, 3.92), ("aman", 19.56, 21.12), ("sahil", 22.6, 24.4), ("meher", 72.8, 76.88)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

LOOK_D = dict(theme="butter", floor="planks", wood="walnut")
LOOK_Z = dict(theme="mint", floor="redoxide", wood="teal")
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
D_ROOM = lambda: cache("dr", lambda: W2.room("DOSTI CAFE", "#E07B45", "cafe", seed=23, back_items="menu", **LOOK_D))
D_EVE = lambda: cache("de", lambda: W2.room("DOSTI CAFE", "#E07B45", "cafe", seed=23, back_items="menu", mode="evening", **LOOK_D))
D_FG = lambda: cache("dfg", lambda: W2.cafe_fg(1300, "walnut"))
D_FRONT = lambda m="day": cache("df" + m, lambda: W2.storefront_bg("DOSTI CAFE", "#E07B45", "Chai • Coffee • Bun maska", stock="cafe", mode=m, seed=23,
                                                                   back_items="menu", left_neighbor=("PAAN", "#8DB27C"), right_neighbor=("ZM", "#7E78C8"), **LOOK_D))
D_FRAME = lambda: cache("dfr", lambda: W2.facade_frame(("#E07B45", "#FBF6EC"), garland=False))
Z_ROOM = lambda: cache("zr", lambda: W2.room("ZOYA MEHER CAFE", "#7E78C8", "cafe", seed=24, back_items="menu", **LOOK_Z))
Z_BLUR = lambda: cache("zb", lambda: Z_ROOM().filter(ImageFilter.GaussianBlur(7)))
Z_FG = lambda: cache("zfg", lambda: W2.cafe_fg(1300, "teal"))
Z_FG_LOW = lambda: cache("zfgl", lambda: W2.cafe_fg(1640, "teal"))
Z_FRONT = lambda m="day": cache("zf" + m, lambda: W2.storefront_bg("ZOYA MEHER CAFE", "#7E78C8", "Har din, ek jaisa swaad", stock="cafe", mode=m, seed=24,
                                                                   back_items="menu", left_neighbor=("DOSTI", "#E07B45"), right_neighbor=("BOOKS", "#D9774B"), **LOOK_Z))
Z_FRAME = lambda: cache("zfr", lambda: W2.facade_frame(("#7E78C8", "#FBF6EC"), garland=True))
PLAIN = lambda: cache("plain", lambda: W2.plain("#F7F0D8", "#EFE3BE"))
PLAIN2 = lambda: cache("plain2", lambda: W2.plain("#E4F1EA", "#D2E6DA"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def tasks(img, t, t0):
    c = D.panel(880, 560); d = ImageDraw.Draw(c)
    d.rounded_rectangle((260, 30, 620, 92), 31, fill="#3F3A37"); d.text((440, 62), "KAAM KISKA?", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    for k, (nm, ts) in enumerate([("Doodh lana", 18.64), ("Supplier payment", 21.36), ("Cash ginna", 23.0)]):
        if t < ts: continue
        y = 160 + k * 130
        d.rounded_rectangle((50, y - 50, 830, y + 50), 22, fill="#FFF8E8", outline="#E2D6C6", width=3)
        d.text((80, y), nm, font=F(48, "Semi"), fill="#3A2C24", anchor="lm")
        d.ellipse((700, y - 40, 780, y + 40), fill="#E8F0FA", outline="#3A2C24", width=4); d.text((740, y + 4), "?", font=F(58), fill="#2F7FCF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 560)

def loss(img, t, t0):
    c = D.panel(860, 600); d = ImageDraw.Draw(c)
    d.rounded_rectangle((280, 30, 580, 92), 31, fill="#3F3A37"); d.text((430, 62), "6 MAHINE BAAD", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    d.text((430, 190), "Ghaata", font=F(52, "Semi"), fill="#6A5A4E", anchor="mm"); d.text((430, 280), "₹50,000", font=F(110), fill="#D8423A", anchor="mm")
    if t >= 27.6:
        cx, cy = 430, 460; r = 60
        d.ellipse((cx - r * 1.1, cy - r, cx, cy), fill="#E8576F"); d.ellipse((cx, cy - r, cx + r * 1.1, cy), fill="#E8576F")
        d.polygon([(cx - r * 1.1, cy - r * 0.45), (cx + r * 1.1, cy - r * 0.45), (cx, cy + r * 1.0)], fill="#E8576F")
        d.line([(cx + 6, cy - r * 0.9), (cx - 14, cy - 30), (cx + 14, cy), (cx - 8, cy + 40)], fill="#FFFFFF", width=10)
        d.text((cx + 150, cy), "dosti", font=F(48), fill="#E8576F", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, 600)

def shutter(img, t, t0):
    p = ease((t - t0) / 0.9)
    if p <= 0: return
    hgt = int(1920 * p)
    sh = Image.new("RGBA", (1080, hgt), (120, 126, 134, 255)); d = ImageDraw.Draw(sh)
    for y in range(0, hgt, 40): d.line((0, y, 1080, y), fill=(90, 96, 104, 255), width=6)
    img.alpha_composite(sh, (0, 0))
    if p >= 1:
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((440, 980, 640, 1140), 20, fill="#E9B44C", outline="#3A2C24", width=6)
        d.arc((470, 880, 610, 1040), 180, 360, fill="#8C949B", width=22)
        d.ellipse((525, 1030, 555, 1060), fill="#3A2C24")

def agreement(img, t, t0):
    c = D.panel(860, 900, 18, "#FFFDF4"); d = ImageDraw.Draw(c)
    d.text((430, 70), "HUMARA AGREEMENT", font=F(54), fill="#3A2C24", anchor="mm"); d.line((120, 110, 740, 110), fill="#3A2C24", width=3)
    rows = [(41.12, "Zoya:", "Kitchen + Menu", "#5E8A4E"), (43.2, "Meher:", "Counter + Hisaab", "#5A54A8"), (44.9, "", "+ Supplier", "#5A54A8"),
            (46.08, "Profit:", "Aadha-aadha", "#B5452E"), (48.56, "Har Sunday:", "15 min meeting", "#B5452E")]
    for k, (ts, a_, b_, col) in enumerate(rows):
        if t < ts: continue
        y = 190 + k * 105
        if a_: d.text((80, y), a_, font=F(46), fill=col, anchor="lm")
        d.text((370 if a_ != "Har Sunday:" else 400, y), b_, font=F(46, "Medium"), fill="#3A2C24", anchor="lm")
    if t >= 50.6:
        d.line((80, 790, 360, 790), fill="#3A2C24", width=3); d.line((500, 790, 780, 790), fill="#3A2C24", width=3)
        d.text((220, 760), "Zoya", font=F(48, "Semi"), fill="#5E8A4E", anchor="mm"); d.text((640, 760), "Meher", font=F(48, "Semi"), fill="#5A54A8", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 640, -1.5)

def checklist_card(img, t, t0):
    c = D.panel(760, 760, 22, "#FFFBF0"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((300, -10, 460, 40), 12, fill="#8C949B")
    d.text((380, 90), "ROZ KI CHECKLIST", font=F(50), fill="#3A2C24", anchor="mm")
    items = ["Shutter kholo", "Doodh aur stock check", "Safai + table set", "Cash ginna", "Kal ka order likho", "Band karo"]
    for k, it in enumerate(items):
        y = 190 + k * 92
        d.rounded_rectangle((60, y - 30, 120, y + 30), 10, outline="#3A2C24", width=4)
        if t >= t0 + 0.5 + k * 0.45: tick(d, 90, y, 24)
        d.text((150, y), it, font=F(44, "Medium"), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, 640, 1.5)

def branches(img, t, t0):
    c = D.panel(900, 560); d = ImageDraw.Draw(c)
    d.rounded_rectangle((300, 30, 600, 92), 31, fill="#3F3A37"); d.text((450, 62), "1 SAAL BAAD", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    for k, (x, ts, lbl) in enumerate([(240, t0, "Branch 1"), (660, 64.84, "Branch 2")]):
        if t < ts: continue
        d.polygon([(x - 150, 220), (x + 150, 220), (x + 170, 270), (x - 170, 270)], fill="#7E78C8", outline="#3A2C24")
        d.rectangle((x - 140, 270, x + 140, 440), fill="#F4E7CF", outline="#3A2C24", width=4)
        d.rectangle((x - 40, 340, x + 40, 440), fill="#8E5F3C", outline="#3A2C24", width=3)
        d.rectangle((x - 120, 300, x - 60, 360), fill="#BFE0E6", outline="#3A2C24", width=3); d.rectangle((x + 60, 300, x + 120, 360), fill="#BFE0E6", outline="#3A2C24", width=3)
        d.text((x, 500), lbl, font=F(48), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 560)

# ------------------------------------------------------------------ scenes
def s_open(t):
    img = D_ROOM().copy()
    put(img, "aman", 0.95, 290, 1420, t, "shrug" if t > 2.6 else "rest", "angry" if t > 2.6 else "neutral", 0.2)
    put(img, "sahil", 0.95, 800, 1420, t, "explain", "angry", 1.1)
    img.alpha_composite(D_FG())
    return img

def s_front(t):
    img = D_FRONT().copy()
    put(img, "aman", 0.85, 380, 1440, t, "wave", "happy", 0.2)
    put(img, "sahil", 0.85, 700, 1440, t, "wave", "happy", 1.1)
    img.alpha_composite(D_FRAME())
    return img

def s_fun(t):
    img = D_ROOM().copy()
    put(img, "aman", 0.95, 290, 1420, t, "stir", "happy", 0.2, rprop="cup")
    put(img, "sahil", 0.95, 800, 1420, t, "explain" if t > 13.5 else "hold", "happy", 1.1, rprop="cup" if t <= 13.5 else "")
    img.alpha_composite(D_FG())
    if t >= 13.52: D.hearts_rise(img, t, 13.6, 540, 700)
    return img

def s_tasks(t):
    img = PLAIN().copy(); tasks(img, t, 15.76)
    put(img, "aman", 0.6, 270, 1640, t, "shrug", "worried", 0.2)
    put(img, "sahil", 0.6, 810, 1640, t, "shrug", "worried", 1.1)
    return img

def s_loss(t):
    img = PLAIN().copy(); loss(img, t, 24.48)
    return img

def s_fight(t):
    img = D_EVE().copy()
    put(img, "aman", 0.95, 290, 1420, t, "point", "angry", 0.2)
    put(img, "sahil", 0.95, 800, 1420, t, "cross", "angry", 1.1)
    img.alpha_composite(D_FG())
    if t >= 32.6:
        shutter(img, t, 32.7)
    return img

def s_zm_front(t):
    img = Z_FRONT().copy()
    put(img, "zoya", 0.85, 380, 1440, t, "wave", "happy", 0.5)
    put(img, "meher", 0.85, 700, 1440, t, "wave", "happy", 1.3)
    img.alpha_composite(Z_FRAME())
    return img

def s_agreement(t):
    img = PLAIN2().copy(); agreement(img, t, 37.8)
    return img

def s_checklist(t):
    img = Z_BLUR().copy(); checklist_card(img, t, 52.3)
    return img

def s_sick(t):
    img = Z_ROOM().copy()
    put(img, "chhotu", 1.0, 560, 1420, t, "hold", "worried" if t < 60.4 else "happy", 0.8, rprop="checklist")
    img.alpha_composite(Z_FG())
    return img

def s_branch(t):
    img = PLAIN2().copy(); branches(img, t, 62.56)
    put(img, "zoya", 0.62, 300, 1640, t, "cheer" if t > 64.8 else "rest", "happy", 0.5)
    put(img, "meher", 0.62, 780, 1640, t, "cheer" if t > 66.2 else "rest", "happy", 1.3)
    if t >= 67.24: D.hearts_rise(img, t, 67.3, 540, 1300)
    return img

def s_ask(t):
    img = Z_ROOM().copy()
    put(img, "zoya", 0.95, 430, 1420, t, "counter", "happy", 0.5)
    put(img, "meher", 0.95, 780, 1420, t, "counter", "happy", 1.3)
    img.alpha_composite(Z_FG())
    put(img, "aman", 1.4, 170, 2090, t, back=True, seed=0.2)
    return img

def s_meher_cu(t):
    img = Z_BLUR().copy()
    put(img, "meher", 1.5, 540, 1930, t, "explain" if t > 72.8 else "rest", "happy", 1.3, rprop="checklist" if t > 74.0 else "")
    img.alpha_composite(Z_FG_LOW())
    if t >= 74.04: D.big_text(img, t, 74.1, "FAISLA KISKA?", 300, 104, "#FFFFFF")
    if t >= 75.5: D.big_text(img, t, 75.5, "KAAGAZ PE LIKHA!", 430, 104, "#FFD54A")
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 76.96, "THE E-MYTH", "Revisited", "Michael Gerber",
                [("Business ke andar hi nahi,", "Medium"), ("business pe bhi kaam karo.", "Medium"), ("", ""),
                 ("Zimmedaari + system likho,", "Bold"), ("dukaan system se chale.", "Bold")], c1="#7E78C8", c2="#E07B45")
    return img

def s_comment(t):
    img = Z_FRONT("morning").copy(); img.alpha_composite(Z_FRAME())
    for k, (nm, x) in enumerate([("aman", 180), ("zoya", 420), ("meher", 660), ("sahil", 900)]):
        put(img, nm, 0.82, x, 1940, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 90.7, y=640)
    return img

SHOTS = [(0.0, s_open, 1.0, 1.08, 540, 540, 900, 880), (4.34, s_front, 1.12, 1.0, 540, 540, 1000, 960),
         (10.1, s_fun, 1.0, 1.06, 500, 580, 900, 900), (15.7, s_tasks, 1.0, 1.04, 540, 540, 960, 930),
         (24.42, s_loss, 1.0, 1.05, 540, 540, 960, 930), (30.1, s_fight, 1.0, 1.1, 540, 540, 900, 880),
         (34.56, s_zm_front, 1.12, 1.0, 540, 540, 1000, 960), (37.74, s_agreement, 1.0, 1.04, 540, 540, 960, 930),
         (52.22, s_checklist, 1.0, 1.05, 540, 540, 960, 940), (56.74, s_sick, 1.0, 1.08, 560, 560, 900, 880),
         (62.5, s_branch, 1.0, 1.04, 540, 540, 960, 930), (68.62, s_ask, 1.0, 1.08, 600, 620, 900, 900),
         (71.62, s_meher_cu, 1.1, 1.0, 540, 540, 800, 860), (76.9, s_book, 1.0, 1.0, 540, 540, 960, 960),
         (90.55, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.12, 15.76, 26.0, 33.6, 41.12, 46.08, 56.1, 64.84, 75.5]

def overlays(img, t):
    if t < 4.34:
        bubble(img, t, 0.15, "Cash kisne gina?", 760, 330, "#FFFFFF", tail="right")
        if t >= 2.61: bubble(img, t, 2.7, "Mujhe laga tu ginega!", 330, 480, "#FFF1C9", tail="left")
    if 4.34 <= t < 10.1:
        D.name_tag(img, t, 4.6, "Aman", 380, 760, "#E07B45"); D.name_tag(img, t, 5.1, "Sahil", 700, 760, "#3F5FB0")
        if t >= 7.24: D.label(img, "BACHPAN KE DOST", t, 6.0, y=330)
    if 15.7 <= t < 24.42:
        if t >= 19.56 and t < 21.3: bubble(img, t, 19.6, "Mujhe laga tu laayega!", 300, 1230, "#FFF1C9", tail="left")
        if t >= 22.6: bubble(img, t, 22.65, "Mujhe laga tune de diya!", 760, 1230, "#E8F0FA", tail="right")
    if 30.1 <= t < 34.56 and t < 32.6: D.icon(img, "!", 540, 520, t, 30.6, 1.2)
    if 30.1 <= t < 34.56 and t >= 33.3: D.stamp(img, t, 33.4, "CAFE BAND", 600, 1.2, size=78, col="#FFFFFF", bgc="#D8423A")
    if 34.56 <= t < 37.74:
        D.name_tag(img, t, 35.3, "Zoya", 380, 760, "#5E8A4E"); D.name_tag(img, t, 35.9, "Meher", 700, 760, "#5A54A8")
    if 56.74 <= t < 62.5:
        c = D.panel(470, 130, 26, "#FBE3DC"); d = ImageDraw.Draw(c)
        d.text((235, 66), "Meher aaj beemar", font=F(46), fill="#B5452E", anchor="mm")
        D.paste_pop(img, c, t, 56.9, 540, 320, -2)
        if t >= 58.72: D.label(img, "NAYA LADKA + CHECKLIST", t, 58.8, y=480)
        if t >= 60.48: D.stamp(img, t, 60.5, "CAFE CHALTA RAHA!", 1180, 1.9, size=60, col="#FFFFFF", bgc="#2E8B57")
    if 68.62 <= t < 71.62 and t >= 69.88:
        bubble(img, t, 69.9, "Tum dono kabhi ladte nahi?", 540, 330, "#FFF1C9", tail="left")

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

SFX_POPS = [0.15, 2.7, 4.6, 5.1, 13.6, 18.64, 19.6, 21.36, 22.65, 23.0, 24.48, 27.6, 30.6, 33.4, 35.3, 35.9, 41.12, 43.2, 46.08, 48.56,
            50.6, 52.3, 56.9, 60.5, 64.84, 69.9, 74.1, 75.5, 90.7]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
