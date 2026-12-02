"""Episode 8: Ek doctor ki sabse badi galti? How to Win Friends and Influence People (Dale Carnegie).
Owner rules: no music, SFX 50% (dwb defaults), no brand names. Set look: sage / marble / white (clinic, pharmacy stock,
clinic back wall + doctor's desk foreground), candle-lit night grade, sepia village flashback."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble, tick = E3.bubble, E3.tick

TOTAL = 113.2
P = [(0.08, 2.56, "Ek doctor ki sabse badi galti?"), (2.88, 3.72, "Dawai dena."), (4.05, 5.32, "Haan… dawai."), (5.52, 6.52, "Sunne se pehle."),
     (6.83, 9.4, "Purane bazaar mein Doctor Vidhi ka clinic."), (9.6, 10.84, "Speed aisi…"), (10.88, 12.36, "ki mareez \"namaste\" bole,"),
     (12.4, 14.12, "usse pehle parchi haath mein."), (14.16, 14.96, "\"Agla!\""), (15.04, 17.6, "Aur har mangalvaar… Bansi chacha."),
     (17.64, 20.52, "\"Doctor beti, pet mein phir dard hai.\""), (20.56, 21.92, "Vidhi bina dekhe:"), (21.96, 24.4, "\"Wahi goli chacha, din mein 2 baar.\""),
     (24.48, 25.2, "Chacha:"), (25.23, 27.28, "\"Pichhli baar bhi yahi kaha tha…\""), (27.41, 28.64, "3 mahine."), (28.67, 30.0, "11 reports."),
     (30.08, 31.16, "Sab normal."), (31.2, 32.8, "Phir dard kahan tha?"), (33.68, 35.6, "Ek shaam bijli chali gayi."), (35.68, 37.92, "Na parchi, na computer…"),
     (38.0, 40.56, "sirf do insaan aur ek mombatti."), (40.64, 41.6, "Vidhi hansi,"), (41.64, 44.04, "\"Chacha, ab toh likh bhi nahi sakti…"),
     (44.08, 46.08, "aap hi bataiye, aaj kya khaaya?\""), (46.16, 49.0, "Chacha muskuraye… phir chup."), (49.04, 50.35, "Aankhein bhar aayi."),
     (50.37, 53.39, "\"Beti… jab se tumhari chachi gayi hai,"), (53.41, 55.32, "ghar mein chulha nahi jalta."),
     (55.36, 58.4, "Koi poochta hi nahi ki maine khaaya ya nahi.\""), (58.48, 61.0, "Us pal Vidhi ko apne papa yaad aaye…"),
     (61.04, 62.36, "gaon mein akele…"), (62.4, 65.45, "jinka phone wo hamesha \"baad mein\" uthaati thi."), (65.52, 67.4, "Dard pet mein nahi tha."),
     (67.44, 68.69, "Dard ye tha…"), (68.75, 70.81, "ki koi sunne wala nahi tha."), (70.88, 72.72, "Us raat parchi pe likha:"),
     (72.76, 74.92, "\"Roz shaam gurudware ka langar."), (74.96, 77.24, "Har Sunday… mujhse do baatein.\""), (77.28, 79.69, "Aur ghar jaake… papa ko phone kiya."),
     (79.76, 83.08, "Ab har mareez ke pehle 2 minute… sirf sunna."), (83.12, 85.37, "Aur clinic mein mareez dugne ho gaye."),
     (85.44, 88.72, "Ek Sunday chacha aaye, haath mein garam parathe."), (88.8, 90.64, "\"Aaj dard nahi hai doctor beti…"),
     (90.72, 92.19, "aaj aapka check-up hai."), (92.21, 93.71, "Khaana khaaya ya nahi?\""), (93.88, 95.4, "Dale Carnegie ki kitaab,"),
     (95.44, 97.41, "How to Win Friends and Influence People,"), (97.47, 98.28, "kehti hai…"),
     (98.32, 102.68, "insaan ki sabse gehri chaahat hai ki koi use ahem samjhe."), (102.72, 104.88, "Kabhi-kabhi sabse badi dawai…"),
     (104.96, 106.65, "do minute ka dhyaan hai."), (106.72, 107.72, "Comment kijiye…"),
     (107.76, 111.55, "aapne aakhri baar kab apne ghar ke kisi buzurg se poocha tha,"), (111.57, 112.72, "\"Aapne khaana khaaya?\"")]
D.set_captions(P, ["Dawai dena.", "Sunne se pehle.", "Vidhi", "Bansi chacha", "\"Agla!\"", "3 mahine.", "11 reports.", "normal.", "mombatti.",
                   "chulha nahi jalta.", "papa", "\"baad mein\"", "sunne wala", "langar.", "2 minute", "dugne", "check-up", "Dale Carnegie",
                   "How to Win Friends", "ahem", "dawai…", "khaana khaaya?\""])
TALK = [("bansi", 17.64, 20.52), ("vidhi", 21.96, 24.4), ("bansi", 25.23, 27.28), ("vidhi", 41.64, 46.08), ("bansi", 50.37, 58.4), ("bansi", 88.8, 93.71)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

LOOK = dict(theme="sage", floor="marble", wood="white")
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
ROOM = lambda: cache("r", lambda: W2.room("DR. VIDHI CLINIC", "#3E7A72", "pharmacy", seed=31, back_items="clinic", **LOOK))
ROOM_BLUR = lambda: cache("rb", lambda: ROOM().filter(ImageFilter.GaussianBlur(7)))
FG = lambda: cache("fg", lambda: W2.clinic_fg(1300))
FG_C = lambda: cache("fgc", lambda: W2.clinic_fg(1300, candle=True))
FRONT = lambda m="day": cache("f" + m, lambda: W2.storefront_bg("DR. VIDHI CLINIC", "#3E7A72", "Subah 9 se raat 9 tak", stock="pharmacy", mode=m, seed=31,
                                                                back_items="clinic", left_neighbor=("SABZI", "#8DB27C"), right_neighbor=("DARZI", "#E59AA8"), **LOOK))
FRAME = lambda: cache("fr", lambda: W2.facade_frame(("#3E7A72", "#FBF6EC"), garland=False))
PLAIN = lambda: cache("pl", lambda: W2.plain("#E5E9D6", "#D8DEC5"))
DARKP = lambda: cache("dp", lambda: W2.plain("#2F4A48", "#263D3B"))
DARK_ROOM_BLUR = lambda: cache("drb", lambda: _dark(ROOM_BLUR().copy(), 0.0))

CANDLE_T = 39.3   # candle lit
def _dark(img, t):
    img.alpha_composite(Image.new("RGBA", img.size, (14, 18, 42, 175)))
    return img

def candle_glow(img, t, x, y, r=520, k=1.0):
    fl = 0.92 + 0.08 * math.sin(t * 13) * math.sin(t * 7.3)
    W3.glow(img, x, y, r, (255, 190, 105), min(1.0, k * fl))

def flame(img, t, x, y, s=1.0):
    d = ImageDraw.Draw(img); h = 34 * s * (1 + 0.12 * math.sin(t * 17)); w = 12 * s
    sw = 4 * math.sin(t * 9) * s
    d.polygon([(x - w, y), (x + sw, y - h), (x + w, y)], fill="#FFC83D", outline="#E07B2A")
    d.ellipse((x - w, y - w * 0.9, x + w, y + w * 0.9), fill="#FFC83D", outline="#E07B2A")
    d.ellipse((x - w * 0.4, y - w * 0.6, x + w * 0.4, y + w * 0.5), fill="#FFF6D8")

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ custom sets
def village():
    s = ('<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C894"/><stop offset="1" stop-color="#F7E4C4"/></linearGradient></defs>'
         f'<rect width="1080" height="1920" fill="url(#sk)"/><circle cx="800" cy="520" r="90" fill="#F6D68A" opacity="0.9"/>'
         '<path d="M0,900 Q270,840 540,900 Q810,960 1080,880 L1080,1920 L0,1920 Z" fill="#C9B27A"/>'
         '<path d="M0,1000 Q300,960 600,1010 Q850,1050 1080,1000 L1080,1920 L0,1920 Z" fill="#B59A62"/>')
    for k in range(10):
        s += f'<path d="M{k*120-40},{1040+(k%3)*30} q20,-40 40,0 q20,-50 40,0" stroke="#8C7A44" stroke-width="5" fill="none"/>'
    # hut with tiled roof
    s += ('<rect x="120" y="760" width="420" height="380" fill="#E8D2AE" stroke="#4A3A30" stroke-width="5"/>'
          '<path d="M80,780 L330,600 L580,780 Z" fill="#B5513E" stroke="#4A3A30" stroke-width="5"/>'
          '<path d="M130,740 L530,740 M170,700 L490,700 M220,660 L440,660" stroke="#943F2F" stroke-width="4"/>'
          '<rect x="280" y="900" width="110" height="240" fill="#7A5236" stroke="#4A3A30" stroke-width="5"/>'
          '<rect x="160" y="860" width="80" height="80" fill="#3A4A5E" stroke="#4A3A30" stroke-width="4"/>'
          '<path d="M850,1140 V760" stroke="#6B4630" stroke-width="22"/><circle cx="850" cy="700" r="130" fill="#7E9E5A" stroke="#4A3A30" stroke-width="5"/>'
          '<circle cx="770" cy="760" r="80" fill="#8DB27C" stroke="#4A3A30" stroke-width="5"/><circle cx="930" cy="770" r="76" fill="#8DB27C" stroke="#4A3A30" stroke-width="5"/>')
    # charpai in front
    s += ('<rect x="160" y="1560" width="760" height="40" fill="#A8744B" stroke="#4A3A30" stroke-width="5"/>'
          '<rect x="180" y="1600" width="26" height="200" fill="#8E5F3C" stroke="#4A3A30" stroke-width="4"/><rect x="874" y="1600" width="26" height="200" fill="#8E5F3C" stroke="#4A3A30" stroke-width="4"/>')
    for k in range(18): s += f'<path d="M{190+k*40},1562 L{210+k*40},1598" stroke="#E9D7B9" stroke-width="5"/>'
    return W2.svg(s)
VILLAGE = lambda: cache("vil", village)

def chacha_home():
    s = ('<rect width="1080" height="1920" fill="#C7BBA2"/><rect y="1380" width="1080" height="540" fill="#9E8B6E"/><rect y="1370" width="1080" height="16" fill="#86745A"/>')
    # cold stove platform with empty pots
    s += ('<rect x="560" y="980" width="480" height="40" fill="#6E6A66" stroke="#4A3A30" stroke-width="4"/><rect x="560" y="1020" width="480" height="360" fill="#8E7660" stroke="#4A3A30" stroke-width="4"/>'
          '<rect x="640" y="940" width="300" height="42" rx="8" fill="#3A3F48" stroke="#4A3A30" stroke-width="4"/>'
          '<circle cx="710" cy="938" r="30" fill="none" stroke="#2B2B30" stroke-width="7"/><circle cx="870" cy="938" r="30" fill="none" stroke="#2B2B30" stroke-width="7"/>'
          '<path d="M600,980 L620,900 L700,900 L720,980" fill="#B9C0C6" stroke="#4A3A30" stroke-width="4"/><path d="M590,900 H730" stroke="#4A3A30" stroke-width="6"/>'
          '<path d="M940,980 Q930,920 980,910 Q1030,920 1020,980 Z" fill="#9EA6AD" stroke="#4A3A30" stroke-width="4"/>')
    # cobweb on stove corner
    s += '<path d="M1040,1020 L990,1060 M1040,1020 L1000,1020 M1040,1020 L1020,1070 M1005,1030 Q1012,1048 1026,1052" stroke="#EDE7DC" stroke-width="2" fill="none"/>'
    # framed photo of chachi with marigold garland
    s += ('<rect x="170" y="420" width="240" height="300" fill="#7A5236" stroke="#4A3A30" stroke-width="5"/><rect x="190" y="440" width="200" height="260" fill="#EFE3CF"/>'
          '<circle cx="290" cy="540" r="48" fill="#C98652" stroke="#4A3A30" stroke-width="3"/><path d="M242,530 Q290,470 338,530 Q330,490 290,488 Q250,490 242,530 Z" fill="#9E968E"/>'
          '<path d="M220,700 Q290,600 360,700 Z" fill="#B5477A" stroke="#4A3A30" stroke-width="3"/><circle cx="290" cy="505" r="6" fill="#C8323A"/>')
    for k in range(16):
        x = 180 + k * 14.7; y = 420 + 120 * math.sin(k / 15 * math.pi)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{["#F28C28", "#F6C445"][k % 2]}" stroke="#B5651D" stroke-width="1.5"/>'
    s += '<path d="M300,0 V200" stroke="#4A3A30" stroke-width="4"/><circle cx="300" cy="218" r="22" fill="#E6E0CC" stroke="#4A3A30" stroke-width="3"/>'
    return W2.svg(s)
HOME = lambda: cache("home", chacha_home)
def home_fg():
    s = ('<rect x="60" y="1440" width="960" height="36" fill="#8E5F3C" stroke="#4A3A30" stroke-width="4"/><rect x="100" y="1476" width="880" height="460" fill="#7A5236" stroke="#4A3A30" stroke-width="4"/>'
         '<path d="M560,1380 L610,1380 L604,1440 L566,1440 Z" fill="#F7EAD2" stroke="#4A3A30" stroke-width="3"/><path d="M563,1404 L607,1404 L604,1440 L566,1440 Z" fill="#C98E4C"/>'
         '<ellipse cx="740" cy="1436" rx="90" ry="18" fill="#D7DEE4" stroke="#4A3A30" stroke-width="3"/>'
         '<circle cx="715" cy="1424" r="22" fill="#E0A646" stroke="#4A3A30" stroke-width="2.5"/><circle cx="760" cy="1426" r="22" fill="#E0A646" stroke="#4A3A30" stroke-width="2.5"/>')
    return W2.svg(s)
HOME_FG = lambda: cache("hfg", home_fg)

# ------------------------------------------------------------------ inserts
def big_parchi(img, t, t0, cx=540, cy=820, rot=-4, lines=None, title=None):
    c = D.panel(620, 820, 18, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, 620, 120), fill="#3E7A72"); d.text((310, 48), "DR. VIDHI CLINIC", font=F(44), fill="#FFFFFF", anchor="mm")
    d.text((310, 94), "M.B.B.S.", font=F(28, "Medium"), fill="#E2F0E6", anchor="mm")
    d.text((50, 200), "Rx", font=F(80), fill="#2E8B57", anchor="lm")
    if title: d.text((180, 200), title, font=F(44, "Semi"), fill="#3A2C24", anchor="lm")
    if lines is None:
        for k in range(6): d.line((60, 300 + k * 80, 560 - (k % 3) * 60, 300 + k * 80), fill="#7EA6D8", width=8)
    else:
        for k, (ts, txt, col) in enumerate(lines):
            if t < ts: continue
            n = max(0, min(len(txt), int((t - ts) * 32)))
            yy = 320 + k * 170
            for j, part in enumerate(txt[:n].split("\n")):
                d.text((60, yy + j * 62), part, font=F(46, "Semi"), fill=col, anchor="lm")
    D.paste_pop(img, c, t, t0, cx, cy, rot)

def report(img, t, t0, k, stamped):
    c = D.panel(230, 300, 12, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, 230, 50), fill="#7EA6D8"); d.text((115, 26), f"REPORT {k + 1}", font=F(28, "Semi"), fill="#FFFFFF", anchor="mm")
    for j in range(5): d.line((24, 84 + j * 34, 206 - (j % 2) * 40, 84 + j * 34), fill="#C9CED3", width=6)
    if stamped:
        d.rounded_rectangle((26, 236, 204, 286), 10, outline="#2E8B57", width=5); d.text((115, 262), "NORMAL", font=F(34), fill="#2E8B57", anchor="mm")
    x = 170 + (k % 4) * 245; y = 590 + (k // 4) * 300
    D.paste_pop(img, c, t, t0, x, y, (-6, 4, -3, 5)[k % 4])

def phone_ui(img, t, t0, mode, cx=540, cy=820):
    c = Image.new("RGBA", (500, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 499, 899), 60, fill="#2B2B33", outline="#3A2C24", width=6)
    d.rounded_rectangle((24, 40, 475, 860), 40, fill="#21333A" if mode == "calling" else "#24403A")
    d.rounded_rectangle((200, 14, 300, 28), 7, fill="#111111")
    d.ellipse((165, 150, 335, 320), fill="#C68A5E", outline="#F4E3C8", width=6)
    d.pieslice((185, 250, 315, 400), 180, 360, fill="#5E7A9A")
    d.ellipse((205, 175, 295, 265), fill="#C68A5E", outline="#3A2C24", width=3)
    d.text((250, 380), "Papa", font=F(64), fill="#FFFFFF", anchor="mm")
    if mode == "calling":
        d.text((250, 440), "calling…", font=F(36, "Medium"), fill="#BFE0E6", anchor="mm")
        d.ellipse((90, 640, 190, 740), fill="#2E8B57"); d.text((140, 772), "Uthao", font=F(30, "Semi"), fill="#FFFFFF", anchor="mm")
        hit = t >= 63.88
        d.ellipse((310, 640, 410, 740), fill="#D8423A" if hit else "#6A6F78", outline="#FFC83D" if hit else None, width=8)
        d.text((360, 772), "Baad mein", font=F(30, "Semi"), fill="#FFC83D" if hit else "#FFFFFF", anchor="mm")
        r = 120 + 30 * ((t * 1.4) % 1)
        d.ellipse((250 - r, 235 - r, 250 + r, 235 + r), outline=(244, 227, 200, int(200 * (1 - (t * 1.4) % 1))), width=4)
    else:
        sec = max(0, int(t - 78.4))
        d.text((250, 440), f"00:{sec:02d}", font=F(40, "Medium"), fill="#BFE6C8", anchor="mm")
        d.text((250, 560), "Haan papa…", font=F(40, "Semi"), fill="#FFFFFF", anchor="mm")
        d.text((250, 616), "khaana khaaya?", font=F(40, "Semi"), fill="#FFFFFF", anchor="mm")
        d.ellipse((200, 690, 300, 790), fill="#D8423A")
    D.paste_pop(img, c, t, t0, cx, cy, 3 * math.sin(t * 0.8))

def clock_card(img, t, t0, cx=540, cy=520):
    c = D.panel(700, 300, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.ellipse((40, 40, 260, 260), fill="#E2F0E6", outline="#3A2C24", width=6)
    ang = (t - t0) * 2.2 - math.pi / 2
    d.pieslice((40, 40, 260, 260), -90, math.degrees(ang), fill="#8DB27C")
    d.line((150, 150, 150 + 90 * math.cos(ang), 150 + 90 * math.sin(ang)), fill="#3A2C24", width=8)
    d.ellipse((140, 140, 160, 160), fill="#3A2C24")
    d.text((470, 110), "2 MINUTE", font=F(78), fill="#3E7A72", anchor="mm"); d.text((470, 200), "sirf sunna", font=F(54, "Medium"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, -2)

def calendar_card(img, t, t0):
    c = D.panel(420, 230, 24, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, 420, 64), fill="#D8423A"); d.text((210, 34), "3 MAHINE", font=F(46), fill="#FFFFFF", anchor="mm")
    for k in range(12):
        x = 30 + (k % 6) * 62; y = 90 + (k // 6) * 64
        d.rounded_rectangle((x, y, x + 50, y + 50), 8, fill="#F4EDE2", outline="#C9BFAF", width=2)
        if t >= t0 + 0.1 * k: d.line((x + 8, y + 8, x + 42, y + 42), fill="#D8423A", width=5); d.line((x + 42, y + 8, x + 8, y + 42), fill="#D8423A", width=5)
    D.paste_pop(img, c, t, t0, 540, 330, 2)

# ------------------------------------------------------------------ scenes
def s_hook(t):
    img = DARKP().copy()
    W3.glow(img, 540, 900, 700, (120, 200, 190), 0.6)
    big_parchi(img, t, 0.1, 540, 1000, -6 + 3 * math.sin(t * 1.4))
    return img

def s_vidhi_cu(t):
    img = ROOM_BLUR().copy()
    put(img, "vidhi", 1.5, 540, 1960, t, "write", "neutral" if t < 5.4 else "smug", 0.4, rprop="pen")
    return img

def s_front(t):
    img = FRONT().copy()
    put(img, "vidhi", 0.85, 540, 1440, t, "wave", "happy", 0.4)
    img.alpha_composite(FRAME())
    return img

PATIENTS = ["mareez1", "mareez2", "cust1", "cust7", "cust3"]
def s_speed(t):
    img = ROOM().copy()
    put(img, "vidhi", 0.95, 560, 1420, t, "write", "bored", 0.4, rprop="pen")
    img.alpha_composite(FG())
    k = int((t - 9.55) / 1.1) % len(PATIENTS)
    slide = ease(((t - 9.55) % 1.1) / 0.25)
    put(img, PATIENTS[k], 1.4, int(-200 + 400 * slide), 2090, t, back=True, seed=k * 0.7)
    return img

def s_bansi(t):
    img = ROOM_BLUR().copy()
    put(img, "bansi", 1.5, 540, 1960, t, "hold", "worried" if t < 17.6 else "tired", 1.1)
    return img

def s_ots_vidhi(t):
    img = ROOM().copy()
    put(img, "vidhi", 0.95, 600, 1420, t, "write", "bored" if t < 24.5 else "neutral", 0.4, rprop="pen", look=-6)
    img.alpha_composite(FG())
    put(img, "bansi", 1.4, 190, 2090, t, back=True, seed=1.1)
    return img

def s_reports(t):
    img = PLAIN().copy()
    calendar_card(img, t, 27.45)
    for k in range(11):
        t0 = 28.67 + k * 0.11
        if t >= t0: report(img, t, t0, k, t >= 30.08 + k * 0.05)
    return img

def s_powercut(t):
    img = ROOM().copy()
    put(img, "vidhi", 0.95, 640, 1420, t, "rest" if t < 38.6 else "hold", "shock" if 35.0 < t < 37.5 else "neutral", 0.4, rprop="")
    put(img, "bansi", 0.98, 250, 1440, t, "rest", "worried", 1.1)
    img.alpha_composite(FG_C())
    if t >= 34.96:
        k = ease((t - 34.96) / 0.25)
        img.alpha_composite(Image.new("RGBA", img.size, (14, 18, 42, int(175 * k))))
    if t >= CANDLE_T:
        candle_glow(img, t, 560, 1180, 620, ease((t - CANDLE_T) / 0.6))
        flame(img, t, 560, 1180, 1.3)
    return img

def s_vidhi_candle(t):
    img = DARK_ROOM_BLUR().copy()
    put(img, "vidhi", 1.5, 540, 1960, t, "explain" if t > 41.6 else "rest", "happy", 0.4)
    _warm(img, t)
    return img

def _warm(img, t, x=540, y=1500):
    img.alpha_composite(Image.new("RGBA", img.size, (14, 18, 42, 70)))
    candle_glow(img, t, x, y, 900, 0.95)

def s_bansi_candle(t):
    img = DARK_ROOM_BLUR().copy()
    mood = "happy" if t < 47.6 else ("sad" if t < 50.3 else "tired")
    put(img, "bansi", 1.5, 540, 1960, t, "rest", mood, 1.1)
    _warm(img, t)
    if t >= 49.1:   # tear
        p = ((t - 49.1) * 0.5) % 1.0; d = ImageDraw.Draw(img); x, y = 595, 1060 + p * 90
        d.ellipse((x - 10, y - 10, x + 10, y + 12), fill=(143, 211, 255, int(230 * (1 - p))))
    return img

def s_home(t):
    img = HOME().copy()
    put(img, "bansi", 1.0, 330, 1520, t, "hold", "sad", 1.1, rprop="cup")
    img.alpha_composite(HOME_FG())
    img.alpha_composite(Image.new("RGBA", img.size, (40, 50, 90, 70)))
    return img

def s_papa(t):
    img = VILLAGE().copy()
    put(img, "papa", 1.0, 300, 1600, t, "phone", "sad", 0.8, rprop="phone")
    sep = img.convert("L").convert("RGBA"); sep.alpha_composite(Image.new("RGBA", img.size, (170, 120, 60, 90)))
    return Image.blend(img, sep, 0.55)

def s_truth(t):
    img = DARK_ROOM_BLUR().copy(); _warm(img, t, 540, 1700)
    return img

def s_parchi(t):
    img = DARK_ROOM_BLUR().copy(); _warm(img, t, 540, 1700)
    big_parchi(img, t, 70.9, 540, 860, -3, title="Bansi chacha",
               lines=[(72.76, "Roz shaam:\ngurudware ka langar", "#3A2C24"), (74.96, "Har Sunday:\nmujhse do baatein", "#B5452E")])
    if t >= 76.6: D.hearts_rise(img, t, 76.6, 760, 1250)
    return img

def s_call(t):
    img = DARK_ROOM_BLUR().copy(); _warm(img, t, 540, 1700)
    put(img, "vidhi", 1.25, 300, 1990, t, "phone", "happy", 0.4, rprop="phone")
    return img

def s_listen(t):
    img = ROOM().copy()
    put(img, "vidhi", 0.95, 600, 1420, t, "think", "happy", 0.4)
    img.alpha_composite(FG())
    put(img, "mareez1", 1.4, 190, 2090, t, back=True, seed=0.6)
    return img

def s_queue(t):
    img = FRONT("morning").copy(); img.alpha_composite(FRAME())
    for k, (nm, x) in enumerate([("mareez2", 150), ("cust7", 340), ("cust1", 540), ("mareez1", 740), ("cust3", 930)]):
        if t >= 83.15 + k * 0.22:
            put(img, nm, 0.72, x, 1960, t, "rest", "happy", k * 0.9)
    return img

def s_sunday(t):
    img = ROOM().copy()
    put(img, "vidhi", 0.95, 690, 1420, t, "shrug" if t > 87.4 else "rest", "happy", 0.4)
    img.alpha_composite(FG())
    put(img, "bansi", 1.05, 300, 1640, t, "show", "happy", 1.1, rprop="tiffin")
    return img

def s_bansi_cu2(t):
    img = ROOM_BLUR().copy()
    put(img, "bansi", 1.5, 540, 1960, t, "show", "happy", 1.1, rprop="tiffin")
    img.alpha_composite(Image.new("RGBA", img.size, (255, 180, 90, 22)))
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 93.9, "HOW TO WIN FRIENDS", "& Influence People", "Dale Carnegie",
                [("Insaan ki sabse gehri chaahat:", "Medium"), ("koi use ahem samjhe.", "Bold"), ("", ""),
                 ("Sabse badi dawai?", "Medium"), ("2 minute ka dhyaan.", "Bold")], c1="#3E7A72", c2="#D9774B")
    return img

def s_comment(t):
    img = FRONT("morning").copy(); img.alpha_composite(FRAME())
    for k, (nm, x) in enumerate([("papa", 230), ("vidhi", 540), ("bansi", 850)]):
        put(img, nm, 0.82, x, 1940, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 106.8, y=640, lines=("Aakhri baar kab kisi buzurg se", "poocha tha:", "\"Aapne khaana khaaya?\""))
    return img

SHOTS = [(0.0, s_hook, 1.0, 1.07, 540, 540, 960, 930), (4.0, s_vidhi_cu, 1.08, 1.0, 540, 540, 820, 880),
         (6.75, s_front, 1.12, 1.0, 540, 540, 1000, 960), (9.55, s_speed, 1.0, 1.08, 540, 580, 900, 880),
         (15.0, s_bansi, 1.0, 1.08, 540, 540, 860, 820), (20.5, s_ots_vidhi, 1.0, 1.1, 560, 600, 900, 880),
         (27.35, s_reports, 1.0, 1.05, 540, 540, 960, 930), (33.6, s_powercut, 1.0, 1.08, 520, 520, 900, 880),
         (40.6, s_vidhi_candle, 1.05, 1.12, 540, 540, 860, 820), (46.1, s_bansi_candle, 1.0, 1.12, 540, 560, 860, 820),
         (53.4, s_home, 1.0, 1.08, 480, 420, 960, 960), (58.45, s_papa, 1.12, 1.0, 540, 540, 1000, 960),
         (65.5, s_truth, 1.0, 1.06, 540, 540, 960, 930), (70.85, s_parchi, 1.0, 1.05, 540, 540, 900, 900),
         (77.25, s_call, 1.06, 1.0, 500, 540, 900, 920), (79.7, s_listen, 1.0, 1.08, 560, 600, 900, 880),
         (83.1, s_queue, 1.1, 1.0, 540, 540, 1100, 1000), (85.4, s_sunday, 1.0, 1.07, 520, 520, 900, 900),
         (88.75, s_bansi_cu2, 1.0, 1.08, 540, 540, 860, 820), (93.8, s_book, 1.0, 1.0, 540, 540, 960, 960),
         (106.65, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [2.9, 14.16, 30.08, 34.96, 49.04, 63.88, 68.75, 84.3, 90.72]

def overlays(img, t):
    if t < 4.0:
        D.big_text(img, t, 0.15, "SABSE BADI GALTI?", 330, 96, "#FFFFFF")
        if t >= 2.88: D.stamp(img, t, 2.9, "DAWAI DENA", 1240, 1.2, size=92, col="#FFFFFF", bgc="#D8423A")
    if 4.0 <= t < 6.75:
        D.big_text(img, t, 4.1, "DAWAI?", 300, 110, "#FFFFFF")
        if t >= 5.52: D.big_text(img, t, 5.55, "SUNNE SE PEHLE!", 440, 100, "#FFD54A")
    if 6.75 <= t < 9.55:
        D.name_tag(img, t, 7.9, "Dr. Vidhi", 540, 760, "#3E7A72"); D.label(img, "PURANA BAZAAR", t, 7.0, y=300)
    if 9.55 <= t < 15.0:
        D.label(img, "3 MINUTE PER MAREEZ", t, 9.7, y=300)
        if 10.9 <= t < 12.3: bubble(img, t, 10.95, "Namaste doctor…", 330, 1220, "#FFF1C9", tail="left")
        if 12.4 <= t < 14.1: D.icon(img, "check", 720, 1180, t, 12.45, 1.0)
        if t >= 14.16: D.stamp(img, t, 14.2, "AGLA!", 560, 0.9, size=110, col="#FFFFFF", bgc="#D8423A")
    if 15.0 <= t < 20.5:
        D.label(img, "HAR MANGALVAAR", t, 15.2, y=300)
        D.name_tag(img, t, 16.4, "Bansi chacha", 540, 500, "#8E6B8E", dur=1.4)
        if t >= 17.7: bubble(img, t, 17.75, "Pet mein phir dard hai…", 540, 450, "#FFFFFF", tail="left")
    if 20.5 <= t < 27.35:
        if 21.96 <= t < 24.6: bubble(img, t, 22.0, "Wahi goli, din mein 2 baar.", 600, 330, "#E8F0FA", tail="right")
        if t >= 25.23: bubble(img, t, 25.3, "Pichhli baar bhi yahi kaha tha…", 430, 1180, "#FFF1C9", tail="left")
    if 27.35 <= t < 33.6 and t >= 30.08: D.stamp(img, t, 30.1, "SAB NORMAL", 1500, 1.0, size=70, col="#FFFFFF", bgc="#2E8B57", rot=4)
    if 27.35 <= t < 33.6 and t >= 31.2: D.big_text(img, t, 31.25, "PHIR DARD KAHAN?", 1440, 84, "#FFFFFF")
    if 33.6 <= t < 40.6:
        if t < 34.96: D.label(img, "EK SHAAM…", t, 33.7, y=300)
        if 35.68 <= t < 38.0:
            D.icon(img, "cross", 360, 420, t, 35.7, 1.1); D.icon(img, "cross", 720, 420, t, 36.6, 1.1)
            D.label(img, "NA PARCHI  ·  NA COMPUTER", t, 35.7, y=300)
        if t >= 38.0: D.label(img, "SIRF DO INSAAN + EK MOMBATTI", t, 38.05, y=300)
    if 40.6 <= t < 46.1 and t >= 44.08: bubble(img, t, 44.1, "Aaj kya khaaya?", 700, 360, "#FFFFFF", tail="right")
    if 53.4 <= t < 58.45:
        D.label(img, "CHULHA THANDA", t, 53.5, y=300)
        if t >= 55.36: bubble(img, t, 55.4, "Koi poochta hi nahi…", 600, 520, "#FFFFFF", tail="left")
    if 58.45 <= t < 65.5:
        D.label(img, "VIDHI KE PAPA · GAON", t, 58.6, y=280)
        if t >= 62.4: phone_ui(img, t, 62.45, "calling", 790, 780)
        if t >= 63.88: D.stamp(img, t, 63.9, "\"BAAD MEIN\"", 1300, 1.5, size=80, col="#FFFFFF", bgc="#D8423A")
    if 65.5 <= t < 70.85:
        D.big_text(img, t, 65.55, "DARD PET MEIN", 700, 104, "#FFFFFF"); D.big_text(img, t, 66.3, "NAHI THA…", 830, 104, "#FFFFFF")
        if t >= 68.75:
            D.big_text(img, t, 68.8, "KOI SUNNE WALA", 1060, 96, "#FFD54A"); D.big_text(img, t, 69.4, "NAHI THA", 1180, 96, "#FFD54A")
    if 77.25 <= t < 79.7 and t >= 77.9: phone_ui(img, t, 77.95, "talk", 760, 760)
    if 79.7 <= t < 83.1: clock_card(img, t, 80.3)
    if 83.1 <= t < 85.4:
        D.label(img, "MAREEZ DUGNE", t, 83.2, y=300)
        if t >= 84.3: D.stamp(img, t, 84.35, "x2", 640, 1.0, size=120, col="#FFFFFF", bgc="#2E8B57")
    if 85.4 <= t < 88.75:
        D.label(img, "EK SUNDAY…", t, 85.5, y=300)
        if t >= 87.9: D.name_tag(img, t, 87.95, "Garam parathe!", 300, 1080, "#D9774B")
    if 88.75 <= t < 93.8:
        if t >= 90.72: bubble(img, t, 90.75, "Aaj aapka check-up hai!", 540, 360, "#FFF1C9", tail="left")
        if t >= 92.21: D.big_text(img, t, 92.25, "KHAANA KHAAYA?", 500, 92, "#FFD54A")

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

SFX_POPS = [0.15, 2.9, 4.1, 5.55, 7.9, 9.7, 10.95, 12.45, 14.2, 15.2, 16.4, 17.75, 22.0, 25.3, 27.45, 28.7, 30.1, 31.25, 35.7, 36.6,
            38.05, 44.1, 53.5, 55.4, 62.45, 63.9, 65.55, 68.8, 70.9, 72.8, 75.0, 77.95, 80.3, 83.2, 84.35, 85.5, 87.95, 90.75, 92.25, 106.8]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
