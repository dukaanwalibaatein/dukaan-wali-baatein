"""Rigged flat-vector characters (front view) for Dukaan Wali Baatein.
Style: rounded heads, blush cheeks, thick dark outline, puffy sleeves, full body.
Canvas 400x1000, feet on y=985. Pose params are angles in degrees.
"""
import cairosvg, io, math
from functools import lru_cache
from PIL import Image

OL = "#33261F"; SW = 4.6
CW, CH = 400, 1000

def _q(v, step=1.0):  # quantize for caching
    return round(v / step) * step

# ---------------- faces ----------------
def eyes(state="open", look=0.0, glasses=False):
    s = ""
    for cx in (163, 237):
        if state == "blink":
            s += f'<path d="M{cx-18},223 Q{cx},231 {cx+18},223" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        elif state == "happy":
            s += f'<path d="M{cx-18},227 Q{cx},211 {cx+18},227" stroke="{OL}" stroke-width="5.5" fill="none" stroke-linecap="round"/>'
        elif state == "sad":
            s += (f'<ellipse cx="{cx}" cy="224" rx="18" ry="13" fill="#FFFDF8" stroke="{OL}" stroke-width="3.5"/>'
                  f'<circle cx="{cx+look}" cy="228" r="8.5" fill="#2A1D17"/>'
                  f'<path d="M{cx-20},214 L{cx+20},214 L{cx+20},220 Q{cx},216 {cx-20},220 Z" fill="{OL}" opacity="0.0"/>')
        else:
            s += (f'<ellipse cx="{cx}" cy="223" rx="19" ry="16" fill="#FFFDF8" stroke="{OL}" stroke-width="3.5"/>'
                  f'<circle cx="{cx+look}" cy="224" r="9.5" fill="#2A1D17"/><circle cx="{cx+look+3.5}" cy="220" r="3" fill="#fff"/>')
    if glasses:
        s += ('<circle cx="163" cy="223" r="30" fill="none" stroke="#3A2D25" stroke-width="5"/>'
              '<circle cx="237" cy="223" r="30" fill="none" stroke="#3A2D25" stroke-width="5"/>'
              '<path d="M193,220 Q200,214 207,220" stroke="#3A2D25" stroke-width="5" fill="none"/>')
    return s

def brows(kind, col):
    k = {"neutral": ((143, 194, 163, 189, 183, 194), (217, 194, 237, 189, 257, 194)),
         "happy": ((143, 192, 163, 183, 183, 190), (217, 190, 237, 183, 257, 192)),
         "sad": ((143, 194, 163, 192, 183, 184), (217, 184, 237, 192, 257, 194)),
         "angry": ((143, 186, 163, 190, 183, 200), (217, 200, 237, 190, 257, 186)),
         "up": ((143, 184, 163, 176, 183, 183), (217, 183, 237, 176, 257, 184))}[kind]
    s = ""
    for (x1, y1, x2, y2, x3, y3) in k:
        s += f'<path d="M{x1},{y1} Q{x2},{y2} {x3},{y3}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return s

def mouth(kind):
    if kind == "talk1":
        return ('<path d="M180,284 Q200,306 220,284 Q200,292 180,284 Z" fill="#7A2430" stroke="#2B211C" stroke-width="4.5" stroke-linejoin="round"/>')
    if kind == "talk2":
        return ('<path d="M174,280 Q200,322 226,280 Q200,290 174,280 Z" fill="#7A2430" stroke="#2B211C" stroke-width="4.5" stroke-linejoin="round"/>'
                '<path d="M180,282 L220,282 L217,289 Q200,292 183,289 Z" fill="#FFFFFF"/>'
                '<ellipse cx="200" cy="304" rx="11" ry="5" fill="#E46A6A"/>')
    if kind == "talk3":
        return ('<ellipse cx="200" cy="294" rx="17" ry="19" fill="#7A2430" stroke="#2B211C" stroke-width="4.5"/>'
                '<ellipse cx="200" cy="304" rx="10" ry="6" fill="#E46A6A"/>')
    if kind == "grin":
        return ('<path d="M168,280 Q200,326 232,280 Z" fill="#7A2430" stroke="#2B211C" stroke-width="4.5" stroke-linejoin="round"/>'
                '<path d="M172,282 L228,282 L224,292 Q200,296 176,292 Z" fill="#FFFFFF"/>'
                '<ellipse cx="200" cy="305" rx="14" ry="6" fill="#E46A6A"/>')
    if kind == "sad":
        return '<path d="M178,300 Q200,284 222,300" stroke="#2B211C" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if kind == "o":
        return '<ellipse cx="200" cy="292" rx="11" ry="13" fill="#7A2430" stroke="#2B211C" stroke-width="4"/>'
    if kind == "flat":
        return '<path d="M182,292 L218,292" stroke="#2B211C" stroke-width="5" stroke-linecap="round"/>'
    if kind == "smirk":
        return '<path d="M180,292 Q205,302 224,284" stroke="#2B211C" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return '<path d="M176,284 Q200,306 224,284" stroke="#2B211C" stroke-width="5" fill="none" stroke-linecap="round"/>'  # smile

