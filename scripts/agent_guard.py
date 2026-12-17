#!/usr/bin/env python3
"""PreToolUse guard that keeps every agent's context small (owner, December 7th and 17th, 2026).

The owner: "cost per task is like the most important thing" (December 7th) and "Increasing efficiency
will reduce costs" (December 17th). On December 16th the run cost $505. Two habits made most of it:

1. Agents were parked and resumed with SendMessage. A parked agent loses its prompt cache after five
   minutes, and the resume pays its whole 300K to 780K context again: $113 of rewrites in one night.
   So SendMessage is refused here. The next stage is a NEW agent briefed with its handoff.md.
2. Every velocity-producer re-learned the toolkit by reading its source: about 1.1M characters of
   scripts/*.py, the kit's TypeScript, its README and samples, read again in every producer, every
   night. knowledge/PRODUCER_KIT.md now holds what the gates accept. So a producer is refused a read
   of that source and pointed at the sheet. Running a script is never refused, and neither is reading
   the producer's own work (out/, its custom V<n><Name>.tsx shots, claims, notes).

This guard never stops a run. Anything it can't parse, it allows.

Hook input (Claude Code hooks reference): tool_name, tool_input, and agent_type when the call comes
from inside a subagent.
"""
import json
import re
import sys

PRODUCERS = {"velocity-producer"}

SHEET = "knowledge/PRODUCER_KIT.md"

# Source a producer learns from the sheet instead. Paths match anywhere in a path, so the engine copy
# the kit is installed into (out/velocity/engine/video-engine/src/kit/...) is covered too.
SOURCE = re.compile(
    r"(?:^|[\s'\"=/])("
    r"scripts/[\w./-]+\.py"
    r"|video-kit/README\.md"
    r"|video-kit/sample/[\w./-]+"
    r"|video-kit/src/(?!custom/V\d)[\w./-]+\.(?:tsx?|json)"
    r"|video-engine/src/(?:kit|lib)/(?!custom/V\d)[\w./-]+\.(?:tsx?|json)"
    r"|src/kit/(?!custom/V\d)[\w./-]+\.(?:tsx?|json)"
    r"|(?:core|World|PlanFilm|Puppet|rig|props|sets|akgeo)\.tsx?"
    r"|prompts/routine_instructions\.md"
    r"|prompts/run/[\w.-]+\.md"
    r")"
)

# Commands that put file text into the context. Running a script (python3 scripts/x.py ...) is not one.
READERS = re.compile(r"(?:^|[|;&(]\s*|\s)(cat|sed|head|tail|less|more|awk|nl|bat|xxd|strings)\s")
# grep is allowed for a line or a symbol, but not to page a file out with wide context.
WIDE_GREP = re.compile(r"\bgrep\b[^|;&]*\s-(?:[ABC]\s*|-(?:after|before)?-?context[= ]\s*)(\d+)")

RESUME_REASON = (
    "No agent is resumed in this run (THE COST OF A RUN, rule 1: a parked agent loses its cache and "
    "the resume pays its whole context again). Start a NEW agent of the same type, briefed with the "
    "edition, the lane, the stage and the path to its handoff.md."
)

SOURCE_REASON = (
    "A producer works from " + SHEET + ", not from the tools' source: it lists every command, flag, "
    "schema, gate rule and limit, and the kit's types, props, maps and custom-shot rules. Read the "
    "section you need with sed -n on the sheet, or run the script with --help. If the sheet lacks one "
    "detail, look at that function alone: grep -n for it, then sed -n of at most 40 lines. If a gate refuses "
    "something the sheet allows, the gate is right: put its refusal text in handoff.md and end."
)


# A producer never writes the judge's score (December 16th: render producers wrote cut_score.json
# themselves, one marked 86 and "passed", and the room accepted it at the cap, while the independent
# video-judge read the same cuts 56, 57 and 81; MACHINE_QUEUE 2026-12-16). Without a judge's score,
# `director_room.py cut` records the cut as unjudged and the round cap still releases the best cut, so
# refusing this never stops a film.
# The AI tells review is the judge's too (owner, December 17th, 2026: the judge alone reviews a velocity cut).
SCORE_PATH = re.compile(r"(?:^|/)(?:cut_score[\w-]*|score_[\w-]*|[\w-]*judge[\w-]*|film_review[\w-]*)\.json$")
JUDGE_KEY = re.compile(r"""["']judge["']\s*:""")
WRITES_FILE = re.compile(r"json\.dump|write_text|\btee\b|>\s*['\"]?[\w./$-]+\.json")

