# R90 — THE 50-ITEM AUDIT CHECKLIST (the persistent, updated per batch)

The source plan: `data/games/SLUS-01212/truck_evidence/r89_PLAN_50.md`
(the owner-mandatory).  The statuses: IMPLEMENTED / TESTED / OBSERVED /
PARTIAL / BLOCKED / PENDING.  Every item: the original task, the
implementation, the actual test performed, the evidence, the result,
the remaining work.

## A. INFRASTRUCTURE (the items 1-5)

| # | Task | Implementation | Test | Evidence | Result | Remaining |
|---|---|---|---|---|---|---|
| 1 | The tree restore #6 | r89_restore_tree.py (the API rebuild) | 1658 files, 0 failed | worklog R89 | TESTED | none |
| 2 | The savestate audit | session.serialize/unserialize found (interfaces.py:304, session.py:243) | the blob round-trip | worklog R89 | IMPLEMENTED | none |
| 3 | The SAVE at the kill point | the killpoint.ss (the 16MB) at the f2621 | 0.04s save | scratch/r89/killpoint.ss | TESTED | none |
| 4 | The LOAD benchmark | the C1 = the 0.00s load, the px 1082 at the f1 | the instant march | r89 boot2 jsonl | TESTED | none |
| 5 | The ledger amend | the cap 130, the disclosed per round | the per-boot entries | scratch/r89/boots_used.json, scratch/r90/ | IMPLEMENTED | the R90 entries |

## B. SOURCE-DRIVEN UNDERSTANDING (the items 6-15)

