"""Sets for Ep16 (Vinod bhai, AC repair, Nagpur): hot flat with a split AC, AC unit close-up (dirty/clean filter),
society gate, Vinod's workshop at night, service card on the AC. No brand names. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H

def split_ac(x, y, w=520, open_=False, card=False, dirty=True):
    h = w * 0.3
    s = (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="{h*0.25}" fill="#F7F8F6" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M{x-w/2+20},{y+h*0.72} H{x+w/2-20}" stroke="#C9CED3" stroke-width="6"/>'
         f'<rect x="{x+w/2-70}" y="{y+h*0.25}" width="34" height="12" rx="4" fill="#8DE07A"/>')
    if open_:
        s += f'<path d="M{x-w/2},{y} L{x+w/2},{y} L{x+w/2-10},{y-h*0.9} L{x-w/2+10},{y-h*0.9} Z" fill="#EEF0EE" stroke="{OL}" stroke-width="4"/>'
        fc = "#8E8676" if dirty else "#FFFFFF"
        s += f'<rect x="{x-w/2+30}" y="{y+10}" width="{w-60}" height="{h*0.55}" fill="{fc}" stroke="{OL}" stroke-width="3"/>'
        for k in range(14):
            s += f'<path d="M{x-w/2+40+k*(w-80)/13:.0f},{y+14} V{y+h*0.55+6:.0f}" stroke="{"#6E6858" if dirty else "#D6DCE0"}" stroke-width="3"/>'
        if dirty:
            rng = random.Random(4)
            for _ in range(30):
                s += f'<circle cx="{x-w/2+40+rng.random()*(w-80):.0f}" cy="{y+16+rng.random()*h*0.5:.0f}" r="{rng.choice([3,4,6])}" fill="#5E574A" opacity="0.8"/>'
    if card:
        s += (f'<rect x="{x-w/2+24}" y="{y+h+12}" width="200" height="110" rx="8" fill="#FFF8D6" stroke="{OL}" stroke-width="3" transform="rotate(-3 {x-w/2+124} {y+h+67})"/>'
              f'<text x="{x-w/2+124}" y="{y+h+46}" font-family="{FONT}" font-weight="800" font-size="20" fill="#C8323A" text-anchor="middle" transform="rotate(-3 {x-w/2+124} {y+h+67})">SERVICE CARD</text>'
              + "".join(f'<path d="M{x-w/2+44},{y+h+66+i*20} h{150-i*20}" stroke="#7A8086" stroke-width="3" transform="rotate(-3 {x-w/2+124} {y+h+67})"/>' for i in range(3)))
    return s

def flat_room(mode="day", ac_open=False, card=False):
    """Nagpur flat in peak summer: hot window glare, 47° thermometer, sofa, fan, split AC high on the wall."""
    hot = mode == "day"
    s = f'<rect width="{W}" height="{H}" fill="{"#F6E3C8" if hot else "#3E3A5E"}"/>'
    s += f'<rect x="0" y="0" width="{W}" height="110" fill="{"#EFD9BA" if hot else "#34304F"}"/>'
    # window with sun glare
    s += (f'<rect x="80" y="520" width="360" height="460" fill="{"#FFF3C2" if hot else "#232046"}" stroke="{OL}" stroke-width="6"/>'
          f'<path d="M260,520 V980 M80,750 H440" stroke="{OL}" stroke-width="5"/>')
    if hot:
        s += '<circle cx="330" cy="620" r="70" fill="#FFD54A" opacity="0.9"/>'
        for k in range(5):
            s += f'<path d="M{440+k*40},{560+k*60} L{900},{1500+k*30}" stroke="#FFE08A" stroke-width="40" opacity="0.18"/>'
    # thermometer
    s += (f'<rect x="500" y="560" width="120" height="300" rx="20" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="548" y="600" width="24" height="200" rx="12" fill="#F1F1F1" stroke="{OL}" stroke-width="2"/>'
          f'<rect x="548" y="{620 if hot else 720}" width="24" height="{180 if hot else 80}" rx="12" fill="#E25D5D"/>'
          f'<circle cx="560" cy="815" r="24" fill="#E25D5D" stroke="{OL}" stroke-width="2"/>'
          f'<text x="560" y="590" font-family="{FONT}" font-weight="800" font-size="30" fill="#C8323A" text-anchor="middle">{"47°" if hot else "30°"}</text>')
    # split AC high on the right wall
    s += split_ac(780, 260, 480, open_=ac_open, card=card)
    s += f'<path d="M660,404 q30,40 0,80" stroke="#BFE6FF" stroke-width="6" fill="none" opacity="{0.0 if hot else 0.7}"/>'
    # ceiling fan (3 blades around the hub), left of the AC
    fx, fy = 300, 200
    s += f'<rect x="{fx-6}" y="110" width="12" height="{fy-110}" fill="#7A6A5E"/>'
    for a_ in (0, 120, 240):
        s += f'<ellipse cx="{fx+110}" cy="{fy}" rx="110" ry="16" fill="#9E8E80" stroke="{OL}" stroke-width="2" transform="rotate({a_+10} {fx} {fy})"/>'
    s += f'<circle cx="{fx}" cy="{fy}" r="22" fill="#7A6A5E" stroke="{OL}" stroke-width="2"/>'
    # floor + sofa
    s += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="{"#D9C3A4" if hot else "#4E4868"}"/>'
    for k in range(1, 7):
        y = 1300 + (H - 1300) * (k / 7) ** 1.5; s += f'<path d="M0,{y:.0f} H{W}" stroke="{"#C9B190" if hot else "#433E5C"}" stroke-width="3"/>'
    s += (f'<rect x="40" y="1060" width="560" height="160" rx="40" fill="#5E8FB3" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="20" y="1180" width="600" height="160" rx="30" fill="#6FA0C4" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="60" y="1340" width="24" height="60" fill="#5A3624"/><rect x="560" y="1340" width="24" height="60" fill="#5A3624"/>'
          f'<rect x="420" y="1110" width="140" height="100" rx="20" fill="#F2C14E" stroke="{OL}" stroke-width="3"/>')
    img = svg(s)
    return img

def society_gate():
    """Nagpur society gate: arch with name, guard booth, flats behind, a neem tree; hot afternoon."""
    s = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6C57A"/><stop offset="1" stop-color="#FBE7C2"/></linearGradient></defs>'
    s += f'<rect width="{W}" height="{H}" fill="url(#sk)"/><circle cx="860" cy="220" r="90" fill="#FFE59A" opacity="0.8"/>'
    for b, (x, w, hh, col) in enumerate(((60, 300, 900, "#E9D7C0"), (380, 320, 1000, "#D8E4D4"), (720, 320, 860, "#E8D2D8"))):
        s += f'<rect x="{x}" y="{1300-hh}" width="{w}" height="{hh}" fill="{col}" stroke="{OL}" stroke-width="3"/>'
        for r in range(int(hh / 130)):
            for c in range(3):
                s += f'<rect x="{x+30+c*90}" y="{1300-hh+40+r*130}" width="60" height="70" fill="#A9C8D6" stroke="{OL}" stroke-width="2"/><rect x="{x+26+c*90}" y="{1300-hh+110+r*130}" width="68" height="10" fill="#7A6A5E"/>'
                if (r + c + b) % 3 == 0: s += f'<rect x="{x+34+c*90}" y="{1300-hh+46+r*130}" width="52" height="16" rx="4" fill="#F7F8F6" stroke="{OL}" stroke-width="1.5"/>'
    # gate arch
    s += (f'<rect x="120" y="1080" width="60" height="560" fill="#B98556" stroke="{OL}" stroke-width="4"/><rect x="900" y="1080" width="60" height="560" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="100" y="980" width="880" height="120" rx="16" fill="#3E7A72" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="1058" font-family="{FONT}" font-weight="800" font-size="56" fill="#FFF8EC" text-anchor="middle">SHANTI NAGAR SOCIETY</text>')
    for k in range(10):
        s += f'<path d="M{190+k*72},1300 V1620" stroke="#3E3A44" stroke-width="10"/>'
    s += f'<path d="M180,1320 H900 M180,1600 H900" stroke="#3E3A44" stroke-width="12"/>'
    # guard booth
    s += (f'<rect x="760" y="1340" width="220" height="300" fill="#F2D7A8" stroke="{OL}" stroke-width="4"/><rect x="790" y="1390" width="160" height="110" fill="#A9C8D6" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M740,1340 L1000,1340 L970,1290 L770,1290 Z" fill="#C8553D" stroke="{OL}" stroke-width="3"/>')
    # ground
    s += f'<rect x="0" y="1640" width="{W}" height="{H-1640}" fill="#CDBFA8"/><path d="M0,1760 H{W}" stroke="#B5A68D" stroke-width="3"/>'
    return svg(s)

def workshop_night():
    """Vinod's small workshop at night: tool wall, AC parts on a table, desk lamp."""
    s = f'<rect width="{W}" height="{H}" fill="#2E2B47"/>'
    s += f'<rect x="80" y="300" width="920" height="560" fill="#3A3658" stroke="{OL}" stroke-width="4"/>'
    for k, (nm, col) in enumerate((("#9EA6AD", 0), ("#E25D5D", 1), ("#F2C14E", 2), ("#9EA6AD", 3), ("#3E86B8", 4), ("#9EA6AD", 5))):
        x = 160 + k * 140
        s += f'<rect x="{x-8}" y="360" width="16" height="190" rx="6" fill="{nm}" stroke="{OL}" stroke-width="2"/><circle cx="{x}" cy="360" r="22" fill="{nm}" stroke="{OL}" stroke-width="2"/>'
    s += f'<rect x="120" y="640" width="840" height="20" fill="#7A5236"/>'
    for k in range(4):
        s += f'<rect x="{150+k*200}" y="560" width="150" height="80" rx="8" fill="#5E6B7A" stroke="{OL}" stroke-width="2"/>'
    s += f'<rect x="0" y="1260" width="{W}" height="70" fill="#7A5236" stroke="{OL}" stroke-width="4"/><rect x="0" y="1330" width="{W}" height="{H-1330}" fill="#4A3A30"/>'
    s += (f'<circle cx="300" cy="1250" r="70" fill="#9EA6AD" stroke="{OL}" stroke-width="4"/><circle cx="300" cy="1250" r="28" fill="#5E6B7A"/>'
          f'<rect x="600" y="1200" width="260" height="60" rx="10" fill="#E9E2D6" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M900,1260 L940,1100 L880,1040" stroke="#4A4442" stroke-width="10" fill="none"/><path d="M840,1000 L940,1000 L910,1060 L870,1060 Z" fill="#F2C14E" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="890" cy="1150" r="260" fill="#FFE7A0" opacity="0.18"/>')
    return svg(s)

