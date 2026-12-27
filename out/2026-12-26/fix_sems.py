import pathlib
R=[("of active offshore drilling rigs audited in three years, Interior says","of active offshore drilling rigs had a SEMS audit in three years, Interior says"),
("50% had never been audited at all","50% had never been audited"),
("AUDITED IN THE PAST THREE YEARS","SEMS AUDIT IN THE PAST THREE YEARS"),
('id="gcap">Audited in the past three years','id="gcap">SEMS audit in the past three years')]
for f in ["copy.json","storyboard.md","slides/slide-01.html","slides/slide-02.html"]:
    p=pathlib.Path(f);t=p.read_text();n=0
    for a,b in R: n+=t.count(a);t=t.replace(a,b)
    p.write_text(t);print(f,n)
