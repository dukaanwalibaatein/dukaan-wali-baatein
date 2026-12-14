"""Owner ending (14 Dec): open question + "COMMENT mein likhiye!" on a cream grid card.
Bold rounded font (Baloo 2 ExtraBold), white fill + thick black outline, ONE key word in yellow caps.
end_card(img, t, t0, lines, t_comment): lines = list of strings; a word wrapped in *stars* is drawn yellow.
The card slides up over the scene (scene stays visible above it), words pop in one by one."""
import math
from PIL import Image, ImageDraw
from dwb import F, ease

W, H = 1080, 1920
YEL, WHITE, INK = "#FFC83D", "#FFFFFF", "#141414"
_grid = {}

def _card(h):
    if h not in _grid:
        c = Image.new("RGBA", (W, h), "#F4EEDF")
        d = ImageDraw.Draw(c)
        for x in range(0, W, 90): d.line((x, 0, x, h), fill="#E6DCC6", width=3)
        for y in range(0, h, 90): d.line((0, y, W, y), fill="#E6DCC6", width=3)
        d.rectangle((0, 0, W, 10), fill="#E6DCC6")
        _grid[h] = c
    return _grid[h]

def _words(line):
    out = []
    for w in line.split(" "):
        if w.startswith("*") and w.endswith("*") and len(w) > 2: out.append((w.strip("*").upper(), YEL))
        else: out.append((w, WHITE))
    return out

def _draw_line(d, words, cy, size, t, t_start, per=0.09):
    f = F(size, "Bold")
    sp = size * 0.28
    widths = [d.textlength(w, font=f) for w, _ in words]
    total = sum(widths) + sp * (len(words) - 1)
    x = W / 2 - total / 2
    for i, ((w, col), ww) in enumerate(zip(words, widths)):
        a = ease((t - t_start - i * per) / 0.18)
        if a > 0:
            s = int(size * (0.6 + 0.4 * a)) if a < 1 else size
            fs = F(s, "Bold")
            d.text((x + ww / 2, cy), w, font=fs, fill=col, anchor="mm", stroke_width=max(6, s // 9), stroke_fill=INK)
        x += ww + sp

def end_card(img, t, t0, lines, t_comment, top=1180, size=92):
    if t < t0: return
    h = H - top
    slide = ease((t - t0) / 0.35)
    y0 = int(top + (1 - slide) * h)
    img.alpha_composite(_card(h), (0, y0))
    d = ImageDraw.Draw(img)
    # fit size to the widest line
    f = F(size, "Bold")
    def _wid(sz): return max([d.textlength(l.replace("*", ""), font=F(sz, "Bold")) for l in lines] + [d.textlength("COMMENT mein likhiye!", font=F(int(sz * 1.08), "Bold"))])
    while _wid(size) > W - 120: size -= 4
    lh = int(size * 1.22)
    n = len(lines) + 1
    cy0 = y0 + h / 2 - (n - 1) * lh / 2 - 40
    ts = t0 + 0.3
    for i, l in enumerate(lines):
        ws = _words(l)
        _draw_line(d, ws, cy0 + i * lh, size, t, ts)
        ts += len(ws) * 0.09
    if t >= t_comment:
        _draw_line(d, [("COMMENT", YEL), ("mein", WHITE), ("likhiye!", WHITE)], cy0 + len(lines) * lh + 30, int(size * 1.08), t, t_comment, 0.12)

def split_captions(P, maxc=30):
    """Split long caption phrases into chunks of <= maxc characters at word boundaries; time is shared
    out in proportion to characters so each chunk stays on screen while it is being spoken."""
    out = []
    for a, b, txt in P:
        words = txt.split(" "); chunks = []; cur = ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > maxc: chunks.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        if cur: chunks.append(cur)
        total = sum(len(c) for c in chunks); t = a
        for c in chunks:
            d = (b - a) * len(c) / total
            out.append((round(t, 2), round(t + d - 0.04, 2), c)); t += d
    return out
