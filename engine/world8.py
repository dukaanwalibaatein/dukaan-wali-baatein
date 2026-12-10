"""Sets for Ep17 (Rekha didi's bakery, Bhopal): cake display counter (many small cakes / one signature cake),
bakery front with a queue, signature-cake close-up, Sunday tasting tray, dustbin of unsold cake. No brand names. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H

CAKES = [("#7A4A2E", "#F4E1C1"), ("#F2A3B5", "#FFFFFF"), ("#F5D76E", "#FFFFFF"), ("#9AD1C8", "#FFFFFF"),
         ("#C9A0DC", "#FFFFFF"), ("#E96D5C", "#FFFFFF"), ("#F4F1EA", "#E59AA8"), ("#5A3624", "#E9B44C")]

def _cake(x, base, w, h, body, cream, tiers=1, walnut=False, label=None):
    s = ""
    for t in range(tiers):
        ww = w * (1 - t * 0.28); hh = h * (0.62 if t else 1)
        y1 = base - t * h * 0.7
        s += (f'<rect x="{x-ww/2:.0f}" y="{y1-hh:.0f}" width="{ww:.0f}" height="{hh:.0f}" rx="{ww*0.08:.0f}" fill="{body}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x-ww/2:.0f},{y1-hh+ww*0.1:.0f} ' + " ".join(f'q{ww/12:.1f},{ww*0.12:.1f} {ww/6:.1f},0' for _ in range(6)) + f' V{y1-hh:.0f} H{x-ww/2:.0f} Z" fill="{cream}" stroke="{OL}" stroke-width="2"/>')
    if walnut:
        top = base - (tiers - 1) * h * 0.7 - h * (0.62 if tiers > 1 else 1)
        for k in range(5):
            px = x - w * 0.3 + k * w * 0.15
            s += f'<ellipse cx="{px:.0f}" cy="{top-6:.0f}" rx="{w*0.05:.0f}" ry="{w*0.035:.0f}" fill="#A8692E" stroke="{OL}" stroke-width="1.5"/>'
        s += f'<path d="M{x-w*0.35:.0f},{top+h*0.3:.0f} q{w*0.1:.0f},{h*0.25:.0f} {w*0.18:.0f},0 q{w*0.1:.0f},{h*0.25:.0f} {w*0.2:.0f},0" stroke="#3E2418" stroke-width="5" fill="none"/>'
    if label:
        s += (f'<rect x="{x-w*0.45:.0f}" y="{base+8:.0f}" width="{w*0.9:.0f}" height="34" rx="6" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/>'
              f'<text x="{x:.0f}" y="{base+32:.0f}" font-family="{FONT}" font-weight="700" font-size="20" fill="#3A2C24" text-anchor="middle">{label}</text>')
    return s

def bakery_counter_fg(top=1380, mode="many"):
    """Glass display counter. mode 'many' = 2 rows of many small different cakes (the 25-flavour problem);
    'one' = the week's single signature cake on a stand + a few basics; 'empty' = sold out."""
    s = (f'<rect x="-10" y="{top}" width="{W+20}" height="30" fill="#5E3E28" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+30}" width="{W+20}" height="{H-top}" fill="#7A5236" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="20" y="{top+50}" width="{W-40}" height="330" rx="10" fill="#EAF4F6" fill-opacity="0.65" stroke="{OL}" stroke-width="3"/>'
         f'<path d="M20,{top+215} H{W-20}" stroke="#B9C0C6" stroke-width="6"/>')
    if mode == "many":
        rng = random.Random(9)
        for row in range(2):
            base = top + 205 + row * 165
            for k in range(8):
                b, c = CAKES[(k + row * 3) % len(CAKES)]
                s += _cake(70 + k * 128, base, 96, 70, b, c)
                s += f'<rect x="{40+k*128}" y="{base+6}" width="60" height="22" rx="4" fill="#FFFFFF" stroke="{OL}" stroke-width="1.5"/>'
    elif mode == "one":
        s += (f'<rect x="420" y="{top+190}" width="240" height="14" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
              f'<rect x="525" y="{top+204}" width="30" height="150" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>')
        s += _cake(540, top + 190, 230, 120, "#5A3624", "#F4E1C1", tiers=2, walnut=True)
        for k, (b, c) in enumerate(((CAKES[2]), (CAKES[1]), (CAKES[3]))):
            x = 150 if k == 0 else (880 if k == 1 else 980)
            s += _cake(x if k != 2 else 260, top + 360, 100, 70, b, c)
        s += (f'<rect x="700" y="{top+250}" width="300" height="90" rx="12" fill="#3E2418" stroke="#E9B44C" stroke-width="5"/>'
              f'<text x="850" y="{top+290}" font-family="{FONT}" font-weight="800" font-size="30" fill="#E9B44C" text-anchor="middle">IS HAFTE KA</text>'
              f'<text x="850" y="{top+326}" font-family="{FONT}" font-weight="800" font-size="30" fill="#FFFFFF" text-anchor="middle">SIGNATURE CAKE</text>')
    return svg(s)

