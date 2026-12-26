"""Writes scene_plan.json and kit.json for 2026-12-25-velocity-3 from the locked voice_timing.json."""
import json, sys
ED = "2026-12-25-velocity-3"
ROOT = "/home/user/velocity-worktree"
T = json.load(open(f"{ROOT}/out/{ED}/room/voice_timing.json"))
N = json.load(open(f"{ROOT}/out/velocity/{ED}/narration.json"))
W = {}
for w in T["words"]:
    W.setdefault((w["line"], w["norm"]), w["start_s"])
def wt(li, word): return round(W[(li, word)], 3)
L = T["lines"]
LEN = round(T["length_s"] + 1.47, 2)

memo = lambda words, li, verb, obj, obs: [{"cast_id": "memo", "acts_on_words": words, "verb": verb,
    "peak_s": wt(li, words.split()[0].lower()), "objective": obj, "obstacle": obs, "entrance": "E1",
    "entrance_why": "the memo is the document on the desk in every frame; it never walks in"}]

# shot: id, line index, start, scene key, framing, angle, move, motivated, peak word, who, verb,
# sees, adds, purpose, labels [(id, words, text, at_word or None)], sounds, caption, hold, carry
S = [
 dict(id="s1a", li=0, start=0.0, scene="stack", framing="medium", angle="medium", move="slow creep in",
      mot="the eye goes to the one Alaska line on the page", pw="alaska", who="red ink rule", verb="underlines D. Alaska",
      sees="One memo page fills the frame: a big red footnote numeral 7, FOOTNOTE 7 WHITE HOUSE MEMO beside it, and the citation in the footnote's own type, a red rule drawing under D. Alaska and a red box closing on the case number",
      adds="District court caption and the case number in the footnote's own type",
      obj="put the Alaska citation in front of the viewer before anything else", obs="a footnote is the smallest type on any page",
      purpose="Name the Alaska case in the document itself before anything else",
      labels=[("fn7big", "footnote seven", "7", None), ("fnhead", "White House memo, footnote seven", "FOOTNOTE 7 WHITE HOUSE MEMO", None), ("stake", "Alaska case", "D. Alaska", None), ("caseno", "case", "No. 3:24-cr-00091-SLG-KFR", None)],
      sounds=[], cap="One Alaska case", hold=None,
      carry="the red footnote 7 carries into the red tab on the fanned stack of pages"),
 dict(id="s1b", li=0, start=1.35, scene="fan", framing="wide", angle="wide", move="slow pull back",
      mot="pulling back shows how big the memo is around one footnote", pw="white", who="eighteen memo sheets", verb="fan open across the desk",
      sees="The memo's eighteen sheets fan open like a hand of cards, grey rules for body text, one red tab numbered 7 flags the footnote page",
      adds="Eighteen pages, a count the voice drops",
      obj="show how much paper surrounds one footnote", obs="eighteen pages hide one line",
      purpose="Scale the memo and point to footnote seven inside it",
      labels=[("pages", "memo", "18 PAGES", "memo"), ("fn7", "footnote seven", "FOOTNOTE 7", "seven")],
      sounds=[dict(type="sfx", kind="paper", what="paper sheets fanning", at="white", why="the pages physically fan open on White House", gain_db=-28)],
      cap="in a White House memo, footnote 7", hold=None, carry="the fanned memo hands over to the reporting dateline"),
 dict(id="s2a", li=1, start=3.6, scene="dateline", framing="insert", angle="insert", move="slow push",
      mot="the push follows the date stamp as it lands", pw="december", who="red date stamp", verb="strikes December 22nd between the two clippings",
      sees="Two newsprint mastheads, Government Executive and The Associated Press, take a red DECEMBER 22ND stamp, then a small note says the PDF prints no date",
      adds="Which outlets carried the date, and that the memo PDF itself prints none",
      obj="be dated by the reporting, since its own pages carry no date", obs="the memo PDF prints no date, so the date has to come from the press",
      purpose="Date the memo honestly from the reporting, not from the page",
      labels=[("date", "December twenty second", "DECEMBER 22ND", None), ("nodate", "reported", "THE MEMO PDF PRINTS NO DATE", "second")],
      sounds=[dict(type="sfx", kind="stamp", what="soft rubber stamp", at="december", why="the date stamp strikes the clipping", gain_db=-30)],
      cap="So the memo, reported December 22nd", hold="held 3.2 s so both mastheads and the no date note read", carry="the red ink of the stamp carries to the red rule on page one"),
 dict(id="s2b0", li=1, start=6.75, scene="page1to", framing="close", angle="close", move="slow truck",
      mot="the truck reads along the addressee line", pw="agencies", who="pale highlight band", verb="washes over TO: HEADS OF FEDERAL AGENCIES",
      sees="Close on the memo's header: FROM: SUPER INTELLIGENCE FORCE, then TO: HEADS OF FEDERAL AGENCIES washed in a pale band",
      adds="The sender, the Super Intelligence Force, and that every agency head is the addressee",
      obj="name who must act on it", obs="a header line is skimmed past",
      purpose="Show who the memo is addressed to before its promise",
      labels=[("to", "agencies", "TO: HEADS OF FEDERAL AGENCIES", None)],
      sounds=[], cap="relevant agencies", hold=None, carry="the header line hands down to the bullet under it"),
 dict(id="s2b", li=1, start=7.65, scene="page1", framing="medium", angle="medium", move="slow push in",
      mot="the push closes on the enforce bullet as it is ruled", pw="enforce", who="red ink rule", verb="underlines Vigorously enforce existing federal law",
      sees="Memo page one's first bullet, Vigorously enforce existing federal law, ruled in red, with a small dark chip noting the memo text is reset in type",
      adds="The memo's own word vigorously and what the law protects, and a one time note that the page is reset in type, not a scan",
      obj="state its order in its own words", obs="existing law is not news, so the order reads as boilerplate",
      purpose="Show the enforcement promise in the memo's exact words",
      labels=[("bul", "enforce existing law", "Vigorously enforce existing federal law", None), ("reset", "the memo", "MEMO TEXT RESET IN TYPE", None)],
      sounds=[], cap="will enforce existing law",
      hold=None, carry="the ruled bullet hands over to the four category cards"),
 dict(id="s3a", li=2, start=9.9, scene="tabs", framing="overhead", angle="overhead", move="crane down",
      mot="looking straight down lets the four cards read as one set", pw="four", who="four category cards", verb="deal out into a column",
      sees="Seen from above, four cards deal out of one stack into a column, card 1 carrying its number and heading, a chip reading 1 OF 4",
      adds="The memo numbers its categories and leads with the first of four",
      obj="sort the law into four piles", obs="only one of the four is this story's",
      purpose="Count the four risk categories as physical cards",
      labels=[("cards", "four risk categories", "1 OF 4", None)],
      sounds=[dict(type="sfx", kind="paper", what="cards dealt on the desk", at="four", why="the four cards land on four", gain_db=-28)],
      cap="sorts those laws into 4 risk categories", hold=None, carry="card 1 carries into its own heading in close"),
 dict(id="s3b", li=2, start=12.6, scene="heading", framing="extreme close", angle="insert", move="creep",
      mot="the creep stays on the exact heading wording", pw="harms", who="red ink rule", verb="underlines Harms children and families",
      sees="The heading 1. Harms children and families in the memo's type, with the agencies that handle it, the FTC, DOJ and FCC, running after it",
      adds="The memo's exact heading and the three agencies it assigns",
      obj="name which agencies own category one", obs="three agencies share it, so no one office answers for it",
      purpose="Read category one in the memo's exact words",
      labels=[("h1", "harms to children and families", "1. Harms children and families", None)],
      sounds=[], cap="harms to children and families", hold=None, carry="the heading hands down to footnote 7 beneath it"),
 dict(id="s4a", li=3, start=15.3, scene="footnote", framing="close", angle="close", move="slow push",
      mot="the push lands on the case number as it is boxed", pw="cites", who="red ink box", verb="draws around case No. 3:24-cr-00091-SLG-KFR",
      sees="Footnote 7 under its rule: See also, e.g., United States v. Herrera, No. 3:24-cr-00091-SLG-KFR (D. Alaska June 24, 2026), the case number boxed in red",
      adds="The case number, the court and the plea date June 24th",
      obj="back category one with a real Alaska case", obs="the citation sits second in a See also footnote",
      purpose="Answer the hook: show the exact Alaska citation",
      labels=[("dist", "footnote", "DISTRICT OF ALASKA", "footnote"), ("box", "cites", "No. 3:24-cr-00091-SLG-KFR", None)],
      sounds=[],
      cap="So the footnote cites", hold=None, carry="the boxed citation carries into the plea words beside it"),
 dict(id="s4b", li=3, start=16.65, scene="plea", framing="insert", angle="insert", move="slow truck",
      mot="the truck reads along the parenthetical with the voice", pw="army", who="red ink rule", verb="underlines guilty plea by an Army soldier",
      sees="Extreme close on the footnote words guilty plea by an Army soldier, the line cropped after soldier, then a small chip says the memo's term is SI tools",
      adds="The memo itself says SI tools, and the footnote's further wording is cropped on purpose",
      obj="say plainly what the Alaska case was", obs="the rest of the footnote describes the conduct and stays off screen",
      purpose="Name the plea plainly and show the memo's own term for the tools",
      labels=[("si", "AI tools", "THE MEMO SAYS SI TOOLS", "ai")],
      sounds=[], cap="a guilty plea by an Army soldier",
      hold="held 4.5 s on the plea words; the footnote is cropped, never shown past CSAM", carry="the cropped footnote hands over to the disclaimer page"),
 dict(id="s5a", li=4, start=21.15, scene="page4", framing="medium close", angle="medium", move="slow push",
      mot="the push follows the bracket closing on the disclaimer", pw="no", who="red bracket", verb="closes around does not create any right or benefit",
      sees="The memo's disclaimer paragraph, a red bracket closing around does not create any right or benefit",
      adds="The memo's full disclaimer wording, substantive or procedural",
      obj="limit what it promises", obs="its own boilerplate takes back the force of the order",
      purpose="Show the limit the memo puts on itself",
      labels=[("disc", "creates no right", "does not create any right", None)],
      sounds=[], cap="Still, the memo creates no right", hold=None, carry="the bracket carries down the same paragraph"),
 dict(id="s5b", li=4, start=23.4, scene="page4low", framing="close", angle="reverse", move="slow tilt",
      mot="the tilt follows the sentence down to the United States", pw="united", who="red ink rule", verb="underlines against the United States",
      sees="The disclaimer's tail from a low reverse angle: enforceable at law or in equity by any party against the United States, ruled in red",
      adds="At law or in equity, by any party: the reach of the disclaimer",
      obj="shield the United States from suit", obs="nobody harmed can hold the memo to its word",
      purpose="Land the limit on who it protects",
      labels=[("us", "United States", "against the United States", None)],
      sounds=[], cap="enforceable", hold=None, carry="the ruled paragraph is lifted off the stack"),
 dict(id="s5c", li=4, start=24.3, scene="lift", framing="medium", angle="overhead", move="slow creep in", pk_off=0.28,
      mot="the creep settles on page nine as it is uncovered", pw="states", who="disclaimer page", verb="lifts off the stack",
      sees="The disclaimer page, its bracket and red rule still on it, is drawn off to the left and uncovers page nine beneath",
      adds="The memo goes on after its disclaimer: there is more under it",
      obj="turn from its limit to its fallback", obs="the disclaimer page covers what comes next",
      purpose="Turn from the limit to what the memo offers instead",
      labels=[], sounds=[dict(type="sfx", kind="paper", what="sheet lifted off the stack", at="states", off=0.28, why="the disclaimer page lifts on States", gain_db=-28)],
      cap="against the United States", hold="held through the 0.7 s pause before the last line", carry="the uncovered page becomes page nine"),
 dict(id="s6a", li=5, start=26.1, scene="page9", framing="medium wide", angle="wide", move="slow push in",
      mot="the push brings page nine's sentence up to reading size", pw="unavailable", who="pale highlight band", verb="washes over And if federal options prove unavailable",
      sees="Page nine of the memo swings into place, and a pale band washes across And if federal options prove unavailable",
      adds="The exact sentence on its page, set as the memo sets it",
      obj="name a fallback if federal law fails", obs="federal options may prove unavailable",
      purpose="Set up the payoff sentence in the memo's own words",
      labels=[("c17a", "federal options prove unavailable", "And if federal options prove unavailable,", None)],
      sounds=[dict(type="sfx", kind="paper", what="page turned over", at=None, why="page nine turns onto the stack at the cut", gain_db=-28)],
      cap="But if federal options prove unavailable", hold=None, carry="page nine settles onto page eight, the frame 0 stack"),
 dict(id="s6b", li=5, start=28.35, scene="stack", framing="medium", angle="medium", move="slow ease back",
      mot="the camera eases back through the hold and lands on the frame 0 framing", pw="tribal", who="red ink rule", verb="underlines state, local and tribal in turn",
      sees="Page nine's sentence with state, local and tribal ruled in red one by one; after partners the sheet is drawn off to the left and uncovers the frame 0 footnote 7 page, its D. Alaska rule and boxed case number",
      adds="The full sentence to ensure that justice is served in the appropriate forum, and the Alaska citation waiting under it",
      obj="hand the case to state, local and tribal partners", obs="it names no state and no tribe",
      purpose="Payoff: who the Justice Department turns to, held on the page",
      labels=[("c17b", "state, local and tribal partners", "state, local, and tribal partners", None)],
      sounds=[], cap="state, local and tribal partners",
      hold="payoff hold 5.3 s: one focal at a time, the three underlines, then the page drawn off, under a slow camera ease back", carry="returns to the frame 0 footnote 7 page, so the loop closes"),
]