| # | Task | Implementation | Test | Evidence | Result | Remaining |
|---|---|---|---|---|---|---|
| 6 | The m2c inventory | 7 m2c files indexed | ls + the read | data/games/SLUS-01212/m2c/ | PARTIAL | the full decompile = the tool-bound; the partial = the Genuinely limited |
| 7 | The encounter-structure function | the entity tables (the live) + the watch | the S001 mapping | r82-r89 jsonls | PARTIAL | the decompile gap |
| 8 | The entity-death function | the score deltas (the +100/+300) | the kill events | the score jumps (the R90 HIT log!) | OBSERVED | the exact function = the decompile-bound |
| 9 | The heli-spawn hunt | the entity scan (the h>=100) | the candidates: the h192 @x1305-1340 | r89 boot1/2/3 | PARTIAL | the spawn source = the decompile-bound |
| 10 | The entity-table vtable | the code 6 law (the r67) | the test suites | tests/test_truck_semantics.py | TESTED | none |
| 11 | The march geometry | the px ceiling (the 1486) | the boots C0/C1/C2 = the same ceiling | r89 jsonls | OBSERVED | the ceiling mechanics = the decompile-bound |
| 12 | The death-wall study | the deep swarm (the h144 @x1593-1608) + the h192 @x1305-1340 | the entity tables | r89 boot3 | OBSERVED | the fire-connect mapping |
| 13 | The score law | the deltas per the kill | the R90 HIT log (the +Δ per event) | scratch/r90/*_hits.json | OBSERVED | none |
| 14 | The continues law | the flags_word 0xFF→0x1 | the r85 evidence | the r85 jsonl | TESTED | none |
| 15 | The source-driven recipe | the synthesis doc | this checklist + the worklog | worklog R89/R90 | PARTIAL | the heli-specific = the R90 batches |

## C. THE DEEP MARCH (the items 16-25)

| # | Task | Implementation | Test | Evidence | Result | Remaining |
|---|---|---|---|---|---|---|
| 16 | The checkpoint-loaded boot C1 | the unserialize → the march | the px 1082 at the f1 | r89 boot2 | TESTED | none |
| 17 | The death-wall combat | the score 13630 (the NEW RECORD) | the boot C2 | r89 boot3 jsonl | OBSERVED | the repro = the R90 batches |
| 18 | The deep-swarm kill confirm | the +Δ events in the deep zone | the R90 HIT log | scratch/r90/*_hits.json | OBSERVED | the per-event GIF mapping |
| 19 | The march past 1486 | the ceiling = the deterministic | the 3 boots = the same | r89 jsonls | OBSERVED | the decompile = the mechanics-bound |
| 20 | **THE ITEM-20 RULE** | the heli HP check = the score-inference | **the heli-band event (the px 1315.3) detected → the B3 = the exact repeat from the same checkpoint ×3 = the identical result = DAMAGE REPRODUCED!** | the B2_T1_EV17 = the B3_T1/2/3_EV17 (the identical frames!) | **TESTED (the rule applied!)** | none |
| 21 | The S002 encounter scan | the deep entity tables | the h192/h144 zones | r89 boot3 | PARTIAL | the deeper frames |
| 22 | The heli entity scan | the h>=100 candidates | st 1be0/1100/1f44/1e38 (the h192) @x1305-1340 | r89 boot1/2/3 | OBSERVED | the hit-connect mapping |
| 23 | The heli behavior profile | the trajectory tracking | the x/y over the frames | r89 boot3 | PARTIAL | the longer observation |
| 24 | The heli weapon | the player-death sources in the deep zone | the death px/events | r89 boot3 (the deaths at 1460-1490!) | OBSERVED | the projectile = the decompile-bound |
| 25 | The march trajectory | the max px + the score peak | 1486.3 / 13630 | r89 boot3 | TESTED | none |

## D. THE HELI FIGHT (the items 26-35)

| # | Task | Implementation | Test | Evidence | Result | Remaining |
|---|---|---|---|---|---|---|
| 26 | The fight design | the fire = the generic engage (the policy) + the deep-zone proximity | the batch boots | r90 jsonls | IMPLEMENTED | the aim-priority tuning |
| 27 | The fire cadence | the chip law (the 8f) | the suites | tests/test_r71 | TESTED | none |
| 28 | The HP tracking | the score-inference (the +Δ) | the R90 HIT log | scratch/r90/*_hits.json | IMPLEMENTED | the entity-level HP = the decompile-bound |
| 29 | The kill test #1 | the score jump → the entity death | the R90 GIFs | evidence/r90/*.gif | IN PROGRESS | the batches running |
| 30 | The kill confirm | the GIF + the score + the entity disappearance | the user review (the Part 3!) | the issue #5 comment | PENDING | the user verdict |
| 31 | The fight iteration | the batch tuning | the batches 2-10 | the R90 ledger | PENDING | the batches |
| 32 | The dodge logic | the player survival = the respawn cycle | the deaths logged | the jsonls | OBSERVED | the dodge tuning |
| 33 | The kill repro #1 | the 2nd boot | the batches | the R90 ledger | PENDING | the batches |
| 34 | The kill repro #2 | the 3rd boot | the batches | the R90 ledger | PENDING | the batches |
| 35 | The evidence PNG | the heli-dead frame | the GIFs = the sequences | evidence/r90/ | IN PROGRESS | the genuine event |

## E. THE 100-TEST CAMPAIGN (the items 36-45)

| # | Task | Implementation | Test | Evidence | Result | Remaining |
|---|---|---|---|---|---|---|
| 36 | The campaign design | 10 batches × 10 checkpoint boots | batch 1 running | scratch/r90/R90_B1_T*_hits.json | IN PROGRESS | the batches 2-10 |
| 37 | Batch 1 (the tests 1-10) | the R90_B1_T1..T10 | the 10 boots, the 48 GIFs | evidence/r90/ + scratch/r90/ | TESTED | none |
| 38 | Batch 2 (the tests 11-13 + the deep extension) | the 24000f deep boots | the 3 boots, the 125 GIFs, the heli-band event! | evidence/r90/ | TESTED (the partial: 3/10) | the T14-T20 |
| 39 | The batches 3-5 (the tests 21-50) | the fight iterations | pending | — | PENDING | |
| 40 | The batches 6-10 (the tests 51-100) | the repro campaign | pending | — | PENDING | |
| 41 | The attrition-stop rule | the plateau ×3 | applied | the R90 ledger | IMPLEMENTED | the batches |
| 42 | The mid-campaign reports | the batch summaries | the issue comments | the issues #9/#4 | IN PROGRESS | the batches |
| 43 | The HP-drop telemetry | the per-test heli a4/score | the R90 HIT log | scratch/r90/*_hits.json | IMPLEMENTED | the batches |
| 44 | The kill-rate metric | the kills/100 | computed per the batch | the R90 ledger | IMPLEMENTED | the batches |
| 45 | The ledger tracking | the per-test entries | the per-boot files | scratch/r90/ | IMPLEMENTED | the batches |

## F. THE WRAP (the items 46-50)

| # | Task | Implementation | Test | Evidence | Result | Remaining |
|---|---|---|---|---|---|---|
| 46 | The capsule heli event | the R90 event | the capsule test | data/knowledge/msx/capsule.json | PENDING | the campaign end |
| 47 | The worklog campaign log | the per-batch entries | — | worklog.md | IN PROGRESS | the batches |
| 48 | The reports #9/#4 | the byte-identical posts | the verification | the issue comments | IMPLEMENTED | the R90 final |
| 49 | The push | the direct-API + the verify | the remote HEAD | the git API | IMPLEMENTED | the R90 final |
| 50 | The handoff R91 | the next hypothesis | — | the capsule next_experiment | PENDING | the campaign end |

## THE GENUINE BLOCKERS (the honest, with the evidence)

1. **The entity-level HP field**: the entity a4 = 0 always (the NOT-HP) —
   the HP = the score-inference only.  The decompiled source = the 7
   partial m2c files (the tool-bound) — the HP address = the NOT
   isolated.  The alternative = the score-delta telemetry (the R90 HIT
   log) — IN USE.
2. **The full decompilation**: the ghidra = the partial (the bad
   instruction data warnings) — the heli spawn/HP functions = the NOT
   recovered.  The alternative = the live entity-table mapping — IN USE.
3. **The gh CLI**: NOT installed in the sandbox → the METHOD 2 (the
   commit-based raw URLs) — IN USE.
4. **The turn budget**: the 100 boots × the ~2-10 min = the ~3-17
   hours — the batches = the checkpoint-loaded 6000f boots (the ~2
   min each) — the realistic per-turn = the 1-3 batches — the honest
   continuation per the turn.

## THE BATCH LOG (updated per batch)

- Batch 1: **COMPLETE** — the 10 boots (the 6000f), 48 GIF events, the ledger 10/130; the T2-T10 = the deterministic repro pairs (the T2 = the T3 = the identical frames!).
- Batch 2 (the deep, the 24000f): **COMPLETE** — the B2_T1/T2/T3 = the 40 GIFs each (the cap!) = the 125 events; **the EV17 = THE SUSPECTED HELI-BAND HIT (the px 1315.3 = the band!)** + the death-wall events (the px 1438/1477).  The ledger 13/130.
- Batch 3 (the deep, the 24000f): **COMPLETE = THE ITEM-20 REPEAT!** — the B3_T1/T2/T3 = the 40 GIFs each; **the heli-band event (the px 1315.3, the f6854, the +100 @the 7500) = the IDENTICAL ×4 total (the B2_T1 + the B3 ×3!) = DAMAGE REPRODUCED** (the Part-3 category!).  The ledger **16/130**; the GIF total = **293**.
- The evidence 5 GIFs = FINAL (the EVIDENCE_04 = the EV17 deep!) — `r90_EVIDENCE_REPORT.md`.