SCORE_REASON = (
    "Only the video-judge writes a score or film_review.json, and only the orchestrator starts it. A producer never writes "
    "or edits a judge's file. If no judge has scored this cut, run `director_room.py cut` without "
    "--score: the cut is recorded as unjudged and the round cap releases the best cut. Then write "
    "handoff.md and end, so the orchestrator can start the judge."
)


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}))


NARROW_LINES = 40


SOURCE_DIR = re.compile(
    r"\bcd\s+\S*(?:video-engine/src/(?:kit|lib)|/src/kit|video-kit/src|video-kit/sample|(?:^|/)scripts)(?:/(?!custom)\S*)?\s*$"
)
BARE_FILE = re.compile(r"(?<![\w/.-])(?!V\d)[\w-]+\.(?:tsx?|py|json)\b")


def narrow_lines(part):
    """Lines printed by sed -n ranges or head/tail in this part, or None when it reads more than that."""
    verbs = READERS.findall(" " + part)
    if not verbs or any(v not in ("sed", "head", "tail") for v in verbs):
        return None
    spans = [int(b) - int(a) + 1 for a, b in re.findall(r"\bsed\s+-n\s+['\"]?(\d+),(\d+)p", part)]
    spans += [int(n) for n in re.findall(r"\b(?:head|tail)\s+-n?\s*(\d+)", part)]
    count = len(re.findall(r"\bsed\b", part)) + len(re.findall(r"\b(?:head|tail)\b", part))
    if len(spans) != count or any(n <= 0 for n in spans):
        return None
    return sum(spans)


# A part whose first command runs a script prints that script's output, not its source, so a head or
# tail after the pipe reads output (December 17th: producers were refused `deck_reel.py --help | head -60`
# about fifteen times in one night, though the prompt tells them to run --help, and paid a turn each).
RUNS_SCRIPT = re.compile(r"^(?:\w+=\S*\s+)*(?:timeout\s+\S+\s+)?python3?\s+(?:-[A-Za-z]\s+)*[\w./-]+\.py\b")


def runs_script(part):
    """True when this part runs a .py file and only pipes its output on."""
    segments = part.split("|")
    if not RUNS_SCRIPT.match(segments[0].strip()) or re.search(r"\bopen\(", part):
        return False
    return not any(SOURCE.search(" " + seg) for seg in segments[1:])


def reads_source(command):
    """True when a shell command would print source a producer should take from the sheet.

    A look at one function is allowed: sed -n ranges or head/tail that print at most
    NARROW_LINES lines of source across the whole command.
    """
    in_source_dir = False
    looked = 0
    for part in re.split(r"&&|\|\||;|\n", command):
        part = part.strip()
        if re.match(r"cd\b", part):
            in_source_dir = bool(SOURCE_DIR.search(part))
            continue
        touches = SOURCE.search(part) or (in_source_dir and BARE_FILE.search(part))
        if not touches or runs_script(part):
            continue
        if READERS.search(" " + part):
            lines = narrow_lines(part)
            if lines is None:
                return True
            looked += lines
        wide = WIDE_GREP.search(part)
        if wide and int(wide.group(1)) > 15:
            return True
        if re.search(r"\bpython3?\b[^|;&]*\bopen\(", part):
            return True
    return looked > NARROW_LINES


