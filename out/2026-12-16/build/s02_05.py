import sys; sys.path.insert(0,'.')
from head import write
# ---------- 02
write(2, "PAYOFF. The cover's leaf enters from the left edge (lift 4); the body's ink falls into the cool transmitted pool.",
css='''h2{left:160px;top:520px;width:690px;font-size:76px;line-height:1.02}
.body{left:162px;top:744px;width:680px;font-size:34px;line-height:1.38;color:#1F272E}
.loop{left:80px;top:1168px;width:900px;font-size:32px;font-weight:500}''',
html='''<h2 class="t fr ink" id="h">A former JBER soldier,<br>sentenced to 15 years.</h2>
<div class="t body ink" id="b">Seth Herrera used AI tools to alter nonexplicit images of children, including some he knew. The court added 20 years of supervised release. KTUU reported the sentence December 16th.</div>
<div class="t loop off" id="l">First, the federal arithmetic.</div>''',
fit="  AK.fitText(document.getElementById('h'), { min: 60, max: 76, maxLines: 2 });\n  AK.fitText(document.getElementById('b'), { min: 30, max: 34, maxLines: 6 });",
script='''  var L = { x: -2, y: 300, w: 882, h: 850 }, lift = 4;
  AKV.table(cx, { slide: 2, pools: [L] });
  AKV.shadow(cx, L, { lift: lift });
  AKV.pool(cx, L, { lift: lift, inkEls: [document.getElementById('h'), document.getElementById('b')], alpha: 0.8 });
  AKV.leaf(cx, L, { seed: 20261216 + 2, fibres: 2000, reserve: [R('h'), R('b')] });
  // the cover's last rulings run in from the bleed: the same 4.4 px pitch, fading out across the first 120 px
  cx.save(); cx.beginPath(); cx.moveTo(0, L.y); cx.lineTo(120, L.y); cx.lineTo(120, L.y + L.h); cx.lineTo(0, L.y + L.h); cx.closePath(); cx.clip();
  for (var i = 0; i < 180; i++) {   // the cover's rulings, continued hard-clipped across its cut edge
    var y = Math.round((330 + i * 4.4) * 2) / 2 + 0.25, yr = (i + 1) % 12 === 0;
    cx.strokeStyle = yr ? 'rgba(61,72,82,0.42)' : 'rgba(126,136,142,0.30)'; cx.lineWidth = yr ? 1.25 : 0.5;
    cx.beginPath(); cx.moveTo(0, y); cx.lineTo(120, y); cx.stroke();
  }
  cx.strokeStyle = 'rgba(61,72,82,0.55)'; cx.lineWidth = 1.6; cx.beginPath(); cx.moveTo(0, 1122.5); cx.lineTo(120, 1122.5); cx.stroke();
  cx.restore();
  window.__akMotifs = [{ what: "the leaf at lift 4 entering from the left edge", rect: [20, 320, 840, 760] }];''')