# ---------------- body parts ----------------
def arm(side, a1, a2, sleeve, skin, w, long_sleeve=False, prop=""):
    """side -1 left, +1 right. a1: raise outward/forward (deg). a2: elbow bend toward body (deg)."""
    sx = 200 + side * 112 * w; sy = 392
    r1 = a1 * (-side) * -1 if side < 0 else -a1   # left: +a1 (cw) moves out-left; right: -a1
    r1 = a1 if side < 0 else -a1
    r2 = -a2 if side < 0 else a2
    L1, L2 = 150, 135
    lower_fill = sleeve if long_sleeve else skin
    tot = r1 + r2
    p = ""
    if prop:
        p = f'<g transform="translate({sx},{sy+L1+L2}) rotate({-tot})">{prop}</g>'
    return (f'<g transform="rotate({r1:.1f},{sx},{sy})">'
            f'<rect x="{sx-27}" y="{sy-18}" width="54" height="{L1+30}" rx="27" fill="{sleeve}" stroke="{OL}" stroke-width="{SW}"/>'
            f'<g transform="rotate({r2:.1f},{sx},{sy+L1})">'
            f'<rect x="{sx-23}" y="{sy+L1-22}" width="46" height="{L2+22}" rx="23" fill="{lower_fill}" stroke="{OL}" stroke-width="{SW}"/>'
            + (f'<rect x="{sx-26}" y="{sy+L1-26}" width="52" height="34" rx="14" fill="{sleeve}" stroke="{OL}" stroke-width="{SW}"/>' if not long_sleeve else "") +
            f'<circle cx="{sx}" cy="{sy+L1+L2}" r="25" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
            f'</g></g>'), (sx, sy, L1, L2, r1, r2, p)

def legs(lift_l, lift_r, rot_l, rot_r, pants, shoes, w=1.0):
    s = ""
    for side, lift, rot in ((-1, lift_l, rot_l), (1, lift_r, rot_r)):
        hx = 200 + side * 44 * w; hy = 630
        L = 300 - lift
        s += (f'<g transform="rotate({rot:.1f},{hx},{hy})">'
              f'<rect x="{hx-36}" y="{hy}" width="72" height="{L}" rx="14" fill="{pants}" stroke="{OL}" stroke-width="{SW}"/>'
              f'<ellipse cx="{hx+side*8}" cy="{hy+L+2}" rx="50" ry="24" fill="{shoes}" stroke="{OL}" stroke-width="{SW}"/>'
              f'</g>')
    return s

