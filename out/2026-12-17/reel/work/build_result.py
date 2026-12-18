import json, glob, os
nar = json.load(open('out/2026-12-17/reel/narration.json'))
cache = {}
for p in glob.glob('.tmp/reel-voice/*.json'):
    try: d = json.load(open(p))
    except Exception: continue
    if isinstance(d, dict) and d.get('line'):
        cache.setdefault(d['line'], []).append((os.path.getmtime(p), p, d))
takes = []
for ln in nar['lines']:
    c = sorted(cache[ln])[-1]
    d = c[2]
    f = d.get('file') or os.path.basename(c[1]).replace('.json', '.wav')
    takes.append({"line": ln, "file": os.path.basename(f), "seconds": d['seconds'], "model": d.get('model'), "heard": d.get('heard')})
out = {"ok": True, "voice": "Sulafat", "models": sorted({t['model'] for t in takes if t['model']}),
       "seconds": round(sum(t['seconds'] for t in takes), 2),
       "source": ".tmp/reel-voice (deck_reel --measure takes, the cache the final mix reuses)", "takes": takes}
json.dump(out, open('out/2026-12-17/reel/result.json', 'w'), indent=2)
print(json.dumps(out, indent=1))
