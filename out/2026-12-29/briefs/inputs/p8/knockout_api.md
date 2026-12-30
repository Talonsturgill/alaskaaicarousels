# Knockout v2 and the raised plate: assets/js/akwaterline.js (round 2, 2026-12-30)

Proven on slide 01 (out/2026-12-29/slides/slide-01.html, the "round 2: three layers" block). The
module change is live for every slide that loads akwaterline.js.

## Why v1 read as a dark plate

v1 cleared each line box plus a wide halo to bare sea. Bare sea is darker than a field of silver
grooves, so the cleared area read as a box. It also punched whatever canvas it was given, which
on 03 and 04 included the land plate (dark blobs on land).

## The rule

The mask only ever THINS OR ERASES STROKES: grooves, stipple, burin or hachure lines, the coast
stroke, and the gold isoline via SVG. NEVER apply it to a land plate, a sea plate or any fill.
Paint nothing under type, footers, the scale bar or the needle: no pill, disc or box. Where type
sits on bright land, move the type or the chart. Don't add a plate.

## API

```js
const KO = WL.koMask(rects, { seed: SEED });  // 2x canvas, alpha = erase amount 0..1
WL.koApply(strokeCanvas, KO);                 // destination-out; optional 3rd arg strength k (default 1)
const url = WL.koSvg(svg, KO);                // 'url(#akkoN)'; set it as mask on an SVG stroke
goldPath.setAttribute('mask', url);
WL.knockout(canvas, rects, o)                 // = koApply(canvas, koMask(rects, o)); returns KO
```

`rects` work as before: `WL.lineRects(sel, gap)` and `WL.rectsOf(sel).map(r => r.concat([gap]))`.
A rect owned by a `.t` element becomes that element's glyphs. Any other rect (needle, scale bar,
legend frame) becomes a soft, noisy ellipse that is thinned but never cleared.

How the erase is built, per text line, from the glyphs:
- core: glyphs dilated by `core(fs)` = clamp(3 + 0.07 fs, 4, 16) px, erased fully;
- thin: glyphs dilated by core + 0.55 feather, then blurred, with feather(fs) = clamp(10 + 0.2 fs,
  14, 44) px. Two octaves of seeded value noise break the edge. This zone is erased only up to
  `thin` (0.72), so the grooves fade toward the type and keep some tone;
- shapes: non-text rects get an ellipse (rect plus gap/2) blurred 18 device px, erased up to
  `shapeThin` (0.5).

Options: `{ thin: 0.72, shapeThin: 0.5, irregular: 0.5, seed, core: fs => px, feather: fs => px,
glyphs: true }`. For needles and scale bars, pass small rects (needle about 60 x 80, the bar's own
12 px height) with gap 4.

## Layering pattern (slide 01)

```js
const mkC = () => { const c = document.createElement('canvas'); c.width = 2160; c.height = 2700;
  const x = c.getContext('2d'); x.setTransform(2, 0, 0, 2, 0, 0); return [c, x]; };
const [gv, gx] = mkC(), [cs, csx] = mkC();        // grooves, coast stroke
WL.grooves(gx, F, {...});
const plate = WL.relief(F, {...});                // land: never masked
/* coast stroke and point markers into csx */
const KO = WL.koMask(reserves, { seed: SEED });
WL.koApply(gv, KO); WL.koApply(cs, KO);
WL.shadowCut(gv, plate, { off: 7, blur: 12, k: 0.6 });   // grooves thin under the plate's shadow
WL.seaPlate(cx, {...});
cx.save(); cx.setTransform(1,0,0,1,0,0); cx.drawImage(gv, 0, 0); cx.restore();
WL.raise(cx, plate, { off: 7, blur: 12, drop: 0.85, ambient: 0.3, rim: 1.3, rimLit: 0.6, rimLee: 0.7 });
cx.save(); cx.setTransform(1,0,0,1,0,0); cx.drawImage(cs, 0, 0); cx.restore();
cx.setTransform(2,0,0,2,0,0); AKPOST.grade(cx, {...});
/* after the grade */ WL.gold(svg, d, {...}).setAttribute('mask', WL.koSvg(svg, KO));
```

## Other module additions this round

- `WL.raise(ctx, plate, o)`: ambient, a drop shadow `off` px toward 135 degrees, the plate, then
  crisp one-sided rims cut from the plate's own silhouette: a lit lip on the northwest faces and
  a dark lee rim on the southeast. Replaces `WL.lift` where the land must lift (WL.lift is
  unchanged).
- `WL.shadowCut(grooves, plate, o)`: thins the grooves under the shadow's footprint.
- `WL.neatline(svg, proj, { ..., field: F, landGap: 7 })`: the rule and its ticks break wherever
  land lies within landGap px. Pass `field` on every slide: the neatline must not draw over land.
- `WL.islandRings(F, pt, v, { keep: (x, y) => bool })`: a cut the flood never crosses, for an
  island the z7 DEM fuses to its neighbour. Slide 01 uses `keep: lon > -167.93` (Umnak Pass).
  Return all rings (no inRing filter) to get the isoline's holes in wide bays, and cut them from a
  band.

## Additions, later in round 2

- `koMask(rects, { lineBox })`: on by default. Each character's own line box, padded 0.12 x font size
  above and below, joins the thin zone, so the strip between the cap line and the top of the line box
  (and the descender strip) thins with the glyphs. qa's canvas-mark check measures whole line boxes,
  and grooves crossing that strip were what failed it. Pass `lineBox: false` to switch it off.
- `WL.raise(ctx, plate, { mask })`: give it a koMask and the lit and lee rims are thinned under type
  the same way the grooves are. The plate itself is never erased, because erasing land shows darker sea,
  which is a plate. Where land sits under a text line, move the text or the land (04 lifted its kicker
  and headline and narrowed the headline box to 812 px).
- `WL.field(..., { fillKm2 })`: sea holes smaller than fillKm2 that land fully encloses become 1 m
  land, so lakes and lagoons don't ring with waterlines. The fill is returned as `filled`.
