import json
chip = lambda i, x=-3000, y=-3000: {"id": i, "type": "chip", "x": x, "y": y, "args": {"text": " ", "fill": "#000"}}
ev = lambda line, word: {"prop": "beat", "act": "show", "at": {"line": line, "word": word}}
scenes = {
  "gulf": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
           "events": [ev("l1", "12"), ev("l1", "AI"), ev("l1", "Alaska"), ev("l1", "floor")]},
  "wheelhouse": {"set": "v141wheelhouse", "set_args": {}, 
           "actors": [{"id": "d", "cast": "deckhand", "x": 440, "facing": 1, "emotion": "neutral"}],
           "props": [chip("beat"), chip("screen", 700, -450)],
           "events": [{"actor": "d", "gesture": "tap", "at": {"line": "l2", "word": "get"}, "target": "prop:screen.center", "hold_s": 1.2},
                      ev("l6", "30"),
                      {"actor": "d", "gesture": "tap", "at": {"line": "l6", "word": "fish"}, "target": "prop:screen.center", "hold_s": 1.6},
                      ev("l6", "protect")]},
  "plotter": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")], "events": [{"prop": "beat", "act": "show", "at": {"line": "l2", "word": "sonar", "offset_s": 0.25}}]},
  "grid": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
           "events": [ev("l2", "30"), ev("l3", "95"), ev("l4", "calls"), ev("l4", "94"), ev("l5", "78")]},
  "bank": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
           "events": [ev("l3", "locations"), ev("l4", "hides"), ev("l5", "error"), ev("l5", "rock"),
                      ev("l6", "print"), ev("l6", "78"), ev("l6", "rock")]},
}
comp = {"gulf": "V141GulfRelief", "wheelhouse": "V141Wheelhouse", "plotter": "V141Plotter", "grid": "V141CellGrid", "bank": "V141Bank"}
plan = json.load(open('/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json'))
shots = {}
for b in plan["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            shots[s["shot_id"]] = {"scene": s["scene"], "component": comp[s["scene"]]}
kit = {"scenes": scenes, "shots": shots, "captions": True, "tag": "",
       "grade": {"warmth": 0.02, "vignette": 0.4, "grain": 0.04, "bloom": 0.3}}
json.dump(kit, open('/home/user/alaskaaicarousels/out/2026-12-23/reel/kit.json', 'w'), indent=1)
print(len(shots))
