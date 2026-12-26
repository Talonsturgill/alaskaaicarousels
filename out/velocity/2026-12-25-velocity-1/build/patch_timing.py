"""Puts the room's locked word times (whisper on the cached takes) into film.json, so picture and captions
key to the same clock the plan was validated on. prep spreads words by syllables, which ran up to 0.7 s late."""
import json, sys
B = "/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/build"
T = json.load(open("/home/user/velocity-worktree/out/2026-12-25-velocity-1/room/voice_timing.json"))
F = json.load(open(B + "/film.json"))
for i, l in enumerate(F["timing"]["lines"]):
    lw = [w for w in T["words"] if w["line"] == i]
    assert len(lw) == len(l["words"]), (i, len(lw), len(l["words"]))
    for a, b in zip(l["words"], lw):
        a["s"], a["e"] = b["start_s"], b["end_s"]
json.dump(F, open(B + "/film.json", "w"))
print("patched", len(F["timing"]["lines"]), "lines")

# Round 2 (H2, the judge: first spoken word after 0.3 s). Line 1's take opens on 0.22 s of its own silence, so
# laid at the locked 0.15 s the first word sounded at 0.40 s. The mix now lays line 1 at 0.0 s (no audio is cut or
# stretched; the take is untouched), so "Two" sounds at about 0.22 s, and line 1's word clock moves 0.15 s earlier
# with it, so picture and captions stay on the words. Lines 2 to 6 keep their locked starts.
SHIFT = 0.15
F = json.load(open(B + "/film.json"))
F["starts"][0] = round(F["starts"][0] - SHIFT, 3)
L1 = F["timing"]["lines"][0]
L1["start_s"] = round(L1["start_s"] - SHIFT, 3)
L1["end_s"] = round(L1["end_s"] - SHIFT, 3)
for w in L1["words"]:
    w["s"] = round(max(0.0, w["s"] - SHIFT), 3)
    w["e"] = round(w["e"] - SHIFT, 3)
json.dump(F, open(B + "/film.json", "w"))
print("line 1 laid at", F["starts"][0])
