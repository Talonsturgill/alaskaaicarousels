"""seo_check.py catches each regression the December 6th, 2026 audit fixed.

    python3 -m pytest scripts/seo_check_test.py

Copies a real article, the about page and the sitemaps out of docs/ into a temp
site, proves that site passes, then breaks one thing at a time."""
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "docs"
sys.path.insert(0, str(HERE))
import seo_check  # noqa: E402


def newest_article():
    arts = sorted(p for p in (DOCS / "archive").glob("20*/index.html"))
    return arts[-1].parent.name


@pytest.fixture
def site(tmp_path):
    date = newest_article()
    for rel in (f"archive/{date}/index.html", f"archive/{date}/og.jpg",
                "about/index.html", "news-sitemap.xml", "robots.txt"):
        dst = tmp_path / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(DOCS / rel, dst)
    (tmp_path / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/'
        f'schemas/sitemap/0.9"><url><loc>https://alaskaaihq.com/archive/{date}/</loc>'
        '</url></urlset>')
    return tmp_path, tmp_path / f"archive/{date}/index.html"


def edit(path, old, new):
    s = path.read_text()
    assert old in s, old
    path.write_text(s.replace(old, new, 1))


def fails(root, capsys):
    rc = seo_check.main(root)
    out = capsys.readouterr().out
    return rc, [ln for ln in out.splitlines() if ln.startswith("FAIL")]


def test_real_article_passes(site, capsys):
    root, _ = site
    assert fails(root, capsys) == (0, [])


@pytest.mark.parametrize("old,new,needle", [
    ('<p class="byline"><a href="../../about/" rel="author">Built by Talon</a></p>', "", "byline"),
    ('<time datetime="', '<span data-x="', "no <time"),
    ('"author":{"@type":"Person"', '"author":{"@type":"Organization"', "author"),
    ('<h1>', '<h1>x</h1><h1>', "<h1> elements"),
    ('<meta property="og:image:width" content="1200">',
     '<meta property="og:image:width" content="1080">', "og:image declared"),
])
def test_each_regression_fails(site, capsys, old, new, needle):
    root, art = site
    edit(art, old, new)
    rc, lines = fails(root, capsys)
    assert rc == 1 and any(needle in ln for ln in lines), lines


def test_year_and_zone(site, capsys):
    root, art = site
    s = art.read_text()
    import re
    m = re.search(r'<time datetime="([^"]+)">([^<]+)</time>', s)
    art.write_text(s.replace(m.group(0), f'<time datetime="{m.group(1)[:10]}">'
                                         f'{m.group(2).rsplit(",", 1)[0]}</time>'))
    rc, lines = fails(root, capsys)
    assert any("no time and zone" in ln for ln in lines)
    assert any("has no year" in ln for ln in lines)


def test_og_file_size_checked(site, capsys):
    root, art = site
    date = art.parent.name
    shutil.copy(HERE.parent / "runs" / date / "og.jpg", art.parent / "og.jpg")
    rc, lines = fails(root, capsys)
    assert rc == 1 and any("1080, 1350" in ln for ln in lines), lines


def test_indexable_proposal_and_sitemap(site, capsys):
    root, _ = site
    demo = root / "awesomeproposal/x/demo/index.html"
    demo.parent.mkdir(parents=True)
    demo.write_text('<!doctype html><html lang="en"><head><title>x</title></head></html>')
    edit(root / "sitemap.xml", "</urlset>",
         "<url><loc>https://alaskaaihq.com/awesomeproposal/x/demo/</loc></url>"
         "<url><loc>https://alaskaaihq.com/nowhere/</loc></url></urlset>")
    rc, lines = fails(root, capsys)
    assert any("proposal page is indexable" in ln for ln in lines)
    assert any("noindex page" in ln for ln in lines)
    assert any("no page" in ln and "nowhere" in ln for ln in lines)


def test_long_title_warns_only(site, capsys):
    root, art = site
    s = art.read_text()
    import re
    t = re.search(r"<title>(.*?)</title>", s).group(1)
    art.write_text(s.replace(f"<title>{t}</title>", f"<title>{t} and then some more words</title>"))
    rc = seo_check.main(root)
    out = capsys.readouterr().out
    assert rc == 0 and "WARN" in out and "over 60" in out


def test_about_needs_the_person(site, capsys):
    root, _ = site
    edit(root / "about/index.html", '"@id":"https://alaskaaihq.com/about/#talon","name"',
         '"@id":"https://alaskaaihq.com/about/#someone","name"')
    rc, lines = fails(root, capsys)
    assert any("no Person node" in ln for ln in lines), lines
