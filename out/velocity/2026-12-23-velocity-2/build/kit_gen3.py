"""Round 3 kit for 2026-12-23-velocity-2: every shot is a custom component (V2Stack, V2Doc,
V2Person). The kit scenes hold the puppets, their gestures keyed to words, and invisible target
chips at the world points where V2Person draws each prop (same CAMS numbers as V2Person.tsx)."""
import json
from pathlib import Path
OUT = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-2")
A = lambda line, word, **k: dict({"line": line, "word": word}, **k)
CAMS = {"s1b": (1.3, 461, 1081), "s2a": (1.55, 677, 1053), "s3a": (1.5, 500, 1337),
        "s4a": (1.4, 646, 1336), "s5a": (1.2, 542, 1217)}
def world(sid, sx, sy):
    z, cx, cy = CAMS[sid]
    return round(cx + (sx - 540) / z), round(cy + (sy - 960) / z)
def tgt(sid, sx, sy):
    x, y = world(sid, sx, sy)
    return {"id": "tg", "type": "chip", "x": x, "y": y, "args": {"text": " ", "fill": "rgba(0,0,0,0)"}}
OFF = {"id": "beat", "type": "chip", "x": -3000, "y": -3000, "args": {"text": " ", "fill": "#000"}}
kit = {
 "scenes": {
  "desk": {"set": "office", "set_args": {}, "actors": [], "props": [OFF],
           "events": [{"prop": "beat", "act": "show", "at": A("l1", "pages")},
                      {"prop": "beat", "act": "show", "at": A("l5", "January")}]},
  "docs": {"set": "office", "set_args": {}, "actors": [], "props": [OFF],
           "events": [{"prop": "beat", "act": "show", "at": A("l1", "cap")},
                      {"prop": "beat", "act": "show", "at": A("l1", "reply")},
                      {"prop": "beat", "act": "show", "at": A("l2", "matter")},
                      {"prop": "beat", "act": "show", "at": A("l2", "generative")},
                      {"prop": "beat", "act": "show", "at": A("l3", "privilege")},
                      {"prop": "beat", "act": "show", "at": A("l4", "contract")}]},
  "rfi": {"set": "office", "set_args": {},
          "actors": [{"id": "o", "cast": "official", "x": 300, "y": 1500, "facing": 1, "emotion": "neutral"}],
          "props": [tgt("s1b", 560, 640)],
          "events": [{"actor": "o", "gesture": "present", "at": A("l1", "court"), "target": "prop:tg.center"}]},
  "firm": {"set": "office", "set_args": {},
           "actors": [{"id": "r", "cast": "reader", "x": 780, "y": 1500, "facing": -1, "emotion": "neutral"}],
           "props": [tgt("s2a", 480, 520)],
           "events": [{"actor": "r", "gesture": "point", "at": A("l2", "describe"), "target": "prop:tg.center"}]},
  "file": {"set": "office", "set_args": {},
           "actors": [{"id": "r", "cast": "reader", "x": 360, "y": 1500, "facing": 1, "emotion": "neutral"}],
           "props": [tgt("s3a", 600, 925)],
           "events": [{"actor": "r", "gesture": "reach", "at": A("l3", "protects"), "target": "prop:tg.center"}]},
  "terms": {"set": "office", "set_args": {},
            "actors": [{"id": "o", "cast": "official", "x": 760, "y": 1500, "facing": -1, "emotion": "neutral"}],
            "props": [tgt("s4a", 360, 990)],
            "events": [{"actor": "o", "gesture": "look", "at": A("l4", "Department"), "target": "prop:tg.center"},
                       {"actor": "o", "gesture": "headshake", "at": A("l4", "not")}]},
  "reply": {"set": "office", "set_args": {"easel_x": 2600},
            "actors": [{"id": "r", "cast": "reader", "x": 300, "y": 1500, "facing": 1, "emotion": "neutral"}],
            "props": [OFF],
            "events": [{"actor": "r", "gesture": "walk", "at": A("l5", "move"), "to_x": 520}]},
 },
 "shots": {
  "s1a": {"scene": "desk", "component": "V2Stack"},
  "s1b": {"scene": "rfi", "component": "V2Person"},
  "s1c": {"scene": "docs", "component": "V2Doc"},
  "s2a": {"scene": "firm", "component": "V2Person"},
  "s2b": {"scene": "docs", "component": "V2Doc"},
  "s2c": {"scene": "docs", "component": "V2Doc"},
  "s3a": {"scene": "file", "component": "V2Person"},
  "s3b": {"scene": "docs", "component": "V2Doc"},
  "s4a": {"scene": "terms", "component": "V2Person"},
  "s4b": {"scene": "docs", "component": "V2Doc"},
  "s5a": {"scene": "reply", "component": "V2Person"},
  "s5b": {"scene": "desk", "component": "V2Stack"},
 },
 "captions": True, "tag": "",
 "grade": {"warmth": 0.06, "vignette": 0.45, "grain": 0.05, "bloom": 0.35},
}
(OUT / "kit.json").write_text(json.dumps(kit, indent=1) + "\n")
print("kit written", {k: v["props"][0]["x"] for k, v in kit["scenes"].items()})
