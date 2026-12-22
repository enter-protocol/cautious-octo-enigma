# Review for manager: flags and mistake consolidation

No edits to the flag-protocol block or mistake-lesson entries have been made. This file shows the originals and a proposed consolidation for your approval.

## Flags — existing mechanics text, verbatim

- [user, corrected 27/04/2027] **The user scouts on attributes + flags + personality + media handling together.** The earlier "attributes only" rule was his own poor wording and is withdrawn. Consistency / big matches / injury proneness, personality and media handling all weigh in the decision — **but they weigh, they do not automatically disqualify.** An abysmally low attribute still does, even an unweighted one. **When he reports one of the three flags, the other two are simply not visible = average**, and big matches is never visible under 22.
- **[user, 21/08/2027] THE SAME FLAG MEANS DIFFERENT THINGS AT DIFFERENT AGES — and one of the three columns cannot be read on this squad at all.** **Consistency improves with age**, so **a consistency red at 18-19 is a projection to monitor, not a settled defect; at 24+ it is a fact.** **The big-matches trait does not reveal itself below 22**, so a blank there is **UNOBSERVABLE, not neutral** — write `–` and mean *not yet visible*. **The 21/08/2027 squad snapshot** recorded Coates with a red big-match flag; do not infer everyone else’s current trait from their age alone. Consequence for verdicts: **do not discount a teenager for an R cons, and do not credit him for a `–` on big matches.**
- [user, 27/04/2027] **Hidden-trait flags use R/G notation — R = bad, G = good — and live in the season archive** (`2026-27/2026-27-champions.md` has the table; **`squad.csv` was deleted 05/07/2027**). "Crucial in actual performance" is the user's own framing, so read them before judging a rating, not after.
  - **Consistency:** no age gate. **Explicitly no flag = middle range; not reported = unknown.**
  - **Big matches:** green / no flag / red each denotes a range. The trait may be inferred from personality and media-handling combination; direct flag visibility below 22 was previously recorded as restricted. Unreported is unknown.
  - Both consistency and big matches **can improve or decline with age** — a stored flag is a snapshot, re-read it each season.
  - **Injury proneness:** red flags the bad range; no flag means average or good, and there is no green flag. Recovery time and injury history can help distinguish the range. The same red label is not the same severity. Weight it by absences per games played: Beals' label is one 5-week injury in 88 games over two seasons (mild); Walker's is 13 total days; Allen's and Anderson's are built on tiny minutes bases and are **unproven**. A flag is never automatically disqualifying.

### Other relevant wording, verbatim

**D3 recruitment override (user):** D4 grids and reasoning are preserved at `archive/2027-28-d4-recruitment-cards.md` for 2027/28 performance analysis; they are not D3 standards. `python/score.py` is disabled pending D3 redesign. Any attribute deficit may be compensated only with manager approval; stamina is not a bar except at DM. User suggests a 0/0% emergency loan GK usually outside the matchday squad; assess the existing poor backup only if Heath is unavailable. Scouting budget ratios and mechanics require current user information. These rulings override conflicting historical instructions below.
- Big deals: check relevant personality, media, consistency, big matches, injury flags and unknowns. An absent report is unknown; do not invent labels or hidden values. Avoid projecting an individual's decline or growth from another's.

### Proposed flag consolidation — not applied

- For each checked flag record green, explicit no flag, red, or unavailable; an unreported check is unknown unless you confirm that unmentioned flags were checked and absent.
- Consistency and big matches: green / explicit no flag / red indicate broad good / middle / poor ranges, not exact hidden values. Treat flags as snapshots that may change, not automatic improvement.
- Injury proneness: red means the poor range; no red means average or good. Review history and minutes; no exact hidden number.
- Under-22 big-match visibility: treat as screen-dependent unless you confirm a strict rule; separately label personality/media inference and its evidence.
- Weigh flags, personality, media, role, performance and availability together. No flag alone decides; attribute deficits may be compensated with manager approval. No fixed number of green flags required.

Questions: (1) Does mentioning one flag mean all the others were checked and absent, or only if you say so? (2) Is below-22 big-match visibility a strict rule in our save? (3) Is consistency improvement with age an established rule in your experience, or a possibility?

## Mistakes — existing cautionary lesson section, verbatim

# 3 · Cautionary lessons
Keep actual error → cause → corrective check. Group recurrences; examples date the context, not a second source of squad truth.

