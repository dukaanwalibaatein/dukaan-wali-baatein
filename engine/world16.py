"""Sets for Ep24 (Suresh bhai, auto driver, Lucknow): school office, Lucknow street, auto-rickshaw,
savings dabba, fee slip, wallet. 1080x1920."""
import random
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

def office():
    s = (f'<rect width="{W}" height="{H}" fill="#EAF0E4"/><rect y="1380" width="{W}" height="{H-1380}" fill="#C9B79A"/>'
         f'<rect x="80" y="260" width="380" height="260" rx="8" fill="#2F5D4A" stroke="#8A6A44" stroke-width="16"/>'
         f'<text x="270" y="370" font-family="{FONT}" font-weight="700" font-size="44" fill="#FFFFFF" text-anchor="middle">FEES</text>'
         f'<text x="270" y="440" font-family="{FONT}" font-weight="600" font-size="34" fill="#E6F0D8" text-anchor="middle">Antim tareekh: KAL</text>'
         f'<rect x="560" y="200" width="420" height="110" rx="12" fill="#2E4A8C" stroke="{OL}" stroke-width="5"/>'
         f'<text x="770" y="272" font-family="{FONT}" font-weight="800" font-size="50" fill="#FFFFFF" text-anchor="middle">SCHOOL OFFICE</text>'
         f'<rect x="640" y="380" width="300" height="360" rx="10" fill="#B8D4E8" stroke="#8A6A44" stroke-width="14"/>'
         f'<path d="M790,380 V740 M640,560 H940" stroke="#8A6A44" stroke-width="10"/>'
         f'<circle cx="300" cy="700" r="70" fill="#FFFFFF" stroke="{OL}" stroke-width="6"/><path d="M300,700 V650 M300,700 L335,715" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>')
    for k in range(5):
        s += f'<rect x="{90+k*70}" y="860" width="56" height="300" fill="{["#C8323A","#2E6FB5","#E9A23B","#2E8B57","#7A4FA0"][k]}" stroke="{OL}" stroke-width="4"/>'
    s += f'<rect x="70" y="1160" width="420" height="24" fill="#8A6A44" stroke="{OL}" stroke-width="4"/>'
    img = Image.new("RGBA", (W, H)); img.alpha_composite(svg(s)); return img

def desk_fg(top=1440):
    return W2.svg(f'<rect x="-10" y="{top}" width="1100" height="{1920-top}" fill="#8A5A3A" stroke="{OL}" stroke-width="5"/><rect x="-10" y="{top}" width="1100" height="30" fill="#A8744E" stroke="{OL}" stroke-width="5"/>', W, H)

def street(mode="day"):
    sky = {"day": "#F6D9A8", "night": "#232642", "eve": "#F2A65A"}[mode]
    s = f'<rect width="{W}" height="{H}" fill="{sky}"/>'
    # Lucknow skyline: gate arch + domes-free buildings
    s += (f'<rect x="300" y="420" width="480" height="700" fill="#E8B98A" stroke="{OL}" stroke-width="6"/>'
          f'<path d="M420,1120 V760 Q540,620 660,760 V1120 Z" fill="{sky}" stroke="{OL}" stroke-width="6"/>'
          f'<rect x="270" y="380" width="540" height="60" fill="#D9A06E" stroke="{OL}" stroke-width="6"/>')
    rng = random.Random(24)
    for k in range(4):
        x = [0, 120, 800, 920][k]; h = rng.randint(500, 760)
        s += f'<rect x="{x}" y="{1120-h}" width="160" height="{h}" fill="{["#C97B5A","#8FB3C9","#E3C16F","#9BC18A"][k]}" stroke="{OL}" stroke-width="5"/>'
        for r in range(3):
            s += f'<rect x="{x+40}" y="{1120-h+60+r*150}" width="80" height="80" fill="{"#FFE9A8" if mode=="night" else "#FBF3E4"}" stroke="{OL}" stroke-width="4"/>'
    s += f'<rect y="1120" width="{W}" height="{H-1120}" fill="#5E5A58"/><path d="M0,1500 H{W}" stroke="#F2F2F2" stroke-width="12" stroke-dasharray="80 60"/>'
    img = Image.new("RGBA", (W, H)); img.alpha_composite(svg(s))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (10, 10, 40, 70)))
    return img

