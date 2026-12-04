# R90 — VISUAL HELICOPTER COMBAT EVIDENCE (the evidence descriptions)

The Part-3 discipline: every GIF has the full description; the
categories stay separate; **the user's visual review is mandatory** —
no event is called confirmed merely because the analysis suggests it.

## The capture method (no fabrication)

The GIFs = the REAL emulator output: `env.p.core.frame_rgb()` captured
per frame into a 90-frame ring buffer; on a suspected-hit event (the
game's own score jump = the projectile connect) the buffer flushes to
`evidence/r90/<RUN>_EVnn.gif` (the 320×240, the 10fps).  The frames =
never reconstructed, never retouched.  The original per-run jsonl
telemetry = `data/games/SLUS-01212/truck_evidence/r90/` (the
local-only) + the per-run hit logs `scratch/r90/R90_B*_T*_hits.json`.

## R90_EVIDENCE_01.gif — the first projectile kill

- Run ID: R90_B1_T1 · Checkpoint: killpoint.ss (the f2621 truck-kill
  state; the 0.00s restore) · Frame: 193 · Player px: 485.1
- Helicopter identity: N/A — this event = the ground marcher (the h 64
  soldier row) in the first deep-march corridor; the heli zone is the
  x1305-1340 band (see the EVIDENCE_04 note).
- Projectile coordinates: the fire = the forward-facing bullet stream
  (the policy's generic engage); the bullet = the ~2-3 px sprite
  (the not isolated in the table).
- Before-hit observation: the marcher entity present (the h 64, the
  a4 0), the score 0.
- After-hit observation: the score 0 → 100 (the game's own kill
  scoring), the marcher row gone from the table.
- Score difference: **+100**.
- Category: **CONFIRMED HIT** (the game's own scoring = the connect;
  the user verifies the visual projectile/contact).

## R90_EVIDENCE_02.gif — the double-connect at the truck fight

- Run ID: R90_B1_T1 · Checkpoint: the same · Frame: 1235 · px: 1071.0
- Helicopter identity: N/A — this event = the truck-encounter window
  (the truck = the slot-13 entity; the r87 identity note).
- Before/after: the score 100 → 300 (the +200 = the two +100 connects
  inside the GIF window — the double chip/connect).
- Category: **CONFIRMED HIT** (the chip connect; the r71 chip law).

## R90_EVIDENCE_03.gif — the truck chip sequence

- Run ID: R90_B1_T1 · Checkpoint: the same · Frame: 1591 · px: 1071.0
- Before/after: 700 → 800 (+100).  The T1 run logged 12 events; the
  frames 1411-2613 = the chip chain (+100 each) — the m2_gate cadence
  working as installed (the R88/R89).
- Category: **CONFIRMED HIT** (the chip connect).

## R90_EVIDENCE_04.gif — THE SUSPECTED HELI-BAND HIT

- Run ID: R90_B2_T1 · Checkpoint: killpoint.ss (the same) · Frame:
  6854 · Player px: **1315.3** · Score: 7500 → 7600 (+100)
- Helicopter identity: **the h192 entities (st 1be0/1100/1f44/1e38)
  patrol the x1305-1340 band — the hit fired INSIDE the band** (the
  px 1315 = the band!).  The candidates' a4 = 0 (the NOT-HP field)
  → the HP = the score-inference.
- Before-hit: the deep swarm present, the score 7500 (the 10930-era
  zone).  After-hit: the +100 = the game's own connect scoring.
- Category: **POSSIBLE HIT** — the strongest suspected heli-band
  event; **the user's visual review decides** (the projectile vs the
  ground-crossfire attribution is not visually isolated by the
  telemetry alone).

## R90_EVIDENCE_05.gif — the death-wall kill (the deepest zone)

- Run ID: R90_B2_T1 · Checkpoint: the same · Frame: 6936 · px:
  **1438.3** · Score: 7600 → 7700 (+100)
- Context: the death wall = the ~1460-1490 (the deep swarm = the
  killers); the follow-up EV19 = the px 1477 (+100, the f6976).
- Category: **CONFIRMED HIT** (the ground entity connect) — the
  heli-band relation = **INCONCLUSIVE**.

## The helicopter status (the honest)

**No CONFIRMED helicopter-destruction event exists yet.**  The heli
candidates = the h192 entities @x1305-1340; the entity a4 = 0 (the
NOT-HP field) → the HP = the score-inference only.  The deep boots
(the 24000f batch 2) = running; the heli-band events will be added as
R90_EVIDENCE_04b/05b if genuine +Δ events fire inside the band, with
the category POSSIBLE HIT → the user decides.

The batch-1 telemetry: 10 boots (the 6000f), 48 GIF events total
(the T1 = 12, the T2-T10 = 4 each — the deterministic repro pairs),
48/130 ledger.
