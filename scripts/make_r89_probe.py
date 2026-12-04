#!/usr/bin/env python3
"""make_r89_probe.py — create scripts/r89_helicampaign.py from the r88
deep probe with the CHECKPOINT discipline (the owner directive: the
load-from-point, no re-walking) + the heli HP watch."""

src = open("scripts/r88_deepprobe.py").read()

# 1. the identity: the names/paths -> r89
src = src.replace("r88_deepprobe.py", "r89_helicampaign.py")
src = src.replace('"r88"', '"r89"')
src = src.replace("r88_", "r89_")
src = src.replace("r88/", "r89/")

# 2. the checkpoint constants + the boot-time load (after wait_ready)
old_boot = """    ad.wait_ready(deadline_s=90.0)
    ad.start_episode(6)
"""
new_boot = """    ad.wait_ready(deadline_s=90.0)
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
"""
assert old_boot in src, "boot block not found"
src = src.replace(old_boot, new_boot, 1)

# 3. the checkpoint save at the truck kill
old_kill = """                            log(f"TRUCK KILLED f={f} "
                                f"score={row['score']}")
"""
new_kill = """                            log(f"TRUCK KILLED f={f} "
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
"""
assert old_kill in src, "kill log not found"
src = src.replace(old_kill, new_kill, 1)

open("scripts/r89_helicampaign.py", "w").write(src)
print("r89 heli campaign probe written")
