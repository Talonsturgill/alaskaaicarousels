# Automation retro, run No.135 (Alaska date December 7th)

## Trend check (window 10)
Artwork craft is still the top repeat offender: weakest 7 of 10, mean 7.21. Today's weekly pass worked it through the holdInk spill warning only, because the art causes still don't share a helper (the 2026-12-04 pass measured c and d over 310 frames and found no separating pixel signal). This run adds one shared lesson that is worth a helper: a painted scene dropped into a GPU deck reads as clip art (slide 04 scored lowest twice). Deferred to the next pass with a precondition: two more runs where the lowest frame is a Canvas 2D scene next to GPU frames. Then a shared painted-scene kit (modelled focal, bloom, wobbling reflections) is worth building.

## Deviations, phase by phase
- **Wake.** run_guard read UTC December 8th. The run used Anchorage December 7th.
- **Research.** The scouts returned `candidates`, not `stories`, so freshness_gate read every scout as empty. I copied the key by hand. Fixed this week in freshness_gate (upgrade c828ebf72).
- **Queued Cook Inlet extra.** story_guard refused it as a REPEAT, because the helper schedules into December 8th windows. Reported, not overridden. It is queued in MACHINE_QUEUE.
- **Gas watch.** Upstream CINGSA prints "0]" in the injection capacity cell, so the collector exits 5. Incident files are written, and the gate is WARN.
- **Agency watch.** The workflow failed on a push race. A rerun replayed the old SHA. A fresh workflow_dispatch succeeded.
- **Art build.**
  - holdInk turned the plywood salmon and olive on 01 to 03. Fixed this week with a spill warning.
  - akengrave drew wireframe rings on the envelope twice, so 05 was repainted as gouache.
  - The calendar was off by one column, a critic hard fail. Fixed with FIRST_DOW 2.
- **Score.**
  - Round 1 scored 6.9 (capped), with art 6.
  - Round 2 and the craft cycle rebuilt 04 and 07 and fixed 01, 03, 05 and 06. Art reached 7 and the total 8.35.
  - The art craft floor (8.5) is not met. The one owed cycle ran.
- **Voice.**
  - Gemini TTS returned HTTP 402 Payment Required ("prepayment credits are depleted") on all three models, at two times hours apart.
  - No voiced Reel. The deck posts photos with fallback no_voice, and YouTube skips it.
  - The velocity lane runs on its still-art failure protocol.
  - Owner action: top up the Gemini prepaid credits.
- **Effort.** The upgrade engineer found every run since November 13th at effort medium. Owner action: set `CLAUDE_CODE_EFFORT_LEVEL=high` on the routine environment, and confirm the publish-guard hook still loads.

## Queued (knowledge/MACHINE_QUEUE.md)
- The velocity queue's same-day extra against story_guard.
- A painted-scene helper, if the precondition above is met.
