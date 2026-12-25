#!/usr/bin/env python3
"""Reconstruction for aggregate_check's number tokenizer (No.143, 2026-12-24).
Slide 07 printed "About 3.7 miles ... The 7.7 miles past milepost 3.7", and the
digit form split each decimal at its point, so both read "7 miles" and one
declaration was failed as AMBIGUOUS over two phrases that read differently.
A decimal is one number: it is detected whole, keeps its value and is still
checked. Two phrases that really read the same inside one node still fail."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import aggregate_check as A

S7 = ("About 3.7 miles of the route is pipe already in the water or the ground. "
      "The 7.7 miles past milepost 3.7 would be new.")
TWICE = "Three lines run about 2 miles to shore. Three more run about 2 miles inland."
claims = {"claims": [
    {"id": "C28", "claim": "An approximately 7.7-mile line from mileposts 3.7 to 11.4.",
     "value": "7.7 miles", "verbatim": "approximately 7.7 miles from milepost 3.7"},
    {"id": "C29", "claim": "Three approximately 2-mile subsea pipelines and 1.7-mile onshore lines.",
     "value": "2 miles", "verbatim": "three approximately 2-mile-long subsea pipelines"},
]}


def gate(text, decls):
    with tempfile.TemporaryDirectory() as d:
        rr = {"slides": [{"file": "slide-07.png", "text_nodes": [{"full": text}]}]}
        for name, obj in (("render_report.json", rr), ("claims.json", claims),
                          ("aggregates.json", {"aggregates": decls})):
            with open(os.path.join(d, name), "w") as f:
                json.dump(obj, f)
        code, rep = A.run(d)
        return rep.get("fails", [rep.get("error")])


def fc(frag, member, text=S7):
    return {"kind": "from_claim", "slide": 7, "text": text, "fragment": frag, "member": member}


frags = lambda t: [(h["fragment"], h["n"]) for h in A.detect([(7, t)])]
checks = [
    ("decimals detect whole", frags(S7) == [("3.7 miles", 3.7), ("7.7 miles", 7.7)]),
    ("1.7 is not singular", frags("about 1.7 miles more") == [("1.7 miles", 1.7)]),
    ("thousands stay one number", frags("15,141 voters") == [("15,141 voters", 15141)]),
    ("decimal duration keeps value", frags("2.5 years") == [("2.5 years", 2.5)]),
    ("parse_number decimal", A.parse_number("3.7") == 3.7 and A.parse_number("12") == 12),
    ("no tail of a decimal", not any(f == "7 miles" for f, _ in frags(S7))),
]
cases = [
    ("two decimals, each declared, pass", [fc("3.7 miles", "C28"), fc("7.7 miles", "C28")], False),
    ("old split fragment no longer covers", [fc("7 miles", "C28")], True),
    ("one decimal left undeclared fails", [fc("7.7 miles", "C28")], True),
    ("decimal absent from its claim fails", [fc("3.7 miles", "C29"), fc("7.7 miles", "C28")], True),
    ("true ambiguity still fails", [fc("2 miles", "C29", TWICE)], True),
]
bad = 0
for name, ok in checks:
    bad += not ok
    print(("PASS " if ok else "FAIL ") + name)
for name, decls, should_fail in cases:
    text = TWICE if "ambiguity" in name else S7
    fails = gate(text, decls)
    ok = bool(fails) == should_fail
    if "ambiguity" in name:
        ok = ok and any("AMBIGUOUS" in f for f in fails)
    bad += not ok
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " %r" % fails))
sys.exit(1 if bad else 0)
