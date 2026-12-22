# 2028/29 roster audit and correction log

## Scope and method

Roster picture last reported 01/09/2028; export 29/04/2028; not a claim that every profile is current after those dates. Cleanup performed after manager approval. Current player profiles, flags, contracts and roles: `2028-29-roster.md`; youth development: `youth.md`; recruitment and wage-plan history: `2028-29/2028-2029-window.md`; club finances: `club.md`. Earlier roster material was moved intact to `archive/2028-29-roster-superseded-notes.md`, clearly historical and searchable. No historical facts intentionally deleted. Search all relevant sources before describing information as missing; date the reading and distinguish an older known value from an unknown one.

The 26-player current register was checked against the roster's historical appendix, the 30/04 flag/PA register, the April export, youth, and recruitment cards as applicable. All 515 retained-player attribute cells (36 each for 14 players plus 11 GK attributes for Heath) were programmatically compared with the April export: zero discrepancies. Retained-player exported wages and dates were compared with the export; Dudley and Weatherson have later contract updates, and Inglethorpe's manager-reported wage supersedes the export conversion. New arrivals now have full 01/09/2028 exports on file; retained players remain on the 29/04/2028 export. No claim of verification beyond those.

## Corrections and source precedence

- **Weatherson:** 29/07/2028 reading (Media-friendly) supersedes the older Evasive and Unflappable reading; actual change date unknown; manager disappointed. Latest personality: Fairly Professional (29/04/2028); earlier Spirited. Older hidden-trait clues are not automatically current.
- **Quashie, Shofowoke, Austin:** injury flag absent = `-`, not unknown (manager-reconfirmed rule). Big Matches unobservable under 22 at the reported date.
- **Whitehall and Francis:** restored red and green Consistency respectively from the 30/04 manager register. Whitehall's 21/05 check supersedes his earlier PA/Big Matches reading.
- **Masterson:** future renewal negotiated but not confirmed signed; no present budget change assumed. Youth wording formerly said both negotiated and no renewal agreed: revised to distinguish proposed terms from a signed deal. Protect EUR 5k/month without confusing total future cost with incremental cost.
- **Heath and Hamilton:** the roster does not assume a new goalkeeper signed or that Heath is the confirmed starter; Hamilton is the reported CFD starter. Pugliese is ineligible for ESC, loaned out, and does not occupy a slot.
- **Historical roster appendix:** earlier vacancy searches and provisional wing selections were moved to an explicitly historical archive. Current confirmed wing order remains in the live roster, subject to performance.
- **Source navigation:** `lookup.py --map` now points to the archive and this log. Lookup searches both by default, warns when results or long lines are truncated, and retains the historical tier label.

## Profile verification by group

```text
Group / players                                    Sources and qualifications
----------------------------------------------------------------------------------------------------
Heath, Evans, Annesley, Dudley, Best                Export; 30/04 flag and PA register; 2027 media reads
Harrison, Grey, Whitehall, Francis                  Export; 30/04 register; Whitehall later 21/05 check
Inglethorpe, Hamilton, Warhurst                    Export; 30/04 register; later contract/loan reports
Masterson, Weatherson                              Export and youth; later youth/loan/profile updates
Lucky, Pinnington, Manga                           01/09/2028 exports on file
Galvin, Kennealey, Gabriel, Kabia, Whitaker        01/09/2028 exports on file
Pugliese, Quashie, Shofowoke, Austin               01/09/2028 exports; Pugliese deliberately omitted
```

Personality, media and PA fields in the current register retain the latest readings found in those sources. An unknown entry means not located in these records, not proof the manager never supplied it. Stars and labels are contextual staff estimates; scouting ranges do not become definitive PA. Squad-wide DoF-refreshed stars/labels pending the new appointment.

## Open items — not requests to repeat known data

- **Attributes:** new players have full 01/09/2028 exports on file; retained players remain on the 29/04/2028 export (not a current reading). A dash is unknown, not zero.
- **Profile records:** manager supplied the missing new-player personality/media and confirmed Media-friendly for Heath, Dudley, Whitehall, Francis and Masterson; see the current roster. Historical readings for other retained players need not be repeated simply because they are old. No squad-report PA label was located for the new arrivals; some pre-signing scout ranges are recorded. Weatherson's level label was expected at 18.
- **Dates/flags:** Pinnington's Big Matches become checkable on 21/02/2029; Quashie's were checkable from 11/09/2028. Other under-22 Big Matches are unknown, not absent. Gabriel's age was an estimate, so his visibility is conditional. No further injury recheck requested merely to reconfirm omitted flags.
- **Contracts:** Dudley expiry confirmed 30/06/2029. Galvin budget cost EUR 8,500/month; Whitaker EUR 13,000/month per manager-directed assumption (exact not recoverable; not to be requested again). Loan-in ends per manager: Quashie end of January window; the other four end 30/06/2029; no non-wage clauses on Quashie. Loan-in export lines are void for our books. Pugliese option holder unknown. Base wages, budget costs and loan contributions are separate; export figures never overwrite budget costs.
- **Masterson:** confirmation of future renewal and exact dates, current vs future budget effects. **Inglethorpe:** actual current post-promotion wage and morale/request resolution. **Harrison:** recovery date remains estimated. **Current finances:** latest screen reported 0 transfer, 12k/month wage room, and 31.3k scouting; exact in-game date not supplied. Do not calculate actual current room from older estimates.
- **Historical ambiguity:** older 2027/28 notes call Weatherson's April Finishing 5.4; the 29/04/2028 export and youth card show 5.2. These could refer to different snapshots; keep each dated and do not treat the older prose as the April 2028 measurement.

## Latest budget screen (manager report, date not supplied)

Transfer 0; wage room EUR 12k/month; scouting EUR 31.3k; transfer funds moved to scouting. This is later than the historical EUR 49.5k wage-room estimate; no retroactive date inferred.

## Ongoing protocol

For a correction, update the relevant current authority; keep the historical reading dated; one line of reason at most. Before asking for a fact, search the archive, youth, window and club files; state whether a value is missing or merely not recently refreshed. Conversation logs stay out of these files; rules live in `SYSTEM-MESSAGE.txt`, current facts in `2028-29-roster.md`, reasons one line.