# ---------------- props ----------------
PROPS = {
    "phone": ('<g transform="rotate(180)"><rect x="-22" y="-10" width="44" height="78" rx="9" fill="#26262E" stroke="#2B211C" stroke-width="4"/>'
              '<rect x="-17" y="-4" width="34" height="62" rx="5" fill="#8FD3FF"/>'
              '<rect x="-12" y="4" width="24" height="18" rx="3" fill="#FF7A9A"/><rect x="-12" y="28" width="24" height="18" rx="3" fill="#FFD166"/></g>'),
    "plate": ('<ellipse cx="0" cy="-20" rx="62" ry="16" fill="#D7DEE4" stroke="#2B211C" stroke-width="4"/>'
              '<path d="M-30,-26 L-8,-66 L14,-26 Z" fill="#E0A646" stroke="#2B211C" stroke-width="4" stroke-linejoin="round"/>'
              '<path d="M2,-26 L24,-62 L44,-26 Z" fill="#D99A3A" stroke="#2B211C" stroke-width="4" stroke-linejoin="round"/>'),
    "rag": ('<path d="M-30,-10 Q0,-30 30,-8 L26,34 Q0,20 -28,30 Z" fill="#E8EEF2" stroke="#2B211C" stroke-width="4"/>'
            '<path d="M-18,4 L18,6 M-16,18 L16,20" stroke="#9FB3C2" stroke-width="4"/>'),
    "camera": ('<rect x="-44" y="-6" width="88" height="56" rx="10" fill="#2B2B2E" stroke="#2B211C" stroke-width="4"/>'
               '<rect x="-30" y="-18" width="26" height="14" rx="3" fill="#2B2B2E" stroke="#2B211C" stroke-width="3"/>'
               '<circle cx="6" cy="22" r="20" fill="#55595F" stroke="#2B211C" stroke-width="4"/><circle cx="6" cy="22" r="10" fill="#8FD3FF"/>'
               '<circle cx="34" cy="6" r="4" fill="#D8423A"/>'),
    "file": ('<rect x="-40" y="-60" width="80" height="100" rx="6" fill="#F4F1EA" stroke="#2B211C" stroke-width="4"/>'
             '<path d="M-26,-36 H26 M-26,-16 H26 M-26,4 H14" stroke="#9AA3A8" stroke-width="4"/>'),
    "bag": ('<path d="M-30,0 L30,0 L36,80 L-36,80 Z" fill="#C88A4A" stroke="#2B211C" stroke-width="4"/>'
            '<path d="M-18,0 Q0,-36 18,0" stroke="#2B211C" stroke-width="5" fill="none"/>'),
}

# ---------------- characters ----------------
def hair_pappu():
    return ('<path d="M104,236 Q92,128 168,112 Q200,92 240,110 Q300,118 298,236 Q290,176 262,166 Q246,150 226,168 Q204,148 184,168 Q160,154 140,176 Q114,190 104,236 Z" fill="#1E1919" stroke="#2B211C" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M150,120 l-10,-18 l22,10 M206,104 l2,-20 l14,18 M252,116 l14,-14 l2,22" fill="#1E1919" stroke="#2B211C" stroke-width="5" stroke-linejoin="round"/>')
def hair_munna():
    return ('<path d="M102,232 Q96,116 200,108 Q300,104 300,226 Q294,170 256,156 Q220,146 186,160 Q150,150 128,176 Q108,196 102,232 Z" fill="#231C1C" stroke="#2B211C" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M170,112 Q156,140 186,160" stroke="#3E3434" stroke-width="5" fill="none"/>')
def hair_sharma():
    return ('<path d="M104,262 Q96,196 120,166 L138,176 Q124,210 126,268 Z" fill="#BDB7B1" stroke="#2B211C" stroke-width="4"/>'
            '<path d="M296,262 Q304,196 280,166 L262,176 Q276,210 274,268 Z" fill="#BDB7B1" stroke="#2B211C" stroke-width="4"/>'
            '<path d="M168,130 Q200,120 232,130" stroke="#E6B08E" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.8"/>')
def hair_spiky():
    return ('<path d="M104,232 Q96,140 140,118 L150,92 L170,112 L190,86 L208,110 L232,88 L244,114 L270,98 L272,126 Q304,150 298,232 Q286,172 200,160 Q116,172 104,232 Z" fill="#1E1919" stroke="#2B211C" stroke-width="5" stroke-linejoin="round"/>')
def hair_curly():
    s = '<path d="M104,236 Q92,128 200,112 Q308,128 296,236 Q284,170 200,158 Q116,170 104,236 Z" fill="#1E1919" stroke="#2B211C" stroke-width="5"/>'
    for x, y in [(120, 160), (150, 128), (190, 112), (232, 116), (270, 136), (290, 172)]:
        s += f'<circle cx="{x}" cy="{y}" r="26" fill="#1E1919" stroke="#2B211C" stroke-width="5"/>'
    return s
def hair_bun():
    return ('<circle cx="200" cy="96" r="40" fill="#1E1919" stroke="#2B211C" stroke-width="5"/>'
            '<path d="M102,250 Q92,120 200,112 Q308,120 298,250 Q288,170 200,156 Q112,170 102,250 Z" fill="#1E1919" stroke="#2B211C" stroke-width="5"/>'
            '<path d="M200,114 L200,160" stroke="#3A3030" stroke-width="4"/>')

def hair_side():
    return ('<path d="M104,236 Q90,120 196,106 Q296,100 300,214 Q290,150 230,140 Q170,150 140,190 Q118,206 104,236 Z" fill="#1A1414" stroke="#2B211C" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M150,120 Q230,96 290,150 Q240,124 180,140 Z" fill="#2E2626"/>')
