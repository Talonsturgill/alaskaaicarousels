#!/usr/bin/env python3
"""The scene plan: the contract between the director's room and the renderer.

WHY THIS EXISTS (owner, December 8th, 2026, by voice). "actual... producers and directors room
where it actually gets planned out. Step by step, scene by scene, and actually critiqued." And
"I need a bullshit slideshow to never be made. I just want it made correctly from the get go...
it's not about blocking bad, it's about creating good." The dossier is knowledge/VIDEO_PLAYBOOK.md.
Its first law is voice first, picture second: the script and the Gemini voice are locked, word
timestamps are derived, and only then is each line given shots planned against its exact words.

This module makes that order enforceable.

1. LOCK THE VOICE. `lock` reads narration.json (the lines sent to Gemini) and the takes
   result.json (scripts/voice_takes.py, or the same shape from scripts/reel_voice.voice_all), lays
   the takes end to end (lead-in, then a breath between lines) and derives a time for every word,
   from faster-whisper word times when given (--words) or else spread over each take by syllable
   weight. It writes voice_timing.json and its voice_sha256. The voice sha is what a plan must
   carry, so a plan can't be written before the voice exists.
2. VALIDATE A PLAN. `validate plan.json --voice timing.json` (or `--voice narration.json
   result.json`) checks the plan against the voice and the playbook's hard fails a plan can show,
   and exits 1 listing every failure. Scored items print as notes and never block here; the judge
   weighs them (section 8).
3. THE SCHEMA. config/scene_plan.schema.json is the structural contract (JSON Schema) for the kit
   in video-kit/. `schema --write` regenerates it from SCHEMA below and the self-test fails when
   the checked-in file drifts. Python callers import `validate`, `lock_voice` and `load_voice`.

The plan is section 5 of the playbook plus fields the room added on December 9th: every shot has
`purpose` (one sentence, what the shot makes the viewer understand about its words) and
`camera.angle` (wide, medium, close, insert, reverse, overhead, pov); the plan has `voice` (the
locked sha), `stake` (H3), `cast` (who the voice names, C2) and `fps`.

Usage:
  python3 scripts/scene_plan.py lock --narration N.json --takes result.json [--words W.json] --out voice_timing.json
  python3 scripts/scene_plan.py validate plan.json --voice voice_timing.json [--json]
  python3 scripts/scene_plan.py validate plan.json --voice narration.json result.json
  python3 scripts/scene_plan.py schema [--write]
  python3 scripts/scene_plan.py --self-test
Exit 0 pass, 1 fail, 2 unreadable input.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO / "config" / "scene_plan.schema.json"
VERSION = 1

LEAD_S = 0.15            # the first word lands by 0.3s (H2)
GAP_S = 0.30             # a breath between lines
TOL = 0.10               # a line's start and end match its words this closely
PEAK_HARD = 0.5          # P2, hard over half a second
UNDER_SHOT = 0.25        # words under a shot may lead or trail it by this much (J and L cuts)
ANGLES = ("wide", "medium", "close", "insert", "reverse", "overhead", "pov")
ENTRANCES = ("E1", "E2", "E3", "E4", "E5", "E6")
LINKS = ("BUT", "THEREFORE", "AND THEN")
END_LINKS = ("END", "", None)
BANNED_VERB = re.compile(
    r"\b(appear(s|ed|ing)?|(is|are|was|were|being|gets?) shown|shown|stand(s|ing)?|"
    r"slid(e|es|ing)\s+(in|on|across|into)|(is|are) present|idl(e|es|ed|ing))\b", re.I)
# A move of the whole picture is never the thing a shot does (playbook section 7, items 1 to 3).
WHOLE_IMAGE_WHO = re.compile(r"^(the\s+)?(camera|frame|image|picture|background|backdrop|scene|slide|"
                             r"shot|whole\s+\w+|everything|canvas|still|photo)$", re.I)
WHOLE_IMAGE_VERB = re.compile(
    r"^(slow\s+)?(slid(e|es|ing)(\s+(in|on|across|out))?|zoom(s|ing)?(\s+(in|out))?|pan(s|ning)?(\s+\w+)?|"
    r"push(es|ing)?(\s+in)?|pull(s|ing)?(\s+(back|out))?|drift(s|ing)?|ken\s+burns|scale(s|d)?(\s+up)?|"
    r"fade(s|d)?(\s+(in|up|out))?|pose\s+swap|swap(s)?\s+pose|swaps?|cross[- ]?fade(s)?)$", re.I)
TIMER_KEYS = ("then_at", "at_fraction", "swap_at_fraction", "swap_fraction", "at_pct", "pose_at", "timer")
OPEN_BAD = re.compile(r"\b(black( frame)?|fade[- ]?in|logo|title card|empty (backdrop|stage|scene)|"
                      r"waiting for)\b", re.I)
AMBIENT_WHO = re.compile(r"^\s*(the\s+)?(sky|skies|clouds?|water|sea|ocean|waves?|snow|snowfall|rain|fog|mist|"
                         r"landscape|scenery|backdrop|background|mountains?|trees?|forest|aurora|light|sunlight|"
                         r"weather|wind|horizon|ambience|ambient)\b", re.I)
OUTRO = re.compile(r"\b(outro|end card|follow (us|for|along)|subscribe|fade(s)? to black|logo card|"
                   r"like and follow|thanks for watching)\b", re.I)
GENERIC_HOOK = re.compile(r"^\s*(big news|breaking|here'?s (what|why|how)|you won'?t believe|"
                          r"did you know|let'?s talk)\b", re.I)
DASHES = re.compile("[‒–—―]")
STOP = set("a an the of to in on at by for and or but so is are was were be been it its this that "
           "these those with from as into over under than then there their they them his her our "
           "your you we i he she what which who how why when where while about each every one".split())
WS = re.compile(r"\s+")


# ------------------------------------------------------------------------------------- words

def tokens(text: str) -> list[str]:
    """Spoken words as they appear in a line, punctuation trimmed from the ends."""
    out = []
    for raw in WS.split(str(text or "").strip()):
        w = raw.strip(".,!?;:\"'()[]{}‘’“”")
        if w:
            out.append(w)
    return out


def norm(word: str) -> str:
    return re.sub(r"['’]", "", word.lower())


def syllables(word: str) -> int:
    w = norm(word)
    if re.fullmatch(r"[\d.,$%]+", w):
        return max(2, len(re.sub(r"\D", "", w)))     # digits are said as words
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups) - (1 if w.endswith("e") and len(groups) > 1 and not w.endswith("le") else 0)
    return max(1, n)


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha_of(obj) -> str:
    return hashlib.sha256(_canon(obj).encode()).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# --------------------------------------------------------------------------------- voice lock

def _take_words(line: str, start: float, seconds: float, whisper: list | None) -> list[dict]:
    toks = tokens(line)
    if whisper and len(whisper) == len(toks):
        return [{"w": t, "norm": norm(t), "start_s": round(start + float(x["start"]), 3),
                 "end_s": round(start + float(x["end"]), 3)} for t, x in zip(toks, whisper)]
    # Syllable weight plus a short weight for a pause after punctuation.
    weights, pauses = [], []
    for raw in WS.split(line.strip()):
        if not tokens(raw):
            continue
        weights.append(syllables(tokens(raw)[0]))
        tail = raw.rstrip("\"')]’”")
        pauses.append(0.8 if tail.endswith((".", "!", "?")) else 0.5 if tail.endswith((",", ";", ":")) else 0.0)
    pauses[-1] = 0.0
    total = sum(weights) + sum(pauses) or 1.0
    unit = seconds / total
    out, t0 = [], start
    for t, w, p in zip(toks, weights, pauses):
        t1 = t0 + w * unit
        out.append({"w": t, "norm": norm(t), "start_s": round(t0, 3), "end_s": round(t1, 3)})
        t0 = t1 + p * unit
    return out


PAUSE_MAX_S = 1.2        # a held breath longer than this is dead air (A12)


def pause_before(narration: dict, i: int) -> float:
    """narration.json pause_before_s: the silence before line i (a list, one per line, or {"<i>": s}).
    The payoff line takes a longer breath than the 0.3s between the others (owner, December 10th, 2026:
    every film lost pace_pause because the lock forced the same gap everywhere)."""
    p = narration.get("pause_before_s")
    v = None
    if isinstance(p, list) and i < len(p):
        v = p[i]
    elif isinstance(p, dict):
        v = p.get(str(i), p.get(i))
    try:
        return min(max(float(v), 0.0), PAUSE_MAX_S) if v is not None else 0.0
    except (TypeError, ValueError):
        return 0.0


def lock_voice(narration: dict, takes: dict, words: list | None = None,
               lead_s: float = LEAD_S, gap_s: float = GAP_S, locked_utc: str | None = None) -> dict:
    """voice_timing.json from narration.json and the takes result.json."""
    if takes.get("ok") is False:
        raise ValueError("the takes result says the voice failed: %s" % takes.get("reason"))
    lines = [str(x or "") for x in narration.get("lines") or []]
    tk = takes.get("takes") or []
    if len(tk) != len(lines):
        raise ValueError("narration has %d lines and the takes result %d" % (len(lines), len(tk)))
    out_lines, out_words, t = [], [], lead_s
    for i, (line, take) in enumerate(zip(lines, tk)):
        if (take.get("line") or "") != line:
            raise ValueError("take %d was voiced from other words (%r), so it is not this script's voice"
                             % (i + 1, take.get("line")))
        if not line.strip():
            continue
        secs = float(take.get("seconds") or 0)
        if secs <= 0:
            raise ValueError("take %d has no length" % (i + 1))
        ws = _take_words(line, t, secs, (words or [None] * len(lines))[i] if words else None)
        for w in ws:
            w["line"] = i
            w["i"] = len(out_words)
            out_words.append(w)
        out_lines.append({"index": i, "text": line, "start_s": ws[0]["start_s"], "end_s": ws[-1]["end_s"],
                          "take": take.get("file"), "seconds": secs})
        t = t + secs + gap_s
        if i + 1 < len(lines):
            t += max(0.0, pause_before(narration, i + 1) - gap_s)
    if not out_words:
        raise ValueError("the narration has no spoken words")
    body = {"voice": takes.get("voice") or narration.get("voice") or "Sulafat",
            "narration_sha256": sha_of(lines),
            "pauses": [round(pause_before(narration, i), 3) for i in range(len(lines))],
            "takes_sha256": sha_of([[x.get("line"), x.get("file"), x.get("seconds"), x.get("model")] for x in tk]),
            "lead_s": lead_s, "gap_s": gap_s,
            "method": "whisper" if words else "syllable_estimate",
            "lines": out_lines, "words": out_words,
            "length_s": round(out_words[-1]["end_s"], 3)}
    return dict(kind="voice_timing", version=VERSION, voice_sha256=sha_of(body),
                locked_utc=locked_utc or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), **body)


def timing_ok(timing: dict) -> bool:
    body = {k: v for k, v in timing.items() if k not in ("kind", "version", "voice_sha256", "locked_utc")}
    return timing.get("voice_sha256") == sha_of(body)


def load_voice(paths: list, lead_s: float = LEAD_S, gap_s: float = GAP_S) -> dict:
    """A voice_timing.json, or narration.json plus result.json locked on the spot."""
    paths = [Path(p) for p in paths]
    if len(paths) == 1:
        data = json.loads(paths[0].read_text())
        if data.get("kind") != "voice_timing":
            raise ValueError("%s is not a voice_timing.json; give narration.json and the takes result.json"
                             % paths[0])
        if not timing_ok(data):
            raise ValueError("%s was edited after the voice was locked (its sha no longer matches)" % paths[0])
        return data
    if len(paths) == 2:
        a, b = (json.loads(p.read_text()) for p in paths)
        narration, takes = (a, b) if "takes" in b else (b, a)
        return lock_voice(narration, takes, lead_s=lead_s, gap_s=gap_s, locked_utc="derived")
    raise ValueError("--voice takes a voice_timing.json, or narration.json and the takes result.json")


# ------------------------------------------------------------------------------------- schema

def _obj(req: dict, opt: dict | None = None) -> dict:
    props = dict(req)
    props.update(opt or {})
    return {"type": "object", "required": sorted(req), "properties": props}


STR = {"type": "string", "minLength": 1}
NUM = {"type": "number", "minimum": 0}
STRS = {"type": "array", "items": {"type": "string"}}
SHOT = _obj({
    "shot_id": STR, "start_s": NUM, "duration_s": {"type": "number", "exclusiveMinimum": 0},
    "purpose": STR, "what_the_viewer_sees": STR, "what_it_adds_beyond_the_words": STR,
    "action": _obj({"who": STR, "verb": STR, "peak_s": NUM, "peak_word": STR}),
    "characters": {"type": "array", "items": _obj(
        {"cast_id": STR, "acts_on_words": STR, "verb": STR, "peak_s": NUM, "objective": STR,
         "obstacle": STR, "entrance": {"enum": list(ENTRANCES)}},
        {"pose_card_meaning": {"type": "string"}, "entrance_why": {"type": "string"},
         "eyeline": {"type": "string"},
         "pose_swaps": {"type": "array", "items": _obj({"at_s": NUM, "on_word": STR, "pose": STR})}})},
    "props_and_labels": {"type": "array", "items": _obj(
        {"id": STR, "carries_words": STR}, {"text_on_screen": {"type": "string"}, "at_s": NUM})},
    "camera": _obj({"angle": {"enum": list(ANGLES)}, "move": STR, "motivated_by": STR},
                   {"easing": {"type": "string"}, "peak_s": NUM}),
    "carry_into_next_cut": STR, "transition": STR,
    "sound": {"type": "array", "items": _obj({"type": STR, "what": STR, "at_s": NUM, "why": STR},
                                             {"duration_s": NUM})},
    "caption_chunk": STR,
}, {"framing": {"type": "string"}, "scene": {"type": "string"}, "hold": {"type": "string"},
    "removed_and_why": {"type": "string"}})
LINE = _obj({"line_id": STR, "text": STR, "start_s": NUM, "end_s": NUM, "accent_word": STR,
             "accent_word_s": NUM, "claim_ids": STRS, "shots": {"type": "array", "minItems": 1, "items": SHOT}})
SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "https://alaskaaihq.com/schema/scene_plan.v1.json",
    "title": "Alaska AI scene plan (knowledge/VIDEO_PLAYBOOK.md section 5)",
    "description": "Generated by scripts/scene_plan.py schema --write. The structure only; "
                   "scripts/scene_plan.py validate checks the plan against its locked voice.",
    **_obj({
        "film_id": STR, "edition": STR, "fps": {"type": "number", "minimum": 24},
        "proposition": STR, "payoff_frame": STR, "hook_question": STR, "hook_answered_at_s": NUM,
        "voice": _obj({"sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}},
                      {"timing": {"type": "string"}, "lead_s": NUM, "gap_s": NUM}),
        "stake": _obj({"words": STR, "on_screen_s": NUM, "shot_id": STR}),
        "protagonist": _obj({"cast_id": STR, "named_in_line": STR, "objective": STR, "obstacle": STR}),
        "cast": {"type": "array", "items": _obj({"cast_id": STR, "role": STR, "named_in_line": STR,
                                                 "named_words": STR})},
        "beats": {"type": "array", "minItems": 1, "items": _obj(
            {"beat_id": STR, "summary": STR, "link_to_next": {"type": ["string", "null"]},
             "lines": {"type": "array", "minItems": 1, "items": LINE}})},
        "music": _obj({"track_id": STR, "in_at_frame": {"type": "integer"}, "ending": STR,
                       "edits_on_downbeats": {"type": "boolean"}},
                      {"bpm": NUM, "skip_s": NUM, "real_ending": {"type": "boolean"}, "title": {"type": "string"},
                       "fade_s": {"type": ["number", "null"]}, "drop_at_s": {"type": ["number", "null"]},
                       "beats": {"type": "array", "items": {"type": "number"}},
                       "downbeats": {"type": "array", "items": {"type": "number"}}}),
        "ending": _obj({"last_line_id": STR, "loops_to_frame_0": STR}),
        "length_s": {"type": "number", "exclusiveMinimum": 0},
    }, {"planned_utc": {"type": "string"}, "notes": {"type": "string"}}),
}


def _schema_errors(value, schema, where="plan") -> list[str]:
    """A small JSON Schema walker (type, required, enum, minItems, minLength, minimum), no deps."""
    errs = []
    t = schema.get("type")
    if "enum" in schema and value not in schema["enum"]:
        return [f"{where}: {value!r} is not one of {schema['enum']}"]
    types = t if isinstance(t, list) else [t] if t else []
    pyt = {"object": dict, "array": list, "string": str, "number": (int, float), "integer": int,
           "boolean": bool, "null": type(None)}
    if types and not any(isinstance(value, pyt[x]) and not (x in ("number", "integer") and isinstance(value, bool))
                         for x in types):
        return [f"{where}: expected {'/'.join(types)}"]
    if isinstance(value, dict):
        for k in schema.get("required", []):
            if k not in value or value[k] is None or value[k] == "":
                errs.append(f"{where}.{k} is missing or empty")
        for k, sub in schema.get("properties", {}).items():
            if k in value and value[k] is not None and not (value[k] == "" and k not in schema.get("required", [])):
                errs += _schema_errors(value[k], sub, f"{where}.{k}")
    elif isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errs.append(f"{where}: needs at least {schema['minItems']}")
        for i, item in enumerate(value):
            errs += _schema_errors(item, schema.get("items", {}), f"{where}[{i}]")
    elif isinstance(value, str):
        if len(value.strip()) < schema.get("minLength", 0):
            errs.append(f"{where} is empty")
        if "pattern" in schema and not re.match(schema["pattern"], value):
            errs.append(f"{where} does not match {schema['pattern']}")
    elif isinstance(value, (int, float)):
        if "minimum" in schema and value < schema["minimum"]:
            errs.append(f"{where} is below {schema['minimum']}")
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            errs.append(f"{where} must be over {schema['exclusiveMinimum']}")
    return errs


# ----------------------------------------------------------------------------------- validate

class Report:
    def __init__(self):
        self.hard: list[str] = []
        self.scored: list[str] = []

    def fail(self, rule: str, where: str, msg: str):
        self.hard.append(f"{rule} {where}: {msg}")

    def note(self, rule: str, where: str, msg: str):
        self.scored.append(f"{rule} {where}: {msg}")

    @property
    def ok(self) -> bool:
        return not self.hard

    def as_dict(self) -> dict:
        return {"verdict": "pass" if self.ok else "fail", "hard_fails": self.hard, "scored_notes": self.scored}


def lines_of(plan: dict) -> list[dict]:
    return [ln for b in plan.get("beats") or [] for ln in b.get("lines") or []]


def shots_of(plan: dict) -> list[tuple[dict, dict]]:
    return [(ln, s) for ln in lines_of(plan) for s in ln.get("shots") or []]


def _find_run(needle: list[str], words: list[dict]) -> list[dict] | None:
    n = [norm(x) for x in needle]
    if not n:
        return None
    hay = [w["norm"] for w in words]
    for i in range(len(hay) - len(n) + 1):
        if hay[i:i + len(n)] == n:
            return words[i:i + len(n)]
    return None


def _spoken_between(words: list[dict], a: float, b: float, pad: float = UNDER_SHOT) -> list[dict]:
    return [w for w in words if w["end_s"] > a - pad and w["start_s"] < b + pad]


def _house_text(rep: Report, where: str, text: str):
    if not text:
        return
    if DASHES.search(text):
        rep.fail("HOUSE", where, f"a dash in on-screen text ({text!r})")
    try:
        sys.path.insert(0, str(REPO / "scripts"))
        import word_ban
        for h in word_ban.hits(text):
            rep.fail("HOUSE", where, f"a banned word on screen ({h})")
    except (ImportError, OSError, ValueError):
        pass
    try:
        import voice_mode
        for p in voice_mode.disclosure_problems(text, "on-screen text"):
            rep.fail("HOUSE", where, p)
    except ImportError:
        pass


def validate(plan: dict, timing: dict | None) -> Report:
    rep = Report()
    for e in _schema_errors(plan, SCHEMA):
        rep.fail("SCHEMA", "plan", e)
    if not rep.ok and not isinstance(plan.get("beats"), list):
        return rep
    fps = float(plan.get("fps") or 30)
    frame = 1.0 / fps

    # --- voice first ------------------------------------------------------------------------
    if timing is None:
        rep.fail("LAW1", "voice", "no locked voice was given; the script and Gemini voice are locked first "
                 "(scene_plan.py lock), then shots are planned against their words")
        return rep
    vsha = (plan.get("voice") or {}).get("sha256")
    if vsha != timing.get("voice_sha256"):
        rep.fail("LAW1", "voice.sha256", "the plan was not written against this voice (its sha %s does not "
                 "match the locked voice %s), so it was written before the voice existed or for another take"
                 % ((vsha or "none")[:12], str(timing.get("voice_sha256"))[:12]))
    pu, lu = plan.get("planned_utc"), timing.get("locked_utc")
    if pu and lu and lu != "derived" and str(pu) < str(lu):
        rep.fail("LAW1", "planned_utc", f"the plan is dated {pu}, before the voice was locked at {lu}")
    words = timing.get("words") or []

    # --- every voice word in exactly one line, in order (P1) ---------------------------------
    lines = lines_of(plan)
    pos = 0
    line_words: dict[str, list[dict]] = {}
    ids = set()
    for ln in lines:
        lid = ln.get("line_id") or "?"
        if lid in ids:
            rep.fail("P1", lid, "line id used twice")
        ids.add(lid)
        toks = [norm(t) for t in tokens(ln.get("text", ""))]
        got = [w["norm"] for w in words[pos:pos + len(toks)]]
        if not toks or got != toks:
            want = " ".join(w["w"] for w in words[pos:pos + max(len(toks), 6)])
            rep.fail("P1", lid, f"its words are not the next voice words in order (voice continues "
                     f"\"{want}\", the line says \"{ln.get('text', '')}\")")
            # resync on the line's first word if it appears later, so one slip is one failure
            nxt = _find_run(tokens(ln.get("text", "")), words[pos:])
            if nxt:
                pos = nxt[0]["i"]
                got = [w["norm"] for w in words[pos:pos + len(toks)]]
        if got == toks and toks:
            span = words[pos:pos + len(toks)]
            line_words[lid] = span
            if abs(float(ln.get("start_s", -9)) - span[0]["start_s"]) > TOL or \
                    abs(float(ln.get("end_s", -9)) - span[-1]["end_s"]) > TOL:
                rep.fail("P1", lid, f"timed {ln.get('start_s')} to {ln.get('end_s')}s but its words are spoken "
                         f"{span[0]['start_s']} to {span[-1]['end_s']}s")
            acc = [w for w in span if w["norm"] == norm(str(ln.get("accent_word", "")).split()[0] if
                                                          str(ln.get("accent_word", "")).split() else "")]
            if not acc:
                rep.fail("P2", lid, f"accent word {ln.get('accent_word')!r} is not in the line")
            elif min(abs(float(ln.get("accent_word_s", -9)) - w["start_s"]) for w in acc) > TOL:
                rep.fail("P2", lid, f"accent_word_s {ln.get('accent_word_s')} is not when "
                         f"{ln.get('accent_word')!r} is spoken ({acc[0]['start_s']}s)")
            pos += len(toks)
    if pos < len(words):
        rest = " ".join(w["w"] for w in words[pos:pos + 8])
        rep.fail("P1", "voice", f"{len(words) - pos} voice words belong to no line (from \"{rest}\")")

    # --- shots: one timeline, each inside its line -------------------------------------------
    pairs = shots_of(plan)
    seen, t_end, prev = set(), 0.0, None
    cast = {c.get("cast_id"): c for c in plan.get("cast") or [] if isinstance(c, dict)}
    line_index = {ln.get("line_id"): i for i, ln in enumerate(lines)}
    angle_run: list[str] = []
    events: list[float] = []
    sfx: list[tuple[float, float, str]] = []
    for ln in lines:
        if not ln.get("shots"):
            rep.fail("P1", ln.get("line_id", "?"), "a line with no shot")
    length = float(plan.get("length_s") or 0)
    for k, (ln, s) in enumerate(pairs):
        sid = s.get("shot_id") or f"shot{k}"
        lid = ln.get("line_id", "?")
        if sid in seen:
            rep.fail("P1", sid, "shot id used twice")
        seen.add(sid)
        a = float(s.get("start_s") or 0)
        d = float(s.get("duration_s") or 0)
        b = a + d
        if abs(a - t_end) > 0.05:
            rep.fail("P1", sid, f"starts at {a}s but the shot before ends at {round(t_end, 3)}s "
                     "(the shots must run end to end, no hole and no overlap)")
        t_end = b
        events.append(a)
        lw = line_words.get(lid) or []
        if lw and not (lw[0]["start_s"] - 0.6 <= a < lw[-1]["end_s"]):
            rep.fail("P1", sid, f"starts at {a}s, outside its line {lid} ({lw[0]['start_s']} to {lw[-1]['end_s']}s)")
        under = _spoken_between(words, a, b)
        under_norm = [w["norm"] for w in under]

        purpose = str(s.get("purpose") or "")
        if len(tokens(purpose)) < 4:
            rep.fail("PURPOSE", sid, "purpose must say in a sentence what this shot makes the viewer "
                     "understand about its words")
        adds = str(s.get("what_it_adds_beyond_the_words") or "")
        line_toks = {norm(t) for t in tokens(ln.get("text", ""))}
        new = [t for t in (norm(x) for x in tokens(adds)) if t not in STOP and t not in line_toks]
        if not new:
            rep.fail("P5", sid, f"what_it_adds_beyond_the_words ({adds!r}) restates the line and adds nothing "
                     "(never say robot, show robot)")

        # the action
        act = s.get("action") or {}
        who, verb = str(act.get("who") or ""), str(act.get("verb") or "")
        if BANNED_VERB.search(verb):
            rep.fail("C1", sid, f"action verb {verb!r} is banned (appears, is shown, stands, slides in, "
                     "is present, idles); give it the sentence's action")
        if WHOLE_IMAGE_WHO.match(who.strip()) or WHOLE_IMAGE_VERB.match(verb.strip()):
            rep.fail("SLIDESHOW", sid, f"the shot's only action is a whole-image move ({who} {verb}); "
                     "something in the frame must act on the words (slideshow detector 1 to 3)")
        try:
            pk = float(act.get("peak_s"))
        except (TypeError, ValueError):
            pk = None
        if pk is not None:
            events.append(pk)
            if not a - frame <= pk <= b + frame:
                rep.fail("P2", sid, f"the action peaks at {pk}s, outside the shot ({a} to {round(b, 3)}s)")
            pw = [w for w in under if w["norm"] == norm(str(act.get("peak_word") or "x").split()[0])]
            if not pw:
                rep.fail("P2", sid, f"peak_word {act.get('peak_word')!r} is not spoken under this shot")
            elif min(abs(pk - w["start_s"]) for w in pw) > PEAK_HARD:
                rep.fail("P2", sid, f"the action peaks {round(min(abs(pk - w['start_s']) for w in pw), 2)}s "
                         f"away from its word {act.get('peak_word')!r} (hard over {PEAK_HARD}s)")
            elif min(abs(pk - w["start_s"]) for w in pw) > 0.3:
                rep.note("P2", sid, "the action peaks more than 0.3s from its word")
        acc_s = ln.get("accent_word_s")
        if isinstance(acc_s, (int, float)) and a <= acc_s < b and pk is not None and abs(pk - acc_s) > PEAK_HARD:
            rep.fail("P2", sid, f"this shot holds the accent word {ln.get('accent_word')!r} at {acc_s}s but its "
                     f"action peaks at {pk}s")

        # the camera
        cam = s.get("camera") or {}
        angle = str(cam.get("angle") or "")
        angle_run = angle_run + [angle] if angle_run and angle_run[-1] == angle else [angle]
        if len(angle_run) > 2:
            rep.fail("R4", sid, f"a third shot in a row from the same angle ({angle}); push, insert, reverse "
                     "or reaction instead")
        if str(cam.get("easing", "")).lower() == "linear":
            rep.fail("M1", sid, "linear easing on the camera")
        if not str(cam.get("motivated_by") or "").strip():
            rep.fail("M4", sid, "camera move has no motivated_by")
        if isinstance(cam.get("peak_s"), (int, float)):
            events.append(float(cam["peak_s"]))

        # characters
        prev_cast = {c.get("cast_id") for c in (prev or {}).get("characters") or []}
        for c in s.get("characters") or []:
            cid = c.get("cast_id") or "?"
            where = f"{sid}/{cid}"
            for key in TIMER_KEYS:
                if key in c or any(key in (p or {}) for p in c.get("pose_swaps") or []):
                    rep.fail("C4", where, f"a pose on a timer ({key}); a pose swap lands on a spoken word")
            if str(c.get("easing", "")).lower() == "linear":
                rep.fail("M1", where, "linear easing on a character")
            if cid not in cast:
                rep.fail("C2", where, "not in the plan's cast; a character is cast only when the voice names its role")
            else:
                named = cast[cid].get("named_in_line")
                if named not in line_index:
                    rep.fail("C2", where, f"its cast entry names line {named!r}, which is not in the plan")
                elif line_index[named] > line_index.get(lid, -1):
                    rep.fail("C2", where, f"acts before the voice names it (named in {named}, acting in {lid})")
                elif named in line_words and not _find_run(tokens(cast[cid].get("named_words", "")), line_words[named]):
                    rep.fail("C2", where, f"its named_words {cast[cid].get('named_words')!r} are not spoken in {named}")
            cverb = str(c.get("verb") or "")
            if not cverb.strip() or BANNED_VERB.search(cverb) or WHOLE_IMAGE_VERB.match(cverb.strip()):
                rep.fail("C1", where, f"verb {cverb!r} is not an action (banned: appears, is shown, stands, "
                         "slides in, is present, idles, or a whole-image move)")
            for key in ("objective", "obstacle"):
                if not str(c.get(key) or "").strip():
                    rep.fail("C1", where, f"no {key}; a character with nothing it wants and nothing in its way is cut")
            run = _find_run(tokens(c.get("acts_on_words", "")), under)
            if not run:
                rep.fail("C2", where, f"acts_on_words {c.get('acts_on_words')!r} are not spoken under this shot "
                         f"(under it: \"{' '.join(w['w'] for w in under)}\"); a character appears only when it acts a line")
            try:
                cpk = float(c.get("peak_s"))
            except (TypeError, ValueError):
                cpk = None
                rep.fail("C1", where, "no peak_s for its verb")
            if cpk is not None:
                events.append(cpk)
                if not a - frame <= cpk <= b + frame:
                    rep.fail("C1", where, f"its verb peaks at {cpk}s, outside the shot")
                elif run and not run[0]["start_s"] - PEAK_HARD <= cpk <= run[-1]["end_s"] + PEAK_HARD:
                    rep.fail("C1", where, f"its verb peaks at {cpk}s, not near its words "
                             f"({run[0]['start_s']} to {run[-1]['end_s']}s)")
            ent = c.get("entrance")
            if ent not in ENTRANCES:
                rep.fail("C3", where, f"entrance {ent!r} is not one of E1 to E6 (a slide in from off screen is not allowed)")
            elif ent != "E1" and not str(c.get("entrance_why") or "").strip():
                rep.note("C3", where, f"entrance {ent} without entrance_why (E1 is the default)")
            if cid in prev_cast and ent in ("E2", "E4", "E5", "E6"):
                rep.fail("C3", where, f"re-enters ({ent}) though it was in the shot before; it carries across the cut")
            swaps = c.get("pose_swaps") or []
            for p in swaps:
                try:
                    at = float(p.get("at_s"))
                except (TypeError, ValueError):
                    rep.fail("C4", where, "a pose swap with no time")
                    continue
                events.append(at)
                on = [w for w in under if w["norm"] == norm(str(p.get("on_word") or "x").split()[0])]
                if not on:
                    rep.fail("C4", where, f"a pose swap on {p.get('on_word')!r}, which is not spoken under this shot")
                    continue
                off = min(abs(at - w["start_s"]) for w in on)
                if off > 0.1:
                    rep.fail("C4", where, f"pose swap at {at}s is {round(off, 2)}s off its word {p.get('on_word')!r}")
                elif off > 2 * frame + 1e-6:
                    rep.note("C5", where, f"pose swap {round(off / frame, 1)} frames off its word (want 2 or fewer)")
            if len(swaps) > 2:
                rep.note("C6", where, f"{len(swaps)} pose swaps in one shot")

        # props and labels (P4)
        for p in s.get("props_and_labels") or []:
            where = f"{sid}/{p.get('id', '?')}"
            if not _find_run(tokens(p.get("carries_words", "")), lw or under) and \
                    not _find_run(tokens(p.get("carries_words", "")), under):
                rep.fail("P4", where, f"carries_words {p.get('carries_words')!r} are not spoken in its line; "
                         "an element that carries no words is removed")
            txt = str(p.get("text_on_screen") or "")
            _house_text(rep, where, txt)
            if len(tokens(txt)) > 6:
                rep.note("T6", where, f"on-screen label of {len(tokens(txt))} words (labels are 1 to 4)")
            if str(p.get("easing", "")).lower() == "linear":
                rep.fail("M1", where, "linear easing on text")
            if isinstance(p.get("at_s"), (int, float)):
                events.append(float(p["at_s"]))

        # captions (T2)
        cap = str(s.get("caption_chunk") or "")
        _house_text(rep, f"{sid}/caption", cap)
        if d > 0 and len(cap) / d > 20 + 1e-6:
            rep.fail("T2", sid, f"caption {cap!r} needs {round(len(cap) / d, 1)} characters a second (20 at most)")
        if len(cap) > 42:
            rep.fail("T2", sid, f"caption chunk of {len(cap)} characters is more than two lines")
        if d < 0.5 - 1e-6:
            rep.note("T2", sid, "a caption chunk held under 0.5s")

        for fx in s.get("sound") or []:
            try:
                at = float(fx.get("at_s"))
            except (TypeError, ValueError):
                rep.fail("A7", sid, "a sound effect with no time")
                continue
            if not str(fx.get("why") or "").strip():
                rep.fail("A7", sid, f"sound effect {fx.get('what')!r} has no why; no why, no effect")
            if str(fx.get("type", "sfx")).lower() not in ("ambience", "ambient", "room tone", "bed"):
                sfx.append((at, at + float(fx.get("duration_s") or 0.4), f"{sid}/{fx.get('what')}"))
        prev = s

    if pairs and abs(t_end - length) > 0.05:
        rep.fail("P1", "length_s", f"the shots end at {round(t_end, 3)}s but length_s is {length}")

    # effects land on a visual event (A7) and one at a time under the voice (A5)
    ev = sorted(events)
    for at, end, name in sfx:
        near = min((abs(at - e) for e in ev), default=9)
        if near > 2 * frame + 1e-6:
            rep.fail("A7", name, f"lands {round(near / frame, 1)} frames from any visual event (cut, peak, pose "
                     "swap, label); within 2")
    sfx.sort()
    for (a1, e1, n1), (a2, e2, n2) in zip(sfx, sfx[1:]):
        if a2 < e1 and _spoken_between(words, a2, min(e1, e2), pad=0):
            rep.fail("A5", n2, f"plays over {n1} while the voice speaks (voice, music and one effect at most)")
    if len(sfx) and length:
        per45 = len(sfx) * 45.0 / length
        if not 4 <= per45 <= 8:
            rep.note("A6", "sound", f"{len(sfx)} effects in {length}s ({per45:.1f} per 45s, want 4 to 8)")

    # --- hook ----------------------------------------------------------------------------------
    if words and words[0]["start_s"] > 0.3 + 1e-6:
        rep.fail("H2", "voice", f"the first word starts at {words[0]['start_s']}s (by 0.3s)")
    music = plan.get("music") or {}
    if music.get("in_at_frame") not in (0, None) or "in_at_frame" not in music:
        rep.fail("A2", "music.in_at_frame", "the music plays from frame 0")
    if re.search(r"\bfade", str(music.get("ending", "")), re.I) and not re.search(r"real ending", str(music.get("ending", "")), re.I):
        rep.fail("A9", "music.ending", "the last two seconds hold the track's real ending, never a fade")
    if music.get("edits_on_downbeats") is False:
        rep.note("A8", "music", "music edits not on downbeats")
    grid = [float(x) for x in (music.get("beats") or music.get("downbeats") or []) if isinstance(x, (int, float))]
    if music.get("edits_on_downbeats") is True and grid and len(pairs) > 1:
        cuts = [float(s.get("start_s") or 0) for _, s in pairs[1:]]
        on = [c for c in cuts if min(abs(c - b) for b in grid) <= 2 * frame + 1e-6]
        if len(on) * 2 < len(cuts):
            rep.note("A8", "music", f"edits_on_downbeats says true but {len(on)} of {len(cuts)} cuts sit on a beat "
                     "(run scene_plan.py snap)")
    if pairs:
        first = pairs[0][1]
        if OPEN_BAD.search(str(first.get("what_the_viewer_sees", ""))) or \
                re.search(r"fade", str(first.get("transition", "")), re.I):
            rep.fail("H1", first.get("shot_id", "?"), "frame 0 must be a finished, meaningful image (no black, "
                     "fade in, logo, title card or empty backdrop)")
        for c in first.get("characters") or []:
            if c.get("entrance") not in ("E1", "E3"):
                rep.fail("H1", first.get("shot_id", "?"), f"{c.get('cast_id')} enters ({c.get('entrance')}) on "
                         "frame 0; it is already acting when the film starts")
        if float(first.get("duration_s") or 0) > 1.5 and not (first.get("characters") or first.get("props_and_labels")):
            rep.note("H8", first.get("shot_id", "?"), "no visual change by 1.5s")
    stake = plan.get("stake") or {}
    srun = _find_run(tokens(stake.get("words", "")), words)
    if not srun:
        rep.fail("H3", "stake.words", f"{stake.get('words')!r} is not spoken")
    elif srun[-1]["end_s"] > 3.0 + 1e-6:
        rep.fail("H3", "stake.words", f"the stake is said by {srun[-1]['end_s']}s, after 3.0s")
    if not isinstance(stake.get("on_screen_s"), (int, float)) or stake["on_screen_s"] > 3.0:
        rep.fail("H3", "stake.on_screen_s", "the stake is on screen by 3.0s")
    stake_shot = next((s for _, s in pairs if s.get("shot_id") == stake.get("shot_id")), None)
    if stake_shot is None or float(stake_shot.get("start_s") or 0) >= 3.0:
        rep.fail("H3", "stake.shot_id", "names no shot that starts before 3.0s")
    if lines and GENERIC_HOOK.search(str(lines[0].get("text", ""))):
        rep.note("H4", lines[0].get("line_id", "?"), "the hook line opens with a generic phrase, not a concrete noun")
    ha = plan.get("hook_answered_at_s")
    if isinstance(ha, (int, float)) and length and not 3.0 < ha <= length:
        rep.note("H5", "hook_answered_at_s", "the hook question is answered outside the film")

    # --- story ---------------------------------------------------------------------------------
    beats = plan.get("beats") or []
    links = [str(b.get("link_to_next") or "").upper().strip() for b in beats]
    for i, (b, lk) in enumerate(zip(beats, links)):
        last = i == len(beats) - 1
        if last and lk not in ("", "END"):
            rep.fail("S2", b.get("beat_id", "?"), "the last beat links to nothing (END)")
        if not last and lk not in LINKS:
            rep.fail("S2", b.get("beat_id", "?"), f"link {lk!r} must be BUT, THEREFORE or AND THEN")
    inner = links[:-1]
    for i in range(1, len(inner)):
        if inner[i] == inner[i - 1] == "AND THEN":
            rep.fail("S2", beats[i].get("beat_id", "?"), "two AND THEN links in a row (an and-then script is a slideshow)")
    if inner and inner.count("AND THEN") * 2 > len(inner):
        rep.fail("DETECTOR9", "beats", "most beat links read AND THEN; rebreak the story with BUT and THEREFORE")
    if not 5 <= len(beats) <= 8:
        rep.note("S1", "beats", f"{len(beats)} beats (five to eight)")

    # --- ending --------------------------------------------------------------------------------
    if lines and (plan.get("ending") or {}).get("last_line_id") != lines[-1].get("line_id"):
        rep.fail("L1", "ending.last_line_id", "the last line is the payoff; ending.last_line_id must name it")
    if pairs:
        last = pairs[-1][1]
        if OUTRO.search(" ".join(str(last.get(k, "")) for k in ("what_the_viewer_sees", "caption_chunk", "transition"))):
            rep.fail("L1", last.get("shot_id", "?"), "no outro card, follow line or fade to black; cut on the payoff")
    if words and length and length - words[-1]["end_s"] > 2.0:
        rep.fail("L1", "length_s", f"{round(length - words[-1]['end_s'], 1)}s run on after the last word (an outro tax)")
    if length and not 20 <= length <= 60:
        rep.note("L3", "length_s", f"{length}s (20 to 35 by default, 60 at most)")

    # --- rhythm (scored) -----------------------------------------------------------------------
    durs = [float(s.get("duration_s") or 0) for _, s in pairs]
    for (ln, s) in pairs:
        lim = 3.0 if float(s.get("start_s") or 0) < 10 else 4.0
        if float(s.get("duration_s") or 0) > lim and not s.get("hold"):
            rep.note("R1", s.get("shot_id", "?"), f"held {s.get('duration_s')}s with no named hold")
    if len(durs) >= 4 and max(durs) < 2 * min(durs):
        rep.fail("R2", "shots", f"shot lengths barely vary ({min(durs):.2f} to {max(durs):.2f}s, a cut every N "
                 "seconds); hold the payoff at least twice as long as the quickest cut")

    # --- mechanical rubric checks (playbook section 8), so a plan is right before the judge sees it
    if pairs:
        first_shot = pairs[0][1]
        fa, fd = float(first_shot.get("start_s") or 0), float(first_shot.get("duration_s") or 0)
        firsts = [e for e in events if fa + frame / 2 < e <= 1.5 + 1e-6]
        if fa + fd <= 1.5 + 1e-6 and len(pairs) > 1:
            firsts.append(fa + fd)
        if not firsts:
            rep.fail("H8", first_shot.get("shot_id", "?"), "no visual change by 1.5s (a cut, an action peak, a pose "
                     "swap or a label landing); the rubric's first_change_1_5s")
        ambient = [s.get("shot_id", "?") for _, s in pairs
                   if s.get("ambient") is True or (not s.get("characters") and not s.get("props_and_labels")
                                                   and AMBIENT_WHO.match(str((s.get("action") or {}).get("who") or "")))]
        if ambient and len(ambient) * 4 > len(pairs):
            rep.fail("R5", "shots", f"{len(ambient)} of {len(pairs)} shots are ambient only ({', '.join(ambient)}); "
                     "at most 1 in 4 (the rubric's ambient_quarter)")
        last_shot = pairs[-1][1]
        loop = str((plan.get("ending") or {}).get("loops_to_frame_0") or "")
        first_cast = {c.get("cast_id") for c in first_shot.get("characters") or []}
        last_cast = {c.get("cast_id") for c in last_shot.get("characters") or []}
        first_props = {p.get("id") for p in first_shot.get("props_and_labels") or []}
        last_props = {p.get("id") for p in last_shot.get("props_and_labels") or []}
        seen0 = {norm(t) for t in tokens(" ".join(str(first_shot.get(k, "")) for k in
                                                   ("what_the_viewer_sees", "what_it_adds_beyond_the_words")))} - STOP
        said = {norm(t) for t in tokens(loop + " " + str(last_shot.get("what_the_viewer_sees", "")) + " " +
                                        str(last_shot.get("carry_into_next_cut", "")))} - STOP
        if not ((first_cast & last_cast) or (first_props & last_props) or (seen0 & said)):
            rep.fail("L2", "ending.loops_to_frame_0", "the last frame shares nothing with frame 0 (no character, "
                     "label or object of the first shot); name what returns (the rubric's loops_to_frame_0)")
    trans = [str(s.get("transition") or "").lower() for _, s in pairs[1:]]
    if trans:
        top = max(set(trans), key=trans.count)
        if trans.count(top) / len(trans) > 0.6 and len(trans) >= 5:
            rep.note("R7", "transitions", f"{top!r} on {trans.count(top)} of {len(trans)} cuts")
    if not any(s.get("hold") for _, s in pairs):
        rep.note("R3", "shots", "no named payoff hold")
    return rep


# ------------------------------------------------------------------------------------- snap

SNAP_MAX_S = 0.25        # a cut moves at most this far to meet the music (the J and L allowance)
MIN_SHOT_S = 0.5


def snap(plan: dict, timing: dict | None) -> tuple[dict, dict]:
    """Move each cut onto the nearest downbeat (or beat) of plan.music within SNAP_MAX_S, keeping every
    shot at least MIN_SHOT_S long and every action peak inside its shot; a move that adds a hard fail
    is undone. Returns (plan, report). Owner, December 10th, 2026: films lost downbeats_real_ending
    every night because nothing put the cuts on the music."""
    p = copy.deepcopy(plan)
    music = p.get("music") or {}
    downs = sorted(float(x) for x in music.get("downbeats") or [])
    beats = sorted(float(x) for x in music.get("beats") or []) or downs
    pairs = shots_of(p)
    base_hard = set(validate(p, timing).hard)
    moved, kept = [], []
    for k in range(1, len(pairs)):
        prev, cur = pairs[k - 1][1], pairs[k][1]
        cut = float(cur["start_s"])
        cands = [b for b in downs if abs(b - cut) <= SNAP_MAX_S] or [b for b in beats if abs(b - cut) <= SNAP_MAX_S * 0.6]
        if not cands:
            kept.append(cut)
            continue
        new = min(cands, key=lambda b: abs(b - cut))
        if abs(new - cut) < 1e-3:
            moved.append((cut, new))
            continue
        end = float(cur["start_s"]) + float(cur["duration_s"])
        pstart = float(prev["start_s"])
        if new - pstart < MIN_SHOT_S or end - new < MIN_SHOT_S:
            kept.append(cut)
            continue
        peaks_prev = [t for t in _peaks(prev)]
        peaks_cur = [t for t in _peaks(cur)]
        if any(t >= new for t in peaks_prev) or any(t < new for t in peaks_cur):
            kept.append(cut)
            continue
        save = (prev["duration_s"], cur["start_s"], cur["duration_s"])
        prev["duration_s"] = round(new - pstart, 3)
        cur["start_s"] = round(new, 3)
        cur["duration_s"] = round(end - new, 3)
        if set(validate(p, timing).hard) - base_hard:
            prev["duration_s"], cur["start_s"], cur["duration_s"] = save
            kept.append(cut)
        else:
            moved.append((cut, new))
    total = len(pairs) - 1
    music["edits_on_downbeats"] = bool(total) and len(moved) * 2 >= total
    p["music"] = music
    return p, {"cuts": total, "on_beat": len(moved), "left": kept,
               "edits_on_downbeats": music.get("edits_on_downbeats")}


def _peaks(shot: dict) -> list[float]:
    out = []
    a = shot.get("action") or {}
    if isinstance(a.get("peak_s"), (int, float)):
        out.append(float(a["peak_s"]))
    for c in shot.get("characters") or []:
        if isinstance(c.get("peak_s"), (int, float)):
            out.append(float(c["peak_s"]))
    return out


# ---------------------------------------------------------------------------------- self-test

def example(timing: dict) -> dict:
    """A passing plan for the self-test and the kit's fixtures: two lines, five shots."""
    w = timing["words"]
    L0 = [x for x in w if x["line"] == 0]
    L1 = [x for x in w if x["line"] == 1]

    def at(word, span):
        return next(x for x in span if x["norm"] == word)
    shots0 = [
        {"shot_id": "s1-a", "start_s": 0.0, "duration_s": round(at("tons", L0)["start_s"] - 0.05, 3),
         "purpose": "Shows the size of the catch as a pile the viewer can count.",
         "what_the_viewer_sees": "A crane already swinging a full brailer of salmon over a deck.",
         "what_it_adds_beyond_the_words": "Brailer loads stacked against a deckhand show scale.",
         "action": {"who": "crane", "verb": "swings the brailer", "peak_s": at("thousand", L0)["start_s"],
                    "peak_word": "thousand"},
         "characters": [], "props_and_labels": [{"id": "lbl-count", "carries_words": "Ninety thousand",
                                                 "text_on_screen": "90,000", "at_s": at("thousand", L0)["start_s"]}],
         "camera": {"angle": "wide", "move": "tilt down", "motivated_by": "Following the load to the deck."},
         "carry_into_next_cut": "The load drops, its motion carries into the insert.", "transition": "cut on action",
         "sound": [{"type": "sfx", "what": "chain rattle", "at_s": at("thousand", L0)["start_s"],
                    "why": "The load is the subject."}], "caption_chunk": "Ninety thousand"},
        {"shot_id": "s1-b", "start_s": round(at("tons", L0)["start_s"] - 0.05, 3),
         "duration_s": round(L0[-1]["end_s"] + 0.15 - (at("tons", L0)["start_s"] - 0.05), 3),
         "purpose": "Puts the counter on the deck so the number has a place.",
         "what_the_viewer_sees": "A tablet on the deck ticking the tally up as fish slide past a camera.",
         "what_it_adds_beyond_the_words": "A deck camera counts while fish move past it.",
         "action": {"who": "tablet tally", "verb": "ticks up", "peak_s": at("tons", L0)["start_s"],
                    "peak_word": "tons"},
         "characters": [{"cast_id": "deckhand", "acts_on_words": "tons of salmon", "verb": "glances at the tally",
                         "peak_s": at("salmon", L0)["start_s"], "objective": "Keep the count honest.",
                         "obstacle": "Fish moving faster than a hand can count.", "entrance": "E1",
                         "pose_swaps": [{"at_s": at("salmon", L0)["start_s"], "on_word": "salmon", "pose": "squint"}]}],
         "props_and_labels": [], "camera": {"angle": "insert", "move": "push in", "motivated_by": "The tally is the subject."},
         "carry_into_next_cut": "The deckhand's eyeline leads to the next shot.", "transition": "cut",
         "sound": [], "caption_chunk": "tons of salmon"},
    ]
    b1 = shots0[1]["start_s"] + shots0[1]["duration_s"]
    mid = at("counted", L1)["start_s"]
    shots1 = [
        {"shot_id": "s2-a", "start_s": round(b1, 3), "duration_s": round(mid - 0.05 - b1, 3),
         "purpose": "Shows who did the counting before the machine.",
         "what_the_viewer_sees": "The deckhand already flipping a clipboard tally page.",
         "what_it_adds_beyond_the_words": "Clipboard tallies crossed out and redone.",
         "action": {"who": "deckhand", "verb": "flips the tally page", "peak_s": at("crew", L1)["start_s"],
                    "peak_word": "crew"},
         "characters": [{"cast_id": "deckhand", "acts_on_words": "crew", "verb": "flips the tally page",
                         "peak_s": at("crew", L1)["start_s"], "objective": "Finish the count.",
                         "obstacle": "Too many fish.", "entrance": "E1"}],
         "props_and_labels": [], "camera": {"angle": "medium", "move": "hold with breath", "motivated_by": "Let the hands act."},
         "carry_into_next_cut": "Hands move into the next insert.", "transition": "cut on action",
         "sound": [{"type": "sfx", "what": "page flip", "at_s": at("crew", L1)["start_s"], "why": "The hand count is the subject."}],
         "caption_chunk": "A crew once"},
        {"shot_id": "s2-b", "start_s": round(mid - 0.05, 3), "duration_s": round(timing["length_s"] + 0.4 - (mid - 0.05), 3),
         "purpose": "Pays off the count with the machine's tally beside the hand count.", "hold": "payoff",
         "what_the_viewer_sees": "The clipboard and the tablet side by side, the tablet's number higher.",
         "what_it_adds_beyond_the_words": "Two tallies side by side, one ahead of the other.",
         "action": {"who": "tablet", "verb": "outruns the clipboard tally", "peak_s": at("hand", L1)["start_s"],
                    "peak_word": "hand"},
         "characters": [], "props_and_labels": [{"id": "lbl-hand", "carries_words": "by hand", "text_on_screen": "BY HAND"}],
         "camera": {"angle": "close", "move": "slow push", "motivated_by": "Toward the two numbers the voice names."},
         "carry_into_next_cut": "Last frame matches the first, a full brailer.", "transition": "hard cut, end",
         "sound": [], "caption_chunk": "counted it by hand"},
    ]
    return {
        "film_id": "alaska-test", "edition": "2026-12-09-test", "fps": 30,
        "planned_utc": "2099-01-01T00:00:00Z",
        "proposition": "A deck camera now counts the catch a crew once counted by hand.",
        "payoff_frame": "Two tallies side by side.", "hook_question": "Who counts ninety thousand tons?",
        "hook_answered_at_s": round(mid, 3),
        "voice": {"sha256": timing["voice_sha256"], "lead_s": timing["lead_s"], "gap_s": timing["gap_s"]},
        "stake": {"words": "Ninety thousand tons", "on_screen_s": at("thousand", L0)["start_s"], "shot_id": "s1-a"},
        "protagonist": {"cast_id": "deckhand", "named_in_line": "l1", "objective": "Count the catch",
                        "obstacle": "Too many fish"},
        "cast": [{"cast_id": "deckhand", "role": "the crew", "named_in_line": "l1", "named_words": "tons of salmon"}],
        "beats": [
            {"beat_id": "b1", "summary": "Ninety thousand tons come aboard.", "link_to_next": "BUT",
             "lines": [{"line_id": "l1", "text": timing["lines"][0]["text"], "start_s": L0[0]["start_s"],
                        "end_s": L0[-1]["end_s"], "accent_word": "thousand",
                        "accent_word_s": at("thousand", L0)["start_s"], "claim_ids": ["c1"], "shots": shots0}]},
            {"beat_id": "b2", "summary": "A crew once counted it by hand.", "link_to_next": "END",
             "lines": [{"line_id": "l2", "text": timing["lines"][1]["text"], "start_s": L1[0]["start_s"],
                        "end_s": L1[-1]["end_s"], "accent_word": "hand",
                        "accent_word_s": at("hand", L1)["start_s"], "claim_ids": ["c1"], "shots": shots1}]},
        ],
        "music": {"track_id": "test", "bpm": 120, "in_at_frame": 0, "ending": "The track's real ending on the last frame.",
                  "edits_on_downbeats": True},
        "ending": {"last_line_id": "l2", "loops_to_frame_0": "The full brailer returns."},
        "length_s": round(timing["length_s"] + 0.4, 3),
    }


