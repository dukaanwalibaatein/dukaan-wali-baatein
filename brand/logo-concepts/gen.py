import sys; sys.path.insert(0,'.')
from textpath import text_path
FONT='/home/claude/dukaan-wali-baatein/engine/fonts/Baloo2-800.ttf'
INK='#1E1B3A'; HALDI='#F4B63F'; SIND='#D9442B'; CREAM='#FFF4E2'; SKIN='#E9A77C'; SKIN2='#D48B60'; HAIR='#2A1A14'; GREY='#E9E4DA'; TEAL='#2F8F83'
def svg(body,w=256,h=256): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'

def awning(x0,x1,ytop,n,cols,bar):
    w=(x1-x0)/n; r=w/2; yb=ytop+40; s=f'<rect x="{x0-4}" y="{ytop-14}" width="{x1-x0+8}" height="16" rx="8" fill="{bar}"/>'
    for i in range(n):
        a=x0+i*w; c=cols[i%len(cols)]
        s+=f'<path d="M{a:.1f} {ytop} H{a+w:.1f} V{yb} A{r:.1f} {r:.1f} 0 0 1 {a:.1f} {yb} Z" fill="{c}"/>'
    return s
def bubble(x0,y0,x1,y1,r,col,tailx):
    return (f'<path d="M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 1 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 1 {x1-r} {y1} '
            f'H{tailx+30} L{tailx-6} {y1+30} L{tailx+2} {y1} H{x0+r} A{r} {r} 0 0 1 {x0} {y1-r} V{y0+r} A{r} {r} 0 0 1 {x0+r} {y0} Z" fill="{col}"/>')
def dots(cx,cy,gap,r,col): return "".join(f'<circle cx="{cx+(i-1)*gap}" cy="{cy}" r="{r}" fill="{col}"/>' for i in range(3))

# ---------- A: Baat-Dukaan (awning + speech bubble) ----------
def A(mono=False):
    a1,a2,b,d,bar=(('#000','#000','#000','#fff','#000') if mono else (SIND,CREAM,INK,HALDI,INK))
    if mono:
        s=awning(36,220,52,4,['#000'],'#000')
        s+="".join(f'<rect x="{36+i*46-3}" y="50" width="6" height="90" fill="#fff"/>' for i in (1,2,3))
    else:
        s=awning(36,220,52,4,[SIND,HALDI],INK)
    s+=bubble(36,126,220,200,26,b,70)+dots(128,163,30,11,d)
    return s

# ---------- B: Didi badge ----------
def B():
    s=f'<circle cx="128" cy="128" r="120" fill="{HALDI}"/>'
    # body / saree (fits in circle)
    s+=f'<path d="M44 214 C52 176 86 164 128 164 C170 164 204 176 212 214 A120 120 0 0 1 44 214 Z" fill="{SIND}"/>'
    s+=f'<path d="M150 166 C176 170 196 182 206 204 L196 220 C186 196 168 182 140 176 Z" fill="{INK}"/>'  # pallu border
    s+=f'<rect x="114" y="140" width="28" height="30" rx="10" fill="{SKIN2}"/>'  # neck
    # bun + hair back
    s+=f'<circle cx="128" cy="50" r="22" fill="{HAIR}"/><circle cx="128" cy="104" r="54" fill="{HAIR}"/>'
    s+=f'<circle cx="128" cy="112" r="47" fill="{SKIN}"/>'
    # hair front with centre parting
    s+=f'<path d="M78 112 C78 72 104 56 128 56 C152 56 178 72 178 112 C168 94 150 86 128 86 C106 86 88 94 78 112 Z" fill="{HAIR}"/><path d="M128 62 V84" stroke="{SKIN2}" stroke-width="3" stroke-linecap="round"/>'
    s+=f'<circle cx="128" cy="94" r="5" fill="{SIND}"/>'  # bindi
    s+=f'<path d="M100 114 Q108 106 116 114" stroke="{HAIR}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s+=f'<path d="M140 114 Q148 106 156 114" stroke="{HAIR}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s+=f'<path d="M110 132 Q128 148 146 132 Z" fill="{INK}"/>'
    s+=f'<circle cx="80" cy="126" r="6" fill="{HALDI}" stroke="{INK}" stroke-width="3"/><circle cx="176" cy="126" r="6" fill="{HALDI}" stroke="{INK}" stroke-width="3"/>'
    s+=f'<circle cx="104" cy="128" r="7" fill="#F08A7A" opacity=".55"/><circle cx="152" cy="128" r="7" fill="#F08A7A" opacity=".55"/>'
    s=f'<defs><clipPath id="bc"><circle cx="128" cy="128" r="120"/></clipPath></defs><g clip-path="url(#bc)">{s}</g>'
    # speech bubble top-right
    s+=f'<path d="M176 34 H224 A14 14 0 0 1 238 48 V66 A14 14 0 0 1 224 80 H204 L190 94 L192 80 H176 A14 14 0 0 1 162 66 V48 A14 14 0 0 1 176 34 Z" fill="{INK}"/>'
    s+=dots(200,57,13,5,HALDI)
    return s

