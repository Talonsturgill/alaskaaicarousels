import glob
snip='''
  // vellum cockle: the sheet is not perfectly flat, so soft light and dark lobes sit where a
  // simplex field crests; seeded per frame, clipped to the sheet
  (function () {
    var Lc = {x:L.x,y:L.y,w:L.w,h:L.h,curl:L.curl}; AK.reseed(%(seed)d);
    cx.save(); cx.beginPath(); AKV.leafPath(cx, Lc); cx.clip();
    for (var k = 0; k < %(n)d; k++) {
      var u = (k * 0.618034) %% 1, w = ((k * 0.754877) %% 1);
      var x = Lc.x + u * Lc.w, y = Lc.y + w * Lc.h;
      var s = AK.simplex2(x / %(f)d, y / %(f)d), r = 60 + 80 * Math.abs(AK.simplex2(y / 300, x / 300));
      var g = cx.createRadialGradient(x - r * 0.25, y - r * 0.35, 4, x, y, r);
      if (s > 0) { g.addColorStop(0, 'rgba(240,244,246,' + (0.06 * s).toFixed(3) + ')'); g.addColorStop(1, 'rgba(240,244,246,0)'); }
      else { g.addColorStop(0, 'rgba(70,82,92,' + (-0.05 * s).toFixed(3) + ')'); g.addColorStop(1, 'rgba(70,82,92,0)'); }
      cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, r, 0, Math.PI * 2); cx.fill();
    }
    cx.restore();
  })();
'''
spec={1:(14,260),2:(12,240),3:(6,160),4:(14,280),6:(16,260),7:(6,150),8:(14,240),9:(10,220)}
for f in sorted(glob.glob('/home/user/alaskaaicarousels/out/2026-12-16/slides/slide-0*.html')):
  n=int(f[-7:-5]); t=open(f).read()
  t=t.replace("cx.save(); cx.beginPath(); cx.rect(L.x, L.y, L.w, L.h); cx.clip();","cx.save(); cx.beginPath(); AKV.leafPath(cx, L); cx.clip();")
  if n in spec and 'vellum cockle' not in t:
    cnt,fr=spec[n]
    i=t.index('AKV.leaf(cx, L,'); j=t.index(';',i)+1
    t=t[:j]+snip%dict(seed=2026121600+n,n=cnt,f=fr)+t[j:]
  open(f,'w').write(t)
