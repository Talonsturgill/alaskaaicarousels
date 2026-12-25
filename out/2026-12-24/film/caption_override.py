#!/usr/bin/env python3
"""Line 5's burned caption card reads 'Still, 7.7 miles' from 'Still' to the end of 'miles' (debate look-1,
s5-a). The kit has no caption override field (kit.json carries only `captions: true|false`), and its cards
are built from film.json's word texts, so after every `video_kit.py prep` this rewrites the display text of
'seven point seven' in film.json to '7.7' plus two empty words (SVG collapses the spaces). Word times are
untouched, and the custom shots read line 5's cues by word position, never by text."""
import json, re, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("film.json"))
f = json.loads(p.read_text())
lt = next(l for l in f["timing"]["lines"] if l["line_id"] == "l5")
ws = [w["w"] for w in lt["words"]]
if ws[1:4] != ["7.7", "", ""]:  # each rewrite runs once, so a partly rewritten film.json is finished, not refused
    assert [w.lower().strip(",.") for w in ws[1:4]] == ["seven", "point", "seven"], ws[:6]
    lt["words"][1]["w"], lt["words"][2]["w"], lt["words"][3]["w"] = "7.7", "", ""
# line 3: keep "about two miles" on one card (debate look-1, kit.json item), which also keeps "the West
# Foreland." whole on the next card
l3 = next(l for l in f["timing"]["lines"] if l["line_id"] == "l3")
w3 = [w["w"] for w in l3["words"]]
i = next(k for k, w in enumerate(w3) if w.startswith("about"))
if w3[i] != "about two miles":
    assert w3[i + 1:i + 3] == ["two", "miles"], w3
    l3["words"][i]["w"], l3["words"][i + 1]["w"], l3["words"][i + 2]["w"] = "about two miles", "", ""
# line 3: "West Foreland." whole on one card (fact-checker look-2 f2), and no card wider than the safe
# zone (judge look-2 T4: the one-card "off the West Foreland." ran x 88 to 932). The kit draws a card as one
# text line, so the break is two cards: "off the" then "West Foreland." (14 characters, x 241 to 779).
# The empty words sit before the place name (a trailing empty word after the full stop made an empty card
# from 15.56 s to 17.02 s), and slot 15 takes West's start so the place name lands on "West".
# Slot 14 keeps West's times, so its end is still Foreland's start (V143Map keys its pulse on it).
j = next(k for k, w in enumerate(w3) if k > i and w.startswith("off"))
if w3[j:j + 4] != ["off the", "", "", "West Foreland."]:
    if w3[j] == "off the West Foreland.":  # the APPLY-3 merge
        assert w3[j + 1:j + 4] == ["", "", ""], w3
    else:
        assert [w.strip(".") for w in w3[j:j + 4]] == ["off", "the", "West", "Foreland"], w3
    for k, t in enumerate(["off the", "", "", "West Foreland."]):
        l3["words"][j + k]["w"] = t
    l3["words"][j + 3]["s"] = l3["words"][j + 2]["s"]
# cut 2 (judge T2): "off the" showed 0.33 s. The 'West Foreland.' card now starts at 15.92 s (in
# "Foreland", never ahead of its word), so "off the" holds 15.39 to 15.95 s (0.56 s, 13 characters a second).
# Slot 14 keeps West's times, so V143Map's pulse on its end is unchanged.
# Every card holds at least 0.5 s and at most 20 characters a second (T2, cut 2). The kit builds a card's
# time from its first word's start, and a card is never ahead of its word, so a short card is fixed by
# starting the NEXT card later (within the word it shows). Only these card-start slots move, none of
# which a component or sfx_sync.py reads, except l1 "acres." whose ring frame V143Mooring now pins to the
# original 4.517 s: l1 spread, two, acres.; l2 Now; l3 about two miles, off the, West Foreland.; l5 pipeline.
MOVABLE = {"l1": {9: "spread", 12: "two", 15: "acres."}, "l3": {9: "about two miles", 12: "off the", 15: "West Foreland."},
           "l5": {9: "pipeline"}}
TAIL = {"a", "an", "the", "of", "to", "in", "on", "and", "or", "with", "for", "one", "nine", "by", "under", "is", "from"}
def cards(words):  # video-kit core.ts captionCards(maxChars 20), one line, as [first slot, last slot]
    out, cur = [], []
    for k, w in enumerate(words):
        if cur and len(" ".join(words[x]["w"] for x in cur)) + 1 + len(w["w"]) > 20:
            carry = []
            while len(cur) > 1 and re.sub(r"[^a-z]", "", words[cur[-1]]["w"].lower()) in TAIL:
                carry.insert(0, cur.pop())
            out.append(cur); cur = carry
        cur.append(k)
        if re.search(r"[.?!]$", w["w"]):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out
# l2 "Now" (read by nothing) starts its card 0.15 s into the word, so line 1's last card "acres." keeps 0.5 s
l2 = next(l for l in f["timing"]["lines"] if l["line_id"] == "l2")
assert l2["words"][0]["w"] == "Now", l2["words"][0]
l2["words"][0]["s"] = max(l2["words"][0]["s"], 5.40)
for line in f["timing"]["lines"]:
    mv = MOVABLE.get(line["line_id"], {})
    ws = line["words"]
    for slot, text in mv.items():
        assert ws[slot]["w"] == text, (line["line_id"], slot, ws[slot]["w"])
    for _ in range(4):
        cs = cards(ws)
        for a, b in zip(cs, cs[1:]):
            t = ws[a[0]]["s"]
            need = max(0.56, len(" ".join(" ".join(ws[x]["w"] for x in a).split())) / 18.5)
            if ws[b[0]]["s"] - t < need and b[0] in mv:
                ws[b[0]]["s"] = round(t + need, 3)
                ws[b[0]]["e"] = max(ws[b[0]]["e"], ws[b[0]]["s"])
l3["words"][j + 3]["s"] = max(l3["words"][j + 3]["s"], 15.92)
p.write_text(json.dumps(f))
print("line 5 caption words:", [w["w"] for w in lt["words"]][:6], "line 3:", [w["w"] for w in l3["words"]][i:])
