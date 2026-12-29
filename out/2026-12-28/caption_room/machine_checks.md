# Caption room machine checks (Phase 6 step 3, before the critic), 2026-12-28

Candidate A = caption_room/director-1.md (DEFINITION SUBVERSION / INVERTED PYRAMID / FORK). Text extracted to candidate-A.txt, deck summary candidate-A.summary, Instagram instagram-A.txt.
Candidate B = caption_room/director-2.md (MAP MOVE / COUNTDOWN / STAKE). Same file names with -B.

- caption_check.py --ledger ledger/captions.json --deck-summary: A PASS (879 chars, hook 83, 7 commas, 0.84 per 100 chars against 1.05), B PASS (876 chars, hook 107, 7 commas, 0.84). Reports caption_report-A.json, caption_report-B.json (0 fails, 0 warns each). Deck summary appears verbatim in each caption.
- caption_gate.review rewrite=False (linkedin, facebook, threads, tiktok on the caption; instagram on the Instagram caption): 0 blocks both. Only fix: LinkedIn joins the opening lines into one first paragraph (both).
- Instagram words before hashtags: A 42, B 51 (cap 55). A opens "69 kV lines", B "170 miles".
- Burns: neither opening (not in the last 6), structure (not in the last 3) nor close (last close PREDICTION, 2026-12-27) is forbidden (caption_burns.txt). First 4 words clash with none of the last 12. FORK last shipped 2026-12-24, STAKE 2026-12-23, MAP MOVE 2026-12-17.
- Hashtags: both use No.54's set (#AlaskaEnergy #Railbelt #BulkPowerSystem, runs/2026-09-09/copy.json). brand.yaml sets only hashtags_exactly 3 and lists no canonical set.
- Machine cannot judge:
  - C109 says the Intertie runs at "about twice" the 69 kV floor; both write "twice" (138 is exactly 2 x 69).
  - A writes "The draft covers only transactions initiated after August 26th" (C93; "only" leans on C94).
  - B states C94 without DOE's attribution ("Gear acquired or installed earlier faces no requirements"; C94 is "DOE says ...").
  - B says "The draft published December 29th" (C86 says filed December 28th, scheduled for the December 29th Federal Register).
  - A's FORK close (define SI in the rule text or leave "materially governs" case by case) sits close to slide 09's on-slide ask "Should DOE define SI before the rule is final?". B's STAKE close is a hypothetical Railbelt case on "materially govern", asserting no fact.
  - B's deck summary ("Each slide sits on one line drawn from Willow to Healy") matches the storyboard's chained line (01 WILLOW to 09 HEALY, ends only, no route drawn).

## Candidate C (rerun, caption_room/director-3.md: THE ABSURD DETAIL / ZOOM / NEW: THE TEST CASE), runner 13
- Extracted to candidate-C.txt, candidate-C.summary, instagram-C.txt. Two showrunner fixes under the same laws, both for truth and the director's own stated intent: "Pull back and that definition names Alaska outright" became "Pull back and the draft's bulk-power definition names Alaska outright" ("that definition" read back to the hook's undefined SI); "170-mile Intertie from Willow to Healy" lost "from Willow to Healy" (the director's notes say the caption avoids it, and it echoes B's failed A-to-B hook).
- caption_check --ledger --deck-summary: PASS 857 chars, hook 89, 6 commas (0.74 per 100 against 1.05), 0 fails 0 warns (caption_report-C.json). caption_gate rewrite=False: 0 blocks on linkedin, facebook, threads, tiktok and instagram (LinkedIn only joins the opening lines). IG 44 words.
- Claims: hook C88, C96; Intertie C108, C109 ("twice" cleared by the critic); definition C90; order C91, C92; SI C95 and C97 with "DOE says in the proposal", "may qualify", "merely"; IG adds C100 ("60 days after publication", no date). Every sentence checked against claims.json. Winner written to out/2026-12-28/caption.txt (PASS).
