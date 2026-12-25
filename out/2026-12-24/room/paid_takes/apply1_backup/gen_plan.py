#!/usr/bin/env python3
"""Build scene_plan.json and kit.json for the 2026-12-24 deck Reel from the locked voice timing.

Cuts are given in seconds; snapping by video_kit.py music may move them afterwards, so this script
only writes the first draft (run with --cuts cuts.json to reuse snapped cuts)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOM = HERE.parent / "room"
timing = json.loads((ROOM / "voice_timing.json").read_text())
narr = json.loads((HERE.parent / "narration.json").read_text())
L = timing["lines"]
VOICE_LEN = timing["length_s"]
# deck_reel lays the last line only when the film runs 1.3 s past its end (ends = total - 1.0, plus the 0.3 s breath)
LEN = round(VOICE_LEN + 1.33, 2)
words = timing["words"]


def wt(line, word, occ=1):
    n = 0
    for w in words:
        if w["line"] == line and w["norm"] == word.lower().replace(".", "").replace("'", ""):
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    for w in words:
        if w["line"] == line and w["w"].lower().strip(".,") == word.lower():
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


# shot table: id, line index, start, component, angle, framing, move, motivated, purpose, sees, adds,
# action (who, verb, peak_word, peak offset), label list, sound list, caption, extras
P = lambda li, w, d=0.1, occ=1: round(wt(li, w, occ) + d, 3)

SHOTS = [
    dict(id="s1-a", li=0, start=0.0, comp="V143Mooring", angle="overhead", framing="medium", move="slow push in",
         mot="Lean in on the anchors as the last ones land.",
         purpose="Opens on the count itself, anchors already landing round the white model.",
         sees="An overhead white study model of a floating unit moored beside a steel platform, its last anchors dropping onto the slate one by one.",
         adds="The anchors encircle a white hull moored to a small steel platform, so the count has a place and a scale.",
         who="white anchors", verb="drop onto the slate, the thirtieth landing", pw="thirty", pd=0.11,
         chars=[dict(cast_id="anchors", acts_on_words="thirty anchors", verb="land one by one round the hull", entrance="E1",
                     entrance_why="Already landing at frame 0 so the film opens in motion.")],
         props=[dict(id="mooring-model", carries_words="anchors")],
         sound=[dict(type="sfx", what="drop", kind="drop", at_s=None, why="The thirtieth anchor lands on the count.")],
         caption="UP TO 30 ANCHORS", transition="cut on action", carry="The last anchor's landing carries into the seabed section."),
    dict(id="s1-b", li=0, start=1.95, comp="V143Seabed", angle="close", framing="close", move="slow push",
         mot="Follow the fluke into the seabed.",
         purpose="Shows what one anchor does to the seafloor, the stake the hook names.",
         sees="A cut section of resin water over hatched sediment, a white drag embedment anchor dragging until its fluke bites in.",
         adds="The fluke ploughs a scar and buries itself, so seafloor becomes something dug into.",
         who="white anchor fluke", verb="bites into the hatched sediment", pw="seafloor", pd=0.1,
         chars=[dict(cast_id="anchors", acts_on_words="seafloor", verb="digs its fluke in", entrance="E3",
                     entrance_why="Drags in from the left on its chain.")],
         props=[dict(id="lbl-type", carries_words="spread across", text_on_screen="DRAG EMBEDMENT TYPE", at_s="across")],
         sound=[dict(type="sfx", what="hit", kind="hit", at_s=None, why="The fluke strikes the seabed.")],
         caption="INTO THE SEAFLOOR", transition="cut", carry="The buried anchor cuts back up to the whole spread."),
    dict(id="s1-c", li=0, start=3.45, comp="V143Mooring", angle="wide", framing="wide", move="pull back",
         mot="Pull back so the whole spread fits.",
         purpose="Answers how much seafloor, by closing the spread ring round all thirty anchors.",
         sees="The study model from higher up, a dashed ring tracing round all thirty anchors and closing.",
         adds="A closed ring encloses the whole layout, the footprint the voice gives in acres.",
         who="dashed spread ring", verb="traces round the anchors and closes", pw="acres", pd=0.1,
         chars=[], props=[dict(id="mooring-model", carries_words="acres")],
         sound=[], caption="ABOUT 250 ACRES", transition="cut", carry="The ring holds as the notice cuts in."),
    dict(id="s2-a", li=1, start=5.45, comp="V143Notice", angle="medium", framing="medium", move="slow push in",
         mot="Toward the stamp as it strikes.",
         purpose="Names who acts, FERC, with its notice printing and the scoping stamp striking.",
         sees="A white notice sheet on slate, its rows printing in, then a SCOPING stamp striking the page.",
         adds="The docket number and project name print on the sheet, the paperwork behind the plan.",
         who="SCOPING stamp", verb="strikes the notice", pw="scoping", pd=0.2,
         chars=[], props=[dict(id="notice", carries_words="notice")],
         sound=[dict(type="sfx", what="stamp", kind="stamp", at_s=None, why="FERC opens scoping, the stamp lands.")],
         caption="FERC OPENS SCOPING", transition="cut on action", carry="The sheet stays as the camera drops to the date row."),
    dict(id="s2-b", li=1, start=8.3, comp="V143Notice", angle="insert", framing="insert", move="slow push",
         mot="Onto the date the voice reads.",
         purpose="Puts the date on the record by underlining it on the notice itself.",
         sees="An insert on the notice's date row, an ink line underlining DATED DECEMBER 16TH.",
         adds="The date sits on a real line of the document, ink under it.",
         who="ink underline", verb="runs under the date row", pw="sixteenth", pd=0.13,
         chars=[], props=[dict(id="notice", carries_words="dated December sixteenth")],
         sound=[], caption="DATED DECEMBER 16TH", transition="match cut", hold="reading hold on the date row", carry="The ink line hands over to the steel."),
    dict(id="s3-a", li=2, start=11.75, comp="V143Platform", angle="medium", framing="medium", move="tilt up",
         mot="Rise from the waterline to the topsides as the lamp runs.",
         purpose="Turns the argument, the platform is real steel, while the floating unit beside it is only an outline.",
         sees="A low elevation of steel platform topsides over the water, the lamp running across the steel, a white dashed hull outline beside it.",
         adds="The legend sets the code the whole film uses, steel for built and white for planned.",
         who="the lamp", verb="runs across the steel topsides", pw="Platform", pd=0.13,
         chars=[], props=[dict(id="lbl-legend", carries_words="would convert", text_on_screen="STEEL MEANS BUILT", at_s="would")],
         sound=[], caption="THE OSPREY PLATFORM", transition="cut", carry="The steel's place on the inlet is the next question."),
    dict(id="s3-b", li=2, start=13.45, comp="V143Map", angle="overhead", framing="wide", move="slow push in",
         mot="Close on the West Foreland as the ring draws.",
         purpose="Places the platform on the real map, about two miles off the West Foreland.",
         sees="Cook Inlet terrain from the elevation model with East Foreland, Nikiski, Tyonek and Kenai marked, a white two mile ring drawing round the West Foreland.",
         adds="The towns across the inlet give the distance a neighbourhood, and the ring shows two miles without guessing a bearing.",
         who="white two mile ring", verb="draws round the West Foreland", pw="miles", pd=0.11,
         chars=[], props=[dict(id="lbl-wf", carries_words="West Foreland", text_on_screen="WEST FORELAND", at_s="Foreland")],
         sound=[dict(type="sfx", what="drop", kind="drop", at_s="Foreland", why="The West Foreland label lands on the map.")],
         caption="2 MILES OFFSHORE", transition="J cut", carry="The cape's shore becomes the section's shore."),
    dict(id="s4-a", li=3, start=17.3, comp="V143Lines", angle="wide", framing="wide", move="slow truck right",
         mot="Travel with the lines toward the shore.",
         purpose="Shows what is reused, six steel lines lighting one by one from platform to shore.",
         sees="A long section from the platform under the water to the shore, six steel lines lighting one after another.",
         adds="Three lines run along the seabed and three continue inland, and the subsea run is about two miles.",
         who="six steel lines", verb="light one after another", pw="pipelines", pd=0.25,
         chars=[], props=[dict(id="lbl-sub", carries_words="three under the inlet", text_on_screen="THREE SUBSEA", at_s="under")],
         sound=[],
         caption="6 PIPELINES REUSED", transition="J cut", carry="The light carries to the landfall."),
    dict(id="s4-b", li=3, start=21.05, comp="V143Lines", angle="close", framing="close", move="push in",
         mot="Onto the landfall where the lines come ashore.",
         purpose="Carries the reused lines ashore at the landfall.",
         sees="A close section of the landfall, light running along the three onshore steel lines.",
         adds="The onshore three run about 1.7 miles, labelled at the shore.",
         who="light", verb="runs ashore along the onshore lines", pw="ashore", pd=0.07,
         chars=[], props=[dict(id="lbl-on", carries_words="three ashore")],
         sound=[], caption="3 ASHORE", transition="cut on action", carry="The steel stops where the white begins."),
    dict(id="s5-a", li=4, start=22.55, comp="V143NewPipe", angle="wide", framing="wide", move="slow truck left",
         mot="Drift with the white line as it lengthens.",
         purpose="Shows the new line as white paper, drawn long past the short steel.",
         sees="A ground section with soil strata, three short steel lines stopping and a white pipe drawing long to the right.",
         adds="The white run is far longer than the steel, and its length is given while its route is not.",
         who="white pipe", verb="draws long through the ground", pw="point", pd=0.25,
         chars=[], props=[dict(id="lbl-77", carries_words="seven point seven miles", text_on_screen="7.7 MI, NEW", at_s="miles")],
         sound=[], caption="7.7 MILES NEW PIPE", transition="match cut", carry="The white pipe's end cuts to its joint."),
    dict(id="s5-b", li=4, start=24.65, comp="V143NewPipe", angle="insert", framing="insert", move="slow arc",
         mot="Turn round the joint as the caliper closes.",
         purpose="Gives the new pipe its size and marks it as planned, not built.",
         sees="The end of one white pipe joint, a caliper closing on it, then a dashed PLANNED stamp.",
         adds="A caliper sets the diameter and a dashed stamp marks the joint as paper.",
         who="caliper", verb="closes on the white pipe joint", pw="inch", pd=0.07,
         chars=[], props=[dict(id="lbl-planned", carries_words="built onshore", text_on_screen="PLANNED", at_s="built")],
         sound=[dict(type="sfx", what="stamp", kind="stamp", at_s="built", why="The PLANNED stamp lands.")],
         caption="12 INCH, ONSHORE", transition="cut", carry="The white of the joint returns as the white anchors."),
    dict(id="s6-a", li=5, start=27.75, comp="V143Mooring", angle="overhead", framing="medium wide", move="slow push in",
         mot="Settle back onto the model the film opened on.",
         purpose="Pays the turn, the anchors go to phantom outline because they are only planned.",
         sees="The overhead study model again, every white anchor and mooring line turning to a dashed phantom outline.",
         adds="Solid white becomes dashed outline, drawn and not built, beside the steel that stays solid.",
         who="the anchors", verb="turn to dashed phantom outlines", pw="planned", pd=0.12,
         chars=[dict(cast_id="anchors", acts_on_words="only planned", verb="fade to dashed outlines", entrance="E1",
                     entrance_why="They are where frame 0 left them.")],
         props=[dict(id="mooring-model", carries_words="anchors")],
         sound=[], caption="STILL ONLY PLANNED", transition="cut", carry="The model holds as the gold comment window opens."),
    dict(id="s6-b", li=5, start=30.7, comp="V143Mooring", angle="overhead", framing="medium", move="hold",
         mot="Hold for the payoff, frame 0's framing for the loop.",
         purpose="Hands the reader the one open window, the gold comment deadline, held as the payoff.",
         sees="The study model in frame 0's framing, a gold rule drawing under it with COMMENTS CLOSE, then the date and time.",
         adds="The deadline gets its date and hour in gold, the only gold in the film.",
         who="gold rule", verb="draws under the model with COMMENTS CLOSE", pw="comments", pd=0.13,
         chars=[], props=[dict(id="mooring-model", carries_words="comments"),
                          dict(id="lbl-date", carries_words="January fifteenth", text_on_screen="JANUARY 15TH, 5 P.M. EASTERN", at_s="January")],
         sound=[dict(type="sfx", what="chime", kind="chime", at_s="January", why="The payoff, the date the window closes.")],
         caption="COMMENTS TO FERC", transition="hard cut, end", hold="payoff, 5.2 s on the deadline with no camera move",
         carry="The model sits in frame 0's framing, so the loop restarts on the same anchors."),
]

ACCENT = {0: "seafloor", 1: "scoping", 2: "Platform", 3: "pipelines", 4: "twelve", 5: "planned"}
CLAIMS = {0: ["C27"], 1: ["C24"], 2: ["C26"], 3: ["C29"], 4: ["C28"], 5: ["C27", "C25"]}
OCC = {}


def build(cuts=None):
    shots = [dict(s) for s in SHOTS]
    if cuts:
        for s in shots:
            s["start"] = cuts[s["id"]]
    for i, s in enumerate(shots):
        end = shots[i + 1]["start"] if i + 1 < len(shots) else LEN
        s["dur"] = round(end - s["start"], 3)
    lines = []
    for li, l in enumerate(L):
        lid = f"l{li + 1}"
        out = []
        for s in shots:
            if s["li"] != li:
                continue
            peak = P(li, s["pw"], s["pd"])
            peak = min(max(peak, s["start"] + 0.04), s["start"] + s["dur"] - 0.05)
            props = []
            for p in s["props"]:
                q = {"id": p["id"], "carries_words": p["carries_words"]}
                if "text_on_screen" in p:
                    q["text_on_screen"] = p["text_on_screen"]
                    q["at_s"] = P(li, p["at_s"], 0.12)
                props.append(q)
            snd = []
            for x in s["sound"]:
                at = peak if x["at_s"] is None else P(li, x["at_s"], 0.12)
                snd.append({"type": x["type"], "what": x["what"], "kind": x["kind"], "at_s": at, "why": x["why"], "gain_db": -26})
            chars = []
            for c in s["chars"]:
                chars.append({"cast_id": c["cast_id"], "acts_on_words": c["acts_on_words"], "verb": c["verb"], "peak_s": peak,
                              "objective": "Hold the floating unit in place on the seafloor.",
                              "obstacle": "They exist only on paper until FERC finishes scoping.",
                              "entrance": c["entrance"], "entrance_why": c["entrance_why"]})
            shot = {
                "shot_id": s["id"], "start_s": round(s["start"], 3), "duration_s": s["dur"], "purpose": s["purpose"],
                "what_the_viewer_sees": s["sees"], "what_it_adds_beyond_the_words": s["adds"],
                "action": {"who": s["who"], "verb": s["verb"], "peak_s": peak, "peak_word": s["pw"]},
                "characters": chars, "props_and_labels": props,
                "camera": {"angle": s["angle"], "move": s["move"], "motivated_by": s["mot"], "easing": "ease in out"},
                "carry_into_next_cut": s["carry"], "transition": s["transition"], "sound": snd,
                "caption_chunk": s["caption"], "framing": s["framing"], "scene": "room",
            }
            if s.get("hold"):
                shot["hold"] = s["hold"]
            out.append(shot)
        lines.append({"line_id": lid, "text": l["text"], "start_s": l["start_s"], "end_s": l["end_s"],
                      "accent_word": ACCENT[li], "accent_word_s": wt(li, ACCENT[li]), "claim_ids": CLAIMS[li], "shots": out})
    beats_src = json.loads((ROOM / "beats.json").read_text())["beats"]
    beats = []
    for bi, (b, ln) in enumerate(zip(beats_src, lines)):
        beats.append({"beat_id": f"b{bi + 1}", "summary": b["summary"], "link_to_next": b.get("link_to_next") or "END", "lines": [ln]})
    plan = {
        "film_id": "alaska-ai-2026-12-24-deck-reel", "edition": "2026-12-24", "fps": 30,
        "planned_utc": None,
        "proposition": "FERC is scoping a Cook Inlet LNG import plan whose platform and six lines are steel already, but whose thirty anchors and new pipe are still only paper.",
        "payoff_frame": "The study model in frame 0's framing with the gold COMMENTS CLOSE, JANUARY 15TH, 5 P.M. EASTERN held 5 seconds.",
        "hook_question": "How much seafloor would thirty anchors take?",
        "hook_answered_at_s": P(0, "acres", 0.1),
        "voice": {"sha256": timing["voice_sha256"], "lead_s": timing["lead_s"], "gap_s": timing["gap_s"], "timing": "room/voice_timing.json"},
        "stake": {"words": "Cook Inlet seafloor", "on_screen_s": 2.1, "shot_id": "s1-b"},
        "protagonist": {"cast_id": "anchors", "named_in_line": "l1", "objective": "Hold a floating gas import unit in Cook Inlet.",
                        "obstacle": "They are only planned, and FERC's scoping and public comments come first."},
        "cast": [{"cast_id": "anchors", "role": "the planned mooring, up to thirty anchors", "named_in_line": "l1", "named_words": "thirty anchors"}],
        "beats": beats,
        "music": {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
        "ending": {"last_line_id": "l6", "loops_to_frame_0": "The overhead study model with its anchors and the steel platform returns to frame 0's framing, mooring-model in both."},
        "length_s": LEN,
        "key_idea_metaphors": {"candidates": [
            "Steel against study white: what exists is steel, what is only on paper is white.",
            "A museum study model of a project not built yet, set beside the real platform.",
            "A plan set unrolled over the real seafloor, its anchors pencilled in."], "chosen": 0},
        "notes": "Weighed three pictures for the key idea and chose steel against study white. Every scene is code; the map is ak-cookinlet-dem through akProject with gazetteer labels.",
        "kit": "film/kit.json",
    }
    import datetime
    plan["planned_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return plan, shots


def kit(shots):
    ev = []
    for s in shots:
        li = s["li"]
        occ = 1
        ev.append({"prop": "k", "act": "show", "at": {"line": f"l{li + 1}", "word": s["pw"]}})
    return {"scenes": {"room": {"set": "office", "set_args": {}, "actors": [],
                                "props": [{"id": "k", "type": "chip", "x": -600, "y": -600, "args": {"text": "k"}}],
                                "events": ev}},
            "shots": {s["id"]: {"scene": "room", "component": s["comp"]} for s in shots},
            "captions": True, "tag": "",
            "grade": {"warmth": 0.0, "vignette": 0.45, "grain": 0.04, "bloom": 0.3}}


if __name__ == "__main__":
    cuts = None
    if len(sys.argv) > 2 and sys.argv[1] == "--cuts":
        cuts = json.loads(Path(sys.argv[2]).read_text())
    plan, shots = build(cuts)
    if (HERE / "music.json").exists():
        plan["music"] = json.loads((HERE / "music.json").read_text())
    (HERE / "scene_plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    (HERE / "kit.json").write_text(json.dumps(kit(shots), indent=1) + "\n")
    print("wrote", len(shots), "shots, length", LEN)
