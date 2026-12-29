# Pass 5: the judge's three fact points and two cheap picture fixes, plan text only (no shot, word or cut moves).
import json
P = "/home/user/alaskaaicarousels/out/2026-12-28/room/scene_plan.json"
T = "/home/user/alaskaaicarousels/out/2026-12-28/room/voice_timing.json"
p = json.load(open(P))
t = json.load(open(T))
may = [w for w in t["words"] if w["line"] == 2 and w["w"] == "may"][0]["start_s"]
QUOTE = "...transmission lines rated at 69,000 volts (69 kilovolts) or more located in the contiguous United States, Alaska, ..."
p["payoff_frame"] = ("The search slip reading SUPER INTELLIGENCE, stamped NOT DEFINED, held still across the foot of the definitions page, "
                     "the 60 DAYS plate and WEBINAR JANUARY 27TH beside it.")
for b in p["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            sid = s["shot_id"]
            pl = {x["id"]: x for x in s.get("props_and_labels", [])}
            if sid == "s1-c":
                s["what_the_viewer_sees"] = ("Insert on a still proposed rule page, heading PROPOSED RULE, the body quoting C90's exact words at 50 px in five "
                    "lines: '" + QUOTE + "', with '(69 kilovolts)' and 'Alaska' in bold. The push in settles before 'draft', then on 'draft' a red "
                    "DRAFT stamp strikes across the held page. No person, no paper sway.")
                pl["n1-body"]["text_on_screen"] = QUOTE
            if sid == "s3-b":
                s["what_the_viewer_sees"] = s["what_the_viewer_sees"].replace(
                    "and on 'conditions' a tag lands", "and on 'may' a tag lands").replace(
                    "both at 48 px or more.", "both at 48 px or more, on screen about 1.45 s before the cut so a muted viewer can read the hedge.")
                pl["cq"]["at_s"] = round(may, 3)
                pl["cq"]["carries_words"] = "may count too, with conditions"
            if sid == "s4":
                s["what_the_viewer_sees"] = ("Cut under 'conditions' to one still definitions page on the desk. On 'list' the heading DEFINITIONS, "
                    "the one term the claims back, BULK-POWER SYSTEM (C90), and two unreadable grey rows cascade in. On 'terms' a separate search "
                    "slip reading SUPER INTELLIGENCE slides up across the foot of the page, outside the list. Just before 'never' a gold scan line "
                    "runs down the list and lights no row, and on 'never' a red NOT DEFINED stamp strikes the slip. On 'Super' the slip's query "
                    "lights gold. Then the frame holds still to the cut.")
                s["what_it_adds_beyond_the_words"] = ("The term is looked up in the draft's own list and found nowhere in it: the search slip "
                    "sits outside the list, stamped NOT DEFINED.")
                s["hold"] = s["hold"].replace("on the stamped empty row", "on the stamped search slip").replace("under the stamped row", "under the stamped slip")
                s["action"]["verb"] = "strikes the search slip"
                pl["n3-terms"]["text_on_screen"] = "BULK-POWER SYSTEM"
                pl["n3-row"]["text_on_screen"] = "SUPER INTELLIGENCE"
                s["camera"]["motivated_by"] = "The stamped search slip must be read still."
                s["carry_into_next_cut"] = "J cut: the voice says 'So' over the stamped slip, then the stamp's red hands off to the reader's card."
                s["transition"] = "J cut: 'So' starts under the stamped slip and the reader's desk cuts in 0.1 s later"
                s["sound"][0]["what"] = "stamp on the search slip"
            if sid == "s5-a":
                s["what_the_viewer_sees"] = ("J cut just after 'So' (heard over the stamped slip) to the reader at a desk, framed waist up at about 55 "
                    "percent of frame height. On 'sixty' the comment window card beside her opens to 60 DAYS (150 px and 90 px) with a gold tick at "
                    "the start of its bar, STARTS WHEN PUBLISHED on its own plate below, and on 'days' her hand reaches out and taps the card just "
                    "under its bar, her hand in view between the card and the plate.")
                s["characters"][0]["entrance_why"] = ("Already at the desk when we cut in, and her hand reaches out and taps the card on 'days', "
                    "in view below the card, as the line says what the days are for.")
            if sid == "s5-b":
                s["what_the_viewer_sees"] = s["what_the_viewer_sees"].replace(
                    "with the stamped SUPER INTELLIGENCE row and its red NOT DEFINED stamp from s4",
                    "with BULK-POWER SYSTEM, the grey rows and the SUPER INTELLIGENCE search slip stamped NOT DEFINED from s4")
                s["hold"] = s["hold"].replace("the stamped row,", "the stamped search slip,")
                s["callback_strings"] = "SUPER INTELLIGENCE and NOT DEFINED on the search slip, carried unchanged from s4 (no new words, no new claim)."
                s["camera"]["motivated_by"] = "The payoff holds still on the stamped slip and the date."
p["notes"] = p.get("notes", "") + (" Pass 5 (judge's round 3 fact points): the definitions page shows only BULK-POWER SYSTEM (C90) as a defined "
    "term, the other rows are unreadable grey; SUPER INTELLIGENCE sits on a search slip outside the list, stamped NOT DEFINED (C96); the "
    "proposed rule page quotes C90's exact words. The s3-b hedge tag lands on 'may'; the comment card ends under its bar so the reader's tap is in view.")
json.dump(p, open(P, "w"), indent=1, ensure_ascii=False)
print("ok", may)
# second pass: metaphor wording and the s5-a carry
p = json.load(open(P))
km = p["key_idea_metaphors"]
km["candidates"][2] = "a search slip that finds no row in a definitions list"
km["chosen"] = "the search slip stamped NOT DEFINED beside the definitions list, opened on 'terms' and paid off at the end"
for b in p["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            if s["shot_id"] == "s5-a":
                s["carry_into_next_cut"] = "The card's gold bar hands off to the 60 DAYS plate beside the stamped search slip."
json.dump(p, open(P, "w"), indent=1, ensure_ascii=False)
print("ok2")
