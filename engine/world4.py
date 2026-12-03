"""Sets for Ep10 (golgappa lane) and Ep11 (resin artists). Chaipter-style depth, DukaanDidi soft colours.
No brand / app names anywhere (owner rule)."""
import io, math, random
import cairosvg
from PIL import Image, ImageDraw
from world2 import svg, quad, lerp, PAL, OL, FONT, W, H

# --------------------------------------------------------------------- golgappa lane (exterior, perspective)
def gali_bg(mode="day", seed=11):
    """A narrow market lane receding to a vanishing point: two rows of houses/shops, balconies, wires, lamp posts,
    redoxide-tiled ground. mode: day / evening / night."""
    rng = random.Random(seed)
    VP = (540, 760)
    sky = {"day": ("#F6D9B8", "#FBEBD6"), "evening": ("#F0A882", "#F8D2B0"), "night": ("#28284A", "#4A3E64")}[mode]
    s = (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#sk)"/>')
    if mode == "night":
        for _ in range(40):
            s += f'<circle cx="{rng.randint(300, 780)}" cy="{rng.randint(20, 600)}" r="{rng.choice([2, 2, 3])}" fill="#FFF6DD" opacity="0.8"/>'
        s += '<circle cx="640" cy="200" r="46" fill="#FFF3C8"/><circle cx="660" cy="188" r="42" fill="#28284A"/>'
    # ground: redoxide tiles in perspective
    gcol, gcol2 = ("#C46A55", "#A9533F") if mode != "night" else ("#7E4A48", "#653A3A")
    s += quad([(0, H), (W, H), (VP[0] + 110, VP[1] + 160), (VP[0] - 110, VP[1] + 160)], gcol, sw=0)
    for k in range(-7, 8):
        xb = VP[0] + k * 16; xf = 540 + k * 170
        s += f'<path d="M{xb},{VP[1]+160} L{xf},{H}" stroke="{gcol2}" stroke-width="3"/>'
    for k in range(1, 9):
        y = VP[1] + 160 + (H - VP[1] - 160) * (k / 9) ** 1.7
        s += f'<path d="M0,{y:.0f} H{W}" stroke="{gcol2}" stroke-width="3"/>'
    # houses on each side: stacked facades shrinking towards VP
    walls = ["#F2C9A0", "#E6D2B0", "#CFE0D2", "#F3D7DC", "#E8DAB8", "#D8E2EE"]
    for side in (-1, 1):
        for i in range(6):
            t0, t1 = i / 6, (i + 1) / 6
            def X(t): return lerp(0 if side < 0 else W, VP[0] + side * 110, t ** 0.8)
            def Y(t, top): return lerp(top, VP[1] + (-260 if top < 900 else 160), t ** 0.8)
            xa, xb = X(t0), X(t1)
            ya_t, yb_t = Y(t0, 120 + 40 * (i % 2)), Y(t1, 120 + 40 * (i % 2))
            ya_b, yb_b = Y(t0, 1560), Y(t1, 1560)
            col = walls[(i * 2 + (side > 0)) % len(walls)]
            s += quad([(xa, ya_t), (xb, yb_t), (xb, yb_b), (xa, ya_b)], col, sw=2.5)
            # shop shutter / opening at ground level and a window above
            def P(u, v):  # u along facade (0..1), v vertical (0 top..1 bottom)
                x = lerp(xa, xb, u); yt = lerp(ya_t, yb_t, u); yb = lerp(ya_b, yb_b, u)
                return (x, lerp(yt, yb, v))
            sh = ["#A9B1B5", "#7FB8B0", "#D9774B", "#8E7CC3", "#E9B44C"][(i + (side > 0)) % 5]
            s += quad([P(0.12, 0.62), P(0.88, 0.62), P(0.88, 0.98), P(0.12, 0.98)], sh, sw=2)
            s += quad([P(0.08, 0.52), P(0.92, 0.52), P(0.92, 0.6), P(0.08, 0.6)], ["#D8423A", "#3E7A72", "#B5477A", "#E07B45"][i % 4], sw=2)
            lit = mode == "night" and rng.random() < 0.6
            s += quad([P(0.2, 0.18), P(0.8, 0.18), P(0.8, 0.42), P(0.2, 0.42)], "#FFD98A" if lit else ("#A9C8D6" if mode != "night" else "#3B4A70"), sw=2)
            s += quad([P(0.12, 0.44), P(0.88, 0.44), P(0.88, 0.47), P(0.12, 0.47)], "#7A6A5E", sw=1.5)
    # criss-cross wires + hanging bulbs
    wc = "#3A2E28" if mode != "night" else "#14141F"
    for k, (a, b, sag) in enumerate([(300, 380, 90), (360, 300, 70), (440, 470, 60)]):
        s += f'<path d="M-10,{a} Q540,{max(a, b) + sag} 1090,{b}" stroke="{wc}" stroke-width="3" fill="none"/>'
    for k in range(9):
        x = 120 + k * 105; y = 330 + 60 * math.sin(k / 8 * math.pi)
        s += (f'<path d="M{x},{y} V{y+30}" stroke="{wc}" stroke-width="2"/>'
              f'<circle cx="{x}" cy="{y+40}" r="11" fill="{"#FFE7A0" if mode != "day" else "#F4F1EA"}" stroke="{OL}" stroke-width="2"/>')
    # bunting
    for k in range(16):
        tt = (k + 0.5) / 16; x = tt * W; y = 250 + 70 * tt * (1 - tt) * 2
        s += f'<path d="M{x-16},{y} L{x+16},{y} L{x},{y+34} Z" fill="{[PAL["terra"], PAL["mustard"], PAL["teal"], PAL["pink"]][k % 4]}" stroke="{OL}" stroke-width="1.5"/>'
    s += ('<defs><radialGradient id="vg" cx="0.5" cy="0.45" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#2A1A20" stop-opacity="0.32"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    img = svg(s)
    if mode == "evening": img.alpha_composite(Image.new("RGBA", img.size, (255, 140, 70, 26)))
    if mode == "night": img.alpha_composite(Image.new("RGBA", img.size, (30, 30, 80, 40)))
    return img

def cart(x, top, board_text="", board_col="#D8423A", scale=1.0, empty_box=False, jars=3, party=False, board_dx=-170):
    """Golgappa thela as an SVG fragment at centre x, cart-top y. Glass box with puris, steel matkas, price board."""
    k = scale
    w = 520 * k
    s = ""
    # price board on a stick (behind the glass box)
    if board_text:
        bw = 300 * k; bx = x + board_dx * k
        s += (f'<rect x="{x-6*k}" y="{top-330*k}" width="{12*k}" height="{330*k}" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{x-bw/2}" y="{top-420*k}" width="{bw}" height="{120*k}" rx="{14*k}" fill="#FFFBF0" stroke="{board_col}" stroke-width="{8*k}"/>'
              f'<text x="{x}" y="{top-338*k}" font-family="{FONT}" font-weight="800" font-size="{64*k}" fill="{board_col}" text-anchor="middle">{board_text}</text>')
    # glass box
    s += (f'<rect x="{x-200*k}" y="{top-200*k}" width="{240*k}" height="{200*k}" rx="{8*k}" fill="#DCEFF4" fill-opacity="0.7" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{x-200*k},{top-200*k} L{x-80*k},{top-250*k} L{x+40*k},{top-200*k}" fill="#C9E4EC" stroke="{OL}" stroke-width="3"/>')
    if not empty_box:
        rng = random.Random(int(x))
        for r in range(4):
            for c in range(6):
                cx_ = x - 180 * k + c * 36 * k + (r % 2) * 14 * k; cy_ = top - 30 * k - r * 34 * k
                s += f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="{17*k:.1f}" fill="#E8B866" stroke="#B5823C" stroke-width="2"/>'
    # matkas (steel pots) with paani
    cols = ["#7FB8B0", "#E9B44C", "#D9774B", "#8E7CC3", "#8DB27C"]
    for j in range(jars):
        mx = x + 90 * k + j * 64 * k
        s += (f'<ellipse cx="{mx}" cy="{top-60*k}" rx="{30*k}" ry="{58*k}" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
              f'<ellipse cx="{mx}" cy="{top-116*k}" rx="{24*k}" ry="{8*k}" fill="{cols[j % 5] if party else "#9FC8A8"}" stroke="{OL}" stroke-width="2"/>')
    # cart body + wheels
    s += (f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{40*k}" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{x-w/2+10*k}" y="{top+40*k}" width="{w-20*k}" height="{170*k}" fill="{"#D9774B" if not party else "#B5477A"}" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{x-w/2+10*k},{top+90*k} H{x+w/2-10*k}" stroke="#FFF3DA" stroke-width="{6*k}" stroke-dasharray="{20*k} {14*k}"/>')
    s += (f'<text x="{x}" y="{top+170*k}" font-family="{FONT}" font-weight="800" font-size="{48*k}" fill="#FFF3DA" text-anchor="middle">'
          f'{"GOLGAPPA PARTY" if party else "PANI PURI"}</text>')
    for wx in (x - w / 2 + 70 * k, x + w / 2 - 70 * k):
        s += (f'<circle cx="{wx}" cy="{top+250*k}" r="{62*k}" fill="#4A4442" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="{wx}" cy="{top+250*k}" r="{30*k}" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>')
        for a in range(6):
            ang = a * math.pi / 3
            s += f'<path d="M{wx},{top+250*k} L{wx+58*k*math.cos(ang):.1f},{top+250*k+58*k*math.sin(ang):.1f}" stroke="{OL}" stroke-width="2"/>'
    return s

def carts_fg(left_board="", right_board="", top=1360, scale=0.82, left_x=270, right_x=810, empty_left=False):
    s = cart(left_x, top, left_board, "#3E7A72", scale, empty_left, board_dx=-150) + cart(right_x, top, right_board, "#D8423A", scale, board_dx=150)
    return svg(s)

def single_cart_fg(board="", x=540, top=1420, scale=1.25, party=False, empty=False, board_col="#3E7A72"):
    return svg(cart(x, top, board, board_col, scale, empty, jars=5 if party else 3, party=party))

def lamp_post(x=860):
    s = (f'<rect x="{x-12}" y="380" width="24" height="1200" fill="#4A4442" stroke="{OL}" stroke-width="3"/>'
         f'<path d="M{x},400 Q{x-60},360 {x-130},380" stroke="#4A4442" stroke-width="14" fill="none"/>'
         f'<path d="M{x-170},380 L{x-90},380 L{x-110},420 L{x-150},420 Z" fill="#4A4442" stroke="{OL}" stroke-width="3"/>'
         f'<ellipse cx="{x-130}" cy="425" rx="26" ry="10" fill="#FFE7A0"/>')
    return svg(s)

def party_bg():
    """Home living room decorated for a birthday / kitty party: balloons, paper bunting, banner (no brands)."""
    import world2 as W2
    img = W2.living_room("day")
    rng = random.Random(4)
    s = ""
    s += (f'<rect x="240" y="150" width="600" height="120" rx="16" fill="#FFFBF0" stroke="{OL}" stroke-width="4"/>'
          f'<text x="540" y="232" font-family="{FONT}" font-weight="800" font-size="64" fill="#B5477A" text-anchor="middle">HAPPY BIRTHDAY</text>')
    for k in range(18):
        tt = (k + 0.5) / 18; x = tt * W; y = 90 + 80 * tt * (1 - tt) * 2
        s += f'<path d="M{x-20},{y} L{x+20},{y} L{x},{y+44} Z" fill="{[PAL["terra"], PAL["mustard"], PAL["teal"], PAL["pink"], PAL["lav"]][k % 5]}" stroke="{OL}" stroke-width="2"/>'
    for (x, y, c) in [(90, 360, "#E59AA8"), (170, 300, "#7FB8B0"), (130, 450, "#E9B44C"), (960, 330, "#8E7CC3"), (1010, 420, "#D9774B"), (900, 440, "#7EA6D8")]:
        s += (f'<path d="M{x},{y+70} Q{x+10},{y+160} {x-6},{y+260}" stroke="#7A6A5E" stroke-width="2" fill="none"/>'
              f'<ellipse cx="{x}" cy="{y}" rx="52" ry="64" fill="{c}" stroke="{OL}" stroke-width="3"/>'
              f'<ellipse cx="{x-16}" cy="{y-22}" rx="10" ry="16" fill="#FFFFFF" opacity="0.5"/>')
    img.alpha_composite(svg(s))
    return img

def party_table_fg(top=1500):
    """Party table with cake + plates of golgappa in the foreground."""
    s = (f'<rect x="-20" y="{top}" width="1120" height="40" fill="#F2E6CF" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-20" y="{top+40}" width="1120" height="{1920-top}" fill="#E59AA8" stroke="{OL}" stroke-width="4"/>')
    for k in range(12):
        s += f'<path d="M{k*96},{top+40} q48,60 96,0" fill="#F2B4C0" stroke="{OL}" stroke-width="2"/>'
    s += (f'<rect x="760" y="{top-110}" width="200" height="110" rx="10" fill="#FBF6EC" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="760" y="{top-60}" width="200" height="16" fill="#E59AA8"/>'
          + "".join(f'<rect x="{790+j*44}" y="{top-160}" width="10" height="50" fill="{["#7FB8B0", "#E9B44C", "#8E7CC3"][j % 3]}"/><ellipse cx="{795+j*44}" cy="{top-168}" rx="6" ry="10" fill="#F6C445"/>' for j in range(4)))
    for px in (140, 380):
        s += f'<ellipse cx="{px}" cy="{top-14}" rx="100" ry="24" fill="#D7DEE4" stroke="{OL}" stroke-width="3"/>'
        for j in range(5):
            s += f'<circle cx="{px-60+j*30}" cy="{top-28}" r="16" fill="#E8B866" stroke="#B5823C" stroke-width="2"/>'
    return svg(s)

# --------------------------------------------------------------------- resin studios (interiors, Ep11)
def resin_room(owner="kavya", seed=21):
    """Home art studio: pegboard wall with tools, shelves of resin trays / clocks / coasters (ocean-wave pours),
    a window, fairy lights. Kavya's is cluttered + dusty; Riya's is bright with a phone tripod + ring light."""
    import world2 as W2
    theme, floor, wood = ("peach", "checker", "light") if owner == "kavya" else ("mint", "terrazzo", "white")
    img = W2.room("KAVYA ARTS" if owner == "kavya" else "RIYA RESIN", "#D9774B" if owner == "kavya" else "#3E7A72",
                  "resin", seed, "day", back_items="none", theme=theme, floor=floor, wood=wood)
    rng = random.Random(seed)
    from world2 import BX0, BY0, BX1, BY1
    s = ""
    # back wall: big wave-art pieces (resin ocean pours) + a round clock piece
    for k, (x, y, w, h) in enumerate([(BX0 + 60, BY0 + 200, 200, 140), (BX0 + 300, BY0 + 190, 230, 160)]):
        s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#F4EEE2" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{x+10},{y+h*0.55} Q{x+w*0.3},{y+h*0.35} {x+w*0.55},{y+h*0.55} T{x+w-10},{y+h*0.5} V{y+h-10} H{x+10} Z" fill="#3E86B8"/>'
              f'<path d="M{x+10},{y+h*0.55} Q{x+w*0.3},{y+h*0.35} {x+w*0.55},{y+h*0.55} T{x+w-10},{y+h*0.5}" stroke="#FFFFFF" stroke-width="7" fill="none"/>'
              f'<path d="M{x+10},{y+h*0.7} Q{x+w*0.4},{y+h*0.6} {x+w-10},{y+h*0.72}" stroke="#7FC4E8" stroke-width="5" fill="none"/>')
    cx, cy = BX0 + 160, BY0 + 470
    s += (f'<circle cx="{cx}" cy="{cy}" r="70" fill="#E9F4F8" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{cx-70},{cy+10} Q{cx-20},{cy-20} {cx+30},{cy+10} T{cx+70},{cy}" fill="#5BA3C9" stroke="#FFFFFF" stroke-width="4"/>'
          f'<path d="M{cx},{cy} L{cx},{cy-44} M{cx},{cy} L{cx+30},{cy+10}" stroke="{OL}" stroke-width="5"/>')
    if owner == "riya":
        # phone on tripod + ring light (making process videos)
        rx, ry = BX1 - 150, BY0 + 300
        s += (f'<circle cx="{rx}" cy="{ry}" r="80" fill="none" stroke="#FFF6D8" stroke-width="20"/><circle cx="{rx}" cy="{ry}" r="80" fill="none" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="{rx-22}" y="{ry-40}" width="44" height="80" rx="8" fill="#2B2B33" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{rx},{ry+80} L{rx-70},{ry+420} M{rx},{ry+80} L{rx+70},{ry+420} M{rx},{ry+80} V{ry+420}" stroke="#4A4442" stroke-width="7"/>')
    else:
        # dusty cupboard with unsold stock
        x0, y0 = BX1 - 250, BY0 + 170
        s += (f'<rect x="{x0}" y="{y0}" width="220" height="460" fill="#C9A27A" stroke="{OL}" stroke-width="4"/>'
              + "".join(f'<rect x="{x0+12}" y="{y0+12+r*110}" width="196" height="96" fill="#EDE2CF" stroke="{OL}" stroke-width="2"/>'
                        + "".join(f'<rect x="{x0+20+c*62}" y="{y0+30+r*110}" width="54" height="70" rx="6" fill="{["#5BA3C9", "#E59AA8", "#7FB8B0"][(r+c) % 3]}" stroke="{OL}" stroke-width="2"/>' for c in range(3))
                        for r in range(4)))
        for _ in range(26):
            s += f'<circle cx="{x0+rng.randint(10, 210)}" cy="{y0+rng.randint(10, 450)}" r="2.5" fill="#9C8F80" opacity="0.7"/>'
    img.alpha_composite(svg(s))
    return img

def worktable_fg(top=1320, owner="kavya"):
    """Foreground worktable: silicone moulds, cups of pigment, a heat gun, a finished tray."""
    s = (f'<rect x="-20" y="{top}" width="1120" height="40" fill="#E9E2D6" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-20" y="{top+40}" width="1120" height="{1920-top}" fill="{"#C9A27A" if owner == "kavya" else "#D6E8E2"}" stroke="{OL}" stroke-width="4"/>')
    for k, c in enumerate(["#3E86B8", "#E59AA8", "#E9B44C", "#FFFFFF"]):
        x = 90 + k * 70
        s += (f'<path d="M{x-24},{top-70} L{x+24},{top-70} L{x+20},{top} L{x-20},{top} Z" fill="#F4F1EA" fill-opacity="0.8" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M{x-22},{top-40} L{x+22},{top-40} L{x+20},{top} L{x-20},{top} Z" fill="{c}"/>')
    s += (f'<rect x="420" y="{top-40}" width="260" height="40" rx="8" fill="#8E7CC3" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="740" y="{top-34}" width="250" height="34" rx="6" fill="#F4EEE2" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M750,{top-10} Q820,{top-34} 880,{top-14} T985,{top-18}" stroke="#3E86B8" stroke-width="10" fill="none"/>')
    return svg(s)
