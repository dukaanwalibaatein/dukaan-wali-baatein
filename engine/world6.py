"""Sets for Ep14 (Kishan's noodles rehdi at a Mussoorie viewpoint). Chaipter-style depth, DukaanDidi soft colours.
No brand / app names anywhere (owner rule). All 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, quad, PAL, OL, FONT, W, H

SKY = {"day": ("#A9D8EC", "#E6F4F7"), "evening": ("#F08A5D", "#FBD39A"), "night": ("#1F2347", "#463E6E")}
HILL = {"day": ["#B9CCE0", "#9DBBC9", "#7FA79A", "#5F8E72"],
        "evening": ["#C98FA0", "#A97890", "#7E6480", "#5A4E68"],
        "night": ["#3A3E66", "#30355A", "#272C4C", "#1F2440"]}
RAIL_Y = 1130          # top of the parapet wall at the cliff edge (khaai behind it)

def _ridge(y0, amp, seed, col, n=7):
    rng = random.Random(seed)
    pts = [(-20, y0)]
    for i in range(n + 1):
        x = i * W / n
        pts.append((x, y0 - amp * (0.4 + 0.6 * rng.random())))
    d = f"M-20,{H} L-20,{y0} " + " ".join(
        f"Q{(pts[i][0]+pts[i+1][0])/2:.0f},{min(pts[i][1],pts[i+1][1])-amp*0.3:.0f} {pts[i+1][0]:.0f},{pts[i+1][1]:.0f}"
        for i in range(len(pts) - 1)) + f" L{W+20},{H} Z"
    return f'<path d="{d}" fill="{col}"/>'

def _deodar(x, base, h, col, col2):
    s = f'<rect x="{x-h*0.03:.0f}" y="{base-h*0.12:.0f}" width="{h*0.06:.0f}" height="{h*0.12:.0f}" fill="#5A3E2C"/>'
    for k in range(4):
        w = h * (0.42 - k * 0.08); y = base - h * 0.1 - k * h * 0.2
        s += f'<path d="M{x-w:.0f},{y:.0f} L{x:.0f},{y-h*0.34:.0f} L{x+w:.0f},{y:.0f} Z" fill="{col if k % 2 == 0 else col2}" stroke="{OL}" stroke-width="2"/>'
    return s

def hill_view(mode="day", seed=51, seats=False, cafe_glow=False):
    """Mussoorie viewpoint: layered hills over a valley, deodars, a stone parapet + railing at the cliff edge,
    cobbled plaza in the foreground. seats=True adds the 'Sunset wali seat' corner behind the cart."""
    rng = random.Random(seed)
    a, b = SKY[mode]
    s = (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/>'
         f'<stop offset="0.62" stop-color="{b}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#sk)"/>')
    if mode == "night":
        for _ in range(70):
            s += f'<circle cx="{rng.randint(0, W)}" cy="{rng.randint(20, 700)}" r="{rng.choice([1.5, 2, 2.5])}" fill="#FFF6DD" opacity="0.85"/>'
        s += '<circle cx="820" cy="250" r="56" fill="#FFF3C8"/><circle cx="844" cy="236" r="50" fill="#1F2347"/>'
    elif mode == "evening":
        s += '<circle cx="380" cy="600" r="130" fill="#FFE3A0" opacity="0.5"/><circle cx="380" cy="600" r="80" fill="#FFD07A"/>'
    else:
        s += '<circle cx="860" cy="220" r="62" fill="#FFF4CC" opacity="0.9"/>'
    # clouds
    if mode != "night":
        for cx, cy, sc in ((200, 300, 1.0), (700, 420, 0.8), (480, 180, 0.6)):
            col = "#FFFFFF" if mode == "day" else "#FBD6C8"
            s += "".join(f'<circle cx="{cx+dx*sc:.0f}" cy="{cy+dy*sc:.0f}" r="{r*sc:.0f}" fill="{col}" opacity="0.85"/>'
                         for dx, dy, r in ((0, 0, 50), (55, -18, 60), (115, 0, 46), (60, 18, 50)))
    hc = HILL[mode]
    s += _ridge(760, 150, seed, hc[0]) + _ridge(860, 130, seed + 1, hc[1])
    # hill town on the second ridge: little houses (lit windows at night/evening)
    for i in range(16):
        x = 40 + i * 64 + rng.randint(-10, 10); y = 760 + rng.randint(-40, 40)
        wc = rng.choice(["#F3D7DC", "#E6D2B0", "#CFE0D2", "#F2C9A0"]) if mode == "day" else "#4A4670"
        s += (f'<rect x="{x}" y="{y}" width="34" height="26" fill="{wc}" stroke="{OL}" stroke-width="1.5"/>'
              f'<path d="M{x-4},{y} L{x+17},{y-14} L{x+38},{y} Z" fill="{rng.choice(["#C8553D", "#7A8A9A", "#3E7A72"])}" stroke="{OL}" stroke-width="1.5"/>')
        if mode != "day":
            s += f'<rect x="{x+12}" y="{y+8}" width="10" height="10" fill="#FFD98A"/>'
    s += _ridge(960, 110, seed + 2, hc[2])
    for i in range(9):
        x = 30 + i * 125 + rng.randint(-20, 20)
        s += _deodar(x, 1000 + rng.randint(-20, 30), 150 + rng.randint(-20, 40), hc[3], hc[2])
    s += _ridge(1060, 70, seed + 3, hc[3])
    # valley mist
    s += f'<rect x="0" y="980" width="{W}" height="120" fill="#FFFFFF" opacity="{0.18 if mode != "night" else 0.06}"/>'
    # big deodars framing the sides
    dc = ("#3F7A5C", "#4E8A66") if mode == "day" else (("#4E4466", "#5A4E72") if mode == "evening" else ("#1A2038", "#222844"))
    s += _deodar(60, RAIL_Y + 40, 620, *dc) + _deodar(1040, RAIL_Y + 30, 560, *dc)
    # plaza (cobbles) in perspective
    g1, g2 = {"day": ("#D9CBB4", "#C7B79C"), "evening": ("#D6B49C", "#C29E86"), "night": ("#5E5878", "#4E4866")}[mode]
    s += f'<rect x="0" y="{RAIL_Y+80}" width="{W}" height="{H-RAIL_Y-80}" fill="{g1}"/>'
    for k in range(1, 10):
        y = RAIL_Y + 80 + (H - RAIL_Y - 80) * (k / 10) ** 1.6
        s += f'<path d="M0,{y:.0f} H{W}" stroke="{g2}" stroke-width="3"/>'
    for k in range(-8, 9):
        s += f'<path d="M{540+k*40},{RAIL_Y+80} L{540+k*190},{H}" stroke="{g2}" stroke-width="3"/>'
    # parapet wall (stone) + iron railing
    wcol = {"day": "#B9B0A2", "evening": "#B79A8E", "night": "#4A4660"}[mode]
    s += f'<rect x="0" y="{RAIL_Y}" width="{W}" height="80" fill="{wcol}" stroke="{OL}" stroke-width="3"/>'
    for r in range(2):
        for c in range(14):
            x = c * 80 + (r % 2) * 40 - 40
            s += f'<rect x="{x}" y="{RAIL_Y+r*40}" width="80" height="40" fill="none" stroke="{OL}" stroke-width="1.5" opacity="0.45"/>'
    s += f'<rect x="0" y="{RAIL_Y-12}" width="{W}" height="14" rx="6" fill="#7A6A5E" stroke="{OL}" stroke-width="2"/>'
    for x in range(20, W, 60):
        s += f'<rect x="{x}" y="{RAIL_Y-110}" width="8" height="100" fill="#3E3A44"/>'
    s += f'<rect x="0" y="{RAIL_Y-116}" width="{W}" height="10" rx="4" fill="#3E3A44"/>'
    s += f'<rect x="0" y="{RAIL_Y-64}" width="{W}" height="6" fill="#3E3A44"/>'
    # VIEWPOINT board on the right
    s += (f'<rect x="880" y="{RAIL_Y-330}" width="12" height="230" fill="#6B4A32" stroke="{OL}" stroke-width="2"/>'
          f'<rect x="800" y="{RAIL_Y-360}" width="180" height="70" rx="10" fill="#2E6B4E" stroke="{OL}" stroke-width="3"/>'
          f'<text x="890" y="{RAIL_Y-314}" font-family="{FONT}" font-weight="800" font-size="34" fill="#FFF8EC" text-anchor="middle">VIEWPOINT</text>')
    if seats:
        s += _seats(mode)
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 140, 80, 22)))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 70, 36)))
    return img

def _seats(mode):
    """'Sunset wali seat': 6 wooden stools along the parapet, a lantern on a post and a painted board."""
    s = ""
    for i, x in enumerate((120, 250, 380, 700, 830, 960)):
        y = RAIL_Y + 150 + (i % 2) * 10
        s += (f'<ellipse cx="{x}" cy="{y}" rx="52" ry="16" fill="#B98556" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{x-46}" y="{y}" width="92" height="14" fill="#8E5F3C" stroke="{OL}" stroke-width="2"/>'
              f'<path d="M{x-36},{y+14} L{x-44},{y+90} M{x+36},{y+14} L{x+44},{y+90} M{x},{y+14} L{x},{y+86}" stroke="#6B4A32" stroke-width="9" stroke-linecap="round"/>')
    lit = mode != "day"
    s += (f'<rect x="534" y="{RAIL_Y-300}" width="12" height="380" fill="#4A4442" stroke="{OL}" stroke-width="2"/>'
          f'<path d="M540,{RAIL_Y-300} q40,0 40,30" stroke="#4A4442" stroke-width="8" fill="none"/>'
          + (f'<circle cx="580" cy="{RAIL_Y-235}" r="70" fill="#FFD98A" opacity="0.35"/>' if lit else "")
          + f'<rect x="560" y="{RAIL_Y-270}" width="40" height="60" rx="8" fill="{"#FFE7A0" if lit else "#F4F1EA"}" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="556" y="{RAIL_Y-278}" width="48" height="10" fill="#4A4442"/><rect x="556" y="{RAIL_Y-212}" width="48" height="8" fill="#4A4442"/>')
    s += (f'<rect x="330" y="{RAIL_Y-230}" width="190" height="96" rx="12" fill="#FFF8EC" stroke="#D8423A" stroke-width="6" transform="rotate(-3 425 {RAIL_Y-180})"/>'
          f'<text x="425" y="{RAIL_Y-190}" font-family="{FONT}" font-weight="800" font-size="34" fill="#D8423A" text-anchor="middle" transform="rotate(-3 425 {RAIL_Y-180})">SUNSET</text>'
          f'<text x="425" y="{RAIL_Y-152}" font-family="{FONT}" font-weight="800" font-size="28" fill="#3A2C24" text-anchor="middle" transform="rotate(-3 425 {RAIL_Y-180})">WALI SEAT</text>')
    # string of bulbs along the railing
    for k in range(14):
        x = 40 + k * 76; y = RAIL_Y - 120 + 16 * math.sin(k * 0.9)
        s += f'<circle cx="{x}" cy="{y}" r="8" fill="{"#FFE7A0" if lit else "#F4F1EA"}" stroke="{OL}" stroke-width="1.5"/>'
    return s

def rehdi(x, top, k=1.0, mode="day", board=True, steam=True):
    """Kishan's noodles rehdi (SVG fragment): striped umbrella, steel kadhai on a stove, plate stack, masala jars,
    veggie tray, painted price board. top = y of the cart's work surface."""
    s = ""
    # umbrella
    s += f'<rect x="{x+165*k}" y="{top-860*k}" width="{10*k}" height="{860*k}" fill="#6B4A32" stroke="{OL}" stroke-width="2"/>'
    cx, ay, r, ry = x + 170 * k, top - 860 * k, 230 * k, top - 750 * k
    for i in range(8):
        x0 = cx - r + i * 2 * r / 8; x1 = x0 + 2 * r / 8
        s += (f'<path d="M{cx:.0f},{ay:.0f} Q{(cx+x0)/2-20*k:.0f},{ay+20*k:.0f} {x0:.0f},{ry:.0f} Q{(x0+x1)/2:.0f},{ry+26*k:.0f} {x1:.0f},{ry:.0f} '
              f'Q{(cx+x1)/2-10*k:.0f},{ay+20*k:.0f} {cx:.0f},{ay:.0f} Z" fill="{["#D8423A", "#FFF3DA"][i % 2]}" stroke="{OL}" stroke-width="2.5"/>')
    s += f'<circle cx="{cx:.0f}" cy="{ay:.0f}" r="{9*k:.0f}" fill="#6B4A32"/>'
    # stove + kadhai with noodles
    s += (f'<rect x="{x-210*k}" y="{top-40*k}" width="{170*k}" height="{40*k}" fill="#3E3A44" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{x-235*k},{top-60*k} Q{x-125*k},{top+10*k} {x-15*k},{top-60*k} Z" fill="#9AA3A8" stroke="{OL}" stroke-width="4"/>'
          f'<ellipse cx="{x-125*k}" cy="{top-60*k}" rx="{110*k}" ry="{20*k}" fill="#E8B866" stroke="{OL}" stroke-width="3"/>')
    for j in range(7):
        s += f'<path d="M{x-200*k+j*24*k},{top-62*k} q{8*k},{-10*k} {16*k},0 q{8*k},{10*k} {16*k},0" stroke="#C98A2E" stroke-width="{3*k}" fill="none"/>'
    # plate stack + jars + veggie tray
    for j in range(5):
        s += f'<ellipse cx="{x+60*k}" cy="{top-8*k-j*9*k}" rx="{50*k}" ry="{12*k}" fill="#D7DEE4" stroke="{OL}" stroke-width="2"/>'
    for j, c in enumerate(("#D8423A", "#E9B44C", "#8DB27C")):
        jx = x + 150 * k + j * 46 * k
        s += (f'<rect x="{jx-18*k}" y="{top-70*k}" width="{36*k}" height="{70*k}" rx="{6*k}" fill="#F4F1EA" fill-opacity="0.8" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{jx-14*k}" y="{top-40*k}" width="{28*k}" height="{36*k}" fill="{c}"/>'
              f'<rect x="{jx-20*k}" y="{top-80*k}" width="{40*k}" height="{12*k}" fill="#3E3A44"/>')
    s += f'<rect x="{x-20*k}" y="{top-24*k}" width="{40*k}" height="{24*k}" fill="#7FB8B0" stroke="{OL}" stroke-width="2"/>'
    # cart body
    w = 560 * k
    s += (f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{36*k}" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{x-w/2+12*k}" y="{top+36*k}" width="{w-24*k}" height="{190*k}" fill="#3E86B8" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{x-w/2+12*k},{top+80*k} H{x+w/2-12*k}" stroke="#FFF3DA" stroke-width="{6*k}" stroke-dasharray="{20*k} {14*k}"/>')
    if board:
        s += (f'<text x="{x}" y="{top+150*k}" font-family="{FONT}" font-weight="800" font-size="{50*k}" fill="#FFF3DA" text-anchor="middle">KISHAN NOODLES</text>'
              f'<text x="{x}" y="{top+205*k}" font-family="{FONT}" font-weight="800" font-size="{40*k}" fill="#FFD54A" text-anchor="middle">PLATE ₹40</text>')
    for wx in (x - w / 2 + 80 * k, x + w / 2 - 80 * k):
        s += (f'<circle cx="{wx}" cy="{top+270*k}" r="{60*k}" fill="#4A4442" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="{wx}" cy="{top+270*k}" r="{26*k}" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>')
    return s

def rehdi_fg(x=540, top=1430, k=1.15, mode="day", board=True):
    img = svg(rehdi(x, top, k, mode, board))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 70, 0)))
    return img

