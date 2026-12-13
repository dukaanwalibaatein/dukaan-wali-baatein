"""Backgrounds v2: Chaipter-style depth (one-point perspective, dense stock, layered foreground)
painted in DukaanDidi's soft muted palette. All sets are 1080x1920.

Perspective room: vanishing point VP, back wall rectangle, side walls with converging shelves,
ceiling with fan + tube light, tiled floor, and a separate foreground counter layer.
"""
import io, math, random
import cairosvg
from PIL import Image

W, H = 1080, 1920
OL = "#4A3A30"
FONT = "Baloo 2"
PAL = dict(wall="#EFE5D3", side="#E6D8C1", side2="#DCCCB2", ceil="#F4ECDD", floor="#D8C6AC", floor2="#CDB99D",
           wood="#A8744B", wood2="#8E5F3C", lav="#8E7CC3", teal="#7FB8B0", terra="#D9774B", mustard="#E9B44C",
           pink="#E59AA8", cream="#FBF6EC", green="#8DB27C", blue="#7EA6D8")
STOCK = ["lav", "teal", "terra", "mustard", "pink", "blue", "green", "cream"]

def svg(body, w=W, h=H):
    body = body.replace(" & ", " &amp; ")
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")

def lerp(a, b, t): return a + (b - a) * t
def quad(p, fill, stroke=OL, sw=3, op=1.0):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}" stroke-linejoin="round"/>'

# back wall rectangle & vanishing point
BX0, BY0, BX1, BY1 = 250, 430, 830, 1130
VP = (540, 800)

def side_point(x_edge, y_edge, t):
    """Point on the line from a frame-edge point towards the matching back-wall corner (t=0 edge, 1 back wall)."""
    return (lerp(x_edge, VP[0] + (x_edge - VP[0]) * 0.0, 0), 0)

# Set looks: every episode must use a different wall theme + floor + shelf wood combination (see PIPELINE.md).
THEMES = {
    "beige":  dict(wall="#EFE5D3", side="#E6D8C1", side2="#DCCCB2", ceil="#F4ECDD"),
    "mint":   dict(wall="#E2F0E6", side="#D3E6DA", side2="#C6DCCD", ceil="#F0F7F2"),
    "peach":  dict(wall="#F8E2D3", side="#F0D3C1", side2="#E7C5B0", ceil="#FBEEE4"),
    "sky":    dict(wall="#DDEAF3", side="#CFDFEA", side2="#C2D4E1", ceil="#EEF4F8"),
    "lilac":  dict(wall="#ECE3F4", side="#E0D4EC", side2="#D4C6E3", ceil="#F6F1FA"),
    "butter": dict(wall="#F7ECC9", side="#EEDFB5", side2="#E5D3A3", ceil="#FBF5DF"),
    "rose":   dict(wall="#F6DDE2", side="#EDCDD4", side2="#E3BFC8", ceil="#FBEEF0"),
    "sage":   dict(wall="#E5E9D6", side="#D8DEC5", side2="#CBD3B6", ceil="#F2F4EA"),
}
FLOORS = {"tiles": ("#D8C6AC", "#CDB99D"), "checker": ("#E8DDCB", "#B9A487"), "planks": ("#C99D72", "#A97D55"),
          "terrazzo": ("#DCD3C6", "#C4B8A6"), "redoxide": ("#C46A55", "#A9533F"),
          "marble": ("#ECEAE4", "#CFCBC2"), "stone": ("#B9B3A0", "#9C9682")}
WOODS = {"oak": ("#A8744B", "#8E5F3C"), "walnut": ("#7A5236", "#5E3E28"), "light": ("#C9A27A", "#A8825C"),
         "teal": ("#5E9A92", "#4A7F78"), "white": ("#E9E2D6", "#C9BFAF"), "red": ("#B5513E", "#943F2F")}

