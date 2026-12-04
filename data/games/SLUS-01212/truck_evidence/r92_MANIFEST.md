# R92 — FULL GAMEPLAY VIDEO RUN MANIFEST

- **Run ID**: R92_FULL · **commit**: (this commit) · **the video**:
  [R92_FULL_RUN.mp4](https://github.com/Sh-TB/Ps1ai/releases/download/R92-full-gameplay/R92_FULL_RUN.mp4)
  (the release asset `R92-full-gameplay` — verified: HTTP 200, the
  5,160,423 bytes, the ffprobe-playable, the duration 399.97 s)
- **The recording**: the one-pass rawvideo → the ffmpeg H.264 MP4;
  the no cuts, no acceleration, no edits; the audio = the none (the
  headless emulator = the no audio tap — the honest).
- **The overlay** (every frame, the real values): `TIME HH:MM:SS.mmm |
  FRAME 0000000 | FPS <measured> | ACTION <the action>` — the FPS =
  the measured boot pace; the ACTION = the policy's action (or the
  heli-engage override: `BACK`/`FIRE`).
- **The timeline**: `evidence/r92/timeline.csv`
  (12,000 rows; the observed values only; the unknown fields = the
  literal `unknown`).
- **The screenshots**: `evidence/r92/shots/` (the periodic = the every
  150 frames = the 5 s; the event-based = the heli damage/destruction,
  the player death).  The selected key frames = `evidence/r92/select/`.
- **The events in the video**:
  - the f9132/9168: the heli a4 drops (the -10 dmg ×2 — the first hits
    visible!)
  - the f9260: **HELI DESTROYED** (the a4 300→0, the score 5900) —
    `R92_FULL_HELI_DESTROYED_f9260.png` + the kill GIF
    `R92_FULL_HELIKILL.gif`
- **The stopping condition**: the 12,000-frame cap (the directive: the
  documented stopping condition) — the run continued 2,740 frames past
  the heli kill (the post-heli march, the next phase).

## The human-feedback workflow (the directive F)

The reviewer watches the video and says the timestamp: e.g. "at
00:01:25 the player shoots the prisoner".  The frame = the TIME × the
measured FPS → the absolute frame number (the overlay shows both!).
The agent: (1) locates the frame (the timeline.csv row), (2) inspects
the surrounding gameplay (the jsonl tables + the adjacent shots),
(3) identifies the root cause, (4) corrects the policy, (5) replays
the same scenario from the checkpoint, (6) records the before/after
(the new video + the diff).

Legal inputs only, zero RAM writes, no training, no runtime LLM.
