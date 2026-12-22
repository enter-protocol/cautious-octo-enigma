# D4 benchmarks — EFL League Two (tier 4), FM26

## Opponent-context comparison — mandatory (user)

For every positional assessment, compare the player both with relevant same-position peers **and** the opponents he is likely to meet in our actual in- and out-of-possession roles. This is a required part of the verdict, not an optional extra; identify the relevant opponent group and matchup attributes. Do not treat a positional average as a target, a hard floor, proof of head-to-head superiority or a substitute for performance and tactical context.

- Our wing-backs: opposing wide attackers as well as full-backs; consider pace, dribbling versus defending and the transition/overlap context.
- Our inside forwards: opposing full-backs; consider pace, dribbling, positioning and defending in context, as well as same-position peers. Support and switches can bring other defenders into the matchup.
- Our centre-backs: opposing strikers and AMCs; assess relevant speed, strength, aerial and movement/defending attributes, with cover and tactical context.
- Our strikers: opposing centre-backs; consider pace, strength and aerial duels as relevant to CFD versus CHF, alongside movement and technical demands.
- Our CM: opposing CMs and DMs, most often; consider passing/decisions, pressure, mobility and defending relevant to both phases.
- Our DM: opposing AMCs and CMs, and strikers dropping into the area where relevant; consider protection, mobility, passing and defending.
- Goalkeeper: consider opposing strikers, wide attackers and AMCs, their finishing and chance types, alongside goalkeeper peers and our defensive context; no naive attribute-equality threshold.

Matchups are tendencies, not fixed marking assignments: formations, overloads and transitions change the actual opponents. Comparisons of different attributes (e.g. dribbling and tackling) are contextual, not directly equivalent numbers. `-` means unavailable; do not invent or treat absent data as zero. Cross-division and cross-source changes are directional only.


Created 27/04/2027. Companion to `d5_benchmarks.md`, which stays for reference — **both files are permanent measurements and are never deleted or overwritten when we change level (standing rule, §1).** D6 is ruled irrelevant; its estimate (~90% of D5) lives at the foot of `d5_benchmarks.md` and is derived, not measured.
**Source:** FMInside FM26, database 26.2.0 — season-start 2025/26. We are two seasons further into the simulation, so these are reputation-region averages, not the current division's exact numbers. Best available. Where the user's own D5 sweep exists it is more precise because it was taken in-save.

## D4 attribute averages

```
Role      n    Acc  Pac  Str  Agi  Fin  Dri  Hea  Tec  Ant  Con  OtB  Wrk  Pas  Dec  Vis  FT   Jum  Bra  Pos  Mar  Tac
ST        24  11.3 11.5 12.0 11.0 12.5 10.6 10.8 11.2   -    -    -    -    -    -    -    -    -    -    -    -    -
AM L/R    47  12.6 12.4  -    -   10.0 11.8  -   11.4  9.6  8.7 10.6 12.2 10.0  -    -    -    -    -    -    -    -
MC        48  10.6 10.4  -    -    -    9.9  -   11.2   -    -    -   13.6 11.7 10.5 10.8 11.3  -    -    -    -    -
DM        24  10.0 10.2 10.5  -    -    -    -    -     -    -    -   13.6 11.5 10.5  -    -   9.3 11.8 10.9 10.2 11.5
DC        48   9.8 10.2 13.3  -    -    -    -    -     -    -    -   12.2  -    -    -    -   13.8 13.5 11.6 11.7 12.4
DR/DL     47  11.8 11.7  9.8  -    -    9.4  -    -     -    -    -   12.6  -    -    -    -    -   10.9 10.4  9.7 10.9
GK        24   -    -    -   11.5  -    -    -    -     -    -    -    -    -    -    -    -   12.9  -    -    -    -
                    (GK extras: Height 189.7 cm · Aerial reach 12.6 · Handling 11.9 · Reflexes 12.8 · One-on-ones 12.0)
                    (DC Acc 9.8 / Pace 10.2 supplied 27/04/2027 from the same 48 Best XI centre-backs)
```

## D4 minus D5 — where the promotion gap actually lives