# ---------- 03
ticks = list(range(0, 241, 12))
import json
X = lambda m: 100 + 3.6 * m
marks = [{"at": round(X(m),1), "means": ("%d months" % m) + (", the sentence, 180 months" if m==180 else ", prosecutors asked 200 months" if m==200 else ", the plea ceiling of 20 years" if m==240 else "")} for m in ticks]
marks.append({"at": round(X(200),1), "means": "prosecutors asked 200 months"})
scale = [{"what":"months of prison on the ruler strip","axis":"x","unit":"months","from":[100,0],"to":[964,240],"band":[772,812],"marks":marks}]
write(3, "THE ARITHMETIC. The leaf narrowed to a ruler strip at lift 8: 0 to 240 months at 3.6 px a month.",
bodyattrs=" data-scale='%s' data-contacts='%s'" % (json.dumps(scale, separators=(',',':')), '[{"what":"the ruler strip foot on the honed glass","shadow":[[527,954,26,10]],"ground":[[527,999,26,10]]}]'),
css='''#h{left:80px;top:170px;width:900px;font-size:84px;line-height:1.0;color:#F4F8FF}
.body{left:82px;top:380px;width:900px;font-size:34px;line-height:1.38}
.n{font-size:20px;color:#3D4852;top:820px}
.lab{font-size:24px;letter-spacing:.05em;color:#DDE3E7;white-space:nowrap}
.loop{left:80px;top:1188px;width:900px;font-size:32px;font-weight:500}''',
html='''<h2 class="t fr" id="h">The bottom<br>of the agreed range.</h2>
<div class="t body off" id="b">The plea set 15 to 20 years. Prosecutors asked for 200 months. The defense asked for 180. The court gave 180.</div>
<div class="t mono n" style="left:104px" data-decorative>0</div><div class="t mono n" style="left:320px" data-decorative>60</div><div class="t mono n" style="left:536px" data-decorative>120</div><div class="t mono n" style="left:754px" data-decorative>180</div><div class="t mono n" style="left:922px" data-decorative>240</div>
<div class="t mono n" style="left:94px;top:880px" data-decorative>MONTHS</div>
<div class="t mono lab" id="l200" style="right:262px;top:704px">200 PROSECUTORS ASKED</div>
<div class="t mono lab" id="l180" style="right:334px;top:966px">180 DEFENSE ASKED, COURT IMPOSED</div>
<div class="t mono lab" id="l240" style="right:118px;top:1012px">20 YEARS, PLEA CEILING</div>
<div class="t loop off" id="l">Federal numbers. Alaska's code counts another way.</div>''',
script='''  var L = { x: 80, y: 760, w: 920, h: 180 }, lift = 8;
  AKV.table(cx, { slide: 3, pools: [{ x: 80, y: 680, w: 920, h: 360, pad: 90 }] });
  AKV.shadow(cx, L, { lift: lift });
  AKV.pool(cx, L, { lift: lift, alpha: 0.85 });
  AKV.leaf(cx, L, { seed: 20261216 + 3, fibres: 900 });
  var X = function (m) { return 100 + 3.6 * m; };
  // the agreed range, 180 to 240, a light wash below the tick band
  cx.save(); cx.beginPath(); cx.moveTo(X(180), 844); cx.lineTo(X(240), 844); cx.lineTo(X(240), 934); cx.lineTo(X(180), 934); cx.closePath(); cx.clip();
  cx.strokeStyle = 'rgba(14,19,24,0.22)'; cx.lineWidth = 0.75;   // the agreed range, hatched like a draftsman's tolerance band
  for (var hx = X(180) - 100; hx < X(240) + 10; hx += 7) { cx.beginPath(); cx.moveTo(hx, 934); cx.lineTo(hx + 90, 844); cx.stroke(); }
  cx.restore();
  // graduations every 12 months, drawn from the same list the scale declares
  for (var m = 0; m <= 240; m += 12) {
    var big = m % 60 === 0;
    cx.strokeStyle = big ? 'rgba(14,19,24,0.75)' : 'rgba(14,19,24,0.45)';
    cx.lineWidth = big ? 1.5 : 0.75;
    cx.beginPath(); cx.moveTo(X(m), 772); cx.lineTo(X(m), big ? 812 : 796); cx.stroke();
  }
  // the decisive marks: 180 full height and heaviest, 200 and 240 at 1.5 px
  cx.strokeStyle = '#0E1318'; cx.lineWidth = 4.5;
  cx.beginPath(); cx.moveTo(X(180), 772); cx.lineTo(X(180), 938); cx.stroke();
  cx.lineWidth = 1.5;
  cx.beginPath(); cx.moveTo(X(200), 772); cx.lineTo(X(200), 938); cx.stroke();
  cx.beginPath(); cx.moveTo(X(240), 772); cx.lineTo(X(240), 938); cx.stroke();
  // leaders, landing on the marks they name
  var leaders = [
    { target: "the 200 month mark", at: [X(200), 760], from: [X(200), 732], label: "200 PROSECUTORS ASKED" },
    { target: "the 180 month mark", at: [X(180), 942], from: [X(180) - 2, 966], label: "180 DEFENSE ASKED, COURT IMPOSED" },
    { target: "the 240 month mark", at: [X(240), 942], from: [X(240), 1012], label: "20 YEARS, PLEA CEILING" }];
  cx.strokeStyle = 'rgba(221,227,231,0.7)'; cx.lineWidth = 1;
  leaders.forEach(function (d) { cx.beginPath(); cx.moveTo(d.from[0], d.from[1]); cx.lineTo(d.at[0], d.at[1]); cx.stroke(); d.to = d.at; });
  window.__akLeaders = leaders;
  window.__akAssert = [{ what: "180 months at 3.6 px a month from x 100", expect: 748, actual: X(180), tol: 1, unit: "px" }];
  window.__akMotifs = [{ what: "the ruler strip at lift 8", rect: [90, 820, 880, 110] }];''')
