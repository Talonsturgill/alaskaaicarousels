"""Look 3, plan r5 (picture only): checks and the accuracy words on the drafted boxes only, entrances, obstacles, signals, sound lead, metaphor reason."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(D, "scene_plan.json")
plan = json.load(open(os.path.join(D, "work", "scene_plan_r4.json.bak")))
S = {s["shot_id"]: s for b in plan["beats"] for l in b["lines"] for s in l["shots"]}

# s1-a: the column already reads below zero and drops further; his obstacle at frame 0 is the cold
a = S["s1-a"]
a["action"]["verb"] = "drops its column further below the zero mark"
a["what_the_viewer_sees"] = a["what_the_viewer_sees"].replace("below the zero", "further below the zero")
a["characters"][0]["obstacle"] = "Subzero cold that sets off an SCR derate and cuts engine power."
S["s5-b"]["characters"][0]["obstacle"] = "Extreme cold that sets off SCR derates on the road."

# s1-c: the hand lifts the letter at the end of line 1; a whoosh leads the cut into EPA's tray
c = S["s1-c"]
c["what_the_viewer_sees"] += " As line 1 ends the hand lifts the letter off the hood to send it."
c["props_and_labels"].append({"id": "send", "carries_words": "concern", "at_s": 4.6})
c["sound"] = [{"type": "sfx", "what": "air whoosh as the letter lifts off the hood", "at_s": 4.6, "kind": "whoosh", "gain_db": -28,
               "why": "A sound lead: the letter's whoosh starts on the hood and carries across the cut into EPA's tray, so the scene change is heard before it is seen."}]
c["carry_into_next_cut"] = "The lifted letter's whoosh carries over the cut into the tray on EPA's desk."

# s3-b: checks only on the two boxes the tool helped draft (C08)
b = S["s3-b"]
b["purpose"] = "Moves in on the same page so the two boxes the tool helped draft get their checks after the edits."
b["what_the_viewer_sees"] = ("Closer on the same page, the struck and rewritten amber rows still there, the pencils lifting away. From \"verified\" a green check lands on each of the two amber "
    "drafted boxes; the three plain boxes stay plain. On \"accurate\" the top bar, edged in the drafts' amber, turns to FACTUALLY ACCURATE, EPA SAYS OF THE DRAFTS.")
b["what_it_adds_beyond_the_words"] = "That EPA's accuracy check is about the tool's drafted content, the two amber boxes, attributed to EPA."
b["action"]["verb"] = "land on the two drafted boxes"
b["carry_into_next_cut"] = "The two checked drafts stay on the page as the camera drops to the tool docked below them."
b["hold"] = "Holds the two checked drafts from \"accurate\" to the cut so the checks read."
for pl in b["props_and_labels"]:
    if pl["id"] == "says": pl["text_on_screen"] = "EPA SAYS OF THE DRAFTS"
b["sound"][0]["what"] = "tick as the first check lands on a drafted box"

# s3-c: the label lands on "EPA", well before the shutter on "nothing"; the bar sits under the tool, clear of the page title
c3 = S["s3-c"]
for pl in c3["props_and_labels"]:
    if pl["id"] == "wtool": pl["at_s"] = 17.0; pl["carries_words"] = "EPA says"
c3["what_the_viewer_sees"] = ("Close on the foot of the same page: the docked EPA-APPROVED SI CHAT TOOL, the two checked drafts above it, the page title clear at the top. "
    "Just after \"EPA\" a bar under the tool reads USED AS A WRITING TOOL; on \"nothing\" a steel shutter closes over the tool and its cursor stops.")

# s3-d: the signer is at the page from the cut (E1), and the obstacle is line 4's
d = S["s3-d"]
ch = d["characters"][0]
ch["entrance"] = "E1"
ch["entrance_why"] = "The official's sleeve is already at the signature line with the pen hovering when the cut lands; only the sleeve shows, so no likeness is drawn."
ch["objective"] = "Decide the diesel rule with people, not the tool."
ch["obstacle"] = "Some of the rule's text began as tool drafts, so the tool sits on the very page being decided."
d["what_the_viewer_sees"] = ("The whole page again: struck drafts, two checked drafts, the tool shuttered at its foot. An EPA official's sleeve already rests at the signature line, pen hovering, "
    "a silhouette with no face; on \"decide\" the pen signs across the line. On \"part\" the top bar turns to NO SI MATERIAL IN ANY DECISION.")

# s6-a: the stamp is over the page from the cut (E1)
e = S["s6-a"]
ch = e["characters"][0]
ch["entrance"] = "E1"
ch["entrance_why"] = "The official's sleeve and stamp already hover over the page when the cut lands; the stamp presses on \"set\" and lifts away."
ch["obstacle"] = "Commenters asked for a looser limit for extreme conditions."
e["what_the_viewer_sees"] = e["what_the_viewer_sees"].replace("slide in from the right", "hover over the page")

# s6-c: the commenter looks up on "below", the panel and chime own "every"
f = S["s6-c"]
ch = f["characters"][0]
ch["acts_on_words"] = "below"
ch["peak_s"] = 33.44
f["what_the_viewer_sees"] = ("Back to frame 0's low angle on the yard: on \"every\" the panel 200 mg/hp-hr NOx UPPER LIMIT lands over the yard; on \"below\" the commenter looks up from the cab to it; "
    "then the panel lifts away and the yard is frame 0 again.")

# metaphors: one chosen, with its reason
plan["key_idea_metaphors"] = {
  "candidates": [
    "a comment letter lifted off a cold hood and carried, by its sound, into EPA's tray: the warning as a physical object",
    "a steel shutter closing over the tool while a person signs the rule: the decision kept in human hands",
    "a stamp UPPER LIMIT 200 pressed under the rule's title: the answer as a physical act"],
  "chosen": "the stamp UPPER LIMIT 200 pressed under the rule's title",
  "why": ("The hook asks what EPA did with the cold-weather warning, and the answer is a decision put on the record: a stamp is that decision made physical, it lands on the "
          "word 'set', and it carries the film's one number, 200, which the plates and the payoff then repeat. The letter and the shutter stay as supporting pictures for "
          "the setup and the tool beat, not as the key idea.")}
plan["notes"] += (" Look 3 r5 (picture only, voice and words locked): checks and the accuracy words only on the two drafted boxes (C08 covers the SI-generated content, not "
  "the whole rule); stamp, citation and ANY DECISION inked dark for contrast; the s3-c bar sits under the tool, clear of the page title; the thermometer reads below "
  "zero from frame 0; the signer and the stamp are in frame at their cuts (E1); the s3-c label lands 0.45 s before the shutter; the commenter's look-up moves to "
  "\"below\"; a whoosh leads the 4.77 s cut. We weighed three metaphors and chose the stamp, reason in key_idea_metaphors.why.")
json.dump(plan, open(P, "w"), indent=1, ensure_ascii=False)
print("ok")
# (applied after the first run) s6-a sees text
plan = json.load(open(P))
for b in plan["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            if s["shot_id"] == "s6-a":
                s["what_the_viewer_sees"] = ("The FINAL RULE page, its title clear at the top. An official's dark sleeve already holds a stamp over the page when the cut lands; "
                    "on \"set\" it presses, then lifts and fades away, leaving UPPER LIMIT 200 mg/hp-hr NOx in dark amber ink.")
json.dump(plan, open(P, "w"), indent=1, ensure_ascii=False)
