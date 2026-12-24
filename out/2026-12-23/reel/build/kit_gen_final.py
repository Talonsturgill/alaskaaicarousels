import json
# No.141 final kit (render stage): the plotter's invisible target chips drawn at 0.01 scale (no dark pill),
# the s6-a lean and tap aimed short of the cell's rock edge. Written to kit_final.json; kit_r2.json kept.
# No.141 r2 kit: every shot's peak word has a scene event, components draw everything.
chip = lambda i, x=-3000, y=-3000, sc=None: dict({"id": i, "type": "chip", "x": x, "y": y, "args": {"text": " ", "fill": "#000"}}, **({"scale": sc} if sc else {}))
ev = lambda line, word, off=None: {"prop": "beat", "act": "show", "at": dict({"line": line, "word": word}, **({"offset_s": off} if off else {}))}
scenes = {
  "bank": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
           "events": [ev("l1", "12"), ev("l4", "evenly"), ev("l5", "more"), ev("l6", "print"), ev("l6", "78")]},
  "gulf": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
           "events": [ev("l1", "AI"), ev("l1", "Alaska"), ev("l1", "floor")]},
  "wheelhouse": {"set": "v141wheelhouse", "set_args": {},
           "actors": [{"id": "d", "cast": "deckhand", "x": 440, "facing": 1, "emotion": "neutral"}],
           "props": [chip("beat"), chip("screen", 700, -450, 0.01), chip("edge", 676, -444, 0.01)],
           "events": [{"actor": "d", "gesture": "tap", "at": {"line": "l2", "word": "get"}, "target": "prop:screen.center", "hold_s": 1.2},
                      ev("l6", "cell"),
                      {"actor": "d", "gesture": "lean", "at": {"line": "l6", "word": "cell"}, "target": "prop:edge.center", "hold_s": 2.0},
                      {"actor": "d", "gesture": "tap", "at": {"line": "l6", "word": "fish"}, "target": "prop:edge.center", "hold_s": 1.3},
                      ev("l6", "protect")]},
  "plotter": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
              "events": [ev("l2", "sonar", 0.25)]},
  "grid": {"set": "office", "set_args": {}, "actors": [], "props": [chip("beat")],
           "events": [ev("l2", "30"), ev("l3", "95"), ev("l3", "similar"), ev("l4", "calls"), ev("l4", "94"),
                      ev("l5", "78"), ev("l5", "rock")]},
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
json.dump(kit, open('/home/user/alaskaaicarousels/out/2026-12-23/reel/kit_final.json', 'w'), indent=1)
print(len(shots))
