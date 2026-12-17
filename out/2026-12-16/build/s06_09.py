import sys, json; sys.path.insert(0,'.')
from head import write
# ---------- 06 statute card
write(6, "KEEPABLE STATUTE CARD. The leaf returns at lift 40 with a crisp penumbra; 100 counted margin ticks.",
css='''#h{left:150px;top:250px;width:780px;font-size:60px;line-height:1.05}
.row{left:150px;width:790px;display:flex;justify-content:space-between;align-items:baseline;gap:28px}
.row .a{font-size:29px;line-height:1.3;color:#1F272E;max-width:520px}
.row .a .mono{font-size:24px;color:#3D4852;display:block;letter-spacing:.04em;margin-bottom:4px}
.row .c{font-size:29px;font-weight:600;color:#0E1318;white-space:nowrap;text-align:right}
.foot{left:150px;top:1040px;font-size:24px;letter-spacing:.06em;color:#3D4852}''',
html='''<div class="t fr ink" id="h">What Alaska's code says now</div>
<div class="t row" id="r1" style="top:388px"><div class="a"><span class="mono">AS 11.61.121</span>Distributing generated material</div><div class="c">Class B felony</div></div>
<div class="t row" id="r2" style="top:520px"><div class="a">After a prior distribution conviction</div><div class="c">Class A felony</div></div>
<div class="t row" id="r3" style="top:612px"><div class="a"><span class="mono">AS 11.61.122</span>Possessing it</div><div class="c">Class C felony</div></div>
<div class="t row" id="r4" style="top:744px"><div class="a">100 or more items</div><div class="c" style="font-weight:400;font-size:26px;white-space:normal;max-width:300px">Prima facie evidence of distribution</div></div>
<div class="t row" id="r5" style="top:876px"><div class="a">Exempt, provider staff who handle it only to prevent, detect or report</div><div class="c"></div></div>
<div class="t mono foot" id="f">IN FORCE JULY 1ST. CLASSES, NOT MONTHS.</div>''',
script='''  var L = { x: 96, y: 200, w: 888, h: 920 }, lift = 40;
  AKV.table(cx, { slide: 6, pools: [{ x: 96, y: 200, w: 888, h: 940, pad: 140 }] });
  AKV.shadow(cx, L, { lift: lift, ambient: 0.6, contact: 0.0 });
  AKV.pool(cx, L, { lift: lift, alpha: 0.9 });
  AKV.leaf(cx, L, { seed: 20261216 + 6, fibres: 2000, reserve: ['h','r1','r2','r3','r4','r5','f'].map(R) });
  // rule lines between rows, set from the rows' own boxes
  cx.strokeStyle = 'rgba(140,149,155,0.85)'; cx.lineWidth = 0.75;
  ['r1','r2','r3','r4','r5'].forEach(function (id) { var b = document.getElementById(id).getBoundingClientRect();
    cx.beginPath(); cx.moveTo(150, b.top - 18); cx.lineTo(940, b.top - 18); cx.stroke(); });
  // exactly 100 margin ticks at 8 px pitch, drawn from the array, beside the 100 items row's leaf
  var pts = []; for (var i = 0; i < 100; i++) pts.push([118, 260 + i * 8]);
  cx.strokeStyle = 'rgba(61,72,82,0.8)'; cx.lineWidth = 1.5;
  pts.forEach(function (p, i) { var w = (i + 1) % 10 === 0 ? 14 : 8; cx.beginPath(); cx.moveTo(p[0] - w / 2, p[1]); cx.lineTo(p[0] + w / 2, p[1]); cx.stroke(); });
  window.__akAssert = [{ what: "100 margin ticks, the 100 item presumption", expect: 100, points: pts, unit: "marks" }];
  window.__akMotifs = [{ what: "the statute card leaf at lift 40", rect: [106, 210, 868, 900] }];''')
# ---------- 07 two clocks
def X(y, m, d=1): return 100 + 18 * ((y - 2022) * 12 + (m - 12) + (d - 1) / 30.0)
ev_case = [("DECEMBER 2022, AI TOOLS", X(2022,12)), ("AUGUST 2023, MOVES TO ALASKA", X(2023,8)), ("MAY 2024, DEVICES SEIZED", X(2024,5)),
           ("AUGUST 2024, ARRESTED AT JBER", X(2024,8)), ("JUNE 24TH, PLEADS GUILTY", X(2026,6,24)), ("DECEMBER 16TH, SENTENCE REPORTED", X(2026,12,16))]