def photo_card(dirty=True):
    """Phone-screen photo of the AC filter (before = dusty grey, after = clean white)."""
    s = (f'<rect x="0" y="0" width="420" height="300" rx="16" fill="#2B2B33"/>'
         f'<rect x="14" y="14" width="392" height="272" rx="10" fill="{"#8E8676" if dirty else "#FFFFFF"}"/>')
    for k in range(16):
        s += f'<path d="M{30+k*24},20 V280" stroke="{"#6E6858" if dirty else "#D6DCE0"}" stroke-width="4"/>'
    if dirty:
        rng = random.Random(7)
        for _ in range(40): s += f'<circle cx="{20+rng.random()*380:.0f}" cy="{20+rng.random()*260:.0f}" r="{rng.choice([3,5,7])}" fill="#4E4838" opacity="0.85"/>'
    s += (f'<rect x="20" y="230" width="150" height="44" rx="10" fill="{"#E25D5D" if dirty else "#2E8B57"}"/>'
          f'<text x="95" y="261" font-family="{FONT}" font-weight="800" font-size="26" fill="#FFFFFF" text-anchor="middle">{"PEHLE" if dirty else "BAAD"}</text>')
    from world2 import svg as _svg
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); img.alpha_composite(_svg(s))
    return img.crop((0, 0, 420, 300))