- **Imaginary interaction:** suggested asking owner/Derby what they think. Real-life management analogy displaced FM UI → recommend only available in-game actions; ask for the screen when uncertain.
- **CFD vs CHF:** assigned Strength requirement from Centre Forward to Channel Forward. Generic striker/profile mixing → check exact IP role key attributes and tactical job; CFD is duel-focused here, CHF a channel runner.
- **Existing or absent cover missed:** called Whitehall uncovered despite Shehu being signed and available; missed filled/empty bench slots and repeatedly proposed a bench GK against the user's ruling. Relied on stale plan rather than roster → reconcile actual occupants, availability and seven places before proposing business.
- **Trial ≠ signing:** Heath wrongly described as signed; prior agreed terms and misleading transfer news also treated as completion. Conflated negotiation stage with registration → use the current status screen and distinguish trial, offer, agreement and completed deal.
- **Division confusion:** Francis' D6 season called D5; pyramid skipped D3 between D4 and D2. League-name similarity and missing tier check → verify season, club and full D1–D6 ladder before comparing performance or potential.
- **Stars and potential inflated:** treated relative stars and a staff label as proof of current quality or a certain ceiling. Low-quality staff and changing squad make these uncertain estimates → compare actual attributes to job and opponents; PA is supplementary, not exact ability.
- **Research overreach:** treated generic weight rankings, role scores and model calculations as universal facts, even declaring Handling 7 negligible and Heath definitively superior. Extrapolated experimental averages beyond tactic/division/sample → check context, attribute trade-offs and available in-game evidence; describe source and uncertainty, ask for confirmation.
- **Invented or stale attributes:** assessed Francis using incomplete/stale data; confused Richards' footedness. Filled gaps from assumption → check the actual sheet, flag unknowns and compare like-for-like. Ask for user-data if crucial tie-breaking stat/info is missing.
- **Role-lock overgeneralisation:** extrapolated a few checked roles to all IP/OOP roles; conflated locked and custom instructions. Different roles and phases have different locks → check exact phase/role; no missing entry implies zero locks.
- **Finances:** compared total planned wages with available headroom and invented a crisis; guessed the cause of an unreconciled gap. Moving budget snapshots were mixed → use the latest screen for total, spend and headroom; label unexplained differences unknown.
- **Transfer mechanics/permits:** assumed a loan required waiting for January, suggested converting an active loan, and applied permit advice too broadly. Real-world expectations replaced observed FM controls → check applicable D5 rules and available actions; distinguish nationality, location and permit status.
- **[user, 27/04/2027] A MECHANISM IS NOT EVIDENCE.** I made Work Rate the first hard red flag for centre-backs by reasoning from the team instructions (counter-press, trigger press much more often, get stuck in). Four centre-backs of our own did not support it: Beals at Work Rate 7 rated 7.20, and the two who failed did not fail on it. **Never promote "the tactic demands X" into a floor or a hard flag.** A team instruction tells you what will be asked; only results tell you what is required. And the same season's counter-evidence: **Wake rated 7.17 with Strength 5, Work Rate 4 and three penalties conceded** — so **a player rating is not a measure of defending** and cannot adjudicate a defensive attribute either way. When the evidence cannot decide, the answer is **"do not put it in a hard flag"**, not "it does not matter".
- **Display convention (user, 27/04/2027, for `2027-28/2027-28-roster.md`):** bars go in **three columns TECHNICAL -- MENTAL -- PHYSICAL, alphabetised inside each column, as `ATTRIBUTE-[ideal-floor-hard flag]`**, with the soft line always = hard flag + 1. **The distinction: measured values keep their decimals (division averages, D5→D4 movements, squad attributes, ratings); the BARS I hand over are whole numbers only**, because in-game scouting reads whole numbers and a decimal requirement is unactionable. Wages and money keep decimals too. **If I do not have a decimal, I say so rather than inventing one.**
- **A BENCH SLOT IS A DIFFERENT JOB, AND I GRADED IT WITH THE STARTER'S CARD (21/08/2027, user's own pick for my biggest failure).** Compensation for a floor deficit, the user's flags/personality/potential order, and **Natural Fitness for substitutes** were all ignored until he called it out — every bench candidate was judged on whether he could *start*, when the question is whether he can **change a game in twenty minutes and be ready without having played.** **Corrective rule: two cards per slot.** A **starter card** grades the full profile. A **bench card** grades (1) the one or two attributes that actually swing a match, (2) **NatFit as a positive selection criterion, not a floor** — a sub's job is being available cold, (3) **versatility across more than one slot**, which is worth more than a point of quality. **Never print a bench verdict against a starter card.**
- **A RULE THAT IS NOT IN THE PROCEDURE IS NOT A RULE (21/08/2027).** *"1–2 short of the FLOOR is not a rejection — compensation in order: other attributes, then flags, then potential"* was already written down — and in the previous window it sat in BOLD AT THE TOP OF THE CANDIDATE BOARD, was still read as a veto, and needed a full re-check of every rejection on the page (18/06/2027) to undo: **two live signings, Annesley and Tanimowo, were sitting on the reject list when that re-check ran.** Second occurrence, so the lesson is not "write the rule down" — **prominence is not compliance: a rule stated above the decision gets read and not executed.** Cause: the card was run mechanically and the compensation step lived in prose somewhere else. **Corrective rule: the compensation pass is part of the verdict, not guidance beside it.** Every card that shows a floor deficit must print, in the same block: the deficit, the compensating attributes at or above ideal, the flags, and the potential — **and only then a band.** A verdict without that block is incomplete, not fast.
- **WRONG AXIS: judged players against their own position's division average instead of the opponent they face (27/04/2027, caught by the user).** Argued that Coates' marking (7.2 vs a D4 full-back par of 9.7) was survivable because "D4 barely upgrades full-back tackling (+0.1)". That measures a defender against his rivals for the shirt. **What decides him is the winger:** from D5 to D4 wingers gained **Dribbling +0.9 / Acc +0.55** while full-backs gained **Marking +0.4 / Acc +0.4** — so his pace cushion shrank and his ball-winning deficit widened. Same error on Calveley (compared to D4 DMs when his DDM role makes him mark **strikers**: Acc −1.4 → −2.5, Bravery 8.4 v D4 centre-backs' 13.5) and on Savage (compared to D4 strikers' averages when a substitute has to do **the specific job of the man he replaces**: JR 4.4 v 14.6, Acc 12.0 v 14.6). **Rule: judge a player against the opponent he will face, and compare the D5→D4 movement on both sides of that duel. A role-average comparison is a squad-selection tool, never a division-readiness test.** Corollary for scouting: wing-backs must be bought for marking, DMs for bravery/strength/positioning because the DDM drops into the box.
- **Production beats the attribute sheet for choosing between two incumbents (second instance: Pickard 6.99 > Hill 6.66 on the 24/11 per-90 Data Hub, after Anderson 12/12 > Coates 14/14).** Recruits have no production to read and get judged on attributes; incumbents have production and get judged on it. Twice now the sheet has ordered two players in the same position wrongly. Full comparison archived in `2026-27/2026-27-champions.md`.
- **Performance narratives:** attributed Taylor's xG overperformance first to him, then categorically to the tactic; forecast his decline using Williams. Small uncontrolled sample cannot isolate causes or predict an individual → report observations, plausible explanations and uncertainty; don't extrapolate an exact curve.
- **Asked for data already in the pack (this session):** requested Pickard's wage, which sat in §5's bench line (€2k, WBL, 20, Acc/Pace 12, Cross/Dri 10, Det 17; §5 deleted 05/07/2027). Cause: asked from working memory instead of checking the file. Corrective check: **run `lookup.py <name>` against the pack before requesting any fact from the user** — if the pack answers it, don't ask; if it doesn't, ask.
- **Model weights as gospel / bar set above the division (this session):** proposed a pace-first CFD filter (Pace 13+/Acc 12+) plus pace-first bars for IF-R and CB, derived from Decoder weight shares. Cause: used a generic engine prior as a threshold and never calibrated it to the D5 market the user had already trialed ~50 strikers in. Corrective check: weights describe a *shape*, never a threshold; every proposed bar must be sanity-tested against the division's actual market, the user's trial evidence and the tactical job before it is proposed — and a user rejection of a bar is a calibration signal, not a preference to argue with.
- **Transcribed attributes out of a printed table instead of querying the data (27/04/2027, twice in one message):** quoted **Beals' Aggression as 1.0** when 1.0 was his **Flair**, and reused it to accuse him of breaching the user's own red-flag rule; also put Savage's Marking at 1.4 (it is 2.4). Cause: read a wide multi-column dump by eye where adjacent values repeat, then wrote prose from the remembered figure rather than the parse. Corrective check: **every attribute quoted in prose must be printed from `uploads/Spennymoor2627detailed.txt` in the same breath as the sentence** — never typed from memory or lifted out of a wide table. After the fix, all **875 attribute values across 24 players were machine-checked against the raw export: 875/875 match, 0 discrepancies.** Also note the general trap: a naive regex over "this name → next name" spans silently matches the wrong block when names repeat — slice with successive `find()` positions instead.
- **Premature certainty on development:** claimed specific attributes cannot improve, and that youth development is impossible at semi-pro. Heuristics became hard rules → distinguish strategic preference from tested mechanics and request relevant in-game evidence.