ev_law = [("JUNE 18TH, HB 239 CHAPTERED", X(2026,6,18)), ("JULY 1ST, IN FORCE", X(2026,7,1))]
marks = [{"at": round(x,1), "means": lab.lower()} for lab, x in ev_case + ev_law]
for k in range(0, 49):
    yy, mm = 2022 + (11 + k) // 12, (11 + k) % 12 + 1
    marks.append({"at": round(100 + 18 * k, 1), "means": "%s %d" % (["january","february","march","april","may","june","july","august","september","october","november","december"][mm-1], yy)})
scale = [{"what":"the case and the statute on one calendar","axis":"x","unit":"months since December 2022","from":[100,0],"to":[982,49],"band":[762,800],"marks":marks}]
keyc = "".join('<div class="t mono key" style="left:82px;top:%dpx"><b>%d</b>%s</div>' % (300 + i * 40, i + 1, t) for i, (t, x) in enumerate(ev_case))
keyl = "".join('<div class="t mono key law" style="left:82px;top:%dpx"><b>%s</b>%s</div>' % (1048 + i * 40, "AB"[i], t) for i, (t, x) in enumerate(ev_law))
numc = "".join('<div class="t mono num" id="n%d" style="left:%dpx;top:%dpx">%d</div>' % (i, int(x) - 5, 720 if i not in (3,) else 696, i + 1) for i, (t, x) in enumerate(ev_case))
numl = '<div class="t mono num law" id="m0" style="left:%dpx;top:930px">A</div><div class="t mono num law" id="m1" style="left:%dpx;top:960px">B</div>' % (int(ev_law[0][1]) - 18, int(ev_law[1][1]) + 6)
js = json.dumps([[t, round(x,1)] for t, x in ev_case]); jl = json.dumps([[t, round(x,1)] for t, x in ev_law])
write(7, "TWO CLOCKS. The leaf as a timeline strip at lift 12, December 2022 to December 2026 at 18 px a month; ticks keyed by number.",
bodyattrs=" data-scale='%s'" % json.dumps(scale, separators=(',',':')),
css='''#h{left:80px;top:170px;font-size:84px;line-height:1;color:#F4F8FF}
.key{font-size:24px;letter-spacing:.03em;color:#DDE3E7;white-space:nowrap}
.key b{display:inline-block;width:30px;color:#9AA6B0;font-weight:400}
.num{font-size:24px;color:#DDE3E7}
.law{color:#AEB9C2}
.cap{font-size:20px;letter-spacing:.08em;color:#7F8B95}
.body{left:82px;top:1180px;width:880px;font-size:32px;line-height:1.36}''',
html='''<div class="t fr" id="h">Two clocks.</div>
<div class="t mono cap" data-decorative style="left:82px;top:262px">THE CASE</div><div class="t mono cap" data-decorative style="left:82px;top:1012px">THE STATUTE</div>
''' + keyc + keyl + numc + numl + '''
<div class="t body off" id="b">He was arrested in August 2024. Alaska's statute took effect July 1st. His sentence is federal.</div>''',
script='''  var L = { x: 80, y: 760, w: 920, h: 80 }, lift = 12;
  AKV.table(cx, { slide: 7, pools: [{ x: 80, y: 680, w: 920, h: 300, pad: 90 }] });
  AKV.shadow(cx, L, { lift: lift });
  AKV.pool(cx, L, { lift: lift, alpha: 0.85 });
  AKV.leaf(cx, L, { seed: 20261216 + 7, fibres: 500 });
  var CASE = ''' + js + ''', LAW = ''' + jl + ''';
  var X = function (yr, m) { return 100 + 18 * ((yr - 2022) * 12 + (m - 12)); };
  cx.strokeStyle = 'rgba(14,19,24,0.55)'; cx.lineWidth = 1.5;
  for (var k = 0; k <= 48; k++) { var x = 100 + 18 * k, jan = ((11 + k) % 12) === 0;
    cx.lineWidth = jan ? 1.5 : 0.75; cx.strokeStyle = jan ? 'rgba(14,19,24,0.6)' : 'rgba(14,19,24,0.32)';
    cx.beginPath(); cx.moveTo(x, 762); cx.lineTo(x, jan ? 788 : 774); cx.stroke(); }
  // the statute's own clock: a second, short strip that only starts in June
  var S = { x: LAW[0][1] - 6, y: 876, w: 982 - LAW[0][1] + 18, h: 34 };
  AKV.shadow(cx, S, { lift: 6 }); AKV.leaf(cx, S, { seed: 20261216 + 70, fibres: 60 });
  cx.strokeStyle = '#3D4852'; cx.lineWidth = 2;
  LAW.forEach(function (e) { cx.beginPath(); cx.moveTo(e[1], 876); cx.lineTo(e[1], 910); cx.stroke(); });
  cx.lineWidth = 2; cx.strokeStyle = '#0E1318';
  CASE.forEach(function (e) { cx.beginPath(); cx.moveTo(e[1], 762); cx.lineTo(e[1], 800); cx.stroke(); });

  // short leaders from each key numeral to its tick
  var leaders = [];
  CASE.forEach(function (e, i) { var b = document.getElementById('n' + i).getBoundingClientRect();
    leaders.push({ target: e[0].toLowerCase(), at: [e[1], 760], from: [b.left + b.width / 2, b.bottom + 1], label: String(i + 1) }); });
  LAW.forEach(function (e, i) { var b = document.getElementById('m' + i).getBoundingClientRect();
    leaders.push({ target: e[0].toLowerCase(), at: [e[1], 912], from: [b.left + b.width / 2, b.top - 1], label: 'AB'[i] }); });
  cx.strokeStyle = 'rgba(221,227,231,0.6)'; cx.lineWidth = 1;
  leaders.forEach(function (d) { cx.beginPath(); cx.moveTo(d.from[0], d.from[1]); cx.lineTo(d.at[0], d.at[1]); cx.stroke(); d.to = d.at; });
  window.__akLeaders = leaders;
  window.__akMotifs = [{ what: "the timeline strip at lift 12", rect: [90, 766, 900, 70] }];''')
