# TECHNIQUE LIBRARY — the variety engine's palette

Named, reusable visual techniques for bespoke slide code. Each entry: what /
how (key parameters) / when / difficulty D1-D5. All render reliably in
headless Chromium (Canvas 2D, SVG, CSS) unless flagged. Committed helpers:
`AK` (noise.js), `AK3D` (ak3d.js), Zdog, d3+topojson, GeoJSON in assets/geo.

**Selection rules (the variety engine):**
- Per deck pick: 1 ATMOSPHERE + 1-2 STRUCTURES + 1 DATA/CARTO form + TYPE
  mechanics as needed + at least one 3D/DEPTH technique. Never two loud
  structures on one slide.
- The artwork ledger logs each deck's stack; a new deck may not reuse the
  same hero structure as the last 4 decks, the same atmosphere as the last
  3, or the same continuity device as the last 2. Parameters must encode
  story numbers (DESIGN_DOCTRINE §6).
- Seed all noise from the run date. Grain pass + contrast check on every
  slide. Novel techniques beyond this catalog are ENCOURAGED — log them into
  this file with a dated note when they work (that is how the library grows).

## ATMOSPHERES (fields & washes)

1. **Aurora Veil** — layered light curtains over night base. SVG tall
   gradient rects → feTurbulence(0.004-0.006 x 0.03-0.05, oct 2, per-layer
   seeds) → feDisplacementMap(scale 120-200) → blur(15-25) → mix-blend
   screen; 2-3 layers, green-first hues. Sky stories, hero hooks. D2
2. **Grain Pass** — tileable noise tile as repeating background
   (`AK.grainOn(el, {size: 280, strength: 45-60, seed})`, which makes the tile
   at the device ratio so one grain cell is one device pixel; a bare
   `AK.grainTile(280, ...)` at 280 CSS px puts each cell on 2 x 2 device px and
   read as a dot mesh in No.84's dark skies), mix-blend overlay, opacity 0.05-0.12.
   EVERY slide, final layer. NEVER a full-frame feTurbulence rect (10-40MB
   in the PDF; the tile embeds once). D1
3. **Mesh Wash** — 4-7 stacked radial-gradients (OKLCH stops) at varied
   positions over a base, optionally blurred colored divs; + grain. Quiet
   body-slide backgrounds. D1
4. **Conic Horizon** — conic/radial sweep `in oklch` + mask fade; a light
   source implied off-canvas. Dawn/energy/optimism beats. D1
5. **Nebula Displacement** — fractalNoise 0.002-0.01 oct 4 displacing a
   multi-hue gradient, blurred, duotoned to brand inks. Moody dividers,
   uncertainty. D2
6. **Paper Tooth** — fractalNoise 0.04 oct 5 → feDiffuseLighting
   (surfaceScale 2, distant light az 45 el 60). Editorial/serif "print"
   slides. D2
7. **Deep-Sea Scrim** — linear gradient black 0.55→0 opacity under text
   zones; verify worst-case contrast. Legibility fallback over busy art. D1
8. **Frost Panel** — backdrop-filter blur(12-18px) saturate(1.4-1.7) +
   rgba(255,255,255,0.10-0.14) fill + 1px lighter top edge. Data plates
   floating over scenes. D1

## STRUCTURES (generative systems)

9. **Streamline Field** — Hobbs flow field: angle grid = fbm(x·0.0012-0.002)
   × 2-2.5π, grid extends 50% beyond canvas, long curves stepped 0.1-0.5%
   of width, collision-spaced via occupancy grid (cell ≈ 7px), tapered
   width (fat middle). Currents, wind, migration, forces. D3
10. **Fur Field** — same grid, thousands of 5-15 step ticks from
    Poisson-ish starts. Texture panels, terrain shading, crowds. D2
11. **Topo Contours** — simplex/elevation grid → d3.contours (marching
    squares) → stroked nested polygons, optional elevation labels. The
    signature Alaska texture; "mapping the landscape" beats. D2
12. **Ridgeline Pulse** — stacked horizon polylines, y-offset per row,
    amplitude from data or noise, each FILLED with bg color before stroking
    (fill = occlusion), stroke alpha fades with row. Unknown Pleasures
    energy; time-series-as-terrain. D1
13. **Interference Rings** — brightness = Σ sin(dist(p, sourceᵢ)·f + φᵢ)
    from 2-4 sources, thresholded into bands or contoured. Broadcast,
    sonar, policy ripple-effects. D2
14. **Particle Drift** — particles advected through a field with fading
    trails (translucent bg rect per step, final frame only). Snow, data
    flow; count = the story's quantity. D3
15. **Voronoi Stipple** — Secord weighted stippling: darkness-weighted
    Lloyd relaxation via d3-delaunay, 40-80 iterations. Engraved portraits/
    objects, density maps. D4
16. **Halftone Plate** — dot grid, radius ∝ sampled luminance, screen angle
    15-45°. Retro-print figures, duotone photos-as-graphics. D2
17. **Dither Decay** — ordered Bayer/Floyd-Steinberg dithering as a texture
    gradient. Digital/degradation metaphors, brutalist accents. D2
18. **Circle Pack Fill** — collision-packed circles filling a silhouette,
    radius from data or noise. Composition/resource-pool stories. D3
19. **Truchet Weave** — random quarter-arc tiles forming endless pipes,
    seeded 2-state grid. Infrastructure, networks, complexity-from-rules. D1
20. **Mondrian Split** — recursive weighted rectangle subdivision,
    restrained fills + hairline rules. Structured covers, budget/allocation. D2
21. **Phyllotaxis Bloom** — θ = n·137.5°, r = c√n golden spiral, size/hue
    mapped to data. Growth, accumulation. D1
22. **Constellation Graph** — glow nodes + Delaunay/Gabriel edges over
    night base, 1-2 highlighted paths. AI/connectivity, supply chains,
    org webs. D2
23. **Chladni Curve** — Lissajous/harmonograph parametric line
    (x=sin(at+φ), y=sin(bt)) stroked with glow. Resonance, elegance
    dividers, abstract AI-math. D1

## CARTOGRAPHY & DATA

24. **Alaska Hero Map** — committed GeoJSON + canonical projection
    (`d3.geoConicEqualArea().parallels([55,65]).rotate([154,0]).fitExtent`),
    glow coastline, interior treatment varies (stipple/contour/hillshade/
    borough choropleth). Any geographic beat; brand signature. D3
25. **Great-Circle Route** — d3.geoInterpolate arcs between labeled
    endpoints, dash rhythm, interference rings at landing points. Cables,
    shipping, flights, exports. D2
26. **Choropleth Glow** — boroughs filled on dark base, OKLCH sequential
    ramp, thin luminous borders, DIRECT labels (kill legends). Regional
    comparisons. D3
27. **Orthographic Globe** — d3.geoOrthographic rotated to hero hemisphere;
    graticule10 wireframe + great-circle arcs + radial-gradient limb
    shading (light at 33%/28%); optional day/night terminator
    (geoCircle r=90 at solar antipode). Arctic/global framing — Alaska at
    the top of the world. D3
28. **ISOTYPE Rows** — repeated same-size pictograms, partial icon for
    fractions, one accent row. Quantities with human meaning (jobs, boats,
    homes). D2
29. **Big-Number Tile** — one huge tabular figure + unit + one-line context
    + hairline rule, Swiss-placed. The data breather slide. D1
30. **Annotated Line Poster** — one chart, direct end-labels, one
    highlighted series vs gray context, one leader-line annotation at the
    inflection. FT/Datawrapper grammar. D2
31. **Small-Multiples Grid** — 4-9 mini charts, shared axes, one panel
    highlighted. Comparisons without memory load. D3
32. **Prism Map / 3D Bars** — parallel projection ONLY (cabinet oblique:
    x + 0.5z·cos45°, y + 0.5z·sin45°), walls 2 shades darker by facing,
    h = k·value linear, grid/labels stay flat. Regional metrics,
    sparingly. D3
33. **Hillshade Relief** — numpy: gy,gx = gradient(elev); slope/aspect;
    hs = cos(zen)cos(slope) + sin(zen)sin(slope)cos(az−aspect), az 315
    el 45; multiply over hypsometric ramp (PIL pre-render, <img> in slide).
    Terrain heroes; also relights any grayscale art as emboss. D2

## 3D & DEPTH (the dimension bench)

34. **AK3D Terrain** — fbm heightfield (`AK3D.heightfield`), redistribution
    e=(1.2e)^3 for peaks, ridged 2(0.5−|0.5−n|) for ranges; Lambert +
    ambient 0.3-0.4; exp2-ish fog to sky color; plan the frame with the
    composition math in ak3d.js (horizonY = cy + tan(−pitch)·f). Epic
    landscape heroes, data-landscapes. D3
35. **Perspective Point Cloud** — project dots, r = r0·f/z, alpha ∝ f/z,
    z-sorted (`AK3D.points3d`); Fibonacci sphere (z=1−2i/(N−1),
    θ=i·π(3−√5)) for globes/clouds. Constellations, particle spheres. D2
36. **Depth-Weighted Wireframe** — mesh edges only, lineWidth = k/z, alpha
    falls with depth; far lines first. Blueprint/technical 3D; zero sorting
    bugs. D2
37. **Painter's Solid** — convex low-poly forms: backface cull (screen-space
    signed area) needs NO sort; concave scenes sort by centroid z
    (`AK3D.render` does both). Crystals, monuments, product forms. D3
38. **Isometric Block World** — 2:1 dimetric tiles: sx=(i−j)·W/2,
    sy=(i+j)·H/4 − h·rise; rows back-to-front = free occlusion; three-face
    light (top +15L / left base / right −15L), ONE global light; crisp
    12-20% alpha cast shadows along one direction. Systems, datacenters,
    infrastructure explainers. D2
39. **Cabinet Extrusion** — front face undistorted, depth at half scale 45°;
    walls darker, lid lightest. 3D type, extruded cards, honest 3D bars. D2
40. **CSS 3D Stage** — perspective: 800-1200px scene, preserve-3d object,
    faces rotate-then-translateZ; fake lighting with per-face gradient
    overlays; text stays vector-crisp under transform. GOTCHA: overflow/
    opacity/filter on ancestors flattens the scene; offset coplanar faces
    ≥1px. Typographic 3D heroes, exploded layer stacks
    (rotateX(54.7°) rotateZ(45°) + translateZ(i·60px) + per-layer shadow). D3
41. **Zdog Model** — declarative rounded pseudo-3D (parallel projection,
    stroke = volume); per-face Box colors give three-face light free; avoid
    intersecting shapes (per-shape z-sort). One updateRenderGraph() then
    screenshot. Friendly dimensional icons/mascot moments. D2
42. **Multiplane Parallax** — 3-7 discrete layers: scale 0.72^i, atmosphere
    lerp (i/n)^1.4, DOF blur ∝ |z−z_focus|, ONE sharp focal plane, dark
    repoussoir foreground bleeding off-frame. The default "deep 2D" scene
    recipe. D2
43. **Gradient Solids** — sphere: radial-gradient(circle at 33% 28%, light,
    mid 45%, dark 80%) + 4% hard highlight + ground shadow; cylinder:
    symmetric linear band; cone: converging band. 90% of geometric shading
    needs. D1
44. **SVG Phong Emboss** — blur(SourceAlpha 3-5) as bump →
    feSpecularLighting(surfaceScale 4-8, exponent 15-25, distant az 225
    el 45) → composite over source; feDiffuseLighting for matte clay.
    Badges, chiseled type, molded panels. Set color-interpolation-filters
    explicitly. D3
45. **Layered Shadow Elevation** — stacked shadows in geometric series
    (1,2,4,8,16px offsets/blurs, equal ~0.2 alpha), y ≈ 2x, shadow color =
    darkened bg hue never black. Which-layer-floats hierarchy. D1
46. **Volumetric Shafts** — 5-9 wedge polygons fanning from the light,
    alpha 0.04-0.12, screen/lighter blend, noise-masked; dust motes inside.
    Drama, reveals. D2
47. **Neon Layering** — ≥3 same-hue glow layers with growing blur
    (0 0 5px / 20px / 40px) + near-white core. Signals, night-tech. D1
48. **Long Shadow** — silhouette extruded 45° (stacked 1px shadows or one
    skewed fading polygon to frame edge). Flat-design dimensionality. D1
49. **WebGL/SwiftShader — SUPERSEDED (2026-07-11)**: the GPU path is now
    PROVEN and first-class via the committed akthree bench; see #87. The old
    warnings survive as rules inside #87 (probe, sentinel, fallback design).

## RENDERED 3D (the GPU + raymarch bench — NEW 2026-07-11)

The 2D-to-3D leap. Verified in this container: WebGL2 runs via SwiftShader
(ANGLE/Vulkan "Subzero") and a full PBR frame at 2160x2700 costs ~70ms to
render (~3-9s per slide all-in). Every deck now has access to REAL rendered
artwork. Doctrine still applies: perspective for scenes, never for quantities;
text stays DOM/SVG; one imaginary light per deck; fog in the sky's hue.

87. **GPU PBR Scene (akthree)** — three.module.min.js (r170, committed) +
    `assets/js/akthree.js`. Physically-based materials (gold/steel/clay/
    plastic/ice/emissive presets from the brand world), 2048px PCFSoft shadow
    maps, ACES tone mapping, procedural IBL (`AKT.environment`: an emissive
    softbox room through PMREMGenerator, so metals get REAL reflections with
    zero texture files), three-point illustration rigs (`AKT.rigs.arcticNight
    / goldenHour / galleryWhite`), geometry helpers (lathe / tube-on-path /
    extrude-with-bevel). HARD RULES: `setPixelRatio` BEFORE `setSize` (the
    bench does it; hand-rolled three code that reverses them silently renders
    1x); `await AKT.snapshot(R)` and CHECK `.ok` (black-frame sentinel: reads
    24 px, catches the documented headless first-paint race and silent-2D
    fallback); always design a Canvas/AK3D fallback for `AKT.webglOK()===false`;
    render into an OFFSCREEN canvas and `drawImage` onto the slide's 2D canvas
    when compositing with 2D art or akpost. Hero scenes, monuments, object
    still-lifes, dimensional systems. D3
88. **SDF Raymarched Hero (aksdf)** — `assets/js/aksdf.js`, pure-JS CPU
    sphere-tracing for ORGANIC sculpted forms meshes are bad at (blended
    blobs, carved monuments, molten masses). Primitives + quadratic smin (the
    only safe smin: never overestimates distance) + twist/repeat/fbm
    displacement (thin-shell: only when |d|<0.12); tetrahedral normals; 5-tap
    AO applied to sky/indirect ONLY (never the key term: Quilez rule); single
    soft-shadow ray (k~14); fresnel rim; two-tone warm-key/cool-shadow ramp;
    ACES + gamma out. Render at 480x720 internal into a box and upscale (the
    softness reads painterly); ~5-15s for <=12 primitives; `deadlineMs`
    degrades shadows->AO, never aborts. Carved tunnels go near-black: raise
    the indirect floor or light them with an emissive material. One hero
    panel per deck, cache by seed. D4
