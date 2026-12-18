# Brief: caption-director 2 of 2, Phase 6 copy chamber, run 2026-12-17, Carousel No.140 (CIPLink)

You are one of two caption directors. Write ONE LinkedIn caption candidate for tonight's deck and
return it as the JSON your agent file defines (plus the `deck_summary` field). You have Read only:
return the JSON in your final message and the main session saves it verbatim to
`out/2026-12-17/copy_room/director-2.json`.

## Read, in this order (paths, all under /home/user/alaskaaicarousels)

1. `knowledge/CAPTION_CRAFT.md` (whole: menus, banned furniture, hook-stands-alone, no first person,
   no sentence opening on "And"/"But", comma budget).
2. `config/brand.yaml` (voice, `banned_words`, `banned_phrases`, hashtags guidance).
3. `out/2026-12-17/storyboard.md`: the "Deck header" and "Claims index" sections, then the nine
   slide COPY blocks (`grep -n "^## SLIDE"`), so the caption describes what the deck really argues.
4. `out/2026-12-17/selection.md` (the pick, the guardrails, the "Directors room synthesis").
5. `out/2026-12-17/claims.json`, the claims C43 to C61 (the deck's claims). Use their wording and
   heed each claim's `notes` (C51 is an intention "subject to funding availability"; C61 is the
   December 15th list's content, never a permanent absence).
6. `ledger/captions.json`, the last 6 entries, to see what the room just shipped.

## YOUR ASSIGNMENT (a starting constraint, not an order; CAPTION_CRAFT "THE HOOK STANDS ALONE")

- OPENING MOVE: **MAP MOVE**. Geography does the arguing: a 35-mile subsea cable across upper Cook
  Inlet with converter stations near Beluga and Soldotna (C59), tides of 3 to 6 knots (C52), a
  Susitna shutdown north of the project and none in the project area (C53). Walk the line, then let
  the money land on it. The first sentence must be a complete claim a stranger gets cold, with a
  hard number in its first six words ("35 miles", or $142.3 million if the line carries it).
- STRUCTURE: **BRAID**. Two threads alternating and meeting in the last lines: the WATER thread
  (the crossing, specified and out to cable makers, answers due December 22nd at 2 p.m., C43, C44,
  C45, C56) and the MONEY thread (about $413 million, $206.5 million federal GRIP award and an
  equal non-federal share, $64.2 million secured, $142.3 million to be found, no CIPLink line on
  the December 15th capital list, C46 to C49, C61).
- CLOSING MOVE: a **PRICE** question built on AEA's own four options (state capital money, USDA
  and DOE loans, more AEA bonds, general obligation bonds, C50): which should carry the $142.3
  million. Freshly phrased, not the slide 09 sentence copied, not a fork (the last run closed on
  FORK).

If MAP MOVE fights the material, say so in `rationale`, propose the move the story rewards, and
still deliver your best version. Your candidate must differ from director 1's shape: director 1
has CONTRADICTION + COUNTDOWN + a PREDICTION close, so do not organize your body around the dated
calendar.

## NUMBER FIRST (owner, December 6th, 2026), verbatim from the phase file

The caption's first line carries a hard number from the claims in its first six words (a dollar
amount, count, percent, date or measurement, digits or spelled out), never a question and never
who, what, why, how, where or which. Any opening move still works if the number lands inside
those six words. `caption_check.py` fails a caption that doesn't, and the upload helper refuses it
on LinkedIn, Facebook and TikTok. No caption calls Alaska AI the best, the only, number one or the
most trusted.

Tonight's view call (selection.md, EXPLOIT day) leads cover and caption on $142.3 million. A
measurement ("35 miles") also counts if your map opens on the water.

## VOICE MODE (scripts/voice_mode.py pick --edition 2026-12-17), verbatim

```
{"edition": "2026-12-17", "voice": true,
 "platforms": ["instagram","facebook","tiktok","youtube","threads","bluesky","telegram","x"],
 "loosest": "x", "never": ["linkedin","pinterest"], "reason": "picked, about 1 in 5"}
```

Your caption is the LinkedIn caption, so it stays in the HOUSE voice (LinkedIn is never voiced).
The voiced platform copy is the copywriter's job later; do not write it.