# ---------- 08 the tool
write(8, "THE TOOL. The leaf's lower right corner curls off the glass; a 40 tick seat row lies under it.",
css='''.q{left:120px;top:300px;width:640px;font-size:60px;line-height:1.12}
.at{left:122px;top:700px;font-size:24px;letter-spacing:.07em;color:#3D4852}
.body{left:82px;top:960px;width:900px;font-size:31px;line-height:1.38}
.seat{left:82px;top:1128px;font-size:24px;letter-spacing:.05em}''',
html='''<div class="t fr q ink" id="q">"Powerful technology<br>like this can also<br>be used for powerful evil."</div>
<div class="t mono at ink" id="a">U.S. ATTORNEY MICHAEL HEYMAN, TO KTUU</div>
<div class="t mono seat off" id="sl">HOUSE VOTE ON HB 47, 39 YES, 1 EXCUSED</div>
<div class="t body off" id="b">HB 47 passed the House 39 to 0. Its House title also named civil penalties for an organization that facilitates generating this material. It was sent to Senate Judiciary April 10th.</div>''',
fit="  AK.fitText(document.getElementById('q'), { min: 50, max: 60, maxLines: 5 });",
script='''  var L = { x: 80, y: 220, w: 1080, h: 680, curl: { size: 300 } }, lift = 18;
  AKV.table(cx, { slide: 8, pools: [{ x: 80, y: 220, w: 1000, h: 700, pad: 120 }] });
  AKV.shadow(cx, L, { lift: lift });
  AKV.pool(cx, L, { lift: lift, alpha: 0.85, inkEls: [document.getElementById('q')], inkAlpha: 0.6 });
  AKV.leaf(cx, L, { seed: 20261216 + 8, fibres: 2000, reserve: [R('q'), R('a')], noRightEdge: true });
  // the curl: the folded-back corner as a quarter cylinder, lit edge to shaded fold, with contact occlusion
  var cs = 300, fx = L.x + L.w - cs, fy = L.y + L.h;
  cx.save();
  cx.filter = AKV.blurPx(cx, 14); cx.fillStyle = 'rgba(2,4,7,0.65)';
  cx.beginPath(); cx.moveTo(fx - 20, fy + 30); cx.lineTo(fx + cs + 40, fy - cs + 10); cx.lineTo(fx + cs + 40, fy + 60); cx.closePath(); cx.fill();
  cx.restore();
  cx.save();
  cx.beginPath(); cx.moveTo(fx, fy); cx.lineTo(fx + cs, fy - cs); cx.lineTo(fx + cs * 0.55, fy - cs * 0.30); cx.closePath();
  // a rolled sheet: shaded at the fold, a bright crest, falling off to the lifted edge
  var g = cx.createLinearGradient(fx + cs * 0.5, fy - cs * 0.5, fx + cs * 0.78, fy - cs * 0.22);
  g.addColorStop(0, '#5E676E'); g.addColorStop(0.18, '#8C959B'); g.addColorStop(0.5, '#E6EBEE'); g.addColorStop(0.8, '#C8CFD3'); g.addColorStop(1, '#9AA3A9');
  cx.fillStyle = g; cx.fill();
  // the shadow the curl throws back onto the sheet along the fold
  cx.save(); cx.beginPath(); AKV.leafPath(cx, L); cx.clip(); cx.filter = AKV.blurPx(cx, 10);
  cx.strokeStyle = 'rgba(14,19,24,0.35)'; cx.lineWidth = 18; cx.beginPath(); cx.moveTo(fx - 12, fy - 4); cx.quadraticCurveTo(fx + cs * 0.5 - 14, fy - cs * 0.5 - 6, fx + cs - 8, fy - cs - 6); cx.stroke(); cx.restore();
  cx.strokeStyle = 'rgba(14,19,24,0.35)'; cx.lineWidth = 1; cx.stroke();
  cx.restore();
  // the seat row, 40 ticks: 39 solid and 1 open for the excused member, drawn from the array
  var pts = []; for (var i = 0; i < 40; i++) pts.push([88 + i * 22, 1200]);
  pts.forEach(function (p, i) { cx.beginPath(); cx.moveTo(p[0] - 3, p[1] + 9); cx.lineTo(p[0] - 3, p[1] - 9); cx.arc(p[0], p[1] - 9, 3, Math.PI, 0); cx.lineTo(p[0] + 3, p[1] + 9); cx.arc(p[0], p[1] + 9, 3, 0, Math.PI);
    if (i < 39) { cx.fillStyle = '#C8CFD3'; cx.fill(); } else { cx.strokeStyle = '#C8CFD3'; cx.lineWidth = 1.5; cx.stroke(); } });
  window.__akAssert = [{ what: "40 House seats, 39 yes and 1 excused", expect: 40, points: pts, unit: "marks" }];
  window.__akMotifs = [{ what: "the curling corner", rect: [870, 620, 200, 260] }, { what: "the 40 seat row", rect: [78, 1182, 868, 28] }];''')
