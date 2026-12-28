# Automation retro, 2026-12-27 (No.146)

## Standing repeat offender (trend_check --window 10)

Artwork craft and genuine detail is the top repeat offender: weakest on 3 of the last 10 runs, mean 7.44,
art 8.0 tonight (scorer 2, after a craft cycle on 08, 04, 07, 09 and 03 that held it at 8.0). Tonight
two queued items reached `repeat: 2`, so `machine_due.py` now says the weekly pass is DUE (last pass
2026-12-24). The repeat offender goes to that pass, which runs in this phase before the merge, with the
week digest (out/2026-12-27/week_digest.md). It is not deferred.

## Deviations, phase by phase

- Wake: checkpoint prune push refused (HTTP 403), harmless; queued item already at repeat 3 and escalated.
- Gas watch (3.6): gaswatch.yml exits 5 on CINGSA's upstream "0]" capacity cell; incident recorded, storage
  reading verified. Upstream, not a machine defect.
- Velocity (4.6): no story dated December 22nd to 28th with an AI element and an Alaska stake survived;
  story_failed logged for all three editions, owed still 3. PHASE 13.6 is the backstop. Nothing padded.
- Directors room, deck Reel: critic-craft wrote rubric ids c2 and c14 the room does not know; the runner
  mapped them to R4 and LAW3 by hand (queued). A director-only debate that accepted a note whose change
  was the burned-in credit was refused at `submit score` until the plan sha moved (kit documented, queued).
  The review-room meter put the room at its cap early (7.7 percent of run spend with the flow-critic
  reserve), so the plan was released and the cut was scored once.
- Reel cut: released at the round cap (review round 3, total 94) with two render-only hard fails nobody
  checked before the judge. T1: kit.json `captions: false`, so no caption chunk reached the cut. T4: the
  grant card's '2027, 5 P.M. EASTERN' line crossed above the y 240 safe line during the 34.8 to 35.4 s
  loop move (f1050). Both are n/a at the plan stage, so the plan's 98 said nothing about them.
- Reel Pinterest cut: `deck_reel.py --voice-only-out` wrote nothing in `--film` mode (queued December
  26th, bit again). The producer ran `--film` a second time to get it; that run picked and logged a stray
  deck play of cool_hard_facts at 10:44:38Z. The shipped film's lyvo_vice play was logged under lane
  velocity. music_log.py has no correction command. Both raise the open queue items to repeat 2.
- Cut brief: the producer hook refused the producer's write of the judge's cut brief; the main session
  wrote it from the handoff prose (kit documented, queued).
- Run meter: `run_cost.py phase 11` was marked after the work, so phase 11's spend is attributed to 10.

## Fixed in this run (upgrade(2026-12-27))

1. `scripts/deck_reel.py`: `--voice-only-out` with `--film` now writes the music-free cut from the voice
   stem `<out>.voice.flac` over the silent film, checks it (sound with voice_only, motion) and writes its
   reel.json on a pass; a fail refuses that cut only. `scripts/video_kit.py voice` passes the flag
   through. Verified: `deck_reel.py --selftest` clean, 28 checks (27 before, the new one builds a film,
   cuts it and checks length and audio); replay on tonight's files (film_silent.mp4 under reel.mp4's
   stem) passes sound and motion. HEAD had no code path that wrote the file.
2. `knowledge/PRODUCER_KIT.md`: a "Before the first cut" checklist for the render-only hard fails (T1
   kit captions on and checked on a still per line; T4 text inside x 120 to 900, y 240 to 1248 on every
   frame of every move, with stills inside each move and the last frame; the chip plate at y 222), the
   cut-brief hand-off to the orchestrator, the accepted-note plan sha route, and the voice-only flag.

No gate, threshold, model setting or review cap was changed.

## Queued (knowledge/MACHINE_QUEUE.md)

- New: render-only hard fails unchecked before the cut (mechanical check proposed), a `cut-brief`
  command for the orchestrator, panel note ids, accepted note with an unchanged plan.
- Raised to repeat 2: deck_reel square (voice-only part now fixed), video_kit music stray plays.
- 169 open items in the queue. The weekly pass is due today and runs before the merge.
