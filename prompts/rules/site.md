# The website: the ask box, search, related stories and the governor tracker

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

## The ask box is the focal point, and it works (owner, December 12th, 2026)

"it should be the focal point. Like, this is the future. Ask being able to query the database is
everything. That should be the main thing that you see when you go to our website" and "I put a
question and it just errors out on pass the human check. It doesn't even work."
The front page's ask box comes first in the hero, right under the headline, ahead of the buttons,
the signup and the stats, with starter questions from the docket's own lists. Nothing new goes
above it. Its client never posts a question without a pass from the human check: it shows
Cloudflare's widget with one plain line when a tap is wanted and waits for the person, restarts an
errored or stalled run twice, replaces a pass the worker refused and sends once more, and when the
check can't finish it says so with Cloudflare's code, a retry and the docket's in-page engine
(`docket/?q=`), which needs no check. `home_ask_gate` in `scripts/site_build.py` fails the build
on either, `tests/home_ask.mjs` holds every outcome of the check in a real browser, and the rule is
`ask-is-the-focal-point` in `config/owner_rules.json`. The worker still refuses a question with no
pass, so a browser Cloudflare rejects outright gets the docket's answer and not the written one.
Changing that is a change to `workers/ask/worker.js`, which is deployed from the Cloudflare
dashboard and not from this repository.

## Search (owner, December 6th, 2026)

"We have to be on the first page of Google." Every article page's `<title>` is its search title,
the plain words a reader types (place, named thing, bill or ordinance number), while the h1, the
social card and the NewsArticle headline keep the deck's headline. A run writes `search_title`
into copy.json (step 6 of the copy phase in `prompts/routine_instructions.md`); runs from before
December 6th read theirs from `config/search_titles.json`. `scripts/site_build.py` also publishes
`/news-sitemap.xml` (the last two days of articles), the AI law answers on `/bills/`, and
`max-image-preview:large` on every indexable page. `python3 scripts/seo_check.py docs` checks
titles, descriptions, canonicals and the news sitemap after a build.

## Related stories and the way back to them (owner, December 6th, 2026)

Every article page ends with three related stories, picked by `related_stories()` in
`scripts/site_build.py` from each deck's ledger entities and keywords, its beats, the documents
its claims share and its headline words, with no story linked from more than six pages and every
story linked from at least one. The link under each social post sends readers to the edition's own
article page when it has one (`site_cta()` in `scripts/upload_post_rest.py`, the deck's
`archive/<edition>/` or an agency story's page), and the deadline alert emails link each decision's
own page on the site. Editions with no page keep the alerts signup.

## The governor's AI promises (December 9th, 2026)

`/governor-ai/` tracks the ten AI and data center promises in Governor
Jonathan Kreiss-Tomkins's campaign platform. `ledger/governor_ai.json` is the
record and `scripts/governor_build.py` renders it, validates it and is the
only way a run moves a promise (`record`) or logs a check (`checked`). A move
past PROMISED needs a dated source on gov.alaska.gov or akleg.gov, and every
promise names the bills it depends on by their ids in `ledger/bills.json`, so
those lines update from the bill tracker with no model call. The nightly
check is routine Phase 3.56. `live` is the owner's publish switch: while it
is false the build emits no page, feed, sitemap entry or link, and only the
owner turns it on.
