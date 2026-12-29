import json
B = "/home/user/alaskaaicarousels/out/2026-12-28/room/build"
def at(line, word, off=None):
    d = {"line": f"l{line+1}", "word": word}
    if off: d["offset_s"] = off
    return d
trig = [("Sixty-nine", 0, 0.3), ("Alaska", 0, 0.2), ("Healy", 1, 0.05), ("thirty-eight", 1, 0.45), ("twice", 1, 0.05),
        ("controls", 2, 0.05), ("conditions", 2, 0.1), ("list", 3, 0.1), ("January", 4, 0.05)]
board = {"set": "office", "set_args": {}, "actors": [],
         "props": [{"id": f"t{i}", "type": "chip", "x": -3000, "y": -3000, "args": {"text": "."}} for i in range(len(trig))],
         "events": [{"prop": f"t{i}", "act": "show", "at": at(l, w, o)} for i, (w, l, o) in enumerate(trig)]}
def actor_scene(aid, cast, events, facing=1):
    return {"set": "office", "set_args": {}, "actors": [{"id": aid, "cast": cast, "x": 230, "facing": facing, "emotion": "neutral", "speaks": False}],
            "props": [], "events": events}
cam_o = [{"framing": "medium wide", "subject": "actor:o.chest", "dx": 215, "dy": 120}]
cam_r = [{"framing": "medium wide", "subject": "actor:r.chest", "dx": 215, "dy": 120}]
kit = {"scenes": {
    "board": board,
    "doc": actor_scene("o", "official", [{"actor": "o", "gesture": "present", "at": at(0, "rule", 0.1)}]),
    "doc2": actor_scene("o", "official", [{"actor": "o", "gesture": "talk", "at": at(2, "says", 0.05)}], -1),
    "defs": actor_scene("o", "official", [{"actor": "o", "gesture": "shrug", "at": at(3, "never", 0.1)}]),
    "comment": actor_scene("r", "reader", [{"actor": "r", "gesture": "tap", "at": at(4, "write", 0.1)}]),
  },
  "shots": {},
  "captions": True, "tag": "ILLUSTRATION",
  "grade": {"warmth": 0.02, "vignette": 0.45, "grain": 0.05, "bloom": 0.3}}
plan = json.load(open("/home/user/alaskaaicarousels/out/2026-12-28/room/scene_plan.json"))
for b in plan["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            sc = s.get("scene")
            sid = s["shot_id"]
            if sid in ("s1-c",): kit["shots"][sid] = {"scene": "doc", "component": "V147Grid", "camera": cam_o}
            elif sid == "s3-a": kit["shots"][sid] = {"scene": "doc2", "component": "V147Grid", "camera": [{"framing": "medium wide", "subject": "actor:o.chest", "dx": -215, "dy": 120}]}
            elif sid == "s4-b": kit["shots"][sid] = {"scene": "defs", "component": "V147Grid", "camera": cam_o}
            elif sid == "s5-a": kit["shots"][sid] = {"scene": "comment", "component": "V147Grid", "camera": cam_r}
            else: kit["shots"][sid] = {"scene": "board", "component": "V147Grid"}
json.dump(kit, open(B + "/kit.json", "w"), indent=1)
print(len(kit["shots"]))