def room(sign="SHOP", sign_col="#8E7CC3", stock="boxes", seed=2, mode="day", back_items="frames", theme="beige", floor="tiles", wood="oak"):
    rng = random.Random(seed)
    P = dict(PAL, **THEMES[theme])
    P["floor"], P["floor2"] = FLOORS[floor]
    P["wood"], P["wood2"] = WOODS[wood]
    s = ""
    # ceiling, floor, side walls (polygons between frame corners and back wall corners)
    s += quad([(0, 0), (W, 0), (BX1, BY0), (BX0, BY0)], P["ceil"], sw=0)
    s += quad([(0, H), (W, H), (BX1, BY1), (BX0, BY1)], P["floor"], sw=0)
    s += quad([(0, 0), (BX0, BY0), (BX0, BY1), (0, H)], P["side"], sw=0)
    s += quad([(W, 0), (BX1, BY0), (BX1, BY1), (W, H)], P["side2"], sw=0)
    s += f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0}" fill="{P["wall"]}"/>'
    # floor tiles (converging lines + horizontal bands with perspective spacing)
    if floor == "checker":
        rows = [lerp(BY1, H, ((k) / 8) ** 1.8) for k in range(9)]
        for r in range(8):
            for c in range(-8, 8):
                if (r + c) % 2: continue
                xa0 = lerp(BX0, BX1, (c + 8) / 16); xa1 = lerp(BX0, BX1, (c + 9) / 16)
                f0 = 1 + 2.2 * ((rows[r] - BY1) / (H - BY1)); f1 = 1 + 2.2 * ((rows[r + 1] - BY1) / (H - BY1))
                s += quad([(540 + (xa0 - 540) * f0, rows[r]), (540 + (xa1 - 540) * f0, rows[r]), (540 + (xa1 - 540) * f1, rows[r + 1]), (540 + (xa0 - 540) * f1, rows[r + 1])], P["floor2"], sw=0)
    if floor == "terrazzo":
        for k in range(140):
            fx = rng.uniform(0, W); fy = rng.uniform(BY1 + 10, H)
            s += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{rng.choice([3, 4, 6])}" fill="{rng.choice(["#9E8F7C", "#B5A48C", "#7FB8B0", "#D9774B"])}" opacity="0.55"/>'
    if floor == "marble":
        for k in range(26):
            fx = rng.uniform(-100, W); fy = rng.uniform(BY1 + 20, H)
            s += f'<path d="M{fx:.0f},{fy:.0f} q{rng.uniform(40,90):.0f},{rng.uniform(-20,20):.0f} {rng.uniform(90,180):.0f},{rng.uniform(-10,30):.0f}" stroke="#BDB7AC" stroke-width="2" fill="none" opacity="0.7"/>'
    for k in range(-8, 9) if floor != "checker" else []:
        xb = lerp(BX0, BX1, (k + 8) / 16)
        xf = 540 + (xb - 540) * 3.2
        s += f'<path d="M{xb:.1f},{BY1} L{xf:.1f},{H}" stroke="{P["floor2"]}" stroke-width="3"/>'
    for k in range(1, 8):
        tt = (k / 8) ** 1.8; y = lerp(BY1, H, tt)
        s += f'<path d="M0,{y:.1f} L{W},{y:.1f}" stroke="{P["floor2"]}" stroke-width="3"/>'
    # side-wall shelves: 5 shelf boards on each side converging to VP
    for side in (0, 1):
        xe = 0 if side == 0 else W; xb = BX0 if side == 0 else BX1
        for r in range(6):
            ye = 150 + r * 290; yb = BY0 + 40 + r * ((BY1 - BY0 - 80) / 5)
            # board as a thin quad
            s += quad([(xe, ye), (xb, yb), (xb, yb + 10), (xe, ye + 30)], P["wood"], sw=2)
            if r == 5: continue
            # stock items between this board and the next one
            ye2 = 150 + (r + 1) * 290; yb2 = BY0 + 40 + (r + 1) * ((BY1 - BY0 - 80) / 5)
            n = 9
            for j in range(n):
                t0, t1 = j / n + 0.012, (j + 1) / n - 0.012
                x0, x1 = lerp(xe, xb, t0 ** 0.75), lerp(xe, xb, t1 ** 0.75)
                top0, top1 = lerp(ye2, yb2, t0 ** 0.75), lerp(ye2, yb2, t1 ** 0.75)
                bot0, bot1 = lerp(ye + 4, yb, t0 ** 0.75), lerp(ye + 4, yb, t1 ** 0.75)
                hgt = rng.uniform(0.55, 0.85)
                ty0 = lerp(bot0, top0 + 20, hgt); ty1 = lerp(bot1, top1 + 6, hgt)
                col = P[rng.choice(STOCK)]
                if stock == "frames":
                    s += quad([(x0, ty0), (x1, ty1), (x1, bot1 - 2), (x0, bot0 - 2)], P["wood2"], sw=2)
                    ix = 0.18
                    s += quad([(lerp(x0, x1, ix), lerp(ty0, ty1, ix) + 8), (lerp(x0, x1, 1 - ix), lerp(ty0, ty1, 1 - ix) + 6),
                               (lerp(x0, x1, 1 - ix), lerp(bot0, bot1, 1 - ix) - 8), (lerp(x0, x1, ix), lerp(bot0, bot1, ix) - 8)], col, sw=0)
                elif stock == "jars":  # kitchen: steel dabbas + glass masala jars with coloured lids
                    if j % 2 == 0:
                        s += quad([(x0, ty0 + 6), (x1, ty1 + 4), (x1, bot1 - 2), (x0, bot0 - 2)], "#C9CED3", sw=2)
                        s += quad([(x0, ty0 + 6), (x1, ty1 + 4), (x1, ty1 + 14), (x0, ty0 + 16)], "#9EA6AD", sw=1.5)
                        s += f'<path d="M{lerp(x0, x1, 0.25):.1f},{lerp(ty0, bot0, 0.3):.1f} L{lerp(x0, x1, 0.25):.1f},{lerp(ty0, bot0, 0.85):.1f}" stroke="#FFFFFF" stroke-width="3" opacity="0.7"/>'
                    else:
                        spice = rng.choice(["#E9B44C", "#D9774B", "#B5452E", "#8DB27C", "#F2D28A", "#7A4A2E"])
                        s += quad([(x0, ty0 + 14), (x1, ty1 + 12), (x1, bot1 - 2), (x0, bot0 - 2)], "#EAF2F2", sw=2, op=0.95)
                        s += quad([(x0 + 3, lerp(ty0, bot0, 0.45)), (x1 - 3, lerp(ty1, bot1, 0.45)), (x1 - 3, bot1 - 5), (x0 + 3, bot0 - 5)], spice, sw=0)
                        s += quad([(x0 - 2, ty0 + 2), (x1 + 2, ty1), (x1 + 2, ty1 + 14), (x0 - 2, ty0 + 16)], col, sw=2)
                elif stock == "kirana":  # packets, oil bottles, biscuit boxes
                    kind = (j + r) % 3
                    if kind == 0:  # oil bottle
                        s += quad([(x0 + 4, ty0 + 18), (x1 - 4, ty1 + 16), (x1 - 4, bot1 - 2), (x0 + 4, bot0 - 2)], "#F2C94C", sw=2)
                        s += quad([(x0 + 4, lerp(ty0, bot0, 0.45)), (x1 - 4, lerp(ty1, bot1, 0.45)), (x1 - 4, lerp(ty1, bot1, 0.7)), (x0 + 4, lerp(ty0, bot0, 0.7))], col, sw=0)
                        s += quad([(lerp(x0, x1, 0.35), ty0 + 4), (lerp(x0, x1, 0.65), ty1 + 4), (lerp(x0, x1, 0.65), ty1 + 18), (lerp(x0, x1, 0.35), ty0 + 18)], "#D8423A", sw=1.5)
                    elif kind == 1:  # pillow packet
                        s += quad([(x0, ty0 + 10), (x1, ty1 + 8), (x1, bot1 - 2), (x0, bot0 - 2)], col, sw=2)
                        s += quad([(x0, ty0 + 10), (x1, ty1 + 8), (x1, ty1 + 18), (x0, ty0 + 20)], "#FFFFFF", sw=0, op=0.6)
                        s += f'<circle cx="{lerp(x0, x1, 0.5):.1f}" cy="{lerp(lerp(ty0, bot0, 0.6), lerp(ty1, bot1, 0.6), 0.5):.1f}" r="{max(2, (x1 - x0) * 0.18):.1f}" fill="#FFFFFF" opacity="0.8"/>'
                    else:  # box
                        s += quad([(x0, ty0), (x1, ty1), (x1, bot1 - 2), (x0, bot0 - 2)], col, sw=2)
                        s += quad([(x0, lerp(ty0, bot0, 0.3)), (x1, lerp(ty1, bot1, 0.3)), (x1, lerp(ty1, bot1, 0.5)), (x0, lerp(ty0, bot0, 0.5))], "#FFFFFF", sw=0, op=0.55)
                elif stock == "mithai":  # decorated mithai boxes with ribbon
                    s += quad([(x0, ty0 + 8), (x1, ty1 + 6), (x1, bot1 - 2), (x0, bot0 - 2)], rng.choice(["#E59AA8", "#E9B44C", "#D9774B", "#F4E3C8", "#8E7CC3"]), sw=2)
                    s += quad([(lerp(x0, x1, 0.42), lerp(ty0, ty1, 0.42) + 7), (lerp(x0, x1, 0.58), lerp(ty0, ty1, 0.58) + 7),
                               (lerp(x0, x1, 0.58), lerp(bot0, bot1, 0.58) - 2), (lerp(x0, x1, 0.42), lerp(bot0, bot1, 0.42) - 2)], "#C8323A", sw=0)
                    s += f'<path d="M{x0:.1f},{lerp(ty0, bot0, 0.5):.1f} L{x1:.1f},{lerp(ty1, bot1, 0.5):.1f}" stroke="#E9B44C" stroke-width="2"/>'
                elif stock == "cloth":  # folded fabric stacks with borders / prints
                    n_f = 3
                    for q in range(n_f):
                        fa = q / n_f; fb = (q + 1) / n_f
                        c2 = P[rng.choice(STOCK)]
                        y0a, y0b = lerp(ty0, bot0, fa), lerp(ty1, bot1, fa); y1a, y1b = lerp(ty0, bot0, fb), lerp(ty1, bot1, fb)
                        s += quad([(x0, y0a), (x1, y0b), (x1, y1b - 1), (x0, y1a - 1)], c2, sw=1.5)
                        s += f'<path d="M{x0:.1f},{lerp(y0a, y1a, 0.75):.1f} L{x1:.1f},{lerp(y0b, y1b, 0.75):.1f}" stroke="#E9B44C" stroke-width="2"/>'
                elif stock == "cafe":  # cookie jars, mugs, coffee packets
                    kind = (j + r) % 3
                    if kind == 0:
                        s += quad([(x0 + 3, ty0 + 10), (x1 - 3, ty1 + 8), (x1 - 3, bot1 - 2), (x0 + 3, bot0 - 2)], "#EAF6F6", sw=2, op=0.95)
                        for qq in (0.45, 0.7):
                            s += f'<circle cx="{lerp(x0, x1, 0.5):.1f}" cy="{lerp(lerp(ty0, bot0, qq), lerp(ty1, bot1, qq), 0.5):.1f}" r="{max(2, (x1 - x0) * 0.22):.1f}" fill="#C98E4C"/>'
                        s += quad([(x0, ty0 + 2), (x1, ty1), (x1, ty1 + 12), (x0, ty0 + 14)], "#8E5F3C", sw=1.5)
                    elif kind == 1:
                        s += quad([(x0 + 4, lerp(ty0, bot0, 0.4)), (x1 - 4, lerp(ty1, bot1, 0.4)), (x1 - 4, bot1 - 2), (x0 + 4, bot0 - 2)], col, sw=2)
                        s += quad([(x0 + 6, lerp(ty0, bot0, 0.6)), (x1 - 6, lerp(ty1, bot1, 0.6)), (x1 - 6, lerp(ty1, bot1, 0.72)), (x0 + 6, lerp(ty0, bot0, 0.72))], "#FFFFFF", sw=0, op=0.7)
                    else:
                        s += quad([(x0, ty0 + 6), (x1, ty1 + 4), (x1, bot1 - 2), (x0, bot0 - 2)], "#6B4630", sw=2)
                        s += quad([(x0 + 2, lerp(ty0, bot0, 0.4)), (x1 - 2, lerp(ty1, bot1, 0.4)), (x1 - 2, lerp(ty1, bot1, 0.62)), (x0 + 2, lerp(ty0, bot0, 0.62))], col, sw=0)
                elif stock == "resin":  # resin trays / coasters / clocks with ocean-wave pours
                    base = rng.choice(["#F4EEE2", "#FBF6EC", "#EAF4F6"])
                    s += quad([(x0, ty0 + 6), (x1, ty1 + 4), (x1, bot1 - 2), (x0, bot0 - 2)], base, sw=2)
                    wy0, wy1 = lerp(ty0, bot0, 0.5), lerp(ty1, bot1, 0.45)
                    wave = rng.choice(["#3E86B8", "#5BA3C9", "#E59AA8", "#7FB8B0", "#8E7CC3"])
                    s += quad([(x0 + 2, wy0), (x1 - 2, wy1), (x1 - 2, bot1 - 4), (x0 + 2, bot0 - 4)], wave, sw=0)
                    s += f'<path d="M{x0+2:.1f},{wy0:.1f} L{x1-2:.1f},{wy1:.1f}" stroke="#FFFFFF" stroke-width="3"/>'
                elif stock == "pharmacy":  # medicine cartons with a cross, syrup bottles, tablet strips
                    kind = (j + r) % 3
                    if kind == 0:
                        s += quad([(x0, ty0 + 8), (x1, ty1 + 6), (x1, bot1 - 2), (x0, bot0 - 2)], "#FBFBF7", sw=2)
                        s += quad([(x0, lerp(ty0, bot0, 0.25)), (x1, lerp(ty1, bot1, 0.25)), (x1, lerp(ty1, bot1, 0.42)), (x0, lerp(ty0, bot0, 0.42))], col, sw=0)
                        cxm = lerp(x0, x1, 0.5); cym = lerp(lerp(ty0, bot0, 0.68), lerp(ty1, bot1, 0.68), 0.5); rr = max(2, (x1 - x0) * 0.16)
                        s += f'<path d="M{cxm-rr:.1f},{cym:.1f} H{cxm+rr:.1f} M{cxm:.1f},{cym-rr:.1f} V{cym+rr:.1f}" stroke="#D8423A" stroke-width="{max(1.5, rr*0.6):.1f}"/>'
                    elif kind == 1:
                        s += quad([(x0 + 4, ty0 + 20), (x1 - 4, ty1 + 18), (x1 - 4, bot1 - 2), (x0 + 4, bot0 - 2)], "#A8653A", sw=2, op=0.95)
                        s += quad([(x0 + 4, lerp(ty0, bot0, 0.5)), (x1 - 4, lerp(ty1, bot1, 0.5)), (x1 - 4, lerp(ty1, bot1, 0.75)), (x0 + 4, lerp(ty0, bot0, 0.75))], "#FBFBF7", sw=0)
                        s += quad([(lerp(x0, x1, 0.3), ty0 + 8), (lerp(x0, x1, 0.7), ty1 + 8), (lerp(x0, x1, 0.7), ty1 + 20), (lerp(x0, x1, 0.3), ty0 + 20)], "#3A3F48", sw=1.5)
                    else:
                        s += quad([(x0, ty0 + 4), (x1, ty1 + 2), (x1, bot1 - 2), (x0, bot0 - 2)], col, sw=2)
                        s += quad([(x0 + 3, lerp(ty0, bot0, 0.35)), (x1 - 3, lerp(ty1, bot1, 0.35)), (x1 - 3, lerp(ty1, bot1, 0.55)), (x0 + 3, lerp(ty0, bot0, 0.55))], "#FFFFFF", sw=0, op=0.75)
                elif stock == "bakery":  # bread loaves, bun trays, cookie jars, cake boxes
                    kind = (j + r) % 4
                    cxm = lerp(x0, x1, 0.5); bot = lerp(bot0, bot1, 0.5); wd = (x1 - x0)
                    hh = abs(bot - lerp(ty0, ty1, 0.5))
                    if kind == 0:  # loaf (sized by shelf height so it survives the steep side perspective)
                        lh = hh * 0.45
                        s += f'<path d="M{x0+1:.1f},{bot0-2:.1f} L{x1-1:.1f},{bot1-2:.1f} L{x1-1:.1f},{bot1-lh*0.7:.1f} Q{cxm:.1f},{bot-lh*1.25:.1f} {x0+1:.1f},{bot0-lh*0.7:.1f} Z" fill="#D9A05B" stroke="{OL}" stroke-width="1.8"/>'
                        s += f'<path d="M{lerp(x0,x1,0.35):.1f},{bot-lh*0.7:.1f} l{wd*0.12:.1f},{-lh*0.25:.1f} M{lerp(x0,x1,0.6):.1f},{bot-lh*0.75:.1f} l{wd*0.12:.1f},{-lh*0.25:.1f}" stroke="#A8692E" stroke-width="2"/>'
                    elif kind == 1:  # stacked buns
                        r_ = max(4.0, min(wd * 0.42, hh * 0.18))
                        for b_ in range(2):
                            s += f'<ellipse cx="{cxm:.1f}" cy="{bot - r_ - b_ * r_ * 1.5:.1f}" rx="{max(3.0, wd*0.42):.1f}" ry="{r_:.1f}" fill="#E8B866" stroke="{OL}" stroke-width="1.5"/>'
                    elif kind == 2:  # cookie jar
                        s += quad([(x0 + 3, ty0 + 12), (x1 - 3, ty1 + 10), (x1 - 3, bot1 - 2), (x0 + 3, bot0 - 2)], "#EAF4F6", sw=2)
                        for b_ in range(3):
                            s += f'<circle cx="{lerp(x0, x1, 0.3 + b_ * 0.2):.1f}" cy="{lerp(lerp(ty0,bot0,0.6), lerp(ty1,bot1,0.6), 0.5) + (b_%2)*6:.1f}" r="{wd*0.12:.1f}" fill="#B9773B" stroke="{OL}" stroke-width="1"/>'
                        s += quad([(x0 + 1, ty0 + 6), (x1 - 1, ty1 + 4), (x1 - 1, ty1 + 14), (x0 + 1, ty0 + 16)], "#E59AA8", sw=1.5)
                    else:  # pink cake box with ribbon
                        s += quad([(x0, ty0 + 14), (x1, ty1 + 12), (x1, bot1 - 2), (x0, bot0 - 2)], "#F7D6DE", sw=2)
                        s += f'<path d="M{cxm:.1f},{lerp(ty0,ty1,0.5)+13:.1f} V{bot-2:.1f}" stroke="#C2185B" stroke-width="3"/>'
                elif stock == "media":  # editor's shelves: hard drives with LEDs, camera boxes, film reels, cable coils
                    kind = (j + r) % 4
                    cxm = lerp(x0, x1, 0.5); bot = lerp(bot0, bot1, 0.5); wd = (x1 - x0); hh = abs(bot - lerp(ty0, ty1, 0.5))
                    if kind == 0:  # stacked hard drives
                        for b_ in range(2):
                            yb_ = b_ * hh * 0.22
                            s += quad([(x0 + 2, bot0 - 2 - yb_ - hh * 0.2), (x1 - 2, bot1 - 2 - yb_ - hh * 0.2), (x1 - 2, bot1 - 2 - yb_), (x0 + 2, bot0 - 2 - yb_)], "#3E3A44", sw=1.5)
                            s += f'<circle cx="{lerp(x0, x1, 0.75):.1f}" cy="{bot - yb_ - hh * 0.1:.1f}" r="{max(1.5, wd*0.06):.1f}" fill="#7FE0A0"/>'
                    elif kind == 1:  # camera box (cardboard with lens icon)
                        s += quad([(x0, ty0 + 10), (x1, ty1 + 8), (x1, bot1 - 2), (x0, bot0 - 2)], "#D9B98E", sw=2)
                        s += f'<circle cx="{cxm:.1f}" cy="{lerp(lerp(ty0,bot0,0.6), lerp(ty1,bot1,0.6), 0.5):.1f}" r="{max(2.5, wd*0.2):.1f}" fill="#3E3A44" stroke="{OL}" stroke-width="1"/>'
                    elif kind == 2:  # film reel standing on edge
                        rr = max(4.0, min(wd * 0.42, hh * 0.38))
                        s += f'<circle cx="{cxm:.1f}" cy="{bot - rr - 2:.1f}" r="{rr:.1f}" fill="#8C949B" stroke="{OL}" stroke-width="1.5"/>'
                        for a_ in range(3):
                            s += f'<circle cx="{cxm + rr*0.5*math.cos(a_*2.1):.1f}" cy="{bot - rr - 2 + rr*0.5*math.sin(a_*2.1):.1f}" r="{rr*0.22:.1f}" fill="#4A4A52"/>'
                    else:  # coloured file boxes (project folders)
                        s += quad([(x0, ty0), (x1, ty1), (x1, bot1 - 2), (x0, bot0 - 2)], col, sw=2)
                        s += quad([(lerp(x0,x1,0.2), lerp(ty0,bot0,0.3)), (lerp(x0,x1,0.8), lerp(ty1,bot1,0.3)), (lerp(x0,x1,0.8), lerp(ty1,bot1,0.45)), (lerp(x0,x1,0.2), lerp(ty0,bot0,0.45))], "#FFFFFF", sw=0)
                elif stock == "phones":  # phone boxes (white with a phone outline), cover packs, charger boxes
                    kind = (j + r) % 3
                    if kind == 0:
                        s += quad([(x0 + 2, ty0 + 6), (x1 - 2, ty1 + 4), (x1 - 2, bot1 - 2), (x0 + 2, bot0 - 2)], "#FBFBF7", sw=2)
                        s += quad([(lerp(x0, x1, 0.3), lerp(ty0, bot0, 0.22)), (lerp(x0, x1, 0.7), lerp(ty1, bot1, 0.22)), (lerp(x0, x1, 0.7), lerp(ty1, bot1, 0.82)), (lerp(x0, x1, 0.3), lerp(ty0, bot0, 0.82))], "#2B2B30", sw=0)
                    elif kind == 1:
                        s += quad([(x0 + 2, ty0 + 12), (x1 - 2, ty1 + 10), (x1 - 2, bot1 - 2), (x0 + 2, bot0 - 2)], col, sw=2)
                        s += quad([(lerp(x0, x1, 0.2), lerp(ty0, bot0, 0.4)), (lerp(x0, x1, 0.8), lerp(ty1, bot1, 0.4)), (lerp(x0, x1, 0.8), lerp(ty1, bot1, 0.55)), (lerp(x0, x1, 0.2), lerp(ty0, bot0, 0.55))], "#FFFFFF", sw=0)
                    else:
                        s += quad([(x0 + 2, ty0 + 20), (x1 - 2, ty1 + 18), (x1 - 2, bot1 - 2), (x0 + 2, bot0 - 2)], "#3E3A44", sw=2)
                        s += f'<circle cx="{lerp(x0, x1, 0.5):.1f}" cy="{lerp(lerp(ty0, bot0, 0.6), lerp(ty1, bot1, 0.6), 0.5):.1f}" r="{max(2, (x1-x0)*0.15):.1f}" fill="#E9B44C"/>'
                elif stock == "hardware":  # paint cans, pipe bundles, taps on cards, toolboxes
                    kind = (j + r) % 4
                    if kind == 0:  # paint can with drip
                        s += quad([(x0 + 2, ty0 + 10), (x1 - 2, ty1 + 8), (x1 - 2, bot1 - 2), (x0 + 2, bot0 - 2)], "#C9CED3", sw=2)
                        s += quad([(x0 + 2, lerp(ty0, bot0, 0.35)), (x1 - 2, lerp(ty1, bot1, 0.35)), (x1 - 2, lerp(ty1, bot1, 0.75)), (x0 + 2, lerp(ty0, bot0, 0.75))], col, sw=0)
                        s += f'<path d="M{lerp(x0, x1, 0.3):.1f},{ty0+10:.1f} q2,10 0,16" stroke="{col}" stroke-width="3"/>'
                    elif kind == 1:  # pipe bundle (circles = pipe ends)
                        cy0 = lerp(lerp(ty0, bot0, 0.55), lerp(ty1, bot1, 0.55), 0.5); rr = max(2.5, (x1 - x0) * 0.14)
                        for a_ in range(3):
                            for b_ in range(2):
                                s += f'<circle cx="{lerp(x0, x1, 0.25 + a_ * 0.25):.1f}" cy="{cy0 + (b_ - 0.5) * rr * 2.1:.1f}" r="{rr:.1f}" fill="{["#F4F1EA", "#8C949B", "#3E86B8"][(a_ + r) % 3]}" stroke="{OL}" stroke-width="1.5"/>'
                    elif kind == 2:  # tap on a card
                        s += quad([(x0 + 2, ty0 + 4), (x1 - 2, ty1 + 2), (x1 - 2, bot1 - 2), (x0 + 2, bot0 - 2)], "#FFF8EC", sw=2)
                        cxm = lerp(x0, x1, 0.5); cym = lerp(lerp(ty0, bot0, 0.5), lerp(ty1, bot1, 0.5), 0.5); rr = max(3, (x1 - x0) * 0.18)
                        s += f'<path d="M{cxm-rr:.1f},{cym:.1f} h{rr*2:.1f} v{rr*0.8:.1f} M{cxm:.1f},{cym:.1f} v-{rr:.1f} h-{rr*0.6:.1f}" stroke="#8C949B" stroke-width="{max(2, rr*0.5):.1f}" fill="none"/>'
                    else:  # toolbox
                        s += quad([(x0, ty0 + 14), (x1, ty1 + 12), (x1, bot1 - 2), (x0, bot0 - 2)], "#C8323A" if r % 2 else "#2E6FB5", sw=2)
                        s += quad([(lerp(x0, x1, 0.3), ty0 + 6), (lerp(x0, x1, 0.7), ty1 + 6), (lerp(x0, x1, 0.7), ty1 + 14), (lerp(x0, x1, 0.3), ty0 + 14)], "#3E3A44", sw=1.5)
                else:  # boxes / folded cloth
                    s += quad([(x0, ty0), (x1, ty1), (x1, bot1 - 2), (x0, bot0 - 2)], col, sw=2)
                    for q in (0.33, 0.66):
                        s += f'<path d="M{x0:.1f},{lerp(ty0, bot0, q):.1f} L{x1:.1f},{lerp(ty1, bot1, q):.1f}" stroke="{OL}" stroke-width="1.5" opacity="0.35"/>'
        # vertical posts
        for tpost in (0.0, 0.55, 1.0):
            xp = lerp(xe, xb, tpost ** 0.75)
            y_top = lerp(150, BY0 + 40, tpost ** 0.75); y_bot = lerp(150 + 5 * 290 + 30, BY1 - 40 + 10, tpost ** 0.75)
            s += f'<path d="M{xp:.1f},{y_top:.1f} L{xp:.1f},{y_bot:.1f}" stroke="{P["wood2"]}" stroke-width="{lerp(16, 6, tpost):.1f}"/>'
    # back wall content
    s += (f'<rect x="{BX0+70}" y="{BY0+40}" width="{BX1-BX0-140}" height="110" rx="12" fill="{sign_col}" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="{BY0+112}" font-family="{FONT}" font-weight="800" font-size="{min(56, int((BX1 - BX0 - 170) / (0.62 * max(1, len(sign)))))}" fill="#FFFFFF" text-anchor="middle">{sign}</text>')
    for dx in (BX0 + 36, BX1 - 36):  # small diyas instead of text
        s += (f'<path d="M{dx-22},{BY0+96} Q{dx},{BY0+122} {dx+22},{BY0+96} Z" fill="#D9774B" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{dx},{BY0+94} Q{dx-9},{BY0+76} {dx},{BY0+62} Q{dx+9},{BY0+76} {dx},{BY0+94} Z" fill="#F6C445" stroke="#E07B2A" stroke-width="2"/>')
    # marigold toran across back wall top
    for k in range(18):
        x = BX0 + 10 + k * (BX1 - BX0 - 20) / 17; y = BY0 + 12 + 14 * math.sin(k / 17 * math.pi)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{["#F28C28", "#F6C445"][k % 2]}" stroke="#B5651D" stroke-width="1.5"/>'
    if back_items == "frames":
        for k, (x, y, w, h) in enumerate([(BX0 + 60, BY0 + 200, 130, 100), (BX0 + 220, BY0 + 190, 140, 120), (BX0 + 390, BY0 + 200, 130, 100),
                                           (BX0 + 120, BY0 + 330, 120, 90), (BX0 + 330, BY0 + 330, 120, 90)]):
            col = PAL[STOCK[(k + 2) % len(STOCK)]]
            s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAL["wood2"]}" stroke="{OL}" stroke-width="3"/>'
                  f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="{col}"/>'
                  f'<circle cx="{x+w*0.4}" cy="{y+h*0.45}" r="{h*0.13}" fill="#C98E66"/><circle cx="{x+w*0.6}" cy="{y+h*0.45}" r="{h*0.13}" fill="#B9825E"/>'
                  f'<path d="M{x+w*0.25},{y+h-10} q{w*0.15},-{h*0.35} {w*0.3},0 Z" fill="#B5477A"/><path d="M{x+w*0.47},{y+h-10} q{w*0.14},-{h*0.35} {w*0.28},0 Z" fill="#E9B44C"/>')
    if back_items == "studio":  # editor's wall: window with city, cork board, reel posters
        s += (f'<rect x="{BX0+300}" y="{BY0+190}" width="230" height="200" rx="8" fill="#BFD9F0" stroke="{OL}" stroke-width="5"/>'
              f'<path d="M{BX0+330},{BY0+390} v-70 h30 v70 M{BX0+370},{BY0+390} v-110 h40 v110 M{BX0+420},{BY0+390} v-50 h30 v50 M{BX0+460},{BY0+390} v-90 h40 v90" fill="#9FB2C9" stroke="{OL}" stroke-width="2"/>'
              f'<path d="M{BX0+415},{BY0+190} V{BY0+390}" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="{BX0+40}" y="{BY0+190}" width="220" height="170" rx="6" fill="#C9A06A" stroke="{PAL["wood2"]}" stroke-width="8"/>')
        for k, (nx, ny) in enumerate([(60, 210), (120, 220), (180, 206), (70, 280), (140, 290), (200, 276)]):
            s += f'<rect x="{BX0+nx}" y="{BY0+ny}" width="46" height="46" fill="{["#FFE57A", "#FFB3C1", "#B8E6C9"][k % 3]}" stroke="{OL}" stroke-width="1.5" transform="rotate({(k%3-1)*5} {BX0+nx+23} {BY0+ny+23})"/>'
        s += (f'<rect x="{BX0+60}" y="{BY0+400}" width="110" height="80" rx="4" fill="{PAL["lav"]}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX0+100},{BY0+420} l30,20 l-30,20 Z" fill="#FFFFFF"/>')
    if back_items == "pegboard":  # hardware: pegboard with hanging tools
        s += f'<rect x="{BX0+40}" y="{BY0+180}" width="{BX1-BX0-80}" height="300" fill="#D9B98E" stroke="{OL}" stroke-width="3"/>'
        for gx in range(BX0 + 60, BX1 - 40, 30):
            for gy in range(BY0 + 200, BY0 + 470, 30):
                s += f'<circle cx="{gx}" cy="{gy}" r="3" fill="#A8825C"/>'
        tools = [("hammer", BX0 + 90), ("spanner", BX0 + 170), ("saw", BX0 + 260), ("pliers", BX0 + 360), ("screwdriver", BX0 + 430), ("spanner", BX0 + 490)]
        for nm, tx in tools:
            ty = BY0 + 220
            if nm == "hammer":
                s += f'<rect x="{tx-5}" y="{ty+20}" width="10" height="110" fill="#A8744B" stroke="{OL}" stroke-width="2"/><rect x="{tx-28}" y="{ty}" width="56" height="26" rx="4" fill="#5A5A62" stroke="{OL}" stroke-width="2"/>'
            elif nm == "spanner":
                s += f'<rect x="{tx-6}" y="{ty+10}" width="12" height="120" rx="5" fill="#B9C0C6" stroke="{OL}" stroke-width="2"/><circle cx="{tx}" cy="{ty+10}" r="16" fill="#B9C0C6" stroke="{OL}" stroke-width="2"/><rect x="{tx-6}" y="{ty-8}" width="12" height="14" fill="#D9B98E"/>'
            elif nm == "saw":
                s += f'<path d="M{tx-20},{ty} L{tx+30},{ty} L{tx+30},{ty+130} L{tx-20},{ty+110} Z" fill="#C9CED3" stroke="{OL}" stroke-width="2"/><rect x="{tx-30}" y="{ty-10}" width="40" height="34" rx="8" fill="#C8323A" stroke="{OL}" stroke-width="2"/>'
            elif nm == "pliers":
                s += f'<path d="M{tx-8},{ty} L{tx-14},{ty+130} M{tx+8},{ty} L{tx+14},{ty+130}" stroke="#E9B44C" stroke-width="12" stroke-linecap="round"/><circle cx="{tx}" cy="{ty+10}" r="10" fill="#8C949B" stroke="{OL}" stroke-width="2"/>'
            else:
                s += f'<rect x="{tx-10}" y="{ty}" width="20" height="56" rx="6" fill="#2E8B57" stroke="{OL}" stroke-width="2"/><rect x="{tx-3}" y="{ty+56}" width="6" height="80" fill="#B9C0C6" stroke="{OL}" stroke-width="1.5"/>'
    if back_items == "rail":  # rail of hanging kurtas
        s += f'<path d="M{BX0+40},{BY0+200} H{BX1-40}" stroke="#8C949B" stroke-width="8" stroke-linecap="round"/>'
        for k in range(7):
            kx = BX0 + 75 + k * 72; kc = PAL[STOCK[(k * 3 + seed) % len(STOCK)]]
            s += (f'<path d="M{kx},{BY0+200} q-8,-14 0,-20" stroke="#8C949B" stroke-width="3" fill="none"/>'
                  f'<path d="M{kx-24},{BY0+206} L{kx+24},{BY0+206} L{kx+30},{BY0+232} L{kx+22},{BY0+234} L{kx+26},{BY0+330} L{kx-26},{BY0+330} L{kx-22},{BY0+234} L{kx-30},{BY0+232} Z" fill="{kc}" stroke="{OL}" stroke-width="2.5"/>'
                  f'<path d="M{kx-24},{BY0+316} H{kx+24}" stroke="#E9B44C" stroke-width="4"/>')
        # mannequin on the back wall right
        s += (f'<circle cx="{BX1-70}" cy="{BY0+370}" r="20" fill="#E8DCCB" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX1-110},{BY0+400} Q{BX1-70},{BY0+385} {BX1-30},{BY0+400} L{BX1-40},{BY0+520} L{BX1-100},{BY0+520} Z" fill="{PAL["pink"]}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX1-70},{BY0+520} V{BY0+600} M{BX1-95},{BY0+600} H{BX1-45}" stroke="#6B4630" stroke-width="5"/>')
    if back_items == "menu":  # chalkboard menu
        s += (f'<rect x="{BX0+90}" y="{BY0+180}" width="{BX1-BX0-180}" height="300" rx="12" fill="#2F3B36" stroke="#8E5F3C" stroke-width="12"/>'
              f'<text x="540" y="{BY0+232}" font-family="{FONT}" font-weight="800" font-size="36" fill="#FFF3C8" text-anchor="middle">MENU</text>')
        for k, (a_, b_) in enumerate([("Kadak chai", "20"), ("Coffee", "40"), ("Bun maska", "30"), ("Sandwich", "50")]):
            s += (f'<text x="{BX0+120}" y="{BY0+285+k*48}" font-family="{FONT}" font-weight="700" font-size="28" fill="#FFFFFF">{a_}</text>'
                  f'<text x="{BX1-120}" y="{BY0+285+k*48}" font-family="{FONT}" font-weight="700" font-size="28" fill="#E9B44C" text-anchor="end">₹{b_}</text>')
    if back_items == "clinic":  # eye chart, certificate, body poster, wall clock, wash basin
        s += (f'<rect x="{BX0+40}" y="{BY0+190}" width="150" height="230" rx="6" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/>')
        for k, (txt, sz) in enumerate([("E", 54), ("F P", 36), ("T O Z", 26), ("L P E D", 19), ("P E C F D", 15)]):
            s += f'<text x="{BX0+115}" y="{BY0+250+k*38}" font-family="{FONT}" font-weight="800" font-size="{sz}" fill="#3A2C24" text-anchor="middle">{txt}</text>'
        s += (f'<rect x="{BX0+220}" y="{BY0+190}" width="150" height="110" rx="4" fill="#E9B44C" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="{BX0+232}" y="{BY0+202}" width="126" height="86" fill="#FFFBF0"/>'
              f'<text x="{BX0+295}" y="{BY0+236}" font-family="{FONT}" font-weight="800" font-size="20" fill="#3E7A72" text-anchor="middle">M.B.B.S.</text>'
              f'<path d="M{BX0+250},{BY0+256} H{BX0+340} M{BX0+250},{BY0+272} H{BX0+330}" stroke="#9AA3A8" stroke-width="3"/>'
              f'<circle cx="{BX0+340}" cy="{BY0+278}" r="9" fill="#D8423A"/>')
        s += (f'<rect x="{BX0+400}" y="{BY0+180}" width="150" height="250" rx="6" fill="#E2F0E6" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="{BX0+475}" cy="{BY0+225}" r="24" fill="#E7B48C" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX0+440},{BY0+260} Q{BX0+475},{BY0+250} {BX0+510},{BY0+260} L{BX0+500},{BY0+380} L{BX0+450},{BY0+380} Z" fill="#E7B48C" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX0+462},{BY0+290} q13,30 26,0" stroke="#D8423A" stroke-width="4" fill="none"/><ellipse cx="{BX0+475}" cy="{BY0+330}" rx="18" ry="14" fill="#E59AA8" stroke="{OL}" stroke-width="2"/>')
        s += (f'<circle cx="{BX0+300}" cy="{BY0+370}" r="44" fill="#FFFFFF" stroke="{OL}" stroke-width="5"/>'
              f'<path d="M{BX0+300},{BY0+370} V{BY0+340} M{BX0+300},{BY0+370} L{BX0+322},{BY0+382}" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
        s += (f'<rect x="{BX0+160}" y="{BY0+470}" width="260" height="34" rx="6" fill="#FBFBF7" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{BX0+180}" y="{BY0+504}" width="220" height="{BY1-BY0-504}" fill="#EDEBE4" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX0+60},{BY1} V{BY0+520} H{BX0+130} V{BY1}" fill="#D8E6EE" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{BX1-120}" y="{BY0+470}" width="90" height="{BY1-BY0-470}" rx="8" fill="#7FB8B0" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX1-75},{BY0+470} V{BY0+420}" stroke="#8C949B" stroke-width="6"/><rect x="{BX1-100}" y="{BY0+400}" width="50" height="26" rx="4" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>')
    if back_items == "kitchen":
        # window with curtains, hanging ladles, tiffin stack + calendar
        s += (f'<rect x="{BX0+170}" y="{BY0+190}" width="240" height="190" rx="8" fill="#BFE0E6" stroke="{OL}" stroke-width="5"/>'
              f'<path d="M{BX0+290},{BY0+190} V{BY0+380} M{BX0+170},{BY0+285} H{BX0+410}" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{BX0+160},{BY0+180} Q{BX0+210},{BY0+290} {BX0+176},{BY0+390} L{BX0+150},{BY0+390} Z" fill="{PAL["pink"]}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{BX0+420},{BY0+180} Q{BX0+370},{BY0+290} {BX0+404},{BY0+390} L{BX0+430},{BY0+390} Z" fill="{PAL["pink"]}" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{BX0+140}" y="{BY0+172}" width="300" height="12" rx="6" fill="{PAL["wood2"]}"/>')
        s += f'<rect x="{BX0+30}" y="{BY0+200}" width="90" height="10" rx="5" fill="{PAL["wood2"]}" stroke="{OL}" stroke-width="2"/>'
        for k in range(3):
            hx = BX0 + 46 + k * 28
            s += (f'<path d="M{hx},{BY0+210} V{BY0+300}" stroke="#8C949B" stroke-width="6" stroke-linecap="round"/>'
                  f'<ellipse cx="{hx}" cy="{BY0+306}" rx="12" ry="9" fill="#B9C0C6" stroke="{OL}" stroke-width="2"/>')
        s += (f'<rect x="{BX1-130}" y="{BY0+190}" width="90" height="120" rx="6" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{BX1-130}" y="{BY0+190}" width="90" height="30" rx="6" fill="{PAL["terra"]}" stroke="{OL}" stroke-width="3"/>')
        for r in range(3):
            for c in range(3): s += f'<rect x="{BX1-120+c*28}" y="{BY0+232+r*24}" width="18" height="14" fill="#E6D8C1"/>'
        # back worktop with steel tiffin stacks
        s += (f'<rect x="{BX0}" y="{BY0+460}" width="{BX1-BX0}" height="40" fill="#B98556" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{BX0}" y="{BY0+500}" width="{BX1-BX0}" height="{BY1-BY0-500}" fill="#9C6B45" stroke="{OL}" stroke-width="3"/>')
        for k in range(5):
            tx = BX0 + 50 + k * 104
            for j in range(3):
                s += f'<rect x="{tx}" y="{BY0+404-j*34}" width="64" height="32" rx="6" fill="#C9CED3" stroke="{OL}" stroke-width="2.5"/>'
            s += f'<path d="M{tx+8},{BY0+336} Q{tx+32},{BY0+300} {tx+56},{BY0+336}" stroke="#8C949B" stroke-width="5" fill="none"/>'
    # ceiling fan + tube light
    s += (f'<path d="M540,0 V150" stroke="{OL}" stroke-width="5"/><ellipse cx="540" cy="160" rx="30" ry="14" fill="#B9AFA4" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M540,160 L330,190 L330,204 L540,174 Z" fill="#D9D1C6" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M540,160 L750,190 L750,204 L540,174 Z" fill="#D9D1C6" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="440" y="{BY0-40}" width="200" height="16" rx="8" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>')
    # soft light pool + vignette
    s += ('<defs><radialGradient id="lp" cx="0.5" cy="0.42" r="0.6"><stop offset="0" stop-color="#FFF6DD" stop-opacity="0.45"/>'
          '<stop offset="1" stop-color="#FFF6DD" stop-opacity="0"/></radialGradient>'
          '<radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#3A2A20" stop-opacity="0.28"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#lp)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>')
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 150, 80, 30)))
    return img