def bakery_front(queue_slots=True):
    """Bakery facade, Bhopal market: striped awning, big window with cakes, name board."""
    s = f'<rect width="{W}" height="{H}" fill="#CFE6F2"/>'
    s += f'<rect x="-20" y="240" width="160" height="1320" fill="#F2D7A8" stroke="{OL}" stroke-width="3"/><rect x="940" y="280" width="160" height="1280" fill="#D7E6CF" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="120" y="180" width="840" height="1380" fill="#FBEFF2" stroke="{OL}" stroke-width="4"/>'
    s += (f'<rect x="170" y="230" width="740" height="140" rx="70" fill="#C2185B" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="326" font-family="{FONT}" font-weight="800" font-size="76" fill="#FFF8EC" text-anchor="middle">REKHA BAKERY</text>')
    for k in range(11):
        s += f'<path d="M{120+k*76},410 L{196+k*76},410 L{188+k*76},500 Q{158+k*76},520 {128+k*76},500 Z" fill="{["#F7D6DE", "#FFFFFF"][k % 2]}" stroke="{OL}" stroke-width="2"/>'
    s += f'<rect x="170" y="540" width="460" height="560" rx="10" fill="#FFE7C2" stroke="{OL}" stroke-width="5"/>'
    for r in range(2):
        s += f'<rect x="190" y="{760+r*220}" width="420" height="12" fill="#B9773B"/>'
        for k in range(3):
            b, c = CAKES[(k + r * 3) % len(CAKES)]
            s += _cake(260 + k * 140, 760 + r * 220, 100, 80, b, c)
    s += f'<rect x="680" y="600" width="210" height="960" fill="#7A5236" stroke="{OL}" stroke-width="4"/><rect x="700" y="630" width="170" height="380" fill="#FFE7C2" stroke="{OL}" stroke-width="3"/><circle cx="860" cy="1100" r="10" fill="#E9B44C"/>'
    s += f'<rect x="0" y="1560" width="{W}" height="{H-1560}" fill="#D9CDBA"/>'
    for k in range(9): s += f'<path d="M{k*130},1560 L{k*130-90},{H}" stroke="#B9AD98" stroke-width="3"/>'
    s += f'<path d="M0,1700 H{W}" stroke="#B9AD98" stroke-width="3"/>'
    return svg(s)

def cake_closeup(label="CHOCOLATE WALNUT"):
    s = (f'<ellipse cx="540" cy="1260" rx="380" ry="60" fill="#C9CED3" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="510" y="1260" width="60" height="260" fill="#C9CED3" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="540" cy="1520" rx="200" ry="34" fill="#B9C0C6" stroke="{OL}" stroke-width="4"/>')
    s += _cake(540, 1250, 560, 280, "#5A3624", "#F4E1C1", tiers=2, walnut=True)
    s += (f'<rect x="330" y="1600" width="420" height="80" rx="16" fill="#3E2418" stroke="#E9B44C" stroke-width="5"/>'
          f'<text x="540" y="1654" font-family="{FONT}" font-weight="800" font-size="40" fill="#E9B44C" text-anchor="middle">{label}</text>')
    return svg(s)

def tasting_tray():
    s = f'<ellipse cx="540" cy="1180" rx="430" ry="150" fill="#C9CED3" stroke="{OL}" stroke-width="5"/><ellipse cx="540" cy="1160" rx="400" ry="130" fill="#E6EBEF"/>'
    for k in range(6):
        x = 300 + (k % 3) * 240; y = 1110 + (k // 3) * 90
        b, c = CAKES[k]
        s += (f'<path d="M{x-60},{y} L{x+50},{y-20} L{x+60},{y+30} L{x-50},{y+50} Z" fill="{b}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x-60},{y} L{x+50},{y-20} L{x+52},{y-6} L{x-58},{y+14} Z" fill="{c}" stroke="{OL}" stroke-width="2"/>'
              f'<rect x="{x-6}" y="{y-70}" width="4" height="60" fill="#8E5F3C"/><rect x="{x-6}" y="{y-92}" width="56" height="26" rx="4" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/>'
              f'<text x="{x+22}" y="{y-73}" font-family="{FONT}" font-weight="800" font-size="20" fill="#C2185B" text-anchor="middle">{"ABCDEF"[k]}</text>')
    # vote box
    s += (f'<rect x="760" y="1330" width="200" height="170" rx="10" fill="#E9B44C" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="800" y="1340" width="120" height="14" rx="6" fill="#3E2418"/>'
          f'<text x="860" y="1440" font-family="{FONT}" font-weight="800" font-size="36" fill="#3E2418" text-anchor="middle">VOTE</text>'
          f'<rect x="830" y="1280" width="70" height="80" fill="#FFFFFF" stroke="{OL}" stroke-width="2" transform="rotate(8 865 1320)"/>')
    return svg(s)

def dustbin(t=0.0):
    s = (f'<path d="M330,1100 L750,1100 L710,1620 L370,1620 Z" fill="#5E6B7A" stroke="{OL}" stroke-width="6"/>'
         f'<path d="M360,1200 H720 M370,1330 H710 M380,1460 H700" stroke="#4A5562" stroke-width="5"/>')
    rng = random.Random(3)
    for k in range(7):
        b, c = CAKES[k % len(CAKES)]
        x = 400 + k * 46 + rng.randint(-10, 10); y = 1080 - (k % 3) * 40
        s += (f'<path d="M{x-50},{y} L{x+40},{y-30} L{x+56},{y+24} L{x-36},{y+50} Z" fill="{b}" stroke="{OL}" stroke-width="3" transform="rotate({rng.randint(-30,30)} {x} {y})"/>')
    s += f'<rect x="300" y="1070" width="480" height="40" rx="10" fill="#4A5562" stroke="{OL}" stroke-width="5" transform="rotate(-12 540 1090)"/>'
    return svg(s)
