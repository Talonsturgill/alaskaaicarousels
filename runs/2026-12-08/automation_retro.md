# Automation retro, 2026-12-08 (No.136)

Fixed in this run (what broke here):
- scripts/platform_coverage.py: transport() returns (code, body); the coverage read now unwraps it and raises on a non-200 (it crashed at startup).
- video-kit/src/PlanFilm.tsx: film captions are 64 px cards of at most 20 characters that never appear before their word (playbook T1, T2, T5); the self-test covers the 20 character cards.
- scripts/deck_reel.py: --film mixes now place the track's real ending on the last frame instead of a 2.2 s fade (playbook A9, hard), with the fade kept as the fallback; the credit line reads "Trimmed and mixed for this video".
- assets/js/akdome.js: new EM camera dome and trawler kit for GPU frames.

Queued for the weekly pass (knowledge/MACHINE_QUEUE.md, 2026-12-08 rows): director_room escalate CLI, the kit word clock against voice_timing, notice prop type size and the default 'A I' tab, the four custom film components, voice-level rubric checks before the lock, and the gaswatch same-stamp diagnosis.

Not shipped: the deck Reel. The director's room ran three rounds and a re-voice; the plan-stage judge ended at 44 of 100 with hard fails T4, T5 and D4, and most lost points sit in the locked voice. It does not post, so the Reel platforms carry nothing for this edition until it passes.
