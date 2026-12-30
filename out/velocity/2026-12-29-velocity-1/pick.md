# 2026-12-29-velocity-1 pick (P4.6 runner 3, 2026-12-30 UTC)

Replaces the dropped DOL joint employer pick (files in superseded_dol_joint_employer/, never reused).

**Story.** A HICSS-60 conference paper deposited in UH ScholarSpace on December 27th runs the OPA blackout
model on a 1,102-bus grid based on the Alaska Railbelt: every candidate site for new generation lowers
blackout risk, but the benefit varies nearly threefold with location, and a seasonally complementary
solar-wind mix does best. Its machine learning half finds whether a failure spreads is close to unpredictable
(five methods near AUROC 0.61 against a 0.71 ceiling); what a failure costs is more learnable (a graph neural
network reaches 0.94, but on a separate meshed 800-bus grid).

**Stakes.** power. **Who.** Alaskans on the Railbelt grid depend on where new solar and wind connect, and this
model of that grid finds the blackout benefit varies nearly threefold by site.

**Why it wins.** The only in-window research item with an Alaska system at its center; the lead number
("nearly threefold") is a plain stake about power reliability; the AI half carries an honest turn (machine
learning can barely tell whether a failure spreads). Beat science (lift above government policy).

**Primary source.** https://scholarspace.manoa.hawaii.edu/server/api/pid/find?id=hdl:10125/114122 (DSpace REST
record; dc.date.accessioned 2026-12-27T17:46:15Z; formal issue 2027-01-05). Source date 2026-12-27, 2 days.

**Read.** Abstract and metadata only. The PDF (0381.pdf) returned a Cloudflare Turnstile page to curl and to
WebFetch. Limits: 0.94 is on an 800-bus meshed grid, never the Railbelt; the abstract doesn't say which grid the
0.61 test used; "based on" the Railbelt, never the real network; preliminary; no author affiliations (none in
the record); no site count and no named best site.

**Gates.** velocity.py check CLEAR (no matches, also with plain "Railbelt"); dedupe_check soft overlap only
(No.134 "siting", jaccard 0.03); story_guard CLEAR on all 10 platforms; freshness PASS (2 days); voice_mode
false; claims_check PASS 13/13.

**Spread.** Distinct from velocity-3 (earthquake preprint) and the deck (NMFS observer fee). Closest told item is
the December 28th deck No.147 (DOE bulk-power draft rule, Alaska Intertie Willow to Healy): different story,
but keep it visibly apart. No DOE, no 69 kV, no Intertie, no Willow-to-Healy line art.

**Format.** Voiced illustrated film (a long chain grid that lights by site, one line tripping into a cascade,
the 0.61 vs 0.71 bar). No still: nothing about the story asks for one.
