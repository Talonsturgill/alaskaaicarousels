"""Re-time prep's film.json words to the heard word onsets (whisper, per take) at each plan line start."""
import json
E = '/home/user/velocity-worktree/out/velocity/2026-12-31-velocity-2'
f = json.load(open(f'{E}/build/film.json'))
ww = json.load(open(f'{E}/voice_work/words.json'))
for i, lt in enumerate(f['timing']['lines']):
    st = f['starts'][i]
    assert len(lt['words']) == len(ww[i])
    for fw, w in zip(lt['words'], ww[i]):
        fw['s'] = round(st + w['start'], 3)
        fw['e'] = round(st + w['end'], 3)
json.dump(f, open(f'{E}/build/film.json', 'w'))
print('retimed')