def cafe_front(mode="evening"):
    """New cafe across the road: tall facade, big warm glass window (interior: back wall, pendant lamps, a table),
    fairy lights, menu board with ₹180. Draw people between this and cafe_glass()."""
    lit = mode != "day"
    s = f'<rect width="{W}" height="{H}" fill="{SKY[mode][0]}"/>'
    s += f'<rect x="0" y="120" width="{W}" height="1380" fill="#F3E6CC" stroke="{OL}" stroke-width="4"/>'
    s += f'<rect x="0" y="120" width="{W}" height="60" fill="#3E5E58"/>'
    # sign
    s += (f'<rect x="250" y="230" width="580" height="130" rx="20" fill="#16302B" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="318" font-family="{FONT}" font-weight="800" font-size="78" fill="#FFE3A0" text-anchor="middle">HILLTOP CAFE</text>')
    # interior through the window
    wx0, wy0, wx1, wy1 = 90, 470, 990, 1330
    s += f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="{"#F6C98A" if lit else "#EAD9BC"}"/>'
    s += f'<rect x="{wx0}" y="{wy0+520}" width="{wx1-wx0}" height="{wy1-wy0-520}" fill="#C9A27A"/>'
    for k in range(6):
        s += f'<rect x="{wx0+40+k*150}" y="{wy0+90}" width="100" height="130" rx="6" fill="{["#E59AA8", "#7FB8B0", "#E9B44C"][k % 3]}" opacity="0.7" stroke="{OL}" stroke-width="2"/>'
    for x in (300, 540, 780):
        s += (f'<path d="M{x},{wy0} V{wy0+60}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x-40},{wy0+100} Q{x},{wy0+40} {x+40},{wy0+100} Z" fill="#2E2E33"/>'
              + (f'<circle cx="{x}" cy="{wy0+110}" r="60" fill="#FFE7A0" opacity="0.5"/>' if lit else ""))
    # table (front) the group sits around
    s += (f'<ellipse cx="540" cy="{wy0+640}" rx="300" ry="40" fill="#8E5F3C" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="525" y="{wy0+660}" width="30" height="180" fill="#6B4A32"/>')
    # window frame
    s += f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="none" stroke="#2E2E33" stroke-width="22"/>'
    # menu board
    s += (f'<rect x="760" y="1360" width="230" height="140" rx="10" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
          f'<text x="875" y="1418" font-family="{FONT}" font-weight="700" font-size="30" fill="#FFFFFF" text-anchor="middle">NOODLES</text>'
          f'<text x="875" y="1472" font-family="{FONT}" font-weight="800" font-size="50" fill="#FFD54A" text-anchor="middle">₹180</text>')
    # pavement
    s += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="{"#CFC4B4" if mode == "day" else "#7A7088"}"/>'
    for k in range(8):
        s += f'<path d="M{k*150},1500 L{k*150-80},{H}" stroke="#9E9486" stroke-width="3"/>'
    s += f'<path d="M0,1620 H{W}" stroke="#9E9486" stroke-width="3"/><path d="M0,1780 H{W}" stroke="#9E9486" stroke-width="3"/>'
    # plants
    for x in (60, 1020):
        s += (f'<rect x="{x-40}" y="1400" width="80" height="100" fill="#C8553D" stroke="{OL}" stroke-width="3"/>'
              + "".join(f'<ellipse cx="{x+dx}" cy="{1380+dy}" rx="34" ry="54" fill="#5F8E72" stroke="{OL}" stroke-width="2" transform="rotate({dx} {x+dx} {1380+dy})"/>' for dx, dy in ((-24, 0), (24, 0), (0, -30))))
    s += _fairy(lit)
    img = svg(s)
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 70, 30)))
    return img

