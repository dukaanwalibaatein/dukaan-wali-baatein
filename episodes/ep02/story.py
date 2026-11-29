"""Episode 2: ₹15,000 mein poori shaadi? (wedding photographer, $100M Offers)"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw
import dwb as D, world as WD, rig as RG
from dwb import ease, pop, put, pose, F

TOTAL = 94.6
P = [(0.10, 1.90, "₹15,000 mein poori shaadi"), (1.94, 2.62, "cover kar doge?"), (3.22, 4.28, "Mehta aunty ne poocha…"),
     (5.58, 8.05, "aur Rohit ne, hamesha ki tarah,"), (8.08, 8.80, "haan bol diya."), (9.62, 11.70, "Rohit mehnati photographer tha,"),
     (11.78, 13.60, "par uski ek aadat thi…"), (13.66, 14.90, "jo mol-bhaav kare,"), (14.96, 16.66, "uske liye daam gira do."),
     (16.72, 17.64, "Haldi? Free."), (18.14, 19.20, "Mehendi? Free."), (19.60, 20.34, "Pre-wedding shoot?"),
     (20.76, 21.86, "\"Woh bhi kar denge, aunty.\""), (22.38, 25.30, "Shaadi ke din 18 ghante kaam…"),
     (25.40, 28.40, "petrol, assistant, editing nikaal ke,"), (28.44, 30.48, "haath aaye sirf ₹2,000."),
     (31.10, 33.60, "Usi gali mein Kabir bhi photographer tha."), (33.72, 35.85, "Same camera, same shaadiyan…"),
     (35.92, 38.54, "par uske yahan mol-bhaav hota hi nahi tha."), (38.58, 41.20, "Kyunki Kabir ek daam nahi bataata tha…"),
     (41.26, 42.95, "teen package dikhaata tha."), (43.06, 44.56, "Silver… sirf photos."), (45.06, 47.60, "Gold… photos, video aur album."),
     (48.10, 50.58, "Platinum… sab kuch, plus drone."), (51.06, 52.25, "Aur kamaal dekho…"), (52.32, 54.90, "10 mein se 7 log Gold chunte the!"),
     (55.02, 56.90, "Kabir daam nahi girata tha…"), (56.98, 59.45, "bas Gold mein ek cheez jod deta tha…"), (59.50, 61.06, "24 ghante mein teaser."),
     (61.64, 64.50, "Saal ke end mein Rohit ne 60 shaadiyaan ki,"), (64.56, 66.40, "aur thak ke choor ho gaya."),
     (66.54, 68.20, "Kabir ne sirf 30…"), (68.24, 69.90, "aur kamaaya Rohit se double."), (70.50, 71.75, "Rohit ne poocha…"),
     (71.82, 74.20, "\"Bhai, log tujhse bargain kyun nahi karte?\""), (74.80, 76.10, "Kabir muskuraaya…"),
     (76.18, 78.20, "\"Kyunki main sasta nahi bechta.\""), (78.28, 79.60, "\"Main behtar bechta hoon.\""),
     (80.18, 82.40, "Yahi Alex Hormozi ki kitaab,"), (82.40, 84.75, "$100M Offers kehti hai…"), (84.82, 86.15, "daam mat giraao,"),
     (86.20, 87.65, "value itni badhao"), (87.70, 90.16, "ki mol-bhaav ki zaroorat hi na pade."),
     (90.22, 91.35, "Comment kijiye…"), (91.40, 93.50, "kya aapne bhi kabhi aisa kuch try kiya hai?")]
D.set_captions(P, ["₹15,000", "₹2,000", "Rohit", "Kabir", "Mehta aunty", "Free", "18 ghante", "Silver", "Gold", "Platinum",
                   "7", "24 ghante", "60", "30", "double", "sasta", "behtar", "Alex Hormozi", "$100M Offers", "value"])
D.TALK[:] = [("aunty", 0.1, 2.62), ("rohit", 8.08, 8.8), ("rohit", 20.76, 21.86), ("rohit", 71.82, 74.2), ("kabir", 76.18, 79.6)]

CUTS = [0.0, 9.3, 16.7, 22.2, 30.8, 38.56, 42.95, 51.0, 56.95, 61.4, 70.3, 74.6, 80.0, 89.95]
PUNCH = [0.15, 8.1, 17.42, 18.92, 28.44, 45.06, 52.32, 59.5, 68.24, 78.28]
SHOPS = [dict(name="ROHIT CLICKS", tag="Photo • Video • Album", board="#7A4A3A", kind="photo", awning=("#8E5BB8", "#F4F1EA"), shine=0.75),
         dict(name="KABIR STUDIO", tag="Wedding Films", board="#1F4D45", kind="photo", awning=("#2E6F66", "#F4F1EA"), garland=True)]

def street(mode="day"): return D.bg("street" + mode, lambda: WD.street(SHOPS, mode)).copy()
def studio(which, mode="day"):
    def mk():
        im = WD.studio(which, mode); return im
    return D.bg(f"studio{which}{mode}", mk).copy()
COUNTER = None
def counter():
    global COUNTER
    if COUNTER is None: COUNTER = WD.studio_counter()
    return COUNTER

# ---------------------------------------------------------------- inserts
def money_card(img, t, t0):
    c = D.panel(820, 560); d = ImageDraw.Draw(c)
    d.rounded_rectangle((250, 28, 570, 90), 31, fill="#3F3A37"); d.text((410, 60), "SHAADI KA HISAAB", font=F(36, "Semi"), fill="#FFC83D", anchor="mm")
    rows = [("Fees", "₹15,000", "#2E7D4F", 0.0), ("Petrol", "− ₹3,000", "#D8423A", 25.4), ("Assistant", "− ₹5,000", "#D8423A", 26.3), ("Editing", "− ₹5,000", "#D8423A", 27.2)]
    for i, (a, b, col, ts) in enumerate(rows):
        if t >= ts:
            y = 140 + i * 78
            d.text((90, y), a, font=F(46, "Medium"), fill="#4A3A30", anchor="lm"); d.text((730, y), b, font=F(50), fill=col, anchor="rm")
    if t >= 28.44:
        d.line((90, 448, 730, 448), fill="#3A2C24", width=5)
        d.text((90, 505), "Bacha", font=F(52), fill="#3A2C24", anchor="lm"); d.text((730, 505), "₹2,000", font=F(64), fill="#D8423A", anchor="rm")
    D.paste_pop(img, c, t, t0, 540, 640, -1.5)

def tier(img, t, t0, y, name, col, items, hl=False):
    a = pop(t, t0, 0.35)
    if a <= 0: return
    w, h = 880, 220
    c = D.panel(w, h, 28, "#FFFDF6" if not hl else "#FFF6D6"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 260, h), 28, fill=col)
    d.text((130, h / 2), name, font=F(50), fill="#FFFFFF", anchor="mm")
    for k, it in enumerate(items):
        d.text((300, 70 + k * 66), "• " + it, font=F(50, "Medium"), fill="#3A2C24", anchor="lm")
    if hl:
        d.rounded_rectangle((w - 230, h - 76, w - 18, h - 18), 29, fill="#D8423A"); d.text((w - 124, h - 46), "BEST VALUE", font=F(30, "Semi"), fill="#FFFFFF", anchor="mm")
        d.rounded_rectangle((3, 3, w - 3, h - 3), 28, outline="#E0A83A", width=8)
    k = 1.0 + (0.05 * math.sin(t * 5) if hl and t > 51 else 0)
    s = max(0.05, a) * k; c2 = c.resize((int(c.width * s), int(c.height * s)))
    img.alpha_composite(c2, (int(540 - c2.width / 2), int(y - c2.height / 2)))

def people_grid(img, t, t0):
    c = D.panel(900, 420); d = ImageDraw.Draw(c)
    d.text((450, 60), "10 mein se 7 = GOLD", font=F(56), fill="#3A2C24", anchor="mm")
    for k in range(10):
        x = 90 + (k % 5) * 180; y = 170 + (k // 5) * 150
        gold = k < 7 and t > t0 + 0.4 + k * 0.18
        col = "#E0A83A" if gold else "#B9AFA4"
        d.ellipse((x - 28, y - 58, x + 28, y - 2), fill=col, outline="#3A2C24", width=4)
        d.rounded_rectangle((x - 48, y + 4, x + 48, y + 74), 26, fill=col, outline="#3A2C24", width=4)
    D.paste_pop(img, c, t, t0, 540, 560)

def phone_teaser(img, t, t0):
    a = pop(t, t0, 0.4)
    if a <= 0: return
    c = Image.new("RGBA", (440, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 439, 819), 60, fill="#26262E", outline="#2B211C", width=6)
    d.rounded_rectangle((22, 60, 417, 760), 34, fill="#2B1D3F")
    # mini wedding thumbnail inside phone
    th = WD.wedding("night").resize((395, 702)).crop((0, 0, 395, 700))
    c.alpha_composite(th, (22, 60))
    d = ImageDraw.Draw(c)
    d.ellipse((170, 360, 270, 460), fill=(255, 255, 255, 220)); d.polygon([(205, 385), (205, 435), (248, 410)], fill="#D8423A")
    d.rounded_rectangle((60, 640, 380, 720), 20, fill="#D8423A"); d.text((220, 680), "TEASER", font=F(48), fill="#FFFFFF", anchor="mm")
    prog = min(1, max(0, (t - t0) / 3.5)); d.rectangle((40, 740, 40 + 360 * prog, 748), fill="#FFC83D")
    s = max(0.05, a); c = c.resize((int(c.width * s), int(c.height * s)))
    img.alpha_composite(c, (int(540 - c.width / 2), int(800 - c.height / 2)))

def compare(img, t, t0):
    c = D.panel(920, 820); d = ImageDraw.Draw(c)
    d.rounded_rectangle((300, 30, 620, 92), 31, fill="#3F3A37"); d.text((460, 62), "1 SAAL BAAD", font=F(40, "Semi"), fill="#FFC83D", anchor="mm")
    for i, (nm, col, wed, earn, ts) in enumerate([("Rohit", "#5B7FD8", "60 shaadiyaan", 1.0, t0), ("Kabir", "#1F4D45", "30 shaadiyaan", 2.0, 66.54)]):
        if t < ts: continue
        x = 250 + i * 420
        d.text((x, 150), nm, font=F(58), fill=col, anchor="mm")
        d.text((x, 214), wed, font=F(40, "Medium"), fill="#6A5A4E", anchor="mm")
        p = ease((t - max(ts, 68.24 if i == 1 else ts)) / 0.9) if i == 1 else ease((t - ts) / 0.9)
        hgt = 170 * earn * p
        d.rounded_rectangle((x - 90, 740 - hgt, x + 90, 740), 16, fill=col)
        if p > 0.9: d.text((x, 740 - hgt - 40), "₹" + ("1x" if i == 0 else "2x"), font=F(56), fill=col, anchor="mm")
    d.line((80, 742, 840, 742), fill="#3A2C24", width=5)
    D.paste_pop(img, c, t, t0, 540, 760)

# ---------------------------------------------------------------- scenes
def sc_rohit_studio(t, a0):
    img = studio("rohit")
    nod = 10 * math.sin((t - 6.0) * 9) if 6.0 < t < 7.6 else 0
    rp = pose(t, 0.7, "worried" if t < 8.0 else "grin", tilt=nod)
    if 8.08 <= t: rp.update(ra1=150, ra2=-20)  # thumbs up / hand raised
    put(img, "rohit", 1.45, 780, 1860, t, shadow=False, **rp)
    ap = pose(t, 0.2, "happy", la1=110, la2=40) if t < 2.7 else pose(t, 0.2, "smirk")
    put(img, "aunty", 1.5, 300, 1890, t, shadow=False, **ap)
    img.alpha_composite(counter())
    D.card(img, t, 0.9, "MEHTA AUNTY KI DEMAND", "₹15,000 = poori shaadi?", None, 440, "#C2185B", 900)
    D.icon(img, "sweat", 900, 820, t, 5.7, 1.5)
    if t >= 8.08: D.stamp(img, t, 8.1, "HAAN JI!", 1080, 1.4, x=760, size=70)
    return img

def sc_street_rohit(t, a0):
    img = street("day")
    put(img, "rohit", 0.62, 300, 1620, t, **pose(t, 0.4, "happy" if t < 13.6 else "worried"))
    put(img, "kabir", 0.6, 820, 1600, t, **pose(t, 1.1, "neutral"))
    D.name_tag(img, t, 9.75, "Rohit", 300, 1080, "#5B7FD8")
    # price falling
    if t > 14.9:
        p = ease((t - 14.9) / 0.6)
        c = D.panel(560, 240); d = ImageDraw.Draw(c)
        d.text((280, 70), "₹40,000", font=F(64), fill="#B9AFA4", anchor="mm"); d.line((110, 74, 450, 66), fill="#D8423A", width=8)
        d.text((280, 170), "₹15,000", font=F(84), fill="#D8423A", anchor="mm")
        img.alpha_composite(c.rotate(-4 + 6 * p, expand=True, resample=Image.BICUBIC), (250, int(380 + 120 * p)))
    D.icon(img, "?", 420, 1080, t, 12.0, 1.1, dur=2.8)
    return img

def sc_free(t, a0):
    img = D.bg("wed_day", lambda: WD.wedding("day")).copy()
    put(img, "aunty", 0.78, 330, 1760, t, **pose(t, 0.3, "smirk", la1=120 + 10 * math.sin(t * 4), la2=30))
    put(img, "rohit", 0.74, 760, 1760, t, **pose(t, 0.9, "worried", rprop="camera", ra1=40, ra2=70))
    for k, (ts, txt) in enumerate([(16.72, "HALDI"), (18.14, "MEHENDI"), (19.6, "PRE-WEDDING")]):
        if t >= ts:
            a = pop(t, ts, 0.3); c = D.panel(600, 120, 26); d = ImageDraw.Draw(c)
            d.text((30, 60), txt, font=F(52), fill="#3A2C24", anchor="lm")
            d.rounded_rectangle((430, 22, 580, 98), 38, fill="#2E8B57"); d.text((505, 61), "FREE", font=F(44), fill="#FFFFFF", anchor="mm")
            D.paste_pop(img, c, t, ts, 540, 420 + k * 160, -2 + k * 2)
    D.icon(img, "sweat", 860, 1020, t, 20.0, 1.4)
    return img

def sc_wedding_run(t, a0):
    img = D.bg("wed_night", lambda: WD.wedding("night")).copy()
    # guests
    for k, (nm, x) in enumerate([("x_red", 120), ("x_woman", 960), ("x_green", 230), ("x_purple", 850)]):
        put(img, nm, 0.55, x, 1650 + (k % 2) * 40, t, **pose(t, k, "grin"))
    # Rohit running back and forth with camera
    ph = ((t - a0) / 2.4) % 2
    x0, x1 = (200, 880) if ph < 1 else (880, 200)
    D.walker(img, "rohit", t, a0 + (math.floor((t - a0) / 2.4)) * 2.4, x0, x1, 2.4, fy=1760, scale=0.7, mood="worried", seed=0.3, lprop="camera")
    D.flash(img, t, a0 + 0.9); D.flash(img, t, a0 + 3.3); D.flash(img, t, a0 + 5.7)
    if t < 25.3:
        c = D.panel(520, 200); d = ImageDraw.Draw(c)
        d.ellipse((30, 40, 150, 160), fill="#FFFFFF", outline="#3A2C24", width=6)
        ang = (t * 4) % (2 * math.pi); d.line((90, 100, 90 + 44 * math.sin(ang), 100 - 44 * math.cos(ang)), fill="#D8423A", width=6)
        d.text((330, 100), "18 GHANTE", font=F(64), fill="#3A2C24", anchor="mm")
        D.paste_pop(img, c, t, 22.5, 540, 460, -2)
    else:
        money_card(img, t, 25.3)
    if t > 28.6: D.icon(img, "sweat", 540, 980, t, 28.6, 1.6)
    return img

def sc_street_kabir(t, a0):
    img = street("day")
    put(img, "rohit", 0.62, 300, 1620, t, **pose(t, 0.4, "worried"))
    kp = pose(t, 1.1, "grin")
    if t < 33.4: kp.update(ra1=120 + 25 * math.sin(t * 7), ra2=15)
    put(img, "kabir", 0.62, 800, 1610, t, **kp)
    D.name_tag(img, t, 31.6, "Kabir", 800, 1070, "#1F4D45")
    if t >= 33.72:
        for k, x in enumerate((300, 800)):
            c = Image.new("RGBA", (130, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
            d.rounded_rectangle((5, 20, 125, 95), 14, fill="#2B2B2E", outline="#3A2C24", width=4); d.ellipse((40, 30, 90, 80), fill="#55595F", outline="#3A2C24", width=4)
            D.paste_pop(img, c, t, 33.72 + k * 0.5, x, 1000)
    if t >= 36.0: D.stamp(img, t, 36.2, "NO MOL-BHAAV", 420, 2.3, size=70, col="#FFFFFF", bgc="#1F4D45")
    return img

def sc_kabir_studio(t, a0):
    img = studio("kabir")
    kp = pose(t, 0.5, "smirk", la1=95 + 6 * math.sin(t * 3), la2=10)
    put(img, "kabir", 1.45, 700, 1860, t, shadow=False, **kp)
    img.alpha_composite(counter())
    if t > 41.26: D.big_text(img, t, 41.3, "3 PACKAGES", 300, 110, "#FFD54A")
    return img

def sc_tiers(t, a0):
    img = D.bg("plain_k", lambda: WD.plain_bg("#DDEBE4", "#CFE2D8")).copy()
    tier(img, t, 43.06, 520, "SILVER", "#9AA3A8", ["Sirf photos"])
    tier(img, t, 45.06, 790, "GOLD", "#E0A83A", ["Photos + Video", "Sundar album"], hl=True)
    tier(img, t, 48.10, 1060, "PLATINUM", "#6F7BD0", ["Sab kuch", "+ Drone shots"])
    put(img, "kabir", 0.55, 900, 1520, t, **pose(t, 0.5, "grin", la1=100, la2=20))
    return img

def sc_queue(t, a0):
    img = street("day")
    names = ["x_red", "x_woman", "x_green", "x_yellow", "x_blue"]
    for k, nm in enumerate(names):
        put(img, nm, 0.56, 560 + k * 110, 1700 + (k % 2) * 40, t, **pose(t, k, "grin"))
    put(img, "kabir", 0.6, 860, 1560, t, **pose(t, 1.1, "grin"))
    put(img, "rohit", 0.6, 230, 1620, t, **pose(t, 0.4, "shock"))
    if t >= 52.32: people_grid(img, t, 52.32)
    if t >= 55.02: D.icon(img, "!", 230, 1000, t, 55.0, 1.2)
    return img

def sc_teaser(t, a0):
    img = D.bg("wed_night", lambda: WD.wedding("night")).copy()
    img.alpha_composite(Image.new("RGBA", img.size, (20, 10, 30, 90)))
    phone_teaser(img, t, a0 + 0.2)
    if t >= 59.5:
        D.stamp(img, t, 59.5, "24 GHANTE MEIN!", 260, 1.6, size=72)
        D.hearts_rise(img, t, 59.5, 820, 1300)
    return img

def sc_compare(t, a0):
    img = D.bg("plain_c", lambda: WD.plain_bg("#F2E3D2", "#EAD6C0")).copy()
    compare(img, t, 61.64)
    put(img, "rohit", 0.5, 230, 1820, t, **pose(t, 0.4, "sad", eye="sad"))
    if t > 64.56: D.icon(img, "zzz", 250, 1180, t, 64.56, 1.0)
    put(img, "kabir", 0.5, 850, 1820, t, **pose(t, 1.1, "grin"))
    if t > 68.24: D.icon(img, "hearts", 850, 1250, t, 68.3)
    return img

def sc_ask(t, a0):
    img = street("evening")
    x = D.walker(img, "rohit", t, a0, 200, 600, 1.4, fy=1640, scale=0.62, mood="worried", seed=0.4)
    put(img, "kabir", 0.62, 840, 1620, t, **pose(t, 1.1, "happy"))
    if t > 71.8: D.icon(img, "?", 600, 1000, t, 71.8, 1.2)
    return img

def sc_kabir_cu(t, a0):
    img = studio("kabir", "evening")
    put(img, "kabir", 1.6, 540, 1960, t, shadow=False, **pose(t, 0.5, "smirk" if t < 76.1 else "grin", la1=100 if t > 78.2 else 6, la2=40 if t > 78.2 else 0))
    img.alpha_composite(counter())
    if t >= 78.28:
        D.big_text(img, t, 76.4, "SASTA NAHI,", 330, 110, "#FFFFFF")
        D.big_text(img, t, 78.3, "BEHTAR!", 470, 150, "#FFD54A")
        D.sparkle(img, t, [(220, 470), (860, 450)], 30)
    return img

def sc_book(t, a0):
    img = D.bg("plain_b", lambda: WD.plain_bg("#F2E3D2", "#EAD6C0")).copy()
    D.book_card(img, t, a0, "$100M", "OFFERS", "Alex Hormozi",
                [("Daam mat giraao", "Bold"), ("Offer ki value badhao", "Bold"), ("", ""), ("Jab value zyada ho,", "Medium"), ("mol-bhaav khud khatam.", "Medium")])
    return img

def sc_comment(t, a0):
    img = street("morning")
    for k, (nm, x) in enumerate([("rohit", 200), ("aunty", 430), ("kabir", 660), ("x_woman", 880)]):
        wave = 115 + 25 * math.sin(t * 7 + k)
        put(img, nm, 0.62, x, 1760 + (k % 2) * 30, t, **pose(t, k, "grin", ra1=wave, ra2=15))
    D.comment_card(img, t, a0 + 0.1)
    return img

SCENES = [sc_rohit_studio, sc_street_rohit, sc_free, sc_wedding_run, sc_street_kabir, sc_kabir_studio, sc_tiers,
          sc_queue, sc_teaser, sc_compare, sc_ask, sc_kabir_cu, sc_book, sc_comment]

def frame(t):
    i = max(k for k, c in enumerate(CUTS) if c <= t)
    img = SCENES[i](t, CUTS[i])
    return D.finish(img, t, CUTS[i], PUNCH)

SFX_POPS = [0.9, 8.1, 9.75, 14.9, 16.72, 17.42, 18.14, 18.92, 19.6, 22.5, 25.4, 26.3, 27.2, 28.44, 31.6, 33.72, 34.2, 36.2, 41.3,
            43.06, 45.06, 48.1, 52.32, 55.0, 59.5, 61.64, 66.54, 68.24, 71.8, 76.4, 78.3, 90.3]

if __name__ == "__main__":
    out = os.path.join(HERE, "render")
    os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
