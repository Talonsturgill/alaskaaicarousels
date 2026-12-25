#!/usr/bin/env python3
"""Line 5's burned caption card reads 'Still, 7.7 miles' from 'Still' to the end of 'miles' (debate look-1,
s5-a). The kit has no caption override field (kit.json carries only `captions: true|false`), and its cards
are built from film.json's word texts, so after every `video_kit.py prep` this rewrites the display text of
'seven point seven' in film.json to '7.7' plus two empty words (SVG collapses the spaces). Word times are
untouched, and the custom shots read line 5's cues by word position, never by text."""
import json, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("film.json"))
f = json.loads(p.read_text())
lt = next(l for l in f["timing"]["lines"] if l["line_id"] == "l5")
ws = [w["w"] for w in lt["words"]]
if ws[1:4] == ["7.7", "", ""] and "about two miles" in [w["w"] for l in f["timing"]["lines"] for w in l["words"]]:
    print("already rewritten"); sys.exit(0)
assert [w.lower().strip(",.") for w in ws[1:4]] == ["seven", "point", "seven"], ws[:6]
lt["words"][1]["w"], lt["words"][2]["w"], lt["words"][3]["w"] = "7.7", "", ""
# line 3: keep "about two miles" on one card (debate look-1, kit.json item), which also keeps "the West
# Foreland." whole on the next card
l3 = next(l for l in f["timing"]["lines"] if l["line_id"] == "l3")
w3 = [w["w"] for w in l3["words"]]
i = w3.index("about")
assert w3[i + 1:i + 3] == ["two", "miles"], w3
l3["words"][i]["w"], l3["words"][i + 1]["w"], l3["words"][i + 2]["w"] = "about two miles", "", ""
p.write_text(json.dumps(f))
print("line 5 caption words:", [w["w"] for w in lt["words"]][:6], "line 3:", [w["w"] for w in l3["words"]][i:i + 4])
