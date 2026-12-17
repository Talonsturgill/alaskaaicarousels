/* akvellum.js — a translucent vellum leaf suspended over black honed glass,
 * lit by one cold overhead softbox (No.139, 2026-12-16, "The Leaf and Its Shadow").
 *
 * The light falls from above and THROUGH the sheet: the leaf casts an ambient
 * shadow and, inside it, a cool transmitted pool in which the ink on the leaf
 * lands as soft dark letter shapes. Lift (design px above the glass) drives the
 * shadow offset and the penumbra, so a reader sees height from the shadow alone:
 *     dy = 8 + lift * 0.85, dx = 2 + lift * 0.15, sigma = 3 + lift * 0.3 (round 2: the round 1
 *     vector hid the cast under the sheet)
 *
 * Every blur here is written in DESIGN px and converted to bitmap px (x scale),
 * because ctx.filter ignores the transform (SKILL.md, 2026-10-21).
 * Seeded only (AK.rng). No Math.random.
 *
 * API (all coordinates design px, canvas already scaled 2x):
 *   AKV.canvas(id)                      -> {cv, cx, W, H, S}
 *   AKV.table(cx, {slide, W, H})        honed glass, pool rim and the softbox lobe,
 *                                       its lobe phase a function of global x
 *   AKV.shadow(cx, leaf, {lift})        wide ambient + tight contact shadow of a leaf
 *   AKV.pool(cx, leaf, {lift, inkEls, alpha})  transmitted light + ink silhouettes
 *   AKV.leaf(cx, leaf, {seed, fibres, reserve})  the sheet itself, top-lit ramp, fibre, edges
 *   AKV.shadowVec(lift)                 -> {dx, dy, sigma}
 * A leaf is {x, y, w, h, curl?} where curl = {size} lifts the lower right corner.
 */