def _fairy(lit):
    s = ""
    for row, (y, sag) in enumerate(((400, 50), (440, 40))):
        s += f'<path d="M0,{y} Q540,{y+sag} {W},{y}" stroke="#3E3A44" stroke-width="2" fill="none"/>'
        for k in range(22):
            x = k * W / 21; yy = y + sag * 4 * (x / W) * (1 - x / W)
            c = ["#FFE7A0", "#FFB4A2", "#B4E1FF", "#C9F2B8"][(k + row) % 4] if lit else "#F4F1EA"
            s += (f'<circle cx="{x:.0f}" cy="{yy+8:.0f}" r="14" fill="{c}" opacity="0.35"/>' if lit else "") + f'<circle cx="{x:.0f}" cy="{yy+8:.0f}" r="6" fill="{c}"/>'
    return s

def cafe_glass():
    """Glass + reflections over the window, drawn after the people inside."""
    s = '<rect x="90" y="470" width="900" height="860" fill="#DCEFF4" opacity="0.22"/>'
    for x0 in (160, 230, 620):
        s += f'<path d="M{x0},1330 L{x0+260},470 L{x0+320},470 L{x0+60},1330 Z" fill="#FFFFFF" opacity="0.16"/>'
    s += '<rect x="90" y="470" width="900" height="860" fill="none" stroke="#2E2E33" stroke-width="22"/><path d="M540,470 V1330" stroke="#2E2E33" stroke-width="14"/>'
    return svg(s)

