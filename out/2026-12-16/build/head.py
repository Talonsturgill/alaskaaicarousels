HEAD = '''<!doctype html>
<!-- No.139 slide {n:02d}. {note} -->
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css">
<script src="@@ASSETS@@/js/noise.js"></script>
<script src="@@ASSETS@@/js/aktype.js"></script>
<script src="@@ASSETS@@/js/akpost.js"></script>
<script src="@@ASSETS@@/js/akvellum.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:#03060A;position:relative;font-family:"Manrope",sans-serif}}
#art{{position:absolute;left:0;top:0;z-index:1}}
.grain{{position:absolute;inset:0;z-index:2;pointer-events:none;mix-blend-mode:overlay;opacity:.07}}
.t{{position:absolute;z-index:3}}
.mark{{left:80px;top:78px;font-family:"Fraunces";font-weight:600;font-size:28px;letter-spacing:.04em;color:#DDE3E7;display:flex;align-items:center;gap:12px}}
.mark svg{{width:22px;height:22px}}
.ctr{{right:80px;top:82px;font-family:"JetBrains Mono";font-size:22px;color:#7F8B95;letter-spacing:.06em}}
.ctr b{{color:#FFC72C;font-weight:400}}
.site{{left:80px;bottom:44px;font-family:"JetBrains Mono";font-size:20px;color:#46545F;letter-spacing:.04em}}
.fr{{font-family:"Fraunces";font-weight:300;font-variation-settings:"opsz" 144,"SOFT" 0,"WONK" 0;color:#0E1318}}
.mono{{font-family:"JetBrains Mono";font-weight:400}}
.off{{color:#DDE3E7}}
{css}
</style></head>
<body{bodyattrs}>
<canvas id="art"></canvas>
<div class="grain" id="grain"></div>
{mark}<div class="t ctr" data-decorative><b>{n:02d}</b> / 09</div>
{html}
<div class="t site" data-decorative>alaskaaihq.com</div>
<script>
function R(id){{var b=document.getElementById(id).getBoundingClientRect();return [b.left-18,b.top-10,b.width+36,b.height+20];}}
window.renderReady = new Promise(async function (resolve) {{
  await document.fonts.ready;
{fit}
  await new Promise(function (r) {{ setTimeout(r, 0); }});
  var c = AKV.canvas('art'), cx = c.cx;
{script}
  AKPOST.grade(cx, {{ w: 1080, h: 1350, exposure: 0, saturation: 1, contrast: 1.04, filmic: false, lift: [0.006, 0.008, 0.012], gain: [1, 1, 1], vignette: 0.12, dither: true, sharpen: 0 }});
  AK.grainOn(document.getElementById('grain'), {{ size: 280, strength: 45, seed: 1390 + {n} }});
  resolve(true);
}});
</script>
</body></html>
'''
MARK = '<div class="t mark"><svg viewBox="-12 -12 24 24"><path d="M0,-11 L2.2,-2.2 L11,0 L2.2,2.2 L0,11 L-2.2,2.2 L-11,0 L-2.2,-2.2Z" fill="#FFC72C"/></svg>ALASKA.AI</div>\n'
def write(n, note, css, html, script, fit='', bodyattrs='', mark=False):
    open('/home/user/alaskaaicarousels/out/2026-12-16/slides/slide-%02d.html' % n, 'w').write(
        HEAD.format(n=n, note=note, css=css, html=html, script=script, fit=fit, bodyattrs=bodyattrs, mark=MARK if mark else ''))