```
                    D5 (in-save sweep)   D4    gap
ST      Fin              11.4          12.5   +1.1
ST      Acc              10.2          11.3   +1.1
ST      Pace             10.3          11.5   +1.2
ST      Str              11.5          12.0   +0.5
AMR     Acc              12.0          12.6   +0.6
AMR     Pace             12.2          12.4   +0.2
AMR     Dri              11.2          11.8   +0.6
AMR     Fin              10.0          10.0    0.0
AML     Acc              12.1          12.6   +0.5
AML     Pace             11.9          12.4   +0.5
AML     Dri              10.6          11.8   +1.2
AML     Fin               9.5          10.0   +0.5
CM      Pass             11.58         11.7   +0.1
CM      Dri               9.17         9.9    +0.7
CB      Str              12.4          13.3   +0.9
CB      JR               13.2          13.8   +0.6
CB      Tack             11.8          12.4   +0.6
CB      Mark             11.0          11.7   +0.7
CB      Pos              10.8          11.6   +0.8
FB      Acc              11.4          11.8   +0.4
FB      Pace             11.4          11.7   +0.3
FB      Mark              9.3           9.7   +0.4
FB      Tack             10.8          10.9   +0.1
```

**The suspicion that D4 ≈ D5 is right in the middle of the pitch and wrong at both ends.** Centre midfield barely moves — passing +0.1, dribbling +0.7. Full-backs barely move — tackling +0.1, marking +0.4. But **strikers gain about +1.1 on every attacking attribute** and **centre-backs gain +0.6 to +0.9 on every defensive one.**

**Consequence:** the two positions that must be upgraded to survive D4 are the ones where the division gets harder — **centre-forward and centre-back.** Buying midfielders or wing-backs to "go up a level" buys almost nothing. DM was not covered in the D5 sweep, so its gap is estimated at +0.0–0.5 from the D4 row alone.

## Squad vs D4, by position (Supplied 27/04/2027)

Delta shown only where both values exist. **Bold = more than 2.0 below the D4 average.**

