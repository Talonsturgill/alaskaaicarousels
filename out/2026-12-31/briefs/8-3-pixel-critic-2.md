# Pixel critic 2, run 2026-12-31 (carousel No.149, THE ORDINANCE BLOCK MODEL), round 2

Assigned slides: 03 and 04. Return an ARRAY with ONE JSON object per slide, each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-31/reviews/pixel-r2-critic-2.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header, claims index and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-31/storyboard.md lines 1-92. The BUILD RECONCILIATION section near the end of the same file (grep '## BUILD RECONCILIATION'): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (the visual standard) and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md.
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-31/claims.json. Reader-facing copy record: /home/user/alaskaaicarousels/out/2026-12-31/copy.json (the caption room may still be polishing it; the render is what ships).
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-31/render/machine_qa.json (WARN, 0 fails; read the warns for your slides).

Context: one model, the Fairbanks ordinance as a block of 24 cubes (23 Chena ice, 1 birch) beside a calendar strip of day tiles to the raised JANUARY 14TH tile, with a 25th cube that is never counted and lands only on 08. Shared world module: assets/js/akordmodel.js. This is round 2 of the pixel loop (round 1 verdicts: /home/user/alaskaaicarousels/out/2026-12-31/reviews/pixel-r1-critic-2.json; check each of its majors is fixed in the new render and judge the frame fresh; the round 1 fixes are listed under ROUND 1 PIXEL FIXES in BUILD RECONCILIATION) (rounds share a cap of 5 with the flow rounds and the craft cycle). Tonight's named weakness: artwork craft, with legibility and ragged display lines; check every display line's break and every label for collisions and for the thumb read. No dossier states field 11a (the wordless claim), so encoding_reads does not apply. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year, no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 03
- Full render: /home/user/alaskaaicarousels/out/2026-12-31/render/slide-03.png
- Source: /home/user/alaskaaicarousels/out/2026-12-31/slides/slide-03.html (copy in the COPY block at the top of the body)
- Dossier: /home/user/alaskaaicarousels/out/2026-12-31/storyboard.md lines 161-198
- Quote-mark census line (codepoints as rendered; do not report curly quotes the source never held): S3 U+0027 x2 in jetbrains mono
- CRAFT LINES, native crops and feed thumb: /home/user/alaskaaicarousels/out/2026-12-31/briefs/critic_blocks/slide-03.txt (answer frame_causes against it, Read every tile it lists before answering cause d, and Read its thumb for the THUMB TEST).

## Slide 04
- Full render: /home/user/alaskaaicarousels/out/2026-12-31/render/slide-04.png
- Source: /home/user/alaskaaicarousels/out/2026-12-31/slides/slide-04.html (copy in the COPY block at the top of the body)
- Dossier: /home/user/alaskaaicarousels/out/2026-12-31/storyboard.md lines 199-228
- Quote-mark census line (codepoints as rendered; do not report curly quotes the source never held): S4 U+0022 x2 in fraunces; U+0027 x1 in archivo; U+0027 x2 in jetbrains mono
- CRAFT LINES, native crops and feed thumb: /home/user/alaskaaicarousels/out/2026-12-31/briefs/critic_blocks/slide-04.txt (answer frame_causes against it, Read every tile it lists before answering cause d, and Read its thumb for the THUMB TEST).
