"""Builds scene_plan.json and kit.json for 2026-12-23-velocity-3 from the locked voice timing."""
import json
from pathlib import Path
E = "2026-12-23-velocity-3"
ROOT = Path("/home/user/velocity-worktree")
OUT = ROOT / "out/velocity" / E
T = json.loads((ROOT / "out" / E / "room/voice_timing.json").read_text())
W = T["words"]; LINES = T["lines"]
END = round(T["length_s"] + 1.75, 2)

def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line and w["norm"] == word.lower():
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")

AMB = lambda at: {"type": "ambience", "what": "terminal room tone", "at_s": at, "why": "a quiet concourse bed under the voice"}
def sfx(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -28}
def ch(cid, words, verb, line, word, ent, obj, obs, why=None):
    c = {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": wt(line, word),
         "objective": obj, "obstacle": obs, "entrance": ent}
    if why: c["entrance_why"] = why
    return c

TRAV_OBJ = "get through Anchorage's checkpoint faster"
TRAV_OBS = "a two hundred nineteen dollar yearly fee and TSA screening still ahead"
OFF_OBJ = "bring CLEAR's ID lanes to the South Terminal checkpoint"
OFF_OBS = "no CLEAR lane anywhere in Alaska before this one"

S = []
def shot(line, sid, start, end, **k):
    S.append((line, sid, start, end, k))

t2 = round(wt(1, "now") + 0.2, 2); t3 = round(wt(2, "so") + 0.2, 2)
t4 = round(wt(3, "but") + 0.2, 2); t5 = round(wt(4, "still") + 0.2, 2)
# ---- line 1
shot(0, "s1a", 0.00, 2.40, scene="card", framing="insert", angle="insert",
     purpose="Put the yearly price on a membership card in the first second",
     sees="A blue CLEAR plus member card spins onto a dark counter and a price tag reading $219 snaps onto it on nineteen, then per year prints under it",
     adds="the membership is a card a traveler carries, and the plus tier is the one priced",
     action=("the price tag", "snaps onto the member card", 0, "nineteen"),
     chars=[], props=[{"id": "tag", "carries_words": "Two hundred nineteen dollars a year", "text_on_screen": "$219"}],
     camera={"angle": "insert", "move": "slow creep in", "motivated_by": "the card spins toward the lens", "easing": "decel"},
     carry="the card's blue carries into the terminal", transition="cut",
     sound=[sfx("drop", "tag snaps onto the card", wt(0, "nineteen"), "the price is the hook, the snap makes it land")],
     cap="CLEAR PLUS, PER MEMBER")
shot(0, "s1b", 2.40, 3.55, scene="lane", framing="wide", angle="wide",
     purpose="Show who pays, a traveler walking into the Anchorage checkpoint with a bag",
     sees="Under the terminal's glass wall, with the Chugach and a parked jet behind it, a traveler walks across the terrazzo toward a CLEAR pod on travelers",
     adds="the checkpoint itself, a kiosk pod ahead of the security line",
     action=("the traveler", "walks toward the CLEAR pod", 0, "travelers"),
     chars=[("reader", "travelers", "walks toward the CLEAR pod", 0, "travelers", "E3", TRAV_OBJ, TRAV_OBS, "already mid stride in the terminal when we cut in")],
     props=[{"id": "pod", "carries_words": "airport lane"}],
     camera={"angle": "wide", "move": "track", "motivated_by": "the traveler's walk", "easing": "standard"},
     carry="the walk leads the eye to the price sheet", transition="cut on the walk",
     sound=[AMB(2.40)], cap="AT TED STEVENS ANCHORAGE")
shot(0, "s1c", 3.55, t2, scene="price", framing="medium close", angle="close",
     purpose="Pin the price to its source, CLEAR's own listed rate, read on listed",
     sees="On the same dark counter as the card, CLEAR's own page: $219 annually lights up on listed, with over 150 lanes and 65 airports under it",
     adds="the price is CLEAR's national listing, and the network it buys, over 150 lanes at 65 airports",
     action=("the price sheet", "lights up its listed price row", 0, "listed"),
     chars=[], props=[{"id": "sheet", "carries_words": "listed price"}],
     camera={"angle": "close", "move": "push in", "motivated_by": "the lit row draws the camera", "easing": "standard"},
     carry="a lit row carries into the airport's notice", transition="match cut on the lit row",
     sound=[AMB(3.55)], cap="CLEAR'S OWN LISTING", hold="hold on the listed price row so the source reads")
