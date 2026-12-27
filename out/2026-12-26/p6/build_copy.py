import json
D = "/home/user/alaskaaicarousels/out/2026-12-26/"
cw = json.load(open(D + "copywriter.json"))
cap = open(D + "caption.txt").read().rstrip("\n")
assert cw["post_copy"] == cap, "post_copy differs from caption.txt"
F = ["alaskaaihq.com"]
def L(t, c=()): return {"text": t, "claim_ids": list(c)}
def slide(n, beat, kicker, headline, body, labels, lines):
    ids = sorted({c for l in lines for c in l["claim_ids"]})
    return {"n": n, "beat": beat, "kicker": kicker, "headline": headline, "body": body,
            "labels": labels, "claim_ids": ids, "lines": lines}
s = []
# 01
lab = ["ILLUSTRATION. EACH WINDOW IS ONE PERCENT OF RIGS.", "PROPOSED", "01 / 07"] + F
body = "of active offshore drilling rigs audited in three years, Interior says"
s.append(slide(1, "cover", "", "27%", body, lab,
    [L("27%", ["C20"]), L(body, ["C20"])] + [L(x) for x in lab]))
# 02
body = ("Interior's own proposed rule, published December 22nd, carries both numbers. It would require "
        "offshore operators to assess their operational technology cybersecurity risk, the hardware and "
        "software that monitor and control platform equipment.")
lab = ["27%", "AUDITED IN THE PAST THREE YEARS", "50%", "NEVER AUDITED", "PROPOSED", "02 / 07"] + F
h = "50% had never been audited at all"
s.append(slide(2, "payoff", "", h, body, lab,
    [L(h, ["C20"]), L(body, ["C09", "C12", "C20"])] + [L(x, ["C20"]) for x in lab[:4]] + [L(x) for x in lab[4:]]))
# 03
h = "The software that runs the platform"
body = ("The rule would bring OT hardware and software into the SEMS integrity rules. Operators would be "
        "expected to develop, implement and routinely exercise response procedures for potential cyberattacks. "
        "This is control-system security, not AI.")
lab = ["PROPOSED", "03 / 07"] + F
s.append(slide(3, "method", "", h, body, lab,
    [L(h, ["C12", "C13"]), L(body, ["C12", "C13", "C14"])] + [L(x) for x in lab]))
# 04 (copywriter corrections 2 and 3)
h = "Four numbers from Interior's own rule"
guard = "Each panel is its own whole. Don't add them."
legend = "A to C, one window is 1%. D, one per operator."
panels = [("27%", "of active drilling rigs had a SEMS audit in three years", "C20"),
          ("50%", "of active drilling rigs had never been audited", "C20"),
          ("15%", "the audit coverage requirement the rule describes", "C21"),
          ("64", "active operators assumed in Interior's analysis", "C15")]
lab = [guard, legend]
pl = []
for (num, line, c), letter in zip(panels, "ABCD"):
    lab += [letter, num, line]; pl += [L(letter), L(num, [c]), L(line, [c])]
lab += ["04 / 07"] + F
s.append(slide(4, "keepable", "", h, "", lab,
    [L(h), L(guard), L(legend)] + pl + [L("04 / 07"), L(F[0])]))
# 05
h = "About $10,845 per company per year, Interior estimates"
lab = ["4,271", "PAPERWORK HOURS A YEAR", "$8,263,110", "ESTIMATED TOTAL, UNDISCOUNTED",
       "Interior's estimates, each set on its own basis.", "PROPOSED", "05 / 07"] + F
cl = [["C19"], ["C19"], ["C16"], ["C16"], ["C16", "C18", "C19"], [], [], []]
s.append(slide(5, "breather", "", h, "", lab, [L(h, ["C18"])] + [L(x, c) for x, c in zip(lab, cl)]))
# 06 (copywriter correction 1)
h = "Where Alaska is in this rule, and where it isn't"
i1 = "One audit clause for exploratory drilling on the Arctic OCS"
i2 = "A record of consultation with ANCSA corporations"
no = "No named Alaska sea or project, and no Alaska count among the 64"
pline = "64 operators assumed. The rule doesn't say where."
lab = ["IN THE RULE", "NOT IN THE RULE", pline, "ARCTIC OCS", "06 / 07"] + F
s.append(slide(6, "answer", "IN THE RULE", h, " ".join([i1, i2, no]), lab,
    [L(h, ["C22"]), L("IN THE RULE"), L(i1, ["C22"]), L(i2, ["C23"]), L("NOT IN THE RULE"),
     L(no, ["C15", "C22"]), L(pline, ["C15"]), L("ARCTIC OCS", ["C22"]), L("06 / 07"), L(F[0])]))
# 07 (copywriter note 4)
h = "If half the rigs were never audited, who checks the cyber assessment?"
dl = "Comments are due February 22nd, 2027. Search BSEE-2026-0331 at regulations.gov."
lab = [dl, "PROPOSED", "ALASKA.AI", "07 / 07"] + F
s.append(slide(7, "close", "", h, "", lab,
    [L(h, ["C12", "C20"]), L(dl, ["C10", "C11"])] + [L(x) for x in lab[1:]]))

corr = cw["slide_copy_corrections"] + [{
    "slide": 7, "field": "date line",
    "was": "Comments are due February 22nd, 2027, at regulations.gov, docket BSEE-2026-0331",
    "now": dl,
    "why": "Copywriter note 4: C10 gives the docket ID as MMA-2026-0174; BSEE-2026-0331 is the search string at regulations.gov, so the slide no longer calls it the docket. Claim-ids C10 and C11 kept."}]
out = {
    "post_copy": cap, "hook_chars": cw["hook_chars"], "total_chars": len(cap), "hashtags": cw["hashtags"],
    "caption_meta": cw["caption_meta"], "deck_summary_line": cw["deck_summary_line"],
    "first_comment": cw["first_comment"], "document_title": cw["document_title"],
    "search_title": cw["search_title"], "search_description": cw["search_description"],
    "instagram_caption": cw["instagram_caption"], "voice": cw["voice"],
    "slide_copy_corrections": corr, "aftercare": cw["aftercare"], "claims_used": cw["claims_used"],
    "notes": cw["notes"], "slides": s}
json.dump(out, open(D + "copy.json", "w"), indent=1, ensure_ascii=False)
print("wrote copy.json", len(cap), "chars", len(s), "slides")
