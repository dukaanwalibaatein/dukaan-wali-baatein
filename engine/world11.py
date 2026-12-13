"""Sets for Ep19 (Rakesh bhai, mobile shop, Kanpur): phone shop interior with an EMI poster, glass display counter
that cracks on impact, bazaar front with a recording crowd (silhouettes), group-chat phone screen, night desk with
calculator and hisaab sheet. No brand names. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

RED = "#E0312B"

def emi_poster(x, y, w, h, mode="old"):
    """old: 'ZERO DOWN PAYMENT / SIRF ₹1,000 MAHINA*' (tiny star). new: full price + EMI total, honest board."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{"#FFD23F" if mode == "old" else "#FFFFFF"}" stroke="{OL}" stroke-width="5"/>'
    if mode == "old":
        s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h*0.3}" rx="14" fill="{RED}"/>'
              f'<text x="{x+w/2}" y="{y+h*0.21}" font-family="{FONT}" font-weight="800" font-size="{h*0.15:.0f}" fill="#FFFFFF" text-anchor="middle">ZERO DOWN PAYMENT</text>'
              f'<text x="{x+w/2}" y="{y+h*0.55}" font-family="{FONT}" font-weight="800" font-size="{h*0.16:.0f}" fill="#1E1A18" text-anchor="middle">SIRF ₹1,000</text>'
              f'<text x="{x+w/2}" y="{y+h*0.76}" font-family="{FONT}" font-weight="800" font-size="{h*0.13:.0f}" fill="#1E1A18" text-anchor="middle">MAHINA*</text>'
              f'<text x="{x+w-16}" y="{y+h-12}" font-family="{FONT}" font-size="{h*0.045:.0f}" fill="#6B5E4E" text-anchor="end">*sharten laagu</text>')
    else:
        s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h*0.24}" rx="14" fill="#2E8B57"/>'
              f'<text x="{x+w/2}" y="{y+h*0.17}" font-family="{FONT}" font-weight="800" font-size="{h*0.12:.0f}" fill="#FFFFFF" text-anchor="middle">SAAF HISAAB</text>'
              f'<text x="{x+30}" y="{y+h*0.43}" font-family="{FONT}" font-weight="700" font-size="{h*0.085:.0f}" fill="#1E1A18">Phone ka daam</text>'
              f'<text x="{x+w-30}" y="{y+h*0.43}" font-family="{FONT}" font-weight="800" font-size="{h*0.1:.0f}" fill="#1E1A18" text-anchor="end">₹20,000</text>'
              f'<text x="{x+30}" y="{y+h*0.62}" font-family="{FONT}" font-weight="700" font-size="{h*0.085:.0f}" fill="#1E1A18">EMI mein kul</text>'
              f'<text x="{x+w-30}" y="{y+h*0.62}" font-family="{FONT}" font-weight="800" font-size="{h*0.1:.0f}" fill="{RED}" text-anchor="end">₹32,000</text>'
              f'<path d="M{x+30},{y+h*0.7} H{x+w-30}" stroke="#C9CED3" stroke-width="4"/>'
              f'<text x="{x+30}" y="{y+h*0.86}" font-family="{FONT}" font-weight="700" font-size="{h*0.085:.0f}" fill="#1E1A18">Bachat card</text>'
              f'<text x="{x+w-30}" y="{y+h*0.86}" font-family="{FONT}" font-weight="800" font-size="{h*0.09:.0f}" fill="#2E8B57" text-anchor="end">BINA BYAAJ</text>')
    return s

def _phone_icon(x, y, w, h, screen):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*0.16:.0f}" fill="#2B2B30" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="{x+w*0.08:.0f}" y="{y+h*0.07:.0f}" width="{w*0.84:.0f}" height="{h*0.84:.0f}" rx="{w*0.1:.0f}" fill="{screen}"/>'
            f'<path d="M{x+w*0.15:.0f},{y+h*0.75:.0f} Q{x+w*0.5:.0f},{y+h*0.35:.0f} {x+w*0.85:.0f},{y+h*0.6:.0f}" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.6"/>')

def shop(mode="day", poster="old"):
    """Mobile shop interior: back wall of phone boxes and displayed phones, EMI poster on the back wall."""
    img = W2.room("RAKESH MOBILES", "#E0312B", "phones", seed=19, mode=mode, back_items="frames", theme="beige", floor="tiles", wood="oak")
    s = ""
    # wall display: phones on stands on the back wall
    rng = random.Random(5)
    scr = ["#7FC8F8", "#F49AC1", "#9BE08F", "#FFD23F", "#B39DDB", "#FF9E7A"]
    for r in range(2):
        for c in range(5):
            x = 300 + c * 98; y = 720 + r * 170
            s += _phone_icon(x, y, 62, 120, scr[(r * 5 + c) % len(scr)])
            s += f'<rect x="{x-8}" y="{y+124}" width="78" height="10" rx="3" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
    s += emi_poster(330, 420, 420, 260, poster)
    img.alpha_composite(svg(s))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 60, 90)))
    return img

