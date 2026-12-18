# D5 National League starter benchmark - FMInside (FM27 db, 2026/27 rosters), fetched 14/12/2026
# Values typed as 1-20 (FMInside shows 1-99, always multiples of 5; 1-20 = value/5)
S = {
 # name, club, acc,pace,fin,str,jr,hea,mar,tac,pos,dri,pas,vis
 "McIntyre":"ForestGreen","Mabete":"ForestGreen","Ogie":"Woking","Okoli":"Woking"}
CBS = {
 "McIntyre": dict(acc=10,pace=11,jr=12,str=13,hea=15,mar=12,tac=13,pos=11),
 "Mabete":   dict(acc=9, pace=11,jr=15,str=15,hea=13,mar=11,tac=13,pos=10),
 "Ogie":     dict(acc=11,pace=13,jr=13,str=14,hea=12,mar=10,tac=12,pos=10),
 "Okoli":    dict(acc=10,pace=9, jr=15,str=12,hea=14,mar=11,tac=12,pos=11),
}
FBS = {
 "Pemberton":dict(acc=13,pace=13,mar=7, tac=9),
 "Asare":    dict(acc=12,pace=12,mar=8, tac=8),
 "Dyson":    dict(acc=11,pace=11,mar=8, tac=10),
}
STS = {
 "Mellor":   dict(acc=13,pace=12,fin=8, str=8),
 "Kelly":    dict(acc=13,pace=12,fin=11,str=10),
 "Donnelly": dict(acc=12,pace=11,fin=13,str=10),
}
AMS = {
 "McAllister":dict(acc=12,pace=10,dri=14,fin=11),
 "Harris":    dict(acc=12,pace=13,dri=10,fin=8),
 "McGlinchey":dict(acc=9, pace=9, dri=11,fin=8),
}
def avg(grp,key):
    v=[d[key] for d in grp.values() if key in d]
    return sum(v)/len(v), min(v), max(v)
for nm,grp,keys in (("CB",CBS,["acc","pace","jr","str","hea","mar","tac","pos"]),
                    ("FB/WB",FBS,["acc","pace","mar","tac"]),
                    ("ST",STS,["acc","pace","fin","str"]),
                    ("AM L/R",AMS,["acc","pace","dri","fin"])):
    print(f"{nm} (n={len(grp)})")
    for k in keys:
        a,lo,hi=avg(grp,k); print(f"   {k:4s} avg {a:5.2f}  range {lo}-{hi}")
