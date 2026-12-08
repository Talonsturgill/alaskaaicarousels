# Velocity queue

Owner-approved stories queued for a night's velocity lane. Phase 1 of `prompts/velocity_routine.md`
makes every entry whose `for` date equals the run's Alaska date first, in the order listed, as long
as it still passes every check there (five day rule, seven day rule with its override, claims).
An entry for another date is ignored. A queued story that fails a check is dropped and named in the
run report, never softened. Each entry is a lead with its sources, not a verified claim.

## for 2026-12-07

The owner said "Go" at 00:35 UTC on December 8th (December 7th in Alaska) to one extra job
tonight: an illustrated, voiced film for the Cook Inlet power link story that went out on
December 7th as photo posts, posted tonight with full single-post quality, per-platform captions
and the caption checks. Only this routine's environment holds the Gemini voice key.

1. EXTRA, not one of the night's three. The three fresh velocity editions are still owed in full.
   Story: on November 30th the Alaska Energy Authority put front end engineering design for the
   Cook Inlet power link's two HVDC converter stations (near the Soldotna and Beluga power plants)
   out to bid, RFP 27037, estimated $1.5 million to $2 million, proposals due January 28th,
   pre-response conference December 15th, 200 MW at full build (a 100 MW monopole base with a
   second 100 MW pole as an option), service targeted June 2032. AI thread: DeepGreen's pending
   FERC application for a 100 MW subsea AI data center off Nikiski named the link a strategic
   partner, and the developer later said it holds no agreement with AEA. Re-verify every fact at
   https://www.aideaaeaprocurement.org/ (RFP 27037 and its documents) and drop what doesn't hold.
   Make it exactly as THE BAR in `prompts/velocity_routine.md` says: drawn for this story in the
   cloned engine, its own art and copy agents, voiced through `deck_reel.py --film` with the 1:1
   square, and a `film_review.json` from a pixel-critic that didn't make it, every AI tell a pass.
   Post it through `scripts/upload_post_rest.py` on YouTube, Facebook, Instagram, TikTok and
   LinkedIn only (the square, an 800+ character caption in three paragraphs, the source in the
   first comment). X, Threads, Bluesky, Telegram and Pinterest already carry the story. Leave the
   December 7th photo posts up and delete nothing. Make this job FIRST in Phase 13.6 and upload it
   before midnight Alaska time (09:00 UTC), because story_guard passes it only as a same Alaska
   day copy. If story_guard refuses, report it and never override. Read every platform back with
   `caption_audit.py run`, and name the post ids and read-back result in the run report.
