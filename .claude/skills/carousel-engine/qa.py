#!/usr/bin/env python3
"""qa.py — machine QA over rendered slides. The objective half of the review
loop; the subjective half is the pixel-critic agents reading the PNGs.

Checks per slide (consuming render_report.json + the PNGs):
  - PNG exists, exact expected pixel size
  - not blank / not near-uniform (dead render detector)
  - TEXT COLLISIONS: no two text elements' line boxes may overprint (FAIL;
    WARN only when a party carries data-overlap-ok, which is the attribute
    for deliberate layering). Added 2026-07-08 after a body-copy-over-bar-label
    collision passed every other gate and had to be caught by the scorer's
    eyes; data-decorative stopped demoting it to a WARN on 2026-09-03, after
    run No.49 lost two scoring rounds to overprints this gate had passed.
  - BUSY ART UNDER TEXT (WARN only): samples the PNG under each primary text
    line box, masks the glyph ink, and warns when the background carries
    high-contrast structured edges (a canvas/bitmap arc or texture the DOM
    collision gate cannot see). Added 2026-07-10 after canvas flightpath/orbit
    arcs crossed body copy and a headline and machine QA passed both.
  - LABEL CROSSED BY ART (FAIL): samples a thin ring around each non-decorative
    label's glyph ink and FAILS when ink of the GLYPHS' OWN VALUE touches the
    letterforms across the label (a rule, scored outline or groove edge struck
    through the text). Knockout plates and halos leave that ring clean.
    Added 2026-07-25 after four slides shipped art-band labels crossed by
    canvas-drawn geometry through two scoring cycles of PASS with zero warns.
  - A CANVAS MARK INSIDE A RESERVED TEXT BLOCK (FAIL): the two checks above
    read the COMPOSITED png, so both must mask the glyph ink off first and both
    average over a whole line box, which dilutes a LOCAL mark on a long line to
    nothing. This reads render.py's canvas-layer export instead -- the canvas
    with no DOM on top of it -- and measures the densest 40px window rather than
    the mean. It FAILS only where the slide's own layout proves the paper was
    reserved: a text block of 2+ lines whose other lines are clean paper, one of
    which carries a hard-edged local mark. A single-line label on a map has no
    sibling to prove intent, so this abstains there. Added 2026-08-30 after a
    registration crosshair on a display headline and a row of register ticks
    through body copy both shipped past a 9/9 PASS with zero warns.
  - TEXT UNDER AN OPAQUE PLATE (FAIL): consumes render.py's occlusion probe
    (paint-order-confirmed intersections of each line box with foreign opaque
    element boxes) and FAILS when a plate covers >=20x6px of a non-decorative
    line box. Added 2026-07-26 after an opaque DEAD plate over the bottom third
    of a subtitle and a note column run under a callout plate produced two
    consecutive hard fails while machine QA reported PASS, 0 fails, 0 warns:
    text_collisions() only compares GLYPH LINE BOXES, and a padded plate's
    background is not one.
  - TEXT UNDER CANVAS INK (FAIL): consumes render.py's canvas_over probe (pixel
    truth: each text element recoloured with the canvases shown and hidden, so
    only what paints ABOVE the glyphs counts) and FAILS a reading line half covered or a decorative mark 90 percent
    covered. Added 2026-10-16 after run No.88's wordmark, counter and site line
    painted under a z-index 1 art canvas on all nine frames with every gate
    green (tests/canvas_over_text_verify.py).
  - FRAME BALANCE / DEAD LOWER ZONE (FAIL): compares the bottom third's
    craft-density against the slide's own frame average and FAILS a top-loaded
    composition (<55%). Added 2026-07-26 after the SIXTH consecutive scorer
    note naming "dead lower zones" as the series' artwork-craft ceiling. Every
    earlier gate here judges legibility; nothing measured composition, so the
    only reviewer who saw this was the scorer, at the ship gate, too late to
    rebuild slides -- which is why it became a note six times instead of a fix.
    data-breather on <body> demotes it to WARN (and the dossier gate checks the
    storyboard actually declared that slide a breather).
  - DECLARED CONTACT SHADOW DOES NOT READ (FAIL): opt-in. A slide may name, on
    <body data-contacts>, the region its contact shadow occupies and the ground
    that shadow is supposed to darken; this measures both at feed scale in
    CIELAB and FAILs below 4.0 L* of separation, WARNs below 8.0. Added
    2026-08-05 after run No.26 made the contact corollary its declared attack,
    built the shadow exactly as specified in #1A0F08 at alpha 0.55, laid it on
    a table already near #0B0906 for a 1.2 L* composite, and shipped an object
    four pixel critics said was floating while machine QA reported 0 fails. A
    shadow is a subtraction and needs something to subtract from; nothing here
    had ever asked whether a declared depth cue survived compositing.
    Since 2026-08-29 a failing or warning shadow also gets a DIAGNOSIS: the
    darkest horizontal run over the object's own x span, printed next to the
    band the slide declared, so "the shadow is too faint" and "the band is
    aimed off the cast" stop looking alike. No threshold moved.
  - LEADER LANDS ON NOTHING (FAIL): opt-in. A slide declares each drafting
    leader in window.__akLeaders as {target, at:[x,y], to:[x,y]} -- the feature's
    own coordinates and where the leader ends -- and this FAILs when the two are
    more than LEADER_LAND_PX apart. Added 2026-08-07 after run No.28's slide 06
    shipped two detail-circle leaders pointing at void through two pixel critics,
    a flow critic and the first scoring cycle: their tails were fixed pixel
    deltas from each circle's own centre, so the target was never named anywhere
    and no reviewer could tell a leader reaching something small from one
    reaching nothing. A pixel test cannot answer it (the landing tick puts ink at
    the terminus); declared arithmetic can.
  - LEADER CARRIES NO LABEL (FAIL): the other end of the same declaration. The
    leader also names `from`, where the line meets its label, and `label`, that
    annotation text verbatim, and this FAILs when the label was never drawn or
    is drawn more than LEADER_LABEL_PX from where the line arrives. Added
    2026-08-14 after run No.33 shipped three annotation elements with no
    terminal value at all (S01's leader off the Rhode Island ring into bare
    sheet, S07's dimension call printing none of its declared values, S08's
    stamp leader descending into empty paper) at PASS, 0 fails, 0 warns, with
    the leader gate returning ok on all three because all three landed on their
    targets. The gate could see one end of its own subject.
  - A PAINTED LIGHT ON A DECLARED CONTACT (FAIL on the shadow rect, WARN on the
    ground rect): render.py records every ADDITIVE radial ramp a frame paints,
    with its footprint in design px. This fails a slide whose own declared
    contact shadow is sitting inside one. Added 2026-09-14 after run No.59
    shipped an additive pool down-light of every foot in the deck, the
    brightest region on nine frames out of nine with no emitter in any picture,
    past a green contact gate: a difference between two rects cannot see a
    light with no source. See glow_on_declaration for the measurements.
  - STALE RENDER (FAIL): render.py records the SHA1 of the source that produced
    each PNG AND of every committed asset that slide loads, and this FAILs when
    any of them has changed since. Added 2026-08-14
    after run No.33 applied two repairs to source and then re-rendered a
    different `--only` subset, so both were silent no-ops and the flow critic
    reviewed the pre-repair contact sheet and reported both repairs as still
    broken. Widened to shared assets 2026-09-14 after run No.59 fixed
    AKHOLD.contact in assets/js/akhold.js and shipped three of nine frames
    still carrying the defect, every HTML hash matching. Hashes only, so it
    can't false-fail.
  - DECLARED maxLines EXCEEDED (FAIL): AK.fitText records every call's declared
    {min, max, maxLines} and what the element actually rendered; this FAILS a
    block that set more lines than it declared, or that bottomed out at `min`
    without satisfying its own constraint. Added 2026-08-12 after five slides of
    run No.31 overran their declared line counts (`min` authored higher than the
    box width could hold) and slide 08's three-line clamp swallowed "It is for
    the grid.", the sentence carrying the deck's whole thesis, with machine QA
    reporting PASS, 0 fails, 0 warns. data-fit-overflow had marked the element
    since the helper was written and nothing had ever read it.
  - SELF-ASSERTED MEASUREMENT DISAGREES WITH THE DRAWING (FAIL): opt-in. A slide
    declares, in window.__akAssert, {what, expect, actual, tol} -- what its type
    claims and what its geometry computed -- and this FAILS when the two are
    further apart than the declared tolerance. Added 2026-08-12 after run No.31
    printed an 840px dimension that was exact to the pixel over a scene whose two
    masses were 266px apart (twenty feet drawn as about six) and two map frame
    widths wrong by 7 and 25 percent, all past every gate here.
  - A DECLARATION ON THE WRONG SURFACE (FAIL): consumes render.py's scan for a
    body-attribute contract written as a window global (window.__akScale for
    data-scale) or the reverse (data-motifs for window.__akMotifs), and FAILS
    naming the contract the slide meant. Added 2026-08-27 after run No.42 wrote
    three measured axes as window.__akScale: every opt-in gate here reads "no
    declaration" and "nothing to judge" as the same thing, so the axis census
    never ran on three slides and all three rows printed PASS. The same check
    also FAILS a report that carries no declaration_misses field at all while
    its text nodes carry `full`, because the first cut of this gate was inert.
  - A DECLARATION THAT DOES NOT PARSE (FAIL): the same defect by the other
    route. Each opt-in probe reports {error} when its JSON will not parse, and
    every consumer of that used to WARN. Added 2026-08-29 after run No.44's
    slide 05 wrote data-scale in a SINGLE-QUOTED attribute whose prose held an
    apostrophe ("the method's publication"), which closed the attribute at
    character 154 and truncated the JSON: the axis census never ran on that
    slide's two declared axes all run, past three revision rounds and two
    scoring cycles, and a human found it by reading a log. See
    declaration_unparsed().
  - TYPE NOBODY SIZED (FAIL): consumes render.py's per-element check for an
    author font-size anywhere on a text element's ancestor chain (inline style,
    SVG presentation attribute, or a matching CSS rule) and FAILS when there is
    none, because the browser's user-agent stylesheet then chose the size.
    Added 2026-08-21 after run No.39's slide 07 set its display headline in an
    <h2> with no font-size on a page that never loaded aktype.js, so AK.fitText
    was never called and the deck's hook line typeset at the UA default 24px,
    the size of the mono labels beside it. It passed render, qa.py,
    dossier_check and copy_sync and reached a pixel critic before a human saw
    it: 24px clears the mobile floor exactly, collides with nothing, and a
    slide that never calls fitText declares no fit record to grade.
  - UNSEEDED RANDOMNESS (FAIL): consumes render.py's determinism source scan
    and FAILS a slide whose inline script calls Math.random() or the crypto
    random APIs instead of the seeded AK.rng(seed) / AK.reseed(seed) the slide
    contract requires; clock reads (Date.now, new Date(), performance.now) are
    a WARN. Added 2026-08-01 after a stipple field shipped on Math.random()
    through five render rounds on a deck about a public record, caught by a
    human running grep. Every other check here reads one screenshot, so an
    irreproducible slide is invisible to all of them.
  - CANVAS RASTER TEXT (WARN only): warns when a slide draws meaningful text
    (>=4 alphabetic chars) via canvas fillText/strokeText, which ships as a
    bitmap in the vector PDF and is invisible to the ranker/copy_sync/a11y.
    Added 2026-07-19 after S7/S8 canvas labels had to be converted to DOM by hand.
  - approximate contrast of every non-decorative text node vs its local
    background (WCAG-style luminance ratio; estimate, so thresholds are
    conservative: <2.0 on primary text = FAIL, <3.5 = WARN)
  - text nodes inside the safe zone (default 80px margins at 1080x1350;
    slides may bleed decorative art, not primary text)
  - forwards render_report warnings (offscreen/clipped/tiny text, missing
    fonts, console errors)

Usage:
  python .claude/skills/carousel-engine/qa.py --render-dir out/run/render
Exit codes: 0 pass (warnings allowed), 1 any FAIL.
Writes <render-dir>/machine_qa.json
"""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SAFE_MARGIN = 80  # px at 1080-wide design size

# A per-pixel layer drawn up into a 2x canvas (2026-10-25, render.py
# UPSCALE_HOOK_JS). Magnification at which a computed pixel visibly spans more
# than one device pixel; the share of the destination canvas it must cover; and
# the layer's mean neighbour step in luminance (0..255) under which it is a
# smooth field that magnification can't hurt. Calibration in the upgrades
# ledger entry of that date (tests/upscale_layer_verify.py: hillshade 19.0,
# fog ramp 0.04).
UPSCALE_MAG = 1.25
UPSCALE_SHARE = 0.10
UPSCALE_DETAIL = 1.5

# Where a repo-relative asset path in a render report resolves from. Slide
# paths are recorded absolute; asset paths are recorded repo-relative so a
# report stays readable after a checkout moves.
REPO = Path(__file__).resolve().parents[3]


def rel_luminance(rgb):
    def chan(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(x) for x in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def parse_css_color(s):
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)", s or "")
    if not m:
        return None
    return tuple(float(m.group(i)) for i in (1, 2, 3))