# ---- line 2
shot(1, "s2a", t2, 8.70, scene="notice", framing="medium close", angle="medium",
     purpose="Show the airport announcing the opening, the official presenting its notice on open",
     sees="In the terminal, an airport official holds up the release headed Launch of CLEAR, Ted Stevens Anchorage, and presents it on open: South Terminal, CLEAR+ lanes",
     adds="who announced it, the airport system, and where the lanes are, the South Terminal",
     action=("the airport official", "presents the launch notice", 1, "open"),
     chars=[("official", "open", "presents the launch notice", 1, "open", "E3", OFF_OBJ, OFF_OBS, "already at the notice when the cut arrives")],
     props=[{"id": "launch", "carries_words": "the airport says"}],
     camera={"angle": "medium", "move": "hold", "motivated_by": "the official's gesture leads to the notice", "easing": "standard"},
     carry="the notice gives way to the map of the state", transition="cut",
     sound=[AMB(t2)], cap="ALASKA AIRPORT SYSTEM")
shot(1, "s2b", 8.70, t3, scene="map", framing="medium", angle="overhead",
     purpose="Make first in Alaska a place, the coast traces and Anchorage is pinned",
     sees="On a terminal display panel, a map of Alaska traces its coast on first, then a single pin drops on Anchorage on Alaska, the only one in the state",
     adds="the scale, one pin in a state this size, and where Anchorage sits",
     action=("the Alaska map", "traces its coastline", 1, "first"),
     chars=[], props=[{"id": "ak", "carries_words": "all of Alaska", "text_on_screen": "ANCHORAGE", "at_s": wt(1, "alaska")}],
     camera={"angle": "overhead", "move": "slow creep in", "motivated_by": "the pin pulls the eye to Anchorage", "easing": "decel"},
     carry="the pin carries down into the terminal", transition="cut down from the map to the floor",
     sound=[sfx("pop", "pin drops", wt(1, "alaska"), "one pin, the first in the state")],
     cap="FIRST CLEAR IN THE STATE", hold="hold on the lone pin so the scale reads")
# ---- line 3
shot(2, "s3a", t3, 15.40, scene="lane", framing="medium", angle="medium",
     purpose="Show the member acting, the traveler reaching to the pod to prove identity",
     sees="The traveler reaches to the CLEAR pod on prove and its screen lights up and runs",
     adds="the check is a kiosk the member uses alone, no agent at a desk",
     action=("the traveler", "reaches to the CLEAR pod", 2, "prove"),
     chars=[("reader", "prove", "reaches to the CLEAR pod", 2, "prove", "E1", TRAV_OBJ, TRAV_OBS, "already at the pod, mid reach, the walk from s1b finished off screen")],
     props=[{"id": "pod", "carries_words": "their own South Terminal lanes"}],
     camera={"angle": "medium", "move": "dolly in", "motivated_by": "the reach toward the pod", "easing": "standard"},
     carry="the pod's light carries to the checkpoint plan", transition="cut in on the reach",
     sound=[AMB(t3)], cap="SOUTH TERMINAL CHECKPOINT")
shot(2, "s3b", 15.40, t4, scene="route", framing="medium close", angle="close",
     purpose="Show the order of the route, CLEAR lane first and TSA screening still after it",
     sees="On the dark counter, a card titled Two steps: Identity, CLEAR+ lane is ticked on lanes, then Bags, screening belt lights up on TSA",
     adds="what CLEAR covers is the identity step, the bag screening still follows it",
     action=("the checkpoint sheet", "lights up TSA screening", 2, "tsa"),
     chars=[], props=[{"id": "route", "carries_words": "TSA screening"}],
     camera={"angle": "close", "move": "track down the rows", "motivated_by": "the tick moves down the route", "easing": "standard"},
     carry="the lit step carries back to the pod", transition="cut",
     sound=[AMB(15.40)],
     cap="ID FIRST, BAGS NEXT")