def auto(scale=1.0, body="#2E8B57", t=0.0):
    """Side-view auto-rickshaw, ~620x460 at scale 1."""
    s = (f'<path d="M60,330 L60,170 Q70,60 220,50 L470,50 Q560,60 580,170 L600,330 Z" fill="{body}" stroke="{OL}" stroke-width="7"/>'
         f'<path d="M40,60 L600,60 L590,30 L60,30 Z" fill="#2B2B2E" stroke="{OL}" stroke-width="5"/>'
         f'<path d="M120,180 L120,110 Q130,90 220,90 L330,90 L330,180 Z" fill="#CFE6F2" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="360" y="90" width="170" height="160" rx="12" fill="#3A3A3E" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="40" y="320" width="580" height="40" rx="12" fill="#F2C14E" stroke="{OL}" stroke-width="5"/>')
    for cx in (150, 500):
        s += (f'<circle cx="{cx}" cy="380" r="62" fill="#2B2B2E" stroke="{OL}" stroke-width="5"/><circle cx="{cx}" cy="380" r="26" fill="#C9C9C9" stroke="{OL}" stroke-width="4"/>')
    im = W2.svg(s, 640, 460)
    return im.resize((int(640 * scale), int(460 * scale)))

def dabba(fill=0.0, w=300, h=300):
    """Steel savings box with coin slot; fill 0..1 shows notes peeking."""
    s = (f'<rect x="30" y="60" width="{w-60}" height="{h-80}" rx="26" fill="#B9C2CC" stroke="{OL}" stroke-width="6"/>'
         f'<rect x="30" y="60" width="{w-60}" height="50" rx="20" fill="#D6DDE4" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{w/2-50}" y="76" width="100" height="16" rx="8" fill="{OL}"/>'
         f'<text x="{w/2}" y="{h/2+50}" font-family="{FONT}" font-weight="800" font-size="56" fill="#2E4A8C" text-anchor="middle">10%</text>')
    n = int(fill * 4)
    for k in range(n):
        s += f'<rect x="{w/2-60+k*10}" y="{40-k*14}" width="110" height="46" rx="6" fill="#8FC79A" stroke="{OL}" stroke-width="4" transform="rotate({-12+k*8} {w/2} 60)"/>'
    return W2.svg(s, w, h)

def fee_slip(w=560, h=360):
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="10" fill="#FFFDF6" stroke="{OL}" stroke-width="5"/>'
         f'<text x="{w/2}" y="74" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E4A8C" text-anchor="middle">FEES SLIP · GUDIYA</text>'
         f'<path d="M40,100 H{w-40}" stroke="#E2D9C8" stroke-width="4"/>'
         f'<text x="{w/2}" y="210" font-family="{FONT}" font-weight="800" font-size="96" fill="#C8323A" text-anchor="middle">₹18,000</text>'
         f'<rect x="{w/2-150}" y="250" width="300" height="64" rx="32" fill="#C8323A"/>'
         f'<text x="{w/2}" y="296" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFFFFF" text-anchor="middle">ANTIM: KAL</text>')
    return W2.svg(s, w, h)

def wallet(w=520, h=300):
    s = (f'<rect x="20" y="40" width="{w-40}" height="{h-60}" rx="24" fill="#6B4226" stroke="{OL}" stroke-width="6"/>'
         f'<rect x="60" y="20" width="160" height="70" rx="6" fill="#C9D9A8" stroke="{OL}" stroke-width="4" transform="rotate(-8 140 55)"/>'
         f'<rect x="200" y="26" width="150" height="66" rx="6" fill="#D8C2A0" stroke="{OL}" stroke-width="4" transform="rotate(6 275 59)"/>'
         f'<text x="{w/2}" y="{h/2+40}" font-family="{FONT}" font-weight="800" font-size="76" fill="#FFE08A" text-anchor="middle">₹1,400</text>')
    return W2.svg(s, w, h)
