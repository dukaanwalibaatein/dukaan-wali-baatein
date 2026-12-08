"""Character uniqueness check (owner rule, 8 Dec): every person on screen in a new episode must be a NEW design,
never reused and never looking like anyone from an earlier episode.
usage: python3 engine/charcheck.py episodes/epNN/story2.py NN
- every name passed to put(...) / C.act(...) in the story must be a PEOPLE key starting with "eNN_" (made for this episode)
- each new design is compared with every older PEOPLE entry; it FAILS if it is too similar
  (same hair + same outfit kind + close top colour, or a similarity score >= 3.5)
Exit code 1 on any failure; fix char2.PEOPLE and run again before rendering."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import char2 as C

def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def dist(a, b): return sum((x - y) ** 2 for x, y in zip(rgb(a), rgb(b))) ** 0.5
FACE = ("beard", "mustache", "glasses", "bindi", "earrings", "necklace", "apron", "vest", "shawl", "coat", "strap")

FAM = {"greyside": "side", "spiky": "short", "cap": "cap", "curly": "curly"}
def fam(h): return FAM.get(h, h)

def score(a, b):
    s = 0.0
    s += 1.5 * (fam(a.get("hair")) == fam(b.get("hair")))
    s += 0.75 * (bool(a.get("mustache")) and bool(b.get("mustache")) and not a.get("beard") and not b.get("beard"))
    s += a.get("kind") == b.get("kind")
    s += dist(a["top"], b["top"]) < 70
    s += 0.5 * (dist(a["skin"], b["skin"]) < 25)
    s += 0.5 * (dist(a.get("hcol", "#000000"), b.get("hcol", "#000000")) < 30)
    s += 0.5 * (a.get("turban") is not None and a.get("turban") == b.get("turban"))
    fa = {k for k in FACE if a.get(k)}; fb = {k for k in FACE if b.get(k)}
    s += (1.0 if fa else 0.5) if fa == fb else 0.0
    return s

def main(story, ep):
    pre = f"e{int(ep)}_"
    src = open(story).read()
    used = sorted(set(re.findall(r'"([a-z0-9_]+)"', src)) & set(C.PEOPLE))
    bad = []
    for n in used:
        if not n.startswith(pre):
            bad.append(f"{n}: reused from an earlier episode. Make a new design named {pre}<name>.")
    new = [n for n in C.PEOPLE if n.startswith(pre)]
    old = [n for n in C.PEOPLE if not n.startswith(pre)]
    for n in new:
        a = C.PEOPLE[n]
        for o in old:
            b = C.PEOPLE[o]; sc = score(a, b)
            same_core = fam(a.get("hair")) == fam(b.get("hair")) and a.get("kind") == b.get("kind") and dist(a["top"], b["top"]) < 70
            shape = fam(a.get("hair")) == fam(b.get("hair")) or a.get("kind") == b.get("kind")
            if (sc >= 3.0 and shape) or same_core:
                bad.append(f"{n} looks like {o} (score {sc:.1f}): change hair style, outfit kind, top colour or accessories.")
        for m in new:
            if m < n and score(a, C.PEOPLE[m]) >= 3.0:
                bad.append(f"{n} and {m} look alike in the same episode.")
    print(f"characters used: {', '.join(used) or '-'}")
    if bad:
        print("FAIL\n- " + "\n- ".join(bad)); sys.exit(1)
    print("OK: all characters are new and look different from earlier episodes.")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
