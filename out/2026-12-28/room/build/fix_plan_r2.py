"""Pass 3 fixes to the plan, from the video-judge's plan score (briefs/results/reel_room1_video-judge_plan.json).
Reads room/scene_plan.json (the judged plan), writes build/scene_plan_r2.json. No spoken word changes."""
import json
R = "/home/user/alaskaaicarousels/out/2026-12-28/room"
p = json.load(open(R + "/scene_plan.json"))
S = {s["shot_id"]: s for b in p["beats"] for l in b["lines"] for s in l["shots"]}
L = {l["line_id"]: l for b in p["beats"] for l in b["lines"]}

def span(sid, a, b):
    S[sid]["start_s"] = round(a, 3)
    S[sid]["duration_s"] = round(b - a, 3)

LEN = 30.95
span("s1-c", 3.71, 5.45)
span("s2-a", 5.45, 8.705)
span("s2-b", 8.705, 10.29)
span("s2-c", 10.29, 11.25)
span("s3-a", 11.25, 14.295)
span("s3-b", 14.295, 17.40)
span("s4", 17.40, 22.85)
span("s5-a", 22.85, 25.40)
span("s5-b", 25.40, LEN)
p["length_s"] = LEN

s = S["s1-a"]
s["purpose"] = "Names the subject and the threshold on frame 0: a page headed DRAFT FEDERAL RULE above a lit 69 kV readout, so a muted scroller reads both at once."
s["what_the_viewer_sees"] = ("Frame 0 is already lit: a still paper page headed DRAFT FEDERAL RULE fills the top of the frame, and under it a navy plate "
    "holds a gold 69 kV readout at 150 px beside a small gauge. On 'Sixty-nine' the gauge needle locks onto its gold floor tick with a small kick and the tick flashes.")
s["what_it_adds_beyond_the_words"] = "The kind of document, a draft federal rule, and the threshold as a mark on a scale a needle reaches."
s["action"] = {"who": "gauge needle", "verb": "locks onto the floor tick", "peak_s": 0.2, "peak_word": "Sixty-nine"}
s["props_and_labels"] = [{"id": "n0", "carries_words": "draft federal grid rule", "text_on_screen": "DRAFT FEDERAL RULE"},
                         {"id": "g69", "carries_words": "Sixty-nine kilovolts", "text_on_screen": "69 kV", "at_s": 0.0}]
s["camera"]["motivated_by"] = "The page and the readout are the hook and must read at once, so the camera stays still."
s["carry_into_next_cut"] = "The needle's kick carries into the first stroke of the Alaska outline."

s = S["s1-c"]
s["camera"] = {"angle": "insert", "move": "push in toward the page from the cut, settled by 4.05 s, before 'draft'",
               "motivated_by": "In on the page first, then still, so the stamp strikes a held frame and the move never sits on its word.",
               "easing": "decel", "peak_s": 3.9}
s["what_the_viewer_sees"] = ("Insert on a still proposed rule page, heading PROPOSED RULE, one body line at 52 px reading 'Transmission lines rated 69 kV or more ... Alaska ...'. "
    "The push in settles before 'draft', then on 'draft' a red DRAFT stamp strikes across the held page. No person, no paper sway.")
s["carry_into_next_cut"] = "L cut: the map cuts in under 'rule' while line 1 is still speaking, the stamp's red handing off to the map's first pin."
s["transition"] = "L cut under 'rule'"

s = S["s2-a"]
s["camera"] = {"angle": "medium", "move": "push in on the Railbelt from the cut, settled by 6.25 s, before 'Willow'",
               "motivated_by": "In on the two towns before the voice names them, then still so each pin lands on a held frame.",
               "easing": "decel", "peak_s": 5.72}
s["what_the_viewer_sees"] = ("Cut under 'rule' to the Railbelt on the same outline, the push in settling before 'Willow'. A Willow pin drops on 'Willow', "
    "a Healy pin drops on 'Healy', and an AEA LINE tag lands between them on 'line'. A small USGS GNIS credit sits bottom right at 48 px.")

s = S["s2-b"]
s["caption_chunk"] = "at 138, sits at"

s = S["s2-c"]
s["camera"] = {"angle": "wide", "move": "hold", "motivated_by": "The wide holds still so the two equal spans are the only thing moving.", "easing": "standard"}
s["what_the_viewer_sees"] = ("Cut on 'at' to the whole dial held wide, the 0 to 69 span glows white and on 'twice' an equal gold span sweeps 69 to 138, "
    "while a white FLOOR label sits outside the dial under the 69 tick, clear of the arc.")
s["caption_chunk"] = "twice that floor"
s["carry_into_next_cut"] = "L cut: the proposal page cuts in under 'floor', the gold span's end handing off to the highlighter."
s["transition"] = "L cut under 'floor'"

s = S["s3-a"]
s["what_the_viewer_sees"] = ("Cut under 'floor' to a still preamble page headed DOE SAYS IN THE PROPOSAL, its body as grey text bars. On 'Super' a gold highlighter "
    "stroke runs across the middle of the page and lifts SUPER INTELLIGENCE out of it in 88 px type, so the subject reads with the sound off. No person, no paper sway.")
s["what_it_adds_beyond_the_words"] = "The source is DOE's explanation of its proposal, with the term itself pulled out of the passage in large type."
s["props_and_labels"] = [{"id": "n2", "carries_words": "the draft says", "text_on_screen": "DOE SAYS IN THE PROPOSAL", "at_s": 12.444},
                         {"id": "n2-si", "carries_words": "Super Intelligence", "text_on_screen": "SUPER INTELLIGENCE"}]

