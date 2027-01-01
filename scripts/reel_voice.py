#!/usr/bin/env python3
"""Narration for every Alaska AI Reel, voiced with Gemini text to speech.

Owner, December 5th, 2026: "idk why ur not using gemini tts and giving voice to the videos".
The daily film (alaska-ai-weekly) has been narrated by Gemini since the summer. The Reels built
by scripts/deck_reel.py (the deck, agency stories, the weekly roundup and one-off posts) were
music only. This module gives them a voice. deck_reel.py calls it; nothing else should.

What it does:
- THE SCRIPT. One spoken line per slide. The routine writes it to narration.json next to the
  edition's copy.json (schema below). Without that file a script is made from the slides
  themselves: each headline, plus the body's first sentence while the deck stays inside the
  word budget. Either way the lines go through lint() first.
- THE RULES. Outgoing writing under the owner's name never uses an em dash, a colon or a
  semicolon, never the word "pattern", never "it's not X, it's Y", and never a follow for more
  line. lint() refuses an authored script that breaks them, so the routine rewrites it, and
  repairs a derived one mechanically (a dash or colon becomes a comma or a full stop).
- THE VOICE. Gemini TTS, voice Sulafat (the film's narrator, so the brand has one voice),
  model gemini-3.1-flash-tts-preview with the 2.5 TTS models as fallbacks. One call per slide,
  so every line lands on its own slide. Each call carries the same audio profile and a
  pronunciation guide for the Alaska names it contains (Mat-Su, Kenai, Utqiagvik and the rest
  in PRONOUNCE) plus any the routine adds. Takes are cached by a hash of their text, voice and
  guide, so a re-render spends nothing.
- THE CHECKS. Each take must be at least 0.6 seconds and read between 1.3 and 4.6 words a
  second (a garbled or text-instead-of-audio reply fails that) or it is retried. Where
  faster-whisper is installed (the routine environment sets it up for the film), each take is
  also transcribed: under 70 percent of the script's words heard means a dropped or garbled read
  and the take is retried, and the words heard are returned so the run can see how names came out.

PAID OUTPUT IS NEVER THROWN AWAY (owner, December 8th, 2026: "Don't you ever burn money and
receive no output"). Every request passes scripts/paid_outputs.py first (no video model, no VIDEO
output, and no paid call while an earlier paid take is unkept). Each take is written and kept on
the paid-assets branch the moment Gemini returns it, before its speed and transcript checks, so a
take that fails a check is still saved. A line gets at most MAX_ATTEMPTS paid tries across all
models, and a 402 or 403 (billing, quota or key) stops the voice at once with no retry.

Requires GEMINI_API_KEY (or GOOGLE_API_KEY), which the Alaska routine environment holds.
Every video has a Gemini voice (owner, December 6th, 2026). With no key, or when every model
fails, deck_reel.py renders nothing and exits 3, the run posts the photo slides in place of the
Reel (YouTube skips it), and the run report names the reason.

narration.json:
  {"voice": "Sulafat",                       (optional)
   "pronunciations": {"Geomorphic": "jee-oh-MOR-fik"},   (optional, added to PRONOUNCE)
   "lines": ["line for slide 1", "line for slide 2", ...]}   (one per slide, "" for silence)

Usage:
  python3 scripts/reel_voice.py --lint runs/<edition>/narration.json
  python3 scripts/reel_voice.py --derive runs/<edition>/copy.json     (prints a draft script)
  python3 scripts/reel_voice.py --selftest
"""
from __future__ import annotations

import base64
import hashlib
import io
import json
import tempfile
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import paid_outputs  # noqa: E402  every paid take is kept before the next paid call

CACHE = REPO / ".tmp" / "reel-voice"
CARRIED = REPO / "out" / "paid" / "carried"   # paid takes an earlier run kept and never published

VOICE = os.environ.get("REEL_GEMINI_VOICE", "Sulafat")
MODELS = [m for m in dict.fromkeys([
    os.environ.get("REEL_GEMINI_MODEL", "gemini-3.1-flash-tts-preview"),
    "gemini-2.5-pro-preview-tts",
    "gemini-2.5-flash-preview-tts"]) if m]
CA = os.environ.get("SSL_CERT_FILE") or "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()

RATE = 24000                 # Gemini TTS returns 24 kHz mono int16
MIN_SECONDS = 0.6
WPS_MIN, WPS_MAX = 1.3, 4.6  # a take outside this reading speed is garbled or truncated
MAX_ATTEMPTS = 3             # paid tries per line across every model, never more
# THE GEMINI BUDGET (owner, December 10th, 2026: "96 Gemini calls sounds crazy for one automation"). The
# first standalone velocity night paid for 96 takes to voice three films that needed about 18, mostly
# re-voicing lines to reach the room's 160 words a minute (Sulafat measured a 159 median when asked for
# 170) and re-voicing lines a fact check refused after they were paid for. Paid takes are counted per
# post and per run in out/paid/voice_budget.json and refused past these caps, whatever the caller.
TAKES_PER_POST = 18          # six lines voiced, one re-voice of all six, and six retries
TAKES_PER_RUN = 60           # three velocity films with room to spare; the nightly run is its own run id
SHORT_LINE_WORDS = 10        # lines under this read at about 139 words a minute (December 10th takes)
WORDS_PER_LINE_MAX = 30
DECK_WORDS_MAX = 175         # about 70 seconds of speech, inside the Reel's 88 second cap
FILM_WORDS_MAX = 95          # a velocity film, 35 seconds at the playbook's 160 to 185 words a minute
HOOK_SECONDS = 3.0           # playbook law 7 and H3: the who and the stake are said by 3.0 seconds
HOOK_WORDS = 9               # what 3 seconds holds at about 170 words a minute, when no word times exist yet
STOPWORDS = frozenset("a an the of to in on at for and or but by with from as is are was were be its it "
                      "this that these those their his her our your my".split())

