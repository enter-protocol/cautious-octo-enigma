"""score.py — score a candidate card against a PART 2 slot card.

usage:
    python score.py CHF "dri=9 fin=11 tec=13 ant=9 cmp=8 otb=11 wr=9 acc=15 agi=14 pac=14"
    python score.py --cards            # list the slot names

Every number printed here is computed, never read off a card by eye.
Gaps are always labelled: "n under OK" vs "n under floor" are different things.
"""
import sys

# (attr, ideal, ok, floor) — floor None = no absolute floor at that slot
CARDS = {
    "CCB": [("mar",13,11,9),("tac",13,10,10),("bra",13,11,6),("pos",13,11,9),
            ("wr",11,8,5),("acc",12,10,8),("jr",14,13,12),("pace",12,10,8),("str",14,12,11)],
    "CB":  [("mar",13,11,9),("tac",13,10,10),("bra",13,11,6),("pos",13,11,9),
            ("wr",11,8,5),("acc",10,9,7),("jr",14,13,12),("pace",10,9,7),("str",14,12,11)],
    "WB":  [("dri",11,9,8),("mar",12,10,8),("tac",12,11,9),("bra",12,11,8),
            ("pos",11,10,8),("wr",13,12,10),("acc",15,12,None),("pace",15,12,None)],
    "DM":  [("mar",11,10,8),("pas",12,11,9),("tac",13,12,9),("bra",13,11,9),
            ("dec",11,10,8),("pos",12,11,9),("wr",14,13,11),("acc",11,10,8),
            ("jr",12,10,10),("pace",11,10,8),("sta",13,12,11),("str",13,11,10)],
    "CM":  [("dri",11,10,8),("ft",12,11,9),("pas",13,12,9),("tec",12,11,9),
            ("dec",11,10,8),("vis",12,11,8),("wr",14,12,11),("acc",11,10,8),("pace",11,10,8)],
    "IF":  [("dri",13,12,9),("pas",11,10,8),("tec",12,11,9),
            ("ant",11,10,7),("otb",12,11,9),
            ("acc",15,13,12),("pace",15,13,12)],
    "CHF": [("dri",12,11,8),("fin",12,11,9),("tec",12,11,8),("ant",11,10,7),
            ("cmp",13,11,8),("otb",13,11,9),("wr",13,12,10),("acc",15,14,13),
            ("agi",12,11,8),("pace",15,14,13)],
    "CFD": [("dri",11,10,7),("fin",15,13,12),("hea",14,13,11),("tec",12,11,8),
            ("cmp",11,10,7),("otb",12,11,9),("acc",12,10,9),("jr",15,14,12),
            ("pace",12,10,9),("str",14,13,12)],
}

# Optional tie-breakers, deliberately excluded from scoring and all floors.
NOTES = {
    "CCB": ["pas", "dec"], "CB": ["pas", "dec"],
    "WB": ["cross"], "IF": ["fin", "con", "wr", "vis"],
}

ALIASES = {"pac": "pace", "accel": "acc", "tech": "tec", "tack": "tac", "tackl": "tac",
           "mark": "mar", "posi": "pos", "posit": "pos", "brav": "bra", "drib": "dri",
           "finish": "fin", "finishing": "fin", "head": "hea", "pass": "pas", "passing": "pas",
           "stama": "sta", "stam": "sta", "natfit": "natfit", "cons": "cons", "visi": "vis",
           "vision": "vis", "deci": "dec", "decision": "dec", "anti": "ant", "comp": "cmp",
           "otb": "otb", "agil": "agi", "agi": "agi", "strength": "str", "workrate": "wr",
           "concentration": "con", "crossing": "cross"}


def parse(arg):
    out = {}
    for kv in arg.replace(",", " ").split():
        if "=" not in kv:
            continue
        k, v = kv.split("=", 1)
        k = k.strip().lower()
        out[ALIASES.get(k, k)] = float(v)
    return out


