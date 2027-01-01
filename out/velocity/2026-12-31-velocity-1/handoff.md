# handoff: 2026-12-31-velocity-1 (wildfire spread models), BUILD stage stopped at the voice lock

Status: the room is still in round `voice`. Nothing was submitted to it. It needs a new line 1, signed by the fact-checker, before `submit voice`.

Done (all in out/velocity/2026-12-31-velocity-1/):
- lines_sha256 recomputed against narration.json: 7f206900f84111209fb84f95b004a7804ccf1acbe9946c493a9cd4ff212f96ce. It matches narration.json fact_check (by fact-checker). Lint `--film` clean, 87 words.
- beats.json and copy.json now match the signed lines ("benchmark draws on", "the 64 trained models", "five Kaggle notebooks cover ... free to reuse"). copy.document_title now says "tested on 1,115", not "trained on". The room's own room/beats.json is untouched, because beats are locked.
- The signed lines were voiced once: 5 paid takes, Sulafat, gemini-3.1-flash-tts-preview. They sit in the shared cache and are free to reuse.
  1. 4e3866f6a41ccd9d563f, 6.81 s
  2. d1dabb0a6585fbccda5f, 6.11 s
  3. a70cee0abe762770025f, 6.31 s
  4. 5d67ae81777d7d8e4e17, 5.91 s
  5. 388866ec0fa0701f704b, 6.40 s
  The takes result is in takes_result.json, in the shape `submit voice` takes.
- Heard: Zenodo came back as "Zanoto" (whisper base) even with the pronunciation guide. Kaggle was heard correctly.

Why it stopped (two voice-lock failures, and both need a text change):
1. H3 and the hook. faster-whisper hears "Alaska" (word 9 of line 1) at 3.20 s into the take, which is 3.35 s in the film. That misses 3.0 s. The room's syllable estimate puts it at 3.05 s and would let it through, but the ear and the judge would not.
2. A11 pace. Trial lock (scene_plan.py lock): length_s is 33.29, so 60*87/(33.29-0.15) = 157.5 wpm. The room locks only 160 to 185, and revoices are left, so A11 is enforced. Speech alone runs at 165 wpm. The 0.9 s of gaps plus the 0.7 s pause pull it under 160. To pass, the sum of the takes must be at most 0.375*words - 0.9 - pause (31.125 s at 87 words with a 0.6 s pause). It is 31.54 s now.
   There is no pace lever. The profile already asks for 182 wpm, and the same words re-voiced return the cached take.

Proposed for the fact-checker (same claims C14, C18, C22, same facts):
- Line 1: "Sixty four AI models predict fire spread in Alaska and Canada one day ahead, tested on past fires." That is 18 words, with hook_stake "fire spread". It removes "wild" and changes "across" to "in", so "Alaska" should land at about 2.8 s and the line should save about 0.4 s.
- hook_options[0] must equal the new line 1.
- Set pause_before_s on the last line to 0.6. That is inside the craft's 0.6 to 0.8 and outside the sha.
- Lines 2 to 5 stay as signed and their cached takes are reused. The estimated result is about 159 to 161 wpm, which is marginal. If the room still refuses A11 after the new line 1 is voiced, lengthen line 5 with short words inside 18 (for example "the preprocessing, the training and the testing"). That also needs a signature.

Next: the fact-checker re-signs narration.json (new lines_sha256). Then the build producer runs `deck_reel.py --film x --measure --copy .../copy.json --out x` (only line 1 is paid), checks Alaska by 3.0 s with whisper, builds takes_result.json from the cache ids and runs `director_room.py submit 2026-12-31-velocity-1 voice narration.json takes_result.json`. After that comes the plan per the original notes below.

Picture ideas (unchanged): an Alaska and Canada map from the gazetteer, a 64-cell model grid, a fire perimeter growing day by day with yesterday's burn outweighing the model boxes, and the Zenodo record dated December 30th as the payoff hold.
Never claim: 50 m tiles, the slope/EVI/LAI ablations, the Alaska share of the 1,115 fires, that any agency uses these models, that the authors are from Alaska, that anyone can reproduce the results, or that the models were "trained on" all 1,115 fires.

Gemini takes left: 13 for this post (5 spent). The run shows 11 spent, the others from other editions.
No judge brief was written, because no cut exists yet.