def contrast_estimate(img_arr, node, scale):
    """Estimate contrast between text color and its local background.

    The bbox contains both text and background pixels; the background is
    estimated as the median of the pixels most different from the text color
    (text coverage in a bbox is typically well under half).
    """
    color = parse_css_color(node.get("color"))
    if color is None:
        return None
    x, y = int(node["x"] * scale), int(node["y"] * scale)
    w, h = int(node["w"] * scale), int(node["h"] * scale)
    H, W = img_arr.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 - x0 < 4 or y1 - y0 < 4:
        return None
    crop = img_arr[y0:y1, x0:x1].reshape(-1, img_arr.shape[2])[:, :3].astype(float)
    if len(crop) > 20000:
        crop = crop[:: len(crop) // 20000]
    dist = np.abs(crop - np.array(color)).sum(axis=1)
    bg = np.median(crop[dist > np.percentile(dist, 55)], axis=0) if (dist > np.percentile(dist, 55)).any() else np.median(crop, axis=0)
    lt, lb = rel_luminance(color), rel_luminance(bg)
    lo, hi = min(lt, lb), max(lt, lb)
    return (hi + 0.05) / (lo + 0.05)


WORST_CELL_PX = 64      # device-px width of the cell the worst-point walk samples
WORST_MIN_INK = 0.04    # a cell needs this much glyph ink before it is judged
WORST_MIN_BG = 200      # a cell needs this many background pixels to estimate one
WORST_FAIL = 3.0        # worst-cell ratio on primary text that is a FAIL
WORST_WARN = 4.5        # the rubric's own hard-fail line, reported as a WARN below it


def contrast_worst_cell(img_arr, node, scale, cells_out=None):
    """Contrast at the WORST POINT of a text node, not averaged over its bbox.

    Added 2026-07-31. contrast_estimate() takes ONE background value, the median
    of the non-ink pixels across the whole bounding box. On a flat ground that is
    right. On a GRADED ground it is the thing that hides the defect: a line set
    across an engraved sheet that runs from dark at one end to lit at the other
    averages to a comfortable ratio while its lit end is unreadable. The rubric's
    hard-fail rule says "below 4.5:1 AT WORST POINT" and the machine gate was
    measuring a mean, so for three runs (2026-07-25, 2026-07-29, 2026-07-31) the
    only reader who caught it was the scorer, at the ship gate, where a fix costs
    a whole revision cycle and caps the score at 6.9.

    Walks each line box in WORST_CELL_PX-wide cells, estimates the background
    from that CELL's own non-ink pixels, and returns the minimum ratio over every
    cell carrying real glyph ink, or None if nothing was measurable. Tightens the
    existing check; it never raises a ratio the old one reported.

    `cells_out`, when given, collects (line_index, cell_centre_x_in_design_px,
    ratio, line_w, line_h) for every cell measured. Nothing here uses it to
    decide anything: it is what _reserve_shape_hint() reads to tell a graded
    ground apart from a reserve of the wrong SHAPE (2026-09-10).
    """
    color = parse_css_color(node.get("color"))
    if color is None:
        return None
    lines = node.get("lines") or [[node["x"], node["y"], node["w"], node["h"]]]
    H, W = img_arr.shape[:2]
    lt = rel_luminance(color)
    worst = None
    for li, (bx, by, bw, bh) in enumerate(lines):
        y0, y1 = max(0, int(by * scale)), min(H, int((by + bh) * scale))
        if y1 - y0 < 8:
            continue
        gx0, gx1 = max(0, int(bx * scale)), min(W, int((bx + bw) * scale))
        for cx0 in range(gx0, gx1, WORST_CELL_PX):
            cx1 = min(cx0 + WORST_CELL_PX, gx1)
            if cx1 - cx0 < 16:
                continue
            cell = img_arr[y0:y1, cx0:cx1, :3].astype(float)
            ink = np.abs(cell - np.array(color)).sum(axis=2) < BUSY_INK_DIST
            if ink.mean() < WORST_MIN_INK or ink.mean() > 0.75:
                continue
            bgm = ~_dilate(ink, BUSY_DILATE)
            if int(bgm.sum()) < WORST_MIN_BG:
                continue
            bg = np.median(cell[bgm], axis=0)
            lb = rel_luminance(bg)
            lo, hi = min(lt, lb), max(lt, lb)
            r = (hi + 0.05) / (lo + 0.05)
            worst = r if worst is None else min(worst, r)
            if cells_out is not None:
                cells_out.append((li, (cx0 + cx1) / 2.0 / scale, r, bw, bh))
    return worst


# A RESERVE OF THE WRONG SHAPE, NOT A GRADED GROUND (2026-09-10, run No.55).
# The house punches type out of an offscreen field with destination-out, and the
# idiom shipped with a RADIAL gradient whose outer radius is half the box's
# longest side. On a 900px line of type that circle has faded to nothing well
# before the ends of the line, so the field stays over the first and last words
# while the middle is cleanly reserved. The gate saw it correctly and described
# it as a graded ground ("give it a reserve or move it"), which is the one
# repair that was already there. Two of run No.55's contrast findings were this,
# and both died on one change: punch a BLURRED RECTANGLE instead.
#
# The fingerprint is in numbers the walk above already computes and throws away:
# the worst cells are at the two ENDS of a long line whose MIDDLE is healthy.
# A genuinely graded ground falls off in ONE direction, so its worst cell is at
# one end and its best at the other, and it does not trip this.
RESERVE_SHAPE_ASPECT = 2.5   # a "long" line: width this many times its height
RESERVE_SHAPE_GAP = 1.5      # contrast ratio the middle must beat the ends by


def _reserve_shape_hint(cells):
    """The sentence naming a radial punch on a long box, or "".

    Appended only to a finding already decided by WORST_FAIL / WORST_WARN, so it
    can neither pass nor fail a line of type.
    """
    best = None
    for li in {c[0] for c in cells}:
        row = sorted((c for c in cells if c[0] == li), key=lambda c: c[1])
        if len(row) < 4 or row[0][3] < RESERVE_SHAPE_ASPECT * row[0][4]:
            continue
        ends = min(row[0][2], row[-1][2])
        mid = float(np.median([c[2] for c in row[1:-1]]))
        if ends >= WORST_WARN or mid < max(WORST_WARN, ends + RESERVE_SHAPE_GAP):
            continue
        # both ends have to be worse than the middle, or it is a graded ground
        if max(row[0][2], row[-1][2]) >= mid:
            continue
        if best is None or ends < best[0]:
            best = (ends, mid, row[0][3])
    if best is None:
        return ""
    return (" -- and the two ENDS of this %dpx line are the worst of it (%.1f) "
            "while its middle reads %.1f, which is the fingerprint of a RADIAL "
            "destination-out reserve: the outer radius is half the box's longest "
            "side, so the circle fades out before the ends of a long run of type "
            "and the field stays over the first and last words. Punch a BLURRED "
            "RECTANGLE instead (AKENGRAVE.punchReserves, or ctx.filter='blur(9px)' "
            "then fillRect per box); it follows the shape of the box, so a wide "
            "headline and a small mono stamp are both covered end to end"
            % (round(best[2]), best[0], best[1]))


BUSY_INK_DIST = 90      # sum-abs RGB distance under which a pixel counts as glyph ink
BUSY_EDGE_LUM = 28      # luminance step (0..255) that counts as a "structured edge"
BUSY_DILATE = 2         # px to grow the ink mask by, to exclude anti-aliased glyph edges
BUSY_WARN = 0.03        # background edge-density above which we point the critics at the box


def _dilate(mask, k):
    m = mask.copy()
    for _ in range(k):
        n = m.copy()
        n[:-1] |= m[1:]; n[1:] |= m[:-1]
        n[:, :-1] |= m[:, 1:]; n[:, 1:] |= m[:, :-1]
        m = n
    return m


def busy_art_under_text(img_arr, node, scale):
    """WARN-level tripwire for canvas/bitmap art crossing a DOM text line box.

    text_collisions() only sees DOM/SVG text vs DOM/SVG text; canvas ink is a
    bitmap invisible to render.py's DOM walk, so structured art drawn UNDER a
    text line passes every objective gate (2026-07-10: an S3 flightpath arc
    crossed two body lines and an S4 orbit arc crossed the headline, and
    machine_qa PASSED both -- only the pixel critics caught them). This samples
    the PNG under each of a node's text line boxes, masks off the glyph ink
    (plus a 2px dilation for anti-aliased edges), and measures the fraction of
    remaining BACKGROUND pixel pairs that straddle a high-contrast luminance
    step. A solid or smooth-gradient background scores ~0; an arc, stroke, or
    dense texture crossing the text scores high. Returns the worst background
    edge density over the node's line boxes (0..1), or None if unmeasurable.
    Never a FAIL and never a threshold on legibility itself: it only points the
    pixel critics at a box to judge by eye.
    """
    color = parse_css_color(node.get("color"))
    if color is None:
        return None
    lines = node.get("lines") or [[node["x"], node["y"], node["w"], node["h"]]]
    H, W = img_arr.shape[:2]
    worst = None
    for bx, by, bw, bh in lines:
        x0, y0 = max(0, int(bx * scale)), max(0, int(by * scale))
        x1, y1 = min(W, int((bx + bw) * scale)), min(H, int((by + bh) * scale))
        if x1 - x0 < 8 or y1 - y0 < 8:
            continue
        crop = img_arr[y0:y1, x0:x1, :3].astype(float)
        lum = 0.2126 * crop[..., 0] + 0.7152 * crop[..., 1] + 0.0722 * crop[..., 2]
        ink = np.abs(crop - np.array(color)).sum(axis=2) < BUSY_INK_DIST
        if ink.mean() > 0.75:
            continue  # box is almost all ink colour (solid plate); nothing to read under
        bg = ~_dilate(ink, BUSY_DILATE)
        hd = np.abs(lum[:, 1:] - lum[:, :-1]); hb = bg[:, 1:] & bg[:, :-1]
        vd = np.abs(lum[1:, :] - lum[:-1, :]); vb = bg[1:, :] & bg[:-1, :]
        tot = int(hb.sum()) + int(vb.sum())
        if tot < 50:
            continue
        edges = int(((hd > BUSY_EDGE_LUM) & hb).sum()) + int(((vd > BUSY_EDGE_LUM) & vb).sum())
        d = edges / tot
        worst = d if worst is None else max(worst, d)
    return worst


GLYPH_RING_IN = 2       # px of anti-aliased glyph edge skipped before the ring starts
GLYPH_RING_OUT = 5      # px outer radius of the ring sampled around the glyphs
GLYPH_MIN_SPAN = 20     # min |paper - ink| luminance span to reason about at all
GLYPH_SAME_FRAC = 0.5   # ring pixel counts as foreign ink when it is this much closer to ink than paper
GLYPH_WARN = 0.02       # contaminated ring fraction that points the critics at the label
GLYPH_FAIL = 0.07       # contaminated ring fraction that, WITH extent, is a crossed label
GLYPH_FAIL_EXTENT = 0.30  # fraction of the label's columns (or rows) the contamination spans


def glyph_ink_contamination(img_arr, node, scale):
    """FAIL-grade detector for a label CROSSED by canvas/SVG geometry.

    Added 2026-07-25. busy_art_under_text() only WARNs, and only looked at
    primary text (>= 30px), so the art-band mono labels of run 2026-07-25 (24px)
    were never sampled at all: groove edges, scored slot outlines and leader
    rules ran straight through four slides' label glyphs and qa.py reported PASS
    with zero warns across TWO scoring cycles (two hard fails, score capped 6.9).

    Measures the DEFENSE rather than the busyness, which is what separates the
    defect from legitimate art-band typography: sample a thin ring around the
    glyph ink (skipping GLYPH_RING_IN px of anti-aliasing) and count ring pixels
    whose luminance is closer to the GLYPH's own value than to the local paper
    value. A knockout plate, a halo, or any deliberate contrast reserve leaves
    that ring clean (a halo is the OPPOSITE value, so it never trips). A rule,
    outline or groove edge crossing the letterforms puts ink of the glyph's own
    value directly against them, all the way across the label.

    Returns (frac, extent) where frac is the contaminated share of the ring and
    extent is the larger of the column/row span of that contamination (a rule
    crossing a label contaminates nearly every column; a single incidental blob
    contaminates few), or None when unmeasurable.
    """
    color = parse_css_color(node.get("color"))
    if color is None:
        return None
    ink_lum = 0.2126 * color[0] + 0.7152 * color[1] + 0.0722 * color[2]
    lines = node.get("lines") or [[node["x"], node["y"], node["w"], node["h"]]]
    H, W = img_arr.shape[:2]
    worst = None
    for bx, by, bw, bh in lines:
        # pad the box so the ring is measurable at the glyph extremes
        x0, y0 = max(0, int(bx * scale) - 3), max(0, int(by * scale) - 3)
        x1, y1 = min(W, int((bx + bw) * scale) + 3), min(H, int((by + bh) * scale) + 3)
        if x1 - x0 < 8 or y1 - y0 < 8:
            continue
        crop = img_arr[y0:y1, x0:x1, :3].astype(float)
        lum = 0.2126 * crop[..., 0] + 0.7152 * crop[..., 1] + 0.0722 * crop[..., 2]
        ink = np.abs(crop - np.array(color)).sum(axis=2) < BUSY_INK_DIST
        if ink.mean() > 0.75 or ink.sum() < 20:
            continue  # solid plate of the ink colour, or no glyph ink found
        near = _dilate(ink, GLYPH_RING_IN)
        far = _dilate(ink, GLYPH_RING_OUT)
        ring = far & ~near
        if int(ring.sum()) < 40:
            continue
        outer = ~far
        paper = float(np.median(lum[outer])) if int(outer.sum()) > 40 else float(np.median(lum[ring]))
        span = abs(paper - ink_lum)
        if span < GLYPH_MIN_SPAN:
            continue  # ink and ground are near-equal; the contrast gate owns this
        cont = np.abs(lum[ring] - ink_lum) < GLYPH_SAME_FRAC * span
        frac = float(cont.mean())
        cmask = np.zeros_like(ring)
        cmask[ring] = cont
        extent = max(float(cmask.any(axis=0).mean()), float(cmask.any(axis=1).mean()))
        if worst is None or frac > worst[0]:
            worst = (frac, extent)
    return worst


# --- A CANVAS MARK INSIDE A RESERVED TEXT BLOCK (2026-08-30) ----------------
# The defect this exists for: on run No.45 slide 04 drew a registration
# crosshair on top of the display headline and slide 08 drew a row of register
# ticks through the last line of the body copy. Both were hard fails found by a
# human critic AFTER machine QA reported 9/9 PASS with zero warns, and the run's
# own instinct 5 predicts the class at confidence 0.99.
#
# Why the two checks above missed them. busy_art_under_text() and
# glyph_ink_contamination() both read the COMPOSITED screenshot, so they have to
# mask the glyph ink off before they can say anything about the art, and they
# then average over the WHOLE line box. A crosshair sitting on two letters of a
# 549px headline is a rounding error in either average: it measured a background
# edge density of 0.003 against a 0.03 warn line. The statistic was diluted by
# the very thing that made the defect local.
#
# What is different here. render.py now exports the canvas layer BY ITSELF
# (slide-NN.canvas.png), so this measures art that is not hiding under type, and
# it measures LOCALLY -- the densest 40x40 window in the box, not the box mean.
#
# The hard part is that this house sets type over art on purpose all the time: a
# place label on a coastline, a headline over a flow field. Density alone cannot
# tell trespass from design, and thresholding it would fail ordinary cartography.
# The discriminator that needs no taste is the SLIDE'S OWN LAYOUT: a text block
# of two or more lines whose OTHER lines sit on clean paper has demonstrated that
# its author reserved that paper. A mark in one line of such a block is a
# trespass by the slide's own evidence. A single-line label floating on a map has
# no sibling to prove anything, so this abstains and leaves it to the pixel
# critics -- which is the right place for a judgement that needs taste.
#
# Calibrated on 122 multi-line boxes (this run's 9 shipped slides + the 4
# demo-deck slides) against reconstructions of both defects:
#     reconstructed slide 04 crosshair : area 378 px^2, peak 0.227
#     reconstructed slide 08 ticks     : area 213 px^2, peak 0.065
#     worst clean box in the whole set : area  83 px^2, peak 0.029
# Both conditions must hold, so the worst clean box misses on both counts.
# data-overlap-ok demotes the FAIL to a WARN, as it does for the label check.
CM_TONE = 40.0        # luminance distance from the box's own paper value
CM_EDGE = 18.0        # neighbour luminance step: a hard edge, not a soft grade
CM_WIN = 40           # px side of the sliding window the peak is taken over
CM_RESERVE = 0.004    # sibling-line mark density under which the paper is clean
CM_AREA_FAIL = 150    # design px^2 of hard mark in the line
CM_PEAK_FAIL = 0.045  # densest window's mark fraction
CM_AREA_WARN = 60
CM_PEAK_WARN = 0.020


def _canvas_mark(layer, box):
    """Hard-edged canvas ink inside one design-space line box.

    Returns {area, peak, base} or None when the box is not measurable (too
    small, or mostly outside what the canvas layer actually covers).
    """
    x0, y0, w, h = [int(round(v)) for v in box]
    H, W = layer.shape[:2]
    xa, ya = max(0, x0), max(0, y0)
    xb, yb = min(W, x0 + w), min(H, y0 + h)
    if xb - xa < 12 or yb - ya < 8:
        return None
    crop = layer[ya:yb, xa:xb].astype(float)
    lum = 0.2126 * crop[..., 0] + 0.7152 * crop[..., 1] + 0.0722 * crop[..., 2]
    on = crop[..., 3] > 8            # alpha: where the canvas layer paints at all
    if on.mean() < 0.5:
        return None
    paper = float(np.median(lum[on]))
    gx = np.zeros_like(lum); gy = np.zeros_like(lum)
    gx[:, :-1] = np.abs(lum[:, 1:] - lum[:, :-1])
    gy[:-1, :] = np.abs(lum[1:, :] - lum[:-1, :])
    mark = ((np.abs(lum - paper) > CM_TONE) &
            (np.maximum(gx, gy) > CM_EDGE) & on).astype(float)
    bh, bw = mark.shape
    ww, wh = min(bw, CM_WIN), min(bh, CM_WIN)
    peak = 0.0
    for ys in range(0, max(1, bh - wh + 1), 8):
        for xs in range(0, max(1, bw - ww + 1), 8):
            d = float(mark[ys:ys + wh, xs:xs + ww].mean())
            if d > peak:
                peak = d
    return {"area": int(mark.sum()), "peak": peak, "base": float(mark.mean())}


def canvas_mark_in_reserve(layer, node):
    """Lines of a multi-line block that a canvas mark has broken into.

    Yields (line_index, measurement, reserve) for every line whose siblings are
    clean paper and which itself carries a hard local mark.
    """
    lines = node.get("lines") or []
    if len(lines) < 2:
        return []
    ms = [(i, _canvas_mark(layer, ln)) for i, ln in enumerate(lines)]
    ms = [(i, m) for i, m in ms if m]
    if len(ms) < 2:
        return []
    out = []
    for i, m in ms:
        others = sorted(o["base"] for j, o in ms if j != i)
        reserve = others[len(others) // 2] if len(others) % 2 else \
            0.5 * (others[len(others) // 2 - 1] + others[len(others) // 2])
        if reserve > CM_RESERVE:
            continue                      # the block sits on a field, by design
        if m["area"] >= CM_AREA_WARN and m["peak"] >= CM_PEAK_WARN:
            out.append((i, m, reserve))
    return out


FB_DOWN = 6          # box-downsample factor: kills film grain, keeps structure
FB_CELL = 9          # downsampled px per grid cell (9*6 = 54 png px = 27 design px)
FB_LIVE = 8.0        # cell energy (0..255 luminance spread) at which a cell holds anything
FB_MODELED = 0.55    # tonal entropy at which that content is MODELED, not flat fill
FB_MARGIN = 3        # cells of the 80px safe-margin ring excluded from the bands
FB_FAIL = 0.60       # bottom-band craft density / frame craft density = top-loaded
FB_WARN = 0.80

# A DRAWING ROUTINE THAT PAINTED NOTHING (2026-09-01). Fitted against 22
# known-good slides from three decks: 10,999 fill() calls at 155 call sites,
# carrying exactly ONE degenerate fill (ak3d.js's triangle rasteriser, 1 of
# 9,216 at that site). Both thresholds have to clear before anything is said,
# and the corpus's worst site misses each of them by orders of magnitude.
EMPTY_PAINT_MIN = 3      # fewer than three is an edge-on triangle, not a routine
EMPTY_PAINT_RATIO = 0.8  # the site has to have painted nothing nearly every time

# A RING WITH A FILLED MIDDLE (2026-09-07). See render.py's gradient hook for
# the physics. Fitted by re-rendering 40 slides (out/2026-09-07, runs/2026-09-06,
# runs/2026-09-05, runs/2026-09-04, examples/demo-deck), which drew 158 flat
# cores between them. Only the ones painted in an ADDITIVE composite are judged,
# and there are seven: six honest ones covering 0.0000 to 0.0004 of their frame
# (glow dots and a lit pool), and run No.53's own slide 07, still shipped, whose
# core covers 1.2185 -- a disc wider than the frame, in `lighter`, at alpha 0.34
# on a stop-0 blue. 0.02 sits in the empty three orders of magnitude between.
#
# The 151 non-additive cores are NOT judged, at any size, and the corpus says
# why: run No.51's slide 03 lays a flat opaque disc over 0.75 of its frame in
# `multiply` under every ink blot on the plate, and that is the soak halo the
# mark is then drawn on top of. In source-over and multiply, a filled disc with
# a soft edge is an ordinary way to draw and only the author knows which was
# meant. In `lighter` it is light ADDED to every pixel of whatever is underneath,
# which is never what a rim light is.
FLAT_CORE_FRAC = 0.02    # core disc area / frame area before anything is said
FLAT_CORE_ALPHA = 0.05   # alpha at stop 0 below which the disc is not ink
ADDITIVE_OPS = {"lighter", "plus-lighter", "plus"}

# A LAYER OF LIGHT MAY NOT END IN MID-AIR (2026-09-26). render.py's
# LIT_EDGE_HOOK_JS measures, on the canvas, where the light an additive
# drawImage painted stops within a pixel; lit_edge_runs() confirms each line in
# the shipped render. The step is the lit side's mean luminance (0..255, a 3
# design px band past 1 px of anti-aliasing) minus the dark side's, through a
# 5 design px running mean ALONG the line so film grain can't make or break a
# run. The mean is normalised by the samples it actually covers, so a run's
# ends are not pulled toward zero by padding.
# Fitted on No.69's slide 08: the reconstructed 760 px layer at x 492 measures
# a 4.6-level step for 153 design px, which the scorer saw in the 432 px thumb.
# LIT_RUN is what keeps a coincidence quiet: the same reconstruction's bottom
# edge lands on a row of page tops and holds 12.3 levels for only 32 px.
LIT_STEP = 1.0     # levels the lit side must stand above the dark side
LIT_RUN = 40       # design px the step must hold for, consecutively, to WARN
LIT_SMOOTH = 5     # design px running mean along the line

# TWO STRINGS ON ONE LINE MAY NOT SHARE A COLUMN (2026-09-07). See
# same_line_overprint() for the run No.53 rounds this exists for and for the
# corpus it was fitted against.
SAME_LINE_MIN_X = 4.0    # design px of shared column; under this is a rounding edge
SAME_LINE_VFRAC = 0.5    # share of the shorter box's height the two must both hold

# A PATH THROWN AWAY, AND A RESERVE THAT IS INSIDE AGAIN (2026-09-09). See
# render.py's CLIP_RULE_HOOK_JS for the two defects and what it records. Two
# instruments, deliberately two different strengths, and the corpus is why.
#
# FITTED OVER 32 SHIPPED SLIDES: out/2026-09-09 (ten), examples/demo-deck (four),
# runs/2026-09-07 (nine), runs/2026-09-05 (nine), re-rendered through the hook.
#
#   * A FULL-FRAME PATH DISCARDED UNPAINTED -> FAIL. Zero of the 32 slides do
#     it, including the four this defect actually bit, because they were
#     repaired before they shipped. The reconstruction in
#     tests/clip_reserve_verify.py fires. There is nothing to tune: a path with
#     a full-frame subpath that nothing painted from is either the attached-cast
#     idiom having lost its outer rect or work done for nothing, and no drawing
#     wants either. Non-full-frame discards WARN on the same evidence (also zero
#     over the 32).
#
#   * TWO OVERLAPPING RECT RESERVES IN ONE EVEN-ODD CLIP -> WARN, not a FAIL,
#     and the reason is in the corpus. The geometry is certain -- the outer
#     shape plus two rects is three crossings, which is odd, which is INSIDE,
#     so the reserve is not reserved there and the art paints back in -- but
#     whether the region carries visible ink is not what this instrument
#     measures. Run No.53 SHIPPED five slides doing it: its clipOut() helper
#     punches six to ten padded rects out of a frame rect, and on slide 03 two
#     of the four reported pairs are real element overlaps (164x26 and 164x14
#     design px of unreserved paper between two type blocks) while two are 6px
#     slivers where only the 8px padding touches. There is no gap between those
#     two populations to put a threshold in, and inventing one would be fitting
#     to one helper's padding. So this reports rather than judges, and it
#     reports the geometry and the repair: qa.py already FAILS the visible
#     outcome (label crossed by art, a canvas mark inside a reserved block), and
#     what those flags have never carried is the CAUSE. No.54's own instance was
#     reported as "busy art under text", the right flag with the wrong cause,
#     and nobody would have reached the fix from it.
EVENODD_MIN_OVERLAP = 1.0   # design px in BOTH axes; render.py measures in device px
EVENODD_MAX_WARNS = 6       # distinct pairs named per slide before the tail count


FEED_W = 432          # the thumb width the doctrine's legibility test uses

# NO PASS/FAIL THRESHOLD ON WHETHER AN ENCODING *WORKS*, DELIBERATELY. See
# encoding_reads() for the calibration that killed the two obvious candidates.
# That block MEASURES and does not judge, and anyone adding a quality threshold
# must first show it separates a known-bad encoding from a known-good one on
# real renders.
#
# ENC_DIFFER_MIN_DE IS NOT THAT THRESHOLD. It answers a strictly narrower and
# purely mechanical question -- did the probe measure ANYTHING -- and it is only
# ever applied to a direction THE SLIDE ITSELF DECLARED. See the DIRECTION
# CONTRACT block in encoding_reads() for the fit.
ENC_DIFFER_MIN_DE = 4.0
ENC_READS_VALUES = ("differ", "same")


def _srgb_to_lab(a):
    """sRGB 0..255 -> CIELAB. Written out rather than imported: the engine's
    dependency surface is part of its reliability and slides stay offline."""
    a = a.astype(np.float64) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    m = np.array([[0.4124564, 0.3575761, 0.1804375],
                  [0.2126729, 0.7151522, 0.0721750],
                  [0.0193339, 0.1191920, 0.9503041]])
    t = (lin @ m.T) / np.array([0.95047, 1.0, 1.08883])
    d = 6.0 / 29.0
    f = np.where(t > d ** 3, np.cbrt(t), t / (3 * d * d) + 4.0 / 29.0)
    return np.stack([116 * f[..., 1] - 16,
                     500 * (f[..., 0] - f[..., 1]),
                     200 * (f[..., 1] - f[..., 2])], -1)


def _rank_auc(x, y):
    """Mann-Whitney AUC folded to 0.5..1. 0.5 = the two sets are one set."""
    allv = np.concatenate([x, y])
    order = np.argsort(allv, kind="mergesort")
    sv = allv[order]
    ranks = np.empty(len(allv), float)
    i = 0
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    n1 = len(x)
    u1 = ranks[:n1].sum() - n1 * (n1 + 1) / 2.0
    a = u1 / (n1 * len(y))
    return max(a, 1.0 - a)


# RESERVING TYPE INVALIDATES A REGION AIMED UNDER IT (2026-09-10, run No.55).
# The house punches the measured type boxes back out of a field, so the art is
# GONE exactly where the copy sits. Slide 07 declared a dense-vs-sparse hatch
# encoding over ground that included its own body copy; the moment the reserve
# was punched correctly the two regions collapsed to dE 0.8, and the failure
# message said the probe was measuring the same thing twice, which sent the
# repair at the hatch. The art was fine. The probe was aimed at the hole.
#
# So the failure names this first when it applies. It is a MESSAGE, not a
# verdict: no threshold here can pass or fail a slide, and the encoding floor
# above is untouched.
ENC_TYPE_SHARE = 0.25      # of a declared region covered by measured type
ENC_TYPE_PAD = 12.0        # design px, the pad a reserve adds around a box


def _enc_type_share(rects, boxes):
    """Share of a declared region's area that measured type sits on."""
    if not rects or not boxes:
        return 0.0
    area = sum(max(0.0, r[2]) * max(0.0, r[3]) for r in rects)
    if area <= 0:
        return 0.0
    hit = 0.0
    for x, y, w, h in rects:
        for bx, by, bw, bh in boxes:
            ix = min(x + w, bx + bw + ENC_TYPE_PAD) - max(x, bx - ENC_TYPE_PAD)
            iy = min(y + h, by + bh + ENC_TYPE_PAD) - max(y, by - ENC_TYPE_PAD)
            if ix > 0 and iy > 0:
                hit += ix * iy          # over-counts overlapping boxes, on purpose
    return min(1.0, hit / area)


def encoding_reads(img_arr, enc, design_w, design_h, text_boxes=None):
    """MEASURE a declared wordless encoding. Deliberately does not judge it.

    Built 2026-07-29 to close the standing artwork-craft weakness (lowest
    criterion in 16 of the first 19 runs) by testing whether a slide's art
    actually carries the argument it claims. Two candidate metrics were
    calibrated against real renders, using that run's own hero as the
    known-bad (the scorer: the column "reads as one uniform amber extrusion",
    its declared steel-below-brass-above material change did not survive) and
    slide 07's sodium-to-slate ownership boundary as the known-good (a turn
    the scorer and the flow critic both called the deck's best fusion beat).

    BOTH METRICS FAILED TO SEPARATE THEM, and in the worst direction:

      known-bad  S03 steel vs brass    dE 49.0  AUC 0.87  visible 58/83 pct
      known-good S07 sodium vs slate   dE 12.2  AUC 0.77  visible 54/53 pct

    Colour separability is HIGHER on the broken encoding than on the working
    one, because the steel really is a different colour where you can see it;
    it just reads as a glassy plinth rather than as half the object. And the
    occlusion fraction is LOWER on the working one, because a deliberate
    composition puts type over its own art. Any threshold drawn through these
    numbers passes the defect and fails the success.

    The real defect is semantic, about shape, proportion and context ("is this
    read as part of the object"), and none of that is a colour statistic. So
    this function returns numbers for the pixel critics and the scorer to read,
    and qa.py raises no FAIL from them. That is the honest state of the art
    here, and it is recorded so the next attempt starts from the evidence
    rather than from the same intuition. Making it a gate needs encoding
    declarations across the back catalogue so a threshold can be FITTED rather
    than guessed, which is a corpus exercise, not a slot at the end of a run.

    THE DIRECTION CONTRACT (2026-08-08). Everything above is still true about
    JUDGING an encoding, and none of it is being softened. What run No.29 proved
    is that a probe can fail one step earlier, before any semantics are in play:
    slides 05 and 06 declared the deck's central wordless claim, the two probe
    rectangles were computed from the STORYBOARD'S CAMERA ARITHMETIC instead of
    measured off a render, and they landed on empty water about 300 design px
    left of where the aperture actually drew. The declaration reported dE 0.9 /
    AUC 0.58, the deck's own build gate never gated anything, and the scorer
    caught it at the ship gate and made it the run's one_sentence_fix. The same
    failure had already happened once earlier in that run, on a probe pair that
    reported the DARK frame as brighter than the lit one.
    The light itself was fine: measured off the shipped pixels the aperture runs
    98.3 L* lit against 26.9 L* unlit. The rectangle was wrong.

    So a slide now says WHICH WAY its declaration should read, and that one word
    is checked:

      "reads":"differ"  the two regions must be tellable apart
      "reads":"same"    an absence or sameness claim; they should match

    A declaration with no `reads` is a FAIL, not a pass. It is the same rule
    caption_check.py applies to a missing --ledger and a missing brand.yaml: a
    check that cannot look is a failure, not a stale green. An encoding that
    states no direction is a number nobody can be wrong about, which is exactly
    what shipped. The repair is one word, and typing it is the point: you cannot
    write "differ" without going and looking at what the render actually did.
    Slides that declare no encoding at all are untouched; the contract stays
    opt-in.

    THE FLOOR IS FITTED, NOT GUESSED, over every data-encodes line in the
    shipped corpus (runs/*/machine_qa.json, 19 declarations across 7 runs):

      the DIFFER claims that worked        dE 12.1, 15.0, 15.7, 15.9, 20.8,
                                              23.7, 24.7, 25.3, 27.6, 31.9, 73.6
      the low cluster, all SAMENESS or
        ABSENCE claims where a small dE
        is the CORRECT answer              dE 0.4 'three ticks stand alone with
                                              nothing drawn between them',
                                              1.6, 2.2, 4.6 'three equal
                                              swellings on a bare plate', 4.9
      the known DEFECT, run No.29          dE 0.9 and dE 3.5, both probes off
                                              their own aperture

    4.0 sits under every confirmed working differ claim by a factor of three and
    over the run No.29 defect, and the low cluster is not in its way because
    those claims declare "same" and are not gated. Note what this floor
    deliberately does NOT do: the 2026-07-29 known-bad, the steel-below-brass
    column the scorer said read as one uniform extrusion, measured dE 49.0 and
    PASSES here, correctly, because this is not a judgment of whether the
    encoding works. The calibration above still stands; nothing here revisits it.
    No threshold is drawn for "same", because the corpus has no known-bad for
    that direction to fit one against, and guessing is what this docstring
    exists to prevent.

    `text_boxes` (design px) is not part of any judgment: it is what the failure
    message reads to tell "your art does not encode anything" apart from "you
    aimed the probe at ground the type is reserved out of". See _enc_type_share.

    Returns (verdict, detail) where verdict is "info", "warn" or "fail".
    """
    if enc.get("error"):
        return "fail", declaration_unparsed("data-encodes", enc["error"])
    ra, rb = enc.get("a") or [], enc.get("b") or []
    if not ra or not rb:
        return "warn", "declaration names no regions"

    im = Image.fromarray(img_arr)
    s = FEED_W / float(design_w)
    feed = np.asarray(im.resize((FEED_W, max(1, int(round(design_h * s)))), Image.LANCZOS))

    def take(rects):
        out = []
        for r in rects:
            x, y, w, h = r
            x0, y0 = max(0, int(x * s)), max(0, int(y * s))
            x1 = min(feed.shape[1], int((x + w) * s))
            y1 = min(feed.shape[0], int((y + h) * s))
            if x1 > x0 and y1 > y0:
                out.append(feed[y0:y1, x0:x1].reshape(-1, 3))
        return np.concatenate(out) if out else np.zeros((0, 3))

    A, B = take(ra), take(rb)
    va = enc.get("a_visible_frac")
    vb = enc.get("b_visible_frac")
    # Visible AREA, not declared area: a region can be large and still unseen.
    area_a = len(A) * (va if va is not None else 1.0)
    area_b = len(B) * (vb if vb is not None else 1.0)

    bits = []
    if va is not None:
        bits.append(f"visible {va:.0%}/{vb:.0%}")
    bits.append(f"seen {int(area_a)}/{int(area_b)}px at {FEED_W}w")

    if len(A) < 12 or len(B) < 12:
        return "warn", "region too small to measure at feed scale, " + ", ".join(bits)

    la, lb = _srgb_to_lab(A), _srgb_to_lab(B)
    ma, mb = np.median(la, 0), np.median(lb, 0)
    axis = mb - ma
    n = float(np.linalg.norm(axis))
    auc = _rank_auc(la @ axis / n, lb @ axis / n) if n > 1e-9 else 0.5
    bits.insert(0, f"dE {n:.1f}, AUC {auc:.2f}")
    detail = f"'{enc.get('claim', '')}': " + ", ".join(bits)

    # THE DIRECTION CONTRACT. See the docstring for the fit and for why this is
    # not the quality threshold the calibration rejected.
    reads = str(enc.get("reads") or "").strip().lower()
    if reads not in ENC_READS_VALUES:
        said = "nothing" if not reads or reads == "any" else repr(enc.get("reads"))
        return "fail", (
            "the declaration says %s about which way it should read, so no "
            "check on it is possible and the number below is not evidence. Add "
            '"reads":"differ" (the two regions must be tellable apart) or '
            '"reads":"same" (an absence or sameness claim). Measured %s'
            % (said, detail))
    if reads == "differ" and n < ENC_DIFFER_MIN_DE:
        sa = _enc_type_share(ra, text_boxes or [])
        sb = _enc_type_share(rb, text_boxes or [])
        if max(sa, sb) >= ENC_TYPE_SHARE:
            return "fail", (
                "%s. The slide declares reads:\"differ\" and the two regions are "
                "%.1f dE apart, under the %.1f floor -- and BEFORE the art: "
                "%.0f%% of region A and %.0f%% of region B is ground that "
                "measured TEXT sits on. The house reserves type by punching the "
                "art out of it, so a probe aimed there is measuring the hole and "
                "not the encoding. Re-aim both regions at ground clear of type "
                "and measure again before changing anything about the drawing."
                % (detail, n, ENC_DIFFER_MIN_DE, sa * 100, sb * 100))
        return "fail", (
            "%s. The slide declares reads:\"differ\" and the two regions are "
            "%.1f dE apart at %dpx wide, under the %.1f floor: at feed scale "
            "these are one population, so this probe is measuring the same "
            "thing twice. The usual cause is a region computed from the "
            "storyboard's camera arithmetic rather than MEASURED off a render. "
            "Open the PNG, find where the feature actually drew, and author the "
            "rects from that."
            % (detail, n, FEED_W, ENC_DIFFER_MIN_DE))

    return "info", detail


# CONTACT SHADOW READ THRESHOLDS, in CIELAB L* at feed scale (432px wide).
# FITTED, not guessed, from run No.26 (2026-08-05), the run that produced the
# defect this gate exists to catch:
#
#   known-bad, the shipped defect    #1A0F08 @ a0.55 over #0B0906 -> dL 1.24
#   known-bad, measured in the final renders of the three slides the scorer
#     still called "floating-adjacent" (S01, S06, S09): the whole ground band
#     below the object varies by 1.6 to 2.0 L* end to end, i.e. no dip at all
#   known-half-good, the mid-run repair (a warm ground pool at #2A2118 under
#     the object, then the same shadow) -> dL 4.3 measured in the reconstruction
#     under out/upgrade-2026-08-05/, and the scorer's verdict on it was
#     "half landed"
#   known-GOOD, measured in the shipped render of slide 04, whose bar-base
#     shadows the scorer and the pixel critics called convincing: dL 8.1 at
#     both bars (shadow L* 81.7 / 82.7 against paper at L* 89.8 / 90.7)
#
# So FAIL below 4.0 sits under everything that has ever read at all and above
# everything that measurably did not, and WARN below 8.0 lands one tenth of an
# L* under the studio's own known-good, which is where a comfort band belongs:
# the half-landed repair warns, the shadow that convinced does not. A JND for
# two large flat patches side by side
# is about 0.4 L*, so 4.0 is an order of magnitude over it: the margin pays
# for the LANCZOS downscale to feed width, the paper tooth and film grain the
# shadow is composited into, and the fact that a blurred shadow has no edge to
# help the eye. Raising these is a tightening and is fine; lowering them is
# the maintainer's call.
# A leader may stop a little short of the feature it points at -- the drafting
# gap is real practice -- but a gap is a few px, not a journey. 24 design px is
# 2.2% of the frame width, comfortably past any intentional gap and far inside
# run No.28's misses (300 and 240 px). Tolerance, not a threshold to tune down.
LEADER_LAND_PX = 24.0


def geo_check_module():
    """scripts/geo_check.py, the map check every slide that draws geography passes."""
    if str(REPO / "scripts") not in sys.path:
        sys.path.insert(0, str(REPO / "scripts"))
    import geo_check
    return geo_check


def leader_lands(ld):
    """CHECK A DECLARED LEADER AGAINST ITS DECLARED TARGET (2026-08-07).

    Run No.28's slide 06 shipped two drafting detail circles whose leader lines
    ran out into empty void, through two pixel critics, a flow critic and the
    first scoring cycle. Nobody was careless: a leader stopping in void looks
    exactly like a leader reaching something small, and the tails were authored
    as fixed pixel deltas from each circle's OWN centre
    (tail:[-70,-70,-150,-150]), so there was no place in the slide, the record
    or the pipeline where the target was ever named. There was nothing to check.

    A PIXEL test cannot answer this and was rejected rather than shipped weak:
    the leader's own landing tick puts ink at its terminus, so "is there ink
    where it ends" is always yes, and any corridor-masked variant of it would
    fire on legitimate art. What the machine CAN check is arithmetic the author
    supplies: where the leader ends, and where the feature it enlarges actually
    is. Two points, one distance. This is the same shape as the contact-shadow
    and encoding contracts -- opt-in, declared by the slide, failed only when
    the slide contradicts itself -- and the real work it does is in the
    authoring: you cannot write `at:` without going and finding the target's
    coordinates, which is exactly the step the defect skipped.

    Returns (verdict, detail): "fail" (the declaration disagrees with itself),
    "warn" (the declaration is unusable, an authoring error) or "ok".
    """
    name = ld.get("target")
    to, at = ld.get("to"), ld.get("at")
    if not name:
        return "warn", ("a leader was declared with no target name; every "
                        "leader names the feature it points at")
    if not to or not at:
        miss = "to" if not to else "at"
        return "warn", ("leader %r declares no numeric %r point (both `to`, "
                        "where the leader ends, and `at`, the target's own "
                        "coordinates, are required)" % (name, miss))
    d = math.hypot(to[0] - at[0], to[1] - at[1])
    if d > LEADER_LAND_PX:
        return "fail", ("the leader for %r ends at (%g,%g) but that feature is "
                        "declared at (%g,%g), %.0f design px away (tolerance "
                        "%.0f). Author the leader as a world-coordinate "
                        "polyline that terminates ON the target's coordinates, "
                        "not as an offset from the annotation's own centre"
                        % (name, to[0], to[1], at[0], at[1], d, LEADER_LAND_PX))
    return "ok", "leader %r lands %.1fpx from its target" % (name, d)


# A leader stops a drafting gap short of the WORDS as well as of the feature.
# Run No.33's one correctly built leader (slide 06, "RINGS OVERLAP FROM HERE")
# meets its label 5 design px below the label's own line box, and the three
# broken ones missed by 150 to 506 px. 32 design px is 3 percent of the frame
# width, several times any real gap and nowhere near any real miss. Tolerance,
# not a threshold to tune down.
LEADER_LABEL_PX = 32.0


def _norm_label(s):
    return " ".join((s or "").split()).upper()


def _point_to_box(px, py, b):
    dx = max(b["x"] - px, 0.0, px - (b["x"] + b["w"]))
    dy = max(b["y"] - py, 0.0, py - (b["y"] + b["h"]))
    return math.hypot(dx, dy)


def leader_labelled(ld, boxes, canvas_strings):
    """THE OTHER END OF THE LEADER, THE ONE CARRYING THE WORDS (2026-08-14).

    The 2026-08-07 contract checks the TARGET end only, so a leader can land
    exactly on its feature and still be pointing at nothing, because the end a
    reader actually reads is the other one. Run No.33 shipped three annotation
    elements with no terminal value at all, S01's leader running off the Rhode
    Island ring into bare sheet, S07's dimension call printing none of the values
    its own dossier type spec declared, and S08's correction-stamp leader
    descending into empty paper. machine_qa returned PASS at zero fails and zero
    warns, the leader gate returned ok on every one of them because every one of
    them landed on its target, and the scorer found all three by reading the
    pictures. The gate was structurally blind to half of its own subject.

    A leader is a sentence with two ends, the feature and the words about it.
    The declaration now names both. `from` is where the leader meets its label
    and `label` is that label verbatim, and this checks the two things a reader
    checks, that the words were really drawn, and that they are really where the
    line arrives.

    LIMIT, stated rather than hidden: position is verified against DOM and SVG
    text boxes, which is where the studio's labels belong and where every label
    on this run's leader slides is. A label found only among the canvas fillText
    strings passes the existence half and WARNs on the position half, because a
    canvas string is recorded with a horizontal span and no line box, so there
    is no honest box to measure to.

    Returns (verdict, detail), verdict in "ok" | "warn" | "fail".
    """
    name = ld.get("target") or "an unnamed leader"
    frm, label = ld.get("from"), ld.get("label")
    if not label:
        return "fail", ("the leader for %r declares no `label`, so nothing "
                        "states what it is pointing the reader AT. Every leader "
                        "ends in words. Declare `label` as the annotation text "
                        "verbatim and `from` as the point where the line meets "
                        "it, or delete the line" % name)
    if not frm:
        return "fail", ("the leader for %r declares the label %r and no `from`, "
                        "the point where the line meets that label, so its "
                        "reading end can't be checked" % (name, label))
    want = _norm_label(label)
    hits = [b for b in boxes if want in b["norm"] or (b["norm"] and b["norm"] in want)]
    if not hits:
        if any(want in c or (c and c in want) for c in canvas_strings):
            return "warn", ("the leader for %r carries the label %r, drawn on a "
                            "canvas. Its existence is confirmed and its POSITION "
                            "is not, because a canvas string has no line box. "
                            "Set the label as DOM or SVG text to have it checked"
                            % (name, label))
        return "fail", ("the leader for %r declares the label %r and no text on "
                        "the slide reads that, so the line ends in bare sheet. "
                        "This is the run No.33 defect, three leaders shipped "
                        "with no terminal value through a PASS at zero fails"
                        % (name, label))
    d = min(_point_to_box(frm[0], frm[1], b) for b in hits)
    if d > LEADER_LABEL_PX:
        return "fail", ("the leader for %r arrives at (%g,%g) but its label %r "
                        "is drawn %.0f design px away (tolerance %.0f), so the "
                        "line and the words it belongs to are not connected on "
                        "the page" % (name, frm[0], frm[1], label, d,
                                      LEADER_LABEL_PX))
    return "ok", "leader %r meets its label %.1fpx away" % (name, d)


# A LEADER IS A POINTER, NOT A DEPICTED FEATURE (2026-09-18, run No.62).
#
# The two checks above judge a leader's ENDS: does it reach its feature, does it
# reach its words. Both are about whether the line is connected to anything.
# Neither asks the question a reader asks first, which is WHAT THE LINE LOOKS
# LIKE, and that is the question run No.62 lost a round to.
#
# Round one of that deck moved slide 02's leader off the gold "1,000 KM" figure,
# correctly: a quantity roped to a mark on the ground is a dimension call, and
# the frame's own sentence is THE LENGTH IS PUBLISHED. THE ROUTE IS NOT.
# Re-originating it at the disclosure line made it a 1,020 design px hairline
# running at 37 degrees across the lower right quadrant. Both declared ends were
# perfect. leader_lands returned ok, leader_labelled returned ok, machine QA
# returned PASS at zero fails and zero warns, and at feed width that line was
# the most prominent non-type mark on the slide and read as A PLOTTED ROUTE, on
# the one frame in the deck that exists to refuse to draw one. Two pixel critics
# and the flow critic all scored it 4.0 and it was deleted in round two.
#
# The general defect is not about routes. It is that a leader long enough to
# cross the picture stops being drafting furniture and becomes the longest drawn
# line in the frame, and the eye reads a long line as a THING -- a road, a
# trajectory, a horizon, a rule -- before it reads it as a pointer. It is also,
# independently, a layout failure: a label 1,020 px from its subject is a label
# in the wrong place, whatever it points at.
#
# THRESHOLDS, from the two spans this house has actually measured rather than
# from taste. The frame is 1080 x 1350 design px.
#   shipped and good  run No.62 slide 07, the analyser indicator      123 px
#   the defect        run No.62 slide 02 round one, deleted         1,020 px
# FAIL at 540 px is half the frame width and 31 percent of the diagonal: past
# it the line is longer than any drafting gesture in the library and reads at
# 432 px feed width as a 216 px stroke. It sits 4.4x above the good span and
# 1.9x below the defect, so neither verdict is close. WARN at 360 px is a third
# of the frame width, the point at which the label has left its subject's
# neighbourhood. Raising these is a tightening; lowering them is the
# maintainer's call.
#
# Measured on `from` to `to`, the two ends of the DRAWN line, because that is
# the mark on the page. A polyline that bends is longer than this chord, never
# shorter, so the measurement can only under-report and never invent a defect.
LEADER_SPAN_FAIL = 540.0
LEADER_SPAN_WARN = 360.0


def leader_span(ld):
    """Judge how far a declared leader REACHES ACROSS THE FRAME. Returns
    (verdict, detail) with verdict in "ok" | "warn" | "fail". Silent (returns
    None) when the declaration lacks the two points, because leader_lands and
    leader_labelled already own that complaint and one authoring slip should
    not print three times."""
    frm, to = ld.get("from"), ld.get("to")
    if not frm or not to:
        return None
    name = ld.get("target") or "an unnamed leader"
    d = math.hypot(to[0] - frm[0], to[1] - frm[1])
    deg = abs(math.degrees(math.atan2(to[1] - frm[1], to[0] - frm[0])))
    if deg > 90.0:
        deg = 180.0 - deg
    if d >= LEADER_SPAN_FAIL:
        return "fail", (
            "the leader for %r is drawn %.0f design px long, from (%g,%g) to "
            "(%g,%g) at %.0f degrees, over the %.0f px ceiling. That is %.0f "
            "percent of the frame width: at feed scale it is the longest drawn "
            "line on the slide, and a long line reads as a depicted thing (a "
            "route, a road, a trajectory) before it reads as a pointer. Move "
            "the label next to what it names and keep the line short, or drop "
            "the line and let position do the joining. Run No.62's slide 02 "
            "shipped a 1,020 px leader past both end checks and two critics "
            "read it as a plotted route on the frame that says the route is "
            "not published"
            % (name, d, frm[0], frm[1], to[0], to[1], deg, LEADER_SPAN_FAIL,
               100.0 * d / 1080.0))
    if d >= LEADER_SPAN_WARN:
        return "warn", (
            "the leader for %r is drawn %.0f design px long (from (%g,%g) to "
            "(%g,%g) at %.0f degrees), past the %.0f px comfort band and a "
            "third of the frame width. Check at 432 px that it still reads as "
            "a pointer and not as a drawn feature; if the label can move "
            "closer to its subject, move it"
            % (name, d, frm[0], frm[1], to[0], to[1], deg, LEADER_SPAN_WARN))
    return "ok", ("leader %r is drawn %.0f px at %.0f degrees, inside the "
                  "pointer band" % (name, d, deg))


def fit_holds(ft):
    """A BLOCK MUST NOT SET MORE LINES THAN IT DECLARED (2026-08-12).

    AK.fitText's contract is "shrink until this fits `maxLines` line boxes with
    no horizontal overflow"; when even `min` cannot satisfy that it clamps to
    `min`, marks the element data-fit-overflow="1" and returns fit:false. That
    attribute has existed since the helper was written and NOTHING has ever read
    it, so for every run to date an explicitly declared constraint has failed in
    silence.

    Run No.31 (2026-08-12) is what it costs. Five slides -- 02, 03, 05, 06 and
    08 -- ran past their declared line counts because `min` was authored higher
    than the box width could ever hold, two numbers picked independently that
    have to agree. On slide 08 the three-line clamp swallowed "It is for the
    grid.", the sentence carrying the deck's entire thesis, and the slide shipped
    arguing only the negative half of its own point. machine_qa returned PASS
    with zero fails and zero warns on that deck.

    This is not a taste threshold and there is nothing to tune: the slide
    declared the number and the render disagreed with it. NOT opt-in, unlike the
    leader/encoding/contact contracts, because the declaration is already there
    in every fitText call the studio has ever written. False positives are
    structurally impossible -- fit:false means the binary search bottomed out and
    `min` itself did not satisfy the author's own constraint.

    Returns (verdict, detail), verdict in "info" | "warn" | "fail".
    """
    if not isinstance(ft, dict):
        return "warn", "a fit record did not parse"
    who = ft.get("id") or ft.get("tag") or "?"
    txt = (ft.get("text") or "").strip()
    ml = ft.get("maxLines")
    lines = ft.get("lines")
    size, mn, mx = ft.get("size"), ft.get("min"), ft.get("max")
    label = "%s '%s'" % (who, txt[:44])
    if not isinstance(ml, (int, float)) or not isinstance(lines, (int, float)):
        return "warn", "fit record for %s carries no line counts" % label
    over_lines = lines > ml
    if ft.get("fit") is False or over_lines:
        why = ("it set %d lines against maxLines %d" % (lines, ml) if over_lines
               else "it could not fit maxLines %d without overflowing its box" % ml)
        # overflow_y is reported but NOT narrated: fitText only enforces height
        # on a box the author capped (fixed height + overflow hidden/clip), and
        # a normal auto-height block reports overflowY true as a matter of
        # course. Saying so in a failure message would be noise that reads like
        # a second defect.
        extra = " and overflows the box horizontally" if ft.get("overflow_x") else ""
        return "fail", (
            "AK.fitText bottomed out on %s: %s%s, at %spx (min %s, max %s). "
            "The fitter clamped to `min` rather than obeying the "
            "declaration, which is silent by design and is what shipped the "
            "2026-08-12 deck missing a whole sentence. `min` is authored higher "
            "than this box width can hold: widen the box or lower `min`."
            % (label, why, extra, size, mn, mx))
    return "info", "%s fits %d/%s lines at %spx" % (label, lines, ml, size)


def assert_holds(a):
    """A SLIDE'S PRINTED NUMBER AGAINST THE GEOMETRY THAT DREW IT (2026-08-12).

    Run No.31's slide 05 printed an 840px dimension rule that was exact to the
    pixel over a scene whose two masses were 266px apart, so the deck's one
    load-bearing measurement -- twenty feet -- was drawn as about six. Every gate
    passed it and it took a forensic human read to catch. The same run printed
    two map frame widths as typed constants that were wrong by 7 and 25 percent
    against the projections that actually drew the maps. One defect in two
    costumes: a NUMBER IN TYPE and the GEOMETRY IT NAMES, computed independently.

    The repair that worked on slide 05 was structural (solve the camera FROM the
    lock, so one number produces both the rule and the room) and structural
    repairs cannot be gated in general. What CAN be gated is the slide stating
    the relationship and the machine checking the slide against itself, which is
    what slide 07 improvised for its mark count via window.__akMarkCount and
    which caught 189 and then 196 before landing on an exact 200 -- except that
    it console.error'd, so it was a WARN and only worked because a human was
    watching. Here it is a FAIL.

    Opt-in and pure arithmetic on two numbers the slide supplied, so it cannot
    speak about art it does not understand, and a slide declaring nothing is not
    judged. The real work is in the authoring: `actual` has to be derived from
    whatever actually drew.

    Returns (verdict, detail), verdict in "info" | "warn" | "fail".
    """
    what = a.get("what")
    exp, act, tol = a.get("expect"), a.get("actual"), a.get("tol")
    if not what:
        return "warn", ("an assertion was declared with no `what`; every "
                        "assertion names the relationship it is locking")
    if exp is None or act is None:
        miss = "expect" if exp is None else "actual"
        return "warn", ("assertion %r declares no numeric `%s` (both are "
                        "required: `expect` is what the type claims, `actual` "
                        "is what the drawing computed)" % (what, miss))
    if tol is None:
        return "warn", ("assertion %r declares no `tol`; state the tolerance "
                        "you are willing to ship, in the same unit" % what)
    unit = (" " + a["unit"]) if a.get("unit") else ""
    d = abs(exp - act)

    # A COUNT IS COUNTED IN THE FRAME (2026-08-25). When the assertion declares
    # `points`, render.py has replaced `actual` with the number of mark centres
    # that landed INSIDE the canvas, so a row drawn past the edge is missing
    # from it, which is the arithmetic run No.40's cover skipped: it printed 750
    # and painted 720, and only a pixel critic counting rows by hand found it.
    off = a.get("offframe")
    npts = a.get("points_n")
    counted = ""
    if npts is not None:
        counted = ", counted over %d declared mark%s" % (npts, "" if npts == 1 else "s")
        if off:
            counted += (" of which %d fall outside the frame (their centres are "
                        "off the canvas, so they paint nothing a reader can "
                        "count)" % off)
        if a.get("points_bad"):
            counted += ", %d unreadable" % a["points_bad"]
        if a.get("actual_declared") is not None and a["actual_declared"] != act:
            counted += (", and the hand-written actual of %g was ignored in "
                        "favour of the marks" % a["actual_declared"])

    if d > abs(tol):
        return "fail", (
            "%r: the slide claims %g%s and the drawing produced %g%s%s, %g%s "
            "apart against a declared tolerance of %g%s. The type and the "
            "geometry were computed independently; derive one FROM the other so "
            "they cannot disagree."
            % (what, exp, unit, act, unit, counted, d, unit, abs(tol), unit))
    return "info", ("%r holds: %g vs %g%s%s (within %g)"
                    % (what, exp, act, unit, counted, abs(tol)))


# A DECLARATION THAT DOES NOT PARSE IS A FAIL (2026-08-29). Every opt-in probe
# above wraps its JSON.parse in a try/catch and reports {error}; every consumer
# of that error treated it as a WARN, and a warn is something a run ships past.
# Run No.44's slide 05 shipped
#   data-scale='[... "means":"2011, the method's publication (C22)" ...]'
# The attribute is SINGLE-QUOTE delimited, so the apostrophe in "method's"
# closed it at character 154 and truncated the JSON. render.py reported
# {error: "SyntaxError: Unterminated string in JSON at position 154"}, qa.py
# warned, and that slide's two declared axes were never censused for the whole
# run: three revision rounds and two scoring cycles later a human found it by
# reading a log. A gate a slide OPTS INTO and that then silently does not run
# is worse than no gate at all, because the record then claims a check happened
# that did not. So an unparseable declaration is now the same class of failure
# as a declaration on the wrong surface, which is the same defect by a
# different route and has been a hard fail since 2026-08-27.
def declaration_unparsed(attr, err):
    """The one message every unparseable declaration gets. `attr` names the
    surface (data-scale, window.__akMotifs) so the fix has an address."""
    hint = ""
    if str(attr).startswith("data-"):
        hint = (" The usual cause is an apostrophe inside a single-quoted "
                "attribute (\"the method's publication\"), which ends the "
                "attribute early and truncates the JSON: write it as &#39; or "
                "spell the prose without it.")
    return ("%s did not parse (%s), so the gate it feeds ran on nothing and "
            "reported nothing while this slide's row still printed. Fix the "
            "declaration or delete it; a declaration that does not parse is "
            "worse than none, because the record says the check happened.%s"
            % (attr, err, hint))


CONTACT_FAIL_DL = 4.0
CONTACT_WARN_DL = 8.0

# THE PAIR HAS TO BE ON THE SAME PIECE OF GROUND (2026-09-06, run No.52).
# There is deliberately NO upper bound on dL, and that stays true: a deep
# shadow is not a defect. But an unbounded dL means a rect that has wandered
# onto some other surface reads as a triumphant shadow, and run No.52 shipped
# two of them past this gate. Slide 08's declared shadow sat on the camera's
# own dark mount plate and measured dL 55; slide 04's pair straddled 115 design
# px of open sediment and measured dL 25, which was the strobe's falloff across
# the frame and not a shadow at all. Five pixel critics found both by looking.
#
# The physical cause was the same twice: the lit pool was drawn no wider than
# the object, so the object covered all of it and there was no lit ground left
# beside the foot to pair against. The author then reached across the picture
# for something bright, and the reach is the observable symptom.
#
# So the check is on the GEOMETRY of the declaration, not on its dL, and the
# constant is not invented. contact_probe.py already searches 96 design px
# either side of a foot for the pool it should pair against, and technique 94a
# puts a pool's own width at 70 to 110 px. Measured against every declaration
# in the eight decks that ship their slide sources (45 pairs): 40 sit at or
# under 94 px and the remaining 5 are 102, 112, 209, 255 and 307. Both of run
# No.52's defects reach 111 and 115. The line falls in the empty part of that
# distribution, and it is a WARN because a far pair is a reading that may not
# be measuring a shadow, not proof that it is not.
CONTACT_PAIR_SPAN = 96.0   # design px between the two rects' nearest edges

# WHERE THE CAST ACTUALLY IS (2026-08-29). None of these is a threshold on
# whether a shadow reads: the verdict is decided by the two constants above and
# is untouched. They bound a DIAGNOSTIC search that runs only once a shadow has
# already failed or warned, and answers the question the dL number can't:
# is this shadow too faint, or is the declaration pointed at the wrong band?
#
# Run No.44 spent two of its three revision rounds on that ambiguity. Slides 02,
# 04 and 07 declared shadow bands their cast never reached (S04 declared 728-748
# while the cast ran 714-726), so the probe sampled lit glass and reported "it
# reads, barely" at dL 4.6 to 5.9. The natural reading of "too faint" is "make
# it darker", which is the wrong fix and the one the run tried first: it ran the
# cast down onto a near-black ground at 1.8:1 and crossed the axis numerals,
# then over-corrected to dL 70, which the scorer called a black bar.
CONTACT_HUNT_MULT = 3.0    # search this many band heights above and below
CONTACT_HUNT_MIN = 60.0    # design px, floor on that window
CONTACT_HUNT_MAX = 260.0   # ... and ceiling, so it stays a local question
CONTACT_HUNT_DEPTH = 2.0   # L* below the local baseline before a row is "dark"
CONTACT_HUNT_GAIN = 2.0    # ... and how much better than the declared dL the
                           # found band must read before it is worth saying
CONTACT_HUNT_FILL = 0.8    # a "dark run" covering this much of the window is
                           # not local structure and the search means nothing


def _dark_runs_near(feed, s, rs):
    """Every horizontal run of rows darker than the local ground, over a
    declared shadow's own x span, within a bounded window above and below it.

    Each run is reported as its DARK CORE (the rows within half its own depth
    of its darkest row) rather than its full extent, because a soft cast fades
    for tens of pixels and its full extent is not the band an author would
    declare. Measured on run No.44's slide 06: the cast reads 60 to 76 L* over
    y 706-770 against a 90.5 baseline, and the core is y 714-740, which is the
    shadow a reader sees.

    Returns [(y0_design, y1_design, L*_median)] and the window's baseline L*.
    Pure measurement: it reports where the dark rows are and decides nothing.
    """
    xs0 = min(r[0] for r in rs)
    xs1 = max(r[0] + r[2] for r in rs)
    ys0 = min(r[1] for r in rs)
    ys1 = max(r[1] + r[3] for r in rs)
    bh = max(1.0, ys1 - ys0)
    win = min(CONTACT_HUNT_MAX, max(CONTACT_HUNT_MIN, CONTACT_HUNT_MULT * bh))

    fx0, fx1 = max(0, int(xs0 * s)), min(feed.shape[1], int(xs1 * s))
    fy0 = max(0, int((ys0 - win) * s))
    fy1 = min(feed.shape[0], int((ys1 + win) * s))
    if fx1 - fx0 < 4 or fy1 - fy0 < 6:
        return [], 0.0

    strip = feed[fy0:fy1, fx0:fx1]
    lab = _srgb_to_lab(strip.reshape(-1, 3))[..., 0].reshape(strip.shape[:2])
    rows = np.median(lab, axis=1)
    baseline = float(np.percentile(rows, 75))
    cut = baseline - CONTACT_HUNT_DEPTH

    runs, a = [], None
    for i in range(rows.shape[0] + 1):
        dark = i < rows.shape[0] and rows[i] <= cut
        if dark and a is None:
            a = i
        elif not dark and a is not None:
            if (i - a) < CONTACT_HUNT_FILL * rows.shape[0]:
                seg = rows[a:i]
                k = a + int(np.argmin(seg))
                core = baseline - 0.5 * (baseline - float(rows[k]))
                c0, c1 = k, k
                while c0 > a and rows[c0 - 1] <= core:
                    c0 -= 1
                while c1 + 1 < i and rows[c1 + 1] <= core:
                    c1 += 1
                runs.append(((fy0 + c0) / s, (fy0 + c1 + 1) / s,
                             float(np.median(rows[c0:c1 + 1]))))
            a = None
    return runs, baseline


def _contact_aim(feed, s, rs, lg, d):
    """The diagnostic sentence, or "" when the declaration is already on the
    cast and the shadow is simply faint.

    THE NEAREST DARK BAND, NOT THE DARKEST (2026-08-29, second cut). The first
    cut took the darkest run in the window and mis-diagnosed run No.44's own
    slide 08, whose declaration is CORRECT: the darkest rows over that x span
    are the pencil itself at y 1086-1105 (L* 56.9), while its soft cast is the
    shallow dip at 1114-1146 that the band is sitting on. An object is darker
    than its own shadow, so "darkest" finds the object. The nearest dark band
    to the declaration is the cast, and when the declaration OVERLAPS it there
    is nothing to report: the band is aimed right and the shadow is just faint.

    Only ever appended to a verdict already decided by CONTACT_FAIL_DL /
    CONTACT_WARN_DL, so it can neither pass nor fail a slide.
    """
    ds0 = min(r[1] for r in rs)
    ds1 = max(r[1] + r[3] for r in rs)
    runs, _ = _dark_runs_near(feed, s, rs)
    if not runs:
        return ""

    def gap(r):
        return max(0.0, max(r[0] - ds1, ds0 - r[1]))

    y0, y1, lrun = min(runs, key=gap)
    if gap((y0, y1, lrun)) <= 0.0:
        return ""                       # the declaration is on the cast
    if (lg - lrun) - d < CONTACT_HUNT_GAIN:
        return ""                       # no better band to point at
    return (" -- and the declaration is aimed off the cast: the nearest band "
            "of dark rows over this object's own x span is y %d-%d (L* %.1f, "
            "dL %.1f against the same ground) while the declaration points at "
            "y %d-%d, which is %d px clear of it. Move the band onto the cast, "
            "or move the cast under the object; darkening the shadow is the "
            "wrong fix here and it ends in a black bar"
            % (round(y0), round(y1), lrun, lg - lrun, round(ds0), round(ds1),
               round(gap((y0, y1, lrun)))))


def _pair_gap(rs, rg):
    """Design px between the nearest edges of the shadow and ground rect sets.

    Zero when they touch or overlap. Rectilinear on each axis, combined as a
    diagonal, so a ground rect stacked directly above a shadow rect (the shape
    contact_probe warns about separately) is measured by its y offset alone.
    """
    def box(rects):
        return (min(r[0] for r in rects), min(r[1] for r in rects),
                max(r[0] + r[2] for r in rects), max(r[1] + r[3] for r in rects))
    sx0, sy0, sx1, sy1 = box(rs)
    gx0, gy0, gx1, gy1 = box(rg)
    dx = max(0.0, gx0 - sx1, sx0 - gx1)
    dy = max(0.0, gy0 - sy1, sy0 - gy1)
    return (dx * dx + dy * dy) ** 0.5


def _contact_reach(rs, rg):
    """The far-pair sentence, or "" when the two rects are on the same ground.

    Carries the three things a repair needs: WHERE (the measured gap), WHAT WAS
    OBSERVED (the window a pool actually spans), and the ADMISSIBLE FIX. The
    last one is the load-bearing part -- a message that names only the symptom
    sent run No.52 hunting stroke weights for a round.
    """
    gap = _pair_gap(rs, rg)
    if gap <= CONTACT_PAIR_SPAN:
        return ""
    return (" -- and the two rects are %.0f design px apart, past the %.0f px "
            "window a contact pool spans: at that reach the difference between "
            "them is as easily the scene's own lighting falloff, or a second "
            "surface, as it is this object's shadow, and dL can't tell you "
            "which. Pair the shadow against lit ground on the object's OWN "
            "plate, within %.0f px of the foot. If there is no lit ground that "
            "close, the pool was drawn no wider than the object and the fix is "
            "to widen the pool, never to reach further for something bright. "
            "`python3 scripts/contact_probe.py --render-dir <dir> --slides-dir "
            "<dir> --verify` prints the profile this pair was read off."
            % (gap, CONTACT_PAIR_SPAN, CONTACT_PAIR_SPAN))


def _glow_covers(g, r):
    """Does this painted light's own footprint reach that rect?

    Parameter free on purpose. The light declares its own extent when it is
    created (createRadialGradient's outer radius, carried into design px by
    render.py), so the question "is this rect inside the light" needs no
    threshold of mine: it is the ellipse test on the rect's nearest point.
    """
    try:
        dx = max(r[0] - g["cx"], 0, g["cx"] - (r[0] + r[2]))
        dy = max(r[1] - g["cy"], 0, g["cy"] - (r[1] + r[3]))
        rx, ry = max(float(g.get("rx") or 0), 1e-6), max(float(g.get("ry") or 0), 1e-6)
    except (TypeError, KeyError):
        return False
    return (dx / rx) ** 2 + (dy / ry) ** 2 <= 1.0


def glow_on_declaration(con, glows):
    """A PAINTED LIGHT SITTING ON A DECLARED CONTACT (2026-09-14, run No.59).

    The defect five pixel critics found in five separate contexts, on nine
    frames out of nine, and every machine gate passed: AKHOLD.contact laid a
    SCREENED radial blob down-light of every foot in the deck, the brightest
    region in each frame with nothing in any picture emitting it. Three of the
    five reached independently for the same phrase, a glowing manhole. It had
    shipped in every deck this routine has drawn.

    WHY NOTHING SAW IT. contact_reads measures the DIFFERENCE between two
    declared rects, and a bright pool beside a dark hole satisfies a difference
    test perfectly -- better than an honest frame does. A gate built on a
    difference cannot see a frame whose brightest region has no source.

    WHY THIS IS NOT A PIXEL RULE. Measured before it was written, on this
    deck's nine frames rendered both with the defect and without: the brightest
    region within 140 design px of each declared contact ran 25.7 to 72.5 L*
    above its local baseline BEFORE the fix and 18.9 to 75.0 after. There is no
    threshold in that, because the neighbourhood of a foot is full of
    legitimately bright things. The pixels cannot answer "what emits this";
    the BRUSH can, exactly and with no threshold, and render.py now records
    every additive radial ramp the frame paints.

    THE ONE QUESTION THIS ASKS. Not "is there a glow" -- the house paints
    honest additive radials constantly (window bloom, speckle, lamp haze) and
    this says nothing about any of them. It asks whether a painted light's own
    footprint covers a region THIS SLIDE DECLARED as a contact shadow or as the
    lit ground that shadow is measured against. Both are the slide contradicting
    its own declaration, which is the same standard that lets contact_reads FAIL:
      - on the SHADOW rect it is light painted where the slide declared dark,
        and there is no honest reading of that. FAIL.
      - on the GROUND rect the declared dL is being read off paint rather than
        off the picture's own ground, which is answering a measurement problem
        with paint. It can be deliberate, so it WARNs.

    Measured over the same eighteen frames: 7 of the 9 pre-fix frames fire (the
    remaining two paint no additive radial within reach of their declaration),
    and 0 of the 9 repaired frames do, on a deck whose slides still paint four
    additive ramps of their own.
    """
    out = []
    if con.get("error"):
        return out
    what = con.get("what", "") or "contact shadow"
    for key, level in (("shadow", "fail"), ("ground", "warn")):
        for r in (con.get(key) or []):
            for g in glows:
                if not _glow_covers(g, r):
                    continue
                bits = ("a %s radial ramp at (%s, %s), r %sx%s design px, peak "
                        "alpha %s, %s" % (g.get("op"), g.get("cx"), g.get("cy"),
                                          g.get("rx"), g.get("ry"),
                                          g.get("a_max"), g.get("col")))
                if level == "fail":
                    out.append(("fail",
                        "a painted light is sitting on the declared contact "
                        "shadow of '%s': %s covers the shadow rect this slide "
                        "declared. Light painted where the slide declared dark "
                        "is a glow with no source in the picture, and the dL "
                        "measurement can't see it because a bright pool beside "
                        "a dark hole passes a difference test. Draw the cast the "
                        "object actually throws and let the picture's own light "
                        "supply the ground" % (what, bits)))
                else:
                    out.append(("warn",
                        "the lit ground of '%s' is painted, not lit: %s covers "
                        "the ground rect the contact dL is measured against, so "
                        "that number is partly reading this ramp. Confirm the "
                        "shadow would still read against the frame's own ground"
                        % (what, bits)))
                break
            else:
                continue
            break
    return out


def contact_reads(img_arr, con, design_w, design_h):
    """MEASURE a declared contact shadow against the ground it claims to darken.

    Built 2026-08-05. Every other gate here judges legibility, collision or
    composition. Nothing asked whether a declared DEPTH CUE survived
    compositing, so the run that made the contact edge its whole declared
    attack shipped a shadow worth 1.2 L* on top of a near-black table, four
    pixel critics reported the object floating, and machine QA returned zero
    fails. A shadow is a subtraction; it needs something to subtract from.

    Unlike encoding_reads() this one DOES fail, and the reason it can is that
    the question is one-dimensional and the slide asked it itself. "Is this
    region darker than that region" needs no semantics, no shape reading and
    no taste. A FAIL here is the slide contradicting its own declaration.

    Returns (verdict, detail), verdict in "info" | "warn" | "fail".
    """
    if con.get("error"):
        return "fail", declaration_unparsed("data-contacts", con["error"])
    rs, rg = con.get("shadow") or [], con.get("ground") or []
    if not rs or not rg:
        return "warn", "declaration names no shadow/ground region"

    im = Image.fromarray(img_arr)
    s = FEED_W / float(design_w)
    feed = np.asarray(im.resize((FEED_W, max(1, int(round(design_h * s)))), Image.LANCZOS))

    def take(rects):
        out = []
        for r in rects:
            x, y, w, h = r
            x0, y0 = max(0, int(x * s)), max(0, int(y * s))
            x1 = min(feed.shape[1], int((x + w) * s))
            y1 = min(feed.shape[0], int((y + h) * s))
            if x1 > x0 and y1 > y0:
                out.append(feed[y0:y1, x0:x1].reshape(-1, 3))
        return np.concatenate(out) if out else np.zeros((0, 3))

    S, G = take(rs), take(rg)
    what = con.get("what", "") or "contact shadow"
    if len(S) < 12 or len(G) < 12:
        return "warn", ("'%s': region too small to measure at feed scale "
                        "(%d/%d px at %dw)" % (what, len(S), len(G), FEED_W))

    ls = float(np.median(_srgb_to_lab(S)[..., 0]))
    lg = float(np.median(_srgb_to_lab(G)[..., 0]))
    d = lg - ls
    bits = "'%s': shadow L* %.1f vs ground L* %.1f, dL %.1f at %dw" % (
        what, ls, lg, d, FEED_W)

    reach = _contact_reach(rs, rg)

    if d < CONTACT_FAIL_DL:
        extra = _contact_aim(feed, s, rs, lg, d)
        if lg < 12.0:
            # The exact shape of the No.26 defect, named so the fix is obvious.
            # It outranks the aim diagnosis: on a near-black ground there is
            # nothing to subtract wherever the band is pointed.
            extra = (" -- the ground is already near black (L* %.1f), so there "
                     "is nothing left to subtract; light the ground first "
                     "(a warm pool under the object), then cast the shadow"
                     % lg)
        return "fail", bits + (" -- below the %.1f L* floor, the object floats"
                               % CONTACT_FAIL_DL) + extra + reach
    if d < CONTACT_WARN_DL:
        return "warn", bits + (" -- under the %.1f L* comfort band; it reads, "
                               "barely" % CONTACT_WARN_DL) + \
            _contact_aim(feed, s, rs, lg, d) + reach
    if reach:
        return "warn", bits + reach
    return "info", bits


# DOM PAINTS OVER CANVAS (2026-08-25). The thresholds that decide a burial.
# Only MOTIF_FLAT_DE is an absolute ink level, and it is a floor on EXISTENCE:
# below it the region is one flat colour and there is nothing in it at all. The
# rest are ratios between two measurements of the same slide (what the canvas
# holds at the declared rect, and what the composited PNG holds at the same
# rect), so a faint motif on a faint ground is judged on whether it SURVIVED
# and never on how loud it is.
MOTIF_FLAT_DE = 1.5        # _ink_spread below this: the region carries no mark
MOTIF_SURVIVE_FRAC = 0.25  # of its own canvas ink a motif must keep on the page
MOTIF_WARN_FRAC = 0.55     # ... and below this it is being smothered
MOTIF_BURIED_FRAC = 0.15   # visible share of the rect under opaque DOM: a FAIL
MOTIF_COVER_WARN = 0.50


def _ink_spread(rgb):
    """How much ink a region carries: the mean CIE76 dE of its top 1 percent of
    pixels from the region's own median colour.

    A flat plate, a solid void fill and an empty sheet all score ~0 whatever
    their colour; any drawn mark scores well above it. In dE, which is the unit
    every other pixel threshold in this file is stated in.

    THE TOP SLICE, NOT A PERCENTILE, and the reason is calibration. p95 was
    tried first and it reads a real motif as absent: run No.40's own 0016 rule
    is a 1.5px line declared inside a 920x20 band, so under 3 percent of that
    rect is ink and p95 lands on bare plate (2.9 dE) while p99 lands on the
    rule (58.7). A motif is by definition a small bright thing in a rect the
    author drew around it. Averaging the top slice rather than taking the max
    keeps one stray antialiased pixel from certifying a buried motif as
    present; the floor of 4 pixels keeps it meaningful on a coarse grid.
    """
    a = np.asarray(rgb, dtype=np.float64).reshape(-1, 3)
    if a.shape[0] < 4:
        return 0.0
    lab = _srgb_to_lab(a)
    med = np.median(lab, axis=0)
    d = np.sqrt(((lab - med) ** 2).sum(-1))
    k = max(4, d.shape[0] // 100)
    return float(np.mean(np.sort(d)[-k:]))


def motif_survives(img_arr, mo, design_w, design_h):
    """DID THE DECLARED ARTWORK REACH THE SLIDE.

    Built 2026-08-25 after run No.40 lost three declared motifs on three
    slides through green gates: the continuity cell drawn and then covered by
    a `.lane` plate on slide 07, drawn and covered by a `.guard` plate on
    slide 03, and painted out by the channel's own void fill on slide 06. The
    code was right and the picture was empty every time, and twice a repair
    note recorded the element as visible when nothing was on the slide.

    qa.py had a text-under-a-plate check and a label-crossed-by-art check, and
    both look at TEXT. Nothing asked whether declared ART survived compositing,
    which is the same hole the 2026-08-05 contact-shadow gate closed for depth
    cues, in the same shape: the slide states the claim, the machine measures
    it, and a FAIL is the slide contradicting itself.

    Two independent instruments, because one misses half the defect:
      INK. render.py reads the motif's rect back out of the canvas it was drawn
        on; this samples the same rect out of the composited PNG. A rect that
        is FLAT in the render has no motif in it, whatever the canvas holds,
        and that one condition is the verdict. The canvas side then says which
        repair to make, and carries the smothering ratio.
      COVER, a census of what stands on the rect, from elementsFromPoint. It
        catches the burial the ink test cannot: a plate with texture over it
        keeps the region's spread up while showing none of the motif.

    TWO LIMITS, both measured rather than assumed, both written into SKILL.md:
      * A motif painted out by a later CANVAS operation is caught only when
        what replaces it is flat. Run No.40's slide 06 filled the void and then
        drew the channel's own gradient and lit lip into the same region, so
        the rect measures 62.9 dE with the motif and 62.9 dE without it. The
        instrument that would close it (a snapshot taken at draw time) is
        parked in FIELD_NOTES with its unblocking condition.
      * The cover census reads an element's background COLOUR, like the
        encoding probe it borrows from. A plate whose fill is only a
        background-image over a transparent colour is not counted as blocking.

    Returns (verdict, detail), verdict in "info" | "warn" | "fail".
    """
    if mo.get("error"):
        return "fail", declaration_unparsed("window.__akMotifs", mo["error"])
    what, rect = mo.get("what"), mo.get("rect")
    if not what or not rect or len(rect) != 4:
        return "warn", "declaration names no {what, rect}"

    x, y, w, h = [float(v) for v in rect]
    if w < 3 or h < 3 or x + w <= 0 or y + h <= 0 or x >= design_w or y >= design_h:
        return "warn", "'%s': rect %s is off the canvas or too small to measure" % (
            what, [int(v) for v in rect])

    s = img_arr.shape[1] / float(design_w)
    x0, y0 = max(0, int(round(x * s))), max(0, int(round(y * s)))
    x1 = min(img_arr.shape[1], int(round((x + w) * s)))
    y1 = min(img_arr.shape[0], int(round((y + h) * s)))
    if x1 - x0 < 2 or y1 - y0 < 2:
        return "warn", "'%s': rect is smaller than 2px in the render" % what

    gw = int(mo.get("gw") or 0)
    gh = int(mo.get("gh") or 0)
    # The page side is read at FULL resolution, decimated by an integer stride
    # when the rect is large. Never through a smoothing resize: an area filter
    # costs a thin mark 20 to 40 percent of its spread, and since the canvas
    # readback does not pay the same tax, that alone would put a perfectly
    # visible motif near the survival floor. Striding keeps the page side the
    # OPTIMISTIC one, so the ratio can under-report a burial and can never
    # invent one.
    crop = img_arr[y0:y1, x0:x1]
    step = max(1, int(np.ceil(np.sqrt((crop.shape[0] * crop.shape[1]) / 120000.0))))
    page_de = _ink_spread(crop[::step, ::step])

    vf = mo.get("visible_frac")
    blk = mo.get("blocker")
    cover = ""
    if vf is not None:
        cover = ", %d%% of its rect is clear of opaque DOM" % round(vf * 100)
        if blk:
            cover += " (%s stands on the rest)" % blk

    # COVER first: this is the instrument that survives a textured plate.
    if vf is not None and vf <= MOTIF_BURIED_FRAC:
        return "fail", (
            "'%s' is buried: only %d%% of the rect it declares is clear of "
            "opaque DOM%s. The art is drawn and the reader never sees it. Move "
            "the motif out from under the plate, or move the plate, or draw "
            "the motif in the DOM layer above it"
            % (what, round(vf * 100), (" (%s)" % blk) if blk else ""))

    grid = mo.get("grid")
    canv_de = None
    if grid and gw >= 3 and gh >= 3:
        canv_de = _ink_spread(np.asarray(grid, dtype=np.float64).reshape(gh, gw, 3))
    canv_bits = ("canvas %.1f dE, " % canv_de) if canv_de is not None else ""
    bits = "'%s': %spage %.1f dE%s" % (what, canv_bits, page_de, cover)

    # THE PAGE IS THE VERDICT. Whatever the canvas holds, a rect that is one
    # flat colour in the render has no motif in it, and that single condition
    # is what caught all three of run No.40's losses. The canvas readback only
    # says WHICH repair to make.
    if page_de < MOTIF_FLAT_DE:
        if canv_de is not None and canv_de >= MOTIF_FLAT_DE:
            return "fail", (
                bits + " -- the canvas holds the motif and the render does not, "
                "so something is painted on top of it. Move the motif out from "
                "under the plate, move the plate, or draw the motif above it")
        return "fail", (
            bits + " -- the rect is one flat colour in BOTH the canvas and the "
            "render (floor %.1f dE), so the motif was painted out by a later "
            "drawing operation (a void fill, a clearRect, a full-bleed "
            "gradient) or was never drawn there at all. Draw it AFTER whatever "
            "fills that region, and check the rect you declared" % MOTIF_FLAT_DE)

    # THE RATIO, second, for the motif that is being smothered rather than
    # buried. The page side is measured at full resolution and the canvas side
    # on a coarse grid, so this ratio runs OPTIMISTIC by construction: it can
    # miss a partial burial and it cannot invent one.
    if canv_de is not None and canv_de >= MOTIF_FLAT_DE:
        keep = page_de / canv_de
        if page_de < canv_de * MOTIF_SURVIVE_FRAC:
            return "fail", (
                bits + " -- %d%% of the ink the canvas holds survives to the "
                "render, under the %d%% floor. The slide drew it and the "
                "composite hid it"
                % (round(keep * 100), round(MOTIF_SURVIVE_FRAC * 100)))
        if page_de < canv_de * MOTIF_WARN_FRAC:
            return "warn", (bits + " -- %d%% of its canvas ink survives; it is "
                            "being smothered" % round(keep * 100))
    if vf is not None and vf < MOTIF_COVER_WARN:
        return "warn", bits + " -- most of its rect is under opaque DOM"
    return "info", bits


# A DECLARED MARK THAT NEVER PAINTED (2026-08-31). Thresholds for the probe
# below. MARK_LOST_FRAC is not an absolute ink level: it is a share of THIS
# assertion's OWN cohort median, so a cohort of faint hairlines is judged
# against faint hairlines and a cohort of ivory leaves against ivory leaves.
# MARK_COHORT_FLAT is the one absolute, and it is a floor on being able to
# measure at all, borrowed from MOTIF_FLAT_DE.
#
# 0.30 IS FITTED, NOT GUESSED, and there is deliberately no second, softer
# band above it. Measured over run No.46's three real cohorts (74 marks, every
# one of them verified present by a human who counted them in the render), the
# ratio of a mark's ink to its cohort median runs: median 1.00, p10 0.96 to
# 0.99, worst single mark 0.56. The defect reconstruction that motivated the
# check puts its two erased leaves at 0.078 and 0.074. A "being smothered"
# warn band at 0.55 was written first and then removed: the worst known-good
# mark lands on it, and nothing in the corpus says a ratio between 0.3 and 0.6
# means anything at all. This check asks exactly one question -- did the mark
# paint -- and the gap between 0.56 and 0.30 is the margin it has to be wrong.
MARK_LOST_FRAC = 0.30      # of the cohort median: nothing is there
MARK_COHORT_MIN = 5        # fewer probes than this and there is no cohort
MARK_COHORT_FLAT = MOTIF_FLAT_DE
MARK_R_MIN, MARK_R_MAX = 4.0, 14.0   # probe half-width, design px
# render.py's export cap for assertion mark centres, `const MARK_PROBE_MAX = 240`.
# It is the number this file's docstrings have always quoted and the number
# marks_disperse() prints when a census is strided, and it was never DEFINED
# here, so any deck declaring `dispersed: true` over more than 240 marks
# crashed qa.py with a NameError instead of getting its warning. Found on
# 2026-09-15 by run No.60, whose slide 06 declares 1,347. Keep in sync with
# render.py; if that cap moves, this moves.
MARK_PROBE_MAX = 240
MARK_EDGE_KEEP = 0.6       # of the probe box must be on-frame to be measured


def _mark_probe_r(pts):
    """Probe half-width for one cohort: half the median nearest-neighbour
    distance, clamped. A census packed at 2.5px per mark gets a small box and a
    row of leaves 54px apart gets a large one, so the probe is always about the
    size of the thing it is looking for."""
    n = len(pts)
    if n < 2:
        return MARK_R_MAX
    a = np.asarray(pts, dtype=np.float64)
    # O(n^2) on at most MARK_PROBE_MAX (240) points: 57,600 distances.
    d = np.sqrt(((a[:, None, :] - a[None, :, :]) ** 2).sum(-1))
    np.fill_diagonal(d, np.inf)
    nn = float(np.median(d.min(axis=1)))
    return float(min(MARK_R_MAX, max(MARK_R_MIN, nn * 0.5)))


def marks_reach_frame(img_arr, a, design_w, design_h):
    """DID THE MARKS THE SLIDE COUNTED ACTUALLY PAINT.

    Built 2026-08-31 after run No.46's slide 03, whose printed claim is that
    the FCC asked EIGHT consecutive questions about AI, declared eight proud
    leaves, drew eight, and shipped SIX. The type reserve is applied as an
    evenodd clip, so the two leftmost leaves were erased at draw time. The
    2026-08-25 count contract reported 8 of 8 for the whole run, because it
    counts CENTRES INSIDE THE FRAME and a clip removes ink without moving a
    coordinate. Every gate was green; a human found it by cropping the render.

    So this is the pixel half of that contract, in the same shape as
    motif_survives(): the slide states the claim, the frame is measured, and a
    FAIL is the slide contradicting itself. What is new is that a count
    assertion supplies its own control group -- every mark in one assertion is
    by construction the same kind of mark -- so the verdict is a RATIO against
    the cohort's own median ink and needs no absolute threshold and no idea of
    what the mark depicts. A faint census of hairlines and a row of ivory
    leaves are each judged against themselves.

    Measured on run No.46's own three cohorts (74 marks) the present marks all
    read 77 to 84 dE against a smooth ground at 5 to 6 dE, and the defect
    reconstruction puts the two clipped leaves at 6.2 and 5.8 against a cohort
    median of 78.8, a ratio of 0.08 against a 0.30 line.

    THREE LIMITS, all of them false NEGATIVES, which is the safe direction:
      * It asks whether ANYTHING is at the centre, not whether the mark is.
        A glyph or a plate edge landing on a lost mark's centre hides the loss.
      * It resolves at the mark pitch. Where marks are packed tighter than the
        probe box, a neighbour's ink fills the box, so only a RUN of lost marks
        moves the measurement.
      * A cohort whose median is itself flat is reported as unmeasurable
        (a WARN), never as 100 percent lost: nothing distinguishes "every mark
        was erased" from "these marks are drawn in the DOM, not on canvas".
    A census larger than render.py's export cap is strided, which inflates the
    apparent pitch and so the probe box; MARK_R_MAX bounds that, and a box that
    is too large only ever makes the check more forgiving.

    Returns (verdict, detail) with verdict in "info" | "warn" | "fail", or
    None when the assertion declares no probeable centres.
    """
    pts = a.get("points_xy")
    if not pts:
        return None
    what = a.get("what") or "an unnamed count"
    stride = int(a.get("points_xy_stride") or 1)

    sx = img_arr.shape[1] / float(design_w)
    sy = img_arr.shape[0] / float(design_h)
    R = _mark_probe_r(pts)
    box_area = (2.0 * R * sx) * (2.0 * R * sy)
    vals = []
    for px, py in pts:
        x0, y0 = int(round((px - R) * sx)), int(round((py - R) * sy))
        x1, y1 = int(round((px + R) * sx)), int(round((py + R) * sy))
        cx0, cy0 = max(0, x0), max(0, y0)
        cx1 = min(img_arr.shape[1], x1)
        cy1 = min(img_arr.shape[0], y1)
        if (cx1 - cx0) < 3 or (cy1 - cy0) < 3 or \
                (cx1 - cx0) * (cy1 - cy0) < box_area * MARK_EDGE_KEEP:
            continue              # a centre at the very edge: box is half off
        vals.append((px, py, _ink_spread(img_arr[cy0:cy1, cx0:cx1])))

    sampled = ", sampled every %d marks" % stride if stride > 1 else ""
    if len(vals) < MARK_COHORT_MIN:
        return None               # no cohort, no baseline; say nothing at all

    med = float(np.median([v for _, _, v in vals]))
    head = "'%s': %d mark centres probed at r=%.0fpx%s, cohort median %.1f dE" % (
        what, len(vals), R, sampled, med)
    if med < MARK_COHORT_FLAT:
        return "warn", (
            head + " -- the whole cohort is under the %.1f dE existence floor, "
            "so the probe cannot establish a baseline and says nothing about "
            "these marks. If they are drawn in the DOM rather than on the "
            "canvas that is expected; if they are canvas art, none of them "
            "painted." % MARK_COHORT_FLAT)

    lost = [(x, y, v) for x, y, v in vals if v < med * MARK_LOST_FRAC]
    if lost:
        where = ", ".join("(%g,%g) %.1f dE" % r for r in lost[:6]) + \
            (" and %d more" % (len(lost) - 6) if len(lost) > 6 else "")
        return "fail", (
            head + " -- %d of them carry no mark at all, under %d%% of the "
            "cohort (%s). The slide says it drew %s and the composited frame "
            "shows %d. Something erased them after they were declared: a "
            "type-reserve clip, a plate drawn over them, or a later fill over "
            "that region. Check the reserve boxes and the drawing order, then "
            "re-render and count them in the picture."
            % (len(lost), round(MARK_LOST_FRAC * 100), where, what,
               len(vals) - len(lost)))
    return "info", head + ", all present (weakest %.1f dE)" % min(
        v for _, _, v in vals)


# A SCATTER THAT IS SECRETLY A SHAPE (2026-09-04). Thresholds for the measure
# below, all three fitted rather than guessed, on 4,000 simulated scatters per
# count over four field aspect ratios plus the two real cohorts run No.50
# shipped.
#
# DISPERSE_LINK is a multiple of the cohort's OWN median nearest-neighbour
# distance, so there is no design-px constant here and a 62px grid and a 6px
# stipple are judged the same way. It has to sit above 1.0 (a lattice's own
# pitch, plus jitter and rounding) and below sqrt(2) (its diagonal, which is
# not a shared edge). Anywhere in 1.05 to 1.35 gives the identical answer on a
# lattice; 1.25 is the middle of that plateau.
#
# DISPERSE_MASS is the share of the marks allowed to sit in ONE touching mass.
# Under a random scatter of n marks the largest mass runs: n=12 median 0.33,
# p99 0.75; n=20 median 0.20, p99 0.55; n=31 median 0.16, p99 0.39; n=50
# median 0.12, p99 0.28. Run No.50's shipped set, built under a connectivity
# cap, measures 0.06. The defect measures 1.00. The line is 0.75, which is
# beyond the 99th percentile of chance at every count this speaks about and
# leaves the known defect a factor of 1.3 clear of it.
#
# DISPERSE_MIN_N is where chance stops being able to look like a shape: at
# n under 12 a random scatter reaches a single chain often enough (1 in 100 at
# 12, 1 in 20 at 8, 1 in 6 at 6) that a fail would be a coin toss.
DISPERSE_LINK = 1.25       # of the cohort's median nearest-neighbour distance
DISPERSE_MASS = 0.75       # of the marks in one touching mass: a shape
DISPERSE_MIN_N = 12        # fewer marks than this and chance is indistinguishable


def _largest_mass(pts, link):
    """(size of the largest touching mass, the link distance used).

    Two marks touch when they are within `link` x the cohort's own median
    nearest-neighbour distance. Union-find over at most MARK_PROBE_MAX points.
    """
    a = np.asarray(pts, dtype=np.float64)
    n = len(a)
    d = np.sqrt(((a[:, None, :] - a[None, :, :]) ** 2).sum(-1))
    np.fill_diagonal(d, np.inf)
    t = float(np.median(d.min(axis=1))) * link
    par = list(range(n))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i in range(n):
        for j in np.nonzero(d[i] <= t)[0]:
            ri, rj = find(i), find(int(j))
            if ri != rj:
                par[ri] = rj
    sizes = {}
    for i in range(n):
        r = find(i)
        sizes[r] = sizes.get(r, 0) + 1
    return max(sizes.values()), t


def marks_disperse(a):
    """DID THE MARKS THAT CLAIM AN EXTENT DRAW A SHAPE INSTEAD.

    Built 2026-09-04 after run No.50's slide 08. The deck's honesty
    architecture rests on 31 of 72 grid cells reading as EXTENT and never as a
    traceable parcel: the label seventy pixels under them reads EXTENT ONLY. NO
    BOUNDARY IS DRAWN, because where those acres sit has not been published.
    The build shuffled the 72 cells and took the first 31, which put them edge
    to edge in one township, and the frame drew a parcel with holes in it. The
    2026-08-25 count contract reported 31 of 31 and the 2026-08-31 pixel probe
    reported every one of them painted, and both were right: the assertion was
    about HOW MANY and the defect was about WHERE. Five pixel critics scored
    the slide 2.5 and the run rebuilt it.

    Counting cannot see this and neither can any threshold on ink, so the slide
    states the claim instead -- `dispersed: true` beside `points` -- and this
    measures the one thing that claim forbids: a single touching mass of marks
    large enough to read as a drawn form. The measure is scale free (every
    distance is a multiple of the cohort's own median nearest-neighbour
    distance) and it needs no idea of what the marks depict.

    OPT-IN, and it must stay that way. A rank, a tally row, a bar and a
    timeline are all legitimately one contiguous run of marks; only a slide
    whose ARGUMENT is extent-without-location declares the flag.

    THREE LIMITS, and all three are false NEGATIVES:
      * It measures the DECLARED centres, not the ink. Marks erased after they
        were declared are marks_reach_frame's question, not this one.
      * It sees one mass, not two. A set that reads as two solid blocks passes
        at 0.5 each, and nothing in the corpus says where between 0.5 and 0.75
        a second mass starts mattering.
      * A census bigger than render.py's export cap is strided, and a strided
        sample of a scatter is not the scatter. Those are reported as
        unmeasurable rather than judged.

    Returns (verdict, detail) with verdict in "info" | "warn" | "fail", or None
    when the assertion never claimed dispersion.
    """
    if not a.get("dispersed"):
        return None
    what = a.get("what") or "an unnamed count"
    pts = a.get("points_xy")
    if not pts:
        return "warn", (
            "'%s' declares `dispersed: true` and no `points`, so nothing was "
            "measured. Dispersion is measured on the mark centres the drawing "
            "loop used; pass them as `points` or drop the flag, because a "
            "declaration that cannot run is worse than none." % what)
    stride = int(a.get("points_xy_stride") or 1)
    if stride > 1:
        return "warn", (
            "'%s' declares `dispersed: true` over %d marks, more than the %d "
            "the frame exports, so the centres are sampled every %d and a "
            "sample of a scatter is not the scatter. Not measured."
            % (what, a.get("points_n") or len(pts), MARK_PROBE_MAX, stride))
    if len(pts) < DISPERSE_MIN_N:
        return "warn", (
            "'%s' declares `dispersed: true` over %d marks; under %d, a random "
            "scatter forms one chain often enough that this measure would be a "
            "coin toss, so it was not measured. Say what you mean about these "
            "marks in the dossier instead."
            % (what, len(pts), DISPERSE_MIN_N))

    n = len(pts)
    mass, link = _largest_mass(pts, DISPERSE_LINK)
    frac = mass / float(n)
    head = ("'%s': %d declared marks, largest touching mass %d of them (%.0f%%) "
            "at a %.0fpx link" % (what, n, mass, frac * 100, link))
    if frac >= DISPERSE_MASS:
        return "fail", (
            head + " -- these marks are not a scatter, they are one connected "
            "form, and a reader traces its outline. The slide declared "
            "`dispersed: true`, which is the claim that their POSITIONS carry "
            "no information beyond extent; a mass this size draws a shape the "
            "data does not support. Do not shuffle and take the first N: build "
            "the set by offering positions in seeded random order and accepting "
            "one only while every touching run stays under a cap (above about "
            "40 percent density, rejection sampling will not find a dispersed "
            "set for you). The line is %.0f%%."
            % (DISPERSE_MASS * 100))
    return "info", head + " (a shape starts at %.0f%%)" % (DISPERSE_MASS * 100)


# THE AXIS CENSUS (2026-08-16). Geometry tolerances, in design px. None of
# these is an ink threshold: the census calibrates its ink level on the marks
# the SLIDE declares, so there is no constant here to tune down or up.
CENSUS_PEAK_R = 4      # search radius around a declared mark for its own ink
CENSUS_JOIN_PX = 6     # runs closer than this are one mark, not two
CENSUS_MIN_W = 2       # a run narrower than this is an anti-aliased edge
CENSUS_MATCH_PX = 12   # a run this close to a declared mark IS that mark
CENSUS_TEXTURE_N = 10  # runs beyond 3x declared + this: the band is texture


# NAME THE MARK, AND NAME WHERE ITS INK ACTUALLY IS (2026-09-06, run No.52).
# Slide 07 declared three marks on a scale whose endpoint had been corrected
# from x 1000 to x 960 while the canvas variable that DRAWS the axis stayed at
# 1000. Two of the three declared marks therefore had no ink under them at all
# and the third, the shared origin, drew perfectly. The census caught it and
# said "the weakest declared mark is no stronger than the band's own texture",
# which is a true sentence describing a DRAWING WEIGHT problem, and the run
# spent a round on stroke weights before anyone found the constant.
#
# One strong mark and two at the noise floor is a different diagnosis from
# three uniformly faint marks, and the census already has the numbers to tell
# them apart: it computes declared_ink per mark and then throws all but the
# minimum away. The empirical result behind saying it this way rather than just
# reporting the location: in the TextWorld repair study, feedback carrying
# location plus observed value alone performed close to a raw validator error,
# and it was the ADMISSIBLE ALTERNATIVE -- here, the nearest position that does
# carry mark-strength ink -- that moved repair success 36 to 40 points.
# https://arxiv.org/html/2607.14167v1
CENSUS_ALT_MAX = 200       # design px to search for where the mark did draw


def _census_nearest_ink(prof, origin, p, level, radius=CENSUS_ALT_MAX):
    """Nearest position to design-px `p` where the band's profile reaches
    `level`, searching outward. Returns (position, ink) or (None, None).

    This is the admissible alternative: not "your mark is weak" but "there is
    a mark-strength run of ink at 1000, 40 px from the 960 you declared".
    """
    i = int(round(p - origin))
    for r in range(1, int(radius) + 1):
        for j in (i - r, i + r):
            if 0 <= j < len(prof) and prof[j] >= level:
                return origin + j, float(prof[j])
    return None, None


# A 4-NUMBER `band` IS A SILENT MIS-DECLARATION (2026-09-10, run No.55).
# `band` is the strip ACROSS the axis and takes TWO numbers. Written as an
# [x, y, w, h] rect it still parsed: render.py kept the first two and this file
# asked for two. Both slides in No.55 that declared a scale did it (slide 04
# declared [130,790,860,130] so the census read y130-790 while the ticks drew at
# y859; slide 08 declared [170,640,740,72] and read y170-640 while the rule drew
# at y676), every mark came back at ink 0.0 to 0.6, and both rounds of repair
# went to stroke weights. Nothing was wrong with the drawing either time.
#
# It is a FAIL, not a warn, for the reason an unparseable declaration is: the
# census RAN, printed values about this deck, and every one of them was about a
# strip of the frame the scale does not own. The message carries the admissible
# alternative -- the [y0,y1] an [x,y,w,h] rect was probably meant to say -- for
# the same measured reason the census's other messages do.
def _band_arity(what, axis, bd):
    nums = [v for v in bd if isinstance(v, (int, float))]
    guess = ""
    if len(bd) == 4 and len(nums) == 4:
        # the strip across an x axis is a y strip, and vice versa
        i = 1 if axis == "x" else 0
        j = 3 if axis == "x" else 2
        guess = ('. Read as an [x,y,w,h] rect those four numbers put the strip '
                 'across this %s axis at "band":[%g,%g], which is very likely '
                 "what was meant"
                 % (axis, bd[i], bd[i] + bd[j]))
    return ("'%s': \"band\" declares %d numbers and it takes exactly 2. It is "
            "not the artwork's rect: it is [%s0,%s1], the strip the scale owns "
            "ACROSS its own axis, the one the pixel census samples. The engine "
            "read the first two, %s, and censused that strip, so every number "
            "this axis reported was measured somewhere the scale does not "
            "live%s."
            % (what, len(bd), "y" if axis == "x" else "x",
               "y" if axis == "x" else "x",
               ", ".join("%g" % v for v in bd[:2]) if len(nums) >= 2
               else "what it could", guess))


# WHEN NO DECLARED MARK CARRIES INK, SUSPECT THE BAND BEFORE THE DRAWING
# (2026-09-10, run No.55). "Every mark reads 0.0" is the fingerprint of a band
# aimed off the marks, and it is indistinguishable, in words, from art drawn too
# faint to see. So when EVERY declared mark is dead the census stops describing
# the strip it was given and goes looking, across the axis, for the strip where
# those same marks do carry ink. Same shape as the contact check's aim hunt
# (_contact_aim, 2026-08-29), same rule: it runs only after a verdict is already
# decided, it appends a sentence, and it can neither pass nor fail a slide.
CENSUS_HUNT_MULT = 4.0     # search this many band heights either side
CENSUS_HUNT_MIN = 120.0    # design px, floor on that window
CENSUS_HUNT_MAX = 460.0    # ... and ceiling, so it stays a local question
CENSUS_HUNT_SHARE = 0.6    # a row must carry this share of the declared marks


def _census_band_hunt(img_arr, design_w, marks, axis, lo, hi, band):
    """The strip across the axis where the declared marks DO have ink, or "".

    Pure measurement on the render: for each declared mark, the profile of ink
    down the perpendicular axis in a bounded window around the declared band;
    then the longest run of rows where at least CENSUS_HUNT_SHARE of the marks
    are simultaneously at their own strongest. Reports only a run that does not
    overlap the band the slide declared, because when it does overlap there is
    nothing to say: the band is aimed right and the marks are simply faint.
    """
    bh = max(1.0, band[1] - band[0])
    win = min(CENSUS_HUNT_MAX, max(CENSUS_HUNT_MIN, CENSUS_HUNT_MULT * bh))
    ns = img_arr.shape[1] / float(design_w)
    p0 = max(0.0, band[0] - win)
    p1 = band[1] + win
    if axis == "x":
        r0, r1 = int(p0 * ns), int(p1 * ns)
        c0, c1 = int(lo * ns), int(hi * ns)
    else:
        r0, r1 = int(lo * ns), int(hi * ns)
        c0, c1 = int(p0 * ns), int(p1 * ns)
    r0, c0 = max(0, r0), max(0, c0)
    r1, c1 = min(img_arr.shape[0], r1), min(img_arr.shape[1], c1)
    if r1 - r0 < 8 or c1 - c0 < 8:
        return ""
    win_lab = _srgb_to_lab(img_arr[r0:r1, c0:c1])[..., 0]
    if axis == "y":
        win_lab = win_lab.T                     # rows: across the axis
    # deviation from each row's own ground, so a graded field does not read as ink
    dev = np.abs(win_lab - np.median(win_lab, axis=1, keepdims=True))
    origin_perp = (r0 if axis == "x" else c0) / ns
    # CLAMPED, for the reason spelled out at axis_census's `origin` (2026-09-21):
    # this window is cut to the frame too, so an axis declared off the frame put
    # every mark in the wrong column of `dev` and the hunt named a strip that
    # was not where the marks are.
    origin_axis = (r0 if axis == "y" else c0) / ns

    hits = np.zeros(dev.shape[0], dtype=int)
    for p in marks:
        i = int(round((p - origin_axis) * ns))
        a, b = max(0, i - int(round(2 * ns))), min(dev.shape[1], i + int(round(2 * ns)) + 1)
        if b - a < 1:
            continue
        col = dev[:, a:b].max(axis=1)
        top = float(col.max())
        if top < 1.0:                           # this mark drew nowhere near here
            continue
        hits += (col >= 0.5 * top)
    need = max(2, int(round(CENSUS_HUNT_SHARE * len(marks))))
    best, cur = None, None
    for i in range(len(hits) + 1):
        on = i < len(hits) and hits[i] >= need
        if on and cur is None:
            cur = i
        elif not on and cur is not None:
            if best is None or (i - cur) > (best[1] - best[0]):
                best = (cur, i)
            cur = None
    if best is None:
        return ""
    y0 = origin_perp + best[0] / ns
    y1 = origin_perp + best[1] / ns
    if y1 > band[0] and y0 < band[1]:
        return ""                               # already inside the declared band
    off = band[0] - y1 if y1 <= band[0] else y0 - band[1]
    return (" CHECK THE BAND BEFORE THE DRAWING: at least %d of the %d declared "
            "marks carry their own strongest ink across %s %d-%d, which is %d px "
            "%s the band this slide declares (%g-%g). A band that misses the "
            "marks reports every one of them as dead, which looks exactly like a "
            "drawing-weight problem and is not one. Move the band onto the marks. "
            "(If \"band\" was written as an [x,y,w,h] rect, that is the whole "
            "defect: it takes two numbers, the strip across the axis.)"
            % (need, len(marks), "y" if axis == "x" else "x", round(y0),
               round(y1), round(off),
               "before" if y1 <= band[0] else "past", band[0], band[1]))


def _census_ink_table(marks, declared_ink, unit, sc):
    return ", ".join("%g (%s): ink %.1f" % (p, _census_fmt(_census_value(sc, p),
                                                           unit), v)
                     for p, v in zip(marks, declared_ink))


def _census_value(sc, p):
    (p0, v0), (p1, v1) = sc["from"], sc["to"]
    if p1 == p0:
        return None
    return v0 + (p - p0) * (v1 - v0) / float(p1 - p0)


def _census_fmt(v, unit):
    if v is None:
        return "an unreadable value"
    s = ("{:,.2f}".format(v) if abs(v) < 100 and v != int(v)
         else "{:,.0f}".format(v))
    return (s + " " + unit).strip()


def axis_census(img_arr, sc, design_w, design_h):
    """A MARK ON A MEASURED AXIS IS A QUANTITY, WHATEVER IT WAS DRAWN FOR.

    Run No.35 shipped the same defect twice in one deck and every machine gate
    passed both. Slide 07 set three gold place ticks under a rail whose x axis
    means DOLLARS, so three REGIONS were printed at three dollar positions and
    invited a dollar reading of them. Slide 02 set thirteen division ticks on a
    money rail, implying twelve equal months across a budget period that is ten
    months long. Two pixel critics found them by reading the pictures. Nothing
    mechanical could, because nothing in the run had ever written down that the
    axis was quantitative or what was sitting on it.

    So a slide with a measured axis declares it (see render.py's data-scale
    block) and enumerates the marks in its band. This checks three things:

      1. ARITHMETIC. A declared mark outside its own span is a FAIL. A mark
         with an empty `means` is a FAIL, and that is the whole point of the
         contract: on a measured axis there is no such thing as a decorative
         tick, so an author who cannot say what a mark means has found the
         defect. The value each mark reads as is PRINTED, which is the second
         forcing function -- "this tick reads as 118,000,000 dollars" is hard
         to leave in once you have seen it.

      2. THE PIXEL CENSUS. The band is sampled off the render, and any run of
         ink in it that is not within CENSUS_MATCH_PX of a declared mark is
         reported with the value its position reads as. This is what catches
         the mark nobody thought to declare, which is the actual defect both
         times.

      3. Nothing else. It does not judge whether a mark is well drawn, whether
         the scale is a good idea, or whether the axis is linear (it assumes
         linear between `from` and `to`, and a log axis must not declare one).

    THE CENSUS CALIBRATES ON THE SLIDE'S OWN INK, not on a constant, and it is
    built to UNDER-report. Two decisions, both measured against this run's real
    slide 04 (a rail with five $50M ticks hanging into a stippled plain, which
    is exactly the textured band a naive census drowns in):

      the profile is the MEDIAN down the band, not the mean. A tick crosses the
      whole band and holds its median; a stipple field is mostly empty in any
      one column and does not. Mean flagged 7 texture clusters on that slide,
      median 4.
      the threshold is the WEAKEST DECLARED MARK'S OWN INK, not a fraction of
      it. Half of it flagged 4 clusters; the full value flags 1, the notch at
      the rail's left end, which is a real mark on that axis and should be
      declared. The reconstruction of the run No.35 defect (three undeclared
      place ticks on a dollar rail) fails at every setting tried.

    So the rule is "ink in the band at least as strong as a mark you already
    admitted to, somewhere you did not declare". A mark fainter than your own
    weakest is not found. That is the right direction for a hard fail: it can
    miss, it should not invent. There is no constant here for a later run to
    quietly lower, and the stated limit is that a scale declaring NO marks
    cannot be calibrated and gets an info line instead of a census. Declaring
    one mark is what buys the check, which is the right incentive.

    Returns (verdict, detail), verdict in "info" | "warn" | "fail".
    """
    if sc.get("error"):
        return "fail", declaration_unparsed("data-scale", sc["error"])
    what = sc.get("what") or "a measured axis"
    axis = (sc.get("axis") or "x").lower()[:1]
    unit = sc.get("unit") or ""
    frm, to, band = sc.get("from"), sc.get("to"), sc.get("band")
    bd = sc.get("band_declared")
    if isinstance(bd, list) and len(bd) != 2:
        return "fail", _band_arity(what, axis, bd)
    ok = (axis in ("x", "y") and isinstance(frm, list) and isinstance(to, list)
          and len(frm) == 2 and len(to) == 2 and isinstance(band, list)
          and len(band) == 2)
    if ok:
        try:
            frm = [float(frm[0]), float(frm[1])]
            to = [float(to[0]), float(to[1])]
            band = [float(band[0]), float(band[1])]
        except (TypeError, ValueError):
            ok = False
    if not ok or abs(to[0] - frm[0]) < 40 or band[1] - band[0] < 4:
        return "warn", ("'%s': the scale declaration is unusable. It needs "
                        '"axis":"x" or "y", "from":[px,value], "to":[px,value] '
                        'at least 40px apart, and "band":[px,px], the strip '
                        "the scale owns across the axis" % what)
    sc = dict(sc, **{"from": frm, "to": to, "band": band})

    lo, hi = min(frm[0], to[0]), max(frm[0], to[0])
    marks, bad, nameless = [], [], []
    for m in sc.get("marks") or []:
        at = m.get("at")
        if not isinstance(at, (int, float)):
            return "warn", ("'%s': a declared mark has no numeric `at`, the "
                            "position it is drawn at on this axis" % what)
        if at < lo - CENSUS_MATCH_PX or at > hi + CENSUS_MATCH_PX:
            bad.append(at)
        if not (m.get("means") or "").strip():
            nameless.append(at)
        marks.append(float(at))

    if nameless:
        return "fail", (
            "'%s': %d mark(s) on this axis declare no meaning, at %s. The axis "
            "is measured, so every mark on it is read as a quantity: these sit "
            "at %s. A mark that means nothing is not decoration here, it is a "
            "number the reader will believe. Give it a meaning or draw it "
            "outside the band."
            % (what, len(nameless), ", ".join("%g" % p for p in nameless),
               ", ".join(_census_fmt(_census_value(sc, p), unit)
                         for p in nameless[:4])))
    if bad:
        return "fail", (
            "'%s': %d declared mark(s) sit off the axis they are declared on "
            "(at %s, span %g..%g). Either the mark is not on this scale or the "
            "scale's own endpoints are wrong; both are worth knowing before a "
            "reader measures against them."
            % (what, len(bad), ", ".join("%g" % p for p in bad), lo, hi))

    if not marks:
        return "info", ("'%s': axis declared over %s to %s with no marks on "
                        "it, so there is nothing to calibrate a pixel census "
                        "against; the band is not checked"
                        % (what, _census_fmt(frm[1], unit),
                           _census_fmt(to[1], unit)))

    # THE PIXEL CENSUS. Sample the band off the render at native resolution and
    # profile it along the axis.
    ns = img_arr.shape[1] / float(design_w)
    if axis == "x":
        r0, r1 = int(band[0] * ns), int(band[1] * ns)
        c0, c1 = int(lo * ns), int(hi * ns)
    else:
        r0, r1 = int(lo * ns), int(hi * ns)
        c0, c1 = int(band[0] * ns), int(band[1] * ns)
    r0, c0 = max(0, r0), max(0, c0)
    r1, c1 = min(img_arr.shape[0], r1), min(img_arr.shape[1], c1)
    if r1 - r0 < 4 or c1 - c0 < 8:
        return "warn", ("'%s': the declared band lies outside the frame or is "
                        "too small to sample" % what)
    strip = _srgb_to_lab(img_arr[r0:r1, c0:c1])[..., 0]
    if axis == "y":
        strip = strip.T
    base = float(np.median(strip))
    # MEDIAN down the band, not mean: a mark crosses the band, texture does not.
    prof = np.median(np.abs(strip - base), axis=0)    # one value per native px
    # to design px, then a 3px box smooth (below that it is anti-aliasing)
    n = int(max(1, round(ns)))
    keep = (len(prof) // n) * n
    prof = prof[:keep].reshape(-1, n).mean(axis=1)
    k = np.ones(3) / 3.0
    prof = np.convolve(prof, k, mode="same")
    # THE ORIGIN IS WHERE THE SAMPLE STARTS, NOT WHERE THE AXIS STARTS
    # (2026-09-21, run No.65). `prof` was just built from the CLAMPED window
    # above, so its index 0 is design px r0/ns (or c0/ns), which is only the
    # declared `lo` when `lo` is on the frame. A slide may legitimately declare
    # an endpoint off the frame -- a camera that has descended past the top of
    # its own scale draws the fragment that is still on screen and declares the
    # scale it measures against -- and `origin = lo` then offset every lookup
    # below by exactly the amount clamped. No.65 declared `to:[-180,59]` on
    # slide 06 and this census answered "the nearest mark-strength ink to the
    # mark declared at 418 is at 238, 180 px away": 180 was the clamp, reported
    # as a drawing defect, and four frames were re-declared to placate it. See
    # tests/axis_origin_verify.py, and _census_band_hunt's origin_perp, which
    # was already doing this division correctly two lines from origin_axis.
    origin = (r0 if axis == "y" else c0) / ns

    def peak_at(p):
        i = int(round(p - origin))
        a, b = max(0, i - CENSUS_PEAK_R), min(len(prof), i + CENSUS_PEAK_R + 1)
        return float(prof[a:b].max()) if b > a else 0.0

    declared_ink = [peak_at(p) for p in marks]
    w = min(declared_ink)
    strongest = max(declared_ink)
    floor_ = float(np.median(prof))
    # A mark is DEAD when its own ink is at the band's noise floor, which is
    # exactly the condition the two warn branches below already trip on. Nothing
    # here can turn a census that used to pass into one that warns: `weak` is
    # non-empty only when min(declared_ink) already crossed one of those two
    # lines. This split re-routes a warn to a better sentence; it adds none.
    dead_at = max(0.5, floor_ * 1.2)
    weak = [p for p, v in zip(marks, declared_ink) if v <= dead_at]

    def alternatives():
        """Where each dead mark's ink actually is, if it is anywhere near."""
        out = []
        # The level has to be a real ink level. When the whole band is blank
        # (the aimed-off-the-marks case) both terms below go to zero and the
        # search returns the first noise sample beside the mark, which prints as
        # "the nearest mark-strength ink is 1 px away (ink 0.0)" -- a sentence
        # that contradicts itself and sends the repair to the axis arithmetic.
        # 0.5 is the same "no measurable ink" line the branch below already uses.
        for p in weak:
            q, v = _census_nearest_ink(prof, origin, p, max(strongest * 0.6,
                                                            floor_ * 2.0, 0.5))
            if q is not None:
                out.append("The nearest mark-strength ink to the mark declared "
                           "at %g is at %g, %.0f px away (ink %.1f, and that "
                           "position reads as %s)"
                           % (p, q, abs(q - p), v,
                              _census_fmt(_census_value(sc, q), unit)))
        if not out:
            return (" No mark-strength ink was found within %dpx of any of "
                    "them, so those marks did not draw at all."
                    % CENSUS_ALT_MAX)
        return (" " + ". ".join(out[:3]) + ". A constant offset across several "
                "marks is the signature of a scale corrected in `data-scale` "
                "and left alone in the code that DRAWS it: check the axis "
                "endpoint the canvas uses against the `to` this slide "
                "declares, before touching any stroke weight.")

    def band_hunt():
        """Appended only when EVERY declared mark is dead; see _census_band_hunt."""
        if len(weak) < len(marks):
            return ""
        return _census_band_hunt(img_arr, design_w, marks, axis, lo, hi, band)

    # SOME MARKS DREW AND SOME DID NOT. Checked before the uniform cases below,
    # because it is a different defect wearing the same number.
    if strongest > max(1.0, floor_ * 2.5) and len(weak) < len(marks) and weak:
        return "warn", (
            "'%s': %d of this axis's %d declared mark(s) carry no more ink "
            "than the band's own texture (%.1f), while the strongest declared "
            "mark reads %.1f. Per mark: %s. That spread is not a drawing-"
            "weight problem; it is a mark that is not where it is declared.%s"
            % (what, len(weak), len(marks), floor_, strongest,
               _census_ink_table(marks, declared_ink, unit, sc),
               alternatives()))
    if w <= 0.5:
        return "warn", (
            "'%s': the slide declares a mark at %g and there is no measurable "
            "ink within %dpx of it in the band, so the census has nothing to "
            "calibrate on. Either the mark did not draw, or its declared "
            "position is not where it drew. Per mark: %s.%s%s"
            % (what, marks[int(np.argmin(declared_ink))], CENSUS_PEAK_R,
               _census_ink_table(marks, declared_ink, unit, sc),
               alternatives(), band_hunt()))
    if w <= floor_ * 1.2:
        return "warn", (
            "'%s': the weakest declared mark (at %g, ink %.1f) is no stronger "
            "than the band's own texture (%.1f), and the strongest declared "
            "mark reads %.1f, so no census can separate marks from art here. "
            "Per mark: %s. Narrow the band to the strip the marks occupy, or "
            "draw the marks so a reader can tell them from the ground.%s"
            % (what, marks[int(np.argmin(declared_ink))], w, floor_, strongest,
               _census_ink_table(marks, declared_ink, unit, sc), band_hunt()))

    thr = w
    runs, start = [], None
    for i, v in enumerate(prof):
        if v >= thr and start is None:
            start = i
        elif v < thr and start is not None:
            runs.append((start, i))
            start = None
    if start is not None:
        runs.append((start, len(prof)))
    merged = []
    for a, b in runs:
        if merged and a - merged[-1][1] < CENSUS_JOIN_PX:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    merged = [(a, b) for a, b in merged if b - a >= CENSUS_MIN_W]

    if len(merged) > 3 * len(marks) + CENSUS_TEXTURE_N:
        return "warn", (
            "'%s': the declared band holds %d separate runs of ink against %d "
            "declared marks, which is texture rather than a mark field. The "
            "census cannot separate marks here; narrow the band to the strip "
            "the marks actually occupy."
            % (what, len(merged), len(marks)))

    undeclared = []
    for a, b in merged:
        c = origin + (a + b) / 2.0
        if all(abs(c - p) > CENSUS_MATCH_PX for p in marks):
            undeclared.append(c)

    span = "%s at %g to %s at %g" % (_census_fmt(frm[1], unit), frm[0],
                                     _census_fmt(to[1], unit), to[0])
    if undeclared:
        listed = ", ".join(
            "%g (reads as %s)" % (p, _census_fmt(_census_value(sc, p), unit))
            for p in undeclared[:5])
        more = "" if len(undeclared) <= 5 else " and %d more" % (len(undeclared) - 5)
        return "fail", (
            "'%s' runs %s, and the band holds %d mark(s) the slide does not "
            "declare: %s%s. On a measured axis a mark is a quantity whether or "
            "not it was drawn as one. Declare each with what it means, or move "
            "it out of the band."
            % (what, span, len(undeclared), listed, more))
    return "info", ("'%s' runs %s; %d declared mark(s), and the band's census "
                    "finds no others" % (what, span, len(marks)))


# --- THE INK LAW (2026-09-12, run No.57) -------------------------------------
# A COLOUR LAW IS A CLAIM AND NOTHING HERE CHECKED IT. That run's deck rested on
# one sentence a critic could audit in a single pass -- gold is what the record
# knows, the undetermined ink is what it does not -- and broke it in three places
# while passing claims, dossier, aggregate, plan-drift, copy-sync and this file
# at zero fails and zero warns. See render.py's INK_HOOK_JS for the three
# defects, for the declaration format, and for the measurements that ruled out
# the obvious pixels-only instrument.
#
# THE SPLIT THIS CHECK IS BUILT ON:
#   FORBIDDEN INK is judged at the brush, where it is exact. Gold at alpha 0.34
#   over cool ice composites to a desaturated green that is not near gold at any
#   tolerance, so the pixels cannot answer "was gold used here" and the paint
#   census can, by name and op count.
#   A PROMISED INK is judged at the frame, where the brush cannot help: slide 03
#   stroked #FFC72C eight times and the render carried ZERO gold pixels, because
#   a 0.75 degree arc at r 46 is six tenths of a pixel long and a degenerate
#   subpath gets no cap.
# Each half asks only what it can answer, which is why there are two.
#
# THE PIXEL SIDE ABSTAINS FOR A NEAR-NEUTRAL INK, silently and on purpose. The
# anti-aliased edge of every light ink in a cool palette passes through
# #7D8F94: frames that never used it carry 1,727 to 40,027 pixels within dE 4 of
# it, measured across this run's nine. There is no threshold there, so the pixel
# half is restricted to inks with real chroma and the brush half carries the
# rest. That is also the answer to the third defect, the provenance mark set in
# the undetermined ink on all nine frames: it is dom-text in the census, named
# with its op count, and no pixel measure was ever going to find it.
INK_TOL = 2.0           # dE76 counted as the SAME ink as the declared hex
INK_NEAR = 5.0          # dE76 counted as near a FORBIDDEN ink; a warn, never a fail
# BOTH MEASURED AGAINST THIS HOUSE'S OWN PALETTE, and the first try was wrong.
# At dE 8 -- which looks like a generous reading of "the same colour" -- the
# check hard-failed two CORRECT frames of the deck it was built for, because
# #8FA3A8, the counter and provenance ink, sits 7.49 dE from #7D8F94, the
# undetermined ink, and the law distinguishes them. The deck's palette holds
# pairs at 0.34, 0.90, 4.42 and 4.94 dE, so any generous tolerance conflates
# inks the studio means as different. Tight is therefore the only safe setting:
# 2.0 catches the typo (#FFC82C is 0.9 from #FFC72C) and nothing else, and the
# 2.0-to-5.0 band is a WARN so a real near-miss still gets said out loud. STATED
# LIMIT: a deck whose law hex has a palette neighbour inside 2 dE cannot be
# checked this way, and #BAD6DA against #B9D6DA is such a pair.
INK_ALPHA_MIN = 0.06    # an op fainter than this puts down nothing a reader sees
INK_CHROMA_MIN = 25.0   # under this the pixel half abstains (see above)
INK_HUE_TOL = 16.0      # degrees of Lab hue counted as the same ink family
INK_PX_WARN = 120       # native px^2 under which a promised ink is called thin
# FITTED, not chosen. Gold-family pixel counts on the nine frames this deck
# shipped, all of which carry gold and none of which a reviewer called missing:
# 236, 243, 260, 272, 416, 548, 628, 2871, 5558 native px^2. The weakest is 236,
# so 120 sits at half of it, and the noise floor on frames with no warm ink at
# all measured 15 to 60 across three earlier decks. The FAIL tier is not fitted
# at all: it is zero, which is the one number that cannot be a false positive.


def _ink_pixels(img_arr, rgb):
    """Native-pixel count of the frame's ink in `rgb`'s own hue family.

    Hue, not distance to the hex, because compositing moves L and C hard and
    leaves hue nearly alone over a near-neutral ground: the question is whether
    the mark REACHED the frame, not whether it arrived undiluted.

    IN FLOAT32, and for the clock only. The f64 path every other check here uses
    takes 3.10 seconds on one 2160x2700 frame and made qa.py five times slower on
    a nine-frame deck; f32 takes 0.40 and the two Lab arrays agree to 7e-5, which
    is nine orders of magnitude below the 16 degrees and 39 chroma this measures.
    A cheap RGB-spread prefilter was tried first and thrown away: in a cool
    palette 99.8 percent of pixels pass it, because teal has a wide channel
    spread of its own.
    """
    t = _srgb_to_lab(np.asarray(rgb, dtype=np.uint8).reshape(1, 1, 3))[0, 0]
    tc = float(math.hypot(t[1], t[2]))
    if tc < INK_CHROMA_MIN:
        return None, tc
    a = img_arr.astype(np.float32) / np.float32(255.0)
    lin = np.where(a <= 0.04045, a / np.float32(12.92),
                   ((a + np.float32(0.055)) / np.float32(1.055)) ** np.float32(2.4))
    m = np.array([[0.4124564, 0.3575761, 0.1804375],
                  [0.2126729, 0.7151522, 0.0721750],
                  [0.0193339, 0.1191920, 0.9503041]], dtype=np.float32)
    xyz = (lin @ m.T) / np.array([0.95047, 1.0, 1.08883], dtype=np.float32)
    d = np.float32(6.0 / 29.0)
    f = np.where(xyz > d ** 3, np.cbrt(xyz), xyz / (3 * d * d) + np.float32(4.0 / 29.0))
    aa = 500.0 * (f[..., 0] - f[..., 1])
    bb = 200.0 * (f[..., 1] - f[..., 2])
    th = math.degrees(math.atan2(t[2], t[1])) % 360.0
    dh = np.abs((np.degrees(np.arctan2(bb, aa)) % 360.0 - th + 180.0) % 360.0 - 180.0)
    return int(((dh <= INK_HUE_TOL) &
                (np.hypot(aa, bb) >= max(12.0, 0.5 * tc))).sum()), tc


def _hex_rgb(s):
    s = (s or "").strip().lstrip("#")
    if len(s) == 3:
        s = "".join(ch * 2 for ch in s)
    if len(s) != 6:
        return None
    try:
        return [int(s[i:i + 2], 16) for i in (0, 2, 4)]
    except ValueError:
        return None


def ink_law(img_arr, rec, scale):
    """Judge one slide's declared ink law. Returns [(level, message), ...] with
    level in "fail" | "warn"."""
    out = []
    law = rec.get("ink_law") or []
    census = [e for e in (rec.get("inks") or []) if isinstance(e, dict) and e.get("rgb")]
    capped = bool(rec.get("ink_cap"))
    # NO CENSUS IS NOT AN EMPTY CENSUS. If the hook did not install, or the
    # in-page collector threw, or this report predates the census, then nothing
    # is known about which colours were used and the law is UNCHECKED. Failing a
    # promised ink there would be a gate reporting on evidence it never had.
    if law and not census:
        return [("warn", "data-ink is declared on this frame and the paint census "
                         "is empty or absent, so the ink law is unchecked here. "
                         "Re-render with a current render.py (the census arrived "
                         "2026-09-12); if it is still empty, the hook did not "
                         "install and every verdict below it would be guesswork")]
    for d in law:
        if not isinstance(d, dict):
            continue
        if d.get("error"):
            out.append(("fail", "data-ink did not parse (%s) -- it is JSON in "
                                "single quotes on <body>, a list of "
                                "{hex, means, state} objects, and an ink law "
                                "nothing can read is not a law. An apostrophe "
                                "inside a `means` string ends the attribute "
                                "early and reads exactly like this; write the "
                                "meaning without one" % d["error"]))
            continue
        rgb = _hex_rgb(d.get("hex"))
        state = (d.get("state") or "").lower()
        means = d.get("means") or ""
        why = (" (%s)" % means) if means else ""
        if rgb is None:
            out.append(("fail", "data-ink entry has no readable hex (%r)"
                                % d.get("hex")))
            continue
        if state not in ("present", "absent"):
            out.append(("fail", "data-ink %s declares state %r; it is "
                                "\"present\" (this frame promises the reader "
                                "this ink) or \"absent\" (the law forbids it "
                                "here)" % (d.get("hex"), d.get("state"))))
            continue
        t = _srgb_to_lab(np.asarray(rgb, dtype=np.uint8).reshape(1, 1, 3))[0, 0]
        hits, near = [], []
        for e in census:
            if float(e.get("amax") or 0) < INK_ALPHA_MIN:
                continue
            c = _srgb_to_lab(np.asarray(e["rgb"], dtype=np.uint8).reshape(1, 1, 3))[0, 0]
            de = float(np.sqrt(((c - t) ** 2).sum()))
            if de <= INK_TOL:
                hits.append(e)
            elif de <= INK_NEAR:
                near.append((de, e))
        ops = sum(int(e.get("ops") or 0) for e in hits)
        named = ", ".join("%s %s x%d at alpha %.2f"
                          % (e["kind"], e.get("color") or "", int(e.get("ops") or 0),
                             float(e.get("amax") or 0))
                          for e in sorted(hits, key=lambda z: -int(z.get("ops") or 0))[:4])
        if state == "absent":
            if hits:
                out.append(("fail",
                            "forbidden ink %s%s is painted on this frame by %d "
                            "op(s): %s. The law this deck declared says this ink "
                            "does not appear here, and a law broken once is not "
                            "a law a reader can audit. Either the brush is wrong "
                            "or the declaration is"
                            % (d.get("hex"), why, ops, named)))
            elif near:
                de, e = min(near)
                out.append(("warn",
                            "forbidden ink %s%s: nothing paints it, but %s %s "
                            "x%d sits %.1f dE away, which a reader cannot tell "
                            "from it. If that is meant to be the forbidden ink, "
                            "the law is broken; if it is meant to be a different "
                            "ink, it is too close to read as one"
                            % (d.get("hex"), why, e["kind"], e.get("color") or "",
                               int(e.get("ops") or 0), de)))
            elif capped:
                out.append(("warn",
                            "forbidden ink %s%s: this frame's paint census hit "
                            "its entry cap, so absence is unproven here. Reduce "
                            "the number of distinct colour literals, or accept "
                            "that this one is unchecked on this frame"
                            % (d.get("hex"), why)))
            continue
        # present
        if not hits:
            # A SATURATED CENSUS NAMES ITSELF FIRST (2026-09-18, run No.62). The
            # census is pinned now, so a declared hex cannot be evicted by a
            # colour flood; but a report rendered before that fix, or a brush
            # carrying a NEARBY hex rather than the declared one, can still land
            # here with the cap set. When it does, the instrument is the first
            # suspect and the message says so, because No.62 spent a full render
            # cycle repairing art that was never broken.
            if capped:
                out.append(("fail",
                            "promised ink %s%s: no brush in the census carried "
                            "it, AND THIS FRAME'S CENSUS HIT ITS ENTRY CAP "
                            "(%d colours), so read the instrument before the "
                            "art. A per-row or per-mark colour lerp mints a "
                            "fresh literal per iteration and floods it; band "
                            "the ramp into a handful of steps and re-render. "
                            "The census pins every hex named in data-ink, so if "
                            "this survives a re-render on a current render.py "
                            "the brush really is carrying a different colour "
                            "than the law declares"
                            % (d.get("hex"), why, len(census))))
                continue
            out.append(("fail",
                        "promised ink %s%s: no brush on this frame ever carried "
                        "it (%d colours in the paint census, none within dE %.0f "
                        "of it at a visible alpha). The frame's own declaration "
                        "says the reader sees this ink here"
                        % (d.get("hex"), why, len(census), INK_TOL)))
            continue
        n, tc = _ink_pixels(img_arr, rgb)
        if n is None:
            continue          # near-neutral: the brush half above is the verdict
        floor = d.get("min_px") if isinstance(d.get("min_px"), int) else INK_PX_WARN
        if n == 0:
            out.append(("fail",
                        "promised ink %s%s is painted by %d op(s) and reached "
                        "the frame as ZERO pixels: %s. A mark whose drawn length "
                        "is sub-pixel does not draw (a 0.75 degree arc at r 46 "
                        "is six tenths of a pixel, and a degenerate subpath gets "
                        "no cap). Draw it as a mark at a position rather than a "
                        "length, or give it the size the frame can carry"
                        % (d.get("hex"), why, ops, named)))
        elif n < floor:
            out.append(("warn",
                        "promised ink %s%s measures %d native px^2, under the "
                        "%d floor: %.0f px^2 at feed width and %.1f px^2 in a "
                        "432px thumb. A mark that does not survive a five times "
                        "downsample is not a mark, whatever it measures at 2160"
                        % (d.get("hex"), why, n, floor, n / (scale * scale),
                           n * (432.0 / img_arr.shape[1]) ** 2)))
    return out


def lit_luminance(img):
    """The picture's luminance plane (0..255), premultiplied when it has alpha.
    Computed once per slide and shared by every lit-edge record (Codex, PR #403)."""
    a = np.asarray(img, dtype=np.float32)
    if a.ndim != 3 or a.shape[2] < 3:
        return None
    rgb = a[..., :3]
    if a.shape[2] == 4:
        rgb = rgb * (a[..., 3:4] / 255.0)
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


def lit_edge_runs(img, e, design_w, lum=None):
    """Is a line render.py measured as a lit edge VISIBLE in the shipped render?

    render.py knows an additive draw's painted light stopped on this line over
    this stretch; it can't know whether a later draw, a DOM or SVG plate, a
    stacking order or CSS opacity covered it. This reads the shipped render
    along exactly that line and stretch and returns every run of LIT_RUN
    design px or more as (length, median step, from, to) in design px, [] when
    nothing qualifies, or None when the record can't be measured. Positive
    steps only: the lit side is the layer's inside, and light only brightens.
    """
    if lum is None:
        lum = lit_luminance(img)
    if lum is None:
        return None
    k = lum.shape[1] / float(design_w)
    side = e.get("side")
    if side not in ("left", "right", "top", "bottom"):
        return None
    if side in ("top", "bottom"):
        lum = lum.T
    n_along, n_across = lum.shape
    c = int(round(float(e["at"]) * k))
    band = max(2, int(round(3 * k)))
    gap = max(1, int(round(k)))
    # the lit side is past the line for left/top, before it for right/bottom;
    # a band is clipped to the picture, and a line with no room for a band on
    # either side is the frame's own edge
    lit = (c + gap, c + gap + band) if side in ("left", "top") else (c - gap - band, c - gap)
    dark = (c - gap - band, c - gap) if side in ("left", "top") else (c + gap, c + gap + band)
    lit = (max(0, lit[0]), min(n_across, lit[1]))
    dark = (max(0, dark[0]), min(n_across, dark[1]))
    if lit[1] <= lit[0] or dark[1] <= dark[0]:
        return None
    r0 = max(0, int(np.floor(float(e["from"]) * k)))
    r1 = min(n_along, int(np.ceil(float(e["to"]) * k)))
    if r1 - r0 < 3:
        return None
    step = (lum[r0:r1, lit[0]:lit[1]].mean(axis=1)
            - lum[r0:r1, dark[0]:dark[1]].mean(axis=1))
    w = max(1, int(round(LIT_SMOOTH * k)))
    if w > 1 and step.size >= w:
        ker = np.ones(w)
        step = (np.convolve(step, ker, mode="same")
                / np.convolve(np.ones_like(step), ker, mode="same"))
    runs, start = [], None
    for i, hit in enumerate(np.append(step >= LIT_STEP, False)):
        if hit and start is None:
            start = i
        elif not hit and start is not None:
            if (i - start) / k >= LIT_RUN:
                runs.append(((i - start) / k, float(np.median(step[start:i])),
                             (r0 + start) / k, (r0 + i) / k))
            start = None
    return runs


def _box_down(a, k):
    h, w = a.shape[:2]
    h -= h % k
    w -= w % k
    return a[:h, :w].reshape(h // k, k, w // k, k, -1).mean(axis=(1, 3))


def frame_balance(img_arr):
    """Detect a TOP-LOADED composition -- the 'dead lower zone' that has capped
    artwork craft at 6-7 for six consecutive runs (ledger entries 10, 11, 13,
    14, 15, 16, 18).

    Added 2026-07-26 after the sixth consecutive scorer note naming the same
    defect. The root cause was never a missing pair of eyes, it was
    DESIGN_DOCTRINE 1's "at least one generous quiet zone per slide": an
    unbounded, unplaced licence that the directors room kept spending on the
    frame's bottom band, because that is the cheapest place to put it. The
    dossier then legitimized the empty bottom, and the pixel critics grade each
    slide against its own dossier, so the only reviewer who ever saw the defect
    was the scorer -- at the ship gate, with no budget left to rebuild slides.
    Every run it therefore became a FIELD_NOTES sentence instead of a fix.

    TWO defects share the name, and separating them is what took this from a
    note to a gate. (1) The bottom band is EMPTY (2026-07-17 S09 and
    2026-07-20 S03 both ship a bottom 40% with nothing in it; neither was ever
    named, which is its own evidence about relying on eyes). (2) The bottom
    band is OCCUPIED BUT FLAT -- grey label plates and hairlines floating on
    bare ground, which is what 2026-07-26's S05 and S08 actually are. A plain
    occupancy measure sees only (1): across the 45 scorer-labeled slides the
    dead ones' whole-frame occupancy (median 0.505) is indistinguishable from
    the rest (0.537), because every slide has quiet margins and a flat plate
    counts as "occupied".

    So a cell only counts when it carries MODELED tone. Box-downsample the PNG
    6x (film grain is high-frequency and would otherwise read as craft
    everywhere), then per 27px design cell take the robust luminance spread and
    peak local gradient (does it hold anything at all) AND the normalized
    entropy of its tonal histogram (is that content modeled or flat). A flat
    plate is bimodal and scores ~0.2; graded, textured, lit or rendered art
    scores 0.7+. Drop the safe-margin ring, then compare the bottom third's
    craft density against the slide's OWN frame average.

    Deliberately RELATIVE. An absolute craft floor was tested and rejected: it
    fails 48-60% of every slide the series has ever shipped, which makes it a
    taste judgment the machine has no business making unilaterally, and the
    doctrine's own position is that flat is a legitimate choice. The ratio
    asks only the question the scorers kept asking, which is whether the slide
    spends its craft up top and coasts. Content spread through the frame
    scores ~1.0 at any density.

    Returns (ratio, bands) or None if unmeasurable.
    """
    d = _box_down(img_arr.astype(np.float32), FB_DOWN)
    lum = 0.2126 * d[..., 0] + 0.7152 * d[..., 1] + 0.0722 * d[..., 2]
    rows, cols = lum.shape[0] // FB_CELL, lum.shape[1] // FB_CELL
    if rows < 3 * FB_MARGIN + 6 or cols < 2 * FB_MARGIN + 2:
        return None
    lum = lum[:rows * FB_CELL, :cols * FB_CELL]
    cells = lum.reshape(rows, FB_CELL, cols, FB_CELL).transpose(0, 2, 1, 3)
    cells = cells.reshape(rows, cols, FB_CELL * FB_CELL)
    # robust spread (p90-p10) ignores a lone anti-aliased pixel; the gradient
    # term keeps a single hard edge through an otherwise flat cell counted.
    spread = np.percentile(cells, 90, axis=2) - np.percentile(cells, 10, axis=2)
    gx, gy = np.abs(np.diff(lum, axis=1)), np.abs(np.diff(lum, axis=0))
    g = np.zeros_like(lum)
    g[:, :-1] += gx; g[:, 1:] += gx; g[:-1, :] += gy; g[1:, :] += gy
    gc = g.reshape(rows, FB_CELL, cols, FB_CELL).transpose(0, 2, 1, 3).reshape(rows, cols, -1)
    live = np.maximum(spread, np.percentile(gc, 98, axis=2)) >= FB_LIVE

    # modeled-tone test: normalized entropy of each cell's luminance histogram
    bins = 12
    rng = cells.max(axis=2) - cells.min(axis=2)
    q = np.clip((cells - cells.min(axis=2, keepdims=True)) /
                np.maximum(rng[..., None], 1e-6) * (bins - 1), 0, bins - 1).astype(np.int8)
    ent = np.zeros(q.shape[:2], dtype=np.float32)
    for b in range(bins):
        p = (q == b).sum(axis=2) / q.shape[2]
        ent -= np.where(p > 0, p * np.log2(np.maximum(p, 1e-12)), 0)
    ent = np.where(rng >= 2.0, ent / np.log2(bins), 0.0)

    craft = live & (ent >= FB_MODELED)
    inner = craft[FB_MARGIN:rows - FB_MARGIN, FB_MARGIN:cols - FB_MARGIN]
    band = inner.shape[0] // 3
    if band < 2:
        return None
    occ = float(inner.mean())
    if occ < 1e-6:
        return None  # the near-uniform gate above owns a truly blank frame
    bands = [float(inner[:band].mean()), float(inner[band:2 * band].mean()),
             float(inner[2 * band:].mean())]
    return bands[2] / occ, bands


OCC_FAIL_W = 20     # px of a line box's WIDTH an opaque plate must cover to FAIL
OCC_FAIL_H = 6       # px of its HEIGHT (a quarter of the 24px mono floor)
OCC_WARN_W = 12      # the tripwire band below the FAIL, for the critics' eyes
OCC_WARN_H = 4
# Text under canvas ink (2026-10-16, run No.88's fixtures under the art canvas).
# Shares of render.py's sampled line-box points where a canvas stacked above the
# text is opaque (alpha x opacity >= 0.9). A reading line: FAIL when half of one
# line is covered, the same majority rule the plate probe above uses; WARN from
# a fifth. A decorative mark: FAIL only when it is gone, WARN when half is.
CANVAS_OVER_FAIL = 0.5
CANVAS_OVER_WARN = 0.2
CANVAS_OVER_DECOR_FAIL = 0.9
CANVAS_OVER_DECOR_WARN = 0.5


def text_collisions(nodes, min_overlap=0.30, min_px=8):
    """Detect text-on-text overprint between distinct elements.

    Compares per-LINE boxes (render.py extracts them; falls back to the
    element bbox), skips DOM ancestor/descendant pairs, and counts a
    collision when the intersection covers >= min_overlap of the smaller
    line box in both dimensions beyond min_px. Returns
    [(i, j, overlap_ratio)] with i < j indexing `nodes`.
    """
    found = []
    for i in range(len(nodes)):
        a = nodes[i]
        a_lines = a.get("lines") or [[a["x"], a["y"], a["w"], a["h"]]]
        a_anc = set(a.get("anc") or [])
        for j in range(i + 1, len(nodes)):
            b = nodes[j]
            if i in (b.get("anc") or []) or j in a_anc:
                continue  # nested elements share ink legitimately
            b_lines = b.get("lines") or [[b["x"], b["y"], b["w"], b["h"]]]
            worst = 0.0
            for ax, ay, aw, ah in a_lines:
                for bx, by, bw, bh in b_lines:
                    ix = min(ax + aw, bx + bw) - max(ax, bx)
                    iy = min(ay + ah, by + bh) - max(ay, by)
                    if ix < min_px or iy < min_px:
                        continue
                    smaller = min(aw * ah, bw * bh)
                    if smaller <= 0:
                        continue
                    worst = max(worst, (ix * iy) / smaller)
            if worst >= min_overlap:
                found.append((i, j, worst))
    return found


def same_line_overprint(a_lines, b_lines):
    """The worst (ix, iy, a_box, b_box) where two boxes SHARE A LINE and their
    ink columns overlap, or None.

    text_collisions() above needs the intersection to cover 30 percent of the
    smaller line box, and that test is blind to the failure this house actually
    ships: two strings on ONE baseline whose ENDS meet. Run No.53 paid two
    capped scoring rounds for exactly that shape. Round 1 was capped for
    overlapping text on four slides, all of them a label's last glyphs inside a
    neighbouring column ("both endpoint labels' last glyphs were inside the
    rail's own mono column"; "THE PENTAGON and NASHVILLE clamped on a guessed
    W-276 constant and both ran into the rail"). The round-1 repair then created
    a fifth, printing SERVICESHQ003425CE092 where a value column right-aligned
    to the gutter landed on the longest of four names, and round 2 was capped
    for that one. Every instance is a few characters of overprint, worth a few
    per cent of either box, and every instance shreds the string it lands on.
    Five pixel critics found them by eye, a round apart, twice.

    So the test is geometric rather than proportional: the two boxes must share
    at least half the shorter one's HEIGHT (which is what being on the same line
    means, and what stacked blocks with tight leading never do) and at least
    SAME_LINE_MIN_X of their horizontal span (which is what sharing a column
    means). Measured over the 99 slides and 1,020 text nodes of the eleven
    shipped render reports on disk, it fires ONCE, on run No.51 slide 04, where
    the pair is marked data-overlap-ok and the overprint is deliberate. Relaxing
    the vertical share to a third adds exactly one more, so the corpus has no
    near misses on either side of the threshold.
    """
    worst = None
    for ax, ay, aw, ah in a_lines:
        for bx, by, bw, bh in b_lines:
            iy = min(ay + ah, by + bh) - max(ay, by)
            if iy < SAME_LINE_VFRAC * min(ah, bh):
                continue
            ix = min(ax + aw, bx + bw) - max(ax, bx)
            if ix < SAME_LINE_MIN_X:
                continue
            if worst is None or ix > worst[0]:
                worst = (ix, iy, (ax, ay, aw, ah), (bx, by, bw, bh))
    return worst


def canvas_text_boxes(cts, k):
    """Canvas strings as design-px line boxes, for the two overprint tests.

    text_collisions() and same_line_overprint() both work on DOM line boxes, and
    canvas ink is not a DOM node: a deck that sets its type with fillText has no
    collision gate at all. render.py now measures each string's ink box with
    measureText's actualBoundingBox*, which carry textAlign and textBaseline
    already; k converts device to design px. Skewed or rotated text is skipped,
    exactly as the off-frame check skips it, because its box is not axis
    aligned. Returns [(index, text, box)].
    """
    out = []
    for i, ct in enumerate(cts):
        if ct.get("skew") or ct.get("ink_left") is None:
            continue
        if not (ct.get("sx", 0) > 0 and ct.get("sy", 0) > 0):
            continue
        x0, x1 = ct["ink_left"] / k, ct["ink_right"] / k
        y0, y1 = ct["ink_top"] / k, ct["ink_bottom"] / k
        if x1 - x0 <= 0 or y1 - y0 <= 0:
            continue
        out.append((i, (ct.get("text") or "").strip(), [x0, y0, x1 - x0, y1 - y0]))
    return out


def _poly_area(pts):
    """Shoelace, absolute."""
    a = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        a += x0 * y1 - x1 * y0
    return abs(a) / 2.0


def _clip_poly_to_rect(pts, rect):
    """Sutherland-Hodgman: the part of a convex polygon inside an axis-aligned
    rect (x, y, w, h). Four half-plane clips, no dependency, exact."""
    x, y, w, h = rect
    edges = ((0, x), (1, x + w), (2, y), (3, y + h))
    out = list(pts)
    for side, v in edges:
        if not out:
            return out
        inp, out = out, []
        for i in range(len(inp)):
            cx, cy = inp[i]
            px, py = inp[i - 1]

            def inside(qx, qy):
                return (qx >= v if side == 0 else qx <= v if side == 1 else
                        qy >= v if side == 2 else qy <= v)

            ci, pi = inside(cx, cy), inside(px, py)
            if ci != pi:
                if side in (0, 1):
                    t = (v - px) / (cx - px) if cx != px else 0.0
                    out.append((v, py + t * (cy - py)))
                else:
                    t = (v - py) / (cy - py) if cy != py else 0.0
                    out.append((px + t * (cx - px), v))
            if ci:
                out.append((cx, cy))
    return out


def canvas_ink_polys(cts, canvases, design_w, fallback_k):
    """Every drawn string as a polygon in DESIGN px, rotation included.

    canvas_text_boxes() above skips rotated strings, because its four numbers
    come from the transform's a and d alone. render.py now also records the ink
    box's four corners through the WHOLE matrix, so a rotated label has an
    honest quad; run No.58 lost its defining number to one (see the caller).
    Device px are put on the page through the canvas element's own rect, so a
    canvas smaller than the frame is placed correctly; when the element is not
    in the telemetry, the old backing-ratio conversion is the fallback.

    Returns [(index, text, poly, aabb, axis_aligned)].
    """
    rects = {c.get("id"): c for c in (canvases or []) if c.get("id")}
    out = []
    for i, ct in enumerate(cts):
        quad = ct.get("quad")
        if quad and len(quad) == 8:
            pts = [(quad[2 * j], quad[2 * j + 1]) for j in range(4)]
            aligned = not ct.get("skew")
        elif ct.get("ink_left") is not None and not ct.get("skew"):
            pts = [(ct["ink_left"], ct["ink_top"]), (ct["ink_right"], ct["ink_top"]),
                   (ct["ink_right"], ct["ink_bottom"]), (ct["ink_left"], ct["ink_bottom"])]
            aligned = True
        else:
            continue
        cv = rects.get(ct.get("canvas_id"))
        if cv and cv.get("bw") and cv.get("bh") and cv.get("w") and cv.get("h"):
            sx, sy = cv["w"] / float(cv["bw"]), cv["h"] / float(cv["bh"])
            ox, oy = cv.get("x", 0), cv.get("y", 0)
        else:
            # NOT ON THE PAGE AND NOT FRAME SIZED (2026-10-22, run No.93). The
            # backing-ratio fallback is right for a full-frame offscreen layer,
            # which is composited 1:1, and wrong for a texture or glyph mask
            # (a 1280x160 wheel band, a 1600x160 slug face) whose pixels map to
            # a 3D surface or a rotated relief and never to page coordinates.
            # No.93 failed four frames on wheel digits "crossing" the wordmark
            # from a canvas that was only ever a texture. Such a string can't
            # be placed, so it is not judged against DOM type.
            # Judged on the frame's ASPECT, not its size: the caller's scale is
            # read off the first drawn string's canvas, which may be the texture.
            bw, bh = ct.get("canvas_w") or 0, ct.get("canvas_h") or 0
            if bw and bh and abs(bw / float(bh) - 1080.0 / 1350.0) > 0.01:
                continue
            sx = sy = 1.0 / max(1e-6, fallback_k)
            ox = oy = 0
        pts = [(ox + px * sx, oy + py * sy) for px, py in pts]
        if _poly_area(pts) <= 1.0:
            continue
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        aabb = [min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)]
        out.append((i, (ct.get("text") or "").strip(), pts, aabb, aligned))
    return out


# THE EM BOX, NOT THE LINE BOX. A line rect carries its half-leading, so at
# this house's 1.36 leading a 34px line rect is about 46px tall and a third of
# it is air. Intersecting paint against the rect would fail a label that passes
# cleanly through the gap between two lines. The em box is the line rect's
# centre plus and minus half the authored font size, which is tighter than the
# rect wherever leading is over 1.0 and never larger than it.
CANVAS_DOM_MIN_INK = 40.0   # square design px of shared INK; under this is a graze
CANVAS_DOM_AREA = 0.30      # ... or 30 percent of the smaller box, as the DOM pair


# RUN RAGGED (2026-09-13, run No.58). DESIGN_DOCTRINE has required display
# type to break at a sense boundary, and forbidden a hanging preposition, since
# the beginning, and until now nothing measured it: render.py recorded WHERE
# each line sat and never which words ended it. Run No.58 opened with all nine
# display headlines breaking against meaning and spent two full critic rounds,
# on every frame, putting <br>s in by eye. The trade's rules are finite and
# checkable (https://24ways.org/2013/run-ragged/); these are the three that need
# no judgment. DISPLAY TYPE ONLY, at RAGGED_MIN_PX and up, because a 34px body
# block's wrap is set by its box and re-breaking it by hand is not house
# practice. A WARN and not a fail: it is a new instrument, the house has never
# measured itself against it, and a warn in round one is worth a critic round.
RAGGED_MIN_PX = 40.0
RAGGED_STOP_WORDS = {
    # articles and conjunctions
    "a", "an", "the", "and", "or", "but", "nor", "so", "yet", "as", "if",
    "than", "that", "though", "while", "because",
    # prepositions this house's copy actually ends lines with
    "at", "by", "for", "from", "in", "into", "of", "off", "on", "onto", "out",
    "over", "per", "to", "up", "upon", "with", "within", "without", "under",
    "after", "before", "between", "through", "against", "about", "across",
    "is", "are", "was", "were", "be", "been", "its", "it", "their", "his",
    "her", "our", "your", "my", "this", "these", "those", "no", "not",
}
RAGGED_END_PUNCT = ".,;:!?•·)/\"'”"


def ragged_lines(node):
    """[(line index, ending word, why)] for a display block that breaks badly."""
    lt = node.get("line_text")
    if not lt or len(lt) < 2:
        return []
    if (node.get("font_px") or 0) < RAGGED_MIN_PX:
        return []
    out = []
    hyphen_prev = False
    for i, raw in enumerate(lt[:-1]):
        line = (raw or "").strip()
        if not line:
            hyphen_prev = False
            continue
        if line.endswith("-"):
            if hyphen_prev:
                out.append((i, line[-12:], "two line ends in a row break inside "
                                           "a word"))
            hyphen_prev = True
            continue
        hyphen_prev = False
        words = re.findall(r"[A-Za-z'’-]+", line)
        if not words:
            continue
        last = words[-1]
        bare = last.strip("'’")
        ends_clean = line[-1] in RAGGED_END_PUNCT
        if bare.lower() in RAGGED_STOP_WORDS and not ends_clean:
            out.append((i, last, "an article, conjunction or preposition left "
                                 "hanging at the line end"))
        elif len(bare) <= 3 and not ends_clean and bare.isalpha():
            out.append((i, last, "a two or three letter word left at the line "
                                 "end"))
    return out


def _em_box(line, font_px):
    x, y, w, h = line[0], line[1], line[2], line[3]
    if not font_px or font_px <= 0 or font_px >= h:
        return [x, y, w, h]
    cy = y + h / 2.0
    return [x, cy - font_px / 2.0, w, float(font_px)]


def canvas_dom_overprints(cts, canvases, fallback_k, tnodes):
    """Drawn strings printed through DOM type. The pair no test could see.

    Returns one dict per (canvas string, DOM node) that collides, worst line
    first. Identical strings are skipped (canvas behind DOM is how this house
    draws a halo), and the verdict needs either 30 percent of the smaller ink
    box, which is the DOM pair's own threshold, or CANVAS_DOM_MIN_INK square px
    of shared ink, which is the rotated-label shape that no proportional test
    can see: a vertical axis label crossed by one horizontal line of copy loses
    its middle glyphs while sharing 15 percent of its box.
    """
    out = []
    for _i, ctext, poly, aabb, aligned in canvas_ink_polys(
            cts, canvases, 0, fallback_k):
        if not ctext:
            continue
        parea = _poly_area(poly)
        for node in tnodes:
            ntext = (node.get("text") or "").strip()
            if not ntext or _norm_label(ntext) == _norm_label(ctext):
                continue
            lines = node.get("lines") or [[node["x"], node["y"],
                                           node["w"], node["h"]]]
            best = None
            for ln in lines:
                em = _em_box(ln, node.get("font_px"))
                if em[2] <= 0 or em[3] <= 0:
                    continue
                ink = _poly_area(_clip_poly_to_rect(poly, em))
                if ink <= 0:
                    continue
                ratio = ink / max(1e-6, min(parea, em[2] * em[3]))
                if best is None or ink > best["ink"]:
                    best = {"ink": ink, "ratio": ratio, "em": em}
            if not best:
                continue
            if best["ratio"] >= CANVAS_DOM_AREA:
                why = "%.0f%% of the smaller ink box overprinted" % (100 * best["ratio"])
            elif best["ink"] >= CANVAS_DOM_MIN_INK:
                why = "%.0f square px of glyph through glyph" % best["ink"]
            else:
                continue
            best.update({"canvas_text": ctext, "dom_text": ntext, "why": why,
                         "aabb": aabb, "aligned": aligned,
                         "overlap_ok": bool(node.get("overlap_ok"))})
            out.append(best)
    out.sort(key=lambda d: -d["ink"])
    return out


# THE REUSE CENSUS (2026-10-06, weekly machine pass). render.py records, per
# slide, the helper calls it makes and a shape hash of each sizeable function
# it defines (render.scan_reuse, which says why). This folds them into one
# per-deck census in machine_qa.json: every helper call and every function
# shape found on MORE than three frames, the limit the flow critic's cause a
# and the storyboard's CRAFT PLAN both use. It never adds a fail or a warn: the
# 2026-10-04 pass found the repeats the critic names are secondary drawings,
# so this has to be calibrated against the critic's own cause a for two weeks
# before anyone may build a gate on it. Plumbing every frame calls (type fit,
# grain, the film grade, noise and colour primitives, GL setup and snapshot,
# projection) is left out, or every deck would list it.
REUSE_LIMIT = 3
REUSE_PLUMBING = {
    "AK.fitText", "AK.measureLines", "AK.svgPlate", "AK.svgPlateAll", "AK.grainTile",
    "AK.grainOn", "AK.deviceRatio",
    "AK.rng", "AK.reseed", "AK.simplex2", "AK.simplex3", "AK.fbm2", "AK.fbm3",
    "AK.noise2", "AK.noise3", "AKPOST.grade", "AKENGRAVE.create", "AKENGRAVE.boxesFor",
    "AKENGRAVE.punchReserves", "AKENGRAVE.drawOffscreen",
    "akthree.setup", "akthree.snapshot", "akthree.frame", "akthree.add",
    "akthree.projectPoint", "akthree.screenBox", "akthree.webglOK", "akthree.drawDown",
}


def reuse_census(slides):
    """{'limit', 'helpers': [{call, slides}], 'functions': [{shape, names, slides,
    chars}], 'recorded'}: what more than REUSE_LIMIT frames share."""
    calls, fns, recorded = {}, {}, 0
    for r in slides:
        rec = r.get("reuse")
        m = re.search(r"slide-(\d+)", r.get("file", ""))
        if not rec or not m:
            continue
        recorded += 1
        n = int(m.group(1))
        for c in rec.get("calls") or []:
            if c not in REUSE_PLUMBING and not c.startswith("AKC."):
                calls.setdefault(c, set()).add(n)
        for f in rec.get("fns") or []:
            e = fns.setdefault(f["shape"], {"names": set(), "slides": set(), "chars": f.get("chars", 0)})
            e["names"].add(f.get("name") or "?")
            e["slides"].add(n)
    helpers = [{"call": c, "slides": sorted(v)} for c, v in sorted(calls.items())
               if len(v) > REUSE_LIMIT]
    functions = [{"shape": k, "names": sorted(v["names"]), "slides": sorted(v["slides"]),
                  "chars": v["chars"]} for k, v in sorted(fns.items())
                 if len(v["slides"]) > REUSE_LIMIT]
    return {"limit": REUSE_LIMIT, "recorded": recorded, "helpers": helpers, "functions": functions}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--render-dir", required=True)
    ap.add_argument("--safe-margin", type=int, default=SAFE_MARGIN)
    args = ap.parse_args()

    rdir = Path(args.render_dir)
    report = json.loads((rdir / "render_report.json").read_text())
    scale = report["canvas"]["scale"]
    exp_w, exp_h = report["canvas"]["px"]
    design_w, design_h = report["canvas"]["width"], report["canvas"]["height"]

    # Which frames declared an ink law, counted before the loop so a frame that
    # declares none can be told it is the odd one out (2026-09-12).
    ink_declared_n = sum(1 for r in report["slides"] if (r.get("ink_law") or []))
    ink_declared_any = ink_declared_n > 0

    out = {"slides": [], "fails": 0, "warns": 0}
    for rec in report["slides"]:
        res = {"file": rec["file"], "fails": [], "warns": []}
        png = rdir / rec["png"]
        if not png.exists():
            res["fails"].append("png missing")
            out["slides"].append(res)
            continue
        # The canvas layer on its own, for canvas_mark_in_reserve() below.
        # Absent on reports written before 2026-08-30, and deliberately absent
        # when render.py could not re-composite the canvases faithfully; either
        # way the check abstains rather than measuring the wrong picture.
        clayer, clayer_skip = None, None
        cl = rec.get("canvas_layer")
        if cl is None:
            clayer_skip = "report predates the canvas-layer export"
        elif not cl.get("ok"):
            clayer_skip = f"canvas layer not exported ({cl.get('reason', 'unknown')})"
        elif not cl.get("canvases"):
            clayer_skip = None            # no canvas on this slide; nothing to check
        elif cl.get("approx"):
            clayer_skip = ("canvas layer is approximate ("
                           + ", ".join(cl["approx"]) + "), not measured")
        else:
            lp = rdir / cl["file"]
            if lp.exists():
                clayer = np.asarray(Image.open(lp).convert("RGBA"))
            else:
                clayer_skip = f"canvas layer file missing ({cl['file']})"
        if clayer_skip:
            res["warns"].append(f"canvas-over-text check skipped: {clayer_skip}")

        im = Image.open(png).convert("RGB")
        if im.size != (exp_w, exp_h):
            res["fails"].append(f"size {im.size} != expected {(exp_w, exp_h)}")
        arr = np.asarray(im)
        if float(arr.std()) < 6.0:
            res["fails"].append(f"near-uniform image (std {arr.std():.1f}) — dead or empty render")

        # STALE RENDER (2026-08-14). render.py records the hash of the source
        # that made each PNG. If the file on disk has moved on since, this image
        # is not what its HTML says and every verdict below it is about a
        # picture that no longer exists. Run No.33 applied two repairs and then
        # re-rendered a different `--only` subset, so both were silent no-ops
        # and the flow critic reviewed and rejected the pre-repair sheet. Pure
        # arithmetic on two hashes, so it can't false-fail; a report written
        # before this field existed carries no source block and is skipped.
        #
        # THE SHARED LIBRARY COUNTS TOO (2026-09-14, run No.59). Round 2 fixed
        # AKHOLD.contact in assets/js/akhold.js and re-rendered only the slides
        # whose own HTML had changed, so three of nine frames shipped the exact
        # additive pool the round existed to remove, with matching HTML hashes
        # and nothing able to say otherwise. render.py now records the hash of
        # every committed asset each slide loads; this reads them all.
        src = rec.get("source") or {}
        sp, sha = src.get("path"), src.get("sha1")
        sources = ([(sp, sha, "this slide's HTML")] if sp and sha else [])
        for a in src.get("assets") or []:
            if a.get("path") and a.get("sha1"):
                sources.append((a["path"], a["sha1"], "the shared asset it loads"))
        for path, want, what in sources:
            p = Path(path)
            if not p.is_absolute():
                p = REPO / path
            try:
                cur = hashlib.sha1(p.read_bytes()).hexdigest()
            except OSError as e:
                res["warns"].append(
                    "stale render unverifiable, the source recorded for this PNG "
                    f"is no longer readable at {path} ({e.__class__.__name__}), so "
                    "nothing here can prove the image matches its HTML")
            else:
                if cur != want:
                    res["fails"].append(
                        f"stale render, {path} ({what}) has been edited since "
                        f"{rec['file']}'s PNG was made, so every judgement on "
                        "this slide is about a picture that no longer exists. "
                        "Re-render it (drop --only, or add this slide to it) "
                        "and re-run qa")

        # WRAP DRIFT (2026-09-02). render.py measures both counts on the laid
        # out page; this is the judgement. Writing <br> DECLARES a block's line
        # structure, and canvas furniture routinely counts rows off that
        # declaration. Run No.48's slide 07 stamped four fields into a 330px
        # plate and placed its four field markers at py + 42 + f*39; the stamp
        # wrapped to five rendered lines, every marker slid up one row, and the
        # field deliberately left UNSTRUCK -- which is how the deck draws "the
        # ordinance carries no fiscal analysis" [C06, C31] rather than asserting
        # it -- came to rest on AMENDABLE . NO. The slide shipped a picture
        # arguing the inverse of its own claims, through a render, a qa pass and
        # four gates, because nothing compared the authored count to the
        # rendered one. The two-part fix was white-space:nowrap plus marker y
        # values read off getBoundingClientRect at render time; this warn is
        # what would have named the drift in round one.
        #
        # A WARN, not a fail: a block may legitimately wrap past its <br>s when
        # nothing is counted off it. Measured before it was wired in, over the
        # 20 <br>-authored blocks in run No.48's shipped deck and the 0 in
        # examples/demo-deck: one drift, slide 04's DETAIL A callout at 3
        # authored against 4 rendered, and it is real. Zero false positives.
        for nd in rec.get("text_nodes", []):
            w = nd.get("wrap")
            if not w or w.get("authored") == w.get("rendered"):
                continue
            res["warns"].append(
                f"wrap drift: '{nd.get('text', '')[:44]}' declares "
                f"{w['authored']} line(s) (<br> or preserved newline) and rendered "
                f"{w['rendered']}. Anything positioned by counting rows off this "
                f"block (canvas markers, struck fields, a leader's row) is now "
                f"one or more rows out. Fix by giving the block the width its "
                f"longest line needs, or white-space:nowrap, and read mark "
                f"positions off getBoundingClientRect rather than a fixed pitch. "
                f"A headline sized by AK.fitText takes `authored: true`, which "
                f"sets it nowrap and shrinks until the longest authored line fits")

        # DETERMINISM (2026-08-01). render.py scans the slide SOURCE; this is
        # the judgement. Unseeded randomness is a FAIL because it makes the
        # slide unreproducible: a repair pass repaints the field, so the render
        # a pixel critic reviewed is not the render that ships, and the shipped
        # PNG cannot be rebuilt from the committed HTML. AK.rng(seed) is the
        # one-argument replacement. Clock reads are a WARN: usually a timing
        # log, occasionally an animation phase that does feed pixels.
        for nd in rec.get("nondeterminism", []):
            where = f"line {nd['line']}: {nd['snippet']}"
            if nd["tier"] == "hard":
                res["fails"].append(
                    f"unseeded randomness: {nd['api']} in this slide's inline "
                    f"script ({where}) -- the slide contract requires seeded "
                    f"noise (AK.rng(seed) / AK.reseed(seed), seed from the run "
                    f"date) so the same source reproduces the same pixels")
            else:
                res["warns"].append(
                    f"clock read in slide script: {nd['api']} ({where}) -- if it "
                    f"feeds the artwork the slide is not reproducible; pin it to "
                    f"a constant or a seeded value")

        # A PROJECTION FITTED TO A COLLAPSED BOX (2026-08-30). render.py scans
        # the source; this is the judgement. d3's fitExtent/fitSize preserve
        # aspect and fit the SMALLER dimension, so a box one pixel tall renders
        # a one-pixel-tall map and returns success. Run No.45 lost a hard fail
        # and a whole round to .fitExtent([[110,0],[980,1]], mainland), which
        # was meant to be a full-width band and came out a 27px sliver. A FAIL
        # rather than a WARN because the call cannot be doing what it says.
        for cf in rec.get("collapsed_fits", []):
            res["fails"].append(
                f"projection fitted to a collapsed box: {cf['api']} "
                f"{cf['w']}x{cf['h']} px at line {cf['line']} ({cf['snippet']}) "
                f"-- d3 preserves aspect and fits the SMALLER dimension, so this "
                f"scales on the {cf['axis']} and collapses the picture instead of "
                f"spanning the frame. If this is a projection onto ONE axis, use "
                f"AKGeo.fitAxis(proj, geo, [a0, a1], 'x'|'y'); if it is a map, "
                f"give the box both dimensions")

        # A DRAWING ROUTINE THAT PAINTED NOTHING (2026-09-01). render.py's
        # PAINT_HOOK_JS measures every fill()'s own path box; this is the
        # judgement. Run No.47's slide 07 solved nine analytic shadow tips and
        # drew none of them, every wedge built base to base by a clip test that
        # broke at s = 0, and four gates passed the slide.
        #
        # An isolated degenerate fill is ordinary drawing (an edge-on mesh
        # triangle, a bar whose value is zero), so the verdict is on the CALL
        # SITE: a site whose fills ALL enclosed nothing is a routine that ran
        # for nothing. Calibrated over 22 known-good slides, 10,999 fills at
        # 155 sites: one degenerate fill in the corpus, at a ratio of 0.0001
        # and a count of 1. The reconstruction is 9 of 9.
        paint = rec.get("paint") or {}
        for ep in (paint.get("empty") or []):
            n, bad = ep.get("n") or 0, ep.get("bad") or 0
            if bad < EMPTY_PAINT_MIN or not n or bad / n < EMPTY_PAINT_RATIO:
                continue
            res["fails"].append(
                f"a drawing routine that painted nothing: {bad} of {n} fills at "
                f"{ep.get('site', '?')} enclosed no area (last one measured "
                f"{ep.get('w')} x {ep.get('h')} px), so this routine ran and the "
                f"frame got nothing from it. Something upstream is collapsing the "
                f"geometry, usually a solved length that came out zero, a clip or "
                f"break that fires on the first step, or two points that are the "
                f"same point. Fix the arithmetic; do not widen the shape")

        # AN ASSERTION THAT CANNOT FAIL (2026-09-01). render.py scans the
        # source; this is the judgement. Run No.47's slide 08 declared "both
        # tags carry the same seven struck rows" as expect:7, actual:7 and
        # shipped nine rows against eight, and slide 05 put the same variable
        # on both sides of its scale assertion. A green row on an assertion
        # that is x == x is worse than no assertion, because the deck's own
        # report cites it as proof. A FAIL rather than a WARN for the same
        # reason the collapsed-box check is: the declaration cannot be doing
        # what it says it does.
        for va in rec.get("vacuous_asserts", []):
            res["fails"].append(
                f"an assertion that cannot fail: __akAssert \"{va['what']}\" at "
                f"line {va['line']} declares expect {va['expect']!r} against "
                f"actual {va['actual']!r} -- {va['why']}, so this passes for any "
                f"picture whatsoever. `actual` must be DERIVED from the code that "
                f"actually drew (the variable the drawing loop used, the measured "
                f"span, the projected point); if the subject is a count, declare "
                f"`points:` and let the frame do the counting")

        # A MATERIAL FLAG THE SHADER MAY NEVER HAVE BEEN TOLD ABOUT
        # (2026-09-17, downgraded to a WARN the same day on measurement).
        #
        # This shipped as a FAIL on the belief that No.61's drift rendered
        # white because vertexColors was set without needsUpdate. That belief
        # was not measured, and it is wrong. Deleting the needsUpdate line from
        # assets/js/akdrift.js and re-rendering the four drift-bearing slides
        # gives a max per-pixel difference of 0 on every one of them: three.js
        # compiles a material's program lazily at FIRST RENDER, so a flag set
        # between construction and first render is picked up with no
        # needsUpdate at all. The original white drift had another cause.
        #
        # So the common correct sequence (construct, set the flag, build the
        # mesh, render) is exactly what this scanner matches, and whether an
        # assignment lands before or after that first render is not decidable
        # from the source. A FAIL on an undecidable question blocks correct
        # decks, which is worse than the defect it was built for. It stays as a
        # WARN because the genuine case it does catch (a flag set on a material
        # that has ALREADY rendered) is real and worth a human glance.
        for mf in rec.get("material_flags", []):
            res["warns"].append(
                f"a material flag that may not reach the shader: "
                f"{mf['receiver']}.{mf['flag']} is assigned at "
                f"{mf['where']}:{mf['line']} after the material was built, and "
                f"nothing sets {mf['receiver']}.needsUpdate afterwards. This is "
                f"CORRECT and needs nothing if the material has not been "
                f"rendered yet, because three.js compiles the program at first "
                f"render. Check it only if this material was already drawn, in "
                f"which case add {mf['receiver']}.needsUpdate = true or pass "
                f"the property in the constructor's options object")

        # A MATERIAL THAT CAN'T READ AS ITSELF (2026-10-09, weekly pass; queue
        # items 2026-10-07 and 2026-10-09). AKT.audit, and render.py's static
        # scan for hand-rolled three scenes, read the scene graph for the two
        # material mistakes that cost No.80 and No.82 four critic rounds: a
        # metal with too little environment to reflect (No.80 none at all, a
        # black rubber tube; No.82 0.31 effective, matte grey; 0.95 read as
        # steel), and a transparent shell that casts a shadow or washes what is
        # behind it with its own lit albedo (No.82's milk). A WARN: the critic
        # still judges the frame, and a deliberately dull metal is allowed.
        for fa in rec.get("akthree_audit", []) or []:
            k = fa.get("kind")
            if k in ("metal_unlit", "metal_no_env_static"):
                res["warns"].append(
                    "metal with nothing to reflect: %s (metalness %s) has an effective "
                    "environment of %s (env: %s; floor %s). A metal is lit mostly by "
                    "what it reflects, so it renders as matte grey or black rubber. "
                    "Call AKT.environment(R, ...) or give the material an envMap, and "
                    "raise envMapIntensity until envMapIntensity x "
                    "scene.environmentIntensity clears the floor (No.82's steel read "
                    "matte at 0.31 and as steel at 0.95)"
                    % (fa.get("name"), fa.get("metalness"), fa.get("effective"),
                       fa.get("env"), fa.get("floor")))
            elif k == "glass_shadow":
                res["warns"].append(
                    "transparent shell casts a shadow: %s at opacity %s still casts a "
                    "FULL opaque shadow over whatever it holds (No.82's broth). Build "
                    "it with AKT.mat.glass(), which AKT.add takes out of the shadow "
                    "pass, or set castShadow and receiveShadow false on the mesh"
                    % (fa.get("name"), fa.get("opacity")))
            elif k == "glass_milk":
                res["warns"].append(
                    "transparent shell washes what is behind it: %s has a pale albedo "
                    "%s (linear luminance %s, over %s) at opacity %s, and its lit "
                    "diffuse term is blended over the contents as milk (No.82: region "
                    "mean 107 with the shells, 52 without). Use AKT.mat.glass(): a "
                    "near-black albedo, with the read carried by envMapIntensity"
                    % (fa.get("name"), fa.get("albedo"), fa.get("luminance"),
                       fa.get("floor"), fa.get("opacity")))
            elif k == "far_clip":
                res["warns"].append(
                    "far plane cuts a mesh: %s reaches %s scene units along the view "
                    "and camera.far is %s, so the background shows through where it is "
                    "cut (No.96 04's 'tan wedge' below the horizon, three rounds). Set "
                    "R.camera.far past the reach and call "
                    "R.camera.updateProjectionMatrix() before AKT.snapshot"
                    % (fa.get("name"), fa.get("reach"), fa.get("far")))
            elif k == "shadow_radius_ignored":
                # 2026-11-08, weekly pass: three r170's PCFSoft reads no radius
                # on a directional or spot light, so the cast the slide asked to
                # soften is hard (No.106 01 and 09, a "hard black offset slab").
                res["warns"].append(
                    "soft shadow asked for and not drawn: %s sets shadow.radius %s "
                    "under PCFSoftShadowMap, which ignores radius on directional and "
                    "spot lights, so its cast is hard. Pass AKT.setup(canvas, "
                    "{softShadows: %s}) (VSM, blurSamples 20, No.106's cure) and set "
                    "light.shadow.blurSamples on lights you build yourself; PCFShadowMap "
                    "honours radius but printed stepped bands on No.104"
                    % (fa.get("name"), fa.get("radius"), fa.get("radius")))
            elif k == "ground_edge":
                # 2026-11-17, weekly pass: No.98 06, No.108 01/09, No.116 08.
                at = fa.get("at") or ["?", "?"]
                res["warns"].append(
                    "the ground ends inside the picture: %s (footprint %s) runs out under %s of "
                    "%s sample rays, the most visible at frame x %s, y %s with %s of its surface "
                    "still through the fog, so the background shows where ground should be "
                    "(No.116 08's 'lighter trapezoid' and 'curved mesh boundary', the flow "
                    "critic's cause d at ship). Size the ground past the frustum, or close the "
                    "fog (THREE.Fog far, or FogExp2 density) before its edge; if the edge is "
                    "meant to show, set userData.edgeShown = true on the mesh"
                    % (fa.get("name"), fa.get("footprint"), fa.get("rays"), fa.get("of"),
                       at[0], at[1], fa.get("surface_kept")))
            elif k == "faceted":
                # 2026-11-24, weekly pass: three's ExtrudeGeometry shades each
                # curve and bevel segment flat (No.118 02 banded bore walls,
                # No.123 flat-shaded module edges, No.122 caliper primitives).
                res["warns"].append(
                    "curved surface shades as flat bands: %s (%s) has %s of %s corner "
                    "positions where neighbouring faces' normals step by up to %s degrees, "
                    "so every curve and bevel segment catches the light as its own flat "
                    "facet (No.118 02's banded bore walls, two critic rounds). Call "
                    "AKT.creaseNormals(geometry, 40) on it before it is rendered (AKT.extrude "
                    "does by default); if the facets are meant, set userData.faceted = true"
                    % (fa.get("name"), fa.get("geometry"), fa.get("stepped"),
                       fa.get("positions"), fa.get("worst_deg")))
            elif k == "coplanar":
                # 2026-11-27, weekly pass: No.126 08's stripe and side glass on
                # the body's bevelled faces, an earlier brass body on its type
                # bed; the flow critic's cause d on four of six runs that week.
                # A FAIL since 2026-12-24 (weekly pass): as a WARN it shipped on
                # 3 frames of No.142 (2026-12-22, slides 01, 06, 09) and on
                # No.131 (2026-12-04), and No.142's scorer charged "three
                # z-fights remain" on 01 to art after the craft cycle (6 to 6).
                # The finding is read from geometry and exact where it speaks;
                # the cure is a 0.5 percent nudge or polygonOffset, and flush
                # faces that are meant still opt out with userData.coplanar.
                res["fails"].append(
                    "coplanar faces z-fight: %s (%s %s) and %s (%s %s) both have a flat face "
                    "on the same %s plane over %s of the smaller face, so the depth test "
                    "dithers the two colours into streaks or speckle that critics read as "
                    "texture (No.126 08's stripe 'dithers into streaks'). Move one face off "
                    "the plane by about 0.5 percent of the object (outboard for a decal), or "
                    "give the decal's material polygonOffset: true, polygonOffsetFactor: -1, "
                    "polygonOffsetUnits: -1; if the flush faces are meant, set "
                    "userData.coplanar = true on one mesh"
                    % (fa.get("name"), fa.get("geometry"), fa.get("color"), fa.get("other"),
                       fa.get("other_geometry"), fa.get("other_color"), fa.get("plane"),
                       fa.get("shared")))
            elif k == "fog_seam":
                res["warns"].append(
                    "fog and sky disagree: the fog is %s and the background %s (%s sRGB levels "
                    "apart), so where the fogged ground meets the sky the horizon prints a "
                    "straight step (No.98 06, a hard tonal edge behind the copy until fog was "
                    "set to the background). Set the fog colour to the background colour"
                    % (fa.get("fog"), fa.get("bg"), fa.get("step")))

        # A SLIDE RENDERED ON ITS SECOND BROWSER (2026-11-17, weekly pass).
        # render.py relaunches a browser that died during a slide and renders
        # the slide once more; the PNG is the second attempt's, and the first
        # attempt's errors are kept so the crash is disclosed, never silent.
        if rec.get("crash_retry"):
            mem = rec.get("mem") or {}
            res["warns"].append(
                "the browser died while rendering this slide and it was rendered again on a "
                "fresh one (first attempt: %s; MemAvailable before it %s MB, peak render-tree "
                "PSS %s MB). A repeat is a memory spike in this slide's own drawing: cut its "
                "supersample or per-pixel buffer sizes before the next pass"
                % ("; ".join(str(x)[:100] for x in rec["crash_retry"][:2]),
                   mem.get("available_mb"), mem.get("peak_pss_mb")))

        # TWO LIGHT DIRECTIONS IN ONE FRAME (2026-09-05). render.py resolves
        # every declared relief azimuth into the direction akrelief.js actually
        # produces from it, and reads the slide's own comments for a direction
        # that disagrees. A WARN and never a FAIL: the claim side is prose, so
        # this can be wrong in a way the arithmetic gates around it can't, and
        # the durable half of the check is the resolution line render.py prints
        # for every azimuth whether or not anything disagrees. See
        # scan_light_direction() for the corpus it was measured against and for
        # the interior surfaces it abstains on.
        for lc in rec.get("light_conflicts", []):
            res["warns"].append(
                "two light directions: line %d says the %s is %s, and `az %g` "
                "resolves through akrelief.lightVec to put it at %s. az is a "
                "compass bearing for where the light IS, clockwise from up, so "
                "az 25 lights from the upper right and az 205 from the lower "
                "left. Move the azimuth or the shading, and say in the "
                "reconciliation which one was wrong"
                % (lc["line"], lc["sense"], lc["says"], lc["az"], lc["resolves"]))

        # FRAME BALANCE / DEAD LOWER ZONE (2026-07-26). The series' longest-
        # running craft defect, and the first gate here that judges COMPOSITION
        # rather than legibility. See frame_balance() for why the measurement is
        # a distribution and not a density. Calibrated on all 162 shipped
        # full-size slides: the FAIL tier fires on 10% of them and every slide
        # it fires on is one the scorers named, or (2026-07-17 S09,
        # 2026-07-20 S03, both bottom-40%-empty) one they should have.
        fb = frame_balance(arr)
        if fb is not None:
            ratio, bands = fb
            if ratio < FB_WARN:
                where = f"top {bands[0]:.0%} / mid {bands[1]:.0%} / bottom {bands[2]:.0%} of cells carrying craft"
                msg = (f"top-loaded composition: the bottom third carries {ratio:.0%} of "
                       f"this slide's own average craft density ({where}) -- the dead "
                       f"lower zone. Extend the anchor, run the annotation furniture "
                       f"down, or move the mass; do not answer it with a bigger quiet zone")
                if ratio < FB_FAIL and not rec.get("breather"):
                    res["fails"].append(msg)
                elif rec.get("breather"):
                    res["warns"].append(msg + " [data-breather]")
                else:
                    res["warns"].append(msg)

        # CANVAS HEALTH (2026-07-11, the rendered-3D gates). Two failure modes
        # the DOM/text gates cannot see, both from the GPU-bench research:
        # (1) DEAD CANVAS: a large visible canvas whose pixels are near-uniform
        #     = a WebGL context that failed/never painted (screenshots as flat
        #     ink) or an art draw that silently threw. FAIL: no slide ships a
        #     dead art layer. A canvas that COULD NOT be sampled (no
        #     preserveDrawingBuffer) on a slide whose full-frame std is healthy
        #     only WARNs (the whole-image gate above still backstops it).
        # (2) LOW-RES BACKING: the slide contract requires 2x backing
        #     (canvas.width = cssW*2); a big canvas below 1.5x ships visibly
        #     blurry in the PDF (the three.js setSize-order trap). FAIL >=1/4
        #     of the slide below 1.5x; WARN 1.5x-1.9x.
        for cvi in rec.get("canvases", []):
            if cvi.get("area_frac", 0) < 0.25:
                continue
            tag = f"canvas {cvi['w']}x{cvi['h']}@({cvi['x']},{cvi['y']})"
            br = cvi.get("backing_ratio", 2)
            if br < 1.5:
                res["fails"].append(
                    f"low-res canvas backing ({br}x < 1.5x) on {tag} — 2x contract; ships blurry")
            elif br < 1.9:
                res["warns"].append(
                    f"canvas backing {br}x < 2x on {tag} (contract is 2x)")
            if cvi.get("sample_ok"):
                if cvi.get("variance", -1) >= 0 and cvi["variance"] < 3.0:
                    res["fails"].append(
                        f"dead canvas (pixel variance {cvi['variance']}) on {tag} — "
                        "failed GL context or empty art layer")
            else:
                res["warns"].append(
                    f"unsampleable canvas on {tag} (GL without preserveDrawingBuffer?) — "
                    "verify visually; akthree sets preserveDrawingBuffer for the gate")

        # A PER-PIXEL LAYER DRAWN UP TO THE 2x CANVAS (2026-10-25, WARN). The
        # backing check above sees a canvas ELEMENT under 1.5x; this is the same
        # defect one level down, a layer computed per pixel at 1x (putImageData)
        # and drawImage'd magnified into a 2x element, which No.96 shipped into
        # three pixel rounds as upscale blur on six terrain frames. render.py's
        # UPSCALE_HOOK_JS records the draw and the layer's own detail (mean
        # neighbour step in luminance); a smooth field loses nothing to
        # magnification, so it is held to UPSCALE_DETAIL. Fixture:
        # tests/upscale_layer_verify.py.
        for ul in rec.get("upscaled_layers") or []:
            try:
                det, mag = float(ul.get("detail", -1)), float(ul.get("mag", 1))
                if mag < UPSCALE_MAG or float(ul.get("share", 0)) < UPSCALE_SHARE:
                    continue
                if 0 <= det < UPSCALE_DETAIL:
                    continue
                # -1 is an empty read; -2 is a draw past the hook's measuring cap
                if det == -1 or (det < 0 and mag < 1.5):
                    continue
                res["warns"].append(
                    "per-pixel layer drawn up %.2fx: a %dx%d putImageData layer covers "
                    "%d%% of the %dx%d canvas%s at %dx%d device px (%s, detail %s), so "
                    "every computed pixel prints as a %s block. Compute it at the "
                    "device pixel: size the ImageData to the destination's backing and "
                    "draw it 1:1 under setTransform(1,0,0,1,0,0), and sample a DEM with "
                    "a cubic (AKS.cubicSampler, AKBLOCK.sampler 'cubic') where it is shaded, "
                    "or a grid the slide built with AKPOST.field(data, cols, rows)"
                    % (mag, ul.get("src_w", 0), ul.get("src_h", 0),
                       round(100 * float(ul.get("share", 0))), ul.get("dest_w", 0),
                       ul.get("dest_h", 0),
                       (" #" + ul["dest_id"]) if ul.get("dest_id") else "",
                       ul.get("dev_w", 0), ul.get("dev_h", 0),
                       "smoothed" if ul.get("smoothing", True) else "unsmoothed",
                       ("%.1f" % det) if det >= 0 else "unmeasured",
                       "blurred" if ul.get("smoothing", True) else "stair-stepped"))
            except Exception as e:  # a malformed record must never stop QA
                res["warns"].append("upscaled-layer record unreadable (%s)" % e)

        # CANVAS RASTER TEXT (2026-07-19, WARN only). Text drawn via canvas
        # fillText/strokeText is a raster bitmap: invisible to render.py's DOM
        # walk, to copy_sync_check (unless the string is an authored copy.json
        # record), to the LinkedIn ranker, and to accessibility, and it pixelates
        # in the vector PDF. render.py's init-script hook captured every drawn
        # string; warn on the MEANINGFUL ones (>= 4 alphabetic chars, so axis
        # ticks / short unit labels / numbers do not trip it), pointing the
        # author to move real labels to DOM/SVG. Never a FAIL: aklabel-style
        # in-scene labels are legitimate, but the raster-text cost is worth a
        # visible note. (2026-07-19: S7 loop labels + S8 annotations were
        # cx.fillText and only caught by hand.)
        seen_ct = set()
        for ct in rec.get("canvas_text", []):
            s = (ct.get("text") or "").strip()
            if s in seen_ct:
                continue
            seen_ct.add(s)
            if sum(c.isalpha() for c in s) >= 4:
                res["warns"].append(
                    f"canvas raster text '{s[:40]}' drawn via {ct.get('fn', 'fillText')} "
                    "-- ships as a bitmap in the vector PDF (invisible to the LinkedIn "
                    "ranker, copy_sync, and accessibility); move meaningful labels to DOM/SVG")

        # CANVAS TEXT THAT RUNS OFF THE FRAME (2026-08-13). Canvas has no layout
        # engine, so a fillText string longer than the space left to it is simply
        # clipped at the canvas edge with no error, no overflow warning and no
        # DOM node for text_collisions to see. Run No.32 shipped exactly that on
        # slide 08: the authored string was
        #     "MORE THAN 20. TWO READS DISAGREED. C28"
        # and the render printed "MORE THAN 20. TWO READS DISA", severing the
        # claim-id and the entire uncertainty disclosure, on the one slide whose
        # honesty device that stamp WAS. render.py, qa.py, copy_sync_check and
        # aggregate_check all returned clean; the scorer found it by eye.
        #
        # This FAILS rather than warns, because a truncated string is not a taste
        # call: the slide asked for characters the frame did not give it. Only
        # axis-aligned, positively-scaled text is judged (skew/rotation and
        # mirrored transforms are skipped), since those are the cases where the
        # device-space span is exact. Text drawn inside a clip() may be
        # intentionally cropped, which this cannot see, so the check is
        # deliberately confined to the frame boundary itself.
        for ct in rec.get("canvas_text", []):
            if ct.get("skew") or ct.get("dev_right") is None:
                continue
            sx = ct.get("sx")
            if not sx or sx <= 0:
                continue
            cw = ct.get("canvas_w") or 0
            if not cw:
                continue
            s_ct = (ct.get("text") or "").strip()
            if sum(c.isalpha() for c in s_ct) < 4:
                continue
            right, left = ct.get("dev_right"), ct.get("dev_left")
            if right > cw + 0.5:
                res["fails"].append(
                    f"canvas text runs off the frame: '{s_ct[:44]}' ends "
                    f"{right - cw:.0f}px past the right edge and is CLIPPED "
                    "(canvas has no layout engine, so nothing overflows); "
                    "move it inside the margin or shorten it")
            elif left is not None and left < -0.5:
                res["fails"].append(
                    f"canvas text runs off the frame: '{s_ct[:44]}' starts "
                    f"{-left:.0f}px left of the frame and is CLIPPED; "
                    "move it inside the margin")

        for e in rec.get("page_errors", []):
            res["fails"].append(f"page error: {e}")
        for e in rec.get("console_errors", []):
            # A LIBRARY CONTRACT BREACH IS A FAIL, NOT A WARN (2026-08-20).
            # An AK helper that is handed an option it does not know now
            # console.errors with this prefix and then throws. The throw alone
            # is not enough: slide code legitimately wraps art calls in
            # try/catch ("form shading is a finish, never the structure"), and
            # a swallowed throw is the same silent no-op that shipped run
            # No.38's slide 05 as kraft paper and slide 07 as a cardboard
            # carton through every green gate. The message outlives the catch;
            # this is what makes it un-ignorable.
            if str(e).startswith("AK CONTRACT:"):
                res["fails"].append(f"library contract: {e}")
            # A DEADLINE DEGRADE IS A FAIL TOO (2026-10-02, run No.75). AKSDF
            # drops shadows and then AO from the row where its deadline passed,
            # so the picture carries a hard seam; No.75 reconstructed it on its
            # slide 08 and every gate passed. The message names the remedy.
            elif str(e).startswith("AK DEGRADED:"):
                res["fails"].append(f"art degraded mid-frame: {e}")
            else:
                res["warns"].append(f"console error: {e}")
        for f in rec.get("fonts_missing", []):
            sty = f.get("style", "normal")
            styd = "" if sty in ("normal", None) else f" {sty}"
            res["fails"].append(f"font not loaded: {f['family']} w{f['weight']}{styd}")
        if rec.get("body_overflow"):
            res["fails"].append("body overflow (page scrolls beyond canvas)")
        for wr in rec.get("overflow_warnings", []):
            level = res["warns"] if wr["kind"] == "tiny-text" else res["fails"]
            level.append(f"{wr['kind']}: '{wr['text'][:50]}' ({wr['detail']})")

        # DECLARED ENCODING DOES NOT READ (2026-07-29). Opt-in: a slide that
        # declares nothing is not judged here, so this can never block a deck
        # that has not adopted the contract.
        # The measured type boxes, for the message only: see _enc_type_share.
        tboxes = []
        for tn in rec.get("text_nodes", []):
            if tn.get("decorative"):
                continue
            for ln in (tn.get("lines") or [[tn.get("x"), tn.get("y"),
                                            tn.get("w"), tn.get("h")]]):
                if all(isinstance(v, (int, float)) for v in ln):
                    tboxes.append([float(v) for v in ln])
        for enc in rec.get("encodings", []):
            # AN UNPARSEABLE DECLARATION IS ITS OWN FAILURE (2026-08-29), and it
            # is reported without a prefix because the gate below never ran: see
            # declaration_unparsed().
            if enc.get("error"):
                res["fails"].append(
                    declaration_unparsed("data-encodes", enc["error"]))
                continue
            verdict, detail = encoding_reads(arr, enc, design_w, design_h,
                                             tboxes)
            if verdict == "fail":
                # THE DIRECTION CONTRACT (2026-08-08). Still not a judgment of
                # whether the encoding WORKS -- no threshold through those
                # numbers survived calibration and none has been added. This
                # fails only when the declaration cannot be checked at all, or
                # when the slide contradicts the direction it declared itself.
                res["fails"].append(f"encoding declaration is not evidence: {detail}")
            elif verdict == "warn":
                # Only an AUTHORING error warns: a declaration that does not
                # parse or names a region nobody can measure.
                res["warns"].append(f"encoding declaration unusable: {detail}")
            else:
                res.setdefault("encodings", []).append(detail)

        # DECLARED CONTACT SHADOW DOES NOT READ (2026-08-05). Opt-in like the
        # encoding contract, so a deck that declares nothing is not judged
        # here. When a slide DOES declare one, the measurement is a hard gate.
        for con in rec.get("contacts", []):
            if con.get("error"):
                res["fails"].append(
                    declaration_unparsed("data-contacts", con["error"]))
                continue
            verdict, detail = contact_reads(arr, con, design_w, design_h)
            if verdict == "fail":
                res["fails"].append("contact shadow does not read: " + detail)
            elif verdict == "warn":
                res["warns"].append("contact shadow: " + detail)
            else:
                res.setdefault("contacts", []).append(detail)
            for lvl, msg in glow_on_declaration(con, rec.get("add_glows") or []):
                res["fails" if lvl == "fail" else "warns"].append(msg)

        # A CIRCULAR RAMP POURED INTO AN ELLIPSE (2026-08-26). Not a
        # declaration check: nothing is opted into here, the drawing itself is
        # observed as it happens (render.py's GRADIENT_CLIP_HOOK_JS, which
        # states the three conditions and the two thresholds). A WARN rather
        # than a FAIL because the reading is geometric and an author may want a
        # hard edge; what is not defensible is wanting one by ACCIDENT, six
        # slides at a time, which is what run No.41 shipped into an editing
        # round. The remedy is one line and is printed with the finding.
        for gc in rec.get("gradient_clips", []):
            try:
                res["warns"].append(
                    "circular gradient poured into an ellipse at (%d,%d): the ramp "
                    "runs to r=%g and the ellipse is %gx%g, so the paint stops on "
                    "the short axis while the ramp still carries alpha %.2f "
                    "(alpha %.2f at the long axis) and leaves a hard arc%s. "
                    "Canvas has no elliptical gradient: draw a CIRCLE inside a "
                    "transform instead -- save(); translate(%d,%d); "
                    "scale(%.3f,%.3f); build the ramp on r=%g about (0,0) and "
                    "arc(0,0,%g,0,2*PI); restore()."
                    % (gc["cx"], gc["cy"], gc["r1"], gc["rx"], gc["ry"],
                       gc["a_short"], gc["a_long"],
                       "" if gc.get("n", 1) < 2 else " (%d fills like this)" % gc["n"],
                       gc["cx"], gc["cy"],
                       gc["rx"] / max(gc["rx"], gc["ry"]),
                       gc["ry"] / max(gc["rx"], gc["ry"]),
                       max(gc["rx"], gc["ry"]), max(gc["rx"], gc["ry"])))
            except Exception as e:  # a malformed record must never stop QA
                res["warns"].append("gradient-clip record unreadable (%s)" % e)

        # A RING WITH A FILLED MIDDLE (2026-09-07). render.py's gradient hook
        # states the physics and the three conditions it records on; this is
        # the verdict. Canvas paints everything inside a radial gradient's
        # INNER circle with the colour at stop 0, so a concentric ramp with
        # r0 > 0 and alpha at stop 0 draws a flat disc as well as a ring.
        #
        # FAIL when that disc is painted in an ADDITIVE composite over a
        # material share of the frame, because there is no reading of `lighter`
        # in which a constant wash across a fifth of a picture was the
        # intention: it is light added to every pixel of whatever was under it,
        # which is exactly how run No.53 erased its own terminator on seven
        # slides. Nothing is said about a flat core in source-over or multiply,
        # at any size; see the constants block for the corpus that decided that.
        # The message carries the one-line repair.
        for fc in rec.get("flat_cores", []):
            try:
                if str(fc.get("op", "")).lower() not in ADDITIVE_OPS:
                    continue
                if fc.get("a0", 0) < FLAT_CORE_ALPHA or fc.get("core_frac", 0) < FLAT_CORE_FRAC:
                    continue
                k = (fc.get("canvas_w") or (design_w * scale)) / max(1, design_w)
                msg = (
                    "a radial ramp with a filled middle at (%d,%d): "
                    "createRadialGradient with an inner radius of %g and %s at "
                    "stop 0 paints a FLAT disc of radius %g over %.0f%% of the "
                    "frame before the ring even starts, in '%s'%s. Canvas has no "
                    "annulus: every pixel inside the inner circle takes the "
                    "colour at offset 0. Build the ring out of STOPS instead -- "
                    "createRadialGradient(x,y,0, x,y,%g) with transparent at 0 "
                    "and at %.3f, the band's colour at %.3f, transparent at 1."
                    % (fc.get("cx", 0) / k, fc.get("cy", 0) / k,
                       fc.get("r0", 0), fc.get("col0", "a colour"),
                       fc.get("r0", 0), 100 * fc.get("core_frac", 0),
                       fc.get("op", "source-over"),
                       "" if fc.get("n", 1) < 2 else " (%d fills like this)" % fc["n"],
                       fc.get("r1", 0),
                       max(0.0, fc.get("r0", 0) - 8) / max(1e-6, fc.get("r1", 1)),
                       fc.get("r0", 0) / max(1e-6, fc.get("r1", 1))))
                res["fails"].append(msg)
            except Exception as e:
                res["warns"].append("flat-core record unreadable (%s)" % e)

        # A LAYER OF LIGHT MAY NOT END IN MID-AIR (2026-09-26). render.py's
        # LIT_EDGE_HOOK_JS measured where an additive draw's painted light
        # stops; the shipped render decides whether anyone can see it. A WARN:
        # the reading is exact at the brush and confirmed on the pixels, but an
        # author MAY want a hard edge of light. What it points at cost run No.69
        # its craft cycle, a lamp glow ending at x 492 in the thumb that every
        # gate passed. What the hook could not look at is said out loud, one
        # line each, because a check that goes quiet when it can't see is how a
        # gap ships.
        lit_gaps = (
            ("lit_edges_capped",
             "lit-edge check skipped %d additive drawImage call(s) or seam(s) past its "
             "budget (16 measured draws onto on-page canvases and 24 onto off-page "
             "ones, a bitmap of at most 17.5 million pixels and sixteen 2x canvases' worth "
             "of readback per slide, eight measured draws of that size, 24 seams per slide), so "
             "a layer's edge may not have been examined. Composite sprites onto one offscreen layer and draw that "
             "once, or check the additive layers by eye at thumb"),
            ("lit_edges_unplaced",
             "lit-edge check can't place %d measurement(s) exactly on the picture: "
             "the canvas or an ancestor is rotated, skewed, mirrored, on an offset "
             "path, filtered or reflected in CSS (which can paint the seam somewhere "
             "else), clipped, masked or cropped by an ancestor's overflow inside the "
             "frame (which can cut its light where the canvas did not stop painting "
             "it), the canvas uses an object-fit other than fill, "
             "or a seam "
             "shorter than the hook kept when it measured the draw spans 40 design "
             "px at the size the canvas is finally shown. Check that canvas's "
             "additive layers by eye at thumb"),
            ("lit_edges_frames",
             "lit-edge check does not look inside frames, and %d visible iframe(s) "
             "in this slide were not examined. Check any additive layers in them by "
             "eye at thumb"),
            ("lit_edges_readback",
             "lit-edge check could not read back %d additive draw(s): the browser "
             "refused the canvas's pixels (a tainted canvas) or the measurement "
             "failed, so those layers were not examined. Check them by eye at thumb"),
        )
        if "lit_edges_readback" not in rec:
            # a record kept from a render made before this check existed (a
            # partial --only re-render keeps the others) never ran it; saying
            # nothing would read as a clean pass (Codex, PR #403)
            res["warns"].append("lit-edge check did not run on this slide: its render "
                                "record predates the check (a partial --only re-render "
                                "keeps older records). Re-render the slide")
        for key, text in lit_gaps:
            n = rec.get(key) or 0
            if key == "lit_edges_readback" and n < 0:
                res["warns"].append("lit-edge check could not collect its records "
                                    "from the page, so no additive layer was examined")
            elif n > 0:
                res["warns"].append(text % int(n))
        lit_lum = lit_luminance(arr) if rec.get("lit_edges") else None
        for le in rec.get("lit_edges", []):
            try:
                runs = lit_edge_runs(arr, le, design_w, lit_lum)
                if runs is None:
                    # a record the picture can't be sampled along is a gap, not
                    # a pass (Codex, PR #403)
                    res["warns"].append(
                        "lit-edge check could not measure the picture along a seam the "
                        "hook recorded at %s %.0f (its %s edge): there is no room for "
                        "its sampling bands there. Check that edge by eye at thumb"
                        % ("y" if le.get("side") in ("top", "bottom") else "x",
                           float(le.get("at", 0)), le.get("side", "?")))
                    continue
                if not runs:
                    continue
                axis = "y" if le.get("side") in ("top", "bottom") else "x"
                along = "x" if axis == "y" else "y"
                where = "; ".join("%.1f-level step for %.0f design px (%s %.0f to %.0f)"
                                  % (med, n, along, a0, a1) for n, med, a0, a1 in runs)
                res["warns"].append(
                    "a layer of light ends in mid-air: the light an additive (%s) "
                    "drawImage painted stops at %s %.0f (its %s edge) within a pixel "
                    "(up to %.3f of full just inside, nothing just outside), and the "
                    "final picture shows a straight %s. Light has no edge of its own. "
                    "Make the layer span the frame, or feather its border to zero "
                    "(multiply the ramp by a smoothstep over the last 150 px or more on "
                    "every side that lands inside the frame), and re-render."
                    % (le.get("op", "?"), axis, float(le.get("at", 0)), le.get("side", "?"),
                       float(le.get("lit_max", 0)), where))
            except Exception as e:  # a malformed record must never stop QA
                res["warns"].append("lit-edge record unreadable (%s)" % e)

        # A FULL-FRAME PATH THROWN AWAY (2026-09-09). render.py's clip hook
        # states the idiom and what it records; this is the verdict. The cost of
        # missing it is silence: run No.54 lost the cast shadows of four slides
        # to one refactor and every render looked plausible, because a missing
        # shadow is an absence and not an artefact.
        for pd in rec.get("path_discards", []):
            try:
                k = (pd.get("canvas_w") or (design_w * scale)) / max(1, design_w)
                box = ("(%d,%d) %dx%d design px"
                       % (pd.get("x0", 0) / k, pd.get("y0", 0) / k,
                          (pd.get("x1", 0) - pd.get("x0", 0)) / k,
                          (pd.get("y1", 0) - pd.get("y0", 0)) / k))
                where = pd.get("discarded_at") or "?"
                built = pd.get("built_at") or "?"
                if pd.get("full"):
                    res["fails"].append(
                        "a full-frame path was thrown away before anything painted "
                        "it: the path was open at %s when %s called beginPath(), "
                        "which discards it. The path was %d subpath(s) and one of "
                        "them covered the whole frame, %s. That is the attached-cast "
                        "idiom losing its outer rect -- beginPath(); rect(0,0,W,H); "
                        "<outline>; clip('evenodd') reserves everything EXCEPT the "
                        "object, and without the rect the clip becomes the object, "
                        "so the cast is drawn inside it where the object's own fill "
                        "hides it. A geometry helper contributes a subpath and never "
                        "opens its own path: delete the beginPath() at %s, or build "
                        "the frame rect AFTER calling the helper."
                        % (built, where, pd.get("n", 0), box, where))
                else:
                    res["warns"].append(
                        "a path was built and thrown away unpainted: %s built %d "
                        "subpath(s), largest %s, and %s called beginPath() before "
                        "any fill, stroke or clip. Nothing was drawn from it. Either "
                        "paint it or stop building it -- and if a helper is doing "
                        "the discarding, see the full-frame case: a helper contributes "
                        "a subpath and never calls beginPath()."
                        % (built, pd.get("n", 0), box, where))
            except Exception as e:
                res["warns"].append("path-discard record unreadable (%s)" % e)

        # AN EVEN-ODD RESERVE THAT IS INSIDE AGAIN (2026-09-09). Same hook. The
        # rects are the ones render.py kept after excluding the outer shape by
        # area, so this is comparing holes against holes. Deduped by geometry
        # and call site, because a reserve helper is normally called once per
        # art layer and would otherwise say the same thing seven times.
        seen_ov = {}
        for eo in rec.get("evenodd_ops", []):
            try:
                k = (eo.get("canvas_w") or (design_w * scale)) / max(1, design_w)
                for ov in eo.get("overlaps", []):
                    if (ov["iw"] / k < EVENODD_MIN_OVERLAP
                            or ov["ih"] / k < EVENODD_MIN_OVERLAP):
                        continue
                    key = (eo.get("at") or "?", ov["ax"], ov["ay"], ov["aw"],
                           ov["ah"], ov["bx"], ov["by"], ov["bw"], ov["bh"])
                    if key in seen_ov:
                        continue
                    seen_ov[key] = (eo, ov, k)
            except Exception as e:
                res["warns"].append("even-odd record unreadable (%s)" % e)
        for i, (eo, ov, k) in enumerate(seen_ov.values()):
            if i >= EVENODD_MAX_WARNS:
                res["warns"].append(
                    "even-odd reserve: %d more overlapping pair(s) on this slide, "
                    "same cause" % (len(seen_ov) - EVENODD_MAX_WARNS))
                break
            res["warns"].append(
                "two boxes reserved out of the same even-odd %s overlap, so the "
                "reserve is not reserved where they touch: (%d,%d) %dx%d and "
                "(%d,%d) %dx%d share %dx%d design px, at %s. Under even-odd a "
                "region covered by the outer shape plus TWO rects has three "
                "crossings, which is odd, which is inside again, and the art "
                "paints straight back into the gap between the two elements. "
                "Even-odd can't express 'everything except these boxes' when the "
                "boxes overlap. Draw the art to a scratch canvas and punch the "
                "boxes out with globalCompositeOperation='destination-out', which "
                "is order-independent, or merge the two rects into one. If the "
                "shared strip is only the padding you inflated each box by and "
                "the elements themselves do not touch, this is harmless."
                % (eo.get("op", "clip"),
                   ov["ax"] / k, ov["ay"] / k, ov["aw"] / k, ov["ah"] / k,
                   ov["bx"] / k, ov["by"] / k, ov["bw"] / k, ov["bh"] / k,
                   ov["iw"] / k, ov["ih"] / k, eo.get("at") or "?"))

        # DECLARED ART THAT NEVER REACHED THE SLIDE (2026-08-25). Opt-in like
        # the contracts above, and like them the FAIL is the slide
        # contradicting its own declaration: it says it drew a feature at a
        # rect, and the render says the rect is flat or buried. See
        # motif_survives() for the two instruments and their limits.
        # A MARK'S SIZE IS NOT ITS VISIBILITY (2026-09-05). render.py turns an
        # assertion's `at` into the same evidence record a motif produces, so
        # the two instruments below judge both. The only difference is what the
        # message calls the thing, because the repair is a different one: a
        # buried motif usually wants the plate moved, and a buried assertion
        # subject usually wants the MARK moved to rag it can be seen on.
        for mo in rec.get("motifs", []):
            from_assert = bool(mo.get("from_assert"))
            surface = "an assertion's `at`" if from_assert else "window.__akMotifs"
            if mo.get("error"):
                res["fails"].append(declaration_unparsed(surface, mo["error"]))
                continue
            verdict, detail = motif_survives(arr, mo, design_w, design_h)
            if verdict == "fail":
                res["fails"].append(
                    ("the mark an assertion declares does not reach the slide: "
                     if from_assert else
                     "declared motif does not reach the slide: ") + detail)
            elif verdict == "warn":
                res["warns"].append(("assert clearance: " if from_assert
                                     else "motif: ") + detail)
            else:
                res.setdefault("motifs", []).append(detail)

        # A DECLARATION ON THE WRONG SURFACE (2026-08-27). render.py enumerates
        # the near misses: a body-attribute contract written as a window global
        # or the reverse. This is a FAIL and not a warn because the damage it
        # does is INVISIBLE. Every opt-in gate above reads "no declaration" and
        # "nothing to judge" as the same thing, so a slide that declares on the
        # wrong surface switches its own gate off and the row still prints PASS.
        # Run No.42 shipped three slides that way and only found out by hand.
        # AND THE SAME CHECK, RUN ON ITSELF. The first cut of this gate was
        # INERT: render.py copies the in-page result into the report through an
        # explicit key list, the new field was not on it, and qa.py read an
        # empty default forever. So a report that is otherwise from this engine
        # (its text nodes carry `full`, added the same day) and yet carries no
        # declaration_misses key at all has lost the field in transit, and that
        # is reported rather than passed.
        if rec.get("declaration_misses") is None and \
                any("full" in t for t in rec.get("text_nodes", [])):
            res["fails"].append(
                "the declaration-surface scan is missing from this render "
                "report, so nothing checked whether this slide declared on the "
                "surface the engine reads. Re-render with a current render.py")
        for dm in rec.get("declaration_misses", []):
            if dm.get("error"):
                res["fails"].append(
                    declaration_unparsed("the declaration-surface scan",
                                         dm["error"]))
                continue
            res["fails"].append(
                "declaration on the wrong surface: this slide sets %s, and the "
                "engine never reads it. The contract is %s (%s), so the gate it "
                "feeds ran on nothing and reported nothing. Move the declaration."
                % (dm.get("found"), dm.get("want"), dm.get("how")))

        # A MARK ON A MEASURED AXIS (2026-08-16). Opt-in like the two probes
        # above: a slide that declares no scale is not judged here. When one IS
        # declared, an undeclared mark in its band is a hard fail, because the
        # reader measures it whether or not the studio meant them to. See
        # axis_census() for the calibration and for its stated limit.
        for sc in rec.get("scales", []):
            if sc.get("error"):
                res["fails"].append(
                    declaration_unparsed("data-scale", sc["error"]))
                continue
            verdict, detail = axis_census(arr, sc, design_w, design_h)
            if verdict == "fail":
                res["fails"].append("a mark on a measured axis: " + detail)
            elif verdict == "warn":
                res["warns"].append("axis census: " + detail)
            else:
                res.setdefault("scales", []).append(detail)

        # THE INK LAW (2026-09-12). Opt-in per frame like the axis census, and
        # for the same reason: a slide that declares no law is not judged. The
        # deck-level consistency warn below is what keeps opting in from being
        # something a repair round can quietly drop on one frame.
        for level, msg in ink_law(arr, rec, scale):
            if level == "fail":
                res["fails"].append("ink law: " + msg)
            else:
                res["warns"].append("ink law: " + msg)
        if ink_declared_any and not (rec.get("ink_law") or []):
            res["warns"].append(
                "ink law: this frame declares no data-ink while %d other frame(s) "
                "in this deck do. A law that holds on eight frames and is "
                "unchecked on the ninth is how run No.57 shipped its third frame "
                "with zero pixels of the ink its own state table promised"
                % ink_declared_n)

        # LEADER LANDS ON NOTHING (2026-08-07). Opt-in, and pure arithmetic on
        # two declared points, so it cannot false-positive on an undeclared
        # slide or on art it cannot understand. See LEADER_LAND_PX for why the
        # measurement is a declaration and not a pixel test.
        for ld in rec.get("leaders", []):
            verdict, detail = leader_lands(ld)
            if verdict == "fail":
                res["fails"].append("leader lands on nothing: " + detail)
            elif verdict == "warn":
                res["warns"].append("leader declaration unusable: " + detail)
            else:
                res.setdefault("leaders", []).append(detail)

        # THE READING END OF THE LEADER (2026-08-14). The check above proves the
        # line reaches its feature; this one proves it reaches its WORDS, which
        # is the end run No.33 shipped empty three times through a PASS. See
        # leader_labelled() for the contract and for the canvas limit.
        if rec.get("leaders"):
            lboxes = []
            for t in rec.get("text_nodes", []):
                lboxes.append({"x": t["x"], "y": t["y"], "w": t["w"], "h": t["h"],
                               "norm": _norm_label(t.get("text"))})
            cstrings = [_norm_label(c.get("text"))
                        for c in rec.get("canvas_text", [])]
            for ld in rec["leaders"]:
                verdict, detail = leader_labelled(ld, lboxes, cstrings)
                if verdict == "fail":
                    res["fails"].append("leader carries no label: " + detail)
                elif verdict == "warn":
                    res["warns"].append("leader label unverifiable: " + detail)
                else:
                    res.setdefault("leaders", []).append(detail)

        # MAPS MUST BE GEOGRAPHICALLY CORRECT (owner, 2026-12-09). A map put
        # Nikiski on the wrong shore of Cook Inlet. Every labeled place on a
        # slide that draws geography comes from assets/geo/ak-gazetteer.json
        # (USGS GNIS) through the slide's declared projection, see
        # scripts/geo_check.py deck_problems for the contract.
        for msg in geo_check_module().deck_problems(rec):
            res["fails"].append("map: " + msg)

        # AND HOW FAR THE LINE REACHES (2026-09-18). Both checks above are about
        # the leader's ENDS; this one is about the MARK. Run No.62's slide 02
        # passed both with a 1,020 px hairline that read as a plotted route. See
        # LEADER_SPAN_FAIL for the two measured spans behind the thresholds.
        for ld in rec.get("leaders", []):
            verdict = leader_span(ld)
            if verdict is None:
                continue
            level, detail = verdict
            if level == "fail":
                res["fails"].append("leader is drawn as a feature: " + detail)
            elif level == "warn":
                res["warns"].append("leader reaches across the frame: " + detail)
            else:
                res.setdefault("leaders", []).append(detail)

        # BLOCK SET MORE LINES THAN IT DECLARED (2026-08-12). Not opt-in: the
        # declaration is the maxLines argument already present in every
        # AK.fitText call. See fit_holds() for why fit:false cannot false-fail.
        for ft in rec.get("fits", []):
            verdict, detail = fit_holds(ft)
            if verdict == "fail":
                res["fails"].append("declared maxLines exceeded: " + detail)
            elif verdict == "warn":
                res["warns"].append("fit record unusable: " + detail)
            else:
                res.setdefault("fits", []).append(detail)

        # PRINTED NUMBER DISAGREES WITH THE GEOMETRY (2026-08-12). Opt-in, and
        # arithmetic on two numbers the slide itself supplied, so it can never
        # speak about a slide that declares nothing. See assert_holds().
        for a in rec.get("asserts", []):
            verdict, detail = assert_holds(a)
            if verdict == "fail":
                res["fails"].append("self-assertion failed: " + detail)
            elif verdict == "warn":
                res["warns"].append("assertion declaration unusable: " + detail)
            else:
                res.setdefault("asserts", []).append(detail)

            # A DECLARED MARK THAT NEVER PAINTED (2026-08-31). The arithmetic
            # above counts centres inside the frame; this counts INK at those
            # centres in the composited png, which is the half run No.46's
            # slide 03 shipped six of eight through. Returns None and says
            # nothing at all unless the assertion carried probeable centres.
            # See marks_reach_frame() for the cohort-relative calibration and
            # for the three ways it can miss (all false negatives).
            mv = marks_reach_frame(arr, a, design_w, design_h)
            if mv:
                verdict, detail = mv
                if verdict == "fail":
                    res["fails"].append("declared marks missing from the frame: "
                                        + detail)
                elif verdict == "warn":
                    res["warns"].append("declared marks: " + detail)
                else:
                    res.setdefault("asserts", []).append(detail)

            # A SCATTER THAT IS SECRETLY A SHAPE (2026-09-04). The two checks
            # above ask how many marks there are and whether they painted. This
            # asks WHERE they landed, and only of a slide that declared
            # `dispersed: true`, which is the claim that their positions carry
            # nothing but extent. See marks_disperse() for the calibration.
            dv = marks_disperse(a)
            if dv:
                verdict, detail = dv
                if verdict == "fail":
                    res["fails"].append("declared scatter drew a shape: " + detail)
                elif verdict == "warn":
                    res["warns"].append("declared scatter: " + detail)
                else:
                    res.setdefault("asserts", []).append(detail)

        # SVG LABEL OFF ITS OWN PLATE (2026-07-29). render.py measures every
        # SVG <text> against the <rect> painted under it. A label that spills
        # past its knockout is not a style choice: the plate exists precisely
        # because the artwork behind it cannot carry type, so every pixel that
        # escapes lands on unreadable ground, and a chip's border rule ends up
        # drawn through a letterform. 2px of tolerance absorbs subpixel bbox
        # rounding; anything past that is the arithmetic being wrong.
        for sp in rec.get("svg_plates", []):
            cov = sp.get("covered_px")
            dom = sp.get("dom_cover_frac") or 0
            if (cov and cov[0] > 4 and cov[1] > 2) or dom > 0.15:
                what = (f"a {cov[0]}x{cov[1]}px opaque rect" if cov
                        else f"an opaque DOM block over {dom:.0%} of its width")
                msg = (f"svg label painted over: '{sp['text'][:40]}' has "
                       f"{what} drawn on top of it")
                if sp.get("overlap_ok"):
                    res["warns"].append(msg + " [marked data-overlap-ok]")
                elif sp.get("decorative"):
                    res["warns"].append(msg + " [decorative]")
                else:
                    res["fails"].append(msg)
            if sp["overrun_px"] <= 2:
                continue
            o = sp["over"]
            sides = ", ".join(f"{k} {v}px" for k, v in o.items() if v > 2)
            msg = (f"svg label off its plate: '{sp['text'][:40]}' spills {sides}"
                   f" (worst {sp['overrun_px']}px)")
            if sp.get("overlap_ok"):
                res["warns"].append(msg + " [marked data-overlap-ok]")
            elif sp.get("decorative"):
                res["warns"].append(msg + " [decorative]")
            else:
                res["fails"].append(msg)

        # text-on-text overprint (the class of defect no other gate sees).
        # data-overlap-ok marks DELIBERATE layering (e.g., a chip on an
        # opaque plate crossing a display line box): demoted to WARN so the
        # pixel critics still judge it.
        #
        # DECORATIVE IS NOT A LICENCE TO OVERPRINT (2026-09-03, run No.49).
        # data-decorative used to demote a collision to a WARN as well, and
        # No.49 spent two scoring rounds on that gap: slide 06's estimate label
        # under a decorative shot log at 39% overprint, then slide 05's shot log
        # printed on the page counter's own baseline. Both times this gate said
        # WARN, both times the run shipped a round on a green machine gate, and
        # both times the scorer capped the score, because the RUBRIC's hard fail
        # for overlapping text has no decorative exemption. Two instruments
        # disagreeing about the same pixels is a blind spot, not a tolerance,
        # and the rubric is the one that stops a ship.
        #
        # What data-decorative actually means is "do not judge this as primary
        # copy" -- it exempts a slug from the 24px floor and the contrast and
        # unsized-type checks above, and it should. It has never meant "this
        # type may be printed through other type". The attribute for deliberate
        # layering already exists, is a different attribute, and still demotes:
        # data-overlap-ok. So a decorative party is now reported in the message
        # and changes nothing about the verdict.
        tnodes = rec.get("text_nodes", [])
        dom_hits = text_collisions(tnodes)
        for i, j, ratio in dom_hits:
            a, b = tnodes[i], tnodes[j]
            dec = [n["text"][:24] for n in (a, b) if n.get("decorative")]
            msg = (f"text collision ({ratio:.0%} overprint): "
                   f"'{a['text'][:36]}' x '{b['text'][:36]}' "
                   f"near {max(a['x'], b['x'])},{max(a['y'], b['y'])}")
            if a.get("overlap_ok") or b.get("overlap_ok"):
                res["warns"].append(msg + " [marked data-overlap-ok]")
            else:
                if dec:
                    msg += (" [data-decorative on %d of the pair, which exempts "
                            "it from the type floors and NOT from this: mark "
                            "data-overlap-ok if the layering is deliberate]"
                            % len(dec))
                res["fails"].append(msg)

        # TWO STRINGS ON ONE LINE, SHARING A COLUMN (2026-09-07). The area test
        # above and this one are complementary: that one catches a block
        # printed THROUGH another block, this one catches the ends of two
        # strings meeting on one baseline, which is the shape that capped two
        # of run No.53's five scoring rounds and which no proportional test can
        # see. Same verdict as the area test, same demotion on
        # data-overlap-ok, and data-decorative exempts nothing here either.
        # Reported once per pair: a pair the area test already failed is not
        # said twice.
        said = {(i, j) for i, j, _ in dom_hits}
        for i in range(len(tnodes)):
            a = tnodes[i]
            a_anc = set(a.get("anc") or [])
            for j in range(i + 1, len(tnodes)):
                if (i, j) in said:
                    continue
                b = tnodes[j]
                if i in (b.get("anc") or []) or j in a_anc:
                    continue
                hit = same_line_overprint(
                    a.get("lines") or [[a["x"], a["y"], a["w"], a["h"]]],
                    b.get("lines") or [[b["x"], b["y"], b["w"], b["h"]]])
                if not hit:
                    continue
                ix, iy, ab, bb = hit
                msg = ("text on one line sharing a column: '%s' x '%s' share "
                       "%.0fpx of column and %.0fpx of line height at "
                       "(%.0f,%.0f) and (%.0f,%.0f) -- the ends of two strings "
                       "on one baseline, which is legible in neither. Place the "
                       "second from the MEASURED width of the first rather than "
                       "from a constant, and assert the gap"
                       % (a["text"][:36], b["text"][:36], ix, iy,
                          ab[0], ab[1], bb[0], bb[1]))
                if a.get("overlap_ok") or b.get("overlap_ok"):
                    res["warns"].append(msg + " [marked data-overlap-ok]")
                else:
                    res["fails"].append(msg)

        # AND BOTH TESTS ON CANVAS TYPE, WHICH HAD NEITHER (2026-09-07).
        # render.py now measures every fillText's ink box, so canvas strings can
        # be intersected exactly like DOM line boxes. Two guards, both to keep
        # honest drawing silent: only strings on the SAME canvas are compared,
        # since two canvases have a stacking order this cannot see, and
        # IDENTICAL strings never collide with each other, because drawing the
        # same text twice is how this house does a halo, a knockout and a weight
        # pass. It cannot see a string a later fill painted over or a clearRect
        # erased; those read as overprint, which is what the pixels would show
        # if nothing covered them.
        cts = rec.get("canvas_text", [])
        kdev = scale
        for c in cts:
            if c.get("canvas_w"):
                kdev = c["canvas_w"] / max(1, design_w)
                break
        cboxes = canvas_text_boxes(cts, max(1e-6, kdev))
        for u in range(len(cboxes)):
            iu, tu, bu = cboxes[u]
            for v in range(u + 1, len(cboxes)):
                iv, tv, bv = cboxes[v]
                if cts[iu].get("canvas_id") != cts[iv].get("canvas_id"):
                    continue
                if tu == tv:
                    continue
                ix = min(bu[0] + bu[2], bv[0] + bv[2]) - max(bu[0], bv[0])
                iy = min(bu[1] + bu[3], bv[1] + bv[3]) - max(bu[1], bv[1])
                area = min(bu[2] * bu[3], bv[2] * bv[3])
                ratio = (ix * iy) / area if (ix > 8 and iy > 8 and area > 0) else 0.0
                line = same_line_overprint([bu], [bv])
                if ratio < 0.30 and not line:
                    continue
                res["fails"].append(
                    "canvas text collision (%s): '%s' x '%s'. The first spans x "
                    "%.0f to %.0f and the second x %.0f to %.0f, sharing the "
                    "line band y %.0f to %.0f, in design px. Canvas has no "
                    "layout engine, so neither string knows the other is there: "
                    "place the later one from the MEASURED width of the first "
                    "(ctx.measureText) rather than from a constant, and assert "
                    "the gap with window.__akAssert"
                    % ("%.0f%% overprint" % (100 * ratio) if ratio >= 0.30
                       else "%.0fpx of shared column on one line" % line[0],
                       tu[:36], tv[:36], bu[0], bu[0] + bu[2], bv[0], bv[0] + bv[2],
                       min(bu[1], bv[1]), max(bu[1] + bu[3], bv[1] + bv[3])))

        # AND CANVAS TYPE AGAINST DOM TYPE, THE PAIR NOTHING COULD SEE
        # (2026-09-13, run No.58). Three collision tests existed and all three
        # compared like with like: DOM against DOM, canvas against canvas. The
        # pair that actually ships is MIXED, because this house draws its
        # instrument labels on canvas and its copy in the DOM, and the two
        # never know about each other at all. Run No.58 drew '100 MW' rotated
        # on the megawatt rail of slide 02, moved a DOM unit guard out of its
        # column in round one, moved it back in round two, wrote REPAIRED in
        # the build reconciliation, and shipped the deck's defining number
        # destroyed. qa.py's own warning said it: "its POSITION is not
        # confirmed, because a canvas string has no line box". Every gate was
        # green; the SCORER caught it by eye and capped 7.55 to 6.9.
        #
        # Same two verdicts as the DOM pair and the canvas pair, so nothing new
        # is being judged: 30 percent of the smaller ink area overprinted, or
        # the ends of two strings meeting on one line. Two guards keep honest
        # drawing silent. IDENTICAL strings are never compared, because drawing
        # the same text on canvas behind the same text in the DOM is a halo.
        # And the same-line test runs only on AXIS-ALIGNED strings, where a
        # bounding box IS the ink; a rotated string is judged on its polygon
        # alone, which is the geometry and not an approximation of it.
        # It cannot see a canvas string a later fill covered, exactly as the
        # canvas pair cannot; that reads as overprint, which is what the pixels
        # would show if nothing covered it.
        for hit in canvas_dom_overprints(cts, rec.get("canvases"),
                                         max(1e-6, kdev), tnodes):
            msg = (
                "canvas type through DOM type (%s): the drawn string '%s' "
                "crosses '%s'. The canvas ink spans x %.0f to %.0f, y %.0f to "
                "%.0f in design px%s; the DOM line's em box is %.0f,%.0f "
                "%.0fx%.0f, and they share %.0f square px of ink. Neither "
                "knows the other is there, because one has a line box and the "
                "other is paint. Move the DOM block clear of that column, or "
                "place the drawn string from the block's measured rect "
                "(getBoundingClientRect) and assert the gap with "
                "window.__akAssert"
                % (hit["why"], hit["canvas_text"][:36], hit["dom_text"][:36],
                   hit["aabb"][0], hit["aabb"][0] + hit["aabb"][2],
                   hit["aabb"][1], hit["aabb"][1] + hit["aabb"][3],
                   "" if hit["aligned"] else " (rotated; judged on its quad)",
                   hit["em"][0], hit["em"][1], hit["em"][2], hit["em"][3],
                   hit["ink"]))
            if hit["overlap_ok"]:
                res["warns"].append(msg + " [marked data-overlap-ok]")
            else:
                res["fails"].append(msg)

        # WHERE THE DISPLAY TYPE BROKE, AND WHETHER IT BROKE WITH THE SENSE
        # (2026-09-13). See ragged_lines() above. Reported per block, worst
        # first, with the WORD to break before, because a finding that names
        # the repair is the one that gets repaired in round one.
        for node in tnodes:
            if node.get("decorative"):
                continue
            hits = ragged_lines(node)
            if not hits:
                continue
            lt = node.get("line_text") or []
            for idx, word, why in hits[:3]:
                nxt = (lt[idx + 1] if idx + 1 < len(lt) else "").split(" ")[0]
                res["warns"].append(
                    "ragged display line: line %d of %d in '%s' ends '%s' -- %s. "
                    "It reads at %gpx, so the break is the first thing a feed "
                    "sees. Author the break with <br> before '%s' (AK.fitText "
                    "honours an authored <br> and soft-wraps everything else), "
                    "or shorten the line"
                    % (idx + 1, len(lt), (node.get("full") or node.get("text") or "")[:44],
                       word, why, node.get("font_px"), nxt or "the next word"))

        # TYPE NOBODY SIZED (2026-08-21). render.py reports, per text element,
        # whether ANY author font-size applies anywhere on its ancestor chain
        # (inline style, SVG presentation attribute, or a matching rule in a
        # readable stylesheet). When none does, Chromium's user-agent stylesheet
        # and the 16px initial value chose the size, which is never a decision
        # anyone in this studio made. It is a FAIL rather than a warn for the
        # same reason declared maxLines is: the author's own file says nothing,
        # and there is no number here to tune. See the render.py block for the
        # run No.39 defect it exists for. When a stylesheet could not be read,
        # an author rule could be hiding in it, so the finding drops to a WARN
        # and says which half of the check went blind rather than passing
        # quietly.
        blind = int(rec.get("css_unreadable") or 0)
        if blind:
            res["warns"].append(
                "%d stylesheet(s) on this slide could not be read, so the "
                "unsized-type check is partially blind: an author font-size "
                "rule may exist that this can't see" % blind)

        # TEXT UNDER CANVAS INK (2026-10-16, weekly pass). render.py's
        # canvas_over probe reads, at sample points on each line box, the
        # pixel of every <canvas> stacked ABOVE the text. Run No.88 shipped the
        # wordmark, the counter and the site line under a z-index 1 art canvas
        # on all nine frames of round 1 with every gate green; see the
        # render.py block. Decorative nodes are judged too, because a fixture
        # is decorative to the type checks and still has to be in the picture,
        # but only when the mark is GONE (CANVAS_OVER_DECOR_FAIL of its
        # points), so art deliberately overlapping a ghost numeral stays legal.
        for node in rec.get("text_nodes", []):
            co = node.get("canvas_over")
            if not co:
                continue
            frac, worst = float(co.get("frac") or 0), float(co.get("worst_line") or 0)
            dec = bool(node.get("decorative"))
            label = (node.get("full") or node.get("text") or "")[:40]
            where = "<canvas %s>%s" % (co.get("by", "?"), (" at z-index %s" % co["z"])
                                       if co.get("z") not in (None, "", "auto") else "")
            msg = ("text under canvas ink: %s'%s' has %d%% of its sampled line box "
                   "(worst line %d%%) under opaque pixels of %s stacked above it"
                   % ("decorative fixture " if dec else "", label, round(100 * frac),
                      round(100 * worst), where))
            if dec:
                hard, soft = frac >= CANVAS_OVER_DECOR_FAIL, frac >= CANVAS_OVER_DECOR_WARN
            else:
                hard, soft = worst >= CANVAS_OVER_FAIL, worst >= CANVAS_OVER_WARN
            fix = (", so it is in the DOM and not in the picture -- give the text position "
                   "and a z-index above the canvas, or lower the canvas")
            if hard and not node.get("overlap_ok"):
                res["fails"].append(msg + fix)
            elif hard:
                res["warns"].append(msg + fix + " [marked data-overlap-ok]")
            elif soft:
                res["warns"].append(msg + " -- pixel critic verify the covered glyphs are "
                                    "meant to be covered; a z-index above the canvas uncovers them")
            # judged per LINE like coverage: one wholly unreadable line of a long block is the warn (Codex, PR #438)
            elif (float(co.get("worst_unverified_line") or 0) >= 0.5
                  or int(co.get("unverified") or 0) * 2 >= int(co.get("points") or 1)):
                res["warns"].append(
                    "canvas over text, unverified: '%s' has %s canvas stacked above "
                    "most of its sampled points and the canvas pixels could not be "
                    "read (tainted, transferred, or mapped through a transform, mask, "
                    "clip-path, padding or border), so whether it is covered is "
                    "unknown -- pixel critic verify" % (label, where))

        for node in rec.get("text_nodes", []):
            if node.get("decorative"):
                continue
            primary = node["font_px"] >= 30
            if node.get("unsized"):
                msg = (
                    "type nobody sized: <%s> '%s' renders at %gpx and NO author "
                    "font-size applies anywhere on its ancestor chain, so the "
                    "browser's own stylesheet picked that size (an unstyled "
                    "root is 16px; a heading is a multiple of it). This is the "
                    "run No.39 slide 07 defect, a display headline typeset at "
                    "the UA default 24px that cleared every gate here because "
                    "24px collides with nothing and reads fine at full size, "
                    "and dissolved at the 432px feed width. Set the size in "
                    "CSS, or call AK.fitText on it and make sure the slide "
                    "actually loads aktype.js"
                    % (node.get("tag") or "?", node["text"][:40], node["font_px"]))
                if blind:
                    res["warns"].append(msg + " [unverifiable: unreadable stylesheet]")
                else:
                    res["fails"].append(msg)
            if (node["x"] < args.safe_margin - 8 or node["y"] < args.safe_margin - 8 or
                    node["x"] + node["w"] > design_w - args.safe_margin + 8 or
                    node["y"] + node["h"] > design_h - args.safe_margin + 8):
                res["warns"].append(
                    f"outside safe zone: '{node['text'][:40]}' at {node['x']},{node['y']} "
                    f"{node['w']}x{node['h']} (margin {args.safe_margin}px)")
            # TEXT UNDER AN OPAQUE PLATE (2026-07-26). render.py's occlusion
            # probe reports the largest patch of a line box that a foreign
            # OPAQUE element provably paints over (paint order confirmed with
            # elementsFromPoint). text_collisions() cannot see this: it
            # compares glyph line boxes, and a padded plate's BACKGROUND is
            # not a line box, so the 2026-07-26 S06 DEAD plate covering the
            # bottom third of a subtitle scored 0.21 against the 0.30 overlap
            # ratio and shipped through two scoring cycles of PASS. Covered
            # type is never a style choice; data-overlap-ok demotes it to WARN
            # so a deliberate layering stays the author's call.
            occ = node.get("occluded")
            if occ:
                ow, oh = occ.get("w", 0), occ.get("h", 0)
                if ow >= OCC_FAIL_W and oh >= OCC_FAIL_H:
                    msg = (f"text under an opaque plate: '{node['text'][:40]}' has a "
                           f"{ow}x{oh}px patch ({occ.get('frac', 0):.0%} of the line box) "
                           f"painted over by .{occ.get('by', '?')}"
                           + (f" '{occ['by_text'][:24]}'" if occ.get("by_text") else "")
                           + " -- move the plate, move the type, or knock the plate out")
                    if node.get("overlap_ok"):
                        res["warns"].append(msg + " [marked data-overlap-ok]")
                    else:
                        res["fails"].append(msg)
                elif ow >= OCC_WARN_W and oh >= OCC_WARN_H:
                    res["warns"].append(
                        f"opaque plate grazing text: '{node['text'][:40]}' has a "
                        f"{ow}x{oh}px patch covered by .{occ.get('by', '?')} -- "
                        f"pixel critic verify no glyph is cut")

            ratio = contrast_estimate(arr, node, scale)
            if ratio is not None:
                if primary and ratio < 2.0:
                    res["fails"].append(f"contrast ~{ratio:.1f} on '{node['text'][:40]}' (est.)")
                elif ratio < 3.5:
                    res["warns"].append(f"low contrast ~{ratio:.1f} on '{node['text'][:40]}' (est.)")
            # WORST-POINT contrast (2026-07-31). The line above averages the
            # background over the whole box, which passes a line whose lit end is
            # unreadable. This measures the rubric's actual rule.
            wcells = []
            wc = contrast_worst_cell(arr, node, scale, wcells)
            if wc is not None and (ratio is None or wc < ratio - 0.15):
                # WHICH cells are the bad ones, before the generic advice: see
                # _reserve_shape_hint() for the run No.55 defect it names.
                shape = _reserve_shape_hint(wcells)
                if primary and wc < WORST_FAIL:
                    res["fails"].append(
                        f"contrast {wc:.1f} at WORST POINT on '{node['text'][:40]}' "
                        f"(box mean reads {ratio:.1f}) -- the ground under this line "
                        f"is graded; give it a reserve or move it" + shape)
                elif wc < WORST_WARN:
                    res["warns"].append(
                        f"worst-point contrast {wc:.1f} on '{node['text'][:40]}' "
                        f"(box mean {ratio:.1f}) -- below the rubric's 4.5 line "
                        f"somewhere along the run of the text" + shape)
            # canvas/bitmap-under-text tripwire (WARN only): the DOM collision
            # gate cannot see canvas ink, so busy art crossing a text line box
            # is otherwise invisible to the machine (2026-07-10 S3/S4 arcs).
            # 2026-07-25: no longer restricted to primary (>=30px) text. The
            # art-band mono labels that shipped crossed by canvas geometry were
            # 24px, so the size filter meant the only gate that could have seen
            # them never even sampled their boxes.
            busy = busy_art_under_text(arr, node, scale)
            if busy is not None and busy >= BUSY_WARN:
                res["warns"].append(
                    f"busy art under text (bg edge density {busy:.2f}) beneath "
                    f"'{node['text'][:40]}' -- canvas/bitmap may be crossing a "
                    f"text line box; pixel critic verify legibility")

            # LABEL CROSSED BY ART (2026-07-25). The FAIL tier the run of
            # 2026-07-25 needed: foreign ink of the glyphs' own value touching
            # the letterforms across the label = a rule/outline/groove edge
            # struck through the text, whatever layer drew it. A knockout plate
            # or a halo leaves the ring clean, so protected art-band type never
            # trips. data-decorative text is out of scope (skipped above) and
            # data-overlap-ok demotes the FAIL to a WARN, so a deliberate
            # layering stays the author's call.
            gi = glyph_ink_contamination(arr, node, scale)
            if gi is not None:
                gfrac, gext = gi
                if gfrac >= GLYPH_FAIL and gext >= GLYPH_FAIL_EXTENT:
                    msg = (f"label crossed by art ({gfrac:.0%} of the ring around "
                           f"'{node['text'][:40]}' is ink of the glyphs' own value, "
                           f"spanning {gext:.0%} of the label) -- a rule, outline or "
                           f"edge is running through the letterforms; put the label on "
                           f"a knockout plate, halo it, or move the geometry")
                    if node.get("overlap_ok"):
                        res["warns"].append(msg + " [marked data-overlap-ok]")
                    else:
                        res["fails"].append(msg)
                elif gfrac >= GLYPH_WARN:
                    res["warns"].append(
                        f"art touching glyphs ({gfrac:.0%} of the ring around "
                        f"'{node['text'][:40]}', spanning {gext:.0%}) -- pixel critic "
                        f"verify the label is not crossed")

            # A CANVAS MARK INSIDE A RESERVED TEXT BLOCK (2026-08-30). Measured
            # on the canvas layer alone and locally, which is what the two checks
            # above structurally cannot do. See canvas_mark_in_reserve().
            if clayer is not None:
                for li, m, reserve in canvas_mark_in_reserve(clayer, node):
                    ln = (node.get("lines") or [])[li]
                    where = (f"line {li + 1} of {len(node['lines'])} at "
                             f"({int(ln[0])},{int(ln[1])})")
                    hard = m["area"] >= CM_AREA_FAIL and m["peak"] >= CM_PEAK_FAIL
                    msg = (f"canvas mark inside reserved text: {where} of "
                           f"'{node['text'][:40]}' carries {m['area']} px^2 of "
                           f"hard-edged canvas ink (densest {CM_WIN}px window "
                           f"{m['peak']:.1%}) while this block's other lines sit "
                           f"on clean paper ({reserve:.1%}) -- the art is crossing "
                           f"type the layout reserved space for; move the mark, "
                           f"move the line, or mark the element data-overlap-ok "
                           f"if the overlap is intended")
                    if not hard:
                        res["warns"].append(
                            msg.replace("canvas mark inside reserved text",
                                        "canvas mark near reserved text"))
                    elif node.get("overlap_ok"):
                        res["warns"].append(msg + " [marked data-overlap-ok]")
                    else:
                        res["fails"].append(msg)

        out["slides"].append(res)

    # THE TOTALS ARE DERIVED, NOT ACCUMULATED (2026-09-12, run No.57). They used
    # to be summed by two `out["fails"] += ...` lines at the FOOT of the
    # per-slide loop, which every `continue` above them jumped. The missing-PNG
    # branch is exactly such a `continue`: it appended its FAIL to the slide row,
    # printed it to the terminal, and never counted it, so a slide whose render
    # threw produced machine_qa.json {"fails": 0, "warns": 0, "verdict":
    # "PASS"} and exit 0. Reconstructed on disk this run: render.py hard-failed
    # slide-01, qa.py printed `FAIL: png missing` and then `verdict: PASS`.
    #
    # It matters beyond the terminal because nothing downstream reads the
    # terminal: machine_qa.json is what gate_status.py parses, what the scorer is
    # handed and what the run record reports, and all three would be told a deck
    # with a missing image passed clean. Summing the rows that were actually
    # written cannot be skipped by any future early exit, so the class is closed
    # rather than the one instance patched.
    out["fails"] = sum(len(s["fails"]) for s in out["slides"])
    out["warns"] = sum(len(s["warns"]) for s in out["slides"])
    out["verdict"] = "FAIL" if out["fails"] else ("WARN" if out["warns"] else "PASS")
    out["reuse"] = reuse_census(report.get("slides") or [])
    (rdir / "machine_qa.json").write_text(json.dumps(out, indent=2))
    for s in out["slides"]:
        flag = "FAIL" if s["fails"] else ("warn" if s["warns"] else "ok  ")
        print(f"[{flag}] {s['file']}  fails={len(s['fails'])} warns={len(s['warns'])}")
        for f in s["fails"]:
            print(f"    FAIL: {f}")
        for w in s["warns"][:6]:
            print(f"    warn: {w}")
    ru = out["reuse"]
    if ru["helpers"] or ru["functions"]:
        shared = ["%s on %s" % (h["call"], ",".join("%02d" % n for n in h["slides"])) for h in ru["helpers"]]
        shared += ["function %s on %s" % ("/".join(f["names"]), ",".join("%02d" % n for n in f["slides"]))
                   for f in ru["functions"]]
        print("reuse census (a record for the flow critic, not a gate): on more than "
              "%d frames: %s" % (ru["limit"], "; ".join(shared)))
    print(f"verdict: {out['verdict']}  (report -> {rdir / 'machine_qa.json'})")
    sys.exit(1 if out["fails"] else 0)


if __name__ == "__main__":
    main()
