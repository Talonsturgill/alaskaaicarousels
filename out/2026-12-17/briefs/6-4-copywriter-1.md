# Brief: copywriter, Phase 6 step 4 copy chamber, run 2026-12-17, Carousel No.140 (CIPLink)

You have Read only. Return the JSON your agent file defines as your final message, plus the extra
fields named below. The main session saves it verbatim to
`out/2026-12-17/copy_room/copywriter.json`. All paths are under /home/user/alaskaaicarousels.

## The winning caption (final, linted, byte for byte)

`out/2026-12-17/caption.txt` is the room's winner (critic verdict B with its one fix,
`out/2026-12-17/copy_room/critic.json`). caption_check.py PASS, 897 characters, hook 100, against
a 900 cap. `post_copy` is that file's text EXACTLY, hashtag line included. Do not change one byte.
If you think a fact in it is wrong, say so in `notes_for_showrunner`, never in the text.
Deck summary line (verbatim, already inside the caption):
`A Cook Inlet chart sets the budget in three parts beside the tide, the Susitna shutdown, the December 15th list and the bid dates.`

## Document title (fixed, do not write your own)

`document_title` = `CIPLink seeks cable suppliers with $142.3 million of its match unfunded`
This is the fact-checker's signed title in `out/2026-12-17/reel/copy.json`. It runs past your
usual 60 characters on purpose; use it verbatim. The storyboard's PDF title line ("CIPLink is out
to bid with $142.3 million still unfunded") is WRONG: the cable supply bid request comes around
April 2027 (C56); what is open now is a prequalification and request for information with answers
due December 22nd at 2 p.m. (C44). "Out to bid" must not appear in any string you write or polish.

## Read, in this order

1. `.claude/agents/copywriter.md` is your contract; `config/brand.yaml` (voice, `banned_words`,
   `banned_phrases`, hashtags); `knowledge/CAROUSEL_CRAFT.md` post copy section;
   `ledger/instincts.json` top entries.
2. `out/2026-12-17/claims.json`, claims C43 to C61 with their `url`, `source` and `notes`. Every
   source line in the first comment comes from a claim used in the caption or slides, primary first.
3. `out/2026-12-17/storyboard.md`: the nine `## SLIDE` COPY blocks for slide-copy polish.
4. `out/2026-12-17/reel/narration.json` (signed wording: "cable suppliers", "prequalification and
   request for information", C50 "its options include") so slide strings match the signed terms.
5. `config/search_titles.json` and `runs/*/copy.json` `search_title` values (never repeat one).
6. `runs/2026-12-16/copy.json` as a shape reference only (fields, aftercare as a list).

## Extra fields to return beside the agent file's JSON

- `deck_summary_line`: the line above, verbatim.
- `voice`: true. `scripts/voice_mode.py pick --edition 2026-12-17` said voice TRUE for instagram,
  facebook, tiktok, youtube, threads, bluesky, telegram and x (loosest on x), never LinkedIn or
  Pinterest. Voice rules: VOICE MODE AND COMMENT PLAYBOOK in `prompts/run/START.md` (grep it).
  Never hint at newsroom size or how the work is done, no slang, number in the first six words.
- `instagram_caption`: at most 55 words before the hashtags, number first (hard number from the
  claims in the first six words, no question or who/what/why/how opener), in the voice, the one
  fact a reader would repeat, ending with the caption's three hashtags. No URL, no credits.
- `search_title`: 35 to 58 characters, Title Case, place and named thing first (Cook Inlet,
  CIPLink, AEA), no colon, semicolon or dash, no wordplay, supported by the claims.
- `search_description`: one or two plain sentences, 100 to 155 characters, who did what.
- `notes_for_showrunner`: anything you flag (facts, slide strings you could not fix in place).

## Hard rules for every string you write (first comment, slide corrections, IG caption)

- No link from CIPLink to data centers or AI, not even as a possibility. No "pair" of cables. No
  landfall town beyond C59's "converter stations near Beluga and Soldotna". No derived numbers
  (no fraction, no percent). C51 reads as AEA's intention subject to funding. C61 is what the
  December 15th capital list contains, never "the state won't fund it".
- No colons except clock times (the first-comment header is colon free), no semicolons, no em or
  en dashes, no emojis, straight quotes. Dates month first with the ordinal, year dropped for 2026
  in prose; a dated citation in the source block may keep its year. "can't", never "cannot".
  Never "gap", "gaps", "matters", "pattern" or "patterns". No brand claims about Alaska AI.
- First comment: sources with full raw URLs, primary first, one light site line pointing at
  https://alaskaaihq.com, one line inviting context. The deck Reel's music credit is its own
  block, never in post_copy; if you write it, put it in `media_credits` and take the track from
  `out/2026-12-17/reel/` only if a file there names it, otherwise leave `media_credits` empty.
- `aftercare` is a LIST of four strings.