PROFILE = (
    "# AUDIO PROFILE: the Alaska AI narrator. Warm, grounded and clear, a neutral American "
    "accent, conversational and quietly confident, never an announcer or an advert.\n"
    "Style: tell one person a true story about their state. A brisk, lively pace of about 182 "
    "words a minute, never rushed or clipped, crisp consonants, "
    "every number said in full and landed. Short breath between sentences, no long pauses.")

# How Alaska names are said, so the narrator never guesses. Only entries that appear in a line
# are sent with it.
PRONOUNCE = {
    "Mat-Su": "MAT-soo", "Matanuska": "mat-uh-NOO-skuh", "Susitna": "soo-SIT-nuh",
    "Kenai": "KEEN-eye", "Nikiski": "nih-KISS-kee", "Soldotna": "sol-DOT-nuh",
    "Utqiagvik": "oot-KEE-ah-vik", "Kotzebue": "KOT-seh-byoo", "Unalaska": "un-uh-LASS-kuh",
    "Valdez": "val-DEEZ", "Juneau": "JOO-noh", "Ketchikan": "KETCH-ih-kan",
    "Wrangell": "RANG-gul", "Seward": "SOO-erd", "Talkeetna": "tal-KEET-nuh",
    "Wasilla": "wah-SIL-uh", "Denali": "deh-NAH-lee", "Chugach": "CHOO-gatch",
    "Kuskokwim": "KUS-kuh-kwim", "Aleutian": "uh-LOO-shun", "Aleutians": "uh-LOO-shunz",
    "Chukchi": "CHOOK-chee", "Prudhoe": "PROO-doh", "Iliamna": "ill-ee-AM-nuh",
    "Tanana": "TAN-uh-naw", "Bethel": "BETH-ul", "Dillingham": "DILL-ing-ham",
    "Kodiak": "KOH-dee-ak", "Sitka": "SIT-kuh", "Cordova": "kor-DOH-vuh",
    "Girdwood": "GURD-wood", "Nome": "nohm", "Yukon": "YOO-kon", "Beluga": "beh-LOO-guh",
    "Kachemak": "KATCH-eh-mack", "Shishmaref": "SHISH-muh-ref", "Akutan": "AH-koo-tan",
    "Kilbuck": "KIL-buck", "Kivalina": "kiv-uh-LEE-nuh", "Noatak": "NO-uh-tack",
    "Yupik": "YOO-pik", "Yup'ik": "YOO-pik", "Inupiaq": "ih-NOO-pee-ack",
    "Iñupiaq": "ih-NOO-pee-ack", "Tlingit": "KLING-kit", "Haida": "HY-duh",
    "Athabascan": "ath-uh-BASS-kun", "JBER": "JAY-ber", "Bcf": "billion cubic feet",
    "Mcf": "thousand cubic feet", "RCA": "R C A", "AIDEA": "eye-DEE-uh",
    # Nightly check 2026-12-27: the deck Reel's "intrastate aviation in Alaska" was heard back as
    # "interest state aviation", which flips the clause it is reading.
    "intrastate": "in-truh-STATE",
}

FOLLOW = re.compile(r"\b(follow|subscribe)\b[^.!?]*\b(more|daily|every day|each day|weekly|"
                    r"every week|stories|updates)\b", re.I)
NOT_X_ITS_Y = re.compile(r"\b(it'?s|it is|this is|that'?s|that is)\s+not\b[^.!?]{1,80}?[,;]\s*"
                         r"(it'?s|it is|this is|that'?s|that is)\b", re.I)
BANNED_PUNCT = re.compile(r"[—–:;]|(?<=\s)-(?=\s)|--")


class VoiceUnavailable(Exception):
    """No key, or every model failed. No Reel renders; the photo slides post and the reason is logged."""


class BudgetSpent(VoiceUnavailable):
    """THE GEMINI BUDGET refused a new paid take. Not a dead voice: the film keeps its locked lines,
    whose takes are cached, and the ladder's budget_spent step says so (exit BUDGET_EXIT)."""


BUDGET_EXIT = 5


def words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9$%][^\s]*", text or ""))


def lint(lines: list[str]) -> list[str]:
    """Every way the script breaks the owner's writing rules, as readable messages."""
    errors = []
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        if BANNED_PUNCT.search(line):
            errors.append(f"slide {i}: an em dash, en dash, colon or semicolon (never in outgoing writing)")
        if re.search(r"\bpatterns?\b", line, re.I):
            errors.append(f"slide {i}: the word 'pattern' (never used)")
        if NOT_X_ITS_Y.search(line):
            errors.append(f"slide {i}: the 'it's not X, it's Y' construction (never used)")
        if FOLLOW.search(line):
            errors.append(f"slide {i}: a follow for more line (owner, December 3rd, 2026: it reads like an automation)")
        if words(line) > WORDS_PER_LINE_MAX:
            errors.append(f"slide {i}: {words(line)} words, keep a line to {WORDS_PER_LINE_MAX} or fewer")
    total = sum(words(l) for l in lines)
    if total > DECK_WORDS_MAX:
        errors.append(f"the script is {total} words, keep it to {DECK_WORDS_MAX} or fewer so the Reel stays under its cap")
    return errors


