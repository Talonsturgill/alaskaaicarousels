# Edition 2026-12-16 (No.139): merged findings for the fact-checker

STORY: On December 16th, 2026 a federal judge in the District of Alaska sentenced former JBER
soldier Seth Herrera to 15 years in prison and 20 years of supervised release for crimes in which he
used AI tools to turn non-explicit photos of children into abuse images. Alaska's state bill on
generated child sexual abuse material, HB 47, passed the House 39-0 (1 excused) on February 27th,
2026 and was referred to Senate Judiciary on April 10th, where it sat when the 34th Legislature
ended. The 35th Legislature convenes in January 2027.

SENSITIVITY: a child victim. Verify only what the deck needs (sentence, charges, plea terms, the AI
method in general terms, dates, agencies, the U.S. Attorney's on-record words about AI, HB 47's
provisions and its legislative history). Do NOT collect victim details, ages beyond the court's
public framing, or graphic descriptions.

CLAIMS TO VERIFY (each atomic; add any others the sources support that the deck would need):
From KTUU, December 16th, 2026
  https://www.alaskasnewssource.com/2026/12/16/former-jber-soldier-sentenced-15-years-ai-child-exploitation-case/
  - sentence 15 years federal prison; 20 years supervised release; sentenced "Wednesday" (December 16th)
  - prosecutors sought 200 months; defense sought 180 months
  - pleaded guilty June 24th to attempted sexual exploitation of a minor and receipt of CSAM
  - used AI tools to alter nonexplicit images of children, including some he knew
  - moved to Alaska August 2023; devices seized May 2024; arrested at JBER August 2024
  - "tens of thousands" of images and videos found
  - restitution hearing March 4th
  - agencies: HSI, Army CID, DOJ Child Exploitation and Obscenity Section
  - U.S. Attorney Michael Heyman quote about AI technology ("powerful ... technology that can be used for destructive purposes")
From DOJ, June 24th, 2026 plea releases (try both; justice.gov sometimes renders empty to a fetch)
  https://www.justice.gov/usao-ak/pr/former-army-soldier-pleads-guilty-child-exploitation-crimes-committed-alaska-and-texas
  https://www.justice.gov/opa/pr/former-army-soldier-pleads-guilty-child-exploitation-crimes-committed-alaska-and-texas
  - plea agreement requires 15 to 20 years; AI tools used starting December 2022 (Telegram and other sites); sex offender registration
  Second report of the plea if DOJ will not load: https://www.stripes.com/theaters/us/2026-06-24/soldier-guilty-plea-child-sexual-abuse-materials-22071444.html
  and https://www.adn.com/alaska-news/crime-courts/2026/06/25/former-alaska-soldier-convicted-on-federal-charges-he-used-ai-to-create-child-sex-abuse-images/
  2024 arrest release (background): https://www.justice.gov/opa/pr/army-soldier-arrested-using-ai-generate-child-pornography
Earlier Alaska case (background, for "not the first"): https://www.justice.gov/usao-ak/pr/anchorage-man-sentenced-5-years-receiving-child-pornography-and-possessing-ai-generated
HB 47 (34th Legislature), the state record
  BASIS: https://www.akleg.gov/basis/Bill/Detail/34?Root=HB47 (WebFetch may 403; the repo's cron-read
  copy is ledger/bills.json entry "34-hb-47", which you can Read, with every action dated: House JUD
  report 2026-02-02, third reading and PASSED Y39 E1 on 2026-02-27, transmitted to the Senate,
  Senate CRA report 2026-04-10, REFERRED TO JUDICIARY 2026-04-10, prime sponsor Rep. Sarah Vance)
  Bill text version E: https://www.akleg.gov/PDF/34/Bills/HB0047E.PDF (PDF; if WebFetch returns
  binary, Read the saved file it writes under tool-results, which renders PDF text). Verify: crime of
  distributing generated obscene child sexual abuse material and its felony class; "generated sexual
  depiction"; "forged digital likeness"; civil penalties for an organization that facilitates
  generation. ledger/bill_summaries.json "34-hb-47" holds our earlier summary (not a source).
  For a ledger-derived claim, cite the BASIS URL as source_url, source_outlet "Alaska State
  Legislature, BASIS", and say in verbatim the exact action text from ledger/bills.json.
Session timing: the 35th Alaska Legislature convenes January 2027 (verify the exact date on
  akleg.gov or a state source if reachable; otherwise kill it).

OUTPUT: write the verified claims to `out/2026-12-16/claims.json` in exactly the shape printed by
`python3 scripts/claims_check.py --schema` (run_date, story, claims[{id, claim, value, verbatim,
source_url, source_outlet, source_is_primary, date_of_source, fetched, confidence}], killed[]).
Claim sentences: no colons, no em or en dashes, straight quotes, dates written month-first with the
ordinal ("December 16th"). Fetch each distinct URL ONCE and verify all its claims from that one
response. End your final message with the fetch count per URL.
