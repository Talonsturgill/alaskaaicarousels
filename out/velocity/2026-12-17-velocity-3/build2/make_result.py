"""Builds result.json and whisper_words.json for submit voice FROM the measure takes in .tmp/reel-voice (no second voicing)."""
import json, sys, shutil
from pathlib import Path
R = Path('/home/user/velocity-worktree')
sys.path.insert(0, str(R / 'scripts'))
import scene_plan
E = R / 'out/velocity/2026-12-17-velocity-3'
cache = R / '.tmp/reel-voice'
nar = json.loads((E / 'narration.json').read_text())
meta = {}
for j in cache.glob('*.json'):
    try:
        d = json.loads(j.read_text())
    except Exception:
        continue
    if isinstance(d, dict) and d.get('line'):
        w = j.with_suffix('.wav')
        if w.exists():
            meta.setdefault(d['line'], []).append((j.stat().st_mtime, j.stem, d))
takes = []
for line in nar['lines']:
    c = sorted(meta[line])[-1]
    takes.append({'line': line, 'file': c[1] + '.wav', 'seconds': c[2]['seconds'], 'model': c[2]['model']})
res = {'ok': True, 'voice': nar.get('voice', 'Sulafat'), 'models': sorted({t['model'] for t in takes}),
       'seconds': round(sum(t['seconds'] for t in takes), 2), 'takes': takes, 'source': 'deck_reel --measure takes in .tmp/reel-voice'}
(E / 'result.json').write_text(json.dumps(res, indent=2))
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
out = []
for t in takes:
    toks = scene_plan.tokens(t['line'])
    segs, _ = m.transcribe(str(cache / t['file']), word_timestamps=True, language='en')
    ws = [{'word': w.word.strip(), 'start': round(w.start, 3), 'end': round(w.end, 3)} for s in segs for w in s.words]
    # Expand a whisper word that stands for several script tokens (e.g. "$46" for "forty six"), by token order.
    if len(ws) != len(toks):
        exp = []
        i = 0
        for w in ws:
            n = len(scene_plan.tokens(w['word'])) or 1
            exp.append([w, n])
        # greedy: find mismatch spans and split durations evenly
        need = len(toks) - len(ws)
        print('line', t['line'][:30], 'whisper', len(ws), 'tokens', len(toks), [w['word'] for w in ws])
    out.append(ws)
(E / 'whisper_words_raw.json').write_text(json.dumps(out, indent=1))
print(json.dumps([[t['file'], t['seconds']] for t in takes]))
