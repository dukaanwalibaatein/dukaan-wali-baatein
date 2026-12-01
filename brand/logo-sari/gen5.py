import sys; sys.path.insert(0,'.')
from hbtext import text_path
FD='/home/claude/dukaan-wali-baatein/engine/fonts/'; LAT=FD+'Baloo2-800.ttf'; DEV=FD+'baloo-2-devanagari-800-normal.ttf'
NAVY='#1D3557'; GOLD='#E8B04A'
def svg(b,w=256,h=256): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>'

def background(cid,b1,b2,shelf,jar,aw1,aw2):
    s=f'<radialGradient id="bg{cid}" cx="50%" cy="40%" r="62%"><stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></radialGradient>'
    s+=f'<rect width="256" height="256" fill="url(#bg{cid})"/>'
    s+=f'<rect x="0" y="146" width="256" height="6" rx="3" fill="{shelf}"/>'
    for x,h,w in ((12,26,20),(36,18,22),(62,22,14),(184,20,16),(204,30,18),(226,18,22)):
        s+=f'<rect x="{x}" y="{146-h}" width="{w}" height="{h}" rx="5" fill="{jar}"/>'
    n=6; w=256/n
    s+=f'<rect x="0" y="0" width="256" height="34" fill="{aw1}"/>'
    for i in range(n):
        a=i*w; s+=f'<path d="M{a:.1f} 0 H{a+w:.1f} V34 A{w/2:.1f} {w/2:.1f} 0 0 1 {a:.1f} 34 Z" fill="{aw1 if i%2==0 else aw2}"/>'
    s+=f'<path d="M0 34 H256 V37 H0Z" fill="#000" opacity=".06"/>'
    return s

def hair_back(H, style):
    s=f'<path d="M128 44 C96 44 82 66 84 100 C85 114 88 124 96 130 L160 130 C168 124 171 114 172 100 C174 66 160 44 128 44Z" fill="{H}"/>'
    if style=='bun':
        pass
    if style=='plait':
        s+=f'<path d="M160 120 C172 140 172 170 166 200" stroke="{H}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    return s

def plait_front(H,HL):
    s=''
    for i,y in enumerate(range(162,226,12)):
        x=166+ (2 if i%2 else -2)
        s+=f'<ellipse cx="{x}" cy="{y}" rx="9" ry="7.5" fill="{H}"/><path d="M{x-6} {y-2} Q{x} {y+4} {x+6} {y-2}" stroke="{HL}" stroke-width="1.6" fill="none" opacity=".8"/>'
    s+=f'<rect x="160" y="224" width="12" height="6" rx="3" fill="{GOLD}"/>'
    return s

