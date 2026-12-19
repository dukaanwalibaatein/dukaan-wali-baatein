"""Ep31: Subrata da's wooden furniture, Kolkata: endless bargaining. Getting to Yes (Roger Fisher). Voice 71.2 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S

SB, BB, GR = "e31_subrata", "e31_bablu", "e31_grahak"
def shop(): return S.over(W2.room("SUBRATA FURNITURE", "#8E5F3C", "boxes", seed=31, theme="beige", floor="planks", wood="walnut"), S.wood_chairs(1560, 3, 80, 360))
CFG = dict(
    total=71.5,
    caps=[(0.1, 4.3, "Har grahak mol-bhaav karta… aur munafa zero?"),
          (4.42, 13.2, "Kolkata mein Subrata da ki lakdi ke furniture ki dukaan. Haath ki banayi kursi, aur har grahak ka ek hi sawaal: \"Aur kitna kam?\""),
          (13.34, 23.7, "Mahine ke end mein kaarigar Bablu ne apni tankha maangi. Subrata da ke paas poori nahi thi. Bablu chup raha… par chehra sab keh gaya."),
          (23.84, 26.7, "Us raat Subrata da ne 3 cheezein badli."),
          (26.78, 33.9, "Pehla: har cheez pe ek chhota card. Kaunsi lakdi, kitne ghante ka kaam, kis kaarigar ne banaya."),
          (34.02, 39.4, "Doosra: daam pakka. Mol-bhaav nahi, uski jagah ek muft gaddi."),
          (39.46, 44.0, "Teesra: chhoot sirf ek shart pe: 2 cheezein saath lo."),
          (44.12, 53.9, "Wahi grahak phir aaya jo sabse zyada mol-bhaav karta tha. Card padha. 2 kursi li. Poora daam diya. Aur Bablu ko tankha ke saath inaam."),
          (54.06, 57.4, "Munafa: 10% se 30%."),
          (57.52, 63.5, "Roger Fisher ki kitaab \"Getting to Yes\" kehti hai: daam pe mat lado, keemat samjhao."),
          (63.66, 68.3, "Kyunki grahak sasti cheez se nahi… sachchi kahani se khareedta hai.")],
    hl=["mol-bhaav", "zero?", "kitna kam?\"", "tankha", "keh gaya.", "card.", "daam pakka.", "muft gaddi.", "2 cheezein", "Poora daam", "inaam.", "30%.", "keemat", "sachchi kahani"],
    sets=dict(shop=shop, plain=lambda: W2.plain("#EFE5D3", "#E8DCC6"), plain2=lambda: W2.plain("#DDEAF3", "#CFDFEA"),
              night=lambda: S.over(W2.room("SUBRATA FURNITURE", "#8E5F3C", "boxes", seed=31, mode="night", theme="beige", floor="planks", wood="walnut"), S.wood_chairs(1560, 3, 80, 360))),
    shots=[
        dict(t=0.0, set="shop", cast=[(GR, 0.95, 300, 1860, "point", "angry"), (SB, 1.0, 770, 1860, [(0, "explain", "worried"), (2.48, "facepalm", "sad")], "worried")], z=(1.0, 1.1)),
        dict(t=4.42, set="shop", cast=[(SB, 1.0, 540, 1860, [(4.4, "show", "happy"), (10.5, "shrug", "worried")], "happy")], z=(1.06, 1.0)),
        dict(t=13.34, set="night", cast=[(BB, 0.95, 330, 1880, [(13.3, "explain", "neutral"), (20.1, "rest", "sad")], "neutral"), (SB, 0.95, 770, 1880, [(13.3, "rest", "worried"), (16.5, "shrug", "sad")], "worried")]),
        dict(t=23.84, set="plain", cast=[(SB, 1.3, 540, 2100, [(23.8, "think", "neutral"), (25.5, "explain", "happy")], "neutral")]),
        dict(t=26.78, set="shop", cast=[(SB, 1.0, 780, 1860, "write", "happy")]),
        dict(t=34.02, set="shop", cast=[(SB, 1.0, 760, 1860, "show", "happy")]),
        dict(t=39.46, set="shop", cast=[(SB, 1.0, 540, 1860, "explain", "happy")]),
        dict(t=44.12, set="shop", cast=[(GR, 0.95, 300, 1860, [(44.1, "hold", "neutral"), (48, "cheer", "happy")], "neutral"), (SB, 0.95, 780, 1860, "show", "happy")]),
        dict(t=51.38, set="shop", cast=[(BB, 1.0, 540, 1860, "cheer", "happy")]),
        dict(t=54.06, set="plain", cast=[(SB, 0.95, 540, 1880, [(54, "explain", "happy"), (55.4, "cheer", "happy")], "happy")]),
        dict(t=57.52, set="plain2", cast=[]),
        dict(t=63.66, set="shop", cast=[(BB, 0.9, 300, 1900, "wave", "happy"), (SB, 0.9, 780, 1900, "explain", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 4.42, 0.55),
        ("slam", 0.1, 4.42, "HAR GRAHAK MOL-BHAAV…", 320, 80, "#FFFFFF"), ("slam", 2.48, 4.42, "MUNAFA ZERO?", 450, 100, "#FF3B30"),
        ("name", 4.5, 8.0, "Subrata da · Furniture, Kolkata", 540, 420, "#8E5F3C"),
        ("bubble", 9.6, 13.2, "Aur kitna kam?", 540, 600),
        ("card", 14.8, 20.0, "tankha", lambda: A.text_card("TANKHA", ["Bablu ki tankha: ₹12,000", "Galle mein: ₹7,000"], 760, "#C8323A"), 540, 640),
        ("stamp", 20.1, 23.7, "CHEHRA SAB KEH GAYA", 520, 62, "#3E3A44"),
        ("label", 23.9, 26.7, "US RAAT: 3 BADLAAV", 300),
        ("rule", 26.78, 34.02, "PEHLA", "Har cheez pe ek chhota card", "#2E8B57"),
        ("card", 27.8, 34.02, "kcard", lambda: A.text_card("IS KURSI KI KAHANI", ["Lakdi: Sheesham", "Kaam: 18 ghante", "Banaya: Bablu ne"], 740, "#2E8B57"), 400, 780),
        ("rule", 34.02, 39.46, "DOOSRA", "Daam pakka + muft gaddi", "#2E6FB5"),
        ("card", 35.0, 39.46, "pakka", lambda: A.text_card("DAAM PAKKA", ["Mol-bhaav nahi", "Muft gaddi saath"], 640, "#2E6FB5"), 400, 780),
        ("rule", 39.46, 44.12, "TEESRA", "Chhoot sirf 2 cheezein saath", "#E9862E"),
        ("stamp", 47.96, 51.3, "2 KURSI · POORA DAAM", 520, 64, "#2E8B57"),
        ("card", 51.4, 54.0, "inaam", lambda: A.text_card("BABLU", ["Tankha + ₹2,000 inaam"], 640, "#2E8B57"), 540, 640),
        ("counter", 54.1, 57.52, 10, 30, "MUNAFA (%)", 470, ""),
        ("book", 57.52, 63.66, "GETTING", "TO YES", "Roger Fisher", "Daam pe mat lado,", "keemat samjhao."),
        ("moral", 63.66, 68.44, "SASTI CHEEZ SE NAHI,", 65.6, "SACHCHI KAHANI SE."),
        ("card", 63.9, 68.44, "chk", lambda: A.checklist(["Har cheez ki kahani ka card", "Daam pakka, muft extra", "Chhoot sirf 2 cheez pe"]), 540, 700)],
    end=(68.44, ["Aap mol-bhaav mein", "kitna *CHHODTE*", "ho?"], 70.42),
    punch=[2.48, 9.6, 14.8, 20.1, 26.78, 34.02, 39.46, 47.96, 51.4, 55.4, 65.6],
    hits=[("riser", 1.6), ("boom", 2.48)], shake=[(2.48, 20, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
