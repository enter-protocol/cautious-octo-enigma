#!/usr/bin/env python3
"""
lookup.py  —  ALWAYS USE THIS BEFORE CREATING NEW FILES OR ASKING THE USER FOR A FACT.
The data is almost certainly already in the pack; find it here first.

    python3 lookup.py pickard hill          # search everything relevant
    python3 lookup.py --all anfield         # force the 2026-27 folder
    python3 lookup.py --tools               # what scripts exist, and what each reads
    python3 lookup.py --map                 # where every kind of fact lives

SEARCH TIERS
  CURRENT   the live season files at the root (this season's truth)
  2026-27   last season's archive — searched only when the term is historical
            (d5, 2025, 2026, 26/27, champions, overperformance, benchmark,
             promotion, taylor, savage, d6) or when --all is passed
  ARCHIVE   archive/*.md — past windows. Searched only on scouting vocabulary
            (scout, trial, candidate, shortlist, rejected, "who did we") or --all.
            Home of 2027-28-candidates.md, whose INDEX names every man we looked at.
  UPLOADS   the raw game exports in uploads/ (authoritative attribute data)

AUTHORITY RULE (25/05/2027) — do not cite the wrong source for a roster fact:
  * 2026/27 ROSTER + ATTRIBUTES + POSITIONS  -> uploads/Spennymoor2627detailed.txt
        It is the full final roster of that season: 24 players, every attribute to one
        decimal, the Position line, personality and season totals. It SUPERSEDES
        squad.csv and positions.csv, both deleted 05/07/2027. It does NOT contain
        wages, contract dates or preferred foot.
  * 2026/27 STATS, Data Hub, records        -> 2026-27/2026-27-champions.md
  * division averages (D5, historical)      -> 2026-27/d5_benchmarks.md
  * division averages (D4, current)         -> d4_benchmarks.md
  * this season's squad, attributes, wages  -> 2027-28-roster.md
  * the BARS and how a candidate is judged  -> recruitment.md

lookup.py lives at the root ON PURPOSE so it is never forgotten. Every OTHER script lives in python/, and no .py may be created anywhere else.
"""
import sys, os, glob, re

ROOT = os.path.dirname(os.path.abspath(__file__))  # lookup.py lives at the ROOT on purpose

CURRENT = ["SYSTEM-MESSAGE_live.txt", "club.md", "2027-28-roster.md",
           "2027-28-season.md", "recruitment.md", "tactic.md", "d4_benchmarks.md"]
HISTORY = ["2026-27/*.md"]
ARCHIVE = ["archive/*.md"]   # cold storage. Nothing live ever lives here.
UPLOADS = ["uploads/*.txt"]

HISTORICAL = re.compile(
    r"\b(d5|d6|2025|2026|26/27|2026-27|champions|overperformance|overperform|"
    r"benchmark|last season|promotion|taylor|savage|beals|walker|richards)\b", re.I)

SCOUTING = re.compile(
    r"\b(scout(ed|ing)?|trial(led|ed|s)?|candidate|shortlist|pre-?scouted|reject(ed)?|"
    r"who did we|target list|were we looking|bar|bars|floor|ideal|card)\b", re.I)

CLUB_TERMS = re.compile(
    r"\b(reputation|board|chairman|owner|balance|finances?|budget|facilit(y|ies)|stadium|"
    r"attendance|capacity|affiliate|takeover|embargo|professional|semi-pro|status|honours?|"
    r"troph(y|ies)|records?|milestone|chronicle|promotion|relegation|history|season|"
    r"sponsor|loan debt|club value|training ground)\b", re.I)

TOOLS = {
    "score.py":       "THE VERDICT TOOL. python3 python/score.py <SLOT> \"attr=val ...\" "
                      "Slots: CCB CB WB DM CM IF CHF CFD. Prints floor/OK/ideal per attribute, "
                      "counts, and whether a hard wall is broken. Section B overrides its verdict.",
    "lookup.py":      "this file",
    "build_squad.py": "writes squad.csv from hand-typed literals. LEGACY: its attribute data is "
                      "incomplete (no Bravery, no Work Rate) and is superseded by "
                      "uploads/Spennymoor2627detailed.txt. Kept only as the foot/wage/contract record.",
    "squad_report.py": "reads squad.csv — DEPRECATED 05/07/2027, squad.csv was deleted.",
    "role_score.py":  "rough role-fit calculator from uploads/fm26-role-weights-and-factors.txt. "
                      "Guidance only — Decoder weights are never a grading tool (rho 0.30).",
    "d5_sample.py":   "hand-typed D5 sample used to build the historical D5 bars. Archive value.",
}