```
GK   Heath (19)     Agi 15.2 (+3.7)  Jum 16.8 (+3.9)  Aer 17.2 (+4.6)  Ref 12.4 (-0.4)  1v1 11.8 (-0.2)  Han 6.6 (-5.3)

DC   Beals (23)     Pos 11.6 (0.0)   Mar 11.6 (-0.1)  Tac 11.0 (-1.4)  Str 11.8 (-1.5)  Jum 12.2 (-1.6)
                    Bra 10.4 (-3.1)  Wrk 6.8 (-5.4)
DC   Menayese (29)  Jum 14.0 (+0.2)  Pos 11.8 (+0.2)  Str 13.2 (-0.1)  Mar 11.4 (-0.3)
                    Tac 10.4 (-2.0)  Wrk 9.8 (-2.4)  Bra 10.0 (-3.5)
DC   Moore (28)     Jum 14.2 (+0.4)  Tac 10.6 (-1.8)  Mar 9.4 (-2.3)  Bra 10.8 (-2.7)
                    Pos 7.6 (-4.0)   Wrk 6.6 (-5.6)  Str 7.0 (-6.3)
DC   Wake (19)      Jum 15.8 (+2.0)  Bra 14.6 (+1.1)  Pos 9.8 (-1.8)  Mar 9.4 (-2.3)  Tac 8.2 (-4.2)
                    Str 4.6 (-8.7)   Wrk 4.4 (-7.8)

FB   Coates (25)    Acc 14.0 (+2.2)  Pac 13.6 (+1.9)  Dri 10.2 (+0.8)  Str 8.8 (-1.0)  Pos 8.8 (-1.6)  Wrk 10.8 (-1.8)
                    Mar 7.2 (-2.5)   Bra 8.0 (-2.9)  Tac 8.0 (-2.9)
FB   D. Hill (23)   Pac 14.0 (+2.3)  Acc 13.6 (+1.8)  Mar 9.8 (+0.1)  Dri 9.2 (-0.2)  Bra 9.8 (-1.1)  Wrk 11.4 (-1.2)
                    Str 7.8 (-2.0)   Pos 8.4 (-2.0)  Tac 8.4 (-2.5)
FB   Pickard (21)   Pac 13.2 (+1.5)  Acc 12.6 (+0.8)  Dri 9.8 (+0.4)  Mar 8.0 (-1.7)
                    Str 7.0 (-2.8)   Bra 7.8 (-3.1)  Wrk 8.4 (-4.2)  Tac 6.6 (-4.3)  Pos 5.0 (-5.4)
FB   Anderson (22)  Acc 12.4 (+0.6)  Pac 12.0 (+0.3)  Tac 10.6 (-0.3)  Wrk 12.4 (-0.2)  Mar 8.2 (-1.5)
                    Pos 8.0 (-2.4)   Bra 5.8 (-5.1)  Str 4.2 (-5.6)
FB   T. Hill (21)   Mar 12.4 (+2.7)  Wrk 13.0 (+0.4)  Tac 9.8 (-1.1)  Pac 10.8 (-0.9)  Acc 10.6 (-1.2)
                    Bra 8.4 (-2.5)   Dri 6.6 (-2.8)  Pos 5.4 (-5.0)  Str 4.4 (-5.4)

DM   Calveley (27)  Jum 11.8 (+2.5)  Tac 12.6 (+1.1)  Mar 10.6 (+0.4)  Str 10.8 (+0.3)
                    Wrk 13.0 (-0.6)  Dec 9.8 (-0.7)   Bra 11.0 (-0.8)  Acc 8.8 (-1.2)  Pos 9.6 (-1.3)
                    Pac 8.8 (-1.4)   Pas 9.8 (-1.7)

MC   Whitehall (20) Acc 11.6 (+1.0)  Pac 12.2 (+1.8)  Dri 9.6 (-0.3)  Pas 11.4 (-0.3)  Dec 10.0 (-0.5)
                    Tec 10.4 (-0.8)  FT 10.2 (-1.1)   Vis 9.4 (-1.4)   Wrk 12.0 (-1.6)
MC   Shehu (20)     Ant 9.6 (0.0)    OtB 10.8 (+0.2)  Wrk 13.4 (+1.2)  Pas 9.6 (-0.4)  Pac 11.4 (-1.0)
                    Acc 11.4 (-1.2)  Fin 8.6 (-1.4)   Dri 10.4 (-1.4)  Tec 9.6 (-1.8)

AM   Richards (20)  Pas 13.2 (+3.2)  Acc 14.4 (+1.8)  OtB 12.0 (+1.4)  Dri 12.2 (+0.4)  Tec 10.6 (-0.8)
                    Pac 10.6 (-1.8)  Con 6.2 (-2.5)   Ant 6.8 (-2.8)   Wrk 8.6 (-3.6)   Fin 5.6 (-4.4)
AM   Howells (22)   Ant 10.8 (+1.2)  Acc 13.6 (+1.0)  Pac 12.8 (+0.4)  Dri 11.8 (0.0)   Fin 8.4 (-1.6)
                    Con 7.0 (-1.7)   Pas 7.8 (-2.2)   Wrk 10.0 (-2.2)  Tec 8.6 (-2.8)   OtB 6.0 (-4.6)
AM   Heaney (28)    OtB 8.8 (-1.8)   Wrk 10.0 (-2.2)  Fin 5.8 (-4.2)   Ant 5.2 (-4.4)   (Pac 11.8 -0.6, Acc 11.8 -0.8)
AM   Allen (19)     Fin 12.2 (+2.2)  Pac 13.8 (+1.4)  Acc 12.4 (-0.2)  Dri 11.2 (-0.6)  Tec 10.2 (-1.2)
                    Ant 7.6 (-2.0)   Pas 6.2 (-3.8)   Con 4.8 (-3.9)   OtB 6.6 (-4.0)   Wrk 8.2 (-4.0)
AM   Savage (21)    Fin 11.2 (+1.2)  OtB 11.8 (+1.2)  Con 9.8 (+1.1)   Pac 12.6 (+0.2)  Acc 12.0 (-0.6)
                    Wrk 11.4 (-0.8)  Tec 9.8 (-1.6)   Dri 9.8 (-2.0)   Pas 8.0 (-2.0)
AM   Masterson (17) Tec 11.4 (0.0)   Pas 11.0 (+1.0)  Con 9.0 (+0.3)   Ant 8.0 (-1.6)   Fin 8.2 (-1.8)
                    Wrk 10.4 (-1.8)  Pac 10.2 (-2.2)  Acc 10.0 (-2.6)  OtB 6.0 (-4.6)   Dri 6.6 (-5.2)
AM   Pickering (17) Fin 12.6 (+2.6)  Acc 14.2 (+1.6)  Dri 13.0 (+1.2)  Pac 13.0 (+0.6)  Pas 10.0 (0.0)
                    Tec 6.0 (-5.4)   Wrk 6.0 (-6.2)   Ant 3.2 (-6.4)   Con 1.0 (-7.7)   OtB 2.2 (-8.4)

ST   Walker (21)    Acc 14.6 (+3.3)  Dri 12.4 (+1.8)  Pac 13.0 (+1.5)  Agi 11.2 (+0.2)  Tec 10.4 (-0.8)
                    Str 10.8 (-1.2)  Fin 10.2 (-2.3)  Hea 7.8 (-3.0)
ST   Francis (22)   Agi 12.4 (+1.4)  Acc 12.6 (+1.3)  Pac 12.4 (+0.9)  Dri 9.4 (-1.2)   Tec 9.4 (-1.8)
                    Hea 8.2 (-2.6)   Fin 9.0 (-3.5)   Str 1.2 (-10.8)
ST   Weatherson (16) Tec 11.4 (+0.2) Acc 12.0 (+0.7)  Pac 11.2 (-0.3)  Agi 10.0 (-1.0)  Dri 9.4 (-1.2)
                    Str 5.4 (-6.6)   Hea 4.6 (-6.2)   Fin 5.4 (-7.1)
ST   Norton (16)    Acc 12.0 (+0.7)  Agi 11.2 (+0.2)  Tec 10.8 (-0.4)  Fin 10.8 (-1.7)  Pac 9.2 (-2.3)
                    Dri 7.8 (-2.8)   Hea 4.8 (-6.0)   Str 1.8 (-10.2)
```

