"""Round 2 fixes to scene_plan.json (keeps timing, words and the beat grid; rewrites what each
shot shows so the plan matches the custom components, and puts the track's real ending back)."""
import json
from pathlib import Path
P = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-2/scene_plan.json")
plan = json.loads(P.read_text())
shots = {s["shot_id"]: s for b in plan["beats"] for l in b["lines"] for s in l["shots"]}
E3 = "E3"
def upd(sid, **k):
    s = shots[sid]
    for key, v in k.items():
        if key == "verb":
            s["action"]["verb"] = v
            for c in s["characters"]:
                c["verb"] = v
        elif key == "who":
            s["action"]["who"] = v
        elif key == "why":
            for c in s["characters"]:
                c["entrance"] = E3
                c["entrance_why"] = v
        elif key == "camera":
            s["camera"].update(v)
        else:
            s[key] = v

upd("s1a", what_the_viewer_sees="From frame 0 a solid red 20 sits on a short stack of reply pages under the words State of Alaska seeks lawyers to defend it in court; the fanned top sheets square up and the 20 punches on pages",
    what_it_adds_beyond_the_words="who asks and why it lands on Alaskans, the State seeking lawyers, plus page cap per firm, excluding attachments",
    props_and_labels=[{"id": "stack", "carries_words": "Twenty pages", "text_on_screen": "20"},
                      {"id": "stake", "carries_words": "defending Alaska in court", "text_on_screen": "STATE OF ALASKA seeks lawyers to defend it in court", "at_s": 0.0},
                      {"id": "cap", "carries_words": "cap", "text_on_screen": "PAGE CAP PER FIRM, EXCLUDING ATTACHMENTS"}],
    carry_into_next_cut="the words State of Alaska sit top left and carry into the same heading on the State's notice")
upd("s1b", what_the_viewer_sees="The State official stands on the office floor under the State's notice, State of Alaska, Dept of Law, Outside counsel, and raises a hand to present it as its row Tort and employment claims in court lights on court",
    what_it_adds_beyond_the_words="the notice itself, outside counsel for tort and employment claims, the kind of cases the lawyers would defend",
    who="the State official", verb="presents the notice",
    why="already standing under the notice when the cut lands",
    props_and_labels=[{"id": "rfi", "carries_words": "defending Alaska in court", "text_on_screen": "Tort and employment claims in court", "at_s": shots["s1b"]["action"]["peak_s"]}],
    camera={"move": "slow push in", "motivated_by": "the official's raised hand leads the eye up to the notice"},
    carry_into_next_cut="the same notice and its navy State of Alaska band carry into the close up")
upd("s1c", what_the_viewer_sees="Close on the same notice, Request for Information, Issued December 23rd; the row Responses may not exceed 20 pages lights amber on cap, then Excluding attachments is ticked on reply",
    carry_into_next_cut="an amber highlighted row near the top of a page carries into the firm's question, lit the same way")
upd("s2a", what_the_viewer_sees="The firm's lawyer stands at her board under the request's one question and points up at it; Describe your use of technology lights amber on describe",
    what_it_adds_beyond_the_words="the firm's side, the lawyer at work on the State's page, and the question is one line of a longer form",
    verb="points at the technology question", why="already at her board reading the request when the cut arrives",
    props_and_labels=[{"id": "q", "carries_words": "describe its technology", "text_on_screen": "Describe your use of technology"}],
    camera={"move": "slow push in", "motivated_by": "the lawyer's point carries the eye up to the question"},
    carry_into_next_cut="the same question page carries into its close up")
upd("s2b", what_the_viewer_sees="Close on the question, Describe your use of technology; E-discovery tools is ticked, then Matter management systems is ticked on matter",
    carry_into_next_cut="the ticked matter management row carries into the insert")
