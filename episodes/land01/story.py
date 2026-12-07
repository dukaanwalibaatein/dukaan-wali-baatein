"""LANDSCAPE 01: Rani Bhabhi ka Dhaba. The Experience Economy (Pine & Gilmore). 16:9, 184 s narration (owner-approved script).
Owner rules: detailed real-world-inspired sets, real-world scale for people/vehicles/props (land.person + ppm), no music,
SFX 50%, no brand names, captions, every shot moves."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from PIL import Image, ImageDraw, ImageFilter
import dwb as D, land as L, dhaba as Dh, dhaba3 as D3, char2 as C
from dwb import ease, pop, F

TOTAL = 184.4
X0, X1, RY, FY = Dh.SHED["x0"], Dh.SHED["x1"], Dh.SHED["roof_y"], Dh.SHED["floor_y"]
P = [(0.1, 1.6, "Naya expressway khula…"), (1.9, 4.4, "aur dhabe ki roz ki kamaai ₹22,000 se"), (4.4, 6.6, "gir ke sirf ₹1,800 reh gayi."),
     (6.9, 10.0, "Par ek truck phir bhi har Thursday raat 2 baje,"), (10.2, 13.4, "3 km ghoom ke, isi purane raste se aata tha."),
     (14.0, 16.4, "Purane Jaipur highway pe ek dhaba."), (16.6, 19.0, "Charpaiyaan, mitti ka chulha,"), (19.0, 21.4, "aur board pe likha: Rani Dhaba."),
     (21.9, 24.0, "10 saal pehle pati ke jaane ke baad,"), (24.2, 26.4, "Rani ne akele yeh dhaba sambhaala."),
     (26.6, 29.2, "Truck wale unhe pyaar se Bhabhi bulaate the."), (29.6, 32.5, "Phir 3 km door naya expressway khula."),
     (32.9, 36.6, "Chamakta food plaza, AC, bade bade board."), (37.1, 39.9, "Ek hafte mein purana highway sunsaan ho gaya."),
     (40.2, 42.6, "6 mein se 4 kaarigaron ko jaana pada."), (43.1, 46.0, "Beti ki college fees ₹40,000 baaki thi."),
     (46.4, 49.8, "Raat ko chulha jalta… par charpaiyaan khaali rehti."), (50.2, 51.9, "Rani ne sab kuch try kiya."),
     (52.2, 54.6, "Daam kam kiye, naye items banaaye."), (54.8, 57.3, "Par expressway se koi utarta hi nahi tha."),
     (57.6, 58.9, "Bas ek truck."), (59.0, 60.9, "Har Thursday, raat 2 baje."), (61.2, 63.0, "Punjab ke Gurnam paaji."),
     (63.5, 65.6, "Ek raat Rani ne unse pooch hi liya"), (65.6, 68.5, "ki woh itna lamba rasta ghoom ke kyun aate hain."),
     (68.7, 71.5, "Gurnam paaji ne chai ka glass neeche rakha…"), (71.8, 74.5, "aur 10 saal purani ek raat yaad dilayi."),
     (74.9, 76.4, "Kadaake ki sardi thi."), (76.8, 78.7, "Unka truck yahin kharab hua tha,"), (78.8, 80.4, "aur unhe tez bukhaar tha."),
     (81.0, 83.4, "Rani ke pati ne unhe charpai pe sulaya."), (83.7, 86.4, "Rani ne raat bhar haldi wala doodh pilaya."),
     (86.6, 88.9, "Aur subah ek rupaya bhi nahi liya."), (89.2, 92.4, "Gurnam paaji ne kaha ki plaza pe khaana milta hai…"),
     (92.6, 94.5, "par yahan ghar milta hai."), (94.8, 98.2, "Us raat Rani der tak khaali charpaiyon ko dekhti rahi."),
     (98.6, 102.0, "Yeh truck wale mahine mein 20 din ghar se door rehte the."), (102.3, 104.2, "Unhe sirf khaana nahi chahiye tha…"),
     (104.5, 106.2, "unhe koi apna chahiye tha."), (106.5, 110.4, "Agle din, expressway ke exit pe ek board laga:"),
     (110.7, 113.3, "3 km aage, ghar jaisa khaana,"), (113.5, 115.8, "garam paani, charpai pe aaram."),
     (116.2, 118.1, "Rani ne ek phone number shuru kiya."), (118.4, 120.6, "Driver ek ghante pehle phone karte,"),
     (120.7, 123.2, "aur pahunchte hi garam roti taiyaar milti."), (123.5, 126.3, "Dhabe ke kone mein ek chhota sa corner bana,"),
     (126.5, 128.2, "charging aur wifi ke saath,"), (128.4, 130.2, "taaki driver khaate khaate"), (130.3, 132.1, "apne bachchon ko video call pe dekh sakein."),
     (132.4, 135.2, "Baat ek driver se doosre driver tak gayi."), (135.5, 138.6, "6 mahine mein har raat 200 truck rukne lage."),
     (138.9, 140.9, "Roz ki kamaai ₹35,000."), (141.1, 144.1, "Chaaron kaarigar wapas aaye, aur 5 naye bhi."),
     (144.4, 146.0, "Beti ki fees bhi bhari gayi…"), (146.2, 149.4, "aur uska naam ab dhabe ke hisaab ki copy mein hai."),
     (149.6, 151.0, "Aur ek Thursday raat,"), (151.2, 153.9, "Gurnam paaji ke saath ek naujawan bhi utra."),
     (154.1, 157.9, "Unka beta. Naya driver, apne pehle safar pe."), (158.1, 160.4, "Gurnam paaji ne use Rani se milwaya…"),
     (160.6, 163.3, "aur kaha ki yeh tera doosra ghar hai."), (163.6, 165.7, "Joseph Pine aur James Gilmore ki kitaab"),
     (166.2, 168.0, "\"The Experience Economy\" kehti hai:"), (168.4, 171.5, "log cheez se zyada uss ehsaas ke paise dete hain,"),
     (171.7, 173.3, "jo unhe yaad reh jaata hai."), (173.6, 178.4, "Kyunki… dhaba raste se nahi, rishton se chalta hai."),
     (179.2, 181.6, "Safar mein aapka favourite dhaba kaunsa hai?"), (181.9, 183.6, "Comment mein \"DHABA\" likho.")]
D.set_captions(P, ["₹22,000", "₹1,800", "Thursday", "2 baje", "Rani Dhaba", "Bhabhi", "expressway", "sunsaan", "₹40,000",
                   "khaali", "Gurnam paaji", "10 saal", "bukhaar", "haldi wala doodh", "ek rupaya", "ghar", "20 din", "koi apna",
                   "board", "phone", "garam roti", "video call", "200 truck", "₹35,000", "beta", "doosra ghar",
                   "The Experience Economy", "ehsaas", "rishton", "DHABA"])

_c = {}
def cache(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]
WIDE = lambda m="night", tr=0, lights=True, dusty=False, busy=True: cache(f"w{m}{lights}{busy}",
                                                                          lambda: D3.dhaba3(m, lights_on=lights, busy_props=busy))
YARD = lambda m="night", corner=False: cache(f"y{m}{corner}", lambda: D3.yard3(m, corner))
EXP = lambda: cache("exp", D3.expressway3)
BOARD = lambda txt=True: cache(f"board{txt}", lambda: D3.exit3("day", txt))
CAB = lambda: cache("cab", D3.cab3)
KIT = lambda m="night": cache(f"k{m}", lambda: D3.kitchen3(m))
KFG = lambda: cache("kfg", lambda: D3.kitchen3_fg(800, 10))
PLAIN = lambda: cache("pl", lambda: Dh.plain())
PLAIN2 = lambda: cache("pl2", lambda: Dh.plain("#DDEAF3", "#C8DAEA"))
MED = Dh.MED
KIT_SCALE = dict(base=520.0, y0=1000.0, persp=1400.0)

def ambient_wide(img, t, night=True, lights=True, fire=True):
    if lights: Dh.bulbs(img, t, D3.bulb_pts(), on=True)
    if fire: Dh.fire(img, X0 + 600, FY - 128, t, 0.5)
    Dh.steam(img, X0 + 150, FY - 205, t, 4, 0.8); Dh.steam(img, X0 + 270, FY - 200, t + 0.4, 3, 0.7)
    if night and lights: Dh.moths(img, t, X0 + 590, RY + 48)

def truck_at(img, x, ground_y, col="#E9862E", face=1, lights=False, t=0):
    """Truck at real size: 9 m long at the ground line ground_y (wide-set scale)."""
    P_ = L.ppm(ground_y); k = 3.5 * P_ / 520.0
    cabs = {"#E9862E": "#3E86B8", "#2E8B57": "#E9B44C", "#D8423A": "#2E8B57", "#8E7CC3": "#D8423A", "#C9A06A": "#8A9AA8"}
    sp = D3.truck2_sprite(col, cabs.get(col, "#3E86B8"), round(k, 2), flip=(face != 1))
    img.alpha_composite(sp, (int(x), int(ground_y - sp.height)))
    if lights:
        hx = x + sp.width - 10 if face == 1 else x + 10
        Dh.headlight(img, hx, ground_y - sp.height * 0.32, t, face)
    return sp.width

_PARK = [880, 800, 940, 740]   # ground lines on the open road (front truck first)
def road_right_x(gy):
    """x of the road's near (right) edge, line 760,656 -> 560,1080, at ground line gy."""
    return 760 - (gy - 656) * 200 / 424
