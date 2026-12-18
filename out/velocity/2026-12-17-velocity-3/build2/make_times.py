"""Writes custom/V3Times.ts (the locked whisper word starts, which V3Ledger keys to) and gives each kit chip
event the offset_s that moves prep's own word alignment onto the locked whisper time. Run after prep."""
import json, re
from pathlib import Path
E = Path('/home/user/velocity-worktree/out/velocity/2026-12-17-velocity-3')
T = json.loads((E / 'voice_timing.json').read_text())
F = json.loads((E / 'build2/film.json').read_text())
bare = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())
lines = {}
for w in T['words']:
    lines.setdefault(f"l{w['line'] + 1}", []).append([bare(w['w']), round(w['start_s'], 3)])
(E / 'build2/custom/V3Times.ts').write_text(
    "// Locked whisper word starts for 2026-12-17-velocity-3 (room voice_timing.json), seconds.\n"
    "export const V3_WORDS: Record<string, [string, number][]> = " + json.dumps(lines) + ";\n")
prep = {l['line_id']: [[bare(w['w']), w['s']] for w in l['words']] for l in F['timing']['lines']}
kit = json.loads((E / 'build2/kit.json').read_text())
for ev in kit['scenes']['ledger']['events']:
    at = ev['at']
    lw = [x for x in lines[at['line']] if x[0] == bare(at['word'])][0][1]
    pw = [x for x in prep[at['line']] if x[0] == bare(at['word'])][0][1]
    at['offset_s'] = round(lw - pw, 3)
(E / 'build2/kit.json').write_text(json.dumps(kit, indent=1) + "\n")
print([(e['at']['word'], e['at']['offset_s']) for e in kit['scenes']['ledger']['events']])
