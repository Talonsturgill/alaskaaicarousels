# Nightly check partial, run 2026-12-29 (checked 2026-12-30 about 11:15 to 11:45Z)

Phase 13.7 and the parts of Phase 13.9 that cover already-published output. Window: Upload-Post
history for alaska_ai from 2026-12-29 11:00Z (deck No.147 and the 2026-12-28 film). Tonight's
deck No.148, velocity 1 to 3 and the 2026-12-29 film were not checked: they have not landed.

## Phase 13.7 comment playbook: DONE, nothing sent
- `comment_replies.py candidates --days 3` -> out/2026-12-29/comments.json: 40 posts read, 0 new
  outside comments, 0 read errors. No reply_plan.json, no reply run, ledger/comment_replies.json
  unchanged, so there is no `comments(2026-12-29):` commit. Phase 14 line: "Comments: none to answer."

## Phase 13.9 items checked (all clean unless noted)
- 1, 2 Film 2026-12-28 ("Override Asked. Signer Not Named."): 10 of 10 platforms succeeded, plus the IG and FB Stories.
  Each upload is 58.5 s (under the 59.9 s cap). It opens on "About 300 potential services" for myAlaska, and audio is present.
  Pinterest got its own file (21.09 MB against 20.72 MB elsewhere). Music is Dreamer (MacLeod), not in the
  film's prior 30 days and not a Reel-library track. The Actions runs in alaska-ai-weekly were NOT read:
  the repo is public for git only, and the API needs add_repo with push access, which I did not request.
- 3 Deck No.147 Reel: posted on IG, FB and YT with music (Cool Hard Facts), and on the other platforms too,
  with Pinterest getting the pin. Each upload is 31.0 s. Item 3 says "over 60 seconds", but deck Reels have been
  room-made coded films of about 30 s for days. That item looks stale, but changing it is the
  owner's call or the weekly pass's. It is NOT changed here.
- 4 Scheduling: every deck and film post landed within about 2 min of its slot. Both Alaska LinkedIn posts
  have the brand's first comment. Both Bluesky posts have the site-link reply (public API).
  The Threads site-link replies were NOT verifiable: no reader shows replies.
- 5 X: 6 Alaska X posts in the window (15:30, 18:00, 19:30, 21:00, 22:30, 01:15Z), none failed and none back to back.
  X series 1 was blocked by format_mix (already recorded in social_delivery.json).
- 6 Threads, Bluesky, Pinterest, Telegram: all posted on time. The deck went to Pinterest as a still and the film as video.
- 7 Agency: none last night (normal). 9 Weekly roundup: not Friday. 19 Onslaught: skipped (expired).
- 8 ALERT: Tuesday deck IG caption ends with the ALERT ask, and the other IG posts don't have it. The IG rule
  rule_305d... is active (webhook subscribed, last event 02:01Z). There are no ALERT comments, so no DMs are owed.
- 10 coverage.json: updated 2026-12-30, 0 covered leads listed as leads. 11 bills.json: updated 2026-12-30,
  12 bills, last_success 09:56Z, index and all 12 bill pages 200. 12 View scorecard refreshed 06:34Z.
- 13, 17 Music and Facebook: Gmail has no copyright, Rights Manager or claim mail in the last 2 days. Facebook data was not dug into.
- 14 Fresh tracks: the deck's cool_hard_facts differs from 12-27's lyvo_vice. Film Dreamer differs from the newest Reel.
- 15 Reel voice No.147: Sulafat, voice_over_music_db 21.7, voice_lufs -15.8, and both checks pass. Item 15's "12 to 15 dB"
  was stale (sound_check enforces 21 to 26 since December 18th). FIXED: PR #753 corrects the runbook (two lines),
  checks green, merged 18fbc89ad.
- 16 Velocity: 0 of the 3 owed for run 2026-12-28 were posted (no fresh story). The 12-28 retro already records it
  (deviation 6, no ladder rung for a no-story night). There is no hand repost by rule.