def score(slot, vals):
    card = CARDS[slot]
    rows, under_ok, under_floor, at_floor, missing, at_ideal = [], [], [], [], [], []
    for a, ideal, ok, fl in card:
        if a not in vals:
            missing.append(a)
            continue
        v = vals[a]
        if fl is not None and v < fl:
            state = f"BELOW FLOOR by {fl - v:.1f}"
            under_floor.append(a)
        elif fl is not None and v == fl:
            state = "ON FLOOR"
            at_floor.append(a)
        elif v < ok:
            state = f"{ok - v:.1f} under OK ({(v - fl) if fl is not None else float('nan'):.1f} over floor)" \
                    if fl is not None else f"{ok - v:.1f} under OK"
            under_ok.append(a)
        elif v == ok:
            state = "= OK"
        elif v < ideal:
            state = f"above OK, {ideal - v:.1f} under ideal"
        else:
            state = "= ideal or better"
            at_ideal.append(a)
        rows.append(f"  {a:5} {v:5.1f}   {state}")
    print(f"{slot} card")
    print("\n".join(rows))
    if slot in NOTES:
        noted = NOTES[slot]
        supplied_notes = [f"{a}={vals[a]:g}" for a in noted if a in vals]
        print("\n  NOT SCORED — optional tie-breakers (no floors): "
              + (", ".join(supplied_notes) if supplied_notes else "none supplied"))
    if missing:
        print("  NOT SUPPLIED:", ", ".join(missing))
    print(f"\n  below floor {len(under_floor)} · on floor {len(at_floor)} · under OK {len(under_ok)}")
    if under_floor:
        print("  hard walls:", ", ".join(under_floor))
    if under_ok:
        print("  short of OK:", ", ".join(under_ok))
    if under_floor:
        print("\n" + "-"*78)
        print("  COMPENSATION PASS — mandatory before any band (§B; skipped twice already)")
        print("-"*78)
        inband = []
        for a, ideal, ok, fl in card:
            if a in vals and fl is not None and vals[a] < fl:
                d = fl - vals[a]
                tag = "IN BAND (1-2)" if d <= 2.0 else f"OUTSIDE BAND ({d:.1f} > 2)"
                if d <= 2.0:
                    inband.append(a)
                print(f"   (deficit) {a:5} {vals[a]:5.1f}  {d:.1f} under the floor of {fl}   <- {tag}")
        over = [(a, vals[a], ideal) for a, ideal, ok, fl in card if a in vals and vals[a] >= ideal]
        print("   (i)   other attributes at or above IDEAL: "
              + (", ".join(f"{a} {v:g} (+{v-id_:.1f})" for a, v, id_ in over) if over else "NONE — (i) FAILS"))
        print("   (ii)  flags: NOT SUPPLIED to this tool. §B needs TWO green flags. Ask.")
        print("   (iii) potential: NOT SUPPLIED to this tool. §B takes a D2/D3 label. Ask.")
        if inband:
            print(f"   -> band PENDING: {', '.join(inband)} inside the 1-2 band, so NOT a rejection on the card alone.")
        if len(inband) < len(under_floor):
            out = [a for a in under_floor if a not in inband]
            print(f"   -> those OUTSIDE the band ({', '.join(out)}) are NOT reachable by §B. The card says no.")
        print("   -> never print a band before (i)-(iii) are filled. The compensation pass IS the verdict.")
        print("-"*78)
    if not under_floor and len(under_ok) <= 2:
        print("  -> within the 1-2 tolerance: MAYBE band")
    elif not under_floor:
        print("  -> no wall broken, but more than 2 under OK: not a maybe")
    else:
        print("  -> floor breach present — the band is set by the COMPENSATION PASS above, not by this line")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("--cards", "-c"):
        print("slots:", ", ".join(CARDS))
        raise SystemExit
    slot = sys.argv[1].upper()
    if slot not in CARDS:
        print("unknown slot", slot, "— have:", ", ".join(CARDS))
        raise SystemExit
    score(slot, parse(" ".join(sys.argv[2:])))
