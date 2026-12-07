"""Landscape (16:9, 1920x1080) toolkit for long-form story videos. Reuses char2 characters, dwb fonts/panels/audio bed.
Owner rules still apply: no music, SFX 50%, no brand names, captions on screen."""
import math, subprocess
from PIL import Image, ImageDraw, ImageFilter
import dwb as D
from dwb import ease, pop, F
import char2 as C
import world2 as W2

LW, LH, FPS = 1920, 1080, 30

def svgL(body):
    return W2.svg(body, LW, LH)

def camera(img, z, cx, cy):
    w, h = LW / z, LH / z
    x0 = min(max(cx - w / 2, 0), LW - w); y0 = min(max(cy - h / 2, 0), LH - h)
    return img.transform((LW, LH), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)

def put(img, name, scale, cx, waist_y, t, gesture="rest", mood="neutral", seed=0.0, back=False, talking=False, **kw):
    a = C.act(name, t, gesture, mood, talking=talking, seed=seed, **kw)
    img.alpha_composite(C.render(name, scale, back=back, **a), (int(cx - 400 * scale), int(waist_y - 1000 * scale)))

def label(img, text, t, t0, y=90, x=960):
    a = ease((t - t0) / 0.25)
    if a <= 0: return
    f = F(38, "Semi"); tw = ImageDraw.Draw(img).textlength(text, font=f)
    ov = Image.new("RGBA", (LW, LH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    yy = y - (1 - a) * 16
    od.rounded_rectangle((x - tw / 2 - 28, yy - 32, x + tw / 2 + 28, yy + 32), 32, fill=(63, 58, 55, int(225 * a)))
    od.text((x, yy + 3), text, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    img.alpha_composite(ov)

def big_text(img, t, t0, text, x, y, size=110, col="#FFD54A"):
    a = pop(t, t0, 0.3)
    if a <= 0: return
    f = F(size); d0 = ImageDraw.Draw(img); tw = d0.textlength(text, font=f)
    c = Image.new("RGBA", (int(tw + 60), int(size * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.text((30, size * 0.8), text, font=f, fill=col, anchor="lm", stroke_width=10, stroke_fill="#2E2622")
    s = max(0.05, a); c2 = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    img.alpha_composite(c2, (int(x - c2.width / 2), int(y - c2.height / 2)))

def card(img, t, t0, w, h, draw_fn, cx, cy, rot=-1.5, fill="#FFFFFF"):
    c = D.panel(w, h, 30, fill); d = ImageDraw.Draw(c); draw_fn(d, c)
    D.paste_pop(img, c, t, t0, cx, cy, rot)

def caption(img, t):
    cur = None
    for a, b, c in D.CAPS:
        if a - 0.05 <= t < b: cur = (a, c)
    if not cur: return
    a0, text = cur
    f = F(56); d = ImageDraw.Draw(img)
    parts = [p for p in D.HL.split(text) if p]
    tw = sum(d.textlength(p, font=f) for p in parts)
    k = ease((t - a0 + 0.05) / 0.12)
    y = 990 + (1 - k) * 10; x = 960 - tw / 2
    ov = Image.new("RGBA", (LW, LH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for p in parts:
        col = (255, 200, 61, int(255 * k)) if D.HL.fullmatch(p) else (255, 255, 255, int(255 * k))
        od.text((x, y), p, font=f, fill=col, anchor="lm", stroke_width=8, stroke_fill=(46, 38, 34, int(255 * k))); x += d.textlength(p, font=f)
    img.alpha_composite(ov)

_WM = None
def finish(img, t, cut_t=None, punch_times=()):
    global _WM
    if _WM is None: _WM = D._wm()
    z = 1.0
    if cut_t is not None and t - cut_t < 0.28 and cut_t > 0.1: z = 1.0 + 0.05 * (1 - ease((t - cut_t) / 0.28))
    for p0 in punch_times:
        x = (t - p0) / 0.55
        if 0 <= x <= 1: z = max(z, 1 + 0.06 * math.sin(math.pi * x) ** 0.8)
    if z > 1.001: img = camera(img, z, 960, 500)
    img.alpha_composite(_WM, (LW - _WM.width - 36, 36))
    caption(img, t)
    return img.convert("RGB")

def run(frame, total, out_mp4, bed_wav, preview=None):
    if preview:
        for ts in preview: frame(float(ts)).save(f"prev_{ts}.jpg", quality=85)
        return
    n = int(total * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW}x{LH}", "-r", str(FPS), "-i", "-",
                          "-i", bed_wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(frame(k / FPS).tobytes())
        if k % 300 == 0: print(k, n, flush=True)
    p.stdin.close(); p.wait()

# =====================================================================================================================
# Real-world scale (owner: "size of character, environment and other things like real world")
# Shed plane (y=760 in the wide dhaba set) = 150 px per metre; closer to camera grows linearly.
# =====================================================================================================================
def ppm(y, base=150.0, y0=760.0, persp=600.0):
    return base * (1 + (y - y0) / persp)

_TOP = {}
def _topdist(name):
    if name not in _TOP:
        a = C.act(name, 0.5, "rest", "neutral", talking=False, seed=0)
        bb = C.render(name, 1.0, **a).getbbox(); _TOP[name] = 1000 - bb[1]
    return _TOP[name]

def _legs(img, c, cx, hip_y, foot_y, hipw, phase=0.0, stride=0.0, sit=False):
    d = ImageDraw.Draw(img); OLc = "#3A2C24"
    kind = c.get("kind", "shirt"); top = c["top"]; trim = c.get("trim", "#888888")
    L = max(4, foot_y - hip_y); lw = max(3, int(hipw * 0.012))
    sw = 0.0
    liftL = max(0.0, math.sin(phase)) * L * 0.07 if stride else 0.0
    liftR = max(0.0, -math.sin(phase)) * L * 0.07 if stride else 0.0
    foot_h = max(4, L * 0.06); foot_w = hipw * 0.22
    def foot(x, col="#4A3A30"):
        d.ellipse((x - foot_w / 2, foot_y - foot_h, x + foot_w / 2, foot_y + foot_h * 0.3), fill=col, outline=OLc, width=lw)
    if kind == "saree":
        w0, w1 = hipw * 0.92, hipw * (1.05 if not sit else 0.9)
        foot(cx - hipw * 0.18); foot(cx + hipw * 0.18)
        d.polygon([(cx - w0 / 2, hip_y), (cx + w0 / 2, hip_y), (cx + w1 / 2, foot_y - foot_h * 0.6), (cx - w1 / 2, foot_y - foot_h * 0.6)], fill=top, outline=OLc, width=lw)
        b = L * 0.1
        d.polygon([(cx - w1 / 2 + 2, foot_y - foot_h * 0.6 - b), (cx + w1 / 2 - 2, foot_y - foot_h * 0.6 - b), (cx + w1 / 2, foot_y - foot_h * 0.6), (cx - w1 / 2, foot_y - foot_h * 0.6)], fill=trim)
        # front pleats fan (5 folds) + a darker pallu edge falling on one side
        for k in (-0.12, -0.06, 0.0, 0.06, 0.12):
            d.line((cx + hipw * k * 0.6, hip_y + 2, cx + hipw * k * 1.6, foot_y - foot_h - b), fill=OLc, width=max(1, lw // 2))
        d.polygon([(cx + w0 * 0.22, hip_y), (cx + w0 * 0.5, hip_y), (cx + w1 * 0.5, hip_y + L * 0.55), (cx + w1 * 0.32, hip_y + L * 0.5)], fill=trim, outline=OLc)
        return
    if kind in ("kurta", "kurti"):
        knee = hip_y + L * ((0.42 if kind == "kurta" else 0.36) if not sit else 0.12)
        leg_col = "#EFE7D6" if kind == "kurta" else (trim if trim else "#E9E2D6")
    else:
        knee = hip_y; leg_col = "#3E4A5E" if kind in ("shirt", "sweater") else "#5A5048"
    lgw = hipw * 0.34
    for side in (-1, 1):
        x0 = cx + side * hipw * (0.2 if not sit else 0.24); xf = x0 + side * 4
        fy = foot_y - (liftL if side < 0 else liftR)
        d.polygon([(x0 - lgw / 2, knee - 2), (x0 + lgw / 2, knee - 2), (xf + lgw * 0.38, fy - foot_h), (xf - lgw * 0.38, fy - foot_h)], fill=leg_col, outline=OLc, width=lw)
        d.ellipse((xf - foot_w / 2, fy - foot_h, xf + foot_w / 2, fy + foot_h * 0.3), fill="#3A2C24" if kind in ("shirt", "sweater") else "#6B4A32", outline=OLc, width=lw)
    if sit:  # lap + bent knees so a seated pose reads as sitting
        lap = L * 0.22
        d.polygon([(cx - hipw * 0.5, hip_y - 4), (cx + hipw * 0.5, hip_y - 4), (cx + hipw * 0.56, hip_y + lap), (cx - hipw * 0.56, hip_y + lap)],
                  fill=(top if kind in ("kurta", "kurti", "saree") else leg_col), outline=OLc, width=lw)
        for side in (-1, 1):
            kx = cx + side * hipw * 0.26
            d.ellipse((kx - hipw * 0.2, hip_y + lap - hipw * 0.1, kx + hipw * 0.2, hip_y + lap + hipw * 0.12), fill=leg_col, outline=OLc, width=lw)
        return
    if knee > hip_y:
        w0, w1 = hipw * 0.95, hipw * 1.05
        d.polygon([(cx - w0 / 2, hip_y - 2), (cx + w0 / 2, hip_y - 2), (cx + w1 / 2, knee), (cx - w1 / 2, knee)], fill=top, outline=OLc, width=lw)
        d.line((cx, hip_y, cx, knee - L * 0.05), fill=trim, width=max(2, lw))
        for side in (-1, 1):  # side slits
            xs = cx + side * w1 / 2
            d.line((xs, knee, xs - side * hipw * 0.06, knee - L * 0.14), fill=OLc, width=max(1, lw))

def person(img, name, x, foot_y, t, gesture="rest", mood="neutral", seed=0.0, h=1.65, back=False, talking=False,
           sit=False, seat_y=None, walk=0.0, scale_mul=1.0, base=150.0, y0=760.0, persp=600.0, **kw):
    """Place a character at real-world size: feet at (x, foot_y), height h metres, using the set's ppm()."""
    c = C.PEOPLE[name]
    P = ppm(foot_y, base, y0, persp) * scale_mul
    up_m = 0.56 * h
    s = up_m * P / _topdist(name)
    hip_y = (seat_y if sit else foot_y - (h - up_m) * P)
    hipw = 380 * s
    phase = t * 9.0 if walk else 0.0; stride = hipw * 0.35 * (1 if walk else 0)
    _legs(img, c, x, hip_y, foot_y, hipw, phase, stride, sit)
    bob = (abs(math.sin(phase)) * 4 * s * 10) if walk else 0
    a = C.act(name, t, gesture, mood, talking=talking, seed=seed, **kw)
    img.alpha_composite(C.render(name, s, back=back, **a), (int(x - 400 * s), int(hip_y - 1000 * s - bob)))
    return s