lines_out = []
for i, l in enumerate(L):
    lines_out.append(dict(line_id=f"l{i+1}", text=l["text"], start_s=l["start_s"], end_s=l["end_s"], shots=[]))
ACC = ["alaska", "enforce", "four", "cites", "no", "tribal"]
CLAIMS = N["claims_per_line"]
for i, lo in enumerate(lines_out):
    lo["accent_word"] = ACC[i]; lo["accent_word_s"] = wt(i, ACC[i]); lo["claim_ids"] = CLAIMS[i]

starts = []
for s in S:
    st = s["start"] if s["start"] is not None else wt(s["li"], s["start_word"])
    starts.append(round(round(st * 30) / 30, 4))
TR = {"s2a": "J cut", "s3a": "J cut", "s4a": "J cut", "s5a": "J cut", "s6a": "J cut", "s6b": "match cut"}
shots = []
for k, s in enumerate(S):
    st = starts[k]; en = starts[k + 1] if k + 1 < len(S) else LEN
    li = s["li"]; pk = wt(li, s["pw"])
    labels = []
    for (lid, words, text, at) in s["labels"]:
        d = {"id": lid, "carries_words": words, "text_on_screen": text}
        if at: d["at_s"] = round(wt(li, at), 3)
        labels.append(d)
    snd = []
    for x in s["sounds"]:
        at = round(wt(li, x["at"]) + x.get("off", 0), 3) if x["at"] else st
        snd.append({"type": x["type"], "kind": x["kind"], "what": x["what"], "at_s": at, "why": x["why"], "gain_db": x["gain_db"]})
    peakword = s["pw"]; pk = round(pk + s.get("pk_off", 0), 3)
    shot = {"shot_id": s["id"], "start_s": st, "duration_s": round(en - st, 3), "purpose": s["purpose"],
            "what_the_viewer_sees": s["sees"], "what_it_adds_beyond_the_words": s["adds"],
            "action": {"who": s["who"], "verb": s["verb"], "peak_s": pk, "peak_word": peakword},
            "characters": [{"cast_id": "memo", "acts_on_words": peakword, "verb": s["verb"], "peak_s": pk,
                            "objective": s["obj"],
                            "obstacle": s["obs"],
                            "entrance": "E1", "entrance_why": "the memo is on the desk in every frame; it never walks in"}],
            "props_and_labels": labels,
            "camera": {"angle": s["angle"], "move": s["move"], "motivated_by": s["mot"], "easing": "standard"},
            "carry_into_next_cut": s["carry"], "transition": TR.get(s["id"], "cut"), "sound": snd, "caption_chunk": s["cap"],
            "framing": s["framing"], "scene": s["scene"]}
    if s["hold"]: shot["hold"] = s["hold"]
    lines_out[li]["shots"].append(shot)

