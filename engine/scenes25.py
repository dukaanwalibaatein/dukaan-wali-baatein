"""Extra sets and props for Ep25–34 (drawn in the same soft DukaanDidi style). 1080x1920."""
import random, math
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

def layer(s):
    img = Image.new("RGBA", (W, H)); img.alpha_composite(svg(s)); return img

def over(base, s):
    img = base.copy(); img.alpha_composite(svg(s)); return img

def counter(top=1460, col="#8A5A3A", lip="#A8744E"):
    return layer(f'<rect x="-10" y="{top}" width="1100" height="{1920-top}" fill="{col}" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="-10" y="{top}" width="1100" height="30" fill="{lip}" stroke="{OL}" stroke-width="5"/>')

def car(x, y, col="#C8323A", s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M0,120 L20,60 Q40,10 120,10 L300,10 Q360,10 390,60 L430,70 Q470,80 470,120 L470,150 L0,150 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M60,62 L90,24 L200,24 L200,62 Z M220,62 L220,24 L310,24 Q340,24 360,62 Z" fill="#CFE6F2" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="100" cy="150" r="42" fill="#2B2B2E" stroke="{OL}" stroke-width="5"/><circle cx="100" cy="150" r="16" fill="#C9C9C9"/>'
            f'<circle cx="380" cy="150" r="42" fill="#2B2B2E" stroke="{OL}" stroke-width="5"/><circle cx="380" cy="150" r="16" fill="#C9C9C9"/></g>')

def plants_row(y=1380, n=7, seed=3, x0=40, dx=150, scale=1.0):
    rng = random.Random(seed); s = ""
    for k in range(n):
        x = x0 + k * dx; h = rng.randint(90, 170) * scale
        pc = rng.choice(["#C46A55", "#D9774B", "#8E5F3C", "#E9B44C"])
        s += (f'<path d="M{x},{y} L{x+90*scale},{y} L{x+78*scale},{y+80*scale} L{x+12*scale},{y+80*scale} Z" fill="{pc}" stroke="{OL}" stroke-width="4"/>')
        for j in range(5):
            a = -math.pi / 2 + (j - 2) * 0.45
            lx = x + 45 * scale + math.cos(a) * h * 0.6; ly = y + math.sin(a) * h
            s += f'<path d="M{x+45*scale},{y} Q{x+45*scale+(lx-x-45*scale)*0.3},{y-h*0.6} {lx:.0f},{ly:.0f} Q{x+45*scale+(lx-x-45*scale)*0.7},{y-h*0.3} {x+45*scale},{y}" fill="{rng.choice(["#3E8E5A", "#5FAE6E", "#2E7A4E"])}" stroke="{OL}" stroke-width="3"/>'
        if rng.random() < 0.4: s += f'<circle cx="{x+45*scale}" cy="{y-h*0.9}" r="{14*scale}" fill="{rng.choice(["#F49AC1", "#FFD54A", "#E9862E"])}" stroke="{OL}" stroke-width="3"/>'
    return s

