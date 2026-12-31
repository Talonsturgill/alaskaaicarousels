# handoff: 2026-12-30-velocity-3, BUILD stage BLOCKED at the voice lock (velocity-producer-3, build)

Worktree: /home/user/velocity-worktree (nothing committed or pushed). Room round is still `voice`, attempt 1, revoices 0, round_cap 3.
The script stage handoff that came before this one is kept in out/2026-12-30-velocity-3/room/handoff_script_stage.md.

## What happened
- Voiced the signed lines once: `deck_reel.py --film x --measure --copy out/velocity/2026-12-30-velocity-3/copy.json --out x`.
  First call exited 3 (NO VOICE): the paid take for line 3 could not be pushed to `paid-assets`
  ("cannot lock ref 'refs/heads/paid-assets': is at f6c0fd16... but expected d9d463b5...", a race with the
  other film voicing at the same time). The retry 20 s later passed; the lost try cost 1 take.
- Takes (all cached now in .tmp/reel-voice, free to reuse): 6.31, 5.31, 5.24, 5.48, 6.06, 6.52 s (sum 34.92 s; the takes are already trimmed, no air to cut).
  Measure: out/velocity/2026-12-30-velocity-3/work/measure.json. Takes result: out/velocity/2026-12-30-velocity-3/work/result.json.
- `director_room.py submit 2026-12-30-velocity-3 voice narration.json work/result.json` REFUSED:
  - "A11: the takes read at 152 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch"
  - "L3: the voice runs 36.97s; a velocity film is 35s at most. Cut words, never speed up"
- The same words re-voice from cache to the same takes, so no re-voice of the signed lines can pass. A word change is needed, and that needs a new fact-checker signature, so I stopped here as the brief says. No plan, render or pin was made.

## Why cutting words alone fails
Sulafat reads this script at about 4.6 syllables a second. The 1.9 s of gaps (0.30 x 4, plus the 0.7 pause) need speech of about 170 wpm to reach 160 wpm overall. So the fix has to keep the word count and lose syllables (lines 2, 5 and 6 read at 147, 139 and 147 wpm).

## Proposed fix (lint `--film` clean, 94 words, UNSIGNED): out/velocity/2026-12-30-velocity-3/work/narration_proposed.json
Lines 1, 3 and 4 are unchanged, so their cached takes stay free. Only lines 2, 5 and 6 change (3 paid takes):
2. So some asked for more than two hundred, for extreme conditions like Alaska. (C11; 13 words, 19 syllables, was 23)
5. Yet EPA says a Super Intelligence chat tool helped draft some of the comment summaries. (C06; "approved" dropped as the script handoff suggested, so on screen say "EPA-APPROVED SI CHAT TOOL")
6. Still, EPA says people checked it all, and the rule starts March first, twenty twenty seven. (C08 "verified" becomes "checked", C04 "effective" becomes "starts", and the full stop and its pause are gone)
pause_before_s on line 6 is 0.6, not 0.7. This value is outside lines_sha256 and still in the 0.6 to 0.8 rule.
Estimate: about 34.3 s, about 165 wpm (about 0.7 s of margin). If the checker would rather keep "verified", the line gets 2 syllables longer and the margin drops to about 0.3 s.

## Next step
1. The fact-checker reviews the proposed lines and signs them in out/velocity/2026-12-30-velocity-3/narration.json: copy the lines and pause from the proposed file and set `fact_check {by, lines_sha256, open_flags: []}`. Set lines_sha256 with the scene_plan.sha_of one-liner.
2. A build producer runs the same `deck_reel.py --measure` (3 paid takes), rebuilds work/result.json from the measure output ({ok, voice: Sulafat, takes:[{line, file: null, seconds, model}]}), then runs `submit voice` and continues with steps 3 to 7 of the original brief.
`director_room.py status` next: still "voice the lines ... then submit EDITION voice narration.json result.json".

## Gemini takes
Post: 7 spent, 11 left. Run: 14 of 60 spent at 07:20Z (this number is shared with the other films).

## Kit sheet correction
The first `--measure` exited 3 because of a paid-assets push race between films voicing at once. The kit sheet does not say that this exit 3 can be retried. A retry after 20 s worked.

## Caption writers must not claim (unchanged)
AI wrote or decided the rule, a named AI product or vendor, "Alaskans fear", Alaskans said DEF freezes, remote operation, 200 as the MY 2027 standard, $7,722 as a fine on truckers, proposed figures ($4,330, $6,781). Map: none.

---
# 2026-12-31T07:25Z velocity-producer-3 (build, continued): VOICE LOCKED
- Re-signed lines voiced once (3 paid takes: lines 2, 5, 6 at 4.34, 5.10, 5.29 s; first try, no retry). Measure: out/velocity/2026-12-30-velocity-3/work/measure2.json; result: work/result.json (old one kept as work/result_v1.json).
- `submit voice` passed: 33.71 s, voice_sha 19c497b7... Room round is now `plan`. Gemini: post 10 spent (8 left), run 18 of 60.