beats_src = json.load(open(f"{ROOT}/out/{ED}/room/beats.json"))["beats"]
beats = []
for i, lo in enumerate(lines_out):
    b = beats_src[i]
    beats.append({"beat_id": f"b{i+1}", "summary": b["summary"], "link_to_next": b.get("link_to_next") or "END", "lines": [lo]})

old = {}
try: old = json.load(open(f"{ROOT}/out/velocity/{ED}/scene_plan.json"))
except Exception: pass
plan = {
 "film_id": f"{ED}-film", "edition": ED, "fps": 30,
 "proposition": "A White House memo on enforcing existing law against AI harms cites one Alaska guilty plea in footnote 7, creates no enforceable right, and points to state, local and tribal partners when federal options fail.",
 "payoff_frame": "Page nine's state, local and tribal partners sentence ruled in red, then drawn off to uncover footnote 7's boxed Alaska case number. Document only.",
 "hook_question": "Which Alaska case is in a White House memo, and why?",
 "hook_answered_at_s": wt(3, "cites"),
 "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
 "stake": {"words": "Alaska case", "on_screen_s": wt(0, "alaska"), "shot_id": "s1a"},
 "protagonist": {"cast_id": "memo", "named_in_line": "l1", "objective": "tell agencies to enforce existing law against AI harms, with an Alaska case as its citation",
                 "obstacle": "it creates no enforceable right and leans on state, local and tribal partners when federal options fail"},
 "cast": [{"cast_id": "memo", "role": "protagonist document, the White House memo, shown only as paper and type", "named_in_line": "l1", "named_words": "White House memo"}],
 "beats": beats,
 "music": (old.get("music") if old.get("music", {}).get("track_id") not in (None, "bff_simple_hop") else None) or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
 "ending": {"last_line_id": "l6", "loops_to_frame_0": "Ends on the frame 0 footnote 7 page: the red 7, FOOTNOTE 7 WHITE HOUSE MEMO, the citation with D. Alaska ruled and the case number boxed, same framing"},
 "length_s": LEN,
 "key_idea_metaphors": {"candidates": ["a hand of eighteen cards with one marked card (the fan)", "a citation boxed in red ink like an editor's mark", "the partners sentence laid on top of the Alaska footnote, one page over the other"], "chosen": "the stacked pages, with editor's red ink as the only mark"},
 "notes": "Weighed three pictures for the key idea (fan of cards, editor's red box, stacked pages) and kept all three as the film's spine. SOMBER: document only, no person, child, image or photo; footnote cropped before its description of the conduct. Voice locked over budget at 157 wpm (A11) after the post's takes ran under a full re-voice. Round 2 (judge's first cut): music swapped to Calmant (Kevin MacLeod, about 57 BPM, slow piano) with its real ending on the last frame; all type moved inside x 150 to 870 and y 260 to 1110 and set at 48 px or more; the unplanned reset tag removed and said once, planned, in s2b; frame 0 rebuilt on a red footnote 7 with the citation; the payoff hold now moves to the last frame.",
}
json.dump(plan, open(f"{ROOT}/out/velocity/{ED}/scene_plan.json", "w"), indent=1, ensure_ascii=False)

# kit
events = []
for k, s in enumerate(S):
    events.append({"prop": "n", "act": "highlight", "at": dict({"line": f"l{s['li']+1}", "word": s["pw"]}, **({"offset_s": s["pk_off"]} if s.get("pk_off") else {})), "args": {"row": 0}})
kit = {"scenes": {"doc": {"set": "office", "set_args": {}, "actors": [],
        "props": [{"id": "n", "type": "notice", "x": 540, "y": 600, "args": {"ref": "memo", "title": "memo", "subtitle": "", "rows": ["a"]}}],
        "events": events}},
       "shots": {s["id"]: {"scene": "doc", "component": "V3Memo"} for s in S},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.02, "vignette": 0.45, "grain": 0.04, "bloom": 0.15}}
json.dump(kit, open(f"{ROOT}/out/velocity/{ED}/kit.json", "w"), indent=1)
print("ok", len(S), "shots", LEN)
