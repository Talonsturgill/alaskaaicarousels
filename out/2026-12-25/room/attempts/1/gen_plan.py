import json
T = json.load(open('voice_timing.json'))
W = T['words']
def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w['line'] == line and w['norm'] == word.lower().replace('-', ''):
            n += 1
            if n == occ:
                return round(w['start_s'], 2)
    for w in W:
        if w['line'] == line and w['w'].lower().strip('.,') == word.lower():
            return round(w['start_s'], 2)
    raise SystemExit(f'no word {word} in line {line}')
L = T['lines']
def snd(what, t, why, kind):
    return {"type": "sfx", "what": what, "at_s": t, "why": why, "kind": kind, "gain_db": -26}
def lab(i, words, text, t):
    if t is None:
        return {"id": i, "carries_words": words, "text_on_screen": text}
    return {"id": i, "carries_words": words, "text_on_screen": text, "at_s": t}
def shot(sid, li, start, end, purpose, sees, adds, who, verb, pw, angle, move, motiv, framing, carry, trans, sound, cap, chars=None, props=None, hold=None, occ=1):
    s = {"shot_id": sid, "start_s": start, "duration_s": round(end - start, 2), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": wt(li, pw, occ), "peak_word": pw},
         "characters": chars or [], "props_and_labels": props or [],
         "camera": {"angle": angle, "move": move, "motivated_by": motiv, "easing": "ease in out"},
         "framing": framing, "carry_into_next_cut": carry, "transition": trans,
         "sound": sound or [], "caption_chunk": cap}
    if hold: s["hold"] = hold
    return s
END = 31.5  # deck_reel keeps 1 s after the last scene and 0.3 s after the last take
# heard onsets in the locked voice (faster-whisper); action peaks key to these, all within 0.45 s of voice_timing
RT = {'permafrost': 0.88, 'rose': 2.45, 'radians1': 3.84, 'thaw': 4.96, 'fell': 5.8, 'refreeze': 6.5, 'two': 8.6, 'scientists': 9.24,
      'fifteen': 11.55, 'months': 12.1, 'attribute': 14.4, 'radians3': 16.1, 'shifts': 17.5, 'changes': 20.16, 'dominate': 21.74,
      'signals': 22.68, 'continuous': 25.96, 'September': 28.38}
C = [0.0, 1.4, 6.4, 7.75, 11.4, 13.95, 17.2, 18.6, 24.6, 27.85, END]
authors = lambda words, verb, t, obj, obs: {"cast_id": "authors", "acts_on_words": words, "verb": verb, "peak_s": t,
    "objective": obj, "obstacle": obs, "entrance": "E1"}
def pk(s, t):
    s["action"]["peak_s"] = t
    return s
def bands(li):
    # band labels stay on screen through the ground shots; they carry words of line 1 or 4
    words = {0: ("thaw", "permafrost"), 3: ("ground", "ground itself"), 4: ("near Fairbanks", "near Fairbanks")}[li]
    if li == 3:  # the payoff shot draws the band names only, so the swelled waves stay 30 px clear of every label
        return [{"id": "active", "carries_words": words[0], "text_on_screen": "ACTIVE LAYER"},
                {"id": "perma", "carries_words": words[1], "text_on_screen": "PERMAFROST"}]
    return [{"id": "active", "carries_words": words[0], "text_on_screen": "ACTIVE LAYER thaws and refreezes yearly"},
            {"id": "perma", "carries_words": words[1], "text_on_screen": "PERMAFROST stays frozen"}]
