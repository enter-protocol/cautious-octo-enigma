#!/usr/bin/env python3
"""
Rough FM26.3 role-fit calculator using the weights in
uploads/fm26-role-weights-and-factors.txt.

NOT a replacement for the user's Decoder: it does no projection, no
personality/media weighting, no consistency/big-match modifiers, and applies
linear attr-Q to outfielders too (the real curve is piecewise and would move
scores by a few tenths). It is for comparing players *shape-to-shape* and for
sanity-checking which attributes actually carry weight.

DO NOT derive signing thresholds from the weight shares. A bar built out of
these percentages (e.g. "Pace 13+ because Pace is 23% of the CF score") came
out at D3/D4 standard and was rejected as unrealistic for D5. Bars come from
the user, the division's actual market and the tactical job; this script only
answers "which attributes is the model rewarding in this role".

Usage: python3 role_score.py heath dearnley
"""
import sys

WEIGHTS = {
 "GK":  {'Agi':66,'Ref':60,'AR':24,'Con':18,'Acc':10,'Ant':10,'CoA':9,'Tea':9,'1v1':6,'Han':6},
 "CB":  {'JR':53.291,'Acc':47.19,'Pac':36.1425,'Ant':14.49,'Sta':13.275,'Str':11.585,'Con':10.808,
         'Bal':6.354,'Bra':4.188,'Pos':4.188,'Tea':4.188,'WR':4.188,'Hea':2.374,'Mar':2.374,'Tac':2.374},
 "FB":  {'Pac':48.19,'Acc':40.1115,'Sta':26.55,'JR':23.17,'Ant':16.56,'Str':11.585,'Mar':9.496,
         'Tac':9.496,'WR':9.423,'Bra':6.176,'Pos':6.176,'Tea':6.176,'Dri':4.748,'Hea':4.748},
 "WB":  {'Pac':50.5995,'Acc':44.8305,'Sta':39.825,'JR':18.536,'Ant':14.49,'WR':13.1922,'Str':11.585,
         'Cro':10.683,'Dri':10.683,'Mar':10.683,'Pas':10.683,'Tac':10.683,'Tec':5.3415,'Bra':4.632,
         'Fla':4.632,'OTB':4.632,'Pos':4.632,'Tea':4.632},
 "DM":  {'Acc':42.471,'Pac':33.733,'Sta':23.895,'Ant':20.7,'Str':14.895,'Con':12.352,'JR':11.585,
         'Bra':8.376,'Dec':8.376,'Pos':8.376,'Tea':8.376,'WR':8.376,'Hea':5.935,'Mar':5.935,
         'Tac':5.935,'Pas':2.9675},
 "CM":  {'Pac':38.552,'Acc':33.033,'Ant':24.84,'Sta':21.24,'Str':13.24,'Dri':10.683,'JR':9.268,
         'Con':9.264,'Dec':8.376,'Fla':8.376,'Tea':8.376,'Vis':8.376,'WR':8.376,'Pas':1.059,'Tec':1.059},
 "IF":  {'Acc':51.909,'Pac':39.0339,'JR':23.17,'Sta':21.24,'Dri':20.0603,'Ant':14.49,'Str':13.24,
         'Cro':7.413,'Fin':7.413,'Tec':7.413,'WR':5.235,'Fla':4.632,'OTB':4.632,'Tea':4.632,
         'LS':3.7065,'Agi':3.536,'Pas':1.85325,'Vis':1.158},
 "CF":  {'Pac':62.647,'JR':46.34,'Acc':44.8305,'Fin':19.062,'Ant':16.56,'Sta':15.93,'Str':13.24,
         'Con':6.176,'Dri':5.935,'Hea':5.935,'Tec':5.935,'Cmp':4.188,'Fla':4.188,'OTB':4.188,
         'Tea':4.188,'WR':4.188,'FT':2.9675,'Pas':1.48375},
}

# Recorded attributes only. Missing = unknown, left out (the icon defaults to 10).
PLAYERS = {
 "heath":    ("GK", {'Agi':15,'Ref':13,'AR':17,'Con':13,'Acc':8,'Ant':6,'CoA':12,'1v1':12,'Han':7}),
 "dearnley": ("GK", {'Agi':12,'Ref':10,'AR':14,'Con':12,'Acc':11,'Ant':11,'CoA':12,'1v1':12,'Han':12}),
 "menayese": ("CB", {'JR':14,'Str':13,'Pos':12,'Ant':10,'Con':9,'Hea':10,'Tac':10,'Acc':9,'Pac':10}),
 "beals":    ("CB", {'Heading':0}),
 "howells":  ("IF", {'Acc':14,'Pac':12,'Cro':10,'Ant':11,'OTB':6,'Cmp':7,'FT':8}),
 "richards": ("IF", {'Acc':14,'Agi':13,'Dri':12,'FT':12,'Pas':14,'Tec':11,'OTB':10,'Cro':10}),
 "savage":   ("CF", {'Fin':11,'Cmp':10,'Con':10,'OTB':10,'Ant':8,'WR':9,'Acc':12}),
}

def score(profile, attrs, missing_default=10):
    w = WEIGHTS[profile]
    tot = sum(w.values())
    s = 0.0
    for k, wk in w.items():
        v = attrs.get(k, missing_default)
        s += wk * ((v - 1) / 19)   # linear attr-Q; GK is exactly linear in the Decoder
    return s / tot * 10

def shares(profile, n=8):
    w = WEIGHTS[profile]
    tot = sum(w.values())
    return sorted(((k, wk / tot * 100) for k, wk in w.items()), key=lambda x: -x[1])[:n]

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for name in sys.argv[1:]:
            prof, attrs = PLAYERS.get(name, (None, None))
            if prof is None:
                print(f"{name}: not in the recorded set"); continue
            print(f"{name:10s} {prof:3s}  role-fit ~{score(prof, attrs):.2f}/10   "
                  f"(consistency/big-match/personality not applied)")
        print()
    for p in ("GK", "CB", "IF", "CF"):
        print(f"{p} weight shares: " + ", ".join(f"{k} {v:.0f}%" for k, v in shares(p)))