def _content(text: str) -> list[str]:
    return [t for t in _tokens(text) if t not in STOPWORDS]


def sentence_problems(lines: list[str]) -> list[str]:
    """film_preflight's one_fact_per_sentence, before a take is paid (December 31st, 2026: PRODUCER_KIT
    told producers to keep lines to 18 words, the lint said nothing, and the preflight docked the plan
    after the voice was locked). The same test, from film_preflight itself: a sentence over
    FACT_WORDS_MAX words or with more than two number runs fails."""
    import film_preflight as fp
    errs = []
    for i, line in enumerate(lines, 1):
        for sent in fp.sentences(str(line or "")):
            n, w = len(fp.number_runs(sent)), len(sent.split())
            if n > 2 or w > fp.FACT_WORDS_MAX:
                errs.append(f"one_fact_per_sentence: line {i} {sent!r} has {n} numbers and {w} words; split it, at most "
                            f"two numbers (a count and its window) and {fp.FACT_WORDS_MAX} words a sentence")
    return errs


def film_problems(narration: dict, timed_words: list[dict] | None = None, lead_s: float = 0.0) -> list[str]:
    """A velocity film's script (December 10th, 2026: the first three plans scored 37, 51 and 55,
    and the voice script was the main gap). narration.json names the hook's who and its stake in
    hook_who and hook_stake, both said in the first 3 seconds (H3), and the script stays inside
    FILM_WORDS_MAX words so the film fits 35 seconds (L3). With the locked word times the window is
    the words that start by 3.0 seconds after the lead; without them, the first HOOK_WORDS words."""
    lines = [str(x or "") for x in narration.get("lines") or []]
    errs = []
    total = sum(words(l) for l in lines)
    if total > FILM_WORDS_MAX:
        errs.append(f"L3: the script is {total} words; a velocity film keeps it to {FILM_WORDS_MAX} or fewer "
                    "(35 seconds at 160 to 185 a minute). Cut a line, never speed up")
    if timed_words:
        window = [str(w.get("w") or w.get("norm") or "") for w in timed_words
                  if float(w.get("start_s", 99)) <= lead_s + HOOK_SECONDS]
        where = f"the words said by {HOOK_SECONDS:.0f} seconds"
    else:
        window = _tokens(" ".join(lines))[:HOOK_WORDS]
        where = f"the first {HOOK_WORDS} words (about {HOOK_SECONDS:.0f} seconds)"
    heard = set(_tokens(" ".join(window)))
    for field, what in (("hook_who", "who the story is about (a person, a town, a group, a company)"),
                        ("hook_stake", "the stake (a number, money, a consequence for Alaskans)")):
        val = str(narration.get(field) or "").strip()
        if not val:
            errs.append(f"H3: narration.json has no {field}; name {what}, in the words the voice says")
            continue
        missing = [t for t in _content(val) if t not in heard]
        if missing or not _content(val):
            errs.append(f"H3: {field} \"{val}\" is not in {where} (missing {missing or [val]}); "
                        "move it into the hook")
    return errs


def opener_problems(lines: list[str]) -> list[str]:
    """Number first (owner, December 6th, 2026): the first spoken line opens with a hard number
    from the story, in its first six words, the rule scripts/caption_gate.py holds every caption
    to. Numbers are written as they are said, so "Seventy seven thousand" counts. A question
    never opens a Reel."""
    first = next((l for l in lines if l.strip()), "")
    if not first:
        return []
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import caption_gate
    if caption_gate.question_opener(first):
        return ["slide 1: the first spoken line is a question. Open with a hard number from the story"]
    if not caption_gate.number_first(first):
        return [f"the first spoken line has no hard number in its first {caption_gate.HOOK_WORDS} words "
                f"(it opens \"{' '.join(caption_gate.opening_words(first))}\"). Open with a dollar amount, "
                "count, percent, date or measurement from the story, said the way a person says it"]
    return []


def repair(line: str) -> str:
    """Mechanical fixes for a derived line. Authored lines are never repaired, only refused."""
    s = re.sub(r"\s*[—–]\s*|\s+-\s+|\s*--\s*", ", ", line)
    s = re.sub(r"\s*[:;]\s+(?=[A-Z0-9\"$])", ". ", s)
    s = re.sub(r"\s*[:;]\s*", ", ", s)
    s = re.sub(r"\bpatterns?\b", "trend", s, flags=re.I)
    s = FOLLOW.sub("", s)
    s = re.sub(r"\s+,", ",", s)
    s = re.sub(r",\s*([.!?])", r"\1", s)
    return re.sub(r"\s{2,}", " ", s).strip(" ,")


def sentences(text: str) -> list[str]:
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"$])", text or "") if x.strip()]


