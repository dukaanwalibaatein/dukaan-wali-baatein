"""Sets for Ep12 (Mohan Tailors, Diwali) and Ep13 (Deepak Medical, rain night). DukaanDidi colours, Chaipter depth.
No brand / app names (owner rule)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import world2 as W2, world3 as W3
from world2 import svg, quad, lerp, PAL, OL, FONT, W, H, BX0, BY0, BX1, BY1

def _darken(img, a=110, col=(20, 22, 48)):
    img.alpha_composite(Image.new("RGBA", img.size, col + (a,)))
    return img

# ------------------------------------------------------------------ Ep12 tailor
def diya_string(y0=150, n=14, lit=True):
    s = f'<path d="M-10,{y0} Q540,{y0+120} 1090,{y0}" stroke="#3A2E28" stroke-width="3" fill="none"/>'
    for k in range(n):
        t = (k + 0.5) / n; x = t * W; y = y0 + 120 * 4 * t * (1 - t) * 0.5 + 6
        col = ["#FFD54A", "#FF8A3D", "#FF5E7A", "#7FE0D0"][k % 4]
        s += f'<circle cx="{x:.0f}" cy="{y+16:.0f}" r="11" fill="{col if lit else "#B9B2A6"}" stroke="{OL}" stroke-width="2"/>'
    return s

def tailor_room(mode="day", diwali=False, seed=31):
    """Mohan Tailors: lilac/planks/walnut. Cloth shelves, rail of stitched clothes, slip spike, measuring tape on hook."""
    img = W2.room("MOHAN TAILORS", "#8E7CC3", "cloth", seed, "evening" if mode == "evening" else "day", back_items="none",
                  theme="lilac", floor="planks", wood="walnut")
    s = ""
    # clothes rail across the left back wall
    s += f'<path d="M{BX0+20},{BY0+130} H{BX0+300}" stroke="#6B4A32" stroke-width="8"/>'
    cols = ["#D8423A", "#E9B44C", "#3E86B8", "#B5477A", "#2E8B57", "#F2B48E"]
    for k in range(6):
        x = BX0 + 40 + k * 46
        s += (f'<path d="M{x},{BY0+130} l0,14" stroke="#3A2E28" stroke-width="3"/>'
              f'<path d="M{x-20},{BY0+150} L{x+20},{BY0+150} L{x+24},{BY0+260} L{x-24},{BY0+260} Z" fill="{cols[k]}" stroke="{OL}" stroke-width="2"/>')
    # order-slip spike + calendar on right wall
    sx, sy = BX1 - 120, BY0 + 160
    s += (f'<rect x="{sx-70}" y="{sy-20}" width="140" height="170" rx="8" fill="#FFFBF0" stroke="{OL}" stroke-width="3"/>'
          f'<text x="{sx}" y="{sy+20}" font-family="{FONT}" font-weight="800" font-size="30" fill="#D8423A" text-anchor="middle">DIWALI</text>'
          + "".join(f'<rect x="{sx-56+(i%4)*30}" y="{sy+40+(i//4)*28}" width="22" height="20" fill="{"#F3D7DC" if i<10 else "#EDE6F5"}" stroke="#BBB" stroke-width="1"/>' for i in range(16)))
    if diwali:
        s += diya_string(110, 16)
    img.alpha_composite(svg(s))
    if mode == "night":
        _darken(img, 120); W3.glow(img, 540, 420, 520, strength=1.0)
    return img

def sewing_fg(top=1380, slips=0, cloth=True, frock=False, mode="day"):
    """Counter with a black sewing machine, scissors, tape, a folded cloth and an order-slip pile."""
    s = (f'<rect x="-10" y="{top}" width="1100" height="40" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+40}" width="1100" height="{1920-top}" fill="#8A5A3B" stroke="{OL}" stroke-width="4"/>')
    for k in range(4):
        s += f'<rect x="{30+k*270}" y="{top+80}" width="240" height="{1920-top-120}" rx="10" fill="none" stroke="#75492F" stroke-width="5"/>'
    # sewing machine (generic, no brand)
    mx = 760
    s += (f'<path d="M{mx-150},{top} L{mx-150},{top-60} Q{mx-150},{top-150} {mx-60},{top-150} L{mx+130},{top-150} Q{mx+160},{top-150} {mx+160},{top-118} L{mx+160},{top-92} L{mx+40},{top-92} L{mx+40},{top} Z" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{mx-140},{top-70} Q{mx-60},{top-130} {mx+150},{top-130}" stroke="#E9B44C" stroke-width="4" fill="none"/>'
          f'<rect x="{mx+110}" y="{top-92}" width="16" height="60" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
          f'<circle cx="{mx-150}" cy="{top-100}" r="34" fill="#55595F" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{mx-170}" y="{top-8}" width="350" height="12" fill="#3A3F48"/>')
    # scissors + tape
    s += (f'<circle cx="130" cy="{top-14}" r="14" fill="none" stroke="#D8423A" stroke-width="6"/><circle cx="165" cy="{top-14}" r="14" fill="none" stroke="#D8423A" stroke-width="6"/>'
          f'<path d="M150,{top-22} L260,{top-40} M150,{top-10} L260,{top-26}" stroke="#9AA3AB" stroke-width="7"/>'
          f'<path d="M300,{top-4} Q380,{top-40} 460,{top-6}" stroke="#E9B44C" stroke-width="9" fill="none"/>')
    if cloth:
        s += f'<rect x="350" y="{top-58}" width="170" height="50" rx="8" fill="{"#F2B48E" if not frock else "#FF8FB1"}" stroke="{OL}" stroke-width="3"/><path d="M360,{top-40} H510" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="10 8"/>'
    for i in range(min(slips, 18)):
        s += f'<rect x="{40+(i%3)*8}" y="{top-30-i*9}" width="90" height="26" rx="3" fill="#FFFBF0" stroke="#B9A88F" stroke-width="2" transform="rotate({(i*7)%11-5} {85} {top-17-i*9})"/>'
    img = svg(s)
    if mode == "night": _darken(img, 90)
    return img

def bazaar_bg(mode="evening", seed=33):
    """Diwali bazaar lane in front of Mohan's shop (reuses the gali perspective with lights)."""
    import world4 as W4
    img = W4.gali_bg("evening" if mode != "night" else "night", seed)
    img.alpha_composite(svg(diya_string(90, 18) + diya_string(230, 14)))
    return img

