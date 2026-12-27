# Selection, run 2026-12-26 (No.145)

LEAD is bsee-sems-ot-cyber-rule. Interior's proposed offshore safety rule, published in the Federal
Register on December 22nd (FR Doc. 2026-26076, BSEE and the Marine Minerals Administration, docket
MMA-2026-0174, regulations.gov BSEE-2026-0331). It would require offshore operators to assess their
operational technology cybersecurity risk (C12), bring OT hardware and software into the mechanical
integrity program (C13) and develop and exercise response procedures for potential cyberattacks
(C14). Numbers: 64 active operators assumed in the analysis (C15), an estimated $8,263,110 total
undiscounted cost (C16), $826,311 annualized (C17), about $10,845 per company per year (C18), 4,271
paperwork hours (C19), and Interior's own line that only 27% of active drilling rigs had a SEMS
audit in the past three years and 50% had never been audited (C20, no year may be given). Comments
are due February 22nd, 2027 (C11), a date still ahead. Claims C09 to C23, one primary source.

THE COMPUTING LINE, AND WHERE IT STOPS. This is cybersecurity for the industrial control systems
that monitor and run platform equipment. It is not AI, and no slide or caption may call it AI or
machine learning. The honest thesis is software that runs physical equipment offshore coming under
a formal federal risk assessment, with Interior's own audit numbers as the reason.

THE ALASKA TIE IS THIN AND IS STATED AS IT IS. The Arctic OCS appears in one place, a separate audit
provision for exploratory drilling on the Arctic OCS (C22), and Alaska appears only in the record of
consultation with ANCSA corporations (C23, outcome not characterized). The rule does not name the
Beaufort or Chukchi seas (killed), does not say how many of the 64 operators work off Alaska (C15
note), and names no Alaska project. The deck says exactly that, on a slide, and never implies an
Alaska platform is affected now. C21 (15% audit coverage) takes the softened wording: "the rule
describes a 15% audit coverage requirement". Costs are Interior's estimates ("estimated", "about"),
with no period or dollar-year basis.

RUNNER-UP is uaf-nsf-titan3d-award (NSF award 2628482, $459,185 to UAF, dated December 21st, January
15th, 2027 to December 31st, 2029, TITAN-3D with EISCAT-3D, open dataset). Claims C01 to C08. It is
NOT an AI project and must never be called one (C08: the abstract never mentions machine learning
or AI).

## Ranking (scripts/beat_weight.py rank, scorecard read at run time, EXPLORE day)

1. petersburg-moratorium-adopted 9.0 (government_policy, local stakes power + local_fight +1.50), REJECT as lead, 12 days old
2. fnsb-ordinance-2026-42-hearing 8.0 (government_policy, local stakes +1.50), REJECT as lead, 9 days old
3. aoos-heatwave-tracker-dec18 7.187 (maritime_arctic, fish_and_resources +1.50), REJECT as lead, 8 days old
4. uaf-nsf-titan3d-award 7.0 (science_climate, schools +1.50), LEAD-OK
5. uaa-sleeper-shark-model 7.0 (other, fish_and_resources +1.50), REJECT as lead, 12 days old
6. bsee-sems-ot-cyber-rule 6.859 (government_policy follows lift 0.89 over 52 posts, -0.14; has a number and a date ahead, can_lead true), LEAD-OK
7. aoos-ocean-tech-day 6.0, REJECT as lead, 10 days old
8. ndaa-senate-cloture-fails 5.859, REJECT as lead, 6 days old

Full output in out/2026-12-26/beat_rank.txt. Only the two LEAD-OK finalists compete. The stale
Petersburg and Fairbanks records are not reframed as fresh leads: their primary events are 12 and 9
days old, and a later news write-up (CoastAlaska December 21st) is a report, not a new dated action.

## Why the top printed LEAD-OK candidate does not lead

The NSF award prints 0.14 points above the offshore rule, and all of its margin is the schools
stake (+1.50); on editorial strength alone it trails 5.5 to 7.0. Four things the script can't see
rule it out tonight.
1. It carries no AI, data science or computing stake. C08 is explicit that the abstract never
   mentions machine learning or AI, and the brand is Alaska and AI. Yesterday's run (No.144) passed
   it over for exactly this reason, and nothing about it has changed.
