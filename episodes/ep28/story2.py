"""Ep28: Ravi's salon, Dehradun: staff keep leaving. Drive (Daniel Pink). Voice 69.1 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S

R, MI, SU = "e28_ravi", "e28_mintu", "e28_sunny"
CH = S.salon_chair(260, 1420) + S.salon_chair(820, 1420)
CHN = S.salon_chair(260, 1420, "MINTU: DAADHI") + S.salon_chair(820, 1420, "RAVI: HAIRCUT")
CFG = dict(
    total=69.35,
    caps=[(0.1, 4.3, "Har 3 mahine naya ladka… aur phir woh bhi chala gaya?"),
          (4.42, 13.2, "Dehradun mein Ravi ka salon. 4 kursi, par kaarigar kabhi 2, kabhi 1. Jo kaam seekhta, woh doosri jagah chala jaata."),
          (13.34, 22.9, "Shaadi ke season mein dulhe Sunny ki subah ki booking thi. Ravi akela tha. Sunny 1 ghanta baitha raha… aur bina baal katwaye chala gaya."),
          (23.02, 29.0, "Us raat Ravi ne kaarigar Mintu se poochha: \"Tu kyun rukega?\" Jawab ne sab badal diya."),
          (29.1, 35.7, "Pehla: har kaarigar ek hunar ka ustaad. Mintu daadhi ka. Kursi pe uska naam."),
          (35.78, 40.9, "Doosra: har Sunday subah, 1 ghanta seekhna. Ravi khud sikhata."),
          (41.02, 44.4, "Teesra: har nayi booking pe kaarigar ka hissa."),
          (44.48, 51.9, "Saal bhar baad Mintu wahin hai. Ab 2 ladkon ko sikhata hai. Aur Sunny ke bhai ki shaadi ki booking? Mintu ke naam."),
          (52.0, 54.9, "Mahine ki booking: 150 se 300."),
          (54.96, 61.7, "Daniel Pink ki kitaab \"Drive\" kehti hai: log paise se zyada, seekhne aur izzat ke liye rukte hain."),
          (61.78, 65.4, "Kyunki dukaan kursi se nahi… logon se chalti hai.")],
    hl=["naya ladka…", "chala gaya?", "kabhi 1.", "akela", "bina baal", "kyun rukega?", "ustaad.", "seekhna.", "hissa.", "Mintu ke naam.", "300.", "izzat", "logon"],
    sets=dict(
        salon=lambda: S.over(S.salon(), CH),
        named=lambda: S.over(S.salon(), CHN),
        night=lambda: S.over(S.salon("night"), CH),
        plain=lambda: W2.plain("#DDEAF3", "#CFDFEA"),
        plain2=lambda: W2.plain("#F6DDE2", "#EDCDD4"),
    ),
    shots=[
        dict(t=0.0, set="salon", cast=[(R, 1.1, 540, 1860, [(0, "rest", "worried"), (2.3, "facepalm", "sad")], "sad")], z=(1.0, 1.1)),
        dict(t=4.42, set="salon", cast=[(R, 1.0, 540, 1860, [(4.4, "explain", "neutral"), (6.5, "show", "worried"), (10.2, "shrug", "tired")], "neutral")], z=(1.06, 1.0)),
        dict(t=13.34, set="salon", cast=[(SU, 1.0, 300, 1880, [(13.3, "rest", "happy"), (18.6, "think", "worried"), (21.0, "rest", "angry")], "neutral", dict(back=True, back_t=21.6, walk=(21.6, -120))),
                                          (R, 0.9, 800, 1860, [(13.3, "stir", "tired"), (21.0, "facepalm", "sad")], "tired")]),
        dict(t=23.02, set="night", cast=[(R, 0.95, 320, 1880, [(23, "explain", "neutral"), (27, "think", "happy")], "neutral"), (MI, 0.95, 760, 1880, [(23, "rest", "neutral"), (27, "explain", "happy")], "neutral")]),
        dict(t=29.1, set="named", cast=[(MI, 1.0, 300, 1860, "show", "happy"), (R, 0.9, 800, 1860, "point", "happy")]),
        dict(t=35.78, set="salon", cast=[(R, 0.95, 320, 1880, "explain", "happy"), (MI, 0.9, 760, 1880, "write", "happy")]),
        dict(t=41.02, set="named", cast=[(MI, 1.0, 540, 1860, "cheer", "happy")]),
        dict(t=44.48, set="named", cast=[(MI, 0.95, 320, 1880, "explain", "happy"), (SU, 0.9, 780, 1880, [(44.4, "rest", "happy"), (48.7, "wave", "happy")], "happy")]),
        dict(t=52.0, set="plain", cast=[(R, 0.95, 540, 1880, [(52, "explain", "happy"), (53.4, "cheer", "happy")], "happy")]),
        dict(t=54.96, set="plain2", cast=[]),
        dict(t=61.78, set="named", cast=[(R, 0.9, 300, 1900, "explain", "happy"), (MI, 0.9, 780, 1900, "wave", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 4.42, 0.55),
        ("slam", 0.1, 4.42, "HAR 3 MAHINE NAYA LADKA…", 320, 74, "#FFFFFF"), ("slam", 2.3, 4.42, "WOH BHI GAYA?", 450, 100, "#FF3B30"),
        ("name", 4.5, 8.0, "Ravi · Salon, Dehradun", 540, 420, "#1F6E8C"),
        ("card", 6.6, 10.1, "kursi", lambda: A.text_card("SALON", ["Kursi: 4", "Kaarigar: 1"], 560, "#1F6E8C"), 540, 760),
        ("stamp", 10.3, 13.2, "SEEKHA… AUR CHALA GAYA", 560, 58, "#3E3A44"),
        ("label", 13.4, 18.5, "SHAADI KA SEASON · DULHE KI BOOKING", 300),
        ("stamp", 18.7, 22.9, "1 GHANTA INTEZAAR", 560, 64, "#C8323A"),
        ("bubble", 23.4, 27.0, "Tu kyun rukega?", 360, 600),
        ("rule", 29.1, 35.78, "PEHLA", "Har kaarigar ek hunar ka ustaad", "#2E8B57"),
        ("rule", 35.78, 41.02, "DOOSRA", "Har Sunday: 1 ghanta seekhna", "#2E6FB5"),
        ("rule", 41.02, 44.48, "TEESRA", "Har nayi booking pe hissa", "#E9862E"),
        ("card", 41.8, 44.48, "hissa", lambda: A.text_card("MINTU KA HISSA", ["Is mahine: 40 booking", "Hissa: ₹4,000"], 700, "#E9862E"), 540, 760),
        ("label", 44.5, 48.6, "SAAL BHAR BAAD", 300),
        ("card", 48.8, 51.9, "shaadi", lambda: A.text_card("SHAADI BOOKING", ["Sunny ke bhai ki shaadi", "Kaarigar: MINTU"], 720, "#C8323A"), 540, 720),
        ("counter", 52.05, 54.96, 150, 300, "MAHINE KI BOOKING", 470, ""),
        ("book", 54.96, 61.78, "DRIVE", "", "Daniel Pink", "Log paise se zyada,", "seekhne aur izzat ke liye rukte hain."),
        ("moral", 61.78, 65.46, "KURSI SE NAHI,", 63.6, "LOGON SE."),
        ("card", 62.0, 65.46, "chk", lambda: A.checklist(["Har kaarigar ka ek hunar", "Har hafte 1 ghanta seekhna", "Har booking pe hissa"]), 540, 700)],
    end=(65.46, ["Aapka sabse purana", "*KAARIGAR* kitne", "saal se hai?"], 68.26),
    punch=[2.3, 10.3, 18.7, 23.4, 29.1, 35.78, 41.02, 48.8, 53.4, 63.6],
    hits=[("riser", 1.5), ("boom", 2.3)], shake=[(2.3, 20, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
