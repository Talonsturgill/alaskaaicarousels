import json,sys,glob,re
sys.path.insert(0,'scripts')
import scene_plan as sp
from faster_whisper import WhisperModel
E=sys.argv[1]; S=sys.argv[2]
nar=json.load(open(f'out/velocity/{E}/narration.json'))
import hashlib, reel_voice as rv
idx={}
for line in nar['lines']:
    dg=hashlib.sha256(f"{nar.get('voice','Sulafat')}\n{rv.prompt_for(line, nar.get('pronunciations') or {})}".encode()).hexdigest()[:20]
    idx[line]=(f'.tmp/reel-voice/{dg}.wav',json.load(open(f'.tmp/reel-voice/{dg}.json')))
m=WhisperModel('base',device='cpu',compute_type='int8',cpu_threads=2)
allw=[];takes=[]
for line in nar['lines']:
    wav,d=idx[line]
    toks=sp.tokens(line)
    segs,_=m.transcribe(wav,word_timestamps=True,language='en',initial_prompt=line)
    ws=[w for s in segs for w in s.words]
    # split whisper words into token pieces if hyphen joined
    pieces=[]
    for w in ws:
        t=w.word.strip()
        parts=[p for p in re.split(r'-',t) if p.strip(' ,.')]  if '-' in t and len(t.split('-'))>1 else [t]
        if len(parts)>1:
            dur=(w.end-w.start)/len(parts)
            for k,p in enumerate(parts): pieces.append({'start':w.start+k*dur,'end':w.start+(k+1)*dur,'w':p})
        else: pieces.append({'start':w.start,'end':w.end,'w':t})
    # hyphenated narration tokens (flood-threatened) merge pieces
    out=[];j=0
    for t in toks:
        n=len(t.split('-')) if '-' in t else 1
        grp=pieces[j:j+n]; j+=n
        if not grp: break
        out.append({'start':round(grp[0]['start'],3),'end':round(grp[-1]['end'],3),'w':' '.join(g['w'] for g in grp)})
    ok=len(out)==len(toks) and j==len(pieces)
    print(ok,len(toks),len(pieces),d['seconds'],out[-1]['end'] if out else None)
    if not ok: print(' toks',toks,'\n pieces',[p['w'] for p in pieces])
    allw.append(out)
    takes.append({'line':line,'file':wav,'seconds':d['seconds'],'model':d.get('model')})
json.dump(allw,open(f'{S}/words.json','w'),indent=0)
json.dump({'ok':True,'voice':nar.get('voice','Sulafat'),'takes':takes},open(f'{S}/result.json','w'),indent=1)
print([ (w['w'],w['start'],w['end']) for w in allw[0]])
