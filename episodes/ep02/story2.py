"""Episode 2 (v2 style): ₹15,000 mein poori shaadi? DukaanDidi-style characters, Chaipter-style depth, camera moves."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, world2 as W2, char2 as C
from dwb import ease, pop, F
import story as OLD   # reuse phrases, captions, inserts (money card, tiers, grid, phone, compare)

TOTAL = OLD.TOTAL
D.set_captions(OLD.P, ["₹15,000", "₹2,000", "Rohit", "Kabir", "Mehta aunty", "Free", "18 ghante", "Silver", "Gold", "Platinum",
                       "7", "24 ghante", "60", "30", "double", "sasta", "behtar", "Alex Hormozi", "$100M Offers", "value"])
TALK = [("aunty", 0.1, 2.62), ("rohit", 8.08, 8.8), ("rohit", 20.76, 21.86), ("rohit", 71.82, 74.2), ("kabir", 76.18, 79.6)]
def talking(name, t): return any(w == name and a <= t <= b for w, a, b in TALK)

# shots: (start, scene fn, camera (z0, z1, x0, x1, y))
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
R_ROOM = lambda: cache("rroom", lambda: W2.room("ROHIT CLICKS", "#8E7CC3", "frames", seed=2))
R_BLUR = lambda: cache("rblur", lambda: R_ROOM().filter(ImageFilter.GaussianBlur(7)))
K_ROOM = lambda: cache("kroom", lambda: W2.room_with_board("KABIR STUDIO", "#3E7A72", "frames", "PACKAGES",
                                                       [("SILVER", "#9AA3A8"), ("GOLD", "#D9A43A"), ("PLATINUM", "#7E78C8")]))
K_BLUR = lambda: cache("kblur", lambda: K_ROOM().filter(ImageFilter.GaussianBlur(7)))
CNT = lambda: cache("cnt", lambda: W2.counter_fg(1300))
CNT_LOW = lambda: cache("cntl", lambda: W2.counter_fg(1580, items="none"))
R_FRONT = lambda m="day": cache("rf" + m, lambda: W2.storefront_bg("ROHIT CLICKS", "#8E7CC3", "Photo • Video • Album", mode=m,
                                                                 right_neighbor=("KABIR", "#3E7A72")))
K_FRONT = lambda m="day": cache("kf" + m, lambda: W2.storefront_bg("KABIR STUDIO", "#3E7A72", "Wedding Films", mode=m, seed=6,
                                                                 left_neighbor=("ROHIT", "#8E7CC3")))
FRAME_R = lambda: cache("frr", lambda: W2.facade_frame(("#8E7CC3", "#FBF6EC"), garland=False))
FRAME_K = lambda: cache("frk", lambda: W2.facade_frame(("#3E7A72", "#FBF6EC"), garland=True))
VEN = lambda m: cache("ven" + m, lambda: W2.venue(m))
PLAIN = lambda: cache("plain", lambda: W2.plain())

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking(name, t), seed=seed, **kw)
    im = C.render(name, scale, back=back, **a)
    img.alpha_composite(im, (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

# ------------------------------------------------------------------ scenes
def s_ots_rohit(t):
    img = R_ROOM().copy()
    put(img, "rohit", 1.05, 560, 1420, t, "counter" if t < 2.6 else "think", "neutral" if t < 2.6 else "worried", 0.3)
    img.alpha_composite(CNT())
    put(img, "aunty", 1.45, 170, 2080, t, back=True, seed=1.0)
    return img

def s_cu_aunty(t):
    img = R_BLUR().copy()
    put(img, "aunty", 1.75, 540, 1850, t, "explain", "smug", 1.0)
    img.alpha_composite(CNT_LOW())
    return img

def s_cu_rohit(t):
    img = R_BLUR().copy()
    if t < 8.0: put(img, "rohit", 1.75, 540, 1850, t, "think", "worried", 0.3)
    else: put(img, "rohit", 1.75, 540, 1850, t, "wave", "happy", 0.3)
    img.alpha_composite(CNT_LOW())
    return img

def s_front_rohit(t):
    img = R_FRONT().copy()
    put(img, "rohit", 0.92, 540, 1440, t, "counter" if t < 13.6 else "shrug", "happy" if t < 13.6 else "worried", 0.3)
    img.alpha_composite(FRAME_R())
    return img

def s_venue_free(t):
    img = VEN("day").copy()
    put(img, "aunty", 1.15, 330, 2050, t, "explain", "smug", 1.0)
    put(img, "rohit", 1.1, 790, 2060, t, "hold", "worried", 0.3, rprop="camera")
    return img

def s_venue_run(t):
    img = VEN("night").copy()
    # Rohit shooting, swaying left-right as he moves around
    x = 540 + 160 * math.sin((t - 22.2) * 1.3)
    put(img, "rohit", 1.0, x, 1900, t, "show", "tired" if t > 25 else "worried", 0.3, rprop="camera")
    for k, (nm, xx) in enumerate([("cust1", 140), ("cust2", 940)]):
        put(img, nm, 1.25, xx, 2200, t, back=True, seed=k)
    return img

def s_front_kabir(t):
    img = K_FRONT().copy()
    put(img, "kabir", 0.92, 540, 1440, t, "wave" if t < 33.6 else "cross", "happy" if t < 33.6 else "smug", 1.1)
    img.alpha_composite(FRAME_K())
    return img

def s_kabir_board(t):
    img = K_ROOM().copy()
    put(img, "kabir", 1.0, 760, 1420, t, "point" if t > 39.5 else "counter", "smug", 1.1)
    img.alpha_composite(CNT())
    return img

def s_tiers(t):
    img = PLAIN().copy()
    OLD.tier(img, t, 43.06, 470, "SILVER", "#9AA3A8", ["Sirf photos"])
    OLD.tier(img, t, 45.06, 740, "GOLD", "#D9A43A", ["Photos + Video", "Sundar album"], hl=True)
    OLD.tier(img, t, 48.10, 1010, "PLATINUM", "#7E78C8", ["Sab kuch", "+ Drone shots"])
    put(img, "kabir", 0.62, 860, 1560, t, "point", "happy", 1.1)
    return img

def s_ots_kabir(t):
    img = K_ROOM().copy()
    put(img, "kabir", 1.0, 560, 1420, t, "explain" if t < 55 else "cross", "happy" if t < 55 else "smug", 1.1)
    img.alpha_composite(CNT())
    put(img, "cust1", 1.35, 170, 2080, t, back=True, seed=0.2)
    put(img, "cust2", 1.35, 920, 2100, t, back=True, seed=0.8)
    return img

def s_teaser(t):
    img = VEN("night").copy()
    img.alpha_composite(Image.new("RGBA", img.size, (30, 15, 35, 110)))
    OLD.phone_teaser(img, t, 57.15)
    if t >= 59.5:
        D.stamp(img, t, 59.5, "24 GHANTE MEIN!", 260, 1.6, size=72)
        D.hearts_rise(img, t, 59.5, 820, 1300)
    return img

def s_compare(t):
    img = PLAIN().copy()
    OLD.compare(img, t, 61.64)
    put(img, "rohit", 0.75, 270, 1960, t, "rest", "tired", 0.3)
    put(img, "kabir", 0.75, 810, 1960, t, "cross" if t < 68.2 else "cheer", "smug" if t < 68.2 else "happy", 1.1)
    if t > 64.56: D.icon(img, "zzz", 300, 1280, t, 64.56, 1.0)
    return img

def s_ots_ask(t):
    img = K_ROOM().copy()
    put(img, "kabir", 1.0, 600, 1420, t, "counter", "happy", 1.1)
    img.alpha_composite(CNT())
    put(img, "rohit", 1.45, 200, 2080, t, back=True, seed=0.3)
    if t > 71.8: D.icon(img, "?", 260, 1150, t, 71.8, 1.2)
    return img

def s_cu_kabir(t):
    img = K_BLUR().copy()
    put(img, "kabir", 1.8, 540, 1860, t, "explain" if t > 76.1 else "cross", "smug" if t < 76.1 else "happy", 1.1)
    img.alpha_composite(CNT_LOW())
    if t >= 78.28:
        D.big_text(img, t, 76.4, "SASTA NAHI,", 300, 104, "#FFFFFF")
        D.big_text(img, t, 78.3, "BEHTAR!", 440, 150, "#FFD54A")
        D.sparkle(img, t, [(200, 440), (880, 420)], 30)
    return img

def s_book(t):
    img = PLAIN().copy()
    D.book_card(img, t, 80.0, "$100M", "OFFERS", "Alex Hormozi",
                [("Daam mat giraao", "Bold"), ("Offer ki value badhao", "Bold"), ("", ""), ("Jab value zyada ho,", "Medium"), ("mol-bhaav khud khatam.", "Medium")])
    return img

def s_comment(t):
    img = R_FRONT("morning").copy()
    img.alpha_composite(FRAME_R())
    for k, (nm, x) in enumerate([("rohit", 200), ("aunty", 540), ("kabir", 880)]):
        put(img, nm, 0.9, x, 2150, t, "wave", "happy", k * 0.7)
    D.comment_card(img, t, 90.05, y=640)
    return img

# (start, fn, z0, z1, x0, x1, y0, y1)
SHOTS = [(0.0, s_ots_rohit, 1.0, 1.1, 520, 600, 900, 900), (3.1, s_cu_aunty, 1.08, 1.0, 560, 520, 800, 820),
         (5.5, s_cu_rohit, 1.0, 1.08, 500, 560, 820, 780), (9.3, s_front_rohit, 1.12, 1.0, 540, 540, 1000, 960),
         (16.7, s_venue_free, 1.0, 1.06, 480, 600, 1000, 960), (22.2, s_venue_run, 1.1, 1.0, 540, 540, 1000, 1000),
         (30.8, s_front_kabir, 1.0, 1.1, 540, 540, 960, 1000), (38.56, s_kabir_board, 1.0, 1.08, 600, 640, 900, 880),
         (42.95, s_tiers, 1.0, 1.0, 540, 540, 960, 960), (51.0, s_ots_kabir, 1.0, 1.08, 540, 560, 900, 900),
         (56.95, s_teaser, 1.0, 1.06, 540, 540, 900, 880), (61.4, s_compare, 1.0, 1.0, 540, 540, 960, 960),
         (70.3, s_ots_ask, 1.0, 1.1, 560, 600, 900, 900), (74.6, s_cu_kabir, 1.1, 1.0, 540, 540, 800, 860),
         (80.0, s_book, 1.0, 1.0, 540, 540, 960, 960), (89.95, s_comment, 1.06, 1.0, 540, 540, 960, 960)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.15, 8.1, 17.42, 18.92, 28.44, 45.06, 52.32, 59.5, 68.24, 78.28]

def overlays(img, t):
    """Pop-up cards/labels in screen space (after camera)."""
    if t < 3.1: D.card(img, t, 0.9, "MEHTA AUNTY KI DEMAND", "₹15,000 = poori shaadi?", None, 330, "#B5477A", 900)
    if 3.1 <= t < 5.5: D.label(img, "MEHTA AUNTY", t, 3.2, y=380)
    if 5.5 <= t < 9.3:
        D.icon(img, "sweat", 800, 520, t, 5.8, 1.5)
        if t >= 8.08: D.stamp(img, t, 8.1, "HAAN JI!", 1180, 1.2, size=74)
    if 9.3 <= t < 16.7:
        D.name_tag(img, t, 9.75, "Rohit", 540, 700, "#6C8FD6")
        if t > 14.9:
            p = ease((t - 14.9) / 0.6)
            c = D.panel(560, 240); d = ImageDraw.Draw(c)
            d.text((280, 70), "₹40,000", font=F(64), fill="#B9AFA4", anchor="mm"); d.line((110, 74, 450, 66), fill="#D8423A", width=8)
            d.text((280, 170), "₹15,000", font=F(84), fill="#D8423A", anchor="mm")
            img.alpha_composite(c.rotate(-4 + 6 * p, expand=True, resample=Image.BICUBIC), (250, int(150 + 120 * p)))
    if 16.7 <= t < 22.2:
        for k, (ts, txt) in enumerate([(16.72, "HALDI"), (18.14, "MEHENDI"), (19.6, "PRE-WEDDING")]):
            if t >= ts:
                c = D.panel(600, 120, 26); d = ImageDraw.Draw(c)
                d.text((30, 60), txt, font=F(52), fill="#3A2C24", anchor="lm")
                d.rounded_rectangle((430, 22, 580, 98), 38, fill="#2E8B57"); d.text((505, 61), "FREE", font=F(44), fill="#FFFFFF", anchor="mm")
                D.paste_pop(img, c, t, ts, 540, 300 + k * 150, -2 + k * 2)
        if t > 20.0: D.icon(img, "sweat", 900, 1050, t, 20.0, 1.4)
    if 22.2 <= t < 30.8:
        D.flash(img, t, 23.1); D.flash(img, t, 24.6); D.flash(img, t, 26.0)
        if t < 25.3:
            c = D.panel(520, 200); d = ImageDraw.Draw(c)
            d.ellipse((30, 40, 150, 160), fill="#FFFFFF", outline="#3A2C24", width=6)
            ang = (t * 4) % (2 * math.pi); d.line((90, 100, 90 + 44 * math.sin(ang), 100 - 44 * math.cos(ang)), fill="#D8423A", width=6)
            d.text((330, 100), "18 GHANTE", font=F(64), fill="#3A2C24", anchor="mm")
            D.paste_pop(img, c, t, 22.5, 540, 330, -2)
        else:
            OLD.money_card(img, t, 25.3)
    if 30.8 <= t < 38.56:
        D.name_tag(img, t, 31.6, "Kabir", 540, 700, "#3E7A72")
        if t >= 36.0: D.stamp(img, t, 36.2, "NO MOL-BHAAV", 300, 2.3, size=70, col="#FFFFFF", bgc="#3E7A72")
    if 38.56 <= t < 42.95 and t > 41.26: D.big_text(img, t, 41.3, "3 PACKAGES", 260, 110, "#FFD54A")
    if 51.0 <= t < 56.95:
        if t >= 52.32: OLD.people_grid(img, t, 52.32)
        if t >= 55.02: D.icon(img, "!", 820, 1050, t, 55.0, 1.2)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    # handheld micro-sway on top of the shot move
    z = z0 + (z1 - z0) * p
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9), y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3))
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in OLD.P], OLD.SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
