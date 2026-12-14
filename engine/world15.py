"""Sets for Ep23 (Nitin's pet shop, Ludhiana): pet shop interior with food bags and toys, closed shutter at night
in the rain, a dog (Bruno), register card with pets' names, monthly plan calendar. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

def shop(mode="day"):
    img = W2.room("NITIN PET SHOP", "#1F7A6E", "boxes", seed=23, mode=mode, back_items="frames", theme="mint", floor="tiles", wood="oak")
    s = ""
    # pet food bags along the bottom of both side shelves + a bone sign
    cols = ["#E9A23B", "#2E8B57", "#C8323A", "#2E6FB5"]
    for k in range(6):
        x = 120 + k * 150
        s += (f'<path d="M{x},1300 L{x+110},1300 L{x+120},1180 Q{x+55},1160 {x-10},1180 Z" fill="{cols[k%4]}" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="{x+55}" cy="{1245}" r="22" fill="#FFFFFF" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x+43},{1245} h24 M{x+55},{1233} v24" stroke="{OL}" stroke-width="0"/>')
    s += (f'<g transform="translate(830 300) rotate(-10)"><rect x="-90" y="-28" width="180" height="56" rx="28" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/>'
          f'<circle cx="-90" cy="-22" r="24" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/><circle cx="-90" cy="22" r="24" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/>'
          f'<circle cx="90" cy="-22" r="24" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/><circle cx="90" cy="22" r="24" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/></g>')
    img.alpha_composite(svg(s))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 56, 110)))
    return img

def shutter_night(t=0.0):
    s = f'<rect width="{W}" height="{H}" fill="#1E2236"/>'
    s += f'<rect x="120" y="300" width="840" height="1100" fill="#5E6670" stroke="{OL}" stroke-width="6"/>'
    for k in range(26): s += f'<rect x="120" y="{300+k*42}" width="840" height="34" fill="#6E7780" stroke="#4A5058" stroke-width="3"/>'
    s += (f'<rect x="160" y="200" width="760" height="110" rx="12" fill="#1F7A6E" stroke="{OL}" stroke-width="5"/>'
          f'<text x="540" y="276" font-family="{FONT}" font-weight="800" font-size="64" fill="#FFFFFF" text-anchor="middle">NITIN PET SHOP</text>'
          f'<rect x="480" y="1330" width="120" height="40" rx="8" fill="#B8860B" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="420" y="600" width="240" height="120" rx="10" fill="#FBF7EE" stroke="{OL}" stroke-width="4" transform="rotate(-4 540 660)"/>'
          f'<text x="540" y="680" font-family="{FONT}" font-weight="800" font-size="64" fill="#C8323A" text-anchor="middle" transform="rotate(-4 540 660)">BAND</text>'
          f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#2E3440"/>')
    rng = random.Random(7)
    for k in range(70):   # rain
        x = rng.uniform(0, W); y = (rng.uniform(0, H) + t * 1400) % H
        s += f'<path d="M{x:.0f},{y:.0f} l-10,40" stroke="#9FB8D8" stroke-width="3" opacity="0.7"/>'
    img = Image.new("RGBA", (W, H)); img.alpha_composite(svg(s)); return img

def dog(scale=1.0, mood="happy", t=0.0):
    """Bruno: a golden dog sitting, side-ish view. Returns an RGBA image ~ (420x420)*scale."""
    wag = 14 * math.sin(t * 9) if mood == "happy" else 4 * math.sin(t * 2)
    ear = -6 if mood == "sad" else 0
    s = (f'<path d="M300,300 Q{360+wag},{230} {380+wag},{200}" stroke="#C98A3E" stroke-width="26" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="230" cy="300" rx="120" ry="90" fill="#E0A85A" stroke="{OL}" stroke-width="6"/>'
         f'<rect x="140" y="320" width="44" height="80" rx="20" fill="#E0A85A" stroke="{OL}" stroke-width="5"/><rect x="250" y="320" width="44" height="80" rx="20" fill="#E0A85A" stroke="{OL}" stroke-width="5"/>'
         f'<ellipse cx="150" cy="170" rx="92" ry="84" fill="#E0A85A" stroke="{OL}" stroke-width="6"/>'
         f'<path d="M80,{120+ear} Q40,{190+ear} 70,{250+ear} Q100,{220+ear} 106,{150+ear} Z" fill="#B87A36" stroke="{OL}" stroke-width="5"/>'
         f'<path d="M214,{120+ear} Q262,{190+ear} 232,{250+ear} Q200,{220+ear} 196,{150+ear} Z" fill="#B87A36" stroke="{OL}" stroke-width="5"/>'
         f'<ellipse cx="150" cy="210" rx="52" ry="38" fill="#F3D6A6" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="150" cy="192" rx="18" ry="13" fill="{OL}"/>')
    if mood == "sad":
        s += f'<path d="M112,160 q12,-8 24,0 M164,160 q12,-8 24,0" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M134,234 q16,-10 32,0" stroke="{OL}" stroke-width="5" fill="none"/>'
    else:
        s += (f'<circle cx="124" cy="156" r="10" fill="{OL}"/><circle cx="176" cy="156" r="10" fill="{OL}"/>'
              f'<path d="M130,226 q20,22 40,0" stroke="{OL}" stroke-width="5" fill="#E25D5D"/>')
    s += f'<rect x="96" y="244" width="110" height="20" rx="10" fill="#C8323A" stroke="{OL}" stroke-width="4"/><circle cx="150" cy="276" r="12" fill="#F2C14E" stroke="{OL}" stroke-width="3"/>'
    im = W2.svg(s, 440, 420)
    return im.resize((int(440 * scale), int(420 * scale)))

def bowl(w=220, h=90):
    return W2.svg(f'<path d="M10,20 L{w-10},20 L{w-30},{h-10} L30,{h-10} Z" fill="#C8323A" stroke="{OL}" stroke-width="5"/><ellipse cx="{w/2}" cy="20" rx="{w/2-10}" ry="14" fill="#7A1F2B" stroke="{OL}" stroke-width="4"/>', w, h)

def register(w=600, h=460):
    rows = [("Bruno", "Kapoor aunty", "30 din"), ("Moti", "Sandhu ji", "25 din"), ("Sheru", "Gill parivaar", "20 din"), ("Coco", "Bedi didi", "30 din")]
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="10" fill="#FFFDF6" stroke="{OL}" stroke-width="5"/>'
         f'<text x="{w/2}" y="66" font-family="{FONT}" font-weight="800" font-size="40" fill="#1F7A6E" text-anchor="middle">GRAHAK REGISTER</text>'
         f'<text x="40" y="120" font-family="{FONT}" font-weight="700" font-size="26" fill="#8A7A6A">Kutta</text><text x="200" y="120" font-family="{FONT}" font-weight="700" font-size="26" fill="#8A7A6A">Grahak</text><text x="450" y="120" font-family="{FONT}" font-weight="700" font-size="26" fill="#8A7A6A">Khaana</text>')
    for i, (a, b, c) in enumerate(rows):
        y = 180 + i * 66
        s += (f'<path d="M30,{y+20} H{w-30}" stroke="#E2D9C8" stroke-width="3"/>'
              f'<text x="40" y="{y}" font-family="{FONT}" font-weight="800" font-size="34" fill="#3A2C24">{a}</text>'
              f'<text x="200" y="{y}" font-family="{FONT}" font-weight="600" font-size="30" fill="#3A2C24">{b}</text>'
              f'<text x="450" y="{y}" font-family="{FONT}" font-weight="700" font-size="30" fill="#C8323A">{c}</text>')
    return W2.svg(s, w, h)

def plan_calendar(ticks=0, w=560, h=440):
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="16" fill="#FFFFFF" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="10" y="10" width="{w-20}" height="90" rx="16" fill="#1F7A6E"/>'
         f'<text x="{w/2}" y="72" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFFFFF" text-anchor="middle">MAHINE KA PLAN</text>')
    for i in range(4):
        x = 50 + i * 120
        s += (f'<rect x="{x}" y="140" width="100" height="100" rx="12" fill="{"#E8F5EC" if i < ticks else "#F3F0EA"}" stroke="{OL}" stroke-width="3"/>'
              f'<text x="{x+50}" y="270" font-family="{FONT}" font-weight="700" font-size="24" fill="#6B5E4E" text-anchor="middle">Mahina {i+1}</text>')
        if i < ticks: s += f'<path d="M{x+22},{190} l20,22 l38,-44" stroke="#2E8B57" stroke-width="12" fill="none" stroke-linecap="round"/>'
    s += f'<text x="{w/2}" y="370" font-family="{FONT}" font-weight="800" font-size="40" fill="#3A2C24" text-anchor="middle">GHAR PE DELIVERY</text>'
    return W2.svg(s, w, h)
