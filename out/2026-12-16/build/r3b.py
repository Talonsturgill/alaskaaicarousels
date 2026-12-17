def sub(t,a,b):
    assert a in t, a[:70]; return t.replace(a,b)
p='build/s06_09.py'; t=open(p).read()
a=t.index('# ---------- 07 two clocks'); b=t.index('# ---------- 08 the tool')
new = open('build/s07_new.txt').read()
t=t[:a]+new+t[b:]
t=sub(t,"  window.__akMotifs = [{ what: \"the flat leaf at lift 4\", rect: [170, 370, 740, 680] }];",
"""  // the cover's rulings return across the sheet's lower half, faint and snapped to device rows
  cx.save(); cx.beginPath(); cx.moveTo(L.x, 860); cx.lineTo(L.x + L.w, 860); cx.lineTo(L.x + L.w, L.y + L.h - 20); cx.lineTo(L.x, L.y + L.h - 20); cx.closePath(); cx.clip();
  cx.lineWidth = 0.5; cx.strokeStyle = 'rgba(126,136,142,0.26)';
  for (var y = 862; y < L.y + L.h - 20; y += 4.4) { var yy = Math.round(y * 2) / 2 + 0.25; cx.beginPath(); cx.moveTo(L.x + 30, yy); cx.lineTo(L.x + L.w - 30, yy); cx.stroke(); }
  cx.restore();
  window.__akMotifs = [{ what: "the flat leaf at lift 4", rect: [170, 370, 740, 680] }];""")
open(p,'w').write(t); print('ok')
