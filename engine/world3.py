"""Sets v3 (ep09 chai tapri): bus-depot exterior with a small wooden chai cart, a night home room,
plus full-frame lighting helpers (grade for night/fog/dawn, warm glow, drifting fog, rain).
Same soft DukaanDidi palette and one-point depth as world2. All sets 1080x1920."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
from world2 import svg, quad, OL, PAL, FONT

W, H = 1080, 1920
VP = (540, 900)
SKIES = {"day": ("#CFE3EA", "#F4ECDD"), "dawn": ("#F2B48E", "#F8E2C4"), "sunrise": ("#F6A86E", "#FBE0B8"),
         "fog": ("#6E7C96", "#A9B3C4"), "night": ("#232B48", "#3D4666")}

def depot_bg(mode="day", board="CHAI", seed=9, bus_lights=False, tapri=True):
    """Bus depot behind; small wooden chai tapri (back panel, tin roof, poles) in the middle ground.
    Keeper stands behind the counter (waist ~1420 at scale 0.95); counter comes from tapri_fg()."""
    rng = random.Random(seed)
    sk = SKIES[mode]
    s = (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sk[0]}"/>'
         f'<stop offset="1" stop-color="{sk[1]}"/></linearGradient></defs><rect width="{W}" height="900" fill="url(#sk)"/>')
    if mode in ("night", "fog"):
        for k in range(26):
            s += f'<circle cx="{rng.uniform(0, W):.0f}" cy="{rng.uniform(20, 420):.0f}" r="{rng.choice([2, 2, 3])}" fill="#FFFFFF" opacity="{0.5 if mode == "night" else 0.2}"/>'
        s += '<circle cx="860" cy="170" r="46" fill="#F6F0D8" opacity="0.9"/><circle cx="878" cy="160" r="40" fill="' + sk[0] + '"/>'
    if mode in ("dawn", "sunrise"):
        s += '<circle cx="230" cy="760" r="110" fill="#FFD58A" opacity="0.9"/>'
    # far trees / city silhouette
    for k in range(9):
        x = k * 130 - 20; h_ = rng.uniform(60, 140)
        s += f'<rect x="{x}" y="{700-h_:.0f}" width="{rng.uniform(80,120):.0f}" height="{h_+40:.0f}" fill="#B9B3C8" opacity="0.55"/>'
    # depot shed: long building with 4 bays, sign
    s += (f'<rect x="20" y="640" width="1040" height="270" fill="#D9CBB4" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M0,640 L1080,640 L1040,600 L40,600 Z" fill="#9AA3A8" stroke="{OL}" stroke-width="4"/>')
    for k in range(4):
        bx = 60 + k * 250
        s += f'<path d="M{bx},910 V720 Q{bx+105},660 {bx+210},720 V910 Z" fill="#5A5560" stroke="{OL}" stroke-width="4"/>'
        if k in (1, 2):  # bus noses in the bays
            s += (f'<rect x="{bx+25}" y="760" width="160" height="150" rx="18" fill="{["#E07B45", "#7FB8B0"][k-1]}" stroke="{OL}" stroke-width="4"/>'
                  f'<rect x="{bx+40}" y="776" width="130" height="56" rx="8" fill="#CFE3EA" stroke="{OL}" stroke-width="3"/>'
                  f'<rect x="{bx+60}" y="846" width="90" height="20" rx="4" fill="#3A3F48"/>')
            for hx in (bx + 45, bx + 165):
                s += f'<circle cx="{hx}" cy="886" r="11" fill="{"#FFE7A0" if bus_lights else "#F4F1EA"}" stroke="{OL}" stroke-width="3"/>'
    s += (f'<rect x="330" y="548" width="420" height="70" rx="12" fill="#3E7A72" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="598" font-family="{FONT}" font-weight="800" font-size="44" fill="#FFFFFF" text-anchor="middle">BUS DEPOT</text>')
    # ground: kota-stone slabs in perspective
    s += f'<rect x="0" y="900" width="{W}" height="{H-900}" fill="#B9B3A0"/>'
    for k in range(-10, 11):
        xb = VP[0] + k * 70; xf = VP[0] + k * 70 * 4.2
        s += f'<path d="M{xb},900 L{xf},{H}" stroke="#9C9682" stroke-width="3"/>'
    for k in range(1, 9):
        y = 900 + (H - 900) * (k / 9) ** 1.7
        s += f'<path d="M0,{y:.0f} H{W}" stroke="#9C9682" stroke-width="3"/>'
    # street lamp (right)
    s += (f'<rect x="988" y="360" width="16" height="1200" fill="#5E6670" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M996,370 Q996,330 940,330" stroke="#5E6670" stroke-width="12" fill="none"/>'
          f'<path d="M900,320 L980,320 L966,352 L914,352 Z" fill="#3A3F48" stroke="{OL}" stroke-width="3"/>'
          f'<ellipse cx="940" cy="354" rx="22" ry="8" fill="{"#FFE7A0" if mode in ("night", "fog") else "#F4F1EA"}"/>')
    # bench (left, behind the cart)
    s += (f'<rect x="-20" y="1250" width="170" height="26" rx="6" fill="#8E5F3C" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M10,1276 V1360 M120,1276 V1360" stroke="{OL}" stroke-width="8"/>')
    if not tapri:
        s += ('<defs><radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#3A2A20" stop-opacity="0.25"/></radialGradient></defs>'
              f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
        return svg(s)
    s += '<g transform="translate(0,-120)">'
    # tapri back panel with shelves of jars + hanging snack strips
    s += (f'<rect x="200" y="700" width="680" height="760" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="214" y="714" width="652" height="732" fill="#C99A6A"/>')
    for r_, y in enumerate((860, 1010)):
        s += f'<rect x="214" y="{y}" width="652" height="16" fill="#8E5F3C" stroke="{OL}" stroke-width="2"/>'
        for j in range(7):
            jx = 240 + j * 90
            lid = ["#D8423A", "#E9B44C", "#3E7A72", "#8E7CC3", "#D9774B", "#7EA6D8", "#8DB27C"][(j + r_ * 3) % 7]
            fill = ["#E0B070", "#C98E4C", "#F2D28A", "#D9774B"][(j + r_) % 4]
            s += (f'<rect x="{jx}" y="{y-96}" width="62" height="92" rx="10" fill="#EAF2F2" stroke="{OL}" stroke-width="2.5" opacity="0.95"/>'
                  f'<rect x="{jx+5}" y="{y-60}" width="52" height="54" rx="6" fill="{fill}"/>'
                  f'<rect x="{jx-3}" y="{y-104}" width="68" height="16" rx="5" fill="{lid}" stroke="{OL}" stroke-width="2"/>')
    for j in range(9):  # snack strips hanging from the roof edge
        sx = 236 + j * 72; col = ["#E9B44C", "#D9774B", "#8E7CC3", "#7FB8B0", "#E59AA8"][j % 5]
        s += f'<path d="M{sx},704 V{760+(j%3)*14}" stroke="#8C949B" stroke-width="3"/>'
        for q in range(3):
            s += f'<rect x="{sx-14}" y="{758+(j%3)*14+q*34}" width="28" height="30" rx="4" fill="{col}" stroke="{OL}" stroke-width="2"/>'
    # poles + tin roof + roof board
    for px in (170, 896):
        s += f'<rect x="{px}" y="660" width="18" height="800" fill="#7A5236" stroke="{OL}" stroke-width="3"/>'
    s += f'<path d="M110,700 L970,700 L930,630 L150,630 Z" fill="#9AA3A8" stroke="{OL}" stroke-width="4"/>'
    for k in range(18):
        x = 150 + k * 46
        s += f'<path d="M{x},632 L{x - 40 + k * 0.6:.0f},698" stroke="#7E878E" stroke-width="3"/>'
    s += f'<rect x="104" y="696" width="872" height="14" fill="#7E878E" stroke="{OL}" stroke-width="3"/>'
    if board:
        fs = 58 if len(board) < 10 else int(560 / (0.6 * len(board)))
        s += (f'<rect x="250" y="530" width="580" height="104" rx="14" fill="#D9774B" stroke="{OL}" stroke-width="5"/>'
              f'<text x="540" y="602" font-family="{FONT}" font-weight="800" font-size="{min(64, fs)}" fill="#FFFFFF" text-anchor="middle">{board}</text>')
    s += '</g>'
    s += ('<defs><radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#3A2A20" stop-opacity="0.25"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    return svg(s)

def tapri_fg(top=1300, flame=False, glasses=6):
    """Cart counter in front of the keeper: wood slab, painted front, stove + kettle, glass tray, rusk jar, wheels."""
    s = (f'<rect x="140" y="{top}" width="800" height="40" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="150" y="{top+40}" width="780" height="{1820-top-40}" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="150" y="{top+40}" width="780" height="14" fill="#87593A"/>'
         f'<rect x="190" y="{top+90}" width="700" height="150" rx="14" fill="#E9B44C" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M210,{top+165} q40,-40 80,0 q40,40 80,0 q40,-40 80,0 q40,40 80,0 q40,-40 80,0 q40,40 80,0 q40,-40 80,0 q40,40 80,0" stroke="#D9774B" stroke-width="8" fill="none"/>'
         f'<rect x="190" y="{top+270}" width="700" height="{1780-top-270}" rx="10" fill="none" stroke="#87593A" stroke-width="5"/>')
    for wx in (250, 830):
        s += (f'<circle cx="{wx}" cy="1830" r="80" fill="#4A4A52" stroke="{OL}" stroke-width="5"/>'
              f'<circle cx="{wx}" cy="1830" r="34" fill="#9AA3A8" stroke="{OL}" stroke-width="4"/>')
    # stove + kettle (right)
    s += (f'<rect x="640" y="{top-46}" width="200" height="48" rx="8" fill="#2F3238" stroke="{OL}" stroke-width="4"/>'
          f'<ellipse cx="740" cy="{top-48}" rx="62" ry="12" fill="#3A3F48" stroke="{OL}" stroke-width="3"/>')
    if flame:
        for k in range(5):
            fx = 702 + k * 19
            s += f'<path d="M{fx-8},{top-50} Q{fx},{top-84-(k%2)*12} {fx+8},{top-50} Z" fill="#7EA6D8" stroke="#3E6FD0" stroke-width="1.5"/>'
    s += (f'<path d="M680,{top-150} Q676,{top-52} 740,{top-50} Q804,{top-52} 800,{top-150} Z" fill="#B9C0C6" stroke="{OL}" stroke-width="4"/>'
          f'<ellipse cx="740" cy="{top-150}" rx="60" ry="13" fill="#9EA6AD" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M800,{top-126} L850,{top-170}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/><path d="M800,{top-126} L850,{top-170}" stroke="#B9C0C6" stroke-width="7" stroke-linecap="round"/>'
          f'<path d="M700,{top-158} Q740,{top-220} 780,{top-158}" stroke="{OL}" stroke-width="8" fill="none"/>')
    # glass tray (left)
    s += f'<rect x="200" y="{top-14}" width="300" height="16" rx="5" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
    for k in range(glasses):
        gx = 220 + k * 46
        s += (f'<path d="M{gx},{top-74} L{gx+34},{top-74} L{gx+30},{top-14} L{gx+4},{top-14} Z" fill="#F7EAD2" stroke="{OL}" stroke-width="2.5" opacity="0.95"/>'
              f'<path d="M{gx+2},{top-56} L{gx+32},{top-56} L{gx+30},{top-14} L{gx+4},{top-14} Z" fill="#C98E4C"/>')
    # rusk jar
    s += (f'<rect x="530" y="{top-110}" width="80" height="110" rx="12" fill="#EAF2F2" stroke="{OL}" stroke-width="3" opacity="0.95"/>'
          f'<rect x="536" y="{top-70}" width="68" height="64" rx="6" fill="#E0B070"/><rect x="524" y="{top-122}" width="92" height="18" rx="6" fill="#D8423A" stroke="{OL}" stroke-width="2.5"/>')
    return svg(s)

def home_bg():
    """Small one-room home at night: window with moon, dim bulb, kids asleep on a bed, steel trunk, calendar."""
    s = (f'<rect width="{W}" height="{H}" fill="#C9B9A6"/><rect y="1360" width="{W}" height="560" fill="#A88E74"/>'
         f'<rect y="1350" width="{W}" height="16" fill="#8E7660"/>')
    for k in range(9):  # floor tiles
        s += f'<path d="M{k*140-100},1366 L{k*170-300},{H}" stroke="#97806A" stroke-width="3"/>'
    s += (f'<rect x="640" y="360" width="300" height="330" rx="10" fill="#2B3350" stroke="{OL}" stroke-width="6"/>'
          f'<path d="M790,360 V690 M640,525 H940" stroke="{OL}" stroke-width="5"/>'
          f'<circle cx="860" cy="430" r="34" fill="#F6F0D8"/><circle cx="874" cy="422" r="30" fill="#2B3350"/>'
          f'<path d="M620,340 Q690,520 650,720 L610,720 Z M960,340 Q890,520 930,720 L970,720 Z" fill="#B5477A" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="600" y="328" width="380" height="14" rx="7" fill="#7A5236"/>')
    s += (f'<path d="M300,0 V230" stroke="{OL}" stroke-width="4"/><circle cx="300" cy="250" r="26" fill="#FFE7A0" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="80" y="360" width="120" height="160" rx="6" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/><rect x="80" y="360" width="120" height="40" rx="6" fill="#D9774B" stroke="{OL}" stroke-width="3"/>')
    for r in range(3):
        for c in range(3): s += f'<rect x="{94+c*36}" y="{414+r*32}" width="24" height="20" fill="#E6D8C1"/>'
    # bed with two sleeping kids (left), trunk (right)
    s += (f'<rect x="40" y="1000" width="560" height="60" rx="10" fill="#7A5236" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="40" y="1060" width="20" height="300" fill="#7A5236" stroke="{OL}" stroke-width="3"/><rect x="580" y="1060" width="20" height="300" fill="#7A5236" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M60,1000 Q80,900 200,910 Q330,880 420,920 Q520,900 590,1000 Z" fill="#7EA6D8" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M100,960 Q300,930 560,970" stroke="#5A84B8" stroke-width="4" fill="none" stroke-dasharray="14 10"/>'
          f'<ellipse cx="120" cy="930" rx="60" ry="22" fill="#FBF6EC" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="130" cy="900" r="36" fill="#C98652" stroke="{OL}" stroke-width="3"/><path d="M96,892 Q130,856 166,892 Q150,872 130,872 Q108,874 96,892 Z" fill="#241A17"/>'
          f'<path d="M118,906 q6,4 12,0 M140,906 q6,4 12,0" stroke="{OL}" stroke-width="3" fill="none"/>'
          f'<circle cx="230" cy="905" r="32" fill="#D49A68" stroke="{OL}" stroke-width="3"/><path d="M200,898 Q230,862 262,898 Q246,876 230,876 Q212,878 200,898 Z" fill="#2A1E1A"/>'
          f'<path d="M218,910 q6,4 12,0 M238,910 q6,4 12,0" stroke="{OL}" stroke-width="3" fill="none"/>')
    s += (f'<rect x="700" y="1180" width="300" height="170" rx="10" fill="#8C949B" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M700,1230 H1000" stroke="{OL}" stroke-width="3"/><rect x="830" y="1210" width="40" height="40" rx="6" fill="#E9B44C" stroke="{OL}" stroke-width="3"/>')
    return svg(s)

def home_table_fg(top=1420):
    """Small table in the foreground: open hisaab diary, pen, kerosene lamp."""
    s = (f'<rect x="60" y="{top}" width="960" height="38" fill="#8E5F3C" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="100" y="{top+38}" width="880" height="{H-top}" fill="#7A5236" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M330,{top+6} L540,{top-10} L750,{top+6} L740,{top+34} L540,{top+20} L340,{top+34} Z" fill="#FBF6EC" stroke="{OL}" stroke-width="3"/>'
         f'<path d="M540,{top-10} V{top+20}" stroke="{OL}" stroke-width="2"/>')
    for k in range(3):
        s += f'<path d="M370,{top+8+k*7} L520,{top-2+k*7} M560,{top-2+k*7} L710,{top+8+k*7}" stroke="#9AA3A8" stroke-width="2"/>'
    s += (f'<rect x="820" y="{top-70}" width="70" height="70" rx="10" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M830,{top-70} Q855,{top-170} 880,{top-70}" fill="#FBF6EC" stroke="{OL}" stroke-width="3" opacity="0.8"/>'
          f'<path d="M855,{top-80} Q846,{top-104} 855,{top-124} Q864,{top-104} 855,{top-80} Z" fill="#FFC83D" stroke="#E07B2A" stroke-width="2"/>')
    return svg(s)

def quilt_fg():
    """Quilt over a child's lap for the bedside close-up."""
    s = (f'<path d="M-20,1380 Q300,1300 540,1350 Q800,1300 1100,1380 L1100,1920 L-20,1920 Z" fill="#7EA6D8" stroke="{OL}" stroke-width="5"/>'
         f'<path d="M40,1460 Q540,1400 1040,1460 M40,1600 Q540,1540 1040,1600" stroke="#5A84B8" stroke-width="5" fill="none" stroke-dasharray="18 12"/>')
    for k in range(8):
        s += f'<circle cx="{90+k*130}" cy="{1700+(k%2)*60}" r="16" fill="#F4E3C8" opacity="0.8"/>'
    return svg(s)

