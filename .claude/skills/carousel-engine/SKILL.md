---
name: carousel-engine
description: Render engine + QA harness for Alaska.Ai LinkedIn carousel slides. Turns per-slide HTML/CSS/SVG/Canvas art into exact 1080x1350 PNGs (2x scale), a vector-text PDF for LinkedIn upload, feed-size thumbnails, and a contact sheet — with objective machine QA (render errors, missing fonts, clipped/offscreen/tiny text, contrast estimates, safe-zone violations). Use whenever building or reviewing carousel slides. The engine is a HARNESS, not a template — every deck's art is bespoke code written per run.
---

# carousel-engine — render + QA harness

The quality layer is fixed; the art is not. Slides are hand-coded HTML files
(one per slide) using any mix of CSS, SVG, Canvas 2D, D3, and the committed
art libraries. This engine renders them deterministically, checks them
objectively, and assembles the deliverables.

## Pipeline (per run)

```bash
bash .claude/skills/carousel-engine/bootstrap.sh          # once per session; installs pip deps

# 1. write slides to      out/<run>/slides/slide-01.html ... slide-NN.html
python .claude/skills/carousel-engine/render.py \
    --slides-dir out/<run>/slides --out-dir out/<run>/render        # PNGs + render_report.json
python .claude/skills/carousel-engine/qa.py --render-dir out/<run>/render   # machine_qa.json, exit!=0 on FAIL
python .claude/skills/carousel-engine/assemble.py \
    --slides-dir out/<run>/slides --render-dir out/<run>/render \
    --out-dir out/<run>/final                                      # carousel.pdf (VECTOR text) + contact sheet + thumbs
# the PDF's document title comes from out/<run>/copy.json's `document_title`;
# --title is a fallback for decks with no copy.json, and loses to copy.json
```

Prove the deck is bespoke before shipping it:

```bash
python scripts/bespoke_check.py --slides-dir out/<run>/slides
```

"The engine is a HARNESS, not a template" was true and unmeasured until
2026-08-05, when a run shipped nine slides at 0.940 median pairwise art-code
similarity (bespoke reference: 0.049) and justified it in its own storyboard.
The gate measures the outcome, not the method, so generating the HTML is still
fine and nine frames sharing one drawing function is not.

Re-render only fixed slides with `--only 3,7`. Read every report; never ship a
FAIL. `qa.py` warnings are advisories for the pixel critics, not free passes.

`--only` is a sharp tool. render.py records the SHA1 of the source that made
each PNG, prints `STALE:` for any slide whose file has changed since, and qa.py
**FAILS** that slide, because a PNG that no longer matches its HTML sends a
reviewer a picture that does not exist. Run No.33 applied two repairs to source
and then re-rendered a different subset, so both were silent no-ops and the flow
critic reviewed the pre-repair contact sheet and reported both repairs as still
broken. The remedy is always the same, re-render the slide and re-run qa.

Since 2026-09-29 `--only` applies that remedy itself: any slide whose existing
PNG is already stale (its HTML or a committed asset it loads has changed, by the
same hash arithmetic) is added to the list, and render.py prints which slides it
added and why. After editing a shared helper in `assets/js/`, `--only 3` renders
every frame that loads it. `--only-exact` renders the literal list; qa.py still
FAILs whatever it left stale.

Since 2026-11-17 a full render needs no hand batching. render.py relaunches its
browser every `--recycle-every` slides (default 3, the batch that stayed clean
after No.114's nine-slide exit 137; 0 turns it off), and early when MemAvailable
drops under 1.5 GB. A browser or renderer that dies during a slide gets one
retry on a fresh browser, recorded as `crash_retry` (qa.py WARNs on it). Every
record carries `mem` (MemAvailable before the slide, and the peak PSS of the
render's process tree), and the status line prints it, so the next spike can be
traced to its slide. Measured on No.117's nine frames in one call: 1.6 GB peak.

## Slide HTML contract

- One file per slide: `slide-01.html`, `slide-02.html`, ... Design for the
  viewport: exactly **1080x1350 CSS px**. `margin: 0`; nothing may scroll.
- Reference committed assets ONLY via the `@@ASSETS@@` token (the engine
  resolves it to an absolute `file://` path):
  ```html
  <link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css">
  <script src="@@ASSETS@@/js/noise.js"></script>      <!-- AK.simplex2/fbm2/warp2/rng -->
  <script src="@@ASSETS@@/js/aktype.js"></script>      <!-- AK.fitText display fit-to-box -->
  <script src="@@ASSETS@@/js/aklabel.js"></script>     <!-- AK.canvasLabel knockout-plate labels -->
  <script src="@@ASSETS@@/js/ak3d.js"></script>        <!-- AK3D software 3D renderer -->
  <script src="@@ASSETS@@/js/zdog.min.js"></script>    <!-- Zdog pseudo-3D (no GPU) -->
  <script src="@@ASSETS@@/js/d3.v7.min.js"></script>
  <script src="@@ASSETS@@/js/topojson-client.min.js"></script>
  ```
  Geodata via `fetch("@@ASSETS@@/geo/alaska-state.geo.json")` (boroughs,
  us-states, world-land, alaska-places also available). **NO external URLs,
  no CDNs, no Google Fonts** — render.py rejects any `http(s)://` reference.
- **A slide can't share code with a sibling file.** render.py copies each
  resolved slide into `<out>/.resolved/`, so a relative `<script src>` or
  `import` of a file next to the slide reaches nothing. Code two frames need
  is a classic script under `assets/js/`, loaded via `@@ASSETS@@` (No.74 wrote
  one ring engraver inline twice for this reason; it is now
  `AKENGRAVE.create().lathe()`).
- **Async art must gate the screenshot**: set
  `window.renderReady = new Promise(resolve => { ...draw, then resolve() })`.
  The engine awaits it (30s cap). Without it you get a 400ms grace only.
  A LONG SYNCHRONOUS DRAW (a raymarch, a per-pixel field) holds the page's
  load event wherever it starts before a yield, and page.goto times out on it
  (No.77, No.78). Measured 2026-10-06: a block at the top of a script FAILS,
  a block straight after `await load` ALSO fails (it runs in the load
  continuation); `await load`, then `await new Promise(r => setTimeout(r, 0))`,
  then the block, then resolve with no further await, PASSES. render.py prints
  this remedy under a load timeout. `--timeout` is MILLISECONDS (it refuses a
  value under 1000) and bounds the page load only, never the 30s cap.
- **Canvas = 2x backing store.** Any `<canvas>` styled at `W x H` CSS px must
  have `canvas.width = W*2; canvas.height = H*2; ctx.scale(2,2)`. Screenshots
  are taken at deviceScaleFactor 2 and the PDF embeds the canvas bitmap — a
  1x canvas ships blurry.
- **Text is HTML/SVG, never canvas.** Canvas text rasterizes in the PDF;
  HTML/SVG text stays vector, survives LinkedIn's recompression, and feeds
  LinkedIn's semantic ranker + accessibility mode. Draw art on canvas; set
  type in DOM/SVG layers above it.
- Mark intentionally-tiny or bleeding text (footers, coordinates, watermark
  type used as texture) with `data-decorative` so QA doesn't flag it:
  `<div data-decorative class="coords">61°13'N</div>`
  Both `data-decorative` and `data-overlap-ok` inherit to descendants.
  `data-decorative` exempts type from the SIZE, CONTRAST and unsized-type
  floors. Since 2026-09-03 it does NOT exempt it from the text-collision
  gate: a decorative slug printed through a page counter is the same
  overprint the scoring rubric hard-fails, and run No.49 lost two scoring
  rounds to that disagreement. Deliberate layering is `data-overlap-ok`,
  which is a different attribute and still demotes the FAIL to a WARN.
- **Two strings on one line may not share a column** (2026-09-07). The
  collision gate above needs the overprint to cover 30 percent of the smaller
  line box, and the failure this studio actually ships is a few characters: a
  label's last glyphs inside the rail's mono column, a value column
  right-aligned onto the longest of four names
  (`LEISNOI PROFESSIONAL SERVICESHQ003425CE092`, run No.53, which capped two
  scoring rounds, one of them created by the repair to the other). qa.py now
  also **FAILS** any two text boxes that share at least half the shorter one's
  height and at least 4px of column, which is what being on one line and in one
  column means; stacked blocks with tight leading never do both.
  `data-overlap-ok` demotes it, `data-decorative` does not.
  AND THE SAME TEST ON CANVAS TYPE, which had no collision gate at all before
  this: render.py measures every `fillText`/`strokeText` ink box with
  `measureText`'s `actualBoundingBox*` (which carry `textAlign` and
  `textBaseline` already), so two canvas strings are now intersected exactly
  like DOM line boxes. Identical strings never collide with each other, since
  drawing the same text twice is how a halo or a knockout pass is done, and
  only strings on the same canvas are compared. Reconstruction:
  `python tests/overprint_verify.py`.
  AND CANVAS TYPE AGAINST DOM TYPE, the mixed pair (2026-09-13). All three
  tests above compare like with like, and the pair this house actually ships is
  an instrument label drawn on canvas beside copy set in the DOM. Run No.58
  drew `100 MW` ROTATED up its megawatt rail, moved a DOM unit guard back into
  that column in a round-two repair, and destroyed the deck's one load-bearing
  number with every gate green; the scorer capped the round at 6.9. render.py
  now records each drawn string's ink box as a QUAD through the whole
  transform, so a rotated label has honest geometry, and qa.py **FAILS** when
  that polygon overlaps a DOM line's EM BOX (the line rect minus its
  half-leading) by 30 percent of the smaller box or by 40 square px of glyph on
  glyph. `data-overlap-ok` demotes it. Measured over 136 shipped slides it
  fires on none of them.
