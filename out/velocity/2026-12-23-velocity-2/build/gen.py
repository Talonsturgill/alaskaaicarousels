"""Builds scene_plan.json and kit.json for 2026-12-23-velocity-2 from the locked voice timing."""
import json, sys
from pathlib import Path
E = "2026-12-23-velocity-2"
ROOT = Path("/home/user/velocity-worktree")
OUT = ROOT / "out/velocity" / E
T = json.loads((ROOT / "out" / E / "room/voice_timing.json").read_text())
W = T["words"]
LINES = T["lines"]

def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line and w["norm"] == word.lower():
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")

L = 0  # line index helpers
AMB = lambda at, why="room tone holds the office under the voice": {"type": "ambience", "what": "room tone", "at_s": at, "why": why}
def sfx(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -28}

def ch(cid, words, verb, line, word, ent, obj, obs, why=None, occ=1):
    c = {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": wt(line, word, occ),
         "objective": obj, "obstacle": obs, "entrance": ent}
    if why: c["entrance_why"] = why
    return c

FIRM_OBJ = "win the State's defense work inside twenty pages"
FIRM_OBS = "a question on its technology, generative AI and privilege"
OFF_OBJ = "find outside counsel to defend Alaska in court"
OFF_OBS = "the request binds no one to a contract"

# shot table: (line, id, start, end, dict)
S = []
def shot(line, sid, start, end, **k):
    S.append((line, sid, start, end, k))

# ---- line 0
shot(0, "s1a", 0.00, 2.00, scene="desk", framing="insert", angle="insert",
     purpose="Put the twenty page limit in the viewer's hands as a physical stack before any words land",
     sees="A short stack of white reply pages riffles on a dark desk and a large 20 stamps onto the top sheet on pages",
     adds="the limit made physical, a thin stack of paper, labelled excluding attachments",
     action=("the reply stack", "fans out and takes a 20 stamp", 0, "pages"),
     chars=[], props=[{"id": "stack", "carries_words": "Twenty pages", "text_on_screen": "20"}],
     camera={"angle": "insert", "move": "slow creep in", "motivated_by": "the pages riffle toward the lens", "easing": "decel"},
     carry="the same white page carries into the State's notice", transition="cut",
     sound=[sfx("paper", "paper riffle as the stack fans", wt(0, "pages"), "the stack is the cap, the riffle makes it tactile")],
     cap="EACH FIRM'S REPLY")
shot(0, "s1b", 2.00, 3.40, scene="rfi", framing="medium close", angle="wide",
     purpose="Show who asks, the State of Alaska's lawyers, posting the request for outside counsel",
     sees="A State official at an easel presents a notice headed Request for Information, Torts and Employment Claims Outside Counsel",
     adds="the notice's real title, torts and employment claims, and that the State posts it",
     action=("the State official", "presents the notice", 0, "court"),
     chars=[("official", "court", "presents the notice", 0, "court", "E3", OFF_OBJ, OFF_OBS, "already at work on the notice when we cut in")],
     props=[{"id": "rfi", "carries_words": "defending Alaska in court"}],
     camera={"angle": "wide", "move": "hold", "motivated_by": "the official's gesture leads the eye to the notice", "easing": "standard"},
     carry="the notice's row carries into the close up", transition="cut",
     sound=[AMB(2.00)], cap="STATE OF ALASKA, DEPT OF LAW")
shot(0, "s1c", 3.40, 6.36, scene="rfi", framing="medium close", angle="close",
     purpose="Land the cap as a rule written in the notice itself, read on the word cap",
     sees="Close on the notice, the row Responses may not exceed 20 pages lights up on cap, then excluding attachments is marked",
     adds="the exact wording of the limit and that attachments sit outside it",
     action=("the notice", "lights up its page limit row", 0, "cap"),
     chars=[], props=[{"id": "rfi", "carries_words": "cap"}],
     camera={"angle": "close", "move": "push in", "motivated_by": "the highlighted row draws the camera", "easing": "standard"},
     carry="a highlighted row carries into the firm's copy", transition="match cut on the highlighted row",
     sound=[AMB(3.40)], cap="REPLIES CAPPED AT 20 PAGES", hold="hold on the limit row so the cap reads")
