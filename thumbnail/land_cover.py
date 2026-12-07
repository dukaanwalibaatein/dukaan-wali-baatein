"""Landscape YouTube thumbnail (1920x1080 -> 1280x720) in the scene-cover style, version A:
episode set + big characters, Bricolage headline on a Patta panel, stat box, Kitaab pill.
usage: python3 thumbnail/land_cover.py out.jpg"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter
import thumbnail as T
import char2 as C
from scene_cover import shadow_panel, ImageFont_head

W, H = 1920, 1080
P = T.NAMED["patta"]

sp = importlib.util.spec_from_file_location("st", os.path.join(HERE, "..", "episodes", "land01", "story.py"))
st = importlib.util.module_from_spec(sp); sp.loader.exec_module(st)

def put(img, name, gesture, mood, cx, waist, scale):
    a = C.act(name, 0.6, gesture, mood, False, 0.0)
    img.alpha_composite(C.render(name, scale, **a), (int(cx - 400 * scale), int(waist - 1000 * scale)))

def main(out):
    img = st.WIDE("night", 0).copy(); st.parked(img, 2); st.ambient_wide(img, 0.5)
    img = img.convert("RGBA").filter(ImageFilter.GaussianBlur(2.5))
    # characters large on the right: Gurnam (turban) and Rani
    put(img, "gurnam", "explain", "happy", 1360, 1170, 0.62)
    put(img, "rani", "wave", "happy", 1690, 1150, 0.62)
    d = ImageDraw.Draw(img)
    L = 64
    # brand pill
    fb = T.F("Inter-SemiBold.otf", 34); brand = "DukaanWaliBaatein"; bw = fb.getlength(brand) + 96
    shadow_panel(img, (L, 56, L + bw, 122), 33, P["bg"], 10, 4, 70)
    img.alpha_composite(T.icon_img("shop", P["text"], 46, 18), (L + 18, 66))
    d = ImageDraw.Draw(img); d.text((L + 74, 89), brand, font=fb, fill=P["text"], anchor="lm")
    # headline panel
    fe = T.F("Inter-Medium.otf", 38); fh = ImageFont_head(124)
    lines = ["Highway chala gaya,", None]
    top, R = 150, 1060
    shadow_panel(img, (L, top, R, top + 420), 36, P["bg"])
    d = ImageDraw.Draw(img)
    d.text((L + 46, top + 40), "Roz ki kamaai ₹22,000 se ₹1,800…", font=fe, fill=P["muted"])
    d.text((L + 46, top + 170), "Highway gaya,", font=fh, fill=P["text"], anchor="lm")
    hl = "Rani nahi gayi"; w_ = fh.getlength(hl)
    d.rounded_rectangle((L + 34, top + 248, L + 46 + w_ + 26, top + 380), 16, fill=P["accent"])
    d.text((L + 58, top + 316), hl, font=fh, fill="#FFFFFF", anchor="lm")
    # stat box
    sb = (L, 650, L + 600, 850)
    shadow_panel(img, sb, 28, P["bg"])
    d = ImageDraw.Draw(img)
    d.text((sb[0] + 38, sb[1] + 78), "₹35,000", font=ImageFont_head(104), fill=P["accent"], anchor="lm")
    d.text((sb[0] + 40, sb[1] + 156), "roz ki kamaai, wapas", font=T.F("Inter-SemiBold.otf", 38), fill=P["text"], anchor="lm")
    # kitaab pill
    fk = T.F("Inter-SemiBold.otf", 34); kt = "Kitaab: The Experience Economy"; kw = fk.getlength(kt) + 52
    shadow_panel(img, (L, 880, L + kw, 944), 32, "#FFFFFF", 8, 3, 60)
    d = ImageDraw.Draw(img); d.text((L + 26, 912), kt, font=fk, fill="#3A2C24", anchor="lm")
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)

if __name__ == "__main__":
    main(sys.argv[1])
