#!/usr/bin/env python3
"""r92_release.py — upload the R92 full-run MP4 as a GitHub release
asset (the persistent external host; the verified download URL)."""
import base64
import json
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
from gh_api import req, REPO  # noqa: E402

MP4 = "/home/z/my-project/ps1ai/evidence/r92/R92_FULL_FULL_RUN.mp4"
TAG = "R92-full-gameplay"
NAME = "R92 — Full Gameplay Video (the complete run, the overlay)"

s, d = req(f"/repos/{REPO}/releases/tags/{TAG}")
if s == 200:
    rel = d
    print("release exists:", rel["id"])
else:
    s, rel = req(f"/repos/{REPO}/releases", method="POST",
                 payload={"tag_name": TAG, "name": NAME,
                          "body": ("The R92 full gameplay recording "
                                   "(the directive A): the complete run "
                                   "from the first playable frame; no "
                                   "cuts; the per-frame overlay "
                                   "(TIME/FRAME/FPS/ACTION — the real "
                                   "values); the H.264 MP4; the audio = "
                                   "the none (the headless emulator = "
                                   "the no audio tap — the honest). "
                                   "The HELI DESTROYED event at the "
                                   "f9260 (the score 5900) is visible "
                                   "in-frame.  See the issue #5 for the "
                                   "timeline.csv and the screenshots.")})
    assert s == 201, rel
    print("release created:", rel["id"])

up = rel["upload_url"].split("{")[0]
import os
size = os.path.getsize(MP4)
with open(MP4, "rb") as f:
    data = f.read()
# the asset upload = the POST with the binary body (the gh_api = the
# JSON-based; the direct urllib for the asset!)
import urllib.request
token = None
for src_line in open("/home/z/my-project/scripts/gh_api.py"):
    if "token" in src_line and "=" in src_line and "TOKEN" in src_line:
        pass
from gh_api import TOKEN
u = f"{up}?name=R92_FULL_RUN.mp4"
r = urllib.request.Request(u, data=data, method="POST",
                           headers={"Authorization": f"Bearer {TOKEN}",
                                    "Content-Type": "video/mp4",
                                    "Content-Length": str(size)})
with urllib.request.urlopen(r) as resp:
    asset = json.loads(resp.read())
print("asset uploaded:", asset["id"], asset["size"], "bytes")
url = asset["browser_download_url"]
print("URL:", url)
import urllib.error
try:
    rq = urllib.request.Request(url, method="HEAD",
                                headers={"Authorization": f"Bearer {TOKEN}"})
    with urllib.request.urlopen(rq) as resp:
        print("HEAD:", resp.status, resp.headers.get("Content-Length"))
except Exception as e:
    print("HEAD verify:", e)