shots = {
 0: [pk(shot("s1a", 0, C[0], C[1], "open on the finished hook: the ground near Fairbanks with the 0.12 swing drawn on it",
     "Frame 0 is a cross section of the ground near Fairbanks under snow: spruce and tussocks on top, the ACTIVE LAYER and PERMAFROST bands labelled, gold seismic noise rolling through both, and a gold phase curve riding above the ground marked PERMAFROST SEISMIC PHASE over a large +0.12 RAD, THAW up and REFREEZE down. On permafrost a glint sweeps the ice lenses in the PERMAFROST band and they stay lit.",
     "The whole finding in one picture before it is said: which layer thaws, which stays frozen, and which way the phase moves in each season",
     "the permafrost band", "glints with ice", "permafrost",
     "wide", "locked off, no move", "the hook frame must read whole from frame 0", "wide", "the gold curve and the active layer carry into the close",
     "cut", [], "Fairbanks area permafrost",
     props=[{"id": "place", "carries_words": "Fairbanks-area", "text_on_screen": "NEAR FAIRBANKS"},
            {"id": "phase", "carries_words": "zero point one two radians", "text_on_screen": "+0.12 RAD"},
            {"id": "phlab", "carries_words": "permafrost seismic phase", "text_on_screen": "PERMAFROST SEISMIC PHASE"},
            {"id": "thawlab", "carries_words": "thaw", "text_on_screen": "THAW"},
            {"id": "refrlab", "carries_words": "refreeze", "text_on_screen": "REFREEZE"},
            ] + bands(0)), RT['permafrost']),
     pk(shot("s1b", 0, C[1], C[2], "show the reading climbing in the thaw to its exact size and falling back",
     "Closer on the curve: on rose a gold dot climbs it while the snow stops, the thaw front sinks brown through the active layer and pools open; the dot holds at the top as +0.12 RAD pulses on radians, and on fell it drops back to the baseline as ice starts growing back up through the soil.",
     "The season is on screen with the number: the reading sits high while the active layer is thawed and comes down as it refreezes",
     "the gold phase dot", "climbs the curve", "rose",
     "close", "locked off, no move", "the climb is the news", "close", "the dot rides on into the falling side",
     "cut", [snd("tick as the 0.12 label pulses", RT['radians1'], "the exact number locks", "tick")],
     "phase rose 0.12 radians in the thaw",
     props=[lab("phase", "zero point one two radians", "+0.12 RAD", RT['radians1']), {"id": "phlab", "carries_words": "permafrost seismic phase", "text_on_screen": "PERMAFROST SEISMIC PHASE"},
            lab("thawlab", "thaw", "THAW", RT['thaw']), {"id": "refrlab", "carries_words": "refreeze", "text_on_screen": "REFREEZE"},
            {"id": "noise", "carries_words": "seismic", "text_on_screen": "SEISMIC NOISE", "at_s": 1.5}] + bands(0)), RT['rose']),
     pk(shot("s1c", 0, C[2], C[3], "complete the cycle so the swing reads as seasonal",
     "Close in the active layer under the resting gold dot: ice crystals keep growing back up through the brown wet soil and close it on refreeze, the pools close and snow starts falling again, REFREEZE marked above.",
     "The ground freezes back and the reading rests where it began",
     "the ice in the active layer", "grows back up through the soil", "refreeze",
     "medium", "locked off, no move", "the fall completes the season", "medium", "the refrozen ground hands off to the page",
     "cut", [], "fell back in the refreeze",
     props=[{"id": "refrlab", "carries_words": "refreeze", "text_on_screen": "REFREEZE"}, {"id": "noise", "carries_words": "seismic", "text_on_screen": "SEISMIC NOISE"}] + bands(0)), RT['refreeze'])],
 1: [pk(shot("s2a", 1, C[3], C[4], "introduce the paper by its real title and the two UAF scientists among its authors",
     "The paper's first page lands on a lit desk: JOURNAL OF VIBRATION AND ACOUSTICS, the full real title underlined in gold on paper, Online December 20th, and a row of 11 plain author figures; on two, two of them turn gold and step up, and 2 AT UAF with University of Alaska Fairbanks lands on scientists.",
     "The journal, the online date, the real title and that the two UAF scientists are two of 11 authors",
     "the two UAF author figures", "step up and turn gold", "two",
     "insert", "locked off, no move", "the figures lead the eye to the row", "medium", "the gold figures carry into the record",
     "J cut", [], "Now a paper with two UAF scientists",
     chars=[authors("two", "step up from the author row", RT['two'], "be counted as two of eleven", "nine other names on the page")],
     props=[lab("title", "paper", "A Seismic Deployment in Central Alaska to Investigate Permafrost Habitat Dynamics Using Geometric Phase Sensing", None),
            lab("uaf", "UAF scientists", "11 AUTHORS 2 AT UAF University of Alaska Fairbanks", RT['scientists'])]), RT['two']),
     pk(shot("s2b", 1, C[4], C[5], "make the fifteen months of recording countable in one drawing",
     "A seismogram record of fifteen month cells, labelled MONTH 1 and MONTH 15 from its first frame, already filled past month six; the pen races on and the fifteenth cell fills gold on fifteen, then a bracket and ABOUT 15 MONTHS land on months.",
     "Nonstop recording, one cell a month, the length made visible",
     "the recording pen", "fills the fifteenth month", "fifteen",
     "close", "locked off, no move", "the count is the evidence", "insert", "the gold noise trace carries into the field",
     "cut", [snd("pop as the fifteenth month fills", RT['fifteen'], "the count completes", "pop")],
     "about 15 months of seismic noise",
     props=[{"id": "m15", "carries_words": "fifteen months", "text_on_screen": "MONTH 1 MONTH 15"}, lab("months", "months", "ABOUT 15 MONTHS", RT['months']),
            {"id": "nonstop", "carries_words": "seismic noise", "text_on_screen": "RECORDED NONSTOP"}]), RT['fifteen'])],
 2: [pk(shot("s3a", 2, C[5], C[6], "show the authors attributing 0.06 radians to the noise direction",
     "Out on the tundra at dusk, the two plain author figures, both gold, under 2 AT UAF; gold noise rings roll in across the ground from a glow on the left horizon; the first figure lifts an arm and points at it on attribute, and on radians 0.06 RAD FROM NOISE DIRECTION lands over the glow with a dotted line to the source while the second figure turns its head to the glow and nods.",
     "The 0.06 belongs to where the noise comes from, not to the ground, shown on the land itself",
     "the gold author figure", "pins 0.06 RAD to the incoming noise", "radians",
     "wide", "locked off, no move", "the figure's point leads to the label", "wide", "the gold rings carry into the overhead view",
     "J cut", [snd("hit as 0.06 RAD lands", RT['radians3'], "the attribution lands", "hit")],
     "The authors attribute 0.06 radians",
     chars=[authors("attribute", "points at the incoming noise", RT['attribute'], "credit part of the swing to the noise", "the noise moves with the seasons"),
            authors("radians", "turns its head to the glow and nods", 16.04, "check the 0.06 against where the noise comes from", "the glow sits low on the horizon")],
     props=[{"id": "r06", "carries_words": "zero point zero six radians", "text_on_screen": "0.06 RAD FROM NOISE DIRECTION"}, {"id": "uaf", "carries_words": "authors", "text_on_screen": "2 AT UAF"}]), RT['radians3']),
     pk(shot("s3b", 2, C[6], C[7], "show what a seasonal shift in noise direction means",
     "Seen from above, the same tundra with spruce crowns and ponds around a dashed ring marked THIS GROUND; gold rings spread from a NOISE SOURCE glow at the upper left, and on shifts the glow swings round the ring to the lower right with a white arrow tracing the move.",
     "Direction drawn as a bearing that moves while the ground stays put",
     "the noise source", "swings to a new bearing", "shifts",
     "overhead", "locked off, no move", "the bearing swing is the idea", "medium", "the ground in the ring carries into the cross section",
     "cut", [], "shifts in where the noise comes from",
     props=[{"id": "src", "carries_words": "where the noise comes from", "text_on_screen": "NOISE SOURCE"}, {"id": "ring", "carries_words": "noise", "text_on_screen": "THIS GROUND"}]), RT['shifts'])],
 3: [pk(shot("s4a", 3, C[7], C[8], "answer the hook: the ground itself dominates, held long enough to read",
     "Back in the ground cross section, closer, while the last words about the noise end: on changes the thaw front sinks through the ACTIVE LAYER; on dominate the gold waves swell through both layers; on signals MAINLY THE GROUND lands in a gold box and holds over the ground, then lifts away just before the cut.",
     "The answer drawn on the ground: the layer that thaws is where the signal lives, not the noise source",
     "the seismic waves in the thawed ground", "swell gold through both layers", "dominate",
     "close", "locked off, no move", "the payoff needs a still frame", "medium close", "the gold waves carry into the network line",
     "J cut", [snd("low rumble as the ground waves swell", RT['dominate'], "the ground takes over", "rumble")],
     "changes in the ground itself dominate",
     props=[lab("payoff", "changes in the ground itself", "MAINLY THE GROUND", RT['signals']), {"id": "noise", "carries_words": "signals", "text_on_screen": "SEISMIC NOISE"}] + bands(3),
     hold="payoff hold: MAINLY THE GROUND over the thawed ground from signals until it lifts away at 24.1 s, before the network line, no camera move"), RT['dominate'])],
 4: [pk(shot("s5a", 4, C[8], C[9], "keep listening to the same ground past the paper",
     "Deep in the same cross section the gold waves keep rolling above and below the PERMAFROST label; THE NETWORK KEEPS LISTENING lands, and on continuous the active layer above freezes back with ice crystals.",
     "The record goes on through another refreeze, the same ground still heard",
     "the seismic waves", "keep rolling through the refreezing ground", "continuous",
     "insert", "locked off, no move", "the waves carry the time", "close", "the ground pulls back to the frame 0 view",
     "J cut", [], "set to stay in continuous operation",
     props=[{"id": "net", "carries_words": "network", "text_on_screen": "THE NETWORK KEEPS LISTENING", "at_s": 24.75}] + bands(4)), RT['continuous']),
     pk(shot("s5b", 4, C[9], C[10], "land the date small, then close the loop on the hook frame",
     "The frame 0 view of the ground near Fairbanks returns, frozen under snow; UNTIL SEPTEMBER 2027 lands in a gold chip above the ground on September, lifts away as the voice ends, and the gold phase curve redraws with PERMAFROST SEISMIC PHASE, +0.12 RAD, THAW and REFREEZE.",
     "The date sits over the same ground the film opened on, and the picture becomes frame 0 again",
     "the date chip", "lands above the ground", "September",
     "wide", "locked off, no move", "the date is the last fact and the loop needs the opening view", "wide", "the redrawn curve and cross section match frame 0 for the loop",
     "cut", [snd("chime on the date", RT['September'], "the last fact lands", "chime")],
     "near Fairbanks until September 2027",
     props=[{"id": "date", "carries_words": "September twenty twenty seven", "text_on_screen": "UNTIL SEPTEMBER 2027"},
            {"id": "place", "carries_words": "near Fairbanks", "text_on_screen": "NEAR FAIRBANKS"}] + bands(4)), RT['September'])],
}
accent = {0: 'rose', 1: 'fifteen', 2: 'radians', 3: 'dominate', 4: 'September'}
links = ["THEREFORE", "BUT", "BUT", "AND THEN", "END"]
summ = ["The Fairbanks area permafrost seismic phase rose 0.12 radians in the thaw and fell back in the refreeze.",
        "A paper with two UAF scientists reports that swing from about 15 months of seismic noise.",
        "The authors attribute 0.06 radians to seasonal shifts in where the noise comes from.",
        "They say changes in the ground itself dominate the signals they observed.",
        "The network near Fairbanks is set to stay in continuous operation until September 2027."]
