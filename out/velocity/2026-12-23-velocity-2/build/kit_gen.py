import json
from pathlib import Path
OUT = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-2")
A = lambda line, word, **k: dict({"line": line, "word": word}, **k)
kit = {
 "scenes": {
  "desk": {"set": "office", "set_args": {}, "actors": [],
           "props": [{"id": "beat", "type": "chip", "x": -3000, "y": -3000, "args": {"text": " ", "fill": "#000"}}],
           "events": [{"prop": "beat", "act": "show", "at": A("l1", "pages")},
                      {"prop": "beat", "act": "show", "at": A("l5", "January")}]},
  "rfi": {"set": "office", "set_args": {},
          "actors": [{"id": "o", "cast": "official", "x": 330, "facing": 1, "emotion": "neutral"}],
          "props": [{"id": "rfi", "type": "notice", "x": 740, "y": 700,
                     "args": {"ref": "STATE OF ALASKA, DEPT OF LAW", "title": "REQUEST FOR INFORMATION",
                              "subtitle": "Torts and employment claims outside counsel",
                              "rows": ["Issued December 23rd", "Responses may not exceed 20 pages", "Excluding attachments", "Civil Division"]}}],
          "events": [{"prop": "rfi", "act": "cascade", "at": A("l1", "pitch")},
                     {"actor": "o", "gesture": "present", "at": A("l1", "court"), "target": "prop:rfi.center"},
                     {"prop": "rfi", "act": "highlight", "at": A("l1", "cap"), "args": {"row": 2}},
                     {"prop": "rfi", "act": "mark", "at": A("l1", "reply"), "args": {"row": 3}}]},
  "firm": {"set": "office", "set_args": {},
           "actors": [{"id": "r", "cast": "reader", "x": 320, "facing": 1, "emotion": "worried"}],
           "props": [{"id": "q", "type": "notice", "x": 740, "y": 700,
                      "args": {"ref": "RFI, OUTSIDE COUNSEL", "title": "YOUR TECHNOLOGY",
                               "subtitle": "One question on the form",
                               "rows": ["Describe your use of technology", "E-discovery tools", "Matter management systems", "Client confidentiality and privilege"]}},
                     {"id": "ai", "type": "chip", "x": 760, "y": 1040, "args": {"text": "GENERATIVE AI", "fill": "#c0392b"}}],
           "events": [{"actor": "r", "gesture": "point", "at": A("l2", "describe"), "target": "prop:q.row1"},
                      {"prop": "q", "act": "highlight", "at": A("l2", "technology"), "args": {"row": 1}},
                      {"prop": "q", "act": "mark", "at": A("l2", "matter"), "args": {"row": 3}},
                      {"prop": "ai", "act": "show", "at": A("l2", "generative")},
                      {"actor": "r", "gesture": "walk", "at": A("l5", "move"), "to_x": 620}]},
  "file": {"set": "office", "set_args": {},
           "actors": [{"id": "r", "cast": "reader", "x": 360, "facing": 1, "emotion": "neutral"}],
           "props": [{"id": "cf", "type": "notice", "x": 740, "y": 720,
                      "args": {"ref": "OUTSIDE COUNSEL", "title": "CLIENT FILE", "subtitle": "Illustration",
                               "rows": ["Client communications", "Legal advice", "Case strategy"]}}],
           "events": [{"actor": "r", "gesture": "reach", "at": A("l3", "protects"), "target": "prop:cf.center"},
                      {"prop": "cf", "act": "stamp", "at": A("l3", "privilege"), "args": {"text": "PRIVILEGED", "sub": "CLIENT FILE", "rot": -8, "x": 270, "y": 118}}]},
  "terms": {"set": "office", "set_args": {},
            "actors": [{"id": "o", "cast": "official", "x": 780, "facing": -1, "emotion": "neutral"}],
            "props": [{"id": "terms", "type": "notice", "x": 330, "y": 700,
                       "args": {"ref": "STATE OF ALASKA, DEPT OF LAW", "title": "TERMS OF THIS REQUEST",
                                "subtitle": "Request for information only",
                                "rows": ["Information gathering", "Form revised February 2024", "Civil Division"]}}],
            "events": [{"actor": "o", "gesture": "turn", "at": A("l4", "Department")},
                       {"actor": "o", "gesture": "headshake", "at": A("l4", "not")},
                       {"prop": "terms", "act": "stamp", "at": A("l4", "contract"), "args": {"text": "NOT BINDING", "sub": "NO AWARD PROMISED", "rot": -6, "x": 270, "y": 118}}]}
 },
 "shots": {
  "s1a": {"scene": "desk", "component": "V2Stack"},
  "s1b": {"scene": "rfi", "subject": "actor:o.chest"},
  "s1c": {"scene": "rfi", "subject": "prop:rfi.center", "camera": [{"dy": 170}]},
  "s2a": {"scene": "firm", "subject": "actor:r.chest"},
  "s2b": {"scene": "firm", "subject": "prop:q.center", "camera": [{"dy": 170}]},
  "s2c": {"scene": "firm", "subject": "prop:ai.center"},
  "s3a": {"scene": "file", "subject": "actor:r.chest", "angle": "high"},
  "s3b": {"scene": "file", "subject": "prop:cf.center", "camera": [{"dy": 170}]},
  "s4a": {"scene": "terms", "subject": "actor:o.chest"},
  "s4b": {"scene": "terms", "subject": "prop:terms.center", "camera": [{"dy": 170}]},
  "s5a": {"scene": "firm", "subject": "actor:r.chest"},
  "s5b": {"scene": "desk", "component": "V2Stack"}
 },
 "captions": True, "tag": "ILLUSTRATION",
 "grade": {"warmth": 0.06, "vignette": 0.45, "grain": 0.05, "bloom": 0.35}
}
(OUT / "kit.json").write_text(json.dumps(kit, indent=1) + "\n")
print("kit written")
