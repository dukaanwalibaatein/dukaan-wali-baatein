"""Episode 13: Deepak ki medical dukaan aur Rawat uncle. The Checklist Manifesto (Atul Gawande). One-hero emotional story.
Full owner-approved narration, 105 s (owner: do not shorten). No music, SFX 50%, no brand names.
Set look: Deepak Medical sky/tiles/teal (day + night), rainy shop-front night, Rawat uncle's living room, sky/blush cards."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world3 as W3, world5 as W5, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 105.4
P = [(0.08, 2.44, "₹80,000 ki dawaiyan shelf pe expire ho gayi…"), (3.32, 5.88, "aur jo 1 dawai chahiye thi, wahi khatam thi."),
     (6.74, 8.34, "Deepak ki chhoti si medical dukaan."), (9.40, 10.78, "Shelf pe 2,000 cheezein."),
     (11.84, 14.38, "Har cheez rakhta tha… \"koi khaali haath na jaaye.\""), (15.36, 18.76, "Ek baarish wali raat, Rawat uncle ka pota bhaagta hua aaya."),
     (19.72, 22.42, "\"Bhaiya, Dadu ki BP ki goli… abhi chahiye.\""), (23.70, 24.84, "Deepak ne har dabba dekha."), (25.92, 26.40, "Khatam."),
     (26.88, 30.66, "Ladka bheegta hua 6 km door hospital tak cycle chala ke gaya."), (31.52, 32.90, "Agli subah Rawat uncle aaye."),
     (33.80, 35.14, "Chupchaap purana udhaar chukaya…"), (36.02, 38.72, "aur bole, \"Ab hospital wale se le lunga, beta.\""),
     (40.64, 42.52, "Us raat Deepak ne apna register khola."), (43.56, 46.06, "Saari bikri sirf 50 dawaiyon se aati thi."),
     (46.82, 48.36, "Phir Deepak ne naya tareeka nikala."), (49.30, 51.70, "Pehla… sab kuch mat rakho."),
     (51.70, 54.64, "Bas woh 50 dawaiyan, jo log sach mein maangte hain."), (55.46, 58.96, "Doosra… roz shaam 5 minute, register haath mein."),
     (59.60, 61.40, "10 se kam bacha? Order abhi."), (62.34, 64.68, "Teesra… customer ka intezaar mat karo."),
     (65.48, 67.00, "3 din pehle khud phone karo."), (67.78, 70.06, "3 mahine baad, Deepak ne khud phone kiya:"),
     (70.92, 74.38, "\"Uncle, aapki goli parson khatam hogi. Ghar bhijwa doon?\""), (75.84, 76.50, "Uncle hans pade…"),
     (77.22, 77.80, "\"Bhijwa de, beta.\""), (78.70, 81.76, "Expiry ka nuksaan ₹80,000 se sirf ₹8,000."),
     (82.78, 86.14, "Aur 120 parivaar ab sirf Deepak se dawai lete hain."),
     (86.88, 90.12, "Atul Gawande ki kitaab \"The Checklist Manifesto\" kehti hai:"), (90.96, 93.44, "badi galtiyan chhoti checklist se rukti hain."),
     (94.20, 98.18, "Kyunki… dukaan maal se nahi, bharose se chalti hai."), (99.12, 102.16, "Aapke kis customer ko aapki sabse zyada zaroorat hai?"),
     (102.88, 104.30, "Comment mein \"BHAROSA\" likho.")]
D.set_captions(P, ["₹80,000", "1 dawai", "khatam", "2,000", "baarish", "BP ki goli", "Khatam.", "6 km", "Chupchaap", "hospital",
                   "50 dawaiyon", "naya tareeka", "Pehla", "Doosra", "Teesra", "5 minute", "Order abhi", "3 din pehle", "3 mahine",
                   "Bhijwa de", "₹8,000", "120 parivaar", "Checklist", "bharose", "BHAROSA"])
TALK = [("pota", 19.72, 22.42), ("rawat", 37.02, 38.72), ("deepak", 70.92, 74.38), ("rawat", 77.22, 77.80)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
SHOP = lambda m="day", gap=False: cache(f"s{m}{gap}", lambda: W5.pharmacy_room(m, gap=gap))
SHOPBLUR = lambda: cache("sb", lambda: SHOP("day").filter(ImageFilter.GaussianBlur(8)))
CNT = lambda m="day", reg=False, top=False: cache(f"c{m}{reg}{top}", lambda: W5.pharmacy_counter_fg(1420, m, reg, top))
FRONT = lambda: cache("front", W5.pharmacy_front_night)
HOME = lambda: cache("home", lambda: W2.living_room("evening"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#DDEAF3", "#CFDFEA"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#F6DDE2", "#EDCDD4"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def loss_banner(img, t):
    sh = 3 * math.sin(t * 40) if t < 1.2 else 0
    c = D.panel(920, 250, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((460, 96), "₹80,000 KI DAWAI EXPIRE", font=F(74), fill="#D8423A", anchor="mm")
    if t >= 3.32: d.text((460, 192), "par 1 zaroori goli: KHATAM", font=F(48, "Semi"), fill="#3A2C24", anchor="mm")
    img.alpha_composite(c.rotate(-2, expand=True, resample=Image.BICUBIC), (int(60 + sh), 230))

def expired_boxes(img, t):
    """Cartons with a red EXP stamp sliding into a bin in the foreground."""
    s = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((80, 1500, 520, 1920), 20, fill="#B98556", outline="#3A2C24", width=5)
    for k in range(7):
        ph = (t * 0.9 + k * 0.33) % 2.2
        x = 140 + (k * 57) % 300; y = 1250 + min(ph, 1.0) * 300
        d.rounded_rectangle((x, y, x + 110, y + 80), 8, fill=["#FFFFFF", "#F7E3B5", "#E3F0E6"][k % 3], outline="#3A2C24", width=3)
        d.text((x + 55, y + 40), "EXP", font=F(30), fill="#D8423A", anchor="mm")
    img.alpha_composite(s)

def rule_card(img, t, t0, label, txt, y, col):
    c = D.panel(900, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 230, 140), 22, fill=col)
    d.text((126, 86), label, font=F(46), fill="#FFFFFF", anchor="mm")
    size = 52
    while d.textlength(txt, font=F(size)) > 630: size -= 2
    d.text((256, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, [-1, 1, -1][["PEHLA", "DOOSRA", "TEESRA"].index(label)])

def counter_card(img, t, t0, n_from, n_to, label, y=360, col="#3E7A72", dur=1.6, fmt="{:,}"):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    c = D.panel(600, 190, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((300, 82), fmt.format(n), font=F(104), fill=col, anchor="mm")
    d.text((300, 156), label, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def result_card(img, t, t0):
    c = D.panel(880, 760, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((260, 30, 620, 96), 33, fill="#3F3A37"); d.text((440, 64), "EXPIRY KA NUKSAAN", font=F(38, "Semi"), fill="#FFC83D", anchor="mm")
    e = t - t0
    v = 80000 - int(72000 * ease(min(1, max(0, (e - 0.8) / 1.4))))
    d.text((440, 200), f"₹{v:,}", font=F(120), fill="#D8423A" if v > 20000 else "#2E8B57", anchor="mm")
    hb = 300; bw = 160
    d.rounded_rectangle((210, 290 + (hb - hb), 210 + bw, 290 + hb), 12, fill="#F3B5B0")
    hh = int(hb * v / 80000); d.rounded_rectangle((510, 290 + hb - hh, 510 + bw, 290 + hb), 12, fill="#8FCB8A" if v < 20000 else "#F3B5B0")
    d.text((290, 615), "PEHLE", font=F(34, "Semi"), fill="#6A5A4E", anchor="mm"); d.text((590, 615), "AB", font=F(34, "Semi"), fill="#6A5A4E", anchor="mm")
    if t >= 82.78:
        d.text((440, 700), "+ 120 PARIVAAR, SIRF DEEPAK SE", font=F(44), fill="#3E7A72", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 760, -1)

def keyword_card(img, t, t0, word):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((150, 112, 670, 228), 24, fill="#E0803E")
    d.text((410, 170), f"\"{word}\"", font=F(92), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 620, -2)

# ------------------------------------------------------------------ scenes
def s_loss(t):
    img = SHOPBLUR().copy()
    put(img, "deepak", 1.5, 640, 2000, t, "facepalm" if t > 3.3 else "show", "sad" if t > 3.3 else "worried", 0.4)
    expired_boxes(img, t); return img

def s_shop(t):
    img = SHOP("day").copy()
    put(img, "deepak", 1.0, 540, 1580, t, "explain" if t < 11.8 else "wave", "happy", 0.4)
    img.alpha_composite(CNT()); return img

def s_rain(t):
    img = FRONT().copy(); W3.rain(img, t, 160)
    put(img, "pota", 1.15, 540, 2050, t, "phone" if t < 19.7 else "explain", "worried", 1.2)
    W3.rain(img, t + 0.37, 80); return img

def s_search(t):
    img = SHOP("night", True).copy()
    put(img, "deepak", 1.0, 760, 1600, t, "think" if t < 25.9 else "facepalm", "worried" if t < 25.9 else "sad", 0.4, back=(t < 24.9))
    img.alpha_composite(CNT("night")); return img

def s_cycle(t):
    img = FRONT().copy()
    x = 540 + (t - 26.8) * 40
    put(img, "pota", 0.7, x, 1720, t, "rest", "sad", 1.2, back=True)
    W3.rain(img, t, 200); return img

def s_morning(t):
    img = SHOP("day").copy()
    put(img, "deepak", 0.95, 790, 1600, t, "rest", "sad", 0.4)
    put(img, "rawat", 1.0, 320, 1620, t, "show" if t < 36 else "rest", "sad", 0.8, rprop="money" if t < 36 else "")
    img.alpha_composite(CNT()); return img

def s_register(t):
    img = SHOP("night").copy()
    put(img, "deepak", 1.05, 560, 1660, t, "write", "tired" if t < 43.5 else "neutral", 0.4)
    img.alpha_composite(CNT("night", True)); return img

def s_rules(t):
    img = PLAIN().copy()
    put(img, "deepak", 1.35, 760, 2140, t, "explain", "happy" if t > 49.3 else "neutral", 0.4)
    return img

def s_call(t):
    a = SHOP("day").copy()
    put(a, "deepak", 0.9, 540, 1580, t, "phone", "happy", 0.4, rprop="phone")
    a.alpha_composite(CNT("day", False, True))
    b = HOME().copy()
    put(b, "rawat", 0.95, 540, 1640, t, "phone", "happy" if t > 74.4 else "neutral", 0.8, rprop="phone")
    a = a.crop((0, 560, 1080, 1520)); b = b.crop((0, 600, 1080, 1560))
    img = Image.new("RGBA", (1080, 1920)); img.paste(a, (0, 0)); img.paste(b, (0, 960))
    ImageDraw.Draw(img).rectangle((0, 952, 1080, 968), fill="#FFFDF4")
    return img

def s_result(t):
    img = PLAIN2().copy()
    put(img, "deepak", 0.95, 540, 2020, t, "cheer" if t > 81.8 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 86.9, "THE CHECKLIST", "MANIFESTO", "Atul Gawande",
                [("Badi galtiyan", "Bold"), ("chhoti checklist se rukti hain.", "Bold")], c1="#2E8B57", c2="#3E86B8")
    return img

def s_end(t):
    img = SHOP("day").copy()
    put(img, "rawat", 0.95, 290, 1620, t, "wave", "happy", 0.8)
    put(img, "pota", 0.66, 500, 1660, t, "wave", "happy", 1.2)
    put(img, "deepak", 0.95, 800, 1600, t, "wave", "happy", 0.4)
    img.alpha_composite(CNT("day", False, True)); return img

SHOTS = [(0.0, s_loss, 1.0, 1.08, 540, 540, 980, 1000), (6.6, s_shop, 1.12, 1.0, 540, 540, 960, 960),
         (15.2, s_rain, 1.0, 1.14, 540, 540, 980, 940), (23.6, s_search, 1.0, 1.2, 540, 600, 940, 900),
         (26.8, s_cycle, 1.0, 1.1, 540, 600, 960, 980), (31.4, s_morning, 1.1, 1.0, 520, 540, 960, 960),
         (40.5, s_register, 1.18, 1.04, 560, 540, 980, 960), (46.7, s_rules, 1.0, 1.04, 540, 560, 960, 960),
         (67.7, s_call, 1.02, 1.0, 540, 540, 960, 960), (78.6, s_result, 1.0, 1.05, 540, 540, 960, 940),
         (86.8, s_book, 1.0, 1.04, 540, 540, 960, 940), (94.1, s_end, 1.12, 1.0, 540, 540, 940, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [3.32, 25.92, 38.0, 43.56, 49.3, 55.46, 62.34, 74.4, 80.1, 97.14]

def overlays(img, t):
    if t < 6.6: loss_banner(img, t)
    if 6.6 <= t < 15.2:
        D.name_tag(img, t, 6.8, "Deepak · medical dukaan", 540, 250, "#2E8B57")
        counter_card(img, t, 9.4, 0, 2000, "CHEEZEIN SHELF PE", 430, "#3E7A72", 1.2)
        if t >= 11.84: bubble(img, t, 11.9, "Koi khaali haath na jaaye!", 680, 640, "#FFFFFF", tail="left")
    if 15.2 <= t < 23.6:
        D.label(img, "EK BAARISH WALI RAAT", t, 15.4, y=300)
        if t >= 19.72: bubble(img, t, 19.75, "Bhaiya, Dadu ki BP ki goli… abhi chahiye!", 540, 480, "#FFF1C9", tail="left")
    if 23.6 <= t < 26.8 and t >= 25.92:
        D.stamp(img, t, 25.94, "KHATAM", 760, 1.6, x=540, size=110, col="#FFFFFF", bgc="#D8423A")
    if 26.8 <= t < 31.4: D.label(img, "6 KM · BAARISH MEIN · CYCLE SE", t, 27.0, y=300)
    if 31.4 <= t < 40.5:
        D.label(img, "AGLI SUBAH", t, 31.55, y=300)
        if t >= 36.02: bubble(img, t, 36.05, "Ab hospital wale se le lunga, beta.", 420, 520, "#FFFFFF", tail="right")
    if 40.5 <= t < 46.7 and t >= 43.56:
        c = D.panel(800, 200, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
        d.text((400, 74), "50 DAWAI", font=F(88), fill="#2E8B57", anchor="mm"); d.text((400, 152), "= saari bikri", font=F(46, "Semi"), fill="#3A2C24", anchor="mm")
        D.paste_pop(img, c, t, 43.6, 540, 360, -2)
    if 46.7 <= t < 67.7:
        D.label(img, "PHIR DEEPAK NE NAYA TAREEKA NIKALA", t, 46.85, y=300)
        if t >= 49.3: rule_card(img, t, 49.3, "PEHLA", "Sirf woh 50, jo log maangte hain", 470, "#2E8B57")
        if t >= 55.46: rule_card(img, t, 55.46, "DOOSRA", "Roz shaam 5 min · 10 se kam? Order", 670, "#3E86B8")
        if t >= 62.34: rule_card(img, t, 62.34, "TEESRA", "3 din pehle khud phone", 870, "#D9774B")
    if 67.7 <= t < 78.6:
        D.label(img, "3 MAHINE BAAD", t, 67.85, y=120)
        if t >= 70.92: bubble(img, t, 70.95, "Uncle, goli parson khatam hogi. Ghar bhijwa doon?", 540, 340, "#FFFFFF", tail="left")
        if t >= 77.22: bubble(img, t, 77.25, "Bhijwa de, beta!", 700, 1280, "#FFF1C9", tail="right")
    if 78.6 <= t < 86.8: result_card(img, t, 78.7)
    if t >= 94.1:
        D.big_text(img, t, 94.25, "MAAL SE NAHI,", 300, 104, "#FFFFFF")
        if t >= 97.14: D.big_text(img, t, 97.16, "BHAROSE SE.", 420, 120, "#FFD54A")
        if t >= 99.12: keyword_card(img, t, 99.2, "BHAROSA")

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

SFX_POPS = [0.08, 3.32, 6.8, 9.4, 11.9, 15.4, 19.75, 25.94, 27.0, 31.55, 36.05, 43.6, 46.85, 49.3, 55.46, 62.34, 67.85, 70.95,
            77.25, 78.7, 82.78, 86.9, 94.25, 97.16, 99.2]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
