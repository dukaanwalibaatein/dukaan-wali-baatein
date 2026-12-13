"""Sets for Ep18 (Arjun, freelance video editor, Indore + Shobha aunty's home achaar business).
Editor's room = world2.room(stock "media", back "studio", lilac/terrazzo/light), desk foreground (messy / tidy / closed laptop),
Shobha aunty's house front with an achaar table (Diwali / Holi dressing), inserts: phone chat, rate list, calendar.
No brand / app names (owner rule). 1080x1920."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import world2 as W2
from world2 import svg, OL, FONT, W, H

def _darken(img, a=120, col=(24, 22, 52)):
    img.alpha_composite(Image.new("RGBA", img.size, col + (a,)))
    return img

def editor_room(mode="day"):
    img = W2.room("ARJUN EDITS", "#6B7F3A", "media", seed=18, mode="day", back_items="studio", theme="lilac", floor="terrazzo", wood="light")
    if mode == "night":
        _darken(img, 130)
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        d.ellipse((240, 900, 900, 1700), fill=(140, 200, 255, 70))      # laptop glow on the hero
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(80)))
    if mode == "evening":
        img.alpha_composite(Image.new("RGBA", img.size, (255, 160, 90, 34)))
    return img

def _laptop(x, top, open_=True, glow=True, w=330):
    h = w * 0.62
    if not open_:
        return (f'<rect x="{x-w/2:.0f}" y="{top-22:.0f}" width="{w:.0f}" height="22" rx="8" fill="#9EA6AD" stroke="{OL}" stroke-width="4"/>'
                f'<rect x="{x-w/2+10:.0f}" y="{top-30:.0f}" width="{w-20:.0f}" height="10" rx="4" fill="#B9C0C6" stroke="{OL}" stroke-width="3"/>')
    s = (f'<path d="M{x-w/2:.0f},{top:.0f} L{x+w/2:.0f},{top:.0f} L{x+w/2+30:.0f},{top+22:.0f} L{x-w/2-30:.0f},{top+22:.0f} Z" fill="#9EA6AD" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{x-w/2:.0f}" y="{top-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#2B2B33" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{x-w/2+14:.0f}" y="{top-h+14:.0f}" width="{w-28:.0f}" height="{h-28:.0f}" rx="6" fill="{"#1E2A3A" if glow else "#3A3F48"}"/>')
    # preview window + editing timeline (coloured clips)
    s += f'<rect x="{x-w/2+30:.0f}" y="{top-h+26:.0f}" width="{w*0.5:.0f}" height="{h*0.38:.0f}" fill="#F2B632" opacity="0.9"/>'
    s += f'<circle cx="{x-w/2+30+w*0.25:.0f}" cy="{top-h+26+h*0.19:.0f}" r="{h*0.1:.0f}" fill="#D8452E"/>'
    cols = ["#7FB8B0", "#E59AA8", "#8E7CC3", "#F2B632", "#7EA6D8"]
    for row in range(3):
        xx = x - w / 2 + 30; yy = top - h * 0.42 + row * h * 0.11
        k = row
        while xx < x + w / 2 - 40:
            ww = 30 + (k * 37) % 60
            s += f'<rect x="{xx:.0f}" y="{yy:.0f}" width="{min(ww, x + w/2 - 30 - xx):.0f}" height="{h*0.08:.0f}" rx="3" fill="{cols[k % 5]}"/>'
            xx += ww + 4; k += 1
    s += f'<path d="M{x+w*0.05:.0f},{top-h*0.47:.0f} V{top-h*0.1:.0f}" stroke="#FF4D4D" stroke-width="3"/>'
    return s

def desk_fg(top=1420, mode="messy"):
    """Desk across the bottom. 'messy' = laptop + pile of yellow '₹500' sticky notes + 2 cups;
    'tidy' = laptop + one notebook + plant; 'closed' = laptop shut, cup, plant (10 PM)."""
    s = (f'<rect x="-10" y="{top}" width="{W+20}" height="36" fill="#C9A27A" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+36}" width="{W+20}" height="{H-top}" fill="#A8825C" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="40" y="{top+80}" width="420" height="{H-top-120}" rx="10" fill="none" stroke="#8E6E4E" stroke-width="5"/>'
         f'<rect x="620" y="{top+80}" width="420" height="{H-top-120}" rx="10" fill="none" stroke="#8E6E4E" stroke-width="5"/>')
    if mode == "closed":
        s += _laptop(640, top + 4, open_=False)
    else:
        s += _laptop(700, top + 4, True)
    if mode == "messy":
        rng = random.Random(4)
        for k in range(14):
            nx = rng.uniform(40, 420); ny = top - rng.uniform(10, 90); rot = rng.uniform(-25, 25)
            s += (f'<g transform="rotate({rot:.0f} {nx+40:.0f} {ny+30:.0f})"><rect x="{nx:.0f}" y="{ny:.0f}" width="84" height="64" fill="#FFE57A" stroke="{OL}" stroke-width="2"/>'
                  f'<text x="{nx+42:.0f}" y="{ny+42:.0f}" font-family="{FONT}" font-weight="800" font-size="24" fill="#C8323A" text-anchor="middle">₹500</text></g>')
        for cx in (930, 1010):
            s += f'<path d="M{cx-26},{top-70} L{cx+26},{top-70} L{cx+20},{top} L{cx-20},{top} Z" fill="#F4F1EA" stroke="{OL}" stroke-width="3"/><ellipse cx="{cx}" cy="{top-70}" rx="26" ry="6" fill="#6B4630"/>'
    else:
        s += (f'<rect x="120" y="{top-40}" width="200" height="40" rx="4" fill="#3E7A72" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M140,{top-20} H300" stroke="#FFFFFF" stroke-width="4"/>'
              f'<path d="M930,{top} L910,{top-70} L990,{top-70} L970,{top} Z" fill="#D9774B" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M950,{top-70} q-40,-60 -10,-110 M950,{top-70} q10,-70 50,-100 M950,{top-70} q-10,-50 20,-80" stroke="#5E8A4E" stroke-width="10" fill="none" stroke-linecap="round"/>')
        if mode == "closed":
            s += f'<path d="M376,{top} L380,{top-60} L430,{top-60} L434,{top} Z" fill="#F4F1EA" stroke="{OL}" stroke-width="3"/>'
    return svg(s)

def calendar_svg(x, y, w=300, h=250, names=True):
    """Wall calendar with 6 client days coloured in (drawn onto a room)."""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="8" fill="#D8452E" stroke="{OL}" stroke-width="4"/>'
         f'<text x="{x+w/2}" y="{y+32}" font-family="{FONT}" font-weight="800" font-size="26" fill="#FFFFFF" text-anchor="middle">CLIENT DAYS</text>')
    cols = ["#F2B632", "#7FB8B0", "#E59AA8", "#8E7CC3", "#7EA6D8", "#8DB27C"]
    cw, ch = (w - 20) / 6, (h - 64) / 4
    for r in range(4):
        for c in range(6):
            fill = cols[c] if (r + c) % 4 == 0 else "#F4EFE6"
            s += f'<rect x="{x+10+c*cw:.0f}" y="{y+54+r*ch:.0f}" width="{cw-4:.0f}" height="{ch-4:.0f}" rx="3" fill="{fill}"/>'
    return s

def editor_room_cal(mode="day"):
    img = editor_room(mode)
    img.alpha_composite(svg(calendar_svg(580, 836, 210, 170)))   # on the back wall, right of the window, below the sign
    return img

# ------------------------------------------------------------------ Shobha aunty's house front
def achaar_front(fest="diwali", mode="day"):
    """Yellow house front in an Indore lane: door, grilled window, name board, string of lights (Diwali) or
    gulaal splashes + paper buntings (Holi)."""
    s = f'<rect width="{W}" height="{H}" fill="#CFE3EF"/>'
    s += f'<rect x="-20" y="300" width="200" height="1300" fill="#E8D3B5" stroke="{OL}" stroke-width="3"/><rect x="900" y="260" width="200" height="1340" fill="#C9DDC3" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="120" y="180" width="840" height="1420" fill="#F3D27A" stroke="{OL}" stroke-width="4"/>'
    s += f'<path d="M100,180 L980,180 L940,120 L140,120 Z" fill="#B5513E" stroke="{OL}" stroke-width="4"/>'
    # board
    s += (f'<rect x="230" y="240" width="620" height="120" rx="20" fill="#D8452E" stroke="{OL}" stroke-width="5"/>'
          f'<text x="540" y="318" font-family="{FONT}" font-weight="800" font-size="58" fill="#FFF3C8" text-anchor="middle">SHOBHA KA ACHAAR</text>')
    # door + window
    s += (f'<rect x="620" y="560" width="250" height="560" rx="10" fill="#7A4A2E" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="650" y="600" width="190" height="220" rx="6" fill="#8E5F3C" stroke="{OL}" stroke-width="3"/><rect x="650" y="860" width="190" height="220" rx="6" fill="#8E5F3C" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="840" cy="860" r="10" fill="#E9B44C"/>'
          f'<rect x="200" y="520" width="330" height="300" rx="8" fill="#BFD9F0" stroke="{OL}" stroke-width="5"/>')
    for gx in range(230, 530, 40): s += f'<path d="M{gx},520 V820" stroke="#5E5A62" stroke-width="5"/>'
    s += f'<path d="M200,670 H530" stroke="#5E5A62" stroke-width="5"/>'
    # shelf of jars in the window
    for k in range(5):
        jx = 225 + k * 62
        s += f'<rect x="{jx}" y="740" width="44" height="64" rx="8" fill="{["#D8452E", "#F2B632", "#8DB27C", "#E07B2A", "#C8323A"][k]}" stroke="{OL}" stroke-width="2.5" opacity="0.9"/>'
    # ground
    s += f'<rect x="0" y="1560" width="{W}" height="{H-1560}" fill="#C9B08E"/>'
    for k in range(1, 6): s += f'<path d="M0,{1560+k*70} H{W}" stroke="#B59A76" stroke-width="3"/>'
    if fest == "diwali":
        s += f'<path d="M120,430 Q540,520 960,430" stroke="#3A2E28" stroke-width="3" fill="none"/>'
        for k in range(16):
            t = (k + 0.5) / 16; x = 120 + t * 840; y = 430 + 360 * t * (1 - t) * 0.5 + 8
            s += f'<circle cx="{x:.0f}" cy="{y+12:.0f}" r="11" fill="{["#FFD54A", "#FF8A3D", "#FF5E7A"][k % 3]}" stroke="{OL}" stroke-width="2"/>'
        s += f'<path d="M150,1500 Q170,1470 190,1500 Z M860,1500 Q880,1470 900,1500 Z" fill="#D9774B" stroke="{OL}" stroke-width="3"/>'
    if fest == "holi":
        for k in range(14):
            t = (k + 0.5) / 14; x = 120 + t * 840; y = 410 + 30 * math.sin(k)
            s += f'<path d="M{x-22:.0f},{y:.0f} L{x+22:.0f},{y:.0f} L{x:.0f},{y+44:.0f} Z" fill="{["#FF5E9A", "#FFD54A", "#3FA7F0", "#7BD36A"][k % 4]}" stroke="{OL}" stroke-width="2"/>'
        s += f'<path d="M120,410 Q540,440 960,410" stroke="#3A2E28" stroke-width="3" fill="none"/>'
        rng = random.Random(7)
        for k in range(26):
            x = rng.uniform(140, 940); y = rng.uniform(880, 1540); r = rng.uniform(14, 40)
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{rng.choice(["#FF5E9A", "#FFD54A", "#3FA7F0", "#7BD36A", "#B57BE0"])}" opacity="0.55"/>'
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 150, 80, 36)))
    return img

def achaar_table_fg(top=1500, jars=12, board="", board_col="#2E7D6B", sold=False, cx=660, rows=None):
    """Front table with a white cloth and a pyramid of achaar jars; optional chalk board on the left."""
    s = (f'<rect x="80" y="{top}" width="920" height="30" fill="#F7F1E4" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M80,{top+30} L1000,{top+30} L1020,{H} L60,{H} Z" fill="#FBF6EC" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M80,{top+60} H1000" stroke="#D8452E" stroke-width="10"/>')
    cols = ["#D8452E", "#F2B632", "#8DB27C", "#E07B2A"]
    rows_ = rows
    rows = [5, 4, 3] if jars >= 12 else ([3, 2] if jars >= 5 else [2])
    if rows_ is not None: rows = rows_
    if sold: rows = [2]
    k = 0
    for r, n in enumerate(rows):
        for i in range(n):
            jx = cx - (n - 1) * 70 + i * 140; jy = top - 110 - r * 108
            s += (f'<rect x="{jx-44}" y="{jy}" width="88" height="106" rx="14" fill="{cols[k % 4]}" stroke="{OL}" stroke-width="3"/>'
                  f'<rect x="{jx-40}" y="{jy-18}" width="80" height="22" rx="5" fill="#C9CED3" stroke="{OL}" stroke-width="2.5"/>'
                  f'<rect x="{jx-32}" y="{jy+34}" width="64" height="40" rx="4" fill="#FFF8EC" stroke="{OL}" stroke-width="2"/>')
            k += 1
    if board:
        s += (f'<rect x="20" y="{top-250}" width="250" height="210" rx="12" fill="{board_col}" stroke="#8E5F3C" stroke-width="10"/>'
              f'<path d="M80,{top-40} L60,{top+20} M210,{top-40} L230,{top+20}" stroke="#8E5F3C" stroke-width="10"/>')
        for i, ln in enumerate(board.split("|")):
            s += f'<text x="145" y="{top-180+i*58}" font-family="{FONT}" font-weight="800" font-size="40" fill="#FFF3C8" text-anchor="middle">{ln}</text>'
    return svg(s)