TEST_NARRATION = {"lines": ["Ninety thousand tons of salmon came aboard.", "A crew once counted it by hand."]}
TEST_TAKES = {"ok": True, "voice": "Sulafat", "takes": [
    {"line": TEST_NARRATION["lines"][0], "file": "a.wav", "seconds": 2.6, "model": "test"},
    {"line": TEST_NARRATION["lines"][1], "file": "b.wav", "seconds": 2.0, "model": "test"}]}


def self_test() -> int:
    results = []

    def expect(ok, line):
        results.append((bool(ok), line))

    timing = lock_voice(TEST_NARRATION, TEST_TAKES, locked_utc="2026-12-09T00:00:00Z")
    expect(timing_ok(timing) and timing["words"][0]["start_s"] == LEAD_S and len(timing["words"]) == 14,
           "the voice locks to 14 timed words with a stable sha")
    plan = example(timing)
    paused = lock_voice(dict(TEST_NARRATION, pause_before_s=[0, 0.7]), TEST_TAKES, locked_utc="2026-12-09T00:00:00Z")
    gap = paused["lines"][1]["start_s"] - paused["lines"][0]["end_s"]
    expect(abs(gap - 0.7) < 0.02 and paused["pauses"] == [0.0, 0.7],
           f"pause_before_s gives the payoff line a 0.7s breath ({gap:.3f}s)")
    sp = copy.deepcopy(plan)
    cut1 = float(shots_of(sp)[1][1]["start_s"])
    sp["music"].update(beats=[cut1 - 0.1], downbeats=[cut1 - 0.1], edits_on_downbeats=False)
    snapped, srep = snap(sp, timing)
    expect(srep["on_beat"] == 1 and abs(float(shots_of(snapped)[1][1]["start_s"]) - (cut1 - 0.1)) < 1e-6,
           "snap moves a cut onto a downbeat 0.1s away")
    sp["music"].update(beats=[cut1 + 0.1], downbeats=[cut1 + 0.1])
    _, srep2 = snap(sp, timing)
    expect(srep2["on_beat"] == 0 and srep2["edits_on_downbeats"] is False,
           "snap never moves a cut past the next shot's action peak, and says the edits are not on the beat")
    r = validate(plan, timing)
    expect(r.ok, "the example plan passes" + ("" if r.ok else ": " + "; ".join(r.hard)))

    def broken(mut, rule, label, use_timing=timing):
        p = copy.deepcopy(plan)
        mut(p)
        rr = validate(p, use_timing)
        expect(any(h.startswith(rule) for h in rr.hard), f"{label} fails {rule}" +
               ("" if any(h.startswith(rule) for h in rr.hard) else f" (got {rr.hard[:3]})"))

    other = lock_voice(TEST_NARRATION, dict(TEST_TAKES, takes=[dict(TEST_TAKES["takes"][0], seconds=3.1),
                                                              TEST_TAKES["takes"][1]]))
    broken(lambda p: None, "LAW1", "a plan written for another take of the voice", other)
    expect(not validate(plan, None).ok, "a plan with no locked voice fails")
    broken(lambda p: p.__setitem__("planned_utc", "2026-01-01T00:00:00Z"), "LAW1", "a plan dated before the voice")
    broken(lambda p: p["beats"][1]["lines"][0].__setitem__("text", "A crew counted it by hand."), "P1",
           "a line that drops a voice word")
    broken(lambda p: p["beats"][1]["lines"][0].__setitem__("shots", []), "P1", "a line with no shot")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0].__setitem__("purpose", ""), "SCHEMA", "a shot with no purpose")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["camera"].__setitem__("angle", "dutch"), "SCHEMA",
           "an angle off the list")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["camera"].__setitem__("motivated_by", ""), "SCHEMA",
           "a camera move with no motive")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0].__setitem__("what_it_adds_beyond_the_words", "Salmon."),
           "P5", "say salmon, show salmon")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0].__setitem__("acts_on_words", "by hand"),
           "C2", "a character acting words spoken in another shot")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0].__setitem__("verb", "appears"),
           "C1", "a character that appears")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0].__setitem__("verb", "slides in"),
           "C1", "a character that slides in")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0].__setitem__("peak_s", 0.0), "C1",
           "a verb timed away from its words")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0].__setitem__("then_at", 0.55), "C4",
           "a pose swap at 55 percent of the shot")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0]["pose_swaps"][0].__setitem__("at_s", 1.0),
           "C4", "a pose swap off its word")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][1]["characters"][0].__setitem__("entrance", "slide-left"),
           "C3", "a side slide entrance")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0].__setitem__(
        "action", dict(p["beats"][0]["lines"][0]["shots"][0]["action"], who="camera", verb="zooms in")),
        "SLIDESHOW", "a shot whose only action is a zoom")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["action"].__setitem__("verb", "slides in"),
           "SLIDESHOW", "a picture sliding in as the action")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["action"].__setitem__("peak_s", 0.0), "P2",
           "an action peaking away from its word")

    def same_angle(p):
        for _, s in shots_of(p)[:3]:
            s["camera"]["angle"] = "wide"
    broken(same_angle, "R4", "three shots in a row from one angle")
    broken(lambda p: p["stake"].__setitem__("words", "by hand"), "H3", "a stake said after 3 seconds")

    def late_change(p):
        s0 = shots_of(p)[0][1]
        s0["duration_s"] = 1.6
        s0["action"]["peak_s"] = 1.55
        s0["props_and_labels"][0]["at_s"] = 1.55
        s0["camera"].pop("peak_s", None)
        s1 = shots_of(p)[1][1]
        s1["start_s"] = 1.6
        s1["action"]["peak_s"] = 1.7
    broken(late_change, "H8", "a first shot with no visual change by 1.5 seconds")

    def ambient(p):
        for _, s in shots_of(p)[:2]:
            s["ambient"] = True
    broken(ambient, "R5", "half the shots ambient only")

    def no_loop(p):
        p["ending"]["loops_to_frame_0"] = "A gull lifts off the rail."
        last = shots_of(p)[-1][1]
        last["carry_into_next_cut"] = "Hard cut."
    broken(no_loop, "L2", "a last frame that shares nothing with frame 0")

    def even(p):
        for _, s in shots_of(p):
            s["duration_s"] = 1.2
    broken(even, "R2", "every shot the same length")
    broken(lambda p: p["music"].__setitem__("in_at_frame", 45), "A2", "music arriving late")
    broken(lambda p: p["music"].__setitem__("ending", "fade out the loop"), "A9", "a faded ending")
    broken(lambda p: p["beats"][0].__setitem__("link_to_next", "AND"), "S2", "a link that is not but or therefore")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["props_and_labels"][0].__setitem__("carries_words", "Anchorage"),
           "P4", "a label that carries no spoken words")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["props_and_labels"][0].__setitem__("text_on_screen", "90,000 — tons"),
           "HOUSE", "a dash on screen")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["sound"][0].__setitem__("at_s", 0.9), "A7",
           "a sound effect off its visual event")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0]["sound"][0].__setitem__("why", ""), "SCHEMA",
           "a sound effect with no why")
    broken(lambda p: p["beats"][1]["lines"][0]["shots"][1].__setitem__("what_the_viewer_sees", "The end card with follow for more."),
           "L1", "an outro card")
    broken(lambda p: p["beats"][0]["lines"][0]["shots"][0].__setitem__("what_the_viewer_sees", "Black frame, logo fades in."),
           "H1", "a black frame with a logo")

    def cast_late(p):
        p["cast"][0]["named_in_line"] = "l2"
        p["cast"][0]["named_words"] = "crew"
    broken(cast_late, "C2", "a character acting before the voice names it")
    expect(json.loads(SCHEMA_PATH.read_text()) == SCHEMA if SCHEMA_PATH.is_file() else False,
           "config/scene_plan.schema.json matches SCHEMA (scene_plan.py schema --write)")
    for ok, line in results:
        print(f"  {'ok' if ok else 'FAIL'}   {line}")
    good = all(ok for ok, _ in results)
    print("scene_plan self-test: " + ("passed" if good else "FAILED"))
    return 0 if good else 1


