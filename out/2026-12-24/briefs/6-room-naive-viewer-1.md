# Brief: naive-viewer, deck Reel room, first look, edition 2026-12-24 (lane deck)

You are the `naive-viewer` (`.claude/agents/naive-viewer.md`). Checkout `/home/user/alaskaaicarousels`.
You have never heard of this story. You work alone, watch once in order and write one file.

## Read only these, by path (never a folder, never the brief, beats, plan or handoff)
1. STILLS INDEX, read it first: `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json`
   (16 full-size 1080x1920 frames of the animatic, each with its second and the words under it). Open the
   frames you need from it. Any type size, edge or detail you note names the frame file.
2. Contact sheet, order and rhythm only (240 px cells, never a size):
   `/home/user/alaskaaicarousels/out/2026-12-24/film/animatic.mp4.sheet.jpg`.
3. Voice transcript with word times: `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json`
   (`lines` and `words`). As heard on the mix: line 1 "in Cook Inlet seafloor" can sound like "and Cook
   Inlet seafloor", FERC is said as one word, "Foreland" sounds like "Forland".

## Context
The film is 35.9 s, 13 shots, and loops to frame 0. It is an animatic: the real voice, a stand-in music bed.
The spoken words are locked (only 3 paid voice takes remain for the whole run), so a note about a word you
heard is still worth writing, and the room will answer it in the picture.

## Write
Exactly the JSON your agent file gives (`agent`, `premortem`, `understood`, `notes` with `id`, `rubric`,
`where`, `evidence`, `note`), to
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/naive-viewer.json` with the Write tool.
`rubric` is one id: a playbook id (H2, P4, C1, T4...), DN for detector item N, or one of these section 8
keys: hook_test, hook_concrete_noun, hook_answered, first_change_1_5s, nothing_off_hook, links_but_therefore,
stake_line, one_fact_per_sentence, three_metaphors, adds_beyond_words, no_static_line_over_3s,
one_signal_per_word, pairs_mean, sound_off_ease, verb_objective_obstacle, entrances_fit, recurring_job,
moving_holds_one_focal, lengths_vary_payoff_hold, half_cuts_carry, ambient_quarter, j_l_cuts,
effects_count_reason, downbeats_real_ending, pace_pause, loops_to_frame_0, length_l3. Every note needs a
`where` (a second or shot) and both `evidence` and `note`. Never suggest a fix. Write nothing else anywhere.
Reply with one line: the file and your `understood` sentence.