# ---- line 1
shot(1, "s2a", 6.36, 9.30, scene="firm", framing="medium close", angle="medium",
     purpose="Turn to the firm, which finds one question that asks about its technology",
     sees="A lawyer for an outside firm points at a question on the firm's copy of the request, the line Describe your use of technology",
     adds="the firm's side of the desk, and the question is one line of a longer form",
     action=("the firm's lawyer", "points at the technology question", 1, "describe"),
     chars=[("reader", "describe", "points at the technology question", 1, "describe", "E3", FIRM_OBJ, FIRM_OBS, "already reading the request when the cut arrives")],
     props=[{"id": "q", "carries_words": "describe its technology"}],
     camera={"angle": "medium", "move": "hold", "motivated_by": "the lawyer's point carries the eye", "easing": "standard"},
     carry="the question rows carry into the close up", transition="cut",
     sound=[AMB(6.36)], cap="ONE QUESTION")
shot(1, "s2b", 9.30, 11.55, scene="firm", framing="medium close", angle="close",
     purpose="Name the tools the question lists, landing matter management on its word",
     sees="Close on the question rows, e-discovery tools already listed, matter management systems is ticked on matter",
     adds="e-discovery tools, a third tool the voice skips",
     action=("the question form", "ticks matter management systems", 1, "matter"),
     chars=[], props=[{"id": "q", "carries_words": "matter management systems"}],
     camera={"angle": "close", "move": "track down the rows", "motivated_by": "the tick moves down the list", "easing": "standard"},
     carry="the list's last row carries into the chip", transition="cut",
     sound=[AMB(9.30)], cap="E-DISCOVERY, MATTER SYSTEMS")
shot(1, "s2c", 11.55, 13.46, scene="firm", framing="insert", angle="insert",
     purpose="Answer the hook, the question reaches generative AI, shown on its word",
     sees="A red chip reading Generative AI snaps onto the bottom of the question as the voice says generative",
     adds="the AI line is one item on a State legal form, not a policy",
     action=("the generative AI chip", "snaps onto the question", 1, "generative"),
     chars=[], props=[{"id": "ai", "carries_words": "generative AI", "text_on_screen": "GENERATIVE AI"}],
     camera={"angle": "insert", "move": "hold", "motivated_by": "the chip lands in frame centre", "easing": "standard"},
     carry="the chip's red carries into the client file", transition="cut",
     sound=[sfx("pop", "chip pop", wt(1, "generative"), "the answer to the hook lands with a sound")],
     cap="AND GENERATIVE AI")
# ---- line 2
shot(2, "s3a", 13.46, 17.85, scene="file", framing="medium close", angle="medium",
     purpose="Show the second half of the question as the firm's duty, guarding a client's file",
     sees="The lawyer reaches for a client file on the desk and closes it over as the voice says protects",
     adds="what is being protected, a client's file of communications and strategy",
     action=("the firm's lawyer", "reaches to close the client file", 2, "protects"),
     chars=[("reader", "protects", "reaches to close the client file", 2, "protects", "E2", FIRM_OBJ, FIRM_OBS, "walks in to the file desk from the question")],
     props=[{"id": "cf", "carries_words": "client confidentiality"}],
     camera={"angle": "medium", "move": "arc", "motivated_by": "the reach swings us around the desk", "easing": "standard"},
     carry="the client file carries into the insert", transition="cut in on the reach",
     sound=[AMB(13.46)], cap="HOW IT GUARDS CLIENTS", hold="hold on the reach to the client file while the question is read")
shot(2, "s3b", 17.85, 19.50, scene="file", framing="medium close", angle="insert",
     purpose="Mark privilege as the thing the tools must not leak, stamped on its word",
     sees="Insert on the client file, a red PRIVILEGED stamp slams on as the voice says privilege",
     adds="privilege as a stamp on a real file, the legal status the tools must keep",
     action=("the client file", "takes a PRIVILEGED stamp", 2, "privilege"),
     chars=[], props=[{"id": "cf", "carries_words": "privilege", "text_on_screen": "PRIVILEGED"}],
     camera={"angle": "insert", "move": "hold", "motivated_by": "the stamp hits frame centre", "easing": "standard"},
     carry="the stamp's red carries into the State's terms", transition="cut",
     sound=[sfx("stamp", "rubber stamp hit", wt(2, "privilege"), "the stamp is privilege made physical")],
     cap="AND PRIVILEGE")