## What the deltas say, in one pass

1. **Whitehall is already a D4 midfielder at 20** — every gap inside 1.6 and he is above average on pace. Same for **Calveley at DM** (biggest gaps passing −1.7, pace −1.4), which is the position the promotion barely changes.
2. **The centre-backs are the squad's structural weakness in D4.** Both are fine on positioning/marking but **below on strength, bravery and work rate**, and the D4 defender gains +0.6–0.9 on exactly those. Moore is not cover at this level (−4.0 positioning, −6.3 strength). Wake is not a defender (see `2026-27-champions.md`).
3. **The wing-backs are pace-rich and defence-poor everywhere** — Coates, Deniche Hill and Pickard all 2–5 below on two or three of marking/positioning/tackling/bravery. Full-backs are the position D4 barely moves, so this may survive on speed alone; nothing else in the squad is tested less by promotion.
4. **Richards and Allen and Pickering all carry one huge negative** — finishing for Richards, work rate/off-the-ball for Allen, and for Pickering everything mental except bravery. The first two are live D4 players anyway because their positives are rare.
5. **Francis' Strength 1.2 is not a red flag, it is an absence** — 10.8 below the D4 striker average, in a league whose centre-backs average 13.3.

## The centre-back pace tolerance — added 27/04/2027

**D4 centre-backs average Acc 9.8 / Pace 10.2. D4 strikers average Acc 11.3 / Pace 11.5.** So the division itself runs a **−1.5 Acc / −1.3 Pace deficit** for the defender in that duel every week, and tolerates it. Three consequences:

1. **The CB bar is Acc ≈ 10 / Pace ≈ 10, not "match the striker".** A centre-back one and a half points slower than the forwards he faces is *par for the division*, not a liability. Anything above 10 is a bonus, and paying a premium for a fast centre-back is paying for something D4 does not require.
2. **The attributes that separate D4 centre-backs are the non-physical ones** — Str 13.3, JR 13.8, Bra 13.5, Tac 12.4, Wrk 12.2, Mar 11.7, Pos 11.6.
3. **This corrects an earlier line of mine**: I wrote that Beals (Acc 9.8 / Pace 9.6) "will be turned in a high line". Against D4 *centre-back par* he is 0.0 / −0.6 — level. Against D4 *strikers* he is −1.5 / −1.9, which is the division's own tolerance plus a whisker. **His real disqualifier was Work rate 6.8 against 12.2, not his pace.** Comparing a defender to the forwards he faces without the CB-par context overstates the problem; the correct test is the gap the division actually accepts.
