"""Round 2 kit for 2026-12-23-velocity-1. Every shot is a custom component except the World layer
inside V1Pick; each scene carries a hidden chip whose show events are the peaks the engine needs."""
import json
from pathlib import Path
OUT = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-1")
A = lambda line, word, **k: dict({"line": line, "word": word}, **k)


def hid():
    return {"id": "beat", "type": "chip", "x": -3000, "y": -3000,
            "args": {"text": " ", "fill": "#000", "overhead": {"x": -3000, "y": -3000, "rot": 0, "s": 1}}}


def scene(words):
    return {"set": "office", "set_args": {}, "actors": [], "props": [hid()],
            "events": [{"prop": "beat", "act": "show", "at": A(l, w)} for l, w in words]}


kit = {
 "scenes": {
  "desk": scene([("l1", "31st"), ("l1", "without"), ("l5", "thousands")]),
  "card": scene([("l1", "2027"), ("l1", "holiday"), ("l3", "culture"), ("l3", "values"), ("l3", "alaska")]),
  "notice": scene([("l1", "last"), ("l1", "enter"), ("l3", "guidelines"), ("l3", "ask")]),
  "tray": scene([("l2", "sent"), ("l2", "time"), ("l2", "considered"), ("l2", "valid")]),
  "mail": scene([("l4", "postmarked"), ("l4", "close"), ("l4", "december"), ("l4", "mail")]),
  "pick": {"set": "office", "set_args": {"easel_x": 2600},
           "actors": [{"id": "o", "cast": "official", "x": 720, "facing": -1, "emotion": "neutral", "y": 1330}],
           "props": [{"id": "map", "type": "map", "x": 690, "y": 450, "args": {"w": 260}}],
           "events": [{"actor": "o", "gesture": "look", "at": A("l5", "governor's"), "target": "prop:map.center"},
                      {"actor": "o", "gesture": "holdup", "at": A("l5", "pick")},
                      {"prop": "map", "act": "draw", "at": A("l5", "statewide")}]},
 },
 "shots": {
  "s1a": {"scene": "desk", "component": "V1Card", "angle": "front"},
  "s1b": {"scene": "notice", "component": "V1Notice", "angle": "front"},
  "s1c": {"scene": "card", "component": "V1Card", "angle": "front"},
  "s2a": {"scene": "tray", "component": "V1Reject", "angle": "front"},
  "s2b": {"scene": "tray", "component": "V1Reject", "angle": "front"},
  "s3a": {"scene": "notice", "component": "V1Notice", "angle": "front"},
  "s3b": {"scene": "card", "component": "V1Card", "angle": "front"},
  "s4a": {"scene": "mail", "component": "V1Mail", "angle": "front"},
  "s4b": {"scene": "mail", "component": "V1Mail", "angle": "front"},
  "s4c": {"scene": "mail", "component": "V1Mail", "angle": "front"},
  "s5a": {"scene": "pick", "component": "V1Pick", "subject": "actor:o.medium", "angle": "front",
          "camera": [{"at": {"line": "l5", "word": "but"}, "framing": "wide", "subject": "actor:o.medium"}, {"at": {"line": "l5", "word": "thousands"}, "framing": "wide", "subject": "actor:o.medium"}]},
  "s5b": {"scene": "desk", "component": "V1Card", "angle": "front"},
 },
 "captions": True, "tag": "",
 "grade": {"warmth": 0.07, "vignette": 0.4, "grain": 0.05, "bloom": 0.3},
}
(OUT / "kit.json").write_text(json.dumps(kit, indent=1) + "\n")
print("kit written")