def decide(event):
    """The reason to refuse this call, or None to allow it."""
    tool = event.get("tool_name") or ""
    inp = event.get("tool_input") or {}
    agent = event.get("agent_type") or ""

    if tool == "SendMessage":
        return RESUME_REASON

    if agent not in PRODUCERS:
        return None

    if tool in ("Write", "Edit", "MultiEdit"):
        path = inp.get("file_path") or ""
        text = " ".join(str(inp.get(k) or "") for k in ("content", "new_string"))
        text += " ".join(str(e.get("new_string") or "") for e in inp.get("edits") or [] if isinstance(e, dict))
        if SCORE_PATH.search(path) or JUDGE_KEY.search(text):
            return SCORE_REASON
        return None

    if tool == "Read":
        path = inp.get("file_path") or ""
        limit = inp.get("limit")
        if SOURCE.search(" " + path) and not (isinstance(limit, int) and 0 < limit <= NARROW_LINES):
            return SOURCE_REASON
        return None

    if tool == "Bash":
        command = inp.get("command") or ""
        if JUDGE_KEY.search(command) and WRITES_FILE.search(command):
            return SCORE_REASON
        if re.search(r"(?:>|\bcp\b[^|;&]*|\bmv\b[^|;&]*)\s*['\"]?[\w./$-]*(?:cut_score|/score_|film_review)[\w-]*\.json", command):
            return SCORE_REASON
        if reads_source(command):
            return SOURCE_REASON
        return None

    if tool == "Grep":
        path = (inp.get("path") or "") + " " + (inp.get("glob") or "")
        ctx = max(int(inp.get(k) or 0) for k in ("-A", "-B", "-C", "context")) if any(
            str(inp.get(k) or "").isdigit() for k in ("-A", "-B", "-C", "context")) else 0
        if SOURCE.search(" " + path) and (ctx > 15 or inp.get("output_mode") == "content" and not inp.get("head_limit")):
            return SOURCE_REASON
        return None

    return None


def main():
    try:
        event = json.load(sys.stdin)
        reason = decide(event)
    except Exception:
        return 0  # never stop a run on the guard's own trouble
    if reason:
        deny(reason)
    return 0