s = S["s3-b"]
s["props_and_labels"] = [{"id": "chip", "carries_words": "Super Intelligence tools", "text_on_screen": "SUPER INTELLIGENCE"},
                         {"id": "cq", "carries_words": "may count too, with conditions", "text_on_screen": "MAY QUALIFY, WITH CONDITIONS", "at_s": 16.956},
                         {"id": "cq2", "carries_words": "with conditions", "text_on_screen": "IF THE RULE'S OTHER TESTS ARE MET"}]
s["what_the_viewer_sees"] = ("Cut on 'tools' to a grid control console framed in the left two thirds: a gold chip reading SUPER INTELLIGENCE clicks into its slot, "
    "the camera eases in and settles before 'controls', on 'controls' the console's breaker lamps light in a row, and on 'conditions' a tag lands on the right "
    "reading MAY QUALIFY, WITH CONDITIONS over IF THE RULE'S OTHER TESTS ARE MET, both at 48 px or more.")
s["camera"] = {"angle": "medium", "move": "push in toward the lamps from 14.6 s, settled by 15.15 s, before 'controls'",
               "motivated_by": "Toward the gear once the chip is seated, then still so the lamps light on a held frame.", "easing": "decel", "peak_s": 14.82}
s["carry_into_next_cut"] = "L cut: the definitions page cuts in under 'conditions', the tag's text handing off to the draft's own list of terms."
s["transition"] = "L cut under 'conditions'"

s = S["s4"]
s["hold"] = "Reading hold from 'Super' (20.804 s) to the cut at 22.85 s on the stamped empty row, camera still, no paper sway."
s["what_the_viewer_sees"] = s["what_the_viewer_sees"].replace("Cut on 'Yet'", "Cut under 'conditions'")
s["carry_into_next_cut"] = "The stamp's red hands off to the reader's card."

s = S["s5-a"]
ch = s["characters"][0]
ch["verb"] = "taps the comment window card"
ch["entrance_why"] = "Already at the desk when we cut in, and her hand reaches out and taps the card on 'write'."
s["props_and_labels"] = [{"id": "c60", "carries_words": "sixty days", "text_on_screen": "60 DAYS"},
                         {"id": "cpub", "carries_words": "once it's published", "text_on_screen": "STARTS WHEN PUBLISHED", "at_s": 24.99}]
s["what_the_viewer_sees"] = ("Cut on 'So' to the reader at a desk, framed waist up at about 55 percent of frame height. A comment window card beside her opens to "
    "60 DAYS (150 px and 90 px) on 'sixty', she taps the card on 'write', and on 'once' a gold bar sits at its start under STARTS WHEN PUBLISHED.")

s = S["s5-b"]
s["what_the_viewer_sees"] = ("Cut under 'published' back to the full definitions page, the same page shape and place as frame 0's DRAFT FEDERAL RULE page, with the stamped "
    "SUPER INTELLIGENCE row and its red NOT DEFINED stamp from s4. Under it the 60 DAYS plate (gold 60 at 150 px, DAYS at 90 px) sits exactly where frame 0's 69 kV plate sits, "
    "a WEBINAR tag lands on 'webinar' and JANUARY 27TH fills in on 'January' (27TH at 92 px), then the frame holds still to the last frame.")
s["hold"] = "Payoff hold, the only one and the longest shot: the stamped row, the 60 DAYS plate and the webinar date held still from 'January' (27.673 s) to the last frame, about 3.3 s."
s["carry_into_next_cut"] = ("Loop: the last frame's page and gold numeral plate sit in the same place and size as frame 0's DRAFT FEDERAL RULE page and 69 kV plate, "
    "so the replay swaps 60 DAYS for 69 kV in place.")
s["transition"] = "hard cut, loop"

p["ending"]["loops_to_frame_0"] = ("Graphic match, no new words: the last frame is a paper page over a navy plate with a large gold numeral (60 DAYS), and frame 0 is "
    "the same page shape in the same place over the same plate with its gold numeral (69 kV), so the replay changes the words on a held layout.")
p["payoff_frame"] = "The stamped SUPER INTELLIGENCE / NOT DEFINED row held still on the full definitions page, the 60 DAYS plate and WEBINAR JANUARY 27TH beside it."
p["notes"] = (p.get("notes", "") + " Pass 3 (judge's plan score): frame 0 names the DRAFT FEDERAL RULE beside the 69 kV readout; SUPER INTELLIGENCE is shown at 88 px on 'Super'; "
    "every camera move settles more than 6 frames before the action it frames (s2-c now holds); the only payoff hold is s5-b, the longest shot; L cuts under 'rule', 'floor' "
    "and 'conditions' (the cut into l5 sits in the 0.7 s pause before the last line, with no word to cut under); the reader taps the card (no pen prop, so the write verb is dropped); "
    "the last frame repeats frame 0's layout; the ILLUSTRATION tag is drawn at 52 px (craft rule 7: illustrative is labelled); 60 DAYS and 27TH at 90 px or more. "
    "Left as is because only new spoken words could fix them, and the voice is locked: stake_line (no line says what being under the rule requires), "
    "one_fact_per_sentence (l5 carries the window and the webinar), and the b2 to b3 link (l3 adds rather than turns).")
json.dump(p, open(R + "/build/scene_plan_r2.json", "w"), indent=1)
print("ok", sum(1 for _ in S))
