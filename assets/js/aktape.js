/* aktape.js -- the evidence tape, a panorama spine drawn as a pure function of
 * global x (No.131, 2026-12-03, "the file a historian finds").
 *
 * One continuous linen tape lies along the near edge of a reading table across
 * every frame of a deck. Because its centreline, width, weave and slubs are all
 * functions of gx = (slide - 1) * 1080 + x, two neighbouring frames meet at the
 * cut with no seam, without any frame drawing a wider-than-frame canvas.
 *
 *   AKTAPE.draw(cx, slide, {
 *     lamp: {x: 760, y: 1000, r: 620, warm: 1},   // the frame's lamp pool, design px
 *     tags: [{x: 210, kind: 'kraft'}, {x: 330, kind: 'hollow'}],
 *     end: null,                                  // local x where the tape ends frayed
 *     y0: 1176, width: 96, seed: 20261203
 *   });
 *
 * cx is a 2D context already scaled to design px (setTransform(2,0,0,2,0,0)).
 * Call it AFTER AKPOST.grade so the linen keeps its own tone, BEFORE the grain.
 * It returns {top(x), bottom(x)} so a slide can place objects on the tape.
 * Tags are unlabelled on purpose: their COUNT is the data, never a source note.
 */
(function (global) {
  "use strict";
  var T = {};

  function hash(n) { n = (n ^ 61) ^ (n >>> 16); n = n + (n << 3); n = n ^ (n >>> 4);
    n = Math.imul(n, 0x27d4eb2d); n = n ^ (n >>> 15); return (n >>> 0) / 4294967296; }
  function vnoise(x, s) {               // 1D value noise, C1 smooth (cubic Hermite)
    var i = Math.floor(x), f = x - i, a = hash(i * 7919 + s), b = hash((i + 1) * 7919 + s);
    var u = f * f * (3 - 2 * f); return a + (b - a) * u;
  }
  T.centre = function (gx, y0) {
    return y0 + 18 * Math.sin(2 * Math.PI * gx / 2700) + 6 * Math.sin(2 * Math.PI * gx / 610 + 1.3);
  };
  T.halfWidth = function (gx, w) {
    return w / 2 * (1 + 0.035 * Math.sin(2 * Math.PI * gx / 433 + 0.4));
  };
  function lampAt(lamp, x, y) {
    if (!lamp) return 0.55;
    var d = Math.hypot(x - lamp.x, (y - lamp.y) * 1.25) / lamp.r;
    return Math.max(0.12, 1 - Math.pow(Math.min(1, d), 1.6) * 0.88);
  }

  T.draw = function (cx, slide, o) {
    o = o || {};
    var y0 = o.y0 || 1176, W = o.width || 96, seed = o.seed || 20261203;
    var gx0 = (slide - 1) * 1080, lamp = o.lamp, warm = lamp && lamp.warm != null ? lamp.warm : 1;
    var xEnd = o.end != null ? o.end : 1080;
    var STEP = 2;
    var top = [], bot = [];
    for (var x = -4; x <= Math.min(1084, xEnd + 40); x += STEP) {
      var gx = gx0 + x, c = T.centre(gx, y0), hw = T.halfWidth(gx, W);
      var fray = 0;
      if (o.end != null && x > xEnd - 120) { var ft = Math.min(1, (x - (xEnd - 120)) / 160); fray = ft * ft * (3 - 2 * ft); }
      top.push([x, c - hw * (1 - fray * 0.15)]); bot.push([x, c + hw * (1 - fray * 0.35)]);
    }
    function outline(ctx, dx, dy) {
      ctx.moveTo(top[0][0] + dx, top[0][1] + dy);
      for (var i = 1; i < top.length; i++) ctx.lineTo(top[i][0] + dx, top[i][1] + dy);
      for (var j = bot.length - 1; j >= 0; j--) ctx.lineTo(bot[j][0] + dx, bot[j][1] + dy);
      ctx.closePath();
    }
    // 1. cast onto the table: wide ambient then tight contact, toward lower left
    cx.save();
    cx.filter = 'blur(' + (2 * 16) + 'px)';
    cx.fillStyle = 'rgba(4,6,10,0.62)';
    cx.beginPath(); outline(cx, -9, 13); cx.fill();
    cx.filter = 'blur(' + (2 * 3) + 'px)';
    cx.fillStyle = 'rgba(2,3,6,0.7)';
    cx.beginPath(); outline(cx, -2, 4); cx.fill();
    cx.restore();
    // 2. body: per-column linen tone from the lamp, a lit top face, a lee on
    //    the lower edge, folds where the centreline turns fastest
    cx.save();
    cx.beginPath(); outline(cx, 0, 0); cx.clip();
    for (var k = 0; k < top.length - 1; k++) {
      var xa = top[k][0], g = gx0 + xa, l = lampAt(lamp, xa, (top[k][1] + bot[k][1]) / 2);
      var slope = (T.centre(g + 3, y0) - T.centre(g - 3, y0)) / 6;
      var fold = Math.max(0, -slope) * 3.2;               // faces turned to the upper-right key catch more
      var lee = Math.max(0, slope) * 3.2;
      var base = 0.42 + 0.5 * l + 0.10 * fold - 0.12 * lee + 0.05 * (vnoise(g / 37, seed) - 0.5);
      var r = Math.round(140 * base + 30 * warm * l), gg = Math.round(132 * base + 12 * warm * l), b = Math.round(116 * base);
      var grd = cx.createLinearGradient(0, top[k][1], 0, bot[k][1]);
      grd.addColorStop(0, 'rgb(' + Math.min(255, r + 26) + ',' + Math.min(255, gg + 22) + ',' + Math.min(255, b + 14) + ')');
      grd.addColorStop(0.35, 'rgb(' + r + ',' + gg + ',' + b + ')');
      grd.addColorStop(1, 'rgb(' + Math.round(r * 0.46) + ',' + Math.round(gg * 0.44) + ',' + Math.round(b * 0.44) + ')');
      cx.fillStyle = grd;
      cx.fillRect(xa, top[k][1] - 2, STEP + 0.6, bot[k][1] - top[k][1] + 4);
    }
    // 3. weave: warp threads along the tape, weft across, each modulated by slubs
    cx.globalCompositeOperation = 'multiply';
    for (var t = 0.06; t < 0.96; t += 0.055) {
      cx.beginPath();
      for (var q = 0; q < top.length; q++) {
        var yy = top[q][1] + (bot[q][1] - top[q][1]) * t;
        if (q === 0) cx.moveTo(top[q][0], yy); else cx.lineTo(top[q][0], yy);
      }
      cx.strokeStyle = 'rgba(70,58,44,' + (0.16 + 0.10 * vnoise(t * 40, seed + 3)) + ')';
      cx.lineWidth = 0.9; cx.stroke();
    }
    for (var xw = Math.floor((gx0 - 4) / 3.4) * 3.4 - gx0; xw < Math.min(1084, xEnd + 40); xw += 3.4) {
      var gw = gx0 + xw + (hash(Math.round((gx0 + xw) * 7) + seed) - 0.5) * 1.6, ct = T.centre(gw, y0), hw2 = T.halfWidth(gw, W);
      var a = 0.06 + 0.10 * vnoise(gw / 9, seed + 7) + 0.08 * vnoise(gw / 170, seed + 11);
      cx.strokeStyle = 'rgba(60,48,36,' + a.toFixed(3) + ')';
      cx.lineWidth = 0.7;
      cx.beginPath(); cx.moveTo(xw, ct - hw2); cx.lineTo(xw + 1.2, ct + hw2); cx.stroke();
    }
    cx.globalCompositeOperation = 'source-over';
    if (o.end != null) {                      // the weave thins out toward the end instead of stopping on a cut
      cx.globalCompositeOperation = 'destination-out';
      for (var fr = 0; fr < 40; fr++) { var fy0 = T.centre(gx0 + xEnd, y0) - W / 2 + fr * W / 40, fx = xEnd - 70 + 60 * hash(fr * 13 + seed);
        var eg = cx.createLinearGradient(fx, 0, fx + 70, 0); eg.addColorStop(0, 'rgba(0,0,0,0)'); eg.addColorStop(1, 'rgba(0,0,0,1)');
        cx.fillStyle = eg; cx.fillRect(fx, fy0 - 2, 260, W / 40 + 4); }
      cx.globalCompositeOperation = 'source-over';
    }
    // lit edge on the top face
    cx.beginPath();
    for (var e = 0; e < top.length; e++) { if (e === 0) cx.moveTo(top[e][0], top[e][1] + 1); else cx.lineTo(top[e][0], top[e][1] + 1); }
    cx.strokeStyle = 'rgba(255,236,200,0.28)'; cx.lineWidth = 1.2; cx.stroke();
    cx.restore();
    // 4. frayed end: threads splay past the cut
    if (o.end != null) {
      for (var f = 0; f < 46; f++) {
        var fy = T.centre(gx0 + xEnd, y0) + (hash(f * 31 + seed) - 0.5) * W * 0.8;
        var len = 30 + 90 * hash(f * 17 + seed);
        cx.beginPath(); cx.moveTo(xEnd - 10, fy);
        cx.bezierCurveTo(xEnd + len * 0.3, fy + (hash(f + 5) - 0.5) * 20, xEnd + len * 0.7, fy + (hash(f + 9) - 0.5) * 40, xEnd + len, fy + (hash(f + 13) - 0.3) * 50);
        cx.strokeStyle = 'rgba(176,164,140,' + (0.25 + 0.35 * hash(f * 3)) + ')'; cx.lineWidth = 0.8; cx.stroke();
      }
    }
    // 5. tags pinned to the tape: kraft card on a thread, a hole, a lit edge
    (o.tags || []).forEach(function (tg, i) {
      var g = gx0 + tg.x, c = T.centre(g, y0), hw = T.halfWidth(g, W);
      var ang = (hash(Math.round(g) + seed) - 0.5) * 0.5 - 0.12;
      var px = tg.x, py = c - hw * 0.2;
      cx.save(); cx.translate(px, py); cx.rotate(ang);
      // thread to the pin
      cx.beginPath(); cx.moveTo(0, -6); cx.quadraticCurveTo(6, 12, 2, 26);
      cx.strokeStyle = 'rgba(210,200,180,0.7)'; cx.lineWidth = 1; cx.stroke();
      // tag shadow
      cx.save(); cx.filter = 'blur(10px)'; cx.fillStyle = 'rgba(3,4,8,0.55)';
      cx.fillRect(-14, 30, 46, 74); cx.restore();
      var w = 44, h = 72;
      cx.beginPath();
      cx.moveTo(-w / 2 + 10, 24); cx.lineTo(w / 2 - 10, 24); cx.lineTo(w / 2, 34); cx.lineTo(w / 2, 24 + h);
      cx.lineTo(-w / 2, 24 + h); cx.lineTo(-w / 2, 34); cx.closePath();
      var lt = lampAt(lamp, px, py + 50);
      if (tg.kind === 'hollow') {
        cx.fillStyle = '#262A31'; cx.fill();
        cx.strokeStyle = '#6EA5FF'; cx.lineWidth = 2; cx.stroke();
      } else {
        var gr = cx.createLinearGradient(w / 2, 24, -w / 2, 24 + h);
        var k1 = Math.round(120 + 70 * lt), k2 = Math.round(70 + 40 * lt);
        gr.addColorStop(0, 'rgb(' + k1 + ',' + Math.round(k1 * 0.78) + ',' + Math.round(k1 * 0.55) + ')');
        gr.addColorStop(1, 'rgb(' + k2 + ',' + Math.round(k2 * 0.76) + ',' + Math.round(k2 * 0.54) + ')');
        cx.fillStyle = gr; cx.fill();
        cx.strokeStyle = 'rgba(255,232,190,0.35)'; cx.lineWidth = 1; cx.stroke();
      }
      cx.beginPath(); cx.arc(0, 36, 4, 0, Math.PI * 2);
      cx.fillStyle = 'rgba(8,8,10,0.9)'; cx.fill();
      cx.strokeStyle = 'rgba(210,190,150,0.8)'; cx.lineWidth = 1.4; cx.stroke();
      cx.restore();
    });
    return {
      top: function (x) { var gx = gx0 + x; return T.centre(gx, y0) - T.halfWidth(gx, W); },
      bottom: function (x) { var gx = gx0 + x; return T.centre(gx, y0) + T.halfWidth(gx, W); },
      centre: function (x) { return T.centre(gx0 + x, y0); }
    };
  };

  global.AKTAPE = T;
})(window);
