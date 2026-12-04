#!/usr/bin/env python3
"""make_r90_probe.py — create scripts/r90_heli100.py from the r89
campaign probe with the GIF EVIDENCE capture (the Part-2 directive:
the real emulator output at the suspected-hit events — no fabrication)
+ the 100-test batch mode (the env vars: the RUN_ID, the MAX_F)."""

src = open("scripts/r89_helicampaign.py").read()

# 1. the identity: the r89 -> the r90
src = src.replace("r89_helicampaign.py", "r90_heli100.py")
src = src.replace('"r89"', '"r90"')
src = src.replace("r89_", "r90_")
src = src.replace("r89/", "r90/")

# 2. the run id + the batch max_f (the env override)
src = src.replace(
    'import time',
    'import time\n'
    'RUN_ID = os.environ.get("R90_RUN", "R90_A1")\n'
    'BATCH_MAX_F = int(os.environ.get("R90_MAX_F", "0")) or MAX_F')

# 3. the GIF ring buffer (after the imports + the PIL import!)
old_pil = "        from PIL import Image"
new_pil = ("        from PIL import Image\n"
           "        GIF_IM = Image")
assert old_pil in src, "PIL import not found"
src = src.replace(old_pil, new_pil, 1)

# 4. the capture init (before the loop): the buffer + the event log
old_loop = """    log("loop start")
    t0 = time.time()
    truck_a4_prev = None
"""
new_loop = """    log("loop start")
    t0 = time.time()
    # R90 GIF EVIDENCE (the Part-2 directive): the ring buffer of the
    # last 90 RGB frames; on a suspected-hit event (the score jump =
    # the projectile connect) flush to evidence/r90/R90_EVIDENCE_NN.gif
    # (the 320x240, the 10fps — the 0.3-1.5MB target).  The frames =
    # the REAL emulator output (the frame_rgb), never reconstructed.
    GIF_DIR = os.path.join("evidence", "r90")
    os.makedirs(GIF_DIR, exist_ok=True)
    GIF_BUF = []
    GIF_MAX = 90
    GIF_N = [0]
    PREV_SCORE = [None]
    HITLOG = []
    truck_a4_prev = None
"""
assert old_loop in src, "loop init not found"
src = src.replace(old_loop, new_loop, 1)

# 5. the per-frame capture + the event flush (right after the J(row)
# at the loop bottom — the row = the current frame's state)
old_j = """        J(row)
        if f in LATE_SHOTS:"""
new_j = """        # R90: the GIF capture + the suspected-hit detection
        if BATCH_MAX_F >= f:
            try:
                rgb = env.p.core.frame_rgb()
                if rgb is not None and GIF_N[0] < 40:
                    from PIL import Image
                    im = Image.fromarray(rgb[:, :, :3].astype("uint8"))
                    im = im.resize((320, 240))
                    GIF_BUF.append(im)
                    if len(GIF_BUF) > GIF_MAX:
                        GIF_BUF.pop(0)
            except Exception:
                pass
        s_now = row.get("score")
        if (PREV_SCORE[0] is not None and isinstance(s_now, int)
                and s_now > PREV_SCORE[0] + 40 and len(GIF_BUF) > 30
                and GIF_N[0] < 40):
            GIF_N[0] += 1
            gid = f"{RUN_ID}_EV{GIF_N[0]:02d}"
            gpath = os.path.join(GIF_DIR, f"{gid}.gif")
            try:
                GIF_BUF[0].save(
                    gpath, save_all=True,
                    append_images=list(GIF_BUF[1:]),
                    duration=100, loop=0)
                sz = os.path.getsize(gpath)
                HITLOG.append({"gid": gid, "f": f,
                               "score_before": PREV_SCORE[0],
                               "score_after": s_now,
                               "delta": s_now - PREV_SCORE[0],
                               "px": row.get("px"), "bytes": sz})
                log(f"R90 GIF {gid}: the score jump "
                    f"{PREV_SCORE[0]} -> {s_now} "
                    f"(the +{s_now - PREV_SCORE[0]} hit!) "
                    f"at f={f} px={row.get('px')} ({sz} bytes)")
                J({"ev": "R90_HIT", "gid": gid, "f": f,
                   "score_before": PREV_SCORE[0],
                   "score_after": s_now,
                   "delta": s_now - PREV_SCORE[0],
                   "px": row.get("px"), "bytes": sz})
                GIF_BUF = []
            except Exception as e:
                log(f"R90 GIF save failed: {e}")
        PREV_SCORE[0] = s_now
        J(row)
        if f in LATE_SHOTS:"""
assert old_j in src, "J(row) not found"
src = src.replace(old_j, new_j, 1)

# 6. the run cap: the batch max_f (the loop range)
src = src.replace("for f in range(1, MAX_F):",
                  "for f in range(1, BATCH_MAX_F):", 1)

# 7. the hitlog dump at the end
old_end = src.rfind("print(")
tail_marker = 'log("probe ->", out_path)'
idx = src.find(tail_marker)
assert idx > 0, "probe end not found"
ins = """    hp = os.path.join(SCRATCH, f"{RUN_ID}_hits.json")
    json.dump(HITLOG, open(hp, "w"), indent=1)
    log(f"R90 hits -> {hp} ({len(HITLOG)} events, "
        f"{GIF_N[0]} GIFs)")
"""
src = src.replace(tail_marker, ins + tail_marker, 1)

open("scripts/r90_heli100.py", "w").write(src)
print("r90 heli-100 probe written")
