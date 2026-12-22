#!/usr/bin/env python3
"""
lookup.py  —  ALWAYS USE THIS BEFORE CREATING NEW FILES OR ASKING THE USER FOR A FACT.
The data is almost certainly already in the pack; find it here first.

    python3 lookup.py pickard hill          # search everything relevant
    python3 lookup.py --all anfield         # force the 2026-27 folder
    python3 lookup.py --tools               # what scripts exist, and what each reads
    python3 lookup.py --map                 # where every kind of fact lives
    python3 lookup.py --plan                # live two-scenario squad/wage ASCII

SEARCH TIERS
  CURRENT   2028/29 roster, window and current standing protocols
  2027-28   archived roster, season and reviews — searched by default, clearly dated
  2026-27   older season — searched only when the term is historical
            (d5, 2025, 2026, 26/27, champions, overperformance, benchmark,
             promotion, taylor, savage, d6) or when --all is passed
  ARCHIVE   archive/*.md and archive/candidate-check-in.txt — searched by default;
            archived recruitment cards are inactive, retained for reference.
  UPLOADS   the raw game exports in uploads/ (authoritative attribute data)

AUTHORITY RULE (25/05/2027) — do not cite the wrong source for a roster fact:
  * 2026/27 ROSTER + ATTRIBUTES + POSITIONS  -> uploads/Spennymoor2627detailed.txt
        It is the full final roster of that season: 24 players, every attribute to one
        decimal, the Position line, personality and season totals. It SUPERSEDES
        squad.csv and positions.csv, both deleted 05/07/2027. It does NOT contain
        wages, contract dates or preferred foot.
  * 2026/27 STATS, Data Hub, records        -> 2026-27/2026-27-champions.md
  * division averages (D5, historical)      -> 2026-27/d5_benchmarks.md
  * division averages (D4, historical)      -> 2027-28/d4_benchmarks.md
  * 2028/29 current squad and contracts      -> 2028-29-roster.md
  * 2027/28 roster, season and reviews     -> 2027-28/
  * current candidates, budget, window     -> 2028-29/2028-2029-window.md
  * inactive 2028/29 recruitment cards       -> archive/recruitment.md

lookup.py lives at the root ON PURPOSE so it is never forgotten. Every OTHER script lives in python/, and no .py may be created anywhere else.
"""
import sys, os, glob, re

ROOT = os.path.dirname(os.path.abspath(__file__))  # lookup.py lives at the ROOT on purpose

CURRENT = ["2028-29-roster.md", "youth.md", "2028-29/roster-audit-log.md", "2028-29/2028-2029-window.md", "tactic.md", "club.md", "SYSTEM-MESSAGE.txt", "d3_benchmarks.md"]
SEASON_2728 = ["2027-28/*.md"]
HISTORY = ["2026-27/*.md"]
ARCHIVE = ["archive/*.md", "archive/candidate-check-in.txt"]   # inactive reference, searched by default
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
    "score.py":       "DISABLED — needs D3 redesign; old D4 cards must not produce verdicts.",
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
        out.extend(sorted(glob.glob(os.path.join(ROOT, p))))
    return list(dict.fromkeys(out))


def search(term, tiers):
    hits = []
    t = term.lower()
    for tier, files in tiers:
        for f in files:
            try:
                with open(f, encoding="utf-8", errors="ignore") as fh:
                    matched_section_level = None
                    for i, line in enumerate(fh, 1):
                        heading = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
                        if heading:
                            level = len(heading.group(1))
                            if matched_section_level is not None and level <= matched_section_level:
                                matched_section_level = None
                            if t in heading.group(2).lower():
                                matched_section_level = level
                        if t in line.lower() or (matched_section_level is not None and line.strip() and not heading):
                            hits.append((tier, os.path.relpath(f, ROOT), i, line.strip()))
            except OSError:
                continue
    return hits