def plate_closeup(name="TANYA"):
    """Steel plate of noodles with a chalk slate stuck in it showing the customer's name, and a melting butter cube."""
    s = (f'<ellipse cx="540" cy="1120" rx="420" ry="150" fill="#C9CED3" stroke="{OL}" stroke-width="6"/>'
         f'<ellipse cx="540" cy="1100" rx="360" ry="120" fill="#DDE3E8" stroke="{OL}" stroke-width="3"/>'
         f'<ellipse cx="540" cy="1080" rx="300" ry="96" fill="#E8B866" stroke="{OL}" stroke-width="3"/>')
    rng = random.Random(5)
    for j in range(26):
        x = 280 + rng.random() * 520; y = 1040 + rng.random() * 80
        s += f'<path d="M{x:.0f},{y:.0f} q18,-16 36,0 q18,16 36,0" stroke="#C98A2E" stroke-width="5" fill="none"/>'
    for j in range(16):
        s += f'<circle cx="{300+rng.random()*480:.0f}" cy="{1040+rng.random()*80:.0f}" r="7" fill="{rng.choice(["#8DB27C", "#D8423A", "#F4F1EA"])}"/>'
    s += (f'<path d="M560,1010 l70,-20 l20,20 l-70,22 Z" fill="#FFE9A0" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M560,1010 l70,-20 l0,26 l-70,20 Z" fill="#FFF3C4" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M540,1040 q30,14 90,-4" stroke="#FFE9A0" stroke-width="10" fill="none" stroke-linecap="round"/>')
    s += (f'<rect x="300" y="760" width="12" height="300" fill="#8E5F3C" stroke="{OL}" stroke-width="2"/>'
          f'<rect x="170" y="680" width="290" height="160" rx="14" fill="#2E3A36" stroke="#8E5F3C" stroke-width="12"/>'
          f'<text x="315" y="782" font-family="{FONT}" font-weight="700" font-size="66" fill="#F4F1EA" text-anchor="middle">{name}</text>')
    return svg(s)
