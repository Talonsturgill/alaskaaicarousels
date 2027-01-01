# handoff: 2026-12-31-velocity-2, BUILD stage done, STOPPED for the judge (room round: cut)

## Done and locked
- Line 1 re-signed (sha 4f7b27ae...96b4ca3, hook_who "Kuskokwim city", last pause 0.6). beats.json b1 and copy.json (document_title, deck_summary_line) brought into line.
- Voice locked (`submit voice`), voice_sha ebc129221b55a68650699b779becaf7289a88082b038c7c7b1233295e30ba7fe, 34.08 s, 91 words, 160.9 wpm. "city" starts 2.91 s and ends 3.19 s (H3 counts words that start by 3.15 s). The stake, "flood-threatened", ends 2.33 s.
  - First dry run: 159.6 wpm, refused with `A11: the takes read at 160 words a minute; the voice locks only at 160 to 185`. Line 4 (the slowest take, 6.36 s) was re-taken by adding a narration `pronunciations` entry, which is outside the sha. Try one, "governance", came back at 6.97 s and was not used. Try two, "framework": "FRAYM-wurk", came back at 6.08 s and is the locked take. The words did not change and there was no time-stretch.
  - voice_work/words.py now picks each line's take by its prompt hash, not by the text alone, because the cache holds two takes of line 4.
- Plan: scene_plan.json (16 shots, 35.7 s, built by build/make_plan.py), kit.json, custom/V2Film.tsx (one component draws every shot). validate is clean. Preflight scores 98 with and without the animatic. Its one fix is length_l3: the film is 35.7 s because of the voice's tail rule (last line start + take + 1.3 s = 35.61).
- Music: lofi_lion_tame_the_beast ("Tame The Beast", Lofi Lion, CC BY 4.0), logged once. All 15 cuts land on a beat. The bed plays to the last frame because the track is too short for its real ending.
- Animatic: build/animatic.mp4 was accepted, and `approved` exits 0. Plan sha 928d6b4d27824530b5c94061b0c35c080c225528e1bd01eefa58a6b5de20874d.
- Final cut: reel.mp4, sha256 e3959c608c940857937233d7669c5083883cba11857428a4cfb74e85f2f9a6ff. Square: reel_square.mp4, sha256 77ebc1264c10fe10a98c42380070d133c48cac8d6e628323740d6b9f219fef5a. Silent: film_silent.mp4, and film.json (prep output, words re-timed to the heard onsets by build/retime.py). Sound and motion pass on both. Transcript match 0.978. `cut` without a score reports 0 hard fails and only the JUDGE fix.
- Stills: cut_stills/t_<seconds>.png (18 full-size frames, covering each shot's peak and the moves). Contact sheet: reel.mp4.sheet.jpg.
- Pinterest: pin_art.png (wordless) and pin-01.jpg. The title "Alaska research turns a flood-threatened Kuskokwim city into a game" went through after a colon was refused (`no dash, colon or semicolon on a pin`). Number 10, labelled "pages, one HICSS paper".

## Next (`director_room.py status`: fix what the last cut's notes name, render again and run `cut` until it passes)
The orchestrator runs the video-judge on reel.mp4, then:
`python3 scripts/director_room.py cut 2026-12-31-velocity-2 out/velocity/2026-12-31-velocity-2/reel.mp4 --square out/velocity/2026-12-31-velocity-2/reel_square.mp4 --score <judge cut_score.json>`
A fix producer edits custom/V2Film.tsx or build/make_plan.py. Rebuild with: make_plan.py, validate, `video_kit.py install --custom custom`, prep to build/film.json, build/retime.py, render, voice.

## Open notes
- No town is named or mapped, and there is no map, so no map declaration is needed. The city is drawn generic and overhead, with the kit's ILLUSTRATION tag. The destination icons (cross, book, store, plane) and the red "CUT OFF" route are illustrations, not data from the paper.
- The film never says AI and never claims the game is public. CARE is not used.
- The four tiles in s4 carry dots, not digits, and only CAPTURE and ENCODE are named.
- Whisper hears "Kuskokwim" as "Cusco Quim". The house guide KUS-kuh-kwim was in the prompt. The judge should listen for voice_natural.
- The music credit is drawn over the last 1.5 s by deck_reel.
- Gemini takes: 9 of 18 for this post, 26 of 60 for the run. Revoices: 0 of 2.