def derive(copy: dict, n: int) -> list[str]:
    """A script from the slides themselves: every headline, then each body's first sentence while
    the deck stays inside the budget. Used only when the routine wrote no narration.json."""
    slides = (copy or {}).get("slides") or []
    heads, firsts = [], []
    for i in range(n):
        s = slides[i] if i < len(slides) else {}
        h = repair(str(s.get("headline") or "").strip())
        if h and h[-1] not in ".!?\"":
            h += "."
        heads.append(h)
        b = sentences(str(s.get("body") or ""))
        firsts.append(repair(b[0]) if b else "")
    lines = list(heads)
    budget = DECK_WORDS_MAX - sum(words(h) for h in heads)
    for i, f in enumerate(firsts):
        if f and words(lines[i]) + words(f) <= WORDS_PER_LINE_MAX and words(f) <= budget:
            lines[i] = (lines[i] + " " + f).strip()
            budget -= words(f)
    return lines


def load(copy_path: Path | None, copy: dict | None, n: int) -> dict:
    """The narration plan for a Reel: {"lines", "pronunciations", "voice", "source"}."""
    authored = copy_path.parent / "narration.json" if copy_path else None
    if authored and authored.is_file():
        plan = json.loads(authored.read_text())
        lines = [str(x or "") for x in plan.get("lines") or []]
        if len(lines) != n:
            raise SystemExit(f"reel_voice: {authored} has {len(lines)} lines for {n} slides. Write one "
                             "line per slide, \"\" for a slide with no voice.")
        problems = lint(lines) + opener_problems(lines)
        if problems:
            raise SystemExit("reel_voice: rewrite " + str(authored) + "\n  " + "\n  ".join(problems))
        return {"lines": lines, "pronunciations": plan.get("pronunciations") or {},
                "voice": plan.get("voice") or VOICE, "source": str(authored)}
    lines = derive(copy, n) if copy else []
    if not any(l.strip() for l in lines):
        return {"lines": [""] * n, "pronunciations": {}, "voice": VOICE, "source": "none"}
    problems = [p for p in lint(lines) if "words" not in p]
    if problems:
        raise SystemExit("reel_voice: the derived script still breaks a rule\n  " + "\n  ".join(problems))
    for note in opener_problems(lines):
        # A derived script is the slides' own words, already released, so it is never refused
        # here. The routine writes narration.json, where the rule binds.
        print("reel_voice: derived script, " + note + ". Write narration.json.", file=sys.stderr)
    return {"lines": lines, "pronunciations": {}, "voice": VOICE, "source": "derived from copy.json"}


def guide_for(line: str, extra: dict) -> dict:
    table = {**PRONOUNCE, **(extra or {})}
    return {k: v for k, v in table.items()
            if re.search(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", line)}


def prompt_for(line: str, extra: dict) -> str:
    guide = guide_for(line, extra)
    parts = ['Read ONLY the transcript below aloud as speech. The lines above "Transcript:" '
             "are direction, never speak them.", PROFILE]
    if guide:
        parts.append("Pronunciation: " + ", ".join(f'say "{k}" as "{v}"' for k, v in guide.items()) + ".")
    parts += ["", "Transcript:", line.strip()]
    return "\n".join(parts)


def key() -> str | None:
    return os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")


def _sse(response):
    data = []
    with io.TextIOWrapper(response, encoding="utf-8-sig", newline=None) as stream:
        for raw in stream:
            line = raw.rstrip("\n")
            if not line:
                if data:
                    yield "\n".join(data)
                data = []
            elif line.startswith("data:"):
                data.append(line[5:].lstrip())
    if data:
        yield "\n".join(data)


def _audio_parts(chunk: dict, audio: bytearray) -> bool:
    """Append a response chunk's PCM to audio; True once the candidate finished."""
    if "error" in chunk or (chunk.get("promptFeedback") or {}).get("blockReason"):
        raise RuntimeError("TTS refused the request")
    done = False
    for cand in chunk.get("candidates") or []:
        reason = cand.get("finishReason")
        if reason not in (None, "", "FINISH_REASON_UNSPECIFIED", "STOP"):
            raise RuntimeError("TTS did not finish")
        for part in (cand.get("content") or {}).get("parts") or []:
            inline = part.get("inlineData") or {}
            mime = str(inline.get("mimeType", "")).lower()
            if not mime.startswith("audio/"):
                continue
            if "rate=" in mime and "rate=24000" not in mime:
                raise RuntimeError("unexpected TTS sample rate")
            audio.extend(base64.b64decode(inline.get("data") or "", validate=True))
        done = done or reason == "STOP"
    return done


def synth_once(prompt: str, model: str, voice: str) -> bytes:
    streaming = model.startswith("gemini-3")
    method = "streamGenerateContent?alt=sse" if streaming else "generateContent"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:{method}"
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    paid_outputs.refuse_request(url, body)  # no video model and no VIDEO output, ever
    paid_outputs.may_spend(model)           # and nothing paid may be left unkept
    headers = {"Content-Type": "application/json", "x-goog-api-key": key() or ""}
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers=headers)
    audio = bytearray()
    with urllib.request.urlopen(req, timeout=180, context=CTX) as r:
        if streaming:
            finished = False
            for payload in _sse(r):
                if payload.strip() == "[DONE]":
                    continue
                finished = _audio_parts(json.loads(payload), audio) or finished
            if not finished:
                raise RuntimeError("TTS stream ended early")
        else:
            _audio_parts(json.loads(r.read().decode()), audio)
    if not audio or len(audio) % 2:
        raise RuntimeError("TTS returned no audio")
    paid_outputs.paid(model)                # paid audio is in hand: take() keeps it next
    return bytes(audio)


def write_wav(path: Path, pcm: bytes) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm)


