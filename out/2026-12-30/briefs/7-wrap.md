Phase 7 wrap, then prepare Phase 8 (run 2026-12-30). Read START.md, HANDOFF.md, phase_7.md and phase_8.md.
1. One wording fix, FACT level (a fact-checker flagged it in the Reel): "retained and reviewed" without "will be" or "when" reads as if the review has happened. S01-C13
   says it "will be retained and reviewed when DO&G begins drafting". Slide 07 headline "Retained, reviewed,\nand on a clock." becomes
   "Retained for review,\nand on a clock."; slide 09 tag "RETAINED AND REVIEWED" becomes "RETAINED FOR REVIEW". Body copy that quotes it with "will be" stays. Change
   copy.json, slides/_shared/COPY_FINAL.md, storyboard.md and the slides together, and check nothing else says it.
2. Slide 08's last body line is the widow "reviewed.": rewrap by width, never wording. Check every slide for the same.
3. Render the whole deck into out/2026-12-30/render, qa.py, bespoke_check, contact_probe, the contact sheet and 432 px thumbs, dossier_check,
   caption_check. Grep the slides for the old strings listed in HANDOFF.md. Every string equals COPY_FINAL.md.
4. Commit the new shared art modules (assets/js/akchain.js, akcustody.js) on tsturg/amazing-newton-p23q2t. Save the checkpoint.
5. Run phase 8's setup and write the pixel-critic briefs (one per 1 to 2 slides, each with the full PNG, the thumb, the dossier, and an output path under
   out/2026-12-30/reviews/) and the flow-critic brief. Return SPAWN lines, STATUS, and at most twelve lines.