def frock_icon(w=300, h=300, col="#FF8FB1"):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 300 300">'
         f'<path d="M110,30 L190,30 L200,90 L260,270 L40,270 L100,90 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
         f'<path d="M100,90 L200,90" stroke="#FFFFFF" stroke-width="8"/>'
         f'<path d="M60,240 Q150,215 240,240" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-dasharray="14 10"/></svg>')
    import cairosvg, io
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")

# ------------------------------------------------------------------ Ep13 pharmacy
def pharmacy_room(mode="day", seed=41, gap=False):
    """Deepak Medical: sky/tiles/teal. Pharmacy shelves, green cross, a fridge, a calendar of refill calls."""
    img = W2.room("DEEPAK MEDICAL", "#2E8B57", "pharmacy", seed, "day", back_items="none", theme="sky", floor="tiles", wood="teal")
    s = ""
    cx, cy = BX0 + 90, BY0 + 230
    s += (f'<rect x="{cx-60}" y="{cy-60}" width="120" height="120" rx="16" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{cx-14},{cy-44} h28 v30 h30 v28 h-30 v30 h-28 v-30 h-30 v-28 h30 Z" fill="#2E8B57"/>')
    # back-wall medicine rack (3 shelves); one slot empty when gap=True
    rx0, ry0 = BX0 + 190, BY0 + 170
    s += f'<rect x="{rx0}" y="{ry0}" width="380" height="420" fill="#D6E8EE" stroke="{OL}" stroke-width="4"/>'
    rng = random.Random(seed)
    for r in range(3):
        y = ry0 + 20 + r * 135
        s += f'<rect x="{rx0}" y="{y+105}" width="380" height="12" fill="#3E7A72"/>'
        for c in range(6):
            x = rx0 + 14 + c * 61
            if gap and r == 1 and c == 3:
                s += f'<rect x="{x}" y="{y+20}" width="52" height="84" fill="#EDE6D8" stroke="#D8423A" stroke-width="5" stroke-dasharray="10 6"/>'
                continue
            col = rng.choice(["#FFFFFF", "#F7E3B5", "#E3F0E6", "#F3D7DC"])
            s += (f'<rect x="{x}" y="{y+20}" width="52" height="84" rx="4" fill="{col}" stroke="{OL}" stroke-width="2"/>'
                  f'<path d="M{x+18},{y+52} h16 M{x+26},{y+44} v16" stroke="#2E8B57" stroke-width="5"/>')
    img.alpha_composite(svg(s))
    if mode == "night":
        _darken(img, 110); W3.glow(img, 540, 360, 520, col=(200, 255, 220), strength=0.8)
    return img

def pharmacy_counter_fg(top=1380, mode="day", register=False, top50=False):
    s = (f'<rect x="-10" y="{top}" width="1100" height="34" fill="#DDEFF5" fill-opacity="0.9" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+34}" width="1100" height="{1920-top}" fill="#E8F1F2" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top+34}" width="1100" height="200" fill="#BFE0E8" fill-opacity="0.6"/>')
    for k in range(9):  # boxes behind the glass front
        x = 30 + k * 118
        s += f'<rect x="{x}" y="{top+70}" width="96" height="120" rx="6" fill="{["#FFFFFF", "#F7E3B5", "#E3F0E6"][k%3]}" stroke="{OL}" stroke-width="2"/><path d="M{x+38},{top+110} h20 M{x+48},{top+100} v20" stroke="#2E8B57" stroke-width="6"/>'
    if register:
        s += (f'<rect x="120" y="{top-30}" width="300" height="34" rx="4" fill="#3E7A72" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="130" y="{top-40}" width="280" height="14" fill="#FFFBF0" stroke="{OL}" stroke-width="2"/>')
    if top50:
        s += (f'<rect x="700" y="{top-150}" width="260" height="150" rx="6" fill="#FFFBF0" stroke="{OL}" stroke-width="3" transform="rotate(-3 830 {top-75})"/>'
              f'<text x="830" y="{top-92}" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E8B57" text-anchor="middle">TOP 50</text>'
              f'<text x="830" y="{top-44}" font-family="{FONT}" font-weight="700" font-size="26" fill="#3A2C24" text-anchor="middle">kabhi khatam nahi</text>')
    img = svg(s)
    if mode == "night": _darken(img, 80)
    return img

def pharmacy_front_night(seed=43):
    """Shop front on a rainy night: lit shop, wet street; rain is added per-frame with W3.rain."""
    img = W2.storefront_bg("DEEPAK MEDICAL", "#2E8B57", "DAWAIYAN", stock="pharmacy", mode="evening", seed=seed,
                           theme="sky", floor="tiles", wood="teal", back_items="none")
    _darken(img, 150, (14, 18, 44))
    W3.glow(img, 540, 900, 560, col=(210, 255, 225), strength=1.1)
    return img

def home_night():
    import world2 as W2_
    img = W2_.living_room("evening")
    return img