def paths(patterns):
    out = []
    for p in patterns:
        out.extend(glob.glob(os.path.join(ROOT, p)))
    return sorted(set(out))


def search(term, tiers):
    hits = []
    t = term.lower()
    for tier, files in tiers:
        for f in files:
            try:
                with open(f, encoding="utf-8", errors="ignore") as fh:
                    for i, line in enumerate(fh, 1):
                        if t in line.lower():
                            hits.append((tier, os.path.relpath(f, ROOT), i, line.strip()))
            except OSError:
                continue
    return hits


def main(argv):
    if not argv:
        print(__doc__)
        return
    if argv[0] == "--tools":
        print("\nPYTHON TOOLS (python/ — never create .py outside it)\n")
        for k in sorted(TOOLS):
            print(f"  {k:<18} {TOOLS[k]}")
        print()
        return
    if argv[0] == "--map":
        print("\nWHERE EVERY KIND OF FACT LIVES\n")
        for k, v in [
            ("THE CLUB — status, board, money, facilities, honours, milestones", "club.md"),
            ("THE SQUAD — players, attributes, wages, clauses", "2027-28-roster.md"),
            ("THE SEASON — fixtures, clusters, results, projections", "2027-28-season.md"),
            ("RECRUITMENT — the bars, and how a candidate is judged", "recruitment.md"),
            ("ARCHIVE — past windows, who was scouted", "archive/*.md"),
            ("the standing rules and rulings",        "SYSTEM-MESSAGE_live.txt"),
            ("2026/27 roster + every attribute",      "uploads/Spennymoor2627detailed.txt"),
            ("2026/27 stats, Data Hub, records",      "2026-27/2026-27-champions.md"),
            ("2026/27 attribute-vs-output analysis",  "2026-27/2026-27-overperformance.md"),
            ("D5 division averages (historical)",     "2026-27/d5_benchmarks.md"),
            ("D4 division averages (current)",        "d4_benchmarks.md"),
            ("THE TACTIC — shapes, instructions, PIs", "tactic.md"),
            ("role weights (guidance only)",          "uploads/fm26-role-weights-and-factors.txt"),
        ]:
            print(f"  {k:<66} {v}")
        print()
        return

    force_all = "--all" in argv
    terms = [a for a in argv if not a.startswith("--")]
    hist_on = force_all or any(HISTORICAL.search(x) for x in terms)
    scout_on = force_all or any(SCOUTING.search(x) for x in terms)

    tiers = [("CURRENT", paths(CURRENT)), ("UPLOADS", paths(UPLOADS))]
    if hist_on:
        tiers.insert(1, ("2026-27", paths(HISTORY)))
    if scout_on:
        tiers.append(("ARCHIVE", paths(ARCHIVE)))

    REMINDED = False
    for term in terms:
        hits = search(term, tiers)
        print(f"\n=== {term}: {len(hits)} hit(s) ===")
        for tier, f, i, line in hits[:40]:
            print(f"[{tier}:{f}:{i}] {line[:400]}")
        if CLUB_TERMS.search(term):
            print("   -> club-level term: `club.md` is the club record "
                  "(status, board, money, facilities, honours, milestones)")
        if not hist_on:
            arch = search(term, [("2026-27", paths(HISTORY))])
            if arch:
                print(f"   + {len(arch)} match(es) in the 2026-27 archive, not searched "
                      f"-> rerun with --all")
        if scout_on and not REMINDED:
            REMINDED = True
            print("   -> WINDOW PREP REMINDER: the BENCH CARD does not exist yet and NatFit is not")
            print("      in score.py. Build it before quoting a single card.")
            print("      And read the bottom-left of every contract offer screen — that is the")
            print("      wage-budget cost including bonuses, not the headline wage.")
            print("      Both rules: SYSTEM-MESSAGE_live.txt S1. Blockers: 2027-28-roster.md NEXT WINDOW.")
        if not scout_on:
            a2 = search(term, [("ARCHIVE", paths(ARCHIVE))])
            if a2:
                print(f"   + {len(a2)} match(es) in archive/ (past windows, who was scouted), "
                      f"not searched -> rerun with 'scouted' or --all")
        if not hits:
            print("NOT IN THE PACK — only now is it legitimate to ask. "
                  "If it is a 2026/27 roster fact, check "
                  "uploads/Spennymoor2627detailed.txt directly.")


if __name__ == "__main__":
    main(sys.argv[1:])