# --------------------------------------------------------------- lighting helpers (full frame, after characters)
GRADES = {"night": (18, 26, 64, 120), "fog": (70, 84, 112, 85), "dawn": (255, 160, 100, 26), "sunrise": (255, 150, 70, 34),
          "home": (24, 30, 70, 105), "fever": (120, 120, 140, 40)}
def grade(img, mode):
    if mode in GRADES: img.alpha_composite(Image.new("RGBA", img.size, GRADES[mode]))

_glow = {}
def glow(img, x, y, r, col=(255, 196, 110), strength=1.0):
    k = (r, col)
    if k not in _glow:
        g = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for i in range(30, 0, -1):
            rr = r * i / 30; a = int(150 * (1 - i / 30) ** 1.6)
            d.ellipse((r - rr, r - rr, r + rr, r + rr), fill=col + (a,))
        _glow[k] = g
    g = _glow[k]
    if strength < 1: g = g.copy(); g.putalpha(g.getchannel("A").point(lambda v: int(v * strength)))
    img.alpha_composite(g, (int(x - r), int(y - r)))

_fog = {}
def fog(img, t, strength=1.0):
    if "f" not in _fog:
        b = Image.new("RGBA", (W * 2, H), (0, 0, 0, 0)); d = ImageDraw.Draw(b); rng = random.Random(5)
        for k in range(46):
            x = rng.uniform(0, 2 * W); y = rng.uniform(300, H); rw = rng.uniform(260, 600); rh = rng.uniform(60, 160)
            d.ellipse((x - rw, y - rh, x + rw, y + rh), fill=(226, 232, 240, rng.randint(40, 80)))
        _fog["f"] = b.filter(ImageFilter.GaussianBlur(40))
    b = _fog["f"]; off = int((t * 40) % W)
    layer = b.crop((off, 0, off + W, H))
    if strength < 1: layer.putalpha(layer.getchannel("A").point(lambda v: int(v * strength)))
    img.alpha_composite(layer)

def rain(img, t, n=140):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for k in range(n):
        x = (k * 97 + t * 900) % (W + 200) - 100; y = (k * 211 + t * 2200) % H
        d.line((x, y, x - 14, y + 46), fill=(225, 235, 250, 170), width=3)
    img.alpha_composite(ov)

def steam(img, t, x, y, h=220, a=150):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for k in range(3):
        p = (t * 0.6 + k / 3) % 1.0
        pts = [(x + (k - 1) * 22 + 16 * math.sin(p * 6 + q * 0.5 + k), y - p * h - q * 14) for q in range(8)]
        al = int(a * (1 - p) * min(1, p * 4))
        d.line(pts, fill=(255, 255, 255, al), width=8, joint="curve")
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(3)))