def face(SK,SD,glasses=False, grey=False, sindoor=True):
    s=f'<path d="M118 136 H138 V162 Q128 168 118 162Z" fill="{SD}"/>'
    s+=f'<path d="M93 100 C93 70 109 58 128 58 C147 58 163 70 163 100 C163 124 156 141 143 150 C136 155 120 155 113 150 C100 141 93 124 93 100Z" fill="{SK}"/>'
    s+=f'<ellipse cx="93.5" cy="108" rx="5" ry="8.5" fill="{SD}"/><ellipse cx="162.5" cy="108" rx="5" ry="8.5" fill="{SD}"/>'
    for ex in (93.5,162.5):  # jhumka
        s+=f'<circle cx="{ex}" cy="118" r="2.2" fill="{GOLD}"/><path d="M{ex-5} 127 Q{ex} 118 {ex+5} 127 Z" fill="{GOLD}"/><circle cx="{ex}" cy="129.5" r="1.6" fill="{GOLD}"/>'
    for cx,d in ((113,-1),(143,1)):
        s+=f'<path d="M{cx-10} 106 Q{cx} 98.5 {cx+10} 106 Q{cx} 111 {cx-10} 106Z" fill="#fff"/>'
        s+=f'<circle cx="{cx}" cy="105.3" r="4.9" fill="#4A2C1A"/><circle cx="{cx}" cy="105.3" r="2.4" fill="#140B07"/><circle cx="{cx+1.7}" cy="103.6" r="1.4" fill="#fff"/>'
        s+=f'<path d="M{cx-10.5} 106 Q{cx} 97.5 {cx+10.5} 106" stroke="#1E120C" stroke-width="2.3" fill="none" stroke-linecap="round"/>'
        s+=f'<path d="M{cx-8} 100.5 Q{cx} 95.5 {cx+8} 100.5" stroke="{SD}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'   # lid crease
        s+=f'<path d="M{cx-6} 110.6 Q{cx} 112.6 {cx+6} 110.6" stroke="{SD}" stroke-width="1" fill="none" stroke-linecap="round" opacity=".7"/>'  # under-eye
        s+=f'<path d="M{cx+10*d} 105.5 L{cx+13*d} 103" stroke="#1E120C" stroke-width="1.8" stroke-linecap="round"/>'
        s+=f'<path d="M{cx-8*d} 94.5 Q{cx+1*d} 87.5 {cx+12*d} 93.5" stroke="#2B1A12" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    s+=f'<path d="M127.5 109 Q125 120 128.5 123 Q131.5 123.5 132.5 121.5" stroke="{SD}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    s+=f'<path d="M119 121 Q114 126 115 133 M137 121 Q142 126 141 133" stroke="{SD}" stroke-width="1.3" fill="none" stroke-linecap="round" opacity=".55"/>'  # smile lines
    s+=f'<ellipse cx="105" cy="122" rx="7.5" ry="4.5" fill="#E07A6E" opacity=".25"/><ellipse cx="151" cy="122" rx="7.5" ry="4.5" fill="#E07A6E" opacity=".25"/>'
    # soft warm smile
    s+=f'<path d="M118.5 131.4 Q128 134.2 137.5 131.4 Q133.5 139.5 128 140 Q122.5 139.5 118.5 131.4Z" fill="#7E2833"/>'
    s+=f'<path d="M120.5 132.4 Q128 134.9 135.5 132.4 L134.8 134.4 Q128 136.4 121.2 134.4Z" fill="#fff"/>'
    s+=f'<path d="M117 131 Q122.5 128.8 128 130.4 Q133.5 128.8 139 131 Q128 133.6 117 131Z" fill="#B54A55"/>'
    s+=f'<path d="M122 138.2 Q128 142.4 134 138.2 Q128 140.6 122 138.2Z" fill="#C25A62"/>'
    s+=f'<circle cx="128" cy="91" r="3.2" fill="#C8202E"/>'   # bindi
    if glasses:
        for cx in (113,143): s+=f'<rect x="{cx-13.5}" y="96.5" width="27" height="18" rx="7" fill="#fff" fill-opacity=".1" stroke="#5A3A2A" stroke-width="2"/>'
        s+=f'<path d="M126.5 103 Q128 101.3 129.5 103" stroke="#5A3A2A" stroke-width="2" fill="none"/>'
    return s

def hair_front(H,HL,grey=False,sindoor=True):
    s=(f'<path d="M128 55 C107 55 93 68 91 98 C91 106 92 113 94 119 C97 99 105 84 117 75 C122 71 126 64 128 55Z" fill="{H}"/>'
       f'<path d="M128 55 C149 55 163 68 165 98 C165 106 164 113 162 119 C159 99 151 84 139 75 C134 71 130 64 128 55Z" fill="{H}"/>'
       f'<path d="M124 62 C110 66 100 76 96 92" stroke="{HL}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/>'
       f'<path d="M132 62 C146 66 156 76 160 92" stroke="{HL}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/>')
    if grey: s+=f'<path d="M121 64 C108 70 100 80 97 96" stroke="#CFC8C2" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    if sindoor: s+=f'<path d="M128 52 V61" stroke="#C8202E" stroke-width="2.6" stroke-linecap="round"/>'
    return s