- **Display type breaks where the sense breaks** (2026-09-13). render.py
  reports `line_text`, the words on each rendered line, found by bisecting a
  Range against `getClientRects()`, and qa.py WARNs when display type
  (40px and up, two lines or more) leaves an article, conjunction or
  preposition hanging at a line end, strands a two or three letter word there,
  or breaks inside a word on two consecutive lines
  (https://24ways.org/2013/run-ragged/). `AK.fitText` honours an authored
  `<br>` and soft-wraps everything else, so the repair is a `<br>` before the
  word the warning names. Reconstruction: `python tests/line_text_verify.py`.
- **Plates are sized from the MEASURED string, never a guessed constant**
  (2026-07-29): JetBrains Mono at 24px with 0.10em tracking advances exactly
  16.8px per character; hand-sizing at the eye's estimate of ~14 loses about
  three characters in twenty. render.py now measures every SVG `<text>` against
  the `<rect>` painted under it and qa.py FAILS three cases: the label spilling
  past its plate, an opaque `<rect>` appended AFTER it (SVG has no z-index,
  only document order), and an opaque DOM element composited above the whole
  `<svg>`. Six labels shipped off their own plates through two scoring cycles
  before this existed, because every gate inspected DOM text only.
- **A slide MAY declare what its art says without words** (2026-07-29), on
  `<body>`, and the engine will measure whether that survives to feed scale:

  ```html
  <body data-encodes='[{"claim":"material change at hour 7", "reads":"differ",
                        "a":[[732,1052,82,98]], "b":[[736,500,74,540]]}]'>
  ```

  Regions are `[x,y,w,h]` in CSS px (a CSS selector string also works). qa.py
  reports, per declaration, the CIELAB distance and rank separability between
  the two populations AT 432px WIDE, plus how much of each region is visible
  art rather than furniture. Whether the encoding WORKS is still a
  MEASUREMENT and not a gate: two candidate quality thresholds were calibrated
  against a real known-bad and a real known-good and both came out backwards
  (see `encoding_reads` in qa.py). Read the numbers, do not trust a rule
  drawn through them, and do not add one without showing it separates a
  known-bad from a known-good on real renders.
  **`reads` is REQUIRED (2026-08-08) and two things about it DO fail.** It is
  `"differ"` (the two regions must be tellable apart) or `"same"` (an absence
  or sameness claim). A declaration that omits it FAILS, because a probe that
  states no direction is a number nobody can be wrong about; and a `"differ"`
  whose regions are **under 4.0 dE apart** at feed scale FAILS, because at that
  distance the probe is measuring the same thing twice. Neither is a judgment
  of the art. **MEASURE THE RECTS OFF THE RENDERED PNG, NEVER OFF THE
  STORYBOARD'S CAMERA ARITHMETIC.** Run No.29 computed both probe boxes from
  the camera maths on slides 05 and 06, they landed on empty water ~300px left
  of where the aperture actually drew (declared x=188, actual x=468, verified
  by block-scanning the shipped PNG), the deck's central wordless claim
  reported dE 0.9 and the deck's own build gate gated nothing. The light was
  never the problem: measured on the true rect the same declaration reads
  dE 89.9. The same run had already burned one probe pair earlier the same way,
  reporting the DARK frame as brighter than the lit one. Open the PNG, find the
  feature, then write the numbers. The floor is fitted over all 19 declarations
  in `runs/*/machine_qa.json`; sameness claims are not gated because the corpus
  has no known-bad to fit against.
- **A contact shadow must have something to subtract from** (2026-08-05), and
  a slide that declares one gets measured on it:

  ```html
  <body data-contacts='[{"what":"the shut block on the table",
                         "shadow":[[236,1178,608,30]],
                         "ground":[[236,1248,608,30]]}]'>
  ```

  **PUT IT IN THE MARKUP, NOT IN THE SCRIPT** (2026-09-09). `data-contacts`,
  `data-scale`, `data-encodes` and `data-ink` go on the `<body>` TAG as literal
  attributes.
  Setting them with `document.body.setAttribute(...)` at the end of
  `renderReady` looks equivalent and is not: render.py reads the live dom, so
  qa.py measures them either way, but `dossier_check.py` runs BEFORE any render
  and reads the tag out of the source, so a runtime write is invisible to it
  and to its JSON parse check. Run No.54 wrote four that way, and the render
  report carried the contacts while dossier_check failed all four slides for
  declaring nothing. Both tools were right; only the markup is a surface both
  can read. dossier_check now names the runtime write instead of guessing.
  And if you generate the attribute with `json.dumps`, the argument is
  `separators=(',', ':')`. The second element is the KEY separator, so
  `(',', ' ')` writes `{"what" "x"}` and every one of your declarations
  silently stops parsing; the same run did it to four attributes in one pass.

  Do not compute those rects off camera arithmetic; MEASURE them off the
  render with `scripts/contact_probe.py` (2026-08-26). It profiles the object's
  own base line at qa.py's feed width in qa.py's colour space, finds the cast
  trough and the lit-pool peak, and prints the entry to paste:
  `--render-dir <render> --slide N --base cx,cy` to propose one,
  `--slides-dir <slides> --verify` to read back what a built deck declares.
  It reads render_report.json's text line boxes and never proposes a rect on
  the slide's own type (2026-11-01: No.102 slide 06's ground landed in a
  numeral twice).

  **The pair has to sit on the same piece of ground** (2026-09-06). There is
  no upper bound on dL and there will not be one, but the two rects must be
  within `qa.CONTACT_PAIR_SPAN` (96 design px) of each other, which is the
  window contact_probe already searches for the pool and the width technique
  94a gives a pool. Beyond it qa.py WARNs, because at that reach the number is
  as easily the scene's own lighting falloff as it is a shadow: run No.52
  passed a rect sitting on a camera's dark mount plate at dL 55, and a pair
  straddling 115 px of open sediment at dL 25. If there is no lit ground
  within 96 px of the foot, the pool was drawn no wider than the object and
  the fix is to WIDEN THE POOL, never to reach further for something bright.

  Same rect grammar as `data-encodes`. qa.py takes the median CIELAB L* of
  each region AT 432px WIDE and **FAILS below 4.0 L\* of separation**, WARNs
  below 8.0. OPT-IN like the encoding contract, but unlike it this one is a
  GATE, because the question is one-dimensional and the slide asked it itself:
  a FAIL is the slide contradicting its own declaration, not a taste call.
  DECLARE IT ON EVERY OBJECT THE DOSSIER SAYS SITS ON SOMETHING. Run No.26
  built the two-part shadow exactly as specified, in `#1A0F08` at alpha 0.55,
  on a table already rendering near `#0B0906`; the composite is a **1.2 L\***
  change, four pixel critics returned `contact_edge_reads: no`, and machine QA
  passed the deck with zero fails. The fix is never a stronger shadow, it is a
  LIT GROUND: put a warm pool of light under where the object sits, then cast
  into it. The same run's slide 04, whose bar shadows the critics called
  convincing, measures 8.1. Related and not gated: a silhouette stroke on a
  LIGHT object must be outside-aligned onto the dark side, because a centred
  stroke puts half its width on paper it matches.
- **A geometry helper contributes a subpath and never calls `beginPath()`**
  (2026-09-09). The house draws an attached cast, and reserves type, with the
  same idiom: a full-frame rect, then the shape, then an even-odd clip, so the
  shape is a HOLE in everything.

  ```js
  cx.beginPath(); cx.rect(0, 0, W, H);   // everything...
  sheetPath(cx);                          // ...except this
  cx.clip('evenodd');
  ```

  `beginPath()` throws the current path away. Run No.54 refactored four slides'
  cockled sheet outline onto a shared `sheetPath()` that opened with
  `cx.beginPath()`, the full-frame rect vanished, the clip became the sheet
  rather than everything-but-the-sheet, and four casts were drawn INSIDE their
  own sheets where the sheet's fill covered them. Every render succeeded and
  every frame looked plausible, because a missing shadow is an absence and not
  an artefact. render.py now watches for it and qa.py **FAILS** a full-frame
  path discarded before anything painted from it, and WARNs on any other.

  **And even-odd cannot reserve overlapping boxes** (2026-09-09, same run). A
  region covered by the outer shape plus TWO reserve rects has three crossings,
  which is odd, which is inside again, so the art paints straight back into the
  reserve exactly where two reserved elements touch. No.54's slide 02 reserved
  a hanging subsection letter and the quotation beside it, their boxes
  overlapped by 25px, and the set lines through the gap read as a broken glyph
  at the slide's own focal point; qa.py called it "busy art under text", which
  is the right flag with the wrong cause. Either merge the two rects, or draw
  the art to a scratch canvas and punch the reserves out with
  `globalCompositeOperation = 'destination-out'`, which is order-independent
  and does not care how the boxes overlap. qa.py WARNs on the overlap and
  prints both rects. Reconstruction: `python tests/clip_reserve_verify.py`.

  **And the punch is a BLURRED RECTANGLE, never a radial gradient**
  (2026-09-10). A radial punch cannot reserve a long box: its outer radius is
  half the box's longest side, so on a 900px line of type the circle has faded
  to nothing well before the ends of the line and the field stays over the
  first and last words while the middle is cleanly reserved. qa.py reports that
  as a worst-point contrast failure against a HEALTHY box mean, and now names
  the cause when the two ends of a long line are its worst cells. Run No.55
  inherited the radial form on two slides and both findings died on this one
  change:

  ```js
  const off = AKENGRAVE.drawOffscreen(W, H, g => { /* the field */ });
  AKENGRAVE.punchReserves(off.getContext('2d'),
                          AKENGRAVE.boxesFor('[data-reserve]'), {blur: 9});
  cx.drawImage(off, 0, 0, W, H);
  ```

  A rect follows the SHAPE of the thing being reserved, so a wide headline and
  a small mono stamp are both covered end to end, and the blur keeps the burin
  fade the gradient was there to provide. `ctx.filter` applies PER DRAW OP, so
  punch once on the offscreen canvas and never inside a stroke loop.
  Reconstruction: `python tests/reserve_punch_verify.py`.

  **A canvas blur is in BITMAP px, so that `blur: 9` is a 4.5 px feather**
  (2026-10-21, weekly pass). Chromium applies `ctx.filter`'s blur (and
  `shadowBlur`) without the transform, so on a 2x canvas every blur radius a
  slide or helper types is half its width in design px. That was half the
  cause of the slab reserves of No.89 to No.92, four decks in a row, each fixed
  by hand at about a 20 design px sigma. For a reserve under type on textured
  art use `AKPOST.reserve(cx, rects, {color: <ground>})` (or `{erase: true}`
  on an offscreen field): its `feather` is a design px sigma, default 20, and
  it pads the rects so the type sits at the 90 percent contour. Anywhere else
  you write `ctx.filter = 'blur(Npx)'` on a scaled context, multiply N by the
  scale. Measured: `python tests/akpost_reserve_verify.py`.
