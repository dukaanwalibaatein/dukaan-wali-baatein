"""Landscape sets for 'Rani Bhabhi ka Dhaba' (1920x1080). DukaanDidi soft colours, Chaipter depth. No brand names."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import world2 as W2, world3 as W3
from world2 import OL, FONT, PAL
from land import svgL, LW, LH

def _sky(mode):
    if mode == "night": a, b = "#1E2246", "#3D3A66"
    elif mode == "fog": a, b = "#5B6178", "#8A8FA3"
    elif mode == "evening": a, b = "#F0A882", "#F8D2B0"
    else: a, b = "#BFE0F0", "#EAF4F2"
    return (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="{LW}" height="{LH}" fill="url(#sk)"/>')

def truck(x, y, k=1.0, col="#E9862E", face=1):
    """Decorated Indian truck, side view, cab at the right when face=1."""
    w, h = 520 * k, 230 * k
    cab_x = x + (w - 150 * k if face == 1 else 0)
    box_x = x if face == 1 else x + 150 * k
    s = (f'<rect x="{box_x}" y="{y-h}" width="{w-150*k}" height="{h*0.8}" rx="{8*k}" fill="{col}" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{box_x+10*k}" y="{y-h+12*k}" width="{w-170*k}" height="{30*k}" fill="#D8423A" stroke="{OL}" stroke-width="2"/>'
         + "".join(f'<circle cx="{box_x+30*k+i*42*k}" cy="{y-h+27*k}" r="{8*k}" fill="{["#FFD54A", "#7FE0D0", "#FFFFFF"][i%3]}"/>' for i in range(int((w-190*k)/(42*k))))
         + f'<path d="M{box_x+20*k},{y-h*0.45} Q{box_x+(w-150*k)/2},{y-h*0.62} {box_x+w-170*k},{y-h*0.45}" stroke="#2E8B57" stroke-width="{8*k}" fill="none"/>'
         f'<rect x="{cab_x}" y="{y-h*0.92}" width="{150*k}" height="{h*0.72}" rx="{14*k}" fill="#3E86B8" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{cab_x+(20*k if face==1 else 50*k)}" y="{y-h*0.85}" width="{80*k}" height="{60*k}" rx="{8*k}" fill="#CFE6F0" stroke="{OL}" stroke-width="3"/>'
         f'<rect x="{x}" y="{y-h*0.2}" width="{w}" height="{h*0.14}" fill="#4A4442" stroke="{OL}" stroke-width="3"/>')
    for wx in (x + 90 * k, x + w * 0.55, x + w - 80 * k):
        s += (f'<circle cx="{wx}" cy="{y-h*0.06}" r="{40*k}" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="{wx}" cy="{y-h*0.06}" r="{16*k}" fill="#C9CED3"/>')
    return s

def dhaba_ext(mode="night", trucks=0, busy=False, seed=5, lights=True, board="RANI DHABA"):
    """Old highway (road receding left) with the dhaba shed on the right: tin roof, bulbs, charpais, mud chulha, tree."""
    rng = random.Random(seed)
    s = _sky(mode)
    if mode == "night":
        for _ in range(70): s += f'<circle cx="{rng.randint(0, LW)}" cy="{rng.randint(0, 420)}" r="{rng.choice([1.5, 2, 2.5])}" fill="#FFF6DD" opacity="0.8"/>'
        s += '<circle cx="380" cy="150" r="46" fill="#FFF3C8"/>'
    # distant fields + hills
    s += f'<path d="M0,560 Q300,500 640,540 T1280,520 T1920,550 V700 H0 Z" fill="{"#2D3A4A" if mode=="night" else ("#7D8498" if mode=="fog" else "#9CC39A")}"/>'
    gnd = "#4A4038" if mode == "night" else ("#857C72" if mode == "fog" else "#C9A27A")
    s += f'<rect y="620" width="{LW}" height="{LH-620}" fill="{gnd}"/>'
    # road: from bottom-left widening toward the camera
    road = "#3B3A40" if mode == "night" else "#5C5A60"
    s += f'<path d="M0,760 L700,640 L760,640 L560,1080 L0,1080 Z" fill="{road}"/>'
    s += '<path d="M0,900 L730,640" stroke="#F4F1EA" stroke-width="8" stroke-dasharray="40 40"/>'
    # tree
    s += ('<rect x="1740" y="300" width="40" height="420" fill="#6B4A32" stroke="#2A1E1A" stroke-width="4"/>'
          f'<circle cx="1760" cy="290" r="150" fill="{"#24403A" if mode=="night" else "#4E7D5A"}" stroke="#2A1E1A" stroke-width="4"/>'
          f'<circle cx="1660" cy="340" r="100" fill="{"#2A4A42" if mode=="night" else "#5C8F66"}" stroke="#2A1E1A" stroke-width="4"/>')
    # shed: posts, tin roof
    s += (f'<rect x="900" y="380" width="20" height="360" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="1620" y="380" width="20" height="360" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M860,390 L1680,390 L1640,320 L900,320 Z" fill="#A9B1B5" stroke="{OL}" stroke-width="4"/>'
          + "".join(f'<path d="M{900+i*40},322 L{872+i*41},390" stroke="#8A9297" stroke-width="3"/>' for i in range(19))
          + f'<rect x="1020" y="250" width="500" height="80" rx="10" fill="#FFFBF0" stroke="{OL}" stroke-width="4"/>'
          f'<text x="1270" y="306" font-family="{FONT}" font-weight="800" font-size="56" fill="#D8423A" text-anchor="middle">{board}</text>')
    # back wall inside shed: shelf with steel glasses, gas cylinder, calendar
    s += (f'<rect x="920" y="390" width="700" height="250" fill="{"#5A4A40" if mode=="night" else "#E8C9A0"}" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="960" y="440" width="240" height="14" fill="#6B4A32"/>'
          + "".join(f'<rect x="{975+i*36}" y="410" width="24" height="30" rx="3" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>' for i in range(6))
          + f'<rect x="1460" y="420" width="90" height="110" fill="#FFFBF0" stroke="{OL}" stroke-width="2"/><rect x="1460" y="420" width="90" height="26" fill="#D8423A"/>')
    # mud chulha with fire
    s += (f'<path d="M1300,640 Q1300,560 1380,560 Q1460,560 1460,640 Z" fill="#B5714A" stroke="{OL}" stroke-width="4"/>'
          f'<ellipse cx="1380" cy="560" rx="70" ry="14" fill="#3A3A3F" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M1350,630 Q1365,590 1380,620 Q1395,585 1410,630 Z" fill="#FF8A3D"/>')
    # charpais in front
    for (cx, cy, k) in [(1050, 800, 1.0), (1500, 820, 1.05), (820, 900, 1.15)]:
        s += (f'<rect x="{cx-170*k}" y="{cy-24*k}" width="{340*k}" height="{48*k}" fill="#D9B77A" stroke="{OL}" stroke-width="4"/>'
              + "".join(f'<path d="M{cx-160*k+i*24*k},{cy-22*k} L{cx-150*k+i*24*k},{cy+22*k}" stroke="#B9935A" stroke-width="3"/>' for i in range(13))
              + f'<rect x="{cx-170*k}" y="{cy+24*k}" width="{16*k}" height="{70*k}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{cx+154*k}" y="{cy+24*k}" width="{16*k}" height="{70*k}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>')
    # bulbs string
    if lights:
        s += '<path d="M880,395 Q1270,460 1660,395" stroke="#2A1E1A" stroke-width="3" fill="none"/>'
        for i in range(12):
            tt = (i + 0.5) / 12; x = 880 + 780 * tt; y = 395 + 65 * 4 * tt * (1 - tt) * 0.9
            s += f'<circle cx="{x:.0f}" cy="{y+12:.0f}" r="10" fill="#FFE7A0" stroke="{OL}" stroke-width="2"/>'
    # trucks parked on the left shoulder
    cols = ["#E9862E", "#2E8B57", "#D8423A", "#8E7CC3", "#E9B44C", "#3E86B8", "#B5477A", "#7FB8B0"]
    spots = [(560, 676, 0.3), (300, 700, 0.36), (40, 728, 0.42), (620, 740, 0.42), (330, 790, 0.52), (20, 850, 0.6), (520, 900, 0.66), (120, 1040, 0.8)]
    use = spots[:trucks] if trucks < 4 else spots[:trucks]
    for i, (x, y, k) in enumerate(sorted(use, key=lambda v: v[1])):
        s += truck(x, y, k, cols[i % len(cols)], face=1)
    img = svgL(s)
    if mode == "night":
        img.alpha_composite(Image.new("RGBA", img.size, (20, 22, 60, 60)))
        if lights: W3.glow(img, 1270, 460, 520, strength=0.9)
        W3.glow(img, 1380, 600, 160, col=(255, 150, 60), strength=1.0)
    if mode == "fog":
        f = Image.new("RGBA", img.size, (220, 225, 235, 90)); img.alpha_composite(f)
    return img

def expressway(mode="day"):
    """New expressway on an elevated deck with a shiny food plaza (generic signs, no brands)."""
    s = _sky("evening" if mode == "evening" else "day")
    s += f'<rect y="640" width="{LW}" height="{LH-640}" fill="#BFAE96"/>'
    # plaza building
    s += (f'<rect x="980" y="300" width="860" height="360" rx="10" fill="#F4F1EA" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="980" y="300" width="860" height="70" fill="#D8423A" stroke="{OL}" stroke-width="4"/>'
          f'<text x="1410" y="352" font-family="{FONT}" font-weight="800" font-size="52" fill="#FFFFFF" text-anchor="middle">FOOD PLAZA · 24x7</text>'
          + "".join(f'<rect x="{1010+i*165}" y="400" width="140" height="200" rx="6" fill="#CFE6F0" stroke="{OL}" stroke-width="3"/>' for i in range(5))
          + f'<rect x="1220" y="160" width="380" height="110" rx="12" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
          f'<text x="1410" y="232" font-family="{FONT}" font-weight="800" font-size="48" fill="#FFD54A" text-anchor="middle">AC · FAST FOOD</text>'
          f'<rect x="1400" y="270" width="20" height="30" fill="#4A4442"/>')
    # elevated expressway deck
    s += (f'<rect x="-10" y="560" width="1940" height="70" fill="#6E6C72" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="-10" y="540" width="1940" height="24" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
          + "".join(f'<rect x="{80+i*300}" y="630" width="50" height="200" fill="#9AA0A6" stroke="{OL}" stroke-width="3"/>' for i in range(7))
          + '<path d="M0,598 H1920" stroke="#F4F1EA" stroke-width="6" stroke-dasharray="50 40"/>')
    return svgL(s)

def exp_traffic(img, t):
    """Cars/trucks speeding along the deck (drawn per frame)."""
    d = ImageDraw.Draw(img)
    for i in range(7):
        x = ((t * 520 + i * 330) % 2400) - 240; col = ["#D8423A", "#3E86B8", "#E9B44C", "#2E8B57", "#8E7CC3", "#F4F1EA", "#E9862E"][i]
        L = 180 if i % 3 == 0 else 120
        d.rounded_rectangle((x, 548, x + L, 590), 10, fill=col, outline="#2E2E33", width=3)
        d.ellipse((x + 16, 578, x + 40, 602), fill="#2E2E33"); d.ellipse((x + L - 40, 578, x + L - 16, 602), fill="#2E2E33")

def kitchen(mode="night"):
    """Close view inside the shed: tawa on chulha, roti stack, steel glasses, a kettle; tin wall behind."""
    s = (f'<rect width="{LW}" height="{LH}" fill="{"#5A4A40" if mode=="night" else "#E8C9A0"}"/>'
         + "".join(f'<path d="M{i*60},0 V{LH}" stroke="{"#4E4038" if mode=="night" else "#D9B48A"}" stroke-width="3"/>' for i in range(33))
         + f'<rect x="120" y="180" width="520" height="18" fill="#6B4A32"/>'
         + "".join(f'<rect x="{140+i*60}" y="130" width="40" height="50" rx="4" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>' for i in range(8))
         + f'<rect x="1500" y="150" width="200" height="250" fill="#FFFBF0" stroke="{OL}" stroke-width="3"/><rect x="1500" y="150" width="200" height="50" fill="#D8423A"/>'
         f'<text x="1600" y="186" font-family="{FONT}" font-weight="800" font-size="30" fill="#FFFFFF" text-anchor="middle">2026</text>')
    return svgL(s)

def kitchen_fg(top=780, rotis=8):
    s = (f'<rect x="-10" y="{top}" width="1940" height="{LH-top+10}" fill="#8A5A3B" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M700,{top} Q700,{top-120} 860,{top-120} Q1020,{top-120} 1020,{top} Z" fill="#B5714A" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="860" cy="{top-120}" rx="150" ry="24" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="860" cy="{top-128}" rx="80" ry="12" fill="#E8B866"/>'
         f'<path d="M820,{top-20} Q840,{top-70} 860,{top-30} Q880,{top-80} 900,{top-20} Z" fill="#FF8A3D"/>')
    for i in range(rotis):
        s += f'<ellipse cx="1260" cy="{top-14-i*8}" rx="90" ry="16" fill="#E8B866" stroke="#B5823C" stroke-width="2"/>'
    for i in range(4):
        x = 1500 + i * 80
        s += f'<path d="M{x-24},{top-90} L{x+24},{top-90} L{x+18},{top} L{x-18},{top} Z" fill="#C9CED3" stroke="{OL}" stroke-width="3"/><rect x="{x-22}" y="{top-60}" width="44" height="30" fill="#C8955A"/>'
    s += f'<path d="M260,{top} L280,{top-140} L420,{top-140} L440,{top} Z" fill="#9AA3AB" stroke="{OL}" stroke-width="4"/><path d="M420,{top-110} Q500,{top-120} 480,{top-60}" stroke="{OL}" stroke-width="8" fill="none"/>'
    return svgL(s)

def exit_board(t=0):
    """Expressway exit ramp with a hand-painted board on two posts."""
    s = _sky("day")
    s += f'<rect y="560" width="{LW}" height="{LH-560}" fill="#C9B48E"/>'
    s += f'<path d="M0,700 L1920,620 L1920,700 L0,820 Z" fill="#6E6C72" stroke="{OL}" stroke-width="3"/>'
    s += f'<path d="M900,760 Q1100,800 1300,1080 L1000,1080 Q900,880 700,790 Z" fill="#7A787E" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="1220" y="330" width="22" height="460" fill="#6B4A32" stroke="{OL}" stroke-width="3"/><rect x="1700" y="330" width="22" height="460" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="1150" y="200" width="650" height="330" rx="10" fill="#FFF3C8" stroke="{OL}" stroke-width="6"/>'
    s += (f'<text x="1475" y="270" font-family="{FONT}" font-weight="800" font-size="54" fill="#D8423A" text-anchor="middle">RANI DHABA</text>'
          f'<text x="1475" y="330" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E8B57" text-anchor="middle">3 KM AAGE >></text>'
          f'<text x="1475" y="390" font-family="{FONT}" font-weight="700" font-size="32" fill="#3A2C24" text-anchor="middle">Ghar jaisa khaana · Garam paani</text>'
          f'<text x="1475" y="440" font-family="{FONT}" font-weight="700" font-size="32" fill="#3A2C24" text-anchor="middle">Charpai pe aaram</text>'
          f'<text x="1475" y="500" font-family="{FONT}" font-weight="800" font-size="34" fill="#3E86B8" text-anchor="middle">Phone: ek ghanta pehle</text>')
    return svgL(s)

def plain(c1="#F3E6CC", c2="#EAD8B6"):
    return svgL(f'<defs><radialGradient id="g" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs><rect width="{LW}" height="{LH}" fill="url(#g)"/>')

# =====================================================================================================================
# v2: detailed, real-world-inspired dhaba (owner: "very detailed, not like the Shorts")
# =====================================================================================================================
SHED = dict(x0=820, x1=1720, roof_y=330, floor_y=760)

def milestone(x, y, k=1.0, top="JAIPUR", km="86"):
    return (f'<path d="M{x-40*k},{y} L{x-40*k},{y-90*k} Q{x},{y-140*k} {x+40*k},{y-90*k} L{x+40*k},{y} Z" fill="#F4F1EA" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M{x-40*k},{y-90*k} Q{x},{y-140*k} {x+40*k},{y-90*k} Z" fill="#E9B44C" stroke="{OL}" stroke-width="3"/>'
            f'<text x="{x}" y="{y-62*k}" font-family="{FONT}" font-weight="800" font-size="{16*k}" fill="#3A2C24" text-anchor="middle">{top}</text>'
            f'<text x="{x}" y="{y-36*k}" font-family="{FONT}" font-weight="800" font-size="{24*k}" fill="#3A2C24" text-anchor="middle">{km}</text>')

def degchi(x, y, k=1.0, lid=True):
    s = (f'<path d="M{x-60*k},{y-70*k} L{x+60*k},{y-70*k} L{x+52*k},{y} L{x-52*k},{y} Z" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
         f'<path d="M{x-60*k},{y-70*k} L{x+60*k},{y-70*k}" stroke="#E8ECEF" stroke-width="{6*k}"/>'
         f'<path d="M{x-44*k},{y-60*k} L{x-40*k},{y-8*k}" stroke="#FFFFFF" stroke-width="{5*k}" opacity="0.6"/>')
    if lid: s += f'<ellipse cx="{x}" cy="{y-72*k}" rx="{58*k}" ry="{10*k}" fill="#AEB5BB" stroke="{OL}" stroke-width="3"/><circle cx="{x}" cy="{y-84*k}" r="{7*k}" fill="#6E747A" stroke="{OL}" stroke-width="2"/>'
    return s

def plastic_chair(x, y, col="#D8423A", k=1.0):
    return (f'<path d="M{x-34*k},{y-120*k} Q{x},{y-136*k} {x+34*k},{y-120*k} L{x+30*k},{y-60*k} L{x-30*k},{y-60*k} Z" fill="{col}" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="{x-40*k}" y="{y-64*k}" width="{80*k}" height="{14*k}" rx="{5*k}" fill="{col}" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M{x-36*k},{y-50*k} L{x-42*k},{y} M{x+36*k},{y-50*k} L{x+42*k},{y}" stroke="{col}" stroke-width="{9*k}"/>')

def dhaba_v2(mode="night", trucks=0, seed=5, lights_on=True, busy_props=True, dusty=False):
    rng = random.Random(seed)
    night = mode == "night"; fog = mode == "fog"
    s = _sky(mode)
    if night:
        for _ in range(90): s += f'<circle cx="{rng.randint(0, LW)}" cy="{rng.randint(0, 420)}" r="{rng.choice([1.2, 1.8, 2.4])}" fill="#FFF6DD" opacity="{rng.uniform(0.5, 0.95):.2f}"/>'
        s += '<circle cx="360" cy="140" r="44" fill="#FFF3C8"/><circle cx="378" cy="128" r="40" fill="#252A52" opacity="0.25"/>'
    hill1, hill2 = (("#2A3446", "#33405A") if night else (("#79809A", "#8B91A6") if fog else ("#A9C9A2", "#93B98E")))
    s += f'<path d="M0,520 Q240,440 520,500 T1080,470 T1560,500 T1920,470 V700 H0 Z" fill="{hill2}"/>'
    s += f'<path d="M0,580 Q300,520 640,560 T1300,540 T1920,560 V720 H0 Z" fill="{hill1}"/>'
    # electricity poles along the highway
    for i, (px, ph) in enumerate([(120, 300), (330, 230), (500, 180), (630, 140)]):
        y0 = 640 - i * 18
        s += f'<path d="M{px},{y0} V{y0-ph}" stroke="#3A302C" stroke-width="{7-i}"/><path d="M{px-30+i*5},{y0-ph+10} H{px+30-i*5}" stroke="#3A302C" stroke-width="{5-i*0.8}"/>'
    s += '<path d="M90,350 Q230,380 330,420 Q420,450 500,470 Q570,490 630,505" stroke="#3A302C" stroke-width="2" fill="none"/>'
    gnd = "#4A4038" if night else ("#857C72" if fog else "#CDB089")
    s += f'<rect y="630" width="{LW}" height="{LH-630}" fill="{gnd}"/>'
    for _ in range(140):  # gravel / dust specks
        x, y = rng.randint(0, LW), rng.randint(650, LH)
        s += f'<circle cx="{x}" cy="{y}" r="{rng.choice([1.5, 2.5, 3.5])}" fill="{"#5E5248" if night else "#A88E6A"}" opacity="0.7"/>'
    s += f'<path d="M760,1080 Q900,860 1120,780 M900,1080 Q1020,880 1200,790" stroke="{"#3E352E" if night else "#B39570"}" stroke-width="10" fill="none" opacity="0.6"/>'
    # road + milestone
    road = "#36353B" if night else "#5C5A60"
    s += f'<path d="M0,770 L690,650 L760,650 L560,1080 L0,1080 Z" fill="{road}"/>'
    s += f'<path d="M0,770 L690,650" stroke="#F4F1EA" stroke-width="5"/>'
    s += '<path d="M0,915 L725,650" stroke="#F4F1EA" stroke-width="8" stroke-dasharray="44 40"/>'
    s += milestone(640, 790, 0.9)
    # tree with layered canopy
    leaf = ("#22392F", "#2C4A3E", "#355648") if night else (("#5F8572", "#6E9580", "#7CA28C") if fog else ("#4E7D5A", "#5C8F66", "#6FA276"))
    s += ('<path d="M1760,760 Q1750,500 1770,300 L1800,300 Q1790,520 1812,760 Z" fill="#6B4A32" stroke="#2A1E1A" stroke-width="4"/>'
          f'<circle cx="1790" cy="270" r="160" fill="{leaf[0]}" stroke="#2A1E1A" stroke-width="4"/><circle cx="1680" cy="320" r="110" fill="{leaf[1]}" stroke="#2A1E1A" stroke-width="4"/>'
          f'<circle cx="1870" cy="360" r="100" fill="{leaf[2]}" stroke="#2A1E1A" stroke-width="4"/>')
    X0, X1, RY, FY = SHED["x0"], SHED["x1"], SHED["roof_y"], SHED["floor_y"]
    wall = "#4F5E52" if night else ("#8FA092" if fog else "#A8D0B4")
    # back wall (painted green) + menu + shelf + calendar + clock + tube light
    s += f'<rect x="{X0+40}" y="{RY+50}" width="{X1-X0-80}" height="{FY-RY-60}" fill="{wall}" stroke="{OL}" stroke-width="3"/>'
    for _ in range(14):
        x, y = rng.randint(X0 + 60, X1 - 80), rng.randint(RY + 80, FY - 40)
        s += f'<ellipse cx="{x}" cy="{y}" rx="{rng.randint(10, 30)}" ry="{rng.randint(6, 14)}" fill="#000000" opacity="0.06"/>'
    mx, my = X0 + 430, RY + 65
    s += (f'<rect x="{mx}" y="{my}" width="320" height="160" rx="6" fill="#FFF8E6" stroke="#8A5A3B" stroke-width="6"/>'
          f'<text x="{mx+160}" y="{my+34}" font-family="{FONT}" font-weight="800" font-size="26" fill="#D8423A" text-anchor="middle">SHUDH DESI KHAANA</text>')
    for i, (a_, b_) in enumerate([("DAL FRY", "80"), ("SHAHI PANEER", "150"), ("TANDOORI ROTI", "10"), ("LASSI", "40")]):
        y = my + 66 + i * 26
        s += (f'<text x="{mx+20}" y="{y}" font-family="{FONT}" font-weight="700" font-size="21" fill="#3A2C24">{a_}</text>'
              f'<text x="{mx+300}" y="{y}" font-family="{FONT}" font-weight="800" font-size="21" fill="#2E8B57" text-anchor="end">₹{b_}</text>')
    s += (f'<rect x="{X0+90}" y="{RY+110}" width="150" height="12" fill="#6B4A32"/>'
          f'<path d="M{X0+150},{RY+110} q8,-24 16,0 Z" fill="#E9B44C" stroke="{OL}" stroke-width="2"/><ellipse cx="{X0+158}" cy="{RY+86}" rx="5" ry="9" fill="#FFB347"/>'
          f'<rect x="{X0+190}" y="{RY+76}" width="30" height="34" fill="#E59AA8" stroke="{OL}" stroke-width="2"/>'
          f'<rect x="{X0+270}" y="{RY+80}" width="100" height="120" fill="#FFFBF0" stroke="{OL}" stroke-width="2"/><rect x="{X0+270}" y="{RY+80}" width="100" height="30" fill="#D8423A"/>'
          + "".join(f'<rect x="{X0+278+(i%5)*18}" y="{RY+118+(i//5)*18}" width="12" height="10" fill="#EDE6D8"/>' for i in range(20))
          + f'<circle cx="{X0+810}" cy="{RY+120}" r="34" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/><path d="M{X0+810},{RY+120} V{RY+98} M{X0+810},{RY+120} L{X0+826},{RY+128}" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{X0+480}" y="{RY+40}" width="220" height="14" rx="6" fill="#F4FBFF" stroke="{OL}" stroke-width="2"/>')
    # cooking platform: 3 degchis + cylinder, tandoor on the floor
    s += f'<rect x="{X0+60}" y="{FY-120}" width="460" height="120" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
    s += f'<path d="M{X0+60},{FY-120} H{X0+520}" stroke="#D9B48A" stroke-width="8"/>'
    s += degchi(X0 + 150, FY - 120, 1.0) + degchi(X0 + 270, FY - 120, 0.9) + degchi(X0 + 390, FY - 120, 1.05, lid=False)
    s += f'<rect x="{X0+462}" y="{FY-200}" width="50" height="80" rx="22" fill="#C8323A" stroke="{OL}" stroke-width="3"/>'
    s += (f'<path d="M{X0+540},{FY} Q{X0+528},{FY-150} {X0+600},{FY-160} Q{X0+672},{FY-150} {X0+660},{FY} Z" fill="#C4774E" stroke="{OL}" stroke-width="4"/>'
          f'<ellipse cx="{X0+600}" cy="{FY-158}" rx="44" ry="10" fill="#3A2C24" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{X0+550},{FY-60} Q{X0+600},{FY-80} {X0+650},{FY-60}" stroke="#8E4A2E" stroke-width="4" fill="none"/>')
    # steel water cooler with chained glasses; crates outside the post
    wx = X1 - 190
    s += (f'<rect x="{wx}" y="{FY-200}" width="140" height="200" rx="10" fill="#D7DEE4" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{wx+12}" y="{FY-184}" width="116" height="60" rx="6" fill="#C2CBD2" stroke="{OL}" stroke-width="2"/>'
          f'<rect x="{wx+36}" y="{FY-108}" width="14" height="20" fill="#6E747A"/><rect x="{wx+90}" y="{FY-108}" width="14" height="20" fill="#6E747A"/>'
          f'<path d="M{wx+26},{FY-62} q20,30 40,0 M{wx+80},{FY-62} q20,30 40,0" stroke="#9AA3AB" stroke-width="3" fill="none"/>'
          f'<rect x="{wx+30}" y="{FY-58}" width="24" height="30" fill="#C9CED3" stroke="{OL}" stroke-width="2"/><rect x="{wx+86}" y="{FY-58}" width="24" height="30" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>')
    for i in range(3):
        s += f'<rect x="{X1+6}" y="{FY-40-i*44}" width="90" height="44" fill="{["#3E86B8", "#E9B44C", "#2E8B57"][i]}" stroke="{OL}" stroke-width="3"/>'
    if busy_props:
        s += f'<rect x="{X0+880}" y="{FY+40}" width="240" height="18" rx="4" fill="#F4F1EA" stroke="{OL}" stroke-width="3"/><path d="M{X0+900},{FY+58} L{X0+896},{FY+130} M{X0+1100},{FY+58} L{X0+1104},{FY+130}" stroke="#E8E4DC" stroke-width="8"/>'
        s += plastic_chair(X0 + 860, FY + 140, "#D8423A") + plastic_chair(X0 + 1150, FY + 140, "#F4F1EA")
    # roof: rusty tin with ribs, posts, board
    s += (f'<rect x="{X0+20}" y="{RY}" width="24" height="{FY-RY+60}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="{X1-44}" y="{RY}" width="24" height="{FY-RY+60}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{X0-30},{RY+60} L{X1+30},{RY+60} L{X1-10},{RY-20} L{X0+10},{RY-20} Z" fill="#A9B1B5" stroke="{OL}" stroke-width="4"/>'
          + "".join(f'<path d="M{X0+14+i*36},{RY-18} L{X0-22+i*37.6},{RY+58}" stroke="#8A9297" stroke-width="3"/>' for i in range(26))
          + "".join(f'<ellipse cx="{rng.randint(X0, X1)}" cy="{rng.randint(RY, RY+50)}" rx="{rng.randint(14, 34)}" ry="6" fill="#B5714A" opacity="0.55"/>' for _ in range(8))
          + f'<rect x="{X0+230}" y="{RY-130}" width="440" height="100" rx="10" fill="#FFFBF0" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="{X0+236}" y="{RY-124}" width="428" height="88" rx="8" fill="none" stroke="#E9B44C" stroke-width="4"/>'
          f'<text x="{X0+450}" y="{RY-62}" font-family="{FONT}" font-weight="800" font-size="58" fill="#D8423A" text-anchor="middle">RANI DHABA</text>'
          f'<text x="{X0+450}" y="{RY-138}" font-family="{FONT}" font-weight="800" font-size="22" fill="{"#FFE7A0" if night else "#3A2C24"}" text-anchor="middle">24 GHANTE · TRUCK PARKING</text>')
    # charpais (with folded blanket) in the yard
    for (cx, cy, k, blank) in [(1040, 860, 1.0, "#8E2F5C"), (1500, 880, 1.05, "#3E7A72"), (820, 975, 1.15, None)]:
        s += (f'<rect x="{cx-170*k}" y="{cy-24*k}" width="{340*k}" height="{48*k}" fill="#D9B77A" stroke="{OL}" stroke-width="4"/>'
              + "".join(f'<path d="M{cx-160*k+i*24*k},{cy-22*k} L{cx-150*k+i*24*k},{cy+22*k} M{cx-160*k+i*24*k},{cy+22*k} L{cx-150*k+i*24*k},{cy-22*k}" stroke="#B9935A" stroke-width="2"/>' for i in range(13))
              + f'<rect x="{cx-170*k}" y="{cy+24*k}" width="{16*k}" height="{70*k}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{cx+154*k}" y="{cy+24*k}" width="{16*k}" height="{70*k}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>')
        if blank: s += f'<rect x="{cx+60*k}" y="{cy-40*k}" width="{90*k}" height="{30*k}" rx="{6*k}" fill="{blank}" stroke="{OL}" stroke-width="3"/>'
    # tyres + hand pump + bucket + sleeping dog
    for i in range(4):
        s += f'<ellipse cx="1830" cy="{900-i*34}" rx="70" ry="22" fill="#2E2E33" stroke="{OL}" stroke-width="3"/><ellipse cx="1830" cy="{900-i*34}" rx="30" ry="9" fill="#55595F"/>'
    s += (f'<rect x="1600" y="930" width="20" height="110" fill="#4F7A5A" stroke="{OL}" stroke-width="3"/><path d="M1610,930 L1690,900" stroke="#4F7A5A" stroke-width="12"/>'
          f'<path d="M1590,1040 L1650,1040 L1644,1080 L1596,1080 Z" fill="#3E86B8" stroke="{OL}" stroke-width="3"/>'
          f'<ellipse cx="1220" cy="1040" rx="90" ry="30" fill="#C8955A" stroke="{OL}" stroke-width="3"/><circle cx="1150" cy="1025" r="26" fill="#C8955A" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M1138,1004 l-6,-18 l16,10 Z" fill="#A8744B" stroke="{OL}" stroke-width="2"/><path d="M1140,1028 q8,4 16,0" stroke="{OL}" stroke-width="3" fill="none"/>'
          f'<path d="M1300,1040 q30,-6 40,-30" stroke="{OL}" stroke-width="6" fill="none"/>')
    # bulb string (glow added per frame)
    s += f'<path d="M{X0-20},{RY+66} Q{(X0+X1)/2},{RY+140} {X1+20},{RY+66}" stroke="#2A1E1A" stroke-width="3" fill="none"/>'
    for i in range(14):
        tt = (i + 0.5) / 14; x = X0 - 20 + (X1 - X0 + 40) * tt; y = RY + 66 + 74 * 4 * tt * (1 - tt) * 0.95
        s += f'<path d="M{x:.0f},{y:.0f} v10" stroke="#2A1E1A" stroke-width="2"/><circle cx="{x:.0f}" cy="{y+18:.0f}" r="10" fill="{"#FFE7A0" if lights_on else "#C9C2B2"}" stroke="{OL}" stroke-width="2"/>'
    cols = ["#E9862E", "#2E8B57", "#D8423A", "#8E7CC3", "#E9B44C", "#3E86B8", "#B5477A", "#7FB8B0"]
    spots = [(540, 668, 0.28), (300, 690, 0.34), (40, 716, 0.4), (600, 726, 0.4), (330, 776, 0.5), (10, 840, 0.6), (480, 890, 0.64), (80, 1040, 0.8)]
    for i, (x, y, k) in enumerate(sorted(spots[:trucks], key=lambda v: v[1])):
        s += truck(x, y, k, cols[i % len(cols)], face=1)
    img = svgL(s)
    if night: img.alpha_composite(Image.new("RGBA", img.size, (20, 22, 60, 55)))
    if fog: img.alpha_composite(Image.new("RGBA", img.size, (220, 225, 235, 70)))
    if dusty: img.alpha_composite(Image.new("RGBA", img.size, (210, 180, 130, 40)))
    return img

def bulb_points():
    X0, X1, RY = SHED["x0"], SHED["x1"], SHED["roof_y"]
    pts = []
    for i in range(14):
        tt = (i + 0.5) / 14; x = X0 - 20 + (X1 - X0 + 40) * tt; y = RY + 66 + 74 * 4 * tt * (1 - tt) * 0.95 + 18
        pts.append((x, y))
    return pts

# ---------------------------------------------------------------- per-frame ambient animation
def _blob(img, x, y, r, col, a):
    if a <= 0: return
    g = Image.new("RGBA", (int(r * 4), int(r * 4)), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((r, r, 3 * r, 3 * r), fill=col + (int(255 * a),))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.5))
    img.alpha_composite(g, (int(x - 2 * r), int(y - 2 * r)))

def fire(img, x, y, t, k=1.0):
    d = ImageDraw.Draw(img)
    for i, (col, w, h) in enumerate([("#FF5E2E", 46, 70), ("#FF9A3D", 32, 52), ("#FFE27A", 18, 30)]):
        f = 1 + 0.18 * math.sin(t * 17 + i * 2) + 0.1 * math.sin(t * 29 + i)
        hh = h * k * f; ww = w * k
        d.polygon([(x - ww, y), (x - ww * 0.4, y - hh * 0.55), (x, y - hh), (x + ww * 0.45, y - hh * 0.5), (x + ww, y)], fill=col)
    _blob(img, x, y - 30 * k, 60 * k, (255, 150, 60), 0.18 + 0.05 * math.sin(t * 9))

def steam(img, x, y, t, n=5, k=1.0):
    for i in range(n):
        ph = (t * 0.45 + i / n) % 1
        _blob(img, x + 18 * math.sin(t * 1.3 + i * 2) * ph, y - ph * 170 * k, (16 + 26 * ph) * k, (255, 255, 255), 0.28 * (1 - ph))

def bulbs(img, t, pts=None, on=True):
    if not on: return
    for i, (x, y) in enumerate(pts or bulb_points()):
        a = 0.22 + 0.06 * math.sin(t * 3 + i * 1.7)
        _blob(img, x, y, 26, (255, 225, 150), a)

def moths(img, t, cx=1160, cy=400):
    d = ImageDraw.Draw(img)
    for i in range(6):
        a = t * (2.2 + i * 0.3) + i
        x = cx + 60 * math.cos(a) + 20 * math.sin(a * 2.3); y = cy + 30 * math.sin(a * 1.4)
        d.ellipse((x - 3, y - 2, x + 3, y + 2), fill=(255, 245, 210))

def fog_drift(img, t, a=0.35):
    for i in range(6):
        x = ((t * 30 + i * 420) % 2600) - 300
        _blob(img, x, 700 + 60 * math.sin(i), 220, (230, 234, 242), a * 0.5)

def headlight(img, x, y, t, dirn=1):
    beam = Image.new("RGBA", (900, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(beam)
    d.polygon([(0, 150), (900, 20), (900, 280)], fill=(255, 240, 190, 70))
    beam = beam.filter(ImageFilter.GaussianBlur(18))
    if dirn < 0: beam = beam.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(beam, (int(x if dirn > 0 else x - 900), int(y - 150)))
    _blob(img, x, y, 16, (255, 250, 220), 0.9)

_TRUCK_SPRITES = {}
def truck_sprite(col="#E9862E", k=1.0, face=1):
    key = (col, k, face)
    if key not in _TRUCK_SPRITES:
        im = svgL(truck(20, 400, k, col, face))
        _TRUCK_SPRITES[key] = im.crop(im.getbbox())
    return _TRUCK_SPRITES[key]

def sepia(img, a=0.55):
    g = img.convert("L").convert("RGBA")
    tint = Image.new("RGBA", img.size, (112, 74, 40, 255))
    sep = Image.blend(g, tint, 0.35)
    out = Image.blend(img, sep, a)
    vig = Image.new("RGBA", img.size, (0, 0, 0, 0)); vd = ImageDraw.Draw(vig)
    for r in range(12):
        vd.rectangle((r * 12, r * 8, LW - r * 12, LH - r * 8), outline=(40, 25, 10, int(14 * (12 - r))), width=12)
    out.alpha_composite(vig)
    return out

# ---------------------------------------------------------------- medium/close sets (own scale: ~380 px/m at y=900)
MED = dict(base=380.0, y0=900.0, persp=900.0)

def charpai_svg(cx, cy, k, blank=None):
    s = (f'<rect x="{cx-170*k}" y="{cy-24*k}" width="{340*k}" height="{48*k}" fill="#D9B77A" stroke="{OL}" stroke-width="5"/>'
         + "".join(f'<path d="M{cx-160*k+i*24*k},{cy-22*k} L{cx-150*k+i*24*k},{cy+22*k} M{cx-160*k+i*24*k},{cy+22*k} L{cx-150*k+i*24*k},{cy-22*k}" stroke="#B9935A" stroke-width="3"/>' for i in range(13))
         + f'<rect x="{cx-176*k}" y="{cy-28*k}" width="{352*k}" height="{10*k}" fill="#8A5A3B" stroke="{OL}" stroke-width="3"/>'
         + f'<rect x="{cx-170*k}" y="{cy+24*k}" width="{18*k}" height="{70*k}" fill="#6B4A32" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{cx+152*k}" y="{cy+24*k}" width="{18*k}" height="{70*k}" fill="#6B4A32" stroke="{OL}" stroke-width="4"/>')
    if blank: s += f'<rect x="{cx+70*k}" y="{cy-44*k}" width="{86*k}" height="{30*k}" rx="{6*k}" fill="{blank}" stroke="{OL}" stroke-width="4"/>'
    return s

def yard_close(mode="night", corner=False, seed=9):
    """Closer view: one big charpai in the yard, shed corner (tandoor glow, cooler) on the right, bulbs overhead."""
    rng = random.Random(seed); night = mode == "night"; fog = mode == "fog"
    s = _sky(mode)
    if night:
        for _ in range(50): s += f'<circle cx="{rng.randint(0, 1100)}" cy="{rng.randint(0, 380)}" r="{rng.choice([1.5, 2.2])}" fill="#FFF6DD" opacity="0.8"/>'
    s += f'<path d="M0,470 Q400,420 800,460 T1300,450 V560 H0 Z" fill="{"#2A3446" if night else ("#79809A" if fog else "#A9C9A2")}"/>'
    s += f'<rect y="520" width="{LW}" height="{LH-520}" fill="{"#4A4038" if night else ("#857C72" if fog else "#CDB089")}"/>'
    for _ in range(90):
        s += f'<circle cx="{rng.randint(0, LW)}" cy="{rng.randint(540, LH)}" r="{rng.choice([2, 3, 4])}" fill="{"#5E5248" if night else "#A88E6A"}" opacity="0.7"/>'
    # shed corner right: post, wall, tandoor, cooler, roof edge
    wall = "#4F5E52" if night else ("#8FA092" if fog else "#A8D0B4")
    s += (f'<rect x="1180" y="120" width="760" height="560" fill="{wall}" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M1100,140 L1940,140 L1940,40 L1150,40 Z" fill="#A9B1B5" stroke="{OL}" stroke-width="5"/>'
          + "".join(f'<path d="M{1160+i*46},42 L{1118+i*48},138" stroke="#8A9297" stroke-width="4"/>' for i in range(18))
          + f'<rect x="1160" y="130" width="40" height="620" fill="#6B4A32" stroke="{OL}" stroke-width="4"/>')
    if corner:
        s += (f'<rect x="1300" y="230" width="420" height="150" rx="10" fill="#FFF8E6" stroke="#8A5A3B" stroke-width="7"/>'
              f'<text x="1510" y="292" font-family="{FONT}" font-weight="800" font-size="46" fill="#3E86B8" text-anchor="middle">MOBILE CHARGING</text>'
              f'<text x="1510" y="352" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E8B57" text-anchor="middle">WIFI FREE</text>'
              f'<rect x="1330" y="470" width="360" height="56" rx="10" fill="#F4F1EA" stroke="{OL}" stroke-width="4"/>'
              + "".join(f'<rect x="{1350+i*56}" y="482" width="36" height="32" rx="6" fill="#DCD6CC" stroke="{OL}" stroke-width="2"/><path d="M{1368+i*56},526 Q{1360+i*56},600 {1380+i*50},680" stroke="#2E2E33" stroke-width="4" fill="none"/>' for i in range(6))
              + f'<path d="M1760,200 q30,-30 60,0 M1770,214 q20,-18 40,0 M1782,228 q8,-8 16,0" stroke="#2E8B57" stroke-width="6" fill="none"/>')
    else:
        s += (f'<path d="M1320,700 Q1300,430 1430,410 Q1560,430 1540,700 Z" fill="#C4774E" stroke="{OL}" stroke-width="5"/>'
              f'<ellipse cx="1430" cy="414" rx="84" ry="18" fill="#3A2C24" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M1340,560 Q1430,520 1520,560" stroke="#8E4A2E" stroke-width="6" fill="none"/>'
              f'<rect x="1640" y="330" width="250" height="370" rx="14" fill="#D7DEE4" stroke="{OL}" stroke-width="5"/>'
              f'<rect x="1662" y="356" width="206" height="110" rx="8" fill="#C2CBD2" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="1700" y="500" width="22" height="34" fill="#6E747A"/><rect x="1800" y="500" width="22" height="34" fill="#6E747A"/>')
    # bulbs string across the top
    s += '<path d="M-10,90 Q600,190 1200,120" stroke="#2A1E1A" stroke-width="4" fill="none"/>'
    for i in range(9):
        tt = (i + 0.5) / 9; x = -10 + 1210 * tt; y = 90 + 100 * 4 * tt * (1 - tt) * 0.9 + (30 * tt)
        s += f'<path d="M{x:.0f},{y:.0f} v14" stroke="#2A1E1A" stroke-width="3"/><circle cx="{x:.0f}" cy="{y+28:.0f}" r="15" fill="#FFE7A0" stroke="{OL}" stroke-width="3"/>'
    s += charpai_svg(620, 870, 2.3, "#8E2F5C")
    img = svgL(s)
    if night: img.alpha_composite(Image.new("RGBA", img.size, (20, 22, 60, 50)))
    if fog: img.alpha_composite(Image.new("RGBA", img.size, (220, 225, 235, 70)))
    return img

def yard_bulbs():
    pts = []
    for i in range(9):
        tt = (i + 0.5) / 9; x = -10 + 1210 * tt; y = 90 + 100 * 4 * tt * (1 - tt) * 0.9 + (30 * tt) + 28
        pts.append((x, y))
    return pts

def truck_cab(t=0):
    """Inside a truck cab at night: windscreen with road, dashboard, steering wheel, hanging charms."""
    s = (f'<rect width="{LW}" height="{LH}" fill="#2B2F45"/>'
         f'<path d="M140,120 L1780,120 L1700,600 L220,600 Z" fill="#1E2246" stroke="#14141F" stroke-width="14"/>'
         f'<path d="M760,600 L940,330 L980,330 L1160,600 Z" fill="#3B3A40"/><path d="M960,340 L960,600" stroke="#F4F1EA" stroke-width="8" stroke-dasharray="30 30"/>'
         f'<rect y="600" width="{LW}" height="480" fill="#6E4A5E" stroke="#14141F" stroke-width="6"/>'
         f'<rect y="600" width="{LW}" height="60" fill="#8E5F7A"/>'
         + "".join(f'<circle cx="{200+i*120}" cy="630" r="10" fill="{["#FFD54A", "#7FE0D0", "#FF8FB1"][i%3]}"/>' for i in range(14))
         + f'<path d="M960,120 L960,220" stroke="#E9B44C" stroke-width="4"/><circle cx="960" cy="236" r="18" fill="#D8423A" stroke="#14141F" stroke-width="3"/>'
         f'<path d="M944,254 l16,30 l16,-30" fill="#E9B44C" stroke="#14141F" stroke-width="3"/>')
    return svgL(s)

def steering(img):
    d = ImageDraw.Draw(img)
    d.ellipse((1180, 700, 1640, 1160), outline="#2E2E33", width=46)
    d.line((1410, 930, 1410, 1100), fill="#2E2E33", width=40)