# ---------- 04
write(4, "THE HINGE. The leaf lifted to 40: its shadow separates and the clause falls through as soft letters.",
css='''.st{left:170px;top:430px;font-size:24px;letter-spacing:.08em;color:#3D4852}
.cl{left:168px;top:500px;width:760px;font-size:96px;line-height:1.02}
.cl span{text-decoration:underline 5px #FFC72C;text-underline-offset:14px}
.body{left:122px;top:1150px;width:860px;font-size:32px;line-height:1.36}''',
html='''<div class="t mono st ink" id="m">AS 11.61.121 AND .122, IN FORCE JULY 1ST</div>
<div class="t fr cl ink" id="c">"<span>regardless</span> of whether<br>an actual child<br>was used"</div>
<div class="t body off" id="b">HB 239 wrote it into Alaska's code. Here is what it makes a crime.</div>''',
fit="  AK.fitText(document.getElementById('c'), { min: 80, max: 96, maxLines: 3 });",
script='''  var L = { x: 120, y: 400, w: 840, h: 440 }, lift = 40;
  AKV.table(cx, { slide: 4, pools: [{ x: 120, y: 420, w: 840, h: 700, pad: 120 }] });
  AKV.shadow(cx, L, { lift: lift, ambient: 0.75, contact: 0.0 });
  AKV.pool(cx, L, { lift: lift, throw: 240, alpha: 0.7, edge: 18, inkEls: [document.getElementById('c'), document.getElementById('m')], inkAlpha: 0.8, inkBlur: 2 });
  AKV.leaf(cx, L, { seed: 20261216 + 4, fibres: 2200, reserve: [R('c'), R('m')] });
  // the softbox lobe passing under the sheet, visible where the pool shows past the leaf foot
  var v = AKV.shadowVec(lift);
  var g = cx.createLinearGradient(0, L.y + L.h, 0, L.y + L.h + v.dy + 30);
  g.addColorStop(0, 'rgba(58,68,76,0.55)'); g.addColorStop(1, 'rgba(58,68,76,0)');
  cx.fillStyle = g; cx.beginPath(); cx.moveTo(L.x + v.dx, L.y + L.h); cx.lineTo(L.x + v.dx + L.w, L.y + L.h); cx.quadraticCurveTo(L.x + v.dx + L.w / 2, L.y + L.h + v.dy + 50, L.x + v.dx, L.y + L.h); cx.fill();
  window.__akMotifs = [{ what: "the leaf at lift 40 with its separated shadow", rect: [130, 250, 820, 780] }];''')
# ---------- 05
write(5, "BREATHER. The leaf is gone; only its transmitted pool and the clause's ink shadow remain.",
bodyattrs=" data-breather",
css='''.ghost{left:168px;top:500px;width:760px;font-size:90px;line-height:1.02;visibility:hidden}
.line{left:120px;top:1150px;width:860px;font-size:46px;line-height:1.1;color:#DDE3E7}''',
html='''<div class="t fr ghost" id="g" data-decorative>"regardless of whether<br>an actual child<br>was used"</div>
<div class="t fr line" id="ln">Since July 1st, the law doesn't<br>ask for an original.</div>''',
fit="  AK.fitText(document.getElementById('ln'), { min: 46, max: 56, maxLines: 2 });",
script='''  var L = { x: 120, y: 400, w: 840, h: 440 }, lift = 40;
  AKV.table(cx, { slide: 5, pools: [{ x: 120, y: 520, w: 840, h: 600, pad: 40 }] });
  // no sheet: the pool alone, brighter at its core, its edge soft, the clause still inside it
  AKV.pool(cx, L, { lift: lift, throw: 240, alpha: 0.42, edge: 40, inkEls: [document.getElementById('g')], inkAlpha: 0.7, inkBlur: 4 });
  var v = AKV.shadowVec(lift); v.dy += 240;
  var core = cx.createRadialGradient(L.x + v.dx + L.w / 2, L.y + v.dy + L.h * 0.4, 40, L.x + v.dx + L.w / 2, L.y + v.dy + L.h * 0.4, L.w * 0.7);
  core.addColorStop(0, 'rgba(150,166,178,0.18)'); core.addColorStop(1, 'rgba(96,110,122,0)');
  cx.save(); cx.beginPath(); AKV.leafPath(cx, { x: L.x + v.dx, y: L.y + v.dy, w: L.w, h: L.h }); cx.clip();
  cx.fillStyle = core; cx.beginPath(); cx.arc(L.x + v.dx + L.w / 2, L.y + v.dy + L.h * 0.4, L.w * 0.75, 0, Math.PI * 2); cx.fill();
  // the sheet's fibre, transmitted, very faint
  var rnd = AK.rng(20261216 + 5); cx.lineWidth = 0.6;
  cx.restore();
  window.__akMotifs = [{ what: "the empty transmitted pool", rect: [140, 270, 800, 760] }];''')
