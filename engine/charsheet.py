"""Character sheet for an episode: every character x (front neutral, back view, each gesture used, each mood used).
Usage: python3 charsheet.py out.jpg name1,name2 gesture1,gesture2 mood1,mood2
Review it BEFORE rendering: hair, hands, props, arms crossing face, cut-off hands, back view."""
import sys
from PIL import Image, ImageDraw, ImageFont
import char2 as C

def sheet(names, gestures, moods, out, prop_for=None):
    prop_for = prop_for or {}
    cols = 2 + len(gestures) + len(moods)
    cw, ch = 300, 400
    img = Image.new("RGB", (cols * cw, len(names) * ch + 40), "#EFE5D3"); d = ImageDraw.Draw(img)
    heads = ["front", "back"] + gestures + ["mood:" + m for m in moods]
    for j, h in enumerate(heads): d.text((j * cw + 10, 8), h, fill="#3A2C24")
    for i, n in enumerate(names):
        y = 40 + i * ch
        cells = [C.render(n, 0.36, **C.act(n, 0.4, "rest", "neutral")), C.render(n, 0.36, back=True, **C.act(n, 0.4, "rest", "neutral"))]
        for g in gestures:
            C._STATE.clear()
            cells.append(C.render(n, 0.36, **C.act(n, 0.4, g, "neutral", rprop=prop_for.get(g, ""))))
        for m in moods:
            C._STATE.clear()
            cells.append(C.render(n, 0.36, **C.act(n, 0.4, "rest", m)))
        for j, im in enumerate(cells):
            img.paste(im, (j * cw + 6, y), im)
            # flag hands outside the canvas (cut-off) by checking alpha on the canvas border
            a = im.getchannel("A"); w, h = a.size
            edge = max(a.crop((0, 0, 2, h)).getextrema()[1], a.crop((w - 2, 0, w, h)).getextrema()[1], a.crop((0, 0, w, 2)).getextrema()[1])
            if edge > 0: d.rectangle((j * cw + 2, y, j * cw + cw - 4, y + ch - 6), outline="#D8423A", width=4)
        d.text((4, y + ch - 24), n, fill="#3A2C24")
    img.save(out, quality=88)
    return out

if __name__ == "__main__":
    sheet(sys.argv[2].split(","), sys.argv[3].split(","), sys.argv[4].split(",") if len(sys.argv) > 4 else [], sys.argv[1])
