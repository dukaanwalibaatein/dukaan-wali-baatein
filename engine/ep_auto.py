"""Config-driven episode engine (Ep25+). An episode's story2.py builds a CFG dict and calls ep_auto.main(CFG, __file__).

CFG keys
  total     : seconds (audio end + 0.3)
  caps      : [(t0, t1, text)]  (long ones are split automatically; captions stop before the end card)
  hl        : words to highlight in captions
  sets      : {name: zero-arg fn -> RGBA 1080x1920}   (cached)
  shots     : [dict(t=start, set=name, cast=[...], fg=name or None, z=(z0,z1), cy=(y0,y1), night=False, red=False)]
              cast item: (person, scale, x, waist_y, gestures, mood)  gestures: "rest" | [(t, gesture, mood), ...]
              optional 7th item: dict(back=True, rprop="phone", walk=(t0, dx_per_s))
  props     : [(t0, t1, fn(img, t), )]  extra drawing (cars, dogs...) drawn after the cast
  ov        : overlay list, each a tuple ("kind", t0, ...) — see OVERLAY below
  end       : (t0, [lines], t_comment)
  punch     : [times]  (camera punch-ins)  hits: [("boom"|"riser"|"glass", t)]  shake: [(t, amp, dur)]
"""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image, ImageDraw
import dwb as D, char2 as C, ending as EN, world2 as W2
from dwb import ease, F
_sp = importlib.util.spec_from_file_location("E19", os.path.join(HERE, "..", "episodes", "ep19", "story2.py")); E19 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E19)
_sp3 = importlib.util.spec_from_file_location("E3", os.path.join(HERE, "..", "episodes", "ep03", "story2.py")); E3 = importlib.util.module_from_spec(_sp3); _sp3.loader.exec_module(E3)
W, H = 1080, 1920
_c = {}
def cache(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, **kw):
    a = C.act(name, t, gesture, mood, talking=False, seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def _gm(spec, mood, t):
    if isinstance(spec, str): return spec, mood
    g, m = spec[0][1], spec[0][2] if len(spec[0]) > 2 else mood
    for item in spec:
        if t >= item[0]: g, m = item[1], (item[2] if len(item) > 2 else m)
    return g, m

# ---------- reusable cards ----------
def text_card(title, lines, w=820, col="#2E6FB5", tick=False):
    h = 120 + 78 * len(lines)
    c = D.panel(w, h, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 96), 30, fill=col); d.rectangle((0, 60, w, 96), fill=col)
    d.text((w // 2, 50), title, font=F(52), fill="#FFFFFF", anchor="mm")
    for i, ln in enumerate(lines):
        y = 150 + i * 78
        if tick:
            d.ellipse((40, y - 24, 88, y + 24), fill="#2E8B57")
            d.line((52, y, 62, y + 12, 78, y - 12), fill="#FFFFFF", width=7)
            d.text((110, y), ln, font=F(42), fill="#2B2B2E", anchor="lm")
        else:
            d.text((w // 2, y), ln, font=F(44), fill="#2B2B2E", anchor="mm")
    return c

def checklist(lines):
    return text_card("SAVE KARO: 3 KAAM", lines, 900, "#C8323A", tick=True)

def stars(n, w=640, title=""):
    c = D.panel(w, 240, 30, "#FFFFFF"); d = ImageDraw.Draw(c)
    d.text((w // 2, 56), title, font=F(44), fill="#2B2B2E", anchor="mm")
    for i in range(5):
        cx, cy, r = w // 2 - 200 + i * 100, 150, 40
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill="#FFC83D" if i < n else "#D9D4CC", outline="#2B2B2E")
    return c

def phone_card(lines, views="", w=460, h=760):
    c = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, h), 50, fill="#2B2B2E"); d.rounded_rectangle((18, 18, w - 18, h - 18), 36, fill="#FBF7EE")
    d.rounded_rectangle((w // 2 - 50, 30, w // 2 + 50, 44), 7, fill="#2B2B2E")
    y = 120
    for ln in lines:
        d.text((w // 2, y), ln, font=F(38), fill="#2B2B2E", anchor="mm"); y += 70
    if views: d.text((w // 2, h - 80), views, font=F(40), fill="#C8323A", anchor="mm")
    return c

# ---------- engine ----------
def main(CFG, story_file):
    HERE_EP = os.path.dirname(os.path.abspath(story_file))
    TOTAL = CFG["total"]
    endt = CFG["end"][0]
    P = [(a, min(b, endt - 0.05), s) for a, b, s in CFG["caps"] if a < endt]
    P = EN.split_captions(P, maxc=30)
    D.set_captions(P, CFG.get("hl", []))
    SHOTS = CFG["shots"]
    CUTS = [s["t"] for s in SHOTS]
    PUNCH = CFG.get("punch", [])

    def draw_shot(sh, t):
        img = cache(("set", sh["set"]), CFG["sets"][sh["set"]]).copy()
        for k, item in enumerate(sh.get("cast", [])):
            name, sc, x, wy, gs, mood = item[:6]
            opt = item[6] if len(item) > 6 else {}
            g, m = _gm(gs, mood, t)
            xx = x
            if "walk" in opt:
                t0, v = opt["walk"]
                if t > t0: xx = x + (t - t0) * v
            put(img, name, sc, xx, wy, t, g, m, seed=0.37 * k + 0.11, back=opt.get("back", False) and (t >= opt.get("back_t", -1)),
                rprop=opt.get("rprop", ""))
        if sh.get("fg"): img.alpha_composite(cache(("fg", sh["fg"]), CFG["sets"][sh["fg"]]))
        for (a, b, fn) in CFG.get("props", []):
            if a <= t < b: fn(img, t)
        return img

    def overlays(img, t):
        for o in CFG.get("ov", []):
            k = o[0]
            if k == "slam":   # ("slam", t0, t1, text, y, size, col)
                _, a, b, txt, y, size, col = o
                if a <= t < b: E19.slam_text(img, t, a, txt, y, size, col, "#FFFFFF" if col != "#FFFFFF" else "#1A0A0A")
            elif k == "label":  # ("label", t0, t1, text, y)
                _, a, b, txt, y = o
                if a <= t < b: D.label(img, txt, t, a, y=y)
            elif k == "name":  # ("name", t0, t1, text, x, y, col)
                _, a, b, txt, x, y, col = o
                if a <= t < b: D.name_tag(img, t, a, txt, x, y, col)
            elif k == "stamp":  # ("stamp", t0, t1, text, y, size, bg)
                _, a, b, txt, y, size, bg = o
                if a <= t < b: D.stamp(img, t, a, txt, y, b - a, x=540, size=size, col="#FFFFFF", bgc=bg)
            elif k == "rule":  # ("rule", t0, t1, LABEL, text, col)
                _, a, b, lab, txt, col = o
                if a <= t < b: E19.rule_card(img, t, a + 0.1, lab, txt, 300, col)
            elif k == "card":  # ("card", t0, t1, key, fn, cx, cy)
                _, a, b, key, fn, cx, cy = o
                if a <= t < b: D.paste_pop(img, cache(("card", key), fn), t, a, cx, cy, -2)
            elif k == "bubble":  # ("bubble", t0, t1, text, cx, cy)
                _, a, b, txt, cx, cy = o
                if a <= t < b: E3.bubble(img, t, a, txt, cx, cy, "#FFFFFF", tail="left")
            elif k == "counter":  # ("counter", t0, t1, from, to, label, y, pre)
                _, a, b, n0, n1, lab, y, pre = o
                if a <= t < b: E19.counter_card(img, t, a, n0, n1, lab, y, "#2E8B57", 1.6, pre)
            elif k == "book":  # ("book", t0, t1, l1, l2, author, p1, p2)
                _, a, b, l1, l2, au, p1, p2 = o
                if a <= t < b: D.book_card(img, t, a + 0.1, l1, l2, au, [(p1, "Bold"), (p2, "Bold")], c1="#2E4A8C", c2="#C8323A")
            elif k == "moral":  # ("moral", t0, t1, line1, t_line2, line2)
                _, a, b, l1, a2, l2 = o
                if a <= t < b:
                    D.big_text(img, t, a + 0.1, l1, 250, 84, "#FFFFFF")
                    if t >= a2: D.big_text(img, t, a2, l2, 360, 100, "#FFD54A")
            elif k == "red":  # ("red", t0, t1, strength)
                _, a, b, s = o
                if a <= t < b: E19.red_grade(img, t, s)
        e0, lines, tc = CFG["end"]
        if t >= e0: EN.end_card(img, t, e0, lines, tc)

    def frame(t):
        i = max(k for k, s in enumerate(SHOTS) if s["t"] <= t)
        sh = SHOTS[i]
        en = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else TOTAL
        p = ease((t - sh["t"]) / max(0.1, en - sh["t"]))
        img = draw_shot(sh, t)
        z0, z1 = sh.get("z", (1.0, 1.05)); y0, y1 = sh.get("cy", (960, 960))
        z = z0 + (z1 - z0) * p
        sx = sy = 0
        for t0, amp, dur in CFG.get("shake", []):
            if t0 <= t < t0 + dur:
                kk = 1 - (t - t0) / dur; sx += amp * kk * math.sin((t - t0) * 70); sy += amp * 0.7 * kk * math.cos((t - t0) * 83)
        img = D.camera(img, z, 540 + 4 * math.sin(t * 0.9) + sx, y0 + (y1 - y0) * p + 3 * math.sin(t * 1.3) + sy)
        overlays(img, t)
        return D.finish(img, t, sh["t"], PUNCH)

    pops = sorted(set(round(o[1] + 0.05, 2) for o in CFG.get("ov", []) if o[0] in ("label", "stamp", "rule", "card", "bubble", "counter", "name", "book", "moral")))
    pops += [CFG["end"][0], CFG["end"][2]]
    out = os.path.join(HERE_EP, "render2"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); D.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], pops, CUTS[1:], os.path.join(out, "bed.wav"), hits=CFG.get("hits", []))
        D.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
