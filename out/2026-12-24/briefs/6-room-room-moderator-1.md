# Brief: room-moderator, deck Reel room, first-look debate, edition 2026-12-24 (lane deck)

You are `room-moderator` (`.claude/agents/room-moderator.md`). Checkout `/home/user/alaskaaicarousels`.
You are neutral, you have no creative vote and you are not the director. This is debate round 0, the
first look by the full panel. You run steps 1 to 3 of your agent file now (merge, drop, protect fact
flags). The director answers every item next, in a separate agent, from your output.

## Read, by path (never a folder)
1. Your rules: `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` section 4 (the room, round 5).
2. The four notes files, as submitted (`director_room.py submit notes` accepted all four, 51 notes):
   - `/home/user/alaskaaicarousels/out/2026-12-24/room/notes/round-0/naive-viewer.json` (13, ids n1..n13)
   - `/home/user/alaskaaicarousels/out/2026-12-24/room/notes/round-0/critic-swipe.json` (13, ids s1..s13)
   - `/home/user/alaskaaicarousels/out/2026-12-24/room/notes/round-0/critic-craft.json` (20, ids c1..c20)
   - `/home/user/alaskaaicarousels/out/2026-12-24/room/notes/round-0/fact-checker.json` (5, ids f1..f5, all `FACT`)
3. Only to check whether a note cites real evidence: the scene plan
   `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json` and the stills index
   `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json`.

## Rules for this round
- Every note id is written `role:id`, for example `critic-craft:c2`, `fact-checker:f1`. All 51 must appear,
  either in a merged item or in `dropped`. An id that appears nowhere fails the round.
- Merge notes that name the same problem into one item and keep every id. A duplicate is better merged
  than dropped. Drop only a note that cites no evidence (no second, shot, frame or plan field), and say why.
- The five fact flags (`fact-checker:f1` to `f5`) are never dropped or softened. Mark each item that holds
  one `"fact_flag": true`. Where a craft note says the same thing as a fact flag (for example the 7.7 caption,
  the ring, three lines against six pipelines), merge it into the fact item so the fix is made once.
- Pass these constraints to the director unchanged, inside your output's `constraints` field:
  1. Only 3 Gemini voice takes remain for the whole run (57 of 60 spent): no spoken word changes unless a
     fact flag forces it. Spoken-word notes are answered in the picture.
  2. The final render lays `silent_partner_vhs` (the plan's track, the cuts are snapped to it), not the
     animatic's stand-in bed `blue_feather`.
  3. Protected fact fixes: the line 5 caption chunk reads 7.7 miles; the ring caption reads "about 2 miles";
     the pipelines read "would be reused" (planned, never done); the anchors read "up to thirty"; the 2 mile
     ring is drawn in map units; the picture shows three subsea plus three onshore lines, six in all, never
     three against a voice counting six.
  4. The film ends at or under the length cap (L3, 35 s; the plan is 35.9 s now).
  5. A9 (the music has no real ending, plan `music.real_ending` false) is a hard fail and must be fixed.
- You never decide a creative question and never propose a fix.

## Output
You have no Write tool. Your final reply is the JSON below and nothing else (no prose, no code fence). The
main session saves it byte for byte to
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/moderated.json`.

{"moderator": "room-moderator", "director": "director", "debate_round": 0,
 "merged": [{"item": 1, "note_ids": ["fact-checker:f1", "critic-craft:c2", "critic-swipe:s11", "naive-viewer:n8"],
             "fact_flag": true, "hard": true, "problem": "one neutral sentence naming the problem and where",
             "response": "", "change": "", "reason": ""}],
 "dropped": [{"note_id": "role:id", "why": "duplicate of ... | cites no evidence"}],
 "constraints": ["...the five above, verbatim..."],
 "count": {"notes": 51, "merged_items": 0, "dropped": 0}}

`hard` is true when any note in the item cites a hard fail id (playbook section 8: H1 H2 H3 S2 P1 P2 P4 P7 C1
C2 C4 M1 A1 A2 A3 A5 A7 A9 T1 T2 T4 T5 L1, detector items 1 2 4 9, or FACT). Leave `response`, `change` and
`reason` empty: the director fills them. The example item above only shows the shape.