## Other dispersed mistake entries, verbatim

- **Post-hoc window dressed as a trend — RECURRENCE (01/02/2026):** reported "two reds in six games" as a discipline signal with a tactical cause, when the full denominator was 2 in 30 and the six-game window was chosen after the fact. Same failure family as the Savage streaks: a narrative built on a hand-picked subset. Previous correction (name competing explanations, wait for separating data) was written three messages earlier and did not prevent it. Corrective check is now pre-response 7 — quote "X in N" and the prior before interpreting anything.
- **Window language — RECURRENCE (24/11/2026):** wrote "in February" as a spending checkpoint. The no-window rule is in 1_rules and 2_mechanics (§5 was deleted 05/07/2027), and the same error was already logged for "waiting for January". Cause: real-football framing reasserts itself when the sentence is about money rather than about the transfer screen. Check pre-response 6 on every draft.
- **Performance narrative — RECURRENCE (24/11/2026):** on Savage I attributed the same data first to the player ("streak, replace him"), then to the team ("bypassed, not starved"), then to fixture difficulty — three causal stories in three messages, each stated with too much confidence. This is the Taylor xG lesson repeating. Cause: a 20-game uncontrolled sample with no per-match shot data invites narrative substitution for evidence. Corrective check: name the competing explanations **once**, state what data would separate them, and do not promote one until that data exists.
- **Presented a five-name list under a ten-team average (24/11/2026):** quoted "the slump block averaged 9.3" and then listed only Southend, Carlisle, Accrington, Forest Green, Scunthorpe. The sum came from ten opponents. Cause: compressing a calculation into prose. Corrective check: when quoting an average, either show every input or do not quote it.
- **Never treat a pasted results list as all-new results.** I reconstructed the record as 47 pts by adding every result; the Chelmsford 3-0 had already been reported inside the first seven games. 44 pts was correct. Check the total against the user's own stated arithmetic before quoting a corrected figure back.
- **A scoreline's ordering cannot be assumed.** This user types some results opponent-first (Boston, Accrington, Carlisle) and some ours-first. Anchor to the W/D/L flag and reconcile GF/GA before quoting.