def seconds_of(pcm: bytes) -> float:
    return len(pcm) / 2 / RATE


def trim_silence(pcm: bytes, floor: int = 260) -> bytes:
    """Drop leading and trailing near-silence so a line starts and ends where its words do."""
    import array
    a = array.array("h")
    a.frombytes(pcm)
    win = RATE // 100
    loud = [i for i in range(0, len(a), win) if max((abs(x) for x in a[i:i + win]), default=0) > floor]
    if not loud:
        return pcm
    start = max(loud[0] - 2 * win, 0)
    end = min(loud[-1] + 6 * win, len(a))
    return a[start:end].tobytes()


_ASR = []


def heard(wav: Path) -> str | None:
    """What a listener hears in a take, or None when faster-whisper is not installed."""
    try:
        if not _ASR:
            from faster_whisper import WhisperModel
            _ASR.append(WhisperModel("base", device="cpu", compute_type="int8"))
        segs, _ = _ASR[0].transcribe(str(wav), language="en", vad_filter=False)
        return " ".join(x.text.strip() for x in segs).strip()
    except Exception:
        return None


_ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
         "fifteen sixteen seventeen eighteen nineteen").split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _say(n: int) -> str:
    """A number the way a narrator says it, without "and" (120 -> one hundred twenty). The script
    spells numbers out so the voice reads them right, and whisper writes them back as digits, so
    the transcript check compares both in words (run 2026-12-22: three correct takes of "sixty to
    one hundred twenty meters" were refused at 67 percent and paid for again)."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("" if n % 10 == 0 else " " + _ONES[n % 10])
    if n < 1000:
        return _ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + _say(n % 100))
    if n < 1_000_000:
        return _say(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + _say(n % 1000))
    return str(n)


def _tokens(text: str) -> list[str]:
    t = text.lower().replace("%", " percent").replace("$", " ")
    t = re.sub(r"(?<=\d),(?=\d)", "", t)
    t = re.sub(r"(\d+)(st|nd|rd|th)\b", r"\1", t)
    t = re.sub(r"\d+", lambda m: _say(int(m.group())) if len(m.group()) < 7 else m.group(), t)
    return re.findall(r"[a-z0-9']+", t)


def match(script: str, got: str) -> float:
    """Share of the script's words the transcript contains, in order-free counting."""
    want, have = _tokens(script), _tokens(got)
    pool = {}
    for w in have:
        pool[w] = pool.get(w, 0) + 1
    hit = 0
    for w in want:
        if pool.get(w):
            pool[w] -= 1
            hit += 1
    return hit / max(len(want), 1)


ASR_MIN = 0.7


def carried_take(digest: str, line: str, wav: Path, meta: Path, carried: Path = CARRIED):
    """A take an earlier run paid for, kept and never published (paid_outputs.py start brings
    them back), used before anything new is paid for. Same text, voice and guide give the same
    digest. It passes the same speed and transcript checks as a new take, or is not used."""
    if not carried.is_dir():
        return None
    n = max(words(line), 1)
    for old in sorted(carried.rglob(f"{digest}-try*.wav"), reverse=True):
        try:
            with wave.open(str(old), "rb") as w:
                if w.getframerate() != RATE or w.getsampwidth() != 2 or w.getnchannels() != 1:
                    continue
                pcm = w.readframes(w.getnframes())
        except (OSError, wave.Error, EOFError):
            continue
        secs = seconds_of(pcm)
        if secs < MIN_SECONDS or not (WPS_MIN <= n / secs <= WPS_MAX):
            continue
        model = "carried"
        for led in old.parents:
            if (led / "paid_ledger.jsonl").is_file():
                for row in (led / "paid_ledger.jsonl").read_text().splitlines():
                    try:
                        entry = json.loads(row)
                    except ValueError:
                        continue
                    if str(entry.get("file", "")).endswith(old.name):
                        model = entry.get("model") or model
                break
        write_wav(wav, pcm)
        got = heard(wav)
        score = round(match(line, got), 2) if got is not None else None
        if score is not None and score < ASR_MIN:
            wav.unlink(missing_ok=True)
            continue
        meta.write_text(json.dumps({"seconds": round(secs, 3), "model": model, "line": line,
                                    "heard": got, "heard_match": score, "carried_from": str(old)}))
        return wav, round(secs, 3), model
    return None


BUDGET_TAG = "untagged"      # voice_all sets the post this run is voicing (its narration folder)


def budget_path() -> Path:
    return REPO / "out" / "paid" / "voice_budget.json"


def spent(tag: str | None = None) -> tuple[int, int]:
    """(takes paid for this post, takes paid in this run) from out/paid/voice_budget.json."""
    try:
        data = json.loads(budget_path().read_text())
    except (OSError, ValueError):
        data = {}
    run = data.get(paid_outputs.run_id(), {})
    return int(run.get(tag or BUDGET_TAG, 0)), int(sum(run.values()))


def charge(tag: str | None = None) -> None:
    p = budget_path()
    try:
        data = json.loads(p.read_text())
    except (OSError, ValueError):
        data = {}
    run = data.setdefault(paid_outputs.run_id(), {})
    run[tag or BUDGET_TAG] = int(run.get(tag or BUDGET_TAG, 0)) + 1
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=1))