# ---------- 09 close
write(9, "CLOSE. The leaf flat again (lift 4), blank except the question; the softbox lobe falls off below.",
css='''.qq{left:220px;top:560px;width:660px;font-size:72px;line-height:1.08}
.ask{left:162px;top:1118px;width:820px;font-size:32px;font-weight:500}''',
html='''<div class="t fr qq ink" id="q">Should the company<br>behind the tool<br>share the liability?</div>
<div class="t ask off" id="k">Say where you land in the comments.</div>''',
fit="  AK.fitText(document.getElementById('q'), { min: 60, max: 72, maxLines: 4 });",
mark=True, bodyattrs=" data-contacts='%s'" % '[{"what":"the flat leaf foot on the honed glass","shadow":[[527,1071,26,10]],"ground":[[527,1106,26,10]]}]',
script='''  var L = { x: 160, y: 360, w: 760, h: 700 }, lift = 4;
  AKV.table(cx, { slide: 9, pools: [L] });
  AKV.shadow(cx, L, { lift: lift });
  AKV.pool(cx, L, { lift: lift, alpha: 0.8 });
  AKV.leaf(cx, L, { seed: 20261216 + 9, fibres: 1800, reserve: [R('q')] });

  window.__akMotifs = [{ what: "the flat leaf at lift 4", rect: [170, 370, 740, 680] }];''')
