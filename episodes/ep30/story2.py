"""Ep30: Joseph chettan's plant nursery, Kochi (Christmas): plants die after sale. Hooked (Nir Eyal). Voice 65.6 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S

J, AN = "e30_joseph", "e30_annie"
def nursery(x=False):
    img = W2.facade("JOSEPH NURSERY", "#2E8B57", "Kochi · Paudhe aur gamle", seed=30, mode="day", left_neighbor=("BAKERY", "#E9862E"), right_neighbor=("CHURCH ROAD", "#7FB8B0"))
    s = S.plants_row(1500, 7, 30, 30, 150) + S.plants_row(1700, 7, 31, 60, 150, 1.2)
    if x: s += S.xmas(470)
    return S.over(img, s)
def dry(img, t): img.alpha_composite(S.layer(S.dry_plant(120, 1500, 1.4) + S.dry_plant(820, 1520, 1.3)))
def annie_dry(img, t): img.alpha_composite(S.layer(S.dry_plant(260, 1560, 1.3)))
def annie_flower(img, t): img.alpha_composite(S.layer(S.flower_plant(250, 1560, 1.4)))
CFG = dict(
    total=65.9,
    caps=[(0.1, 5.0, "Har mahine 100 paudhe bikte… par sab 2 hafte mein sookh jaate?"),
          (5.16, 14.0, "Kochi mein Joseph chettan ki nursery. Sabse hare paudhe. Par grahak wapas aata, toh shikayat lekar: \"Aapka paudha mar gaya.\""),
          (14.02, 22.2, "Christmas se pehle, chhoti Annie apna sookha paudha leke aayi. Wahi jo usne birthday pe khareeda tha. Aankhon mein aansu."),
          (22.26, 27.6, "Joseph chettan samjhe: paudha bechna kaafi nahi, use bachana bhi sikhana hai."),
          (27.72, 32.6, "Pehla: har paudhe ke saath ek card. Paani kab, dhoop kitni."),
          (32.74, 37.2, "Doosra: phone pe \"paudha doctor\". Photo bhejo, jawab lo."),
          (37.34, 41.3, "Teesra: har mahine ek Sunday, muft gamla badalna."),
          (41.42, 48.5, "Is Christmas Annie phir aayi. Phone mein phoolon wale paudhe ki photo. Aur ek naya paudha, apni dadi ke liye."),
          (48.64, 51.3, "Lautne wale grahak: 10 se 100."),
          (51.44, 58.2, "Nir Eyal ki kitaab \"Hooked\" kehti hai: grahak tab lautta hai jab aap uski aadat ka hissa bano."),
          (58.28, 62.0, "Kyunki nursery paudhe se nahi… dekhbhaal se chalti hai.")],
    hl=["100 paudhe", "sookh jaate?", "mar gaya.\"", "sookha paudha", "aansu.", "bachana", "card.", "\"paudha doctor\".", "muft gamla", "phoolon", "100.", "aadat", "dekhbhaal"],
    sets=dict(nursery=lambda: nursery(False), xmas=lambda: nursery(True),
              plain=lambda: W2.plain("#E2F0E6", "#D3E6DA"), plain2=lambda: W2.plain("#F8E2D3", "#F0D3C1")),
    props=[(0, 14.02, dry), (14.02, 22.26, annie_dry), (41.42, 48.64, annie_flower)],
    shots=[
        dict(t=0.0, set="nursery", cast=[(J, 1.1, 540, 1880, [(0, "show", "happy"), (2.7, "facepalm", "sad")], "neutral")], z=(1.0, 1.1)),
        dict(t=5.16, set="nursery", cast=[(J, 1.0, 540, 1860, [(5.1, "show", "happy"), (9.3, "shrug", "worried")], "happy")], z=(1.06, 1.0)),
        dict(t=14.02, set="xmas", cast=[(AN, 0.85, 330, 1900, "hold", "sad"), (J, 0.95, 770, 1860, [(14, "rest", "worried"), (20.8, "facepalm", "sad")], "worried")]),
        dict(t=22.26, set="plain", cast=[(J, 1.3, 540, 2100, [(22.2, "think", "sad"), (25, "explain", "neutral")], "neutral")]),
        dict(t=27.72, set="nursery", cast=[(J, 1.0, 760, 1860, "show", "happy")]),
        dict(t=32.74, set="nursery", cast=[(J, 1.0, 760, 1860, "phone", "happy", dict(rprop="phone"))]),
        dict(t=37.34, set="nursery", cast=[(J, 1.0, 540, 1860, "cheer", "happy")]),
        dict(t=41.42, set="xmas", cast=[(AN, 0.85, 330, 1900, [(41.4, "wave", "happy"), (43.5, "phone", "happy")], "happy", dict(rprop="phone")), (J, 0.95, 770, 1860, "cheer", "happy")]),
        dict(t=48.64, set="plain", cast=[(J, 0.95, 540, 1880, [(48.6, "explain", "happy"), (49.9, "cheer", "happy")], "happy")]),
        dict(t=51.44, set="plain2", cast=[]),
        dict(t=58.28, set="xmas", cast=[(AN, 0.8, 300, 1920, "wave", "happy"), (J, 0.9, 780, 1900, "explain", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 5.16, 0.5),
        ("slam", 0.1, 5.16, "100 PAUDHE BIKTE…", 320, 90, "#FFFFFF"), ("slam", 2.72, 5.16, "SAB SOOKH JAATE?", 450, 90, "#FF3B30"),
        ("name", 5.3, 9.2, "Joseph chettan · Nursery, Kochi", 540, 420, "#2E8B57"),
        ("stamp", 10.0, 14.0, "\"AAPKA PAUDHA MAR GAYA\"", 520, 58, "#3E3A44"),
        ("label", 14.1, 20.7, "CHRISTMAS SE PEHLE", 300),
        ("stamp", 20.84, 22.2, "AANKHON MEIN AANSU", 520, 62, "#3E3A44"),
        ("label", 22.4, 27.6, "BECHNA KAAFI NAHI · BACHANA SIKHAO", 300),
        ("rule", 27.72, 32.74, "PEHLA", "Har paudhe ke saath ek card", "#2E8B57"),
        ("card", 28.6, 32.74, "pcard", lambda: A.text_card("PAUDHA CARD", ["Paani: hafte mein 2 baar", "Dhoop: subah ki", "Khaad: mahine mein 1"], 720, "#2E8B57"), 400, 780),
        ("rule", 32.74, 37.34, "DOOSRA", "Phone pe \"paudha doctor\"", "#2E6FB5"),
        ("card", 33.6, 37.34, "doc", lambda: A.phone_card(["PAUDHA DOCTOR", "", "Photo bhejo", "Jawab lo", "1 ghante mein"], ""), 330, 820),
        ("rule", 37.34, 41.42, "TEESRA", "Mahine ka ek Sunday: muft gamla", "#E9862E"),
        ("label", 41.5, 43.4, "IS CHRISTMAS", 300),
        ("stamp", 46.0, 48.6, "+ EK PAUDHA DADI KE LIYE", 520, 56, "#2E8B57"),
        ("counter", 48.7, 51.44, 10, 100, "LAUTNE WALE GRAHAK", 470, ""),
        ("book", 51.44, 58.28, "HOOKED", "", "Nir Eyal", "Grahak tab lautta hai jab", "aap uski aadat ka hissa bano."),
        ("moral", 58.28, 62.1, "PAUDHE SE NAHI,", 60.0, "DEKHBHAAL SE."),
        ("card", 58.5, 62.1, "chk", lambda: A.checklist(["Har cheez ke saath care card", "Phone pe madad", "Mahine mein 1 muft service"]), 540, 700)],
    end=(62.1, ["Aapka grahak", "kharidne ke *BAAD*", "kya poochhta hai?"], 64.82),
    punch=[2.72, 10.0, 20.84, 27.72, 32.74, 37.34, 43.5, 49.9, 60.0],
    hits=[("riser", 1.9), ("boom", 2.72)], shake=[(2.72, 18, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