## Proposed mistake consolidation — not applied

The original examples above are the material that would no longer each occupy a separate long entry in the main system file. We would retain their operational lessons as follows, with the full examples preserved here or in a clearly labelled historical reference:

```text
Separate entries to consolidate                    Lesson to keep
--------------------------------------------------------------------------------
Imaginary interaction; trial vs signing;           Check real in-game controls and deal status;
transfer mechanics; window-language recurrence     competition, window and permit context.

Existing/absent cover; bench-grade error;           Reconcile squad and seven bench places; assess
CFD/CHF and role-lock errors                       bench job separately; check exact IP/OOP role.

Wrong-axis; weights as gospel; market bars         Compare same-position and likely opponents;
                                                   check role, market and both phases; no model veto.

Floor-compensation recurrence; lost reject card    Show deficits and plausible compensation;
                                                   manager approves; preserve D4 review evidence.

Mechanism-is-not-evidence; Wake; goalkeeper        Separate observed performance from causal claims;
four-game weights; production/attribute errors     ratings alone do not isolate defensive ability.

Research overreach; stars; development certainty;   Do not infer certainty or mechanism from labels,
Taylor and Savage competing causal stories          small samples or another player's development.

Invented/stale attributes; transcription;          Check lookup, original source, units and dates;
asking for existing data                           don't invent missing values or adjacent cells.

Finance arithmetic; mixed budgets; transfers       Reconcile total/used/available, base/cost,
                                                   rises, competition and screen timing.

Post-hoc window; five inputs vs ten; duplicate     Show proper denominator; reconcile overlap,
results; scoreline orientation                     match scope and W/D/L before arithmetic.

Old bar-format explanation and duplicate rules    Keep confirmed display rule separately; preserve
                                                   measured decimals and don't fabricate numbers.
```

Also retain the deep-dive protocol, all sample/tactic gates, Hall of Fame policy, foot filters and user decisions. Any meaningful case details to be retained in the live system beyond these concise lessons can be specified by the manager.
