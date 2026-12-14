"""Sets for Ep21 (Kamla ben's saree shop, Surat): lilac shop with cloth shelves and Diwali lights,
white gaddi counter with a growing pile of opened sarees, a 3-saree display stand. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

SAREE_COLS = ["#C2185B", "#E9A23B", "#2E8B57", "#7A1F5E", "#2E6FB5", "#E25D5D", "#F2C14E", "#8E7CC3", "#1F7A6E", "#FF8A65"]

def shop(mode="day"):
    img = W2.room("KAMLA SAREE KENDRA", "#7A1F5E", "cloth", seed=21, mode=mode, back_items="frames", theme="lilac", floor="marble", wood="walnut")
    s = ""
    for k in range(16):   # Diwali string lights across the top
        x = 60 + k * 64; y = 150 + 26 * math.sin(k * 0.8)
        s += f'<circle cx="{x}" cy="{y:.0f}" r="11" fill="{["#F2C14E", "#E25D5D", "#2E8B57", "#2E6FB5"][k % 4]}" stroke="{OL}" stroke-width="2"/>'
    img.alpha_composite(svg(s))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (24, 18, 54, 110)))
    return img

def _folded(x, y, w, h, col, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="{x}" y="{y+h-12}" width="{w}" height="12" fill="#F2C14E" stroke="{OL}" stroke-width="2"/>'
            f'<path d="M{x+10},{y+h/2} H{x+w-10}" stroke="#FFFFFF" stroke-width="3" opacity="0.5" stroke-dasharray="6 8"/></g>')

def gaddi_fg(top=1440, pile=0, seed=3):
    """White mattress counter; `pile` opened sarees spread/heaped on it (0..40)."""
    rng = random.Random(seed)
    s = (f'<rect x="-10" y="{top}" width="1100" height="{1920-top}" fill="#8A5A3A" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top-30}" width="1100" height="70" rx="20" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/>')
    for k in range(int(pile)):
        x = rng.uniform(-40, 920); lift = (k // 8) * 22
        w = rng.uniform(170, 260); rot = rng.uniform(-14, 14)
        s += (f'<g transform="rotate({rot:.1f} {x+w/2:.0f} {top-20-lift:.0f})"><path d="M{x:.0f},{top-10-lift:.0f} Q{x+w/2:.0f},{top-60-lift:.0f} {x+w:.0f},{top-10-lift:.0f} L{x+w-10:.0f},{top+20-lift:.0f} L{x+10:.0f},{top+20-lift:.0f} Z" '
              f'fill="{SAREE_COLS[k % len(SAREE_COLS)]}" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x+10:.0f},{top+14-lift:.0f} L{x+w-10:.0f},{top+14-lift:.0f}" stroke="#F2C14E" stroke-width="6"/></g>')
    return svg(s)

def three_stand(sel=-1):
    """Three sarees draped on a stand; sel = index highlighted (0..2) or -1."""
    s = f'<rect x="120" y="560" width="840" height="16" rx="8" fill="#8A5A3A" stroke="{OL}" stroke-width="4"/>'
    for i, col in enumerate(("#2E8B57", "#C2185B", "#E9A23B")):
        x = 170 + i * 270
        s += (f'<path d="M{x},576 L{x+200},576 L{x+220},1100 L{x-20},1100 Z" fill="{col}" stroke="{OL}" stroke-width="5"/>'
              f'<path d="M{x-20},1060 L{x+220},1060" stroke="#F2C14E" stroke-width="22"/>'
              f'<path d="M{x+40},640 Q{x+100},700 {x+60},800 Q{x+20},880 {x+120},960" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.45"/>')
        if i == sel:
            s += f'<rect x="{x-40}" y="540" width="280" height="590" rx="24" fill="none" stroke="#FFC83D" stroke-width="12"/>'
    return svg(s)

def register_card(w=520, h=380):
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="12" fill="#FFFDF6" stroke="{OL}" stroke-width="5"/>'
         f'<text x="{w/2}" y="70" font-family="{FONT}" font-weight="800" font-size="40" fill="#7A1F5E" text-anchor="middle">IS MAHINE</text>')
    for i in range(10):
        x = 60 + (i % 5) * 84; y = 120 + (i // 5) * 110
        ok = i in (1, 5, 8)
        s += (f'<circle cx="{x+20}" cy="{y+30}" r="32" fill="{"#2E8B57" if ok else "#E8E2D2"}" stroke="{OL}" stroke-width="3"/>'
              f'<text x="{x+20}" y="{y+42}" font-family="{FONT}" font-weight="800" font-size="34" fill="{"#FFFFFF" if ok else "#B0A898"}" text-anchor="middle">{"OK" if ok else "-"}</text>')
    s += f'<text x="{w/2}" y="{h-32}" font-family="{FONT}" font-weight="800" font-size="44" fill="#E0312B" text-anchor="middle">10 MEIN SE 3</text>'
    return W2.svg(s, w, h)
