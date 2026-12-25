# Brief: fact-checker, deck Reel room, LOOK 2 (replanned film), edition 2026-12-24 (lane deck)

You are the room's `fact-checker` (`.claude/agents/fact-checker.md`, section "In the director's room").
Checkout `/home/user/alaskaaicarousels`. No shell and no web fetch: C24 to C30 were verified by tonight's
Phase 3 fact-check. This is the later look: you read alone, the judge scores after you. The plan was redone
from the debate's work order and the voice was re-locked from the same six signed lines (trimmed takes,
no new words). FACT notes only, no style notes.

## Read, by path (never a folder)
1. Source sheet: `/home/user/alaskaaicarousels/out/2026-12-24/claims.json`, claims C24 to C30 only (each
   `claim` and `verbatim`), and the film's claim list
   `/home/user/alaskaaicarousels/out/2026-12-24/film/claims_film.json`.
2. Your own sign-off of the new strings at look 1:
   `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/strings_signoff.txt` (12 yes, 0 no) and
   the work order it signed, `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/debate.json`.
3. New scene plan: `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json`
   (plan_sha 02863a0617a4a51fc4488cd05ba038ac377869ab7ac6235c43fc159d63dbc66f): every on-screen string,
   label, tag, stamp, caption chunk, `stake`, `proposition`, `hook_question`.
4. Spoken lines and word times: `/home/user/alaskaaicarousels/out/2026-12-24/room/narration.json` and
   `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json` (voice 1e6f9a1c..., 34.13 s).
5. STILLS INDEX, read it first, then open every frame on it:
   `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json` (21 full-size frames of the new
   animatic, sha ed0576c4...: f0000 f0028 f0045 f0074 f0148 f0194 f0226 f0330 f0378 f0408 f0465 f0553
   f0606 f0652 f0704 f0750 f0798 f0898 f0960 f0990 f1063). Read every number, unit, date and name off the
   frame file, never off the plan alone.
6. Map declarations: `/home/user/alaskaaicarousels/out/2026-12-24/film/map.json` (s3-b at frame 445) and
   `/home/user/alaskaaicarousels/out/2026-12-24/film/map_last.json` (frame 505).

## Check, against the verbatim
Every on-screen string and every picture element, in particular:
- The two labels that changed form after your sign-off (the film's FACT gate counts the digit 3 as
  unspoken, so the producer drew the spoken word): s4-a `THREE SUBSEA / ABOUT / 2 MI` (signed as
  `3 SUBSEA / ABOUT 2 MI`) and s4-b `THREE / ONSHORE / ABOUT / 1.7 MI` (signed as `3 ONSHORE / ABOUT 1.7
  MI`), C29. Same meaning, "about" kept?
- Three plus three lines: s4-a lights exactly 3 subsea strokes tagged `BUILT`, s4-b shows 3 onshore strokes
  with a break at the block, none drawn continuous, caption `6 PIPELINES TO BE REUSED` and `3 ASHORE`, C29.
  Six existing lines, no more, no fewer, none drawn as new.
- The caption override (`film/caption_override.py` rewrites the burned caption cards): s5-a card reads
  `Still, 7.7 miles` (no card shows "seven"), and "about two miles" stays on one card, unsplit, so "about"
  never sits apart from its number; "the West Foreland." whole. C26, C28.
- s1-a `UP TO` / `30` / `ANCHORS`, tally ticking 26 to 30 in a drawing labelled schematic: "up to" kept,
  the layout not shown as real, C27. s1-c `ABOUT 250 ACRES`, C27.
- s2-a stamp `OPEN FOR COMMENTS` on "scoping", `FEDERAL ENERGY / REGULATORY COMMISSION`, `FERC OPENS
  SCOPING`, C24 and C25.
- s3-b: the ring round the West Foreland is a true 2 mile ring (producer's ring_check: 0.57 percent max
  error), `ABOUT` / `2 MI`, `ABOUT 2 MILES OFFSHORE`, every map label where the gazetteer puts it, the
  platform not plotted as a surveyed point, C26. The terrain image ends near y 1300 and fades to dark: flag
  only if it hides or misplaces a fact.
- s3-a `BUILT` on the Osprey Platform steel, `PLANNED` on the dashed hull; s5-a `7.7 MI` / `NEW`; s5-b
  caliper `12` `IN`, stamp `PLANNED`, `12 INCH, ONSHORE`, C26, C28.
- s6-a `PLANNED` on the anchors, `COMMENTS CLOSE`, `JANUARY` / `15TH` / `5 P.M. EASTERN`, caption
  `COMMENTS TO FERC`, C25.
- Out of bounds anywhere: other pipe sizes, mileposts, C30 acreages, a route alignment, an anchor make or
  layout shown as real, a hull size, AI, data centers, JBER, Chugach, Railbelt supply, gas prices, a date
  not in C24 or C25, a dash, a bare non-ordinal date.

The words can't be re-voiced, so a heard-word flag is fixed in the picture. Name the frame file for every
flag.

## Write
Exactly the room JSON in your agent file (`agent`: "fact-checker", `premortem`, `notes` each with `id`,
`rubric`: "FACT", `where`, `evidence` quoting the source, `note`), to
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-2/fact-checker.json` with the Write tool
(the folder exists). Zero notes is a valid result when everything checks. Write nothing else anywhere.
Reply with one line: the file and the flag count.