def hair_aunty():
    return ('<circle cx="296" cy="200" r="44" fill="#231C1C" stroke="#2B211C" stroke-width="5"/>'
            '<path d="M102,256 Q90,118 200,108 Q310,118 298,256 Q292,176 236,152 Q200,170 164,152 Q108,176 102,256 Z" fill="#231C1C" stroke="#2B211C" stroke-width="5"/>'
            '<path d="M200,110 L200,152" stroke="#C8323A" stroke-width="6"/>')
def beard():
    return '<path d="M118,250 Q128,330 200,346 Q272,330 282,250 Q270,300 238,300 Q220,286 200,292 Q180,286 162,300 Q130,300 118,250 Z" fill="#1A1414" stroke="#2B211C" stroke-width="3"/>'
def must_pappu():
    return '<path d="M156,272 Q178,258 200,268 Q222,258 244,272 Q256,282 262,272 Q254,292 234,284 Q216,278 200,282 Q184,278 166,284 Q146,292 138,272 Q144,282 156,272 Z" fill="#1E1919" stroke="#2B211C" stroke-width="3"/>'
def must_sharma():
    return '<path d="M164,272 Q200,252 236,272 Q222,286 200,278 Q178,286 164,272 Z" fill="#CFCAC4" stroke="#2B211C" stroke-width="3"/>'

CHARS = {
    "pappu":  dict(skin="#C68A5E", shirt="#E8743B", pants="#6E5A4C", shoes="#4A2F20", w=1.18, hair=hair_pappu, bcol="#1E1919",
                   kurta=True, stubble=True, must=must_pappu, gamchha=True),
    "munna":  dict(skin="#D79C6C", shirt="#2E9E96", pants="#2C3550", shoes="#3A2A20", w=1.0, hair=hair_munna, bcol="#231C1C", apron=True),
    "sharma": dict(skin="#C98E66", shirt="#F4F1EA", pants="#7A5C43", shoes="#2E241D", w=1.02, hair=hair_sharma, bcol="#9C9690",
                   glasses=True, must=must_sharma, sweater="#C9A979", long_sleeve=True),
    "rohit":  dict(skin="#C98A5E", shirt="#5B7FD8", pants="#3B3A44", shoes="#2E241D", w=0.98, hair=hair_spiky, bcol="#1E1919", strap=True),
    "kabir":  dict(skin="#B97A52", shirt="#1F4D45", pants="#E8DCC4", shoes="#5A3A26", w=1.02, hair=hair_side, bcol="#1A1414", beard=True, jacket="#C8A15A"),
    "aunty":  dict(skin="#D29A70", shirt="#C2185B", pants="#9E1247", shoes="#7A3B2E", w=1.14, hair=hair_aunty, bcol="#231C1C", woman=True, bindi=True, dupatta="#F2C230"),
    "x_red":    dict(skin="#B8774E", shirt="#E0453A", pants="#2C3550", shoes="#3A2A20", w=1.0, hair=hair_spiky, bcol="#1E1919"),
    "x_green":  dict(skin="#8E5B3C", shirt="#3FA34D", pants="#3D3A3A", shoes="#3A2A20", w=1.0, hair=hair_curly, bcol="#1E1919"),
    "x_yellow": dict(skin="#D9A57A", shirt="#F2C230", pants="#6E5A40", shoes="#3A2A20", w=1.0, hair=hair_munna, bcol="#231C1C", glasses=True),
    "x_purple": dict(skin="#A86B47", shirt="#7B4FB8", pants="#2C3550", shoes="#3A2A20", w=1.0, hair=hair_curly, bcol="#1E1919"),
    "x_woman":  dict(skin="#C98A60", shirt="#E85D8F", pants="#F2D27A", shoes="#7A3B2E", w=0.96, hair=hair_bun, bcol="#1E1919", woman=True),
    "x_blue":   dict(skin="#C68A5E", shirt="#3B7DD8", pants="#3D3A3A", shoes="#3A2A20", w=1.0, hair=hair_spiky, bcol="#1E1919"),
}