## Story guardrails (hard, from selection.md and HANDOFF)

- No claim ties CIPLink to data centers or AI (C43 to C61). The caption prints no such link, not
  even as a possibility.
- No "pair" of cables (claims say "HVDC cables" with no count). No landfall town beyond C59's own
  "converter stations near Beluga and Soldotna". No claim says which stretch of water or part of
  the cable is unfunded: never lay the money on the geography ("the last miles nobody has paid
  for" is false). The braid alternates the threads, it never merges them into one image.
- No derived numbers: no "about a third", no percent of the share, no "31 percent", no "three of the
  four options are the state's". Numbers exactly as claimed: $413 million (about), $206.5 million
  federal and $206.5 million non-federal, $64.2 million secured, $142.3 million to be found.
- C51 is AEA's stated intention, phrased as one ("AEA says it won't wait", "aims to").
- C61 is the December 15th list's content ("the December 15th capital list carries no CIPLink
  line"), never "the state won't fund it".

## House law the lint fails (scripts/caption_check.py is the rule)

Hook under 140 chars, 300 to 900 chars total, exactly 3 niche hashtags as the final line. No
colons (clock times excepted), semicolons, em or en dashes, emojis, links, sources or credits. No
first person and no studio posture. "can't", never "cannot". Dates month first and ordinal, year
dropped when it is 2026 ("December 22nd"), kept when it differs ("April 2027"). Comma ceiling 6.2
per 100 words (split the sentence, never splice). Never "gap", "gaps", "matters", "pattern",
"patterns". No sentence opens on "And" or "But". A DECK SUMMARY LINE of one or two plain lines
naming the deck's contents, its own line, not the hook and not the close; return it verbatim in
`deck_summary` too.

## Review budget

Review is AT CAP tonight (run_cost.py review-room, 11.1 percent against the owner's 10). There is
no second director round: the critic picks between the two candidates and applies one fix. Write
the caption to pass on its own, the first time.

## The burn list, verbatim (python scripts/caption_check.py --burns ledger/captions.json)

Your first four words must not match any line in "first 4 words" below. Your closing phrasing must
not be any of the closing moves below.

```
BURN LIST from the caption ledger, 139 entries through 2026-12-16.
Read this BEFORE picking the two assignments (Phase 6 step 1).

FORBIDDEN RIGHT NOW, by the ledger's own divergence windows
  opening_move, differs from the last 6, so not  DEFINITION SUBVERSION (2026-12-16)  /  COLD NUMBER (2026-12-15)  /  THE DEADLINE (2026-12-10)  /  THE SHARE (2026-12-08)  /  THE LINE ITEM (2026-12-07)  /  LETTER FRAME (2026-12-06)
  structure,    differs from the last 3, so not  PUNCH THEN PROOF (2026-12-16)  /  COLD OPEN, WARM CLOSE (2026-12-15)  /  DATE, WHAT CLOSES, THE TWO DOCKETS, THE MONEY, THE SEALED PART (2026-12-10)
  closing_move, differs from the last 1, so not  FORK (tool makers carry liability, or the law stays aimed at users) (2026-12-16)
  first 4 words, differ from the last 12, so not  Since July 1st, Alaska's  /  19,500 acres near Houston  /  December 23rd, 5 p.m.  /  74 percent of the  /  Line 9 of 15  /  Fairbanks North Star Borough  /  Alaska's Medicaid approval RFP  /  To Chugach, "reserved" means  /  In September 2025 Anchorage  /  H.R. 2347 cleared Congress  /  Alaska's education department told  /  Two minutes before the

EVERY CLOSING MOVE EVER SHIPPED, most recently used first
  FORK (tool makers carry  1 use, last 2026-12-16
  NEW: THE SITE QUESTION   1 use, last 2026-12-15
  WHO DECIDES QUESTION     1 use, last 2026-12-10
  PREDICTION QUESTION      1 use, last 2026-12-08
  STAKE (give your crew on 1 use, last 2026-12-07
  FORK (pass the moratoriu 1 use, last 2026-12-06
  STAKE (if your trip were 1 use, last 2026-12-05
  PREDICTION (whether Chug 1 use, last 2026-12-04
  FORK (a public vote like 1 use, last 2026-12-03
  WHO DECIDES (whether the 1 use, last 2026-12-02
  PRICE (which price belon 1 use, last 2026-12-01
  FORK (whether HB 27 stro 1 use, last 2026-11-29
  STAKE (whether about one 1 use, last 2026-11-28
  FORK (should the final t 1 use, last 2026-11-27
  PREDICTION (which reache 1 use, last 2026-11-26
  PRICE (whether the June  1 use, last 2026-11-25
  FORK (when the freeze en 1 use, last 2026-11-24
  WHO DECIDES (whether a s 1 use, last 2026-11-22
  PREDICTION (does the RCA 1 use, last 2026-11-21
  NEW: WHAT THE PAPER BUYS 1 use, last 2026-11-20
  PREDICTION (by December  1 use, last 2026-11-19
  FORK (where the next fed 1 use, last 2026-11-18
  STAKE (a Naknek fisherma 1 use, last 2026-11-17
  PREDICTION (direction-se 1 use, last 2026-11-15
  PRICE (how much of the p 1 use, last 2026-11-14
  WHO DECIDES (who should  1 use, last 2026-11-13
  stake                    4 uses, last 2026-11-12, also 2026-07-25 2026-08-02 2026-10-30
  FORK                     7 uses, last 2026-11-11, also 2026-08-04 2026-08-09 2026-08-13 2026-11-02
  WHEN                     1 use, last 2026-11-10
  prediction               3 uses, last 2026-11-09, also 2026-07-31 2026-10-31
  WHO DECIDES (a board rul 1 use, last 2026-11-08
  SUFFICIENCY TEST (is a v 1 use, last 2026-11-07
  NEW: THE VOTER'S DISCOUN 1 use, last 2026-11-06
  NEW: THE ONE-WAY CLOCK   1 use, last 2026-11-05
  NEW: THE PRICE AS PARITY 1 use, last 2026-11-04
  NEW: THE LAW'S FIRST REQ 1 use, last 2026-11-03
  who-decides              4 uses, last 2026-11-01, also 2026-07-23 2026-07-29 2026-08-03
  PRICE                    5 uses, last 2026-10-29, also 2026-07-24 2026-07-30 2026-10-14 2026-10-16
  NEW: THE SAME RULE TWICE 1 use, last 2026-10-28
  WHO DECIDES (the governo 1 use, last 2026-10-27
  NEW: THE ORDER OF SIGNAT 1 use, last 2026-10-25
  FORK (a state permit tha 1 use, last 2026-10-24
  STAKE (the GVEA bill pay 1 use, last 2026-10-23
  PREDICTION (what AEA's f 1 use, last 2026-10-22
  NEW: THE STATED PURPOSE  1 use, last 2026-10-21
  NEW: WHAT THE BUILDER OW 1 use, last 2026-10-20
  PREDICTION (storage befo 1 use, last 2026-10-19
  NEW: THE TRUST QUESTION  1 use, last 2026-10-17
  NEW: THE DECK'S OWN ASK  2 uses, last 2026-10-15, also 2026-09-27
  NEW: WHO WRITES THE RULE 1 use, last 2026-10-12
  NEW: THE PROPERTY LINE   1 use, last 2026-10-11
  NEW: THE WINNER'S WARRAN 1 use, last 2026-10-10
  NEW: THE HOST GRID       1 use, last 2026-10-09
  NEW: THE EXEMPTION'S TER 1 use, last 2026-10-08
  HOW THE BLANK SURVIVED   2 uses, last 2026-10-07, also 2026-09-12
  PREDICTION (THE NEXT CAS 1 use, last 2026-10-06
  NEW: THE STRONGEST CASE  1 use, last 2026-10-05
  WHO DECIDES, MATCHED TO  1 use, last 2026-10-04
  NEW: DECK ASK ADDRESSED  1 use, last 2026-10-03
  NEW: THE CHANGE BEFORE T 1 use, last 2026-10-02
  NEW: THE PLAIN READING   1 use, last 2026-10-01
  NEW: THE FAIR DUTY       1 use, last 2026-09-30
  NEW: WHOSE ANSWER GETS W 1 use, last 2026-09-29
  NEW: WHAT THE JULY RECOR 1 use, last 2026-09-28
  DISCLOSURE STANDARD (thi 1 use, last 2026-09-26
  NEW: THE WEIGHT OF THE B 1 use, last 2026-09-25
  NEW: THE FIRST UNSET FIR 1 use, last 2026-09-24
  NEW: WHICH CLAUSE SURVIV 1 use, last 2026-09-23
  A QUESTION THE DECK ITSE 1 use, last 2026-09-21
  NEW: THE ADDRESS LINE (w 1 use, last 2026-09-20
  NEW: THE DIRECTION OF CO 1 use, last 2026-09-19
  NEW: NAME THE ENDPOINT   1 use, last 2026-09-18
  NEW: WHAT COUNTS AS BEIN 1 use, last 2026-09-17
  NEW: THE ASK ON THE DAY  1 use, last 2026-09-15
  WHICH GRANT THE REMAINDE 1 use, last 2026-09-14
  NEW: WHAT THE LINE WOULD 1 use, last 2026-09-13
  NEW:PUBLISH IT BEFORE TH 1 use, last 2026-09-11
  NEW: WHAT DOES THE DISSE 1 use, last 2026-09-10
  NEW: WHO FILES BEFORE TH 1 use, last 2026-09-09
  NEW: THE QUERY YOU WOULD 1 use, last 2026-09-07
  COMPOSITION OF THE RECOR 1 use, last 2026-09-06
  NEW: THE START LINE      1 use, last 2026-09-05
  NEW: WHICH DECISION GETS 1 use, last 2026-09-04
  DISCLOSURE STANDARD, WHO 1 use, last 2026-09-03
  NEW: THE DISCONFIRMING R 1 use, last 2026-09-02
  NEW: WHICH COPY IS OPERA 1 use, last 2026-09-01
  NEW: PRECONDITION AUDIT  2 uses, last 2026-08-31, also 2026-08-12
  NEW: THE UNSUPERVISED TA 1 use, last 2026-08-30
  WHO GETS TO ADD A COLUMN 1 use, last 2026-08-29
  NEW:REVISION EXPOSURE    1 use, last 2026-08-28
  NEW:HEADLINE RIGHTS      1 use, last 2026-08-27
  NEW:AFTER THE CLOCK      1 use, last 2026-08-26
  NEW:UNBUILT DEFAULT      1 use, last 2026-08-25
  NEW:WHAT WOULD YOU MEASU 1 use, last 2026-08-21
  NEW:CLASSIFICATION QUEST 1 use, last 2026-08-20
  NEW:INSTRUMENT CHOICE    1 use, last 2026-08-19
  NEW:PROVING CREDIT       1 use, last 2026-08-18
  NEW:DISCLOSURE STANDARD  1 use, last 2026-08-16
  NEW:PATIENCE WINDOW      1 use, last 2026-08-15
  NEW:SUFFICIENCY TEST     2 uses, last 2026-08-14, also 2026-08-05
  NEW:ELIGIBILITY TEST     1 use, last 2026-08-08
  NEW:MEASUREMENT READ     1 use, last 2026-08-07
  NEW:CONDITION WRITE-IN   1 use, last 2026-08-06
  bolted question          14 uses, last 2026-07-22, also 2026-07-18 2026-07-19 2026-07-20 2026-07-21

A close named NEW: has to BE new. Every name above is spent, whether or not it was invented as a NEW: one.

NOTES THAT SAY BURNED, verbatim from the ledger
  2026-12-05  ...BURNED FOR THE NEXT ROOM: a printed formula as the hook; 'The record runs from X through Y to Z' as the deck summary hea...
  2026-12-06  ...BURNED FOR THE NEXT ROOM: the letter frame to a named Assembly; 'make up the slides' as the deck summary close (the scor...
  2026-12-07  ...BURNED FOR THE NEXT ROOM: the line-item rank hook; three internal questions in a row (the scorer called it near formula)...
  2026-12-08  ...BURNED FOR THE NEXT ROOM: the percent-of-count opener; a meta deck-summary line the scorer called filler....
  2026-12-10  ...BURNED FOR THE NEXT ROOM: the date-and-hour opener with an inverted 'closes then' clause the scorer called stilted....
  2026-12-15  ...BURNED FOR THE NEXT ROOM: the scorer called the 'was AIDEA's own ask' agreement soft and the middle paragraph a recital ...
```