def crack_svg(cx, cy, amount, seed=7, scale=1.0):
    """Glass crack radiating from (cx, cy). amount 0..1 grows the lines."""
    if amount <= 0: return ""
    rng = random.Random(seed); s = ""
    for k in range(11):
        a = k / 11 * 2 * math.pi + rng.uniform(-0.2, 0.2)
        L = rng.uniform(160, 420) * scale * amount
        x, y = cx, cy; pts = [(x, y)]
        segs = 4
        for i in range(segs):
            aa = a + rng.uniform(-0.35, 0.35)
            x += math.cos(aa) * L / segs; y += math.sin(aa) * L / segs * 0.55
            pts.append((x, y))
        d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts)
        s += f'<path d="{d}" stroke="#FFFFFF" stroke-width="{6*scale:.1f}" fill="none" stroke-linejoin="round"/><path d="{d}" stroke="#5E6B7A" stroke-width="{2*scale:.1f}" fill="none"/>'
    for r_ in (40, 90):
        rr = r_ * scale * amount
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rr:.0f}" ry="{rr*0.55:.0f}" stroke="#FFFFFF" stroke-width="{4*scale:.1f}" fill="none" stroke-dasharray="{18*scale:.0f} {10*scale:.0f}"/>'
    return s

def glass_counter_fg(top=1380, crack=0.0, impact=(560, 1430), phone_on_top=False):
    """Glass display counter: wooden frame, glass top showing phones inside, optional crack."""
    s = (f'<rect x="-10" y="{top}" width="1100" height="{1920-top}" fill="#7A5236" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="20" y="{top+20}" width="1040" height="260" fill="#CFE8F2" stroke="{OL}" stroke-width="4" opacity="0.92"/>')
    scr = ["#7FC8F8", "#F49AC1", "#9BE08F", "#FFD23F", "#B39DDB", "#FF9E7A", "#7FC8F8"]
    for i in range(7):
        s += _phone_icon(60 + i * 145, top + 70, 80, 150, scr[i])
    s += f'<path d="M40,{top+34} L300,{top+34} M700,{top+40} L1020,{top+40}" stroke="#FFFFFF" stroke-width="10" opacity="0.55" stroke-linecap="round"/>'
    s += f'<rect x="-10" y="{top}" width="1100" height="22" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>'
    if phone_on_top:
        x, y = impact
        s += (f'<g transform="rotate(-18 {x} {y-20})"><rect x="{x-70}" y="{y-50}" width="140" height="70" rx="14" fill="#2B2B30" stroke="{OL}" stroke-width="4"/>'
              f'<rect x="{x-60}" y="{y-42}" width="120" height="54" rx="8" fill="#3E4A5E"/>'
              f'<path d="M{x-50},{y-36} L{x-10},{y-6} L{x+40},{y-30} M{x-10},{y-6} L{x+10},{y+8}" stroke="#E8EEF2" stroke-width="3" fill="none"/></g>')
    s += crack_svg(impact[0], impact[1] + 60, crack)
    return svg(s)

def bazaar_front(mode="day"):
    return W2.storefront_bg("RAKESH MOBILES", "#E0312B", "Mobile · Accessories · EMI", stock="phones", mode=mode, seed=19)

def crowd_fg(t, y=1920, n=7, seed=3, rec=True):
    """Dark crowd silhouettes at the bottom with raised phones recording (red REC dots blink)."""
    rng = random.Random(seed); s = ""
    for i in range(n):
        x = -40 + i * (1160 / (n - 1)) + rng.uniform(-30, 30)
        hy = y - rng.uniform(380, 520); sc = rng.uniform(0.9, 1.15)
        col = ["#2A2230", "#33283A", "#241E2A"][i % 3]
        s += (f'<ellipse cx="{x:.0f}" cy="{hy:.0f}" rx="{70*sc:.0f}" ry="{82*sc:.0f}" fill="{col}"/>'
              f'<path d="M{x-150*sc:.0f},{y} Q{x-150*sc:.0f},{hy+90*sc:.0f} {x:.0f},{hy+80*sc:.0f} Q{x+150*sc:.0f},{hy+90*sc:.0f} {x+150*sc:.0f},{y} Z" fill="{col}"/>')
        if rec and i % 2 == 0:
            px, py = x + 60 * sc, hy - 120 * sc - 6 * math.sin(t * 3 + i)
            s += (f'<path d="M{x+70*sc:.0f},{hy+120*sc:.0f} L{px:.0f},{py+60:.0f}" stroke="{col}" stroke-width="{34*sc:.0f}" stroke-linecap="round"/>'
                  f'<rect x="{px-36:.0f}" y="{py-64:.0f}" width="72" height="128" rx="12" fill="#1A1A1E" stroke="#55505E" stroke-width="3"/>'
                  f'<rect x="{px-28:.0f}" y="{py-54:.0f}" width="56" height="104" rx="6" fill="#C9E3F2" opacity="0.85"/>')
            if int(t * 3 + i) % 2 == 0:
                s += f'<circle cx="{px+16:.0f}" cy="{py-42:.0f}" r="8" fill="{RED}"/>'
    return svg(s)