def sari(blouse, sari_c, border, motif, SK):
    s=f'<path d="M30 268 C36 204 78 176 128 172 C178 176 220 204 226 268Z" fill="{blouse}"/>'
    s+=f'<path d="M110 172 Q128 198 146 172 Z" fill="{SK}"/>'              # neckline skin
    s+=f'<path d="M108 172 Q128 202 148 172" stroke="{border}" stroke-width="3" fill="none"/>'
    s+=f'<path d="M112 176 Q128 196 144 176" stroke="#1E120C" stroke-width="1.2" fill="none"/><path d="M124 190 L128 197 L132 190Z" fill="{GOLD}"/>'  # mangalsutra
    # pallu across chest to viewer-right shoulder
    s+=f'<path d="M138 172.4 C178 176.5 220 204 226 268 L66 268 C108 240 130 204 138 172Z" fill="{sari_c}"/>'
    s+=f'<path d="M66 268 C108 240 130 204 138 172" stroke="{border}" stroke-width="7" fill="none"/>'
    s+=f'<path d="M76 268 C114 240 136 204 145 173" stroke="{border}" stroke-width="1.6" fill="none" opacity=".8"/>'
    for t in (0.2,0.42,0.64,0.86):
        x=72+(138-72)*t+10; y=256-(256-172)*t+6
        s+=f'<circle cx="{x+14:.1f}" cy="{y+6:.1f}" r="2.4" fill="{motif}"/>'
    for x,y in ((178,214),(196,238),(166,240),(186,196)): s+=f'<circle cx="{x}" cy="{y}" r="2" fill="{motif}" opacity=".9"/>'
    return s

def prop_ledger(SK,SD,cover='#A8302D'):
    s=f'<rect x="58" y="194" width="54" height="72" rx="4" fill="{cover}"/><rect x="58" y="194" width="8" height="72" fill="#000" opacity=".16"/>'
    s+=f'<rect x="72" y="208" width="30" height="15" rx="2" fill="none" stroke="{GOLD}" stroke-width="2"/><path d="M78 215.5 H96" stroke="{GOLD}" stroke-width="2"/>'
    s+=hand(SK,SD,112,206)
    return s
def prop_calc(SK,SD):
    s=f'<rect x="66" y="194" width="46" height="66" rx="7" fill="#2E3440"/><rect x="72" y="200" width="34" height="13" rx="2" fill="#BFD8B8"/>'
    for r in range(3):
        for c in range(3): s+=f'<rect x="{73+c*12}" y="{219+r*11}" width="8" height="7" rx="2" fill="{"#E8B04A" if (r,c)==(2,2) else "#D8DEE9"}"/>'
    s+=hand(SK,SD,112,208)
    return s
def prop_chai(SK,SD):
    s=f'<path d="M70 200 H104 L100 236 Q87 243 74 236Z" fill="#B8663F"/><path d="M70 200 H104 L103 206 H71Z" fill="#7E3F24"/><path d="M76 216 Q87 220 98 216" stroke="#E8B04A" stroke-width="2" fill="none"/>'
    s+=f'<path d="M80 194 Q76 188 82 182 M92 194 Q88 188 94 182" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".85"/>'
    s+=hand(SK,SD,102,200)
    return s
def hand(SK,SD,x,y):
    # fingers wrap the right edge of the object, thumb on its front, forearm with bangles from below
    s=f'<path d="M{x-4} {y+40} L{x+16} {y+36} L{x+26} {y+60} L{x+2} {y+60}Z" fill="{SK}"/>'
    s+=f'<path d="M{x-2} {y+44} L{x+18} {y+40} M{x-1} {y+49} L{x+20} {y+45}" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>'
    s+=f'<path d="M{x} {y} C{x+10} {y-3} {x+16} {y+6} {x+16} {y+18} C{x+16} {y+32} {x+10} {y+40} {x} {y+40}Z" fill="{SK}"/>'
    for k in (10,19,28): s+=f'<path d="M{x+7} {y+k} H{x+15}" stroke="{SD}" stroke-width="1.2" stroke-linecap="round"/>'
    s+=f'<path d="M{x+6} {y+3} C{x-2} {y+1} {x-11} {y+4} {x-12} {y+9} C{x-12.5} {y+13} {x-6} {y+15} {x+6} {y+14}Z" fill="{SK}"/>'
    s+=f'<path d="M{x-11} {y+10} C{x-8} {y+14} {x-2} {y+14.5} {x+5} {y+14}" stroke="{SD}" stroke-width="1.2" fill="none" stroke-linecap="round"/>'
    s+=f'<ellipse cx="{x-8.5}" cy="{y+7.6}" rx="2.6" ry="2" fill="#fff" opacity=".35"/>'
    return s

def bubble(col):
    s=f'<g transform="translate(8,2)"><path d="M24 66 H72 A12 12 0 0 1 84 78 V96 A12 12 0 0 1 72 108 H54 L44 120 L46 108 H24 A12 12 0 0 1 12 96 V78 A12 12 0 0 1 24 66Z" fill="#fff" stroke="{NAVY}" stroke-width="2.5"/>'
    s+="".join(f'<circle cx="{34+i*14}" cy="87" r="4.5" fill="{col}"/>' for i in range(3))+'</g>'
    return s

