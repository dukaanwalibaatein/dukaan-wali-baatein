"""Ep25: Mahesh bhaiya's kirana, Patna, vs the new supermarket. Small Giants (Bo Burlingham). Voice 70.6 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S

T = dict(intro=4.28, sad=15.7, turn=23.4, p1=28.78, p2=32.34, p3=38.1, ret=45.46, sinha=47.36, res=52.06, book=55.62, moral=62.46, q=66.3, com=69.78)
M, SI, CH = "e25_mahesh", "e25_sinha", "e25_chhotu"
CFG = dict(
    total=70.95,
    caps=[(0.1, 4.2, "Saamne supermarket khula… aur aadhe grahak gayab?"),
          (4.28, 15.6, "Patna ki gali mein Mahesh bhaiya ki kirana dukaan. 20 saal purani. Par jis din saamne bada store khula, roz ki bikri ₹8,000 se ₹4,000 pe aa gayi."),
          (15.7, 23.3, "Ek shaam Sinha aunty saamne se guzri. Haath mein store ke thaile. Nazar mili… aur unhone nazar chura li."),
          (23.4, 28.7, "Us raat Mahesh bhaiya ne socha: jo bada store nahi kar sakta, woh main karunga."),
          (28.78, 32.3, "Pehla: phone pe order, aadhe ghante mein ghar tak."),
          (32.34, 38.0, "Doosra: har grahak ki pasand ek copy mein. Kaunsi chai patti, kaunsa chawal."),
          (38.1, 45.4, "Teesra: woh saamaan jo store mein nahi milta. Ghar ka achaar, puja ka saamaan, aur khula thoda thoda."),
          (45.46, 52.0, "3 hafte baad phone baja. Sinha aunty. \"Mahesh, jo hamesha wali chai patti hai, wahi bhej do.\""),
          (52.06, 55.5, "Roz ki bikri: ₹4,000 se ₹12,000."),
          (55.62, 62.4, "Bo Burlingham ki kitaab \"Small Giants\" kehti hai: bada hona zaroori nahi, khaas hona zaroori hai."),
          (62.46, 66.2, "Kyunki grahak daam se nahi… apnepan se rukta hai.")],
    hl=["supermarket", "gayab?", "₹4,000", "chura li.", "main karunga.", "aadhe ghante", "copy", "nahi milta.", "wahi bhej do.\"", "₹12,000.", "khaas", "apnepan"],
    sets=dict(
        street=lambda: W2.facade("MAHESH KIRANA", "#D98C2B", "20 saal se aapki seva", seed=25, mode="evening", left_neighbor=("SUPERMARKET", "#2E6FB5"), right_neighbor=("CHAI", "#D9774B")),
        shop=lambda: W2.room("MAHESH KIRANA", "#D98C2B", "kirana", seed=25, theme="butter", floor="redoxide", wood="oak"),
        cnt=lambda: W2.kirana_fg(top=1440),
        plain=lambda: W2.plain("#F7ECC9", "#EEDFB5"),
        plain2=lambda: W2.plain("#E2F0E6", "#D3E6DA"),
        home=lambda: W2.living_room("evening"),
    ),
    shots=[
        dict(t=0.0, set="street", cast=[(M, 1.15, 540, 1880, [(0, "rest", "worried"), (2.2, "facepalm", "sad")], "sad")], z=(1.0, 1.1)),
        dict(t=T["intro"], set="shop", fg="cnt", cast=[(M, 0.95, 560, 1560, [(4.3, "explain", "happy"), (8.0, "show", "neutral"), (11.0, "think", "worried")], "neutral")], z=(1.08, 1.0)),
        dict(t=T["sad"], set="street", cast=[(M, 0.95, 760, 1760, "rest", "sad"),
                                              (SI, 1.0, 300, 1880, [(15.7, "hold", "neutral"), (19.6, "rest", "worried")], "neutral", dict(walk=(15.7, -40), back=True, back_t=21.0))], z=(1.0, 1.06)),
        dict(t=T["turn"], set="plain", cast=[(M, 1.35, 540, 2120, [(23.4, "think", "neutral"), (26.0, "explain", "happy")], "neutral")]),
        dict(t=T["p1"], set="shop", fg="cnt", cast=[(M, 1.0, 560, 1620, "phone", "happy", dict(rprop="phone"))]),
        dict(t=T["p2"], set="shop", fg="cnt", cast=[(M, 0.95, 760, 1560, "write", "happy")]),
        dict(t=T["p3"], set="shop", fg="cnt", cast=[(M, 0.95, 540, 1560, ["show"][0], "happy"), (CH, 0.8, 880, 1600, "hold", "happy")]),
        dict(t=T["ret"], set="home", cast=[(SI, 1.1, 540, 2050, [(45.4, "rest", "neutral"), (47.3, "phone", "happy")], "neutral", dict(rprop="phone"))], z=(1.0, 1.05)),
        dict(t=T["res"], set="plain", cast=[(M, 0.95, 540, 1880, [(52, "explain", "happy"), (53.6, "cheer", "happy")], "happy")]),
        dict(t=T["book"], set="plain2", cast=[]),
        dict(t=T["moral"], set="shop", fg="cnt", cast=[(SI, 0.85, 300, 1640, "wave", "happy"), (M, 0.9, 780, 1640, "explain", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 4.28, 0.6),
        ("slam", 0.1, 4.28, "SAAMNE SUPERMARKET…", 320, 84, "#FFFFFF"), ("slam", 2.2, 4.28, "AADHE GRAHAK GAYAB?", 450, 84, "#FF3B30"),
        ("name", 4.4, 9.0, "Mahesh bhaiya · Kirana, Patna", 540, 420, "#D98C2B"),
        ("counter", 10.6, 15.6, 8000, 4000, "ROZ KI BIKRI", 470, "₹"),
        ("stamp", 20.4, 23.3, "NAZAR CHURA LI", 520, 66, "#3E3A44"),
        ("label", 23.5, 28.7, "JO STORE NAHI KAR SAKTA…", 300),
        ("rule", T["p1"], T["p2"], "PEHLA", "Phone pe order, 30 min mein ghar", "#2E8B57"),
        ("card", 29.6, T["p2"], "p1", lambda: A.phone_card(["Mahesh Kirana", "1 kg cheeni", "Chai patti", "Atta 5 kg", "", "Ghar pe: 30 min"], ""), 330, 820),
        ("rule", T["p2"], T["p3"], "DOOSRA", "Har grahak ki pasand, ek copy", "#2E6FB5"),
        ("card", 33.2, T["p3"], "p2", lambda: A.text_card("GRAHAK COPY", ["Sinha aunty: wahi chai patti", "Verma ji: basmati chawal", "Rao didi: desi ghee"], 760, "#2E6FB5"), 420, 800),
        ("rule", T["p3"], T["ret"], "TEESRA", "Jo store mein nahi milta", "#E9862E"),
        ("card", 39.0, T["ret"], "p3", lambda: A.text_card("SIRF YAHAN", ["Ghar ka achaar", "Puja ka saamaan", "Khula, thoda thoda"], 700, "#E9862E"), 540, 760),
        ("label", 45.5, 47.3, "3 HAFTE BAAD", 300),
        ("bubble", T["sinha"], T["res"], "Mahesh, wahi chai patti bhej do!", 540, 560),
        ("counter", 52.1, T["book"], 4000, 12000, "ROZ KI BIKRI", 470, "₹"),
        ("book", T["book"], T["moral"], "SMALL", "GIANTS", "Bo Burlingham", "Bada hona zaroori nahi,", "khaas hona zaroori hai."),
        ("moral", T["moral"], T["q"], "DAAM SE NAHI,", 64.3, "APNEPAN SE."),
        ("card", 62.8, T["q"], "chk", lambda: A.checklist(["Phone pe order + ghar tak", "Har grahak ki pasand likho", "Jo bada store na rakhe"]), 540, 700)],
    end=(T["q"], ["Aapke paas aisa kya hai", "jo bada *STORE*", "nahi de sakta?"], T["com"]),
    punch=[2.2, 11.5, 20.4, T["p1"], T["p2"], T["p3"], T["sinha"], 53.6, 64.3],
    hits=[("riser", 1.4), ("boom", 2.2)], shake=[(2.2, 20, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