def group_chat(forwards=0, views=0):
    """Phone screen close-up: mohalla group chat with the angry video forwarded again and again."""
    s = f'<rect width="{W}" height="{H}" fill="#1E2430"/>'
    x0, y0, w, h = 190, 260, 700, 1400
    s += (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="70" fill="#141418" stroke="#55505E" stroke-width="6"/>'
          f'<rect x="{x0+24}" y="{y0+40}" width="{w-48}" height="{h-80}" rx="46" fill="#ECE5DA"/>'
          f'<rect x="{x0+24}" y="{y0+40}" width="{w-48}" height="140" rx="46" fill="#3E7A72"/>'
          f'<rect x="{x0+24}" y="{y0+120}" width="{w-48}" height="60" fill="#3E7A72"/>'
          f'<circle cx="{x0+100}" cy="{y0+110}" r="38" fill="#F2C14E" stroke="#FFFFFF" stroke-width="3"/>'
          f'<text x="{x0+160}" y="{y0+104}" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFFFFF">Mohalla Group</text>'
          f'<text x="{x0+160}" y="{y0+148}" font-family="{FONT}" font-size="28" fill="#D8EDE9">248 members</text>')
    msgs = [(0, "Dekho is dukaan ne kya kiya!"), (1, "Loot rahe hain!"), (0, "Kabhi mat jaana wahan")]
    yy = y0 + 230
    # video bubble
    s += (f'<rect x="{x0+60}" y="{yy}" width="{w-200}" height="420" rx="26" fill="#FFFFFF" stroke="#C9C2B8" stroke-width="2"/>'
          f'<rect x="{x0+80}" y="{yy+20}" width="{w-240}" height="300" rx="16" fill="#4A3A44"/>'
          f'<circle cx="{x0+80+(w-240)/2}" cy="{yy+170}" r="56" fill="#FFFFFF" opacity="0.9"/>'
          f'<path d="M{x0+80+(w-240)/2-18},{yy+140} L{x0+80+(w-240)/2+30},{yy+170} L{x0+80+(w-240)/2-18},{yy+200} Z" fill="#4A3A44"/>'
          f'<text x="{x0+90}" y="{yy+370}" font-family="{FONT}" font-weight="700" font-size="30" fill="#C8323A">Forwarded many times</text>')
    yy += 460
    for k, (side, txt) in enumerate(msgs):
        bx = x0 + 60 if side == 0 else x0 + 200
        s += (f'<rect x="{bx}" y="{yy}" width="{w-260}" height="96" rx="22" fill="{"#FFFFFF" if side == 0 else "#D8F5C8"}" stroke="#C9C2B8" stroke-width="2"/>'
              f'<text x="{bx+24}" y="{yy+60}" font-family="{FONT}" font-weight="700" font-size="31" fill="#1E1A18">{txt}</text>')
        yy += 120
    return svg(s), (x0, y0, w, h)