def counter_fg(top=1300, items="studio"):
    """Foreground counter in DukaanDidi style: thick warm-brown slab + front panel, a few props."""
    s = (f'<rect x="-10" y="{top}" width="1100" height="42" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+42}" width="1100" height="{1920-top}" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+42}" width="1100" height="14" fill="#87593A"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+90}" width="240" height="{1920-top-130}" rx="10" fill="none" stroke="#87593A" stroke-width="5"/>'
    if items == "studio":
        s += (f'<path d="M700,{top} L740,{top-110} L940,{top-110} L912,{top} Z" fill="#3A3F48" stroke="{OL}" stroke-width="4"/><path d="M748,{top-100} L930,{top-100} L906,{top-8} L718,{top-8} Z" fill="#8FC4E8"/>'
              f'<rect x="120" y="{top-46}" width="200" height="46" rx="6" fill="#B5477A" stroke="{OL}" stroke-width="4"/><path d="M140,{top-24} H300" stroke="#E9B44C" stroke-width="4"/>'
              f'<rect x="340" y="{top-70}" width="120" height="70" rx="12" fill="#2E2E33" stroke="{OL}" stroke-width="4"/><circle cx="400" cy="{top-35}" r="22" fill="#55595F" stroke="{OL}" stroke-width="3"/>')
    return svg(s)

def plain(c1="#EFE5D3", c2="#E8DCC6", floor_y=1400):
    s = f'<rect width="{W}" height="{H}" fill="{c1}"/><rect y="{floor_y}" width="{W}" height="{H-floor_y}" fill="{c2}"/>'
    s += ('<defs><radialGradient id="vg" cx="0.5" cy="0.45" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#3A2A20" stop-opacity="0.2"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    return svg(s)

# ------------------------------------------------------------------ storefront (Chaipter-style exterior)
OPEN = (110, 600, 970, 1420)   # shop opening x0,y0,x1,y1

def facade(sign, sign_col, sub="", seed=3, mode="day", left_neighbor=("KIRANA", "#7FB8B0"), right_neighbor=("CHAI", "#D9774B")):
    rng = random.Random(seed); P = PAL
    sky = {"day": ("#CFE3EA", "#F4ECDD"), "evening": ("#F2B48E", "#F7DDBE"), "morning": ("#F8E2C4", "#FBF1E2")}[mode]
    s = (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
         f'<rect width="{W}" height="400" fill="url(#sk)"/>')
    # upper floor
    s += f'<rect x="0" y="120" width="{W}" height="340" fill="#E8D9C2" stroke="{OL}" stroke-width="3"/>'
    for k, x in enumerate((90, 420, 750)):
        lit = mode == "evening" and k != 1
        s += (f'<rect x="{x}" y="180" width="240" height="170" rx="10" fill="{"#F7D98A" if lit else "#B9D4DC"}" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{x+120},180 V350" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x+6},186 Q{x+60},270 {x+6},344 Z" fill="{P[rng.choice(["pink","lav","teal","mustard"])]}" opacity="0.9"/>'
              f'<rect x="{x-10}" y="350" width="260" height="14" fill="#CDB99D" stroke="{OL}" stroke-width="3"/>')
        for j in range(9): s += f'<rect x="{x+j*29}" y="364" width="6" height="56" fill="#7A6A5E"/>'
        s += f'<rect x="{x-10}" y="418" width="260" height="10" fill="#7A6A5E"/>'
    # bunting across
    s += f'<path d="M0,110 Q540,170 1080,110" stroke="{OL}" stroke-width="2" fill="none"/>'
    for k in range(14):
        tt = (k + 0.5) / 14; x = tt * W; y = 110 + 60 * 4 * tt * (1 - tt) / 2 * 2 - 30 * 4 * tt * (1 - tt) + 30 * 4 * tt * (1 - tt)
        y = 110 + 60 * tt * (1 - tt) * 2
        s += f'<path d="M{x-18},{y} L{x+18},{y} L{x},{y+40} Z" fill="{P[STOCK[k % 6]]}" stroke="{OL}" stroke-width="2"/>'
    # wires
    s += f'<path d="M-10,60 Q540,140 1090,70" stroke="#3A2E28" stroke-width="3" fill="none"/><path d="M-10,90 Q540,160 1090,100" stroke="#3A2E28" stroke-width="2.5" fill="none"/>'
    # shop body
    x0, y0, x1, y1 = OPEN
    s += f'<rect x="40" y="440" width="1000" height="1080" fill="#E9D7B9" stroke="{OL}" stroke-width="4"/>'
    s += (f'<rect x="70" y="455" width="940" height="120" rx="14" fill="{sign_col}" stroke="{OL}" stroke-width="5"/>'
          f'<text x="540" y="532" font-family="{FONT}" font-weight="800" font-size="66" fill="#FFFFFF" text-anchor="middle">{sign}</text>'
          f'<text x="540" y="566" font-family="{FONT}" font-weight="600" font-size="26" fill="#FFF3DA" text-anchor="middle">{sub}</text>')
    # neighbours peeking at the edges
    for side, (nm, col) in ((0, left_neighbor), (1, right_neighbor)):
        nx = -150 if side == 0 else 1040
        s += (f'<rect x="{nx}" y="420" width="190" height="1100" fill="#DCC9AA" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="{nx+10}" y="470" width="170" height="90" rx="10" fill="{col}" stroke="{OL}" stroke-width="4"/>'
              f'<text x="{nx+95 + (40 if side == 0 else -40)}" y="528" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFFFFF" text-anchor="middle">{nm}</text>'
              f'<rect x="{nx+20}" y="620" width="150" height="760" fill="#F4E7CF" stroke="{OL}" stroke-width="3"/>')
        for r in range(5):
            for j in range(3):
                s += f'<rect x="{nx+30+j*48}" y="{650+r*140}" width="38" height="100" rx="5" fill="{P[STOCK[(r+j+side) % 8]]}" stroke="{OL}" stroke-width="2"/>'
    # footpath
    s += f'<rect x="0" y="1520" width="{W}" height="400" fill="#D9C8AC"/><rect x="0" y="1520" width="{W}" height="16" fill="#C4B08F"/>'
    for r in range(5):
        y = 1536 + r * 80; off = 0 if r % 2 == 0 else 60
        for k in range(-1, 10): s += f'<rect x="{k*120+off}" y="{y}" width="118" height="78" fill="none" stroke="#CDBA99" stroke-width="3"/>'
    return svg(s)

def facade_frame(awning=("#8E7CC3", "#FBF6EC"), garland=True, step=True):
    """Foreground layer: pillars + awning around the opening + front step (drawn over the characters)."""
    x0, y0, x1, y1 = OPEN; P = PAL
    s = (f'<rect x="40" y="580" width="{x0-40}" height="940" fill="#D9C2A0" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{x1}" y="580" width="{1040-x1}" height="940" fill="#D9C2A0" stroke="{OL}" stroke-width="4"/>')
    for k in range(11):
        s += f'<path d="M40,{620+k*84} H{x0} M{x1},{620+k*84} H1040" stroke="#BFA582" stroke-width="3"/>'
    n = 10; sw_ = (x1 - x0 + 60) / n
    for k in range(n):
        c = awning[k % 2]; xa = x0 - 30 + k * sw_
        s += (f'<path d="M{xa},{y0-20} L{xa+sw_},{y0-20} L{xa+sw_+3},{y0+40} L{xa-3},{y0+40} Z" fill="{c}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{xa-3},{y0+40} Q{xa+sw_/2},{y0+66} {xa+sw_+3},{y0+40}" fill="{c}" stroke="{OL}" stroke-width="3"/>')
    if garland:
        for k in range(20):
            x = x0 + 10 + k * (x1 - x0 - 20) / 19; y = y0 + 80 + 22 * math.sin(k / 19 * math.pi)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{["#F28C28", "#F6C445"][k % 2]}" stroke="#B5651D" stroke-width="1.5"/>'
    # shop counter inside the opening + step
    s += (f'<rect x="{x0}" y="1300" width="{x1-x0}" height="30" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{x0}" y="1330" width="{x1-x0}" height="{y1-1330}" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>')
    for k in range(3): s += f'<rect x="{x0+30+k*(x1-x0-60)/3}" y="1350" width="{(x1-x0-60)/3-20}" height="{y1-1370}" rx="8" fill="none" stroke="#87593A" stroke-width="4"/>'
    if step: s += f'<rect x="20" y="{y1}" width="1040" height="100" fill="#CBB79A" stroke="{OL}" stroke-width="4"/>'
    s += (f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{OL}" stroke-width="6"/>'
          f'<rect x="{x0+12}" y="{y0+60}" width="{x1-x0-24}" height="14" rx="7" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>')
    return svg(s)

def storefront_bg(sign, sign_col, sub, stock="frames", mode="day", seed=3, theme="beige", floor="tiles", wood="oak", back_items="frames", **nb):
    base = facade(sign, sign_col, sub, seed, mode, **nb)
    if theme != "beige":
        tint = Image.new("RGBA", base.size, THEMES[theme]["side"] + "00")
        tint = Image.new("RGBA", base.size, tuple(int(THEMES[theme]["wall"][i:i + 2], 16) for i in (1, 3, 5)) + (70,))
        mask = Image.new("L", base.size, 0); mask.paste(70, (40, 440, 1040, 1520))
        tint.putalpha(mask); base.alpha_composite(tint)
    x0, y0, x1, y1 = OPEN
    inner = room(sign, sign_col, stock, seed, mode, back_items=back_items, theme=theme, floor=floor, wood=wood).resize((x1 - x0, int((x1 - x0) * 1920 / 1080)))
    inner = inner.crop((0, int(inner.height * 0.12), inner.width, int(inner.height * 0.12) + (y1 - y0)))
    base.alpha_composite(inner, (x0, y0))
    return base

def room_with_board(sign, sign_col, stock, title, rows, mode="day", seed=5):
    """Room whose back wall shows a menu/packages board instead of frames."""
    img = room(sign, sign_col, stock, seed, mode, back_items="none")
    s = (f'<rect x="{BX0+90}" y="{BY0+190}" width="{BX1-BX0-180}" height="330" rx="14" fill="#FBF6EC" stroke="#8E6B4E" stroke-width="9"/>'
         f'<text x="540" y="{BY0+245}" font-family="{FONT}" font-weight="800" font-size="34" fill="#3E7A72" text-anchor="middle">{title}</text>')
    for k, (nm, col) in enumerate(rows):
        s += (f'<rect x="{BX0+130}" y="{BY0+270+k*78}" width="{BX1-BX0-260}" height="62" rx="10" fill="{col}" stroke="{OL}" stroke-width="3"/>'
              f'<text x="540" y="{BY0+312+k*78}" font-family="{FONT}" font-weight="800" font-size="34" fill="#FFFFFF" text-anchor="middle">{nm}</text>')
    img.alpha_composite(svg(s))
    return img

def venue(mode="night"):
    """Wedding venue in DukaanDidi palette: drapes, fairy lights, marigold mandap, flower wall."""
    night = mode == "night"
    P = PAL
    s = (f'<defs><linearGradient id="vb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#4B3A5E" if night else "#F4E3D3"}"/>'
         f'<stop offset="1" stop-color="{"#7A4E63" if night else "#EFD3C2"}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#vb)"/>')
    for k in range(8):
        x = k * 150 - 40
        s += f'<path d="M{x},0 Q{x+75},170 {x+150},0 Z" fill="{["#F4E3C8", "#E9B44C"][k % 2]}" stroke="{OL}" stroke-width="2" opacity="0.95"/>'
    rng = random.Random(4)
    for r in range(5):
        y0 = 200 + r * 70
        for k in range(24):
            tt = k / 23; x = tt * W; y = y0 + 70 * tt * (1 - tt) * 2
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#FFE7A0" opacity="0.22"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#FFE7A0"/>'
    # mandap
    s += (f'<rect x="200" y="600" width="680" height="44" rx="8" fill="#B5477A" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M200,600 Q540,450 880,600" fill="#D9774B" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="220" y="644" width="44" height="900" fill="#E9B44C" stroke="{OL}" stroke-width="4"/><rect x="816" y="644" width="44" height="900" fill="#E9B44C" stroke="{OL}" stroke-width="4"/>')
    for gx in range(280, 820, 34):
        L = 160 + 50 * math.sin(gx / 50)
        for j in range(int(L // 20)):
            s += f'<circle cx="{gx}" cy="{652+j*20}" r="10" fill="{["#F28C28", "#F6C445"][(j + gx // 34) % 2]}" stroke="#B5651D" stroke-width="1.5"/>'
    s += f'<rect x="264" y="840" width="552" height="704" fill="#F7E1E4" stroke="{OL}" stroke-width="3"/>'
    for k in range(60):
        s += f'<circle cx="{280+rng.random()*520:.0f}" cy="{850+rng.random()*420:.0f}" r="{rng.choice([9,11,13])}" fill="{rng.choice(["#F28C28","#F6C445","#E59AA8","#FFFFFF"])}"/>'
    s += f'<rect x="0" y="1540" width="{W}" height="380" fill="{"#6E4A52" if night else "#E3C9AE"}"/>'
    s += f'<path d="M420,1540 L660,1540 L860,1920 L220,1920 Z" fill="#B5477A" opacity="0.9"/>'
    s += ('<defs><radialGradient id="vg2" cx="0.5" cy="0.45" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#2A1A20" stop-opacity="0.35"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#vg2)"/>')
    return svg(s)


def kitchen_fg(top=1300, busy=True):
    """Foreground kitchen platform: granite slab, gas stove with kadhai + cooker, steel tiffins, veggies."""
    s = (f'<rect x="-10" y="{top}" width="1100" height="46" fill="#5E5A57" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M60,{top+14} l40,6 M300,{top+26} l30,-4 M620,{top+12} l50,8 M900,{top+30} l26,-6" stroke="#8A8580" stroke-width="3"/>'
         f'<rect x="-10" y="{top+46}" width="1100" height="{1920-top}" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+46}" width="1100" height="14" fill="#87593A"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+92}" width="240" height="{1920-top-130}" rx="10" fill="none" stroke="#87593A" stroke-width="5"/>'
        s += f'<rect x="{130+k*270}" y="{top+120}" width="40" height="12" rx="6" fill="#D9C2A0" stroke="{OL}" stroke-width="2"/>'
    if busy:
        # stove
        s += (f'<rect x="560" y="{top-40}" width="420" height="44" rx="8" fill="#2F3238" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="600" cy="{top-18}" r="8" fill="#B9C0C6"/><circle cx="940" cy="{top-18}" r="8" fill="#B9C0C6"/>')
        # kadhai with sabzi
        s += (f'<path d="M600,{top-60} Q680,{top-2} 760,{top-60} Z" fill="#3A3A40" stroke="{OL}" stroke-width="4"/>'
              f'<ellipse cx="680" cy="{top-60}" rx="80" ry="16" fill="#E9A23B" stroke="{OL}" stroke-width="3"/>'
              f'<circle cx="660" cy="{top-62}" r="7" fill="#8DB27C"/><circle cx="700" cy="{top-58}" r="6" fill="#D9774B"/><circle cx="684" cy="{top-66}" r="5" fill="#8DB27C"/>'
              f'<path d="M760,{top-58} l40,-10" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
        # pressure cooker
        s += (f'<rect x="820" y="{top-130}" width="120" height="92" rx="16" fill="#C9CED3" stroke="{OL}" stroke-width="4"/>'
              f'<ellipse cx="880" cy="{top-130}" rx="62" ry="14" fill="#B0B7BD" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="870" y="{top-162}" width="20" height="30" rx="5" fill="#2F3238" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M940,{top-120} h70" stroke="#2F3238" stroke-width="14" stroke-linecap="round"/>')
        # steel tiffin stack + veggies on the left
        for j in range(3):
            s += f'<rect x="80" y="{top-40-j*42}" width="110" height="40" rx="8" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
        s += f'<path d="M94,{top-166} Q135,{top-220} 176,{top-166}" stroke="#8C949B" stroke-width="7" fill="none"/>'
        s += (f'<ellipse cx="300" cy="{top-22}" rx="70" ry="24" fill="#D7B98C" stroke="{OL}" stroke-width="3"/>'
              f'<circle cx="275" cy="{top-38}" r="22" fill="#D9453B" stroke="{OL}" stroke-width="3"/><circle cx="318" cy="{top-40}" r="20" fill="#C98E4C" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M340,{top-46} q30,-40 60,-30" stroke="#5E9A4E" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return svg(s)

def living_room(mode="evening"):
    """Evening living room: wall, window, framed photos, TV on a cabinet, sofa back (foreground drawn separately)."""
    P = PAL
    s = (f'<rect width="{W}" height="{H}" fill="#EBDDC6"/><rect y="1380" width="{W}" height="540" fill="#D3BE9F"/>'
         f'<rect y="1370" width="{W}" height="16" fill="#B99E7C"/>')
    s += (f'<rect x="80" y="420" width="300" height="360" rx="10" fill="#F2B48E" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M230,420 V780 M80,600 H380" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M60,400 Q140,600 90,800 L50,800 Z M400,400 Q320,600 370,800 L410,800 Z" fill="{P["teal"]}" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="300" cy="500" r="26" fill="#FFF3C8" opacity="0.9"/>')
    for k, (x, y, w, h) in enumerate([(470, 360, 150, 120), (650, 340, 120, 150), (800, 380, 160, 110)]):
        s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{P["wood2"]}" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="{P[STOCK[k+1]]}"/>'
              f'<circle cx="{x+w/2}" cy="{y+h*0.45}" r="{h*0.16}" fill="#C98E66"/><path d="M{x+w*0.3},{y+h-10} q{w*0.2},-{h*0.35} {w*0.4},0 Z" fill="#B5477A"/>')
    # TV on cabinet (right side)
    s += (f'<rect x="560" y="1100" width="460" height="280" rx="10" fill="{P["wood"]}" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M790,1110 V1370" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="600" y="760" width="380" height="250" rx="14" fill="#2B2B33" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="618" y="778" width="344" height="214" rx="6" fill="#E59AA8"/>'
          f'<circle cx="720" cy="870" r="34" fill="#C98E66"/><path d="M680,992 q40,-80 80,0 Z" fill="#B5477A"/>'
          f'<circle cx="860" cy="860" r="32" fill="#B9825E"/><path d="M820,992 q40,-80 80,0 Z" fill="#3E7A72"/>'
          f'<rect x="770" y="1010" width="40" height="90" fill="#2B2B33"/>')
    s += f'<rect x="80" y="1180" width="60" height="200" rx="8" fill="{P["terra"]}" stroke="{OL}" stroke-width="3"/><path d="M110,1180 q-60,-120 0,-220 q60,100 0,220" fill="{P["green"]}" stroke="{OL}" stroke-width="3"/>'
    s += ('<defs><radialGradient id="tvg" cx="0.75" cy="0.47" r="0.5"><stop offset="0" stop-color="#FFE2C8" stop-opacity="0.35"/>'
          '<stop offset="1" stop-color="#FFE2C8" stop-opacity="0"/></radialGradient>'
          '<radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#3A2A20" stop-opacity="0.3"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#tvg)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>')
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 150, 80, 22)))
    return img

def sofa_fg(top=1500):
    s = (f'<rect x="-20" y="{top}" width="700" height="140" rx="40" fill="#8E7CC3" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="-20" y="{top+110}" width="700" height="{1920-top}" fill="#7A69AE" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="560" y="{top-20}" width="140" height="460" rx="40" fill="#8E7CC3" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="60" y="{top+150}" width="220" height="120" rx="30" fill="#E9B44C" stroke="{OL}" stroke-width="4"/>')
    return svg(s)


def kirana_fg(top=1300, busy=True):
    """Kirana counter: wooden counter, toffee jars, weighing scale, open sacks of rice/dal in front."""
    s = (f'<rect x="-10" y="{top}" width="1100" height="42" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+42}" width="1100" height="{1920-top}" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+42}" width="1100" height="14" fill="#87593A"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+90}" width="240" height="{1920-top-130}" rx="10" fill="none" stroke="#87593A" stroke-width="5"/>'
    if busy:
        for k, col in enumerate(["#E59AA8", "#E9B44C", "#8DB27C"]):  # toffee jars
            x = 70 + k * 120
            s += (f'<rect x="{x}" y="{top-120}" width="100" height="120" rx="18" fill="#EAF6F6" stroke="{OL}" stroke-width="3" opacity="0.95"/>'
                  f'<rect x="{x+6}" y="{top-70}" width="88" height="64" rx="12" fill="{col}"/>'
                  f'<rect x="{x+10}" y="{top-140}" width="80" height="24" rx="6" fill="#D8423A" stroke="{OL}" stroke-width="3"/>')
            for j in range(4): s += f'<circle cx="{x+20+j*20}" cy="{top-44}" r="7" fill="#FFFFFF" opacity="0.7"/>'
        # weighing scale
        s += (f'<rect x="760" y="{top-30}" width="240" height="30" rx="6" fill="#4E5A66" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="800" y="{top-100}" width="160" height="72" rx="10" fill="#5E6B78" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="820" y="{top-88}" width="120" height="40" rx="6" fill="#B8F2C8" stroke="{OL}" stroke-width="2"/>'
              f'<text x="880" y="{top-58}" font-family="{FONT}" font-weight="800" font-size="30" fill="#2E5E3A" text-anchor="middle">1.000</text>'
              f'<ellipse cx="880" cy="{top-108}" rx="110" ry="14" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>')
    return svg(s)

def sacks_fg(y=1680):
    """Open jute sacks of rice, dal, sugar at the very front (bottom corners)."""
    s = ""
    for k, (x, col, lab) in enumerate([(-30, "#F6F1E6", "CHAWAL"), (800, "#E9B44C", "DAL")]):
        s += (f'<path d="M{x},{y+260} Q{x+20},{y} {x+60},{y-20} L{x+250},{y-20} Q{x+290},{y} {x+310},{y+260} Z" fill="#C8A878" stroke="{OL}" stroke-width="4"/>'
              f'<ellipse cx="{x+155}" cy="{y-20}" rx="100" ry="26" fill="{col}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x+40},{y+60} L{x+270},{y+60}" stroke="#A88858" stroke-width="4"/>')
    return svg(s)

def mithai_fg(top=1300, plate=False):
    """Glass display counter with trays of kaju katli, laddoo, jalebi, barfi."""
    s = (f'<rect x="-10" y="{top-150}" width="1100" height="150" fill="#DFF1F2" stroke="{OL}" stroke-width="4" opacity="0.55"/>'
         f'<rect x="-10" y="{top}" width="1100" height="34" fill="#C7A06A" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+34}" width="1100" height="{1920-top}" fill="#B5477A" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+34}" width="1100" height="16" fill="#E9B44C"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+90}" width="240" height="{1920-top-130}" rx="10" fill="none" stroke="#8E2F5C" stroke-width="5"/>'
        s += f'<circle cx="{150+k*270}" cy="{top+200}" r="34" fill="none" stroke="#E9B44C" stroke-width="5"/>'
    # trays inside the glass
    trays = [(30, "katli"), (290, "laddoo"), (550, "jalebi"), (810, "barfi")]
    for x, kind in trays:
        s += f'<rect x="{x}" y="{top-60}" width="240" height="50" rx="8" fill="#D9D1C6" stroke="{OL}" stroke-width="3"/>'
        for j in range(5):
            cx = x + 26 + j * 47
            if kind == "katli": s += f'<path d="M{cx},{top-90} L{cx+20},{top-70} L{cx},{top-50} L{cx-20},{top-70} Z" fill="#EFE3CF" stroke="{OL}" stroke-width="2"/><path d="M{cx-8},{top-74} L{cx+8},{top-74}" stroke="#C9CED3" stroke-width="3"/>'
            if kind == "laddoo": s += f'<circle cx="{cx}" cy="{top-74}" r="20" fill="#F2A33A" stroke="{OL}" stroke-width="2"/><circle cx="{cx-6}" cy="{top-80}" r="4" fill="#FFD27A"/>'
            if kind == "jalebi": s += f'<circle cx="{cx}" cy="{top-74}" r="18" fill="none" stroke="#F28C28" stroke-width="7"/><circle cx="{cx}" cy="{top-74}" r="7" fill="none" stroke="#F28C28" stroke-width="5"/>'
            if kind == "barfi": s += f'<rect x="{cx-18}" y="{top-92}" width="36" height="34" rx="4" fill="#F7EFE0" stroke="{OL}" stroke-width="2"/><rect x="{cx-18}" y="{top-92}" width="36" height="10" fill="#8DB27C"/>'
    if plate:
        s += (f'<ellipse cx="840" cy="{top-6}" rx="110" ry="24" fill="#E8E2D8" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="740" y="{top-110}" width="200" height="60" rx="10" fill="#FFF7E6" stroke="{OL}" stroke-width="3"/>'
              f'<text x="840" y="{top-70}" font-family="{FONT}" font-weight="800" font-size="30" fill="#B5452E" text-anchor="middle">CHAKHIYE!</text>')
        for j in range(4):
            cx = 790 + j * 34
            s += f'<path d="M{cx},{top-36} L{cx+14},{top-22} L{cx},{top-8} L{cx-14},{top-22} Z" fill="#EFE3CF" stroke="{OL}" stroke-width="2"/>'
    return svg(s)

def wall_board(text, sub="", col="#D8423A"):
    """Hanging board overlay for the back wall (centred on the vanishing area)."""
    s = (f'<path d="M420,{BY0+180} L540,{BY0+140} L660,{BY0+180}" stroke="{OL}" stroke-width="4" fill="none"/>'
         f'<rect x="{BX0+60}" y="{BY0+180}" width="{BX1-BX0-120}" height="{150 if sub else 110}" rx="12" fill="#FBF6EC" stroke="{col}" stroke-width="8"/>'
         f'<text x="540" y="{BY0+252}" font-family="{FONT}" font-weight="800" font-size="50" fill="{col}" text-anchor="middle">{text}</text>')
    if sub: s += f'<text x="540" y="{BY0+305}" font-family="{FONT}" font-weight="700" font-size="30" fill="#4A3A30" text-anchor="middle">{sub}</text>'
    return svg(s)


def boutique_fg(top=1300, wood="white", sale=False):
    """Boutique counter: fabric bolts, measuring tape, scissors; optional SALE tags."""
    wa, wb = WOODS[wood]
    s = (f'<rect x="-10" y="{top}" width="1100" height="40" fill="{wa}" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+40}" width="1100" height="{1920-top}" fill="{wb}" stroke="{OL}" stroke-width="4"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+90}" width="240" height="{1920-top-130}" rx="10" fill="none" stroke="{OL}" stroke-width="3" opacity="0.35"/>'
    for k, col in enumerate(["#B5477A", "#3E7A72", "#E9B44C"]):  # fabric bolts lying on the counter
        x = 70 + k * 140
        s += (f'<rect x="{x}" y="{top-56}" width="120" height="56" rx="10" fill="{col}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x+10},{top-40} H{x+110} M{x+10},{top-20} H{x+110}" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>')
    s += (f'<path d="M640,{top-6} q80,-30 160,0 q80,30 160,0" stroke="#F2C230" stroke-width="16" fill="none"/>'
          f'<path d="M650,{top-6} q80,-30 160,0" stroke="{OL}" stroke-width="2" fill="none" stroke-dasharray="4 10"/>'
          f'<circle cx="820" cy="{top-40}" r="16" fill="none" stroke="#8C949B" stroke-width="6"/><circle cx="850" cy="{top-40}" r="16" fill="none" stroke="#8C949B" stroke-width="6"/>')
    if sale:
        s += (f'<rect x="420" y="{top+120}" width="240" height="120" rx="14" fill="#D8423A" stroke="{OL}" stroke-width="4" transform="rotate(-6 540 {top+180})"/>'
              f'<text x="540" y="{top+200}" font-family="{FONT}" font-weight="800" font-size="62" fill="#FFFFFF" text-anchor="middle" transform="rotate(-6 540 {top+180})">50% OFF</text>')
    return svg(s)

def cafe_fg(top=1300, wood="walnut"):
    """Cafe counter: chai kettle on a stove, glass cups, cake stand, cash box."""
    wa, wb = WOODS[wood]
    s = (f'<rect x="-10" y="{top}" width="1100" height="40" fill="{wa}" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+40}" width="1100" height="{1920-top}" fill="{wb}" stroke="{OL}" stroke-width="4"/>')
    for k in range(9):
        s += f'<path d="M{k*125},{top+40} V1920" stroke="{OL}" stroke-width="3" opacity="0.25"/>'
    s += (f'<path d="M80,{top-110} Q80,{top-150} 150,{top-150} Q220,{top-150} 220,{top-110} L210,{top} L90,{top} Z" fill="#C9CED3" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M220,{top-90} q50,-10 70,-50" stroke="{OL}" stroke-width="10" fill="none" stroke-linecap="round"/>'
          f'<path d="M110,{top-170} q10,-20 0,-40 M150,{top-170} q10,-20 0,-40" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.8"/>')
    for k in range(4):
        x = 330 + k * 60
        s += (f'<path d="M{x},{top-70} L{x+40},{top-70} L{x+34},{top} L{x+6},{top} Z" fill="#F4E7CF" stroke="{OL}" stroke-width="3" opacity="0.95"/>'
              f'<rect x="{x+6}" y="{top-46}" width="28" height="44" fill="#C98E4C" opacity="0.85"/>')
    s += (f'<ellipse cx="800" cy="{top-6}" rx="120" ry="18" fill="#E8E2D8" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="794" y="{top-60}" width="12" height="54" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
          f'<ellipse cx="800" cy="{top-64}" rx="100" ry="16" fill="#E8E2D8" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M730,{top-70} Q760,{top-130} 800,{top-130} Q840,{top-130} 870,{top-70} Z" fill="#E59AA8" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M730,{top-90} Q800,{top-104} 870,{top-90}" stroke="#FFFFFF" stroke-width="6" fill="none"/>')
    return svg(s)


def clinic_fg(top=1300, candle=False, pad=True):
    """Doctor's desk in the foreground: glass-topped white desk, prescription pad, BP machine, pen stand, tablet strips."""
    s = (f'<rect x="-10" y="{top}" width="1100" height="40" fill="#E9E2D6" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+4}" width="1100" height="10" fill="#BFE0E6" opacity="0.7"/>'
         f'<rect x="-10" y="{top+40}" width="1100" height="{1920-top}" fill="#C9BFAF" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+40}" width="1100" height="14" fill="#B5AA98"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+90}" width="240" height="{1920-top-130}" rx="10" fill="none" stroke="#B5AA98" stroke-width="5"/>'
    # BP machine (left)
    s += (f'<rect x="60" y="{top-90}" width="190" height="92" rx="10" fill="#3A3F48" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="76" y="{top-78}" width="158" height="58" rx="6" fill="#FBFBF7"/>'
          f'<path d="M90,{top-34} H220" stroke="#D8423A" stroke-width="5"/><circle cx="270" cy="{top-30}" r="26" fill="#2F3238" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M250,{top-50} Q300,{top-120} 330,{top-40}" stroke="#2F3238" stroke-width="7" fill="none"/>')
    # pen stand + tablet strips
    s += (f'<rect x="840" y="{top-86}" width="70" height="86" rx="8" fill="#7FB8B0" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M856,{top-86} L846,{top-140} M876,{top-86} L878,{top-150} M896,{top-86} L908,{top-136}" stroke="#3E6FD0" stroke-width="8" stroke-linecap="round"/>'
          f'<rect x="700" y="{top-28}" width="110" height="26" rx="5" fill="#D8E6EE" stroke="{OL}" stroke-width="3" transform="rotate(-8 755 {top-15})"/>')
    for k in range(4): s += f'<circle cx="{718+k*24}" cy="{top-16-k*3}" r="7" fill="#E59AA8" stroke="{OL}" stroke-width="1.5"/>'
    if pad:
        s += (f'<path d="M420,{top-6} L640,{top-6} L660,{top+30} L400,{top+30} Z" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>'
              f'<text x="430" y="{top+22}" font-family="{FONT}" font-weight="800" font-size="24" fill="#2E8B57">Rx</text>'
              f'<path d="M480,{top+8} H630 M470,{top+20} H640" stroke="#7EA6D8" stroke-width="3"/>')
    if candle:
        s += (f'<ellipse cx="560" cy="{top+2}" rx="40" ry="10" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="545" y="{top-110}" width="30" height="112" rx="5" fill="#FBF3DE" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M560,{top-110} V{top-122}" stroke="{OL}" stroke-width="3"/>')
    return svg(s)