def on_road_x(gy):
    """Left x so a 3.5-unit truck sits ON the road with its front just inside the right edge."""
    return road_right_x(gy) + 20 - int(3.5 * L.ppm(gy))
_PCOL = ["#E9862E", "#2E8B57", "#D8423A", "#8E7CC3"]
def parked(img, n):
    """Trucks standing on the road in front of the dhaba; far ones drawn first."""
    order = sorted(range(n), key=lambda i: _PARK[i])
    for i in order:
        gy = _PARK[i]; truck_at(img, on_road_x(gy), gy, _PCOL[i], 1)

def num_card(img, t, t0, big, small, cx, cy, col="#D8423A", w=560):
    def dr(d, c):
        d.text((w / 2, 88), big, font=F(96), fill=col, anchor="mm"); d.text((w / 2, 168), small, font=F(38, "Semi"), fill="#3A2C24", anchor="mm")
    L.card(img, t, t0, w, 210, dr, cx, cy)

def chip(img, t, t0, txt, cx, cy, col, rot=0):
    f = F(42); w = int(ImageDraw.Draw(img).textlength(txt, font=f) + 70)
    c = D.panel(w, 92, 46, col); d = ImageDraw.Draw(c); d.text((w / 2, 48), txt, font=f, fill="#FFFFFF", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, rot)