def character_svg(name, la1=6, la2=0, ra1=6, ra2=0, lprop="", rprop="", lift_l=0, lift_r=0, rot_l=0, rot_r=0,
                  tilt=0, eye="open", look=0, brow="neutral", mth="smile", pocket_phone=False, shade=False):
    c = CHARS[name]; w = c["w"]; skin = c["skin"]
    s = legs(lift_l, lift_r, rot_l, rot_r, c["pants"], c["shoes"], w)
    # torso
    x0, x1 = 200 - 100 * w, 200 + 100 * w
    bottom = 760 if c.get("kurta") or c.get("woman") else 648
    s += (f'<path d="M{200-60*w},362 Q{200-118*w},366 {200-112*w},410 L{200-104*w},{bottom} Q200,{bottom+10} {200+104*w},{bottom} '
          f'L{200+112*w},410 Q{200+118*w},366 {200+60*w},362 Z" fill="{c["shirt"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c.get("sweater"):
        s += (f'<path d="M{200-78*w},372 L200,470 L{200+78*w},372 Q{200+100*w},400 {200+96*w},640 L{200-96*w},640 Q{200-100*w},400 {200-78*w},372 Z" fill="{c["sweater"]}" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{200-94*w},622 L{200+94*w},622" stroke="#A88A5E" stroke-width="9"/>')
    # neck + V
    s += (f'<rect x="174" y="318" width="52" height="60" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
          f'<path d="M168,362 L200,{404 if not c.get("sweater") else 396} L232,362 Z" fill="{skin}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    if c.get("kurta"):
        s += (f'<path d="M200,404 L200,520" stroke="{OL}" stroke-width="4"/><circle cx="200" cy="440" r="5" fill="{OL}"/><circle cx="200" cy="480" r="5" fill="{OL}"/>')
    if c.get("woman"):
        s += f'<path d="M{200-110*w},400 Q200,500 {200+110*w},400 L{200+112*w},450 Q200,560 {200-112*w},450 Z" fill="#F7D774" stroke="{OL}" stroke-width="4"/>'
    if c.get("apron"):
        s += (f'<path d="M150,470 L250,470 L262,770 L138,770 Z" fill="#FBF7EE" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M156,470 L176,372 M244,470 L224,372" stroke="#FBF7EE" stroke-width="10"/>'
              f'<rect x="170" y="600" width="60" height="44" rx="8" fill="#EFE5D2" stroke="{OL}" stroke-width="3.5"/>')
    elif not c.get("kurta") and not c.get("woman"):
        s += (f'<rect x="{200-104*w}" y="626" width="{208*w}" height="22" fill="#3A2E2A" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="188" y="624" width="24" height="26" rx="4" fill="#C9A44A" stroke="{OL}" stroke-width="3"/>')
    if c.get("jacket"):
        s += (f'<path d="M{200-104*w},410 L{200-60*w},366 L{200-20*w},470 L{200-30*w},648 L{200-104*w},648 Z" fill="{c["jacket"]}" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{200+104*w},410 L{200+60*w},366 L{200+20*w},470 L{200+30*w},648 L{200+104*w},648 Z" fill="{c["jacket"]}" stroke="{OL}" stroke-width="4"/>')
    if c.get("strap"):
        s += (f'<path d="M{200-70*w},372 L{200+60*w},560" stroke="#2B2B2E" stroke-width="12"/>'
              f'<rect x="{200+30*w}" y="540" width="70" height="46" rx="8" fill="#2B2B2E" stroke="{OL}" stroke-width="3"/><circle cx="{200+66*w}" cy="563" r="14" fill="#55595F" stroke="{OL}" stroke-width="3"/>')
    if c.get("dupatta"):
        s += f'<path d="M{200+40*w},372 Q{200+130*w},420 {200+96*w},740 L{200+60*w},740 Q{200+90*w},480 {200+20*w},380 Z" fill="{c["dupatta"]}" stroke="{OL}" stroke-width="4"/>'
    if pocket_phone:
        s += f'<rect x="{200+40*w}" y="440" width="34" height="50" rx="6" fill="#26262E" stroke="{OL}" stroke-width="3"/>'
    if c.get("gamchha"):
        s += (f'<path d="M{200-110*w},380 Q{200-70*w},360 {200-40*w},372 L{200-58*w},560 L{200-98*w},552 Z" fill="#C8323A" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M{200-100*w},420 L{200-50*w},428 M{200-102*w},470 L{200-54*w},478 M{200-102*w},520 L{200-56*w},528" stroke="#F4EFE4" stroke-width="6"/>')
    if shade:
        bottom_ = 760 if c.get("kurta") or c.get("woman") else 648
        s += (f'<path d="M{200+30*w},372 Q{200+108*w},380 {200+110*w},420 L{200+104*w},{bottom_} Q{200+60*w},{bottom_+6} {200+40*w},{bottom_} Q{200+70*w},560 {200+30*w},372 Z" fill="#0A1030" opacity="0.13"/>'
              f'<ellipse cx="200" cy="372" rx="44" ry="16" fill="#0A1030" opacity="0.18"/>'
              f'<path d="M{200+44*w},640 L{200+80*w},640 L{200+80*w},930 L{200+44*w},930 Z" fill="#0A1030" opacity="0.10"/>')
    # arms
    ls = c.get("long_sleeve", False)
    a_l, info_l = arm(-1, la1, la2, c["shirt"], skin, w, ls, PROPS.get(lprop, ""))
    a_r, info_r = arm(1, ra1, ra2, c["shirt"], skin, w, ls, PROPS.get(rprop, ""))
    s += a_l + a_r
    # props in hands (drawn after arms, upright)
    for (sx, sy, L1, L2, r1, r2, p) in (info_l, info_r):
        if p:
            # hand position after rotations
            a = math.radians(r1); ex = sx - L1 * math.sin(a); ey = sy + L1 * math.cos(a)
            b = math.radians(r1 + r2); hx = ex - L2 * math.sin(b); hy = ey + L2 * math.cos(b)
            s += p.replace(f'translate({sx},{sy+L1+L2}) rotate({-(r1+r2)})', f'translate({hx:.1f},{hy:.1f})')
    # head
    hd = (f'<ellipse cx="104" cy="230" rx="16" ry="24" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
          f'<ellipse cx="296" cy="230" rx="16" ry="24" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
          f'<path d="M106,214 Q104,104 200,104 Q296,104 294,214 Q296,300 246,322 Q200,340 154,322 Q104,300 106,214 Z" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>')
    if c.get("beard"):
        hd += beard()
    if c.get("stubble"):
        hd += '<path d="M120,262 Q140,318 200,328 Q260,318 280,262 Q262,300 200,306 Q138,300 120,262 Z" fill="#8A5A3A" opacity="0.28"/>'
    if shade:
        hd += '<path d="M250,120 Q296,140 294,214 Q296,300 246,322 Q272,280 270,220 Q268,160 250,120 Z" fill="#0A1030" opacity="0.08"/>'
    hd += c["hair"]()
    if shade and name != "sharma":
        hd += '<path d="M150,140 Q190,118 236,124" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="9" fill="none" stroke-linecap="round"/>'
    if shade and name == "sharma":
        hd += '<ellipse cx="180" cy="135" rx="30" ry="12" fill="#FFFFFF" opacity="0.3"/>'
    hd += ('<ellipse cx="146" cy="262" rx="20" ry="11" fill="#EE8778" opacity="0.55"/>'
           '<ellipse cx="254" cy="262" rx="20" ry="11" fill="#EE8778" opacity="0.55"/>')
    hd += eyes(eye, look, c.get("glasses", False)) + brows(brow, c["bcol"])
    if c.get("bindi"):
        hd += '<circle cx="200" cy="196" r="7" fill="#C8323A"/>'
    hd += '<path d="M197,236 Q188,258 202,260" stroke="#2B211C" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    hd += (f'<g transform="translate(0,16)">{mouth(mth)}</g>' if c.get("must") else mouth(mth))
    if c.get("must"): hd += c["must"]()
    s += f'<g transform="rotate({tilt:.1f},200,330) translate(200,330) scale(1.12) translate(-200,-330)">{hd}</g>'
    return s

@lru_cache(maxsize=260)
def _render(name, scale, key):
    kw = dict(key)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(800*scale)}" height="{int(1280*scale)}" viewBox="-200 -200 800 1280">'
           f'{character_svg(name, **kw)}</svg>')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")

