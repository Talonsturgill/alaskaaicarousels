import json,sys
sys.path.insert(0,'scripts'); import scene_plan
D='out/velocity/2026-12-30-velocity-3'
old=json.load(open(D+'/narration.json'))
lines=[
 "Below zero, Alaska commenters told EPA that truck derates are a safety concern.",
 "Yet EPA says a Super Intelligence chat tool helped draft some of the comment summaries.",
 "But EPA says many people reviewed, edited and verified all of it as accurate.",
 "So EPA says nothing the tool made was used to decide any part of the rule.",
 "Now, some commenters asked for an upper limit above two hundred, for extreme conditions like Alaska.",
 "But EPA kept two hundred, since makers already certify every engine at or below it.",
]
n=dict(old)
n['lines']=lines
n['hook_options']=[lines[0],
 "Below zero, truck derates are a safety concern, Alaska commenters told EPA in the rulemaking.",
 "Below zero, Alaska commenters raised safety concerns with EPA about derates on trucks and equipment."]
n['hook_who']="Alaska commenters"
n['hook_stake']="derates"
n['pause_before_s']=[0,0,0,0,0,0.7]
n['claim_ids']=[["C10"],["C06"],["C08"],["C09"],["C11"],["C13","C14"]]
n['fact_check']={"by":"","lines_sha256":"","open_flags":["unsigned"]}
json.dump(n,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
print(sum(len(l.split()) for l in lines),[len(l.split()) for l in lines])
print(scene_plan.sha_of(lines))
