# Brief: fact-checker, deck Reel room, new on-screen strings, edition 2026-12-24 (lane deck)

You are the room's `fact-checker` (`.claude/agents/fact-checker.md`, section "In the director's room").
Checkout `/home/user/alaskaaicarousels`. No shell and no web fetch. The spoken lines are signed and do not
change. The director's debate rewrote the on-screen text, and nothing renders until you sign it.

## Read, by path
1. Source sheet: `/home/user/alaskaaicarousels/out/2026-12-24/claims.json`, claims C24 to C29 (`claim`
   and `verbatim`). C24: FERC notice opening scoping for Cook Inlet LNG, LLC's planned import project,
   docket PF26-11-000, dated December 16th. C25: scoping comments due January 15th, 2027, 5 p.m. Eastern.
2. The debate: `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/debate.json`, the
   `work_order` list (every string below comes from it; items 4, 9 and 29 of `merged` give context).

## Answer yes or no on each string, against the claim named
Two are the ones the director could not sign himself:
- A. Stamp `OPEN FOR COMMENTS` on the word "scoping" (s2-a), against C24 and C25.
- B. Notice top row `FEDERAL ENERGY / REGULATORY COMMISSION` lighting on "FERC" (s2-a): is it the right
  expansion of the FERC named in C24?

Then every other new or changed on-screen string:
- C. s1-a tally `UP TO` / `30` / `ANCHORS` (numeral ticks 26, 27, 28, 29 as anchors land in a drawing
  labelled schematic), C27.
- D. s1-a locator card `COOK INLET` with a dot at the West Foreland, C26.
- E. s1-c `ABOUT` / `250` / `ACRES` and `LAYOUT SCHEMATIC`, C27.
- F. s2-b rows `COOK INLET LNG, LLC` and `PLANNED IMPORT PROJECT`, caption `COOK INLET LNG, LLC`; s2-a
  caption `FERC OPENS SCOPING`, C24.
- G. s3-a caption `THE OSPREY PLATFORM`, tag `BUILT` beside the platform steel, tag `PLANNED` beside the
  dashed hull, C26.
- H. s3-b `WEST FORELAND`, `ABOUT` / `2 MI` beside a true 2 mile ring round the West Foreland, caption
  `ABOUT 2 MILES OFFSHORE`, C26.
- I. s4-a `BUILT` on the existing lines, `3 SUBSEA / ABOUT 2 MI`, caption `6 PIPELINES TO BE REUSED`;
  s4-b `3 ONSHORE / ABOUT 1.7 MI`, caption `3 ASHORE`, C29.
- J. s5-a `7.7 MI` / `NEW`, burned caption `Still, 7.7 miles`; s5-b caliper reading `12` `IN`, stamp
  `PLANNED` on the pipe joint, caption `12 INCH, ONSHORE`, C28.
- K. s6-a `PLANNED` tag on the anchors, `COMMENTS CLOSE`, `JANUARY` / `15TH` / `5 P.M. EASTERN`, C25.
- L. Plan strings: proposition "FERC is scoping a Cook Inlet LNG import plan whose platform and six
  pipelines exist already, but whose up to thirty anchors and new pipe are still only planned." and
  hook_question "How much seafloor would up to thirty anchors take?", C24 to C29.

## Reply
Write no file. Reply as text, one line per letter: `A yes` or `A no: <why, and the corrected string>`.
A no needs the exact replacement the source supports. Last line: `signed: N yes, M no`.