- 18 Caption gate: `caption_audit.py run --hours 24 --dry-run` found 0 fixes and 0 needing the writer. It exits 3 only for the
  paid_outputs "PAID AND PUBLISHED NOTHING" warning, which is tonight's unposted deck and expected.
- 20 `story_guard.py recent` listed nothing on the same platform on an earlier day. The multi-day spans are single
  editions crossing Alaska midnight.
- Workflows (carousels): gas watch is failing on every run since 12-29 10:39Z. Two causes: the fixed self-test
  (PR #750) and now the upstream CINGSA stale cell (exit "Record written UNVERIFIED"). On 06:24Z the dispatch
  run lost a push race to the push run (gaswatch.jsonl conflict, record fbf214130 stands). This is already in
  out/2026-12-29/gaswatch_incident.json from P3.6. It is not touched here (gaswatch rules), and there is no other failure in 24 h.

## Left for the final runner after tonight's posts land
- Items 1 to 6, 13 to 18 and 20 for deck No.148, the 2026-12-29 film and velocity 1 to 3: landing, durations, music, voice,
  Pinterest silent, X live count (No.148's X anchor, X2, velocity X and the film's 3), and LinkedIn first comments.
- Phase 13.8 `caption_audit.py run` (apply), then 13.9 item 18 on tonight's live captions.
- Phase 13.7 again only if the main session wants comments on tonight's posts. This pass covered the last 3 days.
- No ledger was written, so there is no collision to hand over. PR #753 touched prompts/routine_instructions.md only.
  The main checkout's prompts/run/ is regenerated from it at the next runbook_split.
- Phase 14 line: "Nightly check: runbook voice band fixed (PR #753). Velocity 0 of 3 on 12-28 (no story,
  in retro). Gas watch upstream CINGSA stale (incident filed). Deck Reel 31 s against the stale '60 s' item, left for the owner."

## Final-runner pass (2026-12-30 about 11:45 to 12:05Z), velocity-2 excluded
- 13.8 `caption_audit.py run --hours 30` (apply): 0 fixed, 0 needs-writer, 0 not-editable; ledger/caption_audit.json unchanged, no captions commit.
- 13.85 `platform_coverage.py report --days 7`: every edition 10/10 (No.148, velocity-1, -3, film 12-29 included) except 2026-12-22 X missing. Not healed: no Reel file or room verdict for 12-22 survives (same as the 12-25 runner found); a still breaks format_mix on X. Needs a room re-render (agents) or ages out of the window.
- Landed so far of tonight's: only the deck Telegram (11:31Z). Everything else is queued (deck 12-30 17:00Z to 12-31 05:00Z, velocity-1 from 14:00Z, velocity-3 from 20:00Z, film from 15:30Z).
- Media: reel148 tall/square 35.6 s with audio, SHAs in room_verdicts; velocity-1 film2 35.0 s, velocity-3 film2 32.8 s, sound and motion pass, voice over music 22.4 / 22.2 dB, verdicts in the worktree's room_verdicts. Film 12-29 hosted master 56.9 s with audio (under 60 s). Pinterest: deck pin-01.jpg, velocity pins stills, film dispatch_master_pinterest.mp4 (silence not probeable here).
- Deck voice: Sulafat, 23.0 dB, voice -15.8 LUFS, checks pass. Music: Covert Affair (deck), lfm_cant_stop_my_feet CC0 (v1), Cipher2 (v3, credited), romos_helios (v2); no back to back repeats in plays.json. Deck captions carry no music credit: correct by the delivery rule (credit drawn on picture from 34.17 s, "Do not copy ... music credits into post copy").
- X: max 7 in any rolling 24 h through 12-31 04:30Z (8 with velocity-2), min gap 75 min. story_guard recent: no same-platform repeat. Velocity-1 (Railbelt OPA grid paper) is a distinct story from the film (AURORA-AI microgrids).
- Gmail: no copyright, Rights Manager or claim mail in the last day.
- Still to check after landing: per-platform success, LinkedIn first comments, Bluesky/Threads replies, live captions (item 18) for posts landing 14:00Z onward.
