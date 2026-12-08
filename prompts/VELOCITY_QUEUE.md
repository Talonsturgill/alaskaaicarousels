# Velocity queue

Owner-approved stories queued for a night's velocity lane. Phase 1 of `prompts/velocity_routine.md`
makes every entry whose `for` date equals the run's Alaska date first, in the order listed, as long
as it still passes every check there (five day rule, seven day rule with its override, claims).
An entry for another date is ignored. A queued story that fails a check is dropped and named in the
run report, never softened. Each entry is a lead with its sources, not a verified claim.

## for 2026-12-14

The owner said "voice is back up, proceed" at 14:45 UTC on December 8th to queueing the
illustrated, voiced Cook Inlet power link film for the morning of December 15th, the day AEA
holds the RFP 27037 pre-response conference. It never made it out on December 7th: the seven day
rule refused a December 8th slot (the story ran as photo posts on December 7th, the last at 01:45
UTC December 8th on X) and Gemini voice was down. From the December 15th windows the seven day
rule clears it on its own, so no override is needed or allowed.

1. This is `2026-12-14-velocity-1`, slot `velocity_1` (morning windows on Monday December 15th).
   velocity-2 and velocity-3 are fresh stories found the usual way, owed in full.
   Story: AEA put front end engineering design for the Cook Inlet power link's two HVDC converter
   stations (near the Soldotna and Beluga power plants) out to bid on November 30th, RFP 27037,
   estimated $1.5 million to $2 million, proposals due January 28th at 2 PM, 200 MW at full build
   (a 100 MW monopole base with a second 100 MW pole as an option), service targeted June 2032.
   The pre-response conference is December 15th, 10:00 to 11:30 AM Alaska time, at AEA's office
   on West Northern Lights Boulevard in Anchorage and on Teams. AI thread: DeepGreen's pending
   FERC application for a 100 MW subsea AI data center off Nikiski named the link a strategic
   partner, and the developer later said it holds no agreement with AEA. Re-verify every fact at
   https://www.aideaaeaprocurement.org/ (RFP 27037, its PDF, plan holders list and any addendum)
   and drop what doesn't hold.
   Freshness: in candidates.json the `primary_event` is the pre-response conference, kind
   `meeting`, dated 2026-12-15, at the RFP 27037 listing. If an addendum to RFP 27037 is posted
   between December 9th and 14th, it becomes the primary event and the story leads on it. The copy
   says the conference is today and never says what happened at it. If the conference was
   cancelled or moved and no addendum exists, drop the story and say so in the run report.
   Make it exactly as THE BAR in `prompts/velocity_routine.md` says: drawn for this story in the
   cloned engine, its own art and copy agents, voiced through `deck_reel.py --film` with the 1:1
   square, and a `film_review.json` from a pixel-critic that didn't make it, every AI tell a pass.
   Post it through `scripts/upload_post_rest.py` on every connected Alaska platform the lane
   serves (LinkedIn gets the square, an 800+ character caption in three paragraphs, the source in
   the first comment), X only while the live count leaves room. Delete nothing. If story_guard
   refuses, report it and never override. Read every platform back with `caption_audit.py run`
   and name the post ids and read-back result in the run report.