def main(argv):
    if not argv:
        print(__doc__)
        return
    if argv[0] == "--plan":
        path = os.path.join(ROOT, "2028-29/2028-2029-window.md")
        try:
            with open(path, encoding="utf-8") as f:
                text = f.read()
            start = text.index("## LIVE SQUAD AND WAGE PLAN")
            end = text.index("<!-- END LIVE SQUAD AND WAGE PLAN -->", start)
            print(text[start:end].rstrip())
        except (OSError, ValueError) as exc:
            print(f"Live squad plan unavailable: {exc}", file=sys.stderr)
            sys.exit(1)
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
            ("2028/29 SQUAD — current roster and decisions", "2028-29-roster.md"),
            ("YOUTH — cross-season prospect development and lessons", "youth.md"),
            ("2027/28 ARCHIVE — squad, season and reviews", "2027-28/*.md"),
            ("2028/29 OLD ROSTER NOTES — superseded, preserved", "archive/2028-29-roster-superseded-notes.md"),
            ("ROSTER AUDIT — checks, corrections and unresolved items", "2028-29/roster-audit-log.md"),
            ("RECRUITMENT — inactive archived cards, not current rules", "archive/recruitment.md"),
            ("CANDIDATE CHECK-IN — inactive archived bench cards", "archive/candidate-check-in.txt"),
            ("2028/29 WINDOW — candidate history, live budget (--plan)", "2028-29/2028-2029-window.md"),
            ("D4 CARDS — historical season assessment", "archive/2027-28-d4-recruitment-cards.md"),
            ("BUDGET SLIDERS — standing rates and club finances", "club.md + SYSTEM-MESSAGE.txt"),
            ("FLAGS/LESSONS — historical review", "archive/system-review-flags-and-lessons.md"),
            ("ARCHIVE — past windows, who was scouted", "archive/*.md"),
            ("the standing rules and rulings",        "SYSTEM-MESSAGE.txt"),
            ("2026/27 roster + every attribute",      "uploads/Spennymoor2627detailed.txt"),
            ("2026/27 stats, Data Hub, records",      "2026-27/2026-27-champions.md"),
            ("2026/27 attribute-vs-output analysis",  "2026-27/2026-27-overperformance.md"),
            ("D5 division averages (historical)",     "2026-27/d5_benchmarks.md"),
            ("D4 division averages (historical)",     "2027-28/d4_benchmarks.md"),
            ("D3 division averages (directional)",    "d3_benchmarks.md"),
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

    tiers = [("CURRENT", paths(CURRENT)), ("2027-28", paths(SEASON_2728)), ("ARCHIVE", paths(ARCHIVE)), ("UPLOADS", paths(UPLOADS))]
    if hist_on:
        tiers.insert(1, ("2026-27", paths(HISTORY)))

    REMINDED = False
    for term in terms:
        hits = search(term, tiers)
        print(f"\n=== {term}: {len(hits)} hit(s) ===")
        for tier, f, i, line in hits[:120]:
            print(f"[{tier}:{f}:{i}] {line[:1000]}" + (" ... [line truncated; read file]" if len(line) > 1000 else ""))
        if len(hits) > 120:
            print(f"   + {len(hits)-120} further hits not shown; narrow the query or search files directly.")
        if re.search(r"\b(ascii|wages?|budget|squad|bench|plan)\b", term, re.I):
            print("   -> Live squad and wage ASCII: python3 lookup.py --plan")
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
            print("   -> Archived, inactive recruitment cards: archive/recruitment.md and archive/candidate-check-in.txt; not current rules.")
            print("      score.py remains disabled; Natural Fitness is a bench note.")
            print("      And read the bottom-left of every contract offer screen — that is the")
            print("      wage-budget cost including bonuses, not the headline wage.")
            print("      Both rules: SYSTEM-MESSAGE.txt S1. Window history and plan: 2028-29/2028-2029-window.md.")
        if not hits:
            print("NOT IN THE PACK — only now is it legitimate to ask. "
                  "If it is a 2026/27 roster fact, check "
                  "uploads/Spennymoor2627detailed.txt directly.")


if __name__ == "__main__":
    main(sys.argv[1:])
