# Brief: fact-checker, PHASE 3 (claims), run 2026-12-24 (carousel No.142)

You are the run's one `fact-checker` (`.claude/agents/fact-checker.md` is your contract). Repo:
/home/user/alaskaaicarousels. Today is December 24th, 2026 (America/Anchorage).

## Windows (THE FIVE DAY RULE)

- Lead eligible: primary event on or after 2026-12-19.
- Any other story: primary event on or after 2026-12-10, or a new development on or after 2026-12-19.
- Date every event at its PRIMARY source (the rule, the vote, the publication), never an
  aggregator's or repost date. Anything older is BACKGROUND and must be labeled so in `notes`.

## Input (read these files, nothing else is your input)

- Merged findings: `out/2026-12-24/merged_findings.json` (all six scouts' stories verbatim, each
  tagged `beat`). The per-beat originals are `out/2026-12-24/scouts/<beat>.json` if you need a
  scout's `sources`, `dead_ends` or `the_numbers` in full.
- Fetch scope: `prompts/run/source_fetch_scope.md`. Check only this edition's findings. Group
  claims by exact URL and fetch each distinct URL once; record real counts in
  `source_fetch_summary`.
- Output schema: section "OUTPUT SCHEMA" of `.claude/agents/fact-checker.md` (pinned field names
  `claim`, `value`, `verbatim`, `source_url`, `source_outlet`, `source_is_primary`,
  `date_of_source`). The record is published, so every claim needs a source URL and an outlet.

## Priority (the showrunner's working shortlist, in order)

1. FIELD, likely lead: NMFS final rule, FR Doc. 2026-26056, Federal Register December 22nd,
   2026, Hilcorp Alaska Beaufort Sea ice roads and trails, ringed seal take, UAS-assisted (drone)
   seal surveys, 50 CFR 217.155. Verify EVERY number (years of the rule, effective dates, take
   numbers, survey cadence, distances, road miles, any comment counts) against the govinfo text:
   https://www.govinfo.gov/content/pkg/FR-2026-12-22/html/2026-26056.htm (the HTML route reads as
   text; the federalregister.gov document page or its API JSON is the second route). Pull enough
   atomic claims (aim 8 to 12) to carry a 9 slide deck, including what the drones do, who flies
   them, and what happens when a lair or seal is found. Note any Alaska Native subsistence or
   co-management language verbatim.
2. Petersburg Ordinance 2026-24A (UPDATE of No.123): final reading and adoption December 14th,
   2026, KFSK's reported 5-2 vote, the end date (scouts say September 30th, 2027), the 2 MW project.
   The minutes may not be published; if the tally is only in KFSK/CoastAlaska reporting, mark
   `source_is_primary: false` and attribute it ("KFSK reported"). Use the borough's CivicClerk
   agenda/ordinance text for what the ordinance does. SEAPA's December 2nd board action is outside
   the 14 day window: verify it as BACKGROUND only and label it so.
3. ProPublica / ADN GCI school internet investigation, part one December 15th and part two
   December 21st (the "$80,000 per student" figure, the roughly 65 percent subsidy rise from the
   2024 law). Verify each number on the ProPublica pages. Check whether any primary record the
   articles cite (the law, E-Rate or state data) is reachable, and say so in `notes` either way.

## Also verify (the velocity lane may use them)

Every other in-window story in the merged file, at least 3 atomic claims each where the source
supports it: AOOS Ocean Technology Day (event date: the page may not give it; date it honestly),
AOOS 2026 Backyard Buoys recap (December 10th; the buoy count and the 14.5 foot Wainwright wave),
UAF Alaska Science Forum drone LiDAR Chena 1898 corridor (December 17th or 18th: settle which).
The BACKGROUND items (Saildrone Arctic Circle crossing, the machine-learning earthquake picker,
the Marine Heatwave Tracker, the governor's data center pledge, Fairbanks schools AI policy) are
verified only if cheap and are labeled background; they can't lead and don't count as fresh.

## Rules

- No em or en dashes, straight quotes, no colons in `claim` sentences. Dates in `claim` read
  "December 22nd" (ordinal, month first, no year when it is 2026); ISO only in `date_of_source`.
- Never write "gap", "matters" or "pattern(s)"; write "can't", never "cannot".
- A quote by a named person must be verbatim on a fetched page. A claim the page does not support
  dies (put it in `killed` with why). Flag projections with `needs_softening`.
- A PDF source: you have no shell, so prefer an HTML or text route (govinfo HTML, CivicClerk
  `plainText=true`); if only a PDF exists, say so in `notes` and kill what you can't read.
- `stories_surviving` lists every story with 3 or more verified claims, and in `notes` of the
  first claim of each story put its freshness: `LEAD-ELIGIBLE`, `IN-WINDOW` or `BACKGROUND`, with
  the primary event date.

## Output

Write the claims JSON with the Write tool to `out/2026-12-24/claims.json` (exactly the pinned
schema, `run_date` "2026-12-24", `story` naming the likely lead) and reply with one short line
naming the file, the count of verified claims and the surviving stories. Write nothing else,
anywhere else. You are a leaf worker: never spawn agents.
