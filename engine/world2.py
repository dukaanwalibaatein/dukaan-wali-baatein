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

def room(sign="SHOP", sign_col="#8E7CC3", stock="boxes", seed=2, mode="day", back_items="frames"):
    rng = random.Random(seed)
    P = PAL
    s = ""
    # ceiling, floor, side walls (polygons between frame corners and back wall corners)
    s += quad([(0, 0), (W, 0), (BX1, BY0), (BX0, BY0)], P["ceil"], sw=0)
    s += quad([(0, H), (W, H), (BX1, BY1), (BX0, BY1)], P["floor"], sw=0)
    s += quad([(0, 0), (BX0, BY0), (BX0, BY1), (0, H)], P["side"], sw=0)
    s += quad([(W, 0), (BX1, BY0), (BX1, BY1), (W, H)], P["side2"], sw=0)
    s += f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0}" fill="{P["wall"]}"/>'
    # floor tiles (converging lines + horizontal bands with perspective spacing)
    for k in range(-8, 9):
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
          f'<text x="540" y="{BY0+112}" font-family="{FONT}" font-weight="800" font-size="56" fill="#FFFFFF" text-anchor="middle">{sign}</text>')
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

def storefront_bg(sign, sign_col, sub, stock="frames", mode="day", seed=3, **nb):
    base = facade(sign, sign_col, sub, seed, mode, **nb)
    x0, y0, x1, y1 = OPEN
    inner = room(sign, sign_col, stock, seed, mode).resize((x1 - x0, int((x1 - x0) * 1920 / 1080)))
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