2. dedupe_check.py exits 1 on it, LIKELY DUPLICATE against No.82 (October 9th, NSF EPSCoR award to
   UAA and UAF), read in full: a different award and subject, but the same "NSF money to UAF" shape
   inside 90 days (out/2026-12-26/dedupe_runnerup.txt).
3. Variety. No.144 was a UAF-linked sensing network near Fairbanks. A second UAF sensor network
   deck in a row is the same story shape two nights running.
4. The offshore rule has the one real computing stake in the lead window (software that runs
   physical equipment), concrete agency numbers, and an open comment window to February 22nd, 2027.

## Gates

- Freshness. freshness_gate.py candidates --pool PASS (2 LEAD-OK); --write out/2026-12-26/freshness.json PASS, lead primary event 4 days old.
- Seven day story rule. story_guard.py CLEAR on every platform for all eight finalists (out/2026-12-26/story_guard.json). No override needed.
- Dedupe. dedupe_check.py for the lead exit 0, soft overlaps only (out/2026-12-26/dedupe_lead.txt). Read by eye: No.142 (December 22nd, NMFS drone rule for ringed seal surveys) shares only the word "rule"; No.144, No.128, No.87, No.96, No.71 share only "Interior" as a word (the Interior region, not the Department); No.131, No.66, No.91 share only "technology". No offshore, SEMS or OT cybersecurity deck in 120 days. Not an UPDATE.
- Tracker coverage. Not a tracker lead (no agency record, state notice, payment or bill), so no coverage key and no covers list.
- Agency finds. Not an Alaska agency AI record; ledger/agency_stories.json not touched.
- Claims gate. claims_check.py PASS, 60 of 60 usable, 52 primary.

## Notes for the director's room

- Secondaries. None ride along. The NDAA, Petersburg and Fairbanks items are different stories and
  stay velocity candidates.
- Thin record. Fifteen claims from one primary document. Nine slides can hold it only if the art
  carries the audit numbers and the OT idea; plan a tighter 7 slides if nine would pad
  (DEGRADATION LADDER b) and say so in the email.
- Number first candidates: "64 offshore operators", "27% of rigs audited in three years", "50% never
  audited", "$8,263,110 estimated", "February 22nd, 2027". The explore lever (view_choices.json) is
  a share-of-a-whole hook (27% or 50%), attributed to Interior.
- A required honesty slide: where Alaska is in this rule (one Arctic OCS audit clause, ANCSA
  consultation) and where it is not (no named sea, no count of Alaska operators).
- Visual. An offshore platform and its control layer (sensors, valves, a control room) as the
  hero, an audit share as a geometric whole, the comment window as a calendar edge. Any map of
  the Arctic OCS is code from assets/geo/ak-gazetteer.json and geo_check.py, labeled only as the
  "Arctic OCS" the rule names, never with Beaufort or Chukchi wells. No hooded hacker, no glowing
  padlock, no AI brain.
- Dates are "December 22nd" and "February 22nd, 2027" (a different calendar year keeps its year).

## Velocity candidates (for Phase 4.6; the deck lead above is told and never a velocity story)

1. petersburg-moratorium-adopted (C24 to C38): Petersburg's data center permit freeze names AI
   computing and runs to September 30th, 2027 (C29, C30). The 5-2 tally and the SEAPA refusal are
   single-outlet (KFSK, CoastAlaska) and must be attributed; SEAPA's vote date is not verified.
2. fnsb-ordinance-2026-42-hearing (C40 to C43): Fairbanks' large data center moratorium goes to a
   public hearing January 14th, 2027 after a January 7th Committee of the Whole referral.
3. ndaa-senate-cloture-fails (C44 to C49): the Senate rejected cloture 56 to 42 on December 20th,
   Murkowski and Sullivan yea. The $15 million Arctic autonomous sensing and $10 million Golden Dome
   autonomy lines are from Sullivan's June 23rd release about the committee bill and must be dated
   as such; the bill's failure this year is not stated by Sullivan's December 22nd release.