claims = [["C01", "C03"], ["C01", "C02", "C03", "C06"], ["C04"], ["C04"], ["C05"]]
beats = []
for i, l in enumerate(L):
    beats.append({"beat_id": f"b{i+1}", "summary": summ[i], "link_to_next": links[i], "lines": [{
        "line_id": f"l{i+1}", "text": l['text'], "start_s": l['start_s'], "end_s": l['end_s'],
        "accent_word": accent[i], "accent_word_s": wt(i, accent[i]), "claim_ids": claims[i], "shots": shots[i]}]})
narr = json.load(open('../narration.json'))
plan = {"film_id": "2026-12-25-deck-reel", "edition": "2026-12-25", "fps": 30,
  "proposition": "A seismic array near Fairbanks heard its permafrost signal rise 0.12 radians in spring thaw and fall in refreeze, and the authors say changes in the ground dominate it.",
  "payoff_frame": "MAINLY THE GROUND held over the thawed ground cross section while the gold waves swell through it.",
  "hook_question": "Why would permafrost near Fairbanks move a seismic reading 0.12 radians?",
  "hook_answered_at_s": RT['dominate'],
  "voice": {"sha256": T['voice_sha256'], "timing": "voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
  "stake": {"words": "permafrost", "on_screen_s": 0.0, "shot_id": "s1a"},
  "protagonist": {"cast_id": "authors", "named_in_line": "l2", "objective": "read what the ground near Fairbanks does through the seasons", "obstacle": "the noise itself shifts direction with the seasons"},
  "cast": [{"cast_id": "authors", "role": "the two UAF scientists among the paper's authors, drawn as two plain figures, no likeness", "named_in_line": "l2", "named_words": "UAF scientists"}],
  "beats": beats,
  "music": {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
  "ending": {"last_line_id": "l5", "loops_to_frame_0": "The last frame is the frame 0 cross section of the ground near Fairbanks, frozen, with the gold phase curve, PERMAFROST SEISMIC PHASE, +0.12 RAD, THAW and REFREEZE redrawn in the same framing."},
  "length_s": END,
  "key_idea_metaphors": {"candidates": ["a phase curve riding the ground that climbs in thaw and falls in refreeze", "a noise source glowing on the horizon that swings to a new bearing seen from above", "a cut through the ground whose top layer thaws brown and freezes back"], "pick": "the ground section is the payoff picture (s4a); the curve carries the swing and the moving source the noise direction", "why": "Honest record: no other payoff picture was weighed. The room's debate killed the Alaska map, the compass ring and the timeline card of the first cut as cards, and kept the ground section because it shows the layer that thaws, which is what the authors say dominates. Each picture carries one claim and none compares 0.06 with 0.12."},
  "notes": "Deck Reel No.144. No sensors, stations or hardware drawn. 0.06 never shown with 0.12 (the paper compares it with 0.11 to 0.53 rad). No AI. No cause drawn for September 2027. Action peaks key to the heard word onsets (faster-whisper on the locked voice), each within 0.45 s of voice_timing."}
try:
    old = json.load(open('scene_plan.json'))
    if old.get('music', {}).get('track_id') not in (None, 'tbd'):
        plan['music'] = old['music']
except Exception:
    pass
TR = {"s1b": "match cut", "s2a": "J cut", "s3a": "J cut", "s4a": "J cut", "s5a": "J cut", "s5b": "cut"}
HD = {"s1b": "the dot holds at the top under +0.12 RAD so the number reads", "s2a": "the page holds still so the real title reads", "s2b": "the fifteen cells hold full so the count reads"}
for b in beats:
    for sh in b['lines'][0]['shots']:
        sh['transition'] = TR.get(sh['shot_id'], 'cut')
        if sh['shot_id'] in HD: sh['hold'] = HD[sh['shot_id']]
json.dump(plan, open('scene_plan.json', 'w'), indent=1)
print('ok', len([s for b in beats for s in b['lines'][0]['shots']]), 'shots')
