# Fact-checker brief, run 2026-12-29 (carousel No.148), Phase 5 DERIVED CLAIMS (two arithmetic lines)

You are the `fact-checker`. This is a two-claim derived top-up. No fetch is needed unless you want to re-read the
notice; the inputs are already signed. Read only:

1. `out/2026-12-29/claims.json`: C03 (fee 1.65 percent of ex-vessel value), C11 to C16 (2027 Alaska-wide groundfish
   standard prices by gear), C70 (groundfish prices are per pound, applied to round weight equivalent), and the
   `killed` list. Do not edit claims.json.
2. `out/2026-12-29/storyboard.md`, SLIDE 08, field 2, the line marked PENDING C76 and C77.

Sign or kill, as derived claims (`source_is_primary` true, `source_url` the notice's GovInfo URL from C03,
`verbatim` the C03 string plus the price row strings they rest on, `notes` showing the arithmetic):
- C76: "At 1.65 percent, the observer fee on a pound of pollock (round weight) at the 2027 Alaska-wide standard prices
  of $0.10 to $0.12 is under a fifth of a cent." Check 0.0165 x 0.10 = 0.00165 and 0.0165 x 0.12 = 0.00198 dollars.
- C77: "At 1.65 percent, the observer fee on a pound of Pacific cod (round weight) at the 2027 Alaska-wide standard
  prices of $0.31 to $0.38 is under two thirds of a cent." Check 0.0165 x 0.31 = 0.005115 and 0.0165 x 0.38 =
  0.00627 dollars.

Rule on the framing too: is "the fee on a pound" honest when the fee is assessed on ex-vessel value computed from
the standard price times round weight (C03, C70)? If the honest wording differs, give it in `claim` and say so in
`notes`. Never extend it to halibut or sablefish (their "per pound" is killed). Never imply the fee pays for AI.
House rules for claim sentences: no em or en dashes, no colons, straight quotes, "can't" not "cannot", never gap,
gaps, matters, pattern or patterns.

Write `{"run_date": "2026-12-29", "topup_for": "nmfs-observer-fee-2027-prices", "claims": [...], "killed": [...]}`
to `out/2026-12-29/claims_topup2.json` with the Write tool if you have it; otherwise return that JSON as your final
message and the main session saves it verbatim to that path. Reply with one line: the file and which of C76 and
C77 signed.