Set aside: the UAF NSF award (not AI, never called AI), the AOOS heatwave tracker (data products,
not AI), AOOS Ocean Technology Day and the UAA sleeper shark model (thin AI link). Three verbatim
quotes carry normalized characters (C05, C24, C52): quote them as the claims file has them and
never "correct" them back.

## Phase 5 synthesis (showrunner judgment of the three treatments)

WINNER: treatment 2, data-journalist, THE ANNUNCIATOR LEDGER. The story's own subject, a piece of
operational technology, carries the data: a 10x10 alarm annunciator in which each lens window is 1%
of active drilling rigs, 27 lit gold, then 50 lit oxide. It is the sharpest thesis (an assessment is
only as real as the audit that checks it, and Interior's own rule prints the audit record), the
most swipeable concept (one machine changing state is a reason to swipe), the only one whose data
frame is a true small-multiples card (the Phase 1 craft note, density 4), and the most feasible
(an orthographic PBR panel is one scene module reused, never five hand-modeled assemblies).

Grafted organs.
- From treatment 1 (systems-illustrator): the real control-chain hardware on 03. Treatment 2's 03
  was one lens window in macro, a thin object for the masterful depth frame; the rule's subject is
  OT hardware and software, so 03 becomes a safety controller chassis (keyswitch CPU, I/O cards,
  terminal blocks, ferrules, slotted duct) in lit PBR macro with a thin-lens focus pull, and the
  door's pilot-light strip as the blurred repoussoir ties it to the annunciator motif. Also from 1,
  the PROPOSED tag motif (the rule is not final, so every frame says "would"), and Unbounded +
  Manrope as the type pairing, which answers treatment 2's own worry that Archivo two decks after
  No.143 reads as a repeat (Unbounded last ran on No.116).
- From treatment 3 (cinematographer): the close question about the rule's weak point, adapted to
  "If half the rigs were never audited, who checks the cyber assessment?", and the explicit "not
  AI" line on the frame that defines OT (kept on 03, honest and in the body).
- From the treatments' self-critiques. Treatment 2 feared the same object on five frames: the panel
  now carries 01, 02, 06 (as an 8x8 operator panel) and 07 (as halftone) only, 03 is a different
  machine, 05 a different instrument, 04 four small panels, and the mark-making is PBR, PBR macro,
  gradient-solid small multiples, raymarched SDF, engraving and halftone. Treatment 1 feared the
  modeling budget: one scene module (akannunciator.js) serves four frames, so the budget goes to
  the chassis. Treatment 3 feared invented-looking numbers: no CAMERA readouts anywhere, and the
  23 windows between the two shares stay unlit and unlabeled.

Cut. Treatment 3's Gulf-type jack-up rig (a fleet rig the rule doesn't tie to Alaska, and a rig on
the cover would read as a place). Treatment 1's exploded five-part stack (modeling risk, and an SSV
drawing implies the rule names valves, which it does not). C17 ($826,311 annualized) is held back
entirely, and 64 (C15) never shares a frame with a dollar figure, so no slide invites dividing
cost by operators (C16 note). The ARCTIC OCS module on 06 is a separate single-window module beside
the 64-window panel, never a tile pulled out of it, because a tile from the 64 would assert that
one operator works off Alaska, which the rule does not say.

Honesty locks for the build. Never called AI or machine learning (03 says "not AI" in the body).
No year on 27% or 50% (C20). C21 only in its softened wording. Alaska by reach, not by name, on 06
in the rule's words, with "no count of Alaska operators among the 64". The 06 coast strip is code
from assets/geo/ak-northslope-dem.json with ZERO map labels: "Arctic OCS" is not in
ak-gazetteer.json, so the words live only in the copy column and on the module, never on the map
(window.__akMap declares labels []); no Beaufort or Chukchi, no wells, no lease blocks.
7 slides, thin record (15 claims, one primary document), DEGRADATION LADDER b disclosed in the email.