def bubble(img, t, t0, txt, cx, cy, fill="#FFFFFF", w=None):
    a = pop(t, t0, 0.3)
    if a <= 0: return
    f = F(40); tw = ImageDraw.Draw(img).textlength(txt, font=f); w = w or int(tw + 80)
    c = Image.new("RGBA", (w + 20, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 100), 40, fill=fill, outline="#3A2C24", width=4)
    d.polygon([(w * 0.3, 96), (w * 0.3 + 40, 96), (w * 0.3 + 6, 140)], fill=fill, outline="#3A2C24")
    d.rectangle((w * 0.3 + 4, 92, w * 0.3 + 36, 100), fill=fill)
    d.text((w / 2, 52), txt, font=f, fill="#3A2C24", anchor="mm")
    D.paste_pop(img, c, t, t0, cx, cy, 0)

def phone_card(img, t, t0, cx, cy, who="pihu"):
    if t < t0: return
    w, h = 300, 560
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 40, fill="#2B2B33", outline="#14141A", width=6)
    d.rounded_rectangle((16, 50, w - 16, h - 60), 16, fill="#FBE3C8")
    kid = C.render(who, 0.34, **C.act(who, t, "wave", "happy", talking=True, seed=0.3))
    c.alpha_composite(kid.crop((40, 40, 312, 340)).resize((268, 296)), (16, 150))
    d.rounded_rectangle((w / 2 - 40, 20, w / 2 + 40, 32), 6, fill="#14141A")
    d.ellipse((w / 2 - 28, h - 50, w / 2 + 28, h - 6), fill="#D8423A")
    D.paste_pop(img, c, t, t0, cx, cy, 4)

