"""Episode 22: Pema didi's momo stall, Mall Road, Shimla. The Lean Startup (Eric Ries). One hero, 3 changes.
Hook: Ankit shouts "Bees minute ho gaye, didi!" and half the queue walks off. Ending: question + "COMMENT mein likhiye!".
Narration 75.6 s. All characters new (e22_*, charcheck OK). Sets: engine/world14.py."""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw
import dwb as D, world2 as W2, world14 as X, char2 as C, ending as EN
from dwb import ease, F
_sp = importlib.util.spec_from_file_location("E19", os.path.join(HERE, "..", "ep19", "story2.py")); E19 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E19)
_sp3 = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp3); _sp3.loader.exec_module(E3)
bubble = E3.bubble
W, H = 1080, 1920

TOTAL = 75.9
P = [(0.1, 3.3, "\"20 minute ho gaye, didi! Hum ja rahe hain!\""),
     (3.5, 10.4, "Line mein khade 20 log… aur 8 bina khaye chale gaye. Roz ka nuksaan: ₹1,200."),
     (10.58, 18.3, "Shimla ke Mall Road pe Pema didi ke momos sabse achhe the. Par menu mein 9 tarah ke momo, aur steamer sirf ek."),
     (18.48, 22.3, "Har order alag banta. Har grahak intezaar karta."),
     (22.54, 31.6, "Us raat Pema didi ne ek copy mein likha: kaunse momo kitne bike? 9 mein se 3… aur baaki 6? Mushkil se."),
     (31.88, 38.7, "Agle din se 3 cheezein badli. Pehla: menu 9 se 3. Veg, paneer, aur jhol momo."),
     (38.9, 43.0, "Doosra: shaam 6 baje se pehle 2 steamer bhar ke tayyar."),
     (43.16, 51.5, "Teesra: har grahak ko ek token. Number aaye, plate haath mein. Aur har Sunday copy dekhna: kya chala, kya nahi."),
     (51.72, 57.3, "Agle Saturday wahi Ankit aaya. 5 minute mein plate. Agli baar poori class le aaya."),
     (57.52, 60.9, "Roz ki bikri: ₹2,500 se ₹5,500."),
     (61.12, 66.9, "Eric Ries ki kitaab \"The Lean Startup\" kehti hai: andaaza mat lagao, naap ke dekho."),
     (67.1, 71.4, "Kyunki dukaan zyada cheezon se nahi… tez seva se chalti hai.")]
P = EN.split_captions(P)
D.set_captions(P, ["20 minute", "8 bina", "₹1,200.", "9 tarah", "ek.", "intezaar", "kitne bike?", "9 se 3.", "2 steamer", "token.",
                   "5 minute", "class", "₹5,500.", "naap ke", "tez seva"])
def cyc(t, opts, per=2.8, off=0.0): return opts[int((t + off) / per) % len(opts)]
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
EVE = lambda: cache("e", X.street)
NIGHT = lambda: cache("n", lambda: X.street("night"))
PLAIN = lambda: cache("pl", lambda: W2.plain("#FBE3D2", "#F3D3BE"))
PLAIN2 = lambda: cache("pl2", lambda: W2.plain("#DDEAF3", "#CFDFEA"))

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=kw.pop("talking", False), seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def stall(img, t, steamers=1, menu=9, pema="rest", mood="worried"):
    put(img, "e22_pema", 0.9, 560, 1440, t, pema, mood, 0.4)
    img.alpha_composite(X.cart_fg(steamers, menu=menu, steam_t=t))

def s_hook(t):
    img = EVE().copy()
    stall(img, t, 1, 9, "rest", "worried")
    put(img, "e22_ankit", 1.65, 540, 2520, t, "point" if t < 2 else "wave", "angry", 1.2, talking=t < 3.3)
    return img

def s_queue(t):
    img = EVE().copy()
    stall(img, t, 1, 9, "rest", "sad")
    img.alpha_composite(X.queue_fg(t, 6, leaving=0.0 if t < 5.6 else 0.45))
    return img

def s_menu(t):
    img = EVE().copy()
    stall(img, t, 1, 9, cyc(t, ["show", "explain"], 1.5), "tired")
    return img

def s_night(t):
    img = NIGHT().copy()
    stall(img, t, 1, 9, "write" if t < 27 else "think", "tired")
    return img

def s_p1(t):
    img = EVE().copy()
    stall(img, t, 1, 9 if t < 34.6 else 3, "point", "happy")
    return img

def s_p2(t):
    img = EVE().copy()
    stall(img, t, 2, 3, "show", "happy")
    return img

def s_p3(t):
    img = EVE().copy()
    stall(img, t, 2, 3, "show" if t < 48 else "write", "happy")
    put(img, "e22_friend2", 1.05, 230, 2080, t, "cheer" if t > 46 else "rest", "happy", 2.4)
    return img

def s_return(t):
    img = EVE().copy()
    stall(img, t, 2, 3, "show", "happy")
    if t > 55.3:
        put(img, "e22_friend1", 0.9, 160, 2000, t, "wave", "happy", 3.3)
        put(img, "e22_friend2", 0.9, 900, 2000, t, "cheer", "happy", 2.4)
    put(img, "e22_ankit", 1.05, 520, 2100, t, "cheer" if t > 53.7 else "rest", "happy", 1.2)
    return img

def s_result(t):
    img = PLAIN().copy()
    put(img, "e22_pema", 0.95, 540, 1880, t, "cheer" if t > 59 else "explain", "happy", 0.4)
    return img