# ---- line 4
shot(3, "s4a", t4, 19.30, scene="lane", framing="medium", angle="reverse",
     purpose="Turn the camera around, the pod runs its check on the member",
     sees="From behind the pod the screen faces the traveler and runs its check on check",
     adds="what the member faces, a camera screen, not a person",
     action=("the CLEAR pod", "runs its identity check", 3, "check"),
     chars=[("reader", "check", "looks into the pod", 3, "check", "E1", TRAV_OBJ, TRAV_OBS, "already facing the pod, now seen from the pod's side")],
     props=[{"id": "pod", "carries_words": "that check"}],
     camera={"angle": "reverse", "move": "arc", "motivated_by": "we swing to the pod's side as it runs", "easing": "standard"},
     carry="the screen's glow carries into the face scan", transition="cut in to the screen",
     sound=[AMB(t4)], cap="THE POD RUNS THE CHECK")
shot(3, "s4b", 19.30, t5, scene="face", framing="extreme close", angle="close",
     purpose="Show the technology doing its job, a face outline scanned and matched",
     sees="A drawn face outline fills the pod screen, a scan line sweeps it on face and the frame turns green, labelled in CLEAR's words",
     adds="face first is CLEAR's own phrase, and the face is a drawing, not a real person",
     action=("the face scan", "sweeps and matches the face", 3, "face"),
     chars=[], props=[{"id": "scan", "carries_words": "face first technology", "text_on_screen": "\"FACE FIRST\", CLEAR'S WORDS"}],
     camera={"angle": "close", "move": "hold", "motivated_by": "the scan holds centre frame", "easing": "standard"},
     carry="the scan's green carries into the price sheet", transition="cut",
     sound=[sfx("beep", "scan beep", wt(3, "face"), "the match is the machine acting, the beep confirms it")],
     cap="CLEAR'S PHRASE", hold="hold on the scan while the pause before the last line breathes")
# ---- line 5
shot(4, "s5a", t5, 27.10, scene="rate", framing="medium close", angle="medium",
     purpose="Bring back the traveler, turning to the card that names who CLEAR says pays less",
     sees="In the terminal the traveler turns to CLEAR's rate card beside her as the row Military, lower lights on military under List, $219, then nods as Government, lower lights on government",
     adds="the lower rate set against the list price of $219, before the new number lands",
     action=("the rate card", "lights its military row", 4, "military"),
     chars=[("reader", "military", "turns to look at the lit military row", 4, "military", "E1", TRAV_OBJ, "the full price is two hundred nineteen dollars", "already at the rate card in the terminal, mid point")],
     props=[{"id": "rate", "carries_words": "military members and government workers"}],
     camera={"angle": "medium", "move": "truck", "motivated_by": "the traveler's look toward the card", "easing": "standard"},
     carry="the sheet's last row carries onto the card", transition="cut on the look",
     sound=[AMB(t5)], cap="CLEAR'S DISCOUNTED RATE")
shot(4, "s5b", 27.10, END, scene="card", framing="insert", angle="insert",
     purpose="Pay off on the same card, the old tag is struck on less and the lower price lands and holds",
     sees="Back on the member card, the $219 tag is struck through on less, then a $125 tag lands on five and holds",
     adds="the gap between the two prices on one card, ninety four dollars a year",
     action=("the new price tag", "lands on the member card", 4, "five"),
     chars=[], props=[{"id": "tag", "carries_words": "pay less", "text_on_screen": "$219", "at_s": wt(4, "less")},
                      {"id": "tag2", "carries_words": "one hundred twenty five dollars a year", "text_on_screen": "$125"}],
     camera={"angle": "insert", "move": "hold", "motivated_by": "the payoff holds still for the price", "easing": "standard"},
     carry="the card returns to the opening frame", transition="cut",
     sound=[sfx("paper", "pen strike across the old tag", wt(4, "less"), "the full price is crossed out"),
            sfx("chime", "soft chime as the new tag lands", wt(4, "five"), "the payoff price lands with a chime")],
     cap="MILITARY AND GOVERNMENT", hold="payoff hold on the $125 tag, held past the last word with no camera move")

ACCENT = ["nineteen", "first", "prove", "face", "five"]
LINE_CLAIMS = [["V08", "V01"], ["V01"], ["V03", "V04"], ["V06"], ["V09"]]
BEATS = [("b1", "CLEAR's listed price for its Anchorage lane is two hundred nineteen dollars a year.", "THEREFORE"),
         ("b2", "The airport says CLEAR is now open, the company's first in Alaska.", "THEREFORE"),
         ("b3", "Members prove who they are in South Terminal lanes, then go on to TSA screening.", "BUT"),
         ("b4", "CLEAR says the check runs on what it calls face first technology.", "BUT"),
         ("b5", "CLEAR says military members and government workers pay one hundred twenty five dollars a year.", "END")]

