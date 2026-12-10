"""Owner-approved cover style (9 Dec, 'merged' V3+V4): yellow top block with a big number + red band,
diagonal into blue rays, the most emotional face big (sticker outline), the hero smaller, one speech bubble.
usage: python3 thumbnail/sticker_cover.py spec.json out.jpg
spec: {"big": "365", "line": "DIN DUKAAN", "band": "0 DIN BETA", "book": "Clockwork",
       "main": {"name": "...", "gesture": "rest", "mood": "sad", "look": -7, "tear": true, "x": 720, "scale": 1.75, "waist": 2530},
       "side": {"name": "...", "gesture": "facepalm", "mood": "sad", "x": 230, "scale": 1.0, "waist": 2080},
       "bubble": "Papa, aaoge na?", "crown": false}"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw
import variants15 as V

def make(spec, out):
    W, H = V.W, V.H
    img = V.grad("#FFD54A", "#F2A93B")
    blue = V.grad("#3E86B8", "#173B63", radial=True); V.rays(blue, 760, 1300, (255, 255, 255), 16, 20)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(0, 1180), (W, 860), (W, H), (0, H)], fill=255)
    img.paste(blue, (0, 0), m)
    d = ImageDraw.Draw(img)
    d.line([(0, 1180), (W, 860)], fill="#FFFFFF", width=14); d.line([(0, 1196), (W, 876)], fill="#111111", width=5)
    big = spec["big"]; size = 340
    while V.B(size).getlength(big) > W - 120: size -= 10
    d.text((540, 400), big, font=V.B(size), fill="#111111", anchor="mm")
    d.text((540, 610), spec["line"], font=V.B(92 if len(spec["line"]) < 14 else 76), fill="#111111", anchor="mm")
    bs = 92
    while V.B(bs).getlength(spec["band"]) > W - 220: bs -= 4
    V.band(d, 540, 730, spec["band"], bs, "#E25D5D", "#FFFFFF")
    mn = spec["main"]; s = mn["scale"]; waist = mn["waist"]
    V.place(img, V.sticker(mn["name"], mn.get("gesture", "rest"), mn.get("mood", "sad"), s, look=mn.get("look")), mn["x"], waist, s)
    d = ImageDraw.Draw(img)
    if mn.get("tear"):
        tx, ty = mn["x"] - 400 * s + 342 * s, waist - 1000 * s + 300 * s
        d.polygon([(tx, ty), (tx - 18, ty + 42), (tx + 18, ty + 42)], fill="#BFE6FF"); d.ellipse((tx - 18, ty + 26, tx + 18, ty + 62), fill="#BFE6FF", outline="#3E86B8", width=3)
    if spec.get("crown"): V.crown(d, mn["x"], waist - 910 * s + 30, 1.6)
    sd = spec["side"]
    V.place(img, V.sticker(sd["name"], sd.get("gesture", "rest"), sd.get("mood", "sad"), sd["scale"], look=sd.get("look")), sd["x"], sd["waist"], sd["scale"])
    d = ImageDraw.Draw(img)
    if spec.get("bubble"):
        f = V.B(54); tw = f.getlength(spec["bubble"]); bw = max(500, tw + 80); bx, by, bh = 50, 920, 130
        d.rounded_rectangle((bx, by, bx + bw, by + bh), 40, fill="#FFFFFF", outline="#111111", width=7)
        d.polygon([(bx + bw - 60, by + bh - 4), (bx + bw + 40, by + bh + 50), (bx + bw - 120, by + bh - 4)], fill="#FFFFFF", outline="#111111")
        d.line([(bx + bw - 116, by + bh - 4), (bx + bw - 64, by + bh - 4)], fill="#FFFFFF", width=10)
        d.text((bx + bw / 2, by + bh / 2), spec["bubble"], font=f, fill="#111111", anchor="mm")
    dd = ImageDraw.Draw(img); t = f"DukaanWaliBaatein  ·  Kitaab: {spec['book']}"; ff = V.S(30); w = ff.getlength(t) + 60
    dd.rounded_rectangle((W / 2 - w / 2, 1640, W / 2 + w / 2, 1700), 30, fill=(17, 17, 17, 230)); dd.text((W / 2, 1670), t, font=ff, fill="#FFD54A", anchor="mm")
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    make(json.load(open(sys.argv[1])), sys.argv[2])
