# Selection, run 2026-12-25 (No.144)

LEAD is fairbanks-permafrost-seismic. "A Seismic Deployment in Central Alaska to Investigate
Permafrost Habitat Dynamics Using Geometric Phase Sensing", Journal of Vibration and Acoustics,
published online December 20th (Crossref record for DOI 10.1002/jova.70011, the one primary source;
the Wiley landing page returned 403). Claims C01 to C06. About 15 months of continuous ambient
seismic noise from a dense array near Fairbanks, a geometric phase swing of about 0.12 radians
through spring thaw and autumn refreeze, about 0.06 radians of it put down by the authors to
seasonal shifts in where the noise comes from (C04 NEEDS SOFTENING, "the authors attribute"), the
network recording until September 2027, 11 authors with two at UAF's EWHALE Lab.

THE AI LINE, AND WHERE IT STOPS. The December 20th paper and its abstract mention no machine
learning, AI or neural network (killed claim in claims.json). The only machine learning is C07, an
earlier arXiv preprint posted February 10th by an overlapping team, not peer reviewed, in which
supervised machine learning on Alaska seismic noise classified forest cover with 86 percent
accuracy. C07 is BACKGROUND. Every slide and caption keeps the two apart, names C07 as the
group's February preprint, never says the new paper used AI, and never says the 86 percent
applies to permafrost or thaw. The honest thesis is a listening network and the data stream it
produces, with machine learning as what the same group already tried on that kind of noise.

RUNNER-UP is uaf-nsf-aurora-titan3d (NSF award 2628482, $459,185 to UAF on December 21st,
January 15th, 2027 to December 31st, 2029, three TITAN-3D sites, four instrument types, EISCAT-3D,
open dataset). Claims C08 to C15. Single primary source (the NSF award API record).

## Ranking (scripts/beat_weight.py rank, scorecard read at run time, EXPLOIT day)

1. petersburg-moratorium-adopted 9.256 (energy_data_centers +0.76, local stakes +1.50), REJECT as lead, primary event 11 days old
2. alaska-met-toolkit 8.50 (local stakes power +1.50), REJECT as lead, 11 days old
3. uaf-nsf-aurora-titan3d 8.00 (local stakes schools +1.50), LEAD-OK
4. fnsb-ordinance-2026-42-hearing 8.00 (local stakes +1.50), REJECT as lead, 8 days old
5. fairbanks-permafrost-seismic 6.942 (science_climate follows lift 0.56, -0.56), LEAD-OK

Full output in out/2026-12-25/beat_rank.txt. Only the two LEAD-OK finalists compete.

## Why the top printed LEAD-OK candidate does not lead

The aurora award prints 1.06 points above the permafrost paper, and all of that is the schools
stake (federal money to UAF). Three things the script can't see rule it out tonight.
1. It carries no AI, data science or computing stake at all. The brand is Alaska and AI, plan.md
   asks for a real AI, data or computing stake (No.143 retro), and the only honest data angle is
   a promise to release a dataset in 2027 to 2029. The permafrost paper is itself a sensing and
   signal-processing result with a continuous data stream, and its group has a dated machine
   learning result on Alaska seismic noise that the deck can name as background.
2. dedupe_check.py exits 1 on it, LIKELY DUPLICATE against No.82 (October 9th, NSF EPSCoR award to
   UAA and UAF). Read in full, it is a different award and subject (rare earths from coal waste),
   so not a repeat, but it is the same "NSF money to UAF" shape inside 90 days.
3. Would an Alaskan send it to a coworker. A grant notice with a start date three weeks out is
   less tangible than a measured thaw and refreeze signal under Fairbanks with a network still
   recording.
Neither lead has a claim tying it to roads, foundations or money, so selection.md names no
local stake for the permafrost deck, and the copy must not invent one.

## Gates

- Freshness. freshness_gate.py candidates --pool PASS (2 LEAD-OK); --write out/2026-12-25/freshness.json PASS, lead primary event 5 days old (the edge of the window).
- Seven day story rule. story_guard.py CLEAR on every platform for all five finalists (out/2026-12-25/story_guard.json).
- Dedupe. dedupe_check.py for the lead exit 0, no LIKELY DUPLICATE. Strongest match No.134 (December 6th, SOFT, 0 shared entities, a federal data center law), read in full, unrelated. No.108 shares only the words Fairbanks and noise.
- Tracker coverage. Not a tracker lead (no agency record, notice, payment or bill), so no coverage key and no covers list.
- Agency finds. Not an agency record.

## Notes for the director's room

- Secondaries. None ride along. The MET Toolkit (S3, December 14th) is the strongest AI stake of the
  sweep but is a different story, and pairing it would blur the line above. It stays a velocity
  candidate.
- Thin record. Seven claims, one primary source. Plan a tighter deck if nine slides would pad,
  six to seven honestly framed is allowed (Phase 3 fallback, DEGRADATION LADDER b), and say so
  in the email if it ships short.
- Number first candidates are "0.12 radians", "15 months of noise", "September 2027". A radian is
  not a reader's unit, so the art should show it as an angle (about 7 degrees is arithmetic, not a
  claim, so print it only if a fact-checker signs the conversion).
- Visual. A coded map of the array near Fairbanks from assets/geo/ak-gazetteer.json and
  geo_check.py (no invented station positions; the paper's coordinates were not fetched), the
  phase dial swinging through a year, thaw and refreeze as a two-season curve. Nothing that looks
  like a borehole or an AI brain.
- Dates are "December 20th", "February 10th", "September 2027".

## Director's room synthesis (Phase 5 step 2)

Three treatments: 1 systems-illustrator (exploded seismic node on its spike, phase meter, parts
list), 2 field-documentarian (THE FIELD YEAR, one muskeg panorama with the seasons passing left to
right, a true 0.12 rad wedge), 3 editorial-essayist (a protractor on a record strip, a separate AI
line slide). All three hold the same honest position: the December 20th paper's abstract names no
machine learning, C07 is labelled background, and 0.06 is never drawn inside 0.12.

WINNER, treatment 2. Sharpest honesty: it refuses to draw hardware the record never names (1's
node is a stand-in, however well ridered) and it needs no metaphor that could read as a ground
tilt (3's protractor). Most Alaskan at thumb size: black spruce in a 1.7 degree noon sun, BREAKUP
and FREEZE-UP as the season words. The wedge is drawn true, so the radian is seen, not explained.
ORGANS TAKEN. From 3, a frame of its own for the AI line (the contrarian beat an AI page owes its
readers), with "preprint" and "not peer reviewed" on the slide and "Forests, not thaw." as the
guard, plus the close question about who should read a record still running to September 2027 and
the guard tag for the two figures on 04. From 1, the rule that 0.06 gets its own vertex at least
300 px from the 0.12 vertex, and the abstract-only wording ("the paper's abstract names no machine
learning"), because only the abstract was read.
CUT under tonight's rule (any conversion or definition needs the fact-checker's signature): "about
7 degrees", 2's radian definition ("arc equals its radius", "12 percent of the radius"), 3's "no
blast and no drill" gloss and its "angle computed from the waves, not a tilt" line, and every
printed arc length. 2's 7,560 px = 15 months scale is dropped: the panorama shows seasons in order
only, stamped so, and encodes no duration. 2's C06 breather and its 11 sedge stems are dropped; the
people line folds into 03. Seven slides, thin record disclosed: hook, payoff, method and people,
the doubt, the AI line (breather), the field card (keepable), one ask.
