# D3 benchmarks — EFL League One (tier 3), FM26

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


Permanent reference; `2027-28/d4_benchmarks.md` and `2026-27/d5_benchmarks.md` remain historical measurements. This is a directional comparison, not a recruitment floor or the actual clubs in our 2028/29 save.

**Source and scope:** User-supplied FMInside FM26 League One position averages. Position groups follow the selected club Best XIs; DM uses the selected 4-3-3 defensive midfielders. `n` is the number of players. AM L/R and DR/DL pool both sides. Full-backs are a proxy, not a wing-back-specific sample. The user manually rechecked and confirmed the new MC and DM fields and selection; these replace the earlier provisional rows. Exact FM26 database version is not established. Individual profiles and Best XI pages sometimes show different clubs; this is a source metadata discrepancy, not proof of current affiliation.

**Method:** Each FMInside 1–99 rating divided by 5, then averaged; rounded to two decimals. The precise conversion to in-game values has not been independently verified. Raw input CSVs mentioned in the supplied file were not attached, so calculations cannot independently be reconstructed. D4 was FMInside database 26.2.0; D5 was a separate in-save sweep. Different database versions, seasons, samples and tools limit direct comparisons.

## D3 attribute averages

Same attribute order and abbreviations as the D4 table, with Stamina and Crossing appended. `-` = not supplied, not zero.

```
Role      n   Acc   Pac   Str   Agi   Fin   Dri   Hea   Tec   Ant   Con   OtB   Wrk   Pas   Dec   Vis    FT   Jum   Bra   Pos   Mar   Tac   Sta   Cro
ST       24 11.71 11.71 13.21 11.50 12.58 10.42 12.00 11.33     -     - 12.75 14.04 10.29 10.83     - 11.54     -     -     -     -     -     -     -
AM L/R   48 13.46 13.10  9.73 12.94 10.23 12.69  7.46 11.88 10.06 10.06 11.06 11.71 10.35  9.35     - 11.23     -     -     -     -     -     -     -
AMC      24 11.54 11.58 10.12 12.58 10.92 11.88  8.79 12.54     -     - 12.38 13.46 12.42 10.88     - 12.29     -     -     -     -     -     -     -
MC       48 11.48 11.17 10.58 12.00  9.88 10.73  8.73 12.46 11.77     - 11.35 13.52 12.56 11.21 11.81 11.90     -     -     -     -     - 13.10     -
DM       24 11.17 11.21 11.71 11.29  8.67 10.75  9.67 12.33 12.12     - 11.04 14.00 12.54 11.88     - 12.17 10.04 12.71 11.46 10.04 12.38 13.50     -
DC       48 10.38 11.08 13.79  9.75  6.33  8.00 13.54 10.25 11.79     -  8.75 12.98 10.62 11.00     - 10.27 14.08 13.62 12.42 12.42 12.85     -     -
DR/DL    48 12.58 12.63 10.96 11.52  6.83 10.77  9.98 10.81     -     - 10.67 13.60 10.77 10.48     - 10.42     - 11.75 11.04 10.79 11.88 12.79 10.83
GK       24     -     -     - 12.96     -     -     -     -     -     -     -     -     -     -     -     - 14.33     -     -     -     -     -     -

GK extras (n=24): Aerial Reach 13.46; Handling 12.08; Reflexes 13.54; One on Ones 12.58; Command of Area 11.42; Communication 11.29
```

**Legend:** Acc acceleration; Pac pace; Str strength; Agi agility; Fin finishing; Dri dribbling; Hea heading; Tec technique; Ant anticipation; Con composure; OtB off the ball; Wrk work rate; Pas passing; Dec decisions; Vis vision; FT first touch; Jum jumping reach; Bra bravery; Pos positioning; Mar marking; Tac tackling; Sta stamina; Cro crossing.

## Known missing fields

- GK Height is absent, as in the prior source at the user's direction. Full-back Crossing 10.83, Stamina 12.79 and centre-back Anticipation 11.79 were supplied separately by the user after the main table.
- No values should be inferred from missing cells. Full-back crossing and off-the-ball averages are only proxies for wing-backs.

## Provenance notes

- Previous MC and DM estimates are superseded, not combined with the new values. The earlier file described the default 4-2-3-1 CB and FB selections and profile-label mapping; discrepancies included Alex Mitchell's linked profile showing Charlton rather than Plymouth, and several full-back and goalkeeper profiles showing clubs different from their Best XI pages. Those identities were retained in the earlier audit where the linked player and position matched.
- The previous audit described 48 CBs and 48 full-backs and 24 goalkeepers, and recorded that the user confirmed the CB label order from Ryan Sweeney's profile. Its 19 Dec 2026 audit date was an external audit date, not an in-game date. Input CSVs referenced by either upload are not present in the workspace.
- Sources: https://fminside.net/competitions/7-fm-26/13-efl-league-one ; https://fminside.net/guides/positional-guides/28-player-attributes
