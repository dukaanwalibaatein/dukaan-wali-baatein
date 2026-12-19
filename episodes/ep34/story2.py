"""Ep34: Prakash's milk & curd shop, Mysuru: sells all day, nothing saved. Your Money or Your Life (Vicki Robin). Voice 66.5 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S

PR, LA, KI = "e34_prakash", "e34_lakshmi", "e34_kiran"
def shop(): return S.over(W2.room("PRAKASH DAIRY", "#2E6FB5", "jars", seed=34, theme="mint", floor="stone", wood="white"), S.milk_cans(300, 1300, 4))
def bike(img, t): img.alpha_composite(S.layer(S.cycle(560, 1760, 1.2)))
CFG = dict(
    total=66.8,
    caps=[(0.1, 4.6, "Din bhar doodh bikta… par mahine ke end mein haath khaali?"),
          (4.7, 12.2, "Mysuru mein Prakash ki doodh-dahi ki dukaan. Subah se raat tak line. Par galle mein kabhi kuch nahi bachta."),
          (12.26, 22.4, "Bete Kiran se cycle ka waada tha. Teesri baar Prakash ne kaha: \"Agle mahine.\" Kiran ne kuch nahi kaha. Bas cycle ki dukaan se nazar hata li."),
          (22.52, 28.5, "Patni Lakshmi ne ek copy di. \"Har rupaya likho.\" Ek mahine baad sach saamne aaya."),
          (28.62, 34.6, "Udhaar, rishtedaaron ka muft doodh, aur chhote kharche: ₹8,000 har mahine."),
          (34.7, 38.3, "Pehla: galle ke saath copy. Chai tak likho."),
          (38.42, 43.1, "Doosra: dukaan se apni tankha alag. Ghar ka kharcha usi se."),
          (43.22, 46.6, "Teesra: har Sunday, Lakshmi ke saath hisaab."),
          (46.72, 49.5, "3 mahine baad, Kiran ki nayi cycle."),
          (49.58, 52.7, "Aur bachat: zero se ₹10,000 mahina."),
          (52.82, 58.8, "Vicki Robin ki kitaab \"Your Money or Your Life\" kehti hai: paisa ginoge, tabhi rukega."),
          (58.88, 62.5, "Kyunki ghar kamaai se nahi… hisaab se chalta hai.")],
    hl=["doodh bikta…", "haath khaali?", "kuch nahi", "\"Agle mahine.\"", "nazar hata li.", "\"Har rupaya likho.\"", "₹8,000", "copy.", "tankha alag.", "hisaab.", "nayi cycle.", "₹10,000", "ginoge,", "hisaab"],
    sets=dict(shop=shop, cnt=lambda: S.counter(1460, "#5E8C8E", "#7FAEB0"), home=lambda: W2.living_room("evening"),
              plain=lambda: W2.plain("#E2F0E6", "#D3E6DA"), plain2=lambda: W2.plain("#F8E2D3", "#F0D3C1")),
    props=[(46.72, 49.58, bike)],
    shots=[
        dict(t=0.0, set="shop", fg="cnt", cast=[(PR, 1.0, 540, 1600, [(0, "show", "happy"), (2.2, "facepalm", "sad")], "happy")], z=(1.0, 1.1)),
        dict(t=4.7, set="shop", fg="cnt", cast=[(PR, 0.95, 560, 1560, [(4.7, "show", "happy"), (9.0, "shrug", "worried")], "happy")], z=(1.08, 1.0)),
        dict(t=12.26, set="home", cast=[(KI, 0.8, 300, 1960, [(12.2, "rest", "happy"), (17.9, "rest", "sad")], "happy", dict(back=True, back_t=19.5)), (PR, 0.95, 770, 1900, [(12.2, "explain", "tired"), (17.9, "facepalm", "sad")], "tired")]),
        dict(t=22.52, set="home", cast=[(LA, 0.95, 300, 1900, [(22.5, "hold", "neutral"), (24.5, "explain", "neutral")], "neutral"), (PR, 0.95, 770, 1900, [(22.5, "rest", "tired"), (26.2, "write", "worried")], "tired")]),
        dict(t=28.62, set="plain", cast=[(PR, 1.25, 540, 2080, [(28.6, "think", "worried"), (31.5, "facepalm", "sad")], "worried")]),
        dict(t=34.7, set="shop", fg="cnt", cast=[(PR, 0.95, 760, 1560, "write", "happy")]),
        dict(t=38.42, set="shop", fg="cnt", cast=[(PR, 0.95, 560, 1560, "explain", "happy")]),
        dict(t=43.22, set="home", cast=[(LA, 0.95, 300, 1900, "write", "happy"), (PR, 0.95, 770, 1900, "explain", "happy")]),
        dict(t=46.72, set="home", cast=[(KI, 0.8, 330, 1960, "cheer", "happy"), (PR, 0.9, 800, 1900, "cheer", "happy")]),
        dict(t=49.58, set="plain", cast=[(PR, 0.95, 540, 1880, [(49.5, "explain", "happy"), (51.0, "cheer", "happy")], "happy")]),
        dict(t=52.82, set="plain2", cast=[]),
        dict(t=58.88, set="home", cast=[(LA, 0.85, 300, 1940, "wave", "happy"), (PR, 0.9, 780, 1920, "explain", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 4.7, 0.5),
        ("slam", 0.1, 4.7, "DIN BHAR DOODH BIKTA…", 320, 80, "#FFFFFF"), ("slam", 2.2, 4.7, "HAATH KHAALI?", 450, 100, "#FF3B30"),
        ("card", 2.4, 4.7, "galla", lambda: A.text_card("GALLA", ["Mahine ke end: ₹0"], 560, "#C8323A"), 760, 1180),
        ("name", 4.8, 7.7, "Prakash · Doodh-dahi, Mysuru", 540, 420, "#2E6FB5"),
        ("label", 7.78, 12.2, "SUBAH SE RAAT TAK LINE", 300),
        ("bubble", 14.4, 17.8, "Agle mahine, pakka.", 560, 640),
        ("stamp", 19.4, 22.4, "NAZAR HATA LI", 520, 72, "#3E3A44"),
        ("bubble", 23.4, 26.1, "Har rupaya likho.", 360, 640),
        ("card", 28.62, 34.7, "sach", lambda: A.text_card("1 MAHINE KA SACH", ["Udhaar", "Rishtedaar: muft doodh", "Chhote kharche"], 720, "#C8323A"), 540, 640),
        ("stamp", 31.6, 34.6, "₹8,000 HAR MAHINE", 980, 64, "#C8323A"),
        ("rule", 34.7, 38.42, "PEHLA", "Galle ke saath copy: chai tak", "#2E8B57"),
        ("rule", 38.42, 43.22, "DOOSRA", "Dukaan se apni tankha alag", "#2E6FB5"),
        ("card", 39.4, 43.22, "tankha", lambda: A.text_card("TANKHA", ["Prakash: ₹20,000", "Ghar ka kharcha: usi se"], 700, "#2E6FB5"), 400, 780),
        ("rule", 43.22, 46.72, "TEESRA", "Har Sunday: saath mein hisaab", "#E9862E"),
        ("label", 46.8, 49.5, "3 MAHINE BAAD · NAYI CYCLE", 300),
        ("counter", 49.65, 52.82, 0, 10000, "MAHINE KI BACHAT", 470, "₹"),
        ("book", 52.82, 58.88, "YOUR MONEY OR", "YOUR LIFE", "Vicki Robin", "Paisa ginoge,", "tabhi rukega."),
        ("moral", 58.88, 62.58, "KAMAAI SE NAHI,", 60.7, "HISAAB SE."),
        ("card", 59.1, 62.58, "chk", lambda: A.checklist(["Galle ke saath ek copy", "Apni tankha alag", "Har hafte hisaab"]), 540, 700)],
    end=(62.58, ["Aapke galle se paisa", "sabse zyada kahan", "*JAATA* hai?"], 65.68),
    punch=[2.2, 7.78, 14.4, 19.4, 23.4, 31.6, 34.7, 38.42, 43.22, 46.8, 51.0, 60.7],
    hits=[("riser", 1.4), ("boom", 2.2)], shake=[(2.2, 20, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