(function (g) {
  var P = {
    tableFar: '#03060A', poolRim: '#0C1116', poolCore: '#1E252C', lobe: '#2C353D',
    lit: '#D3D9DC', mid: '#B9C1C6', shade: '#8C959B', fibre: '#A9B2B8',
    pool: '#3A444C', inkShadow: '#12171C', edgeLit: '#E6EBEE'
  };
  function hexRgb(h) { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
  function rgba(h, a) { var c = hexRgb(h); return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  function scaleOf(cx) { var t = cx.getTransform(); return t.a || 1; }

  function canvas(id, W, H) {
    W = W || 1080; H = H || 1350;
    var cv = document.getElementById(id);
    cv.width = W * 2; cv.height = H * 2;
    cv.style.width = W + 'px'; cv.style.height = H + 'px';
    var cx = cv.getContext('2d'); cx.scale(2, 2);
    return { cv: cv, cx: cx, W: W, H: H, S: 2 };
  }

  function shadowVec(lift) { return { dx: 2 + lift * 0.15, dy: 8 + lift * 0.85, sigma: 3 + lift * 0.3 }; }

  /* the honed glass: far black, a lit rim pool that follows where the leaves sit
   * (o.pools: rects to light under), and the softbox lobe. The lobe brightness is a
   * function of global x so adjacent frames seam. */
  function table(cx, o) {
    var W = o.W || 1080, H = o.H || 1350, gx0 = ((o.slide || 1) - 1) * W;
    cx.fillStyle = P.tableFar; cx.fillRect(0, 0, W, H);
    // the lobe: a vertical falloff from the top, its strength a slow function of global x
    // one smooth vertical falloff, then a horizontal modulation whose stops are sampled
    // from a function of global x (no strips, so no banding; seams match frame to frame)
    var gr = cx.createLinearGradient(0, -40, 0, H);
    gr.addColorStop(0, rgba(P.lobe, 0.50));
    gr.addColorStop(0.45, rgba(P.lobe, 0.20));
    gr.addColorStop(1, rgba(P.lobe, 0.0));
    cx.fillStyle = gr; cx.fillRect(0, 0, W, H);
    var hm = cx.createLinearGradient(0, 0, W, 0);
    for (var i = 0; i <= 8; i++) {
      var gx = gx0 + (i / 8) * W;
      var k = 0.5 + 0.5 * Math.sin(gx / 1650 + 0.6);
      hm.addColorStop(i / 8, 'rgba(3,6,10,' + (0.35 * (1 - k)).toFixed(3) + ')');
    }
    cx.fillStyle = hm; cx.fillRect(0, 0, W, H);
    // a lit ground under every leaf, wider than the leaf, so a shadow has light to subtract from
    (o.pools || []).forEach(function (r) {
      var pad = r.pad || 110;
      // an elliptical pool of light on the glass, brightest just below the leaf's foot
      var cxp = r.x + r.w / 2, cyp = r.y + r.h * 0.92, rx = r.w * 0.66 + pad, ry = r.h * 0.5 + pad * 0.6;
      cx.save(); cx.translate(cxp, cyp); cx.scale(1, ry / rx);
      var c = cx.createRadialGradient(0, 0, 10, 0, 0, rx);
      c.addColorStop(0, rgba('#3B4651', 1));
      c.addColorStop(0.5, rgba(P.poolCore, 0.95));
      c.addColorStop(0.8, rgba(P.poolRim, 0.8));
      c.addColorStop(1, rgba(P.poolRim, 0));
      cx.fillStyle = c; cx.fillRect(-rx, -rx, rx * 2, rx * 2);
      cx.restore();
    });
    // a cool specular sheen low in the frame, the softbox's reflection on the glass
    var sh = cx.createLinearGradient(0, H * 0.70, 0, H);
    sh.addColorStop(0, 'rgba(44,53,61,0)');
    sh.addColorStop(0.5, rgba('#2A333B', 0.28 * (0.8 + 0.2 * Math.sin(gx0 / 1650))));
    sh.addColorStop(1, 'rgba(20,26,32,0.10)');
    cx.fillStyle = sh; cx.fillRect(0, H * 0.70, W, H * 0.30);
  }

  function leafPath(cx, L) {
    // contributes a subpath; never beginPath (SKILL.md 2026-09-09)
    if (L.curl) {
      var c = L.curl.size;
      cx.moveTo(L.x, L.y); cx.lineTo(L.x + L.w, L.y);
      cx.lineTo(L.x + L.w, L.y + L.h - c);
      cx.lineTo(L.x + L.w - c, L.y + L.h);
      cx.lineTo(L.x, L.y + L.h); cx.closePath();
    } else {
      cx.rect(L.x, L.y, L.w, L.h);
    }
  }

  function blurPx(cx, sigma) { return 'blur(' + (sigma * scaleOf(cx)).toFixed(2) + 'px)'; }

  /* wide ambient shadow and a tight contact shadow, both offset by the lift vector */
  function shadow(cx, L, o) {
    var v = shadowVec(o.lift || 4);
    cx.save();
    cx.filter = blurPx(cx, v.sigma * 1.6 + 6);
    cx.fillStyle = 'rgba(2,4,7,' + (o.ambient != null ? o.ambient : 0.55) + ')';
    cx.beginPath(); leafPath(cx, { x: L.x + v.dx - 6, y: L.y + v.dy + 4, w: L.w + 12, h: L.h + 10, curl: L.curl });
    cx.fill();
    cx.restore();
    cx.save();
    cx.filter = blurPx(cx, v.sigma);
    cx.fillStyle = 'rgba(2,4,7,' + (o.contact != null ? o.contact : 0.7) + ')';
    cx.beginPath(); leafPath(cx, { x: L.x + v.dx, y: L.y + v.dy, w: L.w, h: L.h, curl: L.curl });
    cx.fill();
    cx.restore();
  }

  /* the transmitted pool: cool light through the sheet, offset by the lift vector, with
   * the leaf's ink falling into it as soft silhouettes. inkEls are DOM text elements
   * that sit on the leaf; each word is re-set on the canvas at its laid-out box. */
  function pool(cx, L, o) {
    var v = shadowVec(o.lift || 4);
    if (o.throw) v = { dx: v.dx, dy: v.dy + o.throw, sigma: v.sigma };
    var a = o.alpha != null ? o.alpha : 0.85;
    cx.save();
    cx.filter = blurPx(cx, Math.max(1.2, v.sigma * 0.8) + (o.edge || 0));
    cx.fillStyle = rgba(P.pool, a);
    cx.beginPath(); leafPath(cx, { x: L.x + v.dx, y: L.y + v.dy, w: L.w, h: L.h, curl: L.curl }); cx.fill();
    cx.restore();
    if (o.inkEls && o.inkEls.length) {
      var off = document.createElement('canvas');
      var s = scaleOf(cx);
      off.width = cx.canvas.width; off.height = cx.canvas.height;
      var ox = off.getContext('2d'); ox.scale(s, s);
      ox.fillStyle = P.inkShadow;
      o.inkEls.forEach(function (el) { inkWords(ox, el); });
      cx.save();
      cx.globalAlpha = o.inkAlpha != null ? o.inkAlpha : 0.75;
      cx.filter = blurPx(cx, v.sigma + (o.inkBlur || 0));
      cx.drawImage(off, 0, 0, off.width, off.height, v.dx, v.dy, off.width / s, off.height / s);  // offset by the light vector
      cx.restore();
    }
  }

  /* each word on the leaf lands in the pool as a soft dark bar over its x-height band:
   * through vellum and a blur the letters dissolve into word shapes, so the shape is
   * drawn, never the glyphs (canvas text under DOM text reads as an overprint). */
  function inkWords(ox, el) {
    var cs = getComputedStyle(el);
    var fs = parseFloat(cs.fontSize);
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    var n;
    while ((n = walker.nextNode())) {
      var t = n.textContent, re = /\S+/g, m;
      while ((m = re.exec(t))) {
        var r = document.createRange();
        r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        var rects = r.getClientRects();
        for (var k = 0; k < rects.length; k++) {
          var b = rects[k]; if (b.width < 1) continue;
          var base = b.top + (b.height + fs * 0.70) / 2;      // the alphabetic baseline
          var xh = fs * 0.50;                                   // x-height band
          var asc = /[A-Z0-9bdfhklt"]/.test(m[0]) ? fs * 0.22 : 0;  // ascenders lift the shape a little
          ox.fillRect(b.left + 1, base - xh - asc * 0.5, b.width - 2, xh + asc * 0.5);
        }
      }
    }
  }

  /* the sheet: an OKLCH-ish vertical ramp (lit at the top, nearer the softbox), fibre,
   * a lit top edge and a shaded lower edge outside-aligned. reserve: rects where the
   * fibre thins so type sits on a smooth ground. */
  function leaf(cx, L, o) {
    o = o || {};
    var rnd = AK.rng(o.seed || 1);
    cx.save();
    cx.beginPath(); leafPath(cx, L); cx.clip();
    var gr = cx.createLinearGradient(0, L.y, 0, L.y + L.h);
    gr.addColorStop(0, P.lit); gr.addColorStop(0.55, '#C8CFD3'); gr.addColorStop(1, P.mid);
    cx.fillStyle = gr; cx.fillRect(L.x, L.y, L.w, L.h);
    // the softbox reflection on the sheet: a broad soft lobe at the top centre
    if (o.lobe !== false) { var lb = cx.createRadialGradient(L.x + L.w * 0.48, L.y - L.h * 0.15, 20, L.x + L.w * 0.48, L.y - L.h * 0.15, L.h * 0.9);
    lb.addColorStop(0, 'rgba(236,240,242,0.45)'); lb.addColorStop(1, 'rgba(236,240,242,0)');
    cx.fillStyle = lb; cx.fillRect(L.x, L.y, L.w, L.h); }
    // fibre: short strokes at low alpha, thinner inside reserves
    var res = o.reserve || [];
    var nF = o.fibres != null ? o.fibres : 2200;
    cx.lineWidth = 0.6;
    for (var i = 0; i < nF; i++) {
      var x = L.x + rnd() * L.w, y = L.y + rnd() * L.h;
      var inRes = res.some(function (r) { return x > r[0] && x < r[0] + r[2] && y > r[1] && y < r[1] + r[3]; });
      var a = inRes ? 0.015 : 0.03;
      var len = 6 + rnd() * 4, ang = (rnd() - 0.5) * 0.5;
      cx.strokeStyle = rgba(rnd() < 0.5 ? P.fibre : '#7E888E', a * 2.2);
      cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + Math.cos(ang) * len, y + Math.sin(ang) * len); cx.stroke();
    }
    // the vellum's slight translucency: a faint cool cast in the lower half
    var tc = cx.createLinearGradient(0, L.y + L.h * 0.5, 0, L.y + L.h);
    tc.addColorStop(0, 'rgba(120,134,146,0)'); tc.addColorStop(1, 'rgba(120,134,146,0.10)');
    cx.fillStyle = tc; cx.fillRect(L.x, L.y, L.w, L.h);
    cx.restore();
    // edges, outside-aligned: lit top edge, shaded lower and right edges
    cx.save();
    cx.lineWidth = 1;
    cx.strokeStyle = P.edgeLit;
    cx.beginPath(); cx.moveTo(L.x, L.y - 0.5); cx.lineTo(L.x + L.w, L.y - 0.5); cx.stroke();
    cx.strokeStyle = P.shade;
    cx.beginPath(); cx.moveTo(L.x, L.y + L.h + 0.5);
    cx.lineTo(L.x + L.w - (L.curl ? L.curl.size : 0), L.y + L.h + 0.5); cx.stroke();
    if (!o.noRightEdge) { cx.beginPath(); cx.moveTo(L.x + L.w + 0.5, L.y); cx.lineTo(L.x + L.w + 0.5, L.y + L.h - (L.curl ? L.curl.size : 0)); cx.stroke(); }
    cx.restore();
  }

  g.AKV = { P: P, canvas: canvas, table: table, shadow: shadow, pool: pool, leaf: leaf,
            leafPath: leafPath, shadowVec: shadowVec, rgba: rgba, blurPx: blurPx };
})(typeof window !== 'undefined' ? window : this);
