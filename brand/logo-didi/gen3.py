import sys; sys.path.insert(0,'.'); sys.path.insert(0,'/home/claude/dukaan-wali-baatein/engine')
from hbtext import text_path
import char2 as C
FD='/home/claude/dukaan-wali-baatein/engine/fonts/'; LAT=FD+'Baloo2-800.ttf'; DEV=FD+'baloo-2-devanagari-800-normal.ttf'
INK='#2A1E2E'; CREAM='#FFF6E6'
def svg(b,w=256,h=256): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>'

C.PEOPLE.update({
 'didi1': dict(skin="#C98652", hair="bun", hcol="#2A1E1A", top="#C2416E", trim="#E9B44C", kind="saree", bindi=True, earrings=True, necklace=True),
 'didi2': dict(skin="#CF9462", hair="long", hcol="#2E1C14", top="#2F8F83", trim="#E9B44C", kind="kurti", earrings=True, bindi=True),
 'didi3': dict(skin="#D29A6A", hair="pony", hcol="#2A1E1A", top="#E0704A", trim="#B84E2E", kind="kurti", earrings=True, glasses=True),
 'didi4': dict(skin="#B9784A", hair="bun", hcol="#241A17", top="#3F8A57", trim="#E9B44C", kind="saree", bindi=True, earrings=True, necklace=True),
 'didi5': dict(skin="#C98652", hair="long", hcol="#2A1E1A", top="#E9B44C", trim="#9C2F4F", kind="kurti", earrings=True, bindi=True, necklace=True),
})
V=[ # name, person, gesture, prop, wall, wall2, awning, ring, label
 ('Saree Didi','didi1','wave','', '#D9CFF2','#C4B7E8',('#C8362B',CREAM),'#2A1E2E'),
 ('Kurti Didi','didi2','explain','', '#FBE3A6','#F3D27F',('#2F8F83',CREAM),'#2F8F83'),
 ('Hisaab Didi','didi3','show','file', '#CDEBDF','#B5DFCF',('#E0704A',CREAM),'#B84E2E'),
 ('Chai Didi','didi4','hold','cup', '#FBD9C4','#F6C3A6',('#3F8A57',CREAM),'#2F5E3E'),
 ('Baatein Didi','didi5','point','', '#CFE3F6','#B6D2EE',('#9C2F4F',CREAM),'#9C2F4F'),
]
STOCK=['#D9774B','#7FB8B0','#E9B44C','#E59AA8','#7EA6D8','#8DB27C','#8E7CC3']

def shelves(wall2):
    s=''
    for row,y in enumerate((96,150)):
        s+=f'<rect x="0" y="{y}" width="256" height="8" fill="#A8744B"/><rect x="0" y="{y+8}" width="256" height="4" fill="#8E5F3C" opacity=".5"/>'
        x=4; i=0
        while x<256:
            k=(i*3+row*5)%7; c=STOCK[k]; t=(i+row)%3
            if t==0:  # jar
                s+=f'<rect x="{x}" y="{y-24}" width="18" height="24" rx="5" fill="{c}" opacity=".9"/><rect x="{x+2}" y="{y-28}" width="14" height="6" rx="2" fill="#8E5F3C"/><rect x="{x+4}" y="{y-18}" width="4" height="12" rx="2" fill="#fff" opacity=".45"/>'; x+=24
            elif t==1:  # box
                s+=f'<rect x="{x}" y="{y-20}" width="22" height="20" rx="2" fill="{c}"/><rect x="{x+4}" y="{y-14}" width="14" height="6" rx="1" fill="#fff" opacity=".6"/>'; x+=26
            else:  # tall packet
                s+=f'<rect x="{x}" y="{y-30}" width="14" height="30" rx="3" fill="{c}"/><circle cx="{x+7}" cy="{y-18}" r="3.5" fill="#fff" opacity=".6"/>'; x+=19
            i+=1
    return s

def badge(v, cid, bubble=False):
    name,p,g,prop,wall,wall2,aw,ring=v
    kw=C.act(p,0.4,g,'happy',rprop=prop); kw.update(blink=False,eye_mood='neutral',tilt=-3,lean=0,breathe=0,look=0,mth='grin',lid=0.12)
    HANDS={'explain':(690,600),'show':(610,600),'hold':(590,630),'point':(700,560)}
    if g in HANDS: kw['ra']=HANDS[g]
    person=C.person_svg(p,**kw)
    s=f'<rect width="256" height="256" fill="{wall}"/>'+shelves(wall2)
    s+=f'<radialGradient id="g{cid}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    s+=f'<circle cx="128" cy="118" r="92" fill="url(#g{cid})"/>'
    sc=0.30
    s+=f'<g transform="translate({128-400*sc:.1f},{112-330*sc:.1f}) scale({sc})">{person}</g>'
    # counter
    s+=f'<rect x="0" y="228" width="256" height="40" fill="#B07A4E"/><rect x="0" y="222" width="256" height="9" rx="2" fill="#8E5F3C"/><rect x="0" y="231" width="256" height="3" fill="#000" opacity=".12"/>'
    # awning
    n=8; w=256/n; a1,a2=aw
    s+=f'<rect x="0" y="0" width="256" height="34" fill="{a1}"/>'
    for i in range(n):
        c=a1 if i%2==0 else a2; a=i*w
        s+=f'<path d="M{a:.1f} 0 H{a+w:.1f} V34 A{w/2:.1f} {w/2:.1f} 0 0 1 {a:.1f} 34 Z" fill="{c}"/>'
    s+=f'<path d="M0 34 Q128 40 256 34 L256 36 Q128 52 0 36Z" fill="#000" opacity=".08"/>'
    if bubble:
        s+=(f'<path d="M30 70 H76 A12 12 0 0 1 88 82 V100 A12 12 0 0 1 76 112 H62 L52 124 L52 112 H30 A12 12 0 0 1 18 100 V82 A12 12 0 0 1 30 70Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>')
        s+="".join(f'<circle cx="{40+i*13}" cy="91" r="4.5" fill="{ring}"/>' for i in range(3))
    return (f'<defs><clipPath id="{cid}"><circle cx="128" cy="128" r="114"/></clipPath></defs>'
            f'<circle cx="128" cy="128" r="126" fill="{ring}"/><circle cx="128" cy="128" r="117" fill="{CREAM}"/>'
            f'<g clip-path="url(#{cid})">{s}</g>')

def lockup(sym,fn,c2):
    p1,w1=text_path('Dukaan Wali',LAT,70,282,112); p2,w2=text_path('Baatein',LAT,70,282,188)
    p3,w3=text_path('दुकान वाली बातें',DEV,30,284,232)
    b=sym+f'<path d="{p1}" fill="{INK}"/><path d="{p2}" fill="{c2}"/><path d="{p3}" fill="{INK}" opacity=".7"/>'
    open(fn,'w').write(svg(b,int(282+max(w1,w2)+20),256))

for i,v in enumerate(V,1):
    open(f'didi{i}.svg','w').write(svg(badge(v,f'c{i}',bubble=(i==5))))
    lockup(badge(v,f'l{i}',bubble=(i==5)),f'didi{i}-lockup.svg',v[7])