# ---------- C: Chacha ji badge ----------
def C():
    s=f'<rect x="8" y="8" width="240" height="240" rx="56" fill="{TEAL}"/>'
    # awning strip at top
    s+=awning(8+28,248-28,30,6,[SIND,CREAM],INK).replace('rx="8"','rx="8" opacity="1"')
    # kurta
    s+=f'<path d="M48 248 C52 208 84 194 128 194 C172 194 204 208 208 248 Z" fill="{HALDI}"/>'
    s+=f'<rect x="114" y="174" width="28" height="26" rx="10" fill="{SKIN2}"/>'
    # head
    s+=f'<ellipse cx="128" cy="140" rx="48" ry="50" fill="{SKIN}"/>'
    s+=f'<ellipse cx="80" cy="144" rx="9" ry="12" fill="{SKIN2}"/><ellipse cx="176" cy="144" rx="9" ry="12" fill="{SKIN2}"/>'
    s+=f'<path d="M80 132 C80 112 88 104 94 102 L96 132 Z" fill="{GREY}"/><path d="M176 132 C176 112 168 104 162 102 L160 132 Z" fill="{GREY}"/>'
    # glasses
    for cx in (108,148): s+=f'<circle cx="{cx}" cy="138" r="15" fill="{CREAM}" stroke="{INK}" stroke-width="5"/><circle cx="{cx}" cy="140" r="5" fill="{INK}"/>'
    s+=f'<path d="M123 136 Q128 132 133 136" stroke="{INK}" stroke-width="5" fill="none"/>'
    # mustache
    s+=f'<path d="M128 160 C116 154 100 156 92 166 C86 172 78 170 76 164 C76 176 90 182 104 176 C114 172 122 168 128 168 C134 168 142 172 152 176 C166 182 180 176 180 164 C178 170 170 172 164 166 C156 156 140 154 128 160 Z" fill="{GREY}" stroke="{INK}" stroke-width="3"/>'
    # open book held in front
    s+=f'<path d="M66 210 Q100 204 128 216 Q156 204 190 210 L192 246 L64 246 Z" fill="{SIND}"/>'
    s+=f'<path d="M72 206 Q100 202 126 214 L126 244 Q100 234 72 238 Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
    s+=f'<path d="M184 206 Q156 202 130 214 L130 244 Q156 234 184 238 Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
    return f'<defs><clipPath id="c"><rect x="8" y="8" width="240" height="240" rx="56"/></clipPath></defs><g clip-path="url(#c)">{s}</g>'

def lockup(sym,name,col,col2=None):
    p1,w1=text_path('Dukaan Wali',FONT,70,282,118); p2,w2=text_path('Baatein',FONT,70,282,196)
    w=int(282+max(w1,w2)+20)
    body=f'{sym}<path d="{p1}" fill="{col}"/><path d="{p2}" fill="{col2 or col}"/>'
    open(name,'w').write(svg(body,w,256))

for n,f in [('a-symbol.svg',A()),('a-symbol-black.svg',A(True)),('b-symbol.svg',B()),('c-symbol.svg',C())]:
    open(n,'w').write(svg(f))
lockup(A(),'a-lockup.svg',INK,SIND); lockup(B(),'b-lockup.svg',INK,SIND); lockup(C(),'c-lockup.svg',INK,TEAL)
