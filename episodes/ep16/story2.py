"""Episode 16: Vinod bhai, AC repair, Nagpur. Building a StoryBrand (Donald Miller). One-hero emotional story, 4 changes.
Full narration 84.3 s. No music, SFX 50%, no brand names. All characters new (e16_*, charcheck OK).
Set look: Nagpur flat in summer (split AC, 47° thermometer), Shanti Nagar society gate, Vinod's workshop at night, phone photo cards."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, world9 as W9, char2 as C
from dwb import ease, pop, F
_sp = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E3)
bubble = E3.bubble

TOTAL = 84.6
P = [(0.76, 4.70, "₹50,000 ka season… is baar sirf ₹14,000."), (5.64, 11.30, "Nagpur ki 47 degree garmi mein, Vinod bhai 10 saal se AC theek kar rahe the."),
     (11.68, 12.60, "Kaam pakka tha."), (13.18, 16.50, "Par grahak ko sirf ek cheez dikhti thi… bill."),
     (17.22, 19.90, "Bhatia aunty unki sabse purani grahak thi."), (20.46, 22.60, "Is baar unhone kisi aur ko bula liya."),
     (23.06, 24.96, "Society ke gate pe Vinod bhai ne suna:"), (25.26, 29.50, "\"Vinod mehenga hai… pata nahi andar karta kya hai.\""),
     (30.06, 32.30, "Us raat Vinod bhai ne apna phone dekha."), (32.98, 35.90, "10 saal ka kaam… aur ek bhi photo nahi."),
     (36.36, 37.90, "Agle din se kaam wahi tha."), (38.32, 40.20, "Bas dikhane ka tareeka badal gaya."),
     (40.62, 45.50, "Pehla: kaam se pehle aur baad, filter ki photo, grahak ke phone pe."),
     (45.86, 49.80, "Doosra: kharab part haath mein rakh ke, 2 minute mein samjhaana."),
     (50.02, 52.50, "Teesra: AC pe ek chhota card."), (52.82, 54.90, "Aaj kya kiya, agli service kab."),
     (55.26, 58.20, "Chautha: garmi se pehle, ek reminder call."),
     (58.46, 61.20, "Agli garmi, Bhatia aunty ne khud phone kiya."), (61.50, 64.30, "Aur card dikha ke, 6 padosiyon ko bhi bata diya."),
     (64.66, 67.60, "May ki kamaai ₹14,000 se ₹52,000."), (68.34, 71.50, "Donald Miller ki kitaab \"Building a StoryBrand\" kehti hai:"),
     (71.86, 75.00, "jo grahak samajh nahi paata… woh kharidta nahi."), (75.40, 79.30, "Kyunki bharosa kaam se nahi, dikhne wale kaam se banta hai."),
     (79.66, 81.90, "Aap apna kaam grahak ko kaise dikhate ho?"), (82.38, 84.20, "Comment mein \"DIKHAO\" likho.")]
D.set_captions(P, ["₹50,000", "₹14,000.", "47 degree", "10 saal", "pakka", "bill.", "Bhatia aunty", "kisi aur", "mehenga", "kya hai.",
                   "photo nahi.", "dikhane", "Pehla", "photo,", "Doosra", "2 minute", "Teesra", "card.", "Chautha", "reminder call.",
                   "khud phone", "6 padosiyon", "₹52,000.", "StoryBrand", "kharidta nahi.", "dikhne wale kaam", "DIKHAO"])
TALK = [("e16_neigh1", 25.26, 27.0), ("e16_neigh2", 27.6, 29.5), ("e16_vinod", 45.86, 49.8), ("e16_bhatia", 58.46, 64.3)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]

_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
FLAT = lambda op=False, card=False: cache(f"f{op}{card}", lambda: W9.flat_room("day", op, card))
GATE = lambda: cache("gate", W9.society_gate)
NIGHT = lambda: cache("night", W9.workshop_night)
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#DDEAF3", "#CFDFEA"))
PH = lambda d: cache(f"ph{d}", lambda: W9.photo_card(d))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ inserts
def counter_card(img, t, t0, n_from, n_to, label, y, col, dur=1.4, pre="₹"):
    if t < t0: return
    p = min(1.0, (t - t0) / dur); n = int(n_from + (n_to - n_from) * ease(p))
    c = D.panel(720, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((360, 90), f"{pre}{n:,}", font=F(108), fill=col, anchor="mm"); d.text((360, 172), label, font=F(40, "Semi"), fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, y, -2)

def rule_card(img, t, t0, label, txt, y, col, rot=-1):
    if t < t0: return
    c = D.panel(960, 170, 28, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((22, 30, 270, 140), 22, fill=col)
    d.text((146, 86), label, font=F(44), fill="#FFFFFF", anchor="mm")
    size = 48
    while d.textlength(txt, font=F(size)) > 650: size -= 2
    d.text((292, 86), txt, font=F(size), fill="#3A2C24", anchor="lm")
    D.paste_pop(img, c, t, t0, 540, y, rot)

def photo_pop(img, t, t0, dirty, x, y, rot):
    if t < t0: return
    D.paste_pop(img, PH(dirty), t, t0, x, y, rot)

def bill_card(img, t, t0):
    if t < t0: return
    c = D.panel(420, 260, 20, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((210, 52), "BILL", font=F(56), fill="#3A2C24", anchor="mm")
    for i in range(3): d.line((50, 100 + i * 34, 370, 100 + i * 34), fill="#C9CED3", width=4)
    d.text((210, 218), "₹1,800", font=F(64), fill="#C8323A", anchor="mm")
    D.paste_pop(img, c, t, t0, 760, 620, 4)

def part_in_hand(img, x, y):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 40, y - 70, x + 40, y + 70), 18, fill="#5E6B7A", outline="#4A3A30", width=4)
    d.rectangle((x - 40, y - 30, x + 40, y + 10), fill="#E9B44C")
    d.ellipse((x - 20, y - 90, x + 20, y - 62), fill="#3E3A44")
    d.line((x - 12, y + 70, x - 12, y + 110), fill="#C8323A", width=6); d.line((x + 12, y + 70, x + 12, y + 110), fill="#3E86B8", width=6)

def service_card_zoom(img, t, t0):
    if t < t0: return
    c = D.panel(560, 330, 18, "#FFF8D6"); d = ImageDraw.Draw(c)
    d.text((280, 50), "SERVICE CARD", font=F(46), fill="#C8323A", anchor="mm")
    d.text((40, 120), "Aaj: filter saaf, gas check", font=F(34, "Semi"), fill="#3A2C24")
    d.text((40, 176), "Thanda: 24° tak", font=F(34, "Semi"), fill="#3A2C24")
    d.text((40, 240), "Agli service: MARCH", font=F(38), fill="#2E8B57")
    D.paste_pop(img, c, t, t0, 540, 650, -3)

def keyword_card(img, t, t0, word):
    if t < t0: return
    c = D.panel(820, 260, 34, "#16302B"); d = ImageDraw.Draw(c)
    d.text((410, 70), "Comment mein likho", font=F(46, "Semi"), fill="#FFF8EC", anchor="mm")
    d.rounded_rectangle((150, 112, 670, 228), 24, fill="#F28C28")
    d.text((410, 170), f"\"{word}\"", font=F(88), fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, 540, 700, -2)

# ------------------------------------------------------------------ scenes
def s_open(t):
    img = PLAIN().copy()
    put(img, "e16_vinod", 1.4, 540, 2120, t, "rest" if t < 3 else "facepalm", "sad", 0.4)
    return img

def s_heat(t):
    img = FLAT().copy()
    put(img, "e16_vinod", 0.95, 800, 1520, t, cyc(t, ["show", "explain", "point"], 2.2), "happy", 0.4)
    return img

def s_bill(t):
    img = FLAT().copy()
    put(img, "e16_vinod", 0.9, 820, 1500, t, "point", "neutral", 0.4, back=True)
    put(img, "e16_bhatia", 0.95, 330, 1780, t, "rest" if t < 14.5 else "show", "neutral" if t < 14 else "worried", 1.5)
    return img

def s_other(t):
    img = GATE().copy()
    put(img, "e16_bhatia", 0.78, 560, 1620, t, "phone", "neutral", 1.5, rprop="phone")
    put(img, "e16_vinod", 1.1, 230, 2140, t, "rest", "sad", 0.4, back=True)
    return img

def s_gate(t):
    img = GATE().copy()
    put(img, "e16_neigh1", 0.8, 420, 1650, t, "explain" if t < 27.5 else "rest", "neutral", 2.2)
    put(img, "e16_neigh2", 0.82, 700, 1650, t, "rest" if t < 27.5 else "explain", "smug" if t > 27.5 else "neutral", 3.1)
    put(img, "e16_vinod", 1.15, 160, 2160, t, "rest", "sad", 0.4, back=True)
    return img

def s_night(t):
    img = NIGHT().copy()
    put(img, "e16_vinod", 1.05, 480, 1560, t, "phone", "sad", 0.4, rprop="phone")
    return img

def s_turn(t):
    img = PLAIN2().copy()
    put(img, "e16_vinod", 1.35, 540, 2120, t, "think" if t < 38.3 else "explain", "neutral" if t < 38.3 else "happy", 0.4)
    return img

def s_photo(t):
    img = FLAT(True).copy()
    put(img, "e16_neigh1", 0.95, 300, 1780, t, cyc(t, ["rest", "think"], 2.4), "neutral" if t < 44 else "happy", 2.2)
    put(img, "e16_vinod", 0.95, 760, 1760, t, "phone", "happy", 0.4, rprop="phone")
    return img

def s_part(t):
    img = FLAT(True).copy()
    put(img, "e16_neigh2", 0.95, 300, 1780, t, cyc(t, ["rest", "think", "point"], 2.0), "happy", 3.1)
    put(img, "e16_vinod", 0.95, 760, 1760, t, "show", "happy", 0.4)
    part_in_hand(img, 985, 1345)
    return img

def s_card(t):
    img = FLAT(False, True).copy()
    put(img, "e16_vinod", 0.95, 560, 1560, t, "point", "happy", 0.4)
    return img

def s_call(t):
    img = NIGHT().copy()
    img.alpha_composite(Image.new("RGBA", img.size, (255, 230, 170, 70)))   # daytime in the workshop
    put(img, "e16_vinod", 1.05, 480, 1560, t, "phone", "happy", 0.4, rprop="phone")
    return img

def s_return(t):
    img = GATE().copy()
    if t < 61.4:
        put(img, "e16_bhatia", 0.95, 540, 1760, t, "phone", "happy", 1.5, rprop="phone")
    else:
        put(img, "e16_neigh1", 0.72, 250, 1620, t, "think", "happy", 2.2)
        put(img, "e16_neigh2", 0.74, 830, 1620, t, "cheer" if t > 63 else "rest", "happy", 3.1)
        put(img, "e16_bhatia", 0.95, 540, 1760, t, "show", "happy", 1.5)
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e16_vinod", 0.95, 540, 2060, t, "cheer" if t > 66.5 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 68.4, "BUILDING A", "STORYBRAND", "Donald Miller",
                [("Jo grahak samajh nahi paata,", "Bold"), ("woh kharidta nahi.", "Bold")], c1="#F28C28", c2="#3E7A72")
    return img

def s_end(t):
    img = FLAT(False, True).copy()
    put(img, "e16_bhatia", 0.92, 330, 1780, t, cyc(t, ["wave", "explain"], 2.4, 1.0), "happy", 1.5)
    put(img, "e16_vinod", 0.95, 770, 1780, t, cyc(t, ["wave", "explain"], 2.6), "happy", 0.4)
    return img

SHOTS = [(0.0, s_open, 1.0, 1.08, 540, 540, 980, 1000), (5.6, s_heat, 1.1, 1.0, 600, 540, 1000, 960),
         (11.6, s_bill, 1.0, 1.08, 540, 540, 960, 980), (17.1, s_other, 1.06, 1.0, 540, 540, 1000, 960),
         (22.9, s_gate, 1.0, 1.1, 540, 560, 980, 960), (30.0, s_night, 1.1, 1.0, 520, 540, 960, 960),
         (36.3, s_turn, 1.0, 1.06, 540, 540, 960, 960), (40.6, s_photo, 1.0, 1.06, 540, 540, 980, 960),
         (45.8, s_part, 1.06, 1.0, 540, 540, 980, 960), (50.0, s_card, 1.0, 1.08, 540, 540, 940, 900),
         (55.2, s_call, 1.06, 1.0, 520, 540, 960, 960), (58.4, s_return, 1.0, 1.08, 540, 540, 980, 980),
         (64.6, s_result, 1.0, 1.04, 540, 540, 960, 940), (68.3, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (75.4, s_end, 1.1, 1.0, 540, 540, 1000, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [4.22, 6.32, 16.14, 21.68, 26.34, 35.2, 38.58, 40.62, 45.86, 50.02, 55.26, 62.68, 67.02, 77.56]

def overlays(img, t):
    if t < 5.6:
        counter_card(img, t, 0.8, 50000, 14000, "IS SEASON KI KAMAAI", 330, "#E25D5D", 3.4)
    if 5.6 <= t < 11.6:
        D.label(img, "NAGPUR · 47° GARMI", t, 5.7, y=300)
        D.name_tag(img, t, 8.3, "Vinod bhai · AC repair, 10 saal", 540, 1160, "#F28C28")
    if 11.6 <= t < 17.1:
        if t >= 13.2: bill_card(img, t, 13.2)
        if t >= 16.14: D.stamp(img, t, 16.16, "SIRF BILL DIKHTA THA", 470, 2.0, x=540, size=66, col="#FFFFFF", bgc="#E25D5D")
    if 17.1 <= t < 22.9:
        D.label(img, "BHATIA AUNTY · SABSE PURANI GRAHAK", t, 17.25, y=300)
        if t >= 21.68: D.stamp(img, t, 21.7, "KISI AUR KO BULAYA", 520, 2.0, x=540, size=64, col="#FFFFFF", bgc="#C8323A")
    if 22.9 <= t < 30.0:
        if 25.26 <= t < 27.6: bubble(img, t, 25.3, "Vinod mehenga hai…", 420, 760, "#FFFFFF", tail="left")
        if t >= 27.6: bubble(img, t, 27.64, "Pata nahi andar karta kya hai.", 650, 760, "#FFF1C9", tail="right")
    if 30.0 <= t < 36.3 and t >= 32.98:
        c = D.panel(820, 210, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
        d.text((410, 74), "10 SAAL KA KAAM", font=F(66), fill="#3E7A72", anchor="mm"); d.text((410, 150), "0 PHOTO", font=F(76), fill="#E25D5D", anchor="mm")
        D.paste_pop(img, c, t, 33.0, 540, 400, -2)
    if 36.3 <= t < 40.6:
        D.label(img, "KAAM WAHI · DIKHANE KA TAREEKA NAYA", t, 36.4, y=300)
    if 40.6 <= t < 45.8:
        rule_card(img, t, 40.65, "PEHLA", "Pehle aur baad ki photo, grahak ke phone pe", 300, "#F28C28")
        photo_pop(img, t, 42.4, True, 300, 560, -5)
        photo_pop(img, t, 43.2, False, 780, 560, 5)
    if 45.8 <= t < 50.0:
        rule_card(img, t, 45.9, "DOOSRA", "Kharab part haath mein, 2 minute mein samjhao", 300, "#3E7A72")
    if 50.0 <= t < 55.2:
        rule_card(img, t, 50.05, "TEESRA", "AC pe chhota card", 300, "#E9A23B")
        service_card_zoom(img, t, 52.82)
    if 55.2 <= t < 58.4:
        rule_card(img, t, 55.3, "CHAUTHA", "Garmi se pehle reminder call", 300, "#8E7CC3")
    if 58.4 <= t < 64.6:
        D.label(img, "AGLI GARMI", t, 58.5, y=300)
        if t >= 62.68: D.stamp(img, t, 62.7, "+6 PADOSI", 520, 2.0, x=540, size=86, col="#FFFFFF", bgc="#2E8B57")
    if 64.6 <= t < 68.3:
        counter_card(img, t, 64.7, 14000, 52000, "MAY KI KAMAAI", 400, "#2E8B57", 2.2)
    if t >= 75.4:
        D.big_text(img, t, 75.8, "KAAM SE NAHI,", 300, 104, "#FFFFFF")
        if t >= 77.56: D.big_text(img, t, 77.58, "DIKHNE WALE KAAM SE.", 420, 86, "#FFD54A")
        if t >= 79.66: keyword_card(img, t, 79.7, "DIKHAO")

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

SFX_POPS = [0.8, 5.7, 8.3, 13.2, 16.16, 17.25, 21.7, 25.3, 27.64, 33.0, 36.4, 40.65, 42.4, 43.2, 45.9, 50.05, 52.82, 55.3,
            58.5, 62.7, 64.7, 68.4, 75.8, 77.58, 79.7]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