V=[ # key, title, bg, sari, extras
 dict(key='sari1',name='Laal Sari',note='Maroon silk sari with gold border, low bun, sindoor and bindi, holding her bahi-khata.',
      bg=('#DCEBFA','#A9CBEE','#8FB8E3','#C4DCF4',NAVY,'#FFFFFF'), sari=('#E8B04A','#9E1F35',GOLD,'#F6D27A'), skin=('#D99A70','#BD7E58'),
      hair='bun', prop='ledger', ring=NAVY),
 dict(key='sari2',name='Chashma Sari',note='Teal sari, reading glasses and a silver streak: the experienced hisaab expert.',
      bg=('#E3F0FB','#B5D3F0','#97BEE6','#CBE1F5','#1F6F78','#FFFFFF'), sari=('#C2416E','#1F6F78',GOLD,'#F6D27A'), skin=('#CF9168','#B37450'),
      hair='bun', prop='ledger', glasses=True, grey=True, ring='#1F6F78'),
 dict(key='sari3',name='Choti Sari',note='Mustard sari with maroon border, long plait over the shoulder, holding a calculator.',
      bg=('#D8E8FA','#A3C6EC','#8AB4E0','#C0D9F3','#9E1F35','#FFF4DC'), sari=('#9E1F35','#E3A42E','#9E1F35','#9E1F35'), skin=('#C98B60','#AE6F48'),
      hair='plait', prop='calc', ring='#9E1F35'),
 dict(key='sari4',name='Chai Sari',note='Rani pink sari, warm smile, offering a kulhad of chai to every customer.',
      bg=('#E0EEFB','#ADCEF0','#93BBE4','#C7DEF5','#B0285F','#FFFFFF'), sari=('#2F6E4F','#C2306A',GOLD,'#F6D27A'), skin=('#DCA27A','#C0845E'),
      hair='bun', prop='chai', ring='#B0285F'),
 dict(key='sari5',name='Baatein Sari',note='Navy cotton sari with a speech bubble: the storyteller and narrator.',
      bg=('#E6F1FC','#B9D6F2','#9CC1E8','#CFE3F6',NAVY,'#FFFFFF'), sari=('#E8B04A','#22406E','#E8B04A','#F6D27A'), skin=('#D39570','#B77854'),
      hair='bun', prop='ledger', bubble=True, ring=NAVY),
]
H='#22140E'; HL='#5A3A28'

def badge(v,cid):
    b1,b2,sh,jar,a1,a2=v['bg']; blouse,sc,border,motif=v['sari']; SK,SD=v['skin']
    s=background(cid,b1,b2,sh,jar,a1,a2)+hair_back(H,v['hair'])
    s+=f'<g transform="translate(0,-12)">{sari(blouse,sc,border,motif,SK)}</g>'
    s+=face(SK,SD,v.get('glasses',False))+hair_front(H,HL,v.get('grey',False))
    if v['hair']=='plait': s+=plait_front(H,HL)
    s+={'ledger':prop_ledger,'calc':prop_calc,'chai':prop_chai}[v['prop']](SK,SD)
    if v.get('bubble'): s+=bubble(v['ring'])
    ring=v['ring']
    return (f'<defs><clipPath id="{cid}"><circle cx="128" cy="128" r="115"/></clipPath></defs>'
            f'<circle cx="128" cy="128" r="126" fill="{ring}"/><circle cx="128" cy="128" r="118" fill="#fff"/>'
            f'<g clip-path="url(#{cid})">{s}</g>')

def lockup(v):
    p1,w1=text_path('Dukaan Wali',LAT,70,282,112); p2,w2=text_path('Baatein',LAT,70,282,188)
    p3,w3=text_path('दुकान वाली बातें',DEV,30,284,232)
    b=badge(v,'l'+v['key'])+f'<path d="{p1}" fill="{NAVY}"/><path d="{p2}" fill="{v["ring"]}"/><path d="{p3}" fill="{NAVY}" opacity=".7"/>'
    open(v['key']+'-lockup.svg','w').write(svg(b,int(282+max(w1,w2)+20),256))

if __name__=='__main__':
    for v in V:
        open(v['key']+'.svg','w').write(svg(badge(v,'c'+v['key']))); lockup(v)
