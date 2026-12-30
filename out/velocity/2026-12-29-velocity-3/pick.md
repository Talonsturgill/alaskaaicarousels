# 2026-12-29-velocity-3 pick (P4.6 runner 3, 2026-12-30 UTC)

**Story.** A single-author preprint posted to Zenodo on December 29th (Robert Kadlec, Masaryk University; not
peer reviewed; written with AI assistance) froze six earthquake forecasting models, two of them neural networks,
on 1990 to 2018 California quakes and tested them with no retraining on 7,181 Alaska forecast points from 2019 to
2026 (does a magnitude 4 or larger follow within 7 days and 25 km). On California's own later data all six lost
to the standard ETAS baseline. On Alaska all six edged it by a sliver (ROC 0.7634 for the baseline, 0.7689 for
Core8), the neural nets gained least, and they fell below the baseline only on deep triggers (40 km or more).
The author reads the gain as false-alarm suppression, not anticipating quakes.

**Correction to the run brief.** "The neural nets scored below the baseline" is true ONLY for the 2,402 deep
trigger windows. Overall on Alaska they were slightly positive (+0.00907, +0.00901; manuscript Table 2). The
record's two sentences describe different slices; the manuscript resolves it (claims.json
source_fetch_summary.wording_conflict_resolved). The numbers CAN be made clear and true: lead with 7,181 and
"no retraining", show "a sliver" (0.7634 to 0.7689), keep nats off screen.

**Stakes.** land (weakest stake of the night: research only, no Alaska agency uses it; say so).
**Who.** Alaskans, whose 109,135 catalogued quakes since 2014 fed this test, learn a California-trained forecast
model gained only a sliver on Alaska data.

**Why it wins.** Fresh (0 days), Alaska data at the center of the test, and an honest corrective to AI quake
hype with a clean turn (lost at home, edged Alaska, and only by turning the alarm down).

**Primary source.** https://zenodo.org/records/25757428 (record and the 15-page manuscript PDF, both read). Date
2026-12-29.

**Gates.** velocity.py check CLEAR; dedupe_check CLEAR (no overlap); story_guard CLEAR on all 10 platforms;
freshness PASS (0 days); voice_mode false; claims_check PASS 22/22.

**Format.** Voiced illustrated film: Alaska quake cloud (box 51 to 66 N, 170 to 130 W, no named fault or town),
a California-to-Alaska hand-off, a scoreboard that barely moves. Places only from the gazetteer.