# ---- line 3
shot(3, "s4a", 19.50, 23.20, scene="terms", framing="medium close", angle="wide",
     purpose="Bring back the State, which says plainly that asking commits it to nothing",
     sees="The State official turns to the terms page of the notice and shakes her head on not",
     adds="the State's own terms page, the fine print behind the question",
     action=("the State official", "shakes her head at the terms", 3, "not"),
     chars=[("official", "not", "shakes her head at the terms", 3, "not", "E2", OFF_OBJ, OFF_OBS, "walks back to the terms page")],
     props=[{"id": "terms", "carries_words": "the request"}],
     camera={"angle": "wide", "move": "truck", "motivated_by": "the official's turn to the page", "easing": "standard"},
     carry="the terms page carries into the stamp", transition="cut",
     sound=[AMB(19.50)], cap="THE STATE'S TERMS")
shot(3, "s4b", 23.20, 25.59, scene="terms", framing="medium close", angle="close",
     purpose="Make the no commitment rule readable in the notice's own words",
     sees="Close on the terms page, a stamp reading NOT BINDING, NO AWARD PROMISED lands as the voice says contract",
     adds="the notice's own terms, not binding and no award promised",
     action=("the terms page", "takes a NOT BINDING stamp", 3, "contract"),
     chars=[], props=[{"id": "terms", "carries_words": "award any contract", "text_on_screen": "NOT BINDING"}],
     camera={"angle": "close", "move": "push in", "motivated_by": "the stamp pulls us to the page", "easing": "standard"},
     carry="the stamp's frame carries to the firm's desk", transition="cut",
     sound=[sfx("stamp", "stamp thud", wt(3, "contract"), "the no commitment line lands as a hard stop")],
     cap="NO CONTRACT PROMISED")
# ---- line 4
shot(4, "s5a", 25.59, 26.90, scene="firm", framing="medium close", angle="wide",
     purpose="Hand the move to the firms, the lawyer walks off to start writing",
     sees="The firm's lawyer walks across the office toward the reply desk on move",
     adds="the firm acting, it walks to its own desk to start the reply",
     action=("the firm's lawyer", "walks to the reply desk", 4, "move"),
     chars=[("reader", "move", "walks to the reply desk", 4, "move", "E2", FIRM_OBJ, "a fixed deadline and a twenty page cap", "walks in from the question desk")],
     props=[{"id": "q", "carries_words": "the next move"}],
     camera={"angle": "wide", "move": "track", "motivated_by": "the walk", "easing": "standard"},
     carry="the walk carries onto the reply stack", transition="cut on the walk",
     sound=[AMB(25.59)], cap="THE FIRMS' MOVE")
shot(4, "s5b", 26.90, 31.94, scene="desk", framing="insert", angle="insert",
     purpose="Pay off with the deadline landing beside the twenty page stack and hold it",
     sees="Back on the reply stack, a calendar card drops in beside it on January reading January 12th, 2027, then 2 P.M. Alaska time lights on two",
     adds="the year 2027 and AKST, and the deadline sits beside the same twenty pages",
     action=("the calendar card", "drops in beside the stack", 4, "January"),
     chars=[], props=[{"id": "cal", "carries_words": "January twelfth", "text_on_screen": "JANUARY 12TH, 2027"},
                      {"id": "time", "carries_words": "two PM Alaska time", "text_on_screen": "2 P.M. AKST", "at_s": wt(4, "two")}],
     camera={"angle": "insert", "move": "hold", "motivated_by": "the payoff holds still for the date", "easing": "standard"},
     carry="the stack returns to the opening frame", transition="cut",
     sound=[sfx("chime", "soft chime as the card lands", wt(4, "january"), "the payoff date lands with a chime")],
     cap="WRITTEN RESPONSES DUE", hold="payoff hold on the deadline beside the stack, held past the last word with no camera move")

