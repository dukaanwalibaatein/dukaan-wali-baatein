"""Backgrounds & props for Dukaan Wali Baatein (1080x1920)."""
import cairosvg, io, math, random
from functools import lru_cache
from PIL import Image, ImageFilter, ImageEnhance
OL = "#2B211C"; W, H = 1080, 1920; FONT = "Poppins"

def svg(body, w=W, h=H):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")

FLAGS = ["#2F7FCF", "#F4F1EA", "#E8743B", "#3FA34D", "#F2C230", "#D8423A"]
def bunting(y, x0, x1, n, seed=0):
    s = f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+26} {x1},{y}" stroke="#4A3A30" stroke-width="3" fill="none"/>'
    for i in range(n):
        t = (i + 0.5) / n; x = x0 + (x1 - x0) * t; yy = y + 26 * 4 * t * (1 - t) / 2 * 2
        c = FLAGS[(i + seed) % len(FLAGS)]
        s += f'<path d="M{x-22},{yy} L{x+22},{yy} L{x+19},{yy+52} L{x-19},{yy+52} Z" fill="{c}" stroke="{OL}" stroke-width="3"/>'
    return s

def balcony_floor(y, col_wall="#F3E2C0", win="#9FD0E0"):
    s = f'<rect x="0" y="{y}" width="1080" height="330" fill="{col_wall}"/>'
    for k, x in enumerate([20, 380, 740]):
        s += (f'<rect x="{x}" y="{y+40}" width="320" height="220" fill="{win}" stroke="{OL}" stroke-width="5"/>'
              f'<rect x="{x+20}" y="{y+60}" width="280" height="180" fill="#BFE3EE" opacity="0.6"/>'
              f'<rect x="{x-10}" y="{y+180}" width="340" height="16" fill="#D9C7A4" stroke="{OL}" stroke-width="4"/>')
        for j in range(9):
            s += f'<rect x="{x+j*38}" y="{y+196}" width="8" height="70" fill="#5E5550"/>'
        s += f'<rect x="{x-10}" y="{y+262}" width="340" height="14" fill="#5E5550" stroke="{OL}" stroke-width="3"/>'
        if k != 1:
            s += (f'<rect x="{x+220}" y="{y+110}" width="80" height="50" rx="6" fill="#F4F1EA" stroke="{OL}" stroke-width="4"/>'
                  f'<circle cx="{x+245}" cy="{y+135}" r="15" fill="none" stroke="{OL}" stroke-width="4"/>')
    s += f'<rect x="0" y="{y+300}" width="1080" height="30" fill="#E2CBA0" stroke="{OL}" stroke-width="4"/>'
    return s

def samosa(x, y, s=1.0, col="#E0A646"):
    return (f'<path d="M{x},{y-38*s} L{x+40*s},{y+26*s} Q{x},{y+36*s} {x-40*s},{y+26*s} Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x-12*s},{y} q5,4 10,0 M{x+6*s},{y+12*s} q5,4 10,0" stroke="#B57A2A" stroke-width="3" fill="none"/>')