# 2026-12-31 velocity-producer-3 (build): CUT READY FOR THE JUDGE (stopped before `cut`, as the brief says)
Room round `render`, approved exits 0, round_cap 3, revoices 0. Paths are relative to /home/user/velocity-worktree, under out/velocity/2026-12-30-velocity-3/ unless they say otherwise.
- Plan: scene_plan.json (14 shots, 6 lines, 34.95 s; the room has room/scene_plan.json). validate PASS (one R7 note: every transition is a cut). Preflight with the animatic: 100, no hard fails, no fixes. Built by work/make_plan.py; kit.json; one custom component custom/V3Yard.tsx draws every shot (installed into the shared engine with flock).
- Animatic: anim/animatic.mp4 (accepted, "animatic measured, renders without a room look").
- Stills index (final component): stills_final/index.json (frame 0, every shot at peak + 0.35 s, last frame 1047).
- reel.mp4 sha256 1a5621d1e06a6afe5e1c0e8984a92fcd4d7d47ad3f77bdbce2e82ae8dd82f765 (34.97 s)
- reel_square.mp4 sha256 96dd63872c500d3eb6bfd35653305ef6b36ff979d1c8881973adee464f5712c5 (window 168:1080, no bars)
- reel_voice_only.mp4 sha256 959af98ef3d2e715bb8968bc3c6fbcb9b48c2063853a55ba70b50d3507b24052 (Pinterest cut)
- voice stem reel.mp4.voice.flac sha256 015c93d0dcde209d44941fe186ac7ea537d22a2c02791ac50e52733d8d68ba56 (reel_square.mp4.voice.flac is the same file)
- pin.jpg sha256 966cbe89fede808ed321f250d08219bbb0be1281c01dad2aa5fde6ad733b857e (hero pin_art.png = frame 0 below the tag; title "Alaska diesel trucks and the new EPA NOx rule", 200, "mg/hp-hr NOx upper limit, kept by EPA", kicker "EPA final rule")
- My checks: sound_check and motion_check pass on reel, reel_square and reel_voice_only (voice over music 23.0 dB, -16 LUFS, 5 effects). T1: captions on every line, first card at 0.13 s. T4: one breach found and fixed before the final render: "RESPONSE TO COMMENTS" in s5-a reached x 105 at the end of its push; it now starts at x 148. Rule page text moved to x 165. Every other label sits inside x 120 to 900, y 290 to 1110.
- Cut command, for the orchestrator once the judge's score exists:
  python3 scripts/director_room.py cut 2026-12-30-velocity-3 out/velocity/2026-12-30-velocity-3/reel.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-30-velocity-3/reel.mp4.voice.flac --square out/velocity/2026-12-30-velocity-3/reel_square.mp4 --voice-only out/velocity/2026-12-30-velocity-3/reel_voice_only.mp4
- Track: "Street Coffee" by Daniel Matzinas (daniel_matzinas_street_coffee), logged once by `video_kit.py music`. Both final voice runs printed music_log "kept"; no second play was picked. The credit is drawn from 33.47 s.
- Narration as spoken (heard): "Alaska commenters fear de-rates, and 200 milligrams is the upper limit in EPA's new diesel rule." / "But others asked for more than 200 for extreme conditions like Alaska." / "But EPA kept 200, since makers already certify every engine at or below it." / "So a maker at that limit would pay $7,722 per heavy engine." / "Yet EPA says a super intelligence chat tool helped draft some of the comment summaries." / "Still, EPA says people checked it all, and the rule starts March 1, 2027."
- Map: none (narration.json map "none: no map in this film, Alaska is named in the voice only").
- Gemini: post 10 spent, 8 left; run 18 of 60 at 07:25Z.
- Open notes for the judge: the engine bars in s3-b are illustrative and say NOT REAL ENGINE DATA on screen. From "pay" until "dollars" (about 2 s) the price tag is blank on purpose so no partial number shows. prep's word times differ from room/voice_timing.json (syllable spread) by up to 0.44 s on line 3. I kept prep's energy-aligned times because they follow the audio. Line starts sit up to 0.09 s before the locked words so the last line keeps its 1.3 s tail inside 35 s.
- Kit sheet correction: none this stage; no gate refused anything the sheet allows.
- Caption writers must not claim: AI wrote or decided the rule, a named AI product or vendor, "Alaskans fear", Alaskans said DEF freezes, remote operation, 200 as the MY 2027 standard, $7,722 as a fine on truckers or drivers, the proposed figures ($4,330, $6,781), or that the engine bars are real data.