def self_test():
    def ev(tool, inp, agent="velocity-producer"):
        e = {"tool_name": tool, "tool_input": inp}
        if agent:
            e["agent_type"] = agent
        return decide(e)

    cases = [
        ("SendMessage refused in the main session", ev("SendMessage", {"to": "x"}, agent=None), RESUME_REASON),
        ("SendMessage refused in a subagent", ev("SendMessage", {"to": "x"}, agent="video-judge"), RESUME_REASON),
        ("producer may run a script", ev("Bash", {"command": "python3 scripts/director_room.py status 2026-12-17-velocity-1"}), None),
        ("producer may run help", ev("Bash", {"command": "python3 scripts/scene_plan.py --help"}), None),
        ("producer may page a script's help", ev("Bash", {"command": "cd /w && python3 scripts/deck_reel.py --help 2>&1 | head -60"}), None),
        ("producer may run two helps", ev("Bash", {"command": "python3 scripts/director_room.py --help 2>&1 | head -30; python3 scripts/director_room.py submit --help 2>&1 | head -20"}), None),
        ("producer may tail a script's output", ev("Bash", {"command": "python3 scripts/film_preflight.py --plan p --timing t 2>&1 | tail -30"}), None),
        ("producer refused source after a script runs", ev("Bash", {"command": "python3 scripts/x.py --help | cat scripts/scene_plan.py"}), SOURCE_REASON),
        ("producer refused cat of a script beside its help", ev("Bash", {"command": "cat scripts/voice_mode.py | head -80; python3 scripts/voice_mode.py --help"}), SOURCE_REASON),
        ("producer may check spend", ev("Bash", {"command": "python3 -c \"import sys; sys.path.insert(0,'scripts'); import reel_voice; print(reel_voice.spent('e'))\""}), None),
        ("producer may read its own work", ev("Read", {"file_path": "/home/user/velocity-worktree/out/velocity/e/narration.json"}), None),
        ("producer may read its custom shot", ev("Read", {"file_path": "/w/video-kit/src/custom/V1Harbor.tsx"}), None),
        ("producer may read the sheet", ev("Bash", {"command": "sed -n 120,200p knowledge/PRODUCER_KIT.md"}), None),
        ("producer may read the craft file", ev("Read", {"file_path": "knowledge/VELOCITY_FILM_CRAFT.md"}), None),
        ("producer may grep a symbol", ev("Bash", {"command": "grep -n 'def lint' scripts/reel_voice.py"}), None),
        ("producer may look at one function", ev("Bash", {"command": "sed -n 720,755p scripts/scene_plan.py"}), None),
        ("producer may head a sample", ev("Bash", {"command": "head -n 30 video-kit/sample/kit.json"}), None),
        ("producer refused bare lib names after cd", ev("Bash", {"command": "cd out/velocity/engine/video-engine/src/lib && sed -n 1,80p grid.tsx; cat ballot.tsx"}), SOURCE_REASON),
        ("producer may cd into own custom shots", ev("Bash", {"command": "cd out/velocity/x/custom && cat V2Memo.tsx"}), None),
        ("producer may Read 30 lines of a script", ev("Read", {"file_path": "/w/scripts/scene_plan.py", "offset": 700, "limit": 30}), None),
        ("producer refused many small ranges", ev("Bash", {"command": "sed -n 1,30p scripts/scene_plan.py; sed -n 31,60p scripts/scene_plan.py"}), SOURCE_REASON),
        ("producer refused sed of a script", ev("Bash", {"command": "cd /w && sed -n 150,260p scripts/scene_plan.py"}), SOURCE_REASON),
        ("producer refused cat of the README", ev("Bash", {"command": "cat video-kit/README.md && cat video-kit/sample/narration.json"}), SOURCE_REASON),
        ("producer refused wide grep", ev("Bash", {"command": "grep -n 'def lock_voice' -A40 scripts/scene_plan.py | head -60"}), SOURCE_REASON),
        ("producer refused kit source", ev("Bash", {"command": "cd video-kit/src && sed -n 86,133p core.ts"}), SOURCE_REASON),
        ("producer refused engine kit source", ev("Read", {"file_path": "/w/out/velocity/engine/video-engine/src/kit/props/props.tsx"}), SOURCE_REASON),
        ("producer refused Read of a script", ev("Read", {"file_path": "/w/scripts/film_preflight.py"}), SOURCE_REASON),
        ("producer refused the whole routine", ev("Bash", {"command": "sed -n 1,400p prompts/routine_instructions.md"}), SOURCE_REASON),
        ("producer refused writing a cut score", ev("Write", {"file_path": "/w/out/velocity/e/cut_score.json", "content": "{}"}), SCORE_REASON),
        ("producer refused a judge key in any file", ev("Write", {"file_path": "/w/out/velocity/e/x.json", "content": '{"judge": "video-judge", "items": {}}'}), SCORE_REASON),
        ("producer refused writing the AI tells review", ev("Write", {"file_path": "/w/out/velocity/e/film_review.json", "content": '{"checks": {}}'}), SCORE_REASON),
        ("the judge may write the AI tells review", ev("Write", {"file_path": "/w/out/velocity/e/film_review.json", "content": '{"checks": {}}'}, agent="video-judge"), None),
        ("producer refused editing a judge file", ev("Edit", {"file_path": "/w/out/velocity/e/judge_cut_1.json", "old_string": "false", "new_string": "true"}), SCORE_REASON),
        ("producer refused a score by heredoc", ev("Bash", {"command": "cat > out/velocity/e/cut_score.json <<'EOF'\n{\"judge\": \"video-judge\"}\nEOF"}), SCORE_REASON),
        ("producer refused a score by python", ev("Bash", {"command": "python3 -c \"import json; json.dump({'judge':'video-judge'}, open('s.json','w'))\""}), SCORE_REASON),
        ("producer refused copying a score", ev("Bash", {"command": "cp out/velocity/e/judge_1.json out/velocity/e/cut_score.json"}), SCORE_REASON),
        ("producer may run cut with the judge's score", ev("Bash", {"command": "python3 scripts/director_room.py cut e out/velocity/e/reel.mp4 --score out/velocity/e/cut_score.json"}), None),
        ("producer may read the judge's score", ev("Bash", {"command": "python3 -c \"import json; print(json.load(open('out/velocity/e/cut_score.json'))['judge'])\""}), None),
        ("producer may write its narration", ev("Write", {"file_path": "/w/out/velocity/e/narration.json", "content": '{"lines": []}'}), None),
        ("producer may write handoff.md", ev("Write", {"file_path": "/w/out/velocity/e/handoff.md", "content": "next: the judge scores the cut"}), None),
        ("the judge may write its score", ev("Write", {"file_path": "/w/out/velocity/e/cut_score.json", "content": '{"judge": "video-judge"}'}, agent="video-judge"), None),
        ("other agents may read source", ev("Bash", {"command": "sed -n 1,80p scripts/scene_plan.py"}, agent="upgrade-engineer"), None),
        ("main session may read source", ev("Read", {"file_path": "scripts/scene_plan.py"}, agent=None), None),
    ]
    bad = [name for name, got, want in cases if got != want]
    # malformed input is allowed
    try:
        decide({"tool_name": "Bash", "tool_input": None, "agent_type": "velocity-producer"})
    except Exception:
        bad.append("malformed input raised")
    for name in bad:
        print("FAIL", name)
    print(f"agent_guard self-test: {len(cases) + 1 - len(bad)}/{len(cases) + 1} ok")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(self_test())
    sys.exit(main())