def garland_photo(img, cx, cy, k=1.0):
    w, h = int(190 * k), int(230 * k)
    c = Image.new("RGBA", (w + 40, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rectangle((20, 10, 20 + w, 10 + h), fill="#6B4A32", outline="#3A2C24", width=4)
    d.rectangle((32, 22, 8 + w, h - 2), fill="#F3E6CC")
    face = C.render("ranipati", 0.36 * k, **C.act("ranipati", 0, "rest", "happy", talking=False, seed=0))
    bb = face.getbbox(); fc = face.crop((bb[0], bb[1], bb[2], bb[1] + int(h * 0.95)))
    fc = fc.resize((int(w - 30), int((w - 30) * fc.height / fc.width)))
    c.alpha_composite(fc.crop((0, 0, fc.width, min(fc.height, h - 30))), (34, 26))
    for i in range(16):
        a = math.pi * (0.1 + 0.8 * i / 15); x = 20 + w / 2 - math.cos(a) * w * 0.55; y = 10 + h * 0.15 + math.sin(a) * h * 0.85
        d.ellipse((x - 11 * k, y - 11 * k, x + 11 * k, y + 11 * k), fill="#FF9A3D" if i % 2 else "#FFD54A", outline="#B5612E")
    img.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

# ------------------------------------------------------------------ shots
def s_hook_exp(t):
    img = EXP().copy(); Dh.exp_traffic(img, t); return img

def s_hook_empty(t):
    img = WIDE("evening", 0, lights=False).copy(); ambient_wide(img, t, night=False, lights=False)
    L.person(img, "rani", X0 + 720, FY + 6, t, "think", "sad", 0.2, h=1.58)
    return img

def s_truck_arrives(t):
    img = WIDE("night", 0).copy(); ambient_wide(img, t)
    # drives up the left lane of the road toward the dhaba and stops on the road beside it
    p = ease(min(1, (t - 6.9) / 5.5)); gy = 960 + p * (880 - 960)
    xe = on_road_x(880); x = -int(3.5 * L.ppm(gy)) - 40 + p * (xe + int(3.5 * L.ppm(880)) + 40)
    truck_at(img, x, gy, "#E9862E", 1, lights=True, t=t)
    return img

def s_old_days(t):
    img = WIDE("day", 0, lights=False).copy(); parked(img, 2); ambient_wide(img, t, night=False, lights=False)
    L.person(img, "rani", X0 + 720, FY + 6, t, "stir", "happy", 0.2, h=1.58)
    L.person(img, "driver2", 1040, 954, t, "hold", "happy", 0.6, h=1.72, sit=True, seat_y=852, rprop="glass")
    L.person(img, "driver3", 1500, 976, t, "explain", "happy", 1.1, h=1.7, sit=True, seat_y=874)
    L.person(img, "kabir", 760, 1070, t, "wave", "happy", 1.6, h=1.75)
    return img

def s_rani_kitchen(t):
    img = KIT("day").copy()
    garland_photo(img, 1520, 330, 1.0)
    L.person(img, "rani", 860, 1180, t, "stir", "neutral" if t < 26.6 else "happy", 0.2, h=1.58, **KIT_SCALE)
    img.alpha_composite(KFG()); Dh.fire(img, 860, 690, t, 0.8); Dh.steam(img, 1260, 690, t, 4, 1.0)
    return img

def s_expressway(t):
    img = EXP().copy(); Dh.exp_traffic(img, t * 1.4); return img

def s_deserted(t):
    img = WIDE("day", 0, lights=False, dusty=True, busy=False).copy()
    for i in range(10):
        x = ((t - 37) * 260 + i * 260) % 2200 - 140; y = 820 + 40 * math.sin(i * 1.7 + t)
        Dh._blob(img, x, y, 40, (225, 200, 150), 0.25)
    return img

def s_workers(t):
    img = WIDE("day", 0, lights=False, dusty=True).copy(); ambient_wide(img, t, night=False, lights=False, fire=False)
    L.person(img, "rani", X1 - 80, 990, t, "rest", "sad", 0.2, h=1.58)
    for k, (nm, x0) in enumerate([("chhotu", 640), ("munna", 760)]):
        x = x0 - max(0, t - 40.4) * 70
        L.person(img, nm, x, 960 + k * 20, t, "rest", "sad", 0.4 + k, h=1.66, back=True, walk=1)
    if t >= 43.1: L.person(img, "ranibeti", X1 - 260, 1010, t, "hold", "worried", 0.9, h=1.54, rprop="file")
    return img

def s_night_empty(t):
    img = WIDE("night", 0).copy(); ambient_wide(img, t)
    L.person(img, "rani", X0 + 720, FY + 6, t, "rest", "sad", 0.2, h=1.58)
    return img

def s_tries(t):
    img = WIDE("day", 0, lights=False).copy(); ambient_wide(img, t, night=False, lights=False)
    L.person(img, "rani", 1100, 990, t, "explain" if t < 54.8 else "facepalm", "neutral" if t < 54.8 else "sad", 0.2, h=1.58)
    return img

def s_gurnam_arrives(t):
    img = WIDE("night", 0).copy(); ambient_wide(img, t)
    truck_at(img, on_road_x(880), 880, "#E9862E", 1, lights=False)
    L.person(img, "rani", X0 + 720, FY + 6, t, "wave" if t > 61.2 else "rest", "happy", 0.2, h=1.58)
    x = min(1040, 560 + (t - 57.6) * 160)
    if x < 1040: L.person(img, "gurnam", x, 980, t, "rest", "happy", 0.6, h=1.78, walk=1)
    else: L.person(img, "gurnam", 1040, 954, t, "hold", "happy", 0.6, h=1.78, sit=True, seat_y=852, rprop="glass")
    return img

def s_ask(t):
    img = YARD("night").copy(); Dh.bulbs(img, t, Dh.yard_bulbs()); Dh.fire(img, 1430, 412, t, 0.9)
    L.person(img, "gurnam", 620, 1040, t, "hold" if t < 69.8 else "think", "neutral" if t < 71.8 else "sad", 0.6, h=1.78,
             sit=True, seat_y=815, rprop="glass" if t < 70.6 else "", **MED)
    L.person(img, "rani", 1040, 1010, t, "explain" if t < 68.6 else "rest", "neutral", 0.2, h=1.58, talking=(63.5 <= t <= 68.5), **MED)
    return img

def s_flashback(t):
    if t < 80.8:
        img = WIDE("fog", 0, lights=False).copy()
        truck_at(img, on_road_x(880), 880, "#C9A06A", 1)
        L.person(img, "gurnam", 660, 1000, t, "facepalm", "tired", 0.6, h=1.78)
        L.person(img, "ranipati", 960, 990, t, "point", "worried", 0.4, h=1.72)
        Dh.fog_drift(img, t, 0.5)
    else:
        img = YARD("fog").copy()
        L.person(img, "gurnam", 560, 1040, t, "rest", "tired", 0.6, h=1.78, sit=True, seat_y=815, **MED)
        L.person(img, "ranipati", 1000, 1010, t, "show" if t < 86.6 else "wave", "happy", 0.4, h=1.72, **MED)
        if t >= 83.7: L.person(img, "rani", 260, 1010, t, "show", "happy", 0.2, h=1.58, rprop="glass", **MED)
        Dh.fog_drift(img, t, 0.4 if t < 86.6 else 0.15)
    return Dh.sepia(img, 0.55)

def s_quote(t):
    img = YARD("night").copy(); Dh.bulbs(img, t, Dh.yard_bulbs()); Dh.fire(img, 1430, 412, t, 0.9)
    L.person(img, "gurnam", 520, 1060, t, "explain" if t < 92.6 else "rest", "happy", 0.6, h=1.78, sit=True, seat_y=815,
             talking=(89.2 <= t <= 94.5), scale_mul=1.25, **MED)
    return img

def s_rani_alone(t):
    img = WIDE("night", 0).copy(); ambient_wide(img, t)
    L.person(img, "rani", 760, 1060, t, "rest", "sad", 0.2, h=1.58, back=True)
    return img

def s_board(t):
    img = BOARD(t >= 110.7).copy()
    if t < 110.7:
        d = ImageDraw.Draw(img)
        a = min(1, (t - 106.5) / 3.5); d.text((1475, 272), "RANI DHABA"[:int(10 * a) + 1], font=F(54), fill="#D8423A", anchor="mm")
    L.person(img, "rani", 1040, 820, t, "show", "happy", 0.2, h=1.58, base=165, y0=800, persp=600)
    L.person(img, "munna", 1860, 830, t, "explain", "happy", 0.4, h=1.66, base=165, y0=800, persp=600)
    for i in range(4):
        x = ((t - 106.5) * 600 + i * 520) % 2400 - 300; d = ImageDraw.Draw(img)
        y = 760 - x * 0.04
        d.rounded_rectangle((x, y - 34, x + 120, y), 8, fill=["#D8423A", "#3E86B8", "#E9B44C", "#2E8B57"][i], outline="#2E2E33", width=3)
    return img

def s_phone(t):
    a = CAB().copy()
    a_p = C.render("driver2", 0.78, **C.act("driver2", t, "phone", "happy", talking=(118.4 <= t <= 120.6), seed=0.6, rprop="phone"))
    a.alpha_composite(a_p, (400, 1080 - 780)); Dh.steering(a)
    b = KIT("night").copy()
    L.person(b, "rani", 860, 1180, t, "phone" if t < 120.7 else "stir", "happy", 0.2, h=1.58, rprop="phone" if t < 120.7 else "", **KIT_SCALE)
    b.alpha_composite(KFG()); Dh.fire(b, 860, 690, t, 0.8)
    if t > 120.7: Dh.steam(b, 1260, 690, t, 5, 1.2)
    img = Image.new("RGBA", (L.LW, L.LH))
    img.paste(a.crop((200, 0, 1160, 1080)), (0, 0)); img.paste(b.crop((380, 0, 1340, 1080)), (960, 0))
    ImageDraw.Draw(img).rectangle((952, 0, 968, 1080), fill="#FFFDF4")
    return img

def s_corner(t):
    img = YARD("night", corner=True).copy(); Dh.bulbs(img, t, Dh.yard_bulbs())
    L.person(img, "driver3", 620, 1040, t, "phone", "happy", 1.1, h=1.7, sit=True, seat_y=815, rprop="phone", **MED)
    if t >= 128.4: phone_card(img, t, 128.5, 1120, 600)
    if t >= 130.3: D.hearts_rise(img, t, 130.3, 1120, 380)
    return img

def s_busy(t):
    n = 1 if t < 134.5 else (2 if t < 136.5 else 4)
    img = WIDE("night", 0).copy(); parked(img, n); ambient_wide(img, t)
    L.person(img, "rani", X0 + 720, FY + 6, t, "stir", "happy", 0.2, h=1.58)
    L.person(img, "driver2", 1040, 954, t, "hold", "happy", 0.6, h=1.72, sit=True, seat_y=852, rprop="glass")
    L.person(img, "driver3", 1500, 976, t, "explain", "happy", 1.1, h=1.7, sit=True, seat_y=874)
    if t >= 141.1:
        L.person(img, "chhotu", X0 + 300, FY + 8, t, "stir", "happy", 0.4, h=1.66)
        L.person(img, "munna", 1250, 1060, t, "show", "happy", 0.8, h=1.66, rprop="plate")
    return img

def s_beti(t):
    img = KIT("night").copy()
    L.person(img, "ranibeti", 1000, 1180, t, "write", "happy", 0.9, h=1.54, **KIT_SCALE)
    img.alpha_composite(KFG())
    return img

def s_son(t):
    img = WIDE("night", 0).copy(); parked(img, 3); ambient_wide(img, t)
    L.person(img, "rani", 1200, 990, t, "wave" if t < 158 else "cheer", "happy", 0.2, h=1.58)
    x = min(880, 300 + (t - 149.6) * 140)
    walking = x < 880
    L.person(img, "gurnam", x, 1000, t, "rest" if walking else "explain", "happy", 0.6, h=1.78, walk=walking, talking=(160.6 <= t <= 163.3))
    L.person(img, "gurnamputt", x - 150, 1030, t, "rest" if walking else "wave", "happy", 1.4, h=1.74, walk=walking)
    return img

def s_book(t):
    img = PLAIN().copy(); e = t - 163.6
    def dr(d, c):
        d.rounded_rectangle((330, 30, 690, 92), 31, fill="#3F3A37"); d.text((510, 62), "AAJ KI KITAAB", font=F(36, "Semi"), fill="#FFC83D", anchor="mm")
        d.text((510, 180), "THE EXPERIENCE", font=F(84), fill="#D9653B", anchor="mm"); d.text((510, 280), "ECONOMY", font=F(96), fill="#2F8F80", anchor="mm")
        d.text((510, 360), "— Joseph Pine & James Gilmore", font=F(36, "Medium"), fill="#6A5A4E", anchor="mm")
        if t >= 168.4:
            d.text((510, 460), "Log cheez se zyada", font=F(46), fill="#3A2C24", anchor="mm")
            d.text((510, 520), "ehsaas ke paise dete hain.", font=F(46), fill="#3A2C24", anchor="mm")
    L.card(img, t, 163.7, 1020, 600, dr, 760, 520 + 10 * math.sin(t * 1.6), rot=-1.5 + 0.8 * math.sin(t * 0.9))
    ges = "explain" if (t // 2.2) % 2 == 0 else "show"
    L.person(img, "rani", 1500, 1240, t, ges, "happy", 0.2, h=1.58, talking=True, base=520, y0=1000, persp=1400)
    if t >= 168.4: D.hearts_rise(img, t, 168.5, 1790, 520)
    return img

def s_end(t):
    img = WIDE("night", 0).copy(); parked(img, 4); ambient_wide(img, t)
    L.person(img, "rani", X0 + 720, FY + 6, t, "wave", "happy", 0.2, h=1.58)
    L.person(img, "gurnam", 1040, 954, t, "hold", "happy", 0.6, h=1.78, sit=True, seat_y=852, rprop="glass")
    L.person(img, "gurnamputt", 1500, 976, t, "wave", "happy", 1.4, h=1.74, sit=True, seat_y=874)
    L.person(img, "ranibeti", 1250, 1060, t, "wave", "happy", 0.9, h=1.54)
    return img

# (start, fn, z0, z1, x0, x1, y0, y1)  camera on the 1920x1080 canvas
SHOTS = [(0.0, s_hook_exp, 1.0, 1.08, 960, 1000, 540, 520), (3.6, s_hook_empty, 1.15, 1.3, 1200, 1300, 560, 600),
         (6.9, s_truck_arrives, 1.0, 1.06, 900, 860, 540, 560), (14.0, s_old_days, 1.04, 1.12, 860, 1120, 560, 560),
         (21.8, s_rani_kitchen, 1.0, 1.06, 900, 960, 540, 520), (29.6, s_expressway, 1.12, 1.0, 1300, 960, 500, 540),
         (37.0, s_deserted, 1.0, 1.06, 960, 900, 540, 560), (40.2, s_workers, 1.06, 1.0, 1000, 960, 560, 540),
         (46.3, s_night_empty, 1.25, 1.45, 1250, 1280, 600, 620), (50.2, s_tries, 1.1, 1.18, 1150, 1180, 600, 620),
         (57.5, s_gurnam_arrives, 1.0, 1.1, 900, 1000, 560, 600), (63.4, s_ask, 1.0, 1.08, 900, 860, 560, 580),
         (74.8, s_flashback, 1.06, 1.0, 900, 960, 580, 540), (89.1, s_quote, 1.0, 1.1, 820, 900, 600, 620),
         (94.7, s_rani_alone, 1.05, 1.25, 900, 820, 580, 680), (106.4, s_board, 1.0, 1.08, 1300, 1400, 520, 500),
         (116.1, s_phone, 1.02, 1.0, 960, 960, 540, 540), (123.4, s_corner, 1.0, 1.08, 1000, 1100, 560, 560),
         (132.3, s_busy, 1.2, 1.0, 1100, 960, 600, 540), (144.3, s_beti, 1.0, 1.06, 960, 1000, 540, 540),
         (149.5, s_son, 1.0, 1.06, 900, 960, 540, 560), (163.5, s_book, 1.0, 1.12, 900, 1060, 540, 520),
         (173.5, s_end, 1.12, 1.0, 1100, 960, 600, 540)]
CUTS = [s[0] for s in SHOTS]
PUNCH = [4.4, 39.3, 44.4, 93.4, 137.2, 139.8, 160.6, 176.1]

def overlays(img, t):
    if t < 3.6: L.label(img, "NAYA EXPRESSWAY", t, 0.2, y=90)
    if 3.6 <= t < 6.9:
        num_card(img, t, 3.7, "₹22,000" if t < 4.6 else "₹1,800", "roz ki kamaai", 420, 300, "#2E8B57" if t < 4.6 else "#D8423A")
    if 6.9 <= t < 14.0:
        L.card(img, t, 7.0, 560, 140, lambda d, c: d.text((280, 72), "THURSDAY · RAAT 2:00", font=F(50), fill="#3A2C24", anchor="mm"), 420, 880)
    if 14.0 <= t < 21.8:
        L.label(img, "PURANA JAIPUR HIGHWAY", t, 14.1, y=90)
    if 21.8 <= t < 29.6:
        L.label(img, "RANI · 10 SAAL SE AKELE", t, 22.0, y=90)
        if t >= 26.6: bubble(img, t, 26.7, "Bhabhi, 2 roti aur!", 400, 330, "#FFF1C9")
    if 29.6 <= t < 37.0:
        if t >= 32.9: chip(img, t, 32.95, "FOOD PLAZA", 360, 220, "#D8423A", -3)
        if t >= 34.7: chip(img, t, 34.75, "AC", 620, 300, "#3E86B8", 3)
        if t >= 35.5: chip(img, t, 35.55, "BADE BOARD", 360, 380, "#8E7CC3", -2)
    if 37.0 <= t < 40.2 and t >= 38.8: D.stamp(img, t, 38.85, "SUNSAAN", 420, 2.0, x=960, size=96, col="#FFFFFF", bgc="#7A6A5E")
    if 40.2 <= t < 46.3:
        if t >= 40.2: num_card(img, t, 40.3, "6 se 2", "kaarigar", 420, 220, "#D8423A", 460)
        if t >= 43.1: num_card(img, t, 43.2, "₹40,000", "college fees baaki", 420, 470, "#D8423A", 520)
    if 50.2 <= t < 57.5:
        if t >= 52.2:
            def dr(d, c):
                d.text((260, 70), "DAL FRY", font=F(48), fill="#3A2C24", anchor="mm")
                d.text((170, 150), "₹80", font=F(64), fill="#9A8F86", anchor="mm"); d.line((110, 150, 230, 150), fill="#D8423A", width=8)
                d.text((360, 150), "₹60", font=F(72), fill="#2E8B57", anchor="mm")
            L.card(img, t, 52.25, 520, 220, dr, 420, 260)
        if t >= 53.3: chip(img, t, 53.35, "NAYE ITEMS", 420, 470, "#E9862E", -3)
        if t >= 54.8: D.stamp(img, t, 54.85, "0 GRAHAK", 700, 2.4, x=420, size=80, col="#FFFFFF", bgc="#D8423A")
    if 57.5 <= t < 63.4:
        L.card(img, t, 59.0, 560, 140, lambda d, c: d.text((280, 72), "THURSDAY · RAAT 2:00", font=F(50), fill="#3A2C24", anchor="mm"), 1560, 920)
        if t >= 61.2: L.label(img, "GURNAM PAAJI · PUNJAB", t, 61.25, y=880, x=1320)
    if 74.8 <= t < 89.1:
        L.label(img, "10 SAAL PEHLE", t, 74.9, y=90)
        if t >= 83.7: chip(img, t, 83.75, "HALDI WALA DOODH", 1500, 260, "#E9B44C", 3)
        if t >= 86.6: chip(img, t, 86.65, "₹0 LIYA", 1500, 380, "#2E8B57", -3)
    if 89.1 <= t < 94.7:
        if t >= 90.6: L.big_text(img, t, 90.65, "PLAZA PE KHAANA…", 1350, 330, 92, "#FFFFFF")
        if t >= 92.6: L.big_text(img, t, 92.65, "YAHAN GHAR.", 1350, 470, 120, "#FFD54A")
    if 94.7 <= t < 106.4:
        if t >= 98.6: num_card(img, t, 98.7, "20 DIN", "har mahine ghar se door", 420, 230, "#3E86B8", 600)
        if t >= 104.5: L.big_text(img, t, 104.55, "KOI APNA.", 430, 450, 120, "#FFD54A")
    if 116.1 <= t < 123.4:
        L.label(img, "1 GHANTA PEHLE PHONE", t, 116.3, y=90)
        if t >= 120.7: chip(img, t, 120.75, "GARAM ROTI TAIYAAR", 1440, 220, "#D9653B", 2)
    if 123.4 <= t < 132.3:
        L.label(img, "CHARGING + WIFI CORNER", t, 123.5, y=90)
    if 132.3 <= t < 144.3:
        if t >= 135.5: num_card(img, t, 135.6, "200 TRUCK", "har raat", 420, 230, "#2E8B57", 540)
        if t >= 138.9: num_card(img, t, 139.0, "₹35,000", "roz ki kamaai", 420, 480, "#2E8B57", 520)
        if t >= 141.1: chip(img, t, 141.15, "4 WAPAS + 5 NAYE", 420, 680, "#3E86B8", 0)
    if 144.3 <= t < 149.5:
        def dr(d, c):
            d.text((280, 60), "DHABE KA HISAAB", font=F(40), fill="#8A5A3B", anchor="mm")
            for i in range(4): d.line((60, 110 + i * 44, 500, 110 + i * 44), fill="#D8CDB8", width=2)
            d.text((280, 160), "College fees: BHARI", font=F(44), fill="#2E8B57", anchor="mm")
            if t >= 146.2: d.text((280, 240), "Likhne wali: Beti", font=F(40), fill="#3E86B8", anchor="mm")
        L.card(img, t, 144.4, 560, 290, dr, 1460, 300, 2, "#FFFBF0")
    if 149.5 <= t < 163.5:
        if t >= 154.1: L.label(img, "GURNAM PAAJI KA BETA · PEHLA SAFAR", t, 154.2, y=90)
        if t >= 160.6: L.big_text(img, t, 160.65, "\"YEH TERA DOOSRA GHAR HAI.\"", 1220, 335, 76, "#FFD54A")
    if t >= 173.5:
        L.big_text(img, t, 173.7, "RASTE SE NAHI,", 470, 200, 96, "#FFFFFF")
        if t >= 176.1: L.big_text(img, t, 176.15, "RISHTON SE.", 470, 330, 120, "#FFD54A")
        if t >= 179.2:
            def dr(d, c):
                d.text((320, 56), "Comment mein likho", font=F(42, "Semi"), fill="#FFF8EC", anchor="mm")
                d.rounded_rectangle((120, 96, 520, 196), 24, fill="#E0803E"); d.text((320, 146), "\"DHABA\"", font=F(80), fill="#FFFFFF", anchor="mm")
            L.card(img, t, 179.3, 640, 230, dr, 1560, 520, -2, "#16302B")

def frame(t):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t)
    st, fn, z0, z1, x0, x1, y0, y1 = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else TOTAL
    p = ease((t - st) / max(0.1, en - st))
    img = fn(t)
    img = L.camera(img, z0 + (z1 - z0) * p, x0 + (x1 - x0) * p + 3 * math.sin(t * 0.7), y0 + (y1 - y0) * p + 2 * math.sin(t * 1.1))
    overlays(img, t)
    return L.finish(img, t, st, PUNCH)

SFX_POPS = [0.2, 3.7, 4.6, 7.0, 14.1, 22.0, 26.7, 32.95, 34.75, 35.55, 38.85, 40.3, 43.2, 52.25, 53.35, 54.85, 59.0, 61.25, 74.9, 83.75,
            86.65, 90.65, 92.65, 98.7, 104.55, 110.7, 116.3, 120.75, 123.5, 128.5, 135.6, 139.0, 141.15, 144.4, 154.2, 160.65, 163.7,
            173.7, 176.15, 179.3]

if __name__ == "__main__":
    out = os.path.join(HERE, "render"); os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        os.chdir(out); L.run(frame, TOTAL, None, None, preview=sys.argv[1:])
    else:
        D.audio_bed(TOTAL, [(a, b) for a, b, _ in P], SFX_POPS, CUTS[1:], os.path.join(out, "bed.wav"))
        L.run(frame, TOTAL, os.path.join(out, "video_bed.mp4"), os.path.join(out, "bed.wav"))
