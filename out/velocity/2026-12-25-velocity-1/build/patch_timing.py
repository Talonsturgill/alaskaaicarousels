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