def night_desk():
    """Rakesh's counter at night: one bulb, calculator, the hisaab sheet, closed shutter behind."""
    s = f'<rect width="{W}" height="{H}" fill="#2A2640"/>'
    for k in range(16):
        s += f'<rect x="0" y="{120+k*62}" width="{W}" height="54" fill="#3A3552" stroke="#2A2640" stroke-width="4"/>'
    s += (f'<path d="M540,0 V220" stroke="#1E1A18" stroke-width="5"/><circle cx="540" cy="250" r="44" fill="#FFE8A0"/>'
          f'<path d="M140,1920 L360,260 L720,260 L940,1920 Z" fill="#FFE8A0" opacity="0.13"/>')
    s += (f'<rect x="-10" y="1420" width="1100" height="520" fill="#6A4630" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="-10" y="1420" width="1100" height="24" fill="#8A6040" stroke="{OL}" stroke-width="4"/>')
    s += (f'<g transform="rotate(-4 380 1520)"><rect x="200" y="1450" width="360" height="300" rx="6" fill="#FFFDF6" stroke="{OL}" stroke-width="3"/>'
          f'<text x="380" y="1500" font-family="{FONT}" font-weight="800" font-size="32" fill="#1E1A18" text-anchor="middle">HISAAB</text>'
          f'<text x="230" y="1560" font-family="{FONT}" font-size="28" fill="#3A2C24">1,000 x 32</text>'
          f'<text x="230" y="1610" font-family="{FONT}" font-size="28" fill="#3A2C24">= 32,000</text>'
          f'<text x="230" y="1670" font-family="{FONT}" font-weight="800" font-size="30" fill="#C8323A">phone: 20,000 ?!</text></g>'
          f'<rect x="680" y="1450" width="210" height="290" rx="20" fill="#3E3A44" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="700" y="1470" width="170" height="70" rx="8" fill="#BFD8B0"/>'
          f'<text x="860" y="1525" font-family="{FONT}" font-weight="800" font-size="40" fill="#1E2A1E" text-anchor="end">32000</text>')
    for r in range(3):
        for c in range(3):
            s += f'<rect x="{705+c*56}" y="{1560+r*56}" width="44" height="44" rx="8" fill="#8C949B"/>'
    return svg(s)

def card_insert(kind):
    """Rule cards drawn as objects: 'parchi' (EMI slip) and 'bachat' (savings card with 3 stamps)."""
    if kind == "parchi":
        w, h = 620, 520
        c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="16" fill="#FFFDF6" stroke="{OL}" stroke-width="5"/>'
             f'<text x="{w/2}" y="80" font-family="{FONT}" font-weight="800" font-size="44" fill="#1E1A18" text-anchor="middle">EMI PARCHI</text>'
             f'<path d="M40,104 H{w-40}" stroke="#C9CED3" stroke-width="4"/>'
             f'<text x="50" y="185" font-family="{FONT}" font-weight="700" font-size="38" fill="#3A2C24">Phone ka daam</text>'
             f'<text x="{w-50}" y="185" font-family="{FONT}" font-weight="800" font-size="46" fill="#1E1A18" text-anchor="end">₹20,000</text>'
             f'<text x="50" y="275" font-family="{FONT}" font-weight="700" font-size="38" fill="#3A2C24">Kul dena</text>'
             f'<text x="{w-50}" y="275" font-family="{FONT}" font-weight="800" font-size="46" fill="#1E1A18" text-anchor="end">₹32,000</text>'
             f'<rect x="30" y="320" width="{w-60}" height="150" rx="14" fill="#FDE2E0" stroke="{RED}" stroke-width="4"/>'
             f'<text x="60" y="415" font-family="{FONT}" font-weight="800" font-size="44" fill="{RED}">FARK</text>'
             f'<text x="{w-60}" y="425" font-family="{FONT}" font-weight="800" font-size="74" fill="{RED}" text-anchor="end">₹12,000</text>')
        return W2.svg(s, w, h)
    w, h = 620, 400
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="22" fill="#E8F5EC" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="10" y="10" width="{w-20}" height="96" rx="22" fill="#2E8B57"/>'
         f'<text x="{w/2}" y="76" font-family="{FONT}" font-weight="800" font-size="48" fill="#FFFFFF" text-anchor="middle">BACHAT CARD</text>')
    for k in range(3):
        cx = 120 + k * 190
        s += (f'<circle cx="{cx}" cy="220" r="70" fill="#FFFFFF" stroke="#2E8B57" stroke-width="5" stroke-dasharray="10 8"/>'
              f'<text x="{cx}" y="236" font-family="{FONT}" font-weight="800" font-size="38" fill="#2E8B57" text-anchor="middle">MAHINA {k+1}</text>')
    s += f'<text x="{w/2}" y="350" font-family="{FONT}" font-weight="800" font-size="40" fill="#1E1A18" text-anchor="middle">Phir phone · bina byaaj</text>'
    return W2.svg(s, w, h)

def stamp_mark(n):
    """Green 'JAMA' stamps over the bachat card circles (n = 0..3), drawn on a transparent layer of the card's size."""
    w, h = 620, 400; s = ""
    for k in range(n):
        cx = 120 + k * 190
        s += (f'<g transform="rotate(-14 {cx} 220)"><circle cx="{cx}" cy="220" r="62" fill="#2E8B57" opacity="0.9"/>'
              f'<text x="{cx}" y="236" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFFFFF" text-anchor="middle">JAMA</text></g>')
    return W2.svg(s, w, h)
