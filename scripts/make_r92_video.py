#!/usr/bin/env python3
"""make_r92_video.py — create scripts/r92_videorec.py from the r91
heli-fight probe: the FULL GAMEPLAY VIDEO RECORDING system (the R92
directive A-D) — the one-pass ffmpeg pipe with the per-frame overlay
(the TIME/the FRAME/the FPS/the ACTION), the periodic (every 5s) +
event-based screenshots, the timeline.csv (the observed only)."""
import re

src = open("scripts/r91_helifight.py").read()

# 1. the identity
src = src.replace("r91_helifight.py", "r92_videorec.py")
src = src.replace('"r91"', '"r92"')
src = src.replace("r91_", "r92_")
src = src.replace("r91/", "r92/")
src = src.replace('RUN_ID = os.environ.get("R91_RUN", "R91_A1")',
                  'RUN_ID = os.environ.get("R92_RUN", "R92_A1")')
src = src.replace('BATCH_MAX_F = int(os.environ.get("R91_MAX_F", "0")) or MAX_F',
                  'BATCH_MAX_F = int(os.environ.get("R92_MAX_F", "0")) or MAX_F')

# 2. the video encoder init (after the GIF init): the ffmpeg pipe +
#    the overlay font + the screenshot dir + the timeline csv
old_gif = '    GIF_DIR = os.path.join("evidence", "r92")\n    os.makedirs(GIF_DIR, exist_ok=True)'
new_gif = '''    GIF_DIR = os.path.join("evidence", "r92")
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
                "entity_hp,score,event,screenshot\\n")
    SHOT_NEXT = [150]
    VID_T0 = [time.time()]'''
assert old_gif in src, "gif init not found"
src = src.replace(old_gif, new_gif, 1)

# 3. the import subprocess + ImageDraw
src = src.replace("import time", "import subprocess\nimport time", 1)

# 4. the video frame write (right after the GIF capture block, inside
#    the same `if BATCH_MAX_F >= f:` block): the RGB -> the overlay ->
#    the pipe + the screenshots + the csv row
old_cap = """            try:
                rgb = env.p.core.frame_rgb()
                if rgb is not None and GIF_N[0] < 40:
                    from PIL import Image
                    im = Image.fromarray(rgb[:, :, :3].astype("uint8"))
                    im = im.resize((320, 240))
                    GIF_BUF.append(im)
                    if len(GIF_BUF) > GIF_MAX:
                        GIF_BUF.pop(0)
            except Exception:
                pass"""
new_cap = """            try:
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
                                f"{row.get('ev', '')},\\n")
                    GIF_BUF.append(im)
                    if len(GIF_BUF) > GIF_MAX:
                        GIF_BUF.pop(0)
            except Exception:
                pass"""
assert old_cap in src, "gif capture block not found"
src = src.replace(old_cap, new_cap, 1)

# 5. the cur_action watch var (the policy's action per frame)
src = src.replace("    dec_action_override = [None]",
                  "    dec_action_override = [None]\n    cur_action = [None]", 1)
old_dec = "        btns = ACTION_BTNS.get(dec_action_override[0] or dec.action, frozenset())"
new_dec = ("        cur_action[0] = dec.action\n"
           "        btns = ACTION_BTNS.get(dec_action_override[0] or dec.action, frozenset())")
assert old_dec in src
src = src.replace(old_dec, new_dec, 1)

# 6. the event-based screenshots: the heli drop + the kill + the death
old_heli = """                        log(f"R91 HELI HIT {gid}: the a4 "
                            f"{HELI_HP[0]} -> {heli['a4']} "
                            f"(the -{HELI_HP[0] - heli['a4']} dmg!) "
                            f"at f={f} heli_x={heli['x']}")"""
new_heli = """                        if len(GIF_BUF) > 1:
                            GIF_BUF[-1].save(os.path.join(
                                SHOTS_DIR, f"EVENT_heli_dmg_f{f:07d}.png"))
                        log(f"R91 HELI HIT {gid}: the a4 "
                            f"{HELI_HP[0]} -> {heli['a4']} "
                            f"(the -{HELI_HP[0] - heli['a4']} dmg!) "
                            f"at f={f} heli_x={heli['x']}")"""
assert old_heli in src
src = src.replace(old_heli, new_heli, 1)

# 7. the kill: the PNG = already (the r91's) + the csv event tag
src = src.replace('"ev": "HELI_DESTROYED", "f": f,',
                  '"ev": "HELI_DESTROYED", "f": f,')
old_kill = """                J({"ev": "HELI_DESTROYED", "f": f,
                   "heli_x": heli["x"], "px": row.get("px"),
                   "score": row.get("score")})"""
new_kill = """                J({"ev": "HELI_DESTROYED", "f": f,
                   "heli_x": heli["x"], "px": row.get("px"),
                   "score": row.get("score")})
                csv_f.write(f"---, {f}, KILL, ---, HELI 0xaa94, 0,"
                            f"{row.get('score')},HELI_DESTROYED,"
                            f"shots/EVENT_heli_destroyed_f{f:07d}.png\\n")"""
assert old_kill in src
src = src.replace(old_kill, new_kill, 1)

# 8. the death: the event screenshot (the DEATH log line = the
#    existing; the shot from the GIF_BUF!)
old_death = '[r86-probe] DEATH'
if '[r86-probe] DEATH' not in src:
    # the log line = the "DEATH at f=..." — find the actual format
    m = re.search(r'log\(f?"DEATH[^\n]*\n?[^\n]*\)', src)
    if m:
        src = src.replace(m.group(0), m.group(0) +
            "\n                if len(GIF_BUF) > 1:\n"
            "                    GIF_BUF[-1].save(os.path.join(SHOTS_DIR,"
            " f'EVENT_player_death_f{f:07d}.png'))", 1)
        print("death shot wired via regex")

# 9. the run end: close the pipe + the csv
old_end = '    log("probe ->", out_path)'
new_end = '''    try:
        vid_proc.stdin.close()
        vid_proc.wait(timeout=120)
        vsz = os.path.getsize(VID_PATH)
        log(f"R92 VIDEO -> {VID_PATH} ({vsz} bytes)")
    except Exception as e:
        log(f"video close failed: {e}")
    csv_f.close()
    log("probe ->", out_path)'''
assert old_end in src
src = src.replace(old_end, new_end, 1)

open("scripts/r92_videorec.py", "w").write(src)
print("r92 videorec probe written")
