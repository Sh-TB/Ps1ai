#!/usr/bin/env python3
"""r88_restore_tree.py — rebuild the working tree from the GitHub API
after the (fifth) recycle.  Same filter as the r87 recovery: all the
code/data + the model files (the npz/onnx/tsv) + the kill PNGs; the
bulk image evidence skipped (the owner directive)."""
import base64
import json
import os
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
from gh_api import req, REPO  # noqa: E402

REPO_DIR = "/home/z/my-project/ps1ai"
KEEP_PNG = {
    "data/games/SLUS-01212/truck_evidence/r82/truck_dead_f2153.png",
    "data/games/SLUS-01212/truck_evidence/r82/truck_dead_wreck_f2431.png",
    "data/games/SLUS-01212/truck_evidence/r83/r83_boot1_a4_10_0_f2131.png",
    "data/games/SLUS-01212/truck_evidence/r76/r76_battery_connect_f1501.png",
    "data/games/SLUS-01212/truck_evidence/r85/r85_boot2_truck_dead_f2125.png",
}
KEEP_EXT = {"py", "json", "md", "jsonl", "txt", "sh", "asm", "c",
            "ps1game", "yaml", "yml", "toml", "cfg", "ini", "tsv",
            "csv", "npz", "onnx"}


def keep(path, ext):
    if ext == "png":
        return path in KEEP_PNG
    return ext in KEEP_EXT


tree = json.load(open("/tmp/tree.json"))
items = [i for i in tree if i["type"] == "blob"]
plan = []
for i in items:
    p = i["path"]
    ext = p.rsplit(".", 1)[-1] if "." in p else "-"
    if not keep(p, ext):
        continue
    sz = i.get("size", 0)
    if sz > 30_000_000:
        continue
    plan.append((p, i["sha"], sz))
print(f"restore plan: {len(plan)} files, "
      f"{sum(s for _, _, s in plan) / 1e6:.1f} MB", flush=True)
done = fail = 0
for p, sha, sz in plan:
    dst = os.path.join(REPO_DIR, p)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        s, b = req(f"/repos/{REPO}/git/blobs/{sha}")
        if s != 200:
            fail += 1
            continue
        with open(dst, "wb") as f:
            f.write(base64.b64decode(b["content"]))
        done += 1
        if done % 150 == 0:
            print(f"  {done}/{len(plan)}", flush=True)
    except Exception as e:
        fail += 1
        print(f"  FAIL {p}: {e}", flush=True)
print(f"restored {done}, failed {fail}", flush=True)
