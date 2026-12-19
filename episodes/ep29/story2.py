"""Ep29: Gurpreet's highway dhaba, Amritsar: great food, 2-star reviews. Hug Your Haters (Jay Baer). Voice 66.1 s (recorded once)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
import ep_auto as A, world2 as W2, scenes25 as S

G, PA, BC = "e29_gurpreet", "e29_papa", "e29_bachchi"
def car_leave(img, t):
    x = 560 if t < 19.6 else 560 + (t - 19.6) * 420
    img.alpha_composite(S.layer(S.car(x, 1560, "#2E6FB5")))
def car_stop(img, t):
    img.alpha_composite(S.layer(S.car(600, 1560, "#2E6FB5")))
CFG = dict(
    total=66.4,
    caps=[(0.1, 4.3, "Khaana sabse badhiya… par phone pe sirf 2 star?"),
          (4.4, 9.3, "Amritsar highway pe Gurpreet ka dhaba. Makki di roti, sarson da saag."),
          (9.42, 14.4, "Par phone pe log likhte: \"Bathroom ganda. Khaana 1 ghante mein aaya.\""),
          (14.46, 23.4, "Ek din ek pariwar ki gaadi ruki. Papa ne phone dekha… aur gaadi wapas mod di. Bachchi khidki se dhaba dekhti reh gayi."),
          (23.48, 28.1, "Gurpreet ne pehli baar har shikayat padhi. Aur 3 cheezein badli."),
          (28.16, 33.0, "Pehla: har bure review ka jawab, maafi ke saath, 1 din ke andar."),
          (33.14, 41.1, "Doosra: jo galat tha, woh theek kiya. Saaf bathroom, aur board: \"15 minute mein khaana, warna lassi muft.\""),
          (41.24, 45.1, "Teesra: har khush grahak se poochha: \"Do line likh denge?\""),
          (45.22, 49.5, "3 mahine baad wahi gaadi phir ruki. Is baar sab andar aaye."),
          (49.64, 53.1, "Star 2 se 4. Sunday ki bikri doguni."),
          (53.24, 59.1, "Jay Baer ki kitaab \"Hug Your Haters\" kehti hai: shikayat karne wala grahak ek tohfa hai."),
          (59.2, 62.7, "Kyunki dhaba swaad se nahi… sunne se chalta hai.")],
    hl=["badhiya…", "2 star?", "sarson da saag.", "ganda.", "mod di.", "reh gayi.", "shikayat", "jawab,", "lassi muft.\"", "likh denge?\"", "sab andar", "doguni.", "tohfa", "sunne"],
    sets=dict(
        inside=lambda: W2.room("GURPREET DA DHABA", "#7A1F5E", "jars", seed=29, theme="sage", floor="stone", wood="walnut", back_items="menu"),
        cnt=lambda: S.counter(1460, "#6B4226", "#8E5F3C"),
        front=lambda: S.dhaba_front(),
        plain=lambda: W2.plain("#E5E9D6", "#D8DEC5"),
        plain2=lambda: W2.plain("#F7ECC9", "#EEDFB5"),
    ),
    props=[(14.46, 23.48, car_leave), (45.22, 49.64, car_stop)],
    shots=[
        dict(t=0.0, set="inside", fg="cnt", cast=[(G, 1.0, 540, 1600, [(0, "show", "happy"), (2.0, "facepalm", "sad")], "happy")], z=(1.0, 1.1)),
        dict(t=4.4, set="inside", fg="cnt", cast=[(G, 0.95, 560, 1560, [(4.4, "stir", "happy"), (9.4, "phone", "worried")], "happy", dict(rprop="phone"))], z=(1.08, 1.0)),
        dict(t=14.46, set="front", cast=[(PA, 0.95, 260, 1820, [(14.4, "phone", "neutral"), (17.2, "shrug", "angry")], "neutral", dict(rprop="phone")),
                                          (BC, 0.75, 860, 1900, [(14.4, "rest", "happy"), (20.9, "rest", "sad")], "happy")]),
        dict(t=23.48, set="plain", cast=[(G, 1.25, 540, 2080, [(23.4, "phone", "worried"), (26.5, "think", "neutral")], "worried", dict(rprop="phone"))]),
        dict(t=28.16, set="inside", fg="cnt", cast=[(G, 0.95, 760, 1560, "phone", "neutral", dict(rprop="phone"))]),
        dict(t=33.14, set="inside", fg="cnt", cast=[(G, 0.95, 560, 1560, [(33.1, "point", "happy"), (36.3, "show", "happy")], "happy")]),
        dict(t=41.24, set="inside", fg="cnt", cast=[(G, 0.95, 760, 1560, "explain", "happy")]),
        dict(t=45.22, set="front", cast=[(PA, 0.9, 260, 1820, "wave", "happy"), (BC, 0.75, 500, 1900, "cheer", "happy"), (G, 0.95, 860, 1820, "wave", "happy")]),
        dict(t=49.64, set="plain", cast=[(G, 0.95, 540, 1880, [(49.6, "explain", "happy"), (51.0, "cheer", "happy")], "happy")]),
        dict(t=53.24, set="plain2", cast=[]),
        dict(t=59.2, set="inside", fg="cnt", cast=[(BC, 0.75, 300, 1640, "wave", "happy"), (G, 0.9, 780, 1640, "explain", "happy")], z=(1.06, 1.0)),
    ],
    ov=[("red", 0.0, 4.4, 0.55),
        ("slam", 0.1, 4.4, "KHAANA SABSE BADHIYA…", 320, 80, "#FFFFFF"),
        ("card", 1.98, 4.4, "s2", lambda: A.stars(2, 640, "Phone pe rating"), 540, 600),
        ("name", 4.5, 9.3, "Gurpreet · Dhaba, Amritsar highway", 540, 420, "#7A1F5E"),
        ("card", 9.5, 14.4, "rev", lambda: A.phone_card(["★★ 2.0", "", "\"Bathroom ganda.\"", "\"Khaana 1 ghante", "mein aaya.\""], ""), 300, 820),
        ("stamp", 17.6, 20.8, "GAADI WAPAS MOD DI", 480, 64, "#3E3A44"),
        ("label", 23.6, 28.1, "PEHLI BAAR: HAR SHIKAYAT PADHI", 300),
        ("rule", 28.16, 33.14, "PEHLA", "Har bure review ka jawab, 1 din mein", "#2E8B57"),
        ("card", 29.2, 33.14, "reply", lambda: A.phone_card(["Aapka jawab:", "", "Maafi ji!", "Bathroom ab saaf hai.", "Dobara aaiye."], ""), 330, 820),
        ("rule", 33.14, 41.24, "DOOSRA", "Jo galat tha, woh theek kiya", "#2E6FB5"),
        ("card", 36.3, 41.24, "board", lambda: A.text_card("BOARD", ["15 minute mein khaana", "warna LASSI MUFT"], 720, "#2E6FB5"), 540, 760),
        ("rule", 41.24, 45.22, "TEESRA", "Khush grahak se: 2 line review", "#E9862E"),
        ("bubble", 42.4, 45.2, "Do line likh denge?", 380, 600),
        ("label", 45.3, 49.6, "3 MAHINE BAAD", 300),
        ("card", 49.7, 53.24, "s4", lambda: A.stars(4, 640, "Star 2 se 4"), 540, 600),
        ("stamp", 51.2, 53.2, "SUNDAY KI BIKRI DOGUNI", 860, 58, "#2E8B57"),
        ("book", 53.24, 59.2, "HUG YOUR", "HATERS", "Jay Baer", "Shikayat karne wala grahak", "ek tohfa hai."),
        ("moral", 59.2, 62.76, "SWAAD SE NAHI,", 61.0, "SUNNE SE."),
        ("card", 59.4, 62.76, "chk", lambda: A.checklist(["Har review ka jawab, 1 din mein", "Shikayat wali galti theek karo", "Khush grahak se review maango"]), 540, 700)],
    end=(62.76, ["Aap apne bure", "*REVIEW* ka jawab", "dete ho?"], 65.26),
    punch=[1.98, 9.5, 17.6, 23.6, 28.16, 33.14, 36.3, 41.24, 49.7, 61.0],
    hits=[("riser", 1.2), ("boom", 1.98)], shake=[(1.98, 20, 0.6)],
)
if __name__ == "__main__":
    A.main(CFG, __file__)
