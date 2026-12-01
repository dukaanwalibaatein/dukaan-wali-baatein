from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
def text_path(txt, font, size, x, y, track=0):
    f=TTFont(font); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    s=size/upm; out=[]; cx=x
    for ch in txt:
        g=cmap.get(ord(ch)); 
        if g is None: continue
        pen=SVGPathPen(gs); tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[g].draw(tp)
        out.append(pen.getCommands()); cx+=gs[g].width*s+track
    return " ".join(out), cx-x-track