def budget_problem(tag: str | None = None) -> str | None:
    post, run = spent(tag)
    if post >= TAKES_PER_POST:
        return (f"the Gemini budget for {tag or BUDGET_TAG} is spent ({post} paid takes, cap {TAKES_PER_POST}); "
                "reuse the cached takes, change only the lines that must change")
    if run >= TAKES_PER_RUN:
        return f"the run's Gemini budget is spent ({run} paid takes, cap {TAKES_PER_RUN})"
    return None


def take(line: str, extra: dict, voice: str, cache: Path = CACHE) -> tuple[Path, float, str]:
    """A checked take of one line as a 24 kHz wav: (path, seconds, model)."""
    prompt = prompt_for(line, extra)
    digest = hashlib.sha256(f"{voice}\n{prompt}".encode()).hexdigest()[:20]
    cache.mkdir(parents=True, exist_ok=True)
    wav = cache / f"{digest}.wav"
    meta = cache / f"{digest}.json"
    if wav.is_file() and meta.is_file():
        m = json.loads(meta.read_text())
        return wav, m["seconds"], m["model"]
    reused = carried_take(digest, line, wav, meta)
    if reused:
        return reused
    if not key():
        raise VoiceUnavailable("no GEMINI_API_KEY or GOOGLE_API_KEY in this environment")
    n = max(words(line), 1)
    last = ""
    tries = 0
    for model in MODELS:
        for wait in (0, 6):
            if tries >= MAX_ATTEMPTS:
                raise VoiceUnavailable(f"Gemini TTS failed after {tries} paid tries ({last})")
            if wait:
                time.sleep(wait)
            tries += 1
            over = budget_problem()
            if over:
                raise BudgetSpent(over)
            charge()
            try:
                raw = synth_once(prompt, model, voice)
            except (paid_outputs.Refused, paid_outputs.NotSaved) as e:
                raise VoiceUnavailable(f"paid_outputs stopped the call: {e}") from None
            except urllib.error.HTTPError as e:
                last = f"HTTP {e.code} from {model}"
                if e.code in (402, 403):     # billing, quota or key: no retry on any model
                    raise VoiceUnavailable(f"{last}, no retry") from None
                if e.code in (429, 500, 502, 503, 504):
                    continue
                break                        # 400 or 404 will not change on a retry: next model
            except Exception as e:           # never print bodies, URLs or headers
                last = f"{type(e).__name__} from {model}"
                continue
            # Paid audio is in hand. Write it and keep it before any check or the next paid call,
            # so a take that fails a check is still saved (owner, December 8th, 2026).
            pcm = trim_silence(raw)
            attempt = cache / f"{digest}-try{tries}.wav"
            write_wav(attempt, pcm)
            try:
                paid_outputs.keep(attempt, "voice", model)
            except paid_outputs.NotSaved as e:
                raise VoiceUnavailable(f"a paid take could not be saved, no further call: {e}") from None
            secs = seconds_of(pcm)
            if secs < MIN_SECONDS or not (WPS_MIN <= n / secs <= WPS_MAX):
                last = f"{model} read {n} words in {secs:.1f}s"
                attempt.unlink(missing_ok=True)
                continue
            attempt.replace(wav)
            got = heard(wav)
            score = round(match(line, got), 2) if got is not None else None
            if score is not None and score < ASR_MIN:
                last = f"{model} take heard as {score:.0%} of the words"
                wav.unlink(missing_ok=True)
                continue
            meta.write_text(json.dumps({"seconds": round(secs, 3), "model": model, "line": line,
                                        "heard": got, "heard_match": score}))
            return wav, round(secs, 3), model
    raise VoiceUnavailable(f"Gemini TTS failed on every model ({last})")


def voice_all(plan: dict, cache: Path = CACHE) -> list[dict]:
    """One entry per slide: {"line", "path", "seconds", "model"}; path None for a silent slide."""
    global BUDGET_TAG
    src = str(plan.get("source") or "")
    BUDGET_TAG = Path(src).parent.name if src else BUDGET_TAG
    out = []
    for line in plan["lines"]:
        if not line.strip():
            out.append({"line": "", "path": None, "seconds": 0.0, "model": ""})
            continue
        path, secs, model = take(line, plan.get("pronunciations") or {}, plan.get("voice") or VOICE, cache)
        m = json.loads(Path(path).with_suffix(".json").read_text())
        out.append({"line": line, "path": str(path), "seconds": secs, "model": model,
                    "heard": m.get("heard"), "heard_match": m.get("heard_match")})
    return out