def dry_plant(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0,0 L90,0 L78,80 L12,80 Z" fill="#C46A55" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M45,0 Q30,-60 10,-80 M45,0 Q60,-50 85,-60 M45,0 Q45,-70 40,-110" stroke="#8E6B3E" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="10" cy="-82" rx="16" ry="8" fill="#B89A62" stroke="{OL}" stroke-width="2"/><ellipse cx="86" cy="-62" rx="16" ry="8" fill="#B89A62" stroke="{OL}" stroke-width="2"/></g>')

def salon(mode="day"):
    img = W2.room("RAVI SALON", "#1F6E8C", "frames", seed=28, mode=mode, back_items="none", theme="sky", floor="checker", wood="white")
    s = ""
    for k, x in enumerate((250, 540, 830)):
        s += (f'<rect x="{x-110}" y="560" width="220" height="300" rx="110" fill="#CFE6F2" stroke="#C9BFAF" stroke-width="14"/>'
              f'<path d="M{x-60},620 L{x-20},580 M{x-40},700 L{x+30},630" stroke="#FFFFFF" stroke-width="8" opacity="0.7"/>'
              f'<rect x="{x-120}" y="880" width="240" height="26" rx="8" fill="#E9E2D6" stroke="{OL}" stroke-width="3"/>'
              f'<circle cx="{x-70}" cy="870" r="10" fill="#C8323A"/><rect x="{x+30}" y="846" width="22" height="34" rx="4" fill="#2E8B57"/>')
    s += f'<rect x="60" y="430" width="40" height="160" rx="18" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/><path d="M60,450 L100,490 M60,500 L100,540 M60,550 L100,590" stroke="#C8323A" stroke-width="10"/>'
    img.alpha_composite(svg(s)); return img

def salon_chair(x, y, name=""):
    s = (f'<rect x="{x-110}" y="{y}" width="220" height="40" rx="14" fill="#2B2B2E" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{x-20}" y="{y+40}" width="40" height="120" fill="#9A9A9A" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="{x}" cy="{y+170}" rx="110" ry="22" fill="#6E6E6E" stroke="{OL}" stroke-width="4"/>')
    if name:
        s += (f'<rect x="{x-110}" y="{y+60}" width="220" height="56" rx="12" fill="#FFD54A" stroke="{OL}" stroke-width="3"/>'
              f'<text x="{x}" y="{y+100}" font-family="{FONT}" font-weight="800" font-size="34" fill="#2B2B2E" text-anchor="middle">{name}</text>')
    return s

def wood_chairs(y=1500, n=3, x0=120, dx=330):
    s = ""
    for k in range(n):
        x = x0 + k * dx
        s += (f'<rect x="{x}" y="{y-260}" width="170" height="210" rx="10" fill="#8E5F3C" stroke="{OL}" stroke-width="5"/>'
              f'<path d="M{x+30},{y-230} V{y-80} M{x+85},{y-230} V{y-80} M{x+140},{y-230} V{y-80}" stroke="#6B4226" stroke-width="10"/>'
              f'<rect x="{x-20}" y="{y-60}" width="210" height="40" rx="8" fill="#A8744B" stroke="{OL}" stroke-width="5"/>'
              f'<rect x="{x-10}" y="{y-20}" width="22" height="160" fill="#7A5236" stroke="{OL}" stroke-width="4"/><rect x="{x+158}" y="{y-20}" width="22" height="160" fill="#7A5236" stroke="{OL}" stroke-width="4"/>')
    return s

def ghat(mode="morning"):
    sky = {"morning": ("#F8D9B4", "#FBEBD6"), "evening": ("#F2A65A", "#F7D3A6")}[mode]
    s = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
         f'<rect width="{W}" height="{H}" fill="url(#g)"/><circle cx="820" cy="300" r="90" fill="#FFE7A0" opacity="0.9"/>'
         f'<path d="M0,560 L160,420 L320,520 L520,380 L720,500 L900,400 L1080,480 L1080,700 L0,700 Z" fill="#8FB39A" stroke="{OL}" stroke-width="4"/>'
         f'<rect y="700" width="{W}" height="330" fill="#7FB8C9"/>')
    for k in range(6): s += f'<path d="M{80+k*170},{760+k%3*80} q40,-14 80,0" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.7"/>'
    for k in range(9):
        y = 1030 + k * 100
        s += f'<rect x="0" y="{y}" width="{W}" height="100" fill="{"#D8C6AC" if k%2 else "#CDB99D"}" stroke="{OL}" stroke-width="3"/>'
    if mode == "evening":
        for k in range(14): s += f'<circle cx="{40+k*75}" cy="{760+(k%4)*50}" r="9" fill="#FFD54A"/><circle cx="{40+k*75}" cy="{760+(k%4)*50}" r="22" fill="#FFD54A" opacity="0.25"/>'
    return layer(s)

def mats(y=1640, n=4):
    cols = ["#7A4FA0", "#2E8B57", "#E9862E", "#2E6FB5", "#C8323A"]
    return "".join(f'<rect x="{30+k*265}" y="{y}" width="230" height="90" rx="14" fill="{cols[k%5]}" stroke="{OL}" stroke-width="4"/>' for k in range(n))

def milk_cans(x0=80, y=1320, n=4):
    s = ""
    for k in range(n):
        x = x0 + k * 140
        s += (f'<path d="M{x},{y} L{x+100},{y} L{x+110},{y+160} L{x-10},{y+160} Z" fill="#C9CED6" stroke="{OL}" stroke-width="5"/>'
              f'<rect x="{x+20}" y="{y-40}" width="60" height="44" rx="10" fill="#AEB4BD" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{x},{y+60} H{x+105}" stroke="#8E959E" stroke-width="5"/>')
    return s

