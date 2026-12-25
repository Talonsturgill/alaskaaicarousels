#!/usr/bin/env python3
"""Build scene_plan.json and kit.json for the 2026-12-24 deck Reel from the locked voice timing.

APPLY-1 (debate look-1): s6-b merged into s6-a, labels and strings per the work order, cuts from
cuts.json (snapped by the work order's word rules onto silent_partner_vhs's real-ending grid).
Run: python3 gen_plan.py --cuts cuts.json"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOM = HERE.parent / "room"
timing = json.loads((ROOM / "voice_timing.json").read_text())
L = timing["lines"]
VOICE_LEN = timing["length_s"]
# deck_reel lays the last line only when the film runs 1.3 s past its end (ends = total - 1.0, plus the 0.3 s breath)
LEN = round(VOICE_LEN + 1.33, 2)
words = timing["words"]


def wt(line, word, occ=1):
    key = word.lower().replace(".", "").replace("'", "")
    n = 0
    for w in words:
        if w["line"] == line and w["norm"] == key:
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


def P(li, w, d=0.1, occ=1):
    return round(wt(li, w, occ) + d, 3)


# props: (id, carries_words, text or None, at or None) with at = (word, offset[, occurrence]).
# A label with no at_s lands with the shot's own action (one signal per word).
SHOTS = [
    dict(id="s1-a", li=0, start=0.0, comp="V143Mooring", angle="overhead", framing="medium", move="slow push in",
         mot="Lean in on the anchors as the last ones land.",
         purpose="Opens on the count itself, the last anchors landing round the white study model.",
         sees="An overhead white study model, a floating unit with bow and bridge moored beside a steel platform on legs, its last four anchors dropping onto the slate beside the word ANCHORS, with UP TO and 30 landing together on \"thirty\" (no numeral before it, fact-checker look-2 f1).",
         adds="The anchors land round a white hull and the count arrives only as UP TO 30, and a locator card puts the model in Cook Inlet.",
         who="white anchors", verb="drop onto the slate, the thirtieth landing with the tally", pw="thirty", pd=0.1,
         chars=[dict(cast_id="anchors", acts_on_words="thirty anchors", verb="land one by one round the hull", entrance="E1",
                     entrance_why="Already landing at frame 0 so the film opens in motion.")],
         props=[("mooring-model", "anchors", None, None),
                ("lbl-tally", "up to thirty anchors", "UP TO 30 ANCHORS", None),
                ("lbl-locator", "Cook Inlet", "COOK INLET", ("cook", 0.1))],
         sound=[("drop", "drop", None, "The thirtieth anchor lands on the count.")],
         caption="UP TO 30 ANCHORS", transition="cut on action",
         carry="The locator card holds while the last anchor cuts to the seabed section."),
    dict(id="s1-b", li=0, start=1.92, comp="V143Seabed", angle="close", framing="close", move="slow push",
         mot="Follow the fluke into the seabed.",
         purpose="Shows what one anchor does to the seafloor, the stake the hook names.",
         sees="A cut section of resin water over hatched sediment, the same white anchor glyph enlarged, pentagon fluke and T bar shank on a dashed chain, biting in and ploughing a dashed furrow.",
         adds="The fluke ploughs a furrow and buries itself, so seafloor becomes something dug into.",
         who="white anchor fluke", verb="bites into the hatched sediment", pw="seafloor", pd=0.1,
         chars=[dict(cast_id="anchors", acts_on_words="seafloor", verb="digs its fluke in", entrance="E3",
                     entrance_why="Drags in from the left on its chain.")],
         props=[("lbl-locator", "Cook Inlet", None, None)],
         sound=[("hit", "hit", None, "The fluke strikes the seabed.")],
         caption="INTO THE SEAFLOOR", transition="cut",
         carry="The buried anchor cuts back up to the whole spread."),
    dict(id="s1-c", li=0, start=3.28, comp="V143Mooring", angle="wide", framing="wide", move="pull back",
         mot="Pull back so the whole spread fits.",
         purpose="Answers how much seafloor, by closing the spread ring round all thirty anchors.",
         sees="The study model from higher up, a dashed ring tracing round all thirty anchors and closing, ABOUT 250 ACRES stacked beside it.",
         adds="A closed ring encloses the whole layout, the footprint the voice gives in acres, marked as a schematic.",
         who="dashed spread ring", verb="traces round the anchors and closes", pw="acres", pd=0.1,
         chars=[],
         props=[("mooring-model", "acres", None, None),
                ("lbl-schematic", "would spread across", "LAYOUT SCHEMATIC", ("about", 0.25)),
                ("lbl-acres", "about two hundred fifty acres", "ABOUT 250 ACRES", None)],
         sound=[], caption="ABOUT 250 ACRES", transition="cut",
         carry="The held locator card carries over the cut and lifts off the notice at full size."),
    dict(id="s2-a", li=1, start=5.32, comp="V143Notice", angle="medium", framing="medium", move="slow push in",
         mot="Toward the stamp as it strikes.",
         purpose="Names who acts, FERC, with its notice printing and the comment stamp striking.",
         sees="A white notice sheet on slate, its top row FEDERAL ENERGY REGULATORY COMMISSION lighting, then an OPEN FOR COMMENTS stamp striking the page.",
         adds="The commission's full name prints on the sheet and the stamp says the public can now weigh in.",
         who="OPEN FOR COMMENTS stamp", verb="strikes the notice", pw="scoping", pd=0.2,
         chars=[],
         props=[("notice", "notice", None, None),
                ("lbl-ferc", "FERC", "FEDERAL ENERGY REGULATORY COMMISSION", ("ferc", 0.1)),
                ("lbl-stamp", "scoping", "OPEN FOR COMMENTS", None),
                ("lbl-locator", "Cook Inlet", "COOK INLET, ALASKA", ("cook", 0.12))],
         sound=[("stamp", "stamp", None, "FERC opens scoping, the stamp lands.")],
         caption="FERC OPENS SCOPING", transition="cut on action",
         carry="The sheet stays as the camera drops into the applicant rows."),
    dict(id="s2-b", li=1, start=7.36, comp="V143Notice", angle="insert", framing="insert", move="tilt down",
         mot="Down the sheet from the applicant to the date the voice reads.", cam_peak=("notice", 0.1),
         purpose="Puts the applicant and the date on the record by lighting them on the notice itself.",
         sees="An insert on the notice, COOK INLET LNG, LLC lighting, PLANNED IMPORT PROJECT lighting, then a tilt down to the date row and an ink line under DATED DECEMBER 16TH.",
         adds="The applicant's legal name and the project type sit on real lines of the document, ink under the date.",
         who="ink underline", verb="runs under the date row", pw="sixteenth", pd=0.13,
         chars=[],
         props=[("notice", "dated December sixteenth", None, None),
                ("lbl-applicant", "Cook Inlet LNG's", "COOK INLET LNG, LLC", None),
                ("lbl-project", "import plan", "PLANNED IMPORT PROJECT", ("import", 0.12))],
         sound=[], caption="COOK INLET LNG, LLC", transition="hard cut, topic turn",
         carry="The ink line hands over to the steel."),
    dict(id="s3-a", li=2, start=11.44, comp="V143Platform", angle="medium", framing="medium", move="tilt up",
         mot="Rise from the waterline to the topsides as the lamp runs.",
         purpose="Turns the argument, the platform is real steel while the floating unit beside it is only an outline.",
         sees="A low elevation of steel platform topsides over the water, the lamp running across the steel, a white dashed hull outline beside it tagged PLANNED, the steel tagged BUILT.",
         adds="Two tags set the code the whole film uses, steel for built and white dashes for planned.",
         who="the lamp", verb="runs across the steel topsides", pw="Platform", pd=0.13,
         chars=[],
         props=[("lbl-planned-hull", "it would convert", "PLANNED", ("convert", 0.1)),
                ("lbl-built", "already stands", "BUILT", ("already", 0.1))],
         sound=[], caption="THE OSPREY PLATFORM", transition="cut",
         carry="The steel's place on the inlet is the next question."),
    dict(id="s3-b", li=2, start=14.84, comp="V143Map", angle="overhead", framing="wide", move="slow push in",
         mot="Close on the West Foreland as the ring draws.",
         purpose="Places the platform on the real map, about two miles off the West Foreland.",
         sees="Cook Inlet terrain from the elevation model, WEST FORELAND marked from the first frame, a white ring of a true two mile radius drawing round the cape and closing, an unlabelled steel platform mark landing on the ring at the end of the ABOUT 2 MI ruler.",
         adds="The ring is drawn at the true two mile radius on real terrain, and a steel mark in the built colour sits on it, two miles from the cape, a schematic of the distance with no bearing claimed.",
         who="white two mile ring", verb="draws round the West Foreland and closes on the steel platform mark", pw="miles", pd=0.3,
         chars=[],
         props=[("lbl-2mi", "about two miles", "ABOUT 2 MI", ("miles", 0.12)),
                ("lbl-wf", "West Foreland", "WEST FORELAND", ("foreland", 0.12))],
         sound=[("tick", "tick", None, "The two miles close round the cape.")],
         caption="ABOUT 2 MILES OFFSHORE", transition="J cut",
         carry="The platform's steel legs lead the tilt down to the seabed."),
    dict(id="s4-a", li=3, start=16.88, comp="V143Lines", angle="medium", framing="medium", move="tilt down",
         mot="Down from the topsides, the legs, to the lines on the seabed.",
         purpose="Shows what is reused, three steel subsea lines lighting in sequence from the platform to shore.",
         sees="A section that tilts down from the platform topsides along its legs to the seabed, three lines lighting one after another from dark to steel grey, never white, tagged BUILT and 3 SUBSEA, ABOUT 2 MI.",
         adds="The reused lines are steel already laid on the seabed, and the subsea run is about two miles.",
         who="three steel subsea lines", verb="light one after another", pw="pipelines", pd=0.25,
         chars=[],
         props=[("lbl-built-lines", "existing", "BUILT", ("existing", 0.12)),
                ("lbl-sub", "three under the inlet", "THREE SUBSEA, ABOUT 2 MI", ("under", 0.12))],
         sound=[], caption="6 PIPELINES TO BE REUSED", transition="J cut",
         carry="The three lit lines run on into the landfall."),
    dict(id="s4-b", li=3, start=20.96, comp="V143Lines", angle="overhead", framing="wide", move="slow push in",
         mot="Onto the landfall where the lines come ashore.",
         purpose="Carries the reused lines ashore at the landfall, three more of them inland.",
         sees="An overhead plan of the landfall, the three steel subsea strokes meeting a tie in block, three separate onshore strokes lighting inland in steel grey.",
         adds="The onshore three are separate lines past the block, about 1.7 miles, so six are counted.",
         who="three onshore lines", verb="light inland from the tie in block", pw="ashore", pd=0.07,
         chars=[],
         props=[("lbl-on", "three ashore", "THREE ONSHORE, ABOUT 1.7 MI", ("ashore", 0.3))],
         sound=[], caption="3 ASHORE", transition="cut on action",
         carry="Three capped steel stubs carry into the ground section."),
    dict(id="s5-a", li=4, start=22.32, comp="V143NewPipe", angle="wide", framing="wide", move="slow pull back",
         mot="Ease back so the short steel stubs and the long white run share the frame.",
         purpose="Shows the new line as white paper, drawn long past three short capped steel stubs.",
         sees="A ground section with soil strata, three short capped steel stubs held in frame on the left the whole shot, and a white pipe drawing long past them off the right edge, 7.7 MI NEW over it.",
         adds="The white run is far longer than the stubs, and its length is given while its route is not.",
         who="white pipe", verb="draws long through the ground", pw="point", pd=0.25,
         chars=[],
         props=[("lbl-77", "seven point seven miles", "7.7 MI NEW", ("seven", 0.16, 2))],
         sound=[], caption="Still, 7.7 miles", transition="match cut",
         carry="The white pipe's end cuts to its joint."),
    dict(id="s5-b", li=4, start=24.36, comp="V143NewPipe", angle="insert", framing="insert", move="slow push in",
         mot="Close on the joint as the caliper closes.",
         purpose="Gives the new pipe its size and marks it as planned, not built.",
         sees="The end of one white pipe joint on two blocks over a dashed trench, a ruled caliper sliding shut on it, 12 IN on the beam, the joint lowering and stopping short, then a dashed PLANNED stamp.",
         adds="A caliper sets the diameter and the joint never reaches the trench, a dashed stamp marks it as paper.",
         who="ruled caliper", verb="closes on the white pipe joint", pw="twelve", pd=0.1,
         chars=[],
         props=[("lbl-12", "twelve inch", "12 IN", ("inch", 0.12)),
                ("lbl-planned", "built onshore", "PLANNED", ("built", 0.12))],
         sound=[("stamp", "stamp", ("built", 0.12), "The PLANNED stamp lands.")],
         caption="12 INCH, ONSHORE", transition="cut",
         carry="The white of the joint returns as the white anchors."),
    dict(id="s6-a", li=5, start=27.76, comp="V143Mooring", angle="overhead", framing="medium", move="slow push in",
         mot="Ease back from 4 percent tight to frame 0's framing for the loop.",
         purpose="Pays the turn, the anchors go slack and dashed because they are only planned, then the deadline is held.",
         sees="The overhead study model again, chains pulling taut, then going slack and dashed as the anchors lift, a PLANNED tag, a gold rule with COMMENTS CLOSE and JANUARY 15TH, 5 P.M. EASTERN held to the end while the unit swings up to 5 degrees on its slack chains and back, the phantom anchors breathe and a glint runs along the gold rule.",
         adds="Solid white becomes dashed outline, drawn and not built, and the deadline gets its date and hour in gold, the only gold in the film.",
         who="the anchors", verb="go slack and dashed, lifting off the slate", pw="planned", pd=0.12,
         chars=[dict(cast_id="anchors", acts_on_words="only planned", verb="go slack and dashed", entrance="E1",
                     entrance_why="They are where frame 0 left them.")],
         props=[("mooring-model", "anchors", None, None),
                ("lbl-planned-anchors", "only planned", "PLANNED", ("planned", 0.42)),
                ("lbl-gold", "comments to FERC close", "COMMENTS CLOSE", ("comments", 0.13)),
                ("lbl-date", "five p.m. Eastern, January fifteenth", "JANUARY 15TH, 5 P.M. EASTERN", ("close", 0.1)),
                ("lbl-15", "fifteenth", "15TH", ("fifteenth", 0.1))],
         sound=[("chime", "chime", ("close", 0.1), "The payoff, the deadline lands in gold.")],
         caption="COMMENTS TO FERC", transition="hard cut, end", hold="payoff, about 4.0 s on the deadline, moving: the unit swings on its slack chains",
         obstacle="Scoping is open, and nothing is built until comments close and FERC reviews.",
         carry="The model eases to frame 0's framing, so the loop restarts on the same anchors."),
]

# judge look-2 A7: effects and their visual events on film.json's clock (sfx_sync.py)
SYNC = json.loads((HERE / "sfx_sync.json").read_text()) if (HERE / "sfx_sync.json").exists() else {}

ACCENT = {0: "seafloor", 1: "scoping", 2: "Platform", 3: "pipelines", 4: "twelve", 5: "planned"}
CLAIMS = {0: ["C27"], 1: ["C24"], 2: ["C26"], 3: ["C29"], 4: ["C28"], 5: ["C27", "C25"]}


def at_of(li, a):
    word, off = a[0], a[1]
    occ = a[2] if len(a) > 2 else 1
    return P(li, word, off, occ)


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
            sy = SYNC.get(s["id"])
            if sy and not sy.get("label"):
                peak = sy["at_s"]
            s["peak"] = peak
            props = []
            for pid, carries, text, a in s["props"]:
                q = {"id": pid, "carries_words": carries}
                if text:
                    q["text_on_screen"] = text
                if a:
                    q["at_s"] = at_of(li, a)
                if sy and sy.get("label") == pid:
                    q["at_s"] = sy["at_s"]
                props.append(q)
            snd = []
            for what, kind, a, why in s["sound"]:
                at = peak if a is None else at_of(li, a)
                if sy:
                    at = sy["at_s"]
                snd.append({"type": "sfx", "what": what, "kind": kind, "at_s": at, "why": why, "gain_db": -26})
            chars = []
            for c in s["chars"]:
                chars.append({"cast_id": c["cast_id"], "acts_on_words": c["acts_on_words"], "verb": c["verb"], "peak_s": peak,
                              "objective": "Hold the floating unit in place on the seafloor.",
                              "obstacle": s.get("obstacle") or "They exist only on paper until FERC finishes scoping.",
                              "entrance": c["entrance"], "entrance_why": c["entrance_why"]})
            cam = {"angle": s["angle"], "move": s["move"], "motivated_by": s["mot"], "easing": "ease in out"}
            if s.get("cam_peak"):
                cam["peak_s"] = at_of(li, s["cam_peak"])
            shot = {
                "shot_id": s["id"], "start_s": round(s["start"], 3), "duration_s": s["dur"], "purpose": s["purpose"],
                "what_the_viewer_sees": s["sees"], "what_it_adds_beyond_the_words": s["adds"],
                "action": {"who": s["who"], "verb": s["verb"], "peak_s": peak, "peak_word": s["pw"]},
                "characters": chars, "props_and_labels": props, "camera": cam,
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
        "proposition": "FERC is scoping a Cook Inlet LNG import plan whose platform and six pipelines exist already, but whose up to thirty anchors and new pipe are still only planned.",
        "payoff_frame": "The study model eased back to frame 0's framing, anchors dashed and slack, the gold COMMENTS CLOSE with JANUARY 15TH, 5 P.M. EASTERN held about 4 seconds.",
        "hook_question": "How much seafloor would up to thirty anchors take?",
        "hook_answered_at_s": P(0, "acres", 0.1),
        "voice": {"sha256": timing["voice_sha256"], "lead_s": timing["lead_s"], "gap_s": timing["gap_s"], "timing": "room/voice_timing.json"},
        "stake": {"words": "Cook Inlet seafloor", "on_screen_s": P(0, "seafloor", 0.1), "shot_id": "s1-b"},
        "protagonist": {"cast_id": "anchors", "named_in_line": "l1", "objective": "Hold a floating gas import unit in Cook Inlet.",
                        "obstacle": "They are only planned, and FERC's scoping and public comments come first."},
        "cast": [{"cast_id": "anchors", "role": "the planned mooring, up to thirty anchors", "named_in_line": "l1", "named_words": "thirty anchors"}],
        "beats": beats,
        "music": {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
        "ending": {"last_line_id": "l6", "loops_to_frame_0": "The overhead study model with its anchors and the steel platform eases back to frame 0's framing, mooring-model in both, so the loop restarts on the same anchors."},
        "length_s": LEN,
        "key_idea_metaphors": {"candidates": [
            "Steel against study white: what exists is steel, what is only on paper is white.",
            "A museum study model of a project not built yet, set beside the real platform.",
            "A plan set unrolled over the real seafloor, its anchors pencilled in."], "chosen": 0},
        "notes": "Weighed three pictures for the key idea and chose steel against study white. Every scene is code; the map is ak-cookinlet-dem through akProject with gazetteer labels and a true 2 mile ring.",
        "kit": "film/kit.json",
    }
    import datetime
    plan["planned_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return plan, shots


def kit(shots):
    # One kit event per shot on its action peak, keyed to seconds (line 5's caption words are rewritten
    # in film.json for the 'Still, 7.7 miles' card, so no kit event may key on its words).
    ev = [{"prop": "k", "act": "show", "at": {"s": s["peak"]}} for s in shots]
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