- **A mark on a measured axis is a quantity, whatever it was drawn for**
  (2026-08-16). If a POSITION in the artwork carries a number (a money rail, a
  timeline, a bar baseline, a dated span), the slide declares the scale and
  enumerates every mark inside the strip that scale owns:

  ```html
  <body data-scale='[{"what":"the award rail","axis":"x","unit":"dollars",
                      "from":[80,0],"to":[1000,272174856],
                      "band":[1150,1172],
                      "marks":[{"at":95,"means":"the first Friday, $4.5M"},
                               {"at":249,"means":"$50M"}]}]'>
  ```

  `from`/`to` are `[design px, value]`, `band` is the strip across the axis the
  scale owns, and every mark drawn in it is listed with what it means. qa.py
  FAILS on a mark that declares no meaning, on a mark outside its own span, and
  on any run of ink in the band, at least as strong as the weakest mark you
  declared, that you did not declare, printing the VALUE its position reads as.
  Run No.35 did this defect twice in one deck through every green gate: three
  gold place ticks under a rail whose x means dollars (three REGIONS printed at
  three dollar positions), and thirteen division ticks implying twelve months
  across a ten-month budget period. Two pixel critics caught them by reading.
  There is no such thing as a decorative tick on a measured axis: give the mark
  a meaning, or draw it outside the band.
