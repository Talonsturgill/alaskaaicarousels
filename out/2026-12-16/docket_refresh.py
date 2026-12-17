import json
p='ledger/docket.json'
d=json.load(open(p))
items=d['items'] if isinstance(d,dict) else d
FR="Searched the Federal Register today for Alaska documents published December 8th to December 16th, 31 in all, and found {x}. Checked and unchanged."
notes={
 'eielson-oklo-microreactor':FR.format(x="no Air Force, Oklo or reactor notice"),
 'eo-14318-data-center-permitting':FR.format(x="none citing Executive Order 14318"),
 'deepgreen-cook-inlet-subsea-data-center':FR.format(x="nothing in FERC project P-15423. No order or permit decision has been published"),
 'fcc-usf-ai-administration':FR.format(x="nothing citing WC Docket No. 26-173"),
 'dot-great-corridors-rfi-2026':FR.format(x="no Department of Transportation corridors notice"),
 'rca-chugach-lng-bru-dockets':"Re-read the commission's notice today. Comments on dockets U-26-030 and U-26-031 are still due by 5 p.m. December 23rd. Checked and unchanged.",
}
n=0
for i in items:
  if i['id'] in notes:
    i.setdefault('history',[]).append({'date':'2026-12-16','note':notes[i['id']]})
    i['last_updated']='2026-12-16'; n+=1
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
print('updated',n)
