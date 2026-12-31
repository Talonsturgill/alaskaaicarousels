"""Look 2, plan r4: lines 3 and 4 become one beat (b3) drawn as one continuous review-desk scene."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(D, "scene_plan.json"); K = os.path.join(D, "kit.json")
plan = json.load(open(P)); kit = json.load(open(K))
beats = plan["beats"]
b3 = next(b for b in beats if b["beat_id"] == "b3"); b4 = next(b for b in beats if b["beat_id"] == "b4")
l3, l4 = b3["lines"][0], b4["lines"][0]
a, b = l3["shots"]; c, d = l4["shots"]
SC = "review desk: the NEW DIESEL RULE page with five text boxes, two amber drafts, and the EPA-APPROVED SI CHAT TOOL docked at its foot"
people = dict(a["characters"][0])
a.update({"scene": "review-desk", "framing": "overhead",
  "purpose": "Opens the one review-desk scene: many people at the drafted page, editing it by hand.",
  "what_the_viewer_sees": "Overhead on the NEW DIESEL RULE page from the drafts shot, the SI CHAT TOOL docked at its foot with its cursor blinking. Three reviewers' hands with pencils reach in from three sides on \"people\"; SUBSTANTIALLY EDITED sets in the top bar on \"reviewed\"; on \"edited\" they strike the amber draft rows and write over them.",
  "carry_into_next_cut": "Same page, same desk: the struck rows stay struck as the camera moves in for the checks."})
b.update({"scene": "review-desk", "framing": "insert",
  "purpose": "Moves in on the same page so every box, drafted or not, gets its check after the edits.",
  "what_the_viewer_sees": "Closer on the same page, the struck and rewritten amber rows still there, the pencils lifting away. From \"verified\" a green check lands on each of the five boxes in turn; on \"accurate\" the top bar turns to FACTUALLY ACCURATE, EPA SAYS.",
  "what_it_adds_beyond_the_words": "That the check covered every box on the page, drafted and not, attributed to EPA.",
  "carry_into_next_cut": "The five checked boxes stay on the page as the camera drops to the tool docked below them.",
  "hold": "Holds the five checked boxes from \"accurate\" to the cut so the checks read."})
for pl in b["props_and_labels"]:
    if pl["id"] == "acc": pl["text_on_screen"] = "FACTUALLY ACCURATE,"
c.update({"shot_id": "s3-c", "scene": "review-desk", "framing": "close",
  "purpose": "Stays on the same page and shuts the docked tool out of the decision.",
  "what_the_viewer_sees": "Close on the foot of the same checked page: the docked EPA-APPROVED SI CHAT TOOL, the five checks above it. On \"says\" the top bar turns to USED AS A WRITING TOOL; on \"nothing\" a steel shutter closes over the tool and its cursor stops.",
  "what_it_adds_beyond_the_words": "What EPA says the tool was for, writing only, shut away on the very page people checked.",
  "camera": {"angle": "close", "move": "push", "motivated_by": "A small push on the same page makes the shutter final.", "easing": "standard"},
  "carry_into_next_cut": "The shut tool and the checks stay on the page as the camera widens for the signature."})
d.update({"shot_id": "s3-d", "scene": "review-desk", "framing": "medium",
  "purpose": "Finishes the same page: a person at EPA signs it, the tool shut beneath the checks.",
  "what_the_viewer_sees": "The whole page again: struck drafts, five checks, the tool shuttered at its foot. An EPA official's sleeve and pen enter, a silhouette with no face; on \"decide\" the pen signs across the line at the foot of the page. On \"part\" the top bar turns to NO SI MATERIAL IN ANY DECISION.",
  "what_it_adds_beyond_the_words": "That the decision is signed by a person on the page that was edited and checked, with no SI material in it.",
  "carry_into_next_cut": "The signed rule carries back to the comment that asked for more."})
for pl in d["props_and_labels"]:
    if pl["id"] == "signpage": pl["carries_words"] = "rule"; pl["text_on_screen"] = "NEW DIESEL RULE"
l3["shots"] = [a, b]
b3["summary"] = ("EPA says numerous people reviewed, substantially edited and verified all of the drafted content as accurate, "
                 "and says no SI-generated material was used to decide any part of the rulemaking: one beat, what people did with the tool's output.")
b3["lines"] = [l3, l4]
b3["link_to_next"] = "BUT"
plan["beats"] = [x for x in beats if x["beat_id"] != "b4"]
plan["notes"] = plan["notes"] + (" Look 2 r4: lines 3 and 4 are one beat (b3). The fact-checker struck the So that opened line 4 because the review did not cause the"
  " second statement, so the old THEREFORE into b4 was false. Shots s3-a to s3-d are one continuous review-desk scene, drawn from one state in V3Yard:"
  " the edits, the checks, the shutter and the signature build on the same page and never reset.")
for sid in ("s4-a", "s4-b"):
    kit["shots"].pop(sid, None)
for sid in ("s3-c", "s3-d"):
    kit["shots"][sid] = {"scene": "yard", "component": "V3Yard"}
json.dump(plan, open(P, "w"), indent=1, ensure_ascii=False)
json.dump(kit, open(K, "w"), indent=1, ensure_ascii=False)
print([ (bb["beat_id"], bb["link_to_next"], [s["shot_id"] for l in bb["lines"] for s in l["shots"]]) for bb in plan["beats"]])
