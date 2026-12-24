import json
from pathlib import Path
OUT = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-3")
A = lambda line, word, **k: dict({"line": line, "word": word}, **k)
HID = lambda pid: {"id": pid, "type": "chip", "x": -3000, "y": -3000, "args": {"text": " ", "fill": "#000"}}
kit = {
 "scenes": {
  "card": {"set": "office", "set_args": {}, "actors": [], "props": [HID("beat")],
           "events": [{"prop": "beat", "act": "show", "at": A("l1", "nineteen")},
                      {"prop": "beat", "act": "show", "at": A("l5", "less")},
                      {"prop": "beat", "act": "show", "at": A("l5", "five")}]},
  "lane": {"set": "office", "set_args": {},
           "actors": [{"id": "r", "cast": "reader", "x": 250, "facing": 1, "emotion": "neutral"}],
           "props": [{"id": "podpt", "type": "chip", "x": 750, "y": -430, "args": {"text": " ", "fill": "#000"}}],
           "events": [{"actor": "r", "gesture": "walk", "at": A("l1", "travelers"), "to_x": 540},
                      {"actor": "r", "gesture": "reach", "at": A("l3", "prove"), "target": "prop:podpt.center"},
                      {"actor": "r", "gesture": "look", "at": A("l4", "check"), "target": "prop:podpt.center"}]},
  "price": {"set": "office", "set_args": {}, "actors": [],
            "props": [{"id": "sheet", "type": "notice", "x": 540, "y": 700,
                       "args": {"ref": "CLEAR+ MEMBERSHIP", "title": "LISTED PRICE", "subtitle": "From CLEAR's own website",
                                "rows": ["CLEAR+ membership", "$219 annually", "Over 150 lanes, 65 airports"]}}],
            "events": [{"prop": "sheet", "act": "cascade", "at": A("l1", "pay")},
                       {"prop": "sheet", "act": "highlight", "at": A("l1", "listed"), "args": {"row": 2}}]},
  "notice": {"set": "office", "set_args": {},
             "actors": [{"id": "o", "cast": "official", "x": 300, "facing": 1, "emotion": "neutral"}],
             "props": [{"id": "launch", "type": "notice", "x": 2600, "y": 700,
                        "args": {"ref": "ALASKA INTERNATIONAL AIRPORT SYSTEM", "title": "LAUNCH OF CLEAR",
                                 "subtitle": "Ted Stevens Anchorage International Airport",
                                 "rows": ["The company's first in Alaska", "South Terminal checkpoint", "Dedicated CLEAR+ lanes"]}}],
             "events": [{"prop": "launch", "act": "cascade", "at": A("l2", "airport")},
                        {"actor": "o", "gesture": "present", "at": A("l2", "open"), "target": "prop:launch.center"}]},
  "map": {"set": "office", "set_args": {}, "actors": [],
          "props": [{"id": "ak", "type": "map", "x": 90, "y": 520, "args": {"w": 900}}],
          "events": [{"prop": "ak", "act": "draw", "at": A("l2", "first")},
                     {"prop": "ak", "act": "pin", "at": A("l2", "Alaska"), "args": {"place": "Anchorage", "label": "ANCHORAGE"}}]},
  "route": {"set": "office", "set_args": {}, "actors": [],
            "props": [{"id": "route", "type": "notice", "x": 540, "y": 700,
                       "args": {"ref": "SOUTH TERMINAL CHECKPOINT", "title": "A MEMBER'S ROUTE", "subtitle": "Illustration",
                                "rows": ["1. CLEAR+ lane, identity", "2. TSA screening", "Every passenger screened"]}}],
            "events": [{"prop": "route", "act": "mark", "at": A("l3", "lanes"), "args": {"row": 1}},
                       {"prop": "route", "act": "highlight", "at": A("l3", "TSA"), "args": {"row": 2}}]},
  "face": {"set": "office", "set_args": {}, "actors": [], "props": [HID("fbeat")],
           "events": [{"prop": "fbeat", "act": "show", "at": A("l4", "face")}]},
  "rate": {"set": "office", "set_args": {},
           "actors": [{"id": "r", "cast": "reader", "x": 300, "facing": 1, "emotion": "neutral"}],
           "props": [{"id": "rate", "type": "notice", "x": 2600, "y": 700,
                      "args": {"ref": "CLEAR+ DISCOUNTED RATE", "title": "WHO PAYS LESS", "subtitle": "CLEAR's own terms",
                               "rows": ["Military service members", "Government employees", "$125 a year"]}}],
           "events": [{"actor": "r", "gesture": "point", "at": A("l5", "military"), "target": "prop:rate.row1"},
                      {"prop": "rate", "act": "highlight", "at": A("l5", "members"), "args": {"row": 1}},
                      {"prop": "rate", "act": "mark", "at": A("l5", "government"), "args": {"row": 2}}]}
 },
 "shots": {
  "s1a": {"scene": "card", "component": "V3Card"},
  "s1b": {"scene": "lane", "subject": "actor:r.chest", "component": "V3Pod"},
  "s1c": {"scene": "price", "subject": "prop:sheet.center", "component": "V3Sheet"},
  "s2a": {"scene": "notice", "subject": "actor:o.chest", "camera": [{"dx": 130}], "component": "V3Sheet"},
  "s2b": {"scene": "map", "subject": "prop:ak.center", "angle": "front", "camera": [{"dx": 90}]},
  "s3a": {"scene": "lane", "subject": "actor:r.chest", "component": "V3Pod"},
  "s3b": {"scene": "route", "subject": "prop:route.center", "component": "V3Sheet"},
  "s4a": {"scene": "lane", "subject": "actor:r.chest", "component": "V3Pod"},
  "s4b": {"scene": "face", "component": "V3Face"},
  "s5a": {"scene": "rate", "subject": "actor:r.chest", "camera": [{"dx": 130}], "component": "V3Sheet"},
  "s5b": {"scene": "card", "component": "V3Card"}
 },
 "captions": True, "tag": "ILLUSTRATION",
 "grade": {"warmth": 0.04, "vignette": 0.45, "grain": 0.05, "bloom": 0.35}
}
(OUT / "kit.json").write_text(json.dumps(kit, indent=1) + "\n")
print("kit written")
