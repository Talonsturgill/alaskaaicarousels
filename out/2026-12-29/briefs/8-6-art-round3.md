# Art round 3 (of at most 5), run 2026-12-29, No.148. Two runners in parallel.
Read START.md rules you need, HANDOFF.md, prompts/run/phase_8.md, briefs/inputs/p8/knockout_api.md,
flow_review.json, and pixel_review/round2-slide-NN.json for YOUR slides. Aim: art at 8.5 or better.
Never change a word in copy.json. Never loosen a check. Never assemble, never gate_status --sync, never score.
Render ONE slide per call into out/2026-12-29/render. LOOK at every render full size and at 432 px, and fix what
you see before you return. Run slow independent work in parallel where the render dir allows.

## Runner A: assets/js/akwaterline.js (sole owner of the module) and slides 01, 02, 03, 04
Do the module first, commit and push it early, and note the commit in HANDOFF.md, then slides. Keep the API stable.
- Module: device-resolution per-pixel hillshade (no upscaled blur); cull lay lines under 1.6 px and rings under 24 px; no-data edge treated as sea.
- 01: UNALASKA label set as a land name on or tied exactly to Unalaska's gazetteer point, never reading as Unimak; crisp Unimak relief. Distinct sea from slide 09.
- 02: UNIMAK ISLAND and SHISHALDIN VOLCANO labels clear every line by 28 px; the Peninsula gets the same engraving, coarser and dimmer; drop lagoon holes under 4 sq km so the gold line is one clean coastline (no scribble).
- 03: gold track must read as leaving the coast cleanly; the rest is polish, only if cheap.
- 04: remove the ragged dotted double row across x 100-1000, y 1100-1170.
Neatlines break only at visible land; no faint dark plates behind the footers.

## Runner B: slides 05, 06, 07, 08, 09 (never edits the module; put a local fix in the slide and note it)
- 05 (7.0, the weakest): raised lit land plate (WL.raise, relief about 0.7), burin over it at reduced alpha, no moire (cull lay lines under 1.6 px, underlay at device resolution, opacity about 0.25), knockout under type and furniture, sea grooves receding, overall about L* 10.
- 07: the deck's brightest frame, about L* 18 to 20, larger relief; dashed ring never strikes KODIAK; no blur stripes at x 415-540, y 1210-1290; needle lower right; no ring stubs.
- 06: quieter breather: four main isobaths at half alpha, visible tint steps, clean left wedge edge, no hairlines through the five rings.
- 08: deeper terrace cast shadows, lower lamp pool; footers legible (stronger knockout or #A7B4BC); top land sheet as flat paper with device-resolution grain; HOMER point clear of KACHEMAK BAY; terraces 28 px off the card.
- 09: PRINCE WILLIAM SOUND anchored to the Sound's own point in assets/geo/ak-gazetteer.json, not the Gulf; frame line breaks only at visible land; hachure weight hierarchy; even neatline ends; nothing touching CORDOVA. Distinct sea from 01.
When runner A's module commit lands (watch HANDOFF.md or git log), re-render 05 to 09 once against it.

Both: then qa.py, copy_sync, geo check and word_ban for your slides, update the BUILD RECONCILIATION rows you own,
run_checkpoint save, append at most 8 lines to HANDOFF.md. Return at most ten lines, each open defect named honestly.
Never touch the Reel (out/2026-12-29/film, room) or the velocity worktree. Never pass a model or effort anywhere.
