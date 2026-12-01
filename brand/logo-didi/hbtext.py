import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_c={}
def text_path(txt, font, size, x, y, track=0, anchor='start'):
    if font not in _c:
        data=open(font,'rb').read(); _c[font]=(hb.Font(hb.Face(data)),TTFont(font))
    hf,tf=_c[font]; gs=tf.getGlyphSet(); order=tf.getGlyphOrder(); upm=tf['head'].unitsPerEm; s=size/upm
    buf=hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(hf,buf,{})
    total=sum(p.x_advance for p in buf.glyph_positions)*s+track*(len(buf.glyph_infos)-1)
    if anchor=='middle': x-=total/2
    cx=x; out=[]
    for i,p in zip(buf.glyph_infos,buf.glyph_positions):
        pen=SVGPathPen(gs); tp=TransformPen(pen,(s,0,0,-s,cx+p.x_offset*s,y-p.y_offset*s)); gs[order[i.codepoint]].draw(tp)
        out.append(pen.getCommands()); cx+=p.x_advance*s+(track if p.x_advance else 0)
    return " ".join(out), total
