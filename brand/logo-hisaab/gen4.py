import sys; sys.path.insert(0,'.')
from hbtext import text_path
FD='/home/claude/dukaan-wali-baatein/engine/fonts/'; LAT=FD+'Baloo2-800.ttf'; DEV=FD+'baloo-2-devanagari-800-normal.ttf'
NAVY='#1D3557'; BLUE1='#D6E8FA'; BLUE2='#A8CBEE'; WHITE='#FFFFFF'
SKIN='#E2A57E'; SKIN_D='#C98761'; HAIR='#24160F'; HAIR_H='#5B3A28'; LIP='#C2505A'; LIP2='#D9676C'
def svg(b,w=256,h=256): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>'

def background(cid):
    s=f'<radialGradient id="bg{cid}" cx="50%" cy="42%" r="60%"><stop offset="0" stop-color="{BLUE1}"/><stop offset="1" stop-color="{BLUE2}"/></radialGradient>'
    s+=f'<rect width="256" height="256" fill="url(#bg{cid})"/>'
    # one minimal shelf with a few tone-on-tone jars
    s+=f'<rect x="0" y="150" width="256" height="6" rx="3" fill="#8FB8E3"/>'
    for x,h,w in ((14,26,20),(38,18,22),(196,22,18),(218,30,16),(236,16,20)):
        s+=f'<rect x="{x}" y="{150-h}" width="{w}" height="{h}" rx="5" fill="#BBD7F2"/>'
    # minimal awning
    n=6; w=256/n
    s+=f'<rect x="0" y="0" width="256" height="30" fill="{NAVY}"/>'
    for i in range(n):
        c=NAVY if i%2==0 else WHITE; a=i*w
        s+=f'<path d="M{a:.1f} 0 H{a+w:.1f} V30 A{w/2:.1f} {w/2:.1f} 0 0 1 {a:.1f} 30 Z" fill="{c}"/>'
    return s

def hair_back():
    return (f'<path d="M128 42 C92 42 78 68 81 104 C83 132 78 162 70 196 L186 196 C178 162 173 132 174 104 C176 68 164 42 128 42Z" fill="{HAIR}"/>'
            f'<path d="M86 120 C84 148 80 170 74 190" stroke="{HAIR_H}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M170 120 C172 148 176 170 182 190" stroke="{HAIR_H}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>')

def face(glasses=False):
    s=f'<path d="M119 138 H137 V166 Q128 172 119 166Z" fill="{SKIN_D}"/>'                       # neck
    s+=f'<path d="M95 100 C95 70 110 58 128 58 C146 58 161 70 161 100 C161 123 153 140 140 149 C134 153 122 153 116 149 C103 140 95 123 95 100Z" fill="{SKIN}"/>'
    s+=f'<ellipse cx="95" cy="108" rx="5" ry="8" fill="{SKIN_D}"/><ellipse cx="161" cy="108" rx="5" ry="8" fill="{SKIN_D}"/>'
    s+=f'<circle cx="95" cy="119" r="2.6" fill="#E9B44C"/><circle cx="161" cy="119" r="2.6" fill="#E9B44C"/>'
    for cx,d in ((113,-1),(143,1)):
        s+=f'<path d="M{cx-10} 106 Q{cx} 97.5 {cx+10} 106 Q{cx} 111.5 {cx-10} 106Z" fill="#fff"/>'
        s+=f'<circle cx="{cx}" cy="105" r="5.2" fill="#4A2C1A"/><circle cx="{cx}" cy="105" r="2.6" fill="#140B07"/><circle cx="{cx+1.8}" cy="103.2" r="1.5" fill="#fff"/>'
        s+=f'<path d="M{cx-10.5} 106 Q{cx} 96.5 {cx+10.5} 106" stroke="#1E120C" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        ox=cx+11*d; s+=f'<path d="M{cx+10*d} 105.5 L{ox+2*d} 102.5" stroke="#1E120C" stroke-width="2" stroke-linecap="round"/>'  # wing
        s+=f'<path d="M{cx-10*d} 93.5 Q{cx-1*d} 88 {cx+11*d} 92.5" stroke="#2B1A12" stroke-width="3" fill="none" stroke-linecap="round"/>'  # brow
    s+=f'<path d="M127.5 110 Q125.5 120 128.5 122.5 Q131 123 132 121.5" stroke="{SKIN_D}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    s+=f'<ellipse cx="106" cy="122" rx="7" ry="4.5" fill="#E8857A" opacity=".28"/><ellipse cx="150" cy="122" rx="7" ry="4.5" fill="#E8857A" opacity=".28"/>'
    s+=f'<path d="M117 130.5 Q123 128 128 130 Q133 128 139 130.5 Q128 134 117 130.5Z" fill="{LIP}"/>'
    s+=f'<path d="M117.5 130.8 Q128 141 138.5 130.8 Q128 134.5 117.5 130.8Z" fill="{LIP2}"/>'
    s+=f'<path d="M117 130.5 Q116 129.5 116.5 128.5 M139 130.5 Q140 129.5 139.5 128.5" stroke="{SKIN_D}" stroke-width="1.2" fill="none" stroke-linecap="round"/>'
    if glasses:
        for cx in (113,143): s+=f'<rect x="{cx-13}" y="96" width="26" height="19" rx="8" fill="#fff" fill-opacity=".12" stroke="#3A2A2A" stroke-width="2"/>'
        s+=f'<path d="M126 103 Q128 101 130 103" stroke="#3A2A2A" stroke-width="2" fill="none"/>'
    return s