89. **Film Grade Pass (akpost)** — `assets/js/akpost.js`. THE finishing move:
    call `AKPOST.grade(ctx,{...})` once on the ART canvas after all drawing.
    Researched op order (not optional): bloom (linear, brights) -> exposure ->
    saturation -> log-contrast (pivot 0.18) -> ACES filmic -> display gamma ->
    lift/gain split-tone -> luminance-masked soft-light grain -> IGN dither
    (kills 8-bit banding; ALWAYS on with large soft gradients) -> unsharp
    mask. House grade for the dark-arctic register lives in the file header.
    Restraint: aberration only on hero-art slides (never data/type); total
    texture budget (grain+dither+feTurbulence) <= ~10%; brand-exact marks
    (gold Polaris, wordmark) stay DOM/SVG so the grade never shifts them.
    `AKPOST.depthGrade(d)` returns the atmospheric-perspective numbers
    (mix/contrast/chroma/blur) for layered 2D scenes. D2
90. **OKLCH Material Ramps + Gradient-Map Underpainting (akcolor)** —
    `assets/js/akcolor.js`. Perceptually even palette math: `AKC.ramp(base,
    {steps:7, keyHue, ambientHue, drift})` builds 5-7 step material ramps
    with the chroma bell (peak at L~0.55) and hue drift toward the key in
    light / ambient in shadow ("warm light, cool shadow", numerically).
    `AKC.mixOklab` for gradients (no gray dead zone); `AKC.gradientMapLUT` +
    `applyGradientMap` remaps a grayscale value-study underpainting through a
    brand ramp: instant "everything in one light" cohesion. Gamut-maps by
    CHROMA reduction at constant L/H (never RGB clamping). Use ramp steps for
    shading instead of ad-hoc lightening. D2

## SUBJECT ICONS (story-anchor illustrations)

49b. **SpawningSockeye** (NEW 2026-07-09) — a side-profile spawning sockeye
    salmon as a single filled SVG path set: humped dorsal back, hooked upper
    jaw (kype), forked caudal fin, dorsal/adipose/anal/pelvic/pectoral fins,
    a top-lit vertical body gradient (light dorsal to deep belly), an
    olive-green head (the iconic spawning coloration) with a bone eye, and a
    dashed lateral line. Outer silhouette at hero weight, fin seams at fine.
    Reads unmistakably as salmon at 432px thumb. Doubles as a DATA ANCHOR:
    the fish can wear story marks (a hand tally-stroke and a machine
    bounding box) so one object states a whole thesis. Portable, offline,
    deterministic. Used as the cover + close bookend of "One River, Two Ways
    to Count It." Generalizes: build other AK subject icons (a boat, a
    turbine, a drone-in-a-box) the same way — one confident filled path,
    profile-heaviest outline, one gradient, one accent, grain over the fill. D2

