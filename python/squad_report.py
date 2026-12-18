#!/usr/bin/env python3
"""DEPRECATED 05/07/2027 — squad.csv was deleted and this script has no input.

Kept only so the history is not lost. To rebuild the data it used, read
uploads/Spennymoor2627detailed.txt (authoritative) or run build_squad.py to
regenerate a CSV from its hand-typed literals — but note those literals are
INCOMPLETE (no Bravery, no Work Rate) and are superseded by the export.
"""
"""squad_report.py - reads squad.csv and reports, per player, which attributes of
their position group are still blank (= unknown). Blanks are the gap detector.

Groups follow the user's tracking sets:
  ST      acc pace fin str (+hea jr informational)
  AM      acc pace dri fin
  CM      dri pas vis
  DM      str pas acc pace jr
  CB      str jr tac mar pos
  FB/WB   acc pace mar tac
  GK      agi ref ar con han coa comm (informational)
"""
import csv, sys

SETS = {
 "ST":   ["acc","pace","fin","str"],
 "AM":   ["acc","pace","dri","fin"],
 "CM":   ["dri","pas","vis"],
 "DM":   ["str","pas","acc","pace","jr"],
 "CB":   ["str","jr","tac","mar","pos"],
 "FB":   ["acc","pace","mar","tac"],
 "GK":   ["agi","ref","ar","con","han","coa","comm"],
}
SLOT2SET = {"GK":"GK","CB":"CB","WBL":"FB","WBR":"FB","DM":"DM","MPM":"CM","CM":"CM",
            "IF-L":"AM","IF-R":"AM","AML":"AM","CHF":"ST","CFD":"ST","ST":"ST","CB/DM":"CB"}

rows = list(csv.DictReader(open("squad.csv", encoding="utf-8")))
show_all = "-a" in sys.argv
print(f"{'player':10s} {'slot':6s} {'grp':4s} missing")
for r in rows:
    grp = SLOT2SET.get(r["slot"], "?")
    if grp == "?":
        continue
    miss = [a for a in SETS[grp] if not r.get(a, "").strip()]
    if miss or show_all:
        state = "COMPLETE" if not miss else ", ".join(miss)
        print(f"{r['name']:10s} {r['slot']:6s} {grp:4s} {state}")