def hair_front():
    return (f'<path d="M146 54 C120 50 97 63 91 96 C90 108 92 116 94 124 C96 108 101 96 109 88 C120 79 134 75 146 70 C151 66 151 59 146 54Z" fill="{HAIR}"/>'
            f'<path d="M146 54 C163 58 169 78 167 104 C166 114 165 120 163 126 C162 106 159 90 153 78 C150 71 148 63 146 54Z" fill="{HAIR}"/>'
            f'<path d="M140 59 C121 59 105 69 98 88" stroke="{HAIR_H}" stroke-width="3.2" fill="none" stroke-linecap="round" opacity=".75"/>'
            f'<path d="M152 63 C158 71 161 83 162 95" stroke="{HAIR_H}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".6"/>')

def outfit_suit(col='#D9534F', trim='#F2C14E', dup='#FFF6E6'):
    s=f'<path d="M46 256 C48 204 80 180 128 176 C176 180 208 204 210 256Z" fill="{col}"/>'
    s+=f'<path d="M114 172 Q128 196 142 172 L146 176 Q128 206 110 176Z" fill="{trim}"/>'      # neckline trim
    s+=f'<path d="M118 172 Q128 192 138 172 Z" fill="{SKIN_D}"/>'
    s+=f'<circle cx="128" cy="216" r="2.2" fill="{trim}"/><circle cx="128" cy="228" r="2.2" fill="{trim}"/>'
    # dupatta over left shoulder (viewer right)
    s+=f'<path d="M150 178 C172 182 190 196 196 220 L188 256 L162 256 C168 230 164 206 146 186Z" fill="{dup}"/>'
    s+=f'<path d="M150 178 C172 182 190 196 196 220" stroke="{trim}" stroke-width="3" fill="none"/>'
    for x,y in ((172,210),(180,232),(168,240)): s+=f'<circle cx="{x}" cy="{y}" r="2" fill="{trim}"/>'
    return s

def outfit_blazer():
    s=f'<path d="M46 256 C48 204 80 180 128 176 C176 180 208 204 210 256Z" fill="#24365E"/>'
    s+=f'<path d="M112 174 L128 214 L144 174 Q128 180 112 174Z" fill="#F7F3EA"/>'
    s+=f'<path d="M118 172 Q128 186 138 172 Z" fill="{SKIN_D}"/>'
    s+=f'<path d="M108 176 L98 198 L112 204 L104 214 L128 250 L114 196 Z" fill="#1A2848"/>'
    s+=f'<path d="M148 176 L158 198 L144 204 L152 214 L128 250 L142 196 Z" fill="#1A2848"/>'
    s+=f'<circle cx="128" cy="200" r="2.4" fill="#E9B44C"/>'
    return s

def ledger(cover='#B8322F'):
    s=f'<rect x="60" y="196" width="52" height="70" rx="4" fill="{cover}"/><rect x="60" y="196" width="8" height="70" fill="#000" opacity=".15"/>'
    s+=f'<rect x="74" y="210" width="28" height="14" rx="2" fill="none" stroke="#F2C14E" stroke-width="2"/><path d="M80 217 H96" stroke="#F2C14E" stroke-width="2"/>'
    for i,y in enumerate((207,216,225,234)): s+=f'<rect x="{103+(i%2)}" y="{y}" width="{14-i}" height="9.5" rx="4.75" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="1"/>'
    s+=f'<path d="M104 246 Q112 244 116 236" stroke="{SKIN_D}" stroke-width="1" fill="none"/>'
    return s
def _old_ledger(cover='#B8322F'):
    # red bahi-khata held in front, viewer-left, with hand
    s=f'<g transform="rotate(-10 84 220)"><rect x="58" y="192" width="54" height="68" rx="4" fill="{cover}"/>'
    s+=f'<rect x="58" y="192" width="8" height="68" fill="#000" opacity=".15"/>'
    s+=f'<rect x="72" y="206" width="30" height="14" rx="2" fill="none" stroke="#F2C14E" stroke-width="2"/>'
    s+=f'<path d="M78 213 H96" stroke="#F2C14E" stroke-width="2"/></g>'
    s+=f'<path d="M100 214 C110 210 120 214 120 222 C120 232 108 236 98 232 Z" fill="{SKIN}"/>'
    s+=f'<path d="M104 220 H116 M104 226 H115" stroke="{SKIN_D}" stroke-width="1.6" stroke-linecap="round"/>'
    return s

def badge(cid, outfit, glasses=False, ring=NAVY):
    inner=background(cid)+hair_back()+f'<g transform="translate(0,-8)">{outfit}</g>'+face(glasses)+hair_front()+ledger()
    return (f'<defs><clipPath id="{cid}"><circle cx="128" cy="128" r="115"/></clipPath></defs>'
            f'<circle cx="128" cy="128" r="126" fill="{ring}"/><circle cx="128" cy="128" r="118" fill="#fff"/>'
            f'<g clip-path="url(#{cid})">{inner}</g>')

def lockup(sym,fn,c2):
    p1,w1=text_path('Dukaan Wali',LAT,70,282,112); p2,w2=text_path('Baatein',LAT,70,282,188)
    p3,w3=text_path('दुकान वाली बातें',DEV,30,284,232)
    b=sym+f'<path d="{p1}" fill="{NAVY}"/><path d="{p2}" fill="{c2}"/><path d="{p3}" fill="{NAVY}" opacity=".7"/>'
    open(fn,'w').write(svg(b,int(282+max(w1,w2)+20),256))

V=[('hisaab-suit',outfit_suit(),False),('hisaab-suit-glasses',outfit_suit(),True),('hisaab-blazer',outfit_blazer(),False)]
for n,o,g in V:
    open(n+'.svg','w').write(svg(badge('c'+n,o,g))); lockup(badge('l'+n,o,g),n+'-lockup.svg','#2F6DB5')
