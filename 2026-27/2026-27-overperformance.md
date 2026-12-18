# 2026/27 attribute-vs-output analysis — who beat their numbers, who didn't

**Scope: performance, not retention.** Nothing here is a keep/release judgement, and nothing here is a projection into League Two except where it says so.
Source: `uploads/Spennymoor2627detailed.txt` (27/04/2027). Every attribute quoted below was read out of the verified parse (`875/875` values matched, 0 discrepancies), not from memory.

## Method, and why it is only half a method

I scored every player against the role vector he actually played (your Decoder's P03/CB, P10/WB, P12/DM, P16/CM-Playmaker, P23/IF, P24/CFD, P25/CHF, P01/GK), using the Decoder's piecewise attribute-Q curve, then ranked role fit against actual average rating.

That is a **weighted** read, which is what you asked for — and it is still the wrong instrument to judge a season with, for a reason the numbers below make obvious. Treat it as an expectation bracket, not a grade.

## The table (19 players, 900+ minutes)

| Player | Role | Fit | Fit rk | Rating | Rat rk | Δrk | G | A | G+A/90 |
|---|---|---|---|---|---|---|---|---|---|
| Dan Savage | CFD | 4.89 | 14 | 7.28 | 1 | **+13** | 27 | 11 | 0.92 |
| Ben Beals | CB | 5.31 | 7 | 7.20 | 2 | **+5** | 2 | 0 | 0.05 |
| Adriel Walker | CHF | 5.19 | 10 | 7.20 | 3 | **+7** | 24 | 16 | 1.03 |
| Archie Whitehall | CM-Play | 5.65 | 3 | 7.17 | 4 | −1 | 11 | 8 | 0.50 |
| Finlay Wake | CB | 4.55 | 18 | 7.17 | 5 | **+13** | 0 | 0 | 0.00 |
| Fred Heath | GK | 6.68 | 1 | 7.13 | 6 | −5 | 0 | 0 | 0.00 |
| Rollin Menayese | CB | 5.43 | 5 | 7.07 | 7 | −2 | 1 | 1 | 0.05 |
| Jerome Richards | IF | 5.10 | 12 | 7.01 | 8 | +4 | 6 | 14 | 0.58 |
| Kieran Coates | WB | 5.71 | 2 | 6.99 | 9 | **−7** | 6 | 6 | 0.37 |
| Max Howells | IF | 5.10 | 11 | 6.98 | 10 | +1 | 7 | 10 | 0.76 |
| Hayden Pickard | WB | 5.32 | 6 | 6.96 | 11 | −5 | 2 | 7 | 0.35 |
| Marshall Francis | IF | 4.78 | 17 | 6.90 | 12 | **+6** | 10 | 7 | 0.58 |
| Taylor Anderson | WB | 5.21 | 9 | 6.89 | 13 | −4 | 0 | 5 | 0.27 |
| Mackenzie Heaney | IF | 4.79 | 16 | 6.80 | 14 | +2 | 7 | 3 | 0.67 |
| Arian Allen | CHF | 5.23 | 8 | 6.78 | 16 | **−8** | 9 | 1 | 0.60 |
| Deniche Hill | WB | 5.62 | 4 | 6.76 | 17 | **−13** | 2 | 7 | 0.36 |
| Aidon Shehu | DM | 4.85 | 15 | 6.75 | 18 | −1 | 2 | 1 | 0.21 |
| Mike Calveley | DM | 5.08 | 13 | 6.74 | 19 | −5 | 0 | 1 | 0.02 |
| Tom Moore | CB | 4.43 | 19 | 6.74 | 20 | 0 | 0 | 1 | 0.07 |

Wake's 7.17 is not a performance: 3 penalties conceded and 1 error leading to a goal, and ratings don't price either. He is in the table because leaving him out would hide that fact.

**Rank correlation between role fit and rating: ρ = 0.30 (n = 19).** Some signal, no predictive power. The misses are not scattered — they are positional, and they go both ways.

## Who beat their attributes, and why

**Savage (+13) — 27 G, 11 A, 0.92 G+A/90, and he finished 14th of 19 on role fit.** The CFD vector is Pace 62.6 + Jumping Reach 46.3 + Acceleration 44.8 out of 281 raw weight: **55% of the score is running and jumping, and Finishing carries 19.1.** Savage's Jumping Reach is **4.4**, so he is punished twice for a skill his job never asks for. What he actually scores with: Determination 17.0, Off the ball 11.8, Finishing 11.2, Composure 11.2, Acceleration 12.0, Pace 12.6 — a last-line mover in a system that gets the ball forward quickly. He did not overperform football. **He overperformed the model, and the model is the thing that is wrong.**

**Walker (+7) — 24 G, 16 A, 1.03 G+A/90.** Same mechanism: the poacher vector puts Finishing 24.8 on him (his is 10.2) and Jumping Reach 46.3 (his is 5.6). But his edge is not Savage's edge. Walker is the runner — Acceleration 14.6, Off the ball 13.8, Pace 13.0, and 16 assists against Savage's 11. That is why the pair worked: neither is a target man, one arrives and one runs, and both beat markers with movement rather than strength (both Strength 10.8).

**Beals (+5) — 7.20 from 40 starts, best defender in the squad on rating.** The CB vector is Jumping Reach 53.3 + Acceleration 47.2 + Pace 36.1 of roughly 215 weight — 63% aerial and sprinting — while Positioning 4.2, Marking 2.4, Tackling 2.4 ride near the bottom of the profile. Beals' Positioning 11.6, Marking 11.6, Anticipation 11.4 and Tackling 11.0 are his whole game, in a division where the ball is in the air constantly. **The fit score is describing the vector, not the defender.**

**Francis (+6) — 10 goals, 0.58 G+A/90, 4th-best rate in the squad, 17th on fit.** The IF vector loads Dribbling 20.1 and Strength 13.2. Francis: Dribbling 9.4, **Strength 1.2**. He is a runner (Acceleration 12.6, Pace 12.4, Determination 16.0) who neither dribbles nor holds the ball up, and the profile charges him for both.

Common thread: all four got there on **anticipation, positioning and determination**, and all four score badly on vectors dominated by pace and jumping.

## Who fell short, and why

**Deniche Hill (−13), Coates (−7), Pickard (−5), Anderson (−4) — four wing-backs, no exceptions.** The WB vector is Pace 50.6 + Acceleration 44.8 + Stamina 39.8 = **135 of roughly 290 weight, 47%**. Our four wing-backs are the four fastest players at the club (Hill 14.0/13.6, Coates 13.6/14.0, Pickard 13.2/12.6, Anderson 12.0/12.4), so they score high and rate 6.76–6.99.

Their **output** is not the problem: Coates 6 G 6 A, Hill 2 G 7 A, Pickard 2 G 7 A — 0.35–0.37 G+A/90 is strong for the role. So the rating is pricing the rest of the job: Coates Marking 7.2 / Tackling 8.0 / Positioning 8.8, Hill Crossing 8.8 and Finishing 0.2. **This is one role, mismeasured in both directions, not four disappointing players.** It is also the most fixable thing on the list, and the D4 gap says full-back Tackling moves +0.1 — the division barely upgrades wing-back defending, so this does not get worse next season. What bites in D4 is striker finishing (+1.1) and centre-back defending (+0.6 to +0.9).

**Allen (−8).** Fit 8th, rating 16th, but 9 goals in 1,503 minutes — 0.60 G+A/90, third-best in the squad. His attributes are adequate (Pace 13.8, Acceleration 12.4, Finishing 12.2) and his per-90 output is good; the rating is a 36-appearance substitute's. The real weaknesses are role-shape ones: Strength 4.4, Heading 3.4, Off the ball 6.6, Anticipation 7.6 — he scores in behind, not off the shoulder. Add R consistency and a possibly-real injury flag and the honest read is "productive, unproven, narrowly useful", not "underperformer".

**Calveley (−5).** Lowest rating among outfielders with real minutes (6.74, 3,798 of them), yet his two standout attributes are the two the DM vector weights least: **Tackling 12.6 and Work rate 13.0, both the best in the squad**, weighted 5.9 and 8.4. And Shehu, the other DM, rates 6.75. **Two players in the same slot both at the bottom is a slot problem before it is a player problem** — 0.02 G+A/90 is what a screening midfielder's rating looks like in a 4-2-4 that funnels everything to the front four. One thing argues against calling it a form issue: the only **G** big-matches flag in the squad is his.

## The one structural finding worth carrying forward

Role fit here behaves like a **pace-and-jumping index**. It undervalues the strikers who scored 51 goals between them and the defenders who kept 17 clean sheets, and it overvalues four wing-backs whose defensive attributes are the weakest part of their profiles. That is the same conclusion as the FM-Arena episode, now with our own squad as the evidence: **use the role vector to compare profiles shape-to-shape, never as a verdict on a season.**

## Do the low attributes in the best performers stay red flags in D4?

- **Savage — JR 4.4, Marking 2.4, Positioning 3.0, Heading 6.2.** Not red flags for his job, but they permanently cap how he can be used: no back-to-goal, no defensive set pieces, no physical press on a centre-back. The D4 risk is not these numbers, it is the *ordinary* ones — Pace 12.6 / Acceleration 12.0 will be at or below the D4 average, and movement was the whole edge.
- **Walker — Concentration 1.8.** The only one of his numbers that is a genuine flag, and it is not about job fit. A 21-year-old with Concentration 1.8 in a faster division gives away position cheaply; he is also R consistency. Watch it, don't act on it.
- **Beals — Work rate 6.8 (−5.4 vs the D4 centre-back average).** Real, and the most consequential of the set. The answer is tactical — do not ask him to defend high — not a transfer.
- **Francis — Strength 1.2.** D4 punishes it harder than D5 did. Whether it matters depends on whether he still gets the ball in behind.
- **Calveley — Acceleration 8.8, Pace 8.8.** The DM vector still wants pace and D4 asks for more, not less. DM is not a recruitment target, so this is a constraint to design around.

## What the flags did to the picture

**Consistency does not track quality in this squad.** The R-consistency group — Heath, Whitehall, Richards, Savage, Pickard, Allen — averaged **7.06**; the G-consistency group — Menayese, Coates, Hill, Francis, Anderson, Shehu — averaged **6.89**. The flags track *position*, not level: R is your front line plus the keeper, G is your defensive block. That is a variance story. Our best players are the volatile ones, which costs nothing visible in a 106-point season and would cost something in a division where six wins become six draws.

**Big matches barely exists as a discriminator:** three R (Menayese, Coates, Howells), one G (Calveley), fifteen unstated = average. So the flags do **not** explain the 1.40–1.55 ppg against the top ten — the sample is too small to carry that. What they do give is one forward-looking item: **Menayese**, 29 and heading into D4 at 30 with an R big-matches flag, is the one regular whose flag is an argument for planned rotation rather than an automatic shirt. Coates and Howells both carry R as well, and both are squad depth.
