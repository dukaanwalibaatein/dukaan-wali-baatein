import sys; sys.path.insert(0,'.'); sys.path.insert(0,'/home/claude/dukaan-wali-baatein/engine')
from hbtext import text_path
import char2 as C
FD='/home/claude/dukaan-wali-baatein/engine/fonts/'; DEV=FD+'baloo-2-devanagari-800-normal.ttf'; LAT=FD+'Baloo2-800.ttf'
INK='#231A2E'; RED='#C8362B'; YEL='#F7C948'; CREAM='#FBF1DC'; TERRA='#C8673F'; TERRA2='#A9512F'; TEAL='#2F7F78'; LAV='#CFC5EC'
def svg(b,w=256,h=256): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>'

# ---------- D: Painted signboard (no character) ----------
def D_symbol():
    s=f'<rect x="12" y="28" width="232" height="200" rx="18" fill="{INK}"/><rect x="24" y="40" width="208" height="176" rx="10" fill="{YEL}"/>'
    s+=f'<rect x="32" y="48" width="192" height="160" rx="6" fill="none" stroke="{RED}" stroke-width="4"/>'
    for x,y in ((40,56),(216,56),(40,200),(216,200)): s+=f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>'
    p,_=text_path('दुकान',DEV,62,128,122,anchor='middle'); s+=f'<path d="{p}" fill="{RED}"/>'
    p,_=text_path('वाली बातें',DEV,40,128,180,anchor='middle'); s+=f'<path d="{p}" fill="{INK}"/>'
    return s
def D_lockup():
    W=620
    s=f'<rect x="10" y="14" width="{W-20}" height="228" rx="20" fill="{INK}"/><rect x="24" y="28" width="{W-48}" height="200" rx="10" fill="{YEL}"/>'
    s+=f'<rect x="34" y="38" width="{W-68}" height="180" rx="6" fill="none" stroke="{RED}" stroke-width="4"/>'
    p,_=text_path('दुकान वाली बातें',DEV,74,W/2,138,anchor='middle'); s+=f'<path d="{p}" fill="{RED}"/>'
    p,_=text_path('DUKAAN WALI BAATEIN',LAT,28,W/2,192,track=5,anchor='middle'); s+=f'<path d="{p}" fill="{INK}"/>'
    return svg(s,W,256)

# ---------- E: Gullak mascot ----------
def E_symbol():
    s=f'<circle cx="128" cy="128" r="120" fill="{CREAM}"/>'
    s+=f'<ellipse cx="128" cy="222" rx="70" ry="10" fill="#E6D6B4"/>'
    s+=f'<rect x="98" y="56" width="60" height="26" rx="10" fill="{TERRA2}"/>'                     # knob
    s+=f'<ellipse cx="128" cy="148" rx="90" ry="76" fill="{TERRA}"/>'
    s+=f'<path d="M48 120 Q128 92 208 120" stroke="{TERRA2}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    s+=f'<rect x="110" y="56" width="36" height="8" rx="4" fill="{INK}"/>'                         # slot
    s+=f'<g><circle cx="128" cy="36" r="20" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
    p,_=text_path('₹',LAT,30,128,47,anchor='middle'); s+=f'<path d="{p}" fill="{INK}"/></g>'
    # painted band
    s+=f'<path d="M50 178 Q60 168 70 178 T90 178 T110 178 T130 178 T150 178 T170 178 T190 178 T206 176" stroke="{CREAM}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    for x in (62,98,134,170,198): s+=f'<circle cx="{x}" cy="198" r="4" fill="{YEL}"/>'
    # face: lidded almond eyes
    for cx in (100,156):
        s+=f'<ellipse cx="{cx}" cy="138" rx="15" ry="17" fill="#fff" stroke="{INK}" stroke-width="4"/>'
        s+=f'<circle cx="{cx+2}" cy="142" r="8" fill="{INK}"/><circle cx="{cx+5}" cy="139" r="2.5" fill="#fff"/>'
        s+=f'<path d="M{cx-16} 128 Q{cx} 116 {cx+16} 128 Z" fill="{TERRA2}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s+=f'<circle cx="78" cy="164" r="9" fill="#E88B6A"/><circle cx="178" cy="164" r="9" fill="#E88B6A"/>'
    s+=f'<path d="M110 160 Q128 186 146 160 Z" fill="{INK}"/><path d="M118 172 Q128 180 138 172 Q128 168 118 172Z" fill="#E86F6F"/>'
    return s

# ---------- F: Channel-style shopkeeper (char2) in shop window ----------
C.PEOPLE['host']=dict(skin="#C98652", hair="side", hcol="#2A1E1A", top="#E9B44C", trim="#C99530", kind="kurta", mustache=True, vest="#2F7F78", body=1.08)
def F_symbol(cid='f'):
    kw=C.act('host',0.4,'wave','happy'); kw.pop('blink'); kw['blink']=False; kw['eye_mood']='neutral'; kw['tilt']=-3; kw['lean']=0; kw['breathe']=0
    person=C.person_svg('host',**kw)
    bg=f'<circle cx="128" cy="128" r="120" fill="{LAV}"/>'
    # shelves with stock
    cols=['#D9774B','#7FB8B0','#E9B44C','#E59AA8','#7EA6D8','#8DB27C']
    for row,y in enumerate((78,132)):
        bg+=f'<rect x="0" y="{y+30}" width="256" height="7" fill="#A8744B"/>'
        for i in range(9):
            x=6+i*28; h=18+((i+row)%3)*6
            bg+=f'<rect x="{x}" y="{y+30-h}" width="22" height="{h}" rx="3" fill="{cols[(i+row*2)%6]}"/>'
    sc=0.30
    fig=f'<g transform="translate({128-400*sc:.1f},{112-330*sc:.1f}) scale({sc})">{person}</g>'
    counter=f'<rect x="0" y="206" width="256" height="60" fill="#A8744B"/><rect x="0" y="200" width="256" height="10" fill="#8E5F3C"/>'
    aw=''; n=8; w=256/n
    aw+=f'<rect x="0" y="0" width="256" height="40" fill="{RED}"/>'
    for i in range(n):
        c=RED if i%2==0 else CREAM; a=i*w
        aw+=f'<path d="M{a:.1f} 0 H{a+w:.1f} V40 A{w/2:.1f} {w/2:.1f} 0 0 1 {a:.1f} 40 Z" fill="{c}"/>'
    inner=bg+fig+counter+aw
    return (f'<defs><clipPath id="{cid}"><circle cx="128" cy="128" r="120"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{inner}</g><circle cx="128" cy="128" r="118" fill="none" stroke="{INK}" stroke-width="5"/>')

def lockup(sym,name,c1,c2):
    s=sym; p1,w1=text_path('Dukaan Wali',LAT,70,282,118); p2,w2=text_path('Baatein',LAT,70,282,196)
    p3,w3=text_path('दुकान वाली बातें',DEV,30,284,236)
    s+=f'<path d="{p1}" fill="{c1}"/><path d="{p2}" fill="{c2}"/>'
    open(name,'w').write(svg(s,int(282+max(w1,w2)+20),256))
open('d-symbol.svg','w').write(svg(D_symbol())); open('d-lockup.svg','w').write(D_lockup())
open('e-symbol.svg','w').write(svg(E_symbol())); lockup(E_symbol(),'e-lockup.svg',INK,TERRA)
open('f-symbol.svg','w').write(svg(F_symbol())); lockup(F_symbol('f2'),'f-lockup.svg',INK,TEAL)
