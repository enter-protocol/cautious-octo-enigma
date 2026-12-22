# Our tactic — "Aggressive Belgian Gegenpress 4-2-4" (custom, FM26.3)

Stored 27/04/2027, **promoted 05/07/2027 to the SOLE tactic reference** — `SYSTEM-MESSAGE.txt` §4 was deleted and everything in it that was not already here was ported in (the four items marked *ported 05/07/2027*). `lookup.py --map` points here for anything tactical.

**Provenance:** built by the user, tuned by trial and error. Polished over 2 seasons at **Sampdoria**: won Serie B season 1; season 2 finished **6th in Serie A** plus a Coppa Italia run.

*(ported 05/07/2027)* **The Sampdoria benchmark for the front pair: Nteka, Strength 15, 18 Serie A goals at CFD, paired with a fast CHF on 27.** It is a worked example of the split — a strong holder plus a runner — **not a set of standards.** Do not turn those numbers into bars. Designed to overwhelm with numbers in the attacking phase; accepts semi-open counter-wingplay risk.

**Results in this save:** D6 champion 2025/26 (103 pts), D5 champion 2026/27 (106 pts), plus the U18 validation below.

**⚑ THE TRACK RECORD IS THE STRONGEST EVIDENCE IN THE FILE, AND IT IS FIVE SEASONS LONG (user, 25/10/2027): two seasons at Sampdoria (Serie B title, then 6th in Serie A), then 2025/26 D6, 2026/27 D5, 2027/28 D4 — this is the fifth season on the tactic and the third at Spennymoor.** Three different squads across two clubs, three titles, **103 and 106 points** in the last two. **Consequence for how it is assessed: a system with this record is validated, so a single-season metric that says the squad is weak does not overturn it — the metric is measuring something the system doesn't need.** Do not re-open the tactic on attribute grounds.

---

## 1. Shapes

**IN POSSESSION (4-2-4)**
```
---CFD------CHF------
-IF-------------IF---
---------------------
---------MPM---------
WB-----DM------WB----
------CB---CB---------
--------GK------------
```
Centre Forward (CFD) · Channel Forward (CHF) · Inside Forward ×2 · Midfield Playmaker (MPM, MC) · Wing-Back ×2 · plain Defensive Midfielder · CB ×2 · GK

**OUT OF POSSESSION**
```
---------CFD---------
----------AM----------
----------------------
--WMF-------------WMF---
--------DDM--DM-------
--FB----CB---CCB----FB---
--------GK------------
```
- **CHF stays high** → occupies the OOP CFD slot as a plain CF.
- **CFD drops** → plain AM.
- **Both IFs drop a line** → plain Wide Midfielders.
- **MPM drops** to the DM line → plain DM.
- **IP DM becomes DDM** (Dropping DM).
- **WBs drop** → plain FB.
- **Faster CB becomes CCB** (Covering/Cover CB). *(Corrected 27/04/2027 — the note said "better", which was the wrong word. The cover job is a speed job, so the quicker of the two drops back; he is also the more expensive of the pair.)*

---

## 2. Team instructions

**Mentality: Positive**

| IP (18) | Setting |
|---|---|
| Attacking transition | Counter-Attack |
| Build-up strategy | Play Through Press |
| Creative freedom | Balanced |
| Crossing style | **Balanced** (was Low in Sampdoria and early 26/27; reverted ~24/11/2026 on an xG drop) |

*(ported 05/07/2027)* **STANDING TRIGGER — revisit Crossing Style to Balanced-first the moment we sign an above-the-pack aerial CFD.** Balanced is proven for us, not merely a default; Low was chosen only because Savage (Heading 6 / JR 5) gave us no aerial target at all. Note the contradiction this replaces: §4 said the trigger was "closed as history" in one paragraph and "standing" in the next. **It is standing.**