ACCENT = [("pages", 1), ("generative", 1), ("privilege", 1), ("not", 1), ("january", 1)]
LINE_CLAIMS = [["V08", "V11"], ["V03"], ["V04"], ["V12"], ["V05", "V06"]]
BEATS = [("b1", "Outside firms that want to defend Alaska get twenty pages to reply.", "BUT"),
         ("b2", "One question asks each firm to describe its technology, up to generative AI.", "THEREFORE"),
         ("b3", "The same question asks how each firm protects confidentiality and privilege.", "BUT"),
         ("b4", "The State says the request commits it to no contract.", "THEREFORE"),
         ("b5", "Responses are due January 12th at 2 PM Alaska time.", "END")]

beats = []
for bi, (bid, summ, link) in enumerate(BEATS):
    ln = LINES[bi]
    shots = []
    for (li, sid, a, b, k) in S:
        if li != bi:
            continue
        who, verb, al, aw = k["action"]
        sh = {"shot_id": sid, "start_s": a, "duration_s": round(b - a, 3), "purpose": k["purpose"],
              "what_the_viewer_sees": k["sees"], "what_it_adds_beyond_the_words": k["adds"],
              "action": {"who": who, "verb": verb, "peak_s": wt(al, aw), "peak_word": aw},
              "characters": [ch(*c) for c in k["chars"]], "props_and_labels": k["props"],
              "camera": k["camera"], "carry_into_next_cut": k["carry"], "transition": k["transition"],
              "sound": k["sound"], "caption_chunk": k["cap"], "framing": k["framing"], "scene": k["scene"]}
        if "hold" in k:
            sh["hold"] = k["hold"]
        shots.append(sh)
    aw, occ = ACCENT[bi]
    beats.append({"beat_id": bid, "summary": summ, "link_to_next": link,
                  "lines": [{"line_id": f"l{bi+1}", "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": aw, "accent_word_s": wt(bi, aw), "claim_ids": LINE_CLAIMS[bi], "shots": shots}]})

old = {}
pp = OUT / "scene_plan.json"
if pp.exists():
    old = json.loads(pp.read_text())
plan = {"film_id": E, "edition": E, "fps": 30,
        "proposition": "Alaska's Department of Law caps outside firms' replies at twenty pages and asks each one how it uses generative AI and protects client privilege, with responses due January 12th.",
        "payoff_frame": "The deadline, January 12th, 2027, 2 P.M. AKST, landing on a calendar card beside the twenty page reply stack, held.",
        "hook_question": "What does Alaska ask of the law firms that want to defend it in court?",
        "hook_answered_at_s": wt(1, "generative"),
        "voice": {"sha256": T["voice_sha256"], "timing": "out/" + E + "/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
        "stake": {"words": "defending Alaska", "on_screen_s": 2.0, "shot_id": "s1a"},
        "protagonist": {"cast_id": "reader", "named_in_line": "l1", "objective": FIRM_OBJ, "obstacle": FIRM_OBS},
        "cast": [{"cast_id": "reader", "role": "a lawyer at an outside law firm answering the request", "named_in_line": "l1", "named_words": "law"},
                 {"cast_id": "official", "role": "the State of Alaska's Department of Law, no real likeness", "named_in_line": "l1", "named_words": "Alaska"}],
        "beats": beats,
        "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
        "ending": {"last_line_id": "l5", "loops_to_frame_0": "the last frame settles on the same twenty page reply stack and desk as frame 0"},
        "length_s": round(T["length_s"] + 1.4, 2),
        "key_idea_metaphors": {"candidates": ["a twenty page stack of paper as the cap", "a question form with tools ticked down it", "a PRIVILEGED stamp on a client file"], "chosen": "the twenty page stack, opened and closed on"},
        "notes": "Weighed three pictures for the key idea, the stack, the form and the stamp. Illustration, no real likeness of any official or firm."}
pp.write_text(json.dumps(plan, indent=1) + "\n")
print("plan written", sum(len(l["shots"]) for b in beats for l in b["lines"]), "shots")
