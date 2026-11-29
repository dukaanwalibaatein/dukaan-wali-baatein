"""Rich, full-frame backgrounds for Dukaan Wali Baatein (1080x1920).

Every set is layered: sky -> far skyline -> mid buildings (windows, balconies, AC units,
water tanks, wires) -> shop fronts / interiors -> ground / props.
Feet line for characters standing in the street: y=1520 (shop counters end at 1440).
"""
import io, math, random
import cairosvg
from PIL import Image

W, H = 1080, 1920
OL = "#3A2C24"
FONT = "Baloo 2"

def svg(body, w=W, h=H):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")

SKY = {"day": ("#BFE3F2", "#F6EEDC"), "morning": ("#FFE2B8", "#FFF4E2"),
       "evening": ("#F29E7A", "#FFD7A8"), "night": ("#1E2547", "#3B3A6B")}

def grad(id_, c1, c2, vertical=True):
    x2, y2 = (0, 1) if vertical else (1, 0)
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')

# ---------------------------------------------------------------- small parts
def window(x, y, w, h, mode, rng, grill=True, lit=None):
    night = mode in ("night", "evening")
    if lit is None: lit = night and rng.random() < 0.6
    glass = "#FFD98A" if lit else ("#9FCBE0" if not night else "#4B5A86")
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{glass}" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M{x+w/2},{y} V{y+h}" stroke="{OL}" stroke-width="3"/>')
    if not lit:
        s += f'<path d="M{x+6},{y+h-10} L{x+w/2-10},{y+8}" stroke="#FFFFFF" stroke-width="5" opacity="0.35"/>'
    if grill:
        for k in range(1, 4):
            s += f'<path d="M{x},{y+k*h/4} H{x+w}" stroke="#5B4C44" stroke-width="2.5" opacity="0.7"/>'
    if rng.random() < 0.5:  # curtain
        cc = rng.choice(["#E86F5B", "#F2C230", "#6BB5A8", "#B784D4"])
        s += f'<path d="M{x+3},{y+3} Q{x+w*0.3},{y+h*0.5} {x+3},{y+h-3} Z" fill="{cc}" opacity="0.85"/>'
    return s

def ac_unit(x, y):
    return (f'<rect x="{x}" y="{y}" width="92" height="58" rx="6" fill="#E9ECEC" stroke="{OL}" stroke-width="3.5"/>'
            f'<circle cx="{x+30}" cy="{y+29}" r="18" fill="none" stroke="#9AA3A8" stroke-width="3"/>'
            + "".join(f'<path d="M{x+56},{y+12+k*9} H{x+84}" stroke="#9AA3A8" stroke-width="3"/>' for k in range(4)))

def water_tank(x, y, col="#2B2B2B"):
    return (f'<rect x="{x}" y="{y}" width="70" height="80" rx="12" fill="{col}" stroke="{OL}" stroke-width="3.5"/>'
            f'<path d="M{x},{y+26} H{x+70} M{x},{y+52} H{x+70}" stroke="#555" stroke-width="3"/>'
            f'<rect x="{x+22}" y="{y-10}" width="26" height="12" rx="3" fill="{col}" stroke="{OL}" stroke-width="3"/>')

