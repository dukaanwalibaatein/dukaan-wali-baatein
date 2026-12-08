"""Sets for Ep15 (Harish Hardware, Pune): hardware counter, shop front with the Tuesday board, school hall, sports ground.
No brand / app names (owner rule). 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, quad, OL, FONT, W, H

def hw_counter_fg(top=1380, copy=False, cash=True):
    """Glass-top hardware counter: trays of screws/bolts/locks under the glass, cash box, optional work copy (notebook)."""
    s = (f'<rect x="-10" y="{top}" width="{W+20}" height="34" fill="#943F2F" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+34}" width="{W+20}" height="{H-top}" fill="#B5513E" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="20" y="{top+60}" width="{W-40}" height="200" rx="8" fill="#DCEFF4" fill-opacity="0.55" stroke="{OL}" stroke-width="3"/>')
    rng = random.Random(4)
    for k in range(6):
        x = 50 + k * 168
        s += f'<rect x="{x}" y="{top+90}" width="140" height="140" rx="6" fill="#E9E2D6" stroke="{OL}" stroke-width="2"/>'
        for _ in range(14):
            px, py = x + 12 + rng.random() * 116, top + 104 + rng.random() * 112
            kind = k % 3
            if kind == 0: s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="6" fill="#9EA6AD" stroke="{OL}" stroke-width="1"/>'
            elif kind == 1: s += f'<rect x="{px-3:.0f}" y="{py-10:.0f}" width="6" height="20" fill="#C9A35A" stroke="{OL}" stroke-width="1"/>'
            else: s += f'<rect x="{px-9:.0f}" y="{py-8:.0f}" width="18" height="16" rx="3" fill="#E9B44C" stroke="{OL}" stroke-width="1"/>'
    if cash:
        s += (f'<rect x="820" y="{top-70}" width="190" height="72" rx="6" fill="#3E5E58" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="840" y="{top-56}" width="150" height="20" fill="#2E3A36"/>')
    if copy:
        s += (f'<path d="M150,{top-6} L420,{top-6} L440,{top-60} L170,{top-60} Z" fill="#FFF8EC" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M295,{top-6} L305,{top-60}" stroke="{OL}" stroke-width="2"/>'
              + "".join(f'<path d="M{185+i*4},{top-48+i*10} L{280+i*4},{top-48+i*10}" stroke="#9AA3A8" stroke-width="3"/>' for i in range(4))
              + f'<text x="372" y="{top-26}" font-family="{FONT}" font-weight="800" font-size="22" fill="#C8323A" text-anchor="middle" transform="rotate(-8 372 {top-26})">KAAM KI COPY</text>')
    return svg(s)

def shop_front(board=True, mode="day"):
    """Harish Hardware facade on a Pune market street: shutter open, hanging buckets and pipes, the Tuesday board."""
    sky = "#CFE6F2" if mode == "day" else "#2A2E50"
    s = f'<rect width="{W}" height="{H}" fill="{sky}"/>'
    # neighbours
    s += (f'<rect x="-20" y="260" width="200" height="1300" fill="#E6D2B0" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="900" y="300" width="200" height="1260" fill="#CFE0D2" stroke="{OL}" stroke-width="3"/>')
    for x in (20, 940):
        for y in (360, 560):
            s += f'<rect x="{x}" y="{y}" width="120" height="120" fill="#A9C8D6" stroke="{OL}" stroke-width="2"/>'
    # main facade
    s += f'<rect x="160" y="200" width="760" height="1360" fill="#E5E9D6" stroke="{OL}" stroke-width="4"/>'
    s += (f'<rect x="200" y="250" width="680" height="130" rx="14" fill="#C8323A" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="338" font-family="{FONT}" font-weight="800" font-size="74" fill="#FFF8EC" text-anchor="middle">HARISH HARDWARE</text>')
    # awning
    for k in range(10):
        s += f'<path d="M{160+k*76},420 L{236+k*76},420 L{226+k*76},490 L{170+k*76},490 Z" fill="{["#3E7A72", "#FFF3DA"][k % 2]}" stroke="{OL}" stroke-width="2"/>'
    # open shop interior (dark) with stock
    s += f'<rect x="200" y="500" width="680" height="980" fill="#6E5A48" stroke="{OL}" stroke-width="4"/>'
    for r in range(4):
        s += f'<rect x="220" y="{650+r*200}" width="640" height="12" fill="#943F2F"/>'
        for c in range(10):
            col = ["#C8323A", "#2E6FB5", "#E9B44C", "#9EA6AD", "#2E8B57"][(r + c) % 5]
            s += f'<rect x="{232+c*62}" y="{572+r*200}" width="50" height="78" rx="4" fill="{col}" stroke="{OL}" stroke-width="2"/>'
    # rolled-up shutter
    s += f'<rect x="200" y="492" width="680" height="26" fill="#9EA6AD" stroke="{OL}" stroke-width="3"/>'
    # hanging buckets + pipe bundle outside
    for x in (230, 310):
        s += (f'<path d="M{x},520 V600" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x-34},600 L{x+34},600 L{x+26},670 L{x-26},670 Z" fill="{"#2E6FB5" if x == 230 else "#E9B44C"}" stroke="{OL}" stroke-width="3"/>')
    for i in range(5):
        s += f'<rect x="{830+i*14}" y="900" width="12" height="600" fill="{["#F4F1EA", "#9EA6AD"][i % 2]}" stroke="{OL}" stroke-width="2"/>'
    if board:
        s += (f'<rect x="250" y="1140" width="420" height="300" rx="16" fill="#FFF8EC" stroke="#2E8B57" stroke-width="10" transform="rotate(-2 460 1290)"/>'
              f'<text x="460" y="1230" font-family="{FONT}" font-weight="800" font-size="62" fill="#C8323A" text-anchor="middle" transform="rotate(-2 460 1290)">HAR TUESDAY</text>'
              f'<text x="460" y="1300" font-family="{FONT}" font-weight="700" font-size="40" fill="#3A2C24" text-anchor="middle" transform="rotate(-2 460 1290)">Sonu bhaiya</text>'
              f'<text x="460" y="1356" font-family="{FONT}" font-weight="700" font-size="40" fill="#3A2C24" text-anchor="middle" transform="rotate(-2 460 1290)">aapki seva mein</text>'
              f'<path d="M440,1400 L480,1400 L470,1560 L450,1560 Z" fill="#8E5F3C" stroke="{OL}" stroke-width="2"/>')
    # pavement
    s += f'<rect x="0" y="1560" width="{W}" height="{H-1560}" fill="#C9BFAE"/>'
    for k in range(9):
        s += f'<path d="M{k*130},1560 L{k*130-90},{H}" stroke="#A89C88" stroke-width="3"/>'
    s += f'<path d="M0,1700 H{W}" stroke="#A89C88" stroke-width="3"/>'
    return svg(s)

def school_hall(empty=True, mode="evening"):
    """School annual-function hall: stage with curtains + banner, rows of plastic chairs (empty after the show)."""
    s = f'<rect width="{W}" height="{H}" fill="#E7DCC8"/>'
    # back wall + stage
    s += (f'<rect x="0" y="0" width="{W}" height="1000" fill="#E9DFCB"/>'
          f'<rect x="80" y="260" width="920" height="560" fill="#2A2440" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="60" y="820" width="960" height="70" fill="#8E5F3C" stroke="{OL}" stroke-width="4"/>')
    for side in (0, 1):
        x0 = 80 if side == 0 else 760
        s += f'<rect x="{x0}" y="260" width="240" height="560" fill="#B5263A" stroke="{OL}" stroke-width="3"/>'
        for k in range(6):
            s += f'<path d="M{x0+20+k*40},270 Q{x0+30+k*40},540 {x0+20+k*40},810" stroke="#8E1F2E" stroke-width="5" fill="none"/>'
    s += (f'<rect x="80" y="230" width="920" height="70" fill="#8E1F2E" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="260" y="330" width="560" height="110" rx="12" fill="#FFF8EC" stroke="#E9B44C" stroke-width="8"/>'
          f'<text x="540" y="402" font-family="{FONT}" font-weight="800" font-size="56" fill="#2E6FB5" text-anchor="middle">ANNUAL DAY</text>')
    # balloons + bunting
    for k in range(12):
        x = 60 + k * 86
        s += f'<path d="M{x},120 L{x+40},120 L{x+20},170 Z" fill="{["#E25D5D", "#F2C14E", "#3E86B8", "#2E8B57"][k % 4]}" stroke="{OL}" stroke-width="2"/>'
    s += f'<path d="M0,120 Q540,150 {W},120" stroke="{OL}" stroke-width="2" fill="none"/>'
    # floor in perspective
    s += f'<rect x="0" y="890" width="{W}" height="{H-890}" fill="#CDB99D"/>'
    for k in range(1, 9):
        y = 890 + (H - 890) * (k / 9) ** 1.5
        s += f'<path d="M0,{y:.0f} H{W}" stroke="#B9A487" stroke-width="3"/>'
    # chair rows
    for row in range(4):
        y = 1000 + row * 230; sc = 0.7 + row * 0.18
        for c in range(7):
            x = 540 + (c - 3) * 150 * sc
            col = "#3E86B8" if (c + row) % 2 else "#E25D5D"
            s += (f'<rect x="{x-40*sc:.0f}" y="{y-80*sc:.0f}" width="{80*sc:.0f}" height="{70*sc:.0f}" rx="{8*sc:.0f}" fill="{col}" stroke="{OL}" stroke-width="2.5"/>'
                  f'<rect x="{x-44*sc:.0f}" y="{y-10*sc:.0f}" width="{88*sc:.0f}" height="{20*sc:.0f}" rx="{5*sc:.0f}" fill="{col}" stroke="{OL}" stroke-width="2.5"/>'
                  f'<path d="M{x-36*sc:.0f},{y+10*sc:.0f} L{x-40*sc:.0f},{y+70*sc:.0f} M{x+36*sc:.0f},{y+10*sc:.0f} L{x+40*sc:.0f},{y+70*sc:.0f}" stroke="#4A4442" stroke-width="{5*sc:.1f}"/>')
    # dropped confetti (show is over)
    rng = random.Random(2)
    for _ in range(60):
        s += f'<rect x="{rng.randint(0, W)}" y="{rng.randint(900, H)}" width="10" height="6" fill="{rng.choice(["#E25D5D", "#F2C14E", "#3E86B8", "#2E8B57"])}" transform="rotate({rng.randint(0, 90)} 0 0)" opacity="0.8"/>'
    img = svg(s)
    img.alpha_composite(Image.new("RGBA", img.size, (40, 30, 60, 40)))
    return img

def sports_ground():
    """School sports day: running track lanes in perspective, finish tape, house flags, parents' stand."""
    s = ('<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD4F0"/><stop offset="1" stop-color="#E6F4F7"/></linearGradient></defs>'
         f'<rect width="{W}" height="{H}" fill="url(#sk)"/>')
    s += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" opacity="0.85"/>' for cx, cy, r in ((200, 200, 50), (250, 190, 60), (300, 205, 45), (760, 300, 44), (810, 290, 54)))
    # school building far
    s += f'<rect x="120" y="520" width="840" height="240" fill="#F2D7A8" stroke="{OL}" stroke-width="3"/>'
    for k in range(8):
        s += f'<rect x="{150+k*100}" y="560" width="60" height="70" fill="#A9C8D6" stroke="{OL}" stroke-width="2"/><rect x="{150+k*100}" y="660" width="60" height="70" fill="#A9C8D6" stroke="{OL}" stroke-width="2"/>'
    # trees
    for x in (60, 1020, 960):
        s += f'<rect x="{x-10}" y="640" width="20" height="140" fill="#6B4A32"/><circle cx="{x}" cy="620" r="80" fill="#5F9E6E" stroke="{OL}" stroke-width="2"/>'
    # grass + track
    s += f'<rect x="0" y="760" width="{W}" height="{H-760}" fill="#8DC07A"/>'
    s += f'<path d="M-200,{H} L380,860 L700,860 L1280,{H} Z" fill="#D9774B" stroke="{OL}" stroke-width="3"/>'
    for k in range(1, 6):
        xb = 380 + k * 64; xf = -200 + k * 296
        s += f'<path d="M{xb},860 L{xf},{H}" stroke="#FFFFFF" stroke-width="4"/>'
    # finish tape + posts
    s += (f'<rect x="300" y="900" width="10" height="160" fill="#4A4442"/><rect x="772" y="900" width="10" height="160" fill="#4A4442"/>'
          f'<path d="M305,940 Q540,960 777,940" stroke="#E25D5D" stroke-width="8" fill="none"/>')
    # house flags
    for k in range(9):
        x = 40 + k * 125
        s += (f'<rect x="{x}" y="420" width="6" height="140" fill="#4A4442"/>'
              f'<path d="M{x+6},420 L{x+70},440 L{x+6},460 Z" fill="{["#E25D5D", "#F2C14E", "#3E86B8", "#2E8B57"][k % 4]}" stroke="{OL}" stroke-width="2"/>')
    # banner
    s += (f'<rect x="250" y="330" width="580" height="80" rx="12" fill="#FFF8EC" stroke="#2E6FB5" stroke-width="6"/>'
          f'<text x="540" y="385" font-family="{FONT}" font-weight="800" font-size="46" fill="#2E6FB5" text-anchor="middle">SPORTS DAY</text>')
    return svg(s)
