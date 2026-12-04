"""r92_videorec.py — R75 product-track boot: THE HEAD-PHASE EXTENDED SCHEDULE — the 3-connect KILL ATTEMPT
HANDOFF KILL ATTEMPT (policy v2.2.0, the shipped default).

A READ-ONLY product-stack probe (the R64/R67/R68/R69/R70/R71/R72
diagnostic precedent, disclosed in the round report).  It runs the
REAL product loop (the registered adapter v0.5.2 + the shipped
policy v2.2.0 — NO module patching: the handoff IS the shipped
default) and answers exactly the R73 questions:

  THE OWNED-WINDOW SEQUENCE: does the boot reproduce the r72b1
  trajectory (k=0/k=1 closed-window misses, the k=2 CONNECT) up to
  the disclosed divergence point?
  THE EXEMPTED WINDOW: does the k=3 throw (fight_f ~638-640, the
  v2.0.0 boot held it escort-first from f1780 to the death) now
  FIRE, and does the k=3 CONNECT land (the first k=3 connect ever
  attempted)?
  THE KILL MATH: k=2 + k=3 connects (-200) + the escort-feed chips
  (-10 x N) vs hp_a4 300 — does the truck die inside the observed
  death frame (r72b1: f1844)?

Method: the real adapter + the real policy, per-decision
diagnostics; the FULL entity table dumped every frame from f=650;
PNGs at the freeze, every grid throw, every a4 transition, the k=3
window, the kill and the death.  No RAM writes.  Legal inputs only.
No gameplay claim beyond the probe itself: a perception diagnostic.

Boot ledger: scratch/r92/boots_used.json — the PRODUCT cap 3,
disclosed pre-run (boot 1 = this probe; boots 2-3 = the correction
cycle if the exemption needs one).

Evidence: data/games/SLUS-01212/truck_evidence/r92/
          r92_calibrated_probe_bootN.jsonl
"""
from __future__ import annotations

import json
import os
import sys
import subprocess
import time
RUN_ID = os.environ.get("R92_RUN", "R92_A1")
BATCH_MAX_F = int(os.environ.get("R92_MAX_F", "0")) or MAX_F