def balcony(x, y, w, col="#D9C7A4", clothes=None, rng=None, plant=False):
    s = f'<rect x="{x-8}" y="{y}" width="{w+16}" height="14" fill="{col}" stroke="{OL}" stroke-width="3.5"/>'
    for j in range(int(w // 26) + 1):
        s += f'<rect x="{x+j*26}" y="{y+14}" width="7" height="56" fill="#5E5550"/>'
    s += f'<rect x="{x-8}" y="{y+68}" width="{w+16}" height="12" fill="#5E5550" stroke="{OL}" stroke-width="3"/>'
    if clothes:
        s += f'<path d="M{x},{y-70} Q{x+w/2},{y-52} {x+w},{y-70}" stroke="#4A3A30" stroke-width="2" fill="none"/>'
        for k, c in enumerate(clothes):
            cx = x + 20 + k * (w - 40) / max(1, len(clothes) - 1)
            cy = y - 66 + 18 * math.sin(math.pi * (cx - x) / w) * 0.6
            s += f'<path d="M{cx-18},{cy} L{cx+18},{cy} L{cx+14},{cy+46} L{cx-14},{cy+46} Z" fill="{c}" stroke="{OL}" stroke-width="2.5"/>'
    if plant:
        s += (f'<rect x="{x+w-46}" y="{y-34}" width="36" height="34" rx="5" fill="#C8603A" stroke="{OL}" stroke-width="3"/>'
              f'<circle cx="{x+w-38}" cy="{y-48}" r="18" fill="#5DA271" stroke="{OL}" stroke-width="3"/><circle cx="{x+w-18}" cy="{y-52}" r="16" fill="#4E9A3C" stroke="{OL}" stroke-width="3"/>')
    return s

def wires(y0, mode):
    c = "#2B2522" if mode != "night" else "#0E0E18"
    s = ""
    for k, (a, b, sag) in enumerate([(y0, y0 + 30, 60), (y0 + 24, y0 + 10, 80), (y0 + 50, y0 + 70, 50)]):
        s += f'<path d="M-20,{a} Q540,{max(a,b)+sag} 1100,{b}" stroke="{c}" stroke-width="{3 if k else 4}" fill="none"/>'
    # a kite stuck on wires + a bird pair
    s += (f'<g transform="translate(700,{y0+58}) rotate(18)"><path d="M0,-26 L20,0 L0,26 L-20,0 Z" fill="#E8573A" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M0,26 Q10,50 -6,70" stroke="{OL}" stroke-width="2" fill="none"/></g>')
    for bx in (300, 330):
        s += f'<path d="M{bx},{y0+66} q8,-10 16,0" stroke="{c}" stroke-width="4" fill="none"/>'
    return s

def pole(x, y_top, y_bot):
    return (f'<rect x="{x-9}" y="{y_top}" width="18" height="{y_bot-y_top}" fill="#6B6560" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="{x-46}" y="{y_top+30}" width="92" height="10" fill="#6B6560" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="{x-30}" y="{y_top+80}" width="60" height="46" rx="6" fill="#8E9A86" stroke="{OL}" stroke-width="3"/>')

def skyline(mode, seed=3):
    rng = random.Random(seed)
    far = {"day": "#CFDCE4", "morning": "#F0D5C0", "evening": "#D98C7A", "night": "#2C335C"}[mode]
    mid = {"day": "#B6C8D3", "morning": "#E2C0A8", "evening": "#C07466", "night": "#252B4E"}[mode]
    s = ""
    x = -20
    while x < 1100:
        w = rng.randint(90, 170); h = rng.randint(140, 300)
        s += f'<rect x="{x}" y="{430-h}" width="{w}" height="{h+40}" fill="{far}"/>'
        if rng.random() < 0.4:
            s += f'<rect x="{x+20}" y="{430-h-40}" width="40" height="40" fill="{far}"/>'
        x += w - 10
    x = -40
    while x < 1100:
        w = rng.randint(120, 210); h = rng.randint(80, 200)
        s += f'<rect x="{x}" y="{470-h}" width="{w}" height="{h+40}" fill="{mid}"/>'
        for r in range(int(h // 46)):
            for c in range(int(w // 46)):
                if rng.random() < 0.5:
                    lit = mode in ("night", "evening") and rng.random() < 0.5
                    s += f'<rect x="{x+12+c*46}" y="{480-h+r*46}" width="22" height="26" fill="{"#FFD98A" if lit else "#FFFFFF"}" opacity="{0.9 if lit else 0.25}"/>'
        x += w + rng.randint(-10, 20)
    return s

def sky_layer(mode):
    c1, c2 = SKY[mode]
    s = f'<defs>{grad("sky", c1, c2)}</defs><rect width="1080" height="700" fill="url(#sky)"/>'
    if mode in ("day", "morning"):
        s += ('<g fill="#FFFFFF" opacity="0.85"><ellipse cx="200" cy="140" rx="90" ry="30"/><ellipse cx="260" cy="120" rx="70" ry="34"/>'
              '<ellipse cx="820" cy="90" rx="110" ry="30"/><ellipse cx="880" cy="70" rx="70" ry="30"/></g>')
    if mode == "morning":
        s += '<circle cx="880" cy="250" r="70" fill="#FFE7A3" opacity="0.9"/>'
    if mode == "evening":
        s += '<circle cx="540" cy="330" r="110" fill="#FFD27A" opacity="0.8"/>'
    if mode == "night":
        rng = random.Random(9)
        for _ in range(40):
            x, y = rng.randint(0, 1080), rng.randint(0, 360)
            s += f'<circle cx="{x}" cy="{y}" r="{rng.choice([2,2,3])}" fill="#FFFFFF" opacity="0.8"/>'
        s += '<circle cx="860" cy="150" r="54" fill="#FFF3C8"/><circle cx="884" cy="136" r="50" fill="#1E2547"/>'
    return s

# ---------------------------------------------------------------- shop goods
def goods(kind, x, y, w, h):
    """Shelf contents inside an opening (x,y,w,h)."""
    s = ""
    rows = 2
    for r in range(rows):
        yy = y + 40 + r * (h * 0.36)
        s += f'<rect x="{x+14}" y="{yy+86}" width="{w-28}" height="12" fill="#8B5E3C" stroke="{OL}" stroke-width="3"/>'
        if kind == "photo":
            for j in range(4):
                fx = x + 28 + j * (w - 56) / 4
                col = ["#F4E1C1", "#E9C9D9", "#CFE3EA", "#F7D9A8"][(j + r) % 4]
                s += (f'<rect x="{fx}" y="{yy+8}" width="{(w-56)/4-14}" height="74" fill="#5C3B28" stroke="{OL}" stroke-width="3"/>'
                      f'<rect x="{fx+7}" y="{yy+15}" width="{(w-56)/4-28}" height="60" fill="{col}"/>'
                      f'<circle cx="{fx+(w-56)/8-7}" cy="{yy+40}" r="11" fill="#C98E66"/><path d="M{fx+(w-56)/8-22},{yy+75} q15,-22 30,0" fill="#B53A4A"/>')
        elif kind == "samosa":
            for j in range(6):
                jc = ["#F2C230", "#D8423A", "#3FA34D", "#E8743B"][(j + r) % 4]
                s += f'<rect x="{x+30+j*(w-60)/6}" y="{yy+20}" width="{(w-60)/6-18}" height="64" rx="10" fill="{jc}" stroke="{OL}" stroke-width="3"/>'
        else:  # generic boxes
            for j in range(5):
                jc = ["#F2C230", "#6BB5A8", "#E86F5B", "#B784D4", "#F4F1EA"][(j + r) % 5]
                s += f'<rect x="{x+30+j*(w-60)/5}" y="{yy+26}" width="{(w-60)/5-16}" height="58" rx="6" fill="{jc}" stroke="{OL}" stroke-width="3"/>'
    return s

# ---------------------------------------------------------------- street
def shop_front(x, w, name, tag, board, wall, kind, mode, shine=1.0, awning=("#D8423A", "#F4F1EA"), garland=False, shutter=0.0):
    """Shop 'w' wide at x. Opening y 860..1300, counter area to 1440."""
    s = (f'<rect x="{x}" y="690" width="{w}" height="760" fill="#E9D3AA" stroke="{OL}" stroke-width="5"/>'
         # tiled pillars
         f'<rect x="{x}" y="690" width="34" height="760" fill="#C9B08A" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{x+w-34}" y="690" width="34" height="760" fill="#C9B08A" stroke="{OL}" stroke-width="4"/>')
    for k in range(10):
        s += f'<path d="M{x},{720+k*72} h34 M{x+w-34},{720+k*72} h34" stroke="#A99070" stroke-width="3"/>'
    # board
    s += (f'<rect x="{x+40}" y="706" width="{w-80}" height="110" rx="14" fill="{board}" stroke="{OL}" stroke-width="6"/>'
          f'<text x="{x+w/2}" y="772" font-family="{FONT}" font-weight="800" font-size="56" fill="#FFFFFF" text-anchor="middle">{name}</text>'
          f'<text x="{x+w/2}" y="804" font-family="{FONT}" font-weight="600" font-size="24" fill="#F7EBD0" text-anchor="middle">{tag}</text>')
    # bulbs on board
    for k in range(7):
        bx = x + 60 + k * (w - 120) / 6
        s += f'<circle cx="{bx}" cy="700" r="8" fill="{"#FFE38A" if mode in ("evening","night") else "#F4F1EA"}" stroke="{OL}" stroke-width="2.5"/>'
    # awning stripes
    a1, a2 = awning
    n = 9; sw_ = (w - 40) / n
    for k in range(n):
        c = a1 if k % 2 == 0 else a2
        s += (f'<path d="M{x+20+k*sw_},826 L{x+20+(k+1)*sw_},826 L{x+20+(k+1)*sw_+4},880 L{x+20+k*sw_-4},880 Z" fill="{c}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x+20+k*sw_-4},880 Q{x+20+k*sw_+sw_/2},906 {x+20+(k+1)*sw_+4},880" fill="{c}" stroke="{OL}" stroke-width="3"/>')
    # opening
    ox, ow = x + 50, w - 100
    inner = "#F6E9D4" if shine >= 1 else "#D9CDBB"
    s += f'<rect x="{ox}" y="905" width="{ow}" height="420" fill="{inner}" stroke="{OL}" stroke-width="5"/>'
    s += goods(kind, ox, 905, ow, 420)
    # tube light + glow
    s += (f'<rect x="{ox+ow/2-90}" y="918" width="180" height="14" rx="7" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{ox+ow/2-100},932 L{ox+ow/2+100},932 L{ox+ow/2+220},1320 L{ox+ow/2-220},1320 Z" fill="#FFF6CF" opacity="{0.28*shine}"/>')
    if garland:
        for k in range(13):
            cx = ox + 10 + k * ow / 12; cy = 912 + 20 * math.sin(k / 12 * math.pi)
            s += f'<circle cx="{cx}" cy="{cy}" r="12" fill="{["#F28C28","#F6C445"][k%2]}" stroke="{OL}" stroke-width="2"/>'
    if shutter > 0:
        hgt = 420 * shutter
        s += f'<rect x="{ox}" y="905" width="{ow}" height="{hgt}" fill="#A9B1B5" stroke="{OL}" stroke-width="5"/>'
        for k in range(int(hgt // 24)):
            s += f'<path d="M{ox},{928+k*24} H{ox+ow}" stroke="#8E979B" stroke-width="4"/>'
    return s

def upper_floor(x, w, col, mode, rng, variant=0):
    s = f'<rect x="{x}" y="250" width="{w}" height="450" fill="{col}" stroke="{OL}" stroke-width="5"/>'
    s += f'<rect x="{x-10}" y="236" width="{w+20}" height="24" fill="#E8DCC6" stroke="{OL}" stroke-width="4"/>'
    # parapet + tank
    s += water_tank(x + w - 120 if variant else x + 40, 150, "#2C2C2C" if variant else "#1F5FA8")
    s += f'<rect x="{x}" y="228" width="{w}" height="10" fill="#D7C9B2"/>'
    # windows
    wx = [x + 50, x + w - 50 - 150]
    for k, xx in enumerate(wx):
        s += window(xx, 300, 150, 170, mode, rng)
        s += f'<rect x="{xx-10}" y="290" width="170" height="16" rx="4" fill="#D6C2A2" stroke="{OL}" stroke-width="3.5"/>'
    clothes = [rng.choice(["#E86F5B", "#F2C230", "#6BB5A8", "#FFFFFF", "#2F7FCF"]) for _ in range(4)]
    s += balcony(x + 40, 560, w - 80, clothes=clothes if variant == 0 else None, rng=rng, plant=variant == 1)
    s += ac_unit(x + w / 2 - 46, 330 + (60 if variant else 0))
    # small hanging signboard
    sign = ["TUITION CLASSES", "MOBILE REPAIR", "BEAUTY PARLOUR", "TAILOR"][variant % 4]
    sc = ["#2F7FCF", "#3FA34D", "#D85B8F", "#8E5BB8"][variant % 4]
    s += (f'<rect x="{x+w/2-110}" y="490" width="220" height="50" rx="8" fill="{sc}" stroke="{OL}" stroke-width="3.5"/>'
          f'<text x="{x+w/2}" y="524" font-family="{FONT}" font-weight="700" font-size="24" fill="#FFFFFF" text-anchor="middle">{sign}</text>')
    return s

def footpath(y=1440):
    s = f'<rect x="0" y="{y}" width="1080" height="{1920-y}" fill="#E4D6BD"/>'
    s += f'<rect x="0" y="{y}" width="1080" height="14" fill="#CDBB98"/>'
    for r in range(6):
        yy = y + 14 + r * 70
        off = 0 if r % 2 == 0 else 60
        for k in range(-1, 10):
            s += f'<rect x="{k*120+off}" y="{yy}" width="118" height="68" fill="none" stroke="#D3C3A6" stroke-width="3"/>'
    # road strip at the very bottom + kerb
    s += f'<rect x="0" y="1850" width="1080" height="70" fill="#6F6A66"/><rect x="0" y="1840" width="1080" height="14" fill="#F2F0EA"/>'
    for k in range(0, 1080, 60):
        s += f'<rect x="{k}" y="1840" width="30" height="14" fill="#2B2B2B"/>'
    return s

def street(shops, mode="day", seed=1, extras=True):
    """shops: [left, right] dicts: name, tag, board, kind, awning(tuple), shine, garland, shutter."""
    rng = random.Random(seed)
    s = sky_layer(mode) + skyline(mode, seed + 2)
    s += upper_floor(0, 540, "#EFD9BC", mode, rng, 0) + upper_floor(540, 540, "#D7E6DA", mode, rng, 1)
    s += wires(240, mode)
    for i, sh in enumerate(shops[:2]):
        s += shop_front(i * 540 + 10, 520, sh["name"], sh.get("tag", ""), sh["board"], "#F6E9D4", sh.get("kind", "generic"), mode,
                        sh.get("shine", 1.0), sh.get("awning", ("#D8423A", "#F4F1EA")), sh.get("garland", False), sh.get("shutter", 0.0))
    s += footpath()
    if extras:
        s += pole(540, 120, 1450)
        # potted plants + dustbin + scooter peeking at edges
        s += (f'<rect x="30" y="1380" width="64" height="66" rx="8" fill="#C8603A" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="46" cy="1352" r="30" fill="#4E9A3C" stroke="{OL}" stroke-width="4"/><circle cx="80" cy="1346" r="34" fill="#5DB04A" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="992" y="1376" width="56" height="70" rx="6" fill="#3FA34D" stroke="{OL}" stroke-width="4"/><rect x="986" y="1366" width="68" height="14" rx="4" fill="#2E7D3A" stroke="{OL}" stroke-width="3"/>')
    img = svg(s)
    tint = {"evening": (255, 140, 70, 34), "night": (30, 40, 110, 70), "morning": (255, 230, 180, 22)}.get(mode)
    if tint: img.alpha_composite(Image.new("RGBA", img.size, tint))
    return img

# ---------------------------------------------------------------- studio interior
def studio(which="rohit", mode="day", messy=False):
    """Photo-studio interior with backdrop, softbox, framed photos, counter top at 1440."""
    wall1, wall2 = ("#E8DDCC", "#DDCFBA") if which == "rohit" else ("#DDEBE4", "#CFE2D8")
    s = f'<rect width="1080" height="1440" fill="{wall1}"/>'
    for x in range(0, 1080, 90):
        s += f'<rect x="{x}" y="0" width="45" height="1440" fill="{wall2}"/>'
    s += f'<rect x="0" y="0" width="1080" height="120" fill="#000" opacity="0.05"/>'
    # ceiling lights
    for x in (270, 810):
        s += (f'<path d="M{x},0 V60" stroke="{OL}" stroke-width="3"/><path d="M{x-50},60 L{x+50},60 L{x+30},100 L{x-30},100 Z" fill="#3A3634" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x-30},100 L{x+30},100 L{x+140},700 L{x-140},700 Z" fill="#FFF6CF" opacity="0.18"/>')
    # photo wall: framed wedding photos
    rng = random.Random(4 if which == "rohit" else 8)
    frames = [(80, 230, 200, 150), (300, 200, 160, 210), (480, 250, 190, 140), (80, 420, 160, 130), (260, 450, 200, 150)]
    for (x, y, w, h) in frames:
        tilt = rng.uniform(-4, 4) if messy else 0
        col = rng.choice(["#F4E1C1", "#E9C9D9", "#CFE3EA", "#F7D9A8"])
        s += (f'<g transform="rotate({tilt:.1f} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#6B4430" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" fill="{col}"/>'
              f'<circle cx="{x+w*0.4}" cy="{y+h*0.42}" r="{h*0.12}" fill="#C98E66"/><circle cx="{x+w*0.62}" cy="{y+h*0.42}" r="{h*0.12}" fill="#B9825E"/>'
              f'<path d="M{x+w*0.26},{y+h-12} q{w*0.14},-{h*0.36} {w*0.28},0 Z" fill="#B53A4A"/><path d="M{x+w*0.5},{y+h-12} q{w*0.13},-{h*0.36} {w*0.26},0 Z" fill="#E8B04A"/></g>')
    # backdrop on stand + softbox (right side)
    s += (f'<path d="M700,160 V1440 M1040,160 V1440" stroke="#4A4442" stroke-width="10"/><rect x="690" y="150" width="360" height="18" fill="#4A4442"/>'
          f'<path d="M705,168 H1035 V1300 Q870,1360 705,1300 Z" fill="{"#B53A4A" if which == "rohit" else "#2E6F66"}" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M705,168 H1035 V1300 Q870,1360 705,1300 Z" fill="url(#bd)" opacity="0.4"/>'
          f'<defs>{grad("bd", "#FFFFFF", "#000000")}</defs>')
    s += (f'<path d="M620,700 L560,1440 M620,700 L680,1440 M620,700 V1440" stroke="#3A3634" stroke-width="6"/>'
          f'<path d="M520,520 L720,520 L680,700 L560,700 Z" fill="#F4F1EA" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M560,700 L680,700" stroke="{OL}" stroke-width="6"/>')
    # sign
    title = "ROHIT CLICKS" if which == "rohit" else "KABIR STUDIO"
    s += (f'<rect x="90" y="620" width="380" height="90" rx="12" fill="{"#7A4A3A" if which=="rohit" else "#1F4D45"}" stroke="{OL}" stroke-width="5"/>'
          f'<text x="280" y="680" font-family="{FONT}" font-weight="800" font-size="46" fill="#FFF3DA" text-anchor="middle">{title}</text>')
    if which == "kabir":  # package board
        s += (f'<rect x="90" y="760" width="380" height="360" rx="14" fill="#FFFDF7" stroke="#8E6B4E" stroke-width="10"/>'
              f'<text x="280" y="820" font-family="{FONT}" font-weight="800" font-size="38" fill="#1F4D45" text-anchor="middle">PACKAGES</text>')
        for k, (nm, c) in enumerate([("SILVER", "#9AA3A8"), ("GOLD", "#E0A83A"), ("PLATINUM", "#6F7BD0")]):
            s += (f'<rect x="120" y="{850+k*86}" width="320" height="68" rx="10" fill="{c}" stroke="{OL}" stroke-width="3"/>'
                  f'<text x="280" y="{896+k*86}" font-family="{FONT}" font-weight="800" font-size="34" fill="#FFFFFF" text-anchor="middle">{nm}</text>')
    else:
        s += (f'<rect x="110" y="780" width="300" height="230" rx="10" fill="#FFF6E0" stroke="#8E6B4E" stroke-width="8"/>'
              f'<text x="260" y="850" font-family="{FONT}" font-weight="800" font-size="34" fill="#7A4A3A" text-anchor="middle">SHAADI SHOOT</text>'
              f'<text x="260" y="920" font-family="{FONT}" font-weight="800" font-size="52" fill="#D8423A" text-anchor="middle">₹40,000</text>'
              f'<path d="M150,905 L370,935" stroke="#D8423A" stroke-width="7"/>'
              f'<text x="260" y="985" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E7D4F" text-anchor="middle">jo aap bolo!</text>')
    s += f'<rect x="0" y="1440" width="1080" height="480" fill="#CDB89A"/>'
    img = svg(s)
    tint = {"evening": (255, 140, 70, 40), "night": (30, 40, 110, 60)}.get(mode)
    if tint: img.alpha_composite(Image.new("RGBA", img.size, tint))
    return img

def studio_counter():
    """Foreground counter for studio close-ups (top 1440)."""
    s = (f'<rect x="40" y="1404" width="1000" height="44" rx="10" fill="#D6B58C" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="60" y="1448" width="960" height="520" fill="#B98A5E" stroke="{OL}" stroke-width="5"/>')
    for k in range(3):
        s += f'<rect x="{90+k*315}" y="1480" width="290" height="440" rx="12" fill="#AA7C52" stroke="#946B45" stroke-width="4"/>'
    # laptop + camera + album
    s += (f'<path d="M640,1404 L690,1300 L900,1300 L870,1404 Z" fill="#3A3F48" stroke="{OL}" stroke-width="4"/><path d="M700,1312 L888,1312 L862,1396 L652,1396 Z" fill="#8FD3FF"/>'
          f'<rect x="150" y="1330" width="150" height="80" rx="14" fill="#2B2B2E" stroke="{OL}" stroke-width="4"/><circle cx="225" cy="1370" r="30" fill="#55595F" stroke="{OL}" stroke-width="4"/><circle cx="225" cy="1370" r="14" fill="#8FD3FF"/>'
          f'<rect x="360" y="1360" width="170" height="44" rx="6" fill="#8E2F3F" stroke="{OL}" stroke-width="4"/><path d="M380,1382 H510" stroke="#E8C77A" stroke-width="4"/>')
    return svg(s)

# ---------------------------------------------------------------- wedding venue
def wedding(mode="night", busy=1.0):
    """Wedding venue: mandap with marigold garlands, fairy lights, chairs. Floor from 1300."""
    night = mode in ("night", "evening")
    top = "#2B1D3F" if night else "#F9E7D2"
    s = f'<defs>{grad("vw", top, "#5A2A3E" if night else "#F3D2B8")}</defs><rect width="1080" height="1300" fill="url(#vw)"/>'
    # tent drapes
    for k in range(7):
        x = k * 180 - 40
        c = ["#F4E3C3", "#E8B04A"][k % 2]
        s += f'<path d="M{x},0 Q{x+90},140 {x+180},0 Z" fill="{c}" stroke="{OL}" stroke-width="3" opacity="0.95"/>'
    # fairy lights strings
    rng = random.Random(5)
    for r in range(4):
        y = 170 + r * 70
        s += f'<path d="M0,{y} Q540,{y+60} 1080,{y}" stroke="#5A4A3E" stroke-width="2" fill="none" opacity="0.7"/>'
        for k in range(22):
            t = k / 21; x = t * 1080; yy = y + 60 * 4 * t * (1 - t) / 2
            s += f'<circle cx="{x}" cy="{yy+6}" r="12" fill="#FFE38A" opacity="0.25"/><circle cx="{x}" cy="{yy+6}" r="5" fill="#FFE38A"/>'
    # mandap
    s += (f'<rect x="230" y="560" width="620" height="40" rx="6" fill="#C8323A" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M230,560 Q540,430 850,560" fill="#E05A3A" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="250" y="600" width="40" height="700" fill="#F2C230" stroke="{OL}" stroke-width="4"/><rect x="790" y="600" width="40" height="700" fill="#F2C230" stroke="{OL}" stroke-width="4"/>')
    # marigold garlands hanging
    for gx in range(300, 790, 40):
        L = 140 + 40 * math.sin(gx / 60)
        for j in range(int(L // 22)):
            s += f'<circle cx="{gx}" cy="{606+j*22}" r="11" fill="{["#F28C28","#F6C445"][(j+gx//40)%2]}" stroke="#B5651D" stroke-width="2"/>'
    # backdrop flowers behind mandap
    s += f'<rect x="290" y="760" width="500" height="540" fill="#FBE3E8" stroke="{OL}" stroke-width="4"/>'
    for k in range(40):
        x, y = 300 + rng.random() * 480, 770 + rng.random() * 300
        s += f'<circle cx="{x}" cy="{y}" r="{rng.choice([10,12,14])}" fill="{rng.choice(["#F28C28","#F6C445","#E8577A","#FFFFFF"])}"/>'
    # floor + aisle
    s += f'<rect x="0" y="1300" width="1080" height="620" fill="{"#6E3A3E" if night else "#E8CDB0"}"/>'
    s += f'<path d="M420,1300 L660,1300 L860,1920 L220,1920 Z" fill="#C8323A" opacity="0.9"/>'
    for k in range(12):
        s += f'<circle cx="{430+k*20+rng.random()*200}" cy="{1320+rng.random()*560}" r="7" fill="{rng.choice(["#F28C28","#F6C445","#FFFFFF"])}"/>'
    # chairs rows at sides
    for side in (0, 1):
        for r in range(2):
            for c in range(3):
                x = (60 + c * 110) if side == 0 else (760 + c * 110)
                y = 1420 + r * 170
                s += (f'<rect x="{x}" y="{y}" width="80" height="90" rx="10" fill="#F4F1EA" stroke="{OL}" stroke-width="3"/>'
                      f'<rect x="{x-4}" y="{y+70}" width="88" height="22" rx="6" fill="#E8B04A" stroke="{OL}" stroke-width="3"/>')
    img = svg(s)
    if night: img.alpha_composite(Image.new("RGBA", img.size, (255, 120, 60, 18)))
    return img

def plain_bg(c1, c2):
    s = f'<rect width="1080" height="1920" fill="{c1}"/>'
    for x in range(0, 1080, 88):
        s += f'<rect x="{x}" y="0" width="44" height="1920" fill="{c2}"/>'
    return svg(s)
