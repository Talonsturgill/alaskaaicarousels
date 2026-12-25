# Brief: fact-checker, deck Reel room, first look, edition 2026-12-24 (lane deck)

You are the room's `fact-checker` (`.claude/agents/fact-checker.md`, section "In the director's room").
Checkout `/home/user/alaskaaicarousels`. No shell and no web fetch: C24 to C30 were verified by tonight's
Phase 3 fact-check, and you signed the six spoken lines earlier tonight (sha 6c59a0b9...). Your job now is
everything ON SCREEN and in the plan, plus the lines as heard. FACT notes only, no style notes.

## Read, by path (never a folder)
1. Source sheet: `/home/user/alaskaaicarousels/out/2026-12-24/claims.json`, claims C24 to C30 only (each
   `claim` and `verbatim`), and the film's claim list
   `/home/user/alaskaaicarousels/out/2026-12-24/film/claims_film.json`.
2. Spoken lines: `/home/user/alaskaaicarousels/out/2026-12-24/room/narration.json` and word times
   `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json`. Heard on the mix: line 1 "in Cook
   Inlet seafloor" can sound like "and Cook Inlet seafloor"; FERC said as one word; "Foreland" as "Forland".
3. Scene plan: `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json` (every on-screen string,
   label, stamp and honesty line, and `stake`, `proposition`).
4. STILLS INDEX, read it first, then open every frame on it:
   `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json` (16 full-size frames). Read each
   number, date, unit and name off the frame file.
5. Map: `/home/user/alaskaaicarousels/out/2026-12-24/film/map.json` (labels WEST FORELAND, EAST FORELAND,
   NIKISKI, TYONEK, KENAI, COOK INLET; a 2-mile ring round the West Foreland, the platform not plotted).

## Check
On screen against the verbatim: ABOUT 250 ACRES and up to 30 anchors (C27, keep "up to", "about",
"would"); SCOPING and DATED DECEMBER 16TH (C24, docket PF26-11-000); the existing Osprey Platform about 2
miles off the West Foreland (C26); six existing lines, THREE SUBSEA ABOUT 2 MI, THREE ONSHORE ABOUT 1.7 MI
(C29); 7.7 MI NEW and 12 IN (C28); COMMENTS CLOSE, JANUARY 15TH, 5 P.M. EASTERN (C25). Flag any figure,
unit, tense ("planned" vs "built"), label or map placement the source does not support, and anything out
of bounds: other pipe sizes, mileposts, C30 acreages, a route alignment, an anchor make or layout shown as
real, a hull size, AI, data centers, JBER, Chugach, Railbelt supply, gas prices. If line 1 as heard
("and") changes the claim, flag it: the words can't be re-voiced (3 paid takes left for the run), so the
room fixes a heard-word flag in the picture.

## Write
Exactly the room JSON in your agent file (`agent`: "fact-checker", `premortem`, `notes` each with `id`,
`rubric`: "FACT", `where`, `evidence` quoting the source, `note`), to
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/fact-checker.json` with the Write tool.
Zero notes is a valid result when everything checks. Write nothing else anywhere. Reply with one line:
the file and the flag count.