*(ported 05/07/2027)* **Attribution caution on that xG drop:** it predates the crossing revert and coincides with the Shoot Less PIs and an 8-match October. **Do not attribute it to Low crosses alone** — the PI change is the likelier mechanical cause and the two are confounded.
| Dribbling | Encourage |
| GK distribution | Centre-Backs |
| GK distribution speed | Balanced (was Distribute Quickly at Samp) |
| Goal kicks | Short |
| Pass reception | **Pass Into Space** (sometimes → Standard when we can't score) |
| Passing directness | More Direct |
| Patience | Standard |
| Play for set pieces | Keep Ball in Play |
| Progress through | Balanced |
| Shots from distance | Discourage |
| Supporting runs | Balanced / Balanced |
| Tempo | Higher |
| Time wasting | Less Often |
| Width | **Narrower** (was Standard in Serie A; restored for this save) |

| OOP (8) | Setting |
|---|---|
| Cross engagement | Balanced |
| Defensive line | **Lower** |
| Defensive line behaviour | Balanced (was Step Up More in Serie B) |
| Defensive transition | Counter-Press |
| Line of engagement | **High Press** |
| Pressing trap | Balanced |
| Short GK distribution | Yes |
| Trigger press | **Much More Often** |
| Tackling | Get Stuck In |

**Coherence check against the Data Hub (01/03/2027):** possession won 108.9/game and final-third passes against 59.5 (well below) is exactly what Lower line + High engagement should produce — disruption, not a high block. xG against 0.9. Do not "fix" the line.

---

## 3. Player instructions

`[L]` = locked by the role. Unlisted = standard/balanced.

- **GK:** passing risk — take fewer; passing strategy — shorter.
- **Both WBs:** attacking width — **Sit Narrower**; forward runs — **[L] Get Further Forward**; shooting — Less; cross from — **Byline**; tackling — Harder.
- **Both CBs:** dribble less; forward runs — **[L] Make Fewer**; shooting — Less; passing risk — take fewer; passing strategy — shorter; tackling — Harder.
- **CCB:** additionally trigger press — **[L] Less Often**.
- **DM:** dribble less **[L]**; make fewer runs **[L]**; passing risk — take fewer; passing strategy — shorter; trigger press — More Often; tackle harder.
- **MPM:** shooting — Less; passing — **[L] Take More Risks**; trigger press — More Often; tackle harder.
- **Both IFs:** attacking width — **Stay Wider**; forward runs — **[L] Make More Runs**; trigger press — More Often; tackle harder. *(No "dribble more / take more risks" — that was the 17-dribbling, 18-flair Sampdoria right winger. Our attackers can't carry it.)*
- **CHF:** attacking width — **Move Into Channels**; forward runs — Make More Runs; trigger press — More Often; tackle harder.
- **CFD:** trigger press — More Often; tackle harder.

**Changes since 24/11/2026 (still in force):**
- Both IF slots: **Shoot Less** — remove when a 10+ Finishing winger arrives or it visibly suppresses goals.
- **Richards: Dribble More** (Dribbling 12.2).

---

## 4. External validation — the U18s (noted 13/12/2026)

The U18s run the **same formation and PIs**, with a bottom-tier D6 youth squad, and finished **#1 in the NLFA North East: 27W-1D-2L, 101 GF / 25 GA.**

**Why it matters:** a controlled test nobody had to set up. Same instructions, materially worse players, still dominant — so the shape and PI set work *with* the engine. If the PIs were fighting the engine, a weak squad would collapse; instead it scored five a game. The PIs also independently match the most-repeated combos in the community's top-rated tactics (WB: Sit Narrower + Cross Byline + Shoot Less + Tackle Harder; IF: Stay Wider + Tackle Harder).

**Corollary:** when results wobble, suspect squad quality, sharpness, morale or the specific opponent before suspecting the tactic. It has now been validated on two very different squads at two levels.

---

## 5. Known open questions

- Whether the OOP two-striker experiment has replaced the default shape above — confirm on the current in-game screen.
- Wings: the WBs are asked to cross from the byline into a CFD who has **Heading 6.2 / Jumping Reach 4.4** (Savage), while the aerial targets are the CBs. Team cross completion 13.3%. Untested whether Balanced is optimal for this personnel rather than a compromise.
- Fouls made 11.6/game (above league average) with only a slightly-above tackle success rate. Get Stuck In plus tackle-harder on WB/CB/DM is the obvious source. Not yet acted on.

---

## 6. What each role is actually for *(ported 05/07/2027 from the deleted §4)*

**Two different strikers, and they are not interchangeable.** The **CFD occupies the central lane, wins duels and finishes.** The **CHF attacks channels and runs in behind, and presses.** Never assess a CFD against channel-running demands, or a CHF against hold-up demands.

**The IFs create and disrupt more than they score** — the user's own Sampdoria observation was roughly **70/30 assists to goals.** So assess creativity, movement, delivery, work rate and pace; **finishing is a bonus, not the brief.**

**The MPM recycles and sets the tempo.** The wing-backs supply the only width in the shape. The aggressive press and counter-press require squad fit — a slow squad cannot run this.

## 7. Lessons from the changes *(ported 05/07/2027 from the deleted §4)*

- **Sampdoria's target forward lost his physical edge at the higher level**, and the locked hold-up behaviour slowed counter-attacks; switching to a plain CF fixed it. A reminder that a locked role instruction is a cost as well as a function.
- **A plain CB replaced the ball-playing CB** on poor passing/vision, and a plain OOP full-back replaced the pressing FB.
- **The CB pair is one plain CB + one covering CB. The plain one is the former Stopping CB (SCB); a switch back to SCB is possible in future.** If SCB returns it **locks TWO instructions** (Trigger Press More Often + Make Fewer Runs), and a stepping CB behind a **Lower** defensive line is a **coherence question, not a formality.**
- **A screening CB was replaced by the plain CB for a reported +0.2 rating over 20 games** — attribution uncertain.
- **Do not assume any of these settings or their evidence carry unchanged to another division.**

---

**Dated note (manager, 02/09/2028):** in-season trial of **Ball-Playing Centre-Back on Pinnington's slot** — not a validated-instruction change; plain CB remains the standing instruction. Prior BCB was replaced on poor passing/vision (§6). Verdict needs a match sample; the trial and its verdict are the manager's to run. Do not generalise to Lucky's slot or the OOP cover role.
