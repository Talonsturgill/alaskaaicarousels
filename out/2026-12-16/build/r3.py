def sub(t,a,b):
    assert a in t, a[:70]; return t.replace(a,b)
p='build/s02_05.py'; t=open(p).read()
t=sub(t,"h2{left:80px;top:520px;width:760px;","h2{left:160px;top:520px;width:690px;")
t=sub(t,".body{left:82px;top:744px;width:740px;",".body{left:162px;top:744px;width:680px;")
t=sub(t,">That was federal law. Alaska's own code changed July 1st.<",">First, the federal arithmetic.<")
a=t.index('# ---------- 03'); b=t.index('# ---------- 04'); s=t[a:b]
for x,y in [('"band":[652,692]','"band":[772,812]'),('top:700px}','top:820px}'),('left:94px;top:760px" data-decorative>MONTHS','left:94px;top:880px" data-decorative>MONTHS'),
            ('style="right:262px;top:584px"','style="right:262px;top:704px"'),('style="right:334px;top:846px"','style="right:334px;top:966px"'),('style="right:118px;top:892px"','style="right:118px;top:1012px"'),
            ("var L = { x: 80, y: 640, w: 920, h: 180 }","var L = { x: 80, y: 760, w: 920, h: 180 }"),("pools: [{ x: 80, y: 560, w: 920, h: 340, pad: 90 }]","pools: [{ x: 80, y: 680, w: 920, h: 360, pad: 90 }]"),
            ("cx.moveTo(X(m), 652); cx.lineTo(X(m), big ? 692 : 676)","cx.moveTo(X(m), 772); cx.lineTo(X(m), big ? 812 : 796)"),
            ("cx.moveTo(X(180), 652); cx.lineTo(X(180), 818)","cx.moveTo(X(180), 772); cx.lineTo(X(180), 938)"),
            ("cx.moveTo(X(200), 652); cx.lineTo(X(200), 818)","cx.moveTo(X(200), 772); cx.lineTo(X(200), 938)"),
            ("cx.moveTo(X(240), 652); cx.lineTo(X(240), 818)","cx.moveTo(X(240), 772); cx.lineTo(X(240), 938)"),
            ("at: [X(200), 640], from: [X(200), 612]","at: [X(200), 760], from: [X(200), 732]"),
            ("at: [X(180), 822], from: [X(180) - 2, 846]","at: [X(180), 942], from: [X(180) - 2, 966]"),
            ("at: [X(240), 822], from: [X(240), 892]","at: [X(240), 942], from: [X(240), 1012]"),
            ('rect: [90, 700, 880, 110]','rect: [90, 820, 880, 110]'),
            (".loop{left:80px;top:1168px;",".loop{left:80px;top:1188px;")]:
    assert x in s, x; s=s.replace(x,y)
s=sub(s,"cx.fillStyle = 'rgba(14,19,24,0.10)'; cx.beginPath(); cx.moveTo(X(180), 724); cx.lineTo(X(240), 724); cx.quadraticCurveTo(X(240) + 6, 769, X(240), 814); cx.lineTo(X(180), 814); cx.closePath(); cx.fill();",
"""cx.save(); cx.beginPath(); cx.moveTo(X(180), 844); cx.lineTo(X(240), 844); cx.lineTo(X(240), 934); cx.lineTo(X(180), 934); cx.closePath(); cx.clip();
  cx.strokeStyle = 'rgba(14,19,24,0.22)'; cx.lineWidth = 0.75;   // the agreed range, hatched like a draftsman's tolerance band
  for (var hx = X(180) - 100; hx < X(240) + 10; hx += 7) { cx.beginPath(); cx.moveTo(hx, 934); cx.lineTo(hx + 90, 844); cx.stroke(); }
  cx.restore();""")
s=s.replace('"shadow":[[527,834,26,10]],"ground":[[527,879,26,10]]','"shadow":[[527,954,26,10]],"ground":[[527,999,26,10]]')
t=t[:a]+s+t[b:]
t=sub(t,".body{left:122px;top:1108px;width:860px;font-size:32px;line-height:1.36}",".body{left:122px;top:1150px;width:860px;font-size:32px;line-height:1.36}")
t=sub(t,">HB 239 wrote it into Alaska's code this year. A generated image is now its own state crime.<",">HB 239 wrote it into Alaska's code. Here is what it makes a crime.<")
t=sub(t,"var L = { x: 120, y: 360, w: 840, h: 600 }, lift = 40;\n  AKV.table(cx, { slide: 4, pools: [{ x: 120, y: 360, w: 840, h: 620, pad: 140 }] });",
        "var L = { x: 120, y: 400, w: 840, h: 440 }, lift = 40;\n  AKV.table(cx, { slide: 4, pools: [{ x: 120, y: 420, w: 840, h: 700, pad: 120 }] });")
t=sub(t,"AKV.shadow(cx, L, { lift: lift, ambient: 0.6, contact: 0.0 });\n  AKV.pool(cx, L, { lift: lift, alpha: 0.9, inkEls: [document.getElementById('c'), document.getElementById('m')], inkAlpha: 0.85 });",
        "AKV.shadow(cx, L, { lift: lift, ambient: 0.75, contact: 0.0 });\n  AKV.pool(cx, L, { lift: lift, throw: 240, alpha: 0.7, edge: 18, inkEls: [document.getElementById('c'), document.getElementById('m')], inkAlpha: 0.8, inkBlur: 2 });")
t=sub(t,".line{left:120px;top:1124px;width:880px;font-size:56px;",".line{left:120px;top:1160px;width:880px;font-size:48px;")
t=sub(t,"var L = { x: 120, y: 240, w: 840, h: 800 }, lift = 40;\n  AKV.table(cx, { slide: 5, pools: [{ x: 120, y: 240, w: 840, h: 820, pad: 60 }] });",
        "var L = { x: 120, y: 400, w: 840, h: 440 }, lift = 40;\n  AKV.table(cx, { slide: 5, pools: [{ x: 120, y: 520, w: 840, h: 600, pad: 40 }] });")
t=sub(t,"AKV.pool(cx, L, { lift: lift, alpha: 0.5, edge: 44, inkEls: [document.getElementById('g')], inkAlpha: 0.55, inkBlur: 14 });",
        "AKV.pool(cx, L, { lift: lift, throw: 240, alpha: 0.42, edge: 40, inkEls: [document.getElementById('g')], inkAlpha: 0.7, inkBlur: 4 });")
t=sub(t,"var v = AKV.shadowVec(lift);\n  var core","var v = AKV.shadowVec(lift); v.dy += 240;\n  var core")
t=sub(t,"core.addColorStop(0, 'rgba(150,166,178,0.42)');","core.addColorStop(0, 'rgba(150,166,178,0.18)');")
open(p,'w').write(t)
p='slides/slide-01.html'; t=open(p).read()
if 'tonal step' not in t:
  t=sub(t,"  // 180 hairline rulings","  // tonal step: the cover's sheet darkens toward its foot, so the statute card on 06 is the lit peak\n  (function () { var g = cx.createLinearGradient(0, L.y + L.h * 0.45, 0, L.y + L.h); g.addColorStop(0, 'rgba(40,48,56,0)'); g.addColorStop(1, 'rgba(40,48,56,0.28)');\n    cx.save(); cx.beginPath(); AKV.leafPath(cx, L); cx.clip(); cx.fillStyle = g; cx.beginPath(); AKV.leafPath(cx, L); cx.fill(); cx.restore(); })();\n  // 180 hairline rulings")
open(p,'w').write(t)
print('ok 02-05, 01')
