import json
from pathlib import Path
OUT = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-1")
A = lambda line, word, **k: dict({"line": line, "word": word}, **k)
HID = {"id": "beat", "type": "chip", "x": -3000, "y": -3000, "args": {"text": " ", "fill": "#000", "overhead": {"x": -3000, "y": -3000, "rot": 0, "s": 1}}}
kit = {
 "scenes": {
  "card": {"set": "office", "set_args": {}, "actors": [], "props": [HID],
           "events": [{"prop": "beat", "act": "show", "at": A("l1", "31st")},
                      {"prop": "beat", "act": "show", "at": A("l1", "2027")},
                      {"prop": "beat", "act": "show", "at": A("l2", "valid")},
                      {"prop": "beat", "act": "show", "at": A("l3", "culture")},
                      {"prop": "beat", "act": "show", "at": A("l4", "postmarked")},
                      {"prop": "beat", "act": "show", "at": A("l4", "nine")},
                      {"prop": "beat", "act": "show", "at": A("l4", "December")},
                      {"prop": "beat", "act": "show", "at": A("l5", "thousands")}]},
  "studio": {"set": "office", "set_args": {},
             "actors": [{"id": "a", "cast": "reader", "x": 290, "facing": 1, "emotion": "neutral", "y": 1330}],
             "props": [{"id": "entry", "type": "notice", "x": 520, "y": 700,
                        "args": {"ref": "OFFICE OF THE GOVERNOR", "title": "HOLIDAY CARD ENTRY",
                                 "subtitle": "First annual competition",
                                 "rows": ["Open December 22nd", "Close December 31st", "Art for the 2027 card", "Mail or digital entry"]}}],
             "events": [{"prop": "entry", "act": "cascade", "at": A("l1", "last")},
                        {"actor": "a", "gesture": "reach", "at": A("l1", "artists"), "target": "prop:entry.row2"},
                        {"prop": "entry", "act": "highlight", "at": A("l1", "enter"), "args": {"row": 2}}]},
  "rules": {"set": "office", "set_args": {"easel_x": 340},
            "actors": [{"id": "o", "cast": "official", "x": 610, "facing": -1, "emotion": "neutral", "y": 1330}],
            "props": [{"id": "rules", "type": "notice", "x": 120, "y": 700,
                       "args": {"ref": "OFFICE OF THE GOVERNOR", "title": "HOLIDAY CARD RULES",
                                "subtitle": "First annual competition",
                                "rows": ["Submissions open December 22nd", "AI art is prohibited", "Not a valid entry", "PDF, JPG or PNG files"]}}],
            "events": [{"prop": "rules", "act": "cascade", "at": A("l2", "but")},
                       {"actor": "o", "gesture": "point", "at": A("l2", "rules"), "target": "prop:rules.row2"},
                       {"prop": "rules", "act": "highlight", "at": A("l2", "prohibited"), "args": {"row": 2}},
                       {"prop": "rules", "act": "mark", "at": A("l2", "considered"), "args": {"row": 3}}]},
  "guide": {"set": "office", "set_args": {"easel_x": 340},
            "actors": [{"id": "a", "cast": "reader", "x": 610, "facing": -1, "emotion": "neutral", "y": 1330}],
            "props": [{"id": "guide", "type": "notice", "x": 120, "y": 700,
                       "args": {"ref": "HOLIDAY CARD COMPETITION", "title": "GUIDELINES",
                                "subtitle": "What the art should do",
                                "rows": ["Speak to Alaskan culture", "And Alaskan values", "Fit the card's shape", "No AI art"]}}],
            "events": [{"actor": "a", "gesture": "point", "at": A("l3", "guidelines"), "target": "prop:guide.row1"},
                       {"prop": "guide", "act": "highlight", "at": A("l3", "itself"), "args": {"row": 1}}]},
  "pick": {"set": "office", "set_args": {},
           "actors": [{"id": "o", "cast": "official", "x": 180, "facing": 1, "emotion": "neutral", "y": 1330}],
           "props": [{"id": "map", "type": "map", "x": 510, "y": 780, "args": {"w": 460}}],
           "events": [{"actor": "o", "gesture": "walk", "at": A("l5", "governor"), "to_x": 400},
                      {"actor": "o", "gesture": "present", "at": A("l5", "select"), "target": "prop:map.center"},
                      {"prop": "map", "act": "draw", "at": A("l5", "statewide")}]}
 },
 "shots": {
  "s1a": {"scene": "card", "component": "V1Card", "angle": "front"},
  "s1b": {"scene": "studio", "subject": "prop:entry.row2"},
  "s1c": {"scene": "card", "component": "V1Card", "angle": "front"},
  "s2a": {"scene": "rules", "subject": "actor:o.chest"},
  "s2b": {"scene": "rules", "subject": "prop:rules.row4.mid"},
  "s2c": {"scene": "card", "component": "V1Reject", "angle": "front"},
  "s3a": {"scene": "guide", "subject": "prop:guide.row1.end"},
  "s3b": {"scene": "card", "component": "V1Card", "angle": "front"},
  "s4a": {"scene": "card", "component": "V1Mail", "angle": "front"},
  "s4b": {"scene": "card", "component": "V1Mail", "angle": "front"},
  "s4c": {"scene": "card", "component": "V1Card", "angle": "front"},
  "s5a": {"scene": "pick", "subject": "prop:map.center"},
  "s5b": {"scene": "card", "component": "V1Card", "angle": "front"}
 },
 "captions": True, "tag": "ILLUSTRATION",
 "grade": {"warmth": 0.07, "vignette": 0.45, "grain": 0.05, "bloom": 0.35}
}
(OUT / "kit.json").write_text(json.dumps(kit, indent=1) + "\n")
print("kit written")
