"""Sets for Ep20 (Manoj bhai's printing press, Jaipur): press room with an offset machine and paper reams,
wedding card close-up (wrong date), proof slip with signature, night-time with the red warning lamp. 1080x1920."""
import math, random
from PIL import Image
from world2 import svg, OL, FONT, W, H
import world2 as W2

def press(mode="day", machine_on=True, lamp=False, board=False):
    img = W2.room("MANOJ PRINTERS", "#C2185B", "boxes", seed=20, mode="night" if mode == "night" else "day",
                  back_items="frames", theme="beige", floor="tiles", wood="walnut")
    s = ""
    # offset printing machine (right side, big): body, rollers, paper feed, red lamp
    x0, y0 = 600, 820
    s += (f'<rect x="{x0}" y="{y0}" width="380" height="430" rx="18" fill="#5E7A8C" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="{x0+20}" y="{y0+30}" width="340" height="150" rx="12" fill="#3E5566" stroke="{OL}" stroke-width="4"/>')
    for k in range(3):
        s += f'<rect x="{x0+40}" y="{y0+50+k*42}" width="300" height="30" rx="15" fill="#2B2B30" stroke="#8A949C" stroke-width="3"/>'
    s += (f'<rect x="{x0-60}" y="{y0+210}" width="200" height="20" fill="#FBF7EE" stroke="{OL}" stroke-width="3" transform="rotate(-8 {x0+40} {y0+220})"/>'
          f'<rect x="{x0+30}" y="{y0+260}" width="320" height="120" rx="10" fill="#4A6274" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="{x0+80}" cy="{y0+320}" r="22" fill="#2E8B57" stroke="{OL}" stroke-width="3"/><circle cx="{x0+140}" cy="{y0+320}" r="22" fill="#C8323A" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="{x0+300}" y="{y0-70}" width="40" height="70" fill="#2B2B30" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="{x0+320}" cy="{y0-86}" r="26" fill="{"#FF2D2D" if lamp else "#6E2020"}" stroke="{OL}" stroke-width="4"/>')
    # paper reams on the left, stacked cards on a table
    for k in range(5):
        s += f'<rect x="80" y="{1150-k*46}" width="200" height="44" fill="#FBF7EE" stroke="{OL}" stroke-width="3"/><rect x="80" y="{1150-k*46}" width="200" height="12" fill="#E9B44C"/>'
    if board:
        s += (f'<rect x="300" y="440" width="300" height="190" rx="12" fill="#FFFFFF" stroke="{OL}" stroke-width="5"/>'
              f'<text x="450" y="500" font-family="{FONT}" font-weight="800" font-size="40" fill="#C8323A" text-anchor="middle">RUSH KAAM</text>'
              f'<text x="450" y="590" font-family="{FONT}" font-weight="800" font-size="76" fill="#1E1A18" text-anchor="middle">2x RATE</text>')
    img.alpha_composite(svg(s))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (20, 18, 50, 110)))
    if lamp:
        glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        g = svg(f'<circle cx="920" cy="734" r="260" fill="#FF2D2D" opacity="0.16"/><circle cx="920" cy="734" r="120" fill="#FF2D2D" opacity="0.2"/>')
        img.alpha_composite(g)
    return img

def counter_fg(top=1420, stacks=True):
    s = (f'<rect x="-10" y="{top}" width="1100" height="{1920-top}" fill="#7A5236" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top}" width="1100" height="24" fill="#9C6B45" stroke="{OL}" stroke-width="4"/>')
    if stacks:
        for k in range(4):
            x = 120 + k * 230
            for j in range(4):
                s += f'<rect x="{x}" y="{top-20-j*16}" width="150" height="16" fill="#FFF6E0" stroke="{OL}" stroke-width="2"/>'
            s += f'<rect x="{x+40}" y="{top-80}" width="70" height="14" fill="#C2185B"/>'
    return svg(s)

def wedding_card(date="12 FEB", wrong=True, w=620, h=420):
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="14" fill="#FFF6E0" stroke="#B8860B" stroke-width="8"/>'
         f'<rect x="34" y="34" width="{w-68}" height="{h-68}" rx="8" fill="none" stroke="#C2185B" stroke-width="3" stroke-dasharray="10 8"/>'
         f'<text x="{w/2}" y="110" font-family="{FONT}" font-weight="800" font-size="40" fill="#C2185B" text-anchor="middle">SHUBH VIVAH</text>'
         f'<text x="{w/2}" y="180" font-family="{FONT}" font-weight="700" font-size="34" fill="#5A3E2B" text-anchor="middle">Priya  weds  Rohan</text>'
         f'<text x="{w/2}" y="300" font-family="{FONT}" font-weight="800" font-size="76" fill="#1E1A18" text-anchor="middle">{date}</text>')
    if wrong:
        s += f'<ellipse cx="{w/2}" cy="276" rx="170" ry="66" fill="none" stroke="#E0312B" stroke-width="10"/>'
    s += f'<text x="{w/2}" y="370" font-family="{FONT}" font-size="28" fill="#5A3E2B" text-anchor="middle">Jaipur · shaam 7 baje</text>'
    return W2.svg(s, w, h)

def proof_slip(signed=0.0, w=560, h=380):
    s = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="12" fill="#FFFFFF" stroke="{OL}" stroke-width="5"/>'
         f'<text x="{w/2}" y="74" font-family="{FONT}" font-weight="800" font-size="44" fill="#2E8B57" text-anchor="middle">PROOF</text>'
         f'<text x="40" y="140" font-family="{FONT}" font-weight="700" font-size="30" fill="#3A2C24">Naam: Priya weds Rohan</text>'
         f'<text x="40" y="190" font-family="{FONT}" font-weight="700" font-size="30" fill="#3A2C24">Tareekh: 21 FEB</text>'
         f'<text x="40" y="240" font-family="{FONT}" font-weight="700" font-size="30" fill="#3A2C24">Jagah: Jaipur</text>'
         ''.join(f'<path d="M{w-80},{y-14} l12,12 l22,-26" stroke="#2E8B57" stroke-width="7" fill="none" stroke-linecap="round"/>' for y in (140, 190, 240)) +
         f'<path d="M40,320 H{w-40}" stroke="#C9CED3" stroke-width="3"/>'
         f'<text x="40" y="350" font-family="{FONT}" font-size="24" fill="#6B5E4E">Grahak ka sign</text>')
    if signed > 0:
        L = 300 * min(1, signed)
        pts = []
        for i in range(40):
            u = i / 39
            if u * 300 > L: break
            pts.append((220 + u * 300, 318 - 22 * math.sin(u * 14) * (1 - u * 0.5)))
        if len(pts) > 1:
            s += '<path d="M' + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '" stroke="#1F3F8C" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return W2.svg(s, w, h)

def clock_card(hh=9, w=300, h=300):
    s = (f'<circle cx="150" cy="150" r="130" fill="#FFFFFF" stroke="{OL}" stroke-width="8"/>'
         f'<line x1="150" y1="150" x2="{150+60*math.sin(hh/12*2*math.pi):.0f}" y2="{150-60*math.cos(hh/12*2*math.pi):.0f}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
         f'<line x1="150" y1="150" x2="150" y2="50" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
         f'<circle cx="150" cy="150" r="10" fill="#C8323A"/>')
    for k in range(12):
        a = k / 12 * 2 * math.pi
        s += f'<circle cx="{150+110*math.sin(a):.0f}" cy="{150-110*math.cos(a):.0f}" r="6" fill="{OL}"/>'
    return W2.svg(s, w, h)
