"""v3 sets for 'Rani Bhabhi ka Dhaba' (owner review 7 Dec: better colours, much more background detail, real Indian trucks).
1920x1080, DukaanDidi soft palette, real-world scale (shed plane 150 px/m at y=760)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import world3 as W3
from world2 import OL, FONT
from land import svgL, LW, LH
import dhaba as Dh

PAL = {
 "night":   dict(sky=("#232A63", "#4B4689", "#C97A8E"), hill=("#3A3D78", "#4A4886"), field="#4A4A7E", gnd="#7A5452", gnd2="#684443",
                 road="#3D3B5C", line="#F4EDE0", wall="#3F8E80", wall2="#357A6E", roof="#9AA6B8", post="#7A4E34", tree=("#24504A", "#2E5F56", "#3A6E62"),
                 house=("#5B5490", "#6A63A0", "#4E4884"), win="#FFD98A", star=True, tint=(30, 20, 70, 30)),
 "day":     dict(sky=("#8FCBEA", "#BFE3F0", "#EEF6EE"), hill=("#9CC79A", "#7FB58A"), field="#E9C94E", gnd="#E2B77F", gnd2="#CFA06A",
                 road="#6E6A73", line="#FFFFFF", wall="#A8D8C4", wall2="#93C7B2", roof="#B8C2C9", post="#8A5A3B", tree=("#4E8A5E", "#5FA06C", "#74B47C"),
                 house=("#F2C9A0", "#E8DAB8", "#F3D7DC"), win="#A9C8D6", star=False, tint=None),
 "evening": dict(sky=("#E98A78", "#F5B58C", "#FBDDB5"), hill=("#B9869A", "#A87A8E"), field="#D9A85A", gnd="#D9A274", gnd2="#C48A5E",
                 road="#6A5F70", line="#FFF4E6", wall="#9CCDB8", wall2="#86BBA4", roof="#B4B4C0", post="#7A4E34", tree=("#5E7A5A", "#6E8A64", "#7E9A70"),
                 house=("#F2C9A0", "#E8DAB8", "#F3D7DC"), win="#FFD98A", star=False, tint=(255, 140, 90, 18)),
 "fog":     dict(sky=("#8C8FA8", "#A9ACC0", "#C9CBD8"), hill=("#9A9CB4", "#A8AAC0"), field="#B0A890", gnd="#A89A8A", gnd2="#988A7A",
                 road="#7A7884", line="#EDEAE4", wall="#9DB5AE", wall2="#8CA49C", roof="#B8BCC6", post="#7A5E4A", tree=("#7E9488", "#8AA094", "#96ACA0"),
                 house=("#C9C2C0", "#D2CAC6", "#BDB6B4"), win="#E8DDB8", star=False, tint=(225, 228, 238, 60)),
}

def sky(p, rng, moon=True):
    a, b, c = p["sky"]
    s = (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="0.55" stop-color="{b}"/>'
         f'<stop offset="1" stop-color="{c}"/></linearGradient></defs><rect width="{LW}" height="{LH}" fill="url(#sk)"/>')
    if p["star"]:
        for _ in range(110): s += f'<circle cx="{rng.randint(0, LW)}" cy="{rng.randint(0, 430)}" r="{rng.choice([1.2, 1.8, 2.4])}" fill="#FFF6DD" opacity="{rng.uniform(0.4, 0.95):.2f}"/>'
        if moon: s += '<circle cx="360" cy="140" r="46" fill="#FFF3C8"/><circle cx="380" cy="128" r="42" fill="#2D3270" opacity="0.35"/>'
    else:
        for k in range(5):  # soft clouds
            x, y = rng.randint(0, LW), rng.randint(60, 300); w = rng.randint(160, 300)
            s += f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*0.22:.0f}" fill="#FFFFFF" opacity="0.55"/><ellipse cx="{x+w*0.3:.0f}" cy="{y-w*0.12:.0f}" rx="{w*0.5:.0f}" ry="{w*0.2:.0f}" fill="#FFFFFF" opacity="0.6"/>'
    return s

def village(p, rng, y=560):
    """Far village: houses, a water tank on stilts, a mobile tower silhouette, trees."""
    s = ""
    for i in range(9):
        x = 80 + i * 95 + rng.randint(-20, 20); w = rng.randint(50, 80); h = rng.randint(34, 60)
        col = p["house"][i % 3]
        s += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{col}" stroke="{OL}" stroke-width="1.5" opacity="0.9"/>'
        s += f'<rect x="{x+w*0.3:.0f}" y="{y-h*0.6:.0f}" width="{w*0.18:.0f}" height="{h*0.25:.0f}" fill="{p["win"]}"/>'
    s += (f'<path d="M620,{y} L630,{y-110} M660,{y} L650,{y-110} M626,{y-60} L654,{y-60}" stroke="#5A5A70" stroke-width="3"/>'
          f'<rect x="612" y="{y-150}" width="56" height="44" rx="6" fill="{p["house"][1]}" stroke="{OL}" stroke-width="2"/>')
    for i in range(6):
        x = 40 + i * 140 + rng.randint(0, 40)
        s += f'<circle cx="{x}" cy="{y-30}" r="{rng.randint(22, 34)}" fill="{p["tree"][0]}" opacity="0.85"/>'
    return s

def neem(x, y, p, k=1.0, rng=None):
    rng = rng or random.Random(3)
    s = f'<path d="M{x-14*k},{y} Q{x-20*k},{y-200*k} {x-4*k},{y-380*k} L{x+22*k},{y-380*k} Q{x+18*k},{y-200*k} {x+26*k},{y} Z" fill="#7A5236" stroke="{OL}" stroke-width="4"/>'
    s += f'<path d="M{x},{y-300*k} Q{x-60*k},{y-360*k} {x-120*k},{y-380*k} M{x+10*k},{y-320*k} Q{x+70*k},{y-380*k} {x+120*k},{y-400*k}" stroke="#7A5236" stroke-width="{10*k}" fill="none"/>'
    for i in range(46):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 190 * k)
        cx = x + math.cos(a) * r * 1.1; cy = y - 440 * k + math.sin(a) * r * 0.55
        s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rng.uniform(34, 56)*k:.0f}" fill="{p["tree"][i % 3]}" stroke="{OL}" stroke-width="2"/>'
    return s

def truck2(x, y, k=1.0, body="#E9862E", cab="#3E86B8", rng=None):
    """Indian goods truck, side view, cab on the RIGHT. 9 m long = 520*k px. Painted wooden body, crown, striped bumper, tassels."""
    rng = rng or random.Random(int(x))
    w, h = 520 * k, 240 * k
    bx0, bx1 = x, x + 360 * k; cx0, cx1 = bx1 + 6 * k, x + w
    by0 = y - h * 0.94; by1 = y - h * 0.24
    s = ""
    # cargo body: wooden panels with painted flowers + top rails + rolled tarp
    s += f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" rx="{6*k}" fill="{body}" stroke="{OL}" stroke-width="4"/>'
    s += f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{18*k}" fill="#C8323A" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="{bx0+6*k}" y="{by0-22*k}" width="{bx1-bx0-12*k}" height="{22*k}" rx="{10*k}" fill="#4F7A5A" stroke="{OL}" stroke-width="3"/>'
    npan = 4
    for i in range(npan):
        px0 = bx0 + 10 * k + i * (bx1 - bx0 - 20 * k) / npan; pw = (bx1 - bx0 - 20 * k) / npan - 8 * k
        s += f'<rect x="{px0}" y="{by0+26*k}" width="{pw}" height="{by1-by0-36*k}" rx="{6*k}" fill="{["#FFD54A", "#7FE0D0", "#FF8FB1", "#FFFFFF"][i%4]}" stroke="{OL}" stroke-width="2.5"/>'
        fx, fy = px0 + pw / 2, by0 + 26 * k + (by1 - by0 - 36 * k) / 2
        for j in range(6):
            a = j * math.pi / 3
            s += f'<ellipse cx="{fx+math.cos(a)*12*k:.1f}" cy="{fy+math.sin(a)*12*k:.1f}" rx="{8*k:.1f}" ry="{5*k:.1f}" fill="{["#D8423A", "#3E86B8", "#2E8B57", "#8E7CC3"][i%4]}" transform="rotate({j*60} {fx+math.cos(a)*12*k:.1f} {fy+math.sin(a)*12*k:.1f})"/>'
        s += f'<circle cx="{fx}" cy="{fy}" r="{6*k}" fill="#E9B44C"/>'
    # chassis + cab
    s += f'<rect x="{bx0-6*k}" y="{by1}" width="{w+12*k}" height="{20*k}" fill="#2E2E33" stroke="{OL}" stroke-width="3"/>'
    s += (f'<path d="M{cx0},{by1} L{cx0},{y-h} Q{cx0},{y-h-10*k} {cx0+20*k},{y-h-10*k} L{cx1-40*k},{y-h-10*k} Q{cx1-10*k},{y-h-8*k} {cx1},{y-h*0.6} L{cx1},{by1} Z" fill="{cab}" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M{cx0+8*k},{y-h-10*k} L{cx1-36*k},{y-h-10*k} L{cx1-30*k},{y-h+8*k} L{cx0+8*k},{y-h+8*k} Z" fill="#D8423A" stroke="{OL}" stroke-width="2"/>'
          + "".join(f'<circle cx="{cx0+18*k+i*16*k}" cy="{y-h-1*k}" r="{4*k}" fill="{["#FFD54A", "#FFFFFF", "#7FE0D0"][i%3]}"/>' for i in range(int((cx1-cx0-60*k)/(16*k))))
          + f'<path d="M{cx0+70*k},{y-h+18*k} L{cx1-34*k},{y-h+18*k} Q{cx1-8*k},{y-h*0.66} {cx1-10*k},{y-h*0.6} L{cx0+70*k},{y-h*0.6} Z" fill="#CFE6F0" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="{cx0+12*k}" y="{y-h+20*k}" width="{50*k}" height="{70*k}" rx="{6*k}" fill="#CFE6F0" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="{cx0+12*k}" y="{y-h*0.5}" width="{cx1-cx0-24*k}" height="{8*k}" fill="#FFFFFF" opacity="0.6"/>'
          f'<path d="M{cx1-4*k},{y-h*0.45} L{cx1+8*k},{y-h*0.45} L{cx1+8*k},{by1+16*k} L{cx1-4*k},{by1+16*k} Z" fill="#2E2E33"/>')
    # front: bumper (striped), headlight, indicator, mirror, door line, driver silhouette
    s += (f'<rect x="{cx1-6*k}" y="{by1-6*k}" width="{22*k}" height="{30*k}" rx="{4*k}" fill="#2E2E33" stroke="{OL}" stroke-width="3"/>'
          + "".join(f'<rect x="{cx1-4*k}" y="{by1-2*k+i*7*k}" width="{18*k}" height="{4*k}" fill="{["#FFD54A", "#2E2E33"][i%2]}"/>' for i in range(3))
          + f'<circle cx="{cx1-2*k}" cy="{y-h*0.36}" r="{9*k}" fill="#FFF3C4" stroke="{OL}" stroke-width="2.5"/>'
          f'<rect x="{cx1-8*k}" y="{y-h*0.36+12*k}" width="{10*k}" height="{6*k}" rx="{2*k}" fill="#F29A2E" stroke="{OL}" stroke-width="1.5"/>'
          f'<path d="M{cx1-6*k},{y-h+26*k} l{14*k},{-6*k} l0,{26*k} l{-10*k},{4*k}" fill="#2E2E33" stroke="{OL}" stroke-width="2"/>'
          f'<path d="M{cx0+66*k},{y-h*0.6} L{cx0+66*k},{by1-4*k} M{cx1-24*k},{y-h*0.6} L{cx1-24*k},{by1-4*k}" stroke="{OL}" stroke-width="2.5" fill="none"/>'
          f'<rect x="{cx1-62*k}" y="{y-h*0.52}" width="{18*k}" height="{5*k}" rx="{2*k}" fill="#2E2E33"/>'
          )
    # wheels
    for fx in (bx0 + 70 * k, bx0 + 260 * k, cx1 - 70 * k):
        s += (f'<circle cx="{fx}" cy="{y-h*0.08}" r="{42*k}" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
              f'<circle cx="{fx}" cy="{y-h*0.08}" r="{18*k}" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
              f'<circle cx="{fx}" cy="{y-h*0.08}" r="{7*k}" fill="#7A7F86"/>')
    # wheel arches over the wheels
    for fx in (bx0 + 70 * k, bx0 + 260 * k, cx1 - 70 * k):
        s += f'<path d="M{fx-48*k},{by1+2*k} Q{fx},{by1-30*k} {fx+48*k},{by1+2*k}" fill="none" stroke="{OL}" stroke-width="3"/>'
    # mud flaps right behind each rear wheel, ending just above the road, with tassels
    for fx in (bx0 + 70 * k, bx0 + 260 * k):
        fx0 = fx - 62 * k
        s += f'<path d="M{fx0},{by1+16*k} h{18*k} v{40*k} h{-18*k} Z" fill="#C8323A" stroke="{OL}" stroke-width="2"/>'
        s += f'<path d="M{fx0+3*k},{by1+26*k} h{12*k}" stroke="#FFD54A" stroke-width="{3*k}"/>'
        for j in range(3):
            s += f'<path d="M{fx0+3*k+j*6*k},{by1+56*k} l0,{8*k}" stroke="{["#FFD54A", "#3E86B8", "#2E8B57"][j]}" stroke-width="{3*k}"/>'
    return s

_T2 = {}
def truck2_sprite(body="#E9862E", cab="#3E86B8", k=1.0, flip=False):
    key = (body, cab, round(k, 2), flip)
    if key not in _T2:
        import world2 as W2
        wpx, hpx = int(600 * k), int(300 * k)
        im = W2.svg(truck2(20 * k, 280 * k, k, body, cab), wpx, hpx)
        im = im.crop(im.getbbox())
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _T2[key] = im
    return _T2[key]

SHED = Dh.SHED
def dhaba3(mode="night", seed=5, lights_on=True, busy_props=True):
    rng = random.Random(seed); p = PAL[mode]; night = mode == "night"
    X0, X1, RY, FY = SHED["x0"], SHED["x1"], SHED["roof_y"], SHED["floor_y"]
    s = sky(p, rng)
    s += f'<path d="M0,500 Q260,430 560,480 T1120,455 T1640,485 T1920,460 V640 H0 Z" fill="{p["hill"][1]}"/>'
    s += village(p, rng, 575)
    s += f'<path d="M0,575 Q320,545 660,565 T1320,555 T1920,570 V650 H0 Z" fill="{p["hill"][0]}"/>'
    s += f'<rect y="600" width="{LW}" height="40" fill="{p["field"]}"/>'
    for i in range(60):
        x = i * 34 + rng.randint(-6, 6)
        s += f'<path d="M{x},640 l6,-30 l6,30" fill="{p["tree"][1]}" opacity="0.6"/>'
    # electricity poles
    for i, (px, ph) in enumerate([(120, 330), (330, 250), (500, 196), (630, 150)]):
        y0 = 660 - i * 14
        s += f'<path d="M{px},{y0} V{y0-ph}" stroke="#3A302C" stroke-width="{7-i}"/><path d="M{px-30+i*5},{y0-ph+10} H{px+30-i*5}" stroke="#3A302C" stroke-width="{5-i*0.8}"/>'
    s += '<path d="M90,340 Q230,375 330,415 Q420,448 500,470 Q570,490 630,505" stroke="#3A302C" stroke-width="2" fill="none"/>'
    # ground with texture
    s += f'<rect y="640" width="{LW}" height="{LH-640}" fill="{p["gnd"]}"/>'
    for _ in range(26):
        x, y = rng.randint(0, LW), rng.randint(680, LH); w = rng.randint(60, 180)
        s += f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*0.18:.0f}" fill="{p["gnd2"]}" opacity="0.55"/>'
    for _ in range(170):
        x, y = rng.randint(0, LW), rng.randint(660, LH)
        s += f'<circle cx="{x}" cy="{y}" r="{rng.choice([1.5, 2.5, 3.5])}" fill="{p["gnd2"]}"/>'
    for _ in range(30):  # grass tufts
        x, y = rng.randint(0, LW), rng.randint(680, LH)
        s += f'<path d="M{x},{y} l-6,-16 M{x},{y} l0,-20 M{x},{y} l6,-15" stroke="{p["tree"][2]}" stroke-width="3"/>'
    s += f'<path d="M760,1080 Q900,860 1120,780 M900,1080 Q1020,880 1200,790" stroke="{p["gnd2"]}" stroke-width="12" fill="none" opacity="0.7"/>'
    if night:
        s += f'<ellipse cx="1320" cy="900" rx="560" ry="150" fill="#FFC97A" opacity="0.16"/>'
        s += f'<ellipse cx="420" cy="980" rx="120" ry="20" fill="#2E2A4A" opacity="0.6"/><ellipse cx="420" cy="980" rx="70" ry="8" fill="#FFD98A" opacity="0.35"/>'
    # road + crash barrier + milestone
    s += f'<path d="M0,780 L690,656 L760,656 L560,1080 L0,1080 Z" fill="{p["road"]}"/>'
    s += f'<path d="M0,780 L690,656" stroke="{p["line"]}" stroke-width="5"/><path d="M560,1080 L760,656" stroke="{p["line"]}" stroke-width="5"/>'
    s += f'<path d="M0,925 L725,656" stroke="{p["line"]}" stroke-width="8" stroke-dasharray="44 40"/>'
    s += Dh.milestone(640, 800, 0.7)
    # neem tree right
    s += neem(1780, 780, p, 1.0, rng)
    # shed
    s += f'<rect x="{X0+40}" y="{RY+50}" width="{X1-X0-80}" height="{FY-RY-60}" fill="{p["wall"]}" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="{X0+40}" y="{FY-60}" width="{X1-X0-80}" height="50" fill="{p["wall2"]}"/>'
    for _ in range(12):
        x, y = rng.randint(X0 + 60, X1 - 80), rng.randint(RY + 80, FY - 40)
        s += f'<ellipse cx="{x}" cy="{y}" rx="{rng.randint(10, 30)}" ry="{rng.randint(6, 14)}" fill="#000000" opacity="0.06"/>'
    mx, my = X0 + 430, RY + 112
    s += (f'<rect x="{mx}" y="{my}" width="320" height="146" rx="6" fill="#FFF8E6" stroke="#8A5A3B" stroke-width="6"/>'
          f'<text x="{mx+160}" y="{my+34}" font-family="{FONT}" font-weight="800" font-size="26" fill="#D8423A" text-anchor="middle">SHUDH DESI KHAANA</text>')
    for i, (a_, b_) in enumerate([("DAL FRY", "80"), ("SHAHI PANEER", "150"), ("TANDOORI ROTI", "10"), ("LASSI", "40")]):
        y = my + 62 + i * 24
        s += (f'<text x="{mx+20}" y="{y}" font-family="{FONT}" font-weight="700" font-size="21" fill="#3A2C24">{a_}</text>'
              f'<text x="{mx+300}" y="{y}" font-family="{FONT}" font-weight="800" font-size="21" fill="#2E8B57" text-anchor="end">₹{b_}</text>')
    s += (f'<rect x="{X0+90}" y="{RY+130}" width="150" height="12" fill="#6B4A32"/>'
          f'<path d="M{X0+150},{RY+130} q8,-24 16,0 Z" fill="#E9B44C" stroke="{OL}" stroke-width="2"/><ellipse cx="{X0+158}" cy="{RY+106}" rx="5" ry="9" fill="#FFB347"/>'
          + "".join(f'<rect x="{X0+100+i*22}" y="{RY+112}" width="14" height="18" rx="2" fill="{["#D8423A", "#E9B44C", "#2E8B57"][i%3]}" stroke="{OL}" stroke-width="1.5"/>' for i in range(2))
          + f'<rect x="{X0+270}" y="{RY+96}" width="100" height="120" fill="#FFFBF0" stroke="{OL}" stroke-width="2"/><rect x="{X0+270}" y="{RY+96}" width="100" height="30" fill="#D8423A"/>'
          + "".join(f'<rect x="{X0+278+(i%5)*18}" y="{RY+134+(i//5)*18}" width="12" height="10" fill="#EDE6D8"/>' for i in range(20))
          + f'<circle cx="{X0+810}" cy="{RY+136}" r="34" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/><path d="M{X0+810},{RY+136} V{RY+114} M{X0+810},{RY+136} L{X0+826},{RY+144}" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{X0+480}" y="{RY+66}" width="220" height="14" rx="6" fill="#F4FBFF" stroke="{OL}" stroke-width="2"/>')
    s += f'<rect x="{X0+60}" y="{FY-120}" width="460" height="120" fill="#B98556" stroke="{OL}" stroke-width="4"/>'
    s += f'<path d="M{X0+60},{FY-120} H{X0+520}" stroke="#D9B48A" stroke-width="8"/>'
    s += "".join(f'<rect x="{X0+80+i*70}" y="{FY-90}" width="50" height="70" rx="4" fill="#A8744B" stroke="#7A5236" stroke-width="2"/>' for i in range(6))
    s += Dh.degchi(X0 + 150, FY - 120, 1.0) + Dh.degchi(X0 + 270, FY - 120, 0.9) + Dh.degchi(X0 + 390, FY - 120, 1.05, lid=False)
    s += (f'<path d="M{X0+545},{FY} Q{X0+534},{FY-120} {X0+600},{FY-128} Q{X0+666},{FY-120} {X0+655},{FY} Z" fill="#C4774E" stroke="{OL}" stroke-width="4"/>'
          f'<ellipse cx="{X0+600}" cy="{FY-126}" rx="40" ry="9" fill="#3A2C24" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{X0+555},{FY-50} Q{X0+600},{FY-66} {X0+645},{FY-50}" stroke="#8E4A2E" stroke-width="4" fill="none"/>')
    for i in range(5):  # firewood stack next to the tandoor
        s += f'<rect x="{X0+680}" y="{FY-14-i*12}" width="90" height="12" rx="6" fill="{["#8A5A3B", "#7A5236", "#9A6A48"][i%3]}" stroke="{OL}" stroke-width="2"/>'
    wx = X1 - 190
    s += (f'<rect x="{wx}" y="{FY-200}" width="140" height="200" rx="10" fill="#D7DEE4" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="{wx+12}" y="{FY-184}" width="116" height="60" rx="6" fill="#C2CBD2" stroke="{OL}" stroke-width="2"/>'
          f'<rect x="{wx+36}" y="{FY-108}" width="14" height="20" fill="#6E747A"/><rect x="{wx+90}" y="{FY-108}" width="14" height="20" fill="#6E747A"/>'
          f'<rect x="{wx+30}" y="{FY-58}" width="24" height="30" fill="#C9CED3" stroke="{OL}" stroke-width="2"/><rect x="{wx+86}" y="{FY-58}" width="24" height="30" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>')
    for i in range(3):
        s += f'<rect x="{X1+6}" y="{FY-40-i*44}" width="90" height="44" fill="{["#3E86B8", "#E9B44C", "#2E8B57"][i]}" stroke="{OL}" stroke-width="3"/>'
    if busy_props:
        s += f'<rect x="{X0+880}" y="{FY+40}" width="240" height="18" rx="4" fill="#F4F1EA" stroke="{OL}" stroke-width="3"/><path d="M{X0+900},{FY+58} L{X0+896},{FY+130} M{X0+1100},{FY+58} L{X0+1104},{FY+130}" stroke="#E8E4DC" stroke-width="8"/>'
        s += Dh.plastic_chair(X0 + 860, FY + 140, "#D8423A") + Dh.plastic_chair(X0 + 1150, FY + 140, "#F4F1EA")
    # roof + board
    s += (f'<rect x="{X0+20}" y="{RY}" width="24" height="{FY-RY+60}" fill="{p["post"]}" stroke="{OL}" stroke-width="3"/>'
          f'<rect x="{X1-44}" y="{RY}" width="24" height="{FY-RY+60}" fill="{p["post"]}" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{X0-30},{RY+60} L{X1+30},{RY+60} L{X1-10},{RY-20} L{X0+10},{RY-20} Z" fill="{p["roof"]}" stroke="{OL}" stroke-width="4"/>'
          + "".join(f'<path d="M{X0+14+i*36},{RY-18} L{X0-22+i*37.6},{RY+58}" stroke="#7F8A96" stroke-width="3"/>' for i in range(26))
          + "".join(f'<ellipse cx="{rng.randint(X0, X1)}" cy="{rng.randint(RY, RY+50)}" rx="{rng.randint(14, 34)}" ry="6" fill="#B5714A" opacity="0.5"/>' for _ in range(8))
          + f'<rect x="{X0+230}" y="{RY-130}" width="440" height="100" rx="10" fill="#FFFBF0" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="{X0+236}" y="{RY-124}" width="428" height="88" rx="8" fill="none" stroke="#E9B44C" stroke-width="4"/>'
          f'<text x="{X0+450}" y="{RY-62}" font-family="{FONT}" font-weight="800" font-size="58" fill="#D8423A" text-anchor="middle">RANI DHABA</text>'
          f'<text x="{X0+450}" y="{RY-140}" font-family="{FONT}" font-weight="800" font-size="22" fill="{"#FFE7A0" if night else "#3A2C24"}" text-anchor="middle">24 GHANTE · TRUCK PARKING</text>')
    # bulb string ABOVE the menu (fixes letters being hidden)
    s += f'<path d="M{X0-20},{RY+62} Q{(X0+X1)/2},{RY+96} {X1+20},{RY+62}" stroke="#2A1E1A" stroke-width="3" fill="none"/>'
    for (bx, by) in bulb_pts():
        s += f'<path d="M{bx:.0f},{by-14:.0f} v6" stroke="#2A1E1A" stroke-width="2"/><circle cx="{bx:.0f}" cy="{by:.0f}" r="9" fill="{"#FFE7A0" if lights_on else "#C9C2B2"}" stroke="{OL}" stroke-width="2"/>'
    # yard props: charpais, puncture tyre sign, chai stove, tyres, hand pump, dog, oil drum
    for (cx, cy, k, blank) in [(1040, 860, 1.0, "#8E2F5C"), (1500, 880, 1.05, "#3E7A72"), (820, 975, 1.15, None)]:
        s += Dh.charpai_svg(cx, cy, k, blank)
    s += (f'<rect x="752" y="680" width="12" height="120" fill="#6B4A32" stroke="{OL}" stroke-width="2"/><circle cx="758" cy="664" r="44" fill="#2E2E33" stroke="{OL}" stroke-width="3"/>'
          f'<circle cx="758" cy="664" r="26" fill="#FFD54A"/><text x="758" y="669" font-family="{FONT}" font-weight="800" font-size="11" fill="#D8423A" text-anchor="middle">PUNCTURE</text>')
    s += (f'<rect x="{X1+10}" y="{FY+20}" width="70" height="90" rx="8" fill="#3E86B8" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M{X1+10},{FY+40} h70 M{X1+10},{FY+90} h70" stroke="#2E6F9E" stroke-width="4"/>')
    for i in range(4):
        s += f'<ellipse cx="1830" cy="{900-i*34}" rx="70" ry="22" fill="#2E2E33" stroke="{OL}" stroke-width="3"/><ellipse cx="1830" cy="{900-i*34}" rx="30" ry="9" fill="#55595F"/>'
    s += (f'<rect x="1600" y="900" width="22" height="140" fill="#4F7A5A" stroke="{OL}" stroke-width="3"/><path d="M1611,900 L1700,866" stroke="#4F7A5A" stroke-width="14"/>'
          f'<path d="M1590,1040 L1652,1040 L1646,1080 L1596,1080 Z" fill="#3E86B8" stroke="{OL}" stroke-width="3"/>'
          f'<ellipse cx="1220" cy="1040" rx="90" ry="30" fill="#C8955A" stroke="{OL}" stroke-width="3"/><circle cx="1150" cy="1025" r="26" fill="#C8955A" stroke="{OL}" stroke-width="3"/>'
          f'<path d="M1138,1004 l-6,-18 l16,10 Z" fill="#A8744B" stroke="{OL}" stroke-width="2"/><path d="M1140,1028 q8,4 16,0" stroke="{OL}" stroke-width="3" fill="none"/>'
          f'<path d="M1300,1040 q30,-6 40,-30" stroke="{OL}" stroke-width="6" fill="none"/>')
    img = svgL(s)
    if p["tint"]: img.alpha_composite(Image.new("RGBA", img.size, p["tint"]))
    return img

def bulb_pts():
    X0, X1, RY = SHED["x0"], SHED["x1"], SHED["roof_y"]
    out = []
    for i in range(14):
        tt = (i + 0.5) / 14; x = X0 - 20 + (X1 - X0 + 40) * tt; y = RY + 62 + 34 * 4 * tt * (1 - tt) + 14
        out.append((x, y))
    return out

# ---------------------------------------------------------------- kitchen (close, ~520 px/m)
def kitchen3(mode="night"):
    rng = random.Random(7); night = mode == "night"
    wall, tile = ("#3F8E80", "#E8E2D2") if night else ("#A8D8C4", "#F4EFE2")
    s = f'<rect width="{LW}" height="{LH}" fill="{wall}"/>'
    s += f'<rect y="420" width="{LW}" height="380" fill="{tile}"/>'
    for i in range(0, LW, 80):
        for j in range(420, 800, 80): s += f'<rect x="{i+2}" y="{j+2}" width="76" height="76" fill="none" stroke="#C9C2B2" stroke-width="2"/>'
    # spice shelf with jars
    s += f'<rect x="80" y="260" width="620" height="22" fill="#8A5A3B" stroke="{OL}" stroke-width="3"/>'
    for i in range(9):
        c = ["#D8423A", "#E9B44C", "#2E8B57", "#8A5A3B", "#F2C9A0"][i % 5]
        s += f'<rect x="{96+i*66}" y="180" width="50" height="80" rx="8" fill="#F4F1EA" fill-opacity="0.85" stroke="{OL}" stroke-width="3"/><rect x="{96+i*66}" y="210" width="50" height="50" fill="{c}"/><rect x="{92+i*66}" y="172" width="58" height="16" rx="4" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
    # hanging ladles / steel thalis
    s += f'<rect x="760" y="150" width="420" height="12" fill="#8A5A3B"/>'
    for i in range(6):
        x = 790 + i * 66
        s += f'<path d="M{x},162 V{250+i%2*30}" stroke="#9AA3AB" stroke-width="6"/><ellipse cx="{x}" cy="{262+i%2*30}" rx="22" ry="14" fill="#C9CED3" stroke="{OL}" stroke-width="2"/>'
    for i in range(4):
        s += f'<circle cx="{1300+i*16}" cy="{300+i*6}" r="90" fill="#D7DEE4" stroke="{OL}" stroke-width="3"/>'
    # calendar + small window with night/day sky
    s += f'<rect x="1640" y="120" width="200" height="250" fill="#FFFBF0" stroke="{OL}" stroke-width="3"/><rect x="1640" y="120" width="200" height="50" fill="#D8423A"/>'
    s += f'<text x="1740" y="156" font-family="{FONT}" font-weight="800" font-size="30" fill="#FFFFFF" text-anchor="middle">2026</text>'
    s += "".join(f'<rect x="{1656+(i%6)*30}" y="{190+(i//6)*34}" width="22" height="24" fill="#EDE6D8"/>' for i in range(30))
    # onion basket + atta sack on the floor line
    s += f'<path d="M80,800 Q90,700 200,700 Q310,700 320,800 Z" fill="#C8955A" stroke="{OL}" stroke-width="3"/>'
    for i in range(7): s += f'<circle cx="{120+i*30}" cy="{700-(i%2)*10}" r="20" fill="#B5477A" stroke="{OL}" stroke-width="2"/>'
    s += f'<path d="M1800,800 Q1790,640 1860,620 Q1930,640 1920,800 Z" fill="#F2E6CF" stroke="{OL}" stroke-width="3"/><text x="1860" y="730" font-family="{FONT}" font-weight="800" font-size="26" fill="#8A5A3B" text-anchor="middle">ATTA</text>'
    img = svgL(s)
    if night: img.alpha_composite(Image.new("RGBA", img.size, (30, 20, 70, 26)))
    return img

def kitchen3_fg(top=800, rotis=10):
    s = (f'<rect x="-10" y="{top}" width="1940" height="{LH-top+10}" fill="#9A6A48" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-10" y="{top}" width="1940" height="24" fill="#B98556" stroke="{OL}" stroke-width="3"/>'
         + "".join(f'<rect x="{30+i*240}" y="{top+60}" width="210" height="{LH-top-80}" rx="10" fill="none" stroke="#7A5236" stroke-width="5"/>' for i in range(8))
         + f'<path d="M700,{top} Q700,{top-120} 860,{top-120} Q1020,{top-120} 1020,{top} Z" fill="#C4774E" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="860" cy="{top-120}" rx="150" ry="24" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
         f'<ellipse cx="860" cy="{top-128}" rx="80" ry="12" fill="#E8B866"/>')
    for i in range(rotis):
        s += f'<ellipse cx="1260" cy="{top-14-i*8}" rx="90" ry="16" fill="#E8B866" stroke="#B5823C" stroke-width="2"/>'
    for i in range(5): s += f'<circle cx="{1410+i*40}" cy="{top-18}" r="18" fill="#F4EADA" stroke="#C9B48E" stroke-width="2"/>'
    for i in range(3):
        x = 1640 + i * 66
        s += f'<path d="M{x-24},{top-90} L{x+24},{top-90} L{x+18},{top} L{x-18},{top} Z" fill="#C9CED3" stroke="{OL}" stroke-width="3"/><rect x="{x-22}" y="{top-60}" width="44" height="30" fill="#C8955A"/>'
    s += f'<path d="M260,{top} L280,{top-140} L420,{top-140} L440,{top} Z" fill="#9AA3AB" stroke="{OL}" stroke-width="4"/><path d="M420,{top-110} Q500,{top-120} 480,{top-60}" stroke="{OL}" stroke-width="8" fill="none"/>'
    s += f'<ellipse cx="560" cy="{top-10}" rx="90" ry="18" fill="#D7DEE4" stroke="{OL}" stroke-width="3"/><ellipse cx="560" cy="{top-16}" rx="60" ry="10" fill="#E9B44C"/>'
    return svgL(s)

# ---------------------------------------------------------------- expressway with plaza (wide, far)
def expressway3(mode="day"):
    rng = random.Random(11); p = PAL[mode]
    s = sky(p, rng)
    s += f'<path d="M0,470 Q400,420 800,460 T1600,440 T1920,455 V560 H0 Z" fill="{p["hill"][1]}"/>'
    s += f'<rect y="560" width="{LW}" height="{LH-560}" fill="{p["field"]}"/>'
    for i in range(40): s += f'<path d="M{i*50},{700+(i%3)*20} l10,-26 l10,26" fill="{p["tree"][1]}" opacity="0.7"/>'
    s += f'<rect y="760" width="{LW}" height="{LH-760}" fill="{p["gnd"]}"/>'
    for i in range(5): s += neem(200 + i * 340, 600, p, 0.38, random.Random(i))
    # plaza
    s += (f'<rect x="980" y="300" width="860" height="300" rx="10" fill="#F4F1EA" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="980" y="300" width="860" height="70" fill="#D8423A" stroke="{OL}" stroke-width="4"/>'
          f'<text x="1410" y="352" font-family="{FONT}" font-weight="800" font-size="52" fill="#FFFFFF" text-anchor="middle">FOOD PLAZA · 24x7</text>'
          + "".join(f'<rect x="{1010+i*165}" y="400" width="140" height="170" rx="6" fill="#CFE6F0" stroke="{OL}" stroke-width="3"/><path d="M{1020+i*165},410 l40,0 l-30,60" fill="#FFFFFF" opacity="0.6"/>' for i in range(5))
          + f'<rect x="1220" y="160" width="380" height="110" rx="12" fill="#2E2E33" stroke="{OL}" stroke-width="4"/>'
          f'<text x="1410" y="232" font-family="{FONT}" font-weight="800" font-size="48" fill="#FFD54A" text-anchor="middle">AC · FAST FOOD</text>'
          f'<rect x="1400" y="270" width="20" height="30" fill="#4A4442"/>')
    for i in range(7):  # parked cars at the plaza
        x = 1000 + i * 120
        s += f'<rect x="{x}" y="610" width="96" height="34" rx="12" fill="{["#D8423A", "#F4F1EA", "#3E86B8", "#2E2E33", "#E9B44C", "#8E7CC3", "#2E8B57"][i]}" stroke="{OL}" stroke-width="2"/><rect x="{x+20}" y="598" width="56" height="18" rx="6" fill="#CFE6F0" stroke="{OL}" stroke-width="2"/>'
    # lamp posts + deck
    for i in range(6):
        x = 100 + i * 340
        s += f'<path d="M{x},540 V420 q0,-20 30,-20 h30" stroke="#7A7F86" stroke-width="8" fill="none"/><rect x="{x+50}" y="396" width="34" height="12" rx="4" fill="#FFF3C8" stroke="{OL}" stroke-width="2"/>'
    s += (f'<rect x="-10" y="560" width="1940" height="70" fill="#6E6C72" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="-10" y="540" width="1940" height="24" fill="#C9CED3" stroke="{OL}" stroke-width="3"/>'
          + "".join(f'<rect x="{80+i*300}" y="630" width="50" height="200" fill="#9AA0A6" stroke="{OL}" stroke-width="3"/>' for i in range(7))
          + '<path d="M0,598 H1920" stroke="#F4F1EA" stroke-width="6" stroke-dasharray="50 40"/>'
          f'<rect x="200" y="380" width="360" height="120" rx="8" fill="#2E8B57" stroke="#FFFFFF" stroke-width="6"/>'
          f'<text x="380" y="430" font-family="{FONT}" font-weight="800" font-size="36" fill="#FFFFFF" text-anchor="middle">JAIPUR 86 km</text>'
          f'<text x="380" y="478" font-family="{FONT}" font-weight="800" font-size="30" fill="#FFFFFF" text-anchor="middle">EXPRESSWAY</text>'
          f'<path d="M260,500 V540 M500,500 V540" stroke="#7A7F86" stroke-width="8"/>')
    return svgL(s)

# ---------------------------------------------------------------- exit board (detail)
def exit3(mode="day", text=True):
    rng = random.Random(13); p = PAL[mode]
    s = sky(p, rng)
    s += f'<path d="M0,480 Q400,430 800,470 T1600,450 T1920,465 V600 H0 Z" fill="{p["hill"][0]}"/>'
    s += f'<rect y="560" width="{LW}" height="{LH-560}" fill="{p["field"]}"/>'
    for r in range(5):
        for i in range(48):
            x = i * 42 + (r % 2) * 20; y = 580 + r * 26
            s += f'<circle cx="{x}" cy="{y}" r="9" fill="#F6D84E" opacity="0.9"/>'
    s += f'<rect y="700" width="{LW}" height="{LH-700}" fill="{p["gnd"]}"/>'
    for i in range(3): s += neem(140 + i * 420, 700, p, 0.55, random.Random(20 + i))
    s += f'<path d="M0,720 L1920,640 L1920,720 L0,840 Z" fill="#6E6C72" stroke="{OL}" stroke-width="3"/>'
    s += f'<path d="M0,780 L1920,680" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="40 34"/>'
    for i in range(30):  # crash barrier
        x = i * 66; y = 712 - x * 0.042
        s += f'<path d="M{x},{y} V{y+26}" stroke="#7A7F86" stroke-width="5"/>'
    s += '<path d="M0,712 L1920,631" stroke="#C9CED3" stroke-width="10"/>'
    s += f'<path d="M900,780 Q1100,820 1300,1080 L1000,1080 Q900,900 700,810 Z" fill="#7A787E" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="1220" y="330" width="24" height="480" fill="#6B4A32" stroke="{OL}" stroke-width="3"/><rect x="1700" y="330" width="24" height="480" fill="#6B4A32" stroke="{OL}" stroke-width="3"/>'
    s += f'<rect x="1150" y="200" width="650" height="330" rx="10" fill="#FFF3C8" stroke="{OL}" stroke-width="6"/><rect x="1162" y="212" width="626" height="306" rx="8" fill="none" stroke="#E9B44C" stroke-width="4"/>'
    if text:
        s += (f'<text x="1475" y="272" font-family="{FONT}" font-weight="800" font-size="54" fill="#D8423A" text-anchor="middle">RANI DHABA</text>'
              f'<text x="1475" y="330" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E8B57" text-anchor="middle">3 KM AAGE &gt;&gt;</text>'
              f'<text x="1475" y="390" font-family="{FONT}" font-weight="700" font-size="32" fill="#3A2C24" text-anchor="middle">Ghar jaisa khaana · Garam paani</text>'
              f'<text x="1475" y="440" font-family="{FONT}" font-weight="700" font-size="32" fill="#3A2C24" text-anchor="middle">Charpai pe aaram</text>'
              f'<text x="1475" y="498" font-family="{FONT}" font-weight="800" font-size="34" fill="#3E86B8" text-anchor="middle">Phone: ek ghanta pehle</text>')
    s += f'<rect x="1600" y="790" width="90" height="40" rx="6" fill="#E9B44C" stroke="{OL}" stroke-width="3"/><path d="M1610,790 l70,-40 l10,10 l-70,40 Z" fill="#8A5A3B"/>'
    return svgL(s)

# ---------------------------------------------------------------- yard close (detail)
def yard3(mode="night", corner=False):
    rng = random.Random(9); p = PAL[mode]; night = mode == "night"
    s = sky(p, rng, moon=False)
    s += f'<path d="M0,440 Q400,400 800,430 T1300,420 V540 H0 Z" fill="{p["hill"][0]}"/>'
    s += village(p, rng, 520)
    s += f'<rect y="510" width="{LW}" height="{LH-510}" fill="{p["gnd"]}"/>'
    for _ in range(30):
        x, y = rng.randint(0, LW), rng.randint(560, LH); w = rng.randint(80, 220)
        s += f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*0.16:.0f}" fill="{p["gnd2"]}" opacity="0.5"/>'
    for _ in range(120):
        s += f'<circle cx="{rng.randint(0, LW)}" cy="{rng.randint(530, LH)}" r="{rng.choice([2, 3, 4])}" fill="{p["gnd2"]}"/>'
    if night: s += '<ellipse cx="900" cy="960" rx="760" ry="170" fill="#FFC97A" opacity="0.15"/>'
    s += (f'<rect x="1180" y="120" width="760" height="560" fill="{p["wall"]}" stroke="{OL}" stroke-width="4"/>'
          f'<rect x="1180" y="620" width="760" height="60" fill="{p["wall2"]}"/>'
          f'<path d="M1100,140 L1940,140 L1940,40 L1150,40 Z" fill="{p["roof"]}" stroke="{OL}" stroke-width="5"/>'
          + "".join(f'<path d="M{1160+i*46},42 L{1118+i*48},138" stroke="#7F8A96" stroke-width="4"/>' for i in range(18))
          + f'<rect x="1160" y="130" width="40" height="620" fill="{p["post"]}" stroke="{OL}" stroke-width="4"/>')
    if corner:
        s += (f'<rect x="1300" y="230" width="420" height="150" rx="10" fill="#FFF8E6" stroke="#8A5A3B" stroke-width="7"/>'
              f'<text x="1510" y="292" font-family="{FONT}" font-weight="800" font-size="46" fill="#3E86B8" text-anchor="middle">MOBILE CHARGING</text>'
              f'<text x="1510" y="352" font-family="{FONT}" font-weight="800" font-size="40" fill="#2E8B57" text-anchor="middle">WIFI FREE</text>'
              f'<rect x="1330" y="470" width="360" height="56" rx="10" fill="#F4F1EA" stroke="{OL}" stroke-width="4"/>'
              + "".join(f'<rect x="{1350+i*56}" y="482" width="36" height="32" rx="6" fill="#DCD6CC" stroke="{OL}" stroke-width="2"/><path d="M{1368+i*56},526 Q{1360+i*56},600 {1380+i*50},680" stroke="#2E2E33" stroke-width="4" fill="none"/>' for i in range(6))
              + f'<path d="M1760,200 q30,-30 60,0 M1770,214 q20,-18 40,0 M1782,228 q8,-8 16,0" stroke="#2E8B57" stroke-width="6" fill="none"/>'
              f'<rect x="1760" y="420" width="120" height="160" rx="8" fill="#FFFBF0" stroke="{OL}" stroke-width="3"/><text x="1820" y="470" font-family="{FONT}" font-weight="800" font-size="22" fill="#D8423A" text-anchor="middle">CHAI</text><text x="1820" y="510" font-family="{FONT}" font-weight="800" font-size="30" fill="#2E8B57" text-anchor="middle">₹10</text>')
    else:
        s += (f'<path d="M1320,700 Q1300,430 1430,410 Q1560,430 1540,700 Z" fill="#C4774E" stroke="{OL}" stroke-width="5"/>'
              f'<ellipse cx="1430" cy="414" rx="84" ry="18" fill="#3A2C24" stroke="{OL}" stroke-width="4"/>'
              f'<path d="M1340,560 Q1430,520 1520,560" stroke="#8E4A2E" stroke-width="6" fill="none"/>'
              f'<rect x="1640" y="330" width="250" height="370" rx="14" fill="#D7DEE4" stroke="{OL}" stroke-width="5"/>'
              f'<rect x="1662" y="356" width="206" height="110" rx="8" fill="#C2CBD2" stroke="{OL}" stroke-width="3"/>'
              f'<rect x="1700" y="500" width="22" height="34" fill="#6E747A"/><rect x="1800" y="500" width="22" height="34" fill="#6E747A"/>')
    s += '<path d="M-10,90 Q600,190 1200,120" stroke="#2A1E1A" stroke-width="4" fill="none"/>'
    for (x, y) in Dh.yard_bulbs():
        s += f'<path d="M{x:.0f},{y-28:.0f} v14" stroke="#2A1E1A" stroke-width="3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#FFE7A0" stroke="{OL}" stroke-width="3"/>'
    # props near the charpai: steel thali with rotis, chai kettle on a small stove, lantern
    s += Dh.charpai_svg(620, 870, 2.3, "#8E2F5C")
    s += (f'<rect x="80" y="900" width="140" height="110" rx="8" fill="#8A5A3B" stroke="{OL}" stroke-width="4"/>'
          f'<path d="M100,900 L120,850 L180,850 L200,900 Z" fill="#9AA3AB" stroke="{OL}" stroke-width="3"/><path d="M180,866 q30,-4 34,20" stroke="{OL}" stroke-width="5" fill="none"/>'
          f'<ellipse cx="300" cy="898" rx="70" ry="16" fill="#D7DEE4" stroke="{OL}" stroke-width="3"/>'
          + "".join(f'<ellipse cx="{286+i*14}" cy="{892-i*4}" rx="34" ry="7" fill="#E8B866" stroke="#B5823C" stroke-width="2"/>' for i in range(3)))
    img = svgL(s)
    if p["tint"]: img.alpha_composite(Image.new("RGBA", img.size, p["tint"]))
    return img

def cab3():
    s = (f'<rect width="{LW}" height="{LH}" fill="#2B2F55"/>'
         f'<path d="M140,120 L1780,120 L1700,600 L220,600 Z" fill="#232A63" stroke="#14141F" stroke-width="14"/>'
         + "".join(f'<circle cx="{random.Random(i).randint(240, 1680)}" cy="{random.Random(i+50).randint(140, 360)}" r="2" fill="#FFF6DD"/>' for i in range(40))
         + f'<path d="M760,600 L940,330 L980,330 L1160,600 Z" fill="#3D3B5C"/><path d="M960,340 L960,600" stroke="#F4EDE0" stroke-width="8" stroke-dasharray="30 30"/>'
         f'<rect x="140" y="110" width="1640" height="40" fill="#C8323A"/>'
         + "".join(f'<path d="M{170+i*60},150 l0,40" stroke="{["#FFD54A", "#FF8FB1", "#7FE0D0"][i%3]}" stroke-width="8"/><circle cx="{170+i*60}" cy="196" r="9" fill="{["#FFD54A", "#FF8FB1", "#7FE0D0"][i%3]}"/>' for i in range(28))
         + f'<rect y="600" width="{LW}" height="480" fill="#7A4E6A" stroke="#14141F" stroke-width="6"/>'
         f'<rect y="600" width="{LW}" height="60" fill="#9A6A86"/>'
         + "".join(f'<circle cx="{200+i*120}" cy="630" r="10" fill="{["#FFD54A", "#7FE0D0", "#FF8FB1"][i%3]}"/>' for i in range(14))
         + f'<rect x="1500" y="520" width="120" height="90" rx="6" fill="#FFFBF0" stroke="#14141F" stroke-width="4"/>'
         f'<circle cx="1540" cy="560" r="16" fill="#E59AA8"/><circle cx="1580" cy="566" r="14" fill="#F2B48E"/><path d="M1520,600 q40,-24 80,0" fill="#7FB8B0"/>')
    return svgL(s)