def shoe_wall():
    img = W2.room("VIJAY FOOTWEAR", "#C8323A", "boxes", seed=27, back_items="none", theme="peach", floor="terrazzo", wood="walnut")
    s = ""
    for r in range(3):
        for c in range(4):
            x = 300 + c * 125; y = 600 + r * 140
            col = ["#2B2B2E", "#8E5F3C", "#C8323A", "#2E6FB5", "#E9B44C"][(r + c) % 5]
            s += (f'<rect x="{x-50}" y="{y+40}" width="120" height="12" fill="#A8744B"/>'
                  f'<path d="M{x-40},{y+38} Q{x-40},{y} {x},{y} L{x+30},{y+10} Q{x+60},{y+20} {x+60},{y+38} Z" fill="{col}" stroke="{OL}" stroke-width="3"/>')
    img.alpha_composite(svg(s)); return img

def sale_board(text="AADHE DAAM!", sub="SALE SALE SALE", x=540, y=300, rot=-4):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-330}" y="{y-90}" width="660" height="180" rx="20" fill="#C8323A" stroke="{OL}" stroke-width="6"/>'
            f'<text x="{x}" y="{y+5}" font-family="{FONT}" font-weight="800" font-size="84" fill="#FFFFFF" text-anchor="middle">{text}</text>'
            f'<text x="{x}" y="{y+66}" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFD54A" text-anchor="middle">{sub}</text></g>')

def notebooks(y=1350):
    s = ""
    cols = ["#2E6FB5", "#C8323A", "#2E8B57", "#E9B44C", "#7A4FA0", "#1F7A6E"]
    for k in range(12):
        x = 40 + k * 85
        s += f'<rect x="{x}" y="{y-(k%3)*12}" width="70" height="100" rx="6" fill="{cols[k%6]}" stroke="{OL}" stroke-width="3"/><rect x="{x+10}" y="{y+20-(k%3)*12}" width="50" height="16" fill="#FFFFFF"/>'
    return s

def dhaba_front(mode="day", stars_txt=""):
    img = W2.facade("GURPREET DA DHABA", "#E9862E", "Makki di roti • Sarson da saag", seed=29, mode=mode,
                    left_neighbor=("PETROL", "#2E6FB5"), right_neighbor=("CHAI", "#7FB8B0"))
    img.alpha_composite(svg(f'<rect x="0" y="1520" width="{W}" height="400" fill="#5E5A58"/><path d="M0,1720 H{W}" stroke="#F2F2F2" stroke-width="12" stroke-dasharray="80 60"/>'))
    return img

def cycle(x, y, s=1.0, col="#C8323A"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{OL}" stroke-width="8">'
            f'<circle cx="0" cy="0" r="90" stroke="#2B2B2E" stroke-width="14"/><circle cx="260" cy="0" r="90" stroke="#2B2B2E" stroke-width="14"/>'
            f'<path d="M0,0 L90,-110 L210,-110 L260,0 M90,-110 L130,0 L210,-110 M130,0 L0,0" stroke="{col}" stroke-width="16" stroke-linejoin="round"/>'
            f'<path d="M70,-140 H120 M200,-110 L190,-160 H240" stroke="#2B2B2E" stroke-width="12" stroke-linecap="round"/></g>')

def xmas(y=120):
    s = f'<path d="M0,{y} Q270,{y+90} 540,{y} Q810,{y+90} 1080,{y}" stroke="#2E7A4E" stroke-width="16" fill="none"/>'
    for k in range(13):
        x = 40 + k * 85; yy = y + 30 * math.sin(k / 12 * math.pi * 2) + 30
        s += f'<circle cx="{x}" cy="{yy:.0f}" r="13" fill="{["#C8323A", "#FFD54A", "#2E6FB5"][k % 3]}" stroke="{OL}" stroke-width="2"/>'
    s += f'<path d="M540,{y+120} l22,46 l50,6 l-38,34 l10,50 l-44,-24 l-44,24 l10,-50 l-38,-34 l50,-6 Z" fill="#FFD54A" stroke="{OL}" stroke-width="4"/>'
    return s

def flower_plant(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0,0 L110,0 L95,95 L15,95 Z" fill="#E9862E" stroke="{OL}" stroke-width="4"/>'
            + "".join(f'<path d="M55,0 Q{55+dx*0.4},{-60} {55+dx},{-110+abs(dx)//3}" stroke="#2E7A4E" stroke-width="7" fill="none"/>'
                      f'<circle cx="{55+dx}" cy="{-110+abs(dx)//3}" r="20" fill="{c}" stroke="{OL}" stroke-width="3"/><circle cx="{55+dx}" cy="{-110+abs(dx)//3}" r="7" fill="#FFD54A"/>'
                      for dx, c in ((-50, "#F49AC1"), (0, "#C8323A"), (50, "#F49AC1")))
            + '</g>')