def render(name, scale=1.0, **kw):
    """Returns RGBA image; canvas has 40px padding (scaled) around the 400x1000 rig."""
    for k in ("la1", "la2", "ra1", "ra2", "rot_l", "rot_r", "tilt"):
        if k in kw: kw[k] = _q(kw[k], 1.5)
    for k in ("lift_l", "lift_r", "look"):
        if k in kw: kw[k] = _q(kw[k], 2)
    return _render(name, round(scale, 3), tuple(sorted(kw.items())))

# --------------- motion helpers ---------------
def idle(t, seed=0.0):
    return dict(la1=6 + 2 * math.sin(t * 1.7 + seed), ra1=6 + 2 * math.sin(t * 1.7 + seed + 1), tilt=2.2 * math.sin(t * 1.1 + seed))

def walk(t, speed=1.0):
    ph = t * 2 * math.pi * 1.6 * speed
    s = math.sin(ph)
    return dict(lift_l=max(0, s) * 26, lift_r=max(0, -s) * 26, rot_l=-s * 5, rot_r=-s * 5,
                la1=8 + 14 * s, ra1=8 - 14 * s, la2=10, ra2=10, tilt=2.5 * s), abs(math.cos(ph)) * -9

def blink(t, off=0.0):
    return ((t + off) % 3.6) < 0.13