def shop(x, name, tag, board, wall, shutter=0.0, garland=False, dirty=False):
    """Shop front 520 wide starting at x. Opening y 830..1280."""
    s = f'<rect x="{x}" y="660" width="520" height="760" fill="#E9D3AA" stroke="{OL}" stroke-width="5"/>'
    s += (f'<rect x="{x+30}" y="680" width="460" height="120" rx="12" fill="{board}" stroke="{OL}" stroke-width="6"/>'
          f'<text x="{x+260}" y="752" font-family="{FONT}" font-weight="700" font-size="54" fill="#FFFFFF" text-anchor="middle">{name}</text>'
          f'<text x="{x+260}" y="788" font-family="{FONT}" font-weight="500" font-size="24" fill="#F2E6C8" text-anchor="middle">{tag}</text>')
    # opening
    s += f'<rect x="{x+30}" y="830" width="460" height="430" fill="{wall}" stroke="{OL}" stroke-width="5"/>'
    for r in range(2):
        yy = 870 + r * 120
        s += f'<rect x="{x+50}" y="{yy+78}" width="420" height="14" fill="#8B5E3C" stroke="{OL}" stroke-width="3"/>'
        for j in range(6):
            jc = ["#F2C230", "#D8423A", "#3FA34D", "#E8743B"][(j + r) % 4]
            s += f'<rect x="{x+68+j*68}" y="{yy+18}" width="44" height="60" rx="10" fill="{jc}" stroke="{OL}" stroke-width="3"/>'
    # warm light cone
    s += f'<path d="M{x+200},830 L{x+320},830 L{x+420},1260 L{x+100},1260 Z" fill="#FFF3C4" opacity="0.25"/>'
    if garland:
        for k in range(12):
            cx = x + 40 + k * 40; cy = 838 + 22 * math.sin(k / 11 * math.pi)
            s += f'<circle cx="{cx}" cy="{cy}" r="13" fill="{["#F28C28","#F6C445"][k%2]}" stroke="{OL}" stroke-width="2"/>'
    if shutter > 0:
        hgt = 430 * shutter
        s += f'<rect x="{x+30}" y="830" width="460" height="{hgt}" fill="#9AA3A8" stroke="{OL}" stroke-width="5"/>'
        for k in range(int(hgt // 22)):
            s += f'<path d="M{x+30},{852+k*22} L{x+490},{852+k*22}" stroke="#7E878C" stroke-width="4"/>'
        s += f'<rect x="{x+30}" y="{830+hgt-18}" width="460" height="18" fill="#6E777C" stroke="{OL}" stroke-width="4"/>'
    return s

def counter(x, dirty=False, n=6, price=True):
    s = (f'<rect x="{x+10}" y="1180" width="500" height="34" rx="6" fill="#D9C2A0" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{x+20}" y="1214" width="480" height="206" fill="#A0643A" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{x+44}" y="1238" width="432" height="158" rx="10" fill="#B8774A" stroke="{OL}" stroke-width="4"/>')
    s += (f'<path d="M{x+40},1150 Q{x+150},1240 {x+260},1150 Z" fill="#2E2A28" stroke="{OL}" stroke-width="5"/>'
          f'<ellipse cx="{x+150}" cy="1150" rx="110" ry="18" fill="#C98F2E" stroke="{OL}" stroke-width="4"/>')
    s += f'<ellipse cx="{x+390}" cy="1176" rx="100" ry="16" fill="{"#9AA0A0" if dirty else "#D7DEE4"}" stroke="{OL}" stroke-width="4"/>'
    for i in range(n):
        s += samosa(x + 330 + (i % 3) * 45, 1144 - (i // 3) * 30, 0.72)
    if price:
        s += (f'<g transform="rotate(-4 {x+250} 1320)"><rect x="{x+180}" y="1280" width="140" height="74" rx="10" fill="#FFF6E0" stroke="{OL}" stroke-width="5"/>'
              f'<text x="{x+250}" y="1334" font-family="{FONT}" font-weight="700" font-size="44" fill="#2E7D4F" text-anchor="middle">₹10</text></g>')
    if dirty:
        for k in range(5):
            s += f'<ellipse cx="{x+60+k*90}" cy="{1197}" rx="{18+k%3*6}" ry="6" fill="#6B4A2A" opacity="0.45"/>'
    return s

def plants(x, y):
    return (f'<rect x="{x-34}" y="{y}" width="68" height="70" rx="8" fill="#C8603A" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x-22}" cy="{y-26}" r="34" fill="#4E9A3C" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x+22}" cy="{y-34}" r="38" fill="#5DB04A" stroke="{OL}" stroke-width="4"/>')

def ground(tint=None):
    s = '<rect x="0" y="1420" width="1080" height="500" fill="#E8DCC4"/>'
    for k in range(1, 6):
        s += f'<path d="M0,{1420+k*95} L1080,{1420+k*95}" stroke="#D6C7AA" stroke-width="4"/>'
    s += '<rect x="0" y="1420" width="1080" height="14" fill="#CDBB98"/>'
    return s

def sky(mode):
    return {"day": "#BFE6F2", "evening": "#F7A76C", "morning": "#FFE2B0", "night": "#2D3557"}[mode]

def street(mode="day", shutter=0.0, garland=False, dirty=False):
    s = f'<rect width="1080" height="1920" fill="{sky(mode)}"/>'
    s += balcony_floor(-10) + balcony_floor(320, "#F0DDB8")
    s += bunting(40, 0, 540, 6) + bunting(70, 540, 1080, 6, 3) + bunting(370, 0, 540, 6, 2) + bunting(400, 540, 1080, 6, 5)
    s += shop(10, "PAPPU SAMOSA", "Garma garam · Since 2026", "#1E3F7A", "#F2C79A", shutter, garland, dirty)
    s += shop(550, "MUNNA SAMOSA", "Roz thoda behtar", "#1F6B5C", "#BFE0D8", 0, garland)
    s += ground() + plants(40, 1360) + plants(1040, 1360)
    img = svg(s)
    if mode == "evening":
        ov = Image.new("RGBA", img.size, (255, 120, 60, 55)); img.alpha_composite(ov)
    if mode == "morning":
        ov = Image.new("RGBA", img.size, (255, 230, 170, 40)); img.alpha_composite(ov)
    return img

def street_front(dirty=False):
    return svg(counter(10, dirty) + counter(550))

def closeup_bg(which="munna", mode="day"):
    wall = {"munna": "#BFE0D8", "pappu": "#F2C79A", "sharma": "#BFE0D8"}[which]
    s = f'<rect width="1080" height="1920" fill="{wall}"/>'
    for r in range(4):
        yy = 260 + r * 300
        s += f'<rect x="0" y="{yy+170}" width="1080" height="30" fill="#8B5E3C"/>'
        for j in range(7):
            jc = ["#F2C230", "#D8423A", "#3FA34D", "#E8743B", "#2F7FCF"][(j + r) % 5]
            s += f'<rect x="{30+j*150}" y="{yy+20}" width="100" height="150" rx="22" fill="{jc}"/>'
    for k in range(12):
        s += f'<circle cx="{k*100+40}" cy="120" r="16" fill="#FFE08A"/>'
    img = svg(s).filter(ImageFilter.GaussianBlur(18))
    img = ImageEnhance.Color(img).enhance(0.85)
    if mode == "evening":
        img.alpha_composite(Image.new("RGBA", img.size, (255, 120, 60, 60)))
    return img

def closeup_front():
    return svg('<rect x="-20" y="1420" width="1120" height="48" fill="#D9C2A0" stroke="#2B211C" stroke-width="6"/>'
               '<rect x="-20" y="1468" width="1120" height="480" fill="#A0643A" stroke="#2B211C" stroke-width="6"/>'
               '<rect x="60" y="1510" width="960" height="330" rx="16" fill="#B8774A" stroke="#2B211C" stroke-width="5"/>'
               '<path d="M40,1380 Q190,1500 340,1380 Z" fill="#2E2A28" stroke="#2B211C" stroke-width="6"/><ellipse cx="190" cy="1380" rx="150" ry="24" fill="#C98F2E" stroke="#2B211C" stroke-width="5"/>'
               '<ellipse cx="880" cy="1416" rx="150" ry="24" fill="#D7DEE4" stroke="#2B211C" stroke-width="5"/>'
               + samosa(820, 1372, 1.1) + samosa(890, 1378, 1.1) + samosa(955, 1372, 1.1) + samosa(855, 1330, 1.1) + samosa(920, 1330, 1.1))

# ---------- inserts ----------
def table(col_bg):
    c = {'#BFE0D8': ('#E6EEE7', '#D9E6DC'), '#E9C9A0': ('#F2E3D2', '#EAD6C0'), '#F2C79A': ('#F6E6D4', '#EFD8C0')}.get(col_bg, ('#F2E3D2', '#EAD6C0'))
    return stripes(c[0], c[1], 44, 0, 1180) + '<rect y="1180" width="1080" height="740" fill="#C9A47C"/><rect y="1180" width="1080" height="18" fill="#B08A62"/>'

def plates(t, dirty=False):
    s = table("#BFE0D8" if not dirty else "#E9C9A0")
    for i in range(6):
        y = 1230 - i * 34
        c1, c2 = ("#DDE3E8", "#EEF2F5") if not dirty else ("#A9A497", "#BDB8A9")
        s += f'<ellipse cx="540" cy="{y}" rx="300" ry="70" fill="{c1}" stroke="{OL}" stroke-width="6"/><ellipse cx="540" cy="{y-6}" rx="230" ry="46" fill="{c2}" stroke="#9AA4AC" stroke-width="4"/>'
    if dirty:
        for k in range(6):
            s += f'<ellipse cx="{430+k*40}" cy="{1050+(k%2)*20}" rx="{16+k%3*8}" ry="8" fill="#6B4A2A" opacity="0.6"/>'
        for k in range(3):
            a = t * (3 + k) + k * 2; x = 540 + math.cos(a) * (140 + 30 * k); y = 900 + math.sin(a * 1.4) * 60
            s += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="9" fill="#1E1A18"/><ellipse cx="{x-9}" cy="{y-12}" rx="9" ry="7" fill="#E3ECF0" stroke="{OL}" stroke-width="2"/><ellipse cx="{x+9}" cy="{y-12}" rx="9" ry="7" fill="#E3ECF0" stroke="{OL}" stroke-width="2"/>'
    else:
        s += samosa(480, 1010, 2.4) + samosa(610, 1020, 2.4)
        for k, (x, y) in enumerate([(300, 900), (790, 860), (760, 1150), (330, 1170), (560, 760)]):
            r = 44 * (0.55 + 0.45 * abs(math.sin(t * 4 + k)))
            s += f'<path d="M{x},{y-r} L{x+r*.25},{y-r*.25} L{x+r},{y} L{x+r*.25},{y+r*.25} L{x},{y+r} L{x-r*.25},{y+r*.25} L{x-r},{y} L{x-r*.25},{y-r*.25} Z" fill="#FFFFFF" stroke="#F2C230" stroke-width="4"/>'
    return svg(s)

def chutney(t):
    s = table("#F2C79A")
    s += (f'<path d="M260,1030 Q540,1360 820,1030 Z" fill="#E0E4E8" stroke="{OL}" stroke-width="7"/>'
          f'<ellipse cx="540" cy="1030" rx="280" ry="70" fill="#4E9A3C" stroke="{OL}" stroke-width="7"/><ellipse cx="480" cy="1015" rx="60" ry="14" fill="#7CC45E"/>')
    for x, y, a in [(210, 1250, -20), (850, 1270, 25), (720, 1330, 70)]:
        s += (f'<g transform="rotate({a} {x} {y})"><path d="M{x-90},{y} Q{x},{y-50} {x+90},{y} Q{x},{y+30} {x-90},{y} Z" fill="#D7332B" stroke="{OL}" stroke-width="5"/>'
              f'<path d="M{x+88},{y} q20,-8 30,-30" stroke="#3E7D2A" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    for k in range(3):
        x = 440 + k * 100; off = (t * 120 + k * 40) % 120
        s += f'<path d="M{x},{930-off} q20,-30 0,-60 q-20,-30 0,-60" stroke="#E8743B" stroke-width="9" fill="none" stroke-linecap="round" opacity="{max(0,1-off/120):.2f}"/>'
    return svg(s)

def clock(t):
    bg = stripes("#F7EBD6","#F0E0C6", 44, 0, 1320) + '<circle cx="860" cy="380" r="130" fill="#F8D27A"/><rect y="1300" width="1080" height="620" fill="#C9A47C"/><rect y="1300" width="1080" height="18" fill="#B08A62"/>'
    s = (f'<circle cx="420" cy="740" r="62" fill="#D8423A" stroke="{OL}" stroke-width="7"/><circle cx="660" cy="740" r="62" fill="#D8423A" stroke="{OL}" stroke-width="7"/>'
         f'<path d="M380,1240 L340,1300 M700,1240 L740,1300" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
         f'<circle cx="540" cy="1000" r="270" fill="#FFF6E0" stroke="{OL}" stroke-width="10"/>')
    for k in range(12):
        a = k * math.pi / 6; r1 = 225 if k % 3 else 205
        s += f'<path d="M{540+r1*math.sin(a)},{1000-r1*math.cos(a)} L{540+248*math.sin(a)},{1000-248*math.cos(a)}" stroke="{OL}" stroke-width="{10 if k%3==0 else 6}"/>'
    mm = 45 + (t % 4) * 2; am = math.radians(mm * 6); ah = math.radians((7 + mm / 60) * 30)
    s += (f'<path d="M540,1000 L{540+135*math.sin(ah)},{1000-135*math.cos(ah)}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
          f'<path d="M540,1000 L{540+195*math.sin(am)},{1000-195*math.cos(am)}" stroke="#D8423A" stroke-width="10" stroke-linecap="round"/><circle cx="540" cy="1000" r="16" fill="{OL}"/>')
    return svg(bg + f'<g transform="rotate({2*math.sin(t*30):.2f} 540 1300)">{s}</g>')

def rent_notice(t):
    x_ = max(0.0, min(1.0, (t - 0.2) / 1.2)); amt = int(round(24000 * (1 - (1 - x_) ** 3) / 100) * 100)
    s = stripes("#F3E6D6","#ECDCC8",44,0,1920)
    s += (f'<g transform="rotate(-3 540 900)"><rect x="200" y="560" width="680" height="720" rx="10" fill="#FFFDF5" stroke="{OL}" stroke-width="7"/>'
          f'<circle cx="540" cy="590" r="16" fill="#D8423A" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="700" font-family="{FONT}" font-weight="700" font-size="64" fill="#D8423A" text-anchor="middle">KIRAYA BAAKI</text>'
          f'<path d="M260,740 L820,740" stroke="#D8423A" stroke-width="5"/>'
          f'<text x="540" y="840" font-family="{FONT}" font-weight="500" font-size="44" fill="#2B211C" text-anchor="middle">Dukaan: Pappu Samosa</text>'
          f'<text x="540" y="920" font-family="{FONT}" font-weight="500" font-size="44" fill="#2B211C" text-anchor="middle">Baaki: 3 mahine</text>'
          f'<text x="540" y="1040" font-family="{FONT}" font-weight="800" font-size="96" fill="#D8423A" text-anchor="middle">₹ {amt:,}</text>'
          f'<text x="540" y="1180" font-family="{FONT}" font-weight="500" font-size="36" fill="#7A6A5E" text-anchor="middle">— Makaan Maalik</text></g>')
    return svg(s)

def mirror_icons(t, t0):
    """'Hum sab ke andar ek Pappu' — three pop cards."""
    s = stripes("#EEF1EA","#E3E9E0",44,0,1920)
    for k in range(40):
        random.seed(k); x = random.randint(0, 1080); y = random.randint(0, 1920)
        s += f'<circle cx="{x}" cy="{y}" r="{random.randint(4,10)}" fill="#D9E2D6"/>'
    items = [("GYM", "Somvaar se…", "#2F7FCF", 0.0), ("PADHAI", "Naye saal se…", "#3FA34D", 1.05), ("BUSINESS", "Machine ke baad…", "#E8743B", 2.1)]
    for i, (a, b, col, d) in enumerate(items):
        p = max(0.0, min(1.0, (t - t0 - d) / 0.35)); p = p * p * (3 - 2 * p)
        if p <= 0: continue
        y = 560 + i * 380; sc = 0.6 + 0.4 * p
        s += (f'<g transform="translate(540 {y}) scale({sc:.3f}) rotate({(-3 if i%2 else 3)*(1-p)+(-2 if i%2 else 2)})">'
              f'<rect x="-420" y="-150" width="840" height="300" rx="34" fill="#FFFDF5" stroke="{OL}" stroke-width="7"/>'
              f'<circle cx="-280" cy="0" r="100" fill="{col}" stroke="{OL}" stroke-width="6"/>')
        if a == "GYM":
            s += f'<rect x="-340" y="-12" width="120" height="24" fill="#FFF" stroke="{OL}" stroke-width="4"/><rect x="-350" y="-45" width="26" height="90" rx="6" fill="#2B211C"/><rect x="-236" y="-45" width="26" height="90" rx="6" fill="#2B211C"/>'
        elif a == "PADHAI":
            s += f'<rect x="-340" y="-50" width="120" height="30" fill="#D8423A" stroke="{OL}" stroke-width="4"/><rect x="-330" y="-20" width="110" height="30" fill="#F2C230" stroke="{OL}" stroke-width="4"/><rect x="-345" y="10" width="125" height="30" fill="#2F7FCF" stroke="{OL}" stroke-width="4"/>'
        else:
            s += f'<rect x="-335" y="-45" width="110" height="90" rx="12" fill="#C9D3DB" stroke="{OL}" stroke-width="4"/><rect x="-320" y="-30" width="55" height="38" rx="6" fill="#8FD3FF" stroke="{OL}" stroke-width="3"/><circle cx="-245" cy="-14" r="11" fill="#D8423A"/>'
        s += (f'<text x="-140" y="-20" font-family="{FONT}" font-weight="700" font-size="68" fill="{OL}">{a}</text>'
              f'<text x="-140" y="60" font-family="{FONT}" font-weight="500" font-size="54" fill="#7A6A5E">{b}</text></g>')
    return svg(s)

# ======================= DukaanDidi-style restyle =======================
FONT = "Baloo 2"
OL2 = "#3A2C24"
def stripes(c1, c2, w=44, y0=0, y1=1160):
    s = f'<rect x="0" y="{y0}" width="1080" height="{y1-y0}" fill="{c1}"/>'
    for x in range(0, 1080, w * 2):
        s += f'<rect x="{x}" y="{y0}" width="{w}" height="{y1-y0}" fill="{c2}"/>'
    return s

def floor(y=1160, c="#DCCDB9", line="#CDBDA6"):
    s = f'<rect x="0" y="{y}" width="1080" height="{1920-y}" fill="{c}"/>'
    s += f'<rect x="0" y="{y}" width="1080" height="10" fill="#C7B39A"/>'
    for k in range(-6, 14):
        x0 = k * 110
        s += f'<path d="M{x0},{y+10} L{x0-60},1920" stroke="{line}" stroke-width="3"/>'
    return s

def counter2(x0=110, x1=970, top=1160, bottom=1640, items=True, dirty=False):
    w = x1 - x0
    s = (f'<rect x="{x0-22}" y="{top-34}" width="{w+44}" height="40" rx="8" fill="#D6B58C" stroke="{OL2}" stroke-width="4.5"/>'
         f'<rect x="{x0}" y="{top}" width="{w}" height="{bottom-top}" fill="#C9A47C" stroke="{OL2}" stroke-width="4.5"/>')
    n = 4; pw = (w - 50) / n
    for k in range(n):
        s += f'<rect x="{x0+25+k*pw+8}" y="{top+30}" width="{pw-16}" height="{bottom-top-60}" rx="10" fill="#BE966C" stroke="#A47C55" stroke-width="4"/>'
    if items:
        # kadhai (left) + samosa tray (right)
        s += (f'<path d="M{x0+40},{top-34} Q{x0+170},{top+56} {x0+300},{top-34} Z" fill="#3A3634" stroke="{OL2}" stroke-width="4.5"/>'
              f'<ellipse cx="{x0+170}" cy="{top-34}" rx="130" ry="20" fill="#D4A04A" stroke="{OL2}" stroke-width="4"/>')
        s += f'<ellipse cx="{x1-170}" cy="{top-38}" rx="140" ry="22" fill="{"#A9A497" if dirty else "#DCE2E6"}" stroke="{OL2}" stroke-width="4"/>'
        for i in range(6):
            s += samosa(x1 - 250 + (i % 3) * 78, top - 76 - (i // 3) * 48, 1.05, "#E2A94E")
        if dirty:
            for k in range(4):
                s += f'<ellipse cx="{x0+380+k*70}" cy="{top-30}" rx="{14+k%2*8}" ry="6" fill="#7A5A3A" opacity="0.5"/>'
    return s

def interior(which="munna", mode="day", dirty=False):
    if which == "pappu":
        c1, c2, acc = "#F2E3D2", "#EAD6C0", "#D9653B"
    else:
        c1, c2, acc = "#E6EEE7", "#D9E6DC", "#2F8F80"
    s = stripes(c1, c2) + floor()
    # wall props
    if which == "pappu":
        s += (f'<rect x="740" y="360" width="250" height="190" rx="14" fill="#4A4441" stroke="{OL2}" stroke-width="6"/>'
              f'<text x="865" y="430" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFFFFF" text-anchor="middle">SAMOSA</text>'
              f'<text x="865" y="500" font-family="{FONT}" font-weight="800" font-size="54" fill="#FFC83D" text-anchor="middle">₹10</text>'
              f'<path d="M800,360 L865,300 L930,360" stroke="{OL2}" stroke-width="4" fill="none"/>'
              f'<path d="M190,0 L190,300" stroke="{OL2}" stroke-width="4"/><path d="M150,300 L230,300 L215,350 L165,350 Z" fill="#6B625C" stroke="{OL2}" stroke-width="4"/>'
              f'<circle cx="190" cy="372" r="22" fill="{"#FFE7A3" if mode!="evening" else "#FFD36B"}" stroke="{OL2}" stroke-width="3"/>')
    else:
        s += (f'<rect x="90" y="370" width="270" height="170" rx="12" fill="#FFFFFF" stroke="#8E6B4E" stroke-width="12"/>'
              f'<text x="225" y="440" font-family="{FONT}" font-weight="800" font-size="38" fill="#2F8F80" text-anchor="middle">Roz thoda</text>'
              f'<text x="225" y="490" font-family="{FONT}" font-weight="800" font-size="38" fill="#D9653B" text-anchor="middle">behtar</text>'
              f'<rect x="760" y="520" width="260" height="20" rx="6" fill="#B78A5E" stroke="{OL2}" stroke-width="4"/>')
        for j, col in enumerate(["#F2C230", "#E05A4F", "#5DA271", "#E8743B"]):
            s += f'<rect x="{778+j*60}" y="{450}" width="44" height="70" rx="10" fill="{col}" stroke="{OL2}" stroke-width="3.5"/>'
        s += (f'<rect x="900" y="1020" width="90" height="140" rx="10" fill="#C8603A" stroke="{OL2}" stroke-width="4"/>'
              f'<circle cx="920" cy="990" r="52" fill="#5DA271" stroke="{OL2}" stroke-width="4"/><circle cx="975" cy="975" r="56" fill="#6BB57E" stroke="{OL2}" stroke-width="4"/>')
    img = svg(s)
    if mode == "evening":
        img.alpha_composite(Image.new("RGBA", img.size, (255, 140, 70, 46)))
    if mode == "morning":
        img.alpha_composite(Image.new("RGBA", img.size, (255, 236, 190, 34)))
    return img

def interior_front(dirty=False):
    return svg(counter2(dirty=dirty))

def pastel_table(c1, c2):
    return stripes(c1, c2, 44, 0, 1180) + f'<rect y="1180" width="1080" height="740" fill="#C9A47C"/><rect y="1180" width="1080" height="16" fill="#B08A62"/>'

def street2(mode="day", shutter=0.0, garland=False, dirty=False):
    sk = {"day": "#F4EADB", "evening": "#F6C9A2", "morning": "#FBEFD9"}[mode]
    s = f'<rect width="1080" height="1920" fill="{sk}"/>'
    # simple pastel buildings
    for x, w_, col in ((0, 540, "#EFE0CB"), (540, 540, "#E3EBE3")):
        s += f'<rect x="{x}" y="120" width="{w_}" height="560" fill="{col}" stroke="{OL2}" stroke-width="5"/>'
        for k in range(2):
            wx = x + 80 + k * 230
            s += (f'<rect x="{wx}" y="230" width="150" height="190" rx="70" fill="#CFE3EA" stroke="{OL2}" stroke-width="5"/>'
                  f'<rect x="{wx-14}" y="420" width="178" height="16" rx="4" fill="#D6C2A2" stroke="{OL2}" stroke-width="4"/>')
    s += bunting(110, 0, 540, 5) + bunting(130, 540, 1080, 5, 3)
    for x, name, board, wall in ((20, "PAPPU SAMOSA", "#4A4441", "#F2E3D2"), (560, "MUNNA SAMOSA", "#2F6F66", "#E6EEE7")):
        s += (f'<rect x="{x}" y="680" width="500" height="760" fill="#EDE2D2" stroke="{OL2}" stroke-width="5"/>'
              f'<rect x="{x+30}" y="700" width="440" height="100" rx="50" fill="{board}" stroke="{OL2}" stroke-width="5"/>'
              f'<text x="{x+250}" y="768" font-family="{FONT}" font-weight="800" font-size="56" fill="#FFFFFF" text-anchor="middle">{name}</text>'
              + f'<rect x="{x+30}" y="830" width="440" height="430" fill="{wall}"/>' + "".join(f'<rect x="{x+30+k*88}" y="830" width="44" height="430" fill="#000" opacity="0.035"/>' for k in range(5)) +
              f'<rect x="{x+30}" y="830" width="440" height="430" fill="none" stroke="{OL2}" stroke-width="5"/>')
        if garland:
            for k in range(11):
                cx = x + 50 + k * 40; cy = 838 + 20 * math.sin(k / 10 * math.pi)
                s += f'<circle cx="{cx}" cy="{cy}" r="13" fill="{["#F28C28","#F6C445"][k%2]}" stroke="{OL2}" stroke-width="2"/>'
    if shutter > 0:
        hgt = 430 * shutter; x = 50
        s += f'<rect x="{x}" y="830" width="440" height="{hgt}" fill="#A9B1B5" stroke="{OL2}" stroke-width="5"/>'
        for k in range(int(hgt // 24)):
            s += f'<path d="M{x},{852+k*24} L{x+440},{852+k*24}" stroke="#8E979B" stroke-width="4"/>'
        s += f'<rect x="{x}" y="{830+hgt-18}" width="440" height="18" fill="#7E878C" stroke="{OL2}" stroke-width="4"/>'
    s += floor(1440)
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 130, 60, 40)))
    return img

def street2_front(dirty=False):
    s = ""
    for x in (20, 560):
        s += (f'<rect x="{x+10}" y="1180" width="480" height="30" rx="6" fill="#D6B58C" stroke="{OL2}" stroke-width="4.5"/>'
              f'<rect x="{x+20}" y="1210" width="460" height="230" fill="#C9A47C" stroke="{OL2}" stroke-width="4.5"/>'
              f'<rect x="{x+44}" y="1234" width="190" height="182" rx="8" fill="#BE966C" stroke="#A47C55" stroke-width="4"/>'
              f'<rect x="{x+266}" y="1234" width="190" height="182" rx="8" fill="#BE966C" stroke="#A47C55" stroke-width="4"/>'
              f'<path d="M{x+40},1150 Q{x+140},1230 {x+240},1150 Z" fill="#3A3634" stroke="{OL2}" stroke-width="4.5"/><ellipse cx="{x+140}" cy="1150" rx="100" ry="16" fill="#D4A04A" stroke="{OL2}" stroke-width="4"/>'
              f'<ellipse cx="{x+370}" cy="1176" rx="95" ry="15" fill="{"#A9A497" if (dirty and x==20) else "#DCE2E6"}" stroke="{OL2}" stroke-width="4"/>')
        for i in range(5):
            s += samosa(x + 320 + (i % 3) * 45, 1148 - (i // 3) * 30, 0.7, "#E2A94E")
        s += (f'<rect x="{x+190}" y="1290" width="120" height="60" rx="30" fill="#4A4441"/>'
              f'<text x="{x+250}" y="1334" font-family="{FONT}" font-weight="800" font-size="42" fill="#FFC83D" text-anchor="middle">₹10</text>')
    return svg(s)

# ---------- merged style: richer interiors ----------
def string_lights(y, x0=0, x1=1080, n=14, seed=0):
    s = f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+50} {x1},{y}" stroke="#5A4A3E" stroke-width="3" fill="none"/>'
    for k in range(n):
        t = (k + 0.5) / n; x = x0 + (x1 - x0) * t; yy = y + 50 * 4 * t * (1 - t) / 2 * 2 + 6
        c = ["#FFD36B", "#FFB547", "#FFE9A8"][(k + seed) % 3]
        s += f'<circle cx="{x}" cy="{yy+10}" r="22" fill="{c}" opacity="0.25"/><circle cx="{x}" cy="{yy+10}" r="10" fill="{c}" stroke="#5A4A3E" stroke-width="2"/>'
    return s

def window_view(x, y, w=300, h=260, mode="day"):
    sky = {"day": "#CFE6EE", "evening": "#F6B98A", "morning": "#FCE7C3"}[mode]
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{sky}" stroke="#8E6B4E" stroke-width="14"/>'
         f'<rect x="{x+20}" y="{y+120}" width="110" height="{h-120}" fill="#EBC9A0" stroke="{OL2}" stroke-width="3"/>'
         f'<rect x="{x+150}" y="{y+80}" width="130" height="{h-80}" fill="#B9D7C6" stroke="{OL2}" stroke-width="3"/>'
         f'<rect x="{x+40}" y="{y+150}" width="30" height="40" rx="12" fill="#8FB7C7"/><rect x="{x+185}" y="{y+110}" width="30" height="40" rx="12" fill="#8FB7C7"/>'
         f'<path d="M{x+14},{y+60} Q{x+w/2},{y+90} {x+w-14},{y+60}" stroke="#5A4A3E" stroke-width="2" fill="none"/>')
    for k in range(5):
        fx = x + 40 + k * 55
        s += f'<path d="M{fx-12},{y+70+ (k%2)*4} L{fx+12},{y+70+(k%2)*4} L{fx},{y+96} Z" fill="{["#E05A4F","#F2C230","#2F7FCF","#5DA271","#E8743B"][k]}"/>'
    s += f'<path d="M{x+w/2},{y} L{x+w/2},{y+h}" stroke="#8E6B4E" stroke-width="10"/>'
    return s

def interior2(which="munna", mode="day"):
    if which == "pappu":
        c1, c2 = "#F3E2CF", "#EBD3BB"
    else:
        c1, c2 = "#E5EEE6", "#D6E5DA"
    s = stripes(c1, c2) + floor()
    s += '<rect x="0" y="0" width="1080" height="110" fill="#000" opacity="0.05"/>'
    s += string_lights(70, 0, 1080, 14, 0 if which == "pappu" else 1)
    if which == "pappu":
        s += window_view(80, 300, 300, 270, mode)
        s += (f'<rect x="730" y="330" width="260" height="200" rx="14" fill="#33403A" stroke="#8E6B4E" stroke-width="12"/>'
              f'<text x="860" y="405" font-family="{FONT}" font-weight="800" font-size="40" fill="#F4EFE6" text-anchor="middle">SAMOSA</text>'
              f'<text x="860" y="478" font-family="{FONT}" font-weight="800" font-size="58" fill="#FFC83D" text-anchor="middle">₹10</text>'
              f'<rect x="720" y="640" width="290" height="18" rx="6" fill="#B78A5E" stroke="{OL2}" stroke-width="4"/>')
        for j, col in enumerate(["#E8743B", "#F2C230", "#E05A4F", "#E8743B"]):
            s += f'<rect x="{738+j*68}" y="{572}" width="48" height="68" rx="10" fill="{col}" stroke="{OL2}" stroke-width="3.5" opacity="0.9"/>'
    else:
        s += window_view(700, 300, 300, 270, mode)
        s += (f'<rect x="80" y="330" width="290" height="180" rx="12" fill="#FFFDF7" stroke="#8E6B4E" stroke-width="12"/>'
              f'<text x="225" y="410" font-family="{FONT}" font-weight="800" font-size="42" fill="#2F8F80" text-anchor="middle">Roz thoda</text>'
              f'<text x="225" y="462" font-family="{FONT}" font-weight="800" font-size="42" fill="#D9653B" text-anchor="middle">behtar</text>'
              f'<rect x="70" y="640" width="300" height="18" rx="6" fill="#B78A5E" stroke="{OL2}" stroke-width="4"/>')
        for j, col in enumerate(["#F2C230", "#E05A4F", "#5DA271", "#E8743B"]):
            s += f'<rect x="{88+j*70}" y="{572}" width="48" height="68" rx="10" fill="{col}" stroke="{OL2}" stroke-width="3.5"/>'
        s += (f'<rect x="930" y="1030" width="90" height="130" rx="10" fill="#C8603A" stroke="{OL2}" stroke-width="4"/>'
              f'<circle cx="950" cy="1000" r="52" fill="#5DA271" stroke="{OL2}" stroke-width="4"/><circle cx="1005" cy="985" r="56" fill="#6BB57E" stroke="{OL2}" stroke-width="4"/>')
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 140, 70, 46)))
    if mode == "morning": img.alpha_composite(Image.new("RGBA", img.size, (255, 236, 190, 30)))
    return img

def street3(mode="day", shutter=0.0, garland=False):
    img = street2(mode, shutter, garland)
    ov = svg(string_lights(600, 0, 540, 8) + string_lights(600, 540, 1080, 8, 1)
             + f'<rect x="0" y="1380" width="80" height="60" fill="none"/>'
             + plants(50, 1370) + plants(1030, 1370))
    img.alpha_composite(ov)
    return img