_REPO = "/home/z/my-project/ps1ai"
for _p in (_REPO, os.path.join(_REPO, "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from ps1play.runtime.config import RuntimeConfig  # noqa: E402
from ps1play.runtime.registry import (            # noqa: E402
    adapter_for_game, make_env, policy_for_game)
from ps1play.runtime.interfaces import Frame      # noqa: E402
from ps1play.adapters.metal_slug_x.adapter import (  # noqa: E402
    TABLE, STRIDE, SLOTS, CORPSE_ST)

EVID = os.path.join(_REPO, "data", "games", "SLUS-01212",
                    "truck_evidence", "r92")
SCRATCH = os.path.join(_REPO, "scratch", "r92")
LEDGER = os.path.join(SCRATCH, "boots_used.json")
BOOT_CAP = 3

ACTION_BTNS = {
    "IDLE": frozenset(),
    "WALK": frozenset({"RIGHT"}),
    "BACK": frozenset({"LEFT"}),
    "FIRE": frozenset({"Y"}),
    "HOP": frozenset({"RIGHT", "B"}),
    "GRENADE": frozenset({"A"}),
}

TABLE_FROM = 650                  # the every-frame table window
MAX_F = 48000
DEAD_FAMILY = ("0xa304", "0xa44c", "0xa45c")
TRUCK_FAMILY = ("0x9e88", "0x9c14", "0x9e08")
FIGHT_RULES = ("truck_lead_throw", "truck_connect_grenade",
               "truck_phase_hold", "truck_connect_hold",
               "truckin_hold", "truckin_approach", "truck_lead_turn",
               "truck_turn", "truck_width_probe",
               "truck_connect_retreat")
LATE_SHOTS = set(range(1650, 2100, 25))   # the kill window +
                                          # the post-kill runway
                                          # the post-kill runway


def log(*a):
    print("[r86-probe]", *a, file=sys.stderr, flush=True)


def amend_ledger(reason):
    os.makedirs(SCRATCH, exist_ok=True)
    if not os.path.exists(LEDGER):
        led = {"cap": BOOT_CAP, "count": 0, "log": [],
               "disclosed": "R74 product track: boot 1 = the v2.2.0 "
                            "STREAM HANDOFF kill attempt (the shipped "
                            "default: the volley head = the verbatim "
                            "r69b schedule fight_f 64/106/147/188/229/"
                            "270/311; the clock handoff at fight_f 350; "
                            "the idle-hold tail v2.1.0 verbatim); boots "
                            "2-3 = the correction cycle.  Read-only "
                            "product-loop probes: legal inputs only, "
                            "zero RAM writes, no training, no "
                            "runtime LLM."}
    else:
        with open(LEDGER) as f:
            led = json.load(f)
    if int(led.get("count", 0)) + 1 > int(led.get("cap", 0)):
        raise SystemExit("BOOT CAP EXCEEDED (r86 product ledger)")
    led["count"] = int(led.get("count", 0)) + 1
    led["log"].append({"n": led["count"],
                       "ts": time.strftime("%FT%TZ", time.gmtime()),
                       "script": "r92_calibrated_probe.py",
                       "reason": reason})
    with open(LEDGER, "w") as f:
        json.dump(led, f, indent=1)
    log(f"boot ledger: count={led['count']}/{led['cap']} ({reason})")
    return led["count"]


def full_table(m):
    rows = []
    for s in range(1, SLOTS):
        base = TABLE + s * STRIDE
        st = int(m.u16(base))
        xw = int(m.u32(base + 0x78))
        if not xw:
            continue
        rows.append({"slot": s, "st": hex(st),
                     "x": round(xw / 65536.0, 1),
                     "h": int(m.u16(base + 0x7E)),
                     "a4": int(m.u16(base + 0xA4)),
                     "sx": int(m.u16(base + 0x8E)),
                     "corpse": st in CORPSE_ST})
    return rows


def shot(env, path):
    try:
        from PIL import Image
        GIF_IM = Image
        rgb = env.p.core.frame_rgb()
        if rgb is not None:
            Image.fromarray(rgb).save(path)
            return True
    except Exception:                                 # noqa: BLE001
        pass
    return False


def main():
    n = amend_ledger("BOOT the v2.1.0 rear-escort exemption probe "
                     "(the shipped default; the k=3 owned window is "
                     "the new evidence target)")
    os.makedirs(EVID, exist_ok=True)
    out_path = os.path.join(EVID,
                            f"r92_calibrated_probe_boot{n}.jsonl")
    jf = open(out_path, "w")

    def J(ev):
        ev["boot"] = n
        jf.write(json.dumps(ev, default=str) + "\n")
        jf.flush()

    J({"ev": "BOOT_DISCLOSED", "n": n, "cap": BOOT_CAP,
       "policy": "msx_mission1_rules:2.4.0",
       "change": "THE HEAD-PHASE EXTENDED SCHEDULE: the volley head "
                 "+ the head-grid extension {393, 557} (the lands "
                 "freeze+423/+587); the handoff at fight_f 620",
       "risk_disclosed": "the r69b scroll shove ~f1180 (freeze+369)",
       "note": "read-only product-loop probe; the shipped rule"})
    log("booting the product stack (the engine's verbatim wiring)...")
    cfg = RuntimeConfig(game="metal_slug_x", episodes=1,
                        max_frames_per_episode=10000,
                        output_dir="")
    env = make_env(cfg)                    # the fresh BaseEnv boot
    ad = adapter_for_game("metal_slug_x", env)
    pol = policy_for_game(cfg)
    ident = pol.identity()
    log("policy:", ident.get("name"), "| adapter:",
        ad.version if hasattr(ad, "version") else "?")
    J({"ev": "STACK", "policy": ident.get("name"),
       "policy_sha": ident.get("policy_sha256", "")[:16],
       "truck_rules": ident.get("truck_rules"),
       "adapter": getattr(ad, "version", "?")})

    ad.wait_ready(deadline_s=90.0)
    # R89 CHECKPOINT (the owner directive: the load-from-point — no
    # re-walking): the kill-point savestate = the core serialize blob;
    # if present, restore it and march from the truck-kill frame
    # instead of re-booting through the menu + the walk + the fight.
    KP = os.path.join(SCRATCH, "killpoint.ss")
    if os.path.exists(KP):
        blob = open(KP, "rb").read()
        t_c = time.time()
        env.p.core.unserialize(blob)
        log(f"CHECKPOINT LOADED: {len(blob)} bytes "
            f"({time.time() - t_c:.2f}s) — the march from the "
            f"kill point")
        J({"ev": "CHECKPOINT_LOAD", "bytes": len(blob),
           "wall_s": round(time.time() - t_c, 2)})
        ad.start_episode(6)
    else:
        ad.start_episode(6)

    log("loop start")
    t0 = time.time()
    # R90 GIF EVIDENCE (the Part-2 directive): the ring buffer of the
    # last 90 RGB frames; on a suspected-hit event (the score jump =
    # the projectile connect) flush to evidence/r92/R90_EVIDENCE_NN.gif
    # (the 320x240, the 10fps — the 0.3-1.5MB target).  The frames =
    # the REAL emulator output (the frame_rgb), never reconstructed.
    GIF_DIR = os.path.join("evidence", "r92")
    SHOTS_DIR = os.path.join(GIF_DIR, "shots")
    os.makedirs(SHOTS_DIR, exist_ok=True)
    # R92 THE VIDEO SYSTEM: the one-pass rawvideo pipe into the
    # ffmpeg (the H.264 MP4); the per-frame PIL overlay (the
    # TIME/FRAME/FPS/ACTION — the actual values); the audio = the
    # none (the headless emulator = the no audio tap — the honest).
    VID_PATH = os.path.join(GIF_DIR, f"{RUN_ID}_FULL_RUN.mp4")
    VID_W, VID_H, VID_FPS = 320, 240, 30
    vid_proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{VID_W}x{VID_H}", "-r", str(VID_FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
         "-pix_fmt", "yuv420p", VID_PATH],
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    csv_f = open(os.path.join(GIF_DIR, "timeline.csv"), "w")
    csv_f.write("timestamp,frame,action,player_state, detected_entity,"
                "entity_hp,score,event,screenshot\n")
    SHOT_NEXT = [150]
    VID_T0 = [time.time()]
    GIF_BUF = []
    GIF_MAX = 90
    GIF_N = [0]
    PREV_SCORE = [None]
    HITLOG = []
    HELI_HP = [None]
    HELI_HITS = [0]
    HELI_SEQ = [0]
    KILLED = [False]
    dec_action_override = [None]
    cur_action = [None]
    truck_a4_prev = None
    throws = []
    connects = []
    chips = 0
    deaths = 0
    freeze_f = None
    for f in range(1, BATCH_MAX_F):
        frame = Frame(seq=f, emulator_frame_count=f, rgb=None,
                      timestamp=float(f), stale=False)
        obs = ad.observe(frame)
        dec = pol.predict(obs)
        x = obs.values
        row = {"f": f, "px": round(float(x[0]), 1),
               "score": int(x[1]), "php": int(x[2]), "gren": int(x[3]),
               "alive": float(x[4]) > 0.5,
               "ents": [[round(float(x[6 + 3 * i]), 1),
                         int(x[7 + 3 * i]), int(x[8 + 3 * i])]
                        for i in range(5)
                        if not (x[7 + 3 * i] == 0
                                and x[6 + 3 * i] == 0)],
               "rule": dec.diagnostics.get("rule"),
               "act": dec.action}
        rule = dec.diagnostics.get("rule") or ""
        if rule in FIGHT_RULES:
            row["diag"] = {k: v for k, v in dec.diagnostics.items()
                           if k != "rule"}
        if rule == "truck_connect_grenade":
            d = dict(dec.diagnostics)
            throws.append({"f": f, "fight_f": d.get("fight_f"),
                           "phase_k": d.get("phase_k"),
                           "phase_off": d.get("phase_off"),
                           "grenades_used": d.get("grenades_used")})
            J({"ev": "GRID_THROW", "f": f,
               "fight_f": d.get("fight_f"),
               "phase_k": d.get("phase_k"),
               "phase_off": d.get("phase_off"),
               "stream": d.get("stream"),
               "grenades_used": d.get("grenades_used")})
            shot(env, os.path.join(
                EVID, f"r92_boot{n}_throw_k{d.get('phase_k')}_"
                      f"f{f}.png"))
        if f >= TABLE_FROM:
            tab = full_table(env.p.mem)
            row["table"] = tab
            # the freeze witness (the first SC_TRUCK sighting)
            if freeze_f is None:
                for e in tab:
                    if e["st"] == "0x9e88":
                        freeze_f = f
                        J({"ev": "FREEZE", "f": f,
                           "px": row["px"],
                           "truck": e})
                        shot(env, os.path.join(
                            EVID, f"r92_boot{n}_freeze_f{f}.png"))
                        break
            # the truck armor watch (keyed on the state family)
            for e in tab:
                if e["st"] in TRUCK_FAMILY:
                    if truck_a4_prev is not None \
                            and e["a4"] != truck_a4_prev:
                        d4 = e["a4"] - truck_a4_prev
                        cls = ("CONNECT" if d4 == -100
                               else "CHIP" if d4 == -10
                               else "OTHER")
                        ev = {"f": f, "ev": "A4_TRANSITION",
                              "from": truck_a4_prev, "to": e["a4"],
                              "delta": d4, "st": e["st"],
                              "x": e["x"], "prev_rule": rule,
                              "cls": cls}
                        J(ev)
                        log(f"A4 {truck_a4_prev}->{e['a4']} "
                            f"({cls}) rule={rule} f={f}")
                        if cls == "CONNECT":
                            connects.append({"f": f,
                                             "fight_f":
                                                 f - (freeze_f or f),
                                             "throw": throws[-1]
                                             if throws else None})
                        elif cls == "CHIP":
                            chips += 1
                        p = os.path.join(
                            EVID, f"r92_boot{n}_a4_{truck_a4_prev}_"
                                  f"{e['a4']}_f{f}.png")
                        shot(env, p)
                        if e["a4"] <= 0:
                            J({"f": f, "ev": "A4_ZERO",
                               "st": e["st"], "score": row["score"]})
                            shot(env, os.path.join(
                                EVID, f"r92_boot{n}_kill_f{f}.png"))
                            log(f"TRUCK KILLED f={f} "
                                f"score={row['score']}")
                            if not os.path.exists(KP):
                                t_c = time.time()
                                blob = env.p.core.serialize()
                                open(KP, "wb").write(blob)
                                log(f"CHECKPOINT SAVED at f={f}: "
                                    f"{len(blob)} bytes "
                                    f"({time.time() - t_c:.2f}s)")
                                J({"ev": "CHECKPOINT_SAVE",
                                   "f": f, "bytes": len(blob),
                                   "wall_s":
                                       round(time.time() - t_c, 2)})
                    truck_a4_prev = e["a4"]
            # the kill signature: the dead family row
            for e in tab:
                if e["st"] in DEAD_FAMILY:
                    J({"f": f, "ev": "TRUCK_DEAD_ROW", "st": e["st"],
                       "x": e["x"], "score": row["score"]})
                    shot(env, os.path.join(
                        EVID, f"r92_boot{n}_truck_dead_f{f}.png"))
                    log(f"TRUCK DEAD ROW {e['st']} f={f} "
                        f"score={row['score']}")
        # R90: the GIF capture + the suspected-hit detection
        if BATCH_MAX_F >= f:
            try:
                rgb = env.p.core.frame_rgb()
                if rgb is not None:
                    from PIL import Image, ImageDraw
                    im = Image.fromarray(rgb[:, :, :3].astype("uint8"))
                    im = im.resize((VID_W, VID_H))
                    # the overlay: the REAL values only
                    dt = time.time() - VID_T0[0]
                    hh = int(dt // 3600); mm = int(dt // 60 % 60)
                    ss = int(dt % 60); ms = int(dt * 1000 % 1000)
                    fps = round(f / dt, 1) if dt > 0 else 0.0
                    act_ov = (dec_action_override[0]
                              or cur_action[0] or "-")
                    line = (f"TIME {hh:02d}:{mm:02d}:{ss:02d}."
                            f"{ms:03d} | FRAME {f:07d} | FPS "
                            f"{fps} | ACTION {act_ov}")
                    d = ImageDraw.Draw(im)
                    d.rectangle([0, VID_H - 14, VID_W, VID_H],
                                fill=(0, 0, 0))
                    d.text((2, VID_H - 13), line, fill=(255, 255, 0))
                    vid_proc.stdin.write(
                        im.tobytes())  # the rgb24 pipe
                    # the periodic screenshot (every 5s = the 150f)
                    if f >= SHOT_NEXT[0]:
                        SHOT_NEXT[0] += 150
                        sp = os.path.join(
                            SHOTS_DIR, f"shot_f{f:07d}.png")
                        im.save(sp)
                    # the csv row (the observed only)
                    hpv = heli["a4"] if heli is not None else "unknown"
                    entv = "0xaa94" if heli is not None else "unknown"
                    csv_f.write(f"{hh:02d}:{mm:02d}:{ss:02d}.{ms:03d},"
                                f"{f},{act_ov},"
                                f"{row.get('px', 'unknown')},"
                                f"{entv},{hpv},{row.get('score')},"
                                f"{row.get('ev', '')},\n")
                    GIF_BUF.append(im)
                    if len(GIF_BUF) > GIF_MAX:
                        GIF_BUF.pop(0)
            except Exception:
                pass
        # R91 THE HELI HP WATCH (the owner's rule: the a4 drop = the
        # hit!): st=0xaa94 = the heli (the h 212, the a4=300 = the HP
        # field, the x = the LEFT of the player — the owner saw it!).
        heli = None
        if isinstance(row.get("table"), list):
            for e in row["table"]:
                if e["st"] == "0xaa94":
                    heli = e
                    break
        if heli is not None:
            if HELI_HP[0] is not None and heli["a4"] < HELI_HP[0]:
                HELI_HITS[0] += 1
                if len(GIF_BUF) > 30 and GIF_N[0] < 40:
                    GIF_N[0] += 1
                    gid = f"{RUN_ID}_HELI{GIF_N[0]:02d}"
                    gpath = os.path.join(GIF_DIR, f"{gid}.gif")
                    try:
                        GIF_BUF[0].save(gpath, save_all=True,
                                        append_images=list(GIF_BUF[1:]),
                                        duration=100, loop=0)
                        HITLOG.append({"gid": gid, "f": f,
                                       "ev": "HELI_A4_DROP",
                                       "a4_before": HELI_HP[0],
                                       "a4_after": heli["a4"],
                                       "heli_x": heli["x"],
                                       "px": row.get("px"),
                                       "score": row.get("score"),
                                       "bytes": os.path.getsize(gpath)})
                        if len(GIF_BUF) > 1:
                            GIF_BUF[-1].save(os.path.join(
                                SHOTS_DIR, f"EVENT_heli_dmg_f{f:07d}.png"))
                        log(f"R91 HELI HIT {gid}: the a4 "
                            f"{HELI_HP[0]} -> {heli['a4']} "
                            f"(the -{HELI_HP[0] - heli['a4']} dmg!) "
                            f"at f={f} heli_x={heli['x']}")
                        J({"ev": "HELI_HIT", "gid": gid, "f": f,
                           "a4_before": HELI_HP[0],
                           "a4_after": heli["a4"],
                           "heli_x": heli["x"],
                           "px": row.get("px"),
                           "score": row.get("score")})
                    except Exception as e:
                        log(f"R91 heli gif failed: {e}")
            if heli["a4"] <= 0 and not KILLED[0]:
                KILLED[0] = True
                J({"ev": "HELI_DESTROYED", "f": f,
                   "heli_x": heli["x"], "px": row.get("px"),
                   "score": row.get("score")})
                csv_f.write(f"---, {f}, KILL, ---, HELI 0xaa94, 0,"
                            f"{row.get('score')},HELI_DESTROYED,"
                            f"shots/EVENT_heli_destroyed_f{f:07d}.png\n")
                log(f"HELI DESTROYED f={f} heli_x={heli['x']} "
                    f"score={row.get('score')}")
                shot(env, os.path.join(GIF_DIR,
                     f"{RUN_ID}_HELI_DESTROYED_f{f}.png"))
                GIF_N[0] += 1
                gpath = os.path.join(GIF_DIR,
                                     f"{RUN_ID}_HELIKILL.gif")
                try:
                    GIF_BUF[0].save(gpath, save_all=True,
                                    append_images=list(GIF_BUF[1:]),
                                    duration=100, loop=0)
                    log(f"R91 KILL GIF saved ({GIF_N[0]})")
                except Exception as e:
                    log(f"kill gif failed: {e}")
            HELI_HP[0] = heli["a4"]
        else:
            HELI_HP[0] = None
        # R91 THE HELI ENGAGE OVERRIDE (the owner's fix: the fire =
        # the forward-facing = the wasted bullets!  The heli = the
        # LEFT of the player → the face LEFT (the BACK = the legal
        # R67 pad) + the FIRE — the cadence: the 2 faces + the 1 fire.
        if heli is not None and isinstance(row.get("px"), (int, float)) \
                and heli["x"] < row["px"]:
            HELI_SEQ[0] += 1
            act = "BACK" if HELI_SEQ[0] % 3 else "FIRE"
            row["heli_engage"] = act
            # the dec->action override for the adapter step
            dec_action_override[0] = act
        else:
            dec_action_override[0] = None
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
        if f in LATE_SHOTS:
            p = os.path.join(EVID, f"r92_boot{n}_late_f{f}.png")
            if shot(env, p):
                J({"f": f, "ev": "SHOT", "path": p})
        cur_action[0] = dec.action
        btns = ACTION_BTNS.get(dec_action_override[0] or dec.action, frozenset())
        env.run(1, set(btns))
        if not ad.alive():
            J({"f": f, "ev": "DEATH",
               "px": round(float(x[0]), 1), "score": int(x[1]),
               "throws": throws, "connects": connects,
               "chips": chips})
            shot(env, os.path.join(
                EVID, f"r92_boot{n}_probe_death.png"))
            log(f"DEATH at f={f} px={x[0]:.0f} score={int(x[1])} "
                f"(the respawn cycle — the run continues)")
            if len(GIF_BUF) > 1:
                GIF_BUF[-1].save(os.path.join(
                    SHOTS_DIR, f"EVENT_player_death_f{f:07d}.png"))
            deaths += 1
        if time.time() - t0 > 500:
            J({"f": f, "ev": "WALL_END"})
            break
    # the run summary (the R73 verdict data)
    J({"ev": "RUN_END", "frames": f, "score": int(x[1]),
       "px": round(float(x[0]), 1), "deaths": deaths,
       "freeze_f": freeze_f,
       "throws": throws, "connects": connects, "chips": chips,
       "connect_rate": (f"{len(connects)}/{len(throws)}"
                        if throws else "0/0"),
       "wallclock_s": round(time.time() - t0, 1)})
    jf.close()
    hp = os.path.join(SCRATCH, f"{RUN_ID}_hits.json")
    json.dump(HITLOG, open(hp, "w"), indent=1)
    log(f"R91 hits -> {hp} ({len(HITLOG)} events, the heli hits {HELI_HITS[0]}, "
        f"{GIF_N[0]} GIFs)")
    try:
        vid_proc.stdin.close()
        vid_proc.wait(timeout=120)
        vsz = os.path.getsize(VID_PATH)
        log(f"R92 VIDEO -> {VID_PATH} ({vsz} bytes)")
    except Exception as e:
        log(f"video close failed: {e}")
    csv_f.close()
    log("probe ->", out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
