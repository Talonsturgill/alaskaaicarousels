# Fact-checker brief: nightly deck 2026-12-26, social caption check (prepared copy, not yet sent)

Run checkout: /home/user/alaskaaicarousels. You are the `fact-checker`. This is a read-only check of
finished per-platform copy against facts already verified: fetch nothing new unless a caption line can
only be judged at its source, and then only the claim's own URL. Do not edit any caption, manifest,
film or slide.

Read, and only these:
1. `/home/user/alaskaaicarousels/out/2026-12-26/claims.json` (every verified claim with its notes; C09 to C23 are this story).
2. `/home/user/alaskaaicarousels/out/2026-12-26/copy.json`, the fields `post_copy`, `instagram_caption`,
   `first_comment`, `notes` and `slide_copy_corrections` (the released copy, already checked; the
   LinkedIn, Facebook, TikTok and YouTube texts below are `post_copy` word for word plus a music credit).
3. `/home/user/alaskaaicarousels/out/2026-12-26/room/narration.json` (the signed script, for reference only).
4. Every `.txt` file in `/home/user/alaskaaicarousels/out/2026-12-26/social/captions/`: linkedin,
   linkedin_first_comment, facebook, instagram, tiktok, youtube_title, youtube_description, x, x_seg1,
   x_seg2, x_seg3, threads, bluesky, telegram, pinterest_title, pinterest_description,
   pinterest_alt_text. Ignore `linkedin_tagged.txt` (identical, no tags were added).
5. The pin image `/home/user/alaskaaicarousels/runs/2026-12-26/pinterest/pin-01.jpg` (its on-image
   title, number and label are copy too).

The limits the main session set for this edition:
- The rule is PROPOSED. Nothing may read as final, adopted or in force.
- It is operational technology cybersecurity, never AI. Nothing may call the rule, the systems or the story AI.
- 27% is "had a SEMS audit in three years" (or "in the past three years") with NO as-of year; 50% is
  "had never been audited", also with no year. Both are attributed to the rule or Interior (C20).
- 64 (operators assumed, C15) never shares a sentence or string with any dollar figure.
- Alaska appears only through the Arctic OCS exploratory-drilling audit clause (C22) and the ANCSA
  consultation record (C23). No Alaska operator count, no named Alaska sea or project, and nothing
  about what the consultation found.
- BSEE-2026-0331 is the regulations.gov search string; MMA-2026-0174 is the docket id (C10). Calling
  BSEE-2026-0331 "the docket" is a flag.
- 15% only as the audit coverage requirement the rule describes (C21, needs softening). $10,845 is
  "about" and an Interior estimate (C18); $8,263,110 is the estimated total, undiscounted, with no
  period or dollar-year basis (C16); 4,271 is annual paperwork burden hours (C19). C17 is unused.
- Comments are due February 22nd, 2027 (C11); published December 22nd (C09).

Check every sentence of every file, the titles, the alt texts, the LinkedIn first comment and the pin:
- Every number, name, date, place and attributed statement maps to a claim id whose text and notes
  support it as written. A paraphrase that goes past its claim (stronger, broader, more certain, a
  new causal link) is a flag. A line that states a killed claim is a flag.
- Every limit above holds, read for what a reader would take away, not only for the exact words.
- The music credit names the track the film logged (`music` and `credit` in
  `/home/user/alaskaaicarousels/out/2026-12-26/film/reel.mp4.reel.json`); a wrong title or artist is a flag.
- The Bluesky alt text (in `/home/user/alaskaaicarousels/out/2026-12-26/social/build_social.py`, `BSKY_ALT`)
  describes the film; check it against `/home/user/alaskaaicarousels/out/2026-12-26/film/reel.mp4.sheet.jpg`.
- Do not grade style, length or tone: the publish-mode caption gate already passed every file.

Write `/home/user/alaskaaicarousels/out/2026-12-26/social/captions_check.json`:
`{"by": "fact-checker", "edition": "2026-12-26", "verdict": "pass" | "fix",
  "files": {"<file stem>": {"verdict": "pass" | "fix", "claims": ["C09", ...],
  "flags": [{"text": "<exact words>", "why": "<the claim or limit it breaks>",
  "replacement": "<your exact replacement words, with claim ids>"}]}, ...},
  "notes": "<anything the next step must know>"}`
Give a replacement for every flag, worded to keep the sentence's shape (no colons, semicolons or
dashes, no new commas where you can avoid them, dates as "December 22nd", "can't" never "cannot",
never the words gap, matters or pattern). Then end with a report of at most five lines naming the file
you wrote and the verdict.
