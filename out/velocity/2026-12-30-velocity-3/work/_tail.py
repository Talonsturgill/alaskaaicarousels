ACCENT = [("milligrams", 3.06), ("more", 7.97), ("kept", 11.99), ("dollars", 21.05), ("draft", 25.91), ("March", 31.88)]
BEATS = json.load(open(os.path.join(D, "beats.json")))["beats"]

lines = []
for i, text in enumerate(LINES):
    aw, at = ACCENT[i]
    lines.append({"line_id": f"l{i+1}", "text": text, "start_s": START[i], "end_s": END[i],
                  "accent_word": aw, "accent_word_s": at, "claim_ids": narr["claim_ids"][i],
                  "shots": [s for li, s in S if li == i]})
beats = []
for i, b in enumerate(BEATS):
    beats.append({"beat_id": b["id"], "summary": b["summary"], "link_to_next": b.get("link_to_next") or "END",
                  "lines": [lines[i]]})

old = {}
pp = os.path.join(D, "scene_plan.json")
if os.path.exists(pp):
    old = json.load(open(pp))

plan = {
    "film_id": "velocity-3-subzero-yard", "edition": E, "fps": 30,
    "proposition": "Alaska commenters fear subzero derates, yet EPA kept the 200 mg/hp-hr NOx upper limit, in a rule whose comment summaries an EPA-approved SI chat tool helped draft and people verified, starting March 1st, 2027.",
    "payoff_frame": "The stamp EFFECTIVE MARCH 1ST, 2027 held over the truck idling under the sodium lamp in the subzero yard, after the checks land on every summary box.",
    "hook_question": "Alaska commenters fear derates: did EPA move the 200 upper limit for them?",
    "hook_answered_at_s": 11.99,
    "voice": {"sha256": vt["voice_sha256"], "timing": "room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "derates", "on_screen_s": 1.55, "shot_id": "s1-b"},
    "protagonist": {"cast_id": "commenters", "named_in_line": "l1",
                    "objective": COMM_OBJ, "obstacle": COMM_OBS},
    "cast": [{"cast_id": "commenters", "role": "an Alaska commenter, drawn as a hooded driver by his truck in the subzero yard",
              "named_in_line": "l1", "named_words": "Alaska commenters"},
             {"cast_id": "epa", "role": "the EPA official who finalizes the rule, a silhouette with no likeness",
              "named_in_line": "l3", "named_words": "EPA"}],
    "key_idea_metaphors": {"candidates": [
        "a dash gauge whose needle settles on 200 as the ceiling, the limit as something a driver can read",
        "a stamp KEPT AT 200 landing on the rule page, the decision as a physical act",
        "five engine plates with bars stopping under one amber line, the reason as a picture"],
        "chosen": "the gauge carries the number, the stamp the decision and the plates the reason"},
    "notes": "Weighed three pictures for the key idea (see key_idea_metaphors). SUBZERO YARD AT NIGHT: ice, frost, steel and night slate with sodium amber as the one warm light. Every shot is drawn by the custom component V3Yard. 200 is only ever the NCP UPPER LIMIT, $7,722 is paid by a nonconforming maker per MY 2027 heavy engine, the tool is named as EPA names it and only helped draft some summaries. No map. Line starts sit up to 0.09 s before the locked words so every take has its 0.30 s breath and the last line its 1.3 s tail inside 35 s.",
    "beats": beats,
    "music": old.get("music", {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False}),
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The last shot returns to frame 0's low angle on the truck under the sodium lamp with the hooded driver by the cab; the date fades in the last half second so the yard matches frame 0."},
    "length_s": LENGTH,
}

# keep snapped shot times from a previous music pass if asked
if os.environ.get("KEEP_SNAP") and old:
    ot = {s["shot_id"]: (s["start_s"], s["duration_s"]) for b in old["beats"] for l in b["lines"] for s in l["shots"]}
    for b in plan["beats"]:
        for l in b["lines"]:
            for s in l["shots"]:
                if s["shot_id"] in ot:
                    s["start_s"], s["duration_s"] = ot[s["shot_id"]]

json.dump(plan, open(pp, "w"), indent=1, ensure_ascii=False)

# ---------------- kit ----------------
PEAK = {s["shot_id"]: (li, s["action"]["peak_word"]) for li, s in S}
kit = {"scenes": {"yard": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": "g", "type": "chip", "x": -400, "y": -400, "args": {"text": " "}}],
                           "events": []}},
       "shots": {}, "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": -0.06, "vignette": 0.55, "grain": 0.04, "bloom": 0.55}}
for sid, (li, word) in PEAK.items():
    kit["scenes"]["yard"]["events"].append({"prop": "g", "act": "show", "at": {"line": f"l{li+1}", "word": word}})
    kit["shots"][sid] = {"scene": "yard", "component": "V3Yard"}
json.dump(kit, open(os.path.join(D, "kit.json"), "w"), indent=1)
print("ok", len(S), "shots")
