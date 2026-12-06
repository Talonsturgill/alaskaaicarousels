# Reel voice sample

The December 4th, 2026 Chugach deck (`runs/2026-12-04`) with a hand-written `narration.json`,
used to check the Gemini voice, the music under it and the Alaska place names before the
voice went live. Render it in an environment that holds `GEMINI_API_KEY`:

```
python3 scripts/deck_reel.py --no-log --out out/reel_voice_sample.mp4 \
  --voice-only-out out/reel_voice_sample_voice_only.mp4 \
  --copy examples/reel_voice_sample/copy.json --edition reel-voice-sample runs/2026-12-04/slide-0*.webp
```