def s_book(t):
    img = PLAIN2().copy()
    D.book_card(img, t, 61.2, "THE LEAN", "STARTUP", "Eric Ries", [("Andaaza mat lagao,", "Bold"), ("naap ke dekho.", "Bold")], c1="#C8323A", c2="#2E5E8C")
    return img

def s_end(t):
    img = EVE().copy()
    stall(img, t, 2, 3, cyc(t, ["wave", "show"], 2.4), "happy")
    put(img, "e22_ankit", 0.95, 820, 2000, t, cyc(t, ["explain", "wave"], 2.6), "happy", 1.2)
    return img

SHOTS = [(0.0, s_hook, 1.0, 1.1, 540, 540, 960, 940), (3.4, s_queue, 1.08, 1.0, 540, 540, 1000, 980),
         (10.5, s_menu, 1.0, 1.08, 540, 500, 960, 900), (22.5, s_night, 1.0, 1.06, 540, 540, 960, 960),
         (31.8, s_p1, 1.0, 1.06, 540, 520, 940, 920), (38.85, s_p2, 1.05, 1.0, 540, 560, 940, 960),
         (43.1, s_p3, 1.0, 1.05, 540, 540, 980, 960), (51.7, s_return, 1.0, 1.06, 540, 540, 980, 960),
         (57.45, s_result, 1.0, 1.04, 540, 540, 960, 940), (61.05, s_book, 1.0, 1.04, 540, 540, 960, 940),
         (67.0, s_end, 1.08, 1.0, 540, 540, 980, 980)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [0.82, 5.7, 7.78, 16.0, 27.48, 34.1, 38.9, 43.16, 53.78, 58.8, 69.52]

def overlays(img, t):
    if t < 3.4:
        E19.red_grade(img, t, 0.5)
        E19.slam_text(img, t, 0.82, "20 MINUTE!", 330, 130, "#FF3B30", "#FFFFFF")
    if 3.4 <= t < 10.5:
        if t >= 5.7: D.stamp(img, t, 5.72, "8 BINA KHAYE GAYE", 470, 1.4, x=540, size=66, col="#FFFFFF", bgc="#C8323A")
        if t >= 7.78: E19.counter_card(img, t, 7.8, 0, 1200, "ROZ KA NUKSAAN", 700, "#E25D5D", 1.0)
    if 10.5 <= t < 22.5:
        if t < 14.6: D.name_tag(img, t, 10.6, "Pema didi · Momo stall, Shimla", 540, 300, "#2E5E8C")
        if t >= 16.0: D.stamp(img, t, 16.02, "9 MOMO · 1 STEAMER", 300, 1.4, x=540, size=64, col="#FFFFFF", bgc="#3E3A44")
    if 22.5 <= t < 31.8:
        if t >= 24.0: D.paste_pop(img, cache("nb", X.notebook), t, 24.0, 540, 520, -2)
    if 31.8 <= t < 38.85:
        if t < 34.1: D.label(img, "3 BADLAAV", t, 31.9, y=300)
        else: E19.rule_card(img, t, 34.15, "PEHLA", "Menu 9 se 3", 300, "#C8323A")
    if 38.85 <= t < 43.1:
        E19.rule_card(img, t, 38.95, "DOOSRA", "6 baje se pehle 2 steamer tayyar", 300, "#2E8B57")
    if 43.1 <= t < 51.7:
        E19.rule_card(img, t, 43.2, "TEESRA", "Har grahak ko token", 300, "#E9A23B")
        if t >= 44.2: D.paste_pop(img, cache("tk", lambda: X.token(17)), t, 44.2, 860, 640, -4)
        if t >= 48.26: D.stamp(img, t, 48.3, "HAR SUNDAY: COPY DEKHO", 780, 1.4, x=540, size=56, col="#FFFFFF", bgc="#2E5E8C")
    if 51.7 <= t < 57.45:
        if t >= 53.78: D.stamp(img, t, 53.8, "5 MINUTE MEIN PLATE", 470, 1.4, x=540, size=64, col="#FFFFFF", bgc="#2E8B57")
        if t >= 55.36: D.label(img, "+ POORI CLASS", t, 55.4, y=300)
    if 57.45 <= t < 61.05:
        E19.counter_card(img, t, 57.6, 2500, 5500, "ROZ KI BIKRI", 420, "#2E8B57", 1.8)
    if 67.0 <= t < 71.58:
        D.big_text(img, t, 67.2, "ZYADA CHEEZON SE NAHI,", 300, 82, "#FFFFFF")
        if t >= 69.52: D.big_text(img, t, 69.54, "TEZ SEVA SE.", 420, 120, "#FFD54A")
    if t >= 71.58:
        EN.end_card(img, t, 71.58, ["Aapki dukaan pe grahak", "kitni der *INTEZAAR*", "karta hai?"], 74.82)

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    z = z0 + (z1 - z0) * p
    sx = sy = 0
    for t0, amp, dec in ((0.82, 22, 0.5), (7.8, 12, 0.35)):
        if t0 <= t < t0 + dec:
            k = 1 - (t - t0) / dec; sx += amp * k * math.sin((t - t0) * 70); sy += amp * 0.7 * k * math.cos((t - t0) * 83)
    img = D.camera(img, z, x0 + (x1 - x0) * p + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
    overlays(img, t)
    return D.finish(img, t, st, PUNCH)

SFX_POPS = [5.72, 7.8, 10.6, 16.02, 24.0, 31.9, 34.15, 38.95, 43.2, 44.2, 48.3, 53.8, 55.4, 57.6, 61.2, 67.2, 69.54, 71.58, 74.82]
HITS = [("riser", 0.82), ("boom", 0.82), ("boom", 7.8)]

if __name__ == "__main__":
    out = os.path.join(HERE, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"), hits=HITS)
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
