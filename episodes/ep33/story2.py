"""Ep33: Dinesh ji's stationery, Bhubaneswar: 30-year-old shop, no school orders. Who Moved My Cheese? (Spencer Johnson). Voice 69.9 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S
from PIL import Image

DI, RA, BA, MA = "e33_dinesh", "e33_rahul", "e33_bachcha", "e33_maa"
def shop(mode="day"): return W2.room("DINESH STATIONERY", "#2E4A8C", "boxes", seed=33, mode=mode, theme="lilac", floor="tiles", wood="light")
def cnt(): return S.over(S.counter(1460, "#6E5A8C", "#8E7CB0"), S.notebooks(1380))
def front_night(shut=True):
    img = W2.facade("DINESH STATIONERY", "#2E4A8C", "Since 1996", seed=33, mode="evening", left_neighbor=("XEROX", "#E9862E"), right_neighbor=("MEDICAL", "#2E8B57"))
    img.alpha_composite(Image.new("RGBA", img.size, (20, 20, 56, 100)))
    if shut:
        img.alpha_composite(S.layer("".join(f'<rect x="120" y="{620+k*44}" width="840" height="36" fill="#6E7780" stroke="#4A5058" stroke-width="3"/>' for k in range(20))
                                    + '<rect x="420" y="900" width="240" height="110" rx="10" fill="#FBF7EE" stroke="#2B2B2E" stroke-width="4"/>'
                                    + '<text x="540" y="975" font-family="Baloo 2" font-weight="800" font-size="60" fill="#C8323A" text-anchor="middle">BAND</text>'))
    return img
CFG = dict(
    total=70.2,
    caps=[(0.1, 5.3, "30 saal purani dukaan… par is saal ek bhi school ka order nahi?"),
          (5.46, 13.4, "Bhubaneswar mein Dinesh ji ki stationery. Papa ke zamaane ki dukaan. Par schools ab seedha bade supplier se mangwaane lage."),
          (13.52, 25.3, "Ek raat 10 baje, Dinesh ji ka beta Rahul dukaan ke bahar khada tha. Ek bachcha aur uski maa project ka chart dhoondh rahe the. Dukaan band thi. Bachcha ro pada."),
          (25.44, 29.7, "Agle din Rahul ne Papa se kaha: \"Dukaan wahi, par kaam naya.\""),
          (29.78, 34.6, "Pehla: schools se seedha baat. Poori class ka set, ek saath."),
          (34.66, 40.6, "Doosra: printout, lamination, project ka saamaan. Jo bachche aakhri raat dhoondhte hain."),
          (40.74, 45.1, "Teesra: exam ke dino mein dukaan raat 11 baje tak."),
          (45.2, 51.3, "Agle mahine wahi bachcha raat ko aaya. Chart mila. Aur maa ne poori class ke group mein bata diya."),
          (51.36, 54.8, "Mahine ki bikri: ₹50,000 se ₹1,00,000."),
          (54.9, 62.5, "Spencer Johnson ki kitaab \"Who Moved My Cheese?\" kehti hai: badlaav rukta nahi, uske saath chalna padta hai."),
          (62.58, 66.7, "Kyunki dukaan purane naam se nahi… naye kaam se chalti hai.")],
    hl=["30 saal", "order nahi?", "bade supplier", "raat 10 baje,", "band thi.", "ro pada.", "kaam naya.\"", "class ka set,", "aakhri raat", "11 baje", "Chart mila.", "₹1,00,000.", "badlaav", "naye kaam"],
    sets=dict(shop=shop, night=lambda: shop("night"), cnt=cnt, shut=lambda: front_night(True), open=lambda: front_night(False),
              plain=lambda: W2.plain("#ECE3F4", "#E0D4EC"), plain2=lambda: W2.plain("#F7ECC9", "#EEDFB5")),
    shots=[
        dict(t=0.0, set="shop", fg="cnt", cast=[(DI, 1.0, 540, 1600, [(0, "rest", "worried"), (2.36, "facepalm", "sad")], "worried")], z=(1.0, 1.1)),
        dict(t=5.46, set="shop", fg="cnt", cast=[(DI, 0.95, 560, 1560, [(5.4, "show", "neutral"), (10.1, "shrug", "worried")], "neutral")], z=(1.08, 1.0)),
        dict(t=13.52, set="shut", cast=[(RA, 0.95, 780, 1880, "rest", "neutral"),
                                         (MA, 0.9, 260, 1900, [(18.5, "think", "worried")], "worried"), (BA, 0.7, 460, 1960, [(18.5, "rest", "worried"), (23.5, "facepalm", "sad")], "worried")]),
        dict(t=25.44, set="shop", fg="cnt", cast=[(DI, 0.9, 300, 1580, "think", "neutral"), (RA, 0.95, 780, 1600, "explain", "happy")]),
        dict(t=29.78, set="shop", fg="cnt", cast=[(RA, 0.95, 760, 1580, "phone", "happy", dict(rprop="phone"))]),
        dict(t=34.66, set="shop", fg="cnt", cast=[(DI, 0.95, 760, 1560, "show", "happy")]),
        dict(t=40.74, set="night", fg="cnt", cast=[(DI, 0.9, 300, 1580, "write", "happy"), (RA, 0.9, 780, 1580, "show", "happy")]),
        dict(t=45.2, set="open", cast=[(MA, 0.9, 260, 1900, [(45.2, "rest", "happy"), (49.0, "phone", "happy")], "happy", dict(rprop="phone")), (BA, 0.7, 500, 1960, "cheer", "happy"), (DI, 0.9, 820, 1880, "show", "happy")]),
        dict(t=51.36, set="plain", cast=[(DI, 0.95, 540, 1880, [(51.3, "explain", "happy"), (52.9, "cheer", "happy")], "happy")]),
        dict(t=54.9, set="plain2", cast=[]),
        dict(t=62.58, set="shop", fg="cnt", cast=[(DI, 0.9, 300, 1640, "wave", "happy"), (RA, 0.9, 780, 1640, "explain", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 5.46, 0.5),
        ("slam", 0.1, 5.46, "30 SAAL PURANI DUKAAN…", 320, 80, "#FFFFFF"), ("slam", 2.36, 5.46, "EK BHI ORDER NAHI?", 450, 86, "#FF3B30"),
        ("name", 5.6, 10.0, "Dinesh ji · Stationery, Bhubaneswar", 540, 420, "#2E4A8C"),
        ("label", 10.2, 13.4, "SCHOOLS: SEEDHA BADE SUPPLIER SE", 300),
        ("label", 13.6, 18.5, "RAAT 10 BAJE", 300),
        ("stamp", 22.32, 25.3, "DUKAAN BAND… BACHCHA RO PADA", 480, 52, "#3E3A44"),
        ("bubble", 26.0, 29.7, "Papa, dukaan wahi, par kaam naya!", 560, 600),
        ("rule", 29.78, 34.66, "PEHLA", "Schools se seedha: class ka set", "#2E8B57"),
        ("card", 30.8, 34.66, "set", lambda: A.text_card("CLASS SET", ["Class 5: 40 set", "School tak delivery"], 680, "#2E8B57"), 400, 780),
        ("rule", 34.66, 40.74, "DOOSRA", "Printout, lamination, project", "#2E6FB5"),
        ("card", 35.8, 40.74, "proj", lambda: A.text_card("PROJECT CORNER", ["Chart paper", "Printout", "Lamination"], 640, "#2E6FB5"), 400, 800),
        ("rule", 40.74, 45.2, "TEESRA", "Exam ke din: raat 11 baje tak", "#E9862E"),
        ("stamp", 47.38, 51.3, "CHART MILA!", 520, 76, "#2E8B57"),
        ("counter", 51.4, 54.9, 50000, 100000, "MAHINE KI BIKRI", 470, "₹"),
        ("book", 54.9, 62.58, "WHO MOVED", "MY CHEESE?", "Spencer Johnson", "Badlaav rukta nahi,", "uske saath chalna padta hai."),
        ("moral", 62.58, 66.82, "PURANE NAAM SE NAHI,", 64.5, "NAYE KAAM SE."),
        ("card", 62.8, 66.82, "chk", lambda: A.checklist(["Bade grahak se seedha baat", "Jo raat ko chahiye, woh rakho", "Zaroorat ke din, zyada der"]), 540, 700)],
    end=(66.82, ["Aapki dukaan mein", "is saal kya", "*BADLA* hai?"], 69.14),
    punch=[2.36, 10.2, 22.32, 26.0, 29.78, 34.66, 40.74, 47.38, 52.9, 64.5],
    hits=[("riser", 1.5), ("boom", 2.36)], shake=[(2.36, 20, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