# --------------------------------------------------------------------------------------- CLI

def main(argv=None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if argv[:1] == ["--self-test"]:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    lk = sub.add_parser("lock")
    lk.add_argument("--narration", type=Path, required=True)
    lk.add_argument("--takes", type=Path, required=True)
    lk.add_argument("--words", type=Path, help="faster-whisper word times, one list per line, relative to the take")
    lk.add_argument("--lead", type=float, default=LEAD_S)
    lk.add_argument("--gap", type=float, default=GAP_S)
    lk.add_argument("--out", type=Path, required=True)
    va = sub.add_parser("validate")
    va.add_argument("plan", type=Path)
    va.add_argument("--voice", type=Path, nargs="+", required=True)
    va.add_argument("--json", action="store_true")
    sn = sub.add_parser("snap", help="move cuts onto the plan's music beats (after video_kit.py music)")
    sn.add_argument("plan", type=Path)
    sn.add_argument("--voice", type=Path, nargs="+", required=True)
    sn.add_argument("--out", type=Path)
    sc = sub.add_parser("schema")
    sc.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "schema":
        text = json.dumps(SCHEMA, indent=1) + "\n"
        if a.write:
            SCHEMA_PATH.write_text(text)
            print(f"wrote {SCHEMA_PATH.relative_to(REPO)}")
        else:
            sys.stdout.write(text)
        return 0
    if a.cmd == "lock":
        try:
            timing = lock_voice(json.loads(a.narration.read_text()), json.loads(a.takes.read_text()),
                                json.loads(a.words.read_text()) if a.words else None, a.lead, a.gap)
        except (OSError, ValueError) as exc:
            print(f"scene_plan lock: {exc}", file=sys.stderr)
            return 2
        a.out.write_text(json.dumps(timing, indent=1) + "\n")
        print(json.dumps({"voice_sha256": timing["voice_sha256"], "words": len(timing["words"]),
                          "length_s": timing["length_s"], "method": timing["method"]}))
        return 0
    try:
        plan = json.loads(a.plan.read_text())
        v = plan.get("voice") or {}
        timing = load_voice(a.voice, float(v.get("lead_s", LEAD_S)), float(v.get("gap_s", GAP_S)))
    except (OSError, ValueError) as exc:
        print(f"scene_plan validate: {exc}", file=sys.stderr)
        return 2
    if a.cmd == "snap":
        snapped, report = snap(plan, timing)
        (a.out or a.plan).write_text(json.dumps(snapped, indent=1) + "\n")
        print(json.dumps(report))
        return 0
    rep = validate(plan, timing)
    if a.json:
        print(json.dumps(rep.as_dict(), indent=1))
    else:
        for h in rep.hard:
            print(f"FAIL  {h}")
        for n in rep.scored:
            print(f"note  {n}")
        print(f"scene_plan: {'PASS' if rep.ok else 'FAIL'}, {len(rep.hard)} hard fails, {len(rep.scored)} scored notes")
    return 0 if rep.ok else 1


if __name__ == "__main__":
    sys.exit(main())
