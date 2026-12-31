# Brief: caption director 2 of 2, run 2026-12-30 (No.149), Alaska.Ai deck

Return ONE complete caption candidate as JSON text in your final message (the main session saves it verbatim to
out/2026-12-30/caption_candidates/director-2.json): {"caption": "...", "opening_move": "...", "structure": "...",
"closing_move": "...", "hook_type": "...", "deck_summary_line": "<one sentence that appears verbatim in the
caption, not the hook and not the closing question>", "instagram_caption": "<at most 55 words, number first,
ending with the same 3 hashtags>", "claim_ids": {"<phrase>": "S01-Cxx"}, "notes": "..."}.

Read: knowledge/CAPTION_CRAFT.md, config/brand.yaml (voice), out/2026-12-30/claims.json (story S01 only,
S01-C01 to S01-C17), out/2026-12-30/storyboard.md (deck header and the nine COPY blocks), out/2026-12-30/selection.md
(LIMIT 1 and LIMIT 2 bind every word), and the burn list out/2026-12-30/briefs/_caption_burns.txt (pasted output
of `caption_check.py --burns`, read it whole).

YOUR ASSIGNMENT: opening move CONTRADICTION (two true things side by side that sit uneasily: a deep learning ear for
endangered belugas went into a lease record, and the decision never uses the words), structure PUNCH THEN PROOF.

Also forbidden beyond the burn list: No.148 (December 29th, not yet in the ledger) opened DEFINITION SUBVERSION,
structure COUNTDOWN, close WHO DECIDES. So no WHO DECIDES and no NEW: THE TEST CASE close. Pick a FORK, STAKE,
PREDICTION or PRICE close, or a genuinely new one named NEW:<name>.

VOICE MODE: `voice_mode.py pick --edition 2026-12-30` says voice false (standard voice on every platform).
NUMBER FIRST (owner, December 6th): the caption's first line carries a hard number from the claims in its first
six words (digits or spelled out: "One comment", "15 publications", "December 30th", "20 calendar days"), never a
question and never who, what, why, how, where or which. A CONTRADICTION open still lands the number inside six words.
No caption calls Alaska AI the best, the only, number one or the most trusted.

Facts and limits: the decision never says AI (the AI label is the paper's own, S01-C10, C11, "listed with"); the
director's response covers all of ADF&G's material together and never singles out the paper (S01-C12, C13);
never say DNR judged, weighed or rejected the paper or "AI"; the sales "stay on the existing findings" with no
supplement, never "go ahead" (S01-C03); "the decision lists 15 publications" (S01-C08, softened); "around January
19th" only in that softened form if at all (S01-C16 computed); never "2028" and never "expires" (S01-C15 is
"valid for ten years", S01-C14 "as supplemented"). The beluga paper was covered once before (No.13, July 21st): it
is background, the decision is the news.

House rules (hard fails): no colons, semicolons, em or en dashes; straight quotes; under 6.2 commas per 100 words;
ordinal dates, month first, no year for this year; "can't" never "cannot"; no first person; never open a sentence
with "And" or "But"; never "gap", "gaps", "matters", "pattern", "patterns"; no links, sources or credits in the
caption; no follow line; exactly 3 niche hashtags as the last line; 300 to 900 characters.