49c. **Subsurface Cutaway Panorama** (NEW 2026-07-11) — an engineering
    cross-section of the ground drawn as a cabinet-extruded folded-strata slab
    and sliced as a PANORAMA SPINE: strata tops are pure functions of
    globalX = slideIndex*1080 + localX (`yTop_i(gx) = base_i - amp*sin(2π(gx-x0)/λ)`
    for a gentle anticline), so adjacent panning slides seam EXACTLY while the
    camera pans across features (reservoir region -> pipeline+valve ->
    surface demand). Bands are material-coded (#65 crosshatch: dense shale seal /
    sparse porous sandstone / blue gas stipple); depth from cabinet extrusion +
    atmospheric fade to a basement haze + a blurred repoussoir clod. Two devices
    ride the spine: a per-slide RESERVOIR-LENS STATE MACHINE (empty -> depleted
    stipple -> filling gas-blue -> dashed phantom "unconfirmed") that doubles as
    the story's progress, and a shared object whose state flips (a valve OPEN with
    flowing dashes -> SHUT with an amber lock-bar across the hub + cold downstream).
    The surface line does double duty as the demand skyline (home plateau vs a
    single tall load bar). Cover/close are pulled-back whole-slab bookends of the
    same section. Honest: all quantities stay in parallel projection (cabinet
    bars, #39), never perspective. Label discipline is mandatory: primary text in
    the sky zone (y<=~560), every in-section readout on a dark plate/knockout.
    Used as the hero of "The Cook Inlet Gas Machine." Generalizes to any
    infrastructure-in-the-ground story (pipelines, aquifers, mines, permafrost,
    cables). D3

## TYPE & CAROUSEL MECHANICS

50. **Title-Card Hook** — 120-170px display (high-contrast serif or wide
    grotesk), hand-broken lines, optical-left alignment, mono credits
    footer, over one atmosphere. Always a cover candidate. D2
51. **Knockout Reveal** — art inside giant letterforms (background-clip:
    text or SVG text mask), field continues faintly outside at ~10%. Covers
    where one word IS the story. D2
52. **Echo Outline Type** — offset stroked copies (-webkit-text-stroke /
    shadow stack) fading back. Motion/emphasis without imagery. D1
53. **Variable-Axis Crescendo** — same word set in rising wght/wdth via
    font-variation-settings across slides — type as the progress motif. D2
54. **Panorama Spine** — one master field n·1080 wide, sliced per slide
    (same seed, camera x += 1080); only art crosses cuts; text ≥80px inside
    columns. The continuity chassis. D3
55. **Motif Ticker** — small recurring glyph in a fixed corner advancing/
    filling per slide, doubling as progress. D1
56. **Duotone Unifier** — feColorMatrix saturate(0) → feComponentTransfer
    table ramp to two brand inks — forces any mixed visuals into one
    system. D2
57. **Frozen Dash Motion** — stroke-dasharray rhythms with per-element
    dashoffset implying motion direction in a still. Routes, flows,
    timelines. D1
58. **Closing State-Ring Counter** (NEW 2026-07-12) — a cyclic process (N
    named stages) drawn as N arcs of a ring; the ring advances one arc per
    narrative beat and SEALS shut (bridge the top gap with a gold accent +
    Polaris) at resolution, doubling as the deck's progress counter. RULES
    that make it read: unlit arcs must be a clearly DIM GRAY (not a faint
    tint of the lit hue) or brightness-only increments read as a static logo
    at corner/thumb size; pair with an EXPLICIT quantized label (a small mono
    "N / 4") so the fill count is unambiguous; the full-size version can host
    the stages as labeled blocks at the clock positions with cased signal
    arcs BETWEEN them (leave a >=30deg gap so arrowheads never collide with a
    block plate; draw plates BEFORE arcs so arrowheads are never covered). A
    central subject (an ember, a target) can be "hunted" by the loop. Used as
    the hero + continuity motif of "First Machine to the Fire" (the
    detect/decide/dispatch/douse autonomy loop). Generalizes to any pipeline,
    control loop, decision cycle, or multi-stage process story. D2

58b. **FIRM/SOFT Dividing Rule** (NEW 2026-07-13) — a continuity motif where a
    single vertical rule splits every slide into two argued halves distinguished
    by TYPE WEIGHT, not just color: one side SOLID (certain / real / dated), the
    other GHOST (dashed drafting phantom-lines #67, outlined, "proposed"). The
    rule's x-position and state MIGRATE with the narrative (centered at the setup,
    shoved toward whichever side the beat is about, a centered ledger spine at the
    reckoning) and it SEALS into a climactic bar at synthesis (here a gold, beveled
    "closed door" = the executive-session decision boundary) then SPLITS OPEN into
    the closing question. Doubles as the progress indicator. RULES that make it
    read: the two sides must be legible on their own merits (SOFT readable copy
    stays SOLID in the ghost hue, only containers/rules go dashed, or contrast
    fails); keep the argued figures in their own units on each side and print a
    "different units, not one sum" guard if they are not comparable; the seal is
    the deck's single saturated-accent moment (gold budget). Used as the hero
    system + continuity of "The Interior's Power Math" (firm gas capacity now vs a
    still-proposed AI load). Generalizes to any certain-vs-speculative, cost-vs-
    benefit, or who-decides-who-pays story. D2

58c. **Thermal Search-Grid Motif** (NEW 2026-07-17) — a drone's-eye perspective
    ground grid living in the lower field of every slide that CHANGES STATE with the
    narrative and doubles as the progress read: idle scan (cover) -> sweeping with a
    found dot + interference rings (stakes) -> a counting lattice behind ISOTYPE
    figures -> wide+soft for a breather -> ONE cell white-hot LOCKED as a rendered CNN
    detection (a small subject in a gold bounding box with corner ticks, over AK3D
    thermal terrain) -> forks into two labeled branches for an AI-vs-human honesty
    beat -> a single sealed node whisper at the close. Perspective grid: fixed
    vanishing point, horizontal rows spaced pow(t,1.7) toward the horizon, verticals
    fanning from the VP; a "lit" cell is a warm gradient quad; keep the grid in the
    LOWER field (y > ~760) so it never overprints the cold upper-sky text zone. Pairs
    with a THERMAL palette (ember/amber/white-hot on cold navy) and a warm-river
    edge-tease. RULES: the state change must be a SHAPE change (found dot, locked box,
    fork), not brightness-only; the white-hot detection is the deck's single hottest
    point and the gold budget's anchor. Used as the hero + continuity motif of "No
    Road Out. Quinhagak Flies Its Own Eyes." Generalizes to any sensing / detection /
    search-and-rescue / monitoring story. D2

58d. **Isometric Wiring-Diagram + Evolving Conduit** (NEW 2026-07-18) — a whole
    deck built as ONE shared 2:1 dimetric isometric world (screen sx=(i-j)*W/2,
    sy=(i+j)*H/4 - z*rise; draw rows back-to-front for free occlusion; one global
    upper-left light with three-face shading top/left/right and a 14% cast shadow
    thrown down-right) whose focal objects change per beat, tied together by ONE
    glowing CONDUIT that changes SHAPE every slide and carries a small gold
    progress tick: cut by the right edge (cover) -> splits at a gold junction
    (the on/off distinction) -> a SEVERED blunt stub with a visible black GAP to a
    DETACHED slate island (off-grid) -> snaps LIVE into a gold anchor node on a
    cyan web (on-grid) -> forks into two EQUAL tapered arrows at a gold pivot (the
    two-way mechanism) -> flattens into a data baseline -> a dormant hairline at
    rest (breather) -> a SOLID gold stub vs a DASHED phantom void (#67) (adopted
    vs pending) -> a sealed gold ring (close). RULES that make it read: the state
    change must be a SHAPE change not brightness; the OFF/disconnected subject is
    a slate slab with NO glow (this is what makes "not on your grid" legible at
    432px with zero words); keep the conduit routed AROUND all DOM text at plan
    time (canvas ink is invisible to qa.py); one gold budget (junction, node,
    pivot, tick, seal). CRAFT CAVEAT (run 10 scorer): schematic iso reads FLAT
    unless the ONE hero/focal node is a genuinely RAISED 3D object (iso pedestal +
    three-face base + real contact shadow, not a flat disc) and the DOF context
    grid is present enough to register; raised slabs/boxes (the island, the
    anchor) read dimensional, a flat disc does not. Used as the hero + continuity
    chassis of "On the grid, or off it." Generalizes to any on-grid-vs-off-grid,
    network, supply-chain, or infrastructure-siting ARGUMENT deck. Pure Canvas 2D,
    offline, no GL. D3

## LINE & DIAGRAM FLAIR

The meta-law from every lineage (ink, drafting, cartography, transit maps,
Tufte): lines carry meaning through DIFFERENTIATED WEIGHT; craft = a small
fixed system of weights/dashes/terminators applied with total consistency.
Uniform line weight is the #1 amateur tell.

**The five-token weight system** (CSS vars, at 1080px width; forbid
off-token widths — assign by MEANING):
`--w-hair: 0.75px` (hatching, grids, scaffolding) · `--w-fine: 1.25px`
(detail, leaders, dimensions) · `--w-std: 2px` (default object stroke) ·
`--w-bold: 3.5px` (emphasized/cut edges) · `--w-hero: 5.5px` (THE key path,
outer silhouette).

**Tufte opacity tiers**: data 1.0 / labels 0.75 / axes 0.4 / grid 0.10-0.15.
Grey for context, ONE accent for focus.

58. **Profile-Heaviest Rule** — outer silhouette gets hero weight; interior
    seams hair/fine ("everything relates to the distance between adjacent
    surfaces"). Any object illustration. D2
59. **Tapered Ribbon Stroke** — polygon-from-centerline: sample path every
    4-8px, offset ±w(t)/2 along normals, fill; w(t)=wMax·sin(πt)^0.7. Hero
    connectors, hand annotations. D3
60. **Chisel-Nib Ribbon** — constant-angle extrusion ±(nib/2)(cos40°,sin40°);
    width varies with direction like a broad pen. Calligraphic arrows,
    swashes. D3
61. **Low-Pass Wobble (xkcd)** — perpendicular displacement by SMOOTHED
    noise (2-3 neighbor-average passes), amplitude 1.5-4px, always seeded;
    + white casing under the line at ~4x width. Napkin-sketch voice ONLY;
    never on dense data; never sub-1.5px. D3
62. **Rough Double-Stroke** — every outline drawn twice with independent
    seeded jitter (roughness 0.8-2.5, bowing ~1); overlap reads as ink.
    Premium decks prefer taper + slight bowing over full wobble. D2
63. **Seeded Hachure Fill** — parallel hairlines at −41° (off-45 feels
    hand-set), gap 4x strokeWidth, weight 0.5x, jittered ends. Sketch/patent
    fills. D2
64. **Density-Ramp Hatching** — generated line ARRAY (not <pattern>) with
    spacing 4→12px as a function of position, clipped to shape — hatching
    as shading; monochrome depth. D3
65. **Cross-Hatch Material Code** — 45°+135° hair crosshatch = dense/solid;
    sparse parallels = light/transparent; stipple = soft. Region coding
    without color. D2
66. **Stipple Tone Field** — Poisson-disk dots (min-dist ∝ 1/√density),
    r 0.8-1.5px, blue-noise never grid-jitter. Soft shadows, terrain. D4
67. **Alphabet-of-Lines Dash Kit** — hidden `7 4` / center `24 5 5 5` /
    phantom `30 5 6 5 6 5` at 1.25px; centerlines overshoot shapes 8-12px
    and cross at hole centers. Implied states, symmetry axes, ghosts. D1
68. **pathLength Dash Symmetry** — set pathLength="100", pick dasharrays
    dividing evenly so both ends land on full dashes. Every visible dashed
    rule. D1
69. **Round-Cap Dot Rhythm** — dasharray "0 N" + round cap = perfect dots
    at N≈3-4x width. Dotted leaders, soft boundaries. D1
70. **Scotch Rule** — the editorial thick-thin pair: 4px rule + 3px gap +
    0.75px hairline (thick toward the content head). Section headers,
    mastheads. D1
71. **Rule Terminals** — end major rules with ONE chosen flourish (4px dot,
    6px perpendicular tick, or 45° cut) used deck-wide. D1
72. **Leader-Line Discipline** — oblique 30-60° (snap 15°), 18-24px
    horizontal elbow at the text end; terminator encodes target: arrow=edge,
    5px filled dot=face, 45° tick=dimension; leaders never cross. D2
73. **Dimension Call** — extension lines: 4px gap from object, 6px
    overshoot; 3:1 arrowheads (~10x3.3px); centered small-caps value;
    rows 24px then 16px apart. "2.4x wider" spatial claims. D2
74. **Haloed Balloon Numbers** — 24-28px numbered discs with 3px
    canvas-color halo ring, mono numerals, leaders to parts. Step/part
    enumeration over art. D2
75. **Hatch Knockout Windows** — blank rounded-rect holes punched in any
    texture behind labels (numerals never sit on hatching). D2
76. **Junction Dots & Hop-Overs** — connection = filled dot 2.5-3x width;
    crossing-no-connection = semicircle hop r≈2.5x width; NEVER a 4-way
    dot junction (offset into two Ts). Any line-crossing diagram. D2
77. **Octolinear Snap** — all segments 0/45/90/135°, bends rounded at
    r=2-3x width, uniform weight, even stop spacing (Beck/Vignelli).
    Journey/pipeline/roadmap "transit" slides. D3
78. **Interchange Roundel & Station Ticks** — stops = perpendicular ticks
    (length ≈ width); major nodes = white-filled circle + ring (ring ≈
    width, d ≈ 2.2x width). Milestones on transit lines. D1
79. **Cased Line (Halo Stroke)** — every line crossing texture drawn twice:
    casing at width+3px in canvas/darker color underneath. Universal
    map-grade legibility. D1
80. **Neon Triple Layer** — same path 3x: 12px @25% blur(8) → 6px @55%
    blur(3) → 2px near-white core. ONE glowing path per slide. D2
81. **Segment-Interpolated Gradient Stroke** — 30-60 getPointAtLength
    segments, per-segment interpolated color, round caps hide seams.
    Flow direction, temperature along a path. D3
82. **Marker Arrowhead Set** — <defs> markers, orient="auto-start-reverse",
    markerUnits="strokeWidth", fill="context-stroke"; filled 3:1 =
    technical, open 35° chevron = editorial, barbed concave-back = ink.
    ONE shape per deck. D2
83. **Drafting Furniture Kit** — crop-mark Ls (20px, offset 8px, never
    touching), registration circle+cross (r7, low opacity), plus-grid at
    intersections (10px arms @10%), title block (hairline table, mono
    small-caps, 2.5px outer border, bottom-right). Blueprint/document
    framing. D2
84. **Instrument Corner Readouts** — mono small-caps telemetry (tracked
    +8-14%, 60-75% opacity): coordinates, checkerboard scale bar (4-6
    segments, 8px tall), tiny axis glyph — small and inconspicuous. D2
85. **Curve Exit Discipline** — edges exit nodes PERPENDICULAR to the node
    boundary, then bend; S-link control points at 1/3 and 2/3 span,
    Δ = 0.4·|x2−x1|. Pick ONE routing voice per deck: orthogonal
    (engineered) / octolinear (transit) / cubic Bézier (organic). D2
86. **Lynch Urban Glyphs** — paths = bold lines, edges = toothed/hatched
    barriers, nodes = circles, districts = loose hatched blobs, landmarks =
    stars. Ecosystem/landscape diagrams that shouldn't look like org
    charts. D2

**The four line voices** (never mix cap styles or wobble regimes within a
slide; contrast voices across a deck deliberately — clean art + hand-ink
annotation is the strongest pair):
- **Drafting**: 58, 67, 72, 73, 75, 83 + butt caps/miter joins
- **Transit/Systems**: 76, 77, 78, 79, 82 + round/round
- **Hand-Ink**: 59, 60, 61, 62, 63, 71 + one seed per slide
- **Instrument/Editorial**: 68, 69, 70, 74, 80, 81, 84

58e. **Source-Provenance Evidence Tags** (NEW 2026-07-19) - an honesty beat that renders
    a story's SOURCING state as design, for single-source or thinly-sourced decks. Two
    title-block plates (#83) sit side by side: a LEFT plate drawn SOLID with a gold
    "SOURCED" / "VERIFIED" stamp naming the fetched source and date, and a RIGHT plate
    drawn as a DASHED phantom (#67) with a gray "NOT CHECKED" stamp naming what could not
    be independently verified (a paywalled primary paper, a 403, a single secondary source).
    Weight and dash state, not just colour, carry the meaning: solid = confirmed, ghost =
    unconfirmed. Pairs naturally with a scale beat (one lit tick on a vast empty plain =
    "one embankment, not the region") so the deck's factual LIMIT and its factual SOURCE
    are both drawn, not footnoted. RULES: the gold "SOURCED" stamp is the slide's single
    saturated-gold moment (gold budget); keep each plate to a stamp plus <= 2 short mono
    lines; the primary-source disclosure MUST also ride into the first comment. Used as the
    honesty beat of "Reading the Frozen Ground at the Top of America" (a single-source
    permafrost digital-twin deck). Generalizes to any deck built on one source, a press
    release ahead of a paywalled paper, or a claim the studio could not fully verify. D2

58f. **Single-Signal-That-Never-Multiplies motif** (NEW 2026-07-21) - a continuity + honesty
    device for any "better instrument, not a fix" story. ONE small warm accent-point (here a gold
    beluga "call") is the deck's only warm element, and it changes STATE across every slide (cover
    faint call in the murk -> passes the detect ring -> a needle punching up through a noise band ->
    resolves into the lit species channel -> the single datapoint on the honest chart -> seals into
    the Polaris at close) but is NEVER duplicated into a chorus. The restraint carries the argument:
    a clearer signal is not more animals. Pair with (a) a visibly UNCHANGED environment between the
    first content slide and the turn slide (same cold water = the world the instrument cannot move),
    and (b) a mono depth/telemetry readout that advances as the progress meter. RULES: the accent is
    the strict single-hue budget, audited on EVERY secondary label so nothing else leaks warm; cool
    (snow/ice/steel) everything that is not the signal; a functional "stop/blocked" role may use a
    distinct red without breaking the warm-accent budget. Used as the spine of "A Better Ear Is Not a
    Recovery". Generalizes to monitoring/detection/measurement stories whose point is that sensing is
    not solving. D2

58g. **Boundary-Box Limit beat** (NEW 2026-07-21) - the honesty TURN drawn as a diagram. The
    instrument (a compact glyph of the machine + its one output token + a mono "OUTPUT: WHERE AND
    WHEN" chip) sits INSIDE a dashed drafting boundary box; the forces the machine cannot touch
    (noise, prey, habitat) sit OUTSIDE it, drawn as arrows that travel toward the box and STOP dead
    at the wall with a short red blocked-cap and NO intake port. The visual claim: the instrument
    measures the subject, it cannot move it. Keep the box's interior output cool/gold-single and the
    blocked-caps red (functional stop colour); route all labels in DOM/SVG on knockout plates; place
    the box near optical centre so the lower third is not dead. Used as S8 of "A Better Ear Is Not a
    Recovery" (measures but cannot move the whale). Generalizes to any deck arguing that a tool's
    output is narrower than the problem (monitoring vs recovery, prediction vs prevention, a metric
    vs the thing it measures). D2

58h. **Cadastral-Plate-on-Relief + Evolving Parcel Motif** (NEW 2026-07-22) - a chassis
    for any land / place / public-decision / siting story. Build a shared oblique AK3D
    hillshade-relief terrain (fbm heightfield, Lambert + exp2 fog, akpost grade) with the
    SAME seed + camera on every "ground" slide so the backdrop is literally continuous,
    and stamp ONE gold cadastral PARCEL polygon on it as the recurring hero that changes
    STATE with the narrative (dashed "proposed" -> filled "deed" + dimension -> use-zone
    stipple -> dashed "speculative/unbuilt" footprints -> intact vs an adjacent
    jurisdiction boundary -> faint distant ghost -> flat on a process timeline -> resolves
    into the Polaris). Pair with a top-down PLSS section-grid PLAT register for the
    data/process beats (a 6x6 township inset encodes acreage honestly as "about N of 36
    sections"), and let the deck-level "camera move" be the register shift from oblique
    GROUND to top-down PAPER (ground -> paperwork -> your comment). RULES that make it read:
    reserve gold for ONE meaning (the land at stake) and HOLD IT OUT entirely on the pure
    data slide so the meaning holds; a second cool accent (forget-me-not) carries the human/
    town voice with zero cross-leak; edge-tease a section line off the right of the ground
    slides. CRAFT CAVEAT (scorer, run 14): a flat SVG polygon does NOT read as a RAISED
    plate even with stacked drop-shadows, and a low-poly heightfield reads coarse under
    zoom - for the ONE dimensional hero beat build a real extruded solid (visible side face
    + contact shadow) or apply the 2.5D relit-heightfield Sobel form-shading helper. Used as
    the hero + continuity chassis of "The Giveaway, Surveyed" (AIDEA Houston land conveyance).
    Generalizes to any land-lease, siting, zoning, boundary, or public-comment story. D3

91. **Carved Snow Surface (aksnow)** — `assets/js/aksnow.js`. The modelled-ground
    bench, and the answer to nine runs of artwork craft scoring weakest.
    `AKSNOW.surface(cx, {top, x0, x1, bottom, lit, shadow, seed, lightDeg,
    windDeg})` turns a crest contour into a snow mass that reads as CARVED
    rather than as contour lines. Five parts, and the first three are the whole
    difference: a ridge is drawn as a LIT windward edge plus a DARK lee edge
    beneath it, not one stroke; line weight tapers along each mark and scales
    with depth, so weight VARIANCE carries the texture; crests throw specular
    glints. Plus a wind-polish micro-streak population so the space between
    ridges is never bare ramp, and an order-independent value ladder drawn as
    strips (a fill-to-bottom ladder run dark-to-light silently flattens the
    whole mass to one value, which is exactly what shipped on 2026-07-30's
    first pass). `AKSNOW.contactShadow()` gives the two-part contact-plus-
    ambient shadow the doctrine specifies and slides keep omitting; it THROWS
    on a pure-black colour. Verified by `tests/aksnow_verify.py`, which renders
    the old hatch and the new surface over the identical contour and gates four
    features. PERFORMANCE NOTE: `cx.filter` applies per draw op, so blurring a
    surface made of ~850 strokes blurs 850 times and will blow the render
    timeout. Draw into an offscreen canvas and blur once at composite. D2

92. **Slope-and-Aspect Hachure Field (akhachure)** — `assets/js/akhachure.js`.
    `AK.hachureField(cx, {x,y,w,h,seed,height,cell,passes,sunAz,sunEl,sunJitter,
    color,alpha,minWidth,maxWidth,lenScale,jitter,bend,slopeGamma,relief,
    probes})`. The answer to the diagnosis that finally named the standing
    craft weakness: our detail is uniform because our stipple and tooth fields
    are parameterised by POSITION, so a declared falloff is a gradient laid over
    a texture that is otherwise the same everywhere, and a reader can't see it
    (proved twice, 2026-08-02's tooth falloff read to nobody). A hachure field
    is parameterised by the DATA UNDER IT. One short stroke per grid cell, WIDTH
    from the local slope of a height field, ROTATION from the local aspect,
    running down the line of steepest descent. Strokes are drawn LONGER than
    their cell so neighbours blend into a field rather than a stamp grid; cell
    positions are jittered; each stroke is bent by one perpendicular control
    point; and the whole field is redrawn several times at low opacity with the
    sun azimuth varied per pass, so shadow detail ACCUMULATES instead of
    stacking. `lightBias` drops strokes on faces turned toward the key, which is
    what makes it read as shading rather than as texture.
    THREE THINGS THAT MAKE IT DIFFERENT FROM EVERY FIELD WE HAD:
    (a) `height` is REQUIRED and has NO DEFAULT, on purpose. A default noise
    field would let a slide buy the look without the data, which is the exact
    failure the file exists to stop. `AK.hachureFromGrid(values, cols, rows)` is
    the honest path from a table of story numbers to a shaded field with no
    noise in between.
    (b) ALL randomness is normally distributed (Box-Muller off a seeded
    mulberry32), never uniform, per the 2026-08-02 note that uniform randomness
    is the tell of a machine-made mark. Still byte-identical run to run, no
    Math.random, clears the determinism gate.
    (c) It RETURNS ITS OWN EVIDENCE. `widthRatio` is max/min stroke width over
    the field, and `probes` takes named CSS-px rectangles and returns each one's
    mean stroke width and mean slope. That turns "the detail is data-driven"
    from a claim in prose into a number a dossier declares before the build and
    a pixel critic is asked to contradict from the render alone, which is the
    process fix that worked on 2026-08-02's palette claim.
    Lineage: hachures standardised by Lehmann, 1799; the modern form is slope-
    and-aspect hachuring, showing slope, aspect and flow direction at once; the
    browser recipe follows Woodruff's sketchy-relief method
    (https://andywoodruff.com/blog/hachures-and-sketchy-relief-maps/).
    DATA HONESTY: this is FORM shading. It is honest about relative steepness,
    which is what it draws. Never ask a reader to read a magnitude off it;
    quantities stay in parallel projection with a printed scale. Never draw it
    under type without an opaque knockout plate, because qa.py's collision check
    is DOM-only and text-against-geometry is a recurring hard fail. Verified by
    `tests/akhachure_verify.py`. D2
    **ON A DEM, USE THE RANKED FORM, `AK.rankHachure`** (added 2026-12-15 by the
    weekly pass, after fur on No.68, No.101 and No.138 slide 05). One stroke per
    lattice cell, here or hand-rolled, feathers both flanks of every ridge like a
    fern and knots where fall lines meet: on a test hill 3,436 of 4,784 lattice
    strokes came within 1.5 px of another. `AK.rankHachure(cx, {x,y,w,h, height,
    interval, sep, maxLen, minLen, seed, skip, style})` starts each stroke on a
    contour and runs it down the fall line to the next, so strokes stand in ranks
    along the contours, steep ground gets short strokes and gentle ground long
    ones, ground too flat to reach the next contour inside `maxLen` gets none,
    and no stroke comes within `clear` (0.6 of `sep`) of another. `height(x, y)`
    is the DEM in the context's own pixels, smoothed to a few stroke lengths
    first; `style(k, x, y, gx, gy)` returns `{color, width}` with k at 0 for
    gentle and 1 for steep. Measured on No.138's Susitna window at 1080 wide,
    relief to 1,400 m: `interval: 45, sep: 3.2, maxLen: 18, minLen: 3.5, reach:
    0.9`, width 0.5 + 1.1k, alpha 0.34 + 0.5k in the lee and 0.2 + 0.3k lit,
    read as engraved relief at 100 percent and as mountain texture at thumb;
    `interval: 70, sep: 5` read as scattered grains. Pick `interval` so the
    ranks on the steepest ground stand 5 to 8 px apart. Never write a lattice of
    fall-line strokes by hand. Verified by `node tests/akhachure_rank_verify.mjs`.

93. **White-Line Intaglio Surface (akengrave)** — `assets/js/akengrave.js`. THE
    ENGRAVER'S BENCH, and the answer to modelled tone with genuine detail
    everywhere instead of a uniform hatch. Committed 2026-07-31 for No.21 and
    then LOST, because it was never given a number here and the directors room
    reads this file. Five consecutive decks did not use it and artwork craft was
    the weakest criterion in four of them. That is the lesson: a capability that
    exists in code and not in the index does not exist.
    `AKENGRAVE.create({seed, light:{azDeg, elDeg}})`, then
    `await document.fonts.ready`, then `eng.reserve(AKENGRAVE.boxesFor(sel))`,
    then `eng.surface(cx, {region, form, tone, budget, inkLo, inkHi, wMax,
    crossDeg, seedDeg, step, feather})`.
    FOUR RULES IT IMPLEMENTS: the lay wraps the form (direction is the modelling,
    before any value); THE SWELLED LINE (a stroke tapers at both ends and widens
    in the middle, drawn as a filled tapered polygon, never a stroked path);
    three separately gated channels (mainline always, crossline only where
    `tone <= 0.45`, interdots only where `tone <= 0.22`, which is a per-region
    DETAIL BUDGET expressed as a drawing system); and thickness set PER STROKE by
    the light, `0.75 + (wMax-0.75) * pow(1-ndotl, 1.6)`.
    LOW `tone` MEANS DARK. Getting this backwards inverts the whole detail budget.
    A LOW RAKING KEY IS A CRAFT DECISION, NOT A MOOD. Elevation 20 to 30 spreads
    `ndotl` across nearly its full range so the swell is LEGIBLE; a high key
    flattens every stroke to one width and gives back the uniform hatch the bench
    exists to avoid. Elevation under about 15 collapses the other way, with every
    face in shadow at `wMax`.
    `form` IS AN ARBITRARY `(x,y) => height`, so it does not need a heightfield.
    Any object takes a crude proxy solid (a cylinder, a plateau, a torus section),
    and No.27 went further and made `form` a STORY QUANTITY on every slide, with
    each frame printing `SURFACE = <what> (<claim-id>)`. That turns the craft into
    an editorial argument and it is the strongest use of this bench so far.
    `AKENGRAVE.punchReserves(ctx, boxes, {blur, pad})` IS THE OTHER HALF OF THE
    RESERVE, for a field the SLIDE's own loop drew rather than the bench: a
    destination-out punch of BLURRED RECTANGLES on the offscreen canvas, before
    the composite. Never a radial gradient. A radial punch's outer radius is half
    the box's longest side, so on a 900px line of type the circle fades out
    before the ends of the line and the field stays over the first and last
    words; qa.py reads that as a worst-point contrast failure against a healthy
    box mean and now names the cause. No.55 inherited the radial form on two
    slides and both findings died on the one change.
    `reserve()` IS THE STRUCTURAL KILL FOR TEXT AGAINST GEOMETRY, a hard fail in
    3 of 10 runs, because qa.py's collision walk is DOM-only. It takes MEASURED
    boxes after `fonts.ready` and multiplies lay density to zero inside them with
    a feather, so the colliding stroke is never generated and there is no plate to
    size wrong. It also makes contrast a computed constant, since the region's
    base fill is what sits under every label.
    PERFORMANCE: `normalAt` calls `form` four times per sample and `_walk` samples
    every `step` px, so a many-term `form` puts millions of calls on the main
    thread. Precompute any multi-source form into a 4 px lookup grid and hand the
    bench a bilinear sampler. Never set `cx.filter` inside a stroke loop.
    A SHADOW CAST ONTO THIS SURFACE NEEDS A LIT GROUND FIRST. No.27 laid #12202E
    over #060B14 and three contact shadows measured under 2.0 L* of separation
    before the pools were rebuilt brighter. Light the ground, THEN cast, and cast
    AFTER `eng.surface` or the lay paints over the shadow and it samples brighter
    than the ground it is supposed to darken.
    A FORM THAT FALLS IN ONE AXIS ONLY DRAWS ONE STROKE, N TIMES (2026-09-03,
    No.49). Every stroke is seeded on a raster line through the region's centre
    and then walks the direction field. A one-axis form has parallel iso-lines,
    and when they run along that raster every seed sits on the SAME iso-line:
    ~170 swelled strokes retrace one curve and the region prints as a knotted
    ribbon. No.49 diagnosed it four separate times in one deck (slides 01, 06,
    08, 09) before naming the cause, and two of the nine shipped slides still
    measure at the full 1.00. `angOff` CANNOT fix it, because the raster is
    `angOff + 90deg` and the walk is `isoAngle + angOff`, so both rotate
    together and the alignment is invariant. The two fixes are to give `form`
    variation in the other axis (which curves the lay, so watch that it does
    not read as a contour map) or to pass the new `seedDeg`, which turns the
    seeding raster alone and leaves the modelling untouched. `_layCheck` now
    measures the alignment before every pass and console.errors above 0.90,
    which qa.py records as a WARN; healthy passes in No.49 read 0.00 to 0.51. D3

94. **The Night Apron (aknight)** — `assets/js/aknight.js`. Added 2026-09-03 for
    No.49. The shared population bench for a wet night deck, so nine frames of
    the same weather are one module rather than nine private copies.
    `reserve(selector)` returns type-reserve rects PER LINE BOX via a Range and
    `getClientRects`, so a ragged block reserves unequal rects and the hole
    follows the rag; measuring the block instead reserves the bounding rectangle
    of the paragraph, which is the plate this whole idiom exists to avoid.
    `rain` draws tapered filled quads never strokes, gated by an `inCone` test so
    a frame's unlit band contains none. `chips` is the runoff mirror, a
    population of hard-edged specular quads placed by rejection sampling against
    the story's own quantity, and it exists because a graded wash in the lower
    third reads as NOTHING after the 6x box downsample while a population of
    discrete steps survives it. `conductor` is one cased catenary with rain
    beads. D3

94a. **The Anchor Seam** — `AKNIGHT.contact`. THE PAIR IN THE ONLY ORDER THAT
    MEASURES, plus the mark that makes it read as touching. Light the ground with
    `litPool` FIRST, then cast, because a correctly drawn shadow on ground that is
    already near black measures zero separation. Two numbers matter and both were
    learned the hard way. The pool's ramp must HOLD before it falls: a pool spent
    at half radius lights only the strip the cast then covers, and the pair
    measures nothing. And the pool must be WIDER than the cast's own wide ambient
    term, or the only ground left to pair against is ground that term has already
    darkened.
    THE SEAM IS THE THIRD TERM AND IT IS WHAT SAYS ATTACHED. A directional cast
    keeps its darkest point downlight of the object, which is physically right and
    also measures 34 to 46 design px off the object's foot: the reading five
    critics filed as a detached hole in a spotlight. Where an object MEETS the
    ground there is a hard, narrow, almost unblurred line of occlusion, and
    drawing it last puts the trough back on the base.
    A CONTACT IS THE FOOT, NOT THE SILHOUETTE. Passing the object's full width as
    `w` spreads the tight cast to half that again and leaves no lit ground inside
    the window a reading is taken in; `scripts/contact_probe.py` searches 48px for
    the cast and 96px for the ground, so `w` belongs in the 70 to 110 range
    whatever the object's width. Since 2026-09-06 that is enforced from the
    other end: qa.py WARNs when the declared shadow and ground rects are more
    than 96 design px apart, because a pool no wider than its object leaves
    nothing beside the foot to pair against and the author then reaches across
    the picture for something bright. Widen the pool; never widen the reach.
    AND THE FLOOR IS NOT A TARGET. Tuned until they measured dL 35 to 45 against a
    4.0 floor and a known-good of 8.1, the pools read as stage spotlights. MEASURE
    THE PAIR, NEVER COMPUTE IT, and then look at the picture. D2

94b. **The Measured Veil** — `AKNIGHT.veil`. Type defended by SUBTRACTION rather
    than by a plate: the slide's base value run back over each reserved line box,
    so the art is removed where the type sits instead of covered. Three things are
    load-bearing and each replaced a wrong version that shipped.
    THE RAMPS MULTIPLY. Two crossed linear ramps drawn as two fills do not make a
    feathered rect: each varies on one axis and is hard cut on the other, and
    their SUM has four findable edges. Build the mask offscreen and composite each
    ramp into its alpha with `destination-in`.
    AN ELLIPSE IS THE WRONG SHAPE. It was tried first and the corners of a long
    thin line box fall outside it, so the first line of each block came out veiled
    and its ends did not.
    AND IT ONLY VEILS WHAT NEEDS VEILING. Strength follows a MEASURED reading of
    the ink actually under each box, the fraction of pixels far from the box's own
    median, so a claim tag on quiet sky is left alone. Use a fraction and not a
    spread: one 2px conductor across an 800px box moves a standard deviation by
    almost nothing and is exactly the mark that has to go. `avoid` names surfaces
    the veil must never touch, because an object with its own value, a gauge board
    say, needs no help and a veil over it erases the marks the slide is about. D2

94c. **The Chained Wire** — a continuity device is only a device if it chains.
    No.49 authored a catenary per slide and the deck misaligned at seven of eight
    junctions, by 490 design px at the worst, so the one thing meant to carry the
    swipe read as a different object in a different scene. Declare the height
    chain ONCE, as a list where every exit IS the next entry, and let each slide
    choose only its sag to route around its own copy. Exactly one frame in the
    deck may dead-end, and it is the last one; any earlier frame that terminates
    spends the payoff. D1

94d. **The Region That Pays Its Own Way** — a declared region must be able to
    pass its gate ALONE. No.49's slide 04 declared the deck's narrowest unlit
    band and laid it as one flat fill; it satisfied motif_survives for the whole
    run on variation the rain was leaking into it, in defiance of the slide's own
    comment forbidding entry. With the leak closed the rect read 0.0 dE and the
    gate failed it honestly. Before declaring a rect, name what draws inside it
    ON PURPOSE, and if the answer is nothing, either the declaration is wrong or
    the region is unfinished. An unlit gap under a roll-up door is deepest hard
    under the door, lifts at the sill where the threshold returns what the pool
    throws at it, and carries the door's rib pitch through it as shallow arches.
    Eleven lines, 5.0 dE, and the reading is now the slide's own. D1

95. **The Sheet And Its Margin** — `aksheet.js` (`AKSHEET`, alias `S`). A deck
    chassis built for No.56, deliberately a MODULE rather than per-slide code so
    `bespoke_check` strips it as harness and it costs the variety budget nothing.
    The form is a printed map sheet. Art lives inside a neatline window and type
    lives in the margin outside it, which makes "art touching glyphs" impossible
    by construction rather than by care. That was the point: artwork craft had
    been the weakest criterion in 7 of 10 runs and type-on-art was the recurring
    mechanism.
    `S.W/H/HEADER/MARGIN/BOTTOM_SAFE` are the frame constants and BOTTOM_SAFE is
    1270, which is where type must END and not where it may start.
    `S.LIGHT` is declared ONCE for the deck (az 168, el 24, key to fill 4.0) and
    never varies per slide, because a deck whose light moves reads as nine
    scenes.
    `S.marginField(cx,{form,basins,basinDepth,seed,count})` is the margin tone
    and `form` is REQUIRED. `basins` are the reserve, expressed as ramped
    distance to a rect list, so the field's own density falls where the words go.
    `S.window`/`S.closeWindow` clip the art, lay an inner shadow and a 2px
    occlusion seam. `S.document` is the edge-on volume, seen along its length so
    it shows thickness and a tab and NEVER a readable face, which is the literal
    truth of a public instrument the public can't read. Pass `tabW`; never let a
    label size its own plate.
    `S.litPool`, `S.cast` and `S.seam` are the contact triple and the order is
    pool, cast, seam. See 95a. D1

95a. **The Contact Pair Goes Side By Side** — measured on No.56 after six slides
    failed the same way. A `data-contacts` declaration whose ground rect is
    STACKED under its shadow rect measures the lit pool's dark outer edge, not
    the cast, and the pair comes out with the shadow 13 to 15 L* LIGHTER than the
    ground it stands on. A pool is brightest at its centre. The two rects belong
    side by side at the object's own BASE LINE, the shadow over the cast trough
    and the ground over the pool peak beside it.
    There is a second error that hides under the first. A cast placed at
    `foot+14` contributes almost nothing at the base line, because the tight cast
    term is about 7.5 design px in half-height; the pair then measures 1.8 L*
    with the sign correct and the author goes looking for a palette problem. Put
    the cast at `foot+2` and the pool centre at `foot+14`. The six slides went
    from failing to 12.6 through 14.9 L*, against a 4.0 floor.
    Never guess either rect. `scripts/contact_probe.py --slide N --base cx,cy`
    measures the render and writes the declaration, and `--verify` re-measures
    every declaration the built deck carries. D1

96. **Real-Terrain Ridgeline Stack (akvalley)** — `assets/js/akvalley.js`
    (`AKV.load(base)` returns V). Added 2026-09-24 for run No.67 (XPRIZE
    Wildfire at Nenana). A real DEM (AWS terrain tiles, z10, cropped and
    downsampled into `assets/geo/nenana-dem.bin`) drawn through a perspective
    camera as occluding ridgeline profiles cut perpendicular to the heading,
    each profile stroked lit or lee by one key light, rivers and roads draped
    from USGS NHD and National Map geometry. It is the only engine here that
    places a mark at a TRUE lon/lat in a perspective view, so a true-size square
    or a named airport can be shown where it is and at the size it is.
    `V.aim({target, heading, distKm, agl, fov, yTarget, farKm, yFar})` SOLVES the
    camera from what the frame must show (the target on one row, the ground far
    ahead on another) instead of guessing pitch. `V.overlay` draws bold marks
    after the terrain with a line-of-sight raymarch, so the profile strokes can't
    chip them into dashes; `minRun` drops orphan fragments between occlusions and
    `hidden` draws the occluded runs as a faint dash so a shape still closes.
    Four lessons from the round 1 critics, all now options on `V.terrain`:
    - Profiles spaced evenly in 1/d are evenly spaced ON SCREEN over flat ground,
      which reads as a venetian blind. `spacing: 0.3` to `0.5` opens the gaps
      toward the camera; `minGap` keeps the far field from packing into moire;
      `widthPow: 0.6` puts the weight in the near field.
    - Flats print nothing under a geometric light. `relief: 12, contrast: 2.2`
      to `3.5` shades from DEM minus a box blur (lighting only, geometry stays
      at its stated exaggeration), so real sloughs and terraces print as lit and
      lee patches. Real data, no noise.
    - A DEM crop ends in a vertical step that reads as a mesa. `haze` holds dmax
      inside the crop (`V.cropDepth`), fades the last quarter to the fog ink and
      lays a feathered fog floor behind the stack.
    - Small type over line art loses to the strokes. `AKV.quietCanvas(cx, sels)`
      is a feathered destination-out knockout behind the station card, the site
      fixture and any `.quiet` element, run after the slide draws.
    Later rounds added three more, all measured on this deck: `quietFlat`
    draws the shade buckets nearest flat ground's own value faint;
    `shadeSmooth` averages shade along a profile so DEM noise can't split it
    into dashes (a dash means "not stated" here); and `tonal` fills near
    profiles with shaded tone, fading with distance, for gentle near ground
    that would otherwise read as a void. Each profile's lateral reach is sized
    by CAMERA-SPACE depth, or a high pitched-down camera leaves bare wedges.
    PROBE EVERY STATION BEFORE RENDERING IT: `node scripts/akv_probe.js
    '{"aim": {...}, "targets": {"ENN": [lon, lat]}}'` (or `"camera"`) takes the
    exact options the slide will pass and prints, in about a tenth of a
    second, whether the camera is on the DEM, `cropDepth`, the ground distance
    under the bottom row, the near field's relief and LOCAL texture in true
    metres, every target's screen point and line of sight, and a `problems`
    list. `--expr` still evaluates free-form JS with `V` and `AP` in scope.
    Read two numbers before choosing a station. `solve.errPx`: `V.aim`
    returns its best try without saying so, and three of No.67's shipped
    solves missed `yFar` by 81 to 215 px, so that row was never where the
    dossier said. `nearTextureM`: flats measure about 2 m (No.67's slide 08,
    the frame that never cleared the critics) and relief worth a foreground
    about 50 m (slides 01 and 09). Under about 5 m the lower frame will read
    as ruled paper or a void whatever the renderer does, so move the station
    before reaching for `quietFlat` or `tonal`. `V.camera` now console.errors
    `AKVALLEY:` (a qa WARN) when the camera is off the DEM, where the ground
    height is invented and the haze takes the frame.
    Fog and tone are quantised (eighths, steps of 6), because a continuous
    fog mints an ink per profile and blows qa's 160 ink census. D1

97. **The Light-Table Scribe (akscribe)** — `assets/js/akscribe.js` (`AKS`). Added
    2026-09-25 for No.68. Real DEM relief printed as TRANSMITTED LIGHT through a
    dark scribecoat film, in plan view. `AKS.strip` is a transverse Mercator strip
    at a stated px/km, so a scale bar and a true-area disc can be asserted.
    `AKS.scribeRelief` cuts key-lit hachure strokes only where slope clears `s0`
    in METRES PER KM (not a normalised slope; that furred every lowland), full
    weight at `s1`. `AKS.glow` is a Lambert lit-face glow and `AKS.halate` its
    bloom. `AKS.reserve` punches feathered destination-out rects so no relief or
    coast runs under type or labels; compute label holes from the label's own
    anchor BEFORE compositing the light layer. `AKS.ring` strokes a coat-dark bed
    under its dashes so a counted mark survives lit relief. `AKS.locator` is the
    meridian rail; pass `proj.invert` of the frame's top and bottom edges as the
    window, never typed numbers. `AKS.pool` lays a lamp pool of fine rules under a
    rendered object so its cast shadow has lit ground to subtract from. Where the
    DEM's relief is metres (the Slope at z11) EVERY stroke family reads as fur:
    draw that frame with the glow alone. This is MEASURED now: `scribeRelief`
    returns `drop` {strokes, medianM, p90M}, the metres of fall each stroke
    claims (slope x length / pxPerKm, Imhof's rule that a hachure spans one
    contour interval), and console.errors `AKSCRIBE:` (a qa WARN) when the
    median is under 50 m over 300 or more strokes. No.68 measured 5 to 21 m on
    every rejected 04 variant and 180 to 489 m on the eight frames that
    shipped. Read the warn on the FIRST render; raising s0 can't clear it.

98. **Rendered Fountain Pen (akpen)** — `assets/js/akpen.js`, an ES module,
    `init(THREE)` then `AKPEN.render(canvas, {tip, angle, lift, capped, length,
    keyAz, keyEl, shadowOpacity, shadowSoft, view})`. Added 2026-09-25 for No.68.
    A lathe barrel, gold band and extruded nib (or cap and clip) under a PMREM
    studio environment, on an alpha canvas with a ShadowMaterial catcher so it
    composites over Canvas-2D art. Always pass `view`, the pen's own box (tip to
    tail plus 70 and 110 px), or qa reads a full-frame canvas as dead. `shadowSoft`
    switches to filtered PCF, which honours the radius (PCFSoft ignores it). After
    ANY move of the pen, re-sample the L* profile across the barrel and re-place
    `data-contacts`; qa measures wherever the rects point.

99. **Depth-Pass Focus Pull (akthree, thin lens)** — added 2026-09-26 for No.69.
    Render the scene once for colour and once with a ShaderMaterial override that
    writes LINEAR camera distance into two 8-bit channels (16 bits), then gather
    six pre-blurred levels per pixel by circle of confusion
    `coc = k * |d - focus| / d`, clamped to a max radius. The near field needs its
    OWN blurred CoC map so a defocused foreground bleeds over the sharp plane
    behind it; without it the near edge cuts out like a sticker. Put the focal
    plane IN the lower third when the frame's lower third would otherwise be
    blurred foreground (frame_balance fails a blurred bottom band). About 11 s at
    2160 x 2700 in SwiftShader. After any camera move, re-place `data-contacts`.
    A SUBJECT THAT RUNS AWAY FROM THE CAMERA NEEDS A FOCAL REGION, not a plane
    (2026-10-17, weekly pass): a terrain slab, table top or seat bank seen
    obliquely is sharp along one line of it under a thin lens, and No.89's
    relief frames went soft at k 5 to 7. Pass `sharp:
    AKSTROBE.depthRange(depth, <the largest object's design-px rect>)` and the
    CoC is zero across the subject's 5th to 95th percentile depth, falling off
    only in front of and behind it, so k can stay high enough to separate the
    planes. Measured on No.89 slide 01 at k 6: 7 percent of the frame within
    half a device px of sharp without it, 64 percent with it (the run's own
    round-2 cure, k 1.6, reached 26 percent by giving up the fall-off). `focus()`
    returns that share as `inFocus`; read it at build, before a critic has to.

100. **Digital Bas-Relief (height field, compressed gradient)** — added
    2026-09-26 for No.69. Paint letters and bevels as a height field on a
    full-page canvas at TRUE page coordinates (a mask drawn at the canvas origin
    overprints as raster text and qa fails it), add a shallow dome term so one
    raking light grades the whole plate, compress the gradient
    `g' = g / (1 + A|g|)` so tall letters don't blow out, then shade Lambert plus
    Blinn with a cavity AO from the blurred height difference. A worn phrase is the
    same glyphs at about 8 to 11 percent of the crisp relief height.

101. **Optical Bokeh Field** — added 2026-09-26 for No.69. One disc per datum,
    projected through a pinhole camera with CoC falling off as `12 + 52 / dz`,
    nine-blade iris polygons, a radial fill brightest at the rim (spherical
    aberration), cat's-eye clipping by a second circle offset toward the frame
    centre, composited `lighter` on an offscreen layer blurred 1.6 px and then
    `screen`ed in. Declare `__akAssert` points per disc; an absent category
    leaves no disc at all, which is how a zero reads.

102. **Per-Point Albedo in aksdf** — added 2026-09-26 for No.69. aksdf takes a
    material id, not a colour function, so a texture is a scene function that
    returns different ids by position AFTER the nearest surface is chosen (walnut
    boards, figure and heartwood as ids 1, 7, 8, 9, 10). The key light, shadows
    and fog then act on the texture, which an overlay drawn afterward never does.
    Keep neighbouring ids within about 20 percent in value or the floor reads as
    zebra. Straight figure along one axis with a slow warp reads as wood; a
    strong sine warp reads as dunes.

103. **C1 DEM Sampling For Shading (Monotone Bicubic)**, added 2026-09-27 for
    No.70. A per-pixel hillshade differentiates the height it samples, and the
    gradient of a BILINEAR surface is constant along each cell edge and jumps
    across it, so once the DEM is magnified past about 3 device px per cell the
    shade prints the cell lattice. No.70's slide 02 (Kachemak z12 DEM, 8.1
    device px per cell) regressed to a visible grid the moment its 3 x 3
    presmooth was dropped. Shade from `AKS.loadDEM(...).sampleCubic` (also on
    `AKS.smoothDEM`'s result) or `AKBLOCK.sampler(dem, 'cubic')`, or pass
    `sampler: 'cubic'` to `AKS.relief`: a separable Steffen monotone bicubic,
    interpolating (every DEM value returned exactly at its cell centre), never
    outside its cell's posts, continuous and C1. It replaced Catmull-Rom in
    Codex's review of PR #404: Catmull-Rom overshot by up to 46 m at a cliff
    and dipped below 0 m between non-negative posts (a fake shoreline), and
    clamping it to each cell's posts tore the surface at cell edges. Measured
    on slide 02's own geometry by `node tests/dem_sampler_verify.mjs`: lattice
    ratio (1.0 is none) bilinear 2.72, bilinear plus the shipped presmooth
    1.59, monotone cubic with NO presmooth 1.29, and it keeps about 60 percent
    more shade detail than the presmooth (mean per-pixel shade change 0.00954
    vs 0.00598), because a presmooth removes real relief to hide the lattice
    and the cubic removes only the lattice. Classify WATER and flat masks with
    the bilinear `sample` / default sampler, which is cheaper and is what the
    thresholds were tuned on. The residual 1.29 is the cubic's curvature step,
    visible only at shading exaggeration well above 1; a presmooth on top is
    then a choice, not a repair. FOR A GRID THE SLIDE BUILT ITSELF (no lon/lat
    meta; added 2026-11-24): `AKPOST.field(data, cols, rows)` in akpost.js,
    `.at(x, y)` and `.grad(x, y)` in cell coordinates, default C2 cubic
    B-spline (lattice ratio 1.07 at 18 px per cell where bilinear reads 5.78
    and a smoothstep blend 3.42), `{mode: 'monotone'}` when the posts are data
    (1.66 on the same noisy field: the curvature step above, larger when the
    field is rough). `node tests/field_sampler_verify.mjs`.

104. **Strobe Snowfall And Thin-Lens Focus (akstrobe)**, added 2026-09-28 for
    No.71. `assets/js/akstrobe.js`. `AKSTROBE.snow(cx, {seed, slide, count,
    layer, focusZ, nearR, strobe, reach, avoid, gain})` draws one deck-wide
    snowfall from a pre-blurred sprite atlas with circle-of-confusion levels,
    lit by distance from a declared strobe point and kept out of `avoid` rects
    (every text block). `AKSTROBE.depthPass(THREE, R)` renders linear depth
    packed into RG 16-bit, and `AKSTROBE.focus(dst, glCanvas, depth, {focus, k,
    maxR, scale: 2})` gathers six blur levels by per-pixel CoC with a dilated
    near field, so an akthree frame gets a real focal plane without a
    post-processing stack. Used on 01, 02 and 09 of No.71. Two lessons from
    the build: set `setTransform(2, 0, 0, 2, 0, 0)` before `AKPOST.grade` on
    the canvas focus wrote to, or the grade covers a quarter of the frame; and
    a lens flare drawn over a declared contact shadow fails qa's glow check,
    so cap flare radii near a declared foot.

105. **DEM Horizon Skyline Engraving**, added 2026-09-28 for No.71 (slide 08).
    From a viewpoint on the flats, march rays across the DEM for each screen
    azimuth and keep the steepest elevation angle inside cumulative distance
    bands (4, 8, 12, 16 km); each band is a ridge silhouette, far ones fogged
    lighter. Smooth each profile (two passes of a +-7 sample mean) so the
    exaggeration does not print DEM steps as spikes, lay TONE first (slopes
    facing the key opened toward snow, lees near black) and then
    contour-parallel hatching whose spacing opens where the key reaches.
    Line-only ridges read as an audio waveform; the tone is what makes hills.
    `akengrave` in plan view read as contour noise at this scale.

106. **Flipped Snow Surface For A Receding Floor**, added 2026-09-28 for No.71.
    `AKSNOW.surface` puts its bright crest and heaviest ridges at the region's
    TOP edge, which is right for a drift seen from above and backwards for a
    floor receding up the frame. Draw it into an offscreen canvas and paint
    that canvas flipped (`translate(0, top + H); scale(1, -1)`), so near is
    brightest and heaviest; then any multiply falloff reinforces it instead of
    cancelling it. Found when 04 and 05 read flat; the flip fixed both.
    NATIVE FROM 2026-09-28 (Phase 12): pass `nearEdge: 'bottom'` instead of
    the offscreen canvas, with `top` as the FAR edge (the horizon) and
    `bottom` as the near edge: `AKSNOW.surface(cx, {nearEdge: 'bottom',
    top: x => HORIZ - 8, bottom: 1354, ...})`. It draws the same marks in a
    frame mirrored about the region and clips to between top(x) and bottom,
    so a curved far edge is safe. Re-rendering 04 and 05 that way matches the
    shipped flip to mean |dL| 0.0004 and 0.0007 on the floor (row-profile
    correlation 1.00000); the unflipped call measures near-minus-far +0.035
    on 04 against +0.474 flipped. `tests/aksnow_recede_verify.py` holds it.
    Default is `'top'`, so a drift seen from above is unchanged.

107. **Terraced Paper-Cut Aperture (akstack.js)**, added 2026-09-29 for No.72.
    A signed-distance field of any mask (glyphs, a state outline, a grid of
    squares) is turned into N stepped sheets: each step is a band of the
    field, shaded by a heightfield shadow march from one lamp (az 305, el 26),
    with a pit floor darkened by ambient occlusion and a paper-tooth term. The
    same call cuts a HOLE (letters cut through paper) or, with `invert`, a
    RAISED plateau (a paper-cut Alaska, bas-relief numerals). Use the exact
    distance transform (Felzenszwalb) rather than a blur so walls stay crisp
    at 2x. Around it the module carries edge-on reams and record stacks (upright
    sheets whose thickness or count is the data), gold paste-up slips with
    deckle, lifted corner and a two-part cast, a torn seam, and a tapered
    blue-pencil ribbon. What broke and what fixed it: a cast shadow on a dark
    ink ground measured 1 to 4 L* under its ground because the ground was dim,
    so contact probing found nothing to declare; brighten the lamp pool
    (about L* 35 to 45) BEFORE declaring contacts, and add `AKSTACK.dropShadow`
    (blurred, offset copy of the shape) under raised numerals, where the
    terraced cast alone is a 4 px sliver. An unfinished slab (a part year) must
    still be a solid film with a dashed depth face or it reads as a hole.
    Mask geometry is drawn to an OffscreenCanvas so render.py's canvas-text
    hook does not mistake it for a label.

108. **Cross-Section Contour Engraving**, added 2026-09-30 for No.73 (slide 08).
    White-line intaglio whose cuts follow an object's cross-section instead of
    screen rows. For each 2 px column, scan the height form for its silhouette
    top and bottom, box-smooth those two profiles (3 passes, 12 columns each
    side) so the cuts pass a neck or tail join without a seam, then divide every
    column into the same N cuts (60 for a 400 px bird) and stroke cut k through
    the k/N point of each column, width from the lit normal times plumage, and
    scaled by the local cut gap so converging cuts do not fill solid. A thin
    appendage (a bill) takes its analytic edges and every tenth cut. What broke:
    horizontal cuts displaced by the height field read as venetian blinds to the
    flow critic (6.0); the divided cuts curve over the back and converge into
    the head and tail.

109. **Bevel-Inset Data Bars**, added 2026-09-30 for No.73 (slide 05).
    An ExtrudeGeometry bevel grows the shape OUTWARD by bevelSize, so a bar
    built to its data length overshoots both ends by the bevel and a bracket
    drawn to the data visibly misses it. Build the shape bevel-short (length
    minus twice bevelSize) and translate it by bevelSize before rotating, so the
    outer silhouette spans exactly the data. Assert on the silhouette edge, not
    the mesh origin, which is what passed while the bars were wrong.


110. **Drilled Ballot Tray (aksdf)**, added 2026-10-01 for No.74 (slides 02, 03), `assets/js/aktray.js`.
    A counted roll call as a mahogany slab of drilled cups, each holding one sphere whose material
    comes from a cell-state table (ivory, ebony, gold, empty), raymarched on the CPU with soft shadow
    and cup occlusion. Equal spheres on a full grid are exact under nearest-cell repetition; an EMPTY
    cell breaks that, so the ball term checks the 3x3 neighbourhood. `AKTRAY.project` uses the same
    camera basis as `AKSDF.render`, so every leader lands on the ball it names. What broke: aksdf's fov
    is HORIZONTAL, so a camera framed by vertical arithmetic was misframed (plan by height with
    `cam.vfov`, added 2026-10-01; both use `AKSDF.focal`); maxDist 60 renders a
    far camera as pure sky; cup interiors must be their own dark material or empty cups read as studs.
    A nickel bar standing proud between two rows, run past both tray edges, carries a threshold.

111. **Multi-Material Plan Relief (akbench)**, added 2026-10-01 for No.74 (slides 07, 08),
    `assets/js/akbench.js`. akrelief shades one ramp with no specular and no cast; a still life of
    wood, ivory, ebony and nickel needs per-material albedo and sheen and a cast onto the bench. Height
    and material are evaluated once per device pixel, normals by Sobel, Lambert plus Blinn per material,
    cavity occlusion from a box-blurred height, and a cast marched toward the key with a penumbra. What
    broke: a sine-band grain reads as corrugated card at deck scale (use a domain-warped fine figure);
    a recess lit from one side reads as a dome unless its floor albedo is near black; a raking key at el
    26 throws a box's cast as a ruled rectangle unless softness is about 16 to 18.

112. **Lathe Ring Engraving**, added 2026-10-01 for No.74 (slides 04, 09). akengrave's field walk
    seeds one raster through a region's centre, so on a turned form the fillets' arched iso-lines are
    never reached and the engraving prints black holes. For a lathe profile r(y), cut one swelled ring
    per 4 px of height, the front half of an ellipse (sag about 0.10 r for a slightly raised eye), with
    width and ink set per sample by Lambert of the lathe normal (radial tilted by the profile slope)
    under the declared key; a flat top is its own face of concentric ellipses. Rotate the canvas to
    engrave a horizontal axis and express the light in the rotated frame. Spheres are the same call
    with r(y) a circle; small gold spheres need a gold underlay or the dark ring ends read olive.
    COMMITTED 2026-10-01 (Phase 12) as `AKENGRAVE.create({light}).lathe(cx, {axis, y0, y1, r, gap,
    ell, wMax, ramp, L, underlay, lee})`, op-for-op identical to No.74's inline version
    (`tests/akengrave_lathe_verify.py`). Parameters that worked: weight `gap` 4.2, `ell` 0.10, `wMax` 2.9;
    glass (transparent, ground between rings) `gap` 7, `wMax` 2.2; sand or a ball `gap` 2.5 to 2.8, `wMax` 2.4
    to 2.6. A sparse ring lay over a dark ground reads as WIRE COIL (the scorer's word for No.74's
    slide 09): pass `lee: {gate: 0.32, gap: 7 to 9, wMax: 1.4 to 1.6, ink: <ground>}` so the shadow
    side is crossed meridians, not open rings.
113. **Inspection Softbox Room (akmetrology)**, added 2026-10-02 for No.75 (every slide), `assets/js/akmetrology.js`.
    One shared room for a metrology deck: `AKMET.softboxEnv(THREE, R, {key, softbox, intensity, shadowBox,
    shadowRadius, fill, backdrop, front, dist})` builds a PMREM environment with an overhead softbox, an
    optional front panel and a gradient backdrop wall, a shadow-casting key and a cool hemisphere fill;
    `AKMET.mats` returns granite, steel, lapped steel (lapping-arc map and roughness), glass and a lacquer
    material for a canvas texture; `AKMET.lacquer` and `AKMET.groove` are the 2D side (orange-peel
    heightfield lit by the declared key, a crisp worn chamfer, a groove with a lit floor, a dark lee lip and a
    burr). Lessons: an ortho camera with only an overhead key renders vertical faces black, so pass `front`
    and `fill`; a granite top lit at grazing angle reads as fog unless its clearcoat is 0 and
    `envMapIntensity` about 0.35; a plate that ends in view leaves a hard edge, so run it past the frame.
114. **Milled Pocket Through Lacquer**, added 2026-10-02 for No.75 (slides 02, 09). A field cut
    "through to steel" drawn as parallel grooves read as a barcode to every critic. Draw it once as a
    pocket: a vertical lapped-steel gradient floor, 20 to 30 faint lapping arcs clipped to it, the
    lacquer wall's shade along the top (9 to 12 px, dark to clear), a 2 px dark wall on the shadow side
    and a 1.5 px lit lip on the bottom and lit side.
115. **Sundial Field Furniture (akfield)**, added 2026-10-03 for No.76 (every slide), `assets/js/akfield.js`.
    - **The sun.** `F.sunAt(localHour)` solves the NOAA position for Fairbanks on the deck's date. `F.sunLocal(sun, heading)` turns it into camera space, and `F.castOffset(sun, heading, h)` gives the ground cast of a point at height h.
    - **The camera.** `F.camera({camH, pitch, vfov, heading})` is a pinhole with `project(u, y, d)` and `unproject(sx, sy)` to the ground plane. Positive pitch looks DOWN and LOWERS the horizon: horizonY = cy + tan(pitch) * f.
    - **The drifts.** `F.drifts(keys, region, opts)` lays one barchan per word of each quote, sized by letter count. `F.height` sums them, so the frame's own mark-making (hachure, stipple, halftone, hatch) reads Lambert off one world height field.
    - **The fixtures.** `F.calmFixtures(cx, {selector, fill, ink, pad, blur})` averages the art under each footer fixture and lays a feathered patch of that tone (or none on a dark ground). It then picks the ink by WCAG contrast against the measured ground.
    - **Lesson.** Choose each camera heading from the cast you want the reader to see. A near-lateral low sun throws hairline casts from standing height, and turning toward the sun makes them stream toward the lens.
116. **Hand-cut Lifted Engraving**, added 2026-10-03 for No.76 (slide 02). The method:
    - Lay one swelled stroke every 6 px across a plan view.
    - Lift each sample by the height field (about 210 px per metre), so a drift bulges the lay the way a burin follows a form.
    - Set each stroke's width by Lambert under the declared sun.
    - Add crosslines only in lee.
    - Subtract casts with destination-out, and start the lay below the type with a 200 px fade-in.

    It replaced akengrave.surface for a snow plain, which read as braided rivers.
117. **Penumbra Ground Band**, added 2026-10-03 for No.76 (slide 08). A post's cast at a 2 degree sun is about 57 m long and only its section wide, so from standing height it projects as a hairline. Model the band honestly instead:
    - Start it at the post's footprint section.
    - Widen it toward the tip by the sun's 0.53 degree disc, about 0.0045 m per metre plus a soft term.
    - Clip it where it leaves the frame.

    With the camera turned into the sun, the nine bands fan toward the lens from the sun's vanishing point.

118. **Photon-splat Caustic Spotlight Map**, added 2026-10-04 for No.77 (slide 01). A floodlight's caustic net built physically rather than as an overlay: sum 11 analytic surface waves (wavelength 22 to 62 px, random headings), push every photon of a dense grid sideways by K times the surface gradient (K 34, grid step 0.35 px), splat the landing points into an accumulator, normalise by step squared, multiply by a soft cone falloff, blur 1.4 px, and hand the canvas to a THREE.SpotLight as its `map`. The light then carries the net onto every surface it hits and shadows break it correctly. Measured in prototype: 7 waves at K 210 printed a regular lattice that read as a texture, which is the failure to avoid; more, longer waves at a small K give irregular filaments. The net is a projector, so a fish occludes it like a real object would.

119. **Streamline White-line Lay**, added 2026-10-04 for No.77 (slide 08). For a river in plan, engrave the water with the channel's own streamlines rather than with akengrave `surface()`: every mainline is y = cy(x) + q hw(x) for a family of q across the channel, each drawn as a filled ribbon whose width at every sample comes from the light on the bed under it and from the depth (so it tapers to a hair at each shore and swells over the thalweg). Pitch opens from 7 px over the thalweg to 12 px at the shore. Case both banks with one continuous lip line, fill the banks as land masses of real tone, and put stipple on the land only. Three things measured on the way: `surface()`'s seeded raster collapsed onto a handful of iso-lines for this form; vertical hachures across the streamlines printed as a grid; and broken riffle dashes on adjacent lines beat into moire. Express a riffle as thinning, never as breaks.

120. **Overcast Dome by Averaged Raymarch Passes**, added 2026-10-04 for No.77 (slide 06). aksdf has one shadow ray per key, so a single key under an "overcast" sky prints a hard black cast. Render the scene three times with keys spread over the dome (overhead 0.40, the bright side 0.24, a weak opposite 0.14), add a fourth pass with `shadows: false` at 0.22 for the dome's own fill, and average them on an accumulator canvas with globalAlpha = w / running sum. The result is a soft contact shadow that never goes near black, at four times the render cost (about 2 minutes at native 1080 x 1350). The raymarch is synchronous, so the slide must wait for the load event before starting it and must not yield after it, or render.py's 30 s race timer fires the moment it returns.

121. **Analytic Glass-Shell Darkfield Tracer**, added 2026-10-09 for No.82 (slides 01 and 09). A hollow glass sphere (a fly-ash cenosphere) lit only by scattered light: per pixel, a fresnel rim weighted toward the key's sector, a second dimmer rim at the inner radius RI made continuous across the inner wall (a Gaussian at di = 1 plus the wall's own body, never two branches that meet at different values), a caustic crescent pow(cos, 6) at about 0.7 of the radius on the far side, and the bed behind refracted as a ball lens (inverted, shrunk) from a 16 px blurred copy at transmission about 0.5, with a smooth lit-upper-left body gradient so the interior never reads as noise. The contact shadow's loop region must run wide enough that every term has died before its edge, or it prints a straight clip line.

122. **Heap Footprint Shading**, added 2026-10-09 for No.82 (slide 05). Piles in plan are not cones: a straight cone under Lambert shades every generatrix one value, which draws a radial wedge seam. Use a height whose slope rises with radius ((1 - r^2)^1.6), a wrap term of about 0.3 on the Lambert, a lee floor lifted above the ground value, and a footprint that is not a circle (crest offset upwind by 0.08 R, the toe spreading downwind by 10 percent, two low lobes), with the toe feathered over the outer 9 percent. Clip the hachure to the footprint minus a small disc at the crest so the strokes never converge on a point.

123. **Object-normalised Wireframe Depth**, added 2026-10-09 for No.82 (slide 07). Line width and alpha by k = Zc/z do nothing on a small object far from the camera (k spanned 0.93 to 1.07). Normalise depth across the object itself, t = (z - zNear)/(zFar - zNear), drive width from 1.75 to 0.5 and alpha from 1 to 0.15 with t, multiply by a lit-left term from the key, and dash the back lines in the planned phantom so the cage reads as volume.

124. **Window-light Plan Relief (the sun pane)**, added 2026-10-15 for No.87 (every frame). A plan-view still life lit by a low sun through a window rather than by a flat key: akbench's `keyMask` gates the key with panes sheared along the sun's own plan direction (u = X - (Y - y0) * 1.732 at az 300, el 20), so every mullion shadow runs parallel to every cast and the pane edge carries a penumbra of a window a few metres off; the key is warm [1.06, 0.90, 0.70] and the ambient sky cool [0.42, 0.58, 0.74], so shade reads blue and lit faces warm. Two traps it shipped past: a near-white board under a warm key and two tone curves lands at L* 74 grey (lift it cool, [1.50, 1.60, 1.74]), and a fine tooth belongs in the albedo as a bump along the sun's direction, not in the height buffer, where it only speckles the penumbra. Chassis in assets/js/akmat.js.

125. **One Deck Scale as the Hero**, added 2026-10-15 for No.87. Every frame is the same width of one measured axis (10.8 px per MW, 100 MW a frame), with a ruler along the lower third whose grooves chain across the cut by global x, a tab printing the running total, and a `data-scale` per frame declaring every mark. Objects square to the ruler's zero carry a measured size; things with no figure lie loose and turned. The axis census then guards the art itself: anything drawn across the groove band is a quantity, so an end block that crosses it must carry the ruler's grooves through it, and grain or texture there must stop.

126. **Stroke Opacity, Not Dab Flow (no beads at the joints)**, added 2026-10-17 by the weekly machine pass, after No.89's slides 04 (a streamline sea) and 07 (a burin swell) beaded at 100 percent. A line drawn as one `stroke()` per SEGMENT with round caps lays two translucent caps on every vertex, so the alpha compounds there: a painter's flow, per dab, where the line wanted opacity, per stroke (Krita's own definitions, https://docs.krita.org/en/reference_manual/brushes/brush_settings/opacity_and_flow.html). Measured in the engine's Chromium 141 on a 2.4 px line at alpha 0.4 with 3.2 px segments: per-segment round caps peak at alpha 163 of 255 at the joints, while ONE `stroke()` over the whole polyline, per-segment strokes with `lineCap = 'butt'`, and opaque per-segment strokes on a layer composited once at 0.4 all peak at 102, the line's own alpha. So: a constant-alpha line is one path and one `stroke()`; a line whose alpha or width varies along it is per-segment with BUTT caps (the notch they leave on the outer corner is invisible at streamline turning angles), or a filled ribbon polygon (technique 119's lay); a family of lines that must not darken where they cross is drawn opaque on a layer and the LAYER takes the alpha. Fading a beaded line toward the place it beads hides the beads and keeps them everywhere else.

127. **The Lit Kerf (light inside a cut, not paint on it)**, added 2026-10-19 by No.90, whose cover kerf read as a gold ribbon for two critic rounds. An emissive plane or bar in a sawn gap is seen face on and reads as a decal laid on the object, however bright it is. Hide the source: put several small warm point lights INSIDE the gap behind the visible depth so the stone's own inner wall takes the light at a grazing angle; lay a dark film over the first slice of the wall at the mouth (the cut's own shadow, which the rim and fill lights would otherwise wash out); add an additive glow on that wall ramped by depth and by a vertical profile (bright mid height, about a fifth at cap and foot, no single hotspot); stop the glow inside the cap so the top shows a dark crack; and let a soft wedge of the same light spill onto the floor from the mouth. Turn fog OFF on additive planes, or fog paints a rectangle around them. `out/2026-10-19/slides/slide-01.html`.

128. **Weld Before You Displace (no meridian creases)**, added 2026-10-19 by No.90. THREE.SphereGeometry duplicates its seam and pole vertices, so after vertex displacement and computeVertexNormals the seam shades as a hard crease down every grain. Drop the uv and normal attributes, merge vertices by quantised position into one index, discard the triangles that collapse at the poles, then displace and compute normals. akthree does not vendor BufferGeometryUtils, so the weld is a dozen lines; weld the unit sphere once and clone it per grain. `out/2026-10-19/slides/slide-08.html`.

129. **The Pinned Relief Sheet (akpinmap.js)**, added 2026-10-20 for No.91 (01, 02, 06). An operations-room pin map stood on a cast plaster relief: an azimuthal equidistant projection centred on the story's place so every distance from it is true, plaster land from the DEM with a hypsometric tone, poured resin sea in chart bands (10, 20, 30, 50, 75, 100, 200, 1000 m) each a shade deeper with every riser lit toward the key or in lee away from it, and rendered pins (sphere head, lit needle, two-part cast). Registering frames to one projection lets pins change while the coast holds still.

130. **Least-cost River Trace**, added 2026-10-20 for No.91 (05). When the DEM is too coarse for a river to read as a depression, trace it as the least-cost path along the lowest ground between two known points (cost 1 + 25 h^1.5 per cell, 8-connected Dijkstra), smooth the path (window 9) and case it as an engraved river: a 7 px dark bed, then a 2.6 px white line, its name set along the tangent.

131. **Glazes Laid by Reach (granulating wash)**, added 2026-10-20 for No.91 (07, 06, 09). A watercolour wash whose extent is a distance inland from the coast (chamfer distance from the sea plus soft latitude and longitude penalties), so every limit is a curve that follows the coast. Density = base x bloom x (1 + tooth + granulation) x (1 + wet), with wet = exp(-e/6) from the glaze's own edge. Glazes nest by reach, the last one only a dashed pencil line. Multiply it over the plaster so the relief shows through.


132. **The Flown Line (survey panorama rail)**, added 2026-10-21 for No.92 (01 to 09). One real flight line of an airborne survey, sampled from the residual grid every 100 m, drawn as a filled ridge in a fixed band on every frame, frame n showing km (n - 1)L/9 to nL/9 at the same px per km so every seam matches, a gold aircraft tick at the frame's centre declared on data-scale, and the last ninth at hero scale on the close. Bench: assets/js/akkusko.js (AKK.rail, AKK.lineAt, AKK.profile).

133. **Three-Screen Radiometric Halftone**, added 2026-10-21 for No.92 (07). Potassium, thorium and uranium as three dot screens at 15, 45 and 75 degrees, dot area from the measured value, multiplied on a lifted sheet of graded paper with tooth, registration crosses at the corners and a colour control strip of each ink at four tints along the foot; a north cast, an all-round contact and two desk pools under the low south key.

134. **Coverage-Faded Stipple**, added 2026-10-21 for No.92 (08). A gradient-magnitude stipple whose density is multiplied by a blurred survey-coverage field (1 km cells, box blur about 6 km, read at a slowly wobbled point), so a gridded dataset's straight outer edge dissolves while isolated empty cells inside it do not thin the field.

135. **Chart-Recorder Drop Strokes**, added 2026-10-21 for No.92 (09). The body under a profile crest drawn as one vertical hairline per sample, from just under the crest into the body, each with its own fading gradient and brighter on flanks that face the key, over slope-weighted lit and lee faces painted on a blurred scratch layer.

136. **Ink Through the Silhouette**, added 2026-10-22 for No.93 (01, 03, 04, 06, 09). A declared meaning-colour laid onto a rendered material without repainting it: draw the object's own silhouette into a mask (a second WebGL render of the meshes alone with every other mesh at colorWrite false, or the face mask drawn beside a relief's height map), fill the ink into the mask's alpha, and composite it over the art with `color` at 0.5 to 0.9. The material keeps its light and lee and takes the ink's hue, and the ink census sees a brush carry it. assets/js/akstone.js STONE.inkTint.

137. **The Composing Stone (letterpress still life)**, added 2026-10-22 for No.93. A deck staged as a composing room: reversed brass type displaced from a glyph mask with faces and shoulders coloured by height (01), a locked forme as a multi-material height map with a cast march under one key (03), relit bond proofs and a torn newsprint clipping (02, 04), a mezzotint scrape of an empty galley (06), a stamp-per-filing docket sheet (07), a cabinet-oblique hatched galley (08) and a numbering machine whose wheels read the deadline through a faceplate window (09).

138. **The Record Set Down on the Land (night field shoot under one flash)**, added 2026-10-27 for No.97. One object per frame lying on the parcel's forest floor, lit by a single off-camera flash with inverse-square falloff: a locked-camera akthree bookend from one scene module (assets/js/aklath.js: instanced birch litter, a sawn lath with clearcoat, a kraft tag on cotton string, a displaced snow skiff with speckled roughness for sparkle, a closed field book with a satin ribbon) on 01 and 09; a cupped gold tape with one tick per day, supersampled 3x (02); a needle-ice SDF on a rotated, jittered cell grid with the columns under a paper tent held at one height so the paper rests on them (04); 2,000 cards in cabinet projection with one steel tab per hundred (07). Every non-PBR frame takes the same full-canvas flash-pool multiply so the deck keeps one physics.

139. **One Drift, Three Instruments (akbluff.js)**, added 2026-10-29 for No.99 (every frame). A single analytic world module, a Beaufort cutbank with one den drift in its lee, read by every frame through a different instrument: an akthree PBR render from crest height (01, 05), an engraved plan masked by slope (02), a carved snow face (03), a column march (04), a per-pixel thermal radiance plan (06). `h(x,z)` is the full surface, `hForm` the landform plus snow depth with no fine noise (for normals that must not facet), `hSmooth` the landform alone (for masks and engraving that must not crawl on flat ground), `heat(x,z,sigma)` the den's diffused warmth, and `moonLight` the shared key at az 330, el 22. Registering every frame to one heightfield is what lets a deck change lenses without changing places.

140. **Column-March Drift (per device pixel, nearest first)**, added 2026-10-29 for No.99 (04). A heightfield landscape rendered on a 2D canvas without WebGL: for each device column march outward from the camera (dist *= 1.0025, starting 2 m), project each sample's height to a screen row, and paint from the current lowest unpainted row up to it, so near terrain occludes far by construction. Shade from the landform normal (hForm), never the noisy surface, and carry wind streaks as a continuous albedo term faded by distance (6/dist), or the snow quilts into blocks. Steps coarser than about 1.005 leave horizontal bands at the near field.

141. **Thermal Radiance Relief**, added 2026-10-29 for No.99 (06). A plan view as an airborne infrared camera would see it, computed per device pixel: emission = base + thin snow on steep ground warmer (slope times exp(-depth/1.2)) - deep drift colder + polygon-trough net from a jittered Voronoi edge distance + the den as two Gaussians, mapped through a six-stop white-hot ramp. Gold is laid only on the hottest core AFTER the grade, so the grade can't desaturate the one meaning colour. A feathered reserve in the ground's own tone sits under the type rail.

142. **Spindrift as a Count (one streak per run)**, added 2026-10-29 for No.99 (04). A Monte Carlo run count drawn as that many advected streaks off a cornice lip, each a single `stroke()` at alpha 0.05 to 0.19 on an offscreen layer composited source-over once (technique 126), faded out under the copy. For the count assertion, probe each streak where it first clears into open sky above the lip, never at its origin on bright snow, where a faint streak can't be told from the ground.

143. **Traced Drainage Threads (D8 accumulation, Chaikin rounded)**, added 2026-10-30 for No.100 (07). On a low-relief plain where a Lambert stipple reads as static, compute a D8 flow direction on the low-passed DEM over the frame's footprint, sort cells high to low, accumulate area downstream, then trace each thread from its head (a channel cell with no channel donor) to the coast. Round each traced path with three Chaikin passes plus a 1.5 px seeded meander so the grid's eight directions never print as straight runs, and set width by the log of the drained area. Draw them dark over a Lambert tone plate and under the labels' soft clearing. Threshold about 90 cells on a 0.02 by 0.01 degree grid.

144. **Tanaka Illuminated Contours (bucketed by aspect)**, added 2026-10-31 for No.101 (04). Relief at state scale on a coarse DEM, where slope hachure reads as fur. Sample the smoothed DEM onto a 2.5 px screen grid through the projection's invert, give it one 3x3 low-pass, and run d3.contours at 25 to 75 m steps low, then 100 and 200 m. For each segment find the uphill side by sampling the grid 2 px either side, then f = -dot(uphill, key): a lit stroke (pale, alpha and width rising with f) where the slope faces the key, and a near-black stroke where it turns away. Bucket segments by sign, level and mask into about 50 batched paths, so 100k segments stroke in a few calls. Fill the land film from the same grid's 2 m contour, not a separate coastline polygon, so tint and lines share one source. Feather knockouts under the lettering.

145. **Shared Exploded Model (akdrone)**, added 2026-11-04 for No.105 (01, 03, 09). One seeded quad built by `assets/js/akdrone.js` (`build(THREE, AKT, opts)` returns a group whose meshes carry `userData.part` tags and whose motor groups are listed in `userData.motors`; `explode(group, e, opts)` lifts each part along its own axis by a gap). Every GPU frame of a deck that is about one machine reuses the same materials and proportions, and overlay leaders and arrows project the tagged parts' world positions so they land on the drawing whatever the scale.

146. **Grazing-Ray Radio Shadow**, added 2026-11-04 for No.105 (06). On a drafted terrain section, find the profile sample with the steepest rise as seen from the observer, stop the direct link there with a blocked cap, and draw the shadow wedge as the region beyond that point below the same ray, counter-hatched. The cap and the wedge then agree by construction, and a relay drawn above the ray is visibly in line of sight.

147. **Letterboard Glyphs in Three Dimensions (akletter)**, added 2026-11-05 for No.106 (01, 02, 05, 09). `assets/js/akletter.js` carries monoline skeletons for a letterboard's glyphs in a unit em; `segments()` feeds 2D height fields (distance to the stroke gives a rounded tube) and `build3D(THREE, text, o)` builds the same letters as tubes, cylinders and joint spheres lying in the XZ plane, so one string reads identically in a plan relief and in a GPU render across a deck. Build the tubes at 32 radial segments with open cylinders: at 18 the joint spheres poke through as dotted seams at 100 percent.

148. **Scene-Marched Overlay Strip**, added 2026-11-05 for No.106 (07). A thin floor object drawn in 2D over an SDF raymarch (a threshold strip a raymarch would alias) is made honest by marching the same `scene` function per screen column: the camera ray through (x, baseline y) is marched to the ground plane, a hit on furniture first hides the strip there, and a short march from the ground point toward the key gives the shade factor, so the furniture's casts cross the strip exactly where they fall on the carpet.


149. **Orbital Earth Helper (akglobe)**, added 2026-11-06 for No.107 (01, 05, 09). `assets/js/akglobe.js` builds a regional partial sphere (`G.textures` then `G.earth`) so a GPU globe renders at 5,000 px a patch instead of a whole-world texture: plate carree albedo, roughness and bump canvases with Alaska's 10m coast sharp and the coarse 110m land feathered, the state DEM as a bump feathered 4 degrees off its box, sRGB-encoded bytes (THREE.Color is linear, and writing it raw printed the sea black), a dithered back-face fresnel shell, `project()` and `limbTest()` for 2D work after the draw-down. Three lessons cost a round each and are now in the module. The noise hash uses `Math.imul` (a float product past 2^53 drops the low bits and the snow printed as brushed streaks). Noise space is degrees of arc about the patch centre at one reference latitude (`lon * cos(lat)` far from the prime meridian shears with latitude). The globe receives no shadow map (acne stripes at a grazing sun); casts are drawn in 2D from projected ground tracks with the object's footprint cut out. `otherLand` steps non-Alaska land down and `otherRelief` gives it a soft low relief; its 110m coast is roughened with noise so segments never print as facets. Two globe frames in one deck must differ by camera, not only by light: No.107's 05 and 09 read as one drawing until 09 moved its camera over the eastern Gulf.

150. **Plan Oblique Relief with Coast-Feathered Lift**, added 2026-11-06 for No.107 (08). Each DEM pixel is shifted up the sheet by its elevation over tan 40 degrees and painted south to north per column so nearer ground occludes. Feather the lift to zero over the last 6 device px of land (a blurred land mask, smoothstepped), or a range that meets the sea prints a sawtooth of shifted columns along the coast; clamp the DEM (4300 m here) against needles; compute land slopes from elevation above sea level only, or a sea floor blurred into a small island tilts it from the key and prints it black. Two box passes (3, 2) keep ranges as ridges; three or more turns them to cotton.

151. **Laid-Paper Field in Two Lights (aklaid.js)**, added 2026-11-08 for No.109 (01 to 09). One thickness field T(u,v) in sheet coordinates (flocs as fbm, warped and jittered laid lines modulated by the flocs, chain lines, a fibre term, and a watermark wire that thins the sheet) drives both readings. In reflected light T is relief under a raking key (scale relief to about 0.45 and add rims at the deckle); in transmitted light the panel shows through as panel times 10^(-k T), so the watermark glows where the sheet is thin and the chain lines darken. A clean sinusoid for the laid lines reads as corduroy at any amplitude above about 0.03: warp the phase and modulate it by the flocs. Several sheets over one emitter must each be painted on white and multiplied over the drawn panel, so overlaps add density.

152. **Dollar Web Rail (akweb.js)**, added 2026-11-09 for No.110 (02 to 09). One per-device-pixel blister shader draws every award of a list as a pocket whose LENGTH is its dollars, at one scale across a panorama (x = (slide - 2) * 1080 + local): `AKWEB.rail(cx, slide, {ticks})` paints the channel slot, the formed web (rounded-stadium height field, PET dome, chalk tablet or gold gelcap, normals by central differences under one skylight), and a steel lip whose brushed lay runs along the lip. Pockets under 6 px are supersampled four ways; pockets under 14 px fold toward one ribbed groove tone by a weight smoothed over about 40 px, gold untouched; the last award eases into flat foil. Gold pockets get a small triangle in the slot so a 1 px award is still found. `AKWEB.pocketsOn(slide)` returns every pocket's local extent for leaders, motifs and asserts.

153. **Shadow Catcher Under a GPU Object**, added 2026-11-09 for No.110 (01, 09). A thin plane just above the ground, mapped with a canvas of a blurred black rect (alpha carries the shape), in black with `transparent`, `depthWrite: false`: one large and soft, offset away from the key, for the cast; one tight and barely larger than the footprint for the contact. It grounds a flat card that a shadow map can't, and it is measured with contact_probe like any other contact.

154. **Camera Solved for a Data Landing**, added 2026-11-09 for No.110 (04). When a 3D hero must sit over a 2D datum (a rail pocket at x 749), project the hero, convert the screen error to world units at its distance (1350 / (2 d tan(fov/2)) px per unit), and slide camera and target together along the view's screen-right vector; four iterations land within a pixel without changing the composition's angle.

155. **Shared Niche Furniture (akniche.js)**, added 2026-11-12 for No.113 (01 to 09). `assets/js/akniche.js` builds one stone window niche across a deck: a sill whose back line, arris and chamfer sit at the same y on every frame, mullion bars at the frame edges, a back wall washed column by column off one monotone cubic through nine per-frame keys (`N.key(gx)` in panorama x), slate with open diagonal quartz veins, a rounded channel slot for gold, and shared helpers for pools (`N.pool`), cast shadows from any silhouette layer (`N.cast(g, sil, dx, dy, blur, a)`), incised labels and the fixtures. Each frame places one object in the same light, so the deck reads as one room seen in nine positions.

156. **Green-Keyed SDF Composite**, added 2026-11-12 for No.113 (03). aksdf renders opaque. Render the object against a saturated green sky at 1.5x its placed size into an offscreen canvas, key alpha from green minus max(red, blue), despill every pixel, find the keyed bounding box, mirror if the composition needs the object facing the other way, then fit the box to a target rect. The same keyed layer is the silhouette for the casts, so the shadow matches the drawn object exactly.

157. **Painted Magnification Under a GPU Lens**, added 2026-11-12 for No.113 (01, 09). A three.js lens with a transparent clear renders only its glass and bezel. Copy the canvas region under the lens, scale it about a chosen point (1.6 times here), clip to the inner radius and draw it before the lens layer; then paint a lit arc on the upper left (screen) and a lee arc on the lower right (multiply) over the bezel, because a front face that mirrors a dark niche renders flat grey.


## NEW 2026-11-18 (No.118)
- **Perforation Ledger** — a machined plate whose holes are the story's units (`assets/js/akperf.js`: `AKP.grid`, `AKP.plate` with true through-holes, blind dimples, optional seated slugs, `AKP.brushed`). Light it from BEHIND with an emissive panel for the punched set and a shadow-casting spot so the punched pattern lands on the desk as a gobo; count it with an OrthographicCamera, macro it with a perspective camera and a two-copy blur depth of field. Pass a face/side material pair and raise curve segments for close views. D3

## NEW 2026-11-22 (No.122)
- **Dated Ice Core**, a glacial core whose length is a calendar (`assets/js/akcore.js`: `CORE.strataCanvas` paints dated strata, tephra seams, a signing band and marked days onto a tall canvas; `CORE.build` wraps it on a MeshPhysicalMaterial with transmission, interior instanced bubbles, opaque frosted end faces, a gold ring at any day and a pale aluminium half-pipe cradle, and returns `xForDay`; `CORE.table` is the lit freezer table; `CORE.caliper` is a bevelled caliper with an engraved scale). Keep the ends opaque and the cradle pale or it reads as pipe. The same day-to-x mapping drives the 2D frames, so stipple, dither and engraving versions line up with the GPU ones.


## NEW 2026-11-24 (No.123)
- **Three-Coupling Module**, a schematic data hall whose three connections to a town are separate, clampable parts (`assets/js/akcouple.js`: `CPL.module(R, {seed, frost})` returns `{group, body, points: {grid, gen, cool}, hull, dims}`, with a copper feeder, a generator skid with stack, and a glycol loop entering through a wall penetration box; `CPL.bank(R, {length, fins, fans, teeX})` builds a dry-cooler bank with a header tee). Use `points` to seat a gold clamp at each coupling and `hull` to project an envelope around the whole module. Built for No.123 (01, 05, 09).
- **Modelled Concrete Channel**, a ground for a lower third made of named planes rather than a dot field: a lit ledge under the subject, a board-formed riser with seams and tie holes, and a floor with joints converging in one-point perspective under a radial light pool, all modulated by a 6 percent fbm instead of stipple. No.123 (08).

## NEW 2026-11-25 (No.124)
- **Ogilby Strip Map from a True Alignment**, a route cut into straightened strips read bottom to top, after John Ogilby's 1675 road strips, but from real data: resample the stitched OSM chain by along-track km, cut it into equal runs, and for each run sample the cubic DEM on a local frame (along, across) so the route is the strip's centre line. Shade each strip with aspect-lit slope hachure under the deck sun, set it on a dark panel with an occlusion seam, and mark where each strip continues. Used on 02 (`out/2026-11-25/slides/slide-02.html`, helpers in `assets/js/akmackenzie.js`: `AKMAC.along`, `chainPoints`, `normal`).
- **Corridor Deck Module**, `assets/js/akmackenzie.js`: one place that loads a corridor DEM, its stitched OSM track and a parcel outline, exposes an equal-scale local view (`view`, `xy`, `ll`), along-track sampling, chain and loop subpaths, the counter, site and OSM-credit fixtures and a corridor locator. Copy its shape for any deck about one real route.

## NEW 2026-11-28 (No.127)
- **Sea-Glass Bench**, `assets/js/akglass.js`: one module for transmitted-light bathymetry. It loads a Terrarium-derived int16 DEM, projects it through the canonical conic, and paints water as light passing through it (10^(-depth/k) in OKLab, a soft shoulder on the shoals, raw relief kept below 800 m). It blends a fine DEM into a coarse one by smoothstep over 0.3 degree, and also provides contours, Poisson water sampling, a locator inset and a prime-size grain tile. Pair it with Tanaka contours on land and a ring field for counts.
- **Ridged-Noise Caustic Net**, 1 - |fbm| raised to the 7th to 10th power, two octaves summed and screen-lit inside a Gaussian floor pool. It reads as light focused by a water surface where drawn strokes read as scribble (No.127 04).

## NEW 2026-11-29 (No.128)
- **Phantom Slice Densitometry**, a procedural axial CT slice drawn per pixel: a skull rim band, a cortical ribbon with fbm-warped radial sulci, butterfly ventricles as soft graded voids with a lit lip, and perfusion washes kept inside the brain, windowed through a bone ramp. The same field lit as a heightfield gave 05's reperfused relief, and two seeds screen-blended gave 06's double exposure (`out/2026-11-29/slides/slide-02.html`, `slide-05.html`, `slide-06.html`).
- **Floating-Horizon Oblique Relief**, a voxel-space column march north through the cubic state DEM from a low camera, filling each column from the bottom up, shaded by a west-northwest key with snow above 900 m and exp2 haze toward the sky; sea pixels carry perspective fbm ripples and a glitter path under a chosen city (`out/2026-11-29/slides/slide-10.html`). Add a cased coastline so the place reads.

## NEW 2026-12-01 (No.129)
- **Struck relief shading** (No.129 slide 02): an offscreen height raster (rim, beads, legend, struck figure) softened by a 2 bitmap px blur, normals by central difference, Lambert to the 2.3 power plus Blinn at exponent 48, cavity occlusion from a 26 px blur difference at 0.7 strength. Halos appear above a 3 px blur or at full-strength cavity.
- **Graphite frottage** (No.129 slide 07): short strokes at one rubbing angle deposited with alpha (0.025 + h^1.4 x 0.78) x tooth, where h is the relief under the paper; a field left bare by masking strokes inside the inner ring.
- **Mezzotint threshold** (No.129 slide 08): the tone of a Lambert cylinder with elliptical band rings, thresholded per device pixel against a rocked ground (simplex stretched at 30 degrees plus a cross rock); burr that survives prints dark.

### NEW (2026-12-16, No.139): the suspended leaf, `assets/js/akvellum.js`
A translucent vellum sheet over black honed glass under one cold overhead softbox. `AKV.table` lays the glass, a lit pool under each object and a lobe whose strength is a function of global x (frames seam). `AKV.shadow` casts a two-part shadow whose offset and penumbra grow with lift (dy = 8 + lift x 0.85). `AKV.pool` lays the transmitted light, with `throw` to land it further down the glass than the cast, and `inkEls` to drop each DOM word as a soft x-height shape into it (shapes, never glyphs, so canvas type never sits under DOM type). `AKV.leaf` draws the sheet: top-lit ramp, seeded fibre thinned inside text reserves, lit top edge, shaded lower edge, an optional curl and `lobe: false` for small strips.

### NEW (2026-12-17, No.140): revision cloud and dollar scale
- **Hand double-stroked revision cloud** (No.140 slide 05): scalloped arcs of radius 14 to 18 px around the marked line, stroked twice with a 0.6 px seeded jitter between passes, sepia #7A5A3A at 1.6 px, so the markup reads as a drafter's hand on a correction slip rather than a vector outline.
- **Dollar scale as a graphic scale** (No.140, 01 to 09): one dataset at one fixed scale (2.034 px per $1 million, $413 million on 840 px), printed straight and horizontal in the chart's lower margin like a map's graphic scale, ticked and labelled in dollars and kept outside the water so it is visibly not geographic. The secured share is cased gold; the unfunded share is a pencil phantom.

### NEW (2026-12-23, No.141): echogram raster with phantom channels
- **Echogram raster on canvas at 2x** (No.141 slide 05): five channel strips on a log10(kHz) axis share one seeded bottom profile; speckle from a seeded hash of (x, y, channel) at 0.4 percent density drawn through a dark-blue to rust Sv-like ramp, a 14 px bottom return peaking rust and a second echo at twice the depth at 20 percent. The channels a finding makes redundant are remapped to slate at 40 percent with phantom-dash outlines, so the reader sees which two frequencies did the job without a label.

### NEW (2026-12-22, No.142): ice road heightfield and draped long shadow, `assets/js/akiceroad.js` and `assets/js/akiceroad3d.js`
- **Heightfield plan frames under one low sun** (`AKICE.grid` then `AKICE.shade`): a straight-down frame is a height raster lit by a sun 9 degrees up, so every form (berm, sastrugi, post hole, pressed tally mark) is carried by raking shade and a cast shadow 6.3 times its height, never an outline. Shadows are tinted shadow blue, never grey.
- **Ice road scene** (`akiceroad3d.js` `build`): two heightfield snow wings with a windrow berm each side of a scraped strip, lee-faced sastrugi, matte ice with painted glare, survey laths with gold tops via `road.stake(x, z)`, a bevelled extruded pickup profile, and shadows draped over the berm relief. Lesson from the scorer: the vehicle still needs glass, a bed and tyre contact pads to stop reading as primitives.

### NEW (2026-12-24, No.143): study model room chassis, `assets/js/akstudy.js`
- **One room, one lamp, two materials** (No.143 slides 01, 03, 04, 05, 06 and 09): a three.js interior at night under one cool raking key (az 300, el 28, #D8E4EF), a slate plinth cut open to a translucent resin slab (MeshPhysicalMaterial transmission) over hatched sediment, real steel for what exists and matte study white for what is only planned. The module owns the palette, the lit pool, the table edge and the route rail engraved on the plinth edge (steel stroke existing, white stroke planned, phantom dash drawn and not built), and shares the model parts that several frames photograph from different cameras; every slide keeps its own camera and composition. Lesson from the scorer: a hero object in study white still needs its true engineering silhouette and a clean edge where it meets the section.

### NEW (2026-12-25, No.144): field year time-slice chassis, `assets/js/akfieldyear.js`
- **One locked camera, the year moving through it** (No.144 slides 01 to 07): a 7,560 px Interior black spruce muskeg panorama seen from 1.6 m with horizon y 790 and a 1,384 px focal length. Terrain, spruce and tussock positions and the season state are pure functions of global x (`FY.gx`), so every seam between frames is exact, and seasons blend only within 120 px of each cut (`FY.seasonW`). The module owns the camera arithmetic (`FY.groundY`, `FY.depth`, `FY.px`), the far and mid spruce planes, a Picea mariana builder (`FY.spruce`, with opt-in `varied`, `capBreak` and `needles` for a near tree), per-pixel muskeg ground, modelled masses (`FY.dome`, `FY.cushion`, `FY.treeWell`, `FY.farBand`) and the true-angle wedge (`FY.wedge`), a flat screen-space overlay drawn after the grade so the angle on the page is the real angle. Each frame composes its own hero, lower third and type. Lesson from the scorer: the planes read as flat vector illustration unless a frame adds transmitted light, depth-graded detail or defocus, so argue for the flat look in the dossier or model it.

### NEW (2026-12-26, No.145): annunciator state chassis, `assets/js/akannunciator.js`
- **One geometry, two builders, the data in the lens states** (No.145 slides 01, 02, 04, 06 and 07): a generic window annunciator (recessed lens windows behind a mitred brushed-steel bezel, horn grille, TEST, ACK and SILENCE buttons) whose every window is a state, `off`, `gold`, `oxide` or `snow`. `AKANN.states(n, {gold, oxide, snow})` fills gold row-major from the top left and oxide reverse row-major from the bottom right, never interleaving, and throws on a count that does not fit, so the slide hands the module the array and the module never decides a count. `AKANN.three(THREE, AKT).panel(R, o)` builds lit PBR meshes for an orthographic front elevation (console face at y = 0 with +y toward the camera, so `AKT.contactShadow` works on a vertical panel); `AKANN.panel2d(ctx, o)` draws the same lenses flat as gradient-solid recessed windows with lit and lee lips, a beveled bezel and a two-part cast for small multiples. Finishing helpers (desk2d, cast2d, plate2d, screw2d, groove2d) seat a panel on a desk. Lesson: a recessed lens needs a lit lip, a lee lip, an inner gradient and a specular or it reads as a printed dot grid, and identical small-multiple cards read as an infographic unless each card's drawing varies.

### NEW (2026-12-27, No.146): one registered Alaska world module, `assets/js/akseasmoke.js`
- **The world in one module, the picture in each slide** (No.146, all nine frames): `SM.projKm()` is the house conic (parallels 55 and 65, rotate 154) in kilometres, `SM.dems()` and `SM.heightAt()` stack the AKS DEMs so the first one holding a point answers, `SM.keyWorld()` is the one northwest key (az 315, el 26) as a unit vector in three's world, and `shadeField` is the per-device-pixel loop the Canvas 2D frames shade from. It draws no slide. The deck's sheet over the land, the sea-smoke fog in the basins and the gold phantom trim line are each slide's own. Lesson: a shared world keeps a camera move through one place honest across PBR, hachure and engraved frames, while a shared picture builder would have made them alike; hachure from the same field still reads as confetti unless strokes follow the fall line.

### NEW (2026-12-28, No.147): Railbelt world module and per-pixel engraving, `assets/js/akrailbelt.js`
- **One corridor, one short day** (No.147, all nine frames): global `RB` holds the world only. `RB.dems()` stacks the Houston, Cook Inlet, Denali and corridor DEMs by priority and `RB.heightAt()` cross-fades 8 cells at each seam; `RB.sun()` is the NOAA solar position, so every key light is the real December 29th sun at that place and hour; `RB.CHAIN` and `RB.line()` draw the cased catenary that chains frame to frame, sag solved so it meets its entry and exit y exactly; `RB.fan()` is a camera-fan terrain geometry with even screen density (with `rowKnots` for near rows), plus `maskLights`, `spruceGeo` and the OKLCH `RB.ramp`. `RB.cut()` engraves a height raster per pixel as white lines whose width and ink follow the light, with soft reserves (`RB.softMask`) under text; `RB.view2()` is an antialiased float skyline with an adaptive march. Lesson: the engraving reads in plan view (02, 05) and dim and slat-like on a range's faces, where lit akthree terrain did better (07, 08).

### NEW (2026-12-29, No.148): the hundred waterlines chart bench, `assets/js/akwaterline.js`
- **Admiralty waterlining, computed** (No.148, all nine frames): `WL.load` and `WL.field` build a land mask from the committed DEM and an exact Euclidean distance field (Felzenszwalb, `AKSTACK.edt`); `WL.isolines` and `WL.grooves` stroke its isolines at a fixed 6 px pitch with a lit lip toward one key (azimuth 315, elevation 35) and alpha falling seaward, so every coast is echoed out to sea like an engraved chart. Rings shorter than `minLen` (24 px) are culled and `WL.layKeep` thins a lay under 1.6 px spacing.
- **Raised land plate with per-pixel relief** (`WL.raise`, `WL.relief`, `WL.shadowCut`): the land is an opaque plate with a drop shadow, hillshaded per device pixel from a B-spline sampler (`WL.bspline`, `WL.sampler`, `WL.blendSampler` to fade a fine DEM into a coarse one), because a monotone cubic printed z7 cells as blocks.
- **Knockout under type** (`WL.koMask`, `WL.koApply`, `WL.knockout`): the waterline field thins inside each text line box, not one big rectangle, so headlines sit on quiet grooves. Data mark: the fee as a gold isoline at 1.65 pitches off the coast (`WL.gold`), C03 drawn.
- Lesson: the bench made every frame look related, which held the deck together and cost variety against the two map decks before it. Pair it with a different medium next time.

### NEW (2026-12-31, No.149): the ordinance block model world module, `assets/js/akordmodel.js`
- **One solid data model, every projection** (No.149, all eight frames): the world (24 unit cubes, the covered L volume, a calendar strip of day tiles at 1 u per day, the 25th cube's states, palette, key light) lives in one module. GPU frames use `W.buildGL` with `W.orthoCam` (ortho dimetric) and one perspective breather; Canvas frames draw the same world through `W.dimetric` and `W.cabinet` projectors, and `W.roomBackground` puts the GPU bench under painted rooms so plan, elevation and oblique frames read as one place.
- **Bench craft**: bevelled cubes, seeded birch grain and lenticels on the one birch cube, lit bevelled tiles (`W.tiles(z0)`), seeded cross-hatch casts on the Canvas frames, a lit matte pool under every foot, exp2 ice-fog haze for distance only.
- Lesson: the parallel projection kept every quantity honest and the camera variety carried the sequence, but a studio bench reads placeless. Give the next bench deck one visible local cue in the art.