beats = []
for bi, (bid, summ, link) in enumerate(BEATS):
    ln = LINES[bi]; shots = []
    for (li, sid, a, b, k) in S:
        if li != bi: continue
        who, verb, al, aw = k["action"]
        sh = {"shot_id": sid, "start_s": a, "duration_s": round(b - a, 3), "purpose": k["purpose"],
              "what_the_viewer_sees": k["sees"], "what_it_adds_beyond_the_words": k["adds"],
              "action": {"who": who, "verb": verb, "peak_s": wt(al, aw), "peak_word": aw},
              "characters": [ch(*c) for c in k["chars"]], "props_and_labels": k["props"],
              "camera": k["camera"], "carry_into_next_cut": k["carry"], "transition": k["transition"],
              "sound": k["sound"], "caption_chunk": k["cap"], "framing": k["framing"], "scene": k["scene"]}
        if "hold" in k: sh["hold"] = k["hold"]
        shots.append(sh)
    aw = ACCENT[bi]
    beats.append({"beat_id": bid, "summary": summ, "link_to_next": link,
                  "lines": [{"line_id": f"l{bi+1}", "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": aw, "accent_word_s": wt(bi, aw), "claim_ids": LINE_CLAIMS[bi], "shots": shots}]})

pp = OUT / "scene_plan.json"
old = json.loads(pp.read_text()) if pp.exists() else {}
plan = {"film_id": E, "edition": E, "fps": 30,
        "proposition": "CLEAR has opened its first Alaska lanes at Anchorage's South Terminal, at a listed two hundred nineteen dollars a year, checking members with what it calls face first technology before TSA screening.",
        "payoff_frame": "The same member card, the $219 tag struck through and the $125 rate for military members and government workers landed beside it, held.",
        "hook_question": "What does Anchorage's new airport lane cost, and who gets it cheaper?",
        "hook_answered_at_s": wt(4, "five"),
        "voice": {"sha256": T["voice_sha256"], "timing": "out/" + E + "/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
        "stake": {"words": "Two hundred nineteen dollars a year", "on_screen_s": wt(0, "nineteen"), "shot_id": "s1a"},
        "protagonist": {"cast_id": "reader", "named_in_line": "l1", "objective": TRAV_OBJ, "obstacle": TRAV_OBS},
        "cast": [{"cast_id": "reader", "role": "an Anchorage traveler who could join CLEAR", "named_in_line": "l1", "named_words": "Anchorage travelers"},
                 {"cast_id": "official", "role": "the Alaska International Airport System, no real likeness", "named_in_line": "l2", "named_words": "airport"}],
        "beats": beats,
        "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
        "ending": {"last_line_id": "l5", "loops_to_frame_0": "the last frame settles on the same member card and price tag on the dark counter as frame 0"},
        "length_s": END,
        "key_idea_metaphors": {"candidates": ["a price tag on a member card", "a turnstile that only opens for a paid card", "a ticket stub torn at the gate"], "chosen": "a price tag on a member card, because the film is about what a yearly membership costs and who pays less, and one tag that can be struck and replaced on the same card shows both prices in a single object; the turnstile reads as a barrier CLEAR does not put up (every member still goes on to TSA screening), and a ticket stub reads as a one time fare, not a yearly fee"},
        "notes": "Cut round 3: the house office set is replaced by a drawn South Terminal (glass curtain wall, the Chugach, terrazzo floor, stanchions), the map sits on a terminal display panel, the ILLUSTRATION tag is drawn at 56 px by each shot, every letter sits inside x 120 to 900, and the music lands its real ending in the last two seconds. Illustration throughout, no real likeness of any traveler, official or CLEAR staff. Prices and face first wording are CLEAR's, never the airport's. South Terminal only, no eGate shown. Cut round 1 (A12): faster-whisper writes the two spoken prices as $219 and $125, so the cut is measured on its own whisper transcript with only those two figures written out as the words said."}
pp.write_text(json.dumps(plan, indent=1) + "\n")
print("plan written", sum(len(l["shots"]) for b in beats for l in b["lines"]), "shots, length", END)
