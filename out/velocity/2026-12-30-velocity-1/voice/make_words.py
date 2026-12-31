import json,sys,wave,numpy as np
from faster_whisper import WhisperModel
D='out/velocity/2026-12-30-velocity-1'
r=json.load(open(D+'/voice/result.json'))
m=WhisperModel('base.en',device='cpu',compute_type='int8')
out=[]
for t in r['takes']:
    f=t['file']
    w=wave.open(f); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
    if w.getnchannels()>1: x=x.reshape(-1,w.getnchannels()).mean(1)
    hop=int(sr*0.01); e=[20*np.log10(np.sqrt(np.mean(x[i:i+hop]**2))+1e-9) for i in range(0,len(x)-hop,hop)]
    pk=max(e); idx=[i for i,v in enumerate(e) if v>pk-35]; end=(idx[-1]+1)*0.01
    segs,_=m.transcribe(f,word_timestamps=True,language='en')
    ws=[{"word":wd.word.strip(),"start":round(wd.start,2),"end":round(wd.end,2)} for s in segs for wd in s.words]
    ws[-1]['end']=round(max(ws[-1]['end'],end),2)
    print(t['seconds'],end,[(a['word'],a['start']) for a in ws][:9])
    out.append(ws)
json.dump(out,open(D+'/voice/words.json','w'),indent=1)
