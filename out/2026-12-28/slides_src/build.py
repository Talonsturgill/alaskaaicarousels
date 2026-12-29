#!/usr/bin/env python3
"""Fill slides_src/slide-NN.html from strings.json into slides/slide-NN.html.

Tokens: {{n.key}} (a string, or an array of authored lines joined by <br>),
{{n.key.i}} (one element of an array), {{fx.key}} (fixtures). [[Alaska]] becomes
the gold span. Every value is HTML-escaped first, so a quote stays a straight
double quote in the DOM. Usage: build.py [--only 3,5]"""
import html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "slides"
S = json.loads((HERE / "strings.json").read_text())


def fmt(v):
    def one(s):
        s = html.escape(s, quote=False)
        return re.sub(r"\[\[(.+?)\]\]", r'<span class="gold">\1</span>', s)
    if isinstance(v, list):
        return "<br>".join(one(x) for x in v)
    return one(v)


def fill(src, n):
    def rep(m):
        key = m.group(1)
        parts = key.split(".")
        if parts[0] == "fx":
            return fmt(S["fixtures"][parts[1]])
        d = S[parts[0]][parts[1]]
        if len(parts) == 3:
            d = d[int(parts[2])]
        return fmt(d)
    out = re.sub(r"\{\{([0-9a-z_.]+)\}\}", rep, src)
    left = re.findall(r"\{\{[^}]*\}\}", out)
    if left:
        raise SystemExit(f"slide {n}: unfilled tokens {left}")
    return out


only = None
if "--only" in sys.argv:
    only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
OUT.mkdir(exist_ok=True)
for p in sorted(HERE.glob("slide-*.html")):
    n = int(p.stem.split("-")[1])
    if only and n not in only:
        continue
    (OUT / p.name).write_text(fill(p.read_text(), n))
    print("built", p.name)
