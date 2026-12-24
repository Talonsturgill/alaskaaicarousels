# Handoff, No.141 deck Reel, render and final cut (2026-12-23)

Stage done: final film rendered, voiced, mixed, checked, plus the square cut. `director_room.py cut` was NOT run.
`room/` is untouched (scene_plan sha e6028c98..., voice unchanged). `director_room.py approved 2026-12-23` still exits 0.

## Done, with sha256
- `out/2026-12-23/reel/video/film_final.mp4` a8f7395531a600b96603d03640c2604da22007ba07ed61cd49055240c6f4179b (38.80 s, 1080x1920)
- stem `out/2026-12-23/reel/video/film_final.mp4.voice.flac` 48d0997371d432173d735e9412011e81f1711a0eb239dc3bc4fee3ff23cb1724
- checks `film_final.mp4.checks.json` 623a53a8eef1fafb6f99ac3ec30cb32b502dc6ffb6f50067608a2f458ce3d4e8 (sha matches, sound pass, motion pass, film v3)
- sheet `film_final.mp4.sheet.jpg` 3428744f1a6eea5838483d828aae8e8a782b5b0734563e2d229dbf34e0970e3e
- reel.json `film_final.mp4.reel.json`: sha256 matches the file, voice "Sulafat via gemini-3.1-flash-tts-preview"
- sfx `film_final.mp4.sfx.json` edd1c268f5ca86b46da74face0c0702ba0f36a43bbfb8e7e6bf8811ec08ef1c3 (9 events)
- square `out/2026-12-23/reel/video/film_final_square.mp4` a07c63cacdfea71178ecedde786699d69041a630ee6cf8b858884ba3432c4ee6 (38.80 s, 1080x1080);
  checks `film_final_square.mp4.checks.json` a1d498decc4c5d1ae090cc2de85af85a823b9a019e93dc96d49ef3d3249e6608 (sound pass -15.9 LUFS, -2.8 dBTP, voice 22.1 dB over music; motion pass, film, 14 compositions, dominant 0.141);
  sheet `film_final_square.mp4.sheet.jpg` f5473b957621a2d9141f72157f3c634ba049c1efb312f1fb8a76cb21e5fa19f5; stem `film_final_square.mp4.voice.flac` (same bytes as the film's stem)
- silent picture `reel/video/film_final_silent.mp4` 88d38afcb6e82425c395f0c82871309c7c6ec65ac4ce745fa27a890570896bcc
- `out/2026-12-23/reel/film_final.json` b6d84b780c9075c5ade44ebb860f44cad34b8445e07b1f78c7a3830769b29c18 (prepped from room/scene_plan.json + `reel/kit_final.json`, generator `reel/build/kit_gen_final.py`; film.json, film_r2.json, film_tail.json, kit_r2.json untouched)
- `out/2026-12-23/reel/stills_final/index.json` d4a332dde1641d87007900231df451b4509e637e4525797fd358cc31ed8f53b4 (32 frames: 0, every shot, snap f0305, ONE CELL f0316, 21.0 s f0630, T5 frames f0420/f0700/f0770/f0975/f1100, payoff f1075/f1100/f1140, last f1163)
- `stills_final/square/index.json` d6136e11ea29b0ba06234f5f131daca3bdfe6e22ffaf7ea81e51cb6565183f24 (f0000, f0420, f0645, f1162)
- Logs: `reel/video/film_final.mix.log`, `film_final_square.sound.log`, `film_final_square.motion.log`
- deck-format: video on all 9 feed platforms, photos (pin) on Pinterest. No manifest written, nothing uploaded.

## Judge fixes
1. T5 DONE. New `Block` in V141Common (one plate, lines at 94 px, clamped x 120 to 900). Measured cap heights off full frames (90 px type = about 65 px cap):
   95% AGREE f0420 70 px; ABOUT 94% / PRECISE f0700 70 + 70 px; ABOUT 78% / PRECISE f0770 70 + 70 px; s6-a ABOUT 78% / PRECISE f0975 70 + 70 px;
   payoff f1100 and f1163 both labels 70 + 70 px each (headers SAND AND MUD, / BEDROCK, at 50 px). FINER THAN / 30 M (s2-c) raised to 92 px too (67 to 69 px cap). All text y 340 to 1110.
   To make room, the frame-0 and settled s6-c framing (one framing, loop kept) now holds the cell at about 280 px, centred (520, 995); s1-b's match cut starts there.
   The s6-c payoff no longer carries the source line (no room at 94 px). NOAA FISHERIES, AGARWAL ET AL. is on s6-b (32.76 to 35.36 s) only.
2. Music DONE: deck_reel with video_kit voice's arguments + `--track blue_feather --music-skip 224.151 --music-fade 0.12 --no-log`. music "Blue Feather", track_id blue_feather,
   credit "Music "Blue Feather" by Kevin MacLeod (incompetech.com) / Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0 / Trimmed and mixed for this video", real_ending true, drop_at_s null.
3. J cuts DONE: three rumble beds in the sfx file, named "J cut bed: wheelhouse engine hum (s1-c into s2-a)" 5.84 s, "J cut bed: low water bed (s3-c into s4-a)" 16.87 s, "J cut bed: wheelhouse engine hum (s5-c into s6-a)" 29.6 s, gain_db -8 (the six story sfx stay at -26). Mixer reports effects 9.
   Measured as the difference against animatic_r2 (same voice and music): each bed is about -36 dBFS RMS over its 1.1 s (-35.6, -36.0, -35.9), about 16 to 20 dB under the mix around it (-15.2, -16.8, -19.8). At -24 they measured -43 dBFS (barely there), hence -8.
   Voice over music and effects: 22.1 dB (sound_check), mixer 23.0 dB. -15.9 LUFS, true peak -2.8 dBTP, first second -17.7 LUFS, bed jump 1.5 dB.
4. Wheelhouse DONE: the dark pill was the invisible "screen" chip; it and a new "edge" target chip draw at scale 0.01. Deckhand moved to x 400 (s2-a still points straight, f0226). In s6-a he leans on "cell" (f0935) and on "fish" points straight with the fingertip stopping left of the cell, so the lit rock edge and its label read (f0975).
5. s2-c DONE: gold snap lands on "30" (f0305, 10.17 s), ONE CELL fully set at 10.532 s (f0316), 11 frames apart.
6. DONE: caption chunks and SAND AND MUD untouched; the s4-b grid is now 600 px, y 480 to 1080, clear of the caption box (f0630). s4-c/s5-a grids are 390 px, y 720 to 1110.
7. s1-c DONE: tilts to 63 degrees oblique with stronger perspective and the lattice drops up to 260 px down the shelf break on "floor" (f0161, stills_dev5 f0165/f0175). A Chrome glitch dropped the overlay when the plane crossed the eye; fixed by a shorter plane layer.
8. Shot lengths: no cut moved. s6-a gets a second composition inside it: on "protect" the camera pushes from over the shoulder onto the plotter (z 2.45 to 2.85) as the rock edge and label land. Nothing else fit without fighting a label: s4-c, s5-a and s6-b hold.

## Open notes (for the judge and the orchestrator)
- THE MUSIC CREDIT CARD COVERS THE PAYOFF. deck_reel's `credit_strip` draws a fixed dark panel (x 150 to 930, about y 560 to 1120) over the last 3.0 s (from 35.8 s). It covers the cell and the BEDROCK, ABOUT 78% PRECISE block from 35.8 s to the end, so in the video the rock label is barely seen clean (it lands at 35.83 s). The animatic had the same card. The film's own stills (stills_final) show the payoff without it. This is the tool's placement, a shared script I may not edit. A fix belongs in deck_reel (put the card in the caption band below 1130 after the voice ends, or shorten it), then re-mix only.
- The transcript still hears line 4 as "sand and mud pours"; caption and label say "calls" as briefed.
- Kit sheet corrections: section 7 says rumble beds aren't documented; `gain_db` on sfx is compressed by the mixer (a 16 dB change moved the bed about 7 dB). Section 1 still omits that `video_kit voice` drops plan.music.track_id. `motion_check --sheet` takes a path.

## Next step
The video-judge scores `film_final.mp4` (sha a8f73955...). Then the next runner runs, once:
`python3 scripts/director_room.py cut 2026-12-23 out/2026-12-23/reel/video/film_final.mp4 --score <judge cut score> --stem out/2026-12-23/reel/video/film_final.mp4.voice.flac --square out/2026-12-23/reel/video/film_final_square.mp4`

## Gemini
No paid takes this stage (prep and mix used cached takes). spent('2026-12-23') = (9, 13): 9 left for this post, 47 for the run.