def selftest() -> int:
    results = []
    bad = ["Kenai LNG — the berth is booked.", "Here is the plan: wait.", "A clear pattern emerges.",
           "It's not a pipeline, it's a promise.", "Follow for a new Alaska AI story every day."]
    errs = lint(bad)
    results.append((len(errs) == 5, f"lint catches a dash, a colon, 'pattern', not X its Y and a follow line ({len(errs)} of 5)"))
    clean = ["Chugach booked room for gas it hasn't bought yet.", "", "Bills could rise about 18 percent by 2028."]
    results.append((lint(clean) == [], "a clean script passes lint"))
    results.append((opener_problems(clean) != [] and opener_problems(["Seventy seven thousand trips need approval."]) == []
                    and opener_problems(["How does the state decide?"]) != [],
                    "the first spoken line opens with a hard number, said or written, never a question"))
    film = {"lines": ["Ninety thousand tons of salmon came aboard in Dillingham.", "A crew once counted it by hand."],
            "hook_who": "salmon", "hook_stake": "ninety thousand tons"}
    results.append((film_problems(film) == [], "a film hook with its who and stake in the first 9 words passes"))
    late = dict(film, hook_who="crew")
    results.append((any("hook_who" in e for e in film_problems(late)), "a who said after 3 seconds is refused (H3)"))
    results.append((any("hook_stake" in e for e in film_problems(dict(film, hook_stake=""))),
                    "a film with no named stake is refused"))
    results.append((sentence_problems(film["lines"]) == [], "a film script of short one-fact sentences passes the sentence test"))
    wordy = ["Ninety thousand tons of salmon came aboard in Dillingham this summer and every one of them was counted by a crew by hand."]
    numbers = ["In 2025 Dillingham landed 90 thousand tons, up 12 percent on 2024."]
    results.append((any("23 words" in e for e in sentence_problems(wordy)) and any("numbers" in e and "line 1" in e for e in sentence_problems(numbers))
                    and sentence_problems(numbers)[0].split(" has ")[1].startswith(("3", "4")),
                    "a sentence over 18 words, and one with more than two numbers, fail the same test the preflight runs"))
    long_ = dict(film, lines=film["lines"] + ["word " * 30] * 3)
    results.append((any("L3" in e for e in film_problems(long_)), "a film script over 95 words is refused"))
    tw = [{"w": w, "norm": w.lower(), "start_s": 0.15 + 0.4 * i} for i, w in enumerate(
        "Ninety thousand tons of salmon came aboard in Dillingham A crew".split())]
    results.append((film_problems(film, tw, 0.15) == [] and film_problems(dict(film, hook_who="Dillingham"), tw, 0.15) != [],
                    "with word times the window is the words that start by 3.0 seconds"))
    fixed = [repair(x) for x in bad[:3]]
    results.append((lint(fixed) == [], f"repair clears the mechanical breaks ({fixed})"))
    copy = {"slides": [{"headline": "$54 million a year for LNG terminal space. No LNG bought yet.", "body": ""},
                       {"headline": "A gas field, traded for gas", "body": "Chugach gets about 21 Bcf of payment gas. More follows."},
                       {"headline": "18% to 22%", "body": "Chugach's estimate of how much bills could rise: about $25 a month."}]}
    lines = derive(copy, 3)
    results.append((lint(lines) == [] and lines[1].endswith("payment gas.") and "," in lines[2],
                    f"derive builds a clean script from the slides ({lines})"))
    p = prompt_for("Chugach and the Mat-Su sit near Kenai and Utqiagvik.", {"Hilcorp": "HILL-corp"})
    results.append(('"Mat-Su" as "MAT-soo"' in p and '"Kenai"' in p and '"Utqiagvik"' in p
                    and "Hilcorp" not in p.split("Transcript:")[0].split("Pronunciation")[0],
                    "the pronunciation guide carries only the names in the line"))
    results.append((p.rstrip().endswith("Utqiagvik."), "the transcript is the last thing in the prompt"))
    import array
    pcm = array.array("h", [0] * 2400 + [4000, -4000] * 6000 + [0] * 4800).tobytes()
    t = trim_silence(pcm)
    results.append((0.45 < seconds_of(t) < 0.9, f"silence is trimmed from both ends ({seconds_of(t):.2f}s left)"))
    saved = {k: os.environ.pop(k) for k in ("GEMINI_API_KEY", "GOOGLE_API_KEY") if k in os.environ}
    try:
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            try:
                voice_all({"lines": ["A line."], "voice": VOICE}, Path(d))
                results.append((False, "no key raises VoiceUnavailable"))
            except VoiceUnavailable:
                results.append((True, "no key raises VoiceUnavailable, so no silent Reel renders and the photos post instead"))
    finally:
        os.environ.update(saved)
    results.append((match("Chugach booked 18% of the room on June 30th, 2031.",
                          "Chugach booked 18 percent of the room on June 30, 2031") == 1.0
                    and match("Six holes near Bethel.", "Sick soles near") < ASR_MIN,
                    "the transcript check reads numbers and dates fairly and catches a dropped read"))
    results.append((match("Drones can fly sixty to one hundred twenty meters over the ice.",
                          "Drones can fly 60 to 120 meters over the ice.") == 1.0,
                    "a number the script spells out matches the digits whisper writes back"))
    # Paid takes are kept before their checks, tries are capped, and 403 stops at once. The network
    # is stubbed, so paid() never runs and keep() pushes nothing.
    import tempfile
    real_synth, real_key = globals()["synth_once"], os.environ.get("GEMINI_API_KEY")
    calls = []
    os.environ["GEMINI_API_KEY"] = "stub"
    # The stubbed takes charge a throwaway budget, never the run's (run 2026-12-22: each selftest
    # added four phantom takes to out/paid/voice_budget.json against the 60 a run cap).
    real_budget_path, stub_budget = globals()["budget_path"], tempfile.TemporaryDirectory()
    globals()["budget_path"] = lambda: Path(stub_budget.name) / "voice_budget.json"
    try:
        def short_take(prompt, model, voice):
            calls.append(model)
            return array.array("h", [3000, -3000] * 600).tobytes()   # 0.05 s, fails the speed check
        globals()["synth_once"] = short_take
        with tempfile.TemporaryDirectory() as d:
            try:
                take("Six words read far too fast.", {}, VOICE, Path(d))
                results.append((False, "a line stops after MAX_ATTEMPTS paid tries"))
            except VoiceUnavailable:
                results.append((len(calls) == MAX_ATTEMPTS, f"a line stops after {MAX_ATTEMPTS} paid tries ({len(calls)})"))
        calls.clear()
        def billing(prompt, model, voice):
            calls.append(model)
            raise urllib.error.HTTPError("u", 403, "Forbidden", None, None)
        globals()["synth_once"] = billing
        with tempfile.TemporaryDirectory() as d:
            try:
                take("A line.", {}, VOICE, Path(d))
                results.append((False, "403 stops the voice with no retry"))
            except VoiceUnavailable:
                results.append((calls == [MODELS[0]], f"403 stops the voice with no retry ({len(calls)} call)"))
    finally:
        globals()["synth_once"] = real_synth
        globals()["budget_path"] = real_budget_path
        stub_budget.cleanup()
        if real_key is None:
            os.environ.pop("GEMINI_API_KEY", None)
        else:
            os.environ["GEMINI_API_KEY"] = real_key
    with tempfile.TemporaryDirectory() as d:
        line = "Seven words read at an ordinary pace."
        digest = hashlib.sha256(f"{VOICE}\n{prompt_for(line, {})}".encode()).hexdigest()[:20]
        old = Path(d) / "carried" / "paid-assets" / "carousels-x" / ".tmp" / "reel-voice" / f"{digest}-try1.wav"
        old.parent.mkdir(parents=True)
        write_wav(old, array.array("h", [2000, -2000] * (RATE * 2)).tobytes())   # 4 s of tone
        (old.parents[2] / "paid_ledger.jsonl").write_text(json.dumps(
            {"file": f".tmp/reel-voice/{old.name}", "model": "gemini-3.1-flash-tts-preview"}) + "\n")
        wav, meta = Path(d) / "t.wav", Path(d) / "t.json"
        saved_asr = list(_ASR)
        _ASR[:] = [type("Deaf", (), {"transcribe": lambda self, *a, **k: (_ for _ in ()).throw(RuntimeError())})()]
        try:
            got = carried_take(digest, line, wav, meta, Path(d) / "carried")
        finally:
            _ASR[:] = saved_asr
        results.append((bool(got) and got[2] == "gemini-3.1-flash-tts-preview" and wav.is_file(),
                        "a take an earlier run paid for and never published is reused before paying again"))
    try:
        paid_outputs.refuse_request("https://generativelanguage.googleapis.com/v1beta/models/x:generateContent",
                                    {"generationConfig": {"responseModalities": ["VIDEO"]}})
        results.append((False, "a VIDEO response modality is refused before any request"))
    except paid_outputs.Refused:
        results.append((True, "a VIDEO response modality is refused before any request"))
    # THE GEMINI BUDGET: paid takes are counted per post and per run and refused past the caps.
    global budget_path
    real_budget = budget_path
    # Pin the run id: with no RUN_ID file (a CI checkout) run_id() mints one per second, so the
    # 18 charges could straddle a second and land under two runs, failing the cap test by timing.
    saved_rid = os.environ.get("PAID_RUN_ID")
    os.environ["PAID_RUN_ID"] = "selftest-budget"
    with tempfile.TemporaryDirectory() as bd:
        budget_path = lambda: Path(bd) / "voice_budget.json"
        try:
            ok0 = budget_problem("2026-12-11-velocity-1") is None
            for _ in range(TAKES_PER_POST):
                charge("2026-12-11-velocity-1")
            post_full = budget_problem("2026-12-11-velocity-1")
            other_ok = budget_problem("2026-12-11-velocity-2") is None
            for _ in range(TAKES_PER_RUN):
                charge("2026-12-11-velocity-3")
            run_full = budget_problem("2026-12-11-velocity-2")
            results.append((ok0 and bool(post_full) and "cached" in post_full and other_ok and bool(run_full),
                            f"Gemini takes are capped at {TAKES_PER_POST} a post and {TAKES_PER_RUN} a run"))
        finally:
            budget_path = real_budget
            if saved_rid is None:
                os.environ.pop("PAID_RUN_ID", None)
            else:
                os.environ["PAID_RUN_ID"] = saved_rid
    for ok, line in results:
        print(f"  {'ok' if ok else 'FAIL'}   {line}")
    good = all(ok for ok, _ in results)
    print("reel_voice selftest: " + ("clean" if good else "FAILED"))
    return 0 if good else 1


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lint", type=Path, help="check a narration.json against the writing rules")
    ap.add_argument("--film", action="store_true",
                    help="with --lint, a velocity film: hook_who and hook_stake in the first 3 seconds, 95 words at most")
    ap.add_argument("--derive", type=Path, help="print the script deck_reel.py would derive from a copy.json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.lint:
        nar = json.loads(a.lint.read_text())
        lines = nar.get("lines") or []
        problems = lint([str(x or "") for x in lines]) + opener_problems([str(x or "") for x in lines])
        if a.film:
            problems += film_problems(nar) + sentence_problems([str(x or "") for x in lines])
        print("\n".join(problems) if problems else f"clean, {sum(words(l) for l in lines)} words")
        return 1 if problems else 0
    if a.derive:
        copy = json.loads(a.derive.read_text())
        print(json.dumps({"lines": derive(copy, len(copy.get("slides") or []))}, indent=1))
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
