# D. Sound design, mixing, captions and on-screen text

Research dossier for 30 to 60 second vertical AI-news explainers (Remotion, Gemini TTS voice, music bed, burned-in captions). Every claim is tagged [SOURCED: url] or [REASONING]. "Data" means a measurement, standard or study. "Practice" means practitioner advice without controlled evidence. Numbers that are my own derivations say so.

Compiled 2026-12-09.

---

## 1. Loudness: what the platforms do and what to deliver

### 1.1 The standards

| Standard / platform | Integrated target | True peak | Type |
|---|---|---|---|
| EBU R128 (broadcast, Europe) | -23 LUFS, tolerance +/-0.5 LU (+/-1 LU for live) | -1 dBTP max | Data (standard) [SOURCED: https://en.wikipedia.org/wiki/EBU_R_128] |
| ATSC A/85 (broadcast, US), 2026 revision draft | -24 LKFS +/-2 LU | -2.0 dBTP +/-0.5 dB | Data (standard) [SOURCED: https://www.production-expert.com/production-expert-1/atsc-a/85-loudness-spec-updated-whats-changed-and-what-you-need-to-do] |
| Spotify | -14 LUFS default, -11 Loud, -19 Quiet, measured per ITU-R BS.1770 | below -1 dBTP; below -2 dBTP if master is louder than -14 LUFS | Data (platform doc) [SOURCED: https://support.spotify.com/ca-en/artists/article/loudness-normalization/] |
| YouTube, Tidal, Amazon Music | -14 LUFS | not stated | Data (secondary) [SOURCED: https://en.wikipedia.org/wiki/EBU_R_128] |
| Apple Music | -16 LUFS | not stated | Data (secondary) [SOURCED: https://en.wikipedia.org/wiki/EBU_R_128] |

- EBU R128 meters use a 400 ms window for momentary loudness and a 3 s window for short-term loudness. These are the two windows an automated checker should use for per-moment voice vs music checks. [SOURCED: https://en.wikipedia.org/wiki/EBU_R_128]
- The 2026 A/85 revision says long-form is measured dialogue-gated (the dialogue anchors loudness) while short-form (commercials, interstitials, music videos) is measured full-program. A 45 s social explainer is short-form in this sense. [SOURCED: https://www.production-expert.com/production-expert-1/atsc-a/85-loudness-spec-updated-whats-changed-and-what-you-need-to-do] The article cites an 8 July 2026 draft, so treat these values as provisional.

### 1.2 What the short-form platforms actually deliver (measured)

- An open dataset of 135 public videos measured with ffmpeg's ebur128 filter on 12 October 2026 found:
  - Instagram Reels median -14.1 LUFS, 92% within +/-1 LU of -14, none louder than -14.0. Conclusion: Instagram normalizes to about -14 LUFS.
  - TikTok median -21.2 LUFS, only 10% within +/-1 LU of -14. Conclusion: TikTok does not level delivered files, so quiet uploads stay quiet.
  - YouTube Shorts median -19.6 LUFS, 7% within +/-1 LU of -14. Shorts keep the uploaded level.
  [SOURCED: https://github.com/shortformkit/short-form-video-delivery-2026] Caveat from the authors: 20 large accounts, logged out, from Switzerland, "a snapshot, not a census". Confidence moderate.
- YouTube (main player) turns loud content down but does not turn quiet content up. The "content loudness" figure in Stats for Nerds is the dB difference from YouTube's reference. A video 6 dB over reference is played 6 dB quieter. [SOURCED: https://productionadvice.co.uk/stats-for-nerds/]
- TikTok publishes no loudness target. Claims that TikTok "softly" normalizes are unsourced. [SOURCED: https://magicmaster.pro/blog/tiktok-mastering-loudness]

### 1.3 What this means for the pipeline

- Upload at -14 LUFS integrated (+/-1 LU), true peak at or below -1.0 dBTP. Rationale. Instagram will land you at -14 anyway. TikTok and Shorts will play what you send, and at -14 you will be louder than their measured medians (-21, -19.6) without being turned down on YouTube or clipped on AAC encode. [REASONING, built on the sources above]
- Do not go louder than -13 LUFS. Above -14 you gain nothing on Instagram and YouTube (they turn you down) and Spotify's guidance says lossy encoding then needs -2 dBTP headroom. [REASONING + SOURCED: https://support.spotify.com/ca-en/artists/article/loudness-normalization/]
- A quiet upload (for example -20 LUFS) is a real failure on TikTok and Shorts because nothing lifts it. [REASONING from the measured delivery data]

---

## 2. Voice vs music bed

### 2.1 The research number (data)

The best controlled source is AES Convention Paper 10175 (Torcoli et al., 2019) on "loudness difference" (LD) between speech and background, measured in LU.

- Recommended defaults. At least 10 LU between commentary and music. At least 15 LU between commentary and ambience. Suggested upper aesthetic limit 15 LU for commentary over music. [SOURCED: https://salford-repository.worktribe.com/OutputFile/1489990]
- Non-experts preferred LDs about 4 LU higher than experts (that is, they wanted the music quieter than mixers do). Non-expert interquartile range for commentary over music was 6.5 to 15.4 LU. Listeners were comfortable within about +/-3 LU of their preferred value. [SOURCED: same]
- German public broadcasters recommend at least 7 LU. Listeners over 50 preferred at least 7 LU. The BBC suggests trying a 4 dB reduction of music, which "allowed people across the demographic to hear dialogue". [SOURCED: same]

Implication. Professional mixers (and AI pipelines tuned by ear on studio monitors) systematically set music too loud for ordinary listeners. On a phone speaker in a noisy room the gap should be at the high end. Target 12 to 15 LU of voice-over-music while the voice is speaking, measured on short-term (3 s) loudness. [REASONING]

### 2.2 Practitioner numbers (practice)

- "Music should generally sit between -18dB and -25dB under interview dialogue", with a wider -18 to -30 dB elsewhere on the same page. Dialogue peaks -6 to -12 dB. [SOURCED: https://nhtraining.syr.edu/the-art-of-sound-mixing/]
- Dialogue -18 to -9 dB, music alone -18 to -22 dB, music under dialogue -30 to -35 dB, sound effects -10 to -20 dB. Units are meter dB, not LUFS. [SOURCED: https://www.epidemicsound.com/blog/audio-mixing-for-video]
- Overall mix around -12 dB, dialogue -12 to -15 dB, music -18 to -22 dB, SFX -10 to -20 dB with occasional spikes to -8 dB. [SOURCED: https://premiumbeat.com/blog/how-to-set-audio-levels-for-video]

These are peak-meter figures and are inconsistent with each other. Use them only as a sanity check. The LU-based figure from Torcoli is the one to automate because it is measured the same way the platforms measure. [REASONING]

### 2.3 Ducking (sidechain) settings

- Sound On Sound's ducking recipe (dialogue bus keys a compressor on the music bus). Ratio about 2:1. Attack 15 to 20 ms. Release very slow, "sometimes as much as 600 or 700 ms", so the music does not swell in short pauses between phrases. 1 to 2 dB of ducking is often enough for clarity in a music mix. Aim for ducking nobody notices. [SOURCED: https://www.soundonsound.com/techniques/duck-tales] Practice.
- Torcoli et al. define attack, release and hold for ducking but did not test values. [SOURCED: https://salford-repository.worktribe.com/OutputFile/1489990]
- Murch on Apocalypse Now dropped the music under a key line of dialogue: "when something new is needed, remove something else". [SOURCED: https://rompus-public.pages.dev/portfolio/dense_clarity_by_walter_murch.pdf]

Recommended implementation for a code-rendered video. Do not rely on a compressor. You know every word's timestamp from the TTS, so write a deterministic gain envelope. [REASONING]
- Static music level set so voice-over-music LD is about 9 to 10 LU before ducking.
- Duck a further 3 to 5 dB while the voice is active (the BBC's "try 4 dB"). Total LD while speaking lands at 12 to 15 LU.
- Ramp down 60 to 120 ms before the first syllable of a phrase (pre-roll, which a real-time compressor cannot do). Hold through gaps shorter than 700 ms (matches the SOS release figure). Ramp back up over 300 to 500 ms only in gaps of 700 ms or longer.
- On a deliberate beat (a reveal, a pause for effect) let the music swell up to 6 dB for that gap. This is where music does storytelling.

### 2.4 How many things can play at once

- Murch's "Law of Two-and-a-Half": an audience can follow about two and a half layers of the same kind of sound. Spread across the spectrum from "encoded" (speech) to "embodied" (music), with effects in between, about five layers is "the maximum that can be tolerated". [SOURCED: https://rompus-public.pages.dev/portfolio/dense_clarity_by_walter_murch.pdf]
- Mix dialogue first, then add each next most important layer and check it against what is already built. A constantly dense track is as tiring as a constantly loud one, so vary density with the story. [SOURCED: same]
- Practical cap for a 45 s explainer. Voice + music + at most one SFX at any instant. Two SFX may overlap only in a gap with no voice. [REASONING from Murch]

---

## 3. Music from frame 0, music as structure, and editing music

### 3.1 Why sound comes first on these platforms

- TikTok/Kantar "Power of Sound" (2021): 88% of TikTok users say sound is essential to the platform experience. 73% say they "stop and look" at ads with audio. [SOURCED: https://www.socialmediatoday.com/news/tiktok-shares-new-insights-into-the-importance-of-sound-for-marketing-promo/601569]
- TikTok's own creative guidance: "Sound should be a starting point for all your TikTok content". It recommends narration for connection and sound effects "to emphasize key moments", plus captions for accessibility. The supporting stats come from TikTok-commissioned studies (Hotspex, MRC Data, Material, Nielsen, Kantar) with no sample sizes published. [SOURCED: https://ads.tiktok.com/business/en-US/amp-blog/evolution-of-sound-volume-2] Confidence moderate (vendor research).
- Meta: "Reels default to Sound On." In a meta-analysis of 15 split tests, 9:16 video with audio and key messages in the safe zone had 34.5% lower cost per result than image ads on Reels. [SOURCED: https://www.facebook.com/business/ads/facebook-instagram-reels-ads]
- Kurzgesagt's published process puts custom music and SFX from Epic Mountain last, after animation, and says "You wouldn't guess what a difference this step makes if you haven't heard a video without their music and sfx." The narrator's voiceover "provides the timing for the animation team". [SOURCED: https://kurzgesagt.org/youtube/] I could not find a published long-form Epic Mountain interview on method. What is on record is this process page.

Takeaway for the pipeline. Voice is the master clock. Picture is cut to the voice. Music is chosen and edited to the voice and picture structure, never dropped on as wallpaper. [REASONING from the Kurzgesagt process]

### 3.2 Music is structure

- Music sets edit pace. You can "cut on every beat; every two to four beats or cut with the phrases in the music", and vary cut lengths ("one clip runs for four beats while others are on screen for one or two beats"). [SOURCED: https://www.videomaker.com/article/c4/15659-trimming-music-for-time]
- Mark section starts (intro, verse, chorus) and cut the music only at section boundaries. Downbeats that collide after an edit are fixed by trimming one clip by a single frame. "Never just 'fade out' your audio again!" [SOURCED: https://www.premiumbeat.com/blog/timing-music-for-video-editing/]
- Sound design practitioners start with music because it shapes everything else, then build a short demo of the sound design. [SOURCED: https://www.schoolofmotion.com/blog/sono-sanctus-podcast-podcast]

Beat math for Remotion (my derivation). [REASONING]
- frames per beat = fps x 60 / BPM. At 30 fps and 120 BPM, a beat is 15 frames, a 4/4 bar is 60 frames (2.0 s), an 8-bar phrase is 480 frames (16 s).
- A 45 s video at 120 BPM holds about 22 bars, so roughly three 8-bar phrases. That is the natural three-act shape. Hook phrase (0 to 16 s), development phrase (16 to 32 s), payoff phrase plus ending (32 to 45 s).
- At 100 BPM a beat is 18 frames, a bar 72 frames (2.4 s). At 90 BPM a beat is 20 frames.
- Scene changes, text slams and SFX hits land on beats (ideally the downbeat of a bar). Allow +/-1 frame (33 ms at 30 fps). Humans detect audio-visual asynchrony much beyond that on hard transients. The frame tolerance is my rule, not a sourced threshold.

Music from frame 0 without a weak start. Do not start the track at its own soft intro. Start at a bar line inside an energetic section, or use a track whose bar 1 already has rhythm. A fade-in at frame 0 longer than about 6 frames is the same as starting in silence. [REASONING]

### 3.3 Ending on a resolution

- Fade-outs are weak because songs build to a definitive ending that gives closure. Technique ("capping"). Take the last 10 or so seconds of the track, place that ending so its final hit lands at the video's last frame, align the waveforms, cut both tracks at a matching transient, add a small crossfade. [SOURCED: https://www.premiumbeat.com/blog/cap-your-music-tracks-for-a-smooth-ending/]
- Crossfades of "a second or two" between music sections. Dialogue over the transition masks a less-than-perfect crossfade. [SOURCED: https://www.videomaker.com/article/c4/15659-trimming-music-for-time]

Automatable version (back-timing). [REASONING]
1. Pick the track's final cadence or final hit (last downbeat with energy, then decay).
2. Place it so the final hit lands on the last spoken word's end plus 0 to 1 bar, and the decay tail runs to the last frame.
3. Work backward. Remove whole bars (or whole 4- or 8-bar phrases) from the middle so the head starts at frame 0 on a bar line.
4. Splice only on downbeats, with a 20 to 60 ms crossfade at a transient, or 1 to 2 s if bridging sections under voice.
5. Reject any edit where the splice lands mid-bar or where the beat grid jumps (detected as onset spacing changing by more than 1 frame across the splice).

### 3.4 Music choice and emotion

- Kurzgesagt commissions a specific score per video "to give it a unique mood and emotional impact". [SOURCED: https://kurzgesagt.org/youtube/]
- Pitched sound effects can clash with the music key. "Dissonance is always a concern when a sound with pitch enters a track." [SOURCED: https://www.schoolofmotion.com/blog/sono-sanctus-podcast-podcast]

For a news explainer the track must match the story's emotional register (regulatory threat = tension, launch = momentum, absurd story = playful). A single house track on every story flattens every story to the same feeling. A director agent should pick from a tagged library by mood, BPM and section map, not at random. [REASONING]

---

## 4. Sound effects tied to action

### 4.1 Why sync points work (theory)

- Chion, Audio-Vision. Synchresis is "the forging of an immediate and necessary relationship between something one sees and something one hears". Falls, blows and explosions on screen take on "consistency and materiality through sound". [SOURCED: https://dalena.github.io/art5001/supplements/MICHEL_CHION_PROJECTIONS_OF_SOUND_ON_IMAGE.pdf]
- Synchresis is "the mental fusion between a sound and a visual when these occur at exactly the same time". An axe chop synced to a bat hit reads as a forceful hit, not an error. [SOURCED: https://filmsound.org/chion/sync.htm] Implication. Exact timing matters more than which sound you pick.
- "Added value" is the expressive and informative value with which a sound enriches an image, creating the impression that the information "naturally" comes from the image. It "gives the (eminently incorrect) impression that sound is unnecessary." [SOURCED: https://dalena.github.io/art5001/supplements/MICHEL_CHION_PROJECTIONS_OF_SOUND_ON_IMAGE.pdf] This is why a motion graphic with no sound reads as a slideshow even when the animation is good.
- Points of synchronization reinforce an "effect of meaning", and the moment of pairing must be noticeable. [SOURCED: https://scalar.usc.edu/works/audiovisualities/point-of-synchronization]
- Murch: once there are three or more footsteps the ear hears a group, so capture the group's energy, not each step. [SOURCED: https://rompus-public.pages.dev/portfolio/dense_clarity_by_walter_murch.pdf] For motion graphics this means a 12-item list animating in gets one texture sound, not 12 ticks.

### 4.2 Motion-graphics practice

From the Sono Sanctus team on School of Motion. [SOURCED: https://www.schoolofmotion.com/blog/sono-sanctus-podcast-podcast]
- Whooshes are used constantly. "You don't want to like draw too much attention to it, but you need to put something there." Neutral, "bland and boring, but they work."
- Once music kicks in, "the sound design needs to take up less space."
- "Remove things more than I want to add."
- Pick "several moments that would stand out" and keep the rest abstract and secondary.
- "Not everything does need sound design." Some explainers are fine with music and voice only.
- A sound out of sync with the drawn action immediately sounds out of place.

### 4.3 Mickey-Mousing: when it works and when it is cheesy

- Mickey-Mousing is syncing music tightly to small on-screen actions. It suits comedy, parody and period pieces. Overuse makes the music call attention to itself and pulls viewers out of the scene. A chase where every action got a musical pop was the example of overdoing it. [SOURCED: https://flypaper.soundfly.com/write/film-music-mickey-mouse-operation/]

Rule for news explainers. Sync hits to meaning, not to motion. A hit belongs on the moment the viewer should feel something (the number lands, the ruling drops, the twist). A hit on every element that slides in is Mickey-Mousing and reads as cheap. [REASONING from the sources above]

### 4.4 SFX vocabulary and budget (practice + reasoning)

| Event in picture | Sound | Timing |
|---|---|---|
| Scene transition (wipe, push) | soft whoosh, rising into the cut | whoosh peak on the cut frame |
| Key number or headline reveal | low hit or impact, short | transient on the frame the text is fully readable |
| Item appears in list | single soft tick or texture for the whole group | first item only, or a group texture (Murch) |
| Stamp, gavel, verdict | designed hit matched to the visual metaphor | on contact frame |
| Glitch, error, AI failure | digital glitch burst | on the glitch frames only |

Budget for a 45 s video: 4 to 8 designed SFX, with 1 to 3 "big" hits at the story's turning points. More than about one SFX every 4 seconds starts to read as Mickey-Mousing. [REASONING, extrapolated from "several moments that would stand out"]

SFX level while the voice is speaking: momentary loudness at least 6 LU below the voice. In a voice gap an SFX hit may reach voice level. Never put a hit on top of a stressed syllable. [REASONING based on the Torcoli LD logic and Murch's dialogue-first rule]

---

## 5. Voice

### 5.1 Pace

- Average US English conversation is about 150 wpm (National Center for Voice and Speech, as cited). Audiobooks and podcasts are commonly given as 150 to 160 wpm, unsourced on that page. [SOURCED: https://virtualspeech.com/blog/average-speaking-rate-words-per-]
- BBC R&D found viewers rated 175 wpm "about right", 230 wpm too fast and 115 wpm too slow, and concluded "the best speed for subtitles is the speed of the speech". An earlier study found 9% judged 170 wpm too fast and 28% judged 200 wpm too fast. [SOURCED: https://bbcbreakingnews.pages.dev/rd/blog/2015-09-how-fast-should-subtitles-be] (mirror of the BBC R&D blog post by James Sandford, 11 Sept 2015)
- Speeding lecture video up to 2x did not significantly hurt test performance across four experiments, though the authors "do not advise exceeding 2x". [SOURCED: https://link.springer.com/article/10.1007/s10648-024-09917-7] Comprehension has headroom. Short-form can be brisk.

Target for 30 to 60 s news explainers: 160 to 185 wpm average, with deliberate slow-downs on the key line. Below 145 wpm feels slow for the format. Above 200 wpm the captions become unreadable (see section 6). A 45 s video at 170 wpm is about 125 to 130 words. [REASONING]

### 5.2 Pauses and emphasis with Gemini TTS

From Google's Gemini speech-generation docs. [SOURCED: https://ai.google.dev/gemini-api/docs/speech-generation]
- Put pauses inline with `<short pause>` or `<long pause>` at exact points in the script.
- Emphasis: "Capitalize specific words in the transcript."
- Turn-wide delivery (emotion, prosody, pacing, volume) goes in `speech_metadata.style`. Permanent traits belong in a designed voice, not a long style block.
- Test with an empty style first, then add short style strings only where needed. "Extra prompt text increases drift." Split long outputs into shorter turns rather than stronger style prompts.
- Sound-effect tags are discouraged. Use human vocalizations only.

Script rules derived from this. [REASONING]
- One `<short pause>` after the hook line, one `<long pause>` before the payoff reveal (this is the gap where the music swells and the hit lands).
- Capitalize at most one word per sentence. Capitalizing many words flattens emphasis the same way a hit on every element does.
- Generate the voice in sentence- or beat-sized chunks with one consistent designed voice, then concatenate. This reduces drift and gives exact per-beat timestamps for the music and SFX grid.
- Get word-level timestamps (forced alignment on the TTS output) because captions, ducking and SFX all key off them.

---

## 6. Captions and on-screen text

### 6.1 Evidence that captions matter (and how strong it is)

| Claim | Source | Strength |
|---|---|---|
| Captions increase Facebook video view time by 12% | Facebook study, via 3Play Media [SOURCED: https://www.3playmedia.com/blog/captions-increase-viewership-for-facebook-video-ads/] | Platform data, method not public. Moderate |
| Captioned YouTube videos gained 7.32% more views overall, 13.48% in first 14 days; 125 captioned vs 209 control videos, 8 channels | Discovery Digital Networks [SOURCED: https://www.3playmedia.com/case-studies/discovery-digital-networks/] | Controlled field test, vendor-published. Moderate |
| 80% more likely to watch an entire video when captions are available; 92% view with sound off on mobile; 83% overall | Verizon Media / Publicis Media survey of US adults [SOURCED: https://www.nexttv.com/news/mobile-videos-often-watched-without-audio-study-finds] | Self-report survey (n=5,616, April 2019, per [SOURCED: https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/]). Low to moderate |
| Captions in first 6 s lifted "stirred emotions" 42% and "informative" 14% in ad tests | Verizon/Publicis, via 3Play [SOURCED: https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/] | Survey. Low to moderate |
| Subtitles raised completion 6.84% to 7.09% on long Facebook videos | Adaptly / Refinery29 [SOURCED: https://www.mediapost.com/publications/article/262470/subtitles-boost-long-form-video-engagement-in-face.html] | Field test, small lift. Moderate |
| Subtitles increased viewing time 40%, completion 91% vs 66% | PLYmedia, reported 2009 [SOURCED: https://www.newstex.com/blog/the-age-of-subtitles-returns-this-time-to-online-video] | Vendor claim, 17 years old, no method. Low |

The widely repeated "69% watch with sound off in public" line attributed to Verizon/Publicis: I could not confirm it on a page I could read. The figures I did confirm are 92% mobile and 83% overall from the NextTV report. [SOURCED: https://www.nexttv.com/news/mobile-videos-often-watched-without-audio-study-finds]

Note the tension. Meta now says Reels default to sound on [SOURCED: https://www.facebook.com/business/ads/facebook-instagram-reels-ads] and TikTok is sound-first. The sound-off numbers come from 2019 feed-video surveys. Captions are still required (Facebook feed, LinkedIn and X autoplay muted, plus accessibility), but the video must also work fully with sound on. [REASONING]

- With sound off, people spend longer on subtitles (996 ms to 1,253 ms mean dwell per subtitle) and subtitles feel faster. Subtitles "are great gaze attractors". [SOURCED: https://pmc.ncbi.nlm.nih.gov/articles/PMC11458047/] Captions pull the eye away from the picture, so every caption costs visual attention.

### 6.2 Readability numbers

Netflix English (USA) timed text. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide]
- Max 42 characters per line. Max 2 lines. Prefer one line.
- Reading speed up to 20 characters per second (adults), 17 cps (children).
- Break after punctuation, before conjunctions and prepositions. Keep article+noun, first+last name, subject+verb together. Prefer a bottom-heavy pyramid. Avoid a top line of one or two words.

Netflix general requirements. Minimum 5/6 s per event, maximum 7 s. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements]

Netflix timing. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines]
- In-time on the first frame of audio (1 to 2 frames tolerance).
- Out-time ideally at least 0.5 s after the audio ends.
- Minimum 2 frames between subtitles. Gaps should be either 2 frames or at least 0.5 s. Close shorter gaps by extending the previous subtitle ("chaining").
- On a shot change within 0.5 s of dialogue start, set the in-time to the shot change.

BBC. 160 to 180 wpm, or 0.33 to 0.375 s per word, roughly 0.3 s per word minimum on screen. Max line length 68% of 16:9 width. Two lines max. Break at punctuation. The guidelines note they are for TV and "not always optimal for online video". [SOURCED: https://clevercast.com/bbc-subtitling-guidelines] (third-party copy of the BBC guidelines)

US FCC caption quality standard (47 CFR 79.1(j)(2)). Accuracy (words in order spoken, no substituted names), synchronicity (appear as speech begins, end when it ends), completeness (start to end), placement (must not block important visual content). [SOURCED: https://www.law.cornell.edu/cfr/text/47/79.1] A sound standard to borrow for the checker even though it does not bind social video.

Translating to short-form burned-in captions. [REASONING]
- Characters per word in English average about 5 to 6 including the space. 170 wpm is about 15 to 17 cps, under Netflix's 20 cps ceiling. 200 wpm is about 18 to 20 cps, at the ceiling. So the voice pace limit in section 5 and the caption limit agree.
- Short-form styles show 1 to 5 words per chunk, which violates the 5/6 s minimum. That rule exists so a full sentence can be read. For a 2 to 4 word chunk the reading need is about 0.3 s per word (BBC), so a floor of 0.5 s (15 frames at 30 fps) per chunk is defensible. Where speech is faster than that, merge words into a longer chunk rather than flash them.
- Chunk at phrase boundaries using Netflix's break rules. Never split "Texas Attorney" / "General", "$40" / "million", "OpenAI's" / "model".

### 6.3 Captions vs on-screen text, and the redundancy principle

- Mayer's redundancy principle. Across four comparisons, omitting redundant on-screen text from a narrated animation produced a median effect size greater than 1. [SOURCED: https://www.oreilly.com/library/view/e-learning-and-the/9780787986834/9780787986834_evidence_for_omitting_redundant_on-scree.html]
- Yue, Bjork and Bjork (2013): text identical to the narration, shown with a picture, hurt recall and transfer versus no text. Abridged or slightly reworded text helped. Very different text hurt as much as identical text ("too much difference overloads working memory"). Labels of "two or three words from the narration that appeared next to relevant portions of the image" improved recall (Mayer and Johnson 2008). Learners preferred identical text even though it taught worse. [SOURCED: https://sites.lifesci.ucla.edu/psych-bjorklab/wp-content/uploads/sites/13/2016/07/YueBjorkBjork2013_redundancy.pdf]
- Without graphics on screen, concurrent spoken and printed text can help. [SOURCED: https://www.oreilly.com/library/view/e-learning-and-the/9780787986834/9780787986834_evidence_for_including_redundant_on-scre.html] (preview only, full condition behind paywall)

What this means. [REASONING]
1. The burned-in caption track exists for sound-off viewers and accessibility. Keep it visually quiet (one style, one position, no per-word jumping) so it does not compete with the picture.
2. On-screen text graphics are a different layer. They carry 1 to 4 word labels, the key number, the name, the verdict. They sit next to the thing they label (Mayer and Johnson). They are allowed and encouraged.
3. Never show a full-sentence text graphic that repeats the narration while captions are also running. That is triple redundancy (voice + caption + graphic) and is the slideshow failure.
4. When a big key-number graphic appears, the caption can drop that chunk's emphasis styling, because the graphic is now the emphasis. One emphasis per moment.
5. Do not chase preference. Viewers say they like verbatim text everywhere; the evidence says it lowers understanding.

### 6.4 Safe zones (1080 x 1920)

- Meta Reels ads (official): "Keep the bottom 35% of your 9:16 creative free of text, logos, and other key elements." 35% of 1920 = 672 px, so the content floor is y = 1248. Meta does not give official top or side numbers in text. [SOURCED: https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads]
- TikTok publishes safe-zone template files but no numbers in text. Measured from TikTok's In-Feed Standard template scaled to 1080 x 1920: top 240 px, bottom 660 px, left 120 px, right 120 px plus a 180 px wide column on the lower right for action buttons rising 1,080 px from the bottom. With a four-line ad caption the bottom clearance grows to 1,014 px. [SOURCED: https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs] (third-party measurement, verified against the template only by that author)
- TikTok's spec page confirms that the safe zone depends on dimensions, caption length and extra formats. [SOURCED: https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?redirected=1]
- Google's YouTube safe-zone PDF provides a vertical overlay image but no numbers in text. [SOURCED: https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf]

Universal safe box for all platforms (my composite, measure against each platform's overlay PNG before trusting it). [REASONING]
- Content: x 120 to 900, y 240 to 1248.
- Captions: block bottom edge at or above y 1240, block width at most 720 px, so x 160 to 880. This also keeps the caption out of the TikTok right action column, which in the measured template rises to y 840.
- Lower-right quadrant (x > 900, y > 840): nothing readable.
- Long post captions on the platform push the bottom UI higher (TikTok's 1,014 px). Keep post copy short or keep captions in the y 900 to 1240 band.

### 6.5 Font size and contrast

- WCAG text contrast minimum 4.5:1 between text and its background. The relaxed size threshold is 18 pt regular or 14 pt bold, "approximately 18.5px and 24px". [SOURCED: https://www.w3.org/WAI/WCAG21/Techniques/general/G18]
- Over moving video the background is not controlled, so contrast must come from a stroke, shadow or box behind the text. [REASONING]

Pixel derivation. [REASONING] A typical phone shows the 1080 px video about 390 CSS px wide (iPhone 12 to 16 base models are 390 points wide), so 1 CSS px is about 2.77 video px. WCAG's 24 px "large" threshold maps to about 66 px in the 1080 frame.
- Captions: 60 to 72 px cap-height-equivalent font size, bold, white with 6 to 10 px dark stroke or a 70 to 85% opacity box. At 64 px bold, average character width is about 34 px, so a 720 px block holds about 20 characters per line. Two lines max, so at most about 40 characters per chunk.
- Labels and key numbers: 90 to 200 px. The key number should be the biggest thing on screen for that beat.
- Nothing smaller than 48 px (about 17 CSS px) anywhere, including source lines and dates.

---

## Rules for a director agent and an automated checker

Each rule is measurable. "Block" = fail the render and remake. "Warn" = log and let the director decide.

### Loudness and mix (measure with ffmpeg `ebur128` with `peak=true`, or pyloudnorm)
1. Integrated loudness of the final mix = -14.0 LUFS +/-1.0 LU. Block outside -15.0 to -13.0. [SOURCED: Spotify and the shortformkit delivery data above]
2. True peak at or below -1.0 dBTP. Block above -1.0. [SOURCED: https://support.spotify.com/ca-en/artists/article/loudness-normalization/]
3. Music present from frame 0. Music-stem momentary loudness in the first 400 ms at least -30 LUFS, and any fade-in at most 6 frames. Block if violated. [Owner rule plus REASONING]
4. Voice-over-music loudness difference. Render voice and music stems separately. For every 3 s short-term window where voice is active, LD = voice short-term LUFS minus music short-term LUFS. Median LD between 12 and 15 LU. Block if any window is under 9 LU (music fighting the voice). Warn if median over 18 LU (music too buried to carry emotion). [SOURCED: https://salford-repository.worktribe.com/OutputFile/1489990, thresholds are my application]
5. Ducking envelope. Duck starts 60 to 120 ms before phrase onset. No release in gaps under 700 ms. Release ramp 300 to 500 ms. Block if music gain rises and falls more than 3 dB within any 700 ms gap ("pumping"). [SOURCED: https://www.soundonsound.com/techniques/duck-tales, values adapted]
6. SFX while voice is active: SFX momentary loudness at least 6 LU below voice momentary loudness. Block otherwise. [REASONING]
7. Layer cap: at most 3 simultaneous sources (voice, music, one SFX) while voice is active. Block on a 4th. [SOURCED: https://rompus-public.pages.dev/portfolio/dense_clarity_by_walter_murch.pdf, cap is my application]
8. Silence check: no window over 300 ms where the whole mix is below -45 LUFS momentary, except the final 0.5 s tail. Block. [REASONING]

### Music editing
9. Every music splice lands on a detected downbeat +/-1 frame. Block otherwise. [SOURCED: https://www.premiumbeat.com/blog/timing-music-for-video-editing/, tolerance REASONING]
10. The video's last 2 s contain the track's real ending (final cadence or hit), not a gain fade. Block if the music envelope in the last 2 s is a linear or exponential fade of a sustained section. [SOURCED: https://www.premiumbeat.com/blog/cap-your-music-tracks-for-a-smooth-ending/]
11. Scene cuts and big reveals fall on beats. At least 70% of scene boundaries within +/-1 frame of a beat, and every "big hit" moment on a bar downbeat. Warn under 70%. [REASONING]
12. Music track mood tag must match the story mood the director assigned. The same track may not be used twice in 7 days on one brand. Warn. [REASONING, aligns with the owner's no-repeat policy]

### Sound effects
13. 4 to 8 designed SFX per 45 s, at most 3 "big hits". Warn outside the range. Block if more than 1 SFX per 2 s over any 10 s window (Mickey-Mousing). [REASONING from https://flypaper.soundfly.com/write/film-music-mickey-mouse-operation/ and https://www.schoolofmotion.com/blog/sono-sanctus-podcast-podcast]
14. Every SFX transient within +/-1 frame of its visual event frame (the frame the element reaches full position or full opacity). Block outside +/-2 frames. [SOURCED: https://filmsound.org/chion/sync.htm, tolerance REASONING]
15. Every SFX must be tied to a script beat with meaning (number, verdict, turn). The director writes a one-line reason per SFX. SFX with no reason are removed. [REASONING]
16. Pitched SFX must be in the music's key or unpitched. Warn. [SOURCED: https://www.schoolofmotion.com/blog/sono-sanctus-podcast-podcast]

### Voice
17. Average speaking rate 160 to 185 wpm from word timestamps. Block under 140 or over 200. [SOURCED: https://bbcbreakingnews.pages.dev/rd/blog/2015-09-how-fast-should-subtitles-be, range REASONING]
18. At least one `<long pause>` (300 ms or more of no speech) before the payoff line, and no single unbroken run over 12 s without a pause of 150 ms or more. Warn. [REASONING, mechanism SOURCED: https://ai.google.dev/gemini-api/docs/speech-generation]
19. At most one capitalized emphasis word per sentence in the TTS script. Block more. [REASONING]
20. Voice short-term loudness steady. Voice-only short-term LUFS standard deviation under 2 LU across the video. Warn above (TTS chunks generated at different levels). [REASONING]

### Captions
21. Caption word accuracy 100% against the TTS script, words in spoken order. Proper nouns exact. Block on any mismatch. [SOURCED: https://www.law.cornell.edu/cfr/text/47/79.1]
22. Caption sync. Each chunk appears within 2 frames of its first word's audio onset (never before by more than 2 frames) and stays at least until its last word ends. Block outside. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines]
23. Reading speed at most 20 characters per second per chunk (spaces counted). Block above. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide]
24. Chunk on screen at least 0.5 s (15 frames at 30 fps), max 2 lines, max about 20 characters per line at 64 px. Block violations. [REASONING adapted from Netflix and BBC]
25. Gaps between chunks are either 0 to 2 frames or at least 0.5 s. Block gaps of 3 frames to 0.5 s (flicker). [SOURCED: Netflix timing guide above]
26. Line breaks never split article+noun, name+surname, number+unit, or a currency value. Block. [SOURCED: Netflix English guide above]
27. Completeness. Captions run from the first spoken word to the last. Block any spoken word without a caption. [SOURCED: https://www.law.cornell.edu/cfr/text/47/79.1]

### On-screen text and layout
28. No text outside the universal safe box (x 120 to 900, y 240 to 1248). Caption block inside x 160 to 880, bottom edge at or above y 1240. Block. [SOURCED: https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads and https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs, composite REASONING]
29. Minimum text size 48 px. Captions 60 to 72 px. Key number 90 px or larger. Block under 48. [REASONING from https://www.w3.org/WAI/WCAG21/Techniques/general/G18]
30. Text contrast at least 4.5:1 against the pixels behind it in every frame, measured on the local background (or a stroke/box present). Block. [SOURCED: same WCAG technique]
31. Redundancy. No on-screen text graphic longer than 6 words that repeats the narration verbatim while captions run. Labels must be 1 to 4 words and placed near the thing they label. Block over 6 verbatim words. [SOURCED: https://sites.lifesci.ucla.edu/psych-bjorklab/wp-content/uploads/sites/13/2016/07/YueBjorkBjork2013_redundancy.pdf]
32. One emphasis per moment. Never a key-number slam, a caption highlight and an SFX hit on three different frames within the same 0.5 s. They land on the same frame or are separated. Warn. [REASONING]

### Director-room questions for every beat (process, not thresholds)
- What should the viewer feel at this second, and which single element (voice inflection, music swell, hit, picture) carries it?
- What is the sync point and on which frame does it land?
- What can be removed so the one important thing is heard? (Murch: remove something to add something.)
- Does the picture show something the words do not? If the picture only illustrates the caption, it is a slideshow. [REASONING]

---

## Failure examples

1. Music fighting the voice. Music at a constant level with the voice laid on top, LD around 6 LU. Consonants vanish on phone speakers and older listeners give up. Rule 4 catches it. [SOURCED: https://salford-repository.worktribe.com/OutputFile/1489990]
2. Pumping music. A fast-release compressor lets the music jump up in every 200 ms breath and slam down. It sounds like breathing on the music bus. Rule 5. [SOURCED: https://www.soundonsound.com/techniques/duck-tales]
3. Quiet upload on TikTok. A -20 LUFS export plays 6 dB quieter than competitors because TikTok does not lift it. Rule 1. [SOURCED: https://github.com/shortformkit/short-form-video-delivery-2026]
4. Over-loud master. A -9 LUFS export gets turned down 5 dB on YouTube and Instagram and loses punch from the limiting while gaining nothing. Rules 1 and 2. [SOURCED: https://productionadvice.co.uk/stats-for-nerds/]
5. Music fade-out ending. The video ends on a 3 s volume fade in the middle of a phrase, so the story lands and the music shrugs. Rule 10. [SOURCED: https://www.premiumbeat.com/blog/cap-your-music-tracks-for-a-smooth-ending/]
6. Silent first beat. The music track starts on its own soft pad intro, so the first 2 s sound empty and the hook has no energy. Rule 3. [REASONING]
7. Mid-bar music splice. A loop extended by cutting at an arbitrary frame makes the beat skip, which every listener hears even if they cannot name it. Rule 9. [SOURCED: https://www.premiumbeat.com/blog/timing-music-for-video-editing/]
8. Whoosh on everything. Every icon, card and character slides in with its own whoosh. The SFX becomes Mickey-Mousing and the real reveal has nothing left to stand out. Rule 13. [SOURCED: https://flypaper.soundfly.com/write/film-music-mickey-mouse-operation/]
9. Late hit. The impact sound lands 4 frames after the number appears. Synchresis breaks and the hit reads as an error. Rule 14. [SOURCED: https://filmsound.org/chion/sync.htm]
10. Pitched SFX in the wrong key. A "ding" a semitone off the music key sounds wrong to everyone. Rule 16. [SOURCED: https://www.schoolofmotion.com/blog/sono-sanctus-podcast-podcast]
11. TTS monotone. No pauses, many capitalized words, the payoff read at the same speed as the setup. Rules 18 and 19. [SOURCED: https://ai.google.dev/gemini-api/docs/speech-generation]
12. Caption flicker. One word per chunk at 150 ms each, gaps of 4 frames between chunks. Unreadable with sound off, nauseating with sound on. Rules 24 and 25. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines]
13. Captions under the UI. Captions placed at y 1500 sit under the TikTok caption and username block and the Reels CTA. Rule 28. [SOURCED: https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads]
14. Triple redundancy slideshow. The voice reads a sentence, the caption shows it, and a big text card shows the same sentence. The picture adds nothing the words did not. Rule 31. [SOURCED: https://sites.lifesci.ucla.edu/psych-bjorklab/wp-content/uploads/sites/13/2016/07/YueBjorkBjork2013_redundancy.pdf]
15. Split name. "Texas Attorney" on one chunk and "General Paxton" on the next, or "$40" / "million". Rule 26. [SOURCED: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide]
16. Unrelated character with a sound. A character slides in with a whoosh while the voice is talking about something else. Picture, sound and words point three ways, so synchresis welds the sound to an image that means nothing. Director question "does the picture show something the words do not, and is it the same story?" catches it. [REASONING from https://dalena.github.io/art5001/supplements/MICHEL_CHION_PROJECTIONS_OF_SOUND_ON_IMAGE.pdf]

---

## Gaps and confidence notes

- No official top or side safe-zone numbers exist in text from TikTok, Meta or YouTube. Only Meta's bottom 35% is official. The rest is measured from template files by a third party. Measure the platforms' own overlay PNGs once and hard-code the result. Confidence moderate.
- No published Epic Mountain method interview was found. Kurzgesagt's process page is the only primary source used. Confidence high on process order, unknown on their specific SFX rules.
- Ducking attack/release values are practitioner practice (Sound On Sound). No controlled study tested them.
- Caption view-time statistics are mostly vendor or platform published, several years old, and mostly surveys. Direction is consistent (captions help), sizes are uncertain. Confidence moderate for direction, low for exact percentages.
- The 160 to 185 wpm target, the 0.5 s chunk floor, the +/-1 frame sync tolerance and the pixel sizes are my derivations from the cited data, labeled [REASONING] above.
