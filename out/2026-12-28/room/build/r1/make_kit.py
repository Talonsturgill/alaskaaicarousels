import json
B = "/home/user/alaskaaicarousels/out/2026-12-28/room/build"
def at(line, word, off=None):
    d = {"line": f"l{line+1}", "word": word}
    if off: d["offset_s"] = off
    return d
# one hidden trigger per board shot, keyed to the word that acts in it (real word times)
trig = [("Sixty-nine", 0, None), ("Alaska", 0, -0.1), ("draft", 0, None), ("Healy", 1, None), ("thirty-eight", 1, 0.45),
        ("twice", 1, 0.05), ("Super", 2, None), ("controls", 2, None), ("never", 3, None), ("January", 4, None)]
board = {"set": "office", "set_args": {}, "actors": [],
         "props": [{"id": f"t{i}", "type": "chip", "x": -3000, "y": -3000, "args": {"text": "."}} for i in range(len(trig))],
         "events": [{"prop": f"t{i}", "act": "show", "at": at(l, w, o)} for i, (w, l, o) in enumerate(trig)]}
comment = {"set": "office", "set_args": {}, "actors": [{"id": "r", "cast": "reader", "x": 230, "facing": 1, "emotion": "neutral", "speaks": False}],
           "props": [], "events": [{"actor": "r", "gesture": "tap", "at": at(4, "write")}]}
kit = {"scenes": {"board": board, "comment": comment}, "shots": {},
       "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": 0.02, "vignette": 0.45, "grain": 0.05, "bloom": 0.3}}
plan = json.load(open("/home/user/alaskaaicarousels/out/2026-12-28/room/scene_plan.json"))
CAM_R = json.load(open(B + "/cam_r.json"))
for b in plan["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            sid = s["shot_id"]
            if sid == "s5-a": kit["shots"][sid] = {"scene": "comment", "component": "V147Grid", "camera": CAM_R}
            else: kit["shots"][sid] = {"scene": "board", "component": "V147Grid"}
json.dump(kit, open(B + "/kit.json", "w"), indent=1)
print(len(kit["shots"]), sorted(kit["shots"]))