upd("s2c", what_the_viewer_sees="Insert on the foot of the question, Matter management systems ticked; a red band reading GENERATIVE AI snaps on below it on generative, then Same question on the State's form",
    what_it_adds_beyond_the_words="the AI line is one item on the State's own form, the same question, not a policy",
    carry_into_next_cut="the question's red band hands over to the client file the same question asks about")
upd("s3a", what_the_viewer_sees="The lawyer stands behind her desk; a client file lies open on it and she reaches and swings its cover shut on protects, showing CLIENT FILE",
    what_it_adds_beyond_the_words="what is being protected, a client's own file, closed by the lawyer's hand",
    verb="reaches and closes the client file", why="already at her desk when the cut lands, the file open in front of her",
    props_and_labels=[{"id": "cf", "carries_words": "client confidentiality", "text_on_screen": "CLIENT FILE"}],
    camera={"move": "slow push in", "motivated_by": "the reach to the file draws the camera nearer"},
    carry_into_next_cut="the closed client file carries into the insert of the same file",
    transition="cut in on the closed file")
upd("s3b", what_the_viewer_sees="Insert on the same manila client file, communications, legal advice, case strategy; a stamp block comes down and a clean red PRIVILEGED mark lands on privilege",
    carry_into_next_cut="the red stamped page hands over to the terms page on the official's desk")
upd("s4a", what_the_viewer_sees="The State official stands behind a desk with the request's terms page in front of him, TERMS, Info only; he looks down at it on Department and shakes his head on not",
    what_it_adds_beyond_the_words="the State's own terms page, information only, read by the official who wrote the request",
    verb="shakes his head at the terms", why="already at the desk with the terms page when the cut lands",
    props_and_labels=[{"id": "terms", "carries_words": "the request", "text_on_screen": "TERMS, INFO ONLY"}],
    camera={"move": "slow push in", "motivated_by": "the official looks down at the page and the camera follows his eye"},
    carry_into_next_cut="the terms page on the desk carries into its close up")
upd("s4b", what_the_viewer_sees="Close on the terms page, This request is for information, It does not commit the department to award a contract lights on commit, Form rev. Feb 2024, then a clean red NOT BINDING stamp lands on contract",
    carry_into_next_cut="the stamped page gives way to the firm's lawyer heading for her own reply desk")
upd("s5a", what_the_viewer_sees="The firm's lawyer walks across the office floor on move to the reply desk, where a short stack of reply pages waits under the word REPLY",
    what_it_adds_beyond_the_words="the firm acting, it walks to its own desk and the reply stack to start writing",
    verb="walks to the reply desk", why="already in the office when the cut lands and starts walking on move",
    props_and_labels=[{"id": "q", "carries_words": "the next move", "text_on_screen": "REPLY"}],
    camera={"move": "track with the walk", "motivated_by": "the lawyer's walk to the desk"},
    carry_into_next_cut="the reply stack on the desk carries into the stack insert")
upd("s5b", what_the_viewer_sees="Back on the same twenty page stack under State of Alaska seeks lawyers to defend it in court; a calendar card drops onto it on January reading January 12, 2027, and 2 P.M. AKST lights amber on two",
    carry_into_next_cut="the stack, the 20 and the State of Alaska heading return to the opening frame")
plan["stake"]["on_screen_s"] = 0.0
plan["ending"]["loops_to_frame_0"] = "the last frame settles on the same twenty page reply stack, the red 20 and the State of Alaska heading as frame 0"
m = plan["music"]
m["skip_s"] = 207.06
m["real_ending"] = True
m["ending"] = "The track's real ending lands on the last frame."
plan["notes"] = (plan.get("notes", "") + " Round 2: every shot is a custom component (V2Stack, V2Doc, V2Person); each puppet acts on a prop in its own frame; "
                 "all lettering is 52 px or more inside x 120 to 900; the track is set back to its real ending (skip 207.06, the same beat phase as 144.64).").strip()
P.write_text(json.dumps(plan, indent=1) + "\n")
print("plan patched")