# ======================= SIDE VIEW (profile) =======================
def _shade(hexc, k=0.82):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % (int(r * k), int(g * k), int(b * k))

def side_svg(name, phase=0.0, facing=1, mood="happy", blink_=False, tilt=0.0, lprop=""):
    """Profile character facing right (facing=1); mirrored for facing=-1. phase in radians drives walk."""
    c = CHARS[name]; skin = c["skin"]; w = c["w"]
    sw = math.sin(phase); leg = 24 * sw; arm = 26 * sw
    bob = 0
    hx, hy = 200, 630
    def legsvg(ang, col, shoe):
        L = 300
        return (f'<g transform="rotate({ang:.1f},{hx},{hy})"><rect x="{hx-34}" y="{hy-10}" width="68" height="{L+10}" rx="16" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M{hx-36},{hy+L+18} Q{hx-38},{hy+L-14} {hx},{hy+L-14} Q{hx+60},{hy+L-12} {hx+66},{hy+L+18} Z" fill="{shoe}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/></g>')
    def armsvg(ang, col, sk, prop=""):
        sx, sy = 200, 400
        return (f'<g transform="rotate({ang:.1f},{sx},{sy})"><rect x="{sx-26}" y="{sy-20}" width="52" height="300" rx="26" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<rect x="{sx-24}" y="{sy+150}" width="48" height="140" rx="24" fill="{sk if not c.get("long_sleeve") else col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="{sx}" cy="{sy+292}" r="25" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>{prop}</g>')
    s = ""
    # back arm + back leg (darker)
    s += armsvg(-arm, _shade(c["shirt"]), _shade(skin))
    s += legsvg(-leg, _shade(c["pants"]), _shade(c["shoes"]))
    s += legsvg(leg, c["pants"], c["shoes"])
    # torso (profile)
    bottom = 760 if c.get("kurta") or c.get("woman") else 648
    tw = 78 * w
    s += (f'<path d="M{200-tw},380 Q{200-tw-8},368 {200-tw+30},360 L{200+tw-24},360 Q{200+tw+14},372 {200+tw+6},420 '
          f'Q{200+tw+16},540 {200+tw+4},{bottom} L{200-tw-2},{bottom} Q{200-tw-12},560 {200-tw},380 Z" fill="{c["shirt"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c.get("sweater"):
        s += f'<path d="M{200-tw+6},400 L{200+tw-4},400 Q{200+tw+8},520 {200+tw},640 L{200-tw+4},640 Q{200-tw-4},520 {200-tw+6},400 Z" fill="{c["sweater"]}" stroke="{OL}" stroke-width="4"/>'
    if c.get("apron"):
        s += f'<path d="M{200+tw-14},470 L{200+tw+10},470 L{200+tw+16},770 L{200+tw-10},770 Z" fill="#FBF7EE" stroke="{OL}" stroke-width="4"/>'
    if not c.get("kurta") and not c.get("woman") and not c.get("apron"):
        s += f'<rect x="{200-tw}" y="626" width="{2*tw}" height="22" fill="#3A2E2A" stroke="{OL}" stroke-width="3"/>'
    if c.get("woman"):
        s += f'<path d="M{200-tw},400 Q200,470 {200+tw},400 L{200+tw+6},450 Q200,530 {200-tw-4},450 Z" fill="#F7D774" stroke="{OL}" stroke-width="4"/>'
    if c.get("gamchha"):
        s += f'<path d="M{200-20},368 Q{200+10},360 {200+30},372 L{200+10},560 L{200-26},552 Z" fill="#C8323A" stroke="{OL}" stroke-width="4"/>'
    # neck
    s += f'<rect x="178" y="318" width="46" height="60" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
    # front arm
    pr = ""
    if lprop == "bag": pr = '<g transform="translate(200,700)">' + PROPS["bag"] + '</g>'
    s += armsvg(arm, c["shirt"], skin, pr)
    # head (profile, facing right)
    hd = (f'<path d="M110,214 Q108,104 204,104 Q292,104 300,196 L316,236 Q320,246 304,250 L300,262 Q306,290 268,318 Q226,338 168,326 Q114,300 110,214 Z" fill="{skin}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
          f'<ellipse cx="160" cy="232" rx="17" ry="25" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
          f'<path d="M156,222 Q166,232 156,244" stroke="{OL}" stroke-width="3" fill="none"/>')
    hc = c["bcol"] if name != "sharma" else "#BDB7B1"
    if name == "sharma":
        hd += f'<path d="M118,270 Q108,200 132,168 L150,176 Q136,210 140,276 Z" fill="#BDB7B1" stroke="{OL}" stroke-width="4"/>'
    elif name == "x_woman":
        hd += (f'<path d="M112,250 Q100,120 210,108 Q300,108 298,200 Q260,160 210,156 Q160,160 140,200 Q126,230 112,250 Z" fill="{hc}" stroke="{OL}" stroke-width="{SW}"/>'
               f'<circle cx="126" cy="150" r="40" fill="{hc}" stroke="{OL}" stroke-width="{SW}"/>')
    else:
        hd += f'<path d="M112,246 Q100,116 210,106 Q300,106 298,196 Q262,158 214,156 Q170,158 150,196 Q130,220 112,246 Z" fill="{hc}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
        if name in ("pappu", "x_red", "x_blue"):
            hd += f'<path d="M150,118 l-6,-26 l22,16 M200,104 l6,-26 l12,24 M248,112 l18,-18 l0,26" fill="{hc}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
    # eye
    if blink_:
        hd += f'<path d="M238,224 Q252,232 266,224" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif mood == "happy_eyes":
        hd += f'<path d="M238,228 Q252,212 266,228" stroke="{OL}" stroke-width="5.5" fill="none" stroke-linecap="round"/>'
    else:
        hd += (f'<ellipse cx="252" cy="223" rx="15" ry="16" fill="#FFFDF8" stroke="{OL}" stroke-width="3.5"/>'
               f'<circle cx="258" cy="224" r="8.5" fill="#2A1D17"/><circle cx="261" cy="220" r="2.6" fill="#fff"/>')
    if c.get("glasses"):
        hd += f'<circle cx="254" cy="223" r="27" fill="none" stroke="#3A2D25" stroke-width="5"/><path d="M227,222 L168,214" stroke="#3A2D25" stroke-width="5"/>'
    bk = {"sad": "M232,196 Q250,186 270,196", "worried": "M232,196 Q250,186 270,196"}.get(mood, "M232,192 Q252,182 272,190")
    hd += f'<path d="{bk}" stroke="{c["bcol"]}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    hd += '<ellipse cx="236" cy="266" rx="18" ry="10" fill="#EE8778" opacity="0.5"/>'
    if mood in ("sad", "worried"):
        hd += f'<path d="M266,300 Q280,292 292,300" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        hd += f'<path d="M262,292 Q280,304 296,290" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if c.get("must"):
        col = "#1E1919" if name == "pappu" else "#CFCAC4"
        hd += f'<path d="M264,272 Q290,262 306,272 Q300,286 284,282 Q272,284 264,272 Z" fill="{col}" stroke="{OL}" stroke-width="3"/>'
    s += f'<g transform="rotate({tilt:.1f},200,330) translate(200,330) scale(1.12) translate(-200,-330)">{hd}</g>'
    if facing < 0:
        s = f'<g transform="translate(400,0) scale(-1,1)">{s}</g>'
    return s

@lru_cache(maxsize=400)
def _render_side(name, scale, phase_q, facing, mood, blink_, tilt_q, lprop):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(800*scale)}" height="{int(1280*scale)}" viewBox="-200 -200 800 1280">'
           f'{side_svg(name, phase_q, facing, mood, blink_, tilt_q, lprop)}</svg>')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")

def render_side(name, scale, phase, facing=1, mood="happy", blink_=False, tilt=0.0, lprop=""):
    pq = round((phase % (2 * math.pi)) / (2 * math.pi) * 16) % 16 * (2 * math.pi / 16)
    return _render_side(name, round(scale, 3), pq, facing, mood, blink_, round(tilt / 1.5) * 1.5, lprop)