- **A COLOUR LAW IS A CLAIM ABOUT THE FRAME, SO DECLARE IT PER FRAME**
  (2026-09-12). When a deck gives a hex a meaning, each slide says which
  law-bearing inks it promises the reader and which the law forbids it:

  ```html
  <body data-ink='[{"hex":"#FFC72C","means":"what the record knows","state":"present"},
                   {"hex":"#7D8F94","means":"what it does not","state":"absent"}]'>
  ```

  `state` is `present` or `absent`; `means` travels into the failure text, and
  must carry NO apostrophe (it would end the attribute). Optional `min_px` sets
  the thin-mark floor in native px^2 (default 120). qa.py then judges each
  half where that half can actually answer:
  - an `absent` ink is judged AT THE BRUSH, by a census of every colour any
    canvas fill, stroke, canvas-text op, gradient stop, DOM text node, SVG
    shape, or visible CSS box paint (`css-border`, `css-outline`, `css-bg`:
    a drawn border side, an outline, a background colour, since 2026-09-30)
    actually carried. A FAIL names the kind, the literal and the op count. NOT
    read: colours inside a background-image gradient and box-shadow colours, so
    a law-bearing mark never lives there.
  - a `present` ink is judged AT THE FRAME: FAIL if no brush ever carried it,
    FAIL if brushes carried it and the render holds ZERO pixels of its hue
    family, WARN under the floor with the arithmetic at feed and thumb size.

  Why both: run No.57's deck rested on gold meaning what the record knows,
  broke that three ways, and passed every gate at zero fails. Gold at alpha
  0.34 over cool ice composites to a desaturated green, so pixels CANNOT see
  misused gold (measured: 81k changed pixels, zero change in gold-hued ones),
  and a sub-pixel arc means a brush census CANNOT see a mark that never drew
  (slide 03 stroked #FFC72C eight times for zero gold pixels). Near-neutral
  inks are judged at the brush only: the anti-aliased edge of every light cool
  ink passes within dE 4 of #7D8F94, so there is no pixel threshold there.
  Matching is tight on purpose, dE 2.0, because this palette holds #8FA3A8 just
  7.5 dE from #7D8F94 and they mean different things; 2.0 to 5.0 is a WARN.
- **EACH DECLARATION HAS ONE SURFACE AND THE ENGINE READS ONLY THAT ONE**
  (2026-08-27). Half of these contracts are BODY ATTRIBUTES and half are WINDOW
  GLOBALS, for historical reasons and for no better one, so check this table
  before writing one:

  | on `<body>` as an attribute | on `window` as a global |
  |---|---|
  | `data-contacts`, `data-scale`, `data-encodes`, `data-ink` | `__akAssert`, `__akMotifs`, `__akLeaders`, `__akFit` |

  A declaration on the wrong surface is not an error and does not throw. It is
  SILENCE: the gate it feeds reads "no declaration" and "nothing to judge" as
  the same thing, and the QA row still prints PASS. Run No.42 wrote three
  measured axes as `window.__akScale`, generalising from the three globals
  beside it, and the axis census never ran on three slides. Converting them
  immediately found two undeclared marks on the hero, one of them a terrain
  crest drawn fifty metres above the datum it was measured from. render.py now
  enumerates the near misses in both directions and qa.py **FAILS** on each,
  naming the contract the slide meant.
- **A leader must land on the thing it points at, and say where that is**
  (2026-08-07). EVERY drafting leader, callout rule or detail-circle tail is
  authored as a **world-coordinate polyline that terminates ON the target's own
  coordinates**, never as a fixed offset from the annotation's own centre, and
  the slide declares it:

  ```js
  var SLIVER = [BX + 2, 838];                 // the feature's own coordinates
  var leader = [[168, 884], [128, 856], SLIVER];   // bends, then the target
  window.__akLeaders = [{ target: "the 2024 sliver's dimension line",
                          at: SLIVER, to: leader[leader.length - 1],
                          from: leader[0],            // where it meets the words
                          label: "2024 SLIVER, 41 DAYS" }];   // those words
  ```

  qa.py **FAILS** when `to` and `at` are more than `LEADER_LAND_PX` (24 design
  px) apart. Opt-in like the contracts above, and like them a FAIL is the slide
  contradicting its own arithmetic. Run No.28's slide 06 shipped two detail
  circles whose leaders ran into empty void, through two pixel critics, a flow
  critic and the first scoring cycle, because their tails were
  `tail:[-70,-70,-150,-150]` from each circle's centre: the target was never
  named anywhere, so there was nothing for any reviewer or gate to check, and a
  leader stopping in void looks exactly like a leader reaching something small.
  No pixel test can settle it (the landing tick puts ink at the terminus). The
  discipline is the point: writing `at:` forces you to go find the target.
- **And it must arrive at words** (2026-08-14). `from` and `label` are
  REQUIRED on every declared leader, and qa.py **FAILS** a leader that declares
  neither, that names a label no rendered text reads, or whose label sits more
  than `LEADER_LABEL_PX` (32 design px) from where the line arrives. Run No.33
  shipped three annotation elements with no terminal value at all, S01's leader
  running off the Rhode Island ring into bare sheet, S07's dimension call
  printing none of the values its own dossier spec declared, and S08's stamp
  leader descending into empty paper. Every gate passed the deck at zero fails
  and zero warns, and the 2026-08-07 leader gate returned ok on all three,
  because all three landed on their targets perfectly and the gate could only
  see that one end. A leader is a sentence with two ends. Set the label as DOM
  or SVG text: a canvas label's existence can be confirmed but its position
  can't, so it WARNs instead of clearing the check.
- **And it must stay a pointer** (2026-09-18). The two checks above judge the
  leader's ENDS; this one judges the MARK. qa.py **WARNs** at
  `LEADER_SPAN_WARN` (360 design px, a third of the frame width) and **FAILS**
  at `LEADER_SPAN_FAIL` (540 px, half of it), measured `from` to `to`. Run
  No.62's slide 02 re-originated its leader at the disclosure line and drew a
  1,020 px hairline at 37 degrees across the lower right quadrant. Both ends
  were declared perfectly, both end checks returned ok, machine QA returned
  PASS at zero fails and zero warns, and two pixel critics and the flow critic
  read the line as A PLOTTED ROUTE on the one frame in the deck whose sentence
  is THE LENGTH IS PUBLISHED. THE ROUTE IS NOT. Past about half the frame a
  leader is the longest drawn line in the picture and the eye reads a long line
  as a thing (a road, a trajectory, a rule) before it reads it as a pointer;
  it is also a label that has left its subject's neighbourhood. Move the label,
  or drop the line and let position do the joining. For reference, No.62's one
  shipped leader spans 123 px.
- **A printed number and the geometry it names must be checkable against each
  other** (2026-08-12). Any slide that sets a MEASUREMENT in type (a dimension
  rule, a count, a frame width, a scale bar) declares the relationship and lets
  the render decide it:

  ```js
  var FT_PX = 42;                             // one foot, solved from the lock
  window.__akAssert = [{ what: "the 20 ft lock, printed as an 840 px rule",
                         expect: 840,         // what the type claims
                         actual: 20 * FT_PX,  // what the drawing computed
                         tol: 2, unit: "px" }];
  ```

  qa.py **FAILS** when `expect` and `actual` are further apart than `tol`.
  Opt-in, and pure arithmetic on two numbers the slide supplied, so it never
  speaks about art it cannot understand. Run No.31's slide 05 printed an 840 px
  dimension that was exact to the pixel over a scene whose two masses were 266 px
  apart, so the deck's one load-bearing measurement, twenty feet, was drawn as
  about six and every gate passed it; the same run printed two map frame widths
  as typed constants that were wrong by 7 and 25 percent against the projections
  that actually drew the maps. **Better than declaring it is making it
  impossible**: solve the rig FROM the lock (one world unit is one foot, camera
  distance computed so one foot is 42 px) so the same number produces both the
  rule and the room. Declare the assertion anyway: it is what proves the
  derivation survived the next edit.
- **A hook that is a count must survive being counted** (2026-08-25). When the
  number in type is a COUNT of drawn marks, the assertion declares the MARKS,
  not a total, and the frame does the counting:

  ```js
  var pts = [];                                  // the centres, in design px
  for (var r = 0; r < 25; r++) for (var c = 0; c < 30; c++) pts.push([54 + c * 33, 24 + r * 44]);
  pts.forEach(function (p) { cx.fillRect(p[0] - 5, p[1] - 5, 10, 10); });  // drawn FROM the array
  window.__akAssert = [{ what: "750 funded devices, one mark each",
                         expect: 750, points: pts, unit: "marks" }];
  ```

  `actual` becomes the number of centres INSIDE the frame, `tol` defaults to 0
  because a count is exact, and a hand-written `actual` is ignored and said so.
  Run No.40's cover printed 750 and painted 720: row 0's centre sat 20 px past
  the canvas edge, so the loop bound and the picture disagreed by a whole row.
  Every machine gate passed it and a pixel critic counted the rows by hand.
  Deriving `actual` from the loop bound cannot catch this; only the frame can.
  Reconstruction: `python tests/count_assert_verify.py`.

  **And `actual` has to be able to disagree** (2026-09-01). qa.py **FAILS**
  any assertion whose `actual` is textually identical to its `expect`, or is a
  bare numeric literal. Both are `x == x`: they pass for any picture, and the
  deck then cites them as proof. Run No.47's slide 08 argued in type that two
  stamped tags carry the same seven struck rows, built the two tags separately
  in 3D, shipped nine rows against eight at different insets, and declared
  `expect:7, actual:7, tol:0`; slide 05 wrote `+sidePx.toFixed(2)` on both
  sides. Derive `actual` from the code that actually drew, and where the claim
  is that two things are IDENTICAL, do not assert a tolerance at all: render
  one and blit it twice, so identity is a construction rather than a number.
  An `actual` folded out of typed literals (`actual: 750 - 96`) clears this
  check and is still weak; name the drawing's own variables instead.
  Reconstruction: `python tests/assert_vacuous_verify.py`.

  **And counted in the picture, not only in the array** (2026-08-31). Those
  same centres are now probed on the COMPOSITED png: qa.py measures the ink at
  each one and **FAILS** when any of them falls under 30 percent of the
  cohort's own median. Nothing extra to declare, it rides on `points`. Run
  No.46's slide 03 declared eight proud leaves for the FCC's eight consecutive
  AI questions, drew eight, and shipped SIX, because the type reserve is an
  evenodd clip and erased the two leftmost; the count above reported 8 of 8 for
  the whole run, since a clip removes ink without moving a coordinate. The
  verdict is a ratio inside one cohort, so faint marks are judged against faint
  marks and a scrim over half the field is not a defect. **Three ways it can
  miss**, all of them false negatives: it asks whether ANYTHING is at the
  centre and not whether the mark is; it resolves at the mark pitch, so where
  marks are packed tighter than the probe box only a RUN of losses shows; and a
  cohort that is flat everywhere is reported unmeasurable rather than lost,
  because marks drawn in the DOM look the same from here.

  **And a count that means EXTENT says so** (2026-09-04). When the marks stand
  for how MUCH and deliberately not for where, add one key:

  ```js
  window.__akAssert = [{ what: "31 of 72 sections, extent only",
                         expect: 31, points: pts, dispersed: true,
                         unit: "marks" }];
  ```

  qa.py then measures where the centres landed and **FAILS** when more than 75
  percent of them sit in ONE touching mass (marks within 1.25x the cohort's own
  median nearest-neighbour distance), because a mass that size is a form a
  reader traces. Run No.50's slide 08 lit 31 of 72 township cells under a label
  reading EXTENT ONLY. NO BOUNDARY IS DRAWN, shuffled the cells and took the
  first 31, and drew a solid parcel with holes in it; the count said 31 of 31,
  the pixel probe said all 31 painted, both were right, and five pixel critics
  scored the slide 2.5. **Opt-in and it must stay opt-in**: a rank, a tally
  row, a bar and a timeline are all legitimately contiguous. Building the set
  is the authoring work, and shuffle-then-take-the-first-N is not it: offer
  positions in seeded random order and accept one only while every touching run
  stays under a cap, because above about 40 percent density rejection sampling
  will not find a dispersed set for you. Under 12 marks, or a census large
  enough that render.py strides the export, it says unmeasurable rather than
  guessing. Reconstruction: `python tests/mark_spread_verify.py`.
- **Declared artwork has to reach the slide** (2026-08-25). A slide names the
  drawn features that carry meaning and the rect each one occupies:

  ```js
  window.__akMotifs = [{ what: "cell 0016, the continuity stencil",
                         rect: [80, 286, 920, 20] }];   // design px
                         // optional: canvas: "canvas#art"
  ```

  render.py reads that rect back OUT OF THE CANVAS the motif was drawn on and
  takes an `elementsFromPoint` census of what stands on it; qa.py samples the
  same rect out of the composited PNG. **FAILS** when 15% or less of the rect is
  clear of opaque DOM, when the rect is one flat colour in the render, or when
  under 25% of the ink the canvas holds survives to the page. Run No.40 lost
  THREE motifs on three slides through green gates: the continuity cell drawn
  and then covered by the `.lane` plate on 07, drawn and covered by the `.guard`
  plate on 03, and painted out by the channel's own void fill on 06. The code
  was right and the picture was empty every time, and twice a repair note
  recorded the element as visible when nothing was on the slide. DOM PAINTS OVER
  CANVAS: a plate with a solid `background` is above every canvas pixel under
  it, whatever order the drawing code ran in.
  KNOWN LIMIT, measured: a motif painted out by a later canvas operation is
  caught only when what replaces it is FLAT. Slide 06's void fill was followed
  by the channel's own gradient and lip, so the rect still measured 62.9 dE with
  no motif in it, and this gate passes that slide. Draw the motif AFTER whatever
  fills its region and declare it anyway; the census and the flat test are what
  catch the other two shapes. Second limit, same spirit: the census reads an
  element's background COLOUR, so a plate whose fill is only a background-image
  over a transparent colour is not counted as blocking. Reconstruction:
  `python tests/motif_survives_verify.py`.

  **And an assertion about a mark can say WHERE the mark is** (2026-09-05).
  Add `at` to any assertion whose subject is a thing that has to be SEEN, and
  the same two instruments run on it:

  ```js
  window.__akAssert = [{ what: "the inked gauge at 0.74x, radius from K",
                         expect: GR_FROM_K, actual: GR, tol: 0.01, unit: "px",
                         at: [880, 960], r: 13 }];   // centre, radius, design px
  ```

  `r` defaults to 12 design px and the pair becomes the box the census and the
  canvas-versus-page ink ratio read, so the verdicts and thresholds are the
  motif gate's, unchanged. Run No.51's slide 09 asserted the RADIUS of the
  deck's one filled gold seal, the ninth state of a motif tracked through eight
  plates, derived it correctly from the deck constant, and passed: the seal was
  drawn at a coordinate inside an opaque mono knockout and never reached the
  page. A pixel critic found it on the third build round. Size is not
  visibility, and an assertion that measures how big a mark is says nothing
  about whether anyone can see it. Reconstruction:
  `python tests/assert_clearance_verify.py`.
- **Canvas has no elliptical gradient** (2026-08-26), so do not write one.
  `createRadialGradient` is a CIRCLE; pour it into `ctx.ellipse(cx,cy,rx,ry)`
  with `rx != ry` and the paint stops on the short axis while the ramp is still
  carrying alpha, which draws a hard arc across the ground. Run No.41 added a
  type reserve to six slides that way and four pixel critics called the arc the
  most conspicuous thing in the frame. The idiom is a circle inside a
  transform, which this deck's lit pools already use:
  `save(); translate(cx,cy); scale(rx/R, ry/R);` build the ramp on `R` about
  the origin, `arc(0,0,R,0,2*Math.PI)`, `fill(); restore()`.
  render.py watches the drawing happen and qa.py **WARNs** with the exact
  `scale()` to write, when the fill is one ellipse, the ramp's last stop is
  transparent (so a fade was intended) and the alpha standing at the short axis
  is materially above the alpha at the long axis. A deliberately hard-edged
  ellipse is clipped equally on both axes and is not reported. Reconstruction:
  `python tests/gradient_clip_verify.py`.
- **Canvas has no ring either** (2026-09-07), which is the same lesson from the
  other end. `createRadialGradient(x,y,r0, x,y,r1)` paints every pixel INSIDE
  `r0` with the colour at stop 0, so a concentric ramp whose first stop carries
  alpha is that ring PLUS a flat disc of radius `r0`. Run No.53 wrote
  `createRadialGradient(CX,CY,S-6, CX,CY,S+96)` as an "atmospheric limb" on
  seven slides and filled it over the frame in `lighter`: a flat wash across
  the whole globe that erased the az-142 terminator the entire deck argued
  from. Five pixel critics each described a symptom of it and it took two build
  rounds to find the one cause. Build the ring out of STOPS instead:
  `createRadialGradient(x,y,0, x,y,r1)`, transparent at 0 AND at `r0/r1`, the
  band's colour just outside that, transparent at 1. render.py's gradient hook
  records every flat core it sees with its numbers, and qa.py **FAILS** one
  painted in an additive composite (`lighter`, `plus-lighter`) over 2 percent
  or more of the frame. Nothing is said about a flat core in `source-over` or
  `multiply` at any size, because there a filled disc with a soft edge is an
  ordinary way to draw (this deck's ink-soak halos are exactly that).
- **A layer of light may not end in mid-air** (2026-09-26). A glow, pool or
  haze computed on an offscreen canvas and composited in `screen` or `lighter`
  has no edge of its own, so its bounding box must not become one. Run No.69's
  craft cycle drew slide 08's lamp glow on a 760 px layer whose halo still
  carried a few levels at the cut, and shipped a hard vertical edge at x 492
  that the scorer saw in the thumb. Make the layer span the frame, or feather
  every edge that lands inside the frame to zero (a smoothstep over 150 px or
  more).

  *What it measures.* render.py reads the target canvas before and after every
  additive `drawImage` and records where the light the draw actually PAINTED
  stops within a pixel along a row or column (`lit_edges`), so a clip, a
  source rect past its bounds, a canvas filter, a negative size, or a nested,
  offset or late-appended canvas's own boundary all count. Stretches on one
  line are joined across draws (short runs are kept by position for that)
  before the 40 design px span applies. qa.py **WARNs** when the shipped
  render shows a step of 1 level or more along that line for 40 design px or
  more, once per stretch; an edge something later covers says nothing.

  *Where it places a seam.* Through the canvas's content box, only when
  `object-fit` is `fill` and nothing on the composed-tree path rotates, skews,
  mirrors or bends it (a transform on a non-replaced inline box is inert). A canvas under a CSS filter or reflection, cut by a
  clip-path, mask, legacy `clip` or an overflow or containment clip inside the
  frame, or shown so large that a dropped short run spans 40 design px, is
  counted as unplaced when it measured a seam that spans 40 design px along
  its own axis at the scale it is shown at (a crop is counted regardless,
  placeable or not, and so is an object-fit cover or none that crops the
  bitmap;
  clip geometry is not evaluated, so a canvas clipped away
  entirely still counts: the conservative side). A canvas is in the picture
  when it is connected, visible, not transparent (CSS or filter opacity), and something of its box is
  left inside the frame and inside the overflow and containment clips that
  actually apply to it (containing blocks followed; a body whose overflow
  belongs to the viewport, a `display: contents` or non-replaced inline box
  clip nothing; a rotated clipper never rejects), or when a spreading filter
  can reach the frame (its reach scaled as the element is shown). Other canvases are staging canvases and are never
  counted.

  *What it says it did not see.* Each by count, never in silence: draws past
  the budget (16 measured additive draws onto shown canvases and 24 onto
  others, a bitmap over 17.5 million pixels, sixteen 2x canvases' worth of
  readback per slide (a measured draw reads its canvas twice), bounded
  candidates and records per draw, the longest short runs per draw,
  a ledger of 65,536 canvases, four million record comparisons and 256
  readbacks for the clears and puts it rechecks), canvases it can't place (a bitmap under 3 px
  across among them: it can't be scanned), refused readbacks,
  render records older than the check, a record the picture has no room to be
  sampled along, and every visible iframe (the hook does not run in frames).

  *Erased light.* Measurements are kept per canvas and bitmap generation. A
  width or height set again (any API, seen by one MutationObserver) or
  `reset()` drops them; a `clearRect`, a `putImageData`, or a `drawImage`
  or fill, stroke or text that can take light away (`copy`, the in, out and
  atop family, `xor`; for `drawImage` and `fillRect` also a `source-over` or
  `source-atop` paint over a quarter of the canvas, at most four per slide and
  within the budget) that touches a
  record's pixels triggers one readback and keeps the stretches of each record
  whose step is still in the bitmap (a full put is also how a slide tone-maps
  its pixels); a readback refused there retires the records and is counted.

  *Not checked, by design.* Diagonal seams (a draw through a rotation or a
  diagonal clip), and light that reaches the picture without an additive
  `drawImage` onto a shown 2D canvas: a layer composited with `source-over`,
  a canvas blended by CSS `mix-blend-mode`, a canvas painted from a worker or
  an ImageBitmap. Reconstruction: `python tests/lit_edge_verify.py`.
- **A text block may not set more lines than it declared** (2026-08-12).
  `AK.fitText(el, {min, max, maxLines})` records every call, and qa.py **FAILS**
  a block that ran past its own `maxLines` or bottomed out at `min` without
  satisfying its constraint. Not opt-in: the declaration is the `maxLines`
  argument you already wrote. The way it fails is always the same. `min` and
  the box width are two numbers chosen independently, `min` is set higher than
  the width can hold, the fitter clamps and overflows. And the repair is always
  the same: widen the box or lower `min`. On run No.31 it ran past on five
  slides and swallowed the sentence carrying the deck's whole thesis, with
  machine QA reporting PASS, zero fails, zero warns.
- **Every text element's size is CHOSEN, never left to the browser**
  (2026-08-21). qa.py **FAILS** any non-decorative text element with no author
  `font-size` anywhere on its ancestor chain: a CSS rule, an SVG presentation
  attribute, or an inline style (which is what `AK.fitText` writes). Run No.39's
  slide 07 styled its `<h2>` headline with position, width, family, weight,
  tracking and colour, set no size, and never loaded `aktype.js`, so `AK.fitText`
  was never called and Chromium's user-agent rule typeset the deck's hook line at
  1.5em of an unstyled 16px root, 24px, the same size as the mono labels beside
  it. Not opt-in and nothing to tune: the author's own file states no size. If a
  headline is fitted, load `aktype.js` AND call the fitter, and check the fit
  record shows up in `render_report.json`.
- **COPY THE WHOLE STRING OUT OF `full`, NEVER OUT OF `text` OR `texts`**
  (2026-08-27). When copy.json is built from `render_report.json`, read
  `text_nodes[].full`: it is the element's whole one-line textContent at 400
  characters, spans included. `text` is the same string cut at 80 characters
  and `texts` is the DIRECT text children only, so a `<span>` holding a unit is
  absent from every entry of it. Run No.42 lost four bodies to the first and
  four labels to the second ("1 DOT = 0.1 g OF SILVER IODIDE" came back without
  its gram), and copy_sync_check passed both rounds, because a truncated string
  IS present in the render and a shredded one matched the join of the `texts`
  it was built from. Both are caught now; do not make the gate earn its keep.
- **Text may never overprint text**: qa.py FAILS when two elements' text
  line boxes intersect (the 2026-07-08 slide-3 defect class). Deliberate
  layering (a chip on an opaque plate crossing a display line box) must be
  declared with `data-overlap-ok` on the floating element — the gate then
  warns instead, and the pixel critics judge it.
- **Art may never cross a label's glyphs** (2026-07-25): qa.py samples a thin
  ring around every non-decorative label's ink and FAILS when ink of the
  GLYPHS' OWN VALUE touches the letterforms across the label, whatever layer
  drew it (a canvas groove edge, a scored outline, an SVG leader rule, a GL
  hero's specular). Text set over art needs a declared defense: an opaque
  knockout plate, a scrim on a dark ground, or a halo (a halo is the opposite
  value, so it never trips the gate). `data-overlap-ok` demotes the FAIL to a
  WARN when the layering is deliberate and you have judged it legible. This is
  the gate that DOM `text_collisions` structurally cannot be: it reads pixels,
  so canvas and SVG geometry are visible to it.
- **Nothing opaque may be painted over type** (2026-07-26): render.py hit-tests
  every non-decorative text line box against every OPAQUE element box (opaque
  background, background image, or `<img>`) using the `elementsFromPoint`
  stack, and qa.py FAILS when a foreign plate covers >= 20x6px of a line box
  (WARN from 12x4px). A padded plate's BACKGROUND is not a line box, so
  `text_collisions` cannot see this: it is how a DEAD tag came to overprint the
  bottom third of a subtitle and pass with 0 fails and 0 warns, twice. The
  text's OWN plate (an ancestor or descendant) is never its own occluder, and a
  plate the text paints ABOVE is legible and never reported. `data-overlap-ok`
  demotes the FAIL to a WARN. The remedy is to move the plate or the type,
  never to declare the overlap away.
- **No type may sit under canvas ink** (2026-10-16): the plate probe above
  skips `<canvas>`, so render.py measures every text node, DECORATIVE ONES
  INCLUDED, by PIXEL TRUTH: it recolours the text magenta and then green,
  with the canvases shown and hidden, and a glyph pixel whose colour change
  shrinks by 90 percent or more once the canvases show is covered. Whatever is
  under the text cancels, so opacity groups, masks, object-fit and
  pointer-events need no modelling (a hit-test model of them took ten Codex
  rounds on PR #438 and never converged). Blending and filters on the text's
  own branch are the exceptions: text that blends or carries a CSS filter, or
  sits under an ancestor that does (`<html>` included), or overlaps a blending
  canvas or one with a `backdrop-filter`, is reported UNVERIFIED (a WARN for the pixel critic) and never
  restyled, because both change paint order and can collapse the probe's
  colours, so a colour difference stops meaning coverage. A filter on the
  canvas side needs no exception: it is part of the picture being measured. qa.py FAILS a reading line half covered (WARN from a fifth) and a
  decorative mark 90 percent covered (WARN from half). Run No.88's wordmark,
  counter and site line were appended after a `z-index:1` art canvas with no
  z-index of their own and painted under it on all nine frames, in the DOM and
  absent from the pixels, through every gate. **Any element appended after a
  z-indexed art canvas needs `position` and a higher `z-index`.**
  `tests/canvas_over_text_verify.py` holds the gate.
- **An SVG label must sit inside its own plate** (2026-07-29): render.py
  measures every `<svg><text>` against the `<rect>` painted under it, against
  any opaque `<rect>` appended AFTER it (SVG has no z-index, document order IS
  the stack), and against any opaque DOM element composited above the whole
  `<svg>`; qa.py FAILs all three (WARN under `data-decorative` /
  `data-overlap-ok`). Six labels shipped off their plates in one deck because
  the plate width and the label were two separately hand-typed numbers.
  **Never type a plate width.** Build it from the label:
  `AK.svgPlate(textEl, {padX, padY, fill, stroke})` (aktype.js) measures the
  laid-out text with `getBBox`, adds padding and any stroke, and inserts the
  rect as the label's immediately preceding sibling. Call it after
  `await document.fonts.ready`, and use `AK.svgPlateAll(selector, opts)` for a
  whole set. It handles `text-anchor` and `transform`, and `minWidth` grows the
  plate symmetrically so a centred label stays centred.
- Determinism: seed all noise (`AK.reseed(seed)`, `AK.rng(seed)`). Derive the
  seed from the run date. Same inputs must reproduce the same pixels.
  **ENFORCED since 2026-08-01**: render.py scans each slide's INLINE scripts and
  qa.py FAILs `Math.random()` / `crypto.getRandomValues()` / `crypto.randomUUID()`
  (WARN on `Date.now()`, `new Date()`, `performance.now()`), naming the line. A
  vendored library loaded by `src=` is not read, and the string in body copy is
  DOM text, not script, so neither trips it. The replacement is one argument:
  `const rnd = AK.rng(<rundate int> + <slide no>)`. This exists because an
  unseeded stipple field survived five render rounds on 2026-08-01 and was caught
  by a human running grep; an unseeded field means a repair pass repaints art the
  pixel critic already reviewed, and the shipped PNG cannot be rebuilt from the
  committed HTML.
- Fonts: use `assets/fonts/fonts.css` families — Fraunces (100-900 + italic,
  opsz), JetBrains Mono (400/500/700), Space Grotesk (300-700), Archivo
  (100-900, stretch 62%-125%), Manrope (200-800), Instrument Serif (+italic),
  Bricolage Grotesque (200-800, stretch 75-100%), Unbounded (200-900).
  Never request a weight/family not declared there (QA fails missing fonts).
  No faux bold/italic.

## Hard numbers (from the knowledge base; QA enforces the starred ones)

- Canvas 1080x1350 (4:5). PDF page = same. *Body overflow = hard fail.*
- *Text floor 24px* (warn), body text >= 32px, headlines 60-110px, hook
  display 120-170px. A 1080px canvas reads at ~390px on phones (x0.36).
- Safe zone: primary text inside **80px margins** (warn outside); keep
  ~150px clear top/bottom on the panorama's text columns for platform UI.
- Contrast: body text >= 4.5:1 against its local background. QA estimates;
  the pixel critic verifies the worst-case point.
- *Canvas health (2026-07-11):* any visible canvas covering >= 25% of the
  slide FAILS qa.py if its pixels are near-uniform (dead GL frame or empty
  art layer) or its backing store is under 1.5x CSS size (WARN 1.5-1.9x).
  GL canvases must be sampleable: akthree sets preserveDrawingBuffer and
  never probes the render target (getContext fixes attributes forever).
- PDF: vector mode required (assemble_report.json `pdf_mode: "vector"`);
  target 2-25 MB.

## In this directory

- `render.py` — HTML -> PNG at 2x + in-page QA extraction (`render_report.json`).
  Also writes `slide-NN.canvas.png`, the CANVAS LAYER on its own: every visible
  canvas re-composited at design size with nothing from the DOM on top of it
  (2026-08-30). qa.py needs it because every other check that can see canvas ink
  reads the composited screenshot, where the art is half hidden under the type
  that is the whole question. Skipped, and said to be skipped, when a canvas
  carries a CSS rotation, filter or blend mode, because a bounding box cannot
  re-composite those faithfully and a misregistered layer is worse than none.
  And `crops/slide-NN-rRcC.png` (2026-10-09): the frame cut into six 1080x900
  device-px tiles, unscaled, plus `crops/slide-NN.json` naming each tile's
  design-px region and the sha256 of the frame it came from. They are the pixel
  critic's 100 percent view for cause d (a vision reader downscales the full
  2160x2700 frame); `scripts/critic_brief.py` lists them and refuses stale ones.
  A subdirectory, so no `render/slide-*.png` glob takes them.
- `qa.py` — machine gate over PNGs + report (`machine_qa.json`, exit 1 on FAIL)
- `assemble.py` — vector PDF (Chromium print + pypdf merge), contact sheet,
  432px feed thumbs (`assemble_report.json`)
- `bootstrap.sh` — pip deps (playwright, pypdf, img2pdf; Pillow/numpy present)

## PNG in the loop, WebP on the way out

Everything above stays PNG. Review happens on lossless pixels: the pixel
critics read the full-size render and the 432px thumb, and a lossy artifact in
that loop would be indistinguishable from a real type-rendering fault.

Shipping is a separate step, run at Phase 11 after the artifacts are copied to
`runs/<date>/`, never inside the render loop:

    python scripts/ship_images.py --run <date>              # encode + verify
    python scripts/ship_images.py --run <date> --drop-png   # reclaim originals

It converts to WebP at the full 2160x2700 (nothing is downscaled), measures
PSNR against the original, and escalates q92 -> q96 -> q98 -> lossless per file
until every one clears 40 dB. A deck goes from ~36 MB to ~4.5 MB. It also
writes `og.jpg`, which every og:image and schema.org image points at, because
LinkedIn and Slack still handle WebP link previews inconsistently.

The public site references `runs/<date>/slide-NN.webp`. If you change the
shipped filenames or extensions, `scripts/site_build.py` has to change with
them or every archive page goes blank.

## Art libraries (committed, offline)

- `assets/js/noise.js` — seeded simplex 2D/3D, fbm, domain warp (`AK.*`)
- SHADING A DEM OR ANY PER-PIXEL FIELD (2026-10-25, No.96 rounds 1 to 3 on six
  terrain frames). Three causes printed as upscale blur, stair-steps and a cell
  lattice, and the house already had the cure for two of them: (1) compute at the
  DEVICE pixel, an ImageData the size of the destination's backing drawn 1:1 under
  `setTransform(1,0,0,1,0,0)`, never a 1x ImageData drawn up to the 2x canvas
  (qa.py WARNs "per-pixel layer drawn up", render.py UPSCALE_HOOK_JS); (2) sample
  heights with a C1 cubic wherever a slope, normal or hillshade is taken
  (`AKS.loadDEM(base).sampleCubic` in akscribe.js, `AKBLOCK.sampler(dem, 'cubic')`),
  bilinear only for masks; (3) never take finite differences on a bilinear field.
  Use `AKS.loadDEM` rather than a deck-local loader: it also refuses a truncated
  .bin. A soft MASK magnified under destination-in/out is fine and is not flagged.
  A GRID THE SLIDE BUILT ITSELF (a noise lattice, a height or density array) is
  sampled with `AKPOST.field(data, cols, rows)` (rows 1 is a 1D curve) from akpost.js, which every slide
  already loads (2026-11-24 weekly pass; No.121 07 to 09, No.100 07 and No.96 lost
  rounds to hand-rolled bilinear and smoothstep blends, whose shade prints the
  cells). `.at(x, y)` and `.grad(x, y)` take CELL coordinates (post i, j at x = i,
  y = j; map device px by px / pxPerCell), clamp at the edge, and default to the
  C2 cubic B-spline (lattice ratio 1.07 against bilinear 5.78 and smoothstep 3.42
  at 18 px per cell, `node tests/field_sampler_verify.mjs`); pass
  `{mode: 'monotone'}` only when the posts are data that must be hit exactly.
  Never write a smoothstep blend between posts for anything that is shaded: its
  slope is zero at every post, so it prints terraces.
- `assets/js/akrelief.js` — 2.5D relit-heightfield FORM-shading (`AK.reliefShade`),
  the offline/CPU analogue of `AKT.objectHero`'s rim-carve. A flat filled region
  reads as a shaded dimensional SOLID: builds a heightfield (noise.js fbm/warp by
  default, or a `height(u,v)` callback for a dome/bevel/ridge), derives per-pixel
  normals from a 3x3 Sobel, Lambert-shades against a NW key (or the MDOW multi-
  azimuth set via `{multidirectional:true}`), maps a shadow->lit ramp, optional
  silhouette `mask`. Load AFTER noise.js. Use it for a LAND/object hero (the
  cadastral-plate / boreal-relief beat) so it stops reading flat — the recurring
  artwork-craft=7 ceiling of 2026-07-21/07-22. `strength` is a gradient multiplier
  (noise fields ~2-6; a smooth macro dome/bevel ~60-200). Writes ImageData via
  putImageData (REPLACES pixels incl. alpha), so shade onto its own layer/before
  compositing other art. Shades ART only; text stays DOM/SVG; never encode
  quantity in the relief.
  THE OPTION CONTRACT (2026-08-20): `low`/`high` are REQUIRED and named from the
  slide's palette, and ANY key it does not know THROWS after a console.error
  tagged `AK CONTRACT:` (which qa.py FAILs on, so a slide-side try/catch can't
  swallow it). Run No.38 shipped two slides in the wrong material because
  `mix: 0.30` and `light: [x,y,z]` are not options here and were silently
  dropped: there is no blend of any kind (lay the substrate down FIRST, or
  composite a finish yourself with an explicit globalAlpha), the option is
  `lights: [{az,el,w}]`, and the old default ramp was a warm stone. Copy the
  same guard (`AK.optionContract(name, opts, allowed, notes)`) into any helper
  that grows an option list.
  AZIMUTH IS WHERE THE LIGHT IS, CLOCKWISE FROM UP (2026-09-05). `az` goes
  straight into `lightVec(az, el) = [cos(el)sin(az), -cos(el)cos(az), sin(el)]`
  in screen space (+x right, +y DOWN), so **az 25 lights from the upper right
  and its lee falls to the lower left; az 205 lights from the lower left**. Run
  No.51 wanted the upper right, typed 205 on all nine slides, hand-shaded every
  ring and debossment for the upper right, and carried two light directions in
  nine frames through three build rounds, five pixel critics and every gate.
  render.py now prints the resolution for every declared azimuth on every
  render (`[light] slide-01.html: az 25 -> lit from the upper right, lee falls
  to the lower left`) and qa.py **WARNs** when a direction the slide's own
  inline-script comments claim disagrees with it. The comment side is prose, so
  it is a warn and never a fail, and it abstains on any comment about an
  INTERIOR surface (wall, groove, pit, punch, bead), which reverses: a pit lit
  from the upper right has its LIT wall on the lower left. Reconstruction:
  `python tests/light_direction_verify.py`.
- `assets/js/akgeo.js` — Alaska projection + regional zoom (`AKGeo.*`).
  NEVER fitExtent to a small lon/lat bbox (renders a giant fill disc);
  use `AKGeo.zoomTo(proj, geo, lonlat, targetXY, zoom)` and draw the
  coastline STROKE-ONLY at zoom > ~2.
  NEVER fitExtent to a box with a flat dimension either. d3 PRESERVES ASPECT
  and fits the SMALLER side, so `.fitExtent([[110,0],[980,1]], geo)` asks for a
  full-width band and renders a sliver, silently (2026-08-30, one hard fail and
  one review round). For a projection onto ONE axis, a seam or a strip map or a
  grazing section, use `AKGeo.fitAxis(proj, geo, [a0, a1], 'x'|'y', {at})`,
  which spans that axis EXACTLY and lets the other fall where it falls; `at`
  places the other axis's centre. `AKGeo.bounds(proj, geo)` reads the result.
  Rescaling the output coordinates by hand afterwards is the thing to avoid:
  it leaves the projection and the drawing disagreeing about where things are.
  render.py scans slide source for a literal fit box under 8px on either side
  and qa.py FAILS it.
- `assets/js/aktype.js` (display-headline fit-to-box `AK.fitText`, and
  measured SVG knockout plates `AK.svgPlate` / `AK.svgPlateAll`). Call both
  inside renderReady after `await document.fonts.ready`.
  `AK.fitText(el, {min, max, maxLines})` binary-searches font-size so a
  large headline never silently soft-wraps an extra line into the block
  below it (the recurring wrap-collision defect through 2026-07-09). Prefer
  it over hand-tuned font-size on every display headline set in a fixed box.
  `AK.svgPlate(textEl, {padX, padY, fill, stroke, strokeWidth, rx, minWidth,
  opacity, className, attrs})` sizes a chip/knockout from the label's own
  `getBBox` (plus half any stroke, which getBBox excludes) and inserts it as
  the preceding sibling, so the plate cannot disagree with the text and cannot
  go stale when the string is edited. It throws a named TypeError on misuse (a
  render hard fail) and console.errors on untrimmed text, which measures wrong
  in every engine. It does NOT check font readiness at call time: two such
  guards were built and measured on 2026-07-29 and both cried wolf on correct
  usage, so awaiting `document.fonts.ready` is on you and the qa.py gate on the
  shipped pixels is what actually catches a fallback-sized plate. Run 2026-07-29 shipped six
  labels off their plates from hand arithmetic (JetBrains Mono 24px at 0.10em
  advances 16.8px per character, the plates were sized at about 14) and one
  repair created a seventh by lengthening a string without resizing its chip.
- `assets/js/aklabel.js` — knockout-plate CANVAS labels (`AK.canvasLabel`).
  Any label drawn with `cx.fillText()` is a bitmap with no DOM node, so the
  QA gates (text_collisions, contrast_estimate, busy-art tripwire) are BLIND
  to it: run 2026-07-11 shipped-then-caught ~10 canvas labels at ~1.5:1 on
  the ochre band and two flag labels overprinting. `AK.canvasLabel(cx, x, y,
  text, {color, align})` draws an opaque plate under the glyphs so the
  label's contrast depends on (text, plate) only, not the art beneath, and
  returns the plate rect (`AK.rectsOverlap` to keep stacked labels apart).
  Include AFTER noise.js. Still prefer DOM/SVG text where layout allows (it
  stays vector in the PDF and the gates can see it); use this for labels that
  must be pinned to canvas coordinates.
- `assets/js/ak3d.js` — software 3D: perspective camera, heightfield/box
  meshes, painter's z-sort, Lambert + fog, 3D polylines & point clouds (`AK3D.*`)
- `assets/js/zdog.min.js` — Zdog round pseudo-3D engine (canvas, no GPU)
- `assets/js/three.module.min.js` (r170, MIT) + `assets/js/akthree.js` —
  the GPU PBR bench (PROVEN on SwiftShader in this container, ~70ms/frame at
  2160x2700): materials/rigs/IBL/lathe/tube/extrude. ES module: load via
  `<script type="module">` + `await import('@@ASSETS@@/js/...')`. RULES:
  akthree sets pixelRatio BEFORE size (hand-rolled three code that reverses
  them silently renders at 1x); `await AKT.snapshot(R)` and check `.ok`
  (black-frame sentinel: returns `{ok, variance, litCount}` and accepts a frame
  either via the historic 24-sample mean/variance OR via COVERAGE -- a dense
  strided lit-pixel count, so an OBJECT HERO that fills only part of the frame
  over a transparent/dark empty background is no longer wrongly judged dead and
  forced to the flat Canvas fallback; a genuinely black/empty frame still has
  litCount 0 and returns `ok:false`. Tune with `AKT.snapshot(R,{litFloor,litMin,stride})` only if needed);
  design a Canvas fallback for `AKT.webglOK()===false`;
  composite via an offscreen canvas + drawImage when mixing with 2D art.
  SUPERSAMPLE (2026-10-06): dense repeated geometry at a pitch near 2 device
  px (seat rows, grilles, louvres, fences) BEATS into moire at the 2x backing,
  and neither MSAA nor a blur afterwards cures it (No.79, two critic rounds).
  Pass `AKT.setup(canvas, {..., supersample: 3})` with the canvas at the usual
  2x size: three renders into an offscreen 3x canvas (`R.glCanvas`) and
  `AKT.snapshot` area-resolves it into your canvas, which is then a 2D canvas
  you can keep drawing on. `snapshot(R, {resolve:false})` +
  `AKT.drawDown(ctx, R.glCanvas)` resolves by hand. The area resolve removed
  half the beat against a 6x reference and beat drawImage with
  imageSmoothingQuality high (tests/akthree_supersample_verify.py). Without the
  option nothing changes.
  METAL AND GLASS (2026-10-09): a metal is lit mostly by what it reflects, so
  give it an environment (`AKT.environment`, or an envMap) with
  envMapIntensity x scene.environmentIntensity at 0.5 or more (No.82's steel
  read matte at 0.31 and as steel at 0.95; No.80's metal with none came out
  black rubber). For glass use `AKT.mat.glass(o)`: a near-black albedo with the
  read carried by envMapIntensity, depthWrite off, and AKT.add takes it out of
  the shadow pass both ways (a pale transparent shell casts a FULL shadow and
  washes its contents as milk, No.82). `AKT.snapshot` runs `AKT.audit(R)` on the
  scene graph and qa.py WARNs each finding; render.py also WARNs a hand-rolled
  three scene with a metalness over 0.5 and no environment anywhere in its
  source (tests/akthree_material_audit_verify.py). Reading only: no pixel moves.
  SOFT SHADOWS (2026-11-08): the default PCFSoftShadowMap IGNORES
  `shadow.radius` on directional and spot lights, so `key.shadow.radius = 9`
  draws a hard, stair-stepped cast and says nothing (No.106's "hard black
  offset slab"; the house rigs' radii have never softened anything). For a
  penumbra pass `AKT.setup(canvas, {..., softShadows: 9})`: VSMShadowMap, and
  AKT.rig's key takes radius 9 and blurSamples 20 (`blurSamples` option); set
  both by hand on lights you build yourself. PCFShadowMap honours radius but
  printed stepped bands on No.104. VSM bleeds light through THIN occluders, so
  give cards and sheets thickness. `AKT.audit` reports a radius set under
  PCFSoft (`shadow_radius_ignored`) and qa.py WARNs it
  (tests/akthree_soft_shadow_verify.py). Leave the option out and nothing
  changes.
  CREASED NORMALS (2026-11-24): three r170's `ExtrudeGeometry` is non-indexed
  with one normal per face, so every curve and bevel segment shades as a flat
  band (No.118 02's banded bore walls, two rounds; a ring at 32 segments carries
  4697 steps of 6 to 40 degrees). Call `AKT.creaseNormals(geometry, 40)` on any
  extrude you build by hand, before it renders: area-weighted smooth normals
  across steps under 40 degrees, hard corners kept, so a large cap stays flat and
  the bevel carries the turn (indexed input comes back as a NEW non-indexed
  geometry: use the return value). `AKT.extrude` does it by default
  (`crease: false` keeps the facets). `AKT.audit` reports a mesh that still has
  the steps (`faceted`) and qa.py WARNs it; a deliberately low-poly object sets
  `userData.faceted = true` (tests/akthree_faceted_verify.py). Raising
  curveSegments only shrinks the bands; creasing removes them.
  COPLANAR FACES (2026-11-27): two meshes with a flat face on the same plane,
  facing the same way, z-fight into a dither critics read as texture (No.126
  08's stripe box flush with the bevelled body's ends, "dithers into streaks";
  a brass body top exactly on its type bed, "fingerprint speckle"). `AKT.audit`
  reports the pair (`coplanar`) when their relative rotation is axis-aligned and
  qa.py FAILs it (a WARN until 2026-12-24, when it shipped on three frames of
  No.142 and the scorer charged the z-fights to art). Move one face off the plane by about 0.5 percent of the object
  (a decal outboard), or give the decal material `polygonOffset: true,
  polygonOffsetFactor: -1, polygonOffsetUnits: -1`; flush faces that are meant
  set `userData.coplanar = true` (tests/akthree_coplanar_verify.py).
  CONTACT SHADOW (2026-12-24): an object that meets the ground (a tyre, a
  stake, an anchor fluke, a plinth) gets `AKT.contactShadow(R, group, {height,
  blur: 3.5, darkness: 1.2, opacity: 0.85})` after it is posed and before
  `AKT.snapshot`. It renders the group from below into a soft cast that follows
  the shape and fades over `height` scene units, so each tyre gets its own pad
  and a floating part gets none (the scorer's "floats / no contact shadow" on
  No.142 06 and 08 and No.143 04). It needs no shadow map and adds to whatever
  cast the key light draws (tests/akthree_contact_shadow_verify.py).
  OBJECT HERO: for a single foreground object that must read as a SILHOUETTE
  against a darker background (the backlit-machine case), call
  `AKT.objectHero(R, group, {toward:[kx,ky,kz], keyColor, intensity, height})`
  after adding the group. It scales the hero to `height` (optional, the sane
  framing bump) and adds a separation rim on the FAR side of the subject from
  the camera, leaned toward the key direction (`toward`), so the contour is
  carved by a warm backlight rather than reading as a flat blob. A key-side
  rim ALONE leaves the profile flat -- run 2026-07-12 S6 needed exactly this
  by hand. Tune `intensity` up for marquee heroes and verify the edge visually
  (the RENDERED LADDER pixel gate still applies). `AKT.fitHeight(group,h)` is
  the standalone scale helper.
  SCREEN-SPACE ANNOTATION IS DERIVED, NEVER TYPED (2026-08-20):
  `AKT.screenBox(R, meshOrGroupOrArray, {pad, padX, padY, w, h})` returns
  `{x,y,w,h,cx,cy,rx,ry,corners,behind,offscreen}` in DESIGN px (not the 2x
  backing store) from the target's OWN local bounding boxes through its
  matrixWorld and the live camera, so a contour, bracket, callout or
  `data-encodes` rect that names a 3D part is computed from where that part
  actually drew. Run No.38's slide 06 hardcoded four screen ellipses for parts
  placed by a camera and every one of them enclosed bare foam; nine pixel
  critics found it and no gate could. `behind`/`offscreen` console.error with
  the `AK CONTRACT:` prefix (a qa.py FAIL) because both states return a
  reasonable-looking rectangle that encloses nothing. `AKT.projectPoint(R,x,y,z)`
  is the single-point form for a leader terminus.
- `assets/js/aksdf.js` — CPU SDF raymarcher (`AKSDF.*`): organic sculpted
  heroes, soft shadows + 5-tap AO + smin blends; render 480x720 internal into
  a box, ~5-15s. `deadlineMs` (default 15000) drops shadows, then AO, from the
  row where it passes, which is a SEAM, so it console.errors `AK DEGRADED:` and
  qa.py FAILs (2026-10-02). Native 1080-wide renders take 25-40 s: set
  `deadlineMs` to cover it (the render is synchronous, so render.py's 30 s
  renderReady race does not cut it off). Native beats a 2x upscale, which the
  No.75 critics read as stair-stepping. **`cam.fov` is
  HORIZONTAL**: on 4:5 the vertical field is 1.25x wider in tan(half angle)
  than the number. Plan by height with `cam.vfov`; project labels with
  `AKSDF.focal(cam, W, H)` (AKTRAY.project already does).
- `assets/js/akengrave.js`: white-line intaglio (`AKENGRAVE.create()`):
  `surface()` for height fields, `guilloche()`, and `lathe()` for TURNED forms
  (weights, vases, hourglasses, balls). `surface()` seeds one raster through
  the region's centre, so a lathe form's fillet rings are never reached and
  print as black holes (28 percent of cells on No.74's weight); `lathe()` cuts
  one Lambert-swelled ring per `gap`, with optional `lee` crosslines and an
  `underlay`, and honours reservations under any transform. Technique 112;
  `tests/akengrave_lathe_verify.py`. For a RADIAL or SINUOUS height field
  that is not a lathe (a flange face seen square on, a bore off the region's
  centre, a meandering channel), pass `seed: "even"` to `surface()`: strokes
  are seeded from the strokes already cut, one line spacing apart (Jobard and Lefer
  1997), so every iso-line is reached at one spacing. The raster lay left 13
  percent of a flange face's cells and 12 percent of a channel's empty; the
  even lay leaves under 1 percent, with the same burin rules
  (`tests/akengrave_even_verify.py`). Leave it out and nothing changes.
- `assets/js/akpost.js` — film grade (`AKPOST.grade`): bloom -> exposure ->
  saturation -> log-contrast -> ACES -> gamma -> split-tone -> masked grain ->
  IGN dither -> unsharp. Call ONCE on the art canvas after drawing, before
  the grain tile (or use akpost's own grain and skip the tile). DOM text is
  never affected. Grain `size` defaults to 1 (2026-11-08): it is the value
  noise cell in device px, and every size above 1 prints a fixed lattice of
  its own period (No.104's "square cell lattice" in near-black at size 2;
  tests/akpost_grain_lattice_verify.mjs). For clumpier grain blur white grain.
  **grade() reads `{w, h}` times the context's CURRENT scale** (2026-11-01):
  after a GPU draw-down or a `setTransform(1,0,0,1,0,0)` the scale is 1, and
  `{w: 1080, h: 1350}` on the 2160 x 2700 backing grades the top-left quarter
  with a seam (No.102 slide 01). That shape is an `AK CONTRACT` error, a qa
  FAIL; set `cx.setTransform(2,0,0,2,0,0)` first.
  **`exposure` HERE IS STOPS. `AKT.setup({exposure})` ABOVE IS A MULTIPLIER.**
  One word, two meanings, two libraries used side by side on the same slide:
  runs No.30 and No.31 both authored `exposure: 1.02`-`1.06` meaning "about
  three percent" and got `2^1.03` = 2.04x on eighteen consecutive slides, which
  bloomed copper into gold and read to five critics as five unrelated faults.
  0 is unchanged, +1 is twice as bright, -1 is half; the house grade lives in
  -0.15 to +0.06. akpost.js now THROWS (a render hard fail) past 0.75 stops and
  akthree console.errors a multiplier under 0.25, so the trap is closed from
  both ends.
  **The grade turns #FFC72C lemon** (2026-10-21): defaults take a flat gold to
  rgb(236, 217, 0), 19.9 dE, hue 85 to 97 degrees. Draw the flag ink after the
  grade, or end the art with `AKPOST.holdInk(cx, {hex: '#FFC72C'})`, which
  turns the drifted family back to the ink's hue and keeps its light
  (`python tests/akpost_holdink_verify.py`). An ORANGE ink's window reaches
  lit fir plywood, kraft and tan (Lab hue 67 to 72), so hold an orange with a
  `rect` drawn tight to its own object: No.135 turned a bench salmon. A hold
  that turns a pale surface console.errors `AKPOST.holdInk spill` (a qa WARN)
  and returns `spill` and `spillShare`. `AKPOST.reserve` (above, under
  the reserve punch) lives here too.
- `assets/js/akcolor.js` — OKLCH engine (`AKC.*`): material ramps (chroma
  bell + warm-light/cool-shadow hue drift), OKLab gradient mixing,
  gradient-map LUT underpainting.
- `assets/js/d3.v7.min.js` + `topojson-client.min.js` — maps & dataviz
- `assets/geo/alaska-state.geo.json` — Alaska outline, true lon/lat (137 rings)
- `assets/geo/alaska-boroughs.geo.json` — all 29 boroughs/census areas
- `assets/geo/alaska-places.json` — 40+ places with lon/lat/tags + the
  canonical Alaska projection recipe:
  `d3.geoConicEqualArea().parallels([55,65]).rotate([154,0]).fitExtent(...)`
- `assets/geo/ak-gazetteer.json`: the place list for every map label
  (owner, 2026-12-09: maps must be geographically correct, after a map put
  Nikiski on the wrong shore of Cook Inlet). Built from USGS GNIS by
  `scripts/gazetteer_build.py`, never edited by hand. Label a place only
  through `AKGeo.place(proj, gaz, "Nikiski", "NIKISKI")`, which projects its
  GNIS point and declares it in `window.__akMap`. qa.py runs
  `scripts/geo_check.py` on every frame: a label off its projected point, a
  place not in the gazetteer, or a place label printed on a frame that loaded
  geodata without declaring it, FAILs. For an area (Cook Inlet, a river) pass
  the label's point as `{at: [x, y]}` and it must sit inside the area. Call
  it after `zoomTo`/`fitAxis`, never before.
- `assets/geo/us-states-10m.json` (pre-projected AlbersUsa TopoJSON, lower-48
  context only), `assets/geo/world-land-110m.json` (unprojected TopoJSON —
  use for globes/great-circle work)

WebGL/three.js: PROVEN in this container as of 2026-07-11 (SwiftShader/ANGLE
Vulkan "Subzero"; see akthree above and examples/proof-3d). Still probe
`AKT.webglOK()` and keep a Canvas-2D fallback DESIGN per slide — headless
failure modes are silent (black frame / flat-2D fallback), which is exactly
what the snapshot sentinel catches.

## Review artifacts

The pixel critics must Read (as images): every `render/slide-XX.png` (full
size) AND `final/thumbs/slide-XX-thumb.png` (feed size) AND
`final/contact_sheet.png` (the whole deck in sequence for flow/continuity).
