/* Plumbing shared by the December 6th films. No look lives here: every film brings its own
   type, palette, layout and canvas scene. This file only knows about time.

   The renderer injects window.TIMING = {beats:[{start,end,vs,ve}], endStart, total} and
   window.CREDIT = ["line", ...] before the page loads, then calls window.renderAt(seconds)
   once per frame. Nothing here reads a clock, so a frame is a pure function of t. */
(function () {
  const K = {};
  K.W = 1080; K.H = 1920;
  K.T = window.TIMING || { beats: [{ start: 0, end: 4, vs: 0.3, ve: 3.4 }], endStart: 4, total: 7 };
  K.CREDIT = window.CREDIT || [];
  K.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  K.lerp = (a, b, t) => a + (b - a) * t;
  K.p = (t, a, b) => K.clamp((t - a) / (b - a));
  K.out3 = x => 1 - Math.pow(1 - x, 3);
  K.out5 = x => 1 - Math.pow(1 - x, 5);
  K.inOut = x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
  K.back = x => { const c = 1.70158, d = c + 1; return 1 + d * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  K.rng = seed => () => { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r; return ((r ^ (r >>> 14)) >>> 0) / 4294967296; };
  K.beat = i => K.T.beats[Math.max(0, Math.min(K.T.beats.length - 1, i))];
  K.beatAt = t => { let k = 0; K.T.beats.forEach((b, i) => { if (t >= b.start) k = i; }); return k; };
  /* seconds since beat i began (negative before it) and its eased entrance 0..1 over d seconds */
  K.since = (t, i) => t - K.beat(i).start;
  K.enter = (t, i, d = 0.6, delay = 0) => K.out3(K.p(t, K.beat(i).start + delay, K.beat(i).start + delay + d));
  K.fmt = n => Math.round(n).toLocaleString('en-US');

  const wired = [];
  K.wire = () => {
    document.querySelectorAll('[data-beat]').forEach(el => {
      const i = +el.dataset.beat, b = K.beat(i), voice = Math.max(b.ve - b.vs, 0.5);
      const at = +(el.dataset.at || 0);
      const show = b.vs - 0.18 + at * voice;
      const last = el.dataset.until === 'end' ? K.T.endStart : K.beat(i + +(el.dataset.hold || 0)).end;
      wired.push({ el, show, hide: last, kind: el.dataset.in || 'rise', d: +(el.dataset.d || 0.5) });
    });
  };
  K.update = t => {
    for (const w of wired) {
      const e = K.p(t, w.show, w.show + w.d), x = K.p(t, w.hide - 0.24, w.hide);
      const s = w.el.style;
      if (e <= 0 || x >= 1) { s.visibility = 'hidden'; continue; }
      s.visibility = 'visible';
      const ee = K.out3(e), o = ee * (1 - x);
      s.opacity = o.toFixed(3);
      if (w.kind === 'rise') s.transform = `translateY(${((1 - ee) * 46 - x * 18).toFixed(2)}px)`;
      else if (w.kind === 'drop') s.transform = `translateY(${(-(1 - ee) * 46).toFixed(2)}px)`;
      else if (w.kind === 'left') s.transform = `translateX(${(-(1 - ee) * 70).toFixed(2)}px)`;
      else if (w.kind === 'right') s.transform = `translateX(${((1 - ee) * 70).toFixed(2)}px)`;
      else if (w.kind === 'pop') s.transform = `scale(${(0.72 + 0.28 * K.back(e)).toFixed(4)})`;
      else if (w.kind === 'wipe') { s.opacity = (1 - x).toFixed(3); s.clipPath = `inset(0 ${((1 - K.out5(e)) * 100).toFixed(2)}% 0 0)`; }
      else if (w.kind === 'fade') s.transform = 'none';
    }
  };

  /* The sign-off. Colours and type come from the film's own CSS (#end rules). */
  K.buildEnd = () => {
    const end = document.createElement('div');
    end.id = 'end';
    end.innerHTML = `<div class="end-mark"><svg viewBox="-24 -24 48 48" width="62" height="62"><polygon
      points="0,-22 6.2,-6.2 22,0 6.2,6.2 0,22 -6.2,6.2 -22,0 -6.2,-6.2"/></svg><span>ALASKA.AI</span></div>
      <div class="end-site">alaskaaihq.com</div>
      <div class="end-credit">${K.CREDIT.map(l => `<div>${l}</div>`).join('')}</div>`;
    document.body.appendChild(end);
    K.endEl = end;
  };
  K.updateEnd = t => {
    const e = K.p(t, K.T.endStart - 0.05, K.T.endStart + 0.5), s = K.endEl.style;
    if (e <= 0) { s.visibility = 'hidden'; return 0; }
    s.visibility = 'visible'; s.opacity = K.out3(e).toFixed(3);
    const kids = K.endEl.children;
    for (let i = 0; i < kids.length; i++) {
      const k = K.out3(K.p(t, K.T.endStart + 0.15 + i * 0.18, K.T.endStart + 0.75 + i * 0.18));
      kids[i].style.opacity = k.toFixed(3);
      kids[i].style.transform = `translateY(${((1 - k) * 26).toFixed(2)}px)`;
    }
    return K.out3(e);
  };

  K.ready = async () => {
    await document.fonts.ready;
    const fams = new Set();
    document.querySelectorAll('*').forEach(el => fams.add(getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g, '').trim()));
    await Promise.all([...fams].flatMap(f => [400, 500, 600, 700, 800, 900].map(w => document.fonts.load(`${w} 40px "${f}"`).catch(() => 0))));
    await document.fonts.ready;
  };
  window.K = K;
})();
