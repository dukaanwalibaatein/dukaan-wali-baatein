"""Sets for Ep22 (Pema didi's momo stall, Mall Road, Shimla): evening hill-town street with snow-capped hills,
a momo cart with steamers (1 or 2), a queue, token slips, a menu board (9 items or 3), a notebook card. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

def street(mode="evening"):
    sky = {"evening": ("#F6B98A", "#8E7CC3"), "night": ("#2A2650", "#141230"), "day": ("#BFE3F5", "#E9F5FB")}[mode]
    s = (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[1]}"/><stop offset="1" stop-color="{sky[0]}"/></linearGradient></defs>'
         f'<rect width="{W}" height="{H}" fill="url(#sk)"/>')
    # hills with snow caps
    s += (f'<path d="M-40,760 L180,470 L330,640 L520,400 L720,620 L880,480 L1120,760 Z" fill="#5E6E8C" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M150,510 L180,470 L215,515 L195,505 L180,520 Z M490,440 L520,400 L556,448 L530,436 L516,452 Z M852,515 L880,480 L912,520 L892,510 L878,526 Z" fill="#FFFFFF"/>'
          f'<path d="M-40,860 Q300,720 600,800 Q860,860 1120,760 L1120,1000 L-40,1000 Z" fill="#3E6E5E" stroke="{OL}" stroke-width="4"/>')
    # Mall Road buildings (colonial style) on both sides
    for i, (x, w, h, c) in enumerate(((-20, 300, 560, "#E8D9C0"), (760, 340, 600, "#D9C2A8"))):
        y = 1300 - h
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{OL}" stroke-width="4"/><path d="M{x-20},{y} L{x+w/2},{y-90} L{x+w+20},{y} Z" fill="#B5544A" stroke="{OL}" stroke-width="4"/>'
        for r in range(3):
            for k in range(2):
                wx = x + 50 + k * (w - 140); wy = y + 60 + r * 150
                s += f'<rect x="{wx}" y="{wy}" width="70" height="100" rx="8" fill="{"#FFE8A0" if mode != "day" else "#BFD8E8"}" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#B8B0A6"/>'
    for k in range(7): s += f'<path d="M{k*180-40},1300 L{k*180+60},{H}" stroke="#A39A90" stroke-width="5"/>'
    for k in range(12):   # string lights
        x = 40 + k * 90; y = 1040 + 18 * math.sin(k)
        s += f'<circle cx="{x}" cy="{y:.0f}" r="10" fill="#FFE07A" stroke="{OL}" stroke-width="2"/>'
    s += f'<path d="M0,1030 Q540,1090 1080,1030" stroke="{OL}" stroke-width="3" fill="none"/>'
    img = Image.new("RGBA", (W, H)); img.alpha_composite(svg(s))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (10, 10, 40, 90)))
    return img

def cart_fg(steamers=1, top=1340, menu=9, steam_t=0.0):
    """Momo cart: steel counter, 1 or 2 stacked steamers with steam, menu board on a pole (9 or 3 items)."""
    s = (f'<rect x="120" y="{top}" width="840" height="380" rx="16" fill="#C9CED3" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="120" y="{top}" width="840" height="40" rx="12" fill="#E8ECEF" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="150" y="{top+70}" width="780" height="80" rx="10" fill="#C8323A" stroke="{OL}" stroke-width="4"/>'
         f'<text x="540" y="{top+126}" font-family="{FONT}" font-weight="800" font-size="52" fill="#FFFFFF" text-anchor="middle">PEMA MOMOS</text>'
         f'<circle cx="230" cy="{top+400}" r="60" fill="#3E3A44" stroke="{OL}" stroke-width="5"/><circle cx="850" cy="{top+400}" r="60" fill="#3E3A44" stroke="{OL}" stroke-width="5"/>')
    for k in range(steamers):
        x = 640 + k * 170
        for j in range(3):
            s += f'<ellipse cx="{x}" cy="{top-20-j*50}" rx="76" ry="24" fill="#D9DEE2" stroke="{OL}" stroke-width="4"/><rect x="{x-76}" y="{top-20-j*50}" width="152" height="40" fill="#D9DEE2" stroke="{OL}" stroke-width="4"/>'
        s += f'<ellipse cx="{x}" cy="{top-170}" rx="70" ry="22" fill="#EEF1F3" stroke="{OL}" stroke-width="4"/>'
        for q in range(3):
            ph = steam_t * 1.4 + q * 1.1 + k
            yy = top - 210 - (ph % 1.5) * 120; a = max(0, 1 - (ph % 1.5) / 1.5)
            s += f'<circle cx="{x-30+q*30+10*math.sin(ph*3):.0f}" cy="{yy:.0f}" r="{22+(ph%1.5)*14:.0f}" fill="#FFFFFF" opacity="{0.7*a:.2f}"/>'
    # menu board
    items = ["Veg", "Paneer", "Jhol", "Chicken", "Tandoori", "Kurkure", "Cheese", "Corn", "Chocolate"] if menu == 9 else ["Veg", "Paneer", "Jhol"]
    bh = 90 + len(items) * (40 if menu == 9 else 70)
    s += (f'<rect x="60" y="{top-60-bh}" width="320" height="{bh}" rx="12" fill="#2B3A2E" stroke="{OL}" stroke-width="5"/>'
          f'<text x="220" y="{top-60-bh+58}" font-family="{FONT}" font-weight="800" font-size="44" fill="#FFE07A" text-anchor="middle">MENU</text>')
    for i, it in enumerate(items):
        fs = 34 if menu == 9 else 56
        s += f'<text x="220" y="{top-60-bh+110+i*(40 if menu == 9 else 70)}" font-family="{FONT}" font-weight="700" font-size="{fs}" fill="#FFFFFF" text-anchor="middle">{it}</text>'
    s += f'<rect x="210" y="{top-60}" width="20" height="60" fill="#5A3E2B"/>'
    return svg(s)

def token(n, w=240, h=150):
    s = (f'<rect x="8" y="8" width="{w-16}" height="{h-16}" rx="16" fill="#FFE07A" stroke="{OL}" stroke-width="5"/>'
         f'<text x="{w/2}" y="52" font-family="{FONT}" font-weight="800" font-size="30" fill="#5A3E2B" text-anchor="middle">TOKEN</text>'
         f'<text x="{w/2}" y="122" font-family="{FONT}" font-weight="800" font-size="70" fill="#C8323A" text-anchor="middle">{n}</text>')
    return W2.svg(s, w, h)

def notebook(w=560, h=440):
    rows = [("Veg", 48, True), ("Paneer", 36, True), ("Jhol", 30, True), ("Chicken", 4, False), ("Cheese", 2, False), ("Chocolate", 1, False)]
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="10" fill="#FFFDF6" stroke="{OL}" stroke-width="5"/>'
         f'<text x="{w/2}" y="64" font-family="{FONT}" font-weight="800" font-size="36" fill="#2B3A2E" text-anchor="middle">AAJ KITNE BIKE?</text>')
    for i, (nm, n, ok) in enumerate(rows):
        y = 120 + i * 50
        s += (f'<text x="40" y="{y}" font-family="{FONT}" font-weight="700" font-size="32" fill="#3A2C24">{nm}</text>'
              f'<rect x="230" y="{y-26}" width="{n*5}" height="28" rx="6" fill="{"#2E8B57" if ok else "#E25D5D"}"/>'
              f'<text x="{240+n*5}" y="{y}" font-family="{FONT}" font-weight="800" font-size="28" fill="#3A2C24">{n}</text>')
    return W2.svg(s, w, h)

def queue_fg(t, n=6, leaving=0.0, seed=5, y=1920):
    """Back-view silhouettes of a queue in winter caps; the last `leaving` fraction walk off to the left."""
    rng = random.Random(seed); s = ""
    for i in range(n):
        x = 100 + i * 170 + rng.uniform(-20, 20)
        if i >= n - int(n * leaving + 0.5): x -= (t * 260) % 900
        col = ["#3E4A5E", "#5A3E4E", "#2E5E58", "#6E4A2E"][i % 4]; cap = ["#C8323A", "#2E6FB5", "#F2C14E", "#2E8B57"][i % 4]
        hy = y - 420 - (i % 2) * 30
        s += (f'<path d="M{x-120},{y} Q{x-120},{hy+100} {x},{hy+90} Q{x+120},{hy+100} {x+120},{y} Z" fill="{col}"/>'
              f'<circle cx="{x}" cy="{hy}" r="62" fill="#2A211C"/><path d="M{x-62},{hy-10} Q{x},{hy-110} {x+62},{hy-10} Z" fill="{cap}"/>')
    return svg(s)
