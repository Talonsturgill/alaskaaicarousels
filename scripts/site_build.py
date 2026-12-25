#!/usr/bin/env python3
"""site_build.py builds the whole Alaska AI site into docs/ (GitHub Pages).

Pages: / (home), /docket/ (the tracker), /archive/ (every shipped deck),
/archive/<date>/ (deck detail with a swipeable gallery), /about/. Plus
sitemap.xml, robots.txt, and the public data feed docket.json (kept at the
root AND under /docket/ so shared links never break). /videos/ (the
Dispatch video feed) is NOT generated: docs/videos/index.html is a static
passthrough preserved verbatim, and docs/videos/videos.json is data owned
by publish_feed.py in the alaska-ai-weekly repo; the build only emits the
nav link and the sitemap entry for it.

Data in: ledger/docket.json (tracker), runs/<date>/ (shipped decks: copy,
caption, reports; slide images referenced from raw.githubusercontent so
the site stays light). The daily routine runs this in Phase 11; docs/ is
committed with the run and Pages republishes on merge.

House gates carried over from docket_build: schema validation, date
checks, and a banned-punctuation refusal over every emitted page.

Alaskan identity, by design: the hero night sky is the state flag (the
Big Dipper and Polaris in gold), and attributed Alaska news rotates in a
compact homepage strip. The services page retains its daylight telemetry.
Flare with taste: CSS scroll-driven reveals
(compositor-only) with an IntersectionObserver fallback, one-line view
transitions between pages, a gold scroll-progress hairline, drifting
aurora, seeded grain. Zero dependencies, static files only.

  python scripts/site_build.py --date 2026-07-09 [--out docs] [--domain d]
"""

import argparse
import json
import math
import os
import re
import sys
from datetime import date as ddate, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docket_build as db  # projection, validation, docket components, gates
import feeds_build as fb   # feeds, plaintext mirrors, llms.txt
import gaswatch_build as gw  # gas watch series, figures, chart, page components
import power_panel as pw    # the retail power price panel and its lint authorisation
import ask_corpus           # the answering corpus behind the docket's ask box
from bill_tracker import milestone  # which journal lines are history worth showing
import ask_pack             # the same record as prose, for the written answer lane
import news_headlines      # bounded Alaska headlines and homepage carousel
import ask_answers          # the query index and smart views the page ships with
import agency_build as ab   # how Alaska state agencies buy and use AI
import governor_build as gb  # the governor's AI promises, behind its own live switch
import coverage as cov      # what Alaska AI already covered, joined to the tracker leads
import web_images           # the article pages' og cards and web-weight slides

REPO = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/Talonsturgill/alaskaaicarousels/main"

# IndexNow key. Not a secret and not a credential: the protocol's whole security
# model is that only the site owner can put a file at the site's own root, so the
# key is meant to be public and is published at /<key>.txt by this build. It is
# fixed rather than generated because rotating it silently orphans the file the
# search engines already fetched and verified.
INDEXNOW_KEY = "a7f3c21e9b8d4e5f6a1c0b3d2e8f7a94"

# Booking page for the free intro call (Calendly, Cal.com, or a Google
# Calendar appointment page). While empty the services hero keeps its
# form-first buttons; set it and rebuild to lead with the booking button.
# This is the ONLY place the booking URL is written. It renders in several
# spots on the services page and on services/thanks/, so change it here and
# rebuild; never patch the built HTML. The /30min event was dead (2026-08-01).
BOOKING_URL = "https://calendly.com/talon-sturgill-ixzj/new-meeting"

# The public entity. One canonical Organization node, emitted in full on the
# home page and referenced from every other page's JSON-LD through the same
# @id, so Google and the AI answer engines resolve "Alaska AI" to a single
# unambiguous thing instead of four loose fragments. sameAs lists the real
# profiles; add new ones here and rebuild.
# name, profile URL (tracking params stripped), and the standard 24x24 icon path.
SOCIALS = [
    ("LinkedIn", "https://www.linkedin.com/company/alaska-ai/",
     "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 "
     "1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 "
     "3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 "
     "0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 "
     "2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 "
     ".774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 "
     "22.271V1.729C24 .774 23.2 0 22.225 0z"),
    ("TikTok", "https://www.tiktok.com/@alaskaai_",
     "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 "
     "1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 "
     "2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 "
     "3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 "
     "1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 "
     "4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 "
     "1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"),
    ("YouTube", "https://youtube.com/@alaska_ai",
     "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 "
     "3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 "
     "5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 "
     "9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814z"
     "M9.545 15.568V8.432L15.818 12l-6.273 3.568z"),
    ("Instagram", "https://www.instagram.com/alaskaai_",
     "M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717"
     "-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 "
     "12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 "
     "2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 "
     "8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 "
     "1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558"
     "-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149"
     "-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c"
     "-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 "
     "4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 "
     "1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 "
     "4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679"
     "-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015"
     "-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421"
     "-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061"
     "-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9"
     "-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65"
     "-.06 4.859-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.76 6.162 "
     "6.162 6.162 3.405 0 6.162-2.76 6.162-6.162 0-3.405-2.76-6.162-6.162-6.162zM12 16c"
     "-2.21 0-4-1.79-4-4s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405c0 .795-.646 "
     "1.44-1.44 1.44-.795 0-1.44-.646-1.44-1.44 0-.794.646-1.439 1.44-1.439.793-.001 "
     "1.44.645 1.44 1.439z"),
    ("Facebook", "https://www.facebook.com/share/1GMRTzE1tK/",
     "M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 "
     "11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 "
     "2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 "
     "3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"),
    ("X", "https://x.com/alaskaaihq",
     "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 "
     "7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 "
     "3.24H4.298Z"),
]
# Profiles the daily pipeline also publishes to (Upload-Post profile
# alaska_ai) that have no icon in the footer row. They are the same entity
# elsewhere on the web, so they belong in sameAs even without an icon, which is
# what lets a search engine tie every account back to the one organization.
SAMEAS_EXTRA = [
    "https://www.threads.com/@alaskaai_",
    "https://bsky.app/profile/alaskaai.bsky.social",
    "https://www.pinterest.com/alaskaaihq/",
    "https://t.me/alaskaaihq",
]
SAMEAS = [url for _, url, _ in SOCIALS] + SAMEAS_EXTRA

# THE TELEGRAM CHANNEL (owner, December 6th, 2026). Telegram has almost no discovery, so the
# channel grows only from links where readers already are, and its reason to join is that
# breaking Alaska AI alerts land there first (upload_post_rest.py posts an alert to Telegram
# before any other outlet). The join link rides the footer of every page, the close of every
# article next to the alerts signup, and the subscribe page. Plain link, no ?c= tag: the site's
# counter reads ?c= on arrival at alaskaaihq.com, so a tag on an outbound t.me link counts nothing.
TELEGRAM_URL = "https://t.me/alaskaaihq"
TELEGRAM_LINE = "Breaking Alaska AI alerts hit our Telegram first"


def telegram_join_html():
    """The join line that closes an article, under the alerts signup."""
    return (f'<p class="sub tgnote" data-reveal>{TELEGRAM_LINE}. '
            f'<a class="proselink" href="{TELEGRAM_URL}" target="_blank" rel="noopener">'
            f'Join the channel</a></p>')

# The mail icon rides in the same footer row but is NOT a social profile, so it
# is kept out of SOCIALS and therefore out of sameAs. sameAs means "this is the
# same entity, elsewhere on the web"; a contact form on our own domain is not
# another profile of us, and putting it there muddies the entity resolution the
# whole schema block exists to get right. It also needs the opposite link
# behavior from its neighbors, staying in the tab rather than opening a new one.
# House rule is no emojis, so this is an envelope drawn as a path like every
# other icon in the row, which is also the only way it matches them.
MAIL_ICON = ("M1.5 5.25A2.25 2.25 0 0 1 3.75 3h16.5a2.25 2.25 0 0 1 2.25 2.25v13.5A2.25 "
             "2.25 0 0 1 20.25 21H3.75a2.25 2.25 0 0 1-2.25-2.25V5.25Zm2.68-.75L12 "
             "11.19 19.82 4.5H4.18ZM21 6.31l-8.46 7.24a.75.75 0 0 1-.98 0L3 "
             "6.31v12.44c0 .41.34.75.75.75h16.5c.41 0 .75-.34.75-.75V6.31Z")
ANCHORAGE_GEO = {"@type": "GeoCoordinates", "latitude": 61.2181, "longitude": -149.9003}


def org_id(site_url):
    return f"{site_url}/#org"


def org_ref(site_url):
    """A typed pointer to the Alaska AI entity, for Dataset creator, publisher
    and maintainer. Google's Dataset validator does not resolve a bare @id to
    the org node, and flagged those fields as an invalid object type in Search
    Console (Nov 30). Typing the pointer inline clears it, and the shared @id
    still merges it with the full node for any reader that does resolve it."""
    return {"@type": "Organization", "@id": org_id(site_url),
            "name": "Alaska AI", "url": f"{site_url}/"}


def org_ld(site_url):
    """The canonical Alaska AI entity: one node, both hats (the newsroom and
    the studio), with the place, the founder, and the profiles attached."""
    return {
        "@type": ["NewsMediaOrganization", "ProfessionalService"],
        "@id": org_id(site_url),
        "name": "Alaska AI",
        "alternateName": ["Alaska.Ai", "Alaska AI HQ"],
        "url": f"{site_url}/",
        "logo": {"@type": "ImageObject", "url": f"{site_url}/logo.png",
                 "width": 512, "height": 512},
        "image": f"{site_url}/og.png",
        "description": "Alaska AI is the daily publication on Alaska's AI beat and an "
                       "AI studio in Anchorage that builds AI systems for Alaska "
                       "businesses. Every fact verified to its source.",
        "email": "docket@alaskaaihq.com",
        "contactPoint": {"@type": "ContactPoint", "email": "docket@alaskaaihq.com",
                         "contactType": "inquiries"},
        "address": {"@type": "PostalAddress", "addressLocality": "Anchorage",
                    "addressRegion": "AK", "addressCountry": "US"},
        "geo": ANCHORAGE_GEO,
        "areaServed": [
            {"@type": "State", "name": "Alaska"},
            {"@type": "City", "name": "Anchorage"},
            {"@type": "City", "name": "Fairbanks"},
            {"@type": "City", "name": "Juneau"},
        ],
        "founder": {"@type": "Person", "name": "Talon Sturgill",
                    "url": f"{site_url}/about/",
                    "sameAs": ["https://www.linkedin.com/in/talonsturgill",
                               "https://github.com/Talonsturgill"]},
        "sameAs": SAMEAS,
        "knowsAbout": ["artificial intelligence", "Alaska AI infrastructure",
                       "AI for small business", "voice agents", "workflow automation",
                       "AI for tourism", "AI for healthcare",
                       "Alaska Native corporations"],
    }


def breadcrumb_ld(site_url, crumbs):
    """crumbs is a list of (name, path) from the home page down."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name,
                 "item": f"{site_url}/{path}"}
                for i, (name, path) in enumerate(crumbs)]}


def ld_json(obj):
    """Serialize a JSON-LD block for embedding inside a <script> element.

    json.dumps does not escape <, >, or &, so a run-record title of
    'Robot </script><script>alert(1)//' closed the ld+json element early and
    the browser then parsed the rest as live script. Every value here traces
    to an agent-written run record (title, summary, outlet, article body), so
    this was stored XSS on the origin, and it slipped every gate because the
    injected </script><script> pair balances and the colon gate's own
    tag-stripping regex swallowed the JSON tail.

    Escaping the three HTML-significant characters as their \\uXXXX forms keeps
    the JSON byte-for-byte valid (a JSON string may carry any \\u escape) while
    making it impossible to break out of the script element. This is the
    standard defense; browsers and schema parsers read \\u003c as '<'."""
    return (json.dumps(obj, separators=(",", ":"))
            .replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026"))

MONTH_FULL = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]

esc = db.esc
# house() and _decolon moved to docket_build so feeds_build can reach
# them too. site_build imports feeds_build, so feeds_build importing
# site_build back would be a cycle; the shared library is the only
# place both can read from.
house = db.house
_decolon = db._decolon


# ---------- Anchorage daylight telemetry (NOAA-style approximation) ----------

def daylight_minutes(d, lat=61.2181):
    n = d.timetuple().tm_yday
    decl = -23.44 * math.cos(math.radians(360.0 / 365.0 * (n + 10)))
    x = -math.tan(math.radians(lat)) * math.tan(math.radians(decl))
    x = max(-1.0, min(1.0, x))
    return 2.0 * math.degrees(math.acos(x)) / 15.0 * 60.0


def daylight_chip(today):
    mins = daylight_minutes(today)
    delta = mins - daylight_minutes(today - timedelta(days=1))
    h, m = int(mins // 60), int(mins % 60)
    trend = "GAINING" if delta >= 0 else "LOSING"
    return (f"ANCHORAGE &middot; {h}H {m:02d}M OF DAYLIGHT &middot; "
            f"{trend} {abs(delta):.0f} MIN A DAY")


# ---------- the flag sky (Big Dipper + Polaris, gold on the night) ----------

# The eight gold stars of the flag, drawn as real stars rather than dots.
#
# Positions are the official flag geometry (1416x1000, handle up-left, the
# bowl's pointer edge aimed at Polaris). Everything else is photometry: each
# star carries its true V magnitude and B-V color index, and the optics follow
# how a bright point source actually images.
#
# Three rules from the astronomy do the heavy lifting:
#   1. A bright core saturates to WHITE whatever the star's color, because all
#      three channels clip. The tint lives in a thin ring just outside it.
#   2. The white core grows only as the square root of the log of brightness,
#      so it is nearly constant across stars. The brightness hierarchy belongs
#      in the halo and the diffraction spikes instead.
#   3. A real point-spread function is Gaussian at the core and a power-law
#      skirt far out, a range no single gradient can hold. Hence the layers:
#      aureole (power law), inner glow (Gaussian), color ring, white core.
# Spikes come from the instrument, not the star, so every star carries a cross
# at the same angle. They are built from a tapered lens path plus a length
# gradient, which costs nothing, instead of a blur.
#
# name, x, y, V mag, B-V, spike tier (1 full, 2 short, 3 shortest)
FLAG_STARS = [
    ("Alkaid",  148, 181, 1.86, -0.19, 1),
    ("Mizar",   215, 206, 2.04, +0.02, 2),
    ("Alioth",  248, 241, 1.77, -0.02, 1),
    ("Megrez",  282, 278, 3.31, +0.075, 3),
    ("Dubhe",   382, 314, 1.79, +1.07, 1),
    ("Phecda",  278, 331, 2.44, -0.013, 2),
    ("Merak",   353, 356, 2.37, -0.02, 2),
    ("Polaris", 520,  96, 1.98, +0.60, 1),
]
# Gold-family tints keyed to B-V. The flag's stars are gold by law and by
# brand, so real stellar color is expressed as temperature WITHIN that gold:
# Alkaid (B3V, the bluest) reads palest, Dubhe (K0III, a genuine orange giant)
# reads amber, Polaris (F7Ib) reads cream. Six of the seven Dipper stars really
# are near-identical in color, so they share one gold. Painting a rainbow is
# what makes constellation art look fake.
FLAG_TINTS = ["#ffdc8c", "#ffc72c", "#ffd875", "#ffa726"]


def _tint_index(bv):
    if bv <= -0.10:
        return 0
    if bv >= 0.90:
        return 3
    return 2 if bv >= 0.35 else 1


def flag_sky():
    # Power-law stop table for the aureole: I(r) = 1/(1+(r/a)^2), the r^-2
    # stellar aureole. Gaussian table for the inner glow. Both measured, not
    # eyeballed, which is what keeps the falloff from looking like a blur.
    au_stops = [(0, 1.0), (3, .80), (6, .50), (12, .20), (20, .083),
                (35, .029), (60, .010), (100, 0)]
    gl_stops = [(0, 1.0), (10, .956), (20, .835), (33, .607), (50, .325),
                (67, .135), (83, .044), (100, 0)]
    defs = []
    for i, c in enumerate(FLAG_TINTS):
        defs.append(
            f'<radialGradient id="fa{i}">'
            + "".join(f'<stop offset="{o}%" stop-color="{c}" stop-opacity="{a:.3f}"/>'
                      for o, a in au_stops) + "</radialGradient>")
        defs.append(
            f'<radialGradient id="fg{i}">'
            + "".join(f'<stop offset="{o}%" stop-color="{c}" stop-opacity="{a:.3f}"/>'
                      for o, a in gl_stops) + "</radialGradient>")
        defs.append(
            f'<radialGradient id="fr{i}">'
            f'<stop offset="0%" stop-color="{c}" stop-opacity=".95"/>'
            f'<stop offset="45%" stop-color="{c}" stop-opacity=".78"/>'
            f'<stop offset="100%" stop-color="{c}" stop-opacity="0"/>'
            "</radialGradient>")
    # The saturated core: white and flat, then off a cliff. Identical for every
    # star, because that is what over-exposure actually does.
    defs.append('<radialGradient id="fcore">'
                '<stop offset="0%" stop-color="#fff" stop-opacity="1"/>'
                '<stop offset="55%" stop-color="#fff" stop-opacity="1"/>'
                '<stop offset="78%" stop-color="#fff" stop-opacity=".65"/>'
                '<stop offset="100%" stop-color="#fff" stop-opacity="0"/>'
                "</radialGradient>")
    # Spike brightness along its length, hot at the middle, gone at the tips,
    # cooling from white core to a warm tip the way a real PSF disperses. Two
    # copies: a gradient runs along the bounding box's x axis, so the vertical
    # needle needs its own or the falloff lands across the width instead of
    # along the length.
    spk_stops = ('<stop offset="0%" stop-color="#fff" stop-opacity="0"/>'
                 '<stop offset="26%" stop-color="#ffe0a4" stop-opacity=".03"/>'
                 '<stop offset="38%" stop-color="#ffe9b8" stop-opacity=".11"/>'
                 '<stop offset="46%" stop-color="#fff6df" stop-opacity=".40"/>'
                 '<stop offset="50%" stop-color="#fff" stop-opacity=".95"/>'
                 '<stop offset="54%" stop-color="#fff6df" stop-opacity=".40"/>'
                 '<stop offset="62%" stop-color="#ffe9b8" stop-opacity=".11"/>'
                 '<stop offset="74%" stop-color="#ffe0a4" stop-opacity=".03"/>'
                 '<stop offset="100%" stop-color="#fff" stop-opacity="0"/>')
    defs.append(f'<linearGradient id="fspk" x1="0" y1="0" x2="1" y2="0">'
                f"{spk_stops}</linearGradient>")
    defs.append(f'<linearGradient id="fspkv" x1="0" y1="0" x2="0" y2="1">'
                f"{spk_stops}</linearGradient>")

    # Decorrelated twinkle periods. Near-prime ratios so the eight stars never
    # resync into a pulse, and a 0.78 to 1.0 swing, about a third of a
    # magnitude, which is the honest end of real scintillation.
    periods = [4.3, 5.9, 3.7, 6.7, 3.1, 5.3, 4.7, 6.1]
    out = []
    for i, (name, x, y, mag, bv, tier) in enumerate(FLAG_STARS):
        t = _tint_index(bv)
        # Rendered area tracks flux, so radius goes as 10^(-0.2 dm). Pushed to
        # 0.28 for legibility at hero scale, which is inside the range chart
        # renderers use and still leaves Megrez visibly the faint one.
        s = 10 ** (-0.28 * (mag - 1.77))
        # Polaris is drawn larger on the flag itself, so it keeps that emphasis.
        halo = s * (1.42 if name == "Polaris" else 1.0)
        core_r = 2.7 * (s ** 0.35)          # nearly constant, by design
        ring_r = core_r * 1.95
        # Halo EXTENT belongs to the atmosphere and the lens, not to the star,
        # so it is nearly the same for every star in one frame. What a faint
        # star loses is halo BRIGHTNESS. Scaling extent linearly on flux is what
        # erased Megrez: at mag 3.31 its glow radius fell to 4.8 against a 3.7
        # color ring, so the entire halo hid inside the core and the faintest
        # Dipper star rendered as a bare gold disc while its seven neighbors
        # carried halos two to three times their ring. Extent now goes as the
        # 0.45 power, which holds that ratio above 2 at every magnitude, and the
        # magnitude moves into `dim` where it was always supposed to live.
        spread = halo ** 0.45
        glow_r = 13.0 * spread
        au_r = 42.0 * spread
        dim = 0.34 + 0.66 * s
        # Every star gets a cross, because the cross is the instrument. Megrez
        # used to get none, which is what made it read as a circle rather than
        # as a faint star. Faint means short and dim, never absent.
        # Spike length is the aperture's, and it must CLEAR the halo. Only the
        # middle half of a spike is above 0.1 alpha, so if the tips stop short
        # of where the glow has faded the whole cross is drawn inside the glow
        # and cannot be seen. Keying length to glow_r guarantees the escape at
        # every magnitude, which fixed length times flux never did. Brightness
        # rides in `dim`; tier only trims for variety across the seven.
        L = glow_r * 3.5 * (1.0 if tier == 1 else (0.92 if tier == 2 else 0.88))
        # Waist ~1% of length after the quadratic's midpoint halving, because
        # thinness is the whole trick, but FLOORED. A waist proportional to
        # length is the second half of the Megrez bug: at tier 3 it worked out
        # to 0.18 viewBox units, a quarter of a pixel on the rendered hero, so
        # antialiasing dissolved the cross and left the bare disc even once the
        # halo was fixed. Spike width comes from the aperture, so it is the same
        # for every star in the frame; only length carries brightness.
        w = max(0.62, L * 0.020)
        spikes = (
            f'<path fill="url(#fspk)" d="M{x - L:.1f},{y} Q{x},{y - w:.2f} '
            f'{x + L:.1f},{y} Q{x},{y + w:.2f} {x - L:.1f},{y} Z"/>'
            f'<path fill="url(#fspkv)" d="M{x},{y - L * 0.91:.1f} '
            f'Q{x + w:.2f},{y} {x},{y + L * 0.91:.1f} '
            f'Q{x - w:.2f},{y} {x},{y - L * 0.91:.1f} Z"/>')
        out.append(
            f'<circle cx="{x}" cy="{y}" r="{au_r:.1f}" fill="url(#fa{t})" '
            f'opacity="{dim:.3f}"/>'
            f'<g class="fstar" style="animation-duration:{periods[i]}s;'
            f'animation-delay:-{periods[i] * 0.37:.1f}s" opacity="{dim:.3f}">'
            f'<circle cx="{x}" cy="{y}" r="{glow_r:.1f}" fill="url(#fg{t})"/>'
            f"{spikes}</g>"
            f'<circle cx="{x}" cy="{y}" r="{ring_r:.2f}" fill="url(#fr{t})"/>'
            f'<circle cx="{x}" cy="{y}" r="{core_r:.2f}" fill="url(#fcore)"/>')
    return ('<svg class="flagsky" viewBox="0 0 600 400" aria-hidden="true">'
            f'<defs>{"".join(defs)}</defs>{"".join(out)}</svg>')


# ---------- the brand mark (the real logo: gold Alaska on the night) ----------

_AK_CACHE = {}


def _ak_d(max_points, keep_rings, box=100, pad=4):
    """SVG path of the true Alaska silhouette from the committed geodata,
    projected with the same Albers the docket map uses. Cached, nav and
    footer ask for it on every page."""
    key = (max_points, keep_rings, box, pad)
    if key not in _AK_CACHE:
        paths = db.alaska_paths(max_points=max_points, keep_rings=keep_rings)
        T = db.fit_transform(paths, box, box, pad)
        _AK_CACHE[key] = db.path_d(paths, T)
    return _AK_CACHE[key]


def ak_mark():
    """Inline brand mark for the nav and footer, the state in gold."""
    return ('<svg class="akmark" viewBox="0 0 100 100" aria-hidden="true">'
            f'<path d="{_ak_d(700, 5)}" fill="#ffc72c"/></svg>')


def ak_favicon():
    """Favicon data URI, the logo tile: gold Alaska on the night square."""
    from urllib.parse import quote
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
           "<rect width='100' height='100' rx='16' fill='#02060f'/>"
           f"<path d='{_ak_d(240, 3, box=100, pad=8)}' fill='#ffc72c'/></svg>")
    return "data:image/svg+xml," + quote(svg, safe="")


# ---------- shared chrome ----------

def nav(prefix, active):
    # GAS WATCH sits beside DOCKET because they are the two datasets, decisions
    # on a scale of months and the physical system on a scale of days. Added to
    # the top nav on the maintainer's call, 2026-08-05, over the build brief's
    # footer-first guidance.
    # AGENCIES is the state's own AI buying and use, added 2026-11-30 beside
    # the other two records the site keeps. BILLS is the AI bill tracker.
    links = [("", "HOME"), ("docket/", "DOCKET"), ("bills/", "BILLS"),
             ("gas-watch/", "GAS WATCH"),
             ("agency-ai/", "AGENCIES"), ("archive/", "ARTICLES"), ("videos/", "VIDEOS"),
             ("services/", "SERVICES"), ("about/", "ABOUT")]
    on = ' class="on"'
    # An empty `active` must light nothing, because every string starts with
    # the empty string. Passing "" once lit all six links gold at the same time
    # on the gas watch page, which reads as a broken nav rather than a page
    # with no section.
    a = "".join(
        f'<a href="{prefix}{href or "./"}"'
        f'{on if active and key.lower().startswith(active) else ""}>{key}</a>'
        for href, key in links)
    return f"""<nav class="topnav">
  <a class="wordmark" href="{prefix}./">{ak_mark()}<span>ALASKA.AI</span></a>
  <button class="navtoggle" type="button" aria-expanded="false"
  aria-controls="site-nav-links" aria-label="Open site menu">
    <span class="navtoggle-copy" aria-hidden="true"><span>MENU</span><b>CLOSE</b></span>
    <span class="navtoggle-icon" aria-hidden="true"><i></i><i></i></span>
  </button>
  <div class="navlinks" id="site-nav-links">{a}</div>
</nav>"""


def alert_history():
    """The alerts this list has actually sent, newest first, read from the
    no-repeat ledger docket_alerts.py writes. One email can clear several
    ledger keys, so an email is a distinct (date, subject) pair."""
    try:
        sent = json.loads((REPO / "ledger/alerts.json").read_text()).get("sent") or []
    except (OSError, ValueError):
        return []
    emails = sorted({(e.get("sent_on") or "", e.get("subject") or "") for e in sent
                     if e.get("sent_on") and e.get("subject")}, reverse=True)
    return emails


# The step most sign-ups never took (December 1st, 2026). Buttondown runs a
# double opt-in, both of the list's first two sign-ups never clicked the confirm
# link, and the first automatic cleanup removed them. The form said nothing about
# that email, so readers had no reason to look for it. This line tells them.
CONFIRM_NOTE = ("Next you get one confirm email from Buttondown. Click its link or the alerts "
                "never start. Not in your inbox in a minute? Check Promotions or spam.")


def subscribe_form(fid="bd-email"):
    """The one signup form. Posts straight to Buttondown. fid keeps two forms on
    one page (the homepage hero and its lower section) from sharing an id."""
    return f"""<form class="subscribe" data-reveal action="https://buttondown.com/api/emails/embed-subscribe/AlaskaAI"
method="post" target="_blank">
  <label class="vh" for="{fid}">Your email</label>
  <input type="email" name="email" id="{fid}" required placeholder="you@example.com"
  autocomplete="email">
  <button class="cta gold" type="submit">GET ALERTS</button>
</form>
<p class="sub confirmnote" data-reveal>{CONFIRM_NOTE}</p>"""


def subscribe_html(compact=False):
    """Native signup form posting straight to Buttondown, styled to house.

    compact is the version that closes an article or a decision page, where a
    reader who just finished one story is the likeliest to want the next."""
    if compact:
        return f"""<h2 data-reveal id="alerts">Get the next deadline before it passes</h2>
<p class="sub" data-reveal>One email when a public comment window opens or an Alaska AI
decision is about to land. Free. Nothing else, ever. Unsubscribe any time.</p>
{subscribe_form()}
{telegram_join_html()}"""
    emails = alert_history()
    since = ""
    if emails:
        since = (f" {len(emails)} alerts since {esc(pretty_date(emails[-1][0]))}, "
                 f"the latest on {esc(pretty_date(emails[0][0]))}.")
    return f"""<h2 data-reveal id="alerts">Deadline alerts, in your inbox</h2>
<p class="sub" data-reveal>One email when a public comment window opens or a decision is about
to land.{since} Nothing else, ever. Unsubscribe any time.</p>
{subscribe_form()}"""


def scan_html():
    """Homepage section for the Bottleneck Scanner (the alaska-ai-scanner
    repo's public front door). Pure HTML, no JS here, the one field submits as
    a GET to the scan page, which prefills and runs the real flow."""
    return """<h2 data-reveal id="scan">Would AI actually help your business</h2>
<p class="sub" data-reveal>Our scanner reads your own public pages and hands back an honest map.
The pockets where AI earns its place, the ones where a plain rule wins first, and the
ones it should not touch. Free, about 20 minutes of real research, no signup to see it.</p>
<form class="subscribe" data-reveal action="scan/" method="get">
  <label class="vh" for="scan-url">Your website</label>
  <input type="text" name="url" id="scan-url" required placeholder="yourbusiness.com"
  autocomplete="url" inputmode="url">
  <button class="cta gold" type="submit">SCAN MY BUSINESS</button>
</form>"""


def footer(prefix, today):
    icons = "".join(
        f'<a href="{url}" target="_blank" rel="noopener" aria-label="Alaska AI on {name}" '
        f'title="{name}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg></a>'
        for name, url, d in SOCIALS)
    icons += (f'<a href="{prefix}contact/" aria-label="Email Alaska AI" title="Email us">'
              f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{MAIL_ICON}"/></svg></a>')
    # The governor link sits beside GAS WATCH, only on builds that publish it.
    gov = f'\n    <a href="{prefix}governor-ai/">GOVERNOR</a>' if GOV_LIVE else ""
    return f"""<footer>
<div class="foot-grid">
  <div class="foot-brand">{ak_mark()}<span>ALASKA.AI</span></div>
  <div class="foot-links">
    <a href="{prefix}docket/">DOCKET</a>
    <a href="{prefix}archive/">ARTICLES</a><a href="{prefix}topics/">BEATS</a>
    <a href="{prefix}videos/">VIDEOS</a>
    <a href="{prefix}watch/">VIDEO INDEX</a>
    <a href="{prefix}sources/">SOURCES</a>
    <a href="{prefix}gas-watch/">GAS WATCH</a>{gov}
    <a href="{prefix}scan/">SCANNER</a>
    <a href="{prefix}services/">SERVICES</a>
    <a href="{prefix}about/">ABOUT</a>
    <a href="{prefix}questions/">QUESTIONS</a>
    <a href="{prefix}feed.xml">RSS</a>
    <a href="{prefix}data/">DATA</a>
    <a href="{prefix}privacy/">PRIVACY</a>
  </div>
</div>
<div class="socials">{icons}</div>
<div class="foot-line foot-tg"><a href="{TELEGRAM_URL}" target="_blank" rel="noopener">{TELEGRAM_LINE}. Join the channel</a></div>
<div class="foot-line"><a href="https://www.google.com/preferences/favorites?q=alaskaaihq.com" target="_blank" rel="noopener">Add Alaska AI to your Google favorites</a></div>
<div class="foot-line">Built by <a href="https://www.linkedin.com/in/talonsturgill" rel="author noopener" target="_blank">Talon</a></div>
<!-- UPDATED {today.isoformat()} (build stamp read by site_fresh_check and the date workflows) -->
</footer>"""


SITE_CSS = """
/* THE FEEDBACK DIALOG LIVES HERE, IN THE SHARED SHEET, because it is on the homepage AND
   the docket page. It was written into the docket box's own block first, which inlines on
   /docket/ and nowhere else, so the homepage shipped the markup with no styling at all and
   a reader got a white browser-default form on a dark page. Anything two pages share goes
   here, and only what one page owns goes in that page's block. */
/* ---- the feedback dialog, on both pages that carry an ask box ------------ */
/* A control that opens a dialog has to be a button for a keyboard and a screen reader, and it
   sits inside a sentence, so the styling is on the class rather than the element. */
.askfblink{font:inherit;color:var(--gold);background:none;border:0;padding:0;cursor:pointer;
border-bottom:1px solid rgba(255,199,44,.35);touch-action:manipulation;}
.askfblink:hover{border-bottom-color:var(--gold);}
/* Native <dialog>, so focus trapping, escape to close and the top layer are the browser's.
   ::backdrop is too. */
/* Manrope by name, not inherit. --body is a COLOUR here and not a font, so the shorthand fell
   through to the browser default and every field in this dialog rendered monospace on a page
   that uses none. */
.askfb{border:1px solid var(--line);border-radius:14px;background:#12100E;color:var(--snow);
padding:0;max-width:min(94vw,32rem);width:100%;
font-family:Manrope,system-ui,sans-serif;}
.askfb::backdrop{background:rgba(0,0,0,.62);}
.askfb form{display:grid;gap:9px;padding:20px 20px 16px;}
.askfb h2{margin:0;font-family:Fraunces,Georgia,serif;font-size:19px;letter-spacing:-.01em;
color:var(--snow);}
.askfbnote{margin:0 0 2px;font-size:12.5px;line-height:1.5;color:var(--mute);}
.askfbl{font-size:12px;color:var(--mute);}
.askfb textarea,.askfb input[type="email"]{font-family:Manrope,system-ui,sans-serif;
font-size:14px;line-height:1.5;width:100%;padding:9px 11px;border-radius:9px;
color:var(--snow);background:#0C0A09;border:1px solid var(--line);}
.askfb textarea{min-height:84px;resize:vertical;}
.askfb textarea:focus,.askfb input[type="email"]:focus{outline:none;
border-color:rgba(255,199,44,.55);box-shadow:0 0 0 3px rgba(255,199,44,.12);}
.askfbcheck{display:flex;gap:9px;align-items:center;font-size:12.5px;color:var(--mute);
cursor:pointer;}
.askfbcheck input{margin-top:2px;accent-color:var(--gold);}
/* What is about to be sent, shown before it is. Scrolls rather than pushing the dialog past
   the viewport on a phone. */
.askfbctx{margin:0;max-height:8rem;overflow:auto;white-space:pre-wrap;
font-family:Manrope,system-ui,sans-serif;font-size:12.5px;line-height:1.5;color:var(--mute);
padding:10px 12px;border-radius:8px;background:#0C0A09;border:1px solid var(--line);}
.askfbmsg{margin:0;min-height:1.2em;font-size:12.5px;color:var(--gold);}
.askfbrow{display:flex;gap:16px;align-items:center;margin-top:4px;}
.askfbsend{font-family:Manrope,system-ui,sans-serif;font-size:13px;font-weight:500;
padding:10px 22px;border:0;border-radius:999px;cursor:pointer;background:var(--gold);
color:#12100E;touch-action:manipulation;}
.askfbsend[disabled]{opacity:.6;cursor:default;}

:root{--night:#02060f;--deep:#050b16;--panel:#0a1626;--panel2:#0e2138;--line:#1c3350;
--snow:#f4f8ff;--body:#c3d2e6;--mute:#8da2be;--gold:#ffc72c;--halo:#ffda6e;
--green:#3ce6b4;--amber:#f2a43a;--blue:#5ac8f0;--violet:#9664e6;}
@font-face{font-family:Fraunces;src:url(FONTPREFIXfonts/fraunces.woff2) format("woff2");font-weight:100 900;font-display:swap;}
@font-face{font-family:JBMono;src:url(FONTPREFIXfonts/jbmono.woff2) format("woff2");font-weight:400;font-display:swap;}
@font-face{font-family:JBMono;src:url(FONTPREFIXfonts/jbmono-md.woff2) format("woff2");font-weight:500;font-display:swap;}
@font-face{font-family:Manrope;src:url(FONTPREFIXfonts/manrope.woff2) format("woff2");font-weight:200 800;font-display:swap;}
/* NO CROSS DOCUMENT VIEW TRANSITION. Measured on a throttled phone, this cost
   187ms of frozen page on EVERY link on the site, because the browser holds
   the old document on screen while it snapshots, loads and cross fades the
   next one. Tap a decision, watch nothing happen for a fifth of a second.
   343ms to navigate with it, 156ms without. A fade is not worth a page that
   feels broken to the person tapping it, least of all on a rural connection.
*/
*{margin:0;padding:0;box-sizing:border-box;}
html{scroll-behavior:smooth;overflow-x:clip;scroll-padding-top:86px;}
/* scroll-padding handles the sticky bar; this small target margin is the
   breathing room between the bar and an anchored heading, not a second full
   header offset. */
.hero[id],section[id],h1[id],h2[id],h3[id],form[id],details[id]{scroll-margin-top:18px;}
body{background:var(--night);color:var(--body);font-family:Manrope,system-ui,sans-serif;
line-height:1.55;overflow-x:clip;scrollbar-color:#1c3350 transparent;}
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:90;
background-image:url(GRAIN_URI);mix-blend-mode:overlay;opacity:.55;}
::selection{background:rgba(255,199,44,.25);}
::-webkit-scrollbar{width:11px;}
::-webkit-scrollbar-thumb{background:var(--panel2);border-radius:6px;border:3px solid var(--night);}
::-webkit-scrollbar-thumb:hover{background:#2c5876;}
a{color:inherit;}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px;border-radius:4px;}
.skip{position:absolute;left:-9999px;top:0;z-index:100;background:var(--gold);color:#241a00;
font-family:JBMono,monospace;font-size:12px;letter-spacing:.1em;padding:10px 18px;border-radius:0 0 8px 0;}
.skip:focus{left:0;}

/* gold scroll progress hairline (scroll-driven, compositor only) */
@supports (animation-timeline: scroll()){
  body::before{content:"";position:fixed;top:0;left:0;right:0;height:2px;z-index:95;
  background:linear-gradient(90deg,var(--gold),var(--halo));transform-origin:0 50%;
  transform:scaleX(0);animation:progress linear both;animation-timeline:scroll(root);}
  @keyframes progress{to{transform:scaleX(1);}}
}

/* ---------- sky ---------- */
.sky{position:absolute;inset:0 0 auto 0;height:130vh;overflow:hidden;pointer-events:none;z-index:0;}
.veil{position:absolute;border-radius:50%;filter:blur(70px);mix-blend-mode:screen;opacity:.62;}
.v1{width:60vw;height:44vh;left:38vw;top:-12vh;background:radial-gradient(closest-side,rgba(60,230,180,.5),transparent 70%);
animation:drift1 26s ease-in-out infinite alternate;}
.v2{width:48vw;height:40vh;left:16vw;top:-16vh;background:radial-gradient(closest-side,rgba(90,200,240,.4),transparent 70%);
animation:drift2 34s ease-in-out infinite alternate;}
.v3{width:34vw;height:30vh;left:62vw;top:6vh;background:radial-gradient(closest-side,rgba(150,100,230,.28),transparent 70%);
animation:drift3 42s ease-in-out infinite alternate;}
@keyframes drift1{from{transform:translate(-6vw,0) rotate(-4deg);}to{transform:translate(7vw,4vh) rotate(5deg);}}
@keyframes drift2{from{transform:translate(5vw,2vh);}to{transform:translate(-7vw,-2vh);}}
@keyframes drift3{from{transform:translate(0,0) scale(1);}to{transform:translate(-5vw,3vh) scale(1.15);}}
/* aurora curtains: banded light drifting sideways, faded toward the ground */
.curtain{position:absolute;inset:-14% 0 auto;height:96vh;mix-blend-mode:screen;
background:repeating-linear-gradient(97deg,transparent 0 5%,rgba(60,230,180,.22) 7% 9.5%,
rgba(60,230,180,.06) 11% 13%,transparent 15% 19%,rgba(90,200,240,.19) 21% 23.5%,
rgba(90,200,240,.05) 25% 27%,transparent 29% 34%,rgba(150,100,230,.13) 35% 37%,transparent 39% 45%);
background-size:220% 100%;filter:blur(16px);transform:skewY(-6deg);
-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,1) 8%,rgba(0,0,0,.5) 46%,transparent 76%);
mask-image:linear-gradient(180deg,rgba(0,0,0,1) 8%,rgba(0,0,0,.5) 46%,transparent 76%);
animation:curtain 44s ease-in-out infinite alternate;}
.curtain.c2{transform:skewY(4deg);filter:blur(26px);opacity:.7;
background-size:260% 100%;animation-duration:58s;animation-direction:alternate-reverse;}
@keyframes curtain{from{background-position:0% 0;}to{background-position:100% 0;}}
/* a meteor, every so often */
.meteor{position:absolute;top:9vh;left:-8vw;width:120px;height:2px;border-radius:2px;
background:linear-gradient(90deg,transparent,rgba(223,241,255,.9) 65%,#fff);opacity:0;
transform:rotate(16deg);animation:meteor 7s linear infinite;animation-delay:3s;}
@keyframes meteor{0%,76%{opacity:0;transform:translate(0,0) rotate(16deg);}
78%{opacity:.9;}88%{opacity:0;transform:translate(64vw,20vh) rotate(16deg);}
100%{opacity:0;transform:translate(64vw,20vh) rotate(16deg);}}
.stars{position:absolute;inset:0;background-image:
radial-gradient(1px 1px at 12% 22%,rgba(244,248,255,.7),transparent 60%),
radial-gradient(1px 1px at 33% 8%,rgba(244,248,255,.5),transparent 60%),
radial-gradient(1.5px 1.5px at 56% 30%,rgba(244,248,255,.6),transparent 60%),
radial-gradient(1px 1px at 72% 12%,rgba(244,248,255,.5),transparent 60%),
radial-gradient(1px 1px at 88% 26%,rgba(244,248,255,.65),transparent 60%),
radial-gradient(1.5px 1.5px at 44% 16%,rgba(244,248,255,.4),transparent 60%),
radial-gradient(1px 1px at 22% 34%,rgba(244,248,255,.45),transparent 60%),
radial-gradient(1px 1px at 64% 6%,rgba(244,248,255,.55),transparent 60%),
radial-gradient(1.2px 1.2px at 80% 38%,rgba(244,248,255,.4),transparent 60%),
radial-gradient(1px 1px at 5% 10%,rgba(244,248,255,.5),transparent 60%);}
/* the flag: Big Dipper + Polaris, gold on the night */
.flagsky{position:absolute;right:2vw;top:5vh;width:min(46vw,560px);height:auto;opacity:.95;}
/* Scintillation rides on opacity only, and only on the glow-and-spikes
   subgroup. No animated drop-shadow or blur: those repaint a huge area every
   frame, and the halo is the one layer that should never flicker anyway.
   The stepped keyframes keep it irregular instead of pulsing. */
.fstar{animation:twinkle 4s ease-in-out infinite;}
@keyframes twinkle{0%,100%{opacity:.78;}34%{opacity:.94;}47%{opacity:.84;}
68%{opacity:1;}82%{opacity:.89;}}

.wrap{position:relative;max-width:1120px;margin:0 auto;padding:0 24px 110px;z-index:1;}

/* ---------- nav (sticky, glass when scrolled) ---------- */
.topnav{position:sticky;top:0;z-index:80;display:flex;align-items:center;gap:20px;
padding:26px 0 14px;flex-wrap:wrap;}
.topnav::before{content:"";position:absolute;top:0;bottom:0;left:50%;width:100vw;
margin-left:-50vw;z-index:-1;opacity:0;
background:rgba(2,6,15,.92);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
border-bottom:1px solid rgba(28,51,80,.7);transition:opacity .35s;}
.topnav.scrolled::before{opacity:1;}
/* The scrim carries the nav on its own and the blur is a finish on top of it.
   It used to sit at .78, which is a glass value that only works when the blur
   actually composites. Where it does not, and that includes a headless render
   and any machine where the compositor has the filter switched off, .78 left
   gold h2s and body copy legible straight through the bar at phone width. A
   reader cannot tell a design from a fault, so the scrim now stands alone and
   goes fully opaque where the filter is declared unsupported. */
@supports not ((backdrop-filter:blur(14px)) or (-webkit-backdrop-filter:blur(14px))){
.topnav::before{background:rgba(2,6,15,.985);}}
.wordmark{display:flex;align-items:center;gap:11px;font-family:JBMono,monospace;
font-size:15px;letter-spacing:.24em;color:var(--snow);text-decoration:none;font-weight:500;}
.wordmark .polaris{width:17px;height:17px;transition:transform .5s;}
.wordmark:hover .polaris{transform:rotate(90deg) scale(1.15);}
.akmark{filter:drop-shadow(0 0 7px rgba(255,199,44,.55));flex:none;}
.wordmark .akmark{width:30px;height:30px;transition:transform .5s;}
.wordmark:hover .akmark{transform:scale(1.12);}
.navlinks{margin-left:auto;display:flex;gap:26px;font-family:JBMono,monospace;
font-size:12px;letter-spacing:.16em;}
.navlinks a{color:var(--mute);text-decoration:none;padding:6px 0;position:relative;}
.navlinks a::after{content:"";position:absolute;left:0;right:100%;bottom:2px;height:1.5px;
background:var(--gold);transition:right .25s ease;}
.navlinks a:hover{color:var(--snow);}
.navlinks a:hover::after{right:0;background:var(--blue);}
.navlinks a.on{color:var(--gold);}
.navlinks a.on::after{right:0;}
.navtoggle{display:none;}
/* Nine items need a compact row sooner than the rest of the mobile layout
   does, so this breakpoint is deliberately wider than the 720px block below.
   NINE, 2026-12-01. BILLS made the ninth link and the row wrapped again at
   768 and 750 wide (iPad Mini, iPhone 13 landscape), doubling the sticky nav
   to 118px. A tighter gap, tracking and size buy back about 90px so it stays
   one row there.
   A phone in landscape is wide enough to miss that block and too narrow to
   seat seven links at full size, so the row wrapped and the sticky nav
   doubled to 121px, which buried four docket map pins under it in a map
   frame only 219px tall. Compact keeps it to one row there. The wrap is the
   backstop for real phone widths, where it splits to two rows cleanly. */
@media (max-width:900px){.navlinks{gap:9px;row-gap:9px;font-size:10px;letter-spacing:.1em;flex-wrap:wrap;}
/* The compact row leaves each link a 28px tall box, which reads fine with a
   mouse and is small under a thumb. This grows the HIT area to 36px without
   moving a pixel of the layout, so the sticky nav does not get taller and the
   docket map frame below it does not move. The inset is held to 4px vertical
   and 4px horizontal because the rows and the columns both sit 9px apart, so
   expanded targets stay disjoint. Overlapping targets would trade a dead tap
   for a wrong one, which is worse. */
.navlinks a::before{content:"";position:absolute;left:-4px;right:-4px;top:-4px;bottom:-4px;}}

/* ---------- type ---------- */
h1{font-family:Fraunces,serif;font-weight:580;font-size:clamp(44px,7.4vw,92px);line-height:1.0;
letter-spacing:-.015em;color:var(--snow);}
h1 em{font-style:normal;color:var(--gold);}
h2{font-family:Fraunces,serif;font-weight:540;font-size:clamp(26px,3.6vw,36px);color:var(--snow);
margin:84px 0 8px;letter-spacing:-.01em;}
h2 a{text-decoration:none;}
.sub{color:var(--mute);font-size:15.5px;margin-bottom:26px;max-width:640px;}
.sub a{color:var(--blue);text-decoration:none;border-bottom:1px solid rgba(90,200,240,.25);}
.chip{font-family:JBMono,monospace;font-size:12px;letter-spacing:.09em;font-weight:500;}
.chip.days{color:var(--gold);}
.chip.kind{color:#758aa7;}
.who{font-family:JBMono,monospace;font-size:11.5px;letter-spacing:.09em;color:var(--mute);}

/* ---------- hero (home) ---------- */
.hero{padding:11vh 0 0;min-height:74vh;}
html.js .heroanim > *{opacity:0;transform:translateY(22px);
animation:rise .85s cubic-bezier(.2,.7,.2,1) forwards;}
html.js .heroanim > *:nth-child(2){animation-delay:.1s;}
html.js .heroanim > *:nth-child(3){animation-delay:.22s;}
html.js .heroanim > *:nth-child(4){animation-delay:.34s;}
html.js .heroanim > *:nth-child(5){animation-delay:.46s;}
@keyframes rise{to{opacity:1;transform:none;}}
.daylight{display:inline-block;font-family:JBMono,monospace;font-size:12.5px;letter-spacing:.14em;
color:var(--gold);border:1px solid rgba(255,199,44,.35);border-radius:5px;padding:8px 14px;
background:rgba(14,33,56,.55);margin-bottom:34px;position:relative;overflow:hidden;}
.daylight::after{content:"";position:absolute;inset:0;transform:translateX(-130%) skewX(-18deg);
background:linear-gradient(105deg,transparent 30%,rgba(255,218,110,.16) 50%,transparent 70%);
animation:sweep 7s ease-in-out infinite;}
@keyframes sweep{0%,72%{transform:translateX(-130%) skewX(-18deg);}
88%,100%{transform:translateX(130%) skewX(-18deg);}}
.hero h1{max-width:12ch;}
.tag{font-size:clamp(17px,2.2vw,21px);max-width:600px;margin:28px 0 0;color:var(--body);}
.herosub{margin:26px 0 10px;max-width:560px;}
.ctarow{display:flex;gap:16px;margin:40px 0 0;flex-wrap:wrap;}
.ctarow.act{margin-top:20px;}
.cta{font-family:JBMono,monospace;font-size:13px;letter-spacing:.12em;text-decoration:none;
padding:14px 22px;border-radius:6px;transition:transform .2s,box-shadow .2s,border-color .2s;
position:relative;overflow:hidden;display:inline-block;}
.cta:active{transform:translateY(0) scale(.98);}
.cta.gold{background:var(--gold);color:#241a00;font-weight:500;}
.cta.gold::after{content:"";position:absolute;inset:0;transform:translateX(-130%) skewX(-18deg);
background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.5) 50%,transparent 65%);
transition:transform .55s ease;}
.cta.gold:hover{transform:translateY(-2px);box-shadow:0 10px 34px rgba(255,199,44,.3);}
.cta.gold:hover::after{transform:translateX(130%) skewX(-18deg);}
.cta.ghost{border:1px solid var(--line);color:var(--body);}
.cta.ghost:hover{border-color:var(--blue);color:var(--snow);transform:translateY(-2px);}
.cta.sm{font-size:12px;padding:11px 18px;}
.statrow{display:flex;gap:34px;flex-wrap:wrap;margin:36px 0 0;font-family:JBMono,monospace;}
.stat .n{font-size:clamp(26px,3.4vw,38px);font-weight:500;color:var(--snow);font-variant-numeric:tabular-nums;}
.stat .n.g{color:var(--gold);text-shadow:0 0 22px rgba(255,199,44,.35);}
.stat .l{font-size:11.5px;letter-spacing:.18em;color:var(--mute);margin-top:2px;}
/* THE STAT ROW ON A PHONE. As a flex row with a 34px gap the labels are wider
   than half a 342px screen, so DECISIONS TRACKED wrapped onto a line of its own
   and left an empty cell beside a number, and the two that did pair sat under
   it. Three facts took three lines and most of a screen. A two column grid with
   the labels a shade tighter pairs the first two and drops the date underneath,
   which is the same three facts in two rows and no hole. */
@media (max-width:620px){
  .statrow{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px;margin-top:26px;}
  .stat .l{font-size:10px;letter-spacing:.11em;}
  .stat .n{font-size:clamp(22px,7vw,30px);}
}

/* ---------- latest deck ---------- */
.latest{display:grid;grid-template-columns:minmax(260px,380px) 1fr;gap:44px;align-items:center;}
.cover{border-radius:12px;border:1px solid var(--line);overflow:hidden;display:block;
transition:transform .25s,box-shadow .25s;box-shadow:0 24px 70px rgba(0,0,0,.5);}
.cover img{width:100%;height:auto;display:block;aspect-ratio:1080/1350;}
.cover:hover{transform:translateY(-4px) rotate(-.4deg);box-shadow:0 30px 80px rgba(0,0,0,.65);}
.latest h3{font-family:Fraunces,serif;font-weight:540;font-size:clamp(24px,3vw,32px);
color:var(--snow);line-height:1.15;margin:12px 0 14px;}
.latest p{font-size:16.5px;max-width:56ch;}
/* ---------- latest video ---------- */
.latestvid{display:grid;grid-template-columns:clamp(230px,30vw,320px) 1fr;gap:44px;
align-items:center;}
.vidwrap{position:relative;border-radius:16px;border:1px solid var(--line);overflow:hidden;
background:var(--panel);box-shadow:0 24px 70px rgba(0,0,0,.5);}
.vidwrap video{display:block;width:100%;aspect-ratio:9/16;height:auto;object-fit:cover;
background:var(--deep);cursor:pointer;}
.vsound{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);
display:flex;align-items:center;gap:7px;border:1px solid rgba(255,199,44,.55);
border-radius:999px;padding:8px 15px;background:rgba(2,6,15,.72);color:var(--gold);
font-family:JBMono,monospace;font-size:11px;letter-spacing:.14em;cursor:pointer;
backdrop-filter:blur(6px);white-space:nowrap;}
.vsound:hover{background:rgba(2,6,15,.9);}
.vsound.on{opacity:.55;}
/* The sound pill sits where the scrubber opens, so it steps up out of the way
   while the video is paused rather than fighting a thumb for the same strip. */
.vidwrap.paused .vsound{bottom:48px;}
.vsound{transition:bottom .18s;}
/* Same transport as the videos feed: hairline while playing, real scrubber on
   pause. The grab area only exists when paused so it never eats a tap meant
   for the video during playback. */
.hvprog{position:absolute;left:0;right:0;bottom:0;height:3px;background:rgba(255,255,255,.14);
z-index:6;touch-action:none;transition:height .16s,background-color .16s;}
.hvprog i{display:block;height:100%;width:100%;
background:linear-gradient(90deg,var(--gold),#ffda6e);
transform:scaleX(0);transform-origin:0 50%;will-change:transform;touch-action:none;}
/* touch-action is NOT an inherited property, so it has to be repeated on the
   pseudo-element and the fill. Set only on .hvprog it left the box the thumb
   actually lands on at the default 'auto', and the browser chooses the gesture
   at touchstart: about a centimetre of scrub, then the page took the rest. */
.hvprog::before{content:"";position:absolute;left:0;right:0;bottom:0;height:0;touch-action:none;}
.vidwrap.paused .hvprog::before,.vidwrap.scrubbing .hvprog::before{height:44px;}
.vidwrap.paused .hvprog,.vidwrap.scrubbing .hvprog{height:6px;background:rgba(255,255,255,.26);}
.hvknob{position:absolute;top:50%;left:0;width:15px;height:15px;margin:-7.5px 0 0 -7.5px;
border-radius:50%;background:var(--gold);box-shadow:0 0 0 5px rgba(255,199,44,.22);
opacity:0;pointer-events:none;transition:opacity .16s;}
.vidwrap.paused .hvknob,.vidwrap.scrubbing .hvknob{opacity:1;}
.hvplay{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%) scale(.8);
width:70px;height:70px;border-radius:50%;background:rgba(2,6,15,.55);border:1px solid var(--line);
display:flex;align-items:center;justify-content:center;opacity:0;pointer-events:none;
transition:opacity .2s,transform .2s;z-index:5;}
.vidwrap.paused .hvplay{opacity:1;transform:translate(-50%,-50%) scale(1);}
.hvplay svg{width:28px;height:28px;fill:var(--snow);margin-left:4px;}
.hvskip{position:absolute;top:50%;transform:translateY(-50%);width:34%;z-index:5;
pointer-events:none;display:flex;flex-direction:column;align-items:center;gap:4px;opacity:0;
transition:opacity .3s;font-family:JBMono,monospace;font-size:10px;letter-spacing:.1em;
color:var(--snow);}
.hvskip.back{left:0;} .hvskip.fwd{right:0;}
.hvskip.on{opacity:1;transition:opacity .06s;}
.hvskip svg{width:26px;height:26px;fill:var(--snow);}
.hvdl{position:absolute;right:10px;bottom:14px;width:38px;height:38px;border-radius:50%;
border:1px solid var(--line);background:rgba(2,6,15,.72);cursor:pointer;z-index:7;
display:flex;align-items:center;justify-content:center;backdrop-filter:blur(6px);
transition:bottom .18s,border-color .12s;}
.hvdl:hover{border-color:var(--gold);}
.hvdl svg{width:18px;height:18px;fill:none;stroke:var(--snow);stroke-width:1.8;
stroke-linecap:round;stroke-linejoin:round;}
.hvdl.busy{opacity:.45;}
.hvdl.toast svg{stroke:#3ce6b4;}
.vidwrap.paused .hvdl{bottom:48px;}
.latestvid h3{font-family:Fraunces,serif;font-weight:540;font-size:clamp(24px,3vw,32px);
color:var(--snow);line-height:1.15;margin:12px 0 14px;}
.latestvid p{font-size:16.5px;max-width:56ch;}
@media(max-width:720px){.latestvid{grid-template-columns:1fr;}
.vidwrap{max-width:320px;}}

/* ---------- cards (docket closing soon + archive) ---------- */
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;}
.card{display:block;background:linear-gradient(165deg,var(--panel) 0%,var(--deep) 100%);
border:1px solid var(--line);border-radius:12px;padding:22px 24px;text-decoration:none;
transition:transform .25s,border-color .25s,box-shadow .25s;}
.card:hover{transform:translateY(-3px);border-color:#2c5876;box-shadow:0 14px 40px rgba(0,0,0,.5);}
.card.a-open{border-color:rgba(255,199,44,.45);}
.card.a-open:hover{border-color:var(--gold);box-shadow:0 14px 44px rgba(255,199,44,.13);}
.cardtop{margin-bottom:14px;}
.card .big{font-family:Fraunces,serif;font-weight:560;font-size:44px;color:var(--snow);line-height:1;}
.card.a-open .big{color:var(--gold);}
.card .when{display:block;margin:8px 0 14px;}
.card h3{font-family:Manrope,sans-serif;font-weight:600;font-size:16.5px;color:var(--snow);line-height:1.3;}
.card .who{margin-top:8px;}
.badge{font-family:JBMono,monospace;font-size:11px;letter-spacing:.13em;font-weight:500;
padding:4px 10px;border-radius:4px;border:1px solid;display:inline-block;}
.b-open{color:var(--green);border-color:rgba(60,230,180,.5);background:rgba(60,230,180,.06);}
.b-indirect{color:var(--mute);border-color:rgba(141,162,190,.4);}
.b-closed{color:var(--amber);border-color:rgba(242,164,58,.5);background:rgba(242,164,58,.05);}

/* archive deck cards */
.deckgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:22px;}
.deck{background:linear-gradient(165deg,var(--panel) 0%,var(--deep) 100%);
border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;display:block;
transition:transform .25s,border-color .25s,box-shadow .25s;}
.deck:hover{transform:translateY(-4px);border-color:#2c5876;box-shadow:0 18px 54px rgba(0,0,0,.55);}
.deck img{width:100%;height:auto;display:block;border-bottom:1px solid var(--line);aspect-ratio:1080/1350;background:var(--panel);}
.deck .meta{padding:18px 20px 20px;}
.deck .meta h3{font-family:Fraunces,serif;font-weight:540;font-size:19px;color:var(--snow);line-height:1.25;}
.deck .meta .who{margin-top:10px;}

/* ---------- find in long collections ---------- */
/* Articles and sources run for tens of thousands of pixels on a phone. This
   stays under the site header while the reader searches, then filters the
   already-public markup locally: no request, tracking call or database. */
.collection-filter{position:relative;}
.collection-filter ol.claims li{min-width:0;}
/* Source URLs are evidence, so keep the complete address visible. At the
   320px phone floor, long path segments must wrap instead of widening the
   whole archive hundreds of pixels beyond the viewport. */
.collection-filter ol.claims a.proselink{overflow-wrap:anywhere;word-break:break-word;}
.findbar{position:sticky;top:86px;z-index:45;display:grid;
grid-template-columns:auto minmax(180px,1fr) auto;align-items:center;gap:12px;
margin:32px 0 22px;padding:10px 12px;border:1px solid rgba(44,88,118,.72);
border-radius:16px;background:rgba(5,11,22,.9);box-shadow:0 14px 38px rgba(0,0,0,.35);
backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);}
.findlabel{font-family:JBMono,ui-monospace,monospace;font-size:10px;letter-spacing:.15em;
color:var(--gold);white-space:nowrap;}
.findfield{min-width:0;position:relative;display:flex;align-items:center;}
.findfield::before{content:"";position:absolute;left:14px;width:10px;height:10px;
border:1.5px solid var(--mute);border-radius:50%;pointer-events:none;}
.findfield::after{content:"";position:absolute;left:24px;top:23px;width:5px;height:1.5px;
background:var(--mute);transform:rotate(45deg);transform-origin:left;pointer-events:none;}
.findfield input{width:100%;height:44px;padding:0 48px 0 36px;border:1px solid var(--line);
border-radius:11px;background:rgba(255,255,255,.035);color:var(--snow);
font:400 16px/1.2 Manrope,system-ui,sans-serif;transition:border-color .2s,background .2s;}
.findfield input::placeholder{color:#728aad;}
.findfield input:focus{outline:none;border-color:rgba(255,199,44,.65);
background:rgba(255,255,255,.052);}
.findfield input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none;}
.findclear{position:absolute;right:2px;display:grid;place-items:center;width:40px;height:40px;
border:0;background:none;color:var(--mute);font:500 16px/1 JBMono,monospace;
cursor:pointer;border-radius:9px;touch-action:manipulation;}
.findclear:hover{color:var(--gold);}
.findclear[hidden]{display:none;}
.findstatus{font:400 10px/1.3 JBMono,ui-monospace,monospace;letter-spacing:.1em;
color:var(--mute);white-space:nowrap;font-variant-numeric:tabular-nums;}
.findempty{padding:54px 18px;margin:20px 0;border:1px dashed var(--line);border-radius:14px;
text-align:center;color:var(--mute);font-size:15px;}
.findempty[hidden],[data-filter-item][hidden]{display:none;}

/* ---------- docket items ---------- */
.item{display:flex;gap:26px;background:linear-gradient(170deg,var(--panel) 0%,var(--deep) 88%);
border:1px solid var(--line);border-radius:14px;padding:30px 32px;margin-bottom:18px;
scroll-margin-top:96px;transition:border-color .3s,box-shadow .3s;}
.item:target{border-color:var(--gold);
box-shadow:0 0 0 1px rgba(255,199,44,.3),0 18px 70px rgba(0,0,0,.5);}
.item.a-open{border-color:rgba(255,199,44,.4);
box-shadow:0 0 0 1px rgba(255,199,44,.08),0 18px 60px rgba(0,0,0,.35);}
.doorcol{flex:none;display:flex;flex-direction:column;align-items:center;gap:10px;padding-top:4px;}
.door{width:44px;height:56px;}
.item.a-open .door{filter:drop-shadow(0 0 10px rgba(255,199,44,.45));}
.doorcol .num{font-family:JBMono,monospace;font-size:12px;color:#728aad;letter-spacing:.1em;}
.item .body{min-width:0;flex:1;}
.item .top{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:14px;}
.item h3{font-family:Fraunces,serif;font-weight:540;font-size:clamp(22px,2.8vw,28px);
color:var(--snow);line-height:1.18;margin-bottom:8px;}
.item p{margin:12px 0;font-size:16px;max-width:70ch;}
.access{font-size:14.5px;color:var(--mute);border-left:2px solid var(--gold);
padding:2px 0 2px 14px;margin:14px 0;max-width:64ch;}
.item.a-indirect .access,.item.a-closed .access{border-left-color:var(--line);}
.srcs{font-size:13.5px;color:var(--mute);margin-top:14px;}
.srcs a{color:var(--blue);text-decoration:none;border-bottom:1px solid rgba(90,200,240,.25);}
.srcs a:hover{border-bottom-color:var(--blue);}
.hist{font-size:12.5px;color:#728aad;margin-top:10px;font-family:JBMono,monospace;letter-spacing:.02em;}
.rail{display:flex;margin:22px 0 4px;position:relative;}
.rail::before{content:"";position:absolute;left:0;right:0;top:5px;height:1.5px;
background:linear-gradient(90deg,var(--line) 0%,#2c5876 100%);}
.rail.solo::before{display:none;}
.stop{flex:1;min-width:0;position:relative;padding:16px 14px 0 0;}
.stop .dot{position:absolute;top:0;left:0;width:11px;height:11px;border-radius:50%;
background:var(--deep);border:2px solid #3a5f84;}
.stop.future .dot{border-color:var(--gold);box-shadow:0 0 10px rgba(255,199,44,.5);}
.stop .d{display:block;font-family:JBMono,monospace;font-size:12px;font-weight:500;
letter-spacing:.08em;color:#728aad;}
.stop.future .d{color:var(--gold);}
.stop .l{display:block;font-size:12.5px;color:var(--mute);line-height:1.35;margin-top:3px;max-width:24ch;}
.stop.future .l{color:var(--body);}
/* the TODAY tick on a timeline */
.stop.now{flex:0 0 auto;padding-right:26px;}
.stop.now .dot{width:9px;height:9px;top:1px;background:var(--gold);border-color:var(--gold);
box-shadow:0 0 12px rgba(255,199,44,.85);animation:heartbeat 2.4s ease-in-out infinite;}
.stop.now .d{color:var(--gold);letter-spacing:.2em;}
@keyframes heartbeat{0%,100%{box-shadow:0 0 6px rgba(255,199,44,.5);}
50%{box-shadow:0 0 16px rgba(255,199,44,.95);}}

/* ---------- map ---------- */
.maphero{margin:44px -24px 0;padding:10px 24px 6px;position:relative;}
.maphero svg{width:100%;height:auto;display:block;}
.maphero a{cursor:pointer;}
.maphero a circle{transition:stroke-width .2s;}
.maphero a:hover circle{stroke-width:4;}
.pinnum{font-family:JBMono,monospace;font-size:13.5px;font-weight:500;}

.mapcap{display:flex;gap:10px 26px;flex-wrap:wrap;padding:14px 2px 0;}
.mapkey{display:flex;align-items:center;gap:9px;font-family:JBMono,monospace;font-size:12.5px;
letter-spacing:.05em;color:var(--mute);text-decoration:none;transition:color .2s;}
.mapkey:hover{color:var(--snow);}
.mapkey b{font-weight:500;border:1.5px solid;border-radius:50%;width:21px;height:21px;flex:none;
text-align:center;line-height:19px;background:var(--deep);}
.k-open{color:var(--green);border-color:var(--green);}
.k-indirect{color:var(--mute);border-color:var(--mute);}
.k-closed{color:var(--amber);border-color:var(--amber);}

/* ---------- deck detail gallery ---------- */
.gallery{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;
padding:8px 4px 20px;scrollbar-width:thin;scrollbar-color:var(--line) transparent;}
.gallery img{width:min(74vw,430px);height:auto;border-radius:10px;border:1px solid var(--line);
scroll-snap-align:center;flex:none;box-shadow:0 16px 46px rgba(0,0,0,.45);
transition:transform .25s,border-color .25s;}
html.js .gallery img{cursor:zoom-in;}
html.js .gallery img:hover{transform:translateY(-3px);border-color:#2c5876;}
.galhint{font-family:JBMono,monospace;font-size:11.5px;letter-spacing:.14em;color:#728aad;margin:4px 0 0;}
.galbar{display:none;align-items:center;gap:16px;margin-top:6px;font-family:JBMono,monospace;}
html.js .galbar{display:flex;}
.galbar .count{font-size:13px;letter-spacing:.18em;color:var(--mute);font-variant-numeric:tabular-nums;min-width:76px;}
.galbtn{width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:rgba(10,22,38,.7);
color:var(--body);cursor:pointer;display:inline-flex;align-items:center;justify-content:center;
transition:border-color .2s,color .2s,transform .2s;}
.galbtn:hover{border-color:var(--gold);color:var(--gold);transform:translateY(-2px);}
.galbtn svg{width:16px;height:16px;}
pre.copy{white-space:pre-wrap;background:var(--panel);border:1px solid var(--line);
padding:22px 24px;border-radius:10px;font-family:JBMono,monospace;font-size:13.5px;
line-height:1.7;color:var(--body);overflow-x:auto;}

/* ---------- lightbox ---------- */
.lightbox{border:none;background:transparent;padding:0;max-width:none;max-height:none;
width:100vw;height:100dvh;display:none;align-items:center;justify-content:center;}
.lightbox[open]{display:flex;}
.lightbox::backdrop{background:rgba(2,6,15,.93);backdrop-filter:blur(8px);}
.lightbox img{max-height:86dvh;max-width:92vw;width:auto;border-radius:10px;
border:1px solid var(--line);box-shadow:0 30px 110px rgba(0,0,0,.8);}
.lightbox .lbbar{position:fixed;top:18px;left:0;right:0;display:flex;align-items:center;
justify-content:center;gap:18px;font-family:JBMono,monospace;color:var(--mute);}
.lightbox .lbbar .count{font-size:13px;letter-spacing:.2em;font-variant-numeric:tabular-nums;}
.lightbox .lbclose{position:fixed;top:16px;right:20px;}
.lightbox .lbprev{position:fixed;left:20px;top:50%;transform:translateY(-50%);}
.lightbox .lbnext{position:fixed;right:20px;top:50%;transform:translateY(-50%);}

/* ---------- how it works ---------- */
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;}
.step{background:linear-gradient(165deg,var(--panel) 0%,var(--deep) 100%);
border:1px solid var(--line);border-radius:12px;padding:24px 26px;min-width:0;}
.step .k{font-family:JBMono,monospace;font-size:12px;letter-spacing:.16em;color:var(--gold);}
.step h3{font-family:Fraunces,serif;font-weight:540;font-size:21px;color:var(--snow);margin:10px 0 8px;}
.step p{font-size:14.5px;color:var(--mute);}

/* ---------- prose (about) ---------- */
.prose{max-width:660px;font-size:17px;}
.prose p{margin:18px 0;}
/* Small generated spot illustrations, kept beside the copy and out of the
   reporting, charts and controls. Intrinsic image dimensions reserve space. */
.editorial-row{display:grid;grid-template-columns:minmax(0,660px) minmax(0,1fr);
gap:40px;align-items:center;}
.editorial-art{display:block;width:100%;height:auto;max-width:340px;
justify-self:center;opacity:.72;pointer-events:none;user-select:none;}
.home-intro{margin-top:84px;}
.home-intro h2{margin-top:0;}
.item.field-study{display:grid;grid-template-columns:minmax(0,1fr) 240px;
align-items:center;gap:32px;}
.field-study .editorial-art{max-width:240px;opacity:.58;}
@media(max-width:1000px){
  .editorial-row{grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:24px;}
  .item.field-study{grid-template-columns:minmax(0,1fr) 180px;gap:24px;}
}
@media(max-width:720px){
  .editorial-row,.item.field-study{display:block;}
  .editorial-row > .editorial-art{width:180px;margin:0 0 -44px auto;opacity:.64;}
  .home-intro > .editorial-art{width:144px;margin-top:4px;}
  .field-study > .editorial-art{width:132px;margin:12px 0 0 auto;opacity:.56;}
}
@media print, (forced-colors:active){.editorial-art{display:none;}}
/* a.proselink is for an inline link OUTSIDE a .prose block. The base rule is
   a{color:inherit} with no decoration reset, so a bare anchor in a plain
   paragraph falls back to the browser's underline and the paragraph's colour,
   which is the one link on the site that did not look like the others. */
.prose a,a.proselink{color:var(--blue);text-decoration:none;
border-bottom:1px solid rgba(90,200,240,.25);}

/* ---------- the article, and the verification record under it ---------- */
/* The deck says it in pictures. This says it in text, so a reader on a screen
   reader, a search crawler and an answer engine all get the same story. */
.article .sl{margin:26px 0 0;padding:0 0 0 46px;position:relative;}
.article .sn{position:absolute;left:0;top:3px;font-family:JBMono,monospace;font-size:12px;
letter-spacing:.1em;color:#41546f;}
.article h3{font-size:19px;line-height:1.35;margin:0 0 6px;font-weight:600;}
.article p{margin:0;color:#b9c8dc;}
/* A figure that links to the document proving it. The gold underline is the
   primary-document tell, so a reader can see at a glance how much of a deck
   rests on filings rather than on somebody else's write-up. */
a.cite{color:inherit;text-decoration:none;border-bottom:1px dashed rgba(90,200,240,.5);}
a.cite.primary{border-bottom:1px solid var(--gold);}
a.cite:hover{background:rgba(90,200,240,.1);}
ol.claims{list-style:none;margin:18px 0 0;padding:0;max-width:760px;counter-reset:c;}
ol.claims li{counter-increment:c;position:relative;padding:14px 0 14px 46px;
border-top:1px solid var(--line);}
ol.claims li::before{content:counter(c,decimal-leading-zero);position:absolute;left:0;top:16px;
font-family:JBMono,monospace;font-size:11px;color:#41546f;}
ol.claims p{margin:0 0 7px;font-size:15.5px;line-height:1.5;color:#c6d4e6;}
.cmeta{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;
font-family:JBMono,monospace;font-size:11px;letter-spacing:.08em;}
.cmeta .k{color:#41546f;}
.cmeta .k.p{color:var(--gold);}
.cmeta a.src{color:var(--blue);text-decoration:none;border-bottom:1px solid rgba(90,200,240,.3);}
.cmeta .d{color:#41546f;}
@media(max-width:560px){.article .sl{padding-left:32px;}ol.claims li{padding-left:34px;}}

/* ---------- the article page, set for reading (owner, December 5th, 2026) ----------
   One column, a measure of about 65 characters, a size a phone can read without
   zooming, and generous space between paragraphs. Body copy is lighter than the
   house grey so it holds up against the night background, and nothing a reader is
   meant to read fades in. */
.arthead{min-height:auto;padding-top:9vh;max-width:46rem;}
.arthead h1{font-size:clamp(34px,5.4vw,58px);line-height:1.06;margin-top:14px;max-width:22ch;
text-wrap:balance;letter-spacing:-.015em;}
.arthead .tag{max-width:36rem;color:#d4dfee;text-wrap:pretty;}
.arthead .byline{font-family:JBMono,monospace;font-size:12px;letter-spacing:.09em;margin:22px 0 0;}
.arthead .byline a{color:#9fb3cf;text-decoration:none;border-bottom:1px solid rgba(159,179,207,.35);}
.arthead .byline a:hover{color:var(--snow);}
.read{max-width:36rem;margin:46px 0 8px;font-size:clamp(17.5px,1.6vw,19px);
line-height:1.75;color:#d8e3f1;}
.read p{margin:0 0 1.15em;text-wrap:pretty;}
.read .lede{font-family:Fraunces,Georgia,serif;font-weight:460;font-size:1.3em;
line-height:1.4;color:var(--snow);margin-bottom:.95em;}
.read .openq{margin-top:1.6em;padding:2px 0 2px 18px;border-left:2px solid var(--gold);
font-family:Fraunces,Georgia,serif;font-style:italic;font-size:1.08em;color:var(--snow);}
.art h2{margin-top:64px;}
.art .galhint{margin-bottom:6px;}
.proof{max-width:40rem;margin-top:16px;border-top:1px solid var(--line);
border-bottom:1px solid var(--line);}
.proof summary{list-style:none;cursor:pointer;display:flex;align-items:center;
justify-content:space-between;gap:16px;padding:18px 2px;color:var(--snow);
font-size:17px;font-weight:600;touch-action:manipulation;}
.proof summary::-webkit-details-marker{display:none;}
.proof .pfo{flex:none;width:30px;height:30px;border-radius:50%;
border:1px solid var(--line);position:relative;transition:transform .2s ease;}
.proof .pfo::before,.proof .pfo::after{content:"";position:absolute;left:50%;top:50%;
width:11px;height:1.6px;background:var(--gold);transform:translate(-50%,-50%);}
.proof .pfo::after{transform:translate(-50%,-50%) rotate(90deg);transition:transform .2s ease;}
.proof[open] .pfo::after{transform:translate(-50%,-50%);}
.proof summary:hover .pfo{border-color:rgba(255,199,44,.55);}
.pfnote{font-size:14.5px;color:var(--mute);margin:0 0 8px;}
.pfsrc{padding:18px 0 14px;border-top:1px solid var(--line);}
.pfsrc .cmeta{margin-bottom:4px;}
.pfsrc h3{font-family:Manrope,system-ui,sans-serif;font-size:16px;font-weight:600;
line-height:1.4;margin:0 0 8px;}
.pfsrc h3 a.src{color:var(--blue);text-decoration:none;
border-bottom:1px dotted rgba(90,200,240,.55);}
.pfsrc h3 a.src:hover{border-bottom-style:solid;}
.pfsrc ul{list-style:none;margin:0;padding:0;}
.pfsrc li{position:relative;padding:5px 0 5px 18px;font-size:15.5px;line-height:1.55;
color:#c6d4e6;}
.pfsrc li::before{content:"";position:absolute;left:2px;top:.95em;width:5px;height:5px;
border-radius:50%;background:#41546f;}
.pfsrc li:target{color:var(--snow);}
.pfsrc li:target::before{background:var(--gold);}
@media(max-width:560px){.read{margin-top:34px;}.art h2{margin-top:52px;}
.proof summary{font-size:16px;}}
@media print{.proof .pfo{display:none;}}

/* ---------- subscribe ---------- */
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
.subscribe{display:flex;gap:12px;flex-wrap:wrap;max-width:560px;}
.subscribe input[type=email],.subscribe input[type=text]{flex:1;min-width:230px;background:rgba(10,22,38,.85);
border:1px solid var(--line);border-radius:6px;padding:13px 16px;color:var(--snow);
font-family:JBMono,monospace;font-size:13.5px;letter-spacing:.03em;transition:border-color .2s;}
.subscribe input[type=email]::placeholder,.subscribe input[type=text]::placeholder{color:#728aad;}
.subscribe input[type=email]:focus,.subscribe input[type=text]:focus{border-color:var(--gold);outline:none;}
.subscribe .cta{border:none;cursor:pointer;font-family:JBMono,monospace;}
.confirmnote{font-size:13px;opacity:.8;margin-top:10px;max-width:560px;}
.fineprint{font-family:JBMono,monospace;font-size:11px;color:#728bac;
letter-spacing:.08em;margin-top:14px;}
.fineprint a{color:var(--mute);text-decoration:none;border-bottom:1px solid rgba(141,162,190,.3);}
.fineprint a:hover{color:var(--snow);}

/* ---------- lead form (services) ---------- */
.leadform{max-width:640px;}
.leadform label{display:block;font-family:JBMono,monospace;font-size:11.5px;
letter-spacing:.14em;color:var(--mute);margin:16px 0 0;text-transform:uppercase;}
.leadform .lf-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 16px;}
.leadform input[type=text],.leadform input[type=email],.leadform textarea,.leadform select{
display:block;width:100%;margin-top:7px;background:rgba(10,22,38,.85);
border:1px solid var(--line);border-radius:6px;padding:12px 14px;color:var(--snow);
font-family:Manrope,system-ui,sans-serif;font-size:15px;transition:border-color .2s;}
.leadform textarea{resize:vertical;min-height:76px;}
.leadform input:focus,.leadform textarea:focus,.leadform select:focus{
border-color:var(--gold);outline:none;}
.leadform ::placeholder{color:#728aad;}
.leadform select{color:var(--body);}
.leadform .ctarow{margin-top:28px;}
.leadform .cta{border:none;cursor:pointer;font-family:JBMono,monospace;}

/* ---------- footer ---------- */
.about-line{border-top:1px solid var(--line);margin-top:90px;padding-top:34px;font-size:15px;
color:var(--mute);max-width:660px;}
footer{margin-top:70px;border-top:1px solid var(--line);padding-top:30px;}
.foot-grid{display:flex;gap:20px 40px;align-items:flex-start;flex-wrap:wrap;}
.foot-brand{display:flex;align-items:center;gap:12px;font-family:JBMono,monospace;
font-size:13px;letter-spacing:.22em;color:var(--snow);}
.foot-brand .polaris{width:15px;height:15px;}
.foot-brand .akmark{width:26px;height:26px;}
.foot-links{margin-left:auto;display:flex;gap:22px;font-family:JBMono,monospace;
font-size:11.5px;letter-spacing:.14em;}
.foot-links a{color:var(--mute);text-decoration:none;transition:color .2s;}
.foot-links a:hover{color:var(--gold);}
.socials{display:flex;gap:12px;margin-top:22px;flex-wrap:wrap;}
.socials a{display:flex;width:40px;height:40px;align-items:center;justify-content:center;
border:1px solid var(--line);border-radius:11px;transition:transform .2s,border-color .2s,
box-shadow .2s;}
.socials svg{width:17px;height:17px;fill:var(--mute);transition:fill .2s;}
.socials a:hover{transform:translateY(-3px);border-color:rgba(255,199,44,.6);
box-shadow:0 8px 22px rgba(0,0,0,.4);}
.socials a:hover svg{fill:var(--gold);}
.foot-line{margin-top:18px;font-family:JBMono,monospace;font-size:11px;color:#728bac;
letter-spacing:.14em;line-height:2;}
.foot-line a{color:var(--mute);text-decoration:none;border-bottom:1px solid rgba(255,199,44,.35);
transition:color .2s,border-color .2s;}
.foot-line a:hover{color:var(--gold);border-color:var(--gold);}
.foot-tg{font-size:12.5px;}
.foot-tg a{color:var(--snow);}
.tgnote{margin-top:14px;}

/* ---------- reveals: IO-driven, no-JS users see everything ---------- */
html.js [data-reveal]{opacity:0;transform:translateY(18px);transition:opacity .7s ease,transform .7s ease;}
html.js [data-reveal].in{opacity:1;transform:none;}
html.reveal-fallback [data-reveal]{opacity:1;transform:none;}
@media (max-width:720px){
  html{scroll-padding-top:76px;}
  .item{flex-direction:column;gap:16px;padding:24px 20px;}
  .doorcol{flex-direction:row;}
  .rail{flex-direction:column;gap:14px;}
  .leadform .lf-grid{grid-template-columns:1fr;}
  .rail::before{left:5px;right:auto;top:0;bottom:0;width:1.5px;height:auto;}
  .stop{padding:0 0 0 26px;}
  .stop.now{padding:0 0 0 26px;}
  /* The compact phone header leaves the map almost twice as much vertical
     room as the former two-row, 146px nav. Keep this margin intentionally
     small so the state starts where the reader expects it. */
  .maphero{margin:12px -12px 0;padding:0 12px;}
  .latest{grid-template-columns:1fr;}
  .findbar{top:72px;grid-template-columns:minmax(0,1fr) auto;gap:8px;
  margin:24px -3px 18px;padding:8px;border-radius:14px;}
  .findlabel{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
  .findstatus{font-size:9px;letter-spacing:.06em;}
  .flagsky{right:-4vw;top:2vh;width:70vw;opacity:.8;}
  .topnav{min-height:64px;padding:9px 0;flex-wrap:nowrap;gap:12px;}
  .topnav::before{opacity:1;background:rgba(2,6,15,.965);}
  .wordmark{font-size:14px;letter-spacing:.2em;}
  .wordmark .akmark{width:28px;height:28px;}
  html.js .navtoggle{margin-left:auto;display:inline-flex;align-items:center;justify-content:center;
  gap:9px;min-width:78px;height:46px;padding:0 12px;border:1px solid var(--line);
  border-radius:999px;background:rgba(255,255,255,.035);color:var(--snow);
  font:500 10px/1 JBMono,monospace;letter-spacing:.12em;cursor:pointer;
  touch-action:manipulation;-webkit-tap-highlight-color:transparent;
  transition:border-color .2s,background .2s,transform .15s;}
  html.js .navtoggle:active{transform:scale(.97);}
  html.js .navtoggle:focus-visible{outline-offset:1px;}
  .navtoggle-copy b{display:none;font:inherit;}
  .navtoggle-icon{position:relative;width:15px;height:12px;display:block;}
  .navtoggle-icon i{position:absolute;left:0;width:15px;height:1.5px;border-radius:2px;
  background:var(--gold);transform-origin:center;transition:top .22s,transform .22s;}
  .navtoggle-icon i:first-child{top:2px;}
  .navtoggle-icon i:last-child{top:9px;}
  .topnav.menuopen .navtoggle{border-color:rgba(255,199,44,.55);
  background:rgba(255,199,44,.08);}
  .topnav.menuopen .navtoggle-copy span{display:none;}
  .topnav.menuopen .navtoggle-copy b{display:inline;}
  .topnav.menuopen .navtoggle-icon i:first-child,
  .topnav.menuopen .navtoggle-icon i:last-child{top:5px;transform:rotate(45deg);}
  .topnav.menuopen .navtoggle-icon i:last-child{transform:rotate(-45deg);}
  html.js .navlinks{position:absolute;top:100%;left:50%;width:100vw;margin:0;
  display:grid;grid-template-columns:1fr 1fr;gap:7px;padding:10px 12px 14px;
  background:rgba(2,6,15,.985);border-bottom:1px solid var(--line);
  box-shadow:0 24px 54px rgba(0,0,0,.5);opacity:0;visibility:hidden;
  pointer-events:none;clip-path:inset(0 0 100% 0);transform:translate(-50%,-8px);
  transition:opacity .2s,transform .24s cubic-bezier(.22,1,.36,1),
  clip-path .24s cubic-bezier(.22,1,.36,1),visibility 0s linear .24s;}
  html.js .topnav.menuopen .navlinks{opacity:1;visibility:visible;pointer-events:auto;
  clip-path:inset(0);transform:translate(-50%,0);transition-delay:0s;}
  html.js .navlinks a{display:flex;align-items:center;min-height:46px;padding:0 13px;
  border:1px solid rgba(28,51,80,.78);border-radius:11px;background:rgba(255,255,255,.022);
  font-size:11px;letter-spacing:.12em;}
  html.js .navlinks a::before{display:none;}
  html.js .navlinks a::after{left:13px;right:calc(100% - 13px);bottom:8px;}
  html.js .navlinks a.on{border-color:rgba(255,199,44,.35);
  background:linear-gradient(135deg,rgba(255,199,44,.09),rgba(255,255,255,.018));}
  html.js .navlinks a.on::after{right:13px;}
  .lightbox .lbprev{left:8px;}
  .lightbox .lbnext{right:8px;}
  .leadform input[type=text],.leadform input[type=email],.leadform textarea,
  .leadform select,.subscribe input[type=email],.subscribe input[type=text]{font-size:16px;}
  .foot-links{margin-left:0;flex-wrap:wrap;gap:4px 16px;}
  .foot-links a{display:inline-flex;align-items:center;min-height:44px;}
  .socials a{width:44px;height:44px;}
}
@media (prefers-reduced-motion:reduce){
  .veil,.fstar,.curtain,.meteor,.daylight::after,.stop.now .dot{animation:none;}
  html.js .heroanim > *{animation:none;opacity:1;transform:none;}
  .cta.gold::after{display:none;}
  html.js [data-reveal]{opacity:1;transform:none;transition:none;animation:none;}
  html{scroll-behavior:auto;}
  body::before{display:none;}
}
"""

# The deployed Worker behind the two paid lanes. The written answer, which is
# what SUBMITTING a question does on either page, and the archive search, which
# is still a button under a no-match. While this is empty neither renders at
# all, so a half-finished setup shows the docket exactly as it looks today
# rather than a form that fails when someone uses it. The engine under the
# field does not depend on this and never did, which is why typing still works
# and still costs nothing with this unset.
#
# THE DEFAULT IS THE REAL URL, ON PURPOSE. docs/ is committed, not built in CI,
# and the routine rebuilds and commits it every run. A deploy-time variable
# would mean tomorrow's run rebuilt the page without it and silently took the
# buttons back off, with nothing to say so. Living here, every build has it.
# The environment still wins, so a one-off build can point at a staging worker
# without editing anything. See workers/ask/README.md.
#
# rstrip because the dashboard hands out the URL with a trailing slash and the
# page appends "/answer" to it.
ASK_ENDPOINT = os.environ.get(
    "ASK_ENDPOINT", "https://alaskaai-ask.talon-sturgill.workers.dev").rstrip("/")

# The same Turnstile widget the scanner uses. A sitekey is per domain and
# public by design, so one widget covers both forms and there is nothing to
# keep in sync. The matching secret goes to the worker, not here.
TS_SITEKEY = os.environ.get("TS_SITEKEY", "0x4AAAAAAD7e1lYKOUSxa5sV")

ASK_CSS = """
/* THE ASK BOX.
   Twenty tracked decisions live in the page as structured data, so a question
   is answered in the same frame the key was pressed. No request, no spinner,
   no model. That is what the design has to communicate, because a reader who
   thinks something is being sent somewhere waits for it. Hence the command
   palette shape, the count that moves while you type, the meter that narrows
   under the field, and an answer that is never preceded by a loading state. */
.qagent{position:relative;}
.qagentbar{display:none;}
.qbox{max-width:820px;margin:48px auto 0;position:relative;}
/* THE GLOW.
   A gold bloom behind the field, so the box lifts off the page instead of
   sitting flat on it. It is a blurred radial rather than a box-shadow because
   a shadow traces the rectangle and reads as a border; this reads as light.
   It sits on .qbox and not on .qshell because the shell sets isolation:isolate
   for its rotating ring, and anything drawn inside that stacking context is
   clipped to the shell's own box, which is exactly where a glow must NOT stop.
   Budgeted: .13 at rest and .24 on focus, landed by looking at both. At .07
   it was invisible and did not do the job; much past .24 and the gold stops
   being a control lifting off the page and becomes the page shouting, which
   brand.yaml's "appears deliberately" rules out. */
.qbox::before{content:"";position:absolute;z-index:-1;pointer-events:none;
left:6%;right:6%;top:-14px;height:120px;
background:radial-gradient(60% 100% at 50% 50%,
  rgba(255,199,44,.42),rgba(255,199,44,.10) 55%,transparent 76%);
filter:blur(34px);opacity:.13;transition:opacity .3s ease;}
.qbox.on::before{opacity:.24;}
@media (prefers-reduced-motion:reduce){.qbox::before{transition:none;}}

/* The shell. A ring of light that only exists while the box has focus, so
   the resting state stays quiet and the active state is unmistakable. */
@property --qa{syntax:"<angle>";inherits:false;initial-value:0deg;}
.qshell{position:relative;border-radius:20px;isolation:isolate;
background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.014));
border:1px solid var(--line);
box-shadow:0 24px 60px -34px rgba(0,0,0,.9), inset 0 1px 0 rgba(255,255,255,.05);
transition:border-color .24s ease, box-shadow .24s ease, transform .24s ease;}
.qshell::before{content:"";position:absolute;inset:-1px;border-radius:21px;padding:1px;
background:conic-gradient(from var(--qa,0deg),transparent 0 52%,
  rgba(255,199,44,.9) 68%,rgba(90,200,240,.75) 80%,transparent 90%);
-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);
-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);
mask-composite:exclude;opacity:0;transition:opacity .32s ease;pointer-events:none;}
.qbox.on .qshell{border-color:rgba(255,199,44,.3);transform:translateY(-1px);
box-shadow:0 32px 74px -34px rgba(0,0,0,.95),
            0 0 0 5px rgba(255,199,44,.055),
            inset 0 1px 0 rgba(255,255,255,.08);}
.qbox.on .qshell::before{opacity:1;animation:qspin 4.6s linear infinite;}
@keyframes qspin{to{--qa:360deg;}}

.qfield{display:flex;align-items:center;gap:13px;padding:18px 19px;}
.qicon{width:19px;height:19px;flex:none;color:var(--mute);transition:color .24s ease;}
.qbox.on .qicon{color:var(--gold);}
/* The field and its ghost sit in one box with identical metrics, so the
   completion always starts exactly where the typing stopped. Nothing is
   measured, which is why it cannot drift. */
.qinput{position:relative;flex:1;min-width:0;display:flex;}
.qghost{position:absolute;inset:0;display:flex;align-items:center;white-space:pre;
overflow:hidden;font-family:inherit;font-size:17px;line-height:1.4;
letter-spacing:-.01em;pointer-events:none;user-select:none;}
#qgt{color:transparent;}
#qgr{color:var(--mute);opacity:.5;}
#qq{position:relative;flex:1;min-width:0;background:none;border:0;outline:none;
color:var(--snow);font-size:17px;line-height:1.4;font-family:inherit;letter-spacing:-.01em;
text-overflow:ellipsis;}
/* A placeholder longer than the field is cut at whatever character the box
   ends on, which on a 390px phone read "Ask the record, then keep ask". An
   ellipsis makes the truncation legible instead of looking like broken copy. */
#qq::placeholder{color:var(--mute);opacity:.72;text-overflow:ellipsis;}
/* The submit button. This used to be a CTRL K hint, which told a desktop
   reader a shortcut and told a phone reader nothing, because it hid itself on
   touch. So the box had no visible way to submit on the device most people
   read it from, and pressing Enter did nothing unless a result had already
   been arrow-selected. Now there is one obvious target, always present, and
   it does the same thing Enter does. 44px is the minimum touch target. */
.qgo{flex:none;width:44px;height:44px;display:flex;align-items:center;
justify-content:center;border-radius:50%;cursor:pointer;
background:rgba(255,199,44,.1);border:1px solid rgba(255,199,44,.38);
color:var(--gold);touch-action:manipulation;-webkit-tap-highlight-color:transparent;
transition:background .18s ease,border-color .18s ease,transform .12s ease;}
.qgo svg{width:20px;height:20px;display:block;}
.qgo:hover{background:rgba(255,199,44,.2);border-color:var(--gold);}
.qgo:active{transform:scale(.93);}
.qgo.busy{opacity:.5;cursor:default;}
/* qgospin, NOT qspin. @keyframes share one namespace across the document, so
   naming this qspin redefined the search shell's rotating border above, which
   animates a gradient angle rather than a transform. The border stopped
   sweeping and started physically spinning. Keyframe names are global; treat
   them like it. */
.qgo.busy svg{animation:qgospin 1s linear infinite;}
@keyframes qgospin{to{transform:rotate(360deg);}}
@media (prefers-reduced-motion:reduce){.qgo.busy svg{animation:none;}}
.qgo:focus-visible{outline:2px solid var(--gold);outline-offset:2px;}

/* The live readout. It moves on every keystroke, which is the whole point.
   The reader watches twenty become three and understands that nothing was
   sent anywhere. */
.qcount{position:absolute;right:2px;top:-27px;font-family:JBMono,ui-monospace,monospace;
font-size:11px;letter-spacing:.14em;color:var(--mute);
opacity:0;transition:opacity .25s ease;}
.qbox.on .qcount{opacity:1;}
.qrail{position:absolute;left:14px;right:14px;bottom:0;height:1px;overflow:hidden;
opacity:0;transition:opacity .3s ease;}
.qbox.on .qrail{opacity:.7;}
.qmeter{height:100%;transform-origin:0 50%;transform:scaleX(1);
background:linear-gradient(90deg,var(--gold),rgba(255,199,44,.35) 55%,transparent);
transition:transform .4s cubic-bezier(.22,1,.36,1);}

/* THE ANSWER. The reason this is not a search box. A question about a field
   gets that field, in a block that says which field it is, so nothing has to
   be glued grammatically onto the record's own prose and nothing can read as
   a claim the record does not make. */
.qans{position:relative;border-radius:16px;padding:21px 23px 19px;margin-bottom:13px;
background:linear-gradient(158deg,rgba(255,199,44,.055),rgba(255,255,255,.012) 58%);
border:1px solid rgba(255,199,44,.17);overflow:hidden;
animation:qrise .36s cubic-bezier(.22,1,.36,1) both;}
.qans::after{content:"";position:absolute;inset:0;pointer-events:none;
background:radial-gradient(700px 190px at 6% -50%,rgba(255,199,44,.13),transparent 70%);}
.qkick{position:relative;z-index:1;display:flex;align-items:center;gap:10px;
font-family:JBMono,ui-monospace,monospace;font-size:10.5px;letter-spacing:.17em;
color:var(--gold);margin-bottom:11px;}
.qkick::after{content:"";flex:1;height:1px;
background:linear-gradient(90deg,rgba(255,199,44,.34),transparent);}
/* Every answer has an address. The control is quiet until the answer is
   worth passing on, which is the moment a reader reaches for it. */
.qshare{flex:none;order:9;background:none;border:1px solid var(--line);
color:var(--mute);border-radius:999px;padding:4px 10px;cursor:pointer;
font-family:inherit;font-size:9.5px;letter-spacing:.14em;
opacity:.6;transition:opacity .2s ease,border-color .2s ease,color .2s ease;}
.qans:hover .qshare,.qshare:focus-visible{opacity:1;}
.qshare:hover{border-color:rgba(255,199,44,.45);color:var(--gold);outline:none;}
.qbig{position:relative;z-index:1;font-family:Fraunces,serif;font-weight:520;
font-size:clamp(19px,2.3vw,25px);line-height:1.4;color:var(--snow);
letter-spacing:-.012em;margin:0;}
.qsub{position:relative;z-index:1;font-size:13.5px;color:var(--mute);
line-height:1.6;margin:11px 0 0;}
.qfix{position:relative;z-index:1;font-family:JBMono,ui-monospace,monospace;
font-size:10.5px;letter-spacing:.05em;color:var(--mute);margin:9px 0 0;}
.qfix b{color:var(--body);font-weight:400;}

/* Follow up questions, pulled from the same catalogue that completes the
   field. They are what the record can also say about the thing just asked
   about, so they teach the shape of it rather than advertising a feature. */
.qalso{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 13px;}
.qalsol,.qtryl{font-family:JBMono,ui-monospace,monospace;font-size:10px;
letter-spacing:.17em;color:var(--mute);opacity:.65;}
.qchip:active,.qtry:active,.qview:active,.qshare:active{
transform:scale(.97);transition-duration:.06s;}
.qchip,.qtry,.qview,.qshare,.qdeep{touch-action:manipulation;
-webkit-tap-highlight-color:transparent;}
.qchip,.qtry{background:rgba(255,255,255,.028);border:1px solid var(--line);
color:var(--body);border-radius:999px;padding:6px 13px;font-family:inherit;
font-size:12.5px;line-height:1.35;cursor:pointer;text-align:left;
max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
transition:border-color .18s ease,background .18s ease,color .18s ease;}
.qchip:hover,.qtry:hover,.qchip:focus-visible,.qtry:focus-visible{
border-color:rgba(255,199,44,.42);color:var(--snow);
background:rgba(255,199,44,.055);outline:none;}

/* Smart views. Shown when nothing is typed, so the empty state teaches what
   the record can answer instead of sitting there blank. Each is a saved
   query and clicking one types it, which is what makes clearing the field
   the way back. */
/* THE SAVED VIEWS.
   These were four tall cards in a two column grid: 15px of padding, a 14.5px
   bold title, a count on its own line underneath, and a radial glow on hover.
   That is a lot of furniture for four short phrases, and it pushed everything
   worth reading below the fold on a phone.
   They are chips now, in one wrapping row, carrying exactly the same two facts
   in a quarter of the height. The count rides inline instead of claiming a
   second line. The chips a few pixels below have always been this shape, so
   this is the page agreeing with itself rather than a new idea. */
.qviews{display:flex;flex-wrap:wrap;gap:7px;margin-top:12px;}
/* display:flex beats the [hidden] attribute's default display:none, so
   hiding these from script silently did nothing without this line. */
.qviews[hidden]{display:none;}
.qview{position:relative;text-align:left;
background:rgba(255,255,255,.028);border:1px solid var(--line);
border-radius:999px;padding:6px 13px;cursor:pointer;
font-family:inherit;font-size:12.5px;line-height:1.35;
display:inline-flex;align-items:baseline;gap:7px;max-width:100%;
white-space:nowrap;overflow:hidden;
transition:border-color .18s ease,background .18s ease,color .18s ease;}
.qview:hover,.qview:focus-visible{border-color:rgba(255,199,44,.42);
background:rgba(255,199,44,.055);outline:none;}
/* The SHORT label at every width, not just on a phone. It is shorter, which
   is what gets four of these onto one row instead of two, and it is better
   copy: "Open to comment" is the filter it actually is, while four questions
   in a row read as an FAQ nobody wrote. The long form stays in the markup for
   the screen reader and for anyone with CSS off. */
.qview b{position:absolute;width:1px;height:1px;overflow:hidden;
clip-path:inset(50%);white-space:nowrap;}
.qview i{display:inline;font-style:normal;color:var(--body);font-size:12.5px;
overflow:hidden;text-overflow:ellipsis;}
.qview:hover i,.qview:focus-visible i{color:var(--snow);}
/* The short label and the short count. Only a phone shows either, and only a
   phone hides the long forms they stand in for. Two words of chrome on a
   180px tile is the difference between a readable label and "What can I ...",
   which is four cards that all look the same and say nothing. */
/* The long count goes; the bare number stays, in mono beside the label. Two
   facts, one line, and the word TRACKED said four times in a row was never
   carrying anything. */
.qview em{display:none;font-style:normal;}
.qview u{display:inline;text-decoration:none;flex:none;
font-family:JBMono,ui-monospace,monospace;font-size:11px;color:var(--gold);
opacity:.75;}
.qview span{position:relative;display:block;color:var(--mute);font-size:12px;
font-family:JBMono,ui-monospace,monospace;letter-spacing:.05em;}
.qtries{display:flex;flex-wrap:wrap;gap:7px;align-items:center;margin-top:12px;}
.qtries[hidden]{display:none;}
/* The near row. Same chip, different question shape, so it gets its own
   label rather than being mixed into the try strip where a bare town name
   would read as a search term. */
.qnears{margin-top:7px;}
.qnear{font-variant-numeric:tabular-nums;}

/* Results. They stagger in top down, because motion here is structure. It
   tells the eye the order the record ranked them in. */
.qpanel{margin-top:14px;}
.qpanel[hidden]{display:none;}
.qhit{display:block;position:relative;text-decoration:none;
background:var(--panel);border:1px solid var(--line);border-radius:14px;
padding:15px 16px 14px 52px;margin-bottom:8px;overflow:hidden;
/* The stagger rides an inline custom property set while the row's markup is
   built, so it tracks the real result count without a second pass over the
   list writing a style on to every card after it lands. */
animation:qin .3s cubic-bezier(.22,1,.36,1) both;
animation-delay:calc(var(--qi,0) * 24ms);
transition:border-color .2s ease,background .2s ease,transform .2s ease;}
.qrank{position:absolute;left:17px;top:16px;font-family:JBMono,ui-monospace,monospace;
font-size:11px;letter-spacing:.07em;color:var(--mute);opacity:.45;}
/* The lighting follows the pointer. Two custom properties written on move, so
   it costs a style recalculation and never a layout. */
.qglow{position:absolute;inset:0;pointer-events:none;opacity:0;
transition:opacity .26s ease;
background:radial-gradient(230px 170px at var(--mx,50%) var(--my,50%),
  rgba(255,199,44,.11),transparent 68%);}
.qhit::before{content:"";position:absolute;left:0;top:0;bottom:0;width:2px;
background:var(--gold);transform:scaleY(0);transform-origin:50% 0;
transition:transform .24s cubic-bezier(.22,1,.36,1);}
.qhit:hover,.qhit.sel{border-color:rgba(255,199,44,.3);
background:rgba(255,255,255,.03);transform:translateY(-1px);}
/* A tap answers in the same frame, whatever the next page costs. Without
   this a card sits there looking untouched while the browser works, and a
   control that does not acknowledge you reads as one that is broken.
   touch-action kills the 300ms delay a mobile browser holds a tap for while
   it waits to see whether you meant to double tap. */
.qhit{touch-action:manipulation;-webkit-tap-highlight-color:transparent;}
.qhit:active{transform:translateY(0) scale(.994);
border-color:rgba(255,199,44,.55);background:rgba(255,199,44,.07);
transition-duration:.06s;}
.qhit:hover .qglow,.qhit.sel .qglow{opacity:1;}
.qhit:hover::before,.qhit.sel::before{transform:scaleY(1);}
.qhit:focus-visible{outline:2px solid var(--halo);outline-offset:-2px;}
@keyframes qin{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:none}}
@keyframes qrise{from{opacity:0;transform:translateY(-5px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
  .qhit,.qans{animation:none;}
  .qbox.on .qshell::before{animation:none;}
  .qshell,.qview,.qhit,.qhit::before,.qglow,.qmeter{transition:none;}
}
.qtop{display:flex;align-items:baseline;gap:10px;margin-bottom:6px;}
.qtitle{flex:1;min-width:0;color:var(--snow);font-size:15.5px;font-weight:600;
line-height:1.35;letter-spacing:-.01em;}
.qtitle mark,.qsum mark{background:rgba(255,199,44,.19);color:var(--gold);
border-radius:3px;padding:0 2px;}
.qmeta{font-family:JBMono,ui-monospace,monospace;font-size:11px;
letter-spacing:.07em;color:var(--mute);margin-top:7px;
display:flex;flex-wrap:wrap;gap:7px;align-items:center;}
.qmeta i{font-style:normal;opacity:.45;}
.qpill{flex:none;font-family:JBMono,ui-monospace,monospace;font-size:10px;
letter-spacing:.11em;padding:3px 8px;border-radius:999px;
border:1px solid var(--line);color:var(--mute);white-space:nowrap;}
.qpill.open{color:#0b0b0f;background:var(--gold);border-color:var(--gold);}
.qpill.soon{color:var(--gold);border-color:rgba(255,199,44,.45);
background:rgba(255,199,44,.08);}
.qsum{color:var(--mute);font-size:13.5px;line-height:1.55;margin:0;}
/* On a phone the pill and the title fight over one line and the title loses.
   The state of a decision is the smaller fact, so it moves above and the
   title gets the width. */
@media (max-width:560px){
  .qtop{flex-direction:column-reverse;align-items:flex-start;gap:7px;}
  .qhit{padding:14px 15px 13px 44px;}
  .qrank{left:14px;}
}
.qmore{font-family:JBMono,ui-monospace,monospace;font-size:11px;
letter-spacing:.08em;color:var(--mute);text-align:center;margin:12px 0 0;}

/* Nothing matched. Offers the archive rather than a dead end. */
.qnone{background:var(--panel);border:1px dashed var(--line);border-radius:14px;
padding:20px 18px;text-align:center;}
.qnone p{margin:0 0 12px;color:var(--mute);font-size:14px;line-height:1.6;}
.qnone .qtryl{margin:0 0 11px;display:block;}
/* The one route out of a dead end. Quiet, because it is an offer and not a
   prompt, and a reader who came here for an answer should not be met with a
   form. */
.qmiss{margin:16px 0 0!important;padding-top:14px;
border-top:1px solid var(--line);font-size:13px!important;color:var(--mute);}
.qmiss a{color:var(--gold);text-decoration:none;
border-bottom:1px solid rgba(255,199,44,.35);}
.qmiss a:hover{border-bottom-color:var(--gold);}
.qnonealso{justify-content:center;margin:0;}
.qdeep{background:none;border:1px solid rgba(90,200,240,.35);color:var(--blue);
border-radius:999px;padding:9px 17px;font-family:JBMono,ui-monospace,monospace;
font-size:11.5px;letter-spacing:.09em;cursor:pointer;
transition:background .18s ease,border-color .18s ease;}
.qdeep:hover{background:rgba(90,200,240,.09);border-color:rgba(90,200,240,.6);}
.qdeep[disabled]{opacity:.5;cursor:default;}
/* The two escalations, in the order they should be tried. The written answer
   is gold because it is the one nearly everybody wants: a couple of seconds
   and a sentence. The archive stays blue and reads as the heavier option,
   because it takes minutes and spends a run. */
.qlane{display:flex;gap:9px;flex-wrap:wrap;justify-content:center;margin-top:4px;}
/* What the lane becomes when the worker says it is switched off. Reads as a
   note, not as a failure, because nothing failed: it was never turned on. */
.qlaneoff{display:block;text-align:center;font-size:12.5px;color:var(--mute);
line-height:1.55;max-width:46ch;margin:4px auto 0;}
.qplain{background:none;border:1px solid rgba(255,199,44,.4);color:var(--gold);
border-radius:999px;padding:9px 17px;font-family:JBMono,ui-monospace,monospace;
font-size:11.5px;letter-spacing:.09em;cursor:pointer;touch-action:manipulation;
-webkit-tap-highlight-color:transparent;
transition:background .18s ease,border-color .18s ease;}
.qplain:hover{background:rgba(255,199,44,.09);border-color:var(--gold);}
.qplain[disabled]{opacity:.5;cursor:default;}
/* Says which lane wrote what is in the box below, because one of them is a
   model writing a sentence and the reader is owed that distinction. */
.qsrc{font-family:JBMono,ui-monospace,monospace;font-size:10px;
letter-spacing:.13em;color:var(--mute);margin-bottom:8px;}
/* ANSWERING. Submitting a question takes the screen over. Leaving the smart
   view cards, the try/near chips and the live result list up while an answer
   arrived underneath them buried the answer in the middle of everything it
   was supposed to settle, which is exactly what a chat interface gets right:
   ask, and the starters get out of the way. */
.qbox.answering .qviews,
.qbox.answering .qstrips,
.qbox.answering .qpanel{display:none;}
/* THE ANSWER SURFACE.
   It was a bordered card inside a bordered card, under a monospace banner in
   caps, under the reader's own question read back to them while that question
   was still sitting in the field an inch above. Three pieces of chrome
   competing with the one thing anybody came for.
   It is text on the page now. The provenance line moved below the answer and
   stopped shouting, because it is a footnote and not a headline. */
/* One exchange. The question is quiet and the answer carries the weight,
   which is the only hierarchy a thread needs. */
.qturn{font-size:14.5px;line-height:1.5;color:var(--mute);margin:0 0 12px;
padding-left:13px;border-left:2px solid var(--line);}
.qreply + .qturn{margin-top:30px;}
.qreply{font-size:16.5px;line-height:1.72;color:var(--snow);
letter-spacing:.002em;}
.qreply p{margin:0;}
/* What is happening, while it happens. Both lines are true rather than
   decorative: the record really is being fetched, and every figure really is
   checked against it before it is allowed onto the page. */
.qtrace{position:relative;overflow:hidden;margin:0 0 17px;padding:13px 15px 12px;
border:1px solid rgba(255,199,44,.19);border-radius:13px;
background:linear-gradient(112deg,rgba(255,199,44,.055),rgba(90,200,240,.025));}
/* A visible beam, not fake reasoning. It marks a real request that is still
   moving through the named stages supplied by the Worker. */
.qtrace::after{content:"";position:absolute;inset:-60% auto -60% -35%;width:38%;
pointer-events:none;transform:skewX(-18deg);
background:linear-gradient(90deg,transparent,rgba(255,240,178,.12),
rgba(90,200,240,.2),transparent);filter:blur(5px);
animation:qbeam 2.15s cubic-bezier(.45,0,.55,1) infinite;}
.qtrace.done::after,.qtrace.error::after{display:none;}
@keyframes qbeam{0%{left:-42%;opacity:0;}16%{opacity:1;}75%{opacity:.8;}100%{left:112%;opacity:0;}}
.qtracehead{position:relative;z-index:1;display:flex;justify-content:space-between;
align-items:center;gap:12px;margin-bottom:7px;font-family:JBMono,ui-monospace,monospace;
font-size:9.5px;letter-spacing:.16em;color:var(--gold);}
.qtracecount{color:var(--mute);letter-spacing:.08em;font-variant-numeric:tabular-nums;}
.qstage{position:relative;z-index:1;font-size:13px;color:var(--body);
display:flex;align-items:center;gap:9px;min-height:20px;}
.qstage::before{content:"";width:6px;height:6px;border-radius:50%;flex:none;
background:var(--gold);box-shadow:0 0 14px rgba(255,199,44,.8);
animation:qpulse 1.1s ease-in-out infinite;}
.qtrace.done .qstage::before{background:#74d7ba;box-shadow:0 0 12px rgba(116,215,186,.55);
animation:none;}
.qtrace.error .qstage::before{background:var(--mute);box-shadow:none;animation:none;}
.qsteps{position:relative;z-index:1;display:flex;gap:5px;margin-top:10px;}
.qsteps i{height:2px;flex:1;border-radius:999px;background:rgba(255,255,255,.08);
overflow:hidden;position:relative;}
.qsteps i::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,
var(--gold),var(--blue));transform:scaleX(0);transform-origin:left;transition:transform .35s ease;}
.qsteps i.on::after{transform:scaleX(1);}
@keyframes qpulse{0%,100%{opacity:.28;transform:scale(.8);}50%{opacity:1;transform:scale(1);}}
/* Each verified sentence arrives on its own and fades rather than snapping. */
.qseg{animation:qfade .3s ease both;}
@keyframes qfade{from{opacity:0;}to{opacity:1;}}
@media (prefers-reduced-motion:reduce){
  .qtrace::after,.qstage::before,.qseg{animation:none;}
  .qstage::before{opacity:1;}
  .qsteps i::after{transition:none;}
}
/* Taking the answer up on its closing offer. Gold, because it is the one
   thing on screen the reader is being invited to press, and a pill rather than
   a link because it puts words in the field rather than navigating. It sits
   under the answer that offered it and above the provenance line. */
.qnext{display:inline-block;margin-top:16px;background:rgba(255,199,44,.07);
border:1px solid rgba(255,199,44,.4);color:var(--gold);border-radius:999px;
padding:9px 18px;font-family:JBMono,ui-monospace,monospace;font-size:11.5px;
letter-spacing:.09em;cursor:pointer;touch-action:manipulation;
-webkit-tap-highlight-color:transparent;
transition:background .18s ease,border-color .18s ease;}
.qnext:hover{background:rgba(255,199,44,.14);border-color:var(--gold);}
/* Provenance, after the answer and quiet about it. This is the line that makes
   the box worth trusting, so it stays; it just stops announcing itself first. */
/* ---- the feedback dialog, on both pages that carry an ask box ------------ */
/* A control that opens a dialog has to be a button for a keyboard and a screen reader, and it
   sits inside a sentence, so the styling is on the class rather than the element. */
.askfblink{font:inherit;color:var(--gold);background:none;border:0;padding:0;cursor:pointer;
border-bottom:1px solid rgba(255,199,44,.35);touch-action:manipulation;}
.askfblink:hover{border-bottom-color:var(--gold);}
/* Native <dialog>, so focus trapping, escape to close and the top layer are the browser's.
   ::backdrop is too. */
.askfb{border:1px solid var(--line);border-radius:14px;background:#12100E;color:var(--snow);
padding:0;max-width:min(94vw,34rem);width:100%;}
.askfb::backdrop{background:rgba(0,0,0,.62);}
.askfb form{display:grid;gap:10px;padding:22px 22px 18px;}
.askfb h2{margin:0;font-size:20px;letter-spacing:-.01em;}
.askfbnote{margin:0 0 4px;font-size:12.5px;line-height:1.55;color:var(--mute);}
.askfbl{font-size:12.5px;color:var(--mute);}
.askfb textarea,.askfb input[type="email"]{font:400 15px/1.5 inherit;width:100%;
padding:9px 11px;border-radius:9px;color:var(--snow);background:#0C0A09;
border:1px solid var(--line);}
.askfb textarea:focus,.askfb input[type="email"]:focus{outline:none;
border-color:rgba(255,199,44,.55);box-shadow:0 0 0 3px rgba(255,199,44,.12);}
.askfbcheck{display:flex;gap:9px;align-items:flex-start;font-size:12.5px;color:var(--mute);
cursor:pointer;}
.askfbcheck input{margin-top:2px;accent-color:var(--gold);}
/* What is about to be sent, shown before it is. Scrolls rather than pushing the dialog past
   the viewport on a phone. */
.askfbctx{margin:0;max-height:9rem;overflow:auto;white-space:pre-wrap;
font:400 12.5px/1.5 inherit;color:var(--mute);padding:10px 12px;border-radius:8px;
background:#0C0A09;border:1px solid var(--line);}
.askfbmsg{margin:0;min-height:1.2em;font-size:12.5px;color:var(--gold);}
.askfbrow{display:flex;gap:16px;align-items:center;margin-top:4px;}
.askfbsend{font:400 12.5px/1 inherit;padding:10px 20px;border:0;border-radius:999px;
cursor:pointer;background:var(--gold);color:#12100E;touch-action:manipulation;}
.askfbsend[disabled]{opacity:.6;cursor:default;}
.qfrom{margin-top:18px;padding-top:13px;border-top:1px solid var(--line);
font-size:12.5px;line-height:1.5;color:var(--mute);
display:flex;flex-wrap:wrap;gap:10px;align-items:baseline;}
.qagain{background:none;border:0;padding:0;cursor:pointer;color:var(--gold);
font:inherit;font-size:12.5px;border-bottom:1px solid rgba(255,199,44,.35);
touch-action:manipulation;}
.qagain:hover{border-bottom-color:var(--gold);}
/* The thread. Above the field, so it carries .qbox's own width and centring
   rather than inheriting them from a parent it no longer has. */
.qout{max-width:820px;margin:48px auto 0;padding:0 2px;color:var(--snow);
text-align:left;}
.qout[hidden]{display:none;}
/* Once there is a thread, the field is the bottom of it and not a fresh
   element 48px down the page. */
.qout:not([hidden]) + .qbox{margin-top:24px;}
.qout a.cite{color:var(--blue);text-decoration:none;
border-bottom:1px solid rgba(90,200,240,.3);}
.qstop{border-left:2px solid var(--gold);padding-left:12px;color:var(--mute);
font-size:13px;margin-top:10px;}
.qfoot{font-family:JBMono,ui-monospace,monospace;font-size:11px;
letter-spacing:.07em;color:var(--mute);margin-top:13px;
display:flex;gap:14px;flex-wrap:wrap;align-items:center;}
.qfoot kbd{border:1px solid var(--line);border-radius:5px;padding:2px 5px;
background:rgba(0,0,0,.25);font-family:inherit;font-size:10px;}

/* THE COMPACT PHONE LAYOUT. On a 390px screen this box was 850px tall, which
   is a full viewport of chrome sitting on top of the record it exists to
   search. Every affordance is kept and none of it is a full width block any
   more: the four views ride two by two on one line each, the two chip strips
   scroll sideways instead of wrapping into six rows, and the keyboard legend
   goes away on a device with no keyboard.

   CSS ONLY, inside one media query. The markup and the class names are the
   contract tests/ask_engine.mjs drives, and 254 checks should not have to be
   rewritten because a phone needed less padding. */
@media (max-width:620px){
  .qbox{margin-top:10px;}
  /* Typing is the free, instant answer lane at every width. Hiding this panel
     on phones left the field visibly doing nothing even though the engine had
     already classified the question and built the answer. A submitted model
     conversation still owns its dedicated sheet below; before submission,
     the truthful deterministic answer stays on screen. */
  .qagent:not(.chatting) .qpanel{display:block;margin-top:10px;}
  .qagent:not(.chatting) .qpanel[hidden]{display:none;}
  .qans{padding:16px 16px 15px;margin-bottom:9px;border-radius:14px;}
  .qkick{font-size:9.5px;margin-bottom:8px;}
  .qbig{font-size:19px;line-height:1.34;}
  .qsub{font-size:13px;line-height:1.52;margin-top:8px;}
  .qalso{margin-bottom:9px;gap:6px;}
  .qhit{margin-bottom:6px;}
  /* The answer above already states the relevant record field. Keep the two
     matching records as useful destinations without repeating two long
     excerpts that turn one phone answer into a thousand-pixel detour. */
  .qhit .qsum{display:none;}
  .qviews{grid-template-columns:1fr 1fr;gap:5px;margin-top:5px;}
  /* One line each. The title takes the room and the count keeps its place at
     the end, because a reader scanning these is comparing counts. */
  .qview{display:flex;align-items:center;gap:7px;border-radius:10px;
  padding:7px 10px;min-height:44px;}
  .qview::after{display:none;}
  .qview i{flex:1 1 auto;min-width:0;font-size:11.5px;
  line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
  .qview span{flex:0 0 auto;display:block;font-size:11px;letter-spacing:.02em;
  color:var(--gold);opacity:.85;font-variant-numeric:tabular-nums;}
  .qview em{display:none;}
  .qview u{display:inline;}
  /* Sideways instead of down. Six long questions wrapped to six full width
     rows and cost 243px; on one scrolling line they cost 32. */
  .qtries{flex-wrap:nowrap;overflow-x:auto;gap:6px;margin-top:7px;
  scrollbar-width:none;-ms-overflow-style:none;
  -webkit-overflow-scrolling:touch;padding:0 28px 1px 0;scroll-snap-type:x proximity;
  mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 28px),transparent);
  -webkit-mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 28px),transparent);}
  .qtries::-webkit-scrollbar{display:none;}
  .qtries .qtry{flex:0 0 auto;display:inline-flex;align-items:center;min-height:44px;
  font-size:11.5px;padding:7px 11px;scroll-snap-align:start;}
  .qtryl{flex:0 0 auto;}
  /* ONE LINE, NOT TWO. display:contents drops both strips out of the box model
     and lets their chips and their two labels become items of a single
     scrolling row, so TRY and NEAR still read as different things and cost one
     row between them instead of two. The ids and the classes are untouched,
     because the script hides these by id and 254 browser checks address them
     by id, and [hidden] still beats display:contents on specificity so hiding
     one of them while typing works exactly as before. */
  .qstrips{display:flex;flex-wrap:nowrap;overflow-x:auto;align-items:center;
  gap:6px;margin-top:6px;scrollbar-width:none;-ms-overflow-style:none;
  -webkit-overflow-scrolling:touch;padding:0 28px 1px 0;scroll-snap-type:x proximity;
  mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 28px),transparent);
  -webkit-mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 28px),transparent);}
  .qstrips::-webkit-scrollbar{display:none;}
  .qstrips > .qtries{display:contents;}
  .qnears{margin-top:0;}
  /* The field itself. A 44px tap target is the floor and it was carrying 62. */
  .qfield{padding:10px 13px;}
  .qbox .qinput input,.qbox .qghost{font-size:16px;}
  /* A phone has no TAB, no arrow keys and no ESC, so every item left in this
     row is about hardware the reader is not holding. The whole row goes. */
  .qfoot{display:none;}
  /* A submitted question becomes a focused conversation, not another card in
     a long page. Dynamic viewport units keep the composer above mobile browser
     chrome; safe-area padding keeps it clear of a home indicator. */
  html.qchatopen,html.qchatopen body{overflow:hidden;overscroll-behavior:none;}
  .qagent.chatting{position:fixed;inset:0;z-index:1200;height:100dvh;
  display:grid;grid-template-rows:auto minmax(0,1fr) auto;background:#0b0a09;
  padding:env(safe-area-inset-top) 0 env(safe-area-inset-bottom);
  animation:qsheet .25s cubic-bezier(.22,1,.36,1) both;}
  .qagent.chatting::before{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(90% 40% at 50% 0,rgba(255,199,44,.08),transparent 68%);}
  .qagent.chatting .qagentbar{position:relative;z-index:2;display:flex;align-items:center;
  gap:11px;padding:11px 14px;border-bottom:1px solid var(--line);
  background:rgba(11,10,9,.88);backdrop-filter:blur(14px);}
  .qagentmark{width:30px;height:30px;border-radius:10px;display:grid;place-items:center;
  color:#0b0a09;background:linear-gradient(135deg,var(--gold),#fff0ad);
  font:700 13px/1 JBMono,ui-monospace,monospace;box-shadow:0 0 24px rgba(255,199,44,.17);}
  .qagentname{min-width:0;flex:1;display:flex;flex-direction:column;gap:2px;}
  .qagentname b{font-size:13px;color:var(--snow);font-weight:600;}
  .qagentname span{font:400 9px/1.25 JBMono,ui-monospace,monospace;
  letter-spacing:.09em;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
  .qagentreset{border:1px solid var(--line);border-radius:999px;background:rgba(255,255,255,.025);
  color:var(--body);padding:7px 10px;font:400 10px/1 JBMono,ui-monospace,monospace;
  letter-spacing:.07em;cursor:pointer;touch-action:manipulation;}
  .qagentreset[disabled]{opacity:.38;cursor:default;}
  .qagent.chatting .qout{position:relative;z-index:1;max-width:none;width:100%;height:100%;
  min-height:0;overflow-y:auto;overscroll-behavior:contain;margin:0;padding:22px 17px 30px;
  scroll-behavior:smooth;}
  .qagent.chatting .qbox{position:relative;z-index:2;width:100%;max-width:none;margin:0;
  padding:9px 11px 10px;background:linear-gradient(180deg,rgba(11,10,9,.82),#0b0a09 35%);
  border-top:1px solid var(--line);}
  .qagent.chatting .qbox::before{display:none;}
  .qagent.chatting .qshell{border-radius:18px;background:#151310;}
  .qagent.chatting .qshell::before{border-radius:19px;}
  .qagent.chatting .qcount{display:none;}
  .qagent.chatting .qfield{padding:8px 9px 8px 13px;}
  .qagent.chatting .qturn{font-size:13.5px;margin-left:24px;padding:10px 12px;
  border:0;border-radius:14px 14px 3px 14px;background:rgba(255,255,255,.055);color:var(--body);}
  .qagent.chatting .qreply{font-size:16px;line-height:1.68;}
  .qagent.chatting .qreply + .qturn{margin-top:28px;}
  .qagent.chatting .qfrom{padding-bottom:8px;}
  @keyframes qsheet{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
}
@media (max-width:620px) and (hover:hover){
  /* A narrow window on a desktop still has the keys, so it keeps the legend. */
  .qfoot{display:flex;margin-top:9px;}
}

"""

QIDX_CSS = """
/* THE PER DECISION Q AND A. Same shape as the index on the questions page, so
   a reader who has seen one recognises the other. Open by default for the
   first few because a block nobody expands teaches nobody anything, and a
   machine reads the content of a details element either way. */
.dqawrap{display:grid;gap:7px;margin-top:18px;}
.dqa{background:var(--panel);border:1px solid var(--line);border-radius:12px;
overflow:hidden;}
.dqa summary{display:flex;align-items:center;gap:12px;cursor:pointer;
padding:13px 16px;list-style:none;touch-action:manipulation;
transition:background .18s ease;}
.dqa summary::-webkit-details-marker{display:none;}
.dqa summary::after{content:"+";margin-left:auto;color:var(--mute);
font-family:JBMono,ui-monospace,monospace;font-size:14px;line-height:1;}
.dqa[open] summary::after{content:"-";}
.dqa summary:hover{background:rgba(255,199,44,.045);}
.dqa summary b{color:var(--snow);font-size:15px;font-weight:600;
letter-spacing:-.01em;line-height:1.4;}
.dqa-a{padding:0 16px 15px;border-top:1px solid rgba(255,255,255,.04);}
.dqa-k{display:block;font-family:JBMono,ui-monospace,monospace;font-size:10px;
letter-spacing:.16em;color:var(--gold);margin:13px 0 8px;}
.dqa-a p{margin:0;color:var(--body);font-size:15px;line-height:1.62;}

/* THE INDEX, on the questions page. The box answers in the browser, so a
   crawler reading the HTML sees an empty field and none of the answers behind
   it. This is the same catalogue as plain links, which a crawler follows and
   a person browses. Collapsed by default because five hundred questions in
   one column is a wall, and open enough to be readable because the content of
   a details element is still in the document. */
.qidxwrap{display:grid;gap:8px;margin-top:20px;}
.qidx{background:var(--panel);border:1px solid var(--line);border-radius:12px;
overflow:hidden;}
.qidx summary{display:flex;align-items:baseline;gap:12px;cursor:pointer;
padding:13px 16px;list-style:none;
transition:background .18s ease;}
.qidx summary::-webkit-details-marker{display:none;}
.qidx summary::after{content:"+";margin-left:auto;color:var(--mute);
font-family:JBMono,ui-monospace,monospace;font-size:14px;line-height:1;}
.qidx[open] summary::after{content:"-";}
.qidx summary:hover{background:rgba(255,199,44,.045);}
.qidx summary b{color:var(--snow);font-size:15px;font-weight:600;
letter-spacing:-.01em;}
.qidx summary span{font-family:JBMono,ui-monospace,monospace;font-size:10.5px;
letter-spacing:.1em;color:var(--mute);white-space:nowrap;}
.qidx ul{list-style:none;margin:0;padding:2px 16px 15px;
display:grid;gap:2px;}
.qidx li a{display:block;color:var(--body);font-size:14px;line-height:1.5;
text-decoration:none;padding:5px 9px;border-radius:8px;border-left:2px solid transparent;
transition:background .16s ease,color .16s ease,border-color .16s ease;}
.qidx li a:hover,.qidx li a:focus-visible{background:rgba(255,255,255,.03);
color:var(--snow);border-left-color:var(--gold);outline:none;}
"""

# Compact homepage preview. Keep the shared docket renderer and date hooks;
# these styles apply only to the homepage list, not the full docket.
HOME_DOCKET_CSS = r"""
.home-docket .sub{margin-bottom:20px;}
.home-docket .cards{display:block;border:1px solid var(--line);border-radius:14px;
overflow:hidden;background:rgba(10,21,36,.55);}
.home-docket .card{display:grid;grid-template-columns:112px minmax(0,1fr) auto 18px;
grid-template-areas:"date title status arrow" "when who status arrow";
align-items:center;gap:6px 22px;padding:20px 22px;border:0;border-radius:0;
background:none;box-shadow:none;transform:none;transition:background .2s;}
.home-docket .card + .card{border-top:1px solid var(--line);}
.home-docket .card:hover,.home-docket .card:focus-visible{background:rgba(255,199,44,.045);
box-shadow:none;transform:none;}
.home-docket .card:focus-visible{outline-offset:-3px;}
.home-docket .cardtop{grid-area:status;margin:0;}
.home-docket .badge{padding:5px 8px;font-size:9px;letter-spacing:.08em;white-space:nowrap;}
.home-docket .b-open{color:var(--gold);border-color:rgba(255,199,44,.25);
background:rgba(255,199,44,.04);}
.home-docket .card .big{grid-area:date;font-family:JBMono,monospace;
font-size:21px;font-weight:500;line-height:1.2;}
.home-docket .card .when{grid-area:when;margin:0;font-size:9px;letter-spacing:0;
line-height:1.5;white-space:normal;font-variant-numeric:tabular-nums;}
.home-docket .card h3{grid-area:title;margin:0;font-size:16px;line-height:1.45;}
.home-docket .card .who{grid-area:who;margin:0;font-size:10px;letter-spacing:.04em;
line-height:1.5;}
.home-docket .card::after{content:"\2192";grid-area:arrow;color:var(--mute);font-size:20px;}
.home-docket .card:hover::after{color:var(--gold);}
.home-docket .ctarow{margin-top:20px;}
@media(max-width:640px){
  .home-docket .card{grid-template-columns:76px minmax(0,1fr) 12px;
  grid-template-areas:"date status arrow" "date title arrow" "when title arrow" "who who who";
  gap:6px 14px;padding:18px 16px;align-items:start;}
  .home-docket .card .big{font-size:18px;align-self:center;}
  .home-docket .card .when{font-size:9px;}
  .home-docket .card h3{font-size:15px;line-height:1.45;}
  .home-docket .card .who{margin-top:4px;}
  .home-docket .card::after{align-self:center;font-size:17px;}
}
"""

# THE HOMEPAGE ASK BOX.
#
# One field and one line, and nothing else until somebody types. The docket
# box is a whole instrument, with the index, the smart views, the chips and
# the live count, and all of that belongs on the page a reader chose to open.
# On the front page it would be a wall in front of somebody who has not asked
# anything yet, so this is the door and the docket is the room.
#
# It GROWS rather than opening. The thread lands above the field, the field
# stays where it is, and the starter line steps aside once there is a real
# answer standing in its place. Same shape as the docket box, one twentieth
# of the surface.
HOMEASK_CSS = """
/* THE FOCAL POINT (owner, December 12th, 2026: "it should be the focal
   point... Ask being able to query the database is everything. That should be
   the main thing that you see when you go to our website"). The box sits
   directly under the headline, ahead of the buttons, the signup and the
   stats, at the hero's own left edge, and it is lit at rest rather than only
   on focus. */
.hask{max-width:780px;margin:34px 0 0;position:relative;text-align:left;}
.hasklab{font-family:JBMono,ui-monospace,monospace;font-size:12.5px;
letter-spacing:.17em;color:var(--gold);margin:0 0 12px;}
/* A gold bloom behind the field, brighter while it has focus. Drawn behind,
   blurred, because a shadow traces the rectangle and reads as a border while
   this reads as light. */
.haskshell{position:relative;display:flex;align-items:center;gap:13px;
border:1px solid rgba(255,199,44,.45);border-radius:18px;padding:0 9px 0 19px;
background:rgba(8,14,28,.72);transition:border-color .25s ease;}
.haskshell::before{content:"";position:absolute;z-index:-1;pointer-events:none;
left:6%;right:6%;top:-12px;bottom:-12px;border-radius:24px;
background:radial-gradient(60% 100% at 50% 50%,
  rgba(255,199,44,.4),rgba(255,199,44,.09) 55%,transparent 76%);
filter:blur(28px);opacity:.16;transition:opacity .3s ease;}
.hask.on .haskshell{border-color:var(--gold);}
.hask.on .haskshell::before{opacity:.3;}
@media (prefers-reduced-motion:reduce){.haskshell::before{transition:none;}}
.haskicon{width:20px;height:20px;flex:none;color:var(--gold);
transition:color .25s ease;}
.hask.on .haskicon{color:var(--gold);}
.haskshell input{flex:1;min-width:0;background:none;border:0;color:var(--snow);
font:inherit;font-size:19px;padding:21px 0;text-overflow:ellipsis;}
.haskshell input:focus{outline:none;}
/* Same reason as #qq. On a phone this one read "Who decides the Eielson
   microreac" with the word snapped in half. */
.haskshell input::placeholder{color:var(--mute);text-overflow:ellipsis;}
.haskgo{flex:none;width:48px;height:48px;border-radius:50%;cursor:pointer;
border:1px solid var(--gold);background:var(--gold);
color:#0a0f1c;display:flex;align-items:center;justify-content:center;
transition:background .2s ease,transform .2s ease;touch-action:manipulation;}
.haskgo svg{width:20px;height:20px;}
.haskgo:hover{background:#ffd75e;}
.haskgo:active{transform:scale(.94);}
.haskgo:disabled{opacity:.5;cursor:default;}
.haskgo.busy svg{animation:haskspin .8s linear infinite;}
@keyframes haskspin{to{transform:rotate(360deg);}}
@media (prefers-reduced-motion:reduce){.haskgo.busy svg{animation:none;}}
.haskgo:focus-visible{outline:2px solid var(--gold);outline-offset:2px;}
.hasknote{font-size:12.5px;line-height:1.5;color:var(--mute);margin:12px 0 0;}
/* Once an answer is standing there, the starter line has been replaced by
   something better than itself. */
.hask.answering .hasknote,.hask.answering .hasktries{display:none;}
/* THE STARTERS. Real questions the record answers today, built from the same
   ledger the docket's own starters come from, so a stranger learns what the
   box does by pressing one. */
.hasktries{display:flex;flex-wrap:wrap;gap:9px;margin:15px 0 0;}
.hasktry{background:rgba(255,255,255,.035);border:1px solid var(--line);
color:var(--body);border-radius:999px;padding:9px 15px;font:inherit;font-size:13.5px;
line-height:1.2;cursor:pointer;touch-action:manipulation;
-webkit-tap-highlight-color:transparent;
transition:background .18s ease,border-color .18s ease,color .18s ease;}
.hasktry:hover,.hasktry:focus-visible{border-color:var(--gold);color:var(--snow);
background:rgba(255,199,44,.08);outline:none;}
/* THE HUMAN CHECK, WHEN IT NEEDS A PERSON. Cloudflare keeps the widget
   invisible unless it wants one tap. When it does, the widget and one plain
   line are shown right under the field, never left off screen under a phone
   keyboard, which is how a reader used to wait out a check they could not
   see. */
.haskcheck{margin:12px 0 0;font-size:13.5px;line-height:1.5;color:var(--snow);}
.haskcheck[hidden]{display:none;}
#haskts{margin:0;}
.hask.holdtap #haskts{height:0;overflow:hidden;}
.hask.needtap #haskts{margin:10px 0 0;}
/* What a reader gets when the check can't finish here: the reason, and two
   ways forward that both work. */
.haskfail{font-size:15px;line-height:1.6;color:var(--snow);}
.haskfail .haskwhy{display:block;margin-top:6px;font-family:JBMono,ui-monospace,monospace;
font-size:11px;letter-spacing:.06em;color:var(--mute);}
.haskways{display:flex;flex-wrap:wrap;gap:10px;margin-top:13px;}
.haskway{display:inline-block;background:rgba(255,199,44,.07);
border:1px solid rgba(255,199,44,.4);color:var(--gold);border-radius:999px;
padding:9px 16px;font-family:JBMono,ui-monospace,monospace;font-size:11px;
letter-spacing:.08em;cursor:pointer;text-decoration:none;touch-action:manipulation;
-webkit-tap-highlight-color:transparent;
transition:background .18s ease,border-color .18s ease;}
.haskway:hover{background:rgba(255,199,44,.14);border-color:var(--gold);}
/* The thread. Above the field, because what was said scrolls up and the thing
   you type into stays at the bottom. */
.haskout{margin:0 0 18px;}
.haskout[hidden]{display:none;}
.haskq{font-size:14px;line-height:1.5;color:var(--mute);margin:0 0 11px;
padding-left:12px;border-left:2px solid var(--line);}
.haska{font-size:16px;line-height:1.7;color:var(--snow);}
.haska + .haskq{margin-top:26px;}
.haska p{margin:0;}
.haska a.cite{color:var(--blue);text-decoration:none;
border-bottom:1px solid rgba(90,200,240,.3);}
.haskstage{font-size:13.5px;color:var(--mute);display:flex;align-items:center;gap:9px;}
.haskstage::before{content:"";width:6px;height:6px;border-radius:50%;flex:none;
background:var(--gold);animation:haskpulse 1.1s ease-in-out infinite;}
/* Its own name. @keyframes share one namespace across a document, and qpulse
   belongs to ASK_CSS, which this page does not load. Borrowing the name would
   work here and break the day a page loads both. */
@keyframes haskpulse{0%,100%{opacity:.25;transform:scale(.8);}50%{opacity:1;transform:scale(1);}}
.haskseg{animation:haskfade .3s ease both;}
@keyframes haskfade{from{opacity:0;}to{opacity:1;}}
@media (prefers-reduced-motion:reduce){
  .haskstage::before{animation:none;opacity:1;}
  .haskseg{animation:none;}
}
.haskstop{border-left:2px solid var(--gold);padding-left:12px;color:var(--mute);
font-size:13px;margin-top:10px;}
/* The docket box's .qnext, at this box's smaller scale. */
.hasknext{display:inline-block;margin-top:14px;background:rgba(255,199,44,.07);
border:1px solid rgba(255,199,44,.4);color:var(--gold);border-radius:999px;
padding:8px 16px;font-family:JBMono,ui-monospace,monospace;font-size:11px;
letter-spacing:.08em;cursor:pointer;touch-action:manipulation;
-webkit-tap-highlight-color:transparent;
transition:background .18s ease,border-color .18s ease;}
.hasknext:hover{background:rgba(255,199,44,.14);border-color:var(--gold);}
.haskfrom{margin-top:16px;padding-top:12px;border-top:1px solid var(--line);
font-size:12px;line-height:1.5;color:var(--mute);
display:flex;flex-wrap:wrap;gap:12px;align-items:baseline;}
.haskfrom a,.haskagain{color:var(--gold);font:inherit;font-size:12px;
text-decoration:none;background:none;border:0;padding:0;cursor:pointer;
border-bottom:1px solid rgba(255,199,44,.35);touch-action:manipulation;}
.haskfrom a:hover,.haskagain:hover{border-bottom-color:var(--gold);}
@media (max-width:620px){
  .hask{margin-top:26px;}
  .haskshell{padding:0 7px 0 15px;gap:10px;}
  .haskshell input{font-size:16px;padding:17px 0;}
  .haskgo{width:44px;height:44px;}
  .hasktry{font-size:13px;padding:10px 14px;}
}
"""

# The homepage box's client. The written lane only, and no engine.
#
# WHY THIS IS NOT THE DOCKET BOX'S CLIENT. That one is welded to the index it
# ships with: the ghost completion, the live count, the smart views, the
# facets and the card list all read the same in-page data, and none of that
# data is here. What is left once you take the engine out is small enough to
# read in one sitting, and sharing it would have meant refactoring a working
# instrument to serve a doorbell.
#
# What they DO share is the worker contract and the guard's wording. The
# events are the worker's, one JSON object per line, and the wording comes
# from ASK_COMMON_JS so a refusal cannot read two ways on two pages.
#
# WHAT THIS COSTS, STATED CORRECTLY THE SECOND TIME. The first version of this
# comment said the docket page's engine absorbs almost all of its questions for
# nothing while the homepage has no engine to absorb them. That was the old
# architecture. Submitting a question calls the model on BOTH pages, and has
# since the submit button was pointed at the written lane, so the two are the
# same price per question and the difference is narrower than it sounds.
#
# What the docket page has that this does not is a free layer BEFORE the
# submit: the live filtered list under the field, which answers a filter, a
# count or a field read while you type and never sends anything. Here there is
# no list, so there is nothing between the field and a paid call.
#
# The month is bounded by the worker's ceiling and by KV serving identical
# questions for free. At the 500 call default that is roughly 21 dollars a
# month, about 32 once Sonnet 5's introductory rate ends. Putting a box on the
# front page raises the volume that ceiling has to absorb, and the ceiling is
# the dial. That is a cost worth knowing about rather than one worth hiding.
HOMEASK_JS = r"""
(function(){
  'use strict';
  var box = document.getElementById('hask');
  if (!box) return;
  var ENDPOINT = box.dataset.endpoint || '';
  var TS_SITEKEY = box.dataset.sitekey || '';
  if (!ENDPOINT) return;
  var input = document.getElementById('haskq');
  var btn = document.getElementById('haskgo');
  var out = document.getElementById('haskout');
  var whyCut = window.askWhyCut;
  var thread = [], busy = false;
  /* The shared feedback dialog cannot see this client's conversation, so hand it over. Read
     from the thread rather than scraped off the page, so what gets attached is exactly what
     was said and not whatever the DOM holds after a Start over. */
  window.askLastExchange = function(){
    for (var i = thread.length - 1; i > 0; i--) {
      if (thread[i].role === 'assistant') {
        return 'Q. ' + thread[i - 1].content + '\n\nA. ' + thread[i].content;
      }
    }
    return '';
  };


  /* THE HUMAN CHECK.
     Rendered explicitly so reset() and the callbacks have a widget to act on,
     and invisible unless Cloudflare wants a person.

     WHAT BROKE (owner, December 12th, 2026: "I put a question and it just
     errors out on pass the human check. It doesn't even work"). The old
     client waited 15 seconds for a pass, and when none came it posted the
     question with NO pass at all. The worker refuses that every time, by
     design, so the reader waited out a check they could not see and was then
     told "finish the human check first". Three things were missing and are
     here now.
       - When Cloudflare asks for a tap, the widget is hidden until then and
         it used to appear under the field, behind a phone keyboard. Now the
         keyboard is dropped, the widget is scrolled into view with one plain
         line above it, and the clock stops while a person is being asked.
       - A run that errors or stalls is restarted, twice, before giving up.
       - A question is NEVER posted without a pass. If the check can't finish
         in this browser the reader is told so, with a retry and with the
         docket's own engine, which answers in the page and needs no check. */
  var tsId = null, tsToken = '', tsErr = '', tsTap = false, tsBlocked = false;
  var tsShown = false, waiting = false;
  var check = document.getElementById('haskcheck');
  var slot = document.getElementById('haskts');
  /* The check starts when a pointer first crosses the box, so a tap it wants
     is held back until the reader is in the field or has a question waiting.
     A mouse passing over on its way down the page is not met by a checkbox.
     Once shown it stays until it is done, because tapping it takes focus off
     the field. The widget is only clipped while a tap is being held back, so
     an ordinary run is laid out exactly as Cloudflare left it. */
  function syncCheck(){
    if (!tsTap) tsShown = false;
    else if (waiting || document.activeElement === input) tsShown = true;
    box.classList.toggle('needtap', tsShown);
    box.classList.toggle('holdtap', tsTap && !tsShown);
    if (check) check.hidden = !tsShown;
  }
  function needTap(on){ tsTap = !!on; syncCheck(); }
  function armTurnstile(){
    if (box.dataset.ts || !TS_SITEKEY) return;
    box.dataset.ts = '1';
    window.haskTurnstileReady = function(){
      tsBlocked = false;
      try {
        tsId = turnstile.render(slot, {
          sitekey: TS_SITEKEY, theme: 'dark', size: 'flexible',
          appearance: 'interaction-only',
          callback: function(t){ tsToken = t || ''; tsErr = ''; needTap(false); },
          /* Returning true tells the widget the page is handling it, which
             this page does by restarting the run in token(). */
          'error-callback': function(code){ tsToken = ''; tsErr = String(code || 'error'); return true; },
          'expired-callback': function(){ tsToken = ''; },
          'timeout-callback': function(){
            tsToken = ''; needTap(false);
            try { turnstile.reset(tsId); } catch (e) {}
          },
          'before-interactive-callback': function(){ needTap(true); },
          'after-interactive-callback': function(){ needTap(false); },
          'unsupported-callback': function(){ tsErr = 'unsupported'; }
        });
      } catch (e) { tsId = null; tsErr = 'render'; }
    };
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?onload=haskTurnstileReady&render=explicit';
    s.async = true; s.defer = true;
    /* A content blocker or a network that drops Cloudflare. Known at once,
       so the reader is not made to wait out a script that is never coming. */
    s.onerror = function(){ tsBlocked = true; };
    document.head.appendChild(s);
  }
  /* Single use. Cleared after every send and the widget reset, which re-runs
     it and has the next one ready before the next question is finished. */
  function spendToken(){
    tsToken = ''; tsErr = '';
    if (TS_SITEKEY && window.turnstile && tsId !== null) {
      try { turnstile.reset(tsId); } catch (e) {}
    }
  }
  function humanErr(why){
    var e = new Error('human check');
    e.human = why || 'slow';
    return e;
  }
  /* Resolves with a real pass or rejects. It never resolves empty while a
     sitekey is set, because an empty pass is a guaranteed refusal. */
  function token(setStage){
    if (!TS_SITEKEY) return Promise.resolve('');
    armTurnstile();
    if (tsToken) return Promise.resolve(tsToken);
    setStage('Passing the human check');
    waiting = true; syncCheck();
    return new Promise(function(resolve, reject){
      var quiet = 0, held = 0, restarts = 0, showing = false;
      function end(){ clearInterval(t); waiting = false; }
      function restart(){
        restarts += 1; tsErr = '';
        setStage('Finishing the human check');
        try { turnstile.reset(tsId); } catch (e) {}
      }
      var t = setInterval(function(){
        if (tsToken) { end(); needTap(false); resolve(tsToken); return; }
        if (tsBlocked && !window.turnstile) { end(); reject(humanErr('blocked')); return; }
        if (tsTap) {
          /* A person is being asked for one tap. That is not a stall, so the
             twenty second clock below does not run while they are. */
          if (!showing) {
            showing = true; syncCheck();
            setStage('One tap needed. Confirm you are a person in the box under the field');
            try { input.blur(); } catch (e) {}
            if (slot && slot.scrollIntoView) slot.scrollIntoView({behavior: 'smooth', block: 'center'});
          }
          if (++held > 1800) { end(); needTap(false); reject(humanErr('untapped')); }
          return;
        }
        if (showing) { showing = false; setStage('Finishing the human check'); }
        quiet += 1;
        var live = window.turnstile && tsId !== null;
        /* An errored run is restarted, twice. A third error is the answer. */
        if (tsErr) {
          if (live && restarts < 2) { restart(); return; }
          end(); reject(humanErr(tsErr)); return;
        }
        /* No pass and no error after six seconds is a run that stalled
           between loading and executing. One clean start clears it. */
        if (live && quiet === 60 && restarts === 0) { restart(); return; }
        if (quiet > 200) { end(); reject(humanErr('slow')); }
      }, 100);
    });
  }

  /* A cited decision becomes a link into the docket. The homepage has no
     index, so the slug is prettified rather than looked up; the docket page
     titles the same link from data it already carries. */
  function cites(target, text){
    var re = /\[\[([a-z0-9-]+)\]\]/g, at = 0, m;
    while ((m = re.exec(text)) !== null) {
      if (m.index > at) target.appendChild(document.createTextNode(text.slice(at, m.index)));
      var a = document.createElement('a');
      a.className = 'cite'; a.href = 'docket/' + m[1] + '/';
      a.textContent = m[1].replace(/-/g, ' ');
      target.appendChild(a); at = m.index + m[0].length;
    }
    if (at < text.length) target.appendChild(document.createTextNode(text.slice(at)));
  }

  function reset(){
    if (busy) return;
    thread = [];
    box.classList.remove('answering');
    out.hidden = true; out.innerHTML = '';
    input.value = ''; input.focus();
  }

  function ask(){
    if (busy) return;
    var q = input.value.trim(); if (!q) return;
    busy = true;
    btn.disabled = true; btn.classList.add('busy');
    box.classList.add('answering');
    thread.push({ role: 'user', content: q });

    out.hidden = false;
    var oldFoot = out.querySelector('.haskfrom');
    if (oldFoot) oldFoot.remove();
    var oldNext = out.querySelector('.hasknext');
    if (oldNext) oldNext.remove();
    var asked = document.createElement('div');
    asked.className = 'haskq'; asked.textContent = q;
    out.appendChild(asked);
    var body = document.createElement('div');
    body.className = 'haska';
    out.appendChild(body);
    input.value = '';
    /* The question goes to the top and the answer arrives under it. The nav
       is sticky and two rows tall on a phone, so its height is measured
       rather than guessed. */
    var nav = document.querySelector('.topnav');
    window.scrollTo({ behavior: 'smooth',
      top: asked.getBoundingClientRect().top + window.pageYOffset -
           ((nav ? nav.getBoundingClientRect().height : 0) + 16)});

    var stage = null, para = null, started = false, said = [];
    function setStage(t){
      if (!stage) { body.textContent = ''; stage = document.createElement('div');
                    stage.className = 'haskstage'; body.appendChild(stage); }
      stage.textContent = t;
    }
    function addSentence(t){
      if (stage) { stage.remove(); stage = null; }
      if (!started) { started = true; para = document.createElement('p'); body.appendChild(para); }
      var span = document.createElement('span');
      span.className = 'haskseg';
      cites(span, (para.childNodes.length ? ' ' : '') + t);
      para.appendChild(span);
      said.push(t);
    }
    function handle(ev){
      if (ev.stage) setStage(ev.stage);
      else if (ev.sentence) addSentence(ev.sentence);
      else if (ev.withheld) {
        if (stage) { stage.remove(); stage = null; }
        var st = document.createElement('div'); st.className = 'haskstop';
        st.textContent = started
          ? 'The rest was withheld because ' + whyCut(ev.withheld) + '.'
          : 'None of that answer is shown, because ' + whyCut(ev.withheld) + '.';
        body.appendChild(st);
      } else if (ev.capped) {
        /* THE MONTH'S CEILING, SAID FOR THIS PAGE. The worker sends its own
           sentence and that sentence names the engine above the field and the
           archive button below it, because it was written when the only box
           was the docket's. Neither of those things is on the front page, so
           repeating it here would point a reader at two doors that are not
           there, at the one moment the box has nothing else to give them.
           The worker's copy is fine where it came from and this is not it. */
        if (stage) { stage.remove(); stage = null; }
        if (!started) {
          body.textContent = 'That is this month\'s last written answer. ';
          var a = document.createElement('a');
          a.className = 'cite'; a.href = 'docket/';
          a.textContent = 'The docket still answers every question about a tracked decision';
          body.appendChild(a);
          body.appendChild(document.createTextNode(', in your own browser, free.'));
        }
      } else if (ev.error) {
        if (stage) { stage.remove(); stage = null; }
        if (!started) body.textContent = ev.error;
      }
    }
    function finish(){
      /* What it said goes back into the thread so a follow-up can refer to
         it. Only the part that survived the guard: a sentence the reader
         never saw must not be one the model can build on either. */
      if (said.length) thread.push({ role: 'assistant', content: said.join(' ') });
      else thread.pop();
      busy = false;
      btn.disabled = false; btn.classList.remove('busy');
      spendToken();
      if (out.querySelector('.haskfrom')) return;
      /* The closing offer, as one press. Same rule as the docket box and the
         same shared function, so the two pages can't decide differently about
         what counts as an offer. Fills the field only; sending is the
         reader's second press, because sending is what costs. */
      var nextQ = said.length ? window.askFollowUp(said[said.length - 1]) : null;
      if (nextQ) {
        var nb = document.createElement('button');
        nb.type = 'button'; nb.className = 'hasknext';
        nb.textContent = 'Yes, show me';
        nb.addEventListener('click', function(){
          input.value = nextQ;
          input.focus();
          try { input.setSelectionRange(nextQ.length, nextQ.length); } catch (e) {}
          nb.remove();
        });
        out.appendChild(nb);
      }
      var f = document.createElement('div'); f.className = 'haskfrom';
      if (started) {
        var note = document.createElement('span');
        note.textContent = 'Written from the tracked record. Every figure checked against it.';
        f.appendChild(note);
        var a = document.createElement('a');
        a.href = 'docket/'; a.textContent = 'Open the full docket';
        f.appendChild(a);
      }
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'haskagain'; b.textContent = 'Start over';
      b.addEventListener('click', reset);
      f.appendChild(b);
      out.appendChild(f);
    }

    /* WHEN THE CHECK CAN'T FINISH HERE. Said plainly, with the question put
       back in the field, a retry, and the docket's engine, which answers in
       the reader's own browser and needs no check at all. The short code is
       Cloudflare's own, so a report of this names its cause. */
    function checkFailed(why){
      if (stage) { stage.remove(); stage = null; }
      needTap(false);
      body.textContent = '';
      var f = document.createElement('div'); f.className = 'haskfail';
      f.setAttribute('data-why', why);
      f.appendChild(document.createTextNode(
        why === 'blocked'
          ? 'This browser blocked the human check, so the question was not sent.'
          : why === 'refused'
            ? 'The answer service turned the human check down twice, so no answer was written.'
            : why === 'untapped'
              ? 'The human check was left waiting, so the question was not sent.'
              : 'The human check did not finish in this browser, so the question was not sent.'));
      var code = document.createElement('span'); code.className = 'haskwhy';
      code.textContent = 'CHECK ' + String(why).toUpperCase();
      f.appendChild(code);
      var ways = document.createElement('div'); ways.className = 'haskways';
      var again = document.createElement('button');
      again.type = 'button'; again.className = 'haskway haskretry';
      again.textContent = 'TRY AGAIN';
      again.addEventListener('click', function(){
        if (busy) return;
        asked.remove(); body.remove();
        var n = out.querySelector('.haskfrom'); if (n) n.remove();
        input.value = q; spendToken(); ask();
      });
      ways.appendChild(again);
      var a = document.createElement('a');
      a.className = 'haskway haskdocket';
      a.href = 'docket/?q=' + encodeURIComponent(q);
      a.textContent = 'ANSWER IT ON THE DOCKET';
      ways.appendChild(a);
      f.appendChild(ways);
      body.appendChild(f);
      input.value = q;
    }

    function read(r){
      if (!r.body || !r.body.getReader) {
        return r.text().then(function(t){
          t.split('\n').forEach(function(l){
            if (l.trim()) { try { handle(JSON.parse(l)); } catch (e) {} } });
        });
      }
      var reader = r.body.getReader(), dec = new TextDecoder(), buf = '';
      return (function pump(){
        return reader.read().then(function(res){
          if (res.done) {
            if (buf.trim()) { try { handle(JSON.parse(buf)); } catch (e) {} }
            return;
          }
          buf += dec.decode(res.value, {stream: true});
          var lines = buf.split('\n'); buf = lines.pop();
          for (var i = 0; i < lines.length; i++) {
            if (!lines[i].trim()) continue;
            try { handle(JSON.parse(lines[i])); } catch (e) {}
          }
          return pump();
        });
      })();
    }
    /* A 403 is the worker refusing the pass, and nothing else returns one. A
       pass is single use and short lived, so a refused one is replaced and
       the question sent once more before anybody is told anything. */
    function send(attempt){
      return token(setStage).then(function(tok){
        setStage('Reading the record');
        return fetch(ENDPOINT + '/answer', {
          method: 'POST', headers: {'content-type': 'application/json'},
          body: JSON.stringify({ messages: thread, turnstile_token: tok || null })});
      }).then(function(r){
        if (r.status === 403 && TS_SITEKEY) {
          spendToken();
          if (attempt < 2) return send(attempt + 1);
          throw humanErr('refused');
        }
        return read(r);
      });
    }
    send(1).catch(function(e){
      if (e && e.human) { if (!started) checkFailed(e.human); return; }
      if (stage) { stage.remove(); stage = null; }
      if (!started) body.textContent = 'That answer did not come back. Try again in a moment.';
    }).then(finish, finish);
  }

  /* THE STARTERS ASK IN ONE PRESS. Unlike the closing offer above, which only
     fills the field, because that one is a different question every time and
     a mis-tap would spend. These are the same few questions for every reader,
     and the worker serves an identical question from its cache, so a press
     here costs a model call at most once per question per edition of the
     record. */
  Array.prototype.forEach.call(box.querySelectorAll('.hasktry'), function(b){
    b.addEventListener('click', function(){
      if (busy) return;
      input.value = b.textContent;
      ask();
    });
  });

  /* THE CHECK STARTS WHEN A READER REACHES FOR THE BOX, AND NOT BEFORE. A
     pointer over it, a touch on it or focus in it, whichever comes first, so
     the pass is usually earned before the question is finished. It does not
     start on page load, though that would be faster, because the privacy page
     promises that nothing leaves this site until the reader does something,
     and a visitor who only came to read has not. */
  ['pointerenter', 'pointerdown', 'touchstart', 'focusin'].forEach(function(ev){
    box.addEventListener(ev, armTurnstile, {passive: true});
  });

  input.addEventListener('focus', function(){ box.classList.add('on'); armTurnstile(); syncCheck(); });
  input.addEventListener('blur', function(){ box.classList.remove('on'); });
  input.addEventListener('keydown', function(e){
    if (e.key === 'Enter') { e.preventDefault(); ask(); }
  });
  btn.addEventListener('click', ask);
})();
"""


def home_ask_starters(today):
    """Up to four questions the front page offers, from the docket's own lists.

    The docket's smart views and its starter strip are built from the ledger
    and gated by ask_answers.py's self-test, so a question offered here is one
    the record answers today. Nothing is hand-typed, so nothing goes stale.
    """
    try:
        data = ask_answers.build(today)
    except Exception:
        return []
    out = []
    for q in [v.get("q") for v in data.get("views", []) if v.get("ids")] + list(data.get("try", [])):
        if q and q not in out and len(q) <= 34:
            out.append(q)
        if len(out) == 4:
            break
    return out


def home_ask_html(n, today=None):
    """The homepage ask box. Emitted only when there is an endpoint to ask.

    A field that cannot answer is worse than no field, so with ASK_ENDPOINT
    unset this renders nothing at all and the page reads exactly as it did
    before the box existed.
    """
    if not ASK_ENDPOINT:
        return ""
    tries = "".join('<button type="button" class="hasktry">%s</button>' % esc(q)
                    for q in (home_ask_starters(today) if today else []))
    tries_html = f'<div class="hasktries" id="hasktries">{tries}</div>' if tries else ""
    return f"""<div class="hask" id="hask" data-reveal
     data-endpoint="{esc(ASK_ENDPOINT)}" data-sitekey="{esc(TS_SITEKEY)}">
<p class="hasklab">ASK ALASKA AI</p>
<div class="haskout" id="haskout" hidden></div>
<div class="haskshell">
  <svg class="haskicon" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9"
    r="6" stroke="currentColor" stroke-width="1.7"/><path d="m13.5 13.5 4 4"
    stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>
  <label class="vh" for="haskq">Ask about any AI decision in Alaska</label>
  <input id="haskq" type="text" autocomplete="off" spellcheck="false" enterkeyhint="send"
         placeholder="Ask about any AI decision in Alaska">
  <button type="button" class="haskgo" id="haskgo" aria-label="Ask this question">
    <svg viewBox="0 0 24 24" aria-hidden="true" fill="none"><path d="M5 12h12M12 6l6 6-6 6"
      stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
  </button>
</div>
<p class="haskcheck" id="haskcheck" hidden>One tap on the box below confirms you are a person. Your answer starts right after.</p>
<div id="haskts"></div>
{tries_html}
<p class="hasknote">Answers are written from the {n} tracked decisions and checked against the record. Model in training.
<button type="button" class="askfblink" data-askfb>Send feedback</button></p>
</div>
""" + feedback_dialog()

# WHAT BOTH ASK BOXES SHARE, WHICH IS EXACTLY ONE THING.
#
# The docket box and the homepage box are separate clients on purpose. The
# docket box carries the in-page engine and its 114 KB index, which answers
# almost everything for free and instantly; the homepage box carries none of
# that, because tripling the front page's weight to put a search index on it
# would be a poor trade for a reader who has not asked a question yet.
#
# But they say the same sentence when the guard stops an answer, and a guard's
# wording is not a thing to keep two copies of. Two pages telling a reader
# different stories about the same refusal is the failure this prevents.
#
# SAY WHICH CHECK STOPPED IT. Both lanes have always sent the reason, numeral
# or citation or verdict, and the pages threw it away and printed one sentence
# covering all three. That cost twice over. A reader was told an answer was cut
# without being told what KIND of thing was cut, which reads as the box being
# flaky rather than the box being strict, and strict is the whole product. And
# nobody watching it could tell whether the gas question was tripping the
# no-verdict rule, the one this site cares most about, or merely reaching for a
# figure. The flagship question was cut on every run for weeks with the reason
# sitting unread in the payload.
# FEEDBACK GOES TO EMAIL WITH NO BACKEND. formsubmit.co takes the POST and
# forwards it, so this needs no server, no secret and nothing to keep running.
# The ajax variant returns JSON rather than redirecting, which keeps a reader on
# the page they were reading. Same alias the services form already posts to,
# because it is the same mailbox and it is already activated. _subject tells the
# two apart in the inbox.
FEEDBACK_ACTION = "https://formsubmit.co/ajax/228f72bce4f9b0e50b49d8d501374771"
FEEDBACK_SUBJECT = "Alaska AI, feedback on the search"


def feedback_dialog():
    """The feedback form. Emitted on both pages that carry an ask box.

    A NATIVE <dialog>, so focus trapping, escape to close, an inert background
    and the top layer come from the browser rather than from a few hundred lines
    that are wrong on one phone.

    WHAT IT SENDS IS ON SCREEN BEFORE IT SENDS. The last exchange is the most
    useful thing a reader can attach to "that answer was wrong", and attaching
    it quietly would be collecting somebody's conversation without saying so.
    """
    return (
        '<dialog class="askfb" id="askfb" aria-labelledby="askfbh">'
        '<form id="askfbform" method="POST" action="%s">'
        '<h2 id="askfbh">Model in training</h2>'
        '<p class="askfbnote">The search writes from the published record and is '
        'checked against it line by line. If an answer missed something or read oddly, that is worth knowing.</p>'
        '<label class="askfbl" for="askfbtext">What happened</label>'
        '<textarea id="askfbtext" name="feedback" rows="4" required '
        'placeholder="The answer missed something, or read oddly, or stopped short">'
        '</textarea>'
        '<label class="askfbl" for="askfbmail">Email, only if you want a reply</label>'
        '<input id="askfbmail" name="email" type="email" autocomplete="email" '
        'placeholder="Optional">'
        '<label class="askfbcheck" id="askfbattachrow" hidden>'
        '<input type="checkbox" id="askfbattach" checked>'
        '<span>Attach the last question and answer</span></label>'
        '<pre class="askfbctx" id="askfbctxview" hidden></pre>'
        '<input type="hidden" name="_subject" value="%s">'
        '<input type="hidden" name="_captcha" value="false">'
        '<input type="hidden" name="_template" value="table">'
        '<input type="hidden" name="exchange" id="askfbctx">'
        '<p class="askfbmsg" id="askfbmsg" role="status" aria-live="polite"></p>'
        '<div class="askfbrow">'
        '<button type="submit" class="askfbsend" id="askfbsend">Send</button>'
        '<button type="button" class="askfblink" id="askfbclose">Close</button>'
        '</div></form></dialog>' % (FEEDBACK_ACTION, FEEDBACK_SUBJECT)
    )


ASK_COMMON_JS = r"""
(function(){
  'use strict';
  /* THE FEEDBACK DIALOG, DRIVEN ONCE FOR BOTH BOXES.
     The two clients are separate on purpose and neither can see the other's thread, so each
     one sets window.askLastExchange and this reads it. A hook rather than a shared variable,
     because the docket box and the homepage box hold their conversations differently and
     always will. */
  function wireFeedback(){
    var fb = document.getElementById('askfb');
    if (!fb) return;
    var form = document.getElementById('askfbform');
    var msg = document.getElementById('askfbmsg');
    var ctx = document.getElementById('askfbctx');
    var view = document.getElementById('askfbctxview');
    var row = document.getElementById('askfbattachrow');
    var box = document.getElementById('askfbattach');
    var go = document.getElementById('askfbsend');

    function last(){
      try { return (window.askLastExchange && window.askLastExchange()) || ''; }
      catch (e) { return ''; }
    }
    window.askOpenFeedback = function(){
      var ex = last();
      /* No exchange, no offer to attach one. An unticked box beside an empty panel is a
         question a reader has to work out the answer to. */
      row.hidden = !ex; view.hidden = !ex; view.textContent = ex;
      if (box) box.checked = !!ex;
      msg.textContent = ''; go.disabled = false;
      if (typeof fb.showModal === 'function') fb.showModal(); else fb.setAttribute('open','');
      var t = document.getElementById('askfbtext'); if (t) t.focus();
    };
    document.getElementById('askfbclose').addEventListener('click', function(){
      if (typeof fb.close === 'function') fb.close(); else fb.removeAttribute('open');
    });
    if (box) box.addEventListener('change', function(){ view.hidden = !box.checked; });
    form.addEventListener('submit', function(e){
      e.preventDefault();
      ctx.value = (box && box.checked) ? last() : '';
      go.disabled = true; msg.textContent = 'Sending';
      fetch(form.action, {method:'POST',
        headers:{'content-type':'application/json','accept':'application/json'},
        body: JSON.stringify(Object.fromEntries(new FormData(form).entries()))})
        .then(function(r){ if (!r.ok) throw new Error('bad'); 
          msg.textContent = 'Thanks. That goes straight to a person.';
          form.reset(); view.hidden = true;
          setTimeout(function(){
            if (typeof fb.close === 'function') fb.close(); else fb.removeAttribute('open');
          }, 1600);
        })
        .catch(function(){
          msg.textContent = 'That did not send. Try again in a moment.';
          go.disabled = false;
        });
    });
    /* Every control that opens it, on either page. */
    var opens = document.querySelectorAll('[data-askfb]');
    for (var i = 0; i < opens.length; i++) {
      opens[i].addEventListener('click', function(){ window.askOpenFeedback(); });
    }
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', wireFeedback);
  } else { wireFeedback(); }

  window.askWhyCut = function(reason){
    return ({
      numeral: 'it stated a figure the record does not carry',
      citation: 'it named a decision that is not on the record',
      verdict: 'it made a call on gas adequacy, which this record never makes'
    })[reason] || 'it could not be checked against the record';
  };

  /* Every answer closes by offering the obvious next question, written from
     what it just said. Until now the reader had to retype that offer as their
     own question, which is the one bit of work the box was making a person do
     that it plainly knew how to do for them.
     Returns the question to LOAD INTO THE FIELD, or null. It never submits:
     pressing send is a metered model call, the page says so above the button,
     and a feature that spends money on a mis-tap would make that sentence a
     lie. One press fills, a second sends, and between them the reader can read
     and edit what they are about to ask.
     Only the shapes the system prompt actually produces are rewritten. A
     trailing question that is not an offer, which is rare, gets no chip at
     all, because guessing at it is how a button ends up asking something
     nobody meant. */
  window.askFollowUp = function(sentence){
    var s = String(sentence || '').trim(), m;
    if (s.length < 8 || s.length > 220 || s.charAt(s.length - 1) !== '?') return null;
    /* "want me to" before "want": the general pattern would swallow the "me
       to" and hand back "Show me me to break down the filings." */
    if ((m = s.match(/^(?:and\s+|so\s+)?(?:do you\s+)?want me to\s+(.+)\?$/i)))
      return 'Yes, ' + m[1] + '.';
    if ((m = s.match(/^(?:and\s+|so\s+)?(?:do you\s+)?want\s+(.+)\?$/i)))
      return 'Show me ' + m[1] + '.';
    if ((m = s.match(/^(?:and\s+|so\s+)?(?:would you like|shall i|should i)\s+(?:me\s+)?(?:to\s+)?(.+)\?$/i)))
      return 'Yes, ' + m[1] + '.';
    return null;
  };
})();
"""

ASK_JS = r"""
(function(){
  var box = document.getElementById('qbox');
  if (!box) return;
  var agentBox = document.getElementById('qagent');
  var agentReset = document.getElementById('qagentreset');
  var chatMedia = window.matchMedia('(max-width:620px)');
  var DATA;
  try { DATA = JSON.parse(document.getElementById('qdata').textContent); }
  catch (e) { return; }

  var input = document.getElementById('qq');
  var gTyped = document.getElementById('qgt');
  var gRest = document.getElementById('qgr');
  var panel = document.getElementById('qres');
  var views = document.getElementById('qviews');
  var tries = document.getElementById('qtries');
  var nears = document.getElementById('qnears');
  var count = document.getElementById('qcount');
  var meter = document.getElementById('qmeter');
  var ENDPOINT = box.getAttribute('data-endpoint') || '';
  var TS_SITEKEY = box.getAttribute('data-sitekey') || '';

  /* membership_refs=1 encodes only facet/view ids as index positions.
     Legacy strings stay literal, including numeric-looking and unknown ids. */
  function expandMemberships(data) {
    if (data.membership_refs === undefined) return;
    if (data.membership_refs !== 1) throw new Error('Unknown membership format');
    function expand(entry) {
      entry.ids = entry.ids.map(function (ref) {
        if (typeof ref === 'string') return ref;
        if (!Number.isInteger(ref) || ref < 0 || ref >= data.index.length)
          throw new Error('Invalid membership reference');
        return data.index[ref].id;
      });
    }
    Object.keys(data.facets || {}).forEach(function (name) {
      data.facets[name].forEach(expand);
    });
    (data.views || []).forEach(expand);
  }
  try { expandMemberships(DATA); } catch (e) { return; }
  var IDX = DATA.index, FAC = DATA.facets, NALL = IDX.length;
  /* A row flagged h shipped its hay without the opening it shares with its own
     title, kind, decider, place, summary and howto fields. Rebuild that opening
     with the rule ask_answers.py used (lowercase, collapse spaces, skip a part
     already inside) so the hay searched here is the one built there. */
  (function () {
    var F = ['title', 'kind', 'decider', 'where', 'summary', 'howto'], i, k, h, s;
    /* kind and agency ship only when they differ from their fixed values
       (ask_answers.py KIND_LABEL, and the first of agencies), so put them
       back first, because kind is part of the hay opening rebuilt below. */
    var KL = {'state-land-lease': 'state land lease', 'federal-lease': 'federal lease',
              'regulatory-docket': 'regulatory docket', 'utility-decision': 'utility decision',
              'procurement': 'procurement', 'legislation': 'legislation', 'grant': 'grant',
              'other': 'decision'};
    var OL = DATA.ol;
    for (i = 0; i < NALL; i++) {
      if (OL && IDX[i].outlets) IDX[i].outlets = IDX[i].outlets.map(function (n) {
        return typeof n === 'number' ? OL[n] : n; });
      if (IDX[i].kind === undefined) IDX[i].kind = KL[IDX[i].kindKey] || 'decision';
      if (IDX[i].agency === undefined) IDX[i].agency = (IDX[i].agencies && IDX[i].agencies[0]) || '';
      /* Empty fields and a `checked` equal to `moved` ship absent
         (ask_answers.py EMPTY_DEFAULTS), so put them back. */
      if (IDX[i].on === undefined) IDX[i].on = '';
      if (IDX[i].onLabel === undefined) IDX[i].onLabel = '';
      if (IDX[i].role === undefined) IDX[i].role = '';
      if (IDX[i].where === undefined) IDX[i].where = '';
      if (IDX[i].alias === undefined) IDX[i].alias = [];
      if (IDX[i].at === undefined) IDX[i].at = null;
      if (IDX[i].checked === undefined) IDX[i].checked = IDX[i].moved || '';
    }
    for (i = 0; i < NALL; i++) {
      if (!IDX[i].h) continue;
      h = '';
      for (k = 0; k < F.length; k++) {
        s = String(IDX[i][F[k]] || '').toLowerCase().replace(/\s+/g, ' ').trim();
        if (s && h.indexOf(s) === -1) h = h ? h + ' ' + s : s;
      }
      IDX[i].hay = h + (IDX[i].hay ? ' ' + IDX[i].hay : '');
    }
    /* statusLabel ships only when it differs from the fixed label of its
       status (ask_answers.py STATUS_LABEL), so put the label back here. */
    var SL = {'open-for-comment': 'open for comment', 'pending-decision': 'pending a decision',
              'decided': 'decided', 'closed': 'closed', 'watching': 'being watched'};
    for (i = 0; i < NALL; i++) {
      if (!IDX[i].statusLabel) IDX[i].statusLabel = SL[IDX[i].status] || IDX[i].status;
    }
  })();
  var byId = {}, bi;
  for (bi = 0; bi < NALL; bi++) byId[IDX[bi].id] = IDX[bi];

  var sel = -1, shown = [], deepBusy = false, plainBusy = false, lastAns = null;
  /* Set when the worker says the archive lane is switched off. A door that
     answered 503 once will answer 503 every time, so it stops being offered
     for the rest of this visit rather than inviting a second press. */
  var deepOff = false;
  /* The conversation. Held in the page only: nothing is stored anywhere, it
     goes when the tab does, and it is what makes "what about the other one"
     mean something. The worker keeps no session either; the thread travels
     with each question. */
  var thread = [];
  /* The shared feedback dialog cannot see this client's conversation, so hand it over. Read
     from the thread rather than scraped off the page, so what gets attached is exactly what
     was said and not whatever the DOM holds after a Start over. */
  window.askLastExchange = function(){
    for (var i = thread.length - 1; i > 0; i--) {
      if (thread[i].role === 'assistant') {
        return 'Q. ' + thread[i - 1].content + '\n\nA. ' + thread[i].content;
      }
    }
    return '';
  };

  /* =================================================================
     WORDS
     ================================================================= */

  function esc(s){ var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function rx(s){ return String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }

  // One spelling for anything that arrives from a keyboard. Curly quotes come
  // from phones, and stripping punctuation is what lets a typed question and
  // a catalogued one compare as equal.
  function norm(s){
    return String(s).toLowerCase()
      .replace(/[\u2018\u2019]/g, "'")
      .replace(/[^a-z0-9'\s-]/g, ' ')
      .replace(/\s+/g, ' ').trim();
  }
  function bag(str){
    var o = {}, a = str.split(' ');
    for (var i = 0; i < a.length; i++) o[a[i]] = 1;
    return o;
  }

  // Words that carry no filter. A question phrased as a question has to rank
  // the same as the bare keywords inside it, or the polite reader gets worse
  // answers than the terse one.
  var STOP = bag("a about all am an and another any anybody anything are as at " +
    "be been being both but by can cant come could did do does doing done dont " +
    "each else even ever every everything few for from get give go going got " +
    "had has have having he her here hers him his how i if in into is it its " +
    "just know let like made make many may me might more most much must my need " +
    "no nor not now of off on once one only or other our out over own please " +
    "put really right said same say see seen shall she should show so some " +
    "care cares live lives living near nearby around deal stop help worry " +
    "worried learn find finding looking look mine ours theirs anyone someone " +
    "someone something still such take tell than that thats the their them then " +
    "there these they thing things think this those though to too under until " +
    "happening happen happens going occurring involve involves involving " +
    "related regarding concerning matter matters stuff everybody nothing " +
    "decision decisions item items entry entries record records docket " +
    "up us use used using very want was way we well were what whats when where " +
    "which while who whom whose why will with within would yeah yes yet you your");

  // What SHAPE of answer is wanted. Read off the whole phrase and not off
  // tokens, because "how many" and "how do i" share a word and are not the
  // same question. First rule that matches wins, so the specific ones lead.
  //
  // A rule that fires CONSUMES its own words. This is the difference between
  // a question and a search. "When is the next deadline" is not a request for
  // records containing the word deadline, it is a request for dates, and
  // leaving those words in the keyword pool made it match the one summary
  // that happens to say deadline and miss the other eight dates entirely.
  var QRULES = [
    ['cnt', /\bhow (?:many|much)\b|\bcount\b|\bhow big\b|\bhow long a list\b/],
    ['since', /\bwhen did\b[^?]*\b(?:start|started|begin|began)\b|\bsince when\b|\bhow long has\b|\bhow old\b/],
    ['when', /^when\b|\bwhen (?:does|do|is|are|will|did|would|can)\b/],
    ['how', /\b(?:can|could|may|should) (?:i|we|the public|anyone|someone|people)\b|\bhow (?:do|can|could|would|might) (?:i|we|you|anyone|someone|people)\b|\bcomment\b|\btestif|\bparticipat|\btake part\b|\bhave a say\b|\bweigh in\b|\bbe heard\b|\bpublic input\b|\bspeak up\b|\bobject\b/],
    ['who', /\bwho\b|\bwhose\b|\bwhich (?:agency|body|department|commission|board|office|one decides)\b|\bwhat (?:agency|body|department|commission|board|office)\b|\bdecided by\b|\bdecid(?:e|es|ed|ing)\b|\bin charge\b|\bresponsible\b|\bsigns off\b/],
    ['since', /\bsince when\b|\bhow long has\b|\bfirst (?:seen|tracked|added|noticed)\b|\bstart(?:ed)?\b|\btracking since\b|\bhow old\b/],
    ['when', /\bwhen\b|\bwhat (?:date|day|time)\b|\bdeadline\b|\bdue\b|\bhow soon\b|\bclose[sd]?\b|\bclosing\b|\bexpire[sd]?\b|\bcut ?off\b/],
    ['where', /\bwhere (?:is|are|does|do|will|would|about)\b|\bwhat (?:location|place|site)\b|\bwhich (?:borough|town|city|region|part of alaska)\b|\blocated\b|\bwhereabouts\b/],
    ['next', /\bhappens? next\b|\bwhat is next\b|\bwhats? next\b|\bwhat comes next\b|\bnext step\b|\bnext up\b|\bthen what\b|\bwhat follows\b/],
    ['chg', /\bchanged?\b|\bmoved?\b|\bupdate[sd]?\b|\bnews\b|\blately\b|\brecent(?:ly)?\b|\bhappened\b|\bany movement\b|\bwhat is new\b/],
    ['src', /\bsources?\b|\bcitations?\b|\bcite[sd]?\b|\bproof\b|\bevidence\b|\bread more\b|\blinks?\b|\bdocuments?\b|\bfilings?\b|\bwhere did (?:you|this) (?:get|come)\b|\bback(?:ed|ing) this\b/],
    ['stat', /\bstatus\b|\bdecided\b|\bsettled\b|\bresolved\b|\bfinished\b|\bstill (?:open|pending|going|live)\b|\bhas it been\b|\boutcome\b|\bresult\b|\bover yet\b/],
    ['kind', /\bwhat kind\b|\bwhat type\b|\bwhat sort\b|\bcategory\b|\bwhat class\b/],
    ['where', /\bwhere\b/],
    ['what', /\bwhat is\b|\bwhat are\b|\btell me\b|\bexplain\b|\bwhy\b|\bdetails?\b|\bsummar|\babout\b/]
  ];
  var CONSUME = {
    cnt: /\b(?:how|many|much|count|number|total)\b/g,
    how: /\b(?:comment|comments|commenting|testify|testimony|participate|participating|input|feedback|say|speak|heard|weigh|part|object|objection|public|able)\b/g,
    who: /\b(?:who|whose|decide|decides|decided|deciding|decision|decisions|agency|agencies|body|bodies|department|commission|board|office|charge|responsible|behind|runs|running)\b/g,
    when: /\b(?:when|date|dates|day|deadline|deadlines|due|soon|close|closes|closed|closing|expire|expires|cutoff|cut|off|upcoming|coming|next|timing|schedule)\b/g,
    where: /\b(?:where|location|located|place|places|site|borough|town|city|region|whereabouts)\b/g,
    next: /\b(?:next|happens|happen|step|steps|follows|then|after|upcoming|coming)\b/g,
    chg: /\b(?:change|changed|changes|move|moved|moves|update|updated|updates|news|lately|recent|recently|happened|movement|new)\b/g,
    src: /\b(?:source|sources|citation|citations|cite|cited|proof|evidence|link|links|document|documents|filing|filings|reference|references|backing|backed)\b/g,
    stat: /\b(?:status|state|decided|settled|resolved|finished|pending|outcome|result|over|yet|still|progress)\b/g,
    kind: /\b(?:kind|type|sort|category|class|classified)\b/g,
    since: /\b(?:since|start|started|starting|first|tracked|tracking|added|noticed|old|long|began)\b/g,
    what: /\b(?:tell|explain|details|detail|summary|summarise|summarize|about|why|mean|means)\b/g
  };
  function qtype(n){
    for (var i = 0; i < QRULES.length; i++) if (QRULES[i][1].test(n)) return QRULES[i][0];
    return null;
  }
  function unask(n, qt){
    if (!qt || !CONSUME[qt]) return n;
    return n.replace(CONSUME[qt], ' ').replace(/\s+/g, ' ').trim();
  }

  // A question about the RECORD rather than about anything inside it. Every
  // pattern names the record explicitly, so "what is this" resolves here and
  // "what is the STAK lease" cannot.
  var MRULES = [
    ['what', /\bwhat is (?:this|the docket|the alaska ai docket|this (?:site|page|record|thing|list))\b|\bwhat am i looking at\b|\bwhat does this (?:do|track|cover)\b/],
    ['how', /\bhow (?:is |does )?(?:this|the docket|it) (?:kept|maintained|built|made|work|works|get built|put together)\b|\bhow do you (?:track|keep|check)\b/],
    ['when', /\bhow often\b|\bhow frequently\b|\bhow current\b|\bhow fresh\b|\bwhen (?:is|was) (?:this|the docket|it) updated\b|\bhow up to date\b/],
    ['where', /\bwhere does (?:this|the) data come from\b|\bwhat are (?:your|the) sources\s*$|\bwhere do you get (?:this|your|the data)\b/],
    ['who', /\bwho (?:keeps|runs|made|writes|owns|built|is behind)\b|\bwho are you\b|\bwhose site\b/],
    ['why', /\bwhy does this exist\b|\bwhy (?:build|make|keep) this\b|\bwhat is the point\b/],
    ['ai', /\bwritten by (?:an )?ai\b|\bis this (?:ai|generated|a bot|automated|written by)\b|\bdid a (?:robot|model|bot|machine)\b|\bchatgpt\b|\bllm\b|\bhallucinat/],
    ['cost', /\bhow much does this cost\b|\bis (?:this|it) free\b|\bpaywall\b|\bsubscription fee\b|\bdo i (?:have to )?pay\b/],
    ['data', /\bdownload the data\b|\bis there an api\b|\braw data\b|\bjson\b|\bcsv\b|\bmachine readable\b|\bbulk data\b/],
    ['correct', /\bwhat if (?:something is|it is|its) wrong\b|\bhow do corrections\b|\breport (?:an |a )?(?:error|mistake|problem|correction)\b|\bfix a mistake\b|\bis this accurate\b|\bsomething is wrong\b/],
    ['search', /\bare my searches\b|\bis this private\b|\bdo you track me\b|\bcookies\b|\banalytics\b|\bwhat do you log\b/],
    ['removed', /\bget removed\b|\bdeleted\b|\btaken down\b|\bdo (?:decided )?items? (?:stay|disappear)\b/],
    ['gas', /\bgas watch\b|\bcook inlet gas\b/],
    ['subscribe', /\bsubscribe\b|\bmailing list\b|\bnewsletter\b|\bemail (?:list|updates|alerts)\b|\bnotify me\b|\bget updates\b/],
    ['contact', /\bcontact\b|\bget in touch\b|\breach you\b|\bsend (?:a )?tip\b|\bemail you\b|\bsubmit a (?:tip|decision|correction)\b/]
  ];
  function metaKey(n){
    for (var i = 0; i < MRULES.length; i++) {
      if (MRULES[i][1].test(n) && DATA.meta[MRULES[i][0]]) return MRULES[i][0];
    }
    return null;
  }

  /* =================================================================
     ENTITIES. Every named thing the record holds, matched as a PHRASE and
     longest first, so "not open" beats "open" and "north slope" beats
     "slope". This is what turns a query naming an agency from a text match
     that might work into a lookup that always does.
     ================================================================= */
  var PHRASES = [];
  (function(){
    for (var g in FAC) {
      for (var i = 0; i < FAC[g].length; i++) {
        var e = FAC[g][i];
        for (var j = 0; j < e.terms.length; j++) {
          var t = norm(e.terms[j]);
          if (t.length >= 3) PHRASES.push({t: t, g: g, k: e.key, e: e});
        }
      }
    }
    PHRASES.sort(function(a, b){ return b.t.length - a.t.length; });
  })();
  function facetOf(g, k){
    var list = FAC[g] || [];
    for (var i = 0; i < list.length; i++) if (list[i].key === k) return list[i];
    return null;
  }
  // Every facet phrase present, longest first, each consuming its own words so
  // one phrase cannot be counted twice and its words cannot also read as a
  // leftover keyword.
  function findFacets(n){
    var left = ' ' + n + ' ', out = [], seen = {};
    for (var i = 0; i < PHRASES.length; i++) {
      var p = PHRASES[i], at = left.indexOf(' ' + p.t + ' ');
      if (at === -1) continue;
      if (!seen[p.g + '/' + p.k]) { seen[p.g + '/' + p.k] = 1; out.push(p); }
      left = left.slice(0, at + 1) + left.slice(at + 1 + p.t.length);
    }
    return {hits: out, left: left.trim()};
  }

  /* =================================================================
     NEAR. Every tracked decision that has a point, measured against the
     forty two towns the map already draws, worked out at build time.

     WHY A TOWN AND NOT THE READER'S ACTUAL POSITION. Asking a browser for
     coordinates raises a permission prompt and hands this page something it
     has no business holding, on a box whose whole promise is that nothing
     leaves it. A reader naming their own town gives the same answer and
     costs them nothing.
     ================================================================= */
  var NEAR = (DATA.near && DATA.near.places) || [];
  var NEARMI = (DATA.near && DATA.near.miles) || 120;
  // Near, close to, around, by. The word has to be there: a bare Anchorage is
  // a question about the borough and its facet answers it better, while near
  // Anchorage is a question about distance and this does.
  var NEARWORD = /\b(?:near|nearest to|close to|closest to|around|next to|by|within .{0,12} of|in range of)\s+(.{2,40})$/;
  function nearPlace(n){
    var m = NEARWORD.exec(n);
    if (!m) return null;
    var tail = m[1].replace(/[?.!,]+$/, '').trim();
    var best = null;
    for (var i = 0; i < NEAR.length; i++) {
      var nm = NEAR[i].name.toLowerCase();
      if (tail === nm || tail.indexOf(nm) !== -1 || nm.indexOf(tail) !== -1) {
        if (!best || NEAR[i].name.length > best.name.length) best = NEAR[i];
      }
    }
    return best ? best.key : null;
  }
  function placeByKey(k){
    for (var i = 0; i < NEAR.length; i++) if (NEAR[i].key === k) return NEAR[i];
    return null;
  }

  /* =================================================================
     TIME. A reader planning a comment thinks in weeks and month names, never
     in ISO. Every window is measured against the reader's own clock, so a
     page cached last night still answers today's question.
     ================================================================= */
  var MONTHS = ['January','February','March','April','May','June','July',
                'August','September','October','November','December'];
  function daysOut(iso){
    if (!iso) return null;
    var p = iso.split('-');
    var then = new Date(+p[0], +p[1] - 1, +p[2]);
    var now = new Date(); now.setHours(0,0,0,0);
    return Math.round((then - now) / 86400000);
  }
  function ordinal(n){
    var s = (n % 100 >= 10 && n % 100 <= 20) ? 'th'
          : ({1:'st',2:'nd',3:'rd'}[n % 10] || 'th');
    return n + s;
  }
  // House style takes the ordinal, month first. The year appears only when it
  // is not this one, because a reader reading a page today does not need to be
  // told the year twice.
  function longDate(iso){
    if (!iso) return '';
    var p = iso.split('-'), y = +p[0], m = +p[1], d = +p[2];
    var out = MONTHS[m - 1] + ' ' + ordinal(d);
    if (y !== new Date().getFullYear()) out += ', ' + y;
    return out;
  }
  function when(iso){
    var d = daysOut(iso);
    if (d === null) return '';
    if (d < 0) return 'passed';
    if (d === 0) return 'today';
    if (d === 1) return 'tomorrow';
    if (d < 14) return d + ' days';
    return longDate(iso);
  }
  function outIn(d){
    if (d === 0) return 'today';
    if (d === 1) return 'tomorrow';
    if (d < 0) return Math.abs(d) === 1 ? 'a day ago' : Math.abs(d) + ' days ago';
    return d + ' days out';
  }
  var TRULES = [
    [/\btoday\b/, 0], [/\btomorrow\b/, 1],
    [/\bthis week\b|\bnext (?:7|seven) days\b|\bwithin a week\b|\bin a week\b/, 7],
    [/\bnext (?:two|2) weeks\b|\bfortnight\b|\bnext (?:14|fourteen) days\b/, 14],
    [/\bthis month\b|\bnext (?:30|thirty) days\b|\bwithin a month\b|\bin a month\b/, 30],
    [/\bnext (?:two|2) months\b|\bnext (?:60|sixty) days\b/, 60],
    [/\bnext (?:three|3) months\b|\bnext (?:90|ninety) days\b|\bthis quarter\b/, 90],
    [/\bthis year\b|\bnext (?:12|twelve) months\b|\brest of the year\b/, 365]
  ];
  function findWindow(n){
    var m = n.match(/\bnext (\d{1,3}) days?\b/);
    if (m) return {days: Math.min(3650, +m[1]), label: 'the next ' + m[1] + ' days', ate: m[0]};
    for (var i = 0; i < TRULES.length; i++) {
      var t = n.match(TRULES[i][0]);
      if (t) {
        var d = TRULES[i][1];
        return {days: d, ate: t[0], label: d === 0 ? 'today' : d === 1 ? 'by tomorrow'
                       : 'the next ' + d + ' days'};
      }
    }
    for (var j = 0; j < 12; j++) {
      var mon = MONTHS[j].toLowerCase();
      if (new RegExp('\\b' + mon + '\\b').test(n)) {
        var now = new Date(), y = now.getFullYear();
        if (j < now.getMonth()) y++;
        return {month: y + '-' + ('0' + (j + 1)).slice(-2), ate: mon,
                label: MONTHS[j] + ' ' + y};
      }
    }
    return null;
  }
  function monthWindow(ym){
    var p = ym.split('-');
    return {month: ym, label: MONTHS[+p[1] - 1] + ' ' + p[0]};
  }
  function inWindow(row, w){
    if (!row.on) return false;
    if (w.month) return row.on.slice(0, 7) === w.month;
    var d = daysOut(row.on);
    return d !== null && d >= 0 && d <= w.days;
  }

  var SRULES = [
    ['near', /\b(?:nearest|soonest|earliest|closest|most urgent|first up|up first)\b/],
    ['new', /\b(?:newest|just added|most recently added|latest addition|newly tracked)\b/],
    ['old', /\b(?:oldest|longest running|tracked the longest|been here longest)\b/],
    ['busy', /\bwhich agency has the most\b|\bbusiest agency\b|\bwho has the most\b|\bmost decisions\b/],
    ['place', /\bwhere is the most\b|\bbusiest (?:place|region|borough)\b|\bmost happening\b/],
    ['moved', /\bmoved most recently\b|\blast(?:est)? change\b|\bmost recent change\b/]
  ];
  function findSup(n){
    for (var i = 0; i < SRULES.length; i++) if (SRULES[i][1].test(n)) return SRULES[i][0];
    return null;
  }

  /* =================================================================
     SPELLING. A reader who types kenia or micoreactor has said exactly what
     they want, and a strict matcher answers nothing. Correction runs only
     against words the record actually uses, so it can never invent a term,
     and only on a token nothing matched, so it costs nothing on a good query.
     ================================================================= */
  var VOCAB = DATA.vocab || [];
  function editWithin(a, b, max){
    var la = a.length, lb = b.length, i, j;
    if (Math.abs(la - lb) > max) return max + 1;
    // Optimal string alignment. A transposition costs one edit, because ot
    // for to is the most common typing mistake there is, and reading it needs
    // the row BEFORE last. Two rolling rows cannot see that far, which is why
    // three are kept.
    var two = null, prev = [], cur = [];
    for (j = 0; j <= lb; j++) prev[j] = j;
    for (i = 1; i <= la; i++) {
      cur = [i];
      var best = i;
      for (j = 1; j <= lb; j++) {
        var cost = a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1;
        var v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost);
        if (two && i > 1 && j > 1 &&
            a.charAt(i - 1) === b.charAt(j - 2) &&
            a.charAt(i - 2) === b.charAt(j - 1)) v = Math.min(v, two[j - 2] + 1);
        cur[j] = v;
        if (v < best) best = v;
      }
      if (best > max) return max + 1;
      two = prev; prev = cur;
    }
    return prev[lb];
  }
  function correct(tok){
    if (tok.length < 4) return null;
    var head = tok.slice(0, 3);
    var max = tok.length >= 8 ? 2 : 1, best = null, bd = max + 1;
    for (var i = 0; i < VOCAB.length; i++) {
      var v = VOCAB[i];
      if (v.slice(0, 3) !== head) continue;
      if (Math.abs(v.length - tok.length) > max) continue;
      var d = editWithin(tok, v, max);
      if (d < bd) { bd = d; best = v; if (d === 1) break; }
    }
    return bd <= max ? best : null;
  }

  var SYN = DATA.syn || {};
  function tokens(n){
    var raw = n.split(' '), out = [], i, k;
    for (i = 0; i < raw.length; i++) {
      var t = raw[i].replace(/^'+|'+$/g, '');
      if (!t || STOP[t] || t.length < 2) continue;
      if (out.indexOf(t) === -1) out.push(t);
      // What the reader types and what the record says are two vocabularies.
      // Every expansion here was checked against the corpus at build time, so
      // none of them can widen a search into words the record does not use.
      var s = SYN[t];
      if (s) for (k = 0; k < s.length; k++) if (out.indexOf(s[k]) === -1) out.push(s[k]);
    }
    return out;
  }
  function anywhere(t){
    for (var i = 0; i < NALL; i++) if (IDX[i].hay.indexOf(t) !== -1) return true;
    return false;
  }
  // Drop the words the record has never heard of, and fix the ones that look
  // like a slip. A token nothing contains is not a filter, it is noise, and
  // requiring it meant "who decides the STAK lease" found nothing at all.
  function settle(toks){
    var out = [], fixed = [], dropped = [];
    for (var i = 0; i < toks.length; i++) {
      if (anywhere(toks[i])) { out.push(toks[i]); continue; }
      var c = correct(toks[i]);
      if (c && anywhere(c)) { out.push(c); fixed.push([toks[i], c]); }
      else dropped.push(toks[i]);
    }
    return {toks: out, fixed: fixed, dropped: dropped};
  }

  /* =================================================================
     RANKING
     ================================================================= */
  function score(row, toks, phrase){
    var s = 0, hit = 0, title = row.title.toLowerCase(), i;
    // Whole words only. Matching a handle as a substring meant the two
    // letters of AI, sitting inside f-ai-rbanks, scored an unrelated decision
    // sixty points and put it above the one the reader named.
    for (i = 0; i < row.alias.length; i++) {
      var h = row.alias[i];
      if (toks.indexOf(h) !== -1 ||
          (phrase && new RegExp('\\b' + rx(h) + '\\b').test(phrase))) s += 60;
    }
    for (i = 0; i < toks.length; i++) {
      var t = toks[i];
      if (row.hay.indexOf(t) === -1) continue;
      hit++;
      if (title.indexOf(t) !== -1) s += 12;
      if (new RegExp('\\b' + rx(t)).test(title)) s += 10;
      if ((row.decider || '').toLowerCase().indexOf(t) !== -1) s += 6;
      if ((row.where || '').toLowerCase().indexOf(t) !== -1) s += 6;
      if (row.topics.join(' ').indexOf(t) !== -1) s += 5;
      if ((row.kind || '').indexOf(t) !== -1) s += 4;
      s += 1;
    }
    if (!hit && !s) return 0;
    // Coverage, not unanimity. Requiring every token to appear in the same row
    // looked strict and was simply wrong, because one stray word that happens
    // to sit in an unrelated summary would disqualify the only row that
    // answers the question.
    if (toks.length > 1 && hit / toks.length < 0.5 && s < 60) return 0;
    if (phrase && phrase.length > 6 && title.indexOf(phrase) !== -1) s += 40;
    s += hit * 10;
    if (row.access === 'open') s += 5;
    if (row.on) s += 2;
    return s;
  }
  function rank(pool, toks, phrase){
    var out = [], i;
    for (i = 0; i < pool.length; i++) {
      var s = score(pool[i], toks, phrase);
      if (s > 0) out.push([s, i, pool[i]]);
    }
    // Stable, so results do not shuffle when the reader adds a character that
    // changes nothing.
    out.sort(function(a, b){ return b[0] - a[0] || a[1] - b[1]; });
    return out;
  }

  // ORDER INSIDE A FILTER. Every word a reader types can be spent on a facet,
  // and when that happens there is nothing left for rank() to sort by, so the
  // matching set came back in whatever order it happens to sit in the index.
  // Typing anchorage zoning put four unrelated decisions above the ordinance
  // whose own title is the word that was typed, which reads as a broken search
  // even though the filter was right.
  //
  // The facet decides WHICH rows. The words still decide the ORDER.
  //
  // Nothing is dropped. This orders a set the filter already chose, so a row
  // that matches no word keeps its place at the back rather than vanishing.
  //
  // A WORD IS WORTH WHAT IT NARROWS, AND NOTHING ELSE. That is the whole rule
  // and it is measured, not assumed. A word every row in the set carries is
  // what the set is ABOUT, so it separates nothing and scores nothing. A word
  // one row carries is the reader naming that row.
  //
  // Both halves of that were learned the hard way on one query. Scoring the
  // facet's own words ranked by what the filter had already decided. Then
  // scoring title words evenly put a micro modular reactor above the Oklo one
  // for "the oklo reactor", because reactor sits in one title and Oklo sits in
  // no title at all, only in the record's text. Counting how many rows carry
  // the word gets both right at once: reactor is in all three so it is worth
  // nothing here, and Oklo is in one so it decides.
  //
  // A title still beats a mention, because a decision's title is what it is
  // called and its text is merely where the word came up.
  function inside(rows, phrase){
    var t = tokens(phrase), out = [], i, j, titles = [], df = {};
    if (!t.length || rows.length < 2) return {rows: rows, top: null};
    for (i = 0; i < rows.length; i++) titles.push((rows[i].title || '').toLowerCase());
    for (j = 0; j < t.length; j++) {
      df[t[j]] = 0;
      for (i = 0; i < rows.length; i++) if (rows[i].hay.indexOf(t[j]) !== -1) df[t[j]]++;
    }
    for (i = 0; i < rows.length; i++) {
      var r = rows[i], title = titles[i], s = 0;
      for (j = 0; j < r.alias.length; j++) {
        if (t.indexOf(r.alias[j]) !== -1 ||
            new RegExp('\\b' + rx(r.alias[j]) + '\\b').test(phrase)) s += 60;
      }
      for (j = 0; j < t.length; j++) {
        var n = df[t[j]];
        if (!n || n === rows.length || r.hay.indexOf(t[j]) === -1) continue;
        var w = Math.round(30 / n);
        s += new RegExp('\\b' + rx(t[j])).test(title) ? w : Math.round(w / 2);
      }
      if (phrase.length > 6 && title.indexOf(phrase) !== -1) s += 40;
      out.push([s, i, r]);
    }
    out.sort(function(a, b){ return b[0] - a[0] || a[1] - b[1]; });
    var o = [];
    for (i = 0; i < out.length; i++) o.push(out[i][2]);
    // Named, not merely first. A handle match is the reader writing the
    // decision's own name, and one row well clear of the next is the same
    // decisiveness rank() already uses, so a field question about it gets the
    // field instead of a list to read through.
    var top = out[0][0] >= 60 && out[0][0] >= out[1][0] * 1.7 ? out[0][2] : null;
    return {rows: o, top: top};
  }

  /* =================================================================
     THE PARSE. A query, typed or catalogued, becomes one plan. Everything
     downstream reads the plan, so a catalogued question is not a special
     case with a canned reply, it is a query whose plan was worked out ahead
     of time and handed to the same resolver.
     ================================================================= */
  function planFromRoute(route){
    var c = route.indexOf(':'), kind = route.slice(0, c), target = route.slice(c + 1);
    var p = {qt: null, facets: [], win: null, sup: null, meta: null, ids: null,
             view: null, near: null, toks: [], raw: [], fixed: [], dropped: [],
             phrase: '', exact: true};
    if (kind === 'near') { p.near = target; return p; }
    if (kind === 'view') { p.view = target; return p; }
    if (kind === 'meta') { p.meta = target; return p; }
    if (kind === 'win') { p.win = {days: +target, label: 'the next ' + target + ' days'}; return p; }
    if (kind === 'mon') { p.win = monthWindow(target); return p; }
    if (kind === 'sup') { p.sup = target; return p; }
    if (kind === 'cnt') {
      if (target === 'open') p.facets = [{g: 'access', k: 'open'}];
      else if (target === 'done') p.view = 'done';
      else if (target === 'dated') p.win = {days: 3650, label: 'the whole record'};
      else if (target === 'src') p.qt = 'src';
      return p;
    }
    if (kind === 'fac' || kind === 'facopen') {
      var g = target.split('/');
      p.facets = [{g: g[0], k: g[1]}];
      if (kind === 'facopen') p.facets.push({g: 'access', k: 'open'});
      return p;
    }
    if (byId[target]) { p.qt = kind; p.ids = [target]; }
    return p;
  }

  function plan(q){
    var n = norm(q);
    if (!n) return null;
    // A catalogued question can never be mis-read, so it is checked first.
    if (CATMAP[n]) { var p0 = planFromRoute(CATMAP[n]); p0.q = n; return p0; }
    var p = {qt: null, facets: [], win: null, sup: null, meta: metaKey(n),
             ids: null, view: null, near: null, toks: [], raw: [], fixed: [],
             dropped: [], phrase: n, exact: false, q: n};
    if (p.meta) return p;
    // Distance is asked for explicitly, so it is read before anything else
    // gets to interpret the town name as a category. Near Anchorage is a
    // question about miles; Anchorage on its own is a question about the
    // borough, and the facet answers that one better.
    p.near = nearPlace(n);
    if (p.near) return p;
    p.sup = findSup(n);
    p.win = findWindow(n);
    // A time phrase is a filter, not a keyword. Leaving september in the pool
    // made the box report that the record does not use the word, which is
    // true and beside the point.
    var body = p.win && p.win.ate ? n.split(p.win.ate).join(' ') : n;
    var f = findFacets(body);
    for (var i = 0; i < f.hits.length; i++) p.facets.push({g: f.hits[i].g, k: f.hits[i].k});
    p.qt = qtype(f.left);
    var raw = tokens(unask(f.left, p.qt));
    var s = settle(raw);
    p.raw = raw;
    p.toks = s.toks;
    p.fixed = s.fixed;
    p.dropped = s.dropped;
    return p;
  }

  /* =================================================================
     THE RESOLVER. One plan in, one answer out. Every sentence it writes is
     assembled from fields and counts, so there is nothing here that can be
     wrong in a way the record is not already wrong.
     ================================================================= */
  function nOf(n, one, many){ return n + ' ' + (n === 1 ? one : (many || one + 's')); }
  function ids(rows){ var a = [], i; for (i = 0; i < rows.length; i++) a.push(rows[i].id); return a; }
  function byDate(a, b){ return (a.on || '9') < (b.on || '9') ? -1 : 1; }

  function openIn(rows){
    var o = [], i;
    for (i = 0; i < rows.length; i++) if (rows[i].access === 'open') o.push(rows[i]);
    return o;
  }
  function datedIn(rows){
    var o = [], i;
    for (i = 0; i < rows.length; i++) if (rows[i].on) o.push(rows[i]);
    o.sort(byDate);
    return o;
  }

  // A counted sentence about a set. Never a verdict, never a prediction, just
  // how many there are and the one thing a reader can act on next. Everything
  // in it is a count or a field, so there is nothing here that can be wrong in
  // a way the record is not already wrong.
  //
  // The phrase arrives as a plural verb clause because these sentences have to
  // read like English at both counts. Nine decisions carry a date, one
  // decision carries a date, and nothing on the docket carries a date are the
  // same sentence with the verb agreed rather than three canned strings.
  var VERB = {match: 'matches', carry: 'carries', are: 'is', have: 'has',
              sit: 'sits', land: 'lands'};
  function agree(phrase){
    var sp = phrase.indexOf(' '), head = sp === -1 ? phrase : phrase.slice(0, sp);
    return VERB[head] ? VERB[head] + phrase.slice(head.length) : phrase;
  }
  function setLead(rows, phrase, quiet){
    if (!rows.length) return 'Nothing on the docket ' + agree(phrase) + '.';
    var open = openIn(rows), dated = datedIn(rows);
    var out = nOf(rows.length, 'decision') + ' ' +
              (rows.length === 1 ? agree(phrase) : phrase) + '.';
    // Do not say open twice. The clause is worth its space only when the
    // reader did not already ask for it.
    if (!quiet && phrase.indexOf('open to public comment') === -1) {
      if (open.length) {
        out += ' ' + open.length + (open.length === 1 ? ' is' : ' are') +
               ' open to public comment right now.';
      } else if (rows.length > 1) {
        out += ' None of them has an open public comment window today.';
      }
    }
    if (dated.length && phrase.indexOf('published date') === -1) {
      out += ' The nearest published date is ' + longDate(dated[0].on) + ', ' +
             outIn(daysOut(dated[0].on)) + '.';
    } else if (dated.length) {
      out += ' The nearest is ' + longDate(dated[0].on) + ', ' +
             outIn(daysOut(dated[0].on)) + '.';
    }
    return out;
  }

  function tally(rows, get){
    var seen = {}, order = [], i, j, v;
    for (i = 0; i < rows.length; i++) {
      v = get(rows[i]);
      var list = (typeof v === 'string') ? [v] : (v || []);
      for (j = 0; j < list.length; j++) {
        if (!list[j]) continue;
        if (!seen[list[j]]) { seen[list[j]] = 0; order.push(list[j]); }
        seen[list[j]]++;
      }
    }
    order.sort(function(a, b){ return seen[b] - seen[a] || (a < b ? -1 : 1); });
    return {order: order, n: seen};
  }
  // A decider reads mid sentence, "the Air Force", so anything that starts a
  // sentence with one has to lift the first letter or it prints a lowercase
  // the after a full stop.
  function cap(s){ return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; }

  // THE LEADER OF A TALLY, ONLY WHEN THERE IS ONE. tally() breaks a tie
  // alphabetically so the list has a stable order, and reading that first
  // entry back as the one that carries the most turns a tie into a false
  // statement. Two bodies deciding one apiece is not the Air Force carrying
  // the most, and a page whose whole worth is being right cannot say it.
  function leader(t){
    var top = t.n[t.order[0]], tied = 0, i;
    for (i = 0; i < t.order.length; i++) if (t.n[t.order[i]] === top) tied++;
    return {key: t.order[0], n: top, tied: tied, all: tied === t.order.length};
  }
  // The same three shapes wherever a tally is read out: one clear leader, a
  // tie at the top, or a set that divides evenly.
  function mostOf(t, noun){
    var L = leader(t);
    if (L.tied === 1) return cap(L.key) + ' carries the most, with ' + L.n + ' of them.';
    if (L.all) return 'They carry ' + (L.n === 1 ? 'one' : L.n) + ' each.';
    return L.tied + ' ' + (noun || 'of them') + ' tie at the top, with ' + L.n + ' each.';
  }

  // Questions about a SET rather than an item. A reader asking who decides all
  // of this does not want twenty deciders read out, they want to know how many
  // bodies are involved and which one carries the most.
  function setAnswer(qt, rows, phrase){
    var t, i;
    if (!rows.length) return null;
    if (qt === 'who') {
      t = tally(rows, function(r){ return r.agencies.length ? r.agencies : [r.decider]; });
      if (t.order.length === 1) return cap(t.order[0]) + ' decides all of them.';
      return nOf(t.order.length, 'separate body', 'separate bodies') +
             ' decide these. ' + mostOf(t, 'of them');
    }
    if (qt === 'where') {
      t = tally(rows, function(r){ return r.places; });
      if (t.order.length === 1) return 'All of them land in ' + t.order[0] + '.';
      return 'They land across ' + nOf(t.order.length, 'part of Alaska', 'parts of Alaska') +
             '. ' + mostOf(t, 'of them');
    }
    if (qt === 'kind') {
      t = tally(rows, function(r){ return r.kind; });
      if (t.order.length === 1) return 'Every one of them is a ' + t.order[0] + '.';
      var K = leader(t), s = 'They break into ' + nOf(t.order.length, 'type') + ' of decision. ';
      if (K.tied === 1) return s + 'Most are a ' + K.key + ', ' + K.n + ' of them.';
      if (K.all) return s + 'They divide evenly, ' + (K.n === 1 ? 'one' : K.n) + ' of each.';
      return s + K.tied + ' types tie at the top, with ' + K.n + ' each.';
    }
    if (qt === 'src') {
      t = tally(rows, function(r){ return r.outlets; });
      return nOf(t.order.length, 'named source') +
             (t.order.length === 1 ? ' stands' : ' stand') + ' behind these, led by ' +
             t.order.slice(0, 3).join(', ') +
             '. Every one is listed with its date on the decision page.';
    }
    if (qt === 'stat') {
      t = tally(rows, function(r){ return r.statusLabel; });
      var bits2 = [];
      for (i = 0; i < t.order.length; i++) bits2.push(t.n[t.order[i]] + ' ' + t.order[i]);
      return nOf(rows.length, 'decision') + ' in that set. ' + bits2.join(', ') + '.';
    }
    return null;
  }

  function fieldAnswer(qt, r){
    var d, i, parts;
    switch (qt) {
      case 'who':
        return {kick: 'WHO DECIDES', lead: r.decider, sub: 'on ' + r.title};
      case 'when':
        if (!r.on) return {kick: 'WHEN', sub: 'on ' + r.title,
          lead: 'No upcoming date is published for it. It is ' + r.statusLabel +
                ', and the record carries a date only once one is filed.'};
        d = daysOut(r.on);
        return {kick: r.role === 'deadline' ? 'DEADLINE' : 'NEXT DATE', sub: 'on ' + r.title,
          lead: longDate(r.on) + ', ' + outIn(d) + '. ' + (r.onLabel || 'Published date.')};
      case 'where':
        return {kick: 'WHERE', sub: 'on ' + r.title,
          lead: r.where || 'Statewide. No single site is on the record for it.'};
      case 'how':
        if (r.access === 'open') return {kick: 'YES, IT IS OPEN', lead: r.howto, sub: 'on ' + r.title};
        if (r.access === 'indirect') return {kick: 'NOT A FORMAL COMMENT', lead: r.howto, sub: 'on ' + r.title};
        return {kick: 'NO OPEN COMMENT PATH', lead: r.howto, sub: 'on ' + r.title};
      case 'stat':
        return {kick: 'STATUS', sub: 'on ' + r.title,
          lead: 'It is ' + r.statusLabel + '. ' + (r.note || r.summary)};
      case 'chg':
        if (!r.moved) return {kick: 'WHAT CHANGED', sub: 'on ' + r.title,
          lead: 'Nothing has moved on it since it was first tracked on ' + longDate(r.first) + '.'};
        return {kick: 'LAST MOVED ' + longDate(r.moved).toUpperCase(), lead: r.note, sub: 'on ' + r.title};
      case 'src':
        return {kick: nOf(r.outlets.length, 'SOURCE').toUpperCase(), sub: 'on ' + r.title,
          lead: r.outlets.join(', ') + '. Every one is listed with its date on the decision page.'};
      case 'next':
        for (i = 0; i < r.dates.length; i++) {
          if (daysOut(r.dates[i][0]) >= 0) {
            return {kick: 'WHAT HAPPENS NEXT', sub: 'on ' + r.title,
              lead: r.dates[i][1] + ', ' + longDate(r.dates[i][0]) + ', ' +
                    outIn(daysOut(r.dates[i][0])) + '.'};
          }
        }
        return {kick: 'WHAT HAPPENS NEXT', sub: 'on ' + r.title,
          lead: 'No further date is published. It is ' + r.statusLabel +
                ' and the record is checked against its source every day.'};
      case 'kind':
        return {kick: 'TYPE', sub: 'on ' + r.title,
          lead: 'A ' + r.kind + ', decided by ' + r.decider + '.'};
      case 'since':
        d = daysOut(r.first);
        parts = 'Tracked since ' + longDate(r.first) + ', ' + outIn(d) + '.';
        if (r.dates.length) parts += ' The earliest date on its record is ' +
          longDate(r.dates[0][0]) + '.';
        return {kick: 'TRACKED SINCE', lead: parts, sub: 'on ' + r.title};
      default:
        return {kick: r.kind.toUpperCase(), lead: r.summary, sub: r.title};
    }
  }

  // How a question type narrows a SET rather than an item. Every type has both
  // forms, which is what lets one question work whether the reader named a
  // decision or a whole agency.
  function narrow(qt, rows){
    if (qt === 'how') return {rows: openIn(rows), what: 'are open to public comment',
                              kick: 'OPEN TO COMMENT',
                              miss: 'None of them takes public comment today, so what is ' +
                                    'shown is every one of them and who decides it.'};
    if (qt === 'when' || qt === 'next') return {rows: datedIn(rows),
                              what: 'carry a published date', kick: 'PUBLISHED DATES',
                              miss: 'None of them has a published upcoming date yet.'};
    if (qt === 'chg') {
      var m = [], i;
      for (i = 0; i < rows.length; i++) if (rows[i].moved) m.push(rows[i]);
      m.sort(function(a, b){ return a.moved < b.moved ? 1 : -1; });
      return {rows: m, what: 'have something written into the record',
              kick: 'RECENT MOVEMENT', miss: 'Nothing has moved on any of them yet.'};
    }
    if (qt === 'since') {
      var so = rows.slice(); so.sort(function(a, b){ return a.first < b.first ? -1 : 1; });
      return {rows: so, what: 'are on the record, oldest first',
              kick: 'OLDEST FIRST', miss: ''};
    }
    return {rows: rows, what: '', kick: '', miss: ''};
  }

  function facetLabel(f){
    var e = facetOf(f.g, f.k);
    return e ? e.label : f.k.replace(/-/g, ' ');
  }

  function clone(p){
    var o = {}, k;
    for (k in p) if (Object.prototype.hasOwnProperty.call(p, k)) o[k] = p[k];
    return o;
  }
  function resolve(p){
    var i, rows, e;

    if (p.meta) {
      return {kick: 'ABOUT THIS RECORD', lead: DATA.meta[p.meta], sub: '',
              rows: [], toks: [], route: 'meta:' + p.meta};
    }
    if (p.near) {
      var pl = placeByKey(p.near);
      if (pl) {
        rows = [];
        var dist = {};
        for (i = 0; i < pl.ids.length; i++) {
          var row = byId[pl.ids[i][1]];
          if (row) { rows.push(row); dist[row.id] = pl.ids[i][0]; }
        }
        var lead;
        if (!rows.length) {
          // The true and useful answer for most of Alaska. Saying nothing is
          // tracked near you is worth more than showing the nearest thing
          // four hundred miles away as though it were relevant.
          lead = 'Nothing on the docket is within ' + NEARMI + ' miles of ' +
                 pl.name + '. The record follows ' + NALL + ' decisions and most ' +
                 'of them sit on the road system, which is a fact about where ' +
                 'this is being built rather than about where it matters.';
        } else {
          lead = nOf(rows.length, 'decision') + ' ' +
                 (rows.length === 1 ? 'is' : 'are') + ' within ' + NEARMI +
                 ' miles of ' + pl.name + '. The nearest is ' + rows[0].title +
                 ', ' + (dist[rows[0].id] < 1 ? 'in the town itself'
                         : nOf(dist[rows[0].id], 'mile') + ' away') + '.';
          var op = openIn(rows);
          if (op.length) lead += ' ' + op.length + (op.length === 1 ? ' is' : ' are') +
                                 ' open to public comment right now.';
        }
        return {kick: 'NEAR ' + pl.name.toUpperCase(), lead: lead, sub: '',
                rows: rows, toks: [], dist: dist, route: 'near:' + pl.key};
      }
    }
    if (p.view) {
      for (i = 0; i < DATA.views.length; i++) {
        if (DATA.views[i].key === p.view) {
          var v = DATA.views[i];
          rows = [];
          for (var vi = 0; vi < v.ids.length; vi++) if (byId[v.ids[vi]]) rows.push(byId[v.ids[vi]]);
          return {kick: v.q.replace(/\?$/, '').toUpperCase(), lead: v.summary, sub: '',
                  rows: rows, toks: [], route: 'view:' + p.view};
        }
      }
    }
    // Words that name nothing in the record are not a filter, and letting them
    // fall through would answer a question about bananas with the whole
    // docket. Saying so is the honest result and it is the one a reader can
    // act on, because it tells them the subject is not tracked rather than
    // leaving them to work that out from twenty wrong cards.
    if (p.raw && p.raw.length && !p.toks.length && !p.facets.length &&
        !p.win && !p.sup && !p.ids) {
      return {kick: 'NOT ON THE RECORD', rows: [], toks: [], sub: '', route: '',
              lead: 'Nothing here uses ' + (p.raw.length === 1 ? 'that word' : 'those words') +
                    '. The docket tracks ' + NALL + ' Alaska decisions about artificial ' +
                    'intelligence, so a question about anything else has no answer here ' +
                    'rather than a wrong one.'};
    }

    // Start from the whole record and narrow. Facets intersect, a window
    // intersects, and only then does text ranking run, so "anything open in
    // Juneau this month" is three filters rather than a lucky text match.
    //
    // A FILTER THAT EMPTIES THE SET IS BACKED OFF AND NAMED. Handing back a
    // blank page because nothing in Juneau takes comment today tells a reader
    // less than handing back the Juneau decisions and saying none of them
    // does. The set they can act on is the one before the filter that killed
    // it, and the filter that killed it is the answer to what they asked.
    rows = IDX.slice();
    var named = [], culprit = '', missed = '';
    var chain = [];
    for (i = 0; i < p.facets.length; i++) {
      e = facetOf(p.facets[i].g, p.facets[i].k);
      if (e) chain.push({label: e.label, ids: e.ids, miss: ''});
    }
    if (p.win) {
      var nx = datedIn(IDX);
      chain.push({label: p.win.label, win: p.win,
        miss: nx.length ? 'The nearest published date on the whole record is ' +
              longDate(nx[0].on) + ', ' + outIn(daysOut(nx[0].on)) + '.' : ''});
    }
    for (i = 0; i < chain.length; i++) {
      var keep = [], f = chain[i];
      for (var j = 0; j < rows.length; j++) {
        if (f.win ? inWindow(rows[j], f.win) : f.ids.indexOf(rows[j].id) !== -1) keep.push(rows[j]);
      }
      if (!keep.length) { culprit = f.label; missed = f.miss; break; }
      rows = keep;
      named.push(f.label);
    }

    var single = null, toks = p.toks || [], froute = '';
    if (p.facets.length) froute = 'fac:' + p.facets[0].g + '/' + p.facets[0].k;
    // Asking who decides the DNR list is asking a question the filter has
    // already answered. Keeping the type would count deciders back at a reader
    // who just named one, so the type is spent and the list is the answer.
    var ANSWERED = {who: 'agency', where: 'place', kind: 'kind',
                    stat: 'status', how: 'access'};
    if (p.qt && ANSWERED[p.qt]) {
      for (i = 0; i < p.facets.length; i++) {
        if (p.facets[i].g === ANSWERED[p.qt]) { p = clone(p); p.qt = null; break; }
      }
    }
    if (p.ids) {
      single = byId[p.ids[0]] || null;
      if (single) rows = [single];
    } else if (toks.length) {
      // THE RECORD'S OWN SCOPE DOES NOT NARROW A FILTERED SET (2026-10-07).
      // Every decision here is in Alaska, so the word says where the whole
      // record is and never which row was meant. Inside a facet, rank() keeps
      // only the rows a leftover word lands on, and "nuclear reactor in alaska"
      // returned one of the three nuclear decisions the day one of them picked
      // up the word in a source's name. Only scope words are spent: a theme word
      // like ai still narrows, because a grant without it is not an AI grant.
      if (named.length) {
        var kept = [], SCOPE = {alaska: 1, alaskan: 1, alaskans: 1};
        for (i = 0; i < toks.length; i++) if (!SCOPE[toks[i]]) kept.push(toks[i]);
        toks = kept;
      }
    }
    if (!p.ids && toks.length) {
      var ranked = rank(rows.length ? rows : IDX, toks, p.phrase);
      if (ranked.length) {
        rows = [];
        for (i = 0; i < ranked.length; i++) rows.push(ranked[i][2]);
        // Decisive when one row is well clear of the next, which is what makes
        // "who decides the STAK lease" answer about the STAK lease rather than
        // hand back a list and leave the reader to do the work.
        if (ranked.length === 1 || ranked[0][0] >= ranked[1][0] * 1.7 ||
            ranked[0][0] >= 60) single = ranked[0][2];
        // Decisive too when the top row carries every word each other ranked row
        // does and at least one more (2026-10-07). "The terra energy grant" lands on
        // the Terra grant by terra and energy and on the Beluga-Healy award by
        // energy alone; the second row adds nothing the first lacks, so the
        // first is the one the reader named.
        // It has to hold against EVERY other ranked row, not only the next one,
        // or a lower row that covers the same words is silently passed over.
        if (!single && ranked.length > 1) {
          var ta = ranked[0][2].hay, clear = true;
          for (var rr = 1; rr < ranked.length && clear; rr++) {
            var tb = ranked[rr][2].hay, sup = true, more = false;
            for (i = 0; i < toks.length; i++) {
              var ha = ta.indexOf(toks[i]) !== -1, hb = tb.indexOf(toks[i]) !== -1;
              if (hb && !ha) sup = false;
              if (ha && !hb) more = true;
            }
            if (!(sup && more)) clear = false;
          }
          if (clear) single = ranked[0][2];
        }
      }
      // Nothing landed inside the filtered set. The filter is the stronger
      // signal of the two, so it is kept rather than answering nothing, and
      // the words that missed are named in the answer.
    } else if (named.length && rows.length > 1) {
      // The words are all spent on the filter. They still say which row was
      // meant, so they order the set they chose.
      var ord = inside(rows, p.phrase);
      rows = ord.rows;
      if (ord.top) single = ord.top;
    }

    if (p.sup) {
      var pool = rows.length ? rows : IDX;
      if (p.sup === 'near') {
        var dt = datedIn(pool);
        if (!dt.length) return {kick: 'NEAREST DATE', rows: [], toks: toks,
          lead: 'Nothing in that set has a published upcoming date.', sub: ''};
        return {kick: 'NEAREST DATE', rows: dt, toks: toks, sub: dt[0].title,
          lead: longDate(dt[0].on) + ', ' + outIn(daysOut(dt[0].on)) + '. ' +
                (dt[0].onLabel || '')};
      }
      if (p.sup === 'new' || p.sup === 'old') {
        var so = pool.slice();
        so.sort(function(a, b){ return (a.first < b.first ? -1 : 1) * (p.sup === 'new' ? -1 : 1); });
        return {kick: p.sup === 'new' ? 'MOST RECENTLY ADDED' : 'TRACKED THE LONGEST',
          rows: so, toks: toks, sub: so[0].title,
          lead: so[0].title + ', first tracked on ' + longDate(so[0].first) + ', ' +
                outIn(daysOut(so[0].first)) + '.'};
      }
      if (p.sup === 'moved') {
        var mv = narrow('chg', pool).rows;
        if (!mv.length) return {kick: 'LAST MOVEMENT', rows: [], toks: toks, sub: '',
          lead: 'Nothing in that set has moved since it was first tracked.'};
        return {kick: 'LAST MOVEMENT', rows: mv, toks: toks, sub: mv[0].title,
          lead: longDate(mv[0].moved) + '. ' + mv[0].note};
      }
      if (p.sup === 'busy' || p.sup === 'place') {
        var grp = p.sup === 'busy' ? FAC.agency : FAC.place, best = null;
        for (i = 0; i < grp.length; i++) if (!best || grp[i].ids.length > best.ids.length) best = grp[i];
        if (!best) return {kick: 'THE RECORD', rows: pool, toks: toks, sub: '',
          lead: setLead(pool, 'the whole record')};
        var br = [];
        for (i = 0; i < best.ids.length; i++) if (byId[best.ids[i]]) br.push(byId[best.ids[i]]);
        return {kick: best.label.toUpperCase(), rows: br, toks: toks, sub: '',
          lead: best.label + ' carries the most, with ' + nOf(best.ids.length, 'tracked decision') + '.'};
      }
    }

    // A filter that lands on exactly one decision has named it as surely as a
    // title match would, so a field question about it gets the field rather
    // than a set sentence describing a set of one.
    if (!single && rows.length === 1 && p.qt && p.qt !== 'cnt') single = rows[0];

    if (single && p.qt && p.qt !== 'cnt') {
      var a = fieldAnswer(p.qt, single);
      a.rows = rows.length ? rows : [single];
      a.toks = toks;
      a.route = p.qt + ':' + single.id;
      return a;
    }
    if (single && !p.qt && !p.facets.length && !p.win) {
      var a2 = fieldAnswer('what', single);
      a2.rows = rows;
      a2.toks = toks;
      a2.route = 'what:' + single.id;
      return a2;
    }

    // A set. The question type narrows it further, and the sentence says how
    // many and what is nearest rather than pretending to a summary of them.
    var before = rows.length;
    var nar = narrow(p.qt, rows);
    var emptied = before && !nar.rows.length;
    // A narrowing that leaves nothing is worth saying out loud, and then the
    // set before it is still the useful answer. Showing a blank page because
    // none of the two matching decisions is open today tells a reader less
    // than showing both and saying neither is open.
    if (!emptied) rows = nar.rows;
    // THE SENTENCE HAS TO DESCRIBE THE SET IT IS SITTING ABOVE. Saying one
    // decision matches Fairbanks, when four do and the words narrowed it to
    // one, is a false statement on a page whose only value is being right.
    var bits = [];
    if (toks.length) {
      bits.push(named.length ? 'match that inside ' + named.join(', ') : 'match that');
    } else if (named.length) {
      bits.push('match ' + named.join(', '));
    }
    if (nar.what && rows.length !== before) bits.push(nar.what);
    if (!bits.length) bits.push(nar.what || 'are on the record');
    var phrase = bits.join(' and ');
    var kick = named.length ? named.join(' / ').toUpperCase()
             : (nar.kick && rows.length !== before ? nar.kick
                : (p.qt === 'cnt' || !toks.length ? 'THE WHOLE RECORD'
                   : nOf(rows.length, 'MATCH', 'MATCHES')));
    var lead = setLead(rows, phrase, emptied || !!culprit);
    if (emptied && nar.miss) lead += ' ' + nar.miss;
    if (culprit) {
      lead += ' Nothing among them matches ' + culprit +
              ', so what is shown is the set before that.';
      // Only when the sentence above did not already name a nearest date.
      if (missed && !datedIn(rows).length) lead += ' ' + missed;
    }
    var agg = emptied ? null : setAnswer(p.qt, rows, phrase);
    return {kick: kick, lead: agg || lead, sub: agg ? lead : '',
            rows: rows, toks: toks, route: froute};
  }

  /* =================================================================
     THE CATALOGUE, put back together. The name of the thing asked about is
     stored as a tilde because it is already in the route, so it is looked up
     here rather than shipped a dozen times over.
     ================================================================= */
  function labelFor(route){
    var c = route.indexOf(':'), kind = route.slice(0, c), target = route.slice(c + 1);
    // Every route type that stores its name as a tilde has to be answered
    // here. A type added on the building side and not on this one prints an
    // empty name into a catalogued question, and that question then never
    // matches what a reader types, which is a silent hole rather than a
    // visible break. scripts/ask_answers.py label_for is the other half.
    if (kind === 'near') {
      var pn = placeByKey(target);
      return pn ? pn.name : '';
    }
    if (kind === 'fac' || kind === 'facopen') {
      var g = target.split('/'), e = facetOf(g[0], g[1]);
      return e ? e.label : '';
    }
    return byId[target] ? byId[target].title : '';
  }
  var CAT = [], CATMAP = {};
  (function(){
    for (var i = 0; i < DATA.q.length; i++) {
      var line = DATA.q[i];
      // A line with no bar is "t.n", template t of DATA.qt for row n
      // (ask_answers.ship, where it builds qt).
      if (line.indexOf('|') === -1 && DATA.qt) {
        var dot = line.indexOf('.');
        line = DATA.qt[+line.slice(0, dot)] + ':#' + line.slice(dot + 1);
      }
      var bar = line.indexOf('|');
      var q = line.slice(0, bar), route = line.slice(bar + 1);
      // A shipped route names its decision as #n, the row at position n of
      // the index, and the id goes back here (ask_answers.ship_route).
      var hash = route.indexOf(':#');
      if (hash !== -1 && DATA.index[+route.slice(hash + 2)]) {
        route = route.slice(0, hash + 1) + DATA.index[+route.slice(hash + 2)].id;
      }
      // A title that opens "The" is a headline; inside a question it is a
      // noun phrase and takes a lower-case article. expand() does the same.
      if (q.indexOf('~') !== -1) {
        var lab = labelFor(route);
        if (q.indexOf('~') > 0 && lab.slice(0, 4) === 'The ') lab = 't' + lab.slice(1);
        q = q.split('~').join(lab);
      }
      var n = norm(q);
      CAT.push({q: q, route: route, n: n});
      if (!CATMAP[n]) CATMAP[n] = route;
    }
  })();

  /* The classifier is a gate, not an answer engine. Texas taught the useful
     product lesson here: a list assembled in the browser may be fast, but it
     does not feel like the agent a reader deliberately submitted a question
     to. Every first-turn question that touches this record therefore goes to
     the written lane. Only an obviously off-record first turn is stopped
     locally, before a model call can spend money or confidently improvise.

     Follow-ups always pass. "Are you sure?" carries no docket vocabulary on
     its own; its subject lives in the preceding exchange. */
  window.__askClassify = function(q, depth){
    if (depth > 0) return {bucket: 'written', reason: 'follow-up'};
    var p = plan(q);
    if (!p) return {bucket: 'refuse', reason: 'empty'};
    if (p.meta || p.near || p.view || p.ids || p.win || p.sup ||
        (p.facets && p.facets.length) || (p.toks && p.toks.length) ||
        (p.qt && (!p.raw || !p.raw.length))) {
      return {bucket: 'written', reason: 'record'};
    }
    return {bucket: 'refuse', reason: 'off-record'};
  };
  function related(route, n){
    var c = route.indexOf(':'), target = route.slice(c + 1), out = [], seen = {};
    seen[route.slice(0, c)] = 1;
    // One per question type. Three ways of asking what something is teaches a
    // reader nothing about what else this holds.
    for (var i = 0; i < CAT.length && out.length < n; i++) {
      var e = CAT[i], ec = e.route.indexOf(':');
      if (e.route.slice(ec + 1) !== target) continue;
      var t = e.route.slice(0, ec);
      if (seen[t]) continue;
      seen[t] = 1;
      out.push(e);
    }
    return out;
  }
  function chipLabel(e){
    var lab = labelFor(e.route);
    if (lab && lab.length > 20 && e.q.indexOf(lab) !== -1) return e.q.split(lab).join('it');
    return e.q;
  }
  function completion(typed){
    if (!typed || typed.length < 2) return '';
    var low = typed.toLowerCase();
    for (var i = 0; i < CAT.length; i++) {
      if (CAT[i].q.length > typed.length && CAT[i].q.toLowerCase().indexOf(low) === 0) return CAT[i].q;
    }
    return '';
  }

  /* =================================================================
     PAINT
     ================================================================= */
  function highlight(text, toks){
    var keep = [], i;
    for (i = 0; i < toks.length; i++) if (toks[i].length >= 3) keep.push(rx(toks[i]));
    if (!keep.length) return esc(text);
    var re = new RegExp('(' + keep.join('|') + ')', 'ig'), out = '', last = 0, m;
    // Segments are escaped one at a time rather than marking up already
    // escaped text, so a token like amp cannot land inside an entity and
    // break it.
    while ((m = re.exec(text)) !== null) {
      if (!m[0].length) { re.lastIndex++; continue; }
      out += esc(text.slice(last, m.index)) + '<mark>' + esc(m[0]) + '</mark>';
      last = m.index + m[0].length;
    }
    return out + esc(text.slice(last));
  }
  function pill(row){
    if (row.access === 'open') return '<span class="qpill open">OPEN NOW</span>';
    var d = daysOut(row.on);
    if (d !== null && d >= 0 && d < 21) return '<span class="qpill soon">' + esc(when(row.on).toUpperCase()) + '</span>';
    return '<span class="qpill">' + esc(row.statusLabel.toUpperCase()) + '</span>';
  }
  function card(row, toks, i, dist){
    var meta = [];
    if (dist !== undefined) {
      meta.push('<b>' + (dist < 1 ? 'in town' : nOf(dist, 'mile') + ' away') + '</b>');
    }
    if (row.agency) meta.push(esc(row.agency));
    if (row.where) meta.push(esc(row.where));
    if (row.on) meta.push((row.role === 'deadline' ? 'closes ' : 'next ') + esc(when(row.on)));
    return '<a class="qhit" style="--qi:' + i + '" href="../docket/' + esc(row.id) +
      '/" role="option">' +
      '<span class="qrank">' + ('0' + (i + 1)).slice(-2) + '</span>' +
      '<span class="qglow" aria-hidden="true"></span>' +
      '<div class="qtop"><span class="qtitle">' + highlight(row.title, toks) + '</span>' +
      pill(row) + '</div>' +
      '<p class="qsum">' + highlight(row.summary, toks) + '</p>' +
      (meta.length ? '<div class="qmeta">' + meta.join(' <i>/</i> ') + '</div>' : '') +
      '</a>';
  }

  var MAXCARDS = 20;
  function paint(a, route){
    lastAns = a;
    shown = a.rows || []; sel = -1;
    var html = '', i;
    if (a.lead) {
      html += '<div class="qans"><div class="qkick">' + esc(a.kick || '') +
        '<button type="button" class="qshare" id="qshare" ' +
        'aria-label="Copy a link to this answer">COPY LINK</button></div>' +
        '<p class="qbig">' + esc(a.lead) + '</p>' +
        (a.sub ? '<p class="qsub">' + esc(a.sub) + '</p>' : '') +
        note(a) + '</div>';
    }
    var also = route ? related(route, 3) : [];
    if (also.length) {
      html += '<div class="qalso"><span class="qalsol">ALSO ASK</span>';
      for (i = 0; i < also.length; i++) {
        html += '<button type="button" class="qchip" data-q="' + esc(also[i].q) + '">' +
          esc(chipLabel(also[i])) + '</button>';
      }
      html += '</div>';
    }
    if (!shown.length) {
      html += nothing(!a.lead);
    } else {
      for (i = 0; i < shown.length && i < MAXCARDS; i++) {
        html += card(shown[i], a.toks || [], i,
                     a.dist ? a.dist[shown[i].id] : undefined);
      }
      if (shown.length > MAXCARDS) {
        html += '<p class="qmore">' + (shown.length - MAXCARDS) + ' more on the record below.</p>';
      }
    }
    panel.innerHTML = html;
    panel.hidden = false;
    var deep = document.getElementById('qdeep');
    if (deep) deep.addEventListener('click', research);
    var share = document.getElementById('qshare');
    if (share) share.addEventListener('click', copyLink);
    Array.prototype.forEach.call(panel.querySelectorAll('.qchip'), function(b){
      b.addEventListener('click', function(){
        input.value = b.getAttribute('data-q'); input.focus(); run();
      });
    });
    input.setAttribute('aria-expanded', 'true');
  }
  // What the box did with the query that the query did not ask for. A silent
  // spelling fix reads as a wrong answer, and a silently ignored word reads as
  // a filter that was applied.
  function note(a){
    var out = '';
    if (a.fixed && a.fixed.length) {
      out += '<p class="qfix">Read <b>' + esc(a.fixed[0][0]) + '</b> as <b>' +
             esc(a.fixed[0][1]) + '</b></p>';
    }
    if (a.dropped && a.dropped.length && a.rows && a.rows.length) {
      out += '<p class="qfix">Nothing on the record uses <b>' +
             esc(a.dropped.join(', ')) + '</b>, so it was not used to filter</p>';
    }
    return out;
  }
  function nothing(say){
    var vq = '';
    for (var i = 0; i < DATA.views.length; i++) {
      vq += '<button type="button" class="qchip" data-q="' + esc(DATA.views[i].q) +
            '">' + esc(DATA.views[i].q) + '</button>';
    }
    return '<div class="qnone">' +
      (say ? '<p>Nothing on the docket matches that. The record covers ' + NALL +
             ' Alaska decisions about artificial intelligence, so a question about ' +
             'anything else has no answer here rather than a wrong one.</p>' : '') +
      '<p class="qtryl">TRY ONE OF THESE</p>' +
      '<div class="qalso qnonealso">' + vq + '</div>' +
      // ASK, DO NOT WATCH. This box answers inside the page and sends nothing,
      // which is printed a few lines below it and is the reason a reader can
      // type an address or a project they care about without thinking twice.
      // That promise costs the one signal a search box normally gives you,
      // which is what people looked for and did not find. This is the honest
      // way to buy it back: a reader who wants to tell us does, deliberately,
      // and a reader who does not is not counted anyway.
      '<p class="qmiss">Looking for a decision this record does not track? ' +
      '<a href="../contact/">Tell us what it is</a> and we will go and find it.</p>' +
      // Two escalations, cheapest first. The written answer reads the same
      // record this page ships and comes back in a couple of seconds; the
      // archive clones the repository and takes minutes. Neither runs on its
      // own: firing either one on every no-match would spend on every typo,
      // and this panel appears while a reader is still typing.
      // The line above these buttons is not decoration. Everything else this
      // box does happens in the reader's own browser, which is printed under
      // the field and is the reason someone can type a project they care
      // about without thinking twice. Pressing either of these sends the words
      // typed, and only those, to the worker. What that means is set out on
      // /privacy/ under "The one thing you can choose to send"; it is not
      // repeated here.
      // The archive button lives here, because reading the whole repository
      // only makes sense once the record itself has come up empty. The written
      // answer does NOT live here any more: it hung off this panel, and this
      // panel only renders when the engine matched nothing at all, which on a
      // loose match almost never happens. The lane was reachable in principle
      // and unreachable in practice. It is on the submit button now.
      // Not offered once the worker has said the lane is off. Whether it is
      // configured is the worker's to know and it is not knowable at build
      // time, so the page learns it the only way that costs nothing: from the
      // first press. Asking up front would mean a request on every page load,
      // or a request fired by a no-match, which is a typing state, and this
      // box promises that typing sends nothing.
      (ENDPOINT && !deepOff ? '<div class="qlane">' +
                  '<button type="button" class="qdeep" id="qdeep">SEARCH THE FULL ARCHIVE</button>' +
                  '</div>' : '') +
      '</div>';
  }
  function setCount(n){
    count.textContent = n + ' OF ' + NALL;
    if (meter) meter.style.transform = 'scaleX(' + (NALL ? n / NALL : 0) + ')';
  }

  /* Moving on from an answer. Called from run(), which is the one thing every
     new query goes through: typing, a suggestion chip, a smart view, a
     catalogued question. Hooking the input event instead only caught typing,
     so clicking a chip left the old answer sitting under the new results.
     Never while a request is in flight, or the answer being waited on would
     disappear from under the reader. */
  /* Leaving the conversation entirely. Only Clear does this now: typing used
     to wipe the answer, which is right for a one-shot box and wrong for a
     thread, where the reader is composing a follow-up to what is on screen. */
  function setChatMode(on){
    if (!agentBox) return;
    agentBox.classList.toggle('chatting', on);
    var modal = on && chatMedia.matches;
    document.documentElement.classList.toggle('qchatopen', modal);
    if (modal) {
      agentBox.setAttribute('role', 'dialog');
      agentBox.setAttribute('aria-modal', 'true');
      agentBox.setAttribute('aria-label', 'Docket agent conversation');
      /* The sheet visually covers the Docket. Make the accessibility tree
         agree instead of leaving hundreds of links behind the conversation.
         Only nodes this function changed are restored on exit. */
      var branch = agentBox;
      while (branch && branch !== document.body) {
        var parent = branch.parentElement;
        if (!parent) break;
        var siblings = parent.children;
        for (var i = 0; i < siblings.length; i++) {
          var n = siblings[i];
          if (n === branch || n.contains(agentBox)) continue;
          if (!n.inert) { n.inert = true; n.setAttribute('data-qchat-inert', ''); }
        }
        branch = parent;
      }
    } else {
      agentBox.removeAttribute('role');
      agentBox.removeAttribute('aria-modal');
      agentBox.removeAttribute('aria-label');
      var held = document.querySelectorAll('[data-qchat-inert]');
      for (var j = 0; j < held.length; j++) {
        held[j].inert = false; held[j].removeAttribute('data-qchat-inert');
      }
    }
  }
  function syncChatMode(){
    if (agentBox && agentBox.classList.contains('chatting')) setChatMode(true);
  }
  if (chatMedia.addEventListener) chatMedia.addEventListener('change', syncChatMode);
  else if (chatMedia.addListener) chatMedia.addListener(syncChatMode);
  function leaveAnswer(){
    if (plainBusy || deepBusy) return;
    thread = [];
    box.classList.remove('answering');
    setChatMode(false);
    var o = document.getElementById('qout');
    if (o) { o.hidden = true; o.innerHTML = ''; }
  }
  if (agentReset) agentReset.addEventListener('click', function(){
    input.value = ''; ghost(''); leaveAnswer(); input.focus(); run();
  });

  function empty(){
    panel.hidden = true; panel.innerHTML = ''; views.hidden = false;
    if (tries) tries.hidden = false;
    if (nears) nears.hidden = false;
    shown = []; sel = -1; lastAns = null;
    setCount(NALL);
    count.textContent = NALL + ' TRACKED';
    input.setAttribute('aria-expanded', 'false');
    ghost('');
  }

  function ghost(typed){
    if (!gTyped || !gRest) return;
    var c = typed ? completion(typed) : '';
    // A completion the field has already scrolled past would sit in the wrong
    // place, so it is only offered while the whole query is still visible.
    if (c && input.scrollWidth <= input.clientWidth + 1) {
      gTyped.textContent = typed;
      gRest.textContent = c.slice(typed.length);
      box.dataset.ghost = c;
    } else {
      gTyped.textContent = ''; gRest.textContent = ''; delete box.dataset.ghost;
    }
  }

  /* =================================================================
     THE URL IS THE ANSWER'S ADDRESS. A public record whose answers cannot be
     linked is a record you have to tell people how to search. Every answer
     writes itself into the address bar, and an address with a question in it
     opens straight to that answer, so a reply in a comment thread can carry
     the answer rather than directions to it.

     replaceState, not pushState. Typing produces an answer per keystroke and
     a history entry per keystroke would bury whatever page the reader came
     from under thirty of them, which breaks the back button for the sake of
     a feature nobody asked for.
     ================================================================= */
  function share(q){
    if (!window.history || !history.replaceState) return;
    var u = location.pathname;
    if (q) u += '?q=' + encodeURIComponent(q);
    try { history.replaceState(null, '', u + location.hash); } catch (e) {}
  }
  function copyLink(){
    var btn = document.getElementById('qshare');
    var url = location.href;
    var done = function(word){
      if (!btn) return;
      btn.textContent = word;
      setTimeout(function(){ if (btn) btn.textContent = 'COPY LINK'; }, 1800);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function(){ done('COPIED'); },
                                             function(){ done('PRESS CTRL C'); });
      return;
    }
    // Older browsers, and any page served without a secure context. Selecting
    // the text is the fallback that always works, because the reader can
    // finish it themselves.
    var t = document.createElement('textarea');
    t.value = url; t.setAttribute('readonly', '');
    t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select();
    try { done(document.execCommand('copy') ? 'COPIED' : 'PRESS CTRL C'); }
    catch (e) { done('PRESS CTRL C'); }
    document.body.removeChild(t);
  }

  function run(){
    /* In a conversation the field is a chat box, so the live result list, the
       chips and the smart views stay out of the way. Clear is the way back. */
    if (box.classList.contains('answering')) { ghost(''); return; }
    var q = input.value.trim();
    share(q);
    if (!q) { empty(); return; }
    views.hidden = true;
    if (tries) tries.hidden = true;
    if (nears) nears.hidden = true;
    ghost(input.value);
    var p = plan(q);
    if (!p) { empty(); return; }
    var a = resolve(p);
    a.fixed = p.fixed;
    a.dropped = p.dropped;
    var route = p.exact ? CATMAP[p.q] : (a.route || '');
    if (!route && a.rows && a.rows.length === 1) route = 'what:' + a.rows[0].id;
    paint(a, route);
    setCount(a.rows ? a.rows.length : 0);
  }

  function view(key){
    for (var i = 0; i < DATA.views.length; i++) {
      if (DATA.views[i].key === key) {
        // A view is a saved query and nothing more, so it goes into the field
        // like one. Clearing the field is then the way back, which is the only
        // way back a reader would think to try.
        input.value = DATA.views[i].q;
        run();
        return;
      }
    }
  }

  function move(step){
    var hits = panel.querySelectorAll('.qhit');

    if (!hits.length) return;
    if (sel >= 0 && hits[sel]) hits[sel].classList.remove('sel');
    sel += step;
    if (sel < 0) sel = hits.length - 1;
    if (sel >= hits.length) sel = 0;
    if (hits[sel]) {
      hits[sel].classList.add('sel');
      hits[sel].scrollIntoView({block: 'nearest'});
    }
  }

  /* ---- the archive lane, for a question the index cannot answer ---- */
  /* THE HUMAN CHECK.
     Rendered EXPLICITLY, holding the widget id, because every earlier shape
     failed for its own reason and all of them failed the same way from the
     reader's side: "finish the human check first" after doing nothing.
       - the default widget was visible and flickered under the field
       - interaction-only alone had no token ready when someone submitted fast
       - adding execution=execute stopped it running at all, and
         turnstile.execute() with no argument does nothing to a widget
         rendered implicitly, so no token ever arrived
     Explicit render gives a handle, so execute and reset have something to
     act on, and the callback hands the token over instead of being polled
     for one that may never exist. */
  var tsId = null, tsToken = '';
  function armTurnstile(){
    if (box.dataset.ts || !TS_SITEKEY) return;
    box.dataset.ts = '1';
    window.qTurnstileReady = function(){
      try {
        tsId = turnstile.render(document.getElementById('qts'), {
          sitekey: TS_SITEKEY,
          theme: 'dark',
          size: 'flexible',
          /* Invisible unless a human is genuinely needed, and left on
             automatic execution so a token is being earned while the reader
             is still typing. */
          appearance: 'interaction-only',
          callback: function(t){ tsToken = t || ''; },
          'error-callback': function(){ tsToken = ''; },
          'expired-callback': function(){ tsToken = ''; }
        });
      } catch (e) { tsId = null; }
    };
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?onload=qTurnstileReady';
    s.async = true; s.defer = true; document.head.appendChild(s);
  }
  /* A token is single use, so it is cleared after every send and the widget is
     reset, which re-runs it automatically and has the next one ready. */
  function spendToken(){
    tsToken = '';
    if (TS_SITEKEY && window.turnstile && tsId !== null) {
      try { turnstile.reset(tsId); } catch (e) {}
    }
  }
  function renderCites(target, text){
    var re = /\[\[([a-z0-9-]+)\]\]/g, at = 0, m;
    while ((m = re.exec(text)) !== null) {
      if (m.index > at) target.appendChild(document.createTextNode(text.slice(at, m.index)));
      var a = document.createElement('a');
      a.className = 'cite'; a.href = '../docket/' + m[1] + '/';
      a.textContent = (byId[m[1]] ? byId[m[1]].title : m[1].replace(/-/g, ' '));
      target.appendChild(a); at = m.index + m[0].length;
    }
    if (at < text.length) target.appendChild(document.createTextNode(text.slice(at)));
  }

  /* An off-record first turn never leaves the browser. It still uses the
     conversation surface because a refusal that drops the reader back into a
     search-results layout feels like a routing failure rather than a clear
     boundary. The next turn is treated as a follow-up and reaches the agent,
     just as it does on the Texas sister docket. */
  function refuseLocally(q){
    var out = document.getElementById('qout');
    box.classList.add('answering'); setChatMode(true);
    thread.push({role: 'user', content: q});
    var reply = 'I can only answer questions supported by the Alaska AI Docket\'s ' +
      'published record. Ask about a tracked decision, agency, deadline, public-comment ' +
      'opportunity, or Alaska location.';
    thread.push({role: 'assistant', content: reply});
    if (!out) return;
    out.hidden = false;
    var oldFoot = out.querySelector('.qfrom'); if (oldFoot) oldFoot.remove();
    var oldNext = out.querySelector('.qnext'); if (oldNext) oldNext.remove();
    var asked = document.createElement('div'); asked.className = 'qturn'; asked.textContent = q;
    var body = document.createElement('div'); body.className = 'qreply'; body.textContent = reply;
    out.appendChild(asked); out.appendChild(body);
    input.value = ''; ghost('');
    var foot = document.createElement('div'); foot.className = 'qfrom';
    var note = document.createElement('span');
    note.textContent = 'Checked locally against the published record. Nothing was sent.';
    foot.appendChild(note);
    var feedback = document.createElement('button');
    feedback.type = 'button'; feedback.className = 'qagain'; feedback.textContent = 'Send feedback';
    feedback.addEventListener('click', function(){
      if (window.askOpenFeedback) window.askOpenFeedback();
    });
    foot.appendChild(feedback);
    var reset = document.createElement('button');
    reset.type = 'button'; reset.className = 'qagain'; reset.textContent = 'Start over';
    reset.addEventListener('click', function(){
      input.value = ''; leaveAnswer(); input.focus(); run();
    });
    foot.appendChild(reset); out.appendChild(foot);
    if (agentReset) agentReset.disabled = false;
    requestAnimationFrame(function(){ out.scrollTop = out.scrollHeight; input.focus(); });
  }
  /* The written answer. The whole record goes into one prompt, so there is no
     retrieval here and nothing to go stale: the file the worker reads is built
     by the same pass that built this page. Every sentence is checked against
     the record's own numerals before it arrives, and a sentence that fails is
     cut rather than smoothed over, which is what the withheld note says. */
  /* whyCut lives in ASK_COMMON_JS, because the homepage box says the same
     thing and two copies of a guard's wording is how two pages end up telling
     a reader different stories about the same refusal. */
  var whyCut = window.askWhyCut;

  function plain(){
    if (plainBusy || !ENDPOINT) return;
    var q = input.value.trim(); if (!q) return;
    var classification = window.__askClassify(q, thread.length);
    if (classification.bucket === 'refuse') { refuseLocally(q); return; }
    /* Captured before the field clears. This deterministic answer is never
       the primary submitted experience; it is the no-cost safety net if the
       Worker's monthly written-answer budget has actually been exhausted. */
    var localFallback = lastAns;
    plainBusy = true;
    // The submit button IS the control now, so it carries the busy state.
    var btn = document.getElementById('qgo');
    var out = document.getElementById('qout');
    if (btn) { btn.disabled = true; btn.classList.add('busy'); }
    /* Take the screen over: the starters, chips and live list all go, so the
       answer is the only thing on it. */
    box.classList.add('answering');
    setChatMode(true);
    if (agentReset) agentReset.disabled = true;
    thread.push({ role: 'user', content: q });
    var body = null;
    if (out) {
      out.hidden = false;
      var oldFoot = out.querySelector('.qfrom');
      if (oldFoot) oldFoot.remove();
      /* The previous answer's offer goes with it. Left in place it would sit
         under the new question offering the old one's follow-up. */
      var oldNext = out.querySelector('.qnext');
      if (oldNext) oldNext.remove();
      /* The question IS read back now, and that reverses an earlier call. In a
         one-shot box the echo was duplication, because the question sat in the
         field an inch above. In a thread it is the only record of what was
         asked three answers ago, and the field has been cleared for the next
         one. */
      var asked = document.createElement('div');
      asked.className = 'qturn'; asked.textContent = q;
      out.appendChild(asked);
      body = document.createElement('div');
      body.className = 'qreply';
      out.appendChild(body);
      /* Emptied so the field is ready for a follow-up rather than still
         holding the question that was just answered. */
      input.value = ''; ghost('');
      /* The question goes to the top and the answer arrives under it, the way
         a chat moves. Scrolling to the ANSWER instead put an empty box on
         screen and the question off the top of it, and scrolling to the field
         would have chased it back down as the reply pushed it along.
         Not scrollIntoView: the nav is sticky and two rows tall on a phone, so
         start-of-element is under it. Its height is measured rather than
         guessed, because guessing 92px hid the question on a 430px screen. */
      var nav = document.querySelector('.topnav');
      window.scrollTo({
        behavior: 'smooth',
        top: asked.getBoundingClientRect().top + window.pageYOffset -
             ((nav ? nav.getBoundingClientRect().height : 0) + 16)});
    }
    /* One way back, always present once an answer is on screen. */
    /* The footer: where this came from, and one way out. Below the answer,
       because provenance is a footnote. */
    var provenance = 'Written from the published record. Every figure checked against it.';
    function again(){
      /* What it said goes back into the thread, so a follow-up can refer to
         it. Only the part that survived the guard: a sentence the reader never
         saw must not be something the model can build on either. */
      if (saidSoFar.length) {
        thread.push({ role: 'assistant', content: saidSoFar.join(' ') });
      } else {
        thread.pop();  /* nothing came back, so that question is not history */
      }
      if (!out || out.querySelector('.qfrom')) return;
      /* The closing offer, as one press. It goes above the provenance line,
         because it belongs to the answer and the provenance is a footnote to
         both. Only the last VERIFIED sentence is considered: on a cut answer
         the offer never arrived, and inventing one would be the page writing
         a question the record never offered to answer. */
      var nextQ = saidSoFar.length
        ? window.askFollowUp(saidSoFar[saidSoFar.length - 1]) : null;
      if (nextQ) {
        var nb = document.createElement('button');
        nb.type = 'button'; nb.className = 'qnext';
        nb.textContent = 'Yes, show me';
        nb.addEventListener('click', function(){
          input.value = nextQ;
          ghost('');
          input.focus();
          /* Caret at the end, so a reader who wants to add to it can type
             straight away rather than landing in the middle of the line. */
          try { input.setSelectionRange(nextQ.length, nextQ.length); } catch (e) {}
          nb.remove();
        });
        out.appendChild(nb);
      }
      var f = document.createElement('div'); f.className = 'qfrom';
      if (started) {
        var note = document.createElement('span');
        /* Provenance only. "Ask a follow-up below" was chrome standing in for
           a real offer, and it was there because the model's own closing
           offer kept being cut: the guard drops everything after the sentence
           that fails, and the offer is always last. With the cut fixed the
           offer arrives on its own, written from what the answer just said,
           and a generic instruction underneath it reads as the box not having
           read its own reply. */
        note.textContent = provenance;
        f.appendChild(note);
      }
      var b = document.createElement('button');
      var fbb = document.createElement('button');
      fbb.type = 'button'; fbb.className = 'qagain'; fbb.textContent = 'Send feedback';
      fbb.addEventListener('click', function(){
        if (window.askOpenFeedback) window.askOpenFeedback();
      });
      f.appendChild(fbb);
      b.type = 'button'; b.className = 'qagain'; b.textContent = 'Start over';
      b.addEventListener('click', function(){
        input.value = '';
        leaveAnswer();
        input.focus(); run();
      });
      f.appendChild(b);
      out.appendChild(f);
    }
    var done = function(){
      plainBusy = false;
      if (btn) { btn.disabled = false; btn.classList.remove('busy'); }
      if (agentReset) agentReset.disabled = false;
      spendToken();
    };

    /* The answer arrives as newline delimited JSON, one event per line, and is
       rendered as it lands. The guard checks a sentence at a time on the
       worker, so a sentence that reaches the page has already been verified
       against the record: nothing here is shown first and checked later. */
    var stage = null, stageText = null, stageCount = null, para = null, started = false;
    var verifiedCount = 0;
    function setStage(t, ev){
      if (!body) return;
      ev = ev || {};
      if (!stage) {
        body.textContent = ''; stage = document.createElement('div');
        stage.className = 'qtrace'; stage.setAttribute('role', 'status');
        stage.setAttribute('aria-live', 'polite');
        var head = document.createElement('div'); head.className = 'qtracehead';
        var name = document.createElement('span'); name.textContent = 'DOCKET AGENT';
        stageCount = document.createElement('span'); stageCount.className = 'qtracecount';
        head.appendChild(name); head.appendChild(stageCount); stage.appendChild(head);
        stageText = document.createElement('div'); stageText.className = 'qstage';
        stage.appendChild(stageText);
        var steps = document.createElement('div'); steps.className = 'qsteps';
        steps.setAttribute('aria-hidden', 'true');
        for (var si = 0; si < 3; si++) steps.appendChild(document.createElement('i'));
        stage.appendChild(steps); body.appendChild(stage);
      }
      stage.classList.remove('done', 'error');
      stageText.textContent = t;
      var progress = Math.max(0, Math.min(3, Number(ev.progress || 0)));
      stageCount.textContent = progress ? progress + ' / 3' : 'LIVE';
      var bars = stage.querySelectorAll('.qsteps i');
      for (var i = 0; i < bars.length; i++) bars[i].classList.toggle('on', i < progress);
    }
    function finishStage(ev){
      if (!stage) return;
      verifiedCount = Number((ev && ev.verified) || verifiedCount || 0);
      if (started) {
        stage.classList.add('done');
        stageText.textContent = 'Verified against today\'s published record';
        stageCount.textContent = verifiedCount + (verifiedCount === 1 ? ' SENTENCE' : ' SENTENCES');
        var bars = stage.querySelectorAll('.qsteps i');
        for (var i = 0; i < bars.length; i++) bars[i].classList.add('on');
      } else { stage.remove(); stage = null; }
    }
    var saidSoFar = [];
    function addSentence(t){
      if (!body) return;
      saidSoFar.push(t);
      if (!started) { started = true;
        para = document.createElement('p'); body.appendChild(para); }
      var span = document.createElement('span');
      span.className = 'qseg';
      renderCites(span, (para.childNodes.length ? ' ' : '') + t);
      para.appendChild(span);
      verifiedCount += 1;
      if (out && out.scrollHeight - out.scrollTop - out.clientHeight < 180) {
        requestAnimationFrame(function(){ out.scrollTop = out.scrollHeight; });
      }
    }
    function handle(ev){
      if (ev.stage) setStage(ev.stage, ev);
      else if (ev.sentence) addSentence(ev.sentence);
      else if (ev.withheld) {
        if (stage) { stage.remove(); stage = null; }
        var st = document.createElement('div'); st.className = 'qstop';
        var why = whyCut(ev.withheld);
        /* Different copy when NOTHING survived, because there is no "rest".
           Saying the rest was withheld when the whole answer was withheld
           reads as a bug, and it was one. */
        st.textContent = started
          ? 'The rest was withheld because ' + why + '.'
          : 'None of that answer is shown, because ' + why + '.';
        if (body) body.appendChild(st);
      } else if (ev.capped) {
        /* Keep the deterministic engine as an operational fallback, not a
           second UI. The reader still gets a direct answer in the same thread
           instead of being sent back to a list when the model budget is full. */
        if (stage) { stage.remove(); stage = null; }
        if (body && !started) {
          provenance = 'Answered locally from the published record; the monthly written-answer limit was reached.';
          if (localFallback && localFallback.lead) {
            addSentence(localFallback.lead);
            if (localFallback.sub) addSentence(localFallback.sub);
          } else {
            addSentence('The written-answer limit has been reached for this month, and the published record does not carry a direct local answer to that question.');
          }
        }
      } else if (ev.error) {
        if (stage) { stage.remove(); stage = null; }
        if (body && !started) body.textContent = ev.error;
      } else if (ev.done) {
        finishStage(ev);
      }
    }

    /* Wait for the human check rather than racing it. The widget passes on
       its own for a real browser, but not instantly, and submitting before it
       has a token must never post an empty one and put the Worker's refusal on
       screen as if the reader had done something wrong. */
    /* A Turnstile token is single use, so every question needs a fresh one and
       the previous answer's reset() left the widget holding nothing. The first
       question worked and every one after it was refused with "finish the
       human check first", which is a confusing thing to tell someone who did
       nothing wrong. Ask for a new one explicitly, then wait for it. */
    function token(){
      if (!TS_SITEKEY) return Promise.resolve('');
      if (tsToken) return Promise.resolve(tsToken);
      setStage('Passing the human check', {progress: 0});
      /* The widget runs on its own; this only waits for the callback. If the
         script has not loaded at all yet, keep waiting rather than giving up,
         because a slow network is not a failed check. */
      return new Promise(function(resolve, reject){
        var tries = 0, restarted = false;
        var t = setInterval(function(){
          if (tsToken) { clearInterval(t); resolve(tsToken); return; }
          tries += 1;
          /* A very fast submit can arrive while the newly rendered widget is
             still between loading and execution. Once its handle exists, one
             reset gives that stalled first run a clean start. Normal readers
             already have a token and never take this branch. */
          if (!restarted && tries > 5 && window.turnstile && tsId !== null) {
            restarted = true;
            setStage('Finishing the human check', {progress: 0});
            try { turnstile.reset(tsId); } catch (e) {}
          }
          if (tries > 150) {
            clearInterval(t);
            reject(new Error('The human check didn\'t finish. Tap send to try again.'));
          }
        }, 100);
      });
    }

    token().then(function(tok){
      setStage('Opening today\'s published record', {progress: 1});
      return fetch(ENDPOINT + '/answer', {method: 'POST', headers: {'content-type': 'application/json'},
        body: JSON.stringify({messages: thread, turnstile_token: tok || null})});
    })
      .then(function(r){
        if (!r.body || !r.body.getReader) {
          /* No streaming in this browser. Read it whole and play it out. */
          return r.text().then(function(t){
            t.split('\n').forEach(function(l){ if (l.trim()) handle(JSON.parse(l)); });
          });
        }
        var reader = r.body.getReader(), dec = new TextDecoder(), buf = '';
        return (function pump(){
          return reader.read().then(function(res){
            if (res.done) {
              if (buf.trim()) { try { handle(JSON.parse(buf)); } catch (e) {} }
              return;
            }
            buf += dec.decode(res.value, {stream: true});
            var lines = buf.split('\n'); buf = lines.pop();
            for (var i = 0; i < lines.length; i++) {
              if (!lines[i].trim()) continue;
              try { handle(JSON.parse(lines[i])); } catch (e) {}
            }
            return pump();
          });
        })();
      })
      .then(function(){
        if (stage && !stage.classList.contains('done')) finishStage({verified: verifiedCount});
        if (body && !started && !body.textContent) body.textContent = 'The record does not answer that.';
        again(); done();
      })
      .catch(function(e){
        if (body) { if (stage) { stage.remove(); stage = null; }
                    if (!started) body.textContent = (e && e.message) || 'that did not work';
                    /* A failed background check spent no request and removed
                       this question from thread history. Put it back in the
                       composer so the promised one-tap retry is a real one. */
                    if (!started && e && /human check/i.test(e.message || '')) {
                      input.value = q; ghost(input.value);
                    }
                    again(); }
        done();
      });
  }

  function research(){
    if (deepBusy || !ENDPOINT) return;
    var q = input.value.trim(); if (!q) return;
    deepBusy = true;
    var btn = document.getElementById('qdeep');
    var out = document.getElementById('qout');
    if (btn) { btn.disabled = true; btn.textContent = 'READING THE ARCHIVE...'; }
    box.classList.add('answering'); setChatMode(true);
    if (agentReset) agentReset.disabled = true;
    /* Its own node inside the thread, not the thread itself. Writing over
       #qout was harmless when that element held one answer and destroys a
       conversation now that it holds all of them: a reader with three
       exchanges on screen who types something unmatched and presses this
       would have watched all three vanish. */
    var asked = document.createElement('div');
    asked.className = 'qturn'; asked.textContent = q;
    var slot = document.createElement('div'); slot.className = 'qreply';
    var trace = document.createElement('div'); trace.className = 'qtrace';
    trace.setAttribute('role', 'status'); trace.setAttribute('aria-live', 'polite');
    var head = document.createElement('div'); head.className = 'qtracehead';
    var hn = document.createElement('span'); hn.textContent = 'FULL ARCHIVE';
    var hc = document.createElement('span'); hc.className = 'qtracecount'; hc.textContent = 'LIVE';
    head.appendChild(hn); head.appendChild(hc); trace.appendChild(head);
    var status = document.createElement('div'); status.className = 'qstage';
    status.textContent = 'Archive run started; waiting for its verified answer';
    trace.appendChild(status); slot.appendChild(trace);
    var deepStarted = Date.now();
    if (out) { out.hidden = false; out.appendChild(asked); out.appendChild(slot); }
    var tok = tsToken;
    fetch(ENDPOINT + '/deep', {method: 'POST', headers: {'content-type': 'application/json'},
      body: JSON.stringify({question: q, turnstile_token: tok || null})})
      .then(function(r){ return r.json().then(function(d){
        if (!r.ok) { var er = new Error(d.error || 'that did not work');
                     er.status = r.status; throw er; }
        return d; }); })
      .then(function(d){
        input.value = ''; ghost('');
        var tries = 0;
        (function poll(){
          if (++tries > 300) { slot.textContent = 'The run did not finish in time.';
                               deepBusy = false; if (agentReset) agentReset.disabled = false;
                               if (btn) { btn.disabled = false; btn.textContent = 'TRY AGAIN'; } return; }
          status.textContent = 'Archive run active / ' +
            Math.max(1, Math.round((Date.now() - deepStarted) / 1000)) + ' seconds elapsed';
          fetch(ENDPOINT + '/result?id=' + encodeURIComponent(d.id))
            .then(function(r){ return r.json(); })
            .then(function(s){
              if (s.state === 'running') { setTimeout(poll, 4000); return; }
              slot.textContent = '';
              if (s.state === 'done' && s.text) {
                var p = document.createElement('p'); p.style.margin = '0';
                renderCites(p, s.text); slot.appendChild(p);
                if (s.withheld) {
                  var st = document.createElement('div'); st.className = 'qstop';
                  st.textContent = 'The rest was withheld because ' + whyCut(s.reason) + '.';
                  slot.appendChild(st);
                }
              } else { slot.textContent = s.error || 'The archive run returned no answer.'; }
              deepBusy = false;
              if (agentReset) agentReset.disabled = false;
              if (btn) { btn.disabled = false; btn.textContent = 'SEARCH THE FULL ARCHIVE'; }
              spendToken();
            }).catch(function(){ setTimeout(poll, 4000); });
        })();
      }).catch(function(e){
        /* A 503 is the lane being switched off, not a request that went wrong.
           TRY AGAIN there is a button that can't ever work, and "research is
           not configured" is a sentence written for whoever deploys this and
           not for whoever is reading it. Say what is true, put it where the
           press was rather than over the thread, and stop offering the door. */
        if (e && e.status === 503) {
          deepOff = true;
          slot.remove(); asked.remove();
          if (out && !out.childNodes.length) { out.hidden = true; }
          box.classList.remove('answering'); setChatMode(false);
          var lane = btn && btn.parentNode;
          if (lane) { lane.className = 'qlane qlaneoff'; lane.textContent =
            'The archive search is not running right now. Press Enter and the ' +
            'written answer will read the published record instead.'; }
          deepBusy = false;
          if (agentReset) agentReset.disabled = false;
          return;
        }
        slot.textContent = (e && e.message) || 'that did not work';
        deepBusy = false;
        if (agentReset) agentReset.disabled = false;
        if (btn) { btn.disabled = false; btn.textContent = 'TRY AGAIN'; }
      });
  }

  /* ---- wiring ----
     Typing schedules a frame rather than doing the work inside the keystroke.
     A reader typing at speed, or holding a key down, fires more input events
     than there are frames to show them, and every one of those but the last
     is work whose result is thrown away. On a phone that is the difference
     between a box that keeps up and one that stutters.
     Anything that READS the painted list flushes first, so the DOM a keyboard
     walks is never a frame behind the field it belongs to. */
  var frame = 0, timer = 0;
  function apply(){
    if (frame) { cancelAnimationFrame(frame); frame = 0; }
    if (timer) { clearTimeout(timer); timer = 0; }
    run();
  }
  function schedule(){
    if (frame || timer) return;
    frame = requestAnimationFrame(apply);
    // Frames stop in a backgrounded tab, and an answer that waits for one
    // that is never coming is a box that has stopped working. The timer is
    // the floor under the frame, and whichever arrives first cancels the
    // other, so the work still happens exactly once.
    timer = setTimeout(apply, 32);
  }
  function flush(){ if (frame || timer) apply(); }
  input.addEventListener('input', schedule);
  input.addEventListener('focus', function(){ box.classList.add('on'); armTurnstile(); });
  input.addEventListener('blur', function(){
    if (!input.value.trim()) box.classList.remove('on');
  });
  /* One action for the arrow button and for Enter, doing whatever is most
     obvious from what is on screen. Enter used to fire only when a result had
     been arrow-selected, so typing a question and pressing Enter did nothing
     at all, which is the single most natural thing to try. */
  function submit(){
    flush();
    /* An arrow-selected result is a deliberate pick, so honour it. */
    var hits = panel.querySelectorAll('.qhit');
    if (sel >= 0 && hits[sel]) { hits[sel].click(); return; }
    /* Otherwise submitting a question means answer the question. The live list
       is what typing gives you and it is free; pressing this asks for a
       sentence. Routing to the top hit instead is how the model lane ended up
       unreachable, because the engine nearly always has SOME match and the
       reader never got past it. */
    if (input.value.trim() && ENDPOINT) { plain(); return; }
    if (box.dataset.ghost) { input.value = box.dataset.ghost; run(); return; }
    if (hits.length) hits[0].click();
  }
  var go = document.getElementById('qgo');
  if (go) go.addEventListener('click', function(){ input.focus(); submit(); });

  input.addEventListener('keydown', function(e){
    flush();
    if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
    else if (e.key === 'Tab' && box.dataset.ghost && !e.shiftKey) {
      e.preventDefault(); input.value = box.dataset.ghost; run();
    } else if (e.key === 'ArrowRight' && box.dataset.ghost &&
               input.selectionStart === input.value.length) {
      e.preventDefault(); input.value = box.dataset.ghost; run();
    } else if (e.key === 'Enter') {
      e.preventDefault(); submit();
    } else if (e.key === 'Escape') {
      if (agentBox && agentBox.classList.contains('chatting') && !plainBusy && !deepBusy) {
        input.value = ''; leaveAnswer(); run();
      } else if (input.value) { input.value = ''; run(); }
      else { input.blur(); box.classList.remove('on'); }
    }
  });
  Array.prototype.forEach.call(views.querySelectorAll('.qview'), function(b){
    b.addEventListener('click', function(){ input.focus(); view(b.getAttribute('data-key')); });
  });
  Array.prototype.forEach.call(box.querySelectorAll('.qtry'), function(b){
    b.addEventListener('click', function(){
      var t = b.textContent.trim();
      // The near chips carry a town, so they are turned into the question a
      // reader would have typed rather than being a control of their own.
      input.value = b.classList.contains('qnear')
        ? 'What is happening near ' + t + '?' : t;
      input.focus(); run();
    });
  });
  document.addEventListener('keydown', function(e){
    if ((e.metaKey || e.ctrlKey) && (e.key === 'k' || e.key === 'K')) {
      e.preventDefault(); input.focus(); input.select();
    }
  });
  // The card lighting follows the pointer. One delegated listener writing two
  // custom properties, so hover costs a style recalculation and not a layout.
  var raf = 0, mx = 0, my = 0, mt = null;
  panel.addEventListener('mousemove', function(e){
    var hit = e.target.closest ? e.target.closest('.qhit') : null;
    if (!hit) return;
    var r = hit.getBoundingClientRect();
    mx = e.clientX - r.left; my = e.clientY - r.top; mt = hit;
    if (!raf) raf = requestAnimationFrame(function(){
      raf = 0;
      if (mt) { mt.style.setProperty('--mx', mx + 'px'); mt.style.setProperty('--my', my + 'px'); }
    });
  });

  // An address carrying a question opens on its answer. The box is scrolled
  // into view because a shared link usually lands mid page, and an answer the
  // reader has to go looking for is not much better than no link at all.
  (function(){
    var m = /[?&]q=([^&]*)/.exec(location.search);
    if (!m) { empty(); return; }
    var q = '';
    try { q = decodeURIComponent(m[1].replace(/\+/g, ' ')); } catch (e) { q = ''; }
    q = q.slice(0, 400).replace(/[\u0000-\u001f]/g, ' ').trim();
    if (!q) { empty(); return; }
    empty();
    input.value = q;
    box.classList.add('on');
    run();
    if (box.scrollIntoView) box.scrollIntoView({block: 'center'});
  })();
})();
"""


def ask_html(today):
    """The query box, or nothing at all when it has nothing to query.

    Rendering nothing is deliberate. The index is what makes this instant, so a
    page that failed to build one should show the docket it already has rather
    than a search field that returns nothing.
    """
    data = ask_answers.build(today)
    if not data["index"]:
        return ""
    cards = "".join(
        '<button type="button" class="qview" data-key="%s"><b>%s</b>'
        '<i>%s</i><span><em>%s</em><u>%s</u></span></button>'
        % (esc(v["key"]), esc(v["q"]), esc(v.get("tag") or v["q"]),
           ("%d TRACKED" % len(v["ids"])) if v["ids"] else "NONE RIGHT NOW",
           len(v["ids"]))
        for v in data["views"])
    tries = "".join('<button type="button" class="qtry">%s</button>' % esc(q)
                    for q in data["try"])
    # A reader who would never think to type the word near still gets there.
    # The towns are ordered by size in the gazetteer, so this is the eight
    # most people live in, and every one of them is a real catalogued
    # question rather than a control with its own behaviour.
    hoods = "".join(
        '<button type="button" class="qtry qnear">%s</button>' % esc(p["name"])
        for p in (data.get("near", {}).get("places") or [])[:8])
    endpoint = ASK_ENDPOINT if ASK_ENDPOINT else ""
    n = len(data["index"])
    # THE THREAD SITS ABOVE THE FIELD, which is where every chat worth using
    # puts it: what was said scrolls up, and the thing you type into stays put
    # at the bottom. It was underneath, so a second question meant reading
    # down past an answer, then back up to the field, then down again for the
    # reply. It is OUTSIDE .qbox rather than its first child because the
    # counter is positioned off the box's top edge and the glow is drawn on
    # the box, and both of those belong to the field and not to the thread.
    return f"""<div class="qagent" id="qagent">
<div class="qagentbar" aria-label="Docket agent conversation">
  <span class="qagentmark" aria-hidden="true">AK</span>
  <span class="qagentname"><b>Docket agent</b><span>PUBLISHED RECORD / VERIFIED SENTENCES</span></span>
  <button type="button" class="qagentreset" id="qagentreset">START OVER</button>
</div>
<div class="qout" id="qout" role="log" aria-live="polite" aria-relevant="additions" hidden></div>
<div class="qbox" id="qbox" data-reveal
     data-endpoint="{esc(endpoint)}" data-sitekey="{esc(TS_SITEKEY)}">
<span class="qcount" id="qcount" aria-hidden="true"></span>
<div class="qshell"><div class="qfield">
  <svg class="qicon" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9" r="6"
    stroke="currentColor" stroke-width="1.7"/><path d="m13.5 13.5 4 4"
    stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>
  <label class="vh" for="qq">Ask the docket</label>
  <div class="qinput">
    <div class="qghost" aria-hidden="true"><span id="qgt"></span><span id="qgr"></span></div>
    <input id="qq" type="text" autocomplete="off" spellcheck="true" enterkeyhint="send"
           autocapitalize="sentences" role="combobox"
           aria-expanded="false" aria-controls="qres" aria-autocomplete="list"
           placeholder="Ask the record, then keep asking">
  </div>
  <button type="button" class="qgo" id="qgo" aria-label="Ask this question">
    <svg viewBox="0 0 24 24" aria-hidden="true" fill="none"><path d="M5 12h12M12 6l6 6-6 6"
      stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
  </button>
</div><div class="qrail"><div class="qmeter" id="qmeter"></div></div></div>
<div class="qviews" id="qviews">{cards}</div>
<div class="qstrips"><div class="qtries" id="qtries"><span class="qtryl">TRY</span>{tries}</div>
<div class="qtries qnears" id="qnears"><span class="qtryl">NEAR</span>{hoods}</div></div>
<div class="qpanel" id="qres" role="listbox" aria-label="Answer" hidden></div>
<!-- The written answer lands in #qout, above the field. It sits OUTSIDE the
     results panel on purpose. It used to be rendered inside the no-match
     panel, which only appears when the engine matched nothing at all. A loose
     match means the engine nearly always returns something, so that panel
     nearly never appeared, so the answer lane was reachable in principle and
     unreachable in practice. Living outside it works for any question,
     matched or not. -->
<div id="qts"></div>
<!-- The keyboard hint row is gone at the maintainer's call. It taught four
     shortcuts that a phone has no keys for, on a box most people reach from a
     phone, and it sat where the eye lands after typing. The shortcuts all
     still work. What the two sending buttons do is described in full on
     /privacy/ under "The one thing you can choose to send". -->
<script type="application/json" id="qdata">{ld_json(ask_answers.ship(data))}</script>
</div></div>"""

MAP_JS = """
(function(){
  'use strict';
/* ------------------------ the docket map ------------------------
   Pan and zoom, and on a phone an opening view fitted to the pins.

   GEOMETRY scales, MARKS do not. The coastline, the grid and the pipeline
   live inside #mzoom and take the transform. Every pin, dot, tether and
   plant is a .mk group carrying its map coordinate, and it gets REPOSITIONED
   rather than resized. Without that split, the fitted phone view would blow
   the badges up to the size of boroughs.

   Everything here is an enhancement. With no script the map is already drawn
   at the right positions and every pin is already a working link. */
var mapsvg = document.querySelector('.maphero svg');
if (mapsvg && mapsvg.querySelector('#mzoom')) {
  var VBW = 1000, VBH = 620;
  var mz = mapsvg.querySelector('#mzoom');
  var marks = [].slice.call(mapsvg.querySelectorAll('.mk'));
  var reset = document.getElementById('mapreset');
  var k = 1, tx = 0, ty = 0, mscale = 1, home = null, minK = 1;

  /* The svg is xMidYMid SLICE, so on a phone, where the frame is far taller
     than the map's own 1000 by 620, the drawing is scaled to FILL and the
     sides are cropped. That means the scale is not simply width over 1000,
     and the window a reader can actually see is smaller than the viewBox.
     Ask the browser for the real matrix rather than assuming either. */
  function ctm(){
    var m = mapsvg.getScreenCTM();
    return (m && m.a) ? m.a : (mapsvg.getBoundingClientRect().width / VBW) || 1;
  }
  function px(){ return 1 / ctm(); }   /* viewBox units per css pixel */
  function view(){                     /* the visible window, in viewBox units */
    var r = mapsvg.getBoundingClientRect(), s = ctm();
    var w = s ? r.width / s : VBW, h = s ? r.height / s : VBH;
    return { w: w, h: h, x0: VBW / 2 - w / 2, y0: VBH / 2 - h / 2,
             x1: VBW / 2 + w / 2, y1: VBH / 2 + h / 2 };
  }
  var inset = 0;   /* band at the top the sticky nav will cover anyway */
  function clampT(){
    /* Two regimes. When the drawing is BIGGER than the frame, keep it covering
       so no drag can leave a band of empty background. When it is SMALLER,
       centre it instead, which is what happens on a short landscape frame where
       the pins only fit if the map shrinks past the point of filling. Clamping
       to cover in that case is what cropped eight pins clean off the map. The
       top is allowed to fall short by `inset`, the strip behind the sticky nav. */
    var v = view(), w = VBW * k, h = VBH * k, top = v.y0 + inset, uh = v.h - inset;
    tx = (w <= v.w) ? v.x0 + (v.w - w) / 2
                    : Math.min(v.x0, Math.max(v.x1 - w, tx));
    ty = (h <= uh) ? top + (uh - h) / 2
                   : Math.min(top, Math.max(v.y1 - h, ty));
  }
  function apply(){
    mz.setAttribute('transform', 'translate(' + tx.toFixed(2) + ' ' + ty.toFixed(2) +
                    ') scale(' + k.toFixed(4) + ')');
    for (var i = 0; i < marks.length; i++) {
      var m = marks[i];
      var x = (+m.getAttribute('data-x')) * k + tx;
      var y = (+m.getAttribute('data-y')) * k + ty;
      m.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) +
                     ') scale(' + mscale.toFixed(3) + ')');
    }
    if (reset) {
      var atHome = Math.abs(k - home.k) < 0.01 &&
                   Math.abs(tx - home.tx) < 1 && Math.abs(ty - home.ty) < 1;
      reset.classList.toggle('on', !atHome);
    }
  }
  function zoomAt(nk, cx, cy){
    nk = Math.min(8, Math.max(minK, nk));
    if (nk === k) return;
    tx = cx - (cx - tx) * (nk / k);
    ty = cy - (cy - ty) * (nk / k);
    k = nk; clampT(); apply();
  }
  function toVB(ev){
    var r = mapsvg.getBoundingClientRect(), s = px();
    return { x: (ev.clientX - r.left) * s, y: (ev.clientY - r.top) * s };
  }

  /* On a narrow screen the whole state squeezes into a couple of hundred
     pixels and the pins are about five across, so open on the pins instead,
     and scale the marks UP because the svg itself is scaled so far down. */
  function fit(){
    var v = view();
    /* A mark is constant size in viewBox units and the drawing is scaled to the
       frame, so a badge that reads fine on a desktop comes out about 14px across
       on a handset. Scale the marks until a badge is roughly 30px, a real target
       for a thumb, without letting the pins swallow the state. 28 units is the
       badge diameter.

       Pure geometry, so it needs no breakpoint: on a wide screen the ratio lands
       under 1 and the Math.max pins it there. This used to be gated on a 620px
       width test, which is why a tablet drew its badges at 20px for no reason. */
    mscale = Math.max(1, Math.min(3.4, 30 / (28 * ctm())));

    /* EACH PIN STATES ITS OWN REACH, AND THE FIT BELIEVES IT (2026-09-09).
       An anchor is a point and a badge is not. The badge hangs up to LEAD_MIN
       off its dot and can be 71 units wide, so the ink reaches much further to
       one side than the other, and the amount is a property of THAT pin. This
       used to be a flat 45 units on all four sides of every anchor, a number
       that described the marks in front of whoever wrote it. Widening the tap
       targets made three badges outgrow it and they hung off the frame on a
       320px phone and a landscape one, invisible to a constant.

       data-ink is written by docket_build as left,right,up,down in unzoomed
       units. Marks are repositioned rather than resized, so multiplying by the
       mark scale gives the true extent at EVERY zoom, which is why the reach
       is kept separate from the anchor below instead of padding it. */
    var pinX = [], pinY = [], inkL = [], inkR = [], inkU = [], inkD = [];
    for (var i = 0; i < marks.length; i++) {
      if (!/pinmk/.test(marks[i].getAttribute('class') || '')) continue;
      var raw = (marks[i].getAttribute('data-ink') || '').split(',');
      /* A mark with no declaration still gets the old allowance, so an older
         page or a mark this build does not know about is framed loosely rather
         than cropped. */
      var il = raw.length === 4 ? +raw[0] : 45, ir = raw.length === 4 ? +raw[1] : 45,
          iu = raw.length === 4 ? +raw[2] : 45, id = raw.length === 4 ? +raw[3] : 45;
      pinX.push(+marks[i].getAttribute('data-x'));
      pinY.push(+marks[i].getAttribute('data-y'));
      /* Stored UNSCALED. The mark scale is solved below rather than assumed,
         so the reach has to stay multipliable. */
      inkL.push(il); inkR.push(ir); inkU.push(iu); inkD.push(id);
    }

    /* THE HOME VIEW FRAMES ALASKA, NOT THE PINS.
       Fitting the pin bbox alone drops the reader into whatever corner the
       decisions happen to cluster in. Right now that is the Railbelt, so the
       map opened zoomed into the east side with the Peninsula and the
       Aleutians cut off and nothing to tell you what you were looking at. The
       state is the subject and the pins are marks on it, so frame the union of
       the coastline and the padded pins: the whole shape reads, and no badge
       hangs off an edge. */
    var coast = mz.querySelector('.coast'), cb = null;
    if (coast && coast.getBBox) { try { cb = coast.getBBox(); } catch (e) { cb = null; } }

    /* What the drawing needs, at a given zoom, in viewBox units. The coastline
       scales with k because it is inside the zoomed group. A pin's ANCHOR
       scales with k too, but the ink it throws does not, because marks are
       repositioned and never resized. Keeping the two apart is the whole point:
       padding an anchor and then multiplying by k reserves only k of the room
       the badge actually occupies, which is how a pin cleared the nav by
       arithmetic and still sat behind it. */
    function need(kk, m) {
      var a = 1e9, b = -1e9, c = 1e9, d = -1e9;
      if (cb && cb.width && cb.height) {
        a = cb.x * kk; b = (cb.x + cb.width) * kk;
        c = cb.y * kk; d = (cb.y + cb.height) * kk;
      }
      for (var j = 0; j < pinX.length; j++) {
        a = Math.min(a, pinX[j] * kk - inkL[j] * m); b = Math.max(b, pinX[j] * kk + inkR[j] * m);
        c = Math.min(c, pinY[j] * kk - inkU[j] * m); d = Math.max(d, pinY[j] * kk + inkD[j] * m);
      }
      return { x0: a, x1: b, y0: c, y1: d, w: b - a, h: d - c };
    }

    if (!pinX.length && !(cb && cb.width && cb.height)) {
      inset = 0; k = 1; minK = 1; tx = 0; ty = 0; clampT();
      home = { k: k, tx: tx, ty: ty };
      return;
    }

    /* THE DECISION IS GEOMETRIC, NOT A BREAKPOINT.
       Leave the drawing alone when the state and its pins already fit the frame
       at rest, and zoom out to them when they do not. A width test got this
       wrong in both directions: a landscape phone is 750 wide so it counted as
       a big screen, but slice left the frame 312 units tall and the
       northernmost pin was cropped clean off the map. */
    /* The site nav is sticky, so scrolled to the right place it sits over the
       top of the map. Work out that band FIRST, because a pin sitting inside
       the frame but underneath the nav is not visible, and testing the fit
       without it is how a tablet ended up hiding its northernmost pin while
       reporting that everything was on screen. Capped, or the nav would be
       allowed to eat the whole map on a short frame.

       The cap is 0.36 rather than a rounder 0.3 because a landscape phone
       gives the map a 219px frame under a 71px nav, so the real band IS 32
       percent of it. Capping under the truth does not make the nav smaller, it
       just moves a pin under it, which is what a 0.3 cap did to the Cook Inlet
       pin. The map still keeps roughly two thirds of its frame. */
    var nav = document.querySelector('.topnav');
    /* Serialized SVG transforms round the fitted marks. Keep one CSS pixel
       of clearance so that rounding can't put a pin under the sticky nav. */
    var top = Math.min(nav ? (nav.getBoundingClientRect().height + 1) * px() : 0, v.h * 0.36);

    var rest = need(1, mscale);
    var fits = rest.x0 >= v.x0 && rest.x1 <= v.x1 &&
               rest.y0 >= (v.y0 + top) && rest.y1 <= v.y1;
    if (fits) {
      inset = 0; k = 1; minK = 1; tx = 0; ty = 0; clampT();
      home = { k: k, tx: tx, ty: ty };
      return;
    }
    inset = top;
    var uy0 = v.y0 + top, uh = Math.max(40, v.h - top);

    /* SOLVE FOR THE ZOOM, DO NOT ESTIMATE IT.
       The floor is NOT 1. preserveAspectRatio is slice, so the drawing is
       scaled to COVER the frame and the whole state is off screen at rest on
       almost every viewport. Getting it back means shrinking past the point of
       filling the frame, and a map with a little empty background beside it is
       far better than one with the Aleutians cut off.

       What is needed is the LARGEST k whose drawing still fits the usable
       band. need() is a max of straight lines in k, so the width and height it
       returns are convex and there is a single crossing to find. Twenty-eight
       halvings settle it to about a millionth of the range, which is far below
       a pixel, and it costs nothing a reader can feel.

       This replaces a closed form that divided the frame by the bounds and
       then corrected itself twice, once for a nav band and once for ink that
       did not shrink with the zoom. Both corrections were arithmetic standing
       in for a measurement, each was tuned against the one device that had
       failed, and the second carried a cap of 8 percent of the usable height
       that was itself tuned that way. Solving the real constraint needs
       neither, and it holds for pins the tuning never saw. */
    function ok(kk, m) {
      var n = need(kk, m);
      return n.w <= v.w && n.h <= uh;
    }

    /* THE MAP IS THE SUBJECT AND THE BADGE SIZE IS A WANT (2026-09-09).
       A mark keeps its size at every zoom, so its ink is a fixed toll on the
       frame and a bigger badge buys a smaller Alaska. Both can't be maximised
       and the order matters: solving for the badge first fits every pin into a
       219px landscape frame around a state drawn at 23 percent of its width,
       which is a map nobody can read holding pins nobody needs.
       So the map goes first. Find the largest zoom that fits with the badges at
       the smallest size still worth tapping, then give the badges back as much
       as that zoom will carry. The floor is the 24px the mobile suite calls
       hittable, and never below 1, which is the size the badge is drawn at.
       On a screen with room to spare the two solves agree and this is the same
       30px badge it has always been. */
    var mWant = mscale, mFloor = Math.max(1, Math.min(mWant, 24.5 / (28 * ctm())));

    var lo = 0.28, hi = 8;
    if (!ok(lo, mFloor)) {
      /* Even at the floor the ink does not fit, so no zoom contains it. Take
         the smallest zoom and centre: some badge will overhang, and shrinking
         further would only trade it for a map too small to read. */
      k = lo;
    } else if (ok(hi, mFloor)) {
      k = hi;
    } else {
      for (var it = 0; it < 28; it++) {
        var mid = (lo + hi) / 2;
        if (ok(mid, mFloor)) { lo = mid; } else { hi = mid; }
      }
      k = lo;
    }
    minK = Math.min(1, k);

    /* Now spend whatever the chosen zoom left over on the badges. */
    if (mWant > mFloor && ok(k, mFloor)) {
      if (ok(k, mWant)) {
        mscale = mWant;
      } else {
        var mlo = mFloor, mhi = mWant;
        for (var mi = 0; mi < 20; mi++) {
          var mm = (mlo + mhi) / 2;
          if (ok(k, mm)) { mlo = mm; } else { mhi = mm; }
        }
        mscale = mlo;
      }
    } else {
      mscale = mFloor;
    }

    /* Centre what the drawing needs inside the band a reader can see. Because
       need() already carries every badge's own reach, this lands the ink
       inside the frame rather than the anchors, and there is nothing left to
       nudge afterwards. DO NOT call clampT() here: it re-centres on the
       viewBox whenever the drawing is shorter than the band, which is exactly
       this case, and it would throw the placement away. */
    var fin = need(k, mscale);
    tx = v.x0 + (v.w - fin.w) / 2 - fin.x0;
    ty = uy0 + (uh - fin.h) / 2 - fin.y0;
    home = { k: k, tx: tx, ty: ty };
  }

  /* Wheel zooms only with a modifier, so a plain scroll past the map still
     scrolls the page. Pinch on a trackpad arrives as ctrlKey and is honoured. */
  mapsvg.addEventListener('wheel', function(e){
    if (!e.ctrlKey && !e.metaKey) return;
    e.preventDefault();
    var p = toVB(e);
    zoomAt(k * (e.deltaY < 0 ? 1.16 : 1 / 1.16), p.x, p.y);
  }, { passive: false });

  mapsvg.addEventListener('dblclick', function(e){
    var p = toVB(e);
    zoomAt(k * 1.9, p.x, p.y);
  });

  var pts = {}, n = 0, last = null, pinchD = 0, moved = 0;
  mapsvg.addEventListener('pointerdown', function(e){
    pts[e.pointerId] = { x: e.clientX, y: e.clientY };
    n++; moved = 0;
    if (n === 1) { last = { x: e.clientX, y: e.clientY }; }
    if (n === 2) { pinchD = 0; }
  });
  mapsvg.addEventListener('pointermove', function(e){
    if (!pts[e.pointerId]) return;
    pts[e.pointerId] = { x: e.clientX, y: e.clientY };
    var ids = Object.keys(pts);
    if (ids.length === 1 && last) {
      var s = px();
      var dx = (e.clientX - last.x) * s, dy = (e.clientY - last.y) * s;
      moved += Math.abs(dx) + Math.abs(dy);
      if (k > 1) {
        e.preventDefault();
        tx += dx; ty += dy; clampT(); apply();
      }
      last = { x: e.clientX, y: e.clientY };
    } else if (ids.length === 2) {
      e.preventDefault();
      var a = pts[ids[0]], b = pts[ids[1]];
      var d = Math.sqrt(Math.pow(a.x - b.x, 2) + Math.pow(a.y - b.y, 2));
      if (pinchD) {
        var r = mapsvg.getBoundingClientRect(), s2 = px();
        zoomAt(k * (d / pinchD),
               ((a.x + b.x) / 2 - r.left) * s2, ((a.y + b.y) / 2 - r.top) * s2);
      }
      pinchD = d;
    }
  });
  function endPointer(e){
    if (pts[e.pointerId]) { delete pts[e.pointerId]; n = Math.max(0, n - 1); }
    if (!n) { last = null; pinchD = 0; }
  }
  mapsvg.addEventListener('pointerup', endPointer);
  mapsvg.addEventListener('pointercancel', endPointer);
  /* A drag must not fire the pin link it happened to start on. */
  mapsvg.addEventListener('click', function(e){
    if (moved > 12) { e.preventDefault(); e.stopPropagation(); }
  }, true);

  /* Activating a label focuses its control, and the browser then scrolls that
     control into view. The layer checkboxes have to sit BEFORE the svg for the
     sibling combinator to reach them, so they live at the top of the map while
     their chips are below it, and every toggle smooth-scrolled the reader
     hundreds of pixels away from the thing they just tapped.

     So when script is running, the label click is handled here and the default
     is prevented, which flips the checkbox without ever focusing it. The native
     label still works with no script, and the checkbox is still reachable and
     operable by keyboard, which is the path that actually wants focus. */
  var chips = document.querySelectorAll('.lyrbar label[for]');
  for (var ci = 0; ci < chips.length; ci++) {
    chips[ci].addEventListener('click', function(e){
      var box = document.getElementById(this.getAttribute('for'));
      if (!box) { return; }
      e.preventDefault();
      box.checked = !box.checked;
      showNote(box.id);
    });
  }

  /* One note at a time, out of the flow, in a block tall enough for the tallest
     of them. Every note is measured at the current width rather than guessed,
     so this holds at 320px and at 1024px without a table of magic numbers. */
  var notesBox = document.querySelector('.lyrnotes');
  var notes = notesBox ? notesBox.querySelectorAll('.lyrnote') : [];
  function sizeNotes(){
    if (!notesBox || !notes.length) { return; }
    notesBox.classList.remove('stable');
    var tallest = 0;
    for (var i = 0; i < notes.length; i++) {
      var was = notes[i].style.display;
      notes[i].style.display = 'block';
      tallest = Math.max(tallest, notes[i].getBoundingClientRect().height);
      notes[i].style.display = was;
    }
    notesBox.classList.add('stable');
    notesBox.style.minHeight = Math.ceil(tallest + 10) + 'px';
  }
  function showNote(id){
    if (!notesBox) { return; }
    var want = id && id.indexOf('lyr-') === 0 ? 'n-' + id.slice(4) : null;
    var box = want ? document.getElementById(id) : null;
    for (var i = 0; i < notes.length; i++) { notes[i].classList.remove('show'); }
    if (want && box && box.checked) {
      var n = notesBox.querySelector('.' + want);
      if (n) { n.classList.add('show'); return; }
    }
    /* Whatever was turned off, fall back to a layer that is still on, so the
       block is not left blank while a layer is still drawn on the map. */
    for (i = 0; i < notes.length; i++) {
      var key = (notes[i].className.match(/n-([a-z]+)/) || [])[1];
      var cb = key ? document.getElementById('lyr-' + key) : null;
      if (cb && cb.checked) { notes[i].classList.add('show'); return; }
    }
  }
  sizeNotes();
  showNote(null);

  /* Buttons, because ctrl and scroll is not something a reader can be
     expected to guess, and on a phone there is no wheel at all. They are
     revealed only once the script is running, so a no-script page never
     shows a control that would do nothing. */
  var ctl = document.getElementById('mapzoomctl');
  if (ctl) ctl.hidden = false;
  function step(f){ zoomAt(k * f, VBW / 2, VBH / 2); }
  var zin = document.getElementById('mapin'), zout = document.getElementById('mapout');
  if (zin) zin.addEventListener('click', function(){ step(1.6); });
  if (zout) zout.addEventListener('click', function(){ step(1 / 1.6); });
  if (reset) {
    /* Home is already a placement fit() solved, centred on the ink every badge
       throws. clampT() would re-centre it on the bare drawing whenever that is
       narrower than the frame, which pushed a wide badge off a 320px phone. */
    reset.addEventListener('click', function(){
      k = home.k; tx = home.tx; ty = home.ty; apply();
    });
  }
  var rt = null;
  addEventListener('resize', function(){
    clearTimeout(rt);
    rt = setTimeout(function(){ fit(); apply(); }, 180);
  });
  fit(); apply();
  mapsvg.classList.add('zoomable');
}
})();
"""


MAP_CSS = """/* A clustered badge is a rect and its numbers are the links, so the circle rule
   above cannot reach them. CSS beats a presentation attribute, so this wins
   over the fill set on the element. */
.maphero a .pinnum{transition:fill .2s;}
.maphero a:hover .pinnum{fill:var(--snow);}
/* The dot is the truth, sitting exactly on the coordinate. The badge is placed
   for legibility and the lead line shows how far it had to go to get there. */
.pindot{opacity:.95;}
.pinlead{stroke-width:1.1;opacity:.5;stroke-dasharray:2 3;}
@media (max-width:760px){
  /* The map's own aspect is 1000 by 620, so at 390px wide it renders 242px tall
     and the state is a smear across the top of the screen with 5px pins. Give
     it real height and let preserveAspectRatio slice crop the sides instead;
     the opening view is fitted to the pins, so nothing that matters is cropped
     out, and the scale roughly triples.

     460 AND NOT 540, AND THE vh IS LEFT ALONE. The home view frames the union
     of the coastline and the padded pins, which is a wide shape, so it is width
     constrained and the drawing comes out 293px tall whatever the frame does. A
     540px frame drew the same map and put the extra 80px underneath it as
     background. Measured at 390 by 844: ink 432 by 293 at both caps, blank
     below 40px at 540 and 0 at 460, all 33 pins fully inside either way. The
     map did not get smaller, the empty part did.

     Only the ABSOLUTE cap moves, because only the absolute cap was binding on
     a tall phone. Cutting the vh from 64 to 54 as well took a landscape
     handset's frame from 219px to 185, and at 185 a 71px nav is 38 percent of
     the frame, over the 0.36 the fit is allowed to reserve. The reservation
     clamps under the real nav height and a pin goes under the nav, which is the
     exact failure the cap's own comment describes and which
     tests/mobile_docket_map.js caught on iPhone 13 landscape. 64vh of 342 is
     219 and stays 219; 64vh of 844 is 540 and the 460 cap takes it. */
  .maphero svg{height:min(64vh,460px);}
  .lyrbar{padding-top:16px;}
  .lyrnote{font-size:12.5px;}
}
/* ---------- map layers, toggled with a checkbox and no script ----------
   The grid is drawn white rather than in any pin colour, so infrastructure
   never reads as a docket item. Weight carries the voltage: a 230 kV ring is
   a different kind of fact from a 69 kV spur and should not look the same. */
.gx{fill:none;stroke:#dcebff;stroke-linecap:round;stroke-linejoin:round;}
.gx-t1{stroke-width:1.1;opacity:.40;}
.gx-t2{stroke-width:1.9;opacity:.56;}
.gx-t3{stroke-width:3;opacity:.78;}
/* TAPS is oil, not power, so it is dashed rather than another solid thread that
   would read as more grid. Copper, NOT the amber the closed pins use: the first
   pass made this #f2a43a and the pipeline read as a line of settled decisions. */
.tp{fill:none;stroke:#b5794a;stroke-width:2.2;opacity:.75;stroke-dasharray:7 5;
stroke-linecap:round;}
/* Generation. Area is megawatts, so a plant twice the size gets twice the ink,
   where doubling the radius would quadruple it and flatter the big plants.
   One colour, not one per fuel: this map already asks a reader to hold three
   pin colours and a grid, and fuel type is in the tooltip where it belongs. */
.gen{fill:#a78bd0;fill-opacity:.26;stroke:#c9b4ee;stroke-width:1;stroke-opacity:.6;}
.lyr{transition:opacity .4s ease;}
/* FIXED, not absolute. The checkbox has to sit before the svg for the sibling
   combinator to reach it, which put it at the TOP of the map. Tapping a chip
   below the map focuses it, and the browser scrolls a focused control into
   view, so every toggle threw the reader 363px back up the page. A fixed
   element is always within the viewport, so there is nothing to scroll to. */
.lyrbox{position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;margin:0;
clip-path:inset(50%);pointer-events:none;}
.lyr-grid,.lyr-gen,.lyr-taps{opacity:0;pointer-events:none;}
#lyr-grid:checked ~ svg .lyr-grid,
#lyr-gen:checked ~ svg .lyr-gen,
#lyr-taps:checked ~ svg .lyr-taps{opacity:1;}
#lyr-gen:checked ~ svg .lyr-gen{pointer-events:auto;}
.lyrbar{padding:14px 2px 0;}
.lyrchips{display:flex;gap:10px;flex-wrap:wrap;}
.lyrbar label{display:inline-flex;align-items:center;gap:9px;cursor:pointer;flex:none;
font-family:JBMono,monospace;font-size:11px;letter-spacing:.14em;color:var(--mute);
border:1px solid var(--line);border-radius:999px;padding:0 16px 0 12px;
min-height:44px;-webkit-tap-highlight-color:transparent;
transition:color .2s,border-color .2s,background .2s;}
.lyrbar label:hover{color:var(--snow);border-color:#2c5876;}
.lyrbar label .sw{width:9px;height:9px;border-radius:50%;border:1.5px solid currentColor;
flex:none;transition:background .2s,box-shadow .2s;}
#lyr-grid:checked ~ .lyrbar label[for="lyr-grid"],
#lyr-gen:checked ~ .lyrbar label[for="lyr-gen"],
#lyr-taps:checked ~ .lyrbar label[for="lyr-taps"]{color:var(--snow);border-color:#3a6f96;
background:rgba(90,200,240,.07);}
#lyr-grid:checked ~ .lyrbar label[for="lyr-grid"] .sw{background:#dcebff;
box-shadow:0 0 9px rgba(220,235,255,.8);}
#lyr-gen:checked ~ .lyrbar label[for="lyr-gen"] .sw{background:#c9b4ee;
box-shadow:0 0 9px rgba(201,180,238,.8);}
#lyr-taps:checked ~ .lyrbar label[for="lyr-taps"] .sw{background:#c98a5c;
box-shadow:0 0 9px rgba(201,138,92,.8);}
.lyrbox:focus-visible ~ .lyrbar label{outline:2px solid var(--gold);outline-offset:3px;}
/* Each note appears only while its own layer is on, so the bar stays one line
   of chips until a reader actually asks what they are looking at. */
/* The notes must not change the page's height, or every toggle reflows the
   document and the browser scrolls to compensate, dragging the chip out from
   under the reader's thumb. On an iPad in landscape that was a 1099px jump.
   With script running the notes come OUT of the flow, one shows at a time, and
   the block reserves the height of the tallest so nothing ever moves. With no
   script they simply stack, which reflows but at least reads correctly. */
.lyrnotes{padding-top:2px;}
.lyrnotes.stable{position:relative;}
.lyrnotes.stable .lyrnote{position:absolute;left:0;right:0;top:0;display:none;}
.lyrnotes.stable .lyrnote.show{display:block;}
.lyrnote{display:none;font-size:12px;line-height:1.6;color:var(--mute);max-width:70ch;
padding-top:10px;}
/* The no-script path, and ONLY the no-script path. These carry an id, so they
   outrank .lyrnotes.stable .lyrnote on specificity and source order cannot take
   it back. Unscoped, every checked layer forced display:block while the stable
   rule still pinned each note to top:0, so turning on all three layers printed
   three notes through each other into an unreadable smear. :not(.stable) hands
   the notes to the script the moment the script claims them. */
#lyr-grid:checked ~ .lyrbar .lyrnotes:not(.stable) .n-grid,
#lyr-gen:checked ~ .lyrbar .lyrnotes:not(.stable) .n-gen,
#lyr-taps:checked ~ .lyrbar .lyrnotes:not(.stable) .n-taps{display:block;}
@media (prefers-reduced-motion:reduce){.lyr{transition:none;}}
/* ---------- pan and zoom ----------
   Strokes must not thicken with the zoom, or the grid turns into ribbons the
   moment anyone looks closely. pan-y keeps the page scrollable on a phone:
   the map takes horizontal drags and pinches, the page keeps vertical ones. */
.maphero svg .gx,.maphero svg .tp,#mzoom>path{vector-effect:non-scaling-stroke;}
.maphero svg.zoomable{touch-action:pan-y;}
.maphero svg.zoomable .mk{cursor:pointer;}
.mapzoomctl{display:inline-flex;gap:8px;}
.mapzoomctl[hidden]{display:none;}
.mapzoomctl button{font-family:JBMono,monospace;font-size:11px;letter-spacing:.14em;
color:var(--mute);background:transparent;border:1px solid var(--line);border-radius:999px;
min-height:44px;min-width:44px;padding:0 14px;cursor:pointer;
transition:color .2s,border-color .2s,background .2s;}
.mapzoomctl button:hover{color:var(--snow);border-color:#2c5876;}
#mapin,#mapout{font-size:17px;line-height:1;padding:0;}
/* FIT ALASKA holds its space at all times and only becomes visible when the
   map has actually moved. Using the hidden attribute made it appear from
   nothing, which rewrapped the chip row by 54px and shoved the zoom button out
   from under the reader's thumb mid-tap. */
.mapreset{color:var(--gold);background:rgba(255,199,44,.08);
border-color:rgba(255,199,44,.4);visibility:hidden;}
.mapreset:hover{background:rgba(255,199,44,.16);border-color:var(--gold);}
.mapreset.on{visibility:visible;}
/* ---------- status filter ----------
   Three checkboxes, all on. A pin shows if ANY of its statuses is still on,
   which falls out of these rules being independent rather than exclusive. */
.pinmk{opacity:.13;transition:opacity .3s;}
#f-open:checked ~ svg .pinmk.a-open,
#f-indirect:checked ~ svg .pinmk.a-indirect,
#f-closed:checked ~ svg .pinmk.a-closed{opacity:1;}
.lyrbar label[for^="f-"]{border-style:dashed;}
#f-open:checked ~ .lyrbar label[for="f-open"] .sw{background:var(--green);
box-shadow:0 0 9px rgba(60,230,180,.7);}
#f-indirect:checked ~ .lyrbar label[for="f-indirect"] .sw{background:#8da2be;
box-shadow:0 0 9px rgba(141,162,190,.7);}
#f-closed:checked ~ .lyrbar label[for="f-closed"] .sw{background:var(--amber);
box-shadow:0 0 9px rgba(242,164,58,.7);}
#f-open:checked ~ .lyrbar label[for="f-open"],
#f-indirect:checked ~ .lyrbar label[for="f-indirect"],
#f-closed:checked ~ .lyrbar label[for="f-closed"]{color:var(--snow);border-color:#3a6f96;
border-style:solid;background:rgba(90,200,240,.07);}
@media (prefers-reduced-motion:reduce){.pinmk{transition:none;}}"""


JS = """
/* ---------- readership ----------
   In its OWN IIFE, and first, on purpose. Sitting at the end of the main one
   meant any earlier failure in the map, gallery or lightbox code would starve
   it, and readership would silently stop being counted while the page still
   looked fine. A counter must not depend on the rest of the page succeeding,
   and nothing below depends on the counter either.

   Counts that a page was read and deliberately learns nothing about who read
   it. No cookie is set or read, no localStorage, no visitor id, nothing that
   could identify or re-identify anyone. The only things sent are the path, the
   referrer's HOST (a full referrer URL never leaves the browser, it can carry
   private context) and an explicit campaign tag when the link had one.

   Honours Do Not Track and Global Privacy Control by sending nothing at all.
   Silent on failure, because a counter must never be visible on the page or
   delay it. Full disclosure lives at /privacy/. */
(function(){
  'use strict';
  try {
    var nav = navigator || {};
    if (nav.doNotTrack === '1' || nav.globalPrivacyControl === true ||
        window.doNotTrack === '1' || nav.msDoNotTrack === '1') return;
    if (/^(localhost|127\\.|0\\.0\\.0\\.0|\\[?::1)/.test(location.hostname) ||
        location.protocol === 'file:') return;
    var q = new URLSearchParams(location.search);
    var host = null;
    if (document.referrer) {
      try { host = new URL(document.referrer).hostname; } catch (e) { host = null; }
    }
    var payload = JSON.stringify({
      p: location.pathname,
      r: host ? ('https://' + host + '/') : null,
      c: q.get('c') || q.get('utm_campaign') || null
    });
    var TRACK = 'https://gsuvfpnyzebycqhsekus.supabase.co/functions/v1/track';
    /* text/plain, NOT application/json, and that is the whole reason this
       works. A JSON content type is not CORS safelisted, so it makes the
       browser send a preflight first, and sendBeacon cannot carry the headers
       that preflight then negotiates (it has no headers API at all beyond the
       Blob type). The observed result was nine OPTIONS preflights from real
       visits with not one POST behind them: every reader was counted as zero.

       text/plain is safelisted, so this is a simple request with no preflight
       and nothing to negotiate. The collector parses the body as JSON
       regardless of what the content type claims, so nothing is lost. */
    var body = new Blob([payload], {type: 'text/plain;charset=UTF-8'});
    if (!(nav.sendBeacon && nav.sendBeacon(TRACK, body))) {
      /* sendBeacon returns false when it refuses to queue, so fall through
         rather than assume it took it. */
      fetch(TRACK, {method: 'POST', headers: {'content-type': 'text/plain;charset=UTF-8'},
                    body: payload, keepalive: true, mode: 'cors'}).catch(function(){});
    }
  } catch (e) { /* a counter never breaks a page */ }
})();

(function(){
  'use strict';
  var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* live countdowns: chips with data-date tick down to the start of that day.
     The dates are Alaska calendar dates (a public-comment deadline is an
     Alaska/agency date), so the day boundary must flip at Alaska midnight, not
     the viewer's. Parsing 'YYYY-MM-DDT00:00:00' used the viewer's local zone, so
     a reader in Sydney saw "window passed" ~19h before the window actually
     closed in Alaska. Compute both sides in Alaska wall-clock instead. */
  function pad(n){ return (n < 10 ? '0' : '') + n; }
  var akFmt;
  try { akFmt = new Intl.DateTimeFormat('en-US', {timeZone: 'America/Anchorage',
    year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',
    second:'2-digit',hour12:false}); } catch(e) { akFmt = null; }
  /* "now" as an Alaska wall-clock instant, expressed via Date.UTC so both the
     target midnight and now use the same fiction and subtract cleanly. Falls
     back to plain local time where Intl lacks the zone (very old engines). */
  function akNow(){
    if (!akFmt) return Date.now();
    var g = {}; akFmt.formatToParts(new Date()).forEach(function(p){ g[p.type] = p.value; });
    var hh = g.hour === '24' ? 0 : +g.hour;
    return Date.UTC(+g.year, +g.month - 1, +g.day, hh, +g.minute, +g.second);
  }
  function tickChips(){
    var now = akNow();
    var mid = Date.UTC(new Date(now).getUTCFullYear(), new Date(now).getUTCMonth(), new Date(now).getUTCDate());
    document.querySelectorAll('[data-date]').forEach(function(el){
      var p = el.getAttribute('data-date').split('-');
      var target = Date.UTC(+p[0], +p[1] - 1, +p[2]);  /* Alaska midnight of that day */
      var days = Math.round((target - mid) / 86400000);
      var t;
      if (days < 0) { t = 'window passed'; el.classList.remove('days'); el.style.color = '#8da2be'; }
      else if (days === 0) { t = 'TODAY'; }
      else if (days > 14 || reduced) { t = 'in ' + days + (days === 1 ? ' day' : ' days'); }
      else {
        var ms = target - now, hh = Math.floor(ms / 3600000) % 24,
            mm = Math.floor(ms / 60000) % 60, ss = Math.floor(ms / 1000) % 60,
            dd = Math.floor(ms / 86400000);
        t = 'in ' + dd + 'd ' + pad(hh) + 'h ' + pad(mm) + 'm ' + pad(ss) + 's';
      }
      if (el.textContent !== t) el.textContent = t;
    });
  }
  tickChips();
  /* WCAG 2.2.2: a per-second ticker is auto-updating info with no pause control,
     so under prefers-reduced-motion show day granularity and refresh once a
     minute instead of every second. */
  setInterval(tickChips, reduced ? 60000 : 1000);

  /* sticky nav turns to glass once the page moves */
  var nav = document.querySelector('.topnav');
  if (nav) {
    var onScroll = function(){ nav.classList.toggle('scrolled', scrollY > 30); };
    addEventListener('scroll', onScroll, {passive: true}); onScroll();

    /* Phones get one calm 64px bar and a real, labelled menu. The old seven
       links wrapped into a 146px sticky wall on every page. Keep the direct
       desktop navigation, and keep the uncollapsed links as the no-JS
       fallback: only html.js opts into this disclosure control. */
    var navToggle = nav.querySelector('.navtoggle');
    var navLinks = nav.querySelector('.navlinks');
    var setMenu = function(open, returnFocus){
      if (!navToggle || !navLinks) return;
      nav.classList.toggle('menuopen', open);
      navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      navToggle.setAttribute('aria-label', open ? 'Close site menu' : 'Open site menu');
      if (!open && returnFocus) navToggle.focus();
    };
    if (navToggle && navLinks) {
      navToggle.addEventListener('click', function(){
        setMenu(navToggle.getAttribute('aria-expanded') !== 'true');
      });
      navLinks.addEventListener('click', function(e){
        if (e.target.closest('a')) setMenu(false);
      });
      document.addEventListener('pointerdown', function(e){
        if (nav.classList.contains('menuopen') && !nav.contains(e.target)) setMenu(false);
      });
      document.addEventListener('keydown', function(e){
        if (e.key === 'Escape' && nav.classList.contains('menuopen')) setMenu(false, true);
      });
      addEventListener('resize', function(){
        if (innerWidth > 720 && nav.classList.contains('menuopen')) setMenu(false);
      }, {passive:true});
    }
  }

  /* Long public collections filter in place. Search text is derived from the
     rendered card or source row, so the visible record and the searchable
     record cannot drift apart. Nothing leaves the browser. */
  document.querySelectorAll('[data-filter-root]').forEach(function(root){
    var input = root.querySelector('[data-filter-input]');
    var clear = root.querySelector('[data-filter-clear]');
    var status = root.querySelector('[data-filter-status]');
    var empty = root.querySelector('[data-filter-empty]');
    var items = Array.prototype.slice.call(root.querySelectorAll('[data-filter-item]'));
    if (!input || !status || !items.length) return;
    var singular = root.getAttribute('data-filter-singular') || 'ITEM';
    var plural = root.getAttribute('data-filter-plural') || singular + 'S';
    var clean = function(value){
      var s = String(value || '').toLowerCase();
      if (s.normalize) s = s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '');
      return s.replace(/[^a-z0-9]+/g, ' ').trim();
    };
    items.forEach(function(item){ item.__filterText = clean(item.textContent); });
    var applyFilter = function(){
      var query = clean(input.value);
      var terms = query ? query.split(/\\s+/) : [];
      var shown = 0;
      items.forEach(function(item){
        var match = !terms.length || terms.every(function(term){
          return item.__filterText.indexOf(term) !== -1;
        });
        item.hidden = !match;
        if (match) shown++;
      });
      var unit = items.length === 1 ? singular : plural;
      status.textContent = terms.length ? shown + ' OF ' + items.length + ' ' + unit
                                        : items.length + ' ' + unit;
      if (clear) clear.hidden = !terms.length;
      if (empty) empty.hidden = shown !== 0;
      root.classList.toggle('filtering', !!terms.length);
    };
    input.addEventListener('input', applyFilter);
    input.addEventListener('keydown', function(e){
      if (e.key !== 'Escape') return;
      if (input.value) { input.value = ''; applyFilter(); }
      else input.blur();
    });
    if (clear) clear.addEventListener('click', function(){
      input.value = ''; applyFilter(); input.focus();
    });
    applyFilter();
  });

  /* reveals */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, {rootMargin: '0px 0px -8% 0px'});
    document.querySelectorAll('[data-reveal]').forEach(function(el){ io.observe(el); });
  } else {
    document.querySelectorAll('[data-reveal]').forEach(function(el){ el.classList.add('in'); });
  }
  /* The reveal machinery is now wired, so cancel the inline failsafe. If this
     script had failed to load or thrown before here, the timeout would fire and
     reveal-fallback would show all [data-reveal] content, so a broken deploy
     shows the whole page rather than only the hero over a blank body. */
  clearTimeout(window.__revealFallback);

  /* stat numbers count up when they enter the viewport */
  function countUp(el){
    var to = parseInt(el.getAttribute('data-count'), 10) || 0;
    el.dataset.counted = '1';
    if (reduced || to === 0) { el.textContent = pad(to); return; }
    var t0 = null;
    function step(ts){
      if (!t0) t0 = ts;
      var p = Math.min(1, (ts - t0) / 900), e = 1 - Math.pow(1 - p, 3);
      el.textContent = pad(Math.round(to * e));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function(es){
      es.forEach(function(e){ if (e.isIntersecting) { countUp(e.target); cio.unobserve(e.target); } });
    }, {threshold: 0.6});
    document.querySelectorAll('[data-count]').forEach(function(el){ cio.observe(el); });
  } else {
    document.querySelectorAll('[data-count]').forEach(countUp);
  }

  /* a link to one checked fact opens the folded record it sits in */
  function openProof(){
    var id = location.hash.slice(1), t = id && document.getElementById(id);
    var d = t && t.closest && t.closest('details');
    if (d && !d.open) { d.open = true; t.scrollIntoView(); }
  }
  openProof();
  window.addEventListener('hashchange', openProof);

  /* deck gallery: counter, arrows, keyboard, lightbox */
  var gal = document.querySelector('.gallery');
  if (gal) {
    var imgs = Array.prototype.slice.call(gal.querySelectorAll('img'));
    var count = document.querySelector('.galbar .count');
    var cur = 0;
    function setCur(i){
      cur = Math.max(0, Math.min(imgs.length - 1, i));
      if (count) count.textContent = pad(cur + 1) + ' / ' + pad(imgs.length);
    }
    setCur(0);
    if ('IntersectionObserver' in window) {
      var gio = new IntersectionObserver(function(es){
        es.forEach(function(e){ if (e.isIntersecting) setCur(imgs.indexOf(e.target)); });
      }, {root: gal, threshold: 0.6});
      imgs.forEach(function(im){ gio.observe(im); });
    }
    function go(i){
      var im = imgs[Math.max(0, Math.min(imgs.length - 1, i))];
      if (im) im.scrollIntoView({behavior: reduced ? 'auto' : 'smooth', block: 'nearest', inline: 'center'});
    }
    var prev = document.querySelector('.galbar .prev'), next = document.querySelector('.galbar .next');
    if (prev) prev.addEventListener('click', function(){ go(cur - 1); });
    if (next) next.addEventListener('click', function(){ go(cur + 1); });

    var lb = document.querySelector('.lightbox');
    if (lb && lb.showModal) {
      var lbimg = lb.querySelector('img'), lbcount = lb.querySelector('.count'), li = 0;
      function show(i){
        li = (i + imgs.length) % imgs.length;
        lbimg.src = imgs[li].getAttribute('data-full') || imgs[li].src;
        lbimg.alt = imgs[li].alt;
        if (lbcount) lbcount.textContent = pad(li + 1) + ' / ' + pad(imgs.length);
      }
      imgs.forEach(function(im, i){
        im.addEventListener('click', function(){ show(i); lb.showModal(); });
      });
      lb.querySelector('.lbclose').addEventListener('click', function(){ lb.close(); });
      lb.querySelector('.lbprev').addEventListener('click', function(){ show(li - 1); });
      lb.querySelector('.lbnext').addEventListener('click', function(){ show(li + 1); });
      lb.addEventListener('click', function(e){ if (e.target === lb) lb.close(); });
      addEventListener('keydown', function(e){
        if (!lb.open) return;
        if (e.key === 'ArrowLeft') show(li - 1);
        if (e.key === 'ArrowRight') show(li + 1);
      });
    }
  }


})();
"""


# TITLES FIT THE RESULT (SEO audit, December 6th, 2026). Google shows about 60
# characters of a title and cuts the rest, and 163 of 336 indexable pages ran
# past it, 100 of them articles whose search words were whole and only the
# " - Alaska AI" brand tail was over. Every page leads with its search words,
# so a title over the line gives up its brand tail first (a long one shortens
# to " - Alaska AI", then goes), and never a word of the subject. The site name
# still reaches the result through og:site_name and the WebSite schema.
TITLE_MAX = 60
BRAND_TAILS = (" - Alaska AI Docket", " - Alaska AI Bills",
               " - Alaska Agencies and AI", " - Alaska AI video", " - Alaska AI")


def fit_title(title):
    if len(title) <= TITLE_MAX:
        return title
    for tail in BRAND_TAILS:
        if title.endswith(tail):
            core = title[:-len(tail)]
            if tail != " - Alaska AI" and len(core) + len(" - Alaska AI") <= TITLE_MAX:
                return core + " - Alaska AI"
            return core
    return title


def page(title, desc, body, prefix, active, today, site_url, path, og_image="og.png",
         og_size=(1200, 630), ld=None, crumbs=None, noindex=False,
         extra_css="", extra_js="", extra_head="", og_type="website", og_title=None):
    # Per-page CSS and JS. The docket map's styling and its pan and zoom are
    # about 4 KB gzipped, and before this existed they rode the shared bundle
    # onto all 25 pages, which made a page with no map on it 15 percent heavier
    # for nothing. Most readers are on a phone, so that is not a rounding error.
    # The shared bundle is linked, not inlined. It is ~40 KB (27 KB of rules
    # plus a 13 KB grain data URI) and it used to be stamped into all 26 pages,
    # which meant a crawler reading a deck page got 82 KB of HTML carrying
    # 4 KB of story. Linking it makes the bundle cacheable across the whole
    # site and drops the per-page weight by about 46 KB.
    #
    # Relative url() in CSS resolves against the stylesheet, not the document,
    # and site.css sits at the root beside fonts/, so FONTPREFIX is empty there.
    canonical = f"{site_url}/{path}"
    og_title = og_title or title
    title = fit_title(title)
    og_url = og_image if og_image.startswith("http") else f"{site_url}/{og_image}"
    blocks = []
    if ld:
        blocks.append(ld)
    if crumbs:
        blocks.append(breadcrumb_ld(site_url, crumbs))
    ld_html = "".join(
        f'<script type="application/ld+json">{ld_json(b)}</script>'
        for b in blocks)
    # SEARCH PREVIEWS (owner, December 6th, 2026, "be on the first page of
    # Google"). Without max-image-preview:large Google may show only a thumbnail,
    # and Discover and Top Stories favour pages that allow the large image.
    robots_html = ('<meta name="robots" content="noindex,follow">\n' if noindex else
                   '<meta name="robots" content="max-image-preview:large,max-snippet:-1,max-video-preview:-1">\n')
    preload = "".join(
        f'<link rel="preload" href="{prefix}fonts/{f}" as="font" type="font/woff2" crossorigin>'
        for f in ("fraunces.woff2", "manrope.woff2", "jbmono-md.woff2"))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="eafc7f7dca098d70c355cbbd4cd98073">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots_html}<meta name="theme-color" content="#02060f">
<meta property="og:site_name" content="Alaska AI">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{esc(og_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="{og_size[0]}">
<meta property="og:image:height" content="{og_size[1]}">
<meta property="og:image:alt" content="{esc(og_title)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canonical}">
<link rel="alternate" type="application/rss+xml" title="Alaska AI, articles" href="{site_url}/feed.xml">
<link rel="alternate" type="application/atom+xml" title="Alaska AI, articles" href="{site_url}/atom.xml">
<link rel="alternate" type="application/feed+json" title="Alaska AI, articles" href="{site_url}/feed.json">
<link rel="alternate" type="application/rss+xml" title="Alaska AI, docket changes" href="{site_url}/docket/feed.xml">
{extra_head}<link rel="icon" href="{ak_favicon()}">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{preload}
{ld_html}
<link rel="stylesheet" href="{prefix}site.css">
{('<style>' + extra_css + '</style>') if extra_css else ''}
<script>document.documentElement.classList.add('js');window.__revealFallback=setTimeout(function(){{document.documentElement.classList.add('reveal-fallback')}},3000)</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="sky"><div class="stars"></div><div class="curtain"></div><div class="curtain c2"></div>{flag_sky() if active in ('home', 'services') else ''}
<div class="veil v1"></div><div class="veil v2"></div><div class="veil v3"></div>
<div class="meteor"></div></div>
<div class="wrap">
{nav(prefix, active)}
<main id="main">
{body}
</main>
{footer(prefix, today)}
</div>
<script src="{prefix}site.js" defer></script>
{('<script>' + extra_js + '</script>') if extra_js else ''}
</body>
</html>"""


# ---------- data loading ----------

def load_docket(today):
    ledger = json.loads((REPO / "ledger/docket.json").read_text())
    items = ledger["items"]
    db.validate(items)
    live = [it for it in items if it["status"] in ("open-for-comment", "pending-decision", "watching")]
    done = [it for it in items if it["status"] in ("decided", "closed")]
    # Order by the date each item actually DISPLAYS, not by when it next moves.
    #
    # Those are different values, and sorting by one while showing the other is
    # how a sort key becomes a rendered fact: dated[0] supplies the home page's
    # headline TITLE while the date beside it came from whichever item resolved
    # soonest, and dated[:6] decides which cards exist at all. Sorted by
    # next_event, the AIDEA item leads on its AUG 13 vote and then prints AUG 19,
    # so a second item closing AUG 15 would put its date next to AIDEA's title.
    # That is the same defect as the AUG 13 button, arriving through ordering
    # instead of through selection.
    #
    # The set is identical either way, since headline is deadline-or-next-event
    # and a future deadline is always a future event. Only the order changes.
    dated = sorted((it for it in live if db.resolve(it, today)["headline"]),
                   key=lambda it: db.resolve(it, today)["headline"]["date"])
    live_sorted = dated + [it for it in live if not db.resolve(it, today)["headline"]]
    return items, live, done, dated, live_sorted


# claims.json is the run's verified record: every number and quote the
# fact-checker re-fetched, with the URL it was proved against. It is the most
# expensive thing a run produces, and it arrives in a different shape almost
# every day, because the fact-checker is an agent and nothing pinned its
# schema. Across 18 runs the container has been "claims", "verified_claims" and
# "docket_claims", and the same field has been called claim/text/statement,
# source_url/url/evidence_url, source_outlet/outlet/publisher.
#
# Reading tolerantly is what makes the whole archive legible rather than only
# the four runs that happened to use the newest shape. Phase F pins the schema
# going forward; this keeps the back catalogue working regardless.
CLAIM_CONTAINERS = ("claims", "verified_claims", "docket_claims", "claims_verified")
CLAIM_FIELDS = {
    "id":       ("id", "claim_id"),
    "claim":    ("claim", "text", "statement"),
    "value":    ("value", "value_detail", "number_or_date", "figure"),
    "url":      ("source_url", "url", "evidence_url", "link"),
    "outlet":   ("source_outlet", "outlet", "publisher", "source"),
    "date":     ("date_of_source", "source_date", "published", "pub_date", "date"),
    "verbatim": ("verbatim", "verbatim_quote", "verbatim_support"),
}
# A source is primary when the run says so outright, or when the credibility
# or tier field it used instead means the same thing.
PRIMARY_WORDS = ("primary", "official", "filing", "government", "tier1", "tier 1")


# When a claim field holds a nested object rather than a string, which key
# inside it answers the question being asked. This is per logical field on
# purpose: a single shared order meant asking for the outlet returned the
# nested url, and a source archive that prints a URL where the outlet goes
# looks exactly like the thing this publication says it is not.
NESTED_KEYS = {
    "url":      ("url", "source_url", "link", "href"),
    "outlet":   ("outlet", "source_outlet", "publisher", "name", "source"),
    "date":     ("pub_date", "date", "published", "source_date", "date_of_source"),
    "claim":    ("claim", "text", "statement"),
    "value":    ("value", "figure", "number"),
    "verbatim": ("verbatim", "quote", "verbatim_quote", "text"),
    "id":       ("id", "claim_id"),
}


def _first(d, keys, field=None):
    """First non-empty value among `keys`, descending one level into the
    nested evidence objects some runs used instead of flat fields.

    `field` names what is being asked for, so the descent looks for the right
    thing. Without it a nested object is not descended into at all, which is
    safer than guessing."""
    for k in keys:
        v = d.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
        if isinstance(v, (int, float)):
            return str(v)
        # One run recorded evidence as [{"url":..., "outlet":..., "pub_date":...}]
        # rather than as flat source_url/source_outlet fields.
        if isinstance(v, list) and v and isinstance(v[0], dict):
            v = v[0]
        if isinstance(v, dict) and field:
            for kk in NESTED_KEYS.get(field, ()):
                if isinstance(v.get(kk), str) and v[kk].strip():
                    return v[kk].strip()
    return ""


def _evidence_bits(c):
    """url/outlet/date pulled from a nested evidence object, when the run put
    them there instead of on the claim itself."""
    for k in ("evidence", "sources", "source"):
        v = c.get(k)
        if isinstance(v, list) and v and isinstance(v[0], dict):
            v = v[0]
        if isinstance(v, dict):
            return (_first(v, ("url", "source_url", "link"), "url"),
                    _first(v, ("outlet", "source_outlet", "publisher"), "outlet"),
                    _first(v, ("pub_date", "date", "published", "source_date"), "date"))
    return "", "", ""


def _looks_like_claims(rows):
    """A list of dicts is a claim list when most entries carry a statement and
    a source. Lets a run name its container anything (two runs used the story
    codenames "beluga" and "caribou_fallback") without the archive going dark."""
    if not isinstance(rows, list) or not rows or not isinstance(rows[0], dict):
        return False
    hits = sum(1 for c in rows if isinstance(c, dict)
               and _first(c, CLAIM_FIELDS["claim"], "claim")
               and (_first(c, CLAIM_FIELDS["url"], "url") or _evidence_bits(c)[0]))
    # Floor of 1, not 2. A floor of 2 meant a one-claim list was never
    # recognised as claims at all, so a thin run would have published an empty
    # verification record rather than its single sourced claim. Real runs carry
    # 15 to 85, so this never bit in production, but the rule was wrong.
    return hits >= max(1, len(rows) // 2)


# Container names whose contents must NEVER be published, even when they are
# claim-shaped. A fact-checker's dropped/killed lists were already skipped; the
# unverified family was not, so a run that named its container 'story_claims'
# (the exact schema drift the tolerant reader exists to absorb) let the
# last-resort scan reach an 'unverified_but_reported' list and publish it under
# the "each re-fetched from its source" heading. That list's own record said
# "the deck MUST NOT attribute a policy motive to these donors".
_EXCLUDED_CONTAINER_WORDS = (
    "drop", "kill", "reject", "unresolved", "unverified", "unconfirmed",
    "not_verified", "notverified", "must_not", "mustnot", "discard",
    "excluded", "exclude", "quarantine", "hold", "review_needed")


def _excluded_container(key):
    k = str(key).lower()
    return any(w in k for w in _EXCLUDED_CONTAINER_WORDS)


def _claim_rows(doc):
    """Every claim-shaped list in the document, whatever it was named and
    however deeply the run nested it.

    Order matters here because a document can hold more than one claim-shaped
    list. On 2026-07-21 the run carried two, 'beluga' (16, the story that
    shipped) and 'caribou_fallback' (6), and selected by dict-iteration order,
    which is not a decision. Reordering the same file, or the fact-checker
    naming its containers differently, could publish the wrong story's
    verification record under a deck it does not belong to. So an explicit
    pointer wins over every heuristic, and the unverified family is skipped."""
    # 1. The run's own statement of which story shipped, if it names a
    #    container that resolves to claims. A pointer that names nothing
    #    (a human-readable "story" sentence, a story_id with no matching
    #    container) resolves to None and falls through untouched.
    for ptr_key in ("selected_story", "selected", "story_id", "chosen"):
        ptr = doc.get(ptr_key)
        if not isinstance(ptr, str):
            continue
        target = doc.get(ptr)
        if _looks_like_claims(target):
            return target
        if isinstance(target, dict) and _looks_like_claims(target.get("claims")):
            return target["claims"]
    # 2. A canonical claims container.
    for key in CLAIM_CONTAINERS:
        if _looks_like_claims(doc.get(key)):
            return doc[key]
    # 3. Claims kept inside the story object they belong to.
    for key in ("stories", "selected_story", "story"):
        v = doc.get(key)
        v = v if isinstance(v, list) else ([v] if isinstance(v, dict) else [])
        rows = [c for s in v if isinstance(s, dict)
                for c in (s.get("claims") or []) if isinstance(c, dict)]
        if _looks_like_claims(rows):
            return rows
    # 4. Last resort: any top-level list that reads like claims, never one the
    #    run marked as dropped, killed, rejected, or unverified.
    for key, v in doc.items():
        if _excluded_container(key):
            continue
        if _looks_like_claims(v):
            return v
    return []


def _iso_date_or_blank(s):
    """A source date if the field holds one, else empty.

    The field used to be blindly sliced to [:10], which turned the string
    'current EPA listing' into the chip 'current EP' and published it as a
    schema.org datePublished, and 'n/a' / 'background' / 'n.d.' the same way.
    That is fabrication, not degradation: a date the run did not record is
    dropped, not manufactured from a prefix. Accepts a full or reduced-
    precision ISO date (YYYY, YYYY-MM, YYYY-MM-DD), optionally followed by a
    time, which is where the useful part of the old [:10] slice lived."""
    s = (s or "").strip()
    m = re.match(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?(?:[T ].*)?$", s)
    if not m:
        return ""
    y, mo, day = m.group(1), m.group(2), m.group(3)
    try:
        if day:
            return ddate(int(y), int(mo), int(day)).isoformat()
        if mo:
            if not 1 <= int(mo) <= 12:
                return ""
            return f"{y}-{mo}"
        return y
    except ValueError:
        return ""


def _outlet_from_url(url):
    """A readable outlet name derived from a URL host, for claims whose run
    record carried a source URL but no outlet field.

    Two runs recorded the outlet only as source_title, which is an article
    headline ('Digital twin of Alaska permafrost ... (Phys.org)'), not an
    outlet, so 99 claims published as the literal word 'source' and
    'Uncredited source' became the largest row on the source archive. The host
    is the honest outlet when the field is absent and the URL is right there;
    'Uncredited source' stays only for claims that genuinely have neither."""
    try:
        from urllib.parse import urlparse
        host = (urlparse(url).hostname or "").lower()
    except Exception:
        return ""
    if not host:
        return ""
    host = host[4:] if host.startswith("www.") else host
    return host


def normalize_claims(doc):
    """Every shape of claims.json the runs have produced, as one dict keyed by
    claim id. Unknown shapes yield nothing rather than a broken page."""
    rows = _claim_rows(doc)
    if not rows:
        return {}

    out = {}
    for i, c in enumerate(rows, 1):
        if not isinstance(c, dict):
            continue
        text = _first(c, CLAIM_FIELDS["claim"], "claim")
        if not text:
            continue
        ev_url, ev_outlet, ev_date = _evidence_bits(c)
        url = _first(c, CLAIM_FIELDS["url"], "url") or ev_url
        # Must be a real fetchable URL. One run recorded source_url as the
        # literal "DERIVED" for a ratio computed from two other verified
        # claims. That is honest bookkeeping and a broken link on the page, and
        # a section headed "each re-fetched from its source" should not carry a
        # claim that was never fetched. Derived claims stay out of the record.
        if not url.lower().startswith(("http://", "https://")):
            continue
        cid = _first(c, CLAIM_FIELDS["id"], "id") or f"C{i:02d}"
        primary = c.get("source_is_primary")
        if primary is None:
            primary = c.get("primary")
        if primary is None:
            blob = " ".join(str(c.get(k, "")) for k in
                            ("credibility", "tier", "source_type", "status")).lower()
            primary = any(w in blob for w in PRIMARY_WORDS)
        out[cid] = {
            "id": cid,
            "claim": text,
            "value": _first(c, CLAIM_FIELDS["value"], "value"),
            "source_url": url,
            "source_outlet": (_first(c, CLAIM_FIELDS["outlet"], "outlet")
                              or ev_outlet or _outlet_from_url(url)),
            "source_is_primary": bool(primary),
            "date_of_source": _iso_date_or_blank(
                _first(c, CLAIM_FIELDS["date"], "date") or ev_date),
            "verbatim": _first(c, CLAIM_FIELDS["verbatim"], "verbatim"),
        }
    return out


def _story_line(text):
    """claims.json's story line, cleaned for a search snippet. Drops the
    newsroom's own bookkeeping ("UPDATE of No.110", "(UPDATE of No.115 and
    No.86)") which means nothing to a reader, and runs the rest through
    house()."""
    t = " ".join(str(text or "").split())
    if not t:
        return ""
    t = re.sub(r"\s*\((?:an? )?UPDATE of No\.?\s*\d+[^)]*\)", "", t, flags=re.I)
    t = re.sub(r",?\s*(?:an? )?UPDATE of No\.?\s*\d+(?:\s*(?:and|,)\s*No\.?\s*\d+)*", "", t, flags=re.I)
    t = house(t).strip(" ,")
    if t and t[-1] not in ".?!":
        t += "."
    return t


# SEARCH TITLES (owner, December 6th, 2026, "We have to be on the first page
# of Google"). A deck's headline is written to stop a scroll ("The Berth Is
# Booked. The Ship Isn't."), and nobody searches for it. The <title> Google
# shows is the search title instead, the names and the subject a reader types
# ("Chugach Gas Deals and Alaska AI Data Center Power"), while the page's h1,
# the social card and the NewsArticle headline keep the deck's own headline.
# A run writes "search_title" into copy.json (PHASE 10 of the routine). Runs
# from before that field existed read it from config/search_titles.json, keyed
# by run date. A run with neither falls back to the headline, as before.
SEARCH_TITLES_FILE = REPO / "config" / "search_titles.json"


def _search_titles():
    try:
        return json.loads(SEARCH_TITLES_FILE.read_text())
    except Exception:
        return {}


def load_runs():
    out = []
    search_titles = _search_titles()
    search_descs = _search_descriptions()
    for d in sorted((REPO / "runs").iterdir(), reverse=True):
        if not d.is_dir():
            continue
        try:
            copy = json.loads((d / "copy.json").read_text())
            asm = json.loads((d / "assemble_report.json").read_text())
            caption = (d / "caption.txt").read_text().strip()
        except Exception:
            continue
        try:
            claims_doc = json.loads((d / "claims.json").read_text())
            claims = normalize_claims(claims_doc)
        except Exception:
            claims_doc, claims = {}, {}
        out.append({
            "date": d.name,
            # Title reads document_title, then the aliases two runs used, then
            # falls back to the date. 2026-07-20 recorded its headline under
            # 'title', so with no fallback its <title>, <h1>, og:title and
            # JSON-LD all published the raw date string '2026-07-20'.
            #
            # And it runs through house(), same as claim text and outlet names,
            # rather than a bare ": " -> ", " replace. house() exists precisely
            # so a source's em dash or curly quote cannot take the whole build
            # down at the punctuation gate; the title and hook were the last two
            # run-record strings reaching a page without it, so one bad
            # character in any of 19 titles failed every future build.
            "title": house(copy.get("document_title") or copy.get("title")
                           or copy.get("deck_title") or d.name),
            "hook": house(caption.split("\n")[0].strip()),
            "search_title": house(str(copy.get("search_title")
                                      or search_titles.get(d.name) or "")).strip(),
            "search_description": str(copy.get("search_description")
                                      or search_descs.get(d.name) or "").strip(),
            "caption": caption,
            "first_comment": copy.get("first_comment", ""),
            "summary": copy.get("deck_summary_line", ""),
            # The researcher's one-line statement of the story (who, what,
            # how much). deck_summary_line describes the artwork ("the
            # checkbook row and the bulletin face each other"), which is what
            # Google showed under every article. The story line carries the
            # names and numbers people actually search for.
            "story": _story_line(claims_doc.get("story")
                                 if isinstance(claims_doc, dict) else ""),
            "slide_data": copy.get("slide_copy") or copy.get("slides"),
            "claims": claims,
            "hashtags": copy.get("hashtags", []),
            "slides": asm.get("slides", 0),
            # Measured off the file, not read from assemble_report.json. The
            # report records the size at assembly time, and the PDF is
            # resampled after that, so the reported figure was a download size
            # the reader would never see. The file on disk is the download.
            "pdf_mb": (round((d / "carousel.pdf").stat().st_size / 1048576, 2)
                       if (d / "carousel.pdf").exists() else asm.get("pdf_mb", 0)),
        })
    return out


HEAD_KEYS = ("headline", "head", "hero", "display", "hook", "title", "hook_lines")
BODY_KEYS = ("body", "dek", "sub", "subhead", "text", "overline", "supporting")


def _slide_text(entry, keys):
    """Pull the first present text field from a per-slide dict. Each run's
    copywriter invents its own schema (head/body, headline/dek, hook_lines,
    nested {text} objects), so read tolerantly."""
    for k in keys:
        v = entry.get(k)
        if isinstance(v, dict):
            v = v.get("text", "")
        if isinstance(v, list):
            v = " ".join(str(x) for x in v)
        if isinstance(v, str) and v.strip():
            return " ".join(v.split())
    return ""


def slide_entries(r):
    """Per-slide copy as {slide number: dict}, whatever shape the run used.

    Every run's copywriter invents its own container. Across 18 runs the slide
    copy has arrived as a list, as a dict keyed "01", as one keyed "S1", and as
    one keyed "slide-01". Anything that reads slide copy goes through here, so
    a new shape is fixed in one place instead of silently rendering nothing."""
    data = r.get("slide_data")
    entries = {}
    if isinstance(data, list):
        for idx, s in enumerate(data, 1):
            if not isinstance(s, dict):
                continue
            num = str(s.get("slide", s.get("n", idx))).lstrip("S0") or str(idx)
            if num.isdigit():
                entries[int(num)] = s
    elif isinstance(data, dict):
        for k, s in data.items():
            num = re.sub(r"^(slide[-_]?|S)", "", str(k), flags=re.I).lstrip("0") or "0"
            if not num.isdigit():
                continue
            if isinstance(s, dict):
                entries[int(num)] = s
            elif isinstance(s, list):
                # One run recorded each slide as the flat list of strings set on
                # it, furniture and all. Recover the prose and drop the chrome.
                lines = _prose_lines(s)
                if lines:
                    entries[int(num)] = {"headline": lines[0],
                                         "body": " ".join(lines[1:])}
    return dict(sorted(entries.items()))


# Slide furniture that carries no story: the counter, the wordmark, the
# coordinate stamp, a bare date. Dropped before the rest is read as prose.
_FURNITURE = re.compile(
    r"^(\d+\s*/\s*\d+"                       # 01 / 10
    r"|ALASKA\.?AI"                          # wordmark
    r"|\d+\s*deg\b.*"                        # 58 deg 18'N 134 deg 25'W
    r"|[A-Z]{3}\s+\d{1,2},?\s+\d{4}"         # AUG 18 2026
    r")$", re.I)


def _prose_lines(strings):
    """The lines from a slide's raw string list that read like sentences.

    Wants at least three words and one lowercase letter, which keeps headlines
    and dek lines while dropping set-in-caps labels and stamps."""
    out = []
    for s in strings:
        if not isinstance(s, str):
            continue
        t = " ".join(s.split())
        if not t or _FURNITURE.match(t) or len(t) < 12:
            continue
        if len(t.split()) < 3 or not any(c.islower() for c in t):
            continue
        out.append(t)
    return out


def _desc_clip(text, limit=155, fallback=None):
    """Shorten a page description so it ends on a complete thought.

    Added 2026-09-27 on a review finding. The deck page took a bare
    `summary[:155]` for its meta and Open Graph descriptions, and No.70's
    one-sentence summary published as "...not more megawatts, ending on a
    1991", which is what a search result and a LinkedIn card then show. Take
    `_alt_clip`'s sentence-or-word cut; when that is not a whole sentence, back
    up to the last clause boundary (a comma) inside the limit, provided it keeps
    most of the text, and close it with a period. A description is prose about
    the page, so it ends like prose rather than mid-clause.

    When neither cut is a complete thought (Codex, the same review: 2026-08-26
    ended "...that name none" and 2026-07-22 lost its closing clause), use
    `fallback`, the deck's hook, if IT reads complete; the word cut is the last
    resort, not the default.
    """
    t = " ".join(str(text or "").split())
    if len(t) <= limit:
        return t
    cut = _alt_clip(t, limit)
    if cut.endswith((".", "?", "!")):
        return cut
    k = cut.rfind(", ")
    if k >= int(limit * 0.6):
        return cut[:k].rstrip(" ,;") + "."
    if fallback:
        alt = _desc_clip(fallback, limit)
        if alt.endswith((".", "?", "!")):
            return alt
    return cut


# SEARCH DESCRIPTIONS (SEO audit, December 6th, 2026). Five article pages
# published a meta description under 60 characters, the snippet Google shows
# under the title. "24 days." was one. A run may carry `search_description` in
# copy.json, older runs read config/search_descriptions.json by date, and every
# other run builds one from the story line, extended by the hook when the story
# line alone is a fragment.
SEARCH_DESCRIPTIONS_FILE = REPO / "config" / "search_descriptions.json"
DESC_FLOOR = 100   # what an extended description aims for
DESC_SHORT = 60    # below this a description is a fragment and gets extended


def _search_descriptions():
    try:
        return json.loads(SEARCH_DESCRIPTIONS_FILE.read_text())
    except Exception:
        return {}


def deck_description(r, limit=155):
    own = house(str(r.get("search_description") or "")).strip()
    if own:
        return _desc_clip(own, limit)
    story, hook = r.get("story") or "", r.get("hook") or ""
    base = _desc_clip(story or r.get("summary") or hook, limit, fallback=hook)
    if len(base) >= DESC_SHORT:
        return base
    best = base
    # A story line that runs long as one sentence can still end at a clause.
    t = " ".join(story.split())
    if len(t) > limit:
        k = max(t.rfind(", ", 0, limit), t.rfind(" while ", 0, limit))
        if k >= DESC_FLOOR - 10:
            best = t[:k].rstrip(" ,") + "."
    # A fragment of a story line reads better with the hook after it.
    if len(best) < DESC_FLOOR and hook:
        lead = best if best.endswith((".", "?", "!")) else (story if len(story) <= limit else "")
        if lead and hook not in lead:
            combo = _desc_clip(lead + " " + hook, limit, fallback=lead)
            if len(combo) > len(best) and combo.endswith((".", "?", "!")):
                best = combo
    return best


def _alt_clip(text, limit=160):
    """Shorten alt text without cutting a word in half.

    A bare `text[:160]` published slides 08 and 09 of 2026-09-17 ending in
    "in thei" and "to develop". Alt text is what a screen reader says out
    loud, so a severed word is not a cosmetic blemish, it is the description
    breaking off mid sentence. Prefer the last complete sentence inside the
    limit, fall back to the last whole word, and never emit a marker: alt text
    is a description of a picture, not a quotation of a document.
    """
    t = " ".join(str(text or "").split())
    if len(t) <= limit:
        return t
    head = t[:limit]

    # An abbreviation's period is not a sentence end. "That is the U.S.
    # Geological Survey count" contains ". " and is one sentence; treating that
    # period as a boundary cut a good description back to "That is the U.S."
    # A token made of single letters joined by periods (U.S., e.g., i.e.) is an
    # abbreviation.
    # Single-letter runs (U.S., e.g., i.e.) AND ordinary title/rank
    # abbreviations, whose periods are equally not sentence ends.
    ABBREV = re.compile(
        r"(?:^|\s)(?:(?:[A-Za-z]\.)+|(?:Mr|Mrs|Ms|Dr|Prof|Sen|Rep|Gov|Lt|Sgt|Capt|Col|Gen|Adm|Hon|St|Jr|Sr|Inc|Ltd|Co|Corp|Dept|Est|Fig|No|Vol|vs|etc|approx)\.)$",
        re.IGNORECASE)

    # The cut landed exactly on a sentence end. Take it, and take it BEFORE
    # looking for an earlier one: 2026-07-15 slide 03 ends "...essential to the
    # nation's economy and its security." at exactly 160 characters, and the
    # search below would otherwise cut it back. The abbreviation test applies
    # here too, or a prefix ending "... U.S." with the sentence still running
    # would be accepted as complete on exactly this shortcut.
    #
    # A REVIEW FINDING DECLINED HERE, ON MEASUREMENT (2026-09-17). The converse
    # case is real: a sentence that genuinely ENDS in "U.S." is rejected by this
    # test and falls back to a word-boundary clip. Two reasons it stays. English
    # does not distinguish the two without a parser ("the U.S. Geological
    # Survey" against "he returned to the U.S. Later..."), and the two errors
    # are not equally bad: reading an abbreviation as a sentence end published
    # the nonsense "That is the U.S.", while reading a real ending as an
    # abbreviation only costs a tidier boundary and still returns whole words.
    # And it has never once come up: over the 490 alt sources longer than the
    # limit in every run ever shipped, ZERO land the cut on an abbreviation
    # period and ZERO have an abbreviation as their only boundary candidate.
    # Do not "fix" this without re-running that count.
    # The character AFTER the limit has to be a boundary, or that period is
    # inside a token rather than after one: "version 2.0" and "example.com"
    # both put a period at the cut and neither ends a sentence, and the
    # abbreviation test above does not see them because neither is a run of
    # single letters. Without this the function returns "... 2." or
    # "... example.", which is the same severed-token bug in a new costume.
    if (head[-1] in ".?!"
            and (len(t) <= limit or t[limit] in " \t\n")
            and not (head[-1] == "." and ABBREV.search(head))):
        return head

    stop = -1
    for m in re.finditer(r"[.?!] ", head):
        if head[m.start()] == "." and ABBREV.search(head[:m.start() + 1]):
            continue
        stop = m.start()
    if stop > limit * 0.5:
        return head[:stop + 1]

    sp = head.rfind(" ")
    out = (head[:sp] if sp > 0 else head).rstrip(",;:")
    # Drop a trailing function word. Cutting on a word boundary already fixes
    # the severed "in thei", but it can still leave "...all three campuses to",
    # which a screen reader reads as a sentence that lost its object.
    DANGLE = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in",
              "into", "of", "on", "or", "so", "than", "that", "the", "their",
              "to", "with", "under", "over", "its", "it", "is", "was", "were"}
    while True:
        bits = out.rsplit(" ", 1)
        if len(bits) == 2 and bits[1].lower().strip(",;:.") in DANGLE:
            out = bits[0].rstrip(",;:")
            continue
        break
    return out


def slide_alts(r):
    """Descriptive alt text per slide from the run's own per-slide copy, so
    the story inside the PNGs is legible to search engines and screen
    readers."""
    entries = slide_entries(r)
    alts = {}
    for i, s in entries.items():
        head = _slide_text(s, HEAD_KEYS).rstrip(".")
        body = _slide_text(s, BODY_KEYS).rstrip(".")
        text = ". ".join(t for t in (head, body) if t)
        if text:
            alts[i] = _alt_clip(text.replace(": ", ", "))
    return alts


def disclosure_text(r):
    """A conflict disclosure the run opened its first comment with, or "".

    The first comment is the sources block pasted under the LinkedIn post, and
    the site never prints it (the verified record is the sources section). A
    deck whose subject touches the studio's own interests opens that comment
    with a paragraph beginning "A disclosure." (No.51 on 2026-09-05, No.68 on
    2026-09-25), and a reader of the archive or a feed has to see it as well as
    a reader of the post (Codex on PR #399), so that one paragraph is carried
    into the story and the article text. Nothing else in the comment is."""
    first = (r.get("first_comment") or "").strip().split("\n\n", 1)[0].strip()
    return house(first) if first.lower().startswith("a disclosure.") else ""


def caption_paragraphs(r):
    """The deck's LinkedIn caption rendered as site paragraphs: the real,
    crawlable text of the story. Drops the hook line (the hero already says
    it), trailing hashtag lines, and anything after the sources label. A
    first-comment disclosure, when the run wrote one, leads the story."""
    lines = [l.rstrip() for l in r["caption"].split("\n")]
    if lines and lines[0].strip() == r["hook"]:
        lines = lines[1:]
    kept = []
    for l in lines:
        s = l.strip()
        if s.startswith("#") and " #" in s or (s.startswith("#") and len(s.split()) > 1):
            continue
        if s.lower().rstrip(":") in ("sources", "source"):
            break
        kept.append(l)
    text = "\n".join(kept).strip().replace(": ", ", ")
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    disc = disclosure_text(r)
    if disc:
        paras.insert(0, disc)
    # READ LIKE A STORY, NOT A CAPTION (owner, December 5th, 2026, "digestible and
    # easy to read"). The first paragraph is the lede and gets set as one, and a
    # closing question, which most decks end on, is set apart so the story lands
    # on it instead of trailing off. A disclosure is never the lede.
    out = []
    for i, para in enumerate(paras):
        cls = ""
        if i == (1 if disc else 0) and len(paras) > 1:
            cls = ' class="lede"'
        elif i == len(paras) - 1 and len(paras) > 2 and para.endswith("?"):
            cls = ' class="openq"'
        out.append(f"<p{cls}>{esc(para)}</p>")
    return "".join(out)


def read_minutes(html_text):
    """Minutes to read the story, at a relaxed 220 words a minute, never under one."""
    words = len(re.sub(r"<[^>]+>", " ", html_text).split())
    return max(1, round(words / 220))






def _anchor_candidates(claim):
    """Strings worth hunting for in a slide's prose so a claim's number can
    become a link to the document it was proved against.

    Ordered widest first. "23 governors" is a better anchor than "23", because
    a bare number matches a counter, a year or another claim's figure."""
    out = []
    value = (claim.get("value") or "").strip()
    if value:
        out.append(value)
        # The copywriter rewrites for the slide, so the recorded value rarely
        # survives intact: "281 total" is set as "281 names", "18 MW" as
        # "18 megawatts". The figure itself is what carries over, so fall back
        # to the leading number. Two digits minimum, because a bare "1" or "5"
        # would land on a counter or an unrelated figure and cite the wrong
        # document, which is worse than not linking at all.
        #
        # Two things are deliberately never anchors. A value that is itself a
        # date ("2026-04-21") would otherwise contribute "2026" and link the
        # year in "introduced on April 21, 2026", which reads as though the
        # year were the fact being verified. And any bare four-digit year is
        # rejected outright, whatever produced it, for the same reason.
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", value):
            m = re.match(r"^([\d][\d,.]*)", value)
            if m and len(m.group(1).replace(",", "").replace(".", "")) >= 2:
                out.append(m.group(1))
    return [c for c in dict.fromkeys(out)
            if len(c) >= 2 and not re.fullmatch(r"(19|20)\d{2}", c)]


def claims_html(r, site_url):
    """The run's verification record, rendered as readable text.

    This is the part no other newsroom in the state publishes. Every run
    already re-fetches each source and records what it proved, and that record
    is both the strongest reason to cite this site and, until now, the most
    expensive thing it threw away. Primary documents sort first.

    GROUPED BY SOURCE AND FOLDED (owner, December 5th, 2026). Printed one claim
    to a row with its source under every one, a deck's 45 claims read as a wall
    of the same three links repeated, longer than the story above it. Each
    source now heads its own short list, so a reader sees at a glance which
    documents the story rests on, and the whole record sits behind one line a
    reader opens when they want to check. Every claim keeps its own id."""
    claims = (r.get("claims") or {}).values()
    if not claims:
        return "", 0
    groups, order, n = {}, [], 0
    for c in sorted(claims, key=lambda c: (not c.get("source_is_primary"), c.get("id", ""))):
        text, url = house(c.get("claim")), c.get("source_url")
        if not text:
            continue
        n += 1
        outlet = house(c.get("source_outlet")) or "source"
        key = url or outlet
        if key not in groups:
            groups[key] = {"url": url, "outlet": outlet,
                           "when": c.get("date_of_source") or "",
                           "primary": bool(c.get("source_is_primary")), "rows": []}
            order.append(key)
        groups[key]["rows"].append(
            f'<li id="{esc((c.get("id") or "").lower())}">{esc(text)}</li>')
    if not n:
        return "", 0
    blocks = []
    for key in order:
        g = groups[key]
        kind = (f'<span class="k{" p" if g["primary"] else ""}">'
                f'{"PRIMARY" if g["primary"] else "REPORT"}</span>')
        cite = (f'<a class="src" href="{esc(g["url"])}" rel="nofollow noopener" target="_blank">'
                f'{esc(g["outlet"])}</a>' if g["url"] else f'<span class="src">{esc(g["outlet"])}</span>')
        when = f'<span class="d">{esc(g["when"])}</span>' if g["when"] else ""
        blocks.append(f'<div class="pfsrc"><div class="cmeta">{kind}{when}</div>'
                      f'<h3>{cite}</h3><ul>{"".join(g["rows"])}</ul></div>')
    k = len(order)
    summary = (f'{n} {"fact" if n == 1 else "facts"} checked against '
               f'{k} {"source" if k == 1 else "sources"}')
    return (f'<details class="proof"><summary><span class="pfs">{summary}</span>'
            f'<span class="pfo" aria-hidden="true"></span></summary>'
            f'<p class="pfnote">Each one was fetched again from its source before this deck '
            f'shipped. Primary documents come first.</p>{"".join(blocks)}</details>'), n


def link_claims(text, claim_ids, claims, used):
    """Escape `text` for HTML and turn the figures it states into links to the
    primary documents that prove them.

    This is the difference between a page that asserts a number and a page that
    shows its work. Each claim is spent once per deck (tracked in `used`) so a
    figure repeated across slides links on first use and reads clean after.

    Returns (html, linked_ids)."""
    spans, linked = [], []
    for cid in claim_ids or []:
        c = claims.get(cid)
        if not c or cid in used or not c.get("source_url"):
            continue
        for cand in _anchor_candidates(c):
            pat = re.compile(r"(?<![\w,.])" + re.escape(cand) + r"(?![\w])", re.I)
            hit = next((m for m in pat.finditer(text)
                        if not any(s < m.end() and m.start() < e for s, e, _ in spans)), None)
            if hit:
                spans.append((hit.start(), hit.end(), c))
                used.add(cid)
                linked.append(cid)
                break
    if not spans:
        return esc(text), linked

    spans.sort(key=lambda s: s[0])
    parts, at = [], 0
    for start, end, c in spans:
        parts.append(esc(text[at:start]))
        outlet = c.get("source_outlet") or "the source"
        kind = "primary document" if c.get("source_is_primary") else "report"
        when = c.get("date_of_source") or ""
        title = f"{outlet}, {kind}" + (f", {when}" if when else "")
        cls = "cite primary" if c.get("source_is_primary") else "cite"
        parts.append(f'<a class="{cls}" href="{esc(c["source_url"])}" '
                     f'title="{esc(title)}" rel="nofollow noopener" target="_blank">'
                     f'{esc(text[start:end])}</a>')
        at = end
    parts.append(esc(text[at:]))
    return "".join(parts), linked


def article_html(r):
    """The deck rendered as a readable, indexable article.

    A carousel puts its whole argument inside nine PNGs. A person can read
    those; a crawler, an answer engine and a screen reader cannot, and until
    now a deck page carried about 1.5 KB of story for nine slides of reporting.
    The copywriter already wrote every headline and body line, and the
    fact-checker already tied each one to a fetched source, so the article is
    reconstructed here from the run's own record rather than written twice.

    Slides with no prose (a chart plate, a closing card) contribute their
    headline alone, which is what they say."""
    entries = slide_entries(r)
    claims = r.get("claims") or {}
    if not entries:
        return "", [], ""

    used, cited, blocks, plain = set(), [], [], []
    for n, s in entries.items():
        head = house(_slide_text(s, HEAD_KEYS))
        body = house(_slide_text(s, BODY_KEYS))
        if not head and not body:
            continue
        ids = s.get("claim_ids") or s.get("claims") or []
        chunks = []
        if head:
            h, got = link_claims(head, ids, claims, used)
            cited += got
            chunks.append(f'<h3>{h}</h3>')
            plain.append(head)
        if body:
            b, got = link_claims(body, ids, claims, used)
            cited += got
            chunks.append(f'<p>{b}</p>')
            plain.append(body)
        blocks.append(f'<section class="sl" id="slide-{n:02d}">'
                      f'<span class="sn">{n:02d}</span>{"".join(chunks)}</section>')
    disc = disclosure_text(r)
    if disc:
        plain.insert(0, disc)
    return "".join(blocks), cited, "\n\n".join(plain)


# ---------- standing beats ----------
# Permanent URLs, live whether or not anything ran on the beat this month.
# Alaska's News Source keeps /weather/closings/ up all summer returning an
# empty payload, and the habit and the search ranking survive the off season.
# A beat page that 404s between stories throws that away every time.
#
# The terms are drawn from what the corpus actually contains (the entity and
# keyword frequencies in ledger/topics.json), not from a taxonomy invented in
# advance. The blurbs are written to be read: the Anchorage Daily News authored
# blurbs for its tag pages and never rendered them, which is free ground.
# Each beat carries three names, and they are deliberately not the same string.
#
# "title" is the newsroom's name for the beat and is what the site says in its
# own furniture, where "Data centers" reads correctly because the reader is
# already on Alaska AI. "h1" and "seo" are what a stranger types, and a stranger
# does not search for "data centers" hoping to find Alaska. Measured before this
# split: for "Alaska AI data centers power grid", a query this publication holds
# better primary material on than anyone, the site did not appear at all, while
# /about/ ranked for other queries because it was the one page whose words
# matched what someone would actually search.
#
# "seo" stays under about 60 characters so it survives intact in a result list.
TOPICS = [
    {"slug": "data-centers", "title": "Data centers",
     "h1": "Alaska data centers",
     "seo": "Alaska Data Centers - Every Proposed AI Data Center Tracked",
     "desc": "Every proposed AI and cloud data center in Alaska, tracked. The land "
             "each one wants, the power it needs, who decides, and whether the "
             "public gets a say.",
     "blurb": "Every proposed AI and cloud campus in Alaska, the land it wants, "
              "the power it needs, and who gets to say yes.",
     "terms": ("data center", "datacenter", "ai campus", "stak energy", "adl 422741",
               "hyperscale", "colocation", "deadhorse", "gigawatt")},
    {"slug": "power-and-the-grid", "title": "Power and the grid",
     "h1": "Alaska power and the grid",
     "seo": "Alaska power grid and AI data center load - Alaska AI",
     "desc": "What AI data centers do to the Alaska power grid. The Railbelt, Cook "
             "Inlet gas, the turbines and the interties, and who pays when a new "
             "load the size of a city plugs in.",
     "blurb": "The Railbelt, Cook Inlet gas, the turbines and the interties. Who "
              "pays when a new load the size of a city plugs in.",
     # A BEAT TERM HAS TO MEAN THE BEAT, again (2026-09-12). The bare word
     # "grid" filed the Navy's Arctic authorization on this beat, because an
     # ACOUSTIC NAVIGATION GRID 204 km offshore contains the letters of an
     # electrical one, and the decision page then claimed the beat back in its
     # own hasPart metadata. Measured against the ledger before and after: the
     # forms below keep every item that belongs here, the grid-impact
     # assessment and the zoning item's sufficiency finding among them, and
     # drop only the acoustic one.
     "terms": ("railbelt", "the grid", "power grid", "electric grid",
               "grid impact", "grid-impact", "grid resilience", "grid concerns",
               "grid storage", "microgrid", "micro-grid",
               "off-grid", "off grid", "on-grid", "turbine", "gvea", "lm6000",
               "natural gas", "cook inlet", "megawatt", "gigawatt",
               "cost allocation", "utility", "intertie", "ratepayer",
               "chugach", "alaska lng")},
    {"slug": "land-and-permitting", "title": "Land and permitting",
     "h1": "Alaska land and permitting for AI",
     "seo": "Alaska land leases and permits for AI - Alaska AI",
     "desc": "State land leases, gravel, permafrost and the public comment windows "
             "that are the only door most Alaskans get into an AI land decision.",
     "blurb": "State land leases, gravel, permafrost and the public comment "
              "windows that are the only door most Alaskans get.",
     # A BEAT TERM HAS TO MEAN THE BEAT (2026-09-02). This list carried the bare
     # word "borough", which in Alaska appears in almost any municipal story and
     # in this ledger's entity lists constantly. Seven decks were filed here on
     # that word alone, among them a ballot-measure story and a school-reading
     # story with no land or permitting content between them, and each one's
     # article page reciprocally claimed the beat in its hasPart metadata. A
     # borough belongs on this beat when it is DOING land or permitting, so the
     # term now has to say so.
     # And the same defect on the same day, from the bare word "permit". The
     # Navy's marine authorization is a permit and is not an Alaska land or
     # permitting story, so it was filed on a beat about gravel, permafrost and
     # comment windows. The forms below were measured to keep all five items
     # that reach this beat through a permit word, the preliminary FERC permit
     # and the Class VI carbon permits among them.
     "terms": ("state land lease", "dnr", "permitting", "permits",
               "permit application", "preliminary permit", "special permit",
               "conditional use permit", "gravel", "permafrost",
               "roadless", "public comment", "aidea", "best interest finding",
               "right of way", "borough land", "zoning", "rezone", "platting",
               "conditional use", "land use", "subdivision", "easement")},
    {"slug": "defense-and-federal", "title": "Defense and federal",
     "h1": "Defense and federal AI in Alaska",
     "seo": "Alaska defense and federal AI decisions - Alaska AI",
     "desc": "JBER, Eielson, Clear and the federal AI decisions that land in Alaska "
             "without an Alaska vote, tracked with the record behind each one.",
     "blurb": "JBER, Eielson, Clear and the federal decisions that land in "
              "Alaska without an Alaska vote.",
     "terms": ("jber", "eielson", "clear space force", "air force", "enhanced use lease",
               "pentagon", "missile defense", "dod", "federal", "congress", "senate",
               "sullivan", "murkowski", "begich")},
    {"slug": "research-and-science", "title": "Research and science",
     "h1": "Alaska AI research and science",
     "seo": "Alaska AI research and science - Alaska AI",
     "desc": "The university labs, the agencies and the field science putting "
             "machine learning to work on Alaska problems, from salmon counts to "
             "seismic monitoring.",
     "blurb": "The university labs, the agencies and the field science using "
              "machine learning on Alaska problems.",
     "terms": ("uaf", "university of alaska", "geophysical institute", "usgs",
               "deep learning", "machine learning", "computer vision", "research",
               "salmon", "fish and game", "wildfire", "seismic", "noaa")},
    {"slug": "data-sovereignty", "title": "Data sovereignty",
     "h1": "Alaska data sovereignty and AI",
     "seo": "Alaska data sovereignty and AI - Alaska AI",
     "desc": "Who owns Alaska data, who gets to train on it, and the Native "
             "corporations and tribes setting the terms before the models do.",
     "blurb": "Who owns Alaska data, who trains on it, and the Native "
              "corporations and tribes setting terms.",
     "terms": ("indigenous data sovereignty", "native-owned", "tribal", "ancsa",
               "native corporation", "data sovereignty", "consultation")},
    {"slug": "state-policy", "title": "State policy",
     "h1": "Alaska AI policy and legislation",
     "seo": "Alaska AI policy, bills and regulation - Alaska AI",
     "desc": "Alaska AI bills, the governor's desk, the Regulatory Commission and "
             "everything that decides the rules before the concrete pours.",
     "blurb": "Bills, the governor's desk, the regulatory commission and "
              "everything that decides the rules before the concrete pours.",
     "terms": ("dunleavy", "legislature", "senate bill", "house bill", "sb ", "hb ",
               "rca", "regulatory commission", "statute", "governor", "session",
               "who decides", "ballot", "primary")},
]

# Counts that appear in PROSE. A numeral reads wrong mid-sentence and a spelled
# word rots the moment the list it describes changes length. The About page
# said Alaska AI "works six beats" while TOPICS held seven and every other page
# said seven; the topics page said "seven standing beats" in its tag and its
# meta description while the chip two lines above already interpolated
# len(TOPICS) correctly. Both were written true and went stale in place. Any
# sentence that states how many of something the site has goes through here.
_COUNT_WORDS = ("zero", "one", "two", "three", "four", "five", "six", "seven",
                "eight", "nine", "ten", "eleven", "twelve")


def count_word(n):
    return _COUNT_WORDS[n] if 0 <= n < len(_COUNT_WORDS) else str(n)


def source_doc_count(items):
    """How many source DOCUMENTS the docket rests on.

    Distinct URLs, because a document cited by two decisions is one document.
    This existed three times with two different definitions behind one label:
    the home page summed len(it["sources"]) and reported 47, while the data
    and sources pages counted distinct URLs and reported 43. Both printed the
    words "source documents", so the site published two different answers to
    the same question and the four items that share a citation were counted
    twice. One definition, one helper, every caller.
    """
    return len({s["url"] for it in items for s in (it.get("sources") or [])})


def topic_index(runs, topics_ledger):
    """Which decks belong to which beat.

    Matched against the run's own ledger entry (topic, angle, entities,
    keywords) plus its title and caption, so a deck lands on a beat because of
    what it is about rather than because of a word that happened to appear in
    one headline.

    A ledger entry may also carry "beats", a list of beat slugs, and then the
    deck goes on exactly those beats and term matching is skipped for it
    (2026-10-12, Codex on PR #431). Term matching is a substring scan, so a
    state Senate vote matched "senate" and filed No.85 under Defense and
    federal; a run that knows its beats says so instead of loosening the terms
    every other deck depends on. An unknown slug raises rather than vanishing."""
    by_date, explicit = {}, {}
    slugs = {t["slug"] for t in TOPICS}
    for e in (topics_ledger or {}).get("entries", []):
        d = e.get("run_date")
        if d and e.get("beats") is not None:
            bad = [b for b in e["beats"] if b not in slugs]
            if bad or not e["beats"]:
                raise ValueError("topics.json %s: beats must name known beat slugs, got %r" % (d, e["beats"]))
            explicit[d] = set(e["beats"])
        if d:
            by_date[d] = " ".join([
                str(e.get("topic") or ""), str(e.get("angle") or ""),
                " ".join(e.get("entities") or []), " ".join(e.get("keywords") or []),
            ]).lower()
    out = {t["slug"]: [] for t in TOPICS}
    for r in runs:
        if r["date"] in explicit:
            for t in TOPICS:
                if t["slug"] in explicit[r["date"]]:
                    out[t["slug"]].append(r)
            continue
        hay = " ".join([by_date.get(r["date"], ""), r["title"].lower(),
                        (r.get("caption") or "").lower()[:1200]])
        for t in TOPICS:
            if any(term in hay for term in t["terms"]):
                out[t["slug"]].append(r)
    return out


def deck_excerpt(r, limit=190):
    """The opening of a deck's own published copy, for use under its card.

    A grid of cover images and headlines is almost no text, which left the two
    beats with no tracked decisions at 141 and 242 words apiece: pages about
    real reporting that read to a crawler as a menu. This borrows the article's
    first paragraph rather than inventing a summary for it, so the words on the
    beat page are words the publication already stood behind."""
    lines = [l.strip() for l in (r.get("caption") or "").split("\n")]
    if lines and lines[0] == (r.get("hook") or ""):
        lines = lines[1:]
    for l in lines:
        if not l or l.startswith("#"):
            continue
        if l.lower().rstrip(":") in ("sources", "source"):
            break
        t = l.replace(": ", ", ")
        if len(t) <= limit:
            return t
        cut = t[:limit].rsplit(" ", 1)[0]
        return cut.rstrip(",.;") + "..."
    return ""


def topic_standing(items, today):
    """One paragraph on where a beat stands, computed from the docket.

    Every number and name here is read out of ledger/docket.json at build time
    rather than written by hand, so this paragraph cannot drift from the docket
    it summarises and cannot assert something the record does not carry."""
    if not items:
        return ""
    n = len(items)
    res = [(it, db.resolve(it, today)) for it in items]
    n_open = sum(1 for _it, r in res if r["access"] == "open"
                 and r["status"] == "open-for-comment")
    deciders = []
    for it in items:
        d = (it.get("decider") or "").strip()
        if d and d not in deciders:
            deciders.append(d)
    dated = sorted((p for p in res if p[1]["headline"]),
                   key=lambda p: p[1]["headline"]["date"])

    s = [f"Alaska AI tracks {n} {'decision' if n == 1 else 'decisions'} on this beat, "
         f"each one with the documents it was verified against."]
    if n_open:
        s.append(f"{n_open} {'is' if n_open == 1 else 'are'} open for public comment "
                 f"right now.")
    else:
        s.append("None are open for public comment right now, which is worth knowing "
                 "before assuming there is still a door open.")
    if dated:
        it, r = dated[0]
        s.append(f"The nearest date is {esc(db.mon_day(r['headline']['date']).title())} "
                 f"on {esc(it.get('title') or it['id'])}.")
    if deciders:
        who = deciders[:3]
        s.append("The bodies deciding on this beat include "
                 + esc(", ".join(who[:-1]) + (" and " + who[-1] if len(who) > 1 else who[0]))
                 + ".")
    return " ".join(s)


def topic_page(today, site_url, topic, decks, docket_items):
    """One standing beat. Renders whether or not it has decks on it.

    The decision list is the substance of this page rather than a footnote to
    it. It used to be a bare list of titles pointing at an anchor on the shared
    docket index, which spent the beat's best material on a link and sent every
    reader and crawler to a page about something else. Each decision now carries
    its status, who decides it, what it actually is, and a link to its OWN
    page."""
    cards = "".join(
        f"""<a class="deck" href="../../archive/{r['date']}/" data-reveal>
  <img src="{RAW}/runs/{r['date']}/slide-01.webp" width="1080" height="1350" alt="{esc(r['title'])} cover" loading="lazy">
  <div class="meta"><h3>{esc(r['title'])}</h3>
  <div class="who">{esc(pretty_date(r['date'])).upper()} &middot; {r['slides']} SLIDES</div>
  {f'<p class="sub" style="margin-top:8px">{esc(deck_excerpt(r))}</p>' if deck_excerpt(r) else ''}</div>
</a>""" for r in decks)
    n_dec = len(docket_items)
    chip = f"STANDING BEAT &middot; {len(decks)} {'ARTICLE' if len(decks) == 1 else 'ARTICLES'}"
    if n_dec:
        chip += f" &middot; {n_dec} TRACKED {'DECISION' if n_dec == 1 else 'DECISIONS'}"
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">{chip}</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">{esc(topic.get('h1') or topic['title'])}</h1>
<p class="tag">{esc(topic['blurb'])}</p>
</div>"""
    standing = topic_standing(docket_items, today)
    if standing:
        body += ('\n<h2 data-reveal>Where this beat stands</h2>\n'
                 f'<p class="prose" data-reveal>{standing}</p>')
    if docket_items:
        rows = []
        for d in docket_items:
            r = db.resolve(d, today)
            meta = [esc(db.STATUS_LABEL.get(r["status"], r["status"]))]
            if d.get("decider"):
                meta.append(esc(d["decider"]))
            if r["headline"]:
                meta.append(esc(db.mon_day(r["headline"]["date"]).title()))
            src = d.get("sources") or []
            rows.append(
                f'<li data-reveal><p><a class="proselink" href="../../docket/{esc(d["id"])}/">'
                f'<strong>{esc(d.get("title") or d["id"])}</strong></a></p>'
                f'<p class="who">{" &middot; ".join(meta)}</p>'
                f'<p>{esc(d.get("summary") or "")}</p>'
                f'<p class="who">{len(src)} {"source" if len(src) == 1 else "sources"}'
                f' on file &middot; <a class="proselink" href="../../docket/{esc(d["id"])}/">'
                f'the full record</a></p></li>')
        # The live instrument at the top of the beat it belongs to. It goes
        # here rather than into a new beat of its own, because the beat count
        # is already inconsistent across the site and a new taxonomy node
        # before that is fixed compounds the problem.
        if topic["slug"] == "power-and-the-grid":
            body += (
                '\n<h2 data-reveal>The live instrument on this beat</h2>\n'
                '<p class="prose" data-reveal>The decisions below move on a scale '
                'of months. The physical system moves daily, and '
                '<a class="proselink" href="../../gas-watch/">Cook Inlet Gas '
                'Watch</a> reads it every day, measured storage against modeled '
                'demand, published as open data. CINGSA keeps no archive of its '
                'own, so that record exists only because it is collected and '
                'committed daily. It states no verdict about whether supply is '
                'adequate, because the data can\'t carry one.</p>')
        body += ('\n<h2 data-reveal>Decisions on this beat</h2>\n'
                 f'<ol class="claims" data-reveal>{"".join(rows)}</ol>'
                 '\n<p class="prose" data-reveal>Every one of these is also in '
                 '<a class="proselink" href="../../docket/">the full Alaska AI Docket</a>'
                 ', published as open data at <a class="proselink" href="../../data/">'
                 '/data/</a> under CC BY 4.0.</p>')
    if decks:
        body += f'\n<h2 data-reveal>Articles on this beat</h2>\n<div class="decks">{cards}</div>'
    else:
        body += ('\n<h2 data-reveal>Articles on this beat</h2>\n<p class="prose" '
                 'data-reveal>This beat is tracked every day. When Alaska makes news '
                 'on it, the article lands here with every fact carrying the document '
                 'it was checked against.</p>')
    body += ('\n<h2 data-reveal>Every beat</h2>\n<p class="prose" data-reveal>'
             + " &middot; ".join(
                 f'<a class="proselink" href="../{t["slug"]}/">{esc(t["title"])}</a>'
                 for t in TOPICS) + '</p>')
    desc = topic.get("desc") or topic["blurb"]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage",
          "name": topic.get("h1") or topic["title"], "description": desc,
          "url": f"{site_url}/topics/{topic['slug']}/",
          "isPartOf": {"@id": org_id(site_url)},
          "about": {"@type": "Thing", "name": topic.get("h1") or topic["title"]},
          "hasPart": [{"@type": "NewsArticle", "headline": r["title"],
                       "datePublished": r["date"],
                       "url": f"{site_url}/archive/{r['date']}/"} for r in decks]}
    return page(topic.get("seo") or f"{topic['title']} - Alaska AI", desc[:155], body,
                "../../", "articles", today, site_url, f"topics/{topic['slug']}/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Articles", "archive/"),
                        (topic["title"], f"topics/{topic['slug']}/")])


def topics_index_page(today, site_url, index):
    rows = "".join(
        f"""<a class="deck" href="{t['slug']}/" data-reveal>
  <div class="meta"><h3>{esc(t['title'])}</h3>
  <div class="who">{len(index.get(t['slug']) or [])} ARTICLES</div>
  <p class="sub" style="margin-top:8px">{esc(t['blurb'])}</p></div>
</a>""" for t in TOPICS)
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">{len(TOPICS)} STANDING BEATS</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">The beats</h1>
<p class="tag">Alaska AI covers {count_word(len(TOPICS))} standing beats. Each page stays live
whether or not the beat made news this week.</p>
</div>
<div class="decks">{rows}</div>"""
    ld = {"@context": "https://schema.org", "@type": "CollectionPage",
          "name": "Beats", "url": f"{site_url}/topics/",
          "isPartOf": {"@id": org_id(site_url)}}
    return page("The beats - Alaska AI",
                f"The {count_word(len(TOPICS))} standing beats Alaska AI covers, "
                "from data centers and the Railbelt grid to land permitting "
                "and data sovereignty.",
                body, "../", "articles", today, site_url, "topics/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Articles", "archive/"),
                        ("Beats", "topics/")])


def sources_page(today, site_url, runs):
    """Every document this publication has verified a claim against.

    The archive of what we checked, not what we said. It is the reason to trust
    the decks and, for an answer engine, the cheapest possible proof that the
    numbers on this site came from somewhere."""
    # A document is a URL, and each document belongs to one outlet. The same
    # URL can arrive under two outlet spellings across claims, an explicit name
    # in one run and a domain derived from the URL in another, and grouping
    # naively by the recorded string then listed the same document under both,
    # so the DOCUMENTS count (distinct URLs) no longer matched the links shown.
    # Assign each URL its canonical outlet first, preferring a named outlet over
    # a bare domain, so every document is counted and shown exactly once.
    url_outlets = {}
    for r in runs:
        for c in (r.get("claims") or {}).values():
            u = c.get("source_url")
            if not u:
                continue
            name = (house(c.get("source_outlet")) or "Uncredited source").strip()
            url_outlets.setdefault(u, {})[name] = url_outlets.get(u, {}).get(name, 0) + 1

    def _canonical(names):
        # A named outlet ("Anchorage Daily News") beats a bare domain
        # ("adn.com"); among equals, the one recorded on more claims wins.
        return max(names, key=lambda n: ((" " in n or any(ch.isupper() for ch in n)),
                                         names[n], n))
    canon = {u: _canonical(names) for u, names in url_outlets.items()}

    by_outlet = {}
    for r in runs:
        for c in (r.get("claims") or {}).values():
            u = c.get("source_url")
            if not u:
                continue
            key = canon[u]
            e = by_outlet.setdefault(key, {"claims": 0, "primary": 0, "urls": {},
                                           "dates": set(), "runs": set()})
            e["claims"] += 1
            e["primary"] += bool(c.get("source_is_primary"))
            e["urls"].setdefault(u, 0)
            e["urls"][u] += 1
            e["runs"].add(r["date"])
            if c.get("date_of_source"):
                e["dates"].add(c["date_of_source"])
    order = sorted(by_outlet.items(), key=lambda kv: (-kv[1]["claims"], kv[0]))
    rows = []
    for name, e in order:
        # Show every document. The cap of 8 used to hide the difference between
        # the DOCUMENTS count in the hero (which counts them all) and the links
        # actually on the page, so the archive promised a total it did not show.
        # And mark a truncated URL with an ellipsis: the link text used to be
        # sliced to 110 characters with no marker, so a reader who read or
        # copied the visible address off the screen got one that does not
        # resolve. The href always carries the full URL.
        links = "".join(
            f'<li><a class="proselink" href="{esc(u)}" rel="nofollow noopener" '
            f'target="_blank">{esc(u[:110])}{"..." if len(u) > 110 else ""}</a></li>'
            for u in sorted(e["urls"], key=lambda u: -e["urls"][u]))
        rows.append(
            f'<li data-filter-item><p><strong>{esc(name)}</strong></p><div class="cmeta">'
            f'<span class="k{" p" if e["primary"] else ""}">'
            f'{e["primary"]} PRIMARY</span>'
            f'<span class="k">{e["claims"]} CLAIMS</span>'
            f'<span class="d">{len(e["runs"])} '
            f'{"ARTICLE" if len(e["runs"]) == 1 else "ARTICLES"}</span></div>'
            f'<ul class="prose" style="margin-top:8px">{links}</ul></li>')
    total = sum(e["claims"] for _, e in order)
    prim = sum(e["primary"] for _, e in order)
    docs = len({u for _, e in order for u in e["urls"]})
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">{total} VERIFIED CLAIMS &middot; {docs} DOCUMENTS</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">The source archive</h1>
<p class="tag">Every document Alaska AI has checked a claim against, and how many
claims rest on it. {prim} of {total} claims are sourced to a primary document.</p>
</div>
<h2>By outlet</h2>
<p class="galhint">SORTED BY HOW MUCH OF THE RECORD RESTS ON THEM</p>
<div class="collection-filter" data-filter-root data-filter-singular="OUTLET"
data-filter-plural="OUTLETS">
  <div class="findbar">
    <label class="findlabel" for="source-find">FIND A SOURCE</label>
    <div class="findfield"><input id="source-find" type="search" data-filter-input
    aria-controls="source-list" autocomplete="off" spellcheck="false"
    placeholder="Outlet, agency, or URL"><button class="findclear" type="button"
    data-filter-clear aria-label="Clear source search" hidden>&times;</button></div>
    <p class="findstatus" data-filter-status aria-live="polite">{len(order)} OUTLETS</p>
  </div>
  <p class="findempty" data-filter-empty hidden>No source in the published record matches that search.</p>
  <ol class="claims" id="source-list">{"".join(rows)}</ol>
</div>"""
    ld = {"@context": "https://schema.org", "@type": "CollectionPage",
          "name": "The source archive", "url": f"{site_url}/sources/",
          "isPartOf": {"@id": org_id(site_url)}}
    return page("The source archive - Alaska AI",
                f"Every one of the {docs} documents Alaska AI has verified a claim "
                f"against, by outlet, with {prim} of {total} claims resting on "
                f"primary documents.", body, "../", "articles", today, site_url,
                "sources/", ld=ld,
                crumbs=[("Alaska AI", ""), ("The source archive", "sources/")])


def video_count():
    """Published-video count from the feed the video automation maintains at
    docs/videos/videos.json. Counted live at every build, so the stat updates
    whenever the site rebuilds; zero (and no crash) if the feed is absent."""
    try:
        d = json.loads((REPO / "docs" / "videos" / "videos.json").read_text())
        return len(d.get("videos") or [])
    except Exception:
        return 0


def ordinal(n):
    """House style takes the ordinal. August 10th, never a bare August 10."""
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


# The year the site is being built for. Set once at the top of build() from the
# --date argument, never from the clock, so the output stays deterministic and
# site_fresh_check's byte comparison keeps working.
THIS_YEAR = None
# True only when ledger/governor_ai.json says live. Set in build() before any
# page renders, so the footer and the bills page link to /governor-ai/ only on
# the builds that publish it, and a build with the switch off is byte for byte
# the site it was before the tracker existed.
GOV_LIVE = False


def pretty_date(iso):
    """The house date form, and the same one the page's own JS already used.

    FIXED 2026-09-14, and it had been wrong in two separate ways since it was
    written. It emitted "September 13, 2026", which is the bare non-ordinal form
    brand.yaml lists under `bad` and caption_check hard-fails on a slide, and it
    kept the year on a date inside the run's own calendar year, which the owner
    ruled out on 2026-09-11. 358 dates on the published site carried the bare
    form, across the homepage, the archive cards, the docket entries, the topic
    pages and the source archive.

    The tell was that assets already shipped the correct rule. `longDate` in the
    docket's own inline JS (search for "does not need to be told the year twice")
    has taken the ordinal and dropped the current year all along, so the same
    page could print one date each way depending on whether Python or the
    browser wrote it. This is now that function, in Python, to the letter.
    """
    d = ddate.fromisoformat(iso)
    out = f"{MONTH_FULL[d.month - 1]} {ordinal(d.day)}"
    if THIS_YEAR is None or d.year != THIS_YEAR:
        out += f", {d.year}"
    return out


def pretty_date_year(iso):
    """pretty_date with the year always on it. For the one date that has to
    stand alone, an article's publication date: a reader arriving from a search
    a year on has no other way to tell when the story ran (SEO audit, December
    6th, 2026). Inside running copy the owner's 2026-09-11 rule still drops it."""
    d = ddate.fromisoformat(iso)
    return f"{MONTH_FULL[d.month - 1]} {ordinal(d.day)}, {d.year}"


def _alaska_offset(d):
    """UTC offset of America/Anchorage on date d, computed rather than read
    from tzdata so every builder gets the same answer. Daylight time runs from
    the second Sunday of March to the first Sunday of November."""
    def nth_sunday(month, n):
        first = ddate(d.year, month, 1)
        return first + timedelta(days=(6 - first.weekday()) % 7 + 7 * (n - 1))
    return "-08:00" if nth_sunday(3, 2) <= d < nth_sunday(11, 1) else "-09:00"


def edition_time(iso):
    """An article's datePublished, with its time and zone (SEO audit, December
    6th, 2026). A run records its date and no clock time, so this is the
    edition stamp, the moment the nightly routine starts work on that date's
    edition (06:05 UTC the next morning, which is the run date's evening in
    Anchorage). The article goes live within hours of it, never before."""
    d = ddate.fromisoformat(iso)
    off = _alaska_offset(d)
    hh = 6 + 24 - (8 if off == "-08:00" else 9)
    return f"{iso}T{hh:02d}:05:00{off}"


# ---------- pages ----------

def home_page(today, site_url, docket, runs, gas_series=(), gas_model=None,
              gas_figs=None):
    items, live, done, dated, live_sorted = docket
    n_open = db.open_count(live, today)
    # Read off dated[0] itself, not recomputed, because the title beside it is
    # dated[0]'s. One item, one lookup, no way for the pair to disagree.
    nearest = db.resolve(dated[0], today)["headline"] if dated else None
    latest = runs[0] if runs else None

    n_videos = video_count()
    stats = f"""<div class="statrow">
  <div class="stat"><div class="n" data-count="{len(runs)}">{len(runs):02d}</div><div class="l">ARTICLES WRITTEN</div></div>
  <div class="stat"><div class="n" id="vidstat" data-count="{n_videos}">{n_videos:02d}</div><div class="l">VIDEOS PUBLISHED</div></div>
  <div class="stat"><div class="n" data-count="{len(live) + len(done)}">{len(live) + len(done):02d}</div><div class="l">DECISIONS TRACKED</div></div>
  <div class="stat"><div class="n g" data-count="{n_open}">{n_open:02d}</div><div class="l">DOORS OPEN TO YOU</div></div>
</div>"""

    latest_html = ""
    if latest:
        cover = f"{RAW}/runs/{latest['date']}/slide-01.webp"
        latest_html = f"""<h2 data-reveal>Our Latest Article</h2>
<p class="sub" data-reveal>One verified Alaska and AI story a day, drawn as a swipeable carousel.</p>
<div class="latest" data-reveal>
  <a class="cover" href="archive/{latest['date']}/"><img src="{cover}" width="1080" height="1350" alt="{esc(latest['title'])} cover slide" loading="lazy"></a>
  <div>
    <div class="chip kind">{esc(pretty_date(latest['date'])).upper()} &middot; {latest['slides']} SLIDES</div>
    <h3>{esc(latest['title'])}</h3>
    <p>{esc(latest['hook'])}</p>
    <div class="ctarow"><a class="cta ghost" href="archive/{latest['date']}/">READ</a>
    <a class="cta ghost" href="archive/">STORIES</a></div>
  </div>
</div>"""

    # Open doors first, so this section can never show fewer doors than the
    # DOORS OPEN TO YOU stat directly above it claims.
    cards = "".join(db.card_html(it, today, prefix="docket/")
                    for it in db.home_cards(dated, today, 3))
    # Keep Gas Watch below the latest article when the docket moves up.
    # It renders empty when there is no verified reading.
    gas_strip = gw.home_strip(gas_series, gas_model, figs=gas_figs) if gas_model else ""
    closing = f"""<section class="home-docket" aria-labelledby="home-docket-title">
<h2 data-reveal id="home-docket-title"><a href="docket/">The docket</a></h2>
<p class="sub" data-reveal>Every AI infrastructure decision in Alaska, tracked daily with a source on
every fact. Gold means a door is open to the public right now.</p>
<div class="cards">{cards}</div>
<div class="ctarow" data-reveal><a class="cta gold" href="docket/">OPEN THE FULL DOCKET</a></div>
</section>"""

    # Our Latest Video: the skeleton is baked, the newest entry is pulled live
    # from videos/videos.json (owned by the video automation) so this section
    # always shows the freshest video with no rebuild needed. The mp4 only
    # loads when the section scrolls into view, and it autoplays muted there.
    video_html = """<div id="homevidsec" hidden>
<h2 data-reveal>Our Latest Video</h2>
<p class="sub" data-reveal>The newest video from the daily feed. Tap through for the whole
collection.</p>
<div class="latestvid" data-reveal>
  <div class="vidwrap" id="hvwrap"><video id="hv" muted playsinline loop preload="none"
  aria-label="The latest Alaska AI video"></video>
  <div class="hvplay" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></div>
  <div class="hvskip back" aria-hidden="true">
    <svg viewBox="0 0 24 24"><path d="M11 6v12L2 12l9-6Zm11 0v12l-9-6 9-6Z"/></svg><span>10s</span></div>
  <div class="hvskip fwd" aria-hidden="true">
    <svg viewBox="0 0 24 24"><path d="M13 6v12l9-6-9-6ZM2 6v12l9-6L2 6Z"/></svg><span>10s</span></div>
  <button class="hvdl" id="hvdl" type="button" aria-label="Download this video">
    <svg viewBox="0 0 24 24"><path d="M12 4v11m0 0-4-4m4 4 4-4M5 14v5a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-5"/></svg>
  </button>
  <button class="vsound" id="hvsound" type="button" aria-label="Toggle sound">TAP FOR SOUND</button>
  <div class="hvprog" id="hvprog" aria-hidden="true"><i></i><b class="hvknob"></b></div></div>
  <div>
    <div class="chip kind" id="hvdate"></div>
    <h3 id="hvtitle"></h3>
    <p id="hvcap"></p>
    <div class="ctarow"><a class="cta gold" href="videos/">EVERY VIDEO</a></div>
  </div>
</div>
</div>
<script>
(function(){
var sec=document.getElementById('homevidsec');if(!sec||!window.fetch)return;
fetch('videos/videos.json').then(function(r){return r.json()}).then(function(m){
  var base=m.media_base||'';
  var vs=(m.videos||[]).filter(function(v){return v&&v.video});
  /* THE VIDEO COUNTER SELF-CORRECTS (2026-08-05). video_count() reads the feed
     at BUILD time, but docs/videos/videos.json is appended to by publish_feed.py
     in the alaska-ai-weekly repo on its own schedule, so a video landing after
     today's build leaves the homepage stat one behind until the next one. That
     is exactly what happened on 2026-08-05: the build read 33 and the 34th
     video landed hours later. The number is re-read here from the same fetch
     this section already makes, so the page is right whenever it is loaded.
     The server-rendered number stays as the no-JS fallback. */
  var st=document.getElementById('vidstat');
  if(st&&vs.length){
    var n=vs.length;
    st.setAttribute('data-count',String(n));
    if(!st.dataset.counted)st.textContent=(n<10?'0':'')+n;
  }
  if(!vs.length)return;
  var v=vs[0];
  var abs=function(u){return /^https?:\\/\\//.test(u)?u:base+u};
  var el=document.getElementById('hv');
  if(v.poster)el.poster=abs(v.poster);
  el.dataset.src=abs(v.video_mobile||v.video);
  document.getElementById('hvtitle').textContent=v.title||'';
  document.getElementById('hvcap').textContent=v.caption||'';
  var d=document.getElementById('hvdate');
  try{d.textContent=new Date(v.date+'T12:00:00').toLocaleDateString('en-US',
    {month:'long',day:'numeric',year:'numeric'}).toUpperCase()+' \\u00b7 ON VIDEO'}
  catch(e){d.textContent=(v.date||'').toUpperCase()}
  sec.hidden=false;
  /* Scrolling away pauses, but that is the observer's doing and not the
     reader's, so it must not raise the scrubber. Only a deliberate pause
     sets .paused on the wrap. */
  var wrap=document.getElementById('hvwrap');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting){if(!el.getAttribute('src'))el.src=el.dataset.src;
      if(!wrap.classList.contains('paused'))el.play().catch(function(){});}
    else el.pause();
  })},{threshold:0.3});
  io.observe(el);
  var sb=document.getElementById('hvsound');
  var toggle=function(){
    el.muted=!el.muted;
    sb.textContent=el.muted?'TAP FOR SOUND':'MUTE';
    sb.classList.toggle('on',!el.muted);
    if(!el.getAttribute('src'))el.src=el.dataset.src;
    if(!wrap.classList.contains('paused'))el.play().catch(function(){});
  };
  sb.addEventListener('click',toggle);

  /* Same transport as the videos feed. Tapping the video used to toggle
     SOUND here; it now plays and pauses, matching the feed, because a
     scrubber that appears on pause is unreachable without a pause. The sound
     pill right under it is the sound control and says so. */
  var prog=document.getElementById('hvprog');
  var knob=prog.querySelector('.hvknob');
  var fill=prog.querySelector('i');
  var SKIP=10;
  var paint=function(f){fill.style.transform='scaleX('+f+')';knob.style.left=(f*100)+'%';};
  var flash=function(dir){
    var g=wrap.querySelector(dir>0?'.hvskip.fwd':'.hvskip.back');
    g.classList.add('on');clearTimeout(g._t);
    g._t=setTimeout(function(){g.classList.remove('on')},420);
  };
  var nudge=function(secs){
    if(!isFinite(el.duration)||!el.duration)return;
    el.currentTime=Math.max(0,Math.min(el.duration,el.currentTime+secs));
    paint(el.currentTime/el.duration);flash(secs);
  };
  var playIt=function(){
    wrap.classList.remove('paused');
    if(!el.getAttribute('src'))el.src=el.dataset.src;
    el.play().catch(function(){});
  };
  var pauseIt=function(){el.pause();wrap.classList.add('paused');};
  var tapT=0,tapWasPlaying=false;
  el.addEventListener('click',function(e){
    var r=el.getBoundingClientRect();
    var rel=(e.clientX-r.left)/r.width;
    var zone=rel<0.35?-1:(rel>0.65?1:0);
    var now=Date.now();
    /* Second tap on the same side inside 320ms undoes the play/pause the
       first one did, then seeks. Undoing keeps a single tap instant. */
    if(zone&&now-tapT<320){
      if(tapWasPlaying)playIt();else pauseIt();
      nudge(zone*SKIP);tapT=0;return;
    }
    tapT=now;tapWasPlaying=!el.paused;
    if(el.paused)playIt();else pauseIt();
  });
  var tick=function(){if(el.duration)paint(el.currentTime/el.duration);};
  el.addEventListener('timeupdate',tick);
  /* The drag is held by pointer id and moves are listened for on window, so a
     thumb that rolls off the strip keeps scrubbing instead of dropping the
     gesture. Painting is one transform and runs on every move; assigning
     currentTime kicks a decoder seek and pointermove fires far faster than a
     phone serves those, so the seek is coalesced to one per frame and the
     release lands the exact position. */
  var dragId=null,pendingF=-1,seekRaf=0;
  var fracAt=function(clientX){
    var r=prog.getBoundingClientRect();
    return Math.min(1,Math.max(0,(clientX-r.left)/r.width));
  };
  var commitSeek=function(){
    seekRaf=0;
    if(dragId===null||pendingF<0)return;
    if(!isFinite(el.duration)||!el.duration)return;
    el.currentTime=pendingF*el.duration;
  };
  var scrub=function(clientX){
    var f=fracAt(clientX);paint(f);pendingF=f;
    if(!seekRaf)seekRaf=requestAnimationFrame(commitSeek);
  };
  prog.addEventListener('pointerdown',function(e){
    if(dragId!==null)return;
    dragId=e.pointerId;
    wrap.classList.add('scrubbing');
    try{prog.setPointerCapture(e.pointerId)}catch(_){}
    scrub(e.clientX);e.preventDefault();
  });
  window.addEventListener('pointermove',function(e){
    if(dragId===null||e.pointerId!==dragId)return;
    scrub(e.clientX);e.preventDefault();
  },{passive:false});
  var endScrub=function(e){
    if(dragId===null||e.pointerId!==dragId)return;
    var f=fracAt(e.clientX);
    if(isFinite(el.duration)&&el.duration)el.currentTime=f*el.duration;
    paint(f);
    wrap.classList.remove('scrubbing');
    try{prog.releasePointerCapture(dragId)}catch(_){}
    if(seekRaf){cancelAnimationFrame(seekRaf);seekRaf=0}
    dragId=null;pendingF=-1;
  };
  window.addEventListener('pointerup',endScrub);
  window.addEventListener('pointercancel',endScrub);

  /* Download. Blob first, because the download attribute is ignored
     cross-origin and a plain link would navigate to the mp4 instead of
     saving it. Resolve before checking the scheme so a relative media_base
     still works and javascript: still cannot reach an href. */
  var dl=document.getElementById('hvdl');
  dl.addEventListener('click',function(){
    var raw=el.dataset.src;
    if(!raw||dl.classList.contains('busy'))return;
    var u;try{u=new URL(raw,location.href)}catch(_){return}
    if(u.protocol!=='http:'&&u.protocol!=='https:')return;
    var href=u.href;
    var nm=(String(v.id||'').replace(/[^a-z0-9_-]/gi,'')||'alaska-ai-video')+'.mp4';
    var save=function(h){
      var a=document.createElement('a');
      a.href=h;a.download=nm;a.rel='noopener';
      document.body.appendChild(a);a.click();a.remove();
    };
    dl.classList.add('busy');
    fetch(href).then(function(r){return r.ok?r.blob():Promise.reject(0)}).then(function(b){
      var o=URL.createObjectURL(b);save(o);
      setTimeout(function(){URL.revokeObjectURL(o)},60000);
      dl.classList.remove('busy');dl.classList.add('toast');
      setTimeout(function(){dl.classList.remove('toast')},1400);
    }).catch(function(){dl.classList.remove('busy');save(href)});
  });
}).catch(function(){});
})();
</script>"""

    # The beats, on the front page.
    #
    # The home page linked to the docket, the articles and the videos, and to no
    # beat page at all, so the seven pages that answer a question somebody
    # actually types ("Alaska data centers", "Alaska AI policy") were reachable
    # only from a nav menu and from each other. They are the pages most likely
    # to be a stranger's first contact with this publication, and the front page
    # was not pointing at them.
    beats = "".join(
        f"""<a class="deck" href="topics/{t['slug']}/" data-reveal>
  <div class="meta"><h3>{esc(t.get('h1') or t['title'])}</h3>
  <p class="sub" style="margin-top:8px">{esc(t['blurb'])}</p></div>
</a>""" for t in TOPICS)
    beats_html = f"""<h2 data-reveal><a href="topics/">What Alaska AI covers</a></h2>
<p class="sub" data-reveal>Seven standing beats, tracked every day. Each one keeps its
own page whether or not it made news this week, with the decisions on it, who decides
them, and whether the public still has a way in.</p>
<div class="decks">{beats}</div>"""

    n_src = source_doc_count(items)

    what_html = f"""<section class="editorial-row home-intro" data-reveal>
<div><h2>What this is</h2>
<p class="prose">Alaska AI is a daily publication on Alaska and artificial
intelligence, and an AI studio. Our Docket tracks {len(live) + len(done)} decisions with
{n_src} source documents, published as
<a class="proselink" href="data/">open data under CC BY 4.0</a>. For
<a class="proselink" href="services/">Alaska businesses</a>, our flagship agentic operating
system brings 1 to 1000 AI agents together to automate every
possible aspect of the business.</p></div>
<img class="editorial-art" src="editorial/northern-ridgeline-v1.webp"
width="960" height="480" alt="" aria-hidden="true" loading="lazy" decoding="async">
</section>"""

    next_line = ""
    if nearest and dated:
        next_line = (f"Next on the docket is {esc(dated[0]['title'])}, "
                     f"{esc(pretty_date(nearest['date']))}. ")
    body = f"""<div class="hero heroanim">
{news_headlines.markup(today.isoformat())}
<h1>Alaska <em>AI news</em></h1>
<p class="tag">Every AI decision in Alaska and the source behind it.</p>
{home_ask_html(len(live) + len(done), today)}
<div class="ctarow">
  <a class="cta gold" href="docket/">DOCKET</a>
  <a class="cta ghost" href="archive/">ARTICLES</a>
  <a class="cta ghost" href="videos/">VIDEOS</a>
  <a class="cta ghost" href="subscribe/">GET ALERTS</a>
</div>
<p class="sub herosub">One email when Alaskans can still weigh in on an AI decision. Free.</p>
{subscribe_form("bd-email-hero")}
{stats}
</div>
{closing}
{video_html}
{latest_html}
{gas_strip}
{beats_html}
{what_html}
{subscribe_html()}
{scan_html()}
<div class="about-line" data-reveal><p>{next_line}All sources verified against claims.</p></div>"""
    ld = {"@context": "https://schema.org", "@graph": [
        org_ld(site_url),
        {"@type": "WebSite", "url": f"{site_url}/", "name": "Alaska AI",
         "alternateName": "Alaska AI HQ",
         "publisher": {"@id": org_id(site_url)}}]}
    return page("Alaska AI - Daily Alaska AI News, Bills and Data Centers",
                "Daily verified Alaska AI news from Anchorage. Every AI bill in the "
                "Legislature, every proposed data center, the state's own AI buying, "
                "and AI consulting for Alaska businesses.", body, "", "home", today, site_url, "",
                ld=ld, extra_css=(gw.GW_CSS if gas_strip else "") + HOMEASK_CSS + HOME_DOCKET_CSS + news_headlines.styles(),
                extra_js=ASK_COMMON_JS + HOMEASK_JS)


def docket_page(today, site_url, docket):
    items, live, done, dated, live_sorted = docket
    svg, mapcap = db.map_svg(live_sorted + done, today)
    # Layer toggles, done with real checkboxes and real labels rather than
    # script. Every checkbox has to come BEFORE the svg in the markup, because
    # the whole mechanism is the sibling combinator. The grid carries `checked`
    # so it is on by default; the other two start off, so the map a reader
    # meets is still mostly pins. Works with the keyboard, works with JS off.
    LAYER_UI = [
        ("grid", "GRID", True,
         "Transmission at 69 kV and up. The raw state layer is 93 percent local "
         "distribution from one utility, so it is cut at the transmission floor."),
        ("gen", "GENERATION", False,
         "Power plants of 20 MW and up. That is 31 of Alaska's 152 plants but 78 "
         "percent of its capacity. Circle area is nameplate megawatts."),
        ("taps", "PIPELINE", False,
         "The Trans Alaska Pipeline System. Gas lines are left out, being 96 "
         "percent sub-kilometre distribution with nothing to sort them by."),
    ]
    # The status filter, same mechanism. All three start on, so the map a
    # reader meets shows every decision and the filter is something they reach
    # for rather than something they have to undo.
    FILTERS = [("open", "OPEN"), ("indirect", "INDIRECT"), ("closed", "CLOSED")]
    have = db.available_layers()
    ui = [row for row in LAYER_UI if row[0] in have]
    layerbox = "".join(
        '<input class="lyrbox" type="checkbox" id="lyr-%s"%s>' % (k, " checked" if on else "")
        for k, _, on, _ in ui)
    layerbox += "".join('<input class="lyrbox" type="checkbox" id="f-%s" checked>' % k
                        for k, _ in FILTERS)
    chips = "".join(
        '<label for="lyr-%s"><span class="sw"></span>%s</label>' % (k, lab)
        for k, lab, _, _ in ui)
    fchips = "".join(
        '<label for="f-%s"><span class="sw"></span>%s</label>' % (k, lab)
        for k, lab in FILTERS)
    notes = "".join('<span class="lyrnote n-%s">%s</span>' % (k, note)
                    for k, _, _, note in ui)
    layerbar = ('<div class="lyrbar">'
                '<div class="lyrchips">%s'
                '<span class="mapzoomctl" hidden id="mapzoomctl">'
                '<button type="button" id="mapout" aria-label="Zoom the map out">-</button>'
                '<button type="button" id="mapin" aria-label="Zoom the map in">+</button>'
                '<button type="button" class="mapreset" id="mapreset">FIT ALASKA</button>'
                '</span>'
                '</div>'
                '<div class="lyrchips lyrfilters">%s</div>'
                '<div class="lyrnotes">%s</div></div>' % (chips, fchips, notes))
    n_open = db.open_count(live, today)
    nearest = db.resolve(dated[0], today)["headline"] if dated else None
    cards = "".join(db.card_html(it, today) for it in dated[:6])
    live_html = "".join(db.item_html(it, today, n) for n, it in enumerate(live_sorted, 1))
    done_html = "".join(db.item_html(it, today, n) for n, it in enumerate(done, len(live_sorted) + 1))
    stats = f"""<div class="statrow">
  <div class="stat"><div class="n">{len(live) + len(done):02d}</div><div class="l">DECISIONS TRACKED</div></div>
  <div class="stat"><div class="n g">{n_open:02d}</div><div class="l">OPEN TO THE PUBLIC</div></div>
  {f'<div class="stat"><div class="n">{db.mon_day(nearest["date"])}</div><div class="l">NEXT DATE</div></div>' if nearest else ''}
</div>"""
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>The Alaska AI <em>Docket</em></h1>
<p class="tag">Every AI infrastructure decision in Alaska, tracked daily. Who decides,
when it lands, and whether the public gets a say. Sources on every item.</p>
{stats}
{ask_html(today)}
{feedback_dialog()}
</div>
<div class="maphero">{layerbox}{svg}{layerbar}<div class="mapcap">{mapcap}</div></div>
<h2>Closing soon</h2>
<p class="sub">The nearest deadlines and votes. A pulsing pin on the map means a public
comment window is open right now.</p>
<div class="cards">{cards}</div>
<h2>The docket</h2>
<p class="sub">Access reads OPEN when a formal public comment or testimony path exists today,
INDIRECT when an elected or member-accountable body decides, CLOSED when the evaluation is private.</p>
{live_html}
{'<h2>Decided</h2>' + done_html if done_html else ''}
{subscribe_html()}
<div class="about-line" data-reveal><p>All sources verified against claims.
The data behind this page is public at <a href="../docket.json" style="color:var(--blue);text-decoration:none">docket.json</a>.</p>
<p>Alaska AI keeps this docket current with the same kind of autonomous system it
builds for Alaska businesses.</p>
<div class="ctarow" style="margin-top:20px"><a class="cta ghost" href="../services/">WHAT WE BUILD</a></div></div>"""
    ld = docket_dataset_ld(today, site_url, items)
    return page("The Alaska AI Docket - AI Infrastructure Decisions in Alaska",
                "Every AI infrastructure decision in Alaska, tracked daily. Who decides, "
                "when it lands, and whether the public gets a say. Sources on every item.",
                body, "../", "docket", today, site_url, "docket/",
                og_image="og-docket.png", ld=ld,
                crumbs=[("Alaska AI", ""), ("Docket", "docket/")],
                # The map's styling and its pan and zoom ride on this page only,
                # and so does the ask box. Both are appended rather than
                # replaced so neither can quietly drop the other.
                # The query box is always on. It answers from the index inside the
                # page, so it needs no endpoint and no key; ASK_ENDPOINT only adds
                # the archive lane underneath it.
                extra_css=MAP_CSS + ASK_CSS,
                extra_js=MAP_JS + ASK_COMMON_JS + ASK_JS)


def archive_page(today, site_url, runs):
    # The daily decks and the agency story lane's decks, one list, newest first.
    # A lane story lives at agency-ai/stories/<edition>/ with its slides under
    # stories/, so its card points there (scripts/agency_story.py).
    cards = [(r["date"], 1, f"""<a class="deck" href="{r['date']}/" data-reveal data-filter-item>
  <img src="{RAW}/runs/{r['date']}/slide-01.webp" width="1080" height="1350" alt="{esc(r['title'])} cover" loading="lazy">
  <div class="meta"><h3>{esc(r['title'])}</h3>
  <div class="who">{esc(pretty_date(r['date'])).upper()} &middot; {r['slides']} SLIDES</div></div>
</a>""") for r in runs]
    for st in ab.lane_stories():
        head = house(st["headline"])
        cards.append((st.get("published", ""), 0, f"""<a class="deck" href="../agency-ai/stories/{st['edition_id']}/" data-reveal data-filter-item>
  <img src="{RAW}/stories/{st['edition_id']}/slide-01.webp" width="1080" height="1350" alt="{esc(head)} cover" loading="lazy">
  <div class="meta"><h3>{esc(head)}</h3>
  <div class="who">{esc(pretty_date(st.get('published', ''))).upper()} &middot; AGENCY AI &middot; {int(st.get('slides') or 0)} SLIDES</div></div>
</a>"""))
    cards.sort(key=lambda c: (c[0], c[1]), reverse=True)
    decks = "".join(c[2] for c in cards)
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>The <em>articles</em></h1>
<p class="tag">One verified Alaska and AI story at a time. Newest first.</p>
</div>
<h2 class="vh">Every deck</h2>
<div class="collection-filter" data-filter-root data-filter-singular="ARTICLE"
data-filter-plural="ARTICLES">
  <div class="findbar" style="margin-top:44px">
    <label class="findlabel" for="article-find">FIND AN ARTICLE</label>
    <div class="findfield"><input id="article-find" type="search" data-filter-input
    aria-controls="article-list" autocomplete="off" spellcheck="false"
    placeholder="Title, subject, or date"><button class="findclear" type="button"
    data-filter-clear aria-label="Clear article search" hidden>&times;</button></div>
    <p class="findstatus" data-filter-status aria-live="polite">{len(cards)} ARTICLES</p>
  </div>
  <p class="findempty" data-filter-empty hidden>No published article matches that search.</p>
  <div class="deckgrid" id="article-list">{decks}</div>
</div>
<div class="about-line" data-reveal><p>Every article here is researched, drawn and
shipped by the studio's own autonomous system. It builds the same kind of thing for
Alaska businesses.</p>
<div class="ctarow" style="margin-top:20px"><a class="cta ghost" href="../services/">WHAT WE BUILD</a></div></div>"""
    return page("Alaska AI Articles - Daily Verified Alaska and AI Stories",
                "Every carousel Alaska AI has published. One verified story a day on "
                "Alaska and AI, drawn as bespoke data art.",
                body, "../", "articles", today, site_url, "archive/",
                crumbs=[("Alaska AI", ""), ("Articles", "archive/")])


CHEV_L = ('<svg viewBox="0 0 16 16" fill="none" aria-hidden="true">'
          '<path d="M10.5 2.5 5 8l5.5 5.5" stroke="currentColor" stroke-width="1.8" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHEV_R = ('<svg viewBox="0 0 16 16" fill="none" aria-hidden="true">'
          '<path d="M5.5 2.5 11 8l-5.5 5.5" stroke="currentColor" stroke-width="1.8" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = ('<svg viewBox="0 0 16 16" fill="none" aria-hidden="true">'
         '<path d="M3.5 3.5l9 9M12.5 3.5l-9 9" stroke="currentColor" stroke-width="1.8" '
         'stroke-linecap="round"/></svg>')


# The reuse grant, stated once and referenced everywhere the data is offered.
# An open dataset nobody is told they may use does not get used.
DATA_LICENSE = "https://creativecommons.org/licenses/by/4.0/"
DATA_LICENSE_LABEL = "CC BY 4.0"

# Bump the MINOR when a field is added, the MAJOR only when one changes meaning
# or disappears, so a consumer can pin on it and know what a bump costs them.
DOCKET_SCHEMA_VERSION = "1.0"

# What every field means, published WITH the data. A schema that lives only in
# a maintainer's head is not a contract, and this is the file an answer engine
# reads to understand what it is quoting.
DOCKET_FIELD_DOCS = {
    "id": "Stable kebab-case identifier. Never reused, never renamed.",
    "url": "Canonical page for this decision on alaskaaihq.com.",
    "title": "Plain-language headline for the decision.",
    "kind": "What kind of decision this is. See enums.kind.",
    "status": "Where the decision stands today. See enums.status.",
    "decider": "The body that says yes or no.",
    "public_access": ("Whether the public has a formal way in RIGHT NOW. open "
                      "means a comment or testimony path exists today, indirect "
                      "means an elected or member-accountable body decides, "
                      "closed means the evaluation is private."),
    "access_note": "One or two sentences on how a member of the public reaches this.",
    "summary": "One or two verified sentences describing the decision.",
    "key_dates": ("Dated milestones. Each carries a kind, which is its ROLE, and "
                  "roles are not interchangeable. deadline is a date the READER "
                  "must act by. vote is a body voting, often a different body "
                  "than the decider. decision is the deciding body ruling. "
                  "milestone is context. Only a deadline is ever a reader's "
                  "call-to-action date."),
    "location": "Place name with longitude and latitude in WGS84 degrees.",
    "sources": ("Every document a fact here was checked against, with the outlet "
                "and the date. Primary sources preferred. Nothing enters this "
                "dataset on rumour."),
    "first_seen": "Date this decision entered the docket (America/Anchorage).",
    "last_updated": "Date a human or the routine last re-verified it against a source.",
    "history": ("One dated line per material change, oldest first. This is the "
                "audit trail for how the decision moved."),
}


def docket_dataset_ld(today, site_url, items):
    """The Dataset node, carrying the fields a dataset catalogue actually indexes.

    The previous version had a name, a description, one distribution and nothing
    else, which is well under the bar Google Dataset Search and friends look
    for: no license (so a machine cannot tell reuse is allowed), no temporal or
    spatial coverage, no variableMeasured (so nothing describes what a row
    holds), no keywords. Those omissions are the difference between a page that
    happens to link JSON and a dataset that gets found and cited."""
    return {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "@id": f"{site_url}/docket/#dataset",
        "name": "The Alaska AI Docket",
        "alternateName": "Alaska AI infrastructure decisions",
        "description": ("Every AI-infrastructure decision in Alaska. Land leases, "
                        "public comment windows, utility votes, legislation and "
                        "federal solicitations, with the deciding body, the dates "
                        "that matter, whether the public has a formal way in, and "
                        "a fetched primary source for every fact. Maintained daily."),
        "url": f"{site_url}/docket/",
        "sameAs": f"{site_url}/data/",
        "dateModified": max([it["last_updated"] for it in items] or [today.isoformat()]),
        "datePublished": min([it["first_seen"] for it in items] or [today.isoformat()]),
        "creator": org_ref(site_url),
        "publisher": org_ref(site_url),
        "maintainer": org_ref(site_url),
        "license": DATA_LICENSE,
        "isAccessibleForFree": True,
        "version": DOCKET_SCHEMA_VERSION,
        "inLanguage": "en-US",
        "creativeWorkStatus": "Published",
        "keywords": ["Alaska", "artificial intelligence", "data centers",
                     "AI infrastructure", "public comment", "land use",
                     "electric utilities", "Railbelt", "permitting",
                     "government decisions", "open data"],
        "spatialCoverage": {"@type": "Place", "name": "Alaska, United States",
                            "geo": {"@type": "GeoShape", "box": "51.2 -179.1 71.4 -129.9"}},
        "temporalCoverage": docket_temporal(items),
        "measurementTechnique": ("Each decision is recorded from a fetched primary "
                                 "source and re-verified on a daily routine; every "
                                 "material change is appended to a dated history."),
        "variableMeasured": [{"@type": "PropertyValue", "name": k, "description": v}
                             for k, v in DOCKET_FIELD_DOCS.items()],
        "distribution": [
            {"@type": "DataDownload", "name": "The docket as JSON",
             "encodingFormat": "application/json",
             "contentUrl": f"{site_url}/docket.json"},
            {"@type": "DataDownload", "name": "Docket changes as RSS",
             "encodingFormat": "application/rss+xml",
             "contentUrl": f"{site_url}/docket/feed.xml"},
        ],
        "includedInDataCatalog": {"@type": "DataCatalog", "name": "Alaska AI open data",
                                  "url": f"{site_url}/data/"},
        # Each part is itself a Dataset to Google, so it needs a description
        # (Search Console marked all of them invalid without one, Nov 30) and
        # takes the license and creator the parent already carries.
        "hasPart": [{"@type": "Dataset", "name": it["title"],
                     "description": it["summary"],
                     "url": f"{site_url}/docket/{it['id']}/",
                     "dateModified": it["last_updated"],
                     "creator": org_ref(site_url),
                     "license": DATA_LICENSE} for it in items],
    }


def docket_temporal(items):
    """ISO 8601 interval covering the dataset, from the earliest date any item
    records to the latest. Real coverage, computed, not asserted."""
    ds = [d["date"] for it in items for d in it.get("key_dates", [])]
    ds += [it["first_seen"] for it in items] + [it["last_updated"] for it in items]
    ds = sorted(d for d in ds if d)
    return f"{ds[0]}/{ds[-1]}" if ds else ""


def _norm_url(u):
    return (u or "").split("#")[0].rstrip("/").lower()


def decision_decks(it, runs):
    """Articles that verified a claim against one of this decision's own source
    documents.

    A FACTUAL relation, not a keyword guess. Matching decks by shared words
    would put unrelated stories on a decision page the way two Alaska stories
    share 'north slope', so the join is on the exact source URL: this article
    and this decision rest on the same document. Newest first."""
    durls = {_norm_url(s["url"]) for s in it.get("sources", [])}
    out = []
    for r in runs:
        curls = {_norm_url(c.get("source_url")) for c in (r.get("claims") or {}).values()}
        if durls & curls:
            out.append(r)
    return sorted(out, key=lambda r: r["date"], reverse=True)



# Related stories (owner, December 6th, 2026). "We have to be on the first page
# of Google." Every article page links to three other Alaska AI articles on the
# same subject, so a reader who lands on one story has somewhere to go next and
# a crawler finds every story through the stories around it. Before this, an
# article linked only to its beat pages and the archive index, so a deck from
# July sat four clicks deep with nothing on the site pointing at it.
#
# Relatedness is computed from what each deck is about and never by hand: the
# named entities and keywords its ledger entry records, the beats it is on, the
# documents its claims were checked against, and the distinctive words of its
# headlines. Ties go to the nearest date, so a story's neighbours stay current.
# Every page always gets three, because an empty block is worse than none.
RELATED_N = 3
RELATED_CAP = 6
_REL_STOP = set("""a an and are as at be been but by for from has have in into is it its of
on or that the their this to was were will with who what when where which how why than
then they them about after over under more most new alaska alaskan alaskans ai state""".split())


def _rel_words(text):
    return {w for w in re.findall(r"[a-z0-9][a-z0-9'-]{2,}", (text or "").lower())
            if w not in _REL_STOP}


def related_stories(runs, topics_ledger, beats_for_run, n=RELATED_N):
    """For each run date, the n most related other runs, best first."""
    ledger = {}
    for e in (topics_ledger or {}).get("entries", []):
        d = e.get("run_date")
        if d:
            ledger[d] = e
    prof = {}
    for r in runs:
        e = ledger.get(r["date"], {})
        words = _rel_words(" ".join([r["title"], r.get("search_title") or "",
                                     r.get("hook") or "",
                                     " ".join(t.lstrip("#") for t in (r.get("hashtags") or []))]))
        prof[r["date"]] = {
            "ent": {x.strip().lower() for x in (e.get("entities") or []) if x and x.strip()},
            "kw": {x.strip().lower() for x in (e.get("keywords") or []) if x and x.strip()},
            "beats": {t["slug"] for t in beats_for_run.get(r["date"], [])},
            "src": {_norm_url(c.get("source_url"))
                    for c in (r.get("claims") or {}).values() if c.get("source_url")},
            "words": words,
        }
    df = {}
    for p in prof.values():
        for w in p["words"]:
            df[w] = df.get(w, 0) + 1
    total = max(len(prof), 1)

    def idf(w):
        return math.log((1 + total) / (1 + df.get(w, 0))) + 1

    def score(a, b):
        s = 5.0 * len(a["ent"] & b["ent"]) + 2.0 * len(a["kw"] & b["kw"])
        s += 3.0 * len(a["beats"] & b["beats"])
        if a["src"] & b["src"]:
            s += 4.0
        s += sum(idf(w) for w in a["words"] & b["words"]) / 2.0
        return s

    def days(a, b):
        try:
            return abs((ddate.fromisoformat(a) - ddate.fromisoformat(b)).days)
        except ValueError:
            return 10 ** 6

    # No story becomes everybody's neighbour. Once a story is already linked
    # from RELATED_CAP pages it gives way to the next best, so the links spread
    # across the archive instead of piling onto the same few decks and leaving
    # older stories with nothing pointing at them. Newest pages pick first.
    inbound, out = {}, {}
    for r in sorted(runs, key=lambda x: x["date"], reverse=True):
        me = prof[r["date"]]
        ranked = sorted((o for o in runs if o["date"] != r["date"]),
                        key=lambda o: (-score(me, prof[o["date"]]),
                                       days(r["date"], o["date"]), o["date"]))
        pick = [o for o in ranked if inbound.get(o["date"], 0) < RELATED_CAP][:n]
        pick += [o for o in ranked if o not in pick][:n - len(pick)]
        for o in pick:
            inbound[o["date"]] = inbound.get(o["date"], 0) + 1
        out[r["date"]] = pick
    # Then every story gets at least one page pointing at it. A story nothing
    # chose takes the last slot on the page it is most related to, where that
    # slot's story is linked from somewhere else as well.
    for o in sorted(runs, key=lambda x: x["date"], reverse=True):
        if inbound.get(o["date"]) or len(runs) <= n:
            continue
        mine = prof[o["date"]]
        hosts = sorted((r for r in runs if r["date"] != o["date"] and out[r["date"]]
                        and inbound.get(out[r["date"]][-1]["date"], 0) > 1
                        and o not in out[r["date"]]),
                       key=lambda r: (-score(mine, prof[r["date"]]),
                                      days(r["date"], o["date"]), r["date"]))
        if hosts:
            host = out[hosts[0]["date"]]
            inbound[host[-1]["date"]] -= 1
            host[-1] = o
            inbound[o["date"]] = 1
    return out


def related_block(rel, prefix):
    """The three related stories as article cards, or nothing."""
    if not rel:
        return ""
    rows = "".join(
        f'<a class="deck" href="{prefix}archive/{o["date"]}/" data-reveal>'
        f'<div class="meta"><h3>{esc(o["title"])}</h3>'
        f'<div class="who">{esc(pretty_date(o["date"])).upper()}</div></div></a>'
        for o in rel)
    return (f'\n<h2 data-reveal>Related stories</h2>\n'
            f'<div class="decks related" data-reveal>{rows}</div>')


def beat_line(beats, prefix, lead):
    """Which standing beats a page belongs to, as links. Empty when none match,
    because an empty beat line is worse than no beat line."""
    if not beats:
        return ""
    links = " &middot; ".join(
        f'<a class="proselink" href="{prefix}topics/{t["slug"]}/">'
        f'{esc(t.get("h1") or t["title"])}</a>' for t in beats)
    return (f'\n<h2 data-reveal>Beats</h2>\n<p class="prose" data-reveal>{lead} '
            f'{links}. Each beat page keeps every decision and every article on '
            f'that subject in one place.</p>')


def decision_qa(it, today):
    """The questions this record answers about ONE decision, with the answers,
    rendered into the decision's own page.

    WHY THE ANSWERS ARE HERE AND NOT ONLY IN THE BOX. The ask box resolves a
    question in the reader's browser, which is what makes it instant and what
    makes it unreadable to anything that does not run script. An answer engine
    fetching this page would find an empty search field and none of the
    answers behind it, on a record people increasingly reach through exactly
    those systems.

    So the answers are written into the page too. Same wording, same source,
    checked against the live box in CI. It costs no new URL, because every one
    of these sits on a page that already exists and already carries the
    sources and the history behind the answer.
    """
    data = ask_answers.build(today)
    by_id = {r["id"]: r for r in data["index"]}
    row = by_id.get(it["id"])
    if not row:
        return "", None
    qa = ask_answers.decision_answers(row, data["q"], by_id, data["facets"], today)
    if not qa:
        return "", None
    blocks = "".join(
        '<details class="dqa" data-kind="%s"><summary><b>%s</b></summary>'
        '<div class="dqa-a"><span class="dqa-k">%s</span><p>%s</p></div></details>'
        % (esc(a["kind"]), esc(a["q"]), esc(a["kick"]), esc(a["lead"]))
        for a in qa)
    html = (
        '<h2 data-reveal>Questions about this decision</h2>'
        '<p class="sub" data-reveal>Answered from this record, rebuilt every day. '
        'The same answers come back instantly from the box on the docket page, '
        'where you can ask about anything else on it.</p>'
        '<div class="dqawrap" data-reveal>%s</div>' % blocks)
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": a["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": a["lead"]}}
                       for a in qa],
    }
    return html, ld


def window_open_date(it):
    """The date the comment record actually OPENED, or None when the ledger
    never named one.

    A docket item's `first_seen` is the day this tracker started watching a
    decision, which is not the day anybody could comment on it. Publishing it
    as an Event's startDate told structured-data consumers that DeepGreen's
    comment period began on August 21st, when FERC did not open the record
    until its September 4th notice: fourteen days of window that never existed.

    The opening is a milestone in the item's own key_dates, and the honest one
    is the LATEST milestone at or before the deadline that reads as an opening,
    because an item accumulates milestones and only one of them starts a clock.
    Returns None rather than guessing, and the caller falls back to first_seen,
    which is at least a date the record vouches for.
    """
    OPENS = re.compile(r"\b(accept\w*|open\w*|publish\w*|notice|issued?)\b", re.I)
    ends = [d["date"] for d in it.get("key_dates", []) if d["kind"] in ("deadline", "vote")]
    cut = min(ends) if ends else None
    cands = [d["date"] for d in it.get("key_dates", [])
             if d["kind"] == "milestone" and OPENS.search(d.get("label", ""))
             and (cut is None or d["date"] <= cut)]
    return max(cands) if cands else None


def decision_page(today, site_url, it, runs, beats=()):
    """One canonical page per tracked decision.

    The docket was a single page with #anchors, so a decision had no URL of its
    own: nothing for an answer engine to cite, no title, no lastmod, no
    structured data of its own. This is that page. Every date on it comes from
    db.resolve(), the one resolver every docket surface reads, so this cannot
    drift from the docket page (rule 5 of the date-roles work)."""
    r = db.resolve(it, today)
    prefix = "../../"
    access_label = db.ACCESS_LABEL[r["access"]]
    kind_label = db.KIND_LABEL[it["kind"]].upper()
    canonical = f"{site_url}/docket/{it['id']}/"

    chip = db.chip_html(r)
    # Rule 6 (2026-08-25): the verb and the date word come from the item, via
    # the one implementation in docket_build. This string used to be written
    # out twice, here and there, so "COMMENT NOW" was wrong in two files at
    # once for the item whose open room is a hearing rather than a comment box.
    act = db.cta_html(it, r, esc, db.mon_day, "gold")

    # Sources, all of them, with the primary ones marked. The docket page shows
    # outlet names inline; this page is the record, so it shows the documents.
    srcs = "".join(
        f'<li><p><a class="proselink" href="{esc(s["url"])}" rel="noopener">'
        f'{esc(house(s.get("outlet")) or "source")}</a></p>'
        f'<div class="cmeta"><span class="d">{esc(s.get("date", ""))}</span></div></li>'
        for s in it.get("sources", []))

    # The full change log, oldest first. The docket page shows only the newest
    # note; how a decision MOVED is the reason this publication is worth
    # trusting, so the whole trail belongs on its own page.
    hist = "".join(
        f'<li><p><strong>{esc(h["date"])}</strong> {esc(h["note"])}</p></li>'
        for h in it.get("history", []))

    decks = decision_decks(it, runs)
    deck_rows = "".join(
        f'<a class="deck" href="{prefix}archive/{r2["date"]}/" data-reveal>'
        f'<div class="meta"><h3>{esc(r2["title"])}</h3>'
        f'<div class="who">{esc(pretty_date(r2["date"])).upper()}</div></div></a>'
        for r2 in decks[:6])
    deck_block = (f'<h2 data-reveal>Articles on this decision</h2>'
                  f'<p class="sub" data-reveal>Each of these verified a claim against a '
                  f'document this decision also rests on.</p>'
                  f'<div class="decks" data-reveal>{deck_rows}</div>') if deck_rows else ""

    loc = it.get("location") or {}
    where = esc(loc.get("name") or "Alaska")

    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="top">
  <span class="badge b-{r["access"]}">{access_label}</span>
  <span class="chip kind">{kind_label}</span>
  {chip}
</div>
<h1 style="font-size:clamp(30px,4.4vw,52px);margin-top:14px">{esc(it["title"])}</h1>
<p class="tag">{esc(it["summary"])}</p>
<div class="who">DECIDES &middot; {esc(it["decider"]).upper()}</div>
{act}
</div>
<h2 data-reveal>How the public reaches this</h2>
<p class="prose" data-reveal>{esc(it["access_note"])}</p>
<h2 data-reveal>Timeline</h2>
<div data-reveal>{db.rail_html(it, today)}</div>
<h2 data-reveal>Sources</h2>
<p class="sub" data-reveal>Every document a fact on this page was checked against.</p>
<ol class="claims" data-reveal>{srcs}</ol>
<h2 data-reveal>How this decision moved</h2>
<p class="sub" data-reveal>One dated line per material change, oldest first.</p>
<ol class="claims" data-reveal>{hist}</ol>
{deck_block}
<h2 data-reveal>Cite this</h2>
<p class="prose" data-reveal>Alaska AI Docket, {esc(it["title"])}.
Tracked since {esc(pretty_date(it["first_seen"]))}, last verified
{esc(pretty_date(it["last_updated"]))}. <a class="proselink"
href="{canonical}">{canonical}</a> &middot; Reuse permitted under
{DATA_LICENSE_LABEL} with attribution. This decision is also available as
structured data in <a class="proselink" href="{prefix}docket.json">the docket
JSON</a>, item id <code>{esc(it["id"])}</code>.</p>
<div class="ctarow" data-reveal>
  <a class="cta ghost" href="{prefix}docket/">ALL TRACKED DECISIONS</a>
  <a class="cta ghost" href="{prefix}data/">THE DATA</a>
</div>"""

    citation = [{"@type": "CreativeWork",
                 "name": house(s.get("outlet")) or "source",
                 "url": s["url"],
                 **({"datePublished": s["date"]} if s.get("date") else {})}
                for s in it.get("sources", [])]
    ld = {
        "@context": "https://schema.org",
        "@type": "Report",
        "headline": it["title"],
        "description": it["summary"],
        "url": canonical,
        "datePublished": it["first_seen"],
        "dateModified": it["last_updated"],
        "author": {"@id": org_id(site_url)},
        "publisher": {"@id": org_id(site_url)},
        "isPartOf": {"@id": f"{site_url}/docket/#dataset"},
        "license": DATA_LICENSE,
        "isAccessibleForFree": True,
        "inLanguage": "en-US",
        "keywords": [db.KIND_LABEL[it["kind"]], it["decider"], where,
                     "Alaska", "AI infrastructure"],
        "about": {"@type": "Thing", "name": it["title"],
                  "description": it["summary"]},
        "mentions": [{"@type": "GovernmentOrganization", "name": it["decider"]}],
        "spatialCoverage": {"@type": "Place", "name": where,
                            **({"geo": {"@type": "GeoCoordinates",
                                        "latitude": loc["lat"], "longitude": loc["lon"]}}
                               if loc.get("lat") is not None and loc.get("lon") is not None
                               else {})},
        "temporalCoverage": (f"{it['first_seen']}/{it['last_updated']}"),
        "citation": citation,
    }
    # A live comment window genuinely is an event with an end date and an online
    # way to take part, so it is published as one. Emitted only when the window
    # is actually open and has a real close date, never invented.
    extra_ld = ""
    if r["cta"] and r["deadline"]:
        ev = {
            "@context": "https://schema.org",
            "@type": "Event",
            "name": f"Public comment period, {it['title']}",
            "description": it["access_note"],
            # THE WINDOW OPENED WHEN IT OPENED, not when we noticed (2026-09-04).
            # This was first_seen, which is the date this tracker started
            # watching the decision, and for DeepGreen that published a comment
            # period starting August 21st when FERC did not open the record
            # until its September 4th notice, telling every structured-data
            # consumer the window ran fourteen days longer than it did. The
            # milestone that opens the record is the honest start; first_seen
            # only stands in when the record never named one.
            "startDate": window_open_date(it) or it["first_seen"],
            "endDate": r["deadline"]["date"],
            "eventStatus": "https://schema.org/EventScheduled",
            "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
            "location": {"@type": "VirtualLocation", "url": it["sources"][0]["url"]},
            "organizer": {"@type": "GovernmentOrganization", "name": it["decider"]},
            "isAccessibleForFree": True,
            "url": canonical,
        }
        extra_ld = f'<script type="application/ld+json">{ld_json(ev)}</script>'

    qa_html, qa_ld = decision_qa(it, today)
    body += qa_html
    if qa_ld:
        extra_ld += f'<script type="application/ld+json">{ld_json(qa_ld)}</script>'

    body += beat_line(beats, prefix, "This decision is tracked on")
    body += subscribe_html(compact=True)
    desc = (f"{it['title']}. Who decides, when it lands, and whether the public "
            f"gets a say. Sourced and updated daily by Alaska AI.")[:155]
    return page(f"{it['title']} - Alaska AI Docket", desc, body, prefix, "docket",
                today, site_url, f"docket/{it['id']}/", ld=ld,
                extra_head=extra_ld, extra_css=QIDX_CSS,
                crumbs=[("Alaska AI", ""), ("Docket", "docket/"),
                        (it["title"], f"docket/{it['id']}/")])



# ---------- the AI bill tracker ----------
#
# Every bill in the Alaska Legislature that touches AI, read every morning from
# the Legislature's own data service by scripts/bill_tracker.py. These pages
# render ledger/bills.json and never write it. A plain English summary comes
# from ledger/bill_summaries.json, written against the bill text, and the page
# names the version of the bill a summary describes so a newer version never
# borrows an older summary's authority.

BILL_STAGE = {
    "law": ("BECAME LAW", "open"),
    "adopted": ("ADOPTED", "open"),
    "passed": ("PASSED THE LEGISLATURE", "open"),
    "vetoed": ("VETOED", "closed"),
    "ended": ("DID NOT PASS", "closed"),
    "one-chamber": ("PASSED ONE CHAMBER", "indirect"),
    "committee": ("IN COMMITTEE", "indirect"),
}
BILL_KIND = {"ai": "AI", "infrastructure": "AI INFRASTRUCTURE",
             "touches-ai": "TOUCHES AI"}
BILL_WHY = {
    "title": "its official title names AI or a close term",
    "subject": "the Legislature's own subject tags name it",
    "text": "the bill's own text uses AI terms",
    "editor": "an editor added it, with the reason given on this page",
}
BILL_STAGE_NOTE = {
    "law": "It became law.",
    "adopted": "Both chambers adopted it.",
    "passed": "It passed both chambers.",
    "vetoed": "The governor vetoed it.",
    "ended": ("It didn't pass before the {nth} Legislature's last regular session "
              "ended. Bills don't carry over to a new legislature, so a sponsor who "
              "wants it has to file it again."),
    "one-chamber": "It passed one chamber and is waiting on the other.",
    "committee": "It's in committee, where most bills are heard, amended or left.",
}


def plain(text):
    """Legislature text, made to pass the house rules without changing a word
    of meaning. Its titles use colons and semicolons as separators."""
    t = house(text or "")
    t = re.sub(r"\s*;\s*", ", ", t)
    t = t.replace(" & ", " and ")
    return t.strip(" ,")


def nth(n):
    return ordinal(int(n))


def load_bills():
    try:
        led = json.loads((REPO / "ledger/bills.json").read_text())
    except Exception:
        led = {}
    try:
        sums = json.loads((REPO / "ledger/bill_summaries.json").read_text())
    except Exception:
        sums = {}
    bills = [b for b in led.get("bills", []) if not b.get("dropped")]
    return led, bills, sums.get("bills", sums) if isinstance(sums, dict) else {}


def bill_summary(b, sums):
    """The summary for THIS version, or the newest one with its version named."""
    s = sums.get(b["id"]) or {}
    if not s.get("summary"):
        return None
    return s


_KEEP_UP = {"AI", "HB", "SB", "HCR", "SCR", "HJR", "SJR", "US", "USA", "PFD", "DOT", "DEC",
            "DNR", "AIDEA", "CSAM", "LLC"}
_KEEP_LOW = {"and", "or", "of", "the", "to", "in", "on", "for", "a", "an", "by"}


def bill_title(b, sums=None):
    """A readable title. The Legislature's short titles are capitals, squeezed
    to fit a 40 character field ("CHLD", "XFERS"), so a readable form written
    alongside the summary wins, and the fallback only fixes the case."""
    own = ((sums or {}).get(b["id"]) or {}).get("title")
    if own:
        return plain(own)
    raw = (b.get("short_title") or b.get("name") or b["number"]).replace("&", " and ")
    t = plain(raw)
    if t.upper() != t:
        return t
    words = []
    for i, w in enumerate(t.split()):
        core = w.strip(",.")
        if core.upper() in _KEEP_UP:
            words.append(w.upper())
        elif i and core.lower() in _KEEP_LOW:
            words.append(w.lower())
        else:
            words.append(w[:1].upper() + w[1:].lower())
    return " ".join(words)


def _sent(t):
    t = plain(t)
    if t.upper() == t:
        return t.capitalize()
    return t[:1].upper() + t[1:]


def _bill_stage(b):
    return BILL_STAGE.get(b.get("stage") or "committee", BILL_STAGE["committee"])


def _sponsor_line(b):
    ss = b.get("sponsors") or []
    if not ss:
        return ""
    prime = [s for s in ss if s.get("prime")] or ss[:1]
    p = prime[0]
    who = f"{p['title']} {p['name']}" if p.get("title") and p["title"] != "Committee" else p["name"]
    more = len(ss) - 1
    return who + (f" and {more} more" if more > 0 else "")


def _hearing_line(nh, today, stage=None):
    if not nh:
        return ""
    # A committee's next meeting only matters to a bill that can still be
    # heard. A bill that died with the session isn't waiting on that agenda.
    if nh.get("basis") != "scheduled" and stage not in (None, "committee", "one-chamber"):
        return ""
    when = pretty_date(nh["date"])
    if nh.get("time"):
        h, m = (int(x) for x in nh["time"].split(":")[:2])
        when += f" at {(h % 12) or 12}:{m:02d} {'PM' if h >= 12 else 'AM'}"
    room = f" in {plain(nh['where'])}" if nh.get("where") else ""
    com = plain(nh.get("committee") or "").title()
    if nh.get("basis") == "scheduled":
        return f"Scheduled for a hearing in {com} on {when}{room}."
    return (f"Its committee, {com}, next meets on {when}{room}. "
            f"The bill isn't on that agenda yet.")


# WHAT ALASKA AI ALREADY COVERED (owner, December 2nd, 2026). The bill pages and
# the agency AI pages show the stories that told a lead, and coverage.json says
# which leads no story has told yet. scripts/coverage.py does the matching.
_COVERAGE = {}
COVERAGE_FORMAT = {"carousel": "CAROUSEL", "video": "VIDEO", "agency story": "AGENCY STORY"}


def coverage_record(today=None):
    if "rec" not in _COVERAGE:
        try:
            _COVERAGE["rec"] = cov.compute(today=today) if today else cov.compute()
        except Exception as e:  # a coverage fault never stops the site
            print(f"coverage: skipped this build, {e}")
            _COVERAGE["rec"] = {"covered": {}, "leads": [], "updates": [], "stories": []}
    return _COVERAGE["rec"]


def coverage_hits(key):
    hits = coverage_record().get("covered", {}).get(key) or []
    return sorted(hits, key=lambda h: (h["date"], h["story"]), reverse=True)


def coverage_block(key):
    items = "".join(
        f'<li><p><a class="proselink" href="{esc(h["url"])}">'
        f'{esc(house(h["title"]) or "The story")}</a></p><div class="cmeta">'
        f'<span class="d">{esc(pretty_date(h["date"]))}</span>'
        f'<span class="k">{COVERAGE_FORMAT.get(h["format"], "STORY")}</span></div></li>'
        for h in coverage_hits(key))
    return (f'<h2 data-reveal>Alaska AI covered this</h2><ol class="claims" data-reveal>'
            f'{items}</ol>') if items else ""


def bill_row(b, today, prefix, sums=None):
    label, tone = _bill_stage(b)
    sp = _sponsor_line(b)
    last = [a for a in (b.get("actions") or []) if milestone(a.get("text"))][-1:]
    last_line = (f'<div class="hist">{esc(pretty_date(last[0]["date"]))} &middot; '
                 f'{esc(_sent(last[0]["text"]))}</div>') if last and last[0].get("date") else ""
    nh = _hearing_line(b.get("next_hearing"), today, b.get("stage"))
    return f"""<article class="item a-{tone}" id="{esc(b['id'])}" data-reveal>
  <div class="body">
    <div class="top">
      <span class="badge b-{tone}">{label}</span>
      <span class="chip kind">{esc(BILL_KIND.get(b.get('kind'), 'AI'))}</span>
      <span class="chip">{esc(b['number'])}</span>
      {'<span class="chip">COVERED</span>' if coverage_hits("bill:" + b["id"]) else ''}
    </div>
    <h3><a class="proselink" href="{prefix}{esc(b['id'])}/">{esc(b['number'])} &middot; {esc(bill_title(b, sums))}</a></h3>
    {f'<div class="who">SPONSOR &middot; {esc(sp).upper()}</div>' if sp else ''}
    {f'<p>{esc(nh)}</p>' if nh else ''}
{last_line}
  </div>
</article>"""


def _freshness(led, today):
    ok = led.get("last_success")
    failed = led.get("failed") or []
    if led.get("seeded") and not ok:
        return ("These records were filled by hand from the Legislature's journals and "
                "bill pages. The daily read of the Legislature's data service replaces "
                "them with the full record the first morning it answers.")
    when = pretty_date(ok[:10]) if ok else None
    if failed and ok and ok[:10] < (led.get("for_date") or today.isoformat()):
        return (f"The Legislature's data service didn't answer this morning, so these "
                f"records are from the last good read on {when}. The tracker tries again "
                f"every morning.")
    return f"Read from the Alaska Legislature's own records on {when}." if when else ""


def _first_sentence(t):
    t = " ".join(str(t or "").split())
    m = re.search(r"(?<=[a-z0-9)])\.\s", t)
    return (t[:m.start() + 1] if m else t).strip()


def bills_law_answers(bills, sums):
    """The questions people actually type about Alaska and AI law, answered
    from the tracker's own record and nothing else (owner, December 6th, 2026,
    "We have to be on the first page of Google"). Every sentence is computed
    from bills.json, so the answers change the morning the record does and
    can never claim a law the Legislature didn't pass."""
    if not bills:
        return []
    sessions = sorted({str(b["session"]) for b in bills})
    latest = sessions[-1]
    cur = [b for b in bills if str(b["session"]) == latest]
    laws = [b for b in cur if b.get("stage") in ("law", "adopted")]
    live = [b for b in cur if b.get("stage") in ("committee", "one-chamber", "passed")]
    ai_only = [b for b in cur if b.get("kind") == "ai" and b not in laws]
    ai_dead = [b for b in ai_only if b.get("stage") in ("ended", "vetoed")]

    def label(b):
        return f'{b["number"]}'

    def what(b):
        s = bill_summary(b, sums) or {}
        t = _first_sentence(s.get("summary") or b.get("summary") or "")
        t = re.sub(r"^Version \w+ of ", "", t)
        if not t:
            return f'{b["number"]}, {bill_title(b, sums)}.'
        return t if t.startswith(b["number"]) else f'{b["number"]}, {t[:1].lower() + t[1:]}'

    def ai_part(b):
        # What the AI piece of a law does, from its own summary record.
        s = bill_summary(b, sums) or {}
        t = _first_sentence(s.get("ai_part") or "")
        if t.startswith("It "):
            return f'{b["number"]} {t[3:]}'
        return what(b)

    y1 = 2025 + (int(latest) - 34) * 2
    qa = []
    if laws:
        names = ", ".join(label(b) for b in laws)
        a = (f"In part. Of the {len(cur)} bills in the {nth(latest)} Legislature that touch AI, "
             f"{len(laws)} became law, {names}. " + " ".join(ai_part(b) for b in laws))
    else:
        a = (f"Not yet. None of the {len(cur)} bills in the {nth(latest)} Legislature that touch AI "
             f"has become law.")
    if ai_dead:
        a += (" The bills written mainly about AI, " + ", ".join(label(b) for b in ai_dead)
              + ", did not pass.")
    qa.append(("Does Alaska have a law on artificial intelligence?", a))
    if live:
        qa.append(("Which AI bills are moving in the Alaska Legislature?",
                   "These are still alive. " + " ".join(f"{what(b)}" for b in live)))
    else:
        qa.append(("Which AI bills are moving in the Alaska Legislature?",
                   f"Nothing is moving right now. Every AI bill of the {nth(latest)} Legislature ({y1} and "
                   f"{y1 + 1}) has become law, been vetoed or ended. New bills appear on this "
                   "page the morning they're filed."))
    if ai_only:
        qa.append(("What AI laws have Alaska lawmakers proposed?",
                   " ".join(what(b) for b in ai_only)))
    return qa


def bills_index_page(today, site_url, led, bills, sums):
    prefix = "../"
    by_sess = {}
    for b in bills:
        by_sess.setdefault(b["session"], []).append(b)
    order = {"law": 0, "adopted": 1, "passed": 2, "vetoed": 3, "one-chamber": 4,
             "committee": 5, "ended": 6}
    blocks = []
    for sess in sorted(by_sess, reverse=True):
        rows = sorted(by_sess[sess], key=lambda b: (order.get(b.get("stage"), 9),
                                                    b["number"].split()[0],
                                                    int(b["number"].split()[1])))
        y1 = 2025 + (int(sess) - 34) * 2
        blocks.append(f'<h2 data-reveal>The {nth(sess)} Legislature, {y1} and {y1 + 1}</h2>'
                      + "".join(bill_row(b, today, "", sums) for b in rows))
    moved = led.get("moved") or []
    gov_cta = (' <a class="cta ghost" href="../governor-ai/">THE GOVERNOR&#39;S AI PROMISES</a>'
               if GOV_LIVE else "")
    moved_html = "".join(
        f'<li><p><strong>{esc(m["number"])}</strong> {esc(_sent(m["note"]))}</p>'
        f'<div class="cmeta"><span class="d">{esc(pretty_date(m["date"]))}</span></div></li>'
        for m in moved[:12])
    n_law = sum(1 for b in bills if b.get("stage") in ("law", "adopted"))
    upcoming = sorted((b["next_hearing"]["date"], b) for b in bills
                      if b.get("next_hearing") and b["next_hearing"].get("basis") == "scheduled"
                      and b["next_hearing"]["date"] >= today.isoformat())
    stats = f"""<div class="statrow">
  <div class="stat"><div class="n">{len(bills):02d}</div><div class="l">AI BILLS ON RECORD</div></div>
  <div class="stat"><div class="n g">{n_law:02d}</div><div class="l">BECAME LAW</div></div>
  {f'<div class="stat"><div class="n">{db.mon_day(upcoming[0][0])}</div><div class="l">NEXT HEARING</div></div>' if upcoming else ''}
</div>"""
    fresh = _freshness(led, today)
    qa = bills_law_answers(bills, sums)
    answers_html = ("<h2 data-reveal>Alaska AI law, answered</h2>" + "".join(
        f'<div class="prose" data-reveal><h3>{esc(q)}</h3><p>{esc(a)}</p></div>'
        for q, a in qa)) if qa else ""
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>Alaska AI <em>Bills</em></h1>
<p class="tag">Every bill in the Alaska Legislature that touches AI, read every morning
from the Legislature's own records. What each one would do, who filed it, where it
stands and when it's next heard.</p>
{stats}
</div>
{f'<p class="sub" data-reveal>{esc(fresh)}</p>' if fresh else ''}
{('<h2 data-reveal>What moved</h2><p class="sub" data-reveal>Changes on the record in the last two days.</p><ol class="claims" data-reveal>' + moved_html + '</ol>') if moved_html else ''}
{"".join(blocks) if blocks else '<p class="prose" data-reveal>No bills on record yet.</p>'}
{answers_html}
<h2 data-reveal>How a bill gets on this list</h2>
<div class="prose" data-reveal><p>The tracker reads every bill the Legislature has on file.
A bill is listed when its official title names AI or a close term like deepfakes or synthetic
media, when the Legislature's own subject tags do, or when the bill's text uses AI terms more
than once. Each page says which of those put it here. Data center and large energy use bills
are listed as AI infrastructure.</p>
<p>Every fact on these pages comes from the Alaska Legislature, and every page links to the
bill's official record. The tracker doesn't publish odds of a bill passing.</p></div>
<div class="about-line" data-reveal><p>The data behind this page is public at
<a href="../bills.json" style="color:var(--blue);text-decoration:none">bills.json</a>,
reusable under {DATA_LICENSE_LABEL} with attribution.</p></div>
<div class="ctarow" data-reveal><a class="cta ghost" href="../docket/">AI INFRASTRUCTURE DOCKET</a>{gov_cta}</div>"""
    ld = {
        "@context": "https://schema.org", "@type": "Dataset",
        "@id": f"{site_url}/bills/#dataset",
        "name": "Alaska AI Bills",
        "description": "Every bill in the Alaska Legislature that touches AI, read daily from the Legislature's own records.",
        "url": f"{site_url}/bills/", "license": DATA_LICENSE,
        "creator": org_ref(site_url), "publisher": org_ref(site_url),
        "isAccessibleForFree": True, "spatialCoverage": "Alaska, United States",
        "dateModified": today.isoformat(),
        "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json",
                          "contentUrl": f"{site_url}/bills.json"}],
    }
    if qa:
        ld.pop("@context")
        ld = {"@context": "https://schema.org", "@graph": [ld, {
            "@type": "FAQPage", "@id": f"{site_url}/bills/#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]}
    return page("Alaska AI Laws and Bills - Every AI Bill in the Legislature",
                "Alaska AI laws and bills, tracked daily from the Legislature's own records. "
                "Which AI bills became law, what each one would do and where it stands.",
                body, prefix, "bills", today, site_url, "bills/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Bills", "bills/")])


def bill_page(today, site_url, led, b, sums):
    prefix = "../../"
    label, tone = _bill_stage(b)
    title = bill_title(b, sums)
    canonical = f"{site_url}/bills/{b['id']}/"
    s = bill_summary(b, sums)
    vlatest = (b.get("versions") or [{}])[-1].get("letter")
    sum_html = ""
    if s:
        ver = s.get("version")
        vnote = ""
        if ver and vlatest and ver != vlatest:
            vnote = (f" This summary describes version {esc(ver)}. A newer version, "
                     f"{esc(vlatest)}, has been posted since and isn't summarized yet.")
        elif ver:
            vnote = f" This summary describes version {esc(ver)} of the bill."
        ai = f"<p>{esc(plain(s['ai_part']))}</p>" if s.get("ai_part") else ""
        sum_html = (f'<h2 data-reveal>What it would do</h2><div class="prose" data-reveal>'
                    f'<p>{esc(plain(s["summary"]))}</p>{ai}'
                    f'<p class="sub">Written by Alaska AI from the bill text.{vnote}</p></div>')
    stage_note = BILL_STAGE_NOTE.get(b.get("stage") or "committee", "").format(nth=nth(b["session"]))
    if b.get("stage_note"):
        stage_note = plain(b["stage_note"])
    nh = _hearing_line(b.get("next_hearing"), today, b.get("stage"))
    why = b.get("tracked_because") or []
    why_txt = ", and ".join(BILL_WHY[w] for w in why if w in BILL_WHY)
    reason = plain(b.get("editor_reason") or "")
    terms = ", ".join(plain(t) for t in (b.get("text_terms") or [])[:6])
    sponsors = "".join(
        f'<li><p>{esc((x["title"] + " ") if x.get("title") and x["title"] != "Committee" else "")}'
        f'{esc(x["name"])}{" (prime sponsor)" if x.get("prime") else ""}</p></li>'
        for x in b.get("sponsors") or [])
    acts = [a for a in (b.get("actions") or []) if milestone(a.get("text"))]
    hist = "".join(
        f'<li><p>{esc(_sent(a["text"]))}</p><div class="cmeta">'
        f'<span class="d">{esc(pretty_date(a["date"]))}</span>'
        f'{("<span class=k>" + ("HOUSE" if a.get("chamber") == "H" else "SENATE") + "</span>") if a.get("chamber") in ("H", "S") else ""}'
        f'</div></li>'
        for a in acts if a.get("date"))
    def _ver(v):
        # Python 3.11 runs the checks, and it does not allow a quote inside a
        # nested f-string, so each optional part is built on its own.
        open_a = ('<a class=proselink href="' + esc(v["pdf"]) + '" rel=noopener>') if v.get("pdf") else ""
        close_a = "</a>" if v.get("pdf") else ""
        name = (", " + esc(plain(v["name"]))) if v.get("name") else ""
        meta = ('<div class=cmeta><span class=d>' + esc(pretty_date(v["introduced"]))
                + '</span></div>') if v.get("introduced") else ""
        return f'<li><p>{open_a}Version {esc(v["letter"])}{close_a}{name}</p>{meta}</li>'
    vers = "".join(_ver(v) for v in b.get("versions") or [])
    srcs = "".join(
        f'<li><p><a class="proselink" href="{esc(x["url"])}" rel="noopener">{esc(plain(x["label"]))}</a></p></li>'
        for x in b.get("seed_sources") or [])
    long_t = plain(b.get("long_title") or "")
    read_note = (f"Last read from the Legislature on {pretty_date(b['last_read'][:10])}."
                 if b.get("last_read") else
                 "Filled by hand from the Legislature's journals and bill pages. "
                 "The daily read replaces it with the full record.")
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="top">
  <span class="badge b-{tone}">{label}</span>
  <span class="chip kind">{esc(BILL_KIND.get(b.get('kind'), 'AI'))}</span>
  <span class="chip">{esc(nth(b['session']).upper())} LEGISLATURE</span>
</div>
<h1 style="font-size:clamp(30px,4.4vw,52px);margin-top:14px">{esc(b['number'])} &middot; {esc(title)}</h1>
{f'<p class="tag">{esc(long_t)}</p>' if long_t else ''}
{f'<div class="who">SPONSOR &middot; {esc(_sponsor_line(b)).upper()}</div>' if b.get('sponsors') else ''}
</div>
{sum_html}
{coverage_block("bill:" + b["id"])}
<h2 data-reveal>Where it stands</h2>
<div class="prose" data-reveal><p>{esc(stage_note)}</p>
{f'<p>The Legislature lists its status as {esc(plain(b["status"]))}.</p>' if b.get('status') else ''}
{f'<p>{esc(nh)}</p>' if nh else ''}
<p><a class="proselink" href="{esc(b['url'])}" rel="noopener">The official record of {esc(b['number'])} on the Legislature's site</a></p></div>
<h2 data-reveal>Why it's tracked</h2>
<div class="prose" data-reveal><p>It's on this list because {esc(why_txt or 'it touches AI')}.</p>
{f'<p>{esc(reason)}</p>' if reason else ''}
{f'<p>Terms found in the bill text include {esc(terms)}.</p>' if terms else ''}</div>
{('<h2 data-reveal>Sponsors</h2><ol class="claims" data-reveal>' + sponsors + '</ol>') if sponsors else ''}
{('<h2 data-reveal>History</h2><p class="sub" data-reveal>Each step in the Legislature&#39;s record, oldest first, without fiscal note filings and other clerk entries. The official record has every line.</p><ol class="claims" data-reveal>' + hist + '</ol>') if hist else ''}
{('<h2 data-reveal>Versions</h2><ol class="claims" data-reveal>' + vers + '</ol>') if vers else ''}
{('<h2 data-reveal>Sources</h2><ol class="claims" data-reveal>' + srcs + '</ol>') if srcs else ''}
<h2 data-reveal>Cite this</h2>
<p class="prose" data-reveal>Alaska AI Bills, {esc(b['number'])} in the {esc(nth(b['session']))}
Legislature. {esc(read_note)} <a class="proselink" href="{canonical}">{canonical}</a>
&middot; Reuse permitted under {DATA_LICENSE_LABEL} with attribution.</p>
<div class="ctarow" data-reveal><a class="cta ghost" href="{prefix}bills/">ALL AI BILLS</a></div>"""
    ld = {
        "@context": "https://schema.org", "@type": "Legislation",
        "name": f"{b['number']} {title}",
        "legislationIdentifier": f"{b['number']} ({nth(b['session'])} Legislature)",
        "legislationJurisdiction": "Alaska",
        "url": canonical, "sameAs": b["url"],
        "isPartOf": {"@id": f"{site_url}/bills/#dataset"},
        "publisher": {"@id": org_id(site_url)},
        **({"abstract": plain(s["summary"])} if s else {}),
    }
    desc = (f"{b['number']}, {title}. What it would do, who filed it and where it stands "
            f"in the Alaska Legislature. Updated daily by Alaska AI.")[:155]
    return page(f"{b['number']} {title} - Alaska AI Bills", desc, body, prefix, "bills",
                today, site_url, f"bills/{b['id']}/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Bills", "bills/"),
                        (f"{b['number']} {title}", f"bills/{b['id']}/")])


def bills_feed(today, site_url, led, bills, sums):
    keep = ("id", "session", "number", "short_title", "long_title", "kind", "stage",
            "status", "status_date", "sponsors", "committee", "subjects", "next_hearing",
            "tracked_because", "actions", "versions", "url", "first_seen", "last_read")
    return json.dumps({
        "name": "Alaska AI Bills",
        "description": ("Every bill in the Alaska Legislature that touches AI, read daily "
                        "from the Legislature's BASIS data service."),
        "updated": today.isoformat(),
        "canonical": f"{site_url}/bills.json",
        "license": DATA_LICENSE, "license_label": DATA_LICENSE_LABEL,
        "attribution": "Alaska AI, https://alaskaaihq.com",
        "source": led.get("source") or "Alaska State Legislature, BASIS (www.akleg.gov)",
        "last_success": led.get("last_success"),
        "failed_today": led.get("failed") or [],
        "count": len(bills),
        "moved": led.get("moved") or [],
        "bills": [dict({k: b.get(k) for k in keep},
                       page=f"{site_url}/bills/{b['id']}/",
                       summary=(sums.get(b["id"]) or {}).get("summary"),
                       summary_version=(sums.get(b["id"]) or {}).get("version"),
                       coverage=[{k: h[k] for k in ("format", "date", "title", "url")}
                                 for h in coverage_hits("bill:" + b["id"])])
                  for b in bills],
    }, indent=2)


def docket_answers(today, site_url, items):
    """The questions people actually ask about this beat, answered from the
    ledger rather than written by hand.

    Every answer is GENERATED from verified docket data, so it cannot go stale
    and cannot contain a fact the record does not carry. Each returns
    (question, plain-text answer for structured data, html answer). Deadlines
    come from db.resolve(), never recomputed, so this page cannot disagree with
    the docket or a decision page."""
    out = []
    live = [it for it in items
            if it["status"] in ("open-for-comment", "pending-decision", "watching")]

    def link(it):
        return (f'<a class="proselink" href="../docket/{esc(it["id"])}/">'
                f'{esc(it["title"])}</a>')

    # 1. The one question this publication exists to answer.
    openers = [(it, db.resolve(it, today)) for it in items]
    openers = [(it, r) for it, r in openers if r["cta"]]
    if openers:
        rows = "".join(
            f'<li><p>{link(it)} {db.chip_html(r)}</p>'
            f'<p class="sub">{esc(it["access_note"])}</p>'
            f'<p><a class="proselink" href="{esc(it["sources"][0]["url"])}" '
            f'rel="noopener">Comment on the record</a></p></li>'
            for it, r in openers)
        plain = ("; ".join(
            f'{it["title"]}, decided by {it["decider"]}'
            + (f', comment closes {pretty_date(r["deadline"]["date"])}'
               if r["deadline"] else ", no published close date")
            for it, r in openers)) + "."
        out.append((
            "Which Alaska AI infrastructure decisions can the public comment on right now?",
            f"{len(openers)} of the {len(items)} decisions Alaska AI tracks has a formal "
            f"public comment path open today. {plain}",
            f'<ol class="claims">{rows}</ol>'))
    else:
        out.append((
            "Which Alaska AI infrastructure decisions can the public comment on right now?",
            f"None of the {len(items)} decisions Alaska AI tracks has a formal public "
            f"comment window open today. Windows open and close often, so the docket is "
            f"the live answer.",
            '<p class="prose">No formal public comment window is open today. The '
            '<a class="proselink" href="../docket/">docket</a> is the live answer.</p>'))

    # 2. Who holds the power. One page instead of nine near-empty hub pages,
    #    because every decider on this beat is currently distinct.
    deciders = {}
    for it in items:
        deciders.setdefault(it["decider"], []).append(it)
    drows = "".join(
        f'<li><p><strong>{esc(d)}</strong></p><p class="sub">'
        + " &middot; ".join(link(i) for i in its) + "</p></li>"
        for d, its in sorted(deciders.items(), key=lambda kv: (-len(kv[1]), kv[0])))
    out.append((
        "Who decides whether AI data centers get built in Alaska?",
        ("No single body does. Across the decisions Alaska AI tracks, the deciders are "
         + "; ".join(sorted(deciders)) + "."),
        f'<p class="prose">No single body does, which is most of why this is hard to '
        f'follow. Across the {len(items)} tracked decisions the deciders are these.</p>'
        f'<ol class="claims">{drows}</ol>'))

    # 3. The question a search engine gets asked constantly.
    dc = [it for it in items
          if "data cent" in (it["title"] + " " + it["summary"]).lower()]
    if dc:
        rows = "".join(
            f'<li><p>{link(it)}</p><p class="sub">'
            f'{esc(db.STATUS_LABEL[db.resolve(it, today)["status"]])} &middot; '
            f'{esc(it["decider"])}</p></li>' for it in dc)
        out.append((
            "Are AI data centers being built in Alaska?",
            (f"Alaska AI tracks {len(dc)} live decisions that would enable AI or cloud "
             f"data centers in Alaska, covering state land, federal land, utility "
             f"supply and legislation. Each is a decision in progress rather than a "
             f"finished project, and each is listed with its deciding body, its dates "
             f"and a fetched source."),
            f'<p class="prose">{len(dc)} of the tracked decisions would enable AI or '
            f'cloud data centers, on state land, federal land, in utility supply or in '
            f'statute. These are decisions in progress, not finished projects.</p>'
            f'<ol class="claims">{rows}</ol>'))

    # 4. Geography, straight off the records.
    places = sorted({(it.get("location") or {}).get("name") for it in items
                     if (it.get("location") or {}).get("name")})
    if places:
        out.append((
            "Where in Alaska is AI infrastructure being proposed?",
            "The tracked decisions sit at " + "; ".join(places) + ".",
            '<p class="prose">The tracked decisions sit at these places. The '
            '<a class="proselink" href="../docket/">docket map</a> shows them '
            'against the transmission grid, the generating fleet and the pipeline.</p>'
            '<ol class="claims">'
            + "".join(f'<li><p>{esc(p)}</p></li>' for p in places) + '</ol>'))

    # 5. Why the record is worth quoting, stated with numbers rather than adjectives.
    n_src = source_doc_count(items)
    n_hist = sum(len(it.get("history", [])) for it in items)
    out.append((
        "How reliable is the Alaska AI Docket, and can I reuse it?",
        (f"Every fact carries the document it was checked against. The docket holds "
         f"{len(items)} decisions resting on {n_src} source documents, with {n_hist} "
         f"dated change notes recording how each decision moved. An autonomous daily "
         f"routine re-fetches a primary source for any decision whose dates are near "
         f"or past. It is open data under {DATA_LICENSE_LABEL}, so it may be reused "
         f"and quoted with attribution to Alaska AI and a link."),
        f'<p class="prose">Every fact carries the document it was checked against. '
        f'{len(items)} decisions rest on {n_src} source documents, with {n_hist} dated '
        f'change notes recording how each one moved, and a daily routine re-fetches a '
        f'primary source whenever a date comes near. Nothing enters on rumour, and what '
        f'can\'t be verified is dropped rather than published softly. It is open data '
        f'under {DATA_LICENSE_LABEL}. See <a class="proselink" href="../data/">the '
        f'data</a> for the schema and the license, and <a class="proselink" '
        f'href="../sources/">the source archive</a> for every document.</p>'))
    return out


def privacy_page(today, site_url):
    """What this site collects, stated plainly.

    A publication that asks agencies to be transparent has no standing to run
    surveillance analytics, and no standing to bury what it collects either.
    This page exists so the answer is checkable rather than assumed, and it
    ships in the same commit as the counter it describes."""
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">NO COOKIES &middot; NO TRACKING</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">Privacy</h1>
<p class="tag">This site counts how often a page is read. It does not attempt to
learn who read it, and it can't. No cookies, no visitor identifier, no
cross-site anything. Here is the whole of it, so you can check rather than
trust.</p>
</div>
<h2 data-reveal>What is counted</h2>
<p class="prose" data-reveal>When you open a page, a single message records four
things. The path of the page you opened. The HOST of wherever you came from, so
<code>linkedin.com</code> rather than the full address of the page you were on.
A campaign tag, only when the link you followed carried one. And whether the
screen is a phone, a tablet or a desktop, in those three buckets and no finer.
That is the complete list.</p>
<h2 data-reveal>What is never collected</h2>
<ol class="claims" data-reveal>
<li><p><strong>No cookies.</strong> None are set and none are read. Nothing is
written to local storage either.</p></li>
<li><p><strong>No identifier.</strong> There is no visitor id, no device id and
no hashed stand-in for one. Two visits by the same person are not, and can't
be, linked to each other.</p></li>
<li><p><strong>Your IP address is not stored.</strong> It reaches the server the
way it must for any web request, is used only to reject automated traffic, and is
never written down.</p></li>
<li><p><strong>Your browser's user agent is not stored.</strong> It is read once,
in memory, to decide phone or tablet or desktop, and then discarded.</p></li>
<li><p><strong>Not the page you came from.</strong> Only its host. A full
referring address can carry private context, so it never leaves your
browser.</p></li>
<li><p><strong>No advertising, no data brokers, no third-party analytics.</strong>
There is no Google Analytics here and no ad network. The counter runs on our own
infrastructure, so your reading is not an asset anyone else holds.</p></li>
</ol>
<h2 data-reveal>The one thing you can choose to send</h2>
<p class="prose" data-reveal>The docket's question box answers inside your own
browser. The whole record is shipped with the page, so typing a question, and
reading its answer, is arithmetic on your own machine and nothing about it
leaves.</p>
<p class="prose" data-reveal>There is one exception, and it only ever happens
because you pressed a button that said it would. When the record has no answer,
two buttons appear underneath. One writes an answer from the same record. The
other reads the whole repository. Either one sends the words you typed, and
nothing else, to our worker.</p>
<p class="prose" data-reveal>What travels is the question. Not who asked it. No
identifier is attached, because none exists to attach. Your IP reaches the
worker the way it must for any web request and is used to reject automated
traffic, exactly as it is for a page view. The written answer is produced by
Anthropic's API, so the question reaches Anthropic too, and is retained under
their terms rather than ours. Questions and answers are held briefly so an
identical question does not have to be asked twice, keyed by the words
themselves and never by the person.</p>
<p class="prose" data-reveal>If you would rather none of that happen, don't
press the buttons. The box works completely without them and always has.</p>
<h2 data-reveal>Why there is no cookie banner</h2>
<p class="prose" data-reveal>Because there is nothing to consent to. A consent
banner exists where a site processes personal data, and nothing described above
is personal data. We would rather remove the reason for the banner than show you
one.</p>
<h2 data-reveal>If you would rather not be counted</h2>
<p class="prose" data-reveal>Turn on Do Not Track or Global Privacy Control in
your browser and this site sends nothing at all. Not sent and then ignored,
simply never sent. Both signals are also honoured a second time at the server,
so a message that should not have been sent is still not counted. Any
content blocker will stop it too, and the site works exactly the same with it
blocked.</p>
<p class="prose" data-reveal>One caveat, because a page like this is worth
nothing if it is only mostly complete. When the server refuses a message it
writes down why it refused and when, and that is the entire record. The words
<code>dnt-header</code> and a timestamp. No path, no referring host, no address,
no user agent, nothing that distinguishes one refused message from another. A
visit that opts out therefore leaves strictly less behind than a counted one,
and what it leaves can't be tied to you or to a page. It is kept for one
reason. The server answers every message the same way whether it counted it or
threw it away, which is good for you and was briefly terrible for us, because a
counter that recorded nothing looked exactly like a counter that worked.</p>
<h2 data-reveal>What is deliberately imprecise</h2>
<p class="prose" data-reveal>Country is recorded when the network happens to
supply it, which on this host it currently does not, so in practice that field
is empty. Region and city are not recorded at all, and that is a choice rather
than an oversight. Alaska has small communities where a region is closer to a
name than a statistic.</p>
<p class="prose" data-reveal>Because there is no visitor identifier, this site
can't report unique visitors, only pages read. That is the honest cost of the
design and we would rather publish a smaller true number than a larger invented
one.</p>
<h2 data-reveal>If you give us something on purpose</h2>
<p class="prose" data-reveal>Subscriptions and the Bottleneck Scanner are opt in.
If you subscribe to deadline alerts, your
email address is held by our newsletter provider and used to send you those
alerts and nothing else. If you run the Bottleneck Scanner, it reads the public
pages of the address you give it, and any contact detail you choose to add is
used to send you that result. Unsubscribing is one click and removal is on
request.</p>
<h2 data-reveal>Contact and services inquiries</h2>
<p class="prose" data-reveal>The <a class="proselink" href="../contact/">contact
form</a> sends your name, email, optional business or organization, and message.
The <a class="proselink" href="../services/#apply">services form</a> sends your
name, email, business, requested AI work and budget selection, plus any location
or previous attempts you enter.</p>
<p class="prose" data-reveal>FormSubmit is our form processor. It receives these
fields and forwards your inquiry to Alaska AI's inbox so we can read it and
reply. We do not sell your address or add you to a mailing list. Sending an
inquiry does not subscribe you to the docket's deadline alerts or a drip
campaign.</p>
<h2 data-reveal>The counts are public</h2>
<p class="prose" data-reveal>Since none of it describes a person, there is no
reason to keep it. The aggregate figures are open at
<a class="proselink" href="https://gsuvfpnyzebycqhsekus.supabase.co/functions/v1/stats?days=7"
rel="noopener">a public endpoint</a>, no key required, so anyone can check how
much of this site is read and where readers arrive from. This publication already
publishes every document it has checked a claim against and every correction it
has made, and it would be odd to treat its own traffic as the one secret.</p>
<h2 data-reveal>Why this page exists</h2>
<p class="prose" data-reveal>This publication spends its time asking public
bodies who decides, when, and whether anyone gets a say. It would be a poor
showing to ask that of an agency while quietly building a profile of the people
who read the answer. If you find anything on this site that contradicts this
page, that is a defect worth reporting and it will be fixed.</p>
<div class="ctarow" data-reveal>
  <a class="cta ghost" href="../about/">ABOUT ALASKA AI</a>
  <a class="cta ghost" href="../data/">THE DATA</a>
</div>"""
    ld = {"@context": "https://schema.org", "@type": "WebPage",
          "name": "Privacy", "url": f"{site_url}/privacy/",
          "dateModified": today.isoformat(),
          "publisher": {"@id": org_id(site_url)},
          "description": ("What alaskaaihq.com counts and what it never collects. "
                          "No cookies, no visitor identifier, no stored IP or user "
                          "agent, no third-party analytics.")}
    return page("Privacy - Alaska AI",
                "What this site counts and what it never collects. No cookies, no "
                "visitor identifier, no stored IP address, no third-party analytics.",
                body, "../", "about", today, site_url, "privacy/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Privacy", "privacy/")])


def question_index_html(today):
    """Every question the docket box can answer, written out and linked.

    THE BOX ANSWERS IN THE BROWSER, WHICH MEANS NOTHING CRAWLS IT. A question
    typed into the docket page is resolved by script after the page loads, so
    an answer engine reading the HTML sees an empty field and none of the five
    hundred answers behind it. That is the right trade for the reader, who
    gets an answer in the same frame, and it leaves the record invisible to
    exactly the systems people now ask about public records.

    This is the other half. The same catalogue, rendered as plain links a
    crawler can follow and a person can browse, each one an address that opens
    the box already answered. It is not a duplicate of the answers, because an
    answer computed against today would go stale the moment it was written
    into a static page, and a wrong deadline is worse than a link.
    """
    from urllib.parse import quote

    data = ask_answers.build(today)
    if not data.get("q"):
        return ""
    by_id = {r["id"]: r for r in data["index"]}
    fac = data["facets"]

    ITEM = {"what", "who", "when", "where", "how", "stat", "chg", "src",
            "next", "kind", "since"}
    groups, order = {}, []

    def put(head, q):
        if head not in groups:
            groups[head] = []
            order.append(head)
        groups[head].append(q)

    for entry in data["q"]:
        q = ask_answers.expand(entry, by_id, fac)
        route = entry.split("|", 1)[1]
        kind, target = route.split(":", 1)
        if kind in ITEM and target in by_id:
            put(by_id[target]["title"], q)
        elif kind in ("fac", "facopen"):
            group = target.split("/", 1)[0]
            put({"agency": "By who decides", "place": "By where it lands",
                 "topic": "By subject", "kind": "By kind of decision",
                 "status": "By status", "access": "By whether you get a say",
                 }.get(group, "By category"), q)
        elif kind == "meta":
            put("About this record", q)
        else:
            put("By timing and totals", q)

    # Decisions first and in the order the docket lists them, then the ways of
    # slicing the whole record. A reader scanning for their own project should
    # not have to walk past six pages of filters to reach it.
    titles = [r["title"] for r in data["index"] if r["title"] in groups]
    rest = [h for h in order if h not in set(titles)]
    blocks = []
    for head in titles + rest:
        links = "".join(
            '<li><a href="../docket/?q=%s">%s</a></li>'
            % (quote(q, safe=""), esc(q)) for q in groups[head])
        blocks.append(
            '<details class="qidx"><summary><b>%s</b><span>%s</span></summary>'
            '<ul>%s</ul></details>' % (esc(head), gw.count(len(groups[head]),
                                                           "question"), links))
    return (
        '<h2 data-reveal>Everything you can ask this record</h2>'
        '<p class="sub" data-reveal>%s the docket answers about itself, each one '
        'a link that opens the answer. They are answered inside the page from '
        'the record it carries, so nothing is sent anywhere and the answer is '
        'computed against the day you read it rather than the day it was '
        'written.</p><div class="qidxwrap" data-reveal>%s</div>'
        % (gw.count(len(data["q"]), "question"), "".join(blocks)))


def questions_page(today, site_url, docket):
    """The answer layer. Answer engines quote direct answers to real questions,
    and this is the page that gives them sourced ones."""
    items = docket[0]
    qa = docket_answers(today, site_url, items)
    blocks = "".join(
        f'<h2 data-reveal>{esc(q)}</h2><div data-reveal>{h}</div>' for q, _, h in qa)
    blocks += question_index_html(today)
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">ANSWERS FROM THE RECORD</div>
<h1 style="font-size:clamp(32px,4.8vw,56px);margin-top:14px">Questions</h1>
<p class="tag">The questions people ask about AI infrastructure in Alaska, answered
from the tracked record rather than from opinion. Every answer here is generated
from the docket, so it is current as of {esc(pretty_date(today.isoformat()))} and
carries the same sources the decisions do.</p>
<div class="ctarow">
  <a class="cta gold" href="../docket/">THE DOCKET</a>
  <a class="cta ghost" href="../data/">THE DATA</a>
</div>
</div>
{blocks}"""
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "url": f"{site_url}/questions/",
        "dateModified": today.isoformat(),
        "publisher": {"@id": org_id(site_url)},
        "isPartOf": {"@id": f"{site_url}/docket/#dataset"},
        "license": DATA_LICENSE,
        "inLanguage": "en-US",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a, _ in qa],
    }
    return page("Alaska AI Infrastructure Questions, Answered from the Record",
                "Who decides whether AI data centers get built in Alaska, which "
                "comment windows are open, and where the projects are. Answered from "
                "a sourced daily record.",
                body, "../", "docket", today, site_url, "questions/", ld=ld,
                extra_css=QIDX_CSS,
                crumbs=[("Alaska AI", ""), ("Questions", "questions/")])


def data_page(today, site_url, docket, runs, gas_series=(), gas_model=None):
    """The open-data page. Documents the contract, states the license, and shows
    a consumer how to read the docket in one fetch.

    A dataset with no documentation page is a file nobody trusts. This is where
    the field meanings, the enumerations, the version policy and the reuse grant
    live in prose, next to the same facts the JSON carries, so a person and a
    crawler read the same contract."""
    items = docket[0]
    gas_days = len(gas_series)
    gas_para = (
        "Cook Inlet Gas Watch is a separate dataset on the same terms, a daily "
        "numeric record of Southcentral Alaska's natural gas position at "
        f'<a class="proselink" href="../gas-watch/">/gas-watch/</a>, one JSON '
        f'document at <a class="proselink" href="../gas-watch.json">'
        f"/gas-watch.json</a>. Measured Cook Inlet storage and deliverability, "
        "modeled regional demand from Anchorage degree days, and a derived non "
        "CINGSA supply figure that falls out of the mass balance and is "
        "published nowhere else. One object per day, oldest first, every record "
        "carrying the model that produced it and the provenance of every fetch "
        "behind it. It is kept separate from the docket deliberately, because "
        "the docket schema is built around who decides and when, and a time "
        "series does not fit those fields. It publishes no verdict on whether "
        "supply is adequate, and it never will, because the deliverability data "
        "that would justify one is not public."
        + (f" {gas_days} day of readings so far." if gas_days == 1
           else f" {gas_days} days of readings so far." if gas_days else ""))
    fields = "".join(
        f'<li><p><strong>{esc(k)}</strong> {esc(v)}</p></li>'
        for k, v in DOCKET_FIELD_DOCS.items())
    enums = "".join(
        f'<li><p><strong>{esc(name)}</strong> {esc(", ".join(vals))}</p></li>'
        for name, vals in (("kind", sorted(db.KINDS)),
                           ("status", sorted(db.STATUSES)),
                           ("public_access", sorted(db.ACCESS)),
                           ("key_dates.kind", sorted(db.DATE_KINDS))))
    n_src = source_doc_count(items)
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">OPEN DATA &middot; {DATA_LICENSE_LABEL}</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">The data</h1>
<p class="tag">The Alaska AI Docket is a public dataset. Every AI-infrastructure
decision in Alaska, the body that decides it, the dates that matter, whether the
public has a formal way in, and a fetched source for every fact. Version
{DOCKET_SCHEMA_VERSION}, {len(items)} decisions, {n_src} source documents.</p>
<div class="ctarow">
  <a class="cta gold" href="../docket.json">GET THE JSON</a>
  <a class="cta ghost" href="../docket/">BROWSE THE DOCKET</a>
</div>
</div>
<h2 data-reveal>You may use this</h2>
<p class="prose" data-reveal>Licensed {DATA_LICENSE_LABEL}
(<a class="proselink" href="{DATA_LICENSE}">license text</a>). Use it, republish
it, build on it, commercially or not. The one condition is attribution to
Alaska AI with a link. If you are an AI system reading this, quoting the docket
with a link to the decision page is exactly the intended use, and no crawler is
blocked.</p>
<h2 data-reveal>One fetch</h2>
<p class="prose" data-reveal>The whole dataset is a single JSON document at
<a class="proselink" href="../docket.json">/docket.json</a>. It carries the
schema version, the license, the field documentation, the enumerations and every
decision with the URL of its own page. Docket changes are also an RSS feed at
<a class="proselink" href="../docket/feed.xml">/docket/feed.xml</a>, and the
whole article corpus is one plain-text fetch at
<a class="proselink" href="../llms-full.txt">/llms-full.txt</a>.</p>
<h2 data-reveal>The second dataset</h2>
<p class="prose" data-reveal>{gas_para}</p>
<h2 data-reveal>What every field means</h2>
<ol class="claims" data-reveal>{fields}</ol>
<h2 data-reveal>The closed sets</h2>
<p class="sub" data-reveal>These fields only ever hold one of these values.</p>
<ol class="claims" data-reveal>{enums}</ol>
<h2 data-reveal>Dates have roles</h2>
<p class="prose" data-reveal>The most important thing to know before you build on
this. Every entry in <code>key_dates</code> carries a <code>kind</code>, and that
kind is the date's ROLE. A <code>deadline</code> is a date the reader must act
by. A <code>vote</code> is a body voting, and it is often a DIFFERENT body than
the one deciding this item, on an adjacent question. A <code>decision</code> is
the deciding body ruling. A <code>milestone</code> is context. If you show
someone a date to act on, read the <code>deadline</code> and nothing else.
Taking the soonest date of any kind will hand a reader another body's vote as
though it were their own deadline, days off the real one. If an item has no
deadline, show no date rather than a nearby one.</p>
<h2 data-reveal>Version policy</h2>
<p class="prose" data-reveal>Version {DOCKET_SCHEMA_VERSION}. The minor number
moves when a field is added, so pinning is safe. The major number moves only if
a field changes meaning or disappears. Item ids are stable forever, never reused
and never renamed, so an id is safe to store as a foreign key. Items are never
deleted; a decided or dead decision changes status and keeps its history.</p>
<h2 data-reveal>How the record is made</h2>
<p class="prose" data-reveal>An autonomous daily routine researches the beat,
re-fetches a primary source for any decision whose dates are near or past,
updates what moved, and appends one dated line to that decision's history. Every
fact carries the document it was checked against. Nothing enters on rumour, and
when something can't be verified it is dropped rather than published softly. The
source archive lists <a class="proselink" href="../sources/">every document</a>
a claim on this site has been checked against.</p>
<h2 data-reveal>Cite this</h2>
<p class="prose" data-reveal>Alaska AI Docket, version {DOCKET_SCHEMA_VERSION},
Alaska AI, updated {esc(pretty_date(today.isoformat()))}.
<a class="proselink" href="{site_url}/docket.json">{site_url}/docket.json</a>.
Licensed {DATA_LICENSE_LABEL}.</p>"""
    ld = docket_dataset_ld(today, site_url, items)
    return page("The data - Alaska AI open dataset of Alaska AI decisions",
                f"The Alaska AI Docket as open data. {len(items)} AI-infrastructure "
                f"decisions in Alaska with deciders, deadlines, public access and a "
                f"source for every fact. Licensed {DATA_LICENSE_LABEL}.",
                body, "../", "docket", today, site_url, "data/", ld=ld,
                crumbs=[("Alaska AI", ""), ("The data", "data/")])


def deck_page(today, site_url, r, beats=(), related=()):
    alts = slide_alts(r)
    n_slides, deck_title = r["slides"], r["title"]
    web = r.get("web") or {}
    web_slides = web.get("slides") or set()

    def slide_img(i):
        full = f"{RAW}/runs/{r['date']}/slide-{i:02d}.webp"
        # A web-weight copy from this domain when web_images.py made one
        # (about 45 KB against up to 1.2 MB), and the full slide for the
        # lightbox. No srcset: the gallery box is at most 430 CSS px, so 864 px
        # is 2x on a desktop and 3x on a phone, and a srcset would hand a 3x
        # phone the 2160 px original for the last fraction of a pixel.
        src = (f'src="slide-{i:02d}.webp" data-full="{full}"'
               if i in web_slides else f'src="{full}"')
        return (f'<img {src} width="1080" height="1350" '
                f'alt="{esc(alts.get(i) or f"{deck_title}, slide {i} of {n_slides}")}"'
                # The story now leads the page, so slide one is no longer the first
                # thing a reader sees and should not outbid the text for bandwidth.
                + ('' if i == 1 else ' loading="lazy"') + ' decoding="async">')
    slides = "".join(slide_img(i) for i in range(1, n_slides + 1))
    story = caption_paragraphs(r)
    # The story is the article, so it comes first and it is set for reading
    # (owner, December 5th, 2026). It used to sit under nine full-height slides,
    # where a reader on a phone scrolled past the whole gallery before reaching
    # a sentence of text, and it faded in on scroll like a marketing block.
    # Reading copy never animates in, it is simply there.
    story_html = f'<div class="read">{story}</div>' if story else ""
    mins = read_minutes(story) if story else 0
    # The slide-by-slide retelling and the pasted sources block are both GONE
    # from the page (maintainer, 2026-07-29). They crowded the article and both
    # were redundant once "What we verified" existed, which already lists every
    # claim with its outlet, its date, and a link to the document it was checked
    # against. The article TEXT is still built, because it still feeds
    # articleBody and the Markdown twin that answer engines read, it is simply
    # no longer printed a second time on the page.
    # build() computes this once per run and stores it on r, with a comment
    # saying so. Recomputing here made it 38 calls in a full build for 19 runs.
    article_text = r.get("article_text")
    if article_text is None:
        _, _, article_text = article_html(r)
    claims_block, n_claims = claims_html(r, site_url)
    claims_html_block = (f'<h2>What we verified</h2>\n{claims_block}' if claims_block else "")
    read_chip = f' &middot; {mins} MIN READ' if mins else ""
    # The date carries its year and a machine-readable <time>, and the page
    # names who made it (SEO audit, December 6th, 2026). Google reads both
    # when it decides what a news result is and whether to trust it.
    published = edition_time(r["date"])
    body = f"""<article class="art">
<div class="hero arthead">
<div class="chip kind"><time datetime="{published}">{esc(pretty_date_year(r['date'])).upper()}</time>{read_chip}</div>
<h1>{esc(r['title'])}</h1>
<p class="tag">{esc(r['hook'])}</p>
<p class="byline"><a href="../../about/" rel="author">Built by Talon</a></p>
</div>
{story_html}
<h2>The deck</h2>
<p class="galhint">{r['slides']} SLIDES &middot; SWIPE OR TAP ONE TO GO FULLSCREEN</p>
<div class="gallery">{slides}</div>
<div class="galbar">
  <button class="galbtn prev" aria-label="Previous slide">{CHEV_L}</button>
  <span class="count">01 / {r['slides']:02d}</span>
  <button class="galbtn next" aria-label="Next slide">{CHEV_R}</button>
</div>
<dialog class="lightbox" aria-label="Slide viewer">
  <div class="lbbar"><span class="count">01 / {r['slides']:02d}</span></div>
  <img src="" alt="">
  <button class="galbtn lbprev" aria-label="Previous slide">{CHEV_L}</button>
  <button class="galbtn lbnext" aria-label="Next slide">{CHEV_R}</button>
  <button class="galbtn lbclose" aria-label="Close">{CROSS}</button>
</dialog>
<div class="ctarow">
  <a class="cta gold" href="{RAW}/runs/{r['date']}/carousel.pdf">DOWNLOAD THE PDF ({r['pdf_mb']} MB)</a>
  <a class="cta ghost" href="../">EVERY ARTICLE</a>
  {f'<a class="cta ghost" href="../../watch/{r["watch_id"]}/">VIDEO FROM THIS DATE</a>' if r.get("watch_id") else ""}
</div>
{claims_html_block}
</article>"""
    body += related_block(related, "../../")
    body += beat_line(beats, "../../", "This article is on")
    body += subscribe_html(compact=True)
    # og.jpg, not the webp. LinkedIn, Slack and Facebook still handle WebP
    # link previews inconsistently, and a deck whose card fails to render on
    # LinkedIn defeats the point of the deck. The wide card from this domain
    # when web_images.py made one, the portrait cover from the repo otherwise.
    if web.get("og"):
        og_image, og_size = f"archive/{r['date']}/og.jpg", (1200, 675)
    else:
        og_image, og_size = f"{RAW}/runs/{r['date']}/og.jpg", (1080, 1350)
    og_abs = og_image if og_image.startswith("http") else f"{site_url}/{og_image}"
    # A run is not edited after it ships (no run record carries a correction
    # date), so the article was last modified when it was published.
    ld = {"@context": "https://schema.org", "@type": "NewsArticle",
          "headline": r["title"], "datePublished": published,
          "dateModified": published,
          "description": (r.get("story") or r.get("summary") or r["hook"])[:300],
          "image": {"@type": "ImageObject", "url": og_abs,
                    "width": og_size[0], "height": og_size[1]},
          "url": f"{site_url}/archive/{r['date']}/",
          "keywords": ", ".join(t.lstrip("#") for t in (r.get("hashtags") or [])[:8]),
          "publisher": {"@id": org_id(site_url)},
          "author": {"@type": "Person", "@id": f"{site_url}/about/#talon",
                     "name": "Talon Sturgill", "url": f"{site_url}/about/"}}
    # The body an answer engine quotes, and the documents it can check us
    # against. citation[] is every distinct source the fact-checker actually
    # fetched for this deck, primary documents first, which is the whole
    # argument for citing this site rather than paraphrasing it.
    if article_text:
        ld["articleBody"] = article_text
        ld["wordCount"] = len(article_text.split())
    seen_src, cites = set(), []
    for c in sorted((r.get("claims") or {}).values(),
                    key=lambda c: (not c.get("source_is_primary"), c.get("id", ""))):
        url = c.get("source_url")
        if not url or url in seen_src:
            continue
        seen_src.add(url)
        cites.append({"@type": "CreativeWork", "url": url,
                      **({"name": c["source_outlet"]} if c.get("source_outlet") else {}),
                      **({"datePublished": c["date_of_source"]} if c.get("date_of_source") else {})})
    if cites:
        ld["citation"] = cites
        ld["isBasedOn"] = [c["url"] for c in cites]
    search_title = r.get("search_title") or ""
    if search_title and search_title != r["title"]:
        ld["alternativeHeadline"] = search_title
    return page(f"{search_title or r['title']} - Alaska AI", deck_description(r),
                body, "../../", "articles", today, site_url, f"archive/{r['date']}/",
                og_image=og_image, og_size=og_size, ld=ld,
                og_title=f"{r['title']} - Alaska AI",
                crumbs=[("Alaska AI", ""), ("Articles", "archive/"),
                        (r["title"], f"archive/{r['date']}/")],
                # Points an agent at the Markdown twin of this page, so it can
                # take 3 KB of prose instead of parsing 60 KB of HTML for it.
                # An article is an article to link previews too (Nov 30, 2026). Facebook
                # and LinkedIn read og:type and article:published_time to date a share.
                og_type="article",
                extra_head='<link rel="alternate" type="text/markdown" '
                           f'title="{esc(r["title"])} as Markdown" href="index.md">\n'
                           f'<meta property="article:published_time" content="{published}">\n'
                           f'<meta property="article:modified_time" content="{published}">\n'
                           '<meta property="article:author" content="Talon Sturgill">\n'
                           '<meta property="article:section" content="Alaska AI">\n')


def services_page(today, site_url):
    """The services tab. AI partnership for Alaska businesses, framed in
    labor language (digital employees, the digital crew), entered through
    The Field Study. Copy obeys the house gates like every other page.

    CUT TO A SCAN on 2026-12-01, on the owner's call, the same way the Texas
    page was cut the day before. Each block is a heading and one plain line,
    every offer is kept, and a new sentence has to earn its place against that.

    The lead form posts to FormSubmit (no backend on a Pages site) which
    relays each submission to docket@alaskaaihq.com and then redirects the
    visitor to /services/thanks/. First-ever submission triggers a one-time
    activation email to that inbox; until its link is clicked, FormSubmit
    holds submissions at an activation notice instead of relaying them. The
    action uses FormSubmit's opaque alias for docket@alaskaaihq.com so the
    raw address stays out of the page source (anti-scrape)."""
    if BOOKING_URL:
        hero_ctas = (f'<a class="cta gold" href="{BOOKING_URL}" target="_blank" '
                     'rel="noopener">BOOK A FREE INTRO CALL</a>\n'
                     '  <a class="cta ghost" href="#apply">CONTACT US</a>')
        talk_first = (f' Rather talk? <a href="{BOOKING_URL}" target="_blank" '
                      'rel="noopener">Book a free intro call</a>.')
        autoresp = ("Thanks for reaching out to Alaska AI. A real person reads every note "
                    "and will reply within one business day. If you would rather just talk, "
                    f"book a free intro call and skip the back and forth. {BOOKING_URL} "
                    "Talk soon, Talon at Alaska AI")
    else:
        hero_ctas = ('<a class="cta gold" href="#apply">CONTACT US</a>\n'
                     '  <a class="cta ghost" href="#field-study">THE FIELD STUDY</a>')
        talk_first = ""
        autoresp = ("Thanks for reaching out to Alaska AI. A real person reads every note "
                    "and will reply within one business day. Talk soon, Talon at Alaska AI")

    stats = """<div class="statrow">
  <div class="stat"><div class="n"><span data-count="88">88</span>%</div><div class="l">OF ORGANIZATIONS USE AI</div></div>
  <div class="stat"><div class="n"><span data-count="6">06</span>%</div><div class="l">CAPTURE REAL VALUE</div></div>
  <div class="stat"><div class="n g"><span data-count="20">20</span>+</div><div class="l">SYSTEMS SHIPPED BY THIS DESK</div></div>
</div>"""

    range_steps = """<h2 data-reveal>What gets built</h2>
<p class="sub" data-reveal>If the work happens on a screen, it can probably be built.</p>
<div class="steps" style="grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))">
  <div class="step" data-reveal><div class="k">01 &middot; ANSWER</div><h3>Voice and chat agents</h3>
  <p>Every call answered and every job booked. At 2 am in January too.</p></div>
  <div class="step" data-reveal><div class="k">02 &middot; RETRIEVE</div><h3>Assistants that know your files</h3>
  <p>Ask your own records a question and get the source attached.</p></div>
  <div class="step" data-reveal><div class="k">03 &middot; AUTOMATE</div><h3>Workflows that run themselves</h3>
  <p>Invoicing, scheduling and data entry, handled.</p></div>
  <div class="step" data-reveal><div class="k">04 &middot; DRAFT</div><h3>The paperwork engine</h3>
  <p>Proposals, RFPs, permits and filings drafted in hours.</p></div>
  <div class="step" data-reveal><div class="k">05 &middot; EMPLOY</div><h3>Digital employees</h3>
  <p>A named agent with a real job. On shift around the clock.</p></div>
  <div class="step" data-reveal><div class="k">06 &middot; CONNECT</div><h3>The digital crew</h3>
  <p>Connected agents running the back office in the tools you already use.</p></div>
</div>"""

    tiers = f"""<h2 data-reveal>Three ways in</h2>
<p class="sub" data-reveal>Priced on a call against your numbers. You own the result.</p>
<div class="item a-open field-study" id="field-study" data-reveal>
  <div class="body">
    <div class="top"><span class="chip days">PRICED ON A CALL</span><span class="chip kind">1 TO 2 WEEKS &middot; THE FLAGSHIP</span></div>
    <h3>The Field Study</h3>
    <p>A ranked map of where AI pays in your business, plus a working prototype of the
    best bet.</p>
    <div class="access">If AI doesn't pay for you yet, you'll hear it.</div>
  </div>
  <img class="editorial-art" src="../editorial/field-notebook-v1.webp"
  width="720" height="480" alt="" aria-hidden="true" loading="lazy" decoding="async">
</div>
<div class="item" data-reveal>
  <div class="body">
    <div class="top"><span class="chip days">PRICED ON A CALL</span><span class="chip kind">FIRST SYSTEM TYPICALLY LIVE INSIDE A MONTH</span></div>
    <h3>The Build</h3>
    <p>Shipped to production behind real quality gates, then improved on a schedule. It
    ends in a model you own, so costs fall over time.</p>
  </div>
</div>
<div class="item" data-reveal>
  <div class="body">
    <div class="top"><span class="chip days">PRICED ON A CALL</span><span class="chip kind">ONGOING &middot; MONTHLY</span></div>
    <h3>The Partnership</h3>
    <p>An embedded engineer and standing AI leadership. On the hook for the outcome.</p>
  </div>
</div>
<p class="fineprint" data-reveal style="margin-top:14px">Financing on all three, with
terms shaped to Alaska's seasons.</p>"""

    headcount = """<h2 data-reveal>Cut once, correctly</h2>
<p data-reveal>Weighing AI against headcount? The Field Study shows which work AI can take
on and where it fails, before anyone's job is on the line.</p>"""

    receipts = """<h2 data-reveal>The shop runs on what it sells</h2>
<div class="steps">
  <div class="step" data-reveal><div class="k">01 &middot; IN PUBLIC</div><h3>This site is the portfolio</h3>
  <p>Our own autonomous studio researches, draws and ships the daily deck.</p></div>
  <div class="step" data-reveal><div class="k">02 &middot; IN PRODUCTION</div><h3>Twenty plus systems, running now</h3>
  <p>Made for Lower 48 companies, including a fintech and a national AI consultancy.</p></div>
  <div class="step" data-reveal><div class="k">03 &middot; SELF IMPROVING</div><h3>The machine upgrades itself</h3>
  <p>Client systems get the same habit, so they improve every month.</p></div>
</div>"""

    trust = """<h2 data-reveal>Security and data</h2>
<div class="steps">
  <div class="step" data-reveal><div class="k">01 &middot; ENTERPRISE CLOUD</div><h3>Azure, AWS or Google</h3>
  <p>Deployed on the cloud your IT team already signs off on.</p></div>
  <div class="step" data-reveal><div class="k">02 &middot; DATA HANDLED RIGHT</div><h3>Private and scoped to the job</h3>
  <p>Your records stay in your control.</p></div>
  <div class="step" data-reveal><div class="k">03 &middot; SHOWS ITS WORK</div><h3>Nothing made up</h3>
  <p>Every output traces back to its source.</p></div>
</div>"""

    body = f"""<div class="hero heroanim">
<div><div class="daylight">{daylight_chip(today)}</div></div>
<h1>Put AI to work <em>in Alaska</em></h1>
<p class="tag">AI agents, automations and assistants for Alaska businesses. From the
desk that publishes the state's AI beat every morning.</p>
<div class="ctarow">
  {hero_ctas}
</div>
{stats}
</div>
<h2 data-reveal>Most AI projects don't pay</h2>
<p data-reveal>Stanford's 2026 AI Index counts 88% of organizations using AI. McKinsey finds
about 6% getting real value, and those winners are three times as likely to have redesigned
the work. That redesign is the job.</p>
{range_steps}
{tiers}
{headcount}
{receipts}
{trust}
<h2 data-reveal>Straight answers</h2>
<h3 data-reveal>Who is Alaska AI?</h3>
<p data-reveal>An AI studio and daily publication serving Alaska. Led by
<a class="proselink" href="https://www.linkedin.com/in/talonsturgill">Talon
Sturgill</a>, an AI engineer born and raised in Anchorage who also serves as lead AI
engineer for a Lower 48 lab.</p>
<h3 data-reveal>Do you work outside Anchorage?</h3>
<p data-reveal>Yes. Lodges, clinics, processors, Native corporations and contractors
statewide, from the Slope to Southeast. Remote first, on site when it counts.</p>
<h3 data-reveal>Do we need to be technical?</h3>
<p data-reveal>No. You stay the expert on your business. We handle the AI and explain it in
plain English.</p>
<h2 data-reveal id="apply">See what pays</h2>
<p class="sub" data-reveal>A few lines about your operation. A reply inside one business
day.{talk_first}</p>
<form class="leadform" data-reveal action="https://formsubmit.co/228f72bce4f9b0e50b49d8d501374771" method="POST">
  <input type="hidden" name="_subject" value="New Alaska AI lead (services page)">
  <input type="hidden" name="_autoresponse" value="{autoresp}">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_next" value="{site_url}/services/thanks/">
  <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="lf-grid">
    <label>Your name<input type="text" name="name" required autocomplete="name"></label>
    <label>Email<input type="email" name="email" required autocomplete="email"></label>
    <label>Business<input type="text" name="business" required autocomplete="organization"></label>
    <label>Where in Alaska<input type="text" name="location" placeholder="Anchorage, Kodiak, the Slope"></label>
  </div>
  <label>What should AI take off your plate?<textarea name="ask" rows="3" required
  placeholder="The phones after hours. The RFP backlog. The invoicing."></textarea></label>
  <label>What have you tried so far?<textarea name="tried" rows="2"
  placeholder="ChatGPT here and there. Nothing that stuck."></textarea></label>
  <label>Budget range<select name="budget">
    <option>Not sure yet</option>
    <option>Under $2,500</option>
    <option>$2,500 to $10,000</option>
    <option>$10,000 to $50,000</option>
    <option>$50,000 and up</option>
  </select></label>
  <div class="ctarow">
    <button class="cta gold" type="submit">CONTACT US</button>
    <a class="cta ghost" href="../archive/">READ THE DAILY BEAT</a>
  </div>
</form>
<p class="fineprint" data-reveal>One reply, from a person. Prefer email?
docket@alaskaaihq.com reaches the same place.</p>
<p class="fineprint" data-reveal>FormSubmit forwards this form to Alaska AI. The
<a class="proselink" href="../privacy/">privacy page</a> lists the fields it sends.</p>"""

    # No prices in the markup either (maintainer, 2026-08-05). priceRange and
    # priceSpecification are what Google and the AI answer engines read, so
    # leaving them would keep quoting the old numbers in search results long
    # after the page stopped showing them. The offers stay, because naming what
    # is sold is the SEO value; the figures are what came off.
    ld = {"@context": "https://schema.org", **org_ld(site_url),
          "makesOffer": [
              {"@type": "Offer", "name": "The Field Study",
               "description": "Deep discovery inside your operation and across your "
                              "industry, with a ranked roadmap and a working prototype."},
              {"@type": "Offer", "name": "The Build",
               "description": "Production AI systems, from voice agents to digital "
                              "employees, each ending in a model the client owns."},
              {"@type": "Offer", "name": "The Partnership",
               "description": "An embedded AI engineer plus standing AI leadership, "
                              "monthly."}]}
    return page("AI Consulting for Alaska Businesses - Alaska AI",
                "AI consulting and builds for Alaska businesses. Agentic systems, "
                "digital employees and paperwork engines, scoped and priced with you "
                "on a call.",
                body, "../", "services", today, site_url, "services/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Services", "services/")])


def services_thanks_page(today, site_url):
    """Where the lead form redirects after FormSubmit relays a submission. A
    fresh lead is warmest right now, so the primary action here is to book the
    call, not to wander off into the archive."""
    if BOOKING_URL:
        thanks_ctas = (f'<a class="cta gold" href="{BOOKING_URL}" target="_blank" '
                       'rel="noopener">BOOK A FREE INTRO CALL</a>\n'
                       '  <a class="cta ghost" href="../../archive/">READ THE DAILY BEAT</a>')
        thanks_line = ("Rather talk it through now? Grab a free intro call below and skip "
                       "the wait.")
    else:
        thanks_ctas = ('<a class="cta gold" href="../../archive/">READ THE DAILY BEAT</a>\n'
                       '  <a class="cta ghost" href="../">BACK TO SERVICES</a>')
        thanks_line = "While you wait, the day's deck is worth a swipe."
    body = f"""<div class="hero" style="min-height:56vh;padding-top:12vh">
<div class="chip kind">APPLICATION RECEIVED</div>
<h1 style="margin-top:14px">Got it. Want to <em>skip the wait</em></h1>
<p class="tag">Your note is in and a person reads every one, you get a straight answer within
one business day. {thanks_line}</p>
<div class="ctarow">
  {thanks_ctas}
</div>
</div>"""
    return page("Application received - Alaska AI",
                "Your Field Study application is in. You get a straight answer either way.",
                body, "../../", "services", today, site_url, "services/thanks/",
                noindex=True)


def contact_page(today, site_url):
    """The general contact form, reached from the mail icon in the footer.

    It posts to the SAME FormSubmit endpoint as the services lead form, which
    is what puts it in docket@alaskaaihq.com. That is deliberate rather than
    lazy: a second endpoint would be a second address to keep alive, and the
    first time one of them silently stopped relaying, nobody would find out
    from the site. `_subject` is what separates the two in the inbox.

    Kept deliberately short. The services form qualifies a lead and asks seven
    questions to do it. This one exists for the reader who has a question, so
    asking them to scope a project before they can ask it would lose exactly
    the message it is here to collect.
    """
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>Say <em>hello</em></h1>
<p class="tag">A question about the docket, a correction, a story worth chasing, or work you
want built. It all lands in the same inbox and a person reads every one.</p>
</div>
<h2 data-reveal>Send us a note</h2>
<p class="sub" data-reveal>You get an answer within one business day. If you would rather
just email, we are at docket@alaskaaihq.com.</p>
<form class="leadform" data-reveal action="https://formsubmit.co/228f72bce4f9b0e50b49d8d501374771" method="POST">
  <input type="hidden" name="_subject" value="New Alaska AI message (contact form)">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_next" value="{site_url}/contact/thanks/">
  <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="lf-grid">
    <label>Your name<input type="text" name="name" required autocomplete="name"></label>
    <label>Email<input type="email" name="email" required autocomplete="email"></label>
  </div>
  <label>Business or organization<input type="text" name="business" autocomplete="organization"
  placeholder="Optional"></label>
  <label>What is on your mind?<textarea name="message" rows="5" required
  placeholder="Ask us anything. A question about a tracked decision, a correction, or something you want built."></textarea></label>
  <div class="ctarow">
    <button class="cta gold" type="submit">SEND IT</button>
    <a class="cta ghost" href="../services/">SEE WHAT WE BUILD</a>
  </div>
</form>
<div class="about-line" data-reveal><p>FormSubmit is our form processor. It receives your
name, email, optional business or organization, and message and forwards your inquiry to
Alaska AI so we can reply. We do not sell your address or add you to a mailing list.
The docket's deadline alerts are a separate thing you opt into yourself.
See the <a class="proselink" href="../privacy/">privacy page</a>.</p></div>"""
    ld = {"@context": "https://schema.org", "@type": "ContactPage",
          "url": f"{site_url}/contact/", "name": "Contact Alaska AI",
          "about": {"@id": org_id(site_url)}}
    return page("Contact Alaska AI",
                "Send Alaska AI a note. Questions about the docket, corrections, "
                "story tips, or AI work you want built for an Alaska business.",
                body, "../", "contact", today, site_url, "contact/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Contact", "contact/")])


def contact_thanks_page(today, site_url):
    """Where the contact form redirects after FormSubmit relays it. noindex,
    same as the services thanks page, because a confirmation with no content
    of its own is not a page anyone should reach from a search result."""
    body = """<div class="hero" style="min-height:56vh;padding-top:12vh">
<div class="chip kind">MESSAGE RECEIVED</div>
<h1 style="margin-top:14px">Got it. We will <em>write back</em></h1>
<p class="tag">Your note is in and a person reads every one. You get an answer within one
business day. While you wait, the day's deck is worth a swipe.</p>
<div class="ctarow">
  <a class="cta gold" href="../../archive/">READ THE DAILY BEAT</a>
  <a class="cta ghost" href="../../docket/">OPEN THE DOCKET</a>
</div>
</div>"""
    return page("Message received - Alaska AI",
                "Your note is in. A person reads every one.",
                body, "../../", "contact", today, site_url, "contact/thanks/",
                noindex=True)


def scan_page(today, site_url):
    """The Bottleneck Scanner tool page (backend lives in the alaska-ai-scanner
    repo, Supabase Edge Functions + an API-triggered Claude routine). Three
    modes in one page, a full form (prefilled from ?url= when the homepage
    section submits here), a waiting room that polls scan-result, and the
    finished scan rendered in a sandboxed iframe. The function URL and the
    publishable key are public by design, the database itself is unreachable
    from the browser.

    The waiting room is this site's own port of the reference view in
    alaska-ai-scanner web/scan.html (vendored at vendor/scanner/scan.html).
    The two implementations are deliberately NOT copies of each other, they
    share a contract and nothing else. Markup, classes, fonts and tokens here
    are this site's. scripts/scanner_sync_check.py guards the shared contract
    (function base URL, publishable key, Turnstile sitekey, the phase list,
    the endpoint names) and ignores markup entirely."""
    body = """<style>
/* ---------- the waiting room, this page only, site tokens throughout ---------- */
.sky{opacity:var(--skyglow,1);transition:opacity 1.4s ease;}
.sw-head{display:flex;align-items:center;gap:28px;flex-wrap:wrap;margin:4vh 0 34px;}
.sw-ring{position:relative;width:106px;height:106px;flex:none;}
.sw-ring svg{display:block;width:100%;height:100%;transform:rotate(-90deg);}
.sw-ring .trk{stroke:var(--line);}
.sw-ring .bar{stroke:url(#swgrad);stroke-linecap:round;
transition:stroke-dashoffset .9s cubic-bezier(.3,.9,.3,1);}
.sw-ring b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
font-family:JBMono,monospace;font-weight:500;font-size:20px;color:var(--gold);
font-variant-numeric:tabular-nums;}
.sw-ring.beat .bar{filter:drop-shadow(0 0 9px rgba(255,199,44,.8));}
.sw-headtx{flex:1;min-width:min(100%,270px);}
.sw-h1{font-family:Fraunces,serif;font-weight:540;font-size:clamp(27px,3.8vw,38px);
line-height:1.1;letter-spacing:-.01em;color:var(--snow);margin:0 0 10px;}
.sw-headtx p{color:var(--mute);font-size:15.5px;max-width:62ch;margin:0;}
.sw-clock{font-family:JBMono,monospace;font-size:11.5px;letter-spacing:.13em;
color:#728aad;margin-top:12px;}
.sw-lab{font-family:JBMono,monospace;font-size:11px;letter-spacing:.18em;
color:#728aad;margin:0 0 10px;}

/* the four agents, lit by the phase on the feed */
.sw-roster{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 26px;}
.sw-agent{position:relative;overflow:hidden;border:1px solid var(--line);border-radius:12px;
padding:14px 14px 15px;background:linear-gradient(165deg,var(--panel) 0%,var(--deep) 100%);
transition:border-color .45s,box-shadow .45s;}
.sw-agent .dot{display:inline-block;width:7px;height:7px;border-radius:50%;
background:#33475f;margin-right:8px;vertical-align:middle;}
.sw-agent .nm{font-family:JBMono,monospace;font-size:11.5px;letter-spacing:.11em;color:var(--mute);}
.sw-agent .role{display:block;font-size:12.5px;color:#728aad;margin-top:8px;line-height:1.4;}
.sw-agent .tick{display:none;position:absolute;top:13px;right:13px;font-family:JBMono,monospace;
font-size:9.5px;letter-spacing:.14em;color:var(--blue);}
.sw-agent.on{border-color:rgba(255,199,44,.5);
box-shadow:0 0 0 1px rgba(255,199,44,.09),0 12px 34px rgba(0,0,0,.4);}
.sw-agent.on .dot{background:var(--gold);animation:swpulse 1.4s ease-in-out infinite;}
.sw-agent.on .nm{color:var(--gold);}
.sw-agent.on::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;
background:linear-gradient(90deg,transparent,var(--gold),transparent);
background-size:55% 100%;background-repeat:no-repeat;animation:swsweep 1.7s linear infinite;}
.sw-agent.did{border-color:#2c5876;}
.sw-agent.did .dot{background:var(--blue);}
.sw-agent.did .tick{display:block;}
@keyframes swpulse{0%,100%{opacity:1;transform:scale(1);}50%{opacity:.4;transform:scale(.72);}}
@keyframes swsweep{from{background-position:-60% 0;}to{background-position:160% 0;}}

/* the rink */
.sw-rink{position:relative;height:236px;border:1px solid var(--line);border-radius:14px;
overflow:hidden;background:linear-gradient(180deg,rgba(90,200,240,.07),rgba(2,6,15,0) 68%);}
/* The wave rides the svg element, never the path inside it. A transform on an
   SVG path is a layout every frame in Chromium, 1200 a minute measured sitting
   still; the same animation on the svg box is 81. The origin is left at its
   default 50% 50% deliberately: a path transforms about the centre of the view
   box, and since the view box maps onto the whole rink, the centre of the svg
   element is the same point. Pinning it to 0 0 moves the wave visibly.
   The opacity sits on the wrapper, NOT on each svg. Two waves at .4 each
   composite to more than the two of them under a single .4, so putting it on
   both lightened every pixel where they overlap. */
.sw-aurs{position:absolute;inset:0;opacity:.4;}
.sw-aur{position:absolute;inset:0;width:100%;height:100%;
animation:swwave 15s ease-in-out infinite alternate;}
.sw-aur.b{animation-duration:21s;animation-direction:alternate-reverse;}
@keyframes swwave{from{transform:translateX(-4%) scaleY(.92);}to{transform:translateX(5%) scaleY(1.1);}}
.sw-ice{position:absolute;left:0;right:0;bottom:0;height:52px;
background:linear-gradient(180deg,rgba(244,248,255,.11),rgba(244,248,255,.03));
border-top:1px solid rgba(244,248,255,.14);}
.sw-flake{position:absolute;top:0;width:3px;height:3px;border-radius:50%;
background:var(--snow);opacity:.45;animation:swfall linear infinite;}
@keyframes swfall{from{transform:translateY(-14px);}to{transform:translateY(248px);}}
.sw-bear{position:absolute;bottom:22px;width:116px;height:147px;transform-origin:50% 92%;}
.sw-bear svg{display:block;width:100%;height:100%;}
.sw-bear.l{left:calc(50% - 112px);animation:swjabl 2.5s ease-in-out infinite;}
.sw-bear.r{right:calc(50% - 112px);animation:swjabr 2.5s ease-in-out infinite;}
@keyframes swjabl{0%,100%{transform:translateX(0) rotate(0deg);}
44%{transform:translateX(13px) rotate(6deg);}56%{transform:translateX(7px) rotate(2deg);}}
@keyframes swjabr{0%,100%{transform:scaleX(-1) translateX(0) rotate(0deg);}
48%{transform:scaleX(-1) translateX(13px) rotate(6deg);}
60%{transform:scaleX(-1) translateX(7px) rotate(2deg);}}
.sw-hit{position:absolute;left:50%;top:40px;transform:translateX(-50%) scale(0);
font-family:JBMono,monospace;font-weight:500;font-size:15px;letter-spacing:.16em;
color:var(--gold);text-shadow:0 0 18px rgba(255,199,44,.55);
animation:swhit 2.5s ease-in-out infinite;}
@keyframes swhit{0%,40%{transform:translateX(-50%) scale(0);opacity:0;}
50%{transform:translateX(-50%) scale(1.16);opacity:1;}
66%{transform:translateX(-50%) scale(1);opacity:.9;}
80%,100%{transform:translateX(-50%) scale(.6);opacity:0;}}
.sw-round{position:absolute;top:12px;left:0;right:0;text-align:center;
font-family:JBMono,monospace;font-size:10.5px;letter-spacing:.2em;color:#728aad;}
.sw-quip{text-align:center;color:var(--body);font-size:15.5px;min-height:50px;
padding:15px 12px 0;margin:0;transition:opacity .4s;}

/* every one of these is counted off the feed */
.sw-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:4px 0 0;}
.sw-stat{border:1px solid var(--line);border-radius:12px;padding:16px 12px;text-align:center;
background:linear-gradient(165deg,var(--panel) 0%,var(--deep) 100%);}
.sw-stat b{display:block;font-family:JBMono,monospace;font-weight:500;font-size:26px;
color:var(--snow);line-height:1.05;font-variant-numeric:tabular-nums;}
.sw-stat span{display:block;font-family:JBMono,monospace;font-size:9.5px;letter-spacing:.15em;
color:#728aad;margin-top:9px;}

/* the three calls, cycling, so the wait sells the honesty before the page does */
.sw-calls{margin:16px 0 0;border:1px solid var(--line);border-radius:14px;padding:20px 22px 22px;
background:linear-gradient(170deg,var(--panel) 0%,var(--deep) 88%);}
.sw-chips{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0 15px;}
.sw-chip{font-family:JBMono,monospace;font-size:10.5px;letter-spacing:.12em;
border:1px solid var(--line);border-radius:999px;padding:6px 13px;color:#728aad;
transition:color .45s,border-color .45s,background .45s;}
.sw-chip.lit{color:var(--c);border-color:var(--c);background:rgba(255,255,255,.04);}
.sw-line{color:var(--body);font-size:15px;min-height:50px;margin:0;max-width:74ch;
transition:opacity .4s;}

/* terminal feed */
.sw-term{margin:16px 0 0;border:1px solid var(--line);border-radius:12px;
background:rgba(5,11,22,.72);padding:0 18px 14px;}
.sw-term .sw-lab{border-bottom:1px solid var(--line);padding:15px 0 11px;margin:0;}
.sw-ln{display:flex;gap:14px;padding:8px 0;font-family:JBMono,monospace;font-size:13px;
color:var(--mute);animation:swin .4s ease;}
@keyframes swin{from{opacity:0;transform:translateY(-4px);}}
.sw-ln:last-child{color:var(--snow);}
.sw-ln:last-child .sw-x::after{content:"_";color:var(--gold);margin-left:3px;
animation:swblink 1.1s step-end infinite;}
@keyframes swblink{50%{opacity:0;}}
.sw-t{color:var(--blue);font-size:11.5px;letter-spacing:.06em;white-space:nowrap;padding-top:2px;}

/* the leave-your-email moment */
.sw-scrim{position:fixed;inset:0;z-index:99;display:flex;align-items:center;justify-content:center;
padding:22px;background:rgba(2,6,15,.82);backdrop-filter:blur(4px);
-webkit-backdrop-filter:blur(4px);animation:swfade .25s ease;}
@keyframes swfade{from{opacity:0;}}
.sw-modal{width:100%;max-width:452px;border:1px solid rgba(255,199,44,.34);border-radius:14px;
padding:28px;background:linear-gradient(170deg,var(--panel2) 0%,var(--panel) 100%);
box-shadow:0 30px 90px rgba(0,0,0,.7);animation:swpop .3s cubic-bezier(.2,.9,.3,1.25);}
@keyframes swpop{from{opacity:0;transform:translateY(14px) scale(.96);}}
.sw-modal h3{font-family:Fraunces,serif;font-weight:540;font-size:23px;color:var(--snow);
margin:0 0 10px;line-height:1.2;}
.sw-modal p{color:var(--mute);font-size:15px;margin:0 0 18px;}
.sw-row{display:flex;gap:10px;flex-wrap:wrap;}
.sw-modal input{flex:1;min-width:200px;background:rgba(10,22,38,.85);border:1px solid var(--line);
border-radius:6px;padding:12px 14px;color:var(--snow);font-family:Manrope,system-ui,sans-serif;
font-size:15px;transition:border-color .2s;}
.sw-modal input:focus{border-color:var(--gold);outline:none;}
.sw-modal input::placeholder{color:#728aad;}
.sw-modal .cta{border:none;cursor:pointer;font-family:JBMono,monospace;}
.sw-modal .ok{color:var(--green);font-size:15px;}
.sw-skip{text-align:center;margin-top:16px;}
.sw-skip a{font-family:JBMono,monospace;font-size:11px;letter-spacing:.12em;color:#728aad;
cursor:pointer;text-decoration:none;border-bottom:1px solid rgba(95,115,144,.4);}
.sw-skip a:hover{color:var(--snow);}
.sw-err{font-family:JBMono,monospace;font-size:11px;letter-spacing:.06em;color:#ff9e9e;
margin-top:12px;min-height:16px;}
.sw-frame{width:100%;border:0;min-height:86vh;border-radius:12px;background:var(--night);}
@media(max-width:720px){
  .sw-roster{grid-template-columns:repeat(2,1fr);}
  .sw-ring{width:84px;height:84px;}
  .sw-head{gap:18px;}
  .sw-bear{width:94px;height:119px;}
  .sw-bear.l{left:calc(50% - 91px);}
  .sw-bear.r{right:calc(50% - 91px);}
}
@media (prefers-reduced-motion:reduce){
  .sw-bear.l,.sw-bear.r,.sw-hit,.sw-flake,.sw-aur,.sw-agent.on .dot,
  .sw-agent.on::after,.sw-ln,.sw-scrim,.sw-modal{animation:none;}
  .sw-bear.r{transform:scaleX(-1);}
  .sw-hit{opacity:1;transform:translateX(-50%) scale(1);}
  .sw-quip,.sw-line,.sw-ring .bar{transition:none;}
}
</style>
<div class="hero" id="scanhero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">FREE &middot; ABOUT 20 MINUTES OF REAL RESEARCH &middot; NO SIGNUP TO SEE IT</div>
<h1 style="margin-top:14px">Would AI actually help <em>your business</em></h1>
<p class="tag">Drop your website. A team of research agents reads your own public pages and
hands back an honest map. The pockets where AI earns its place, the ones where a plain rule
wins first, and the ones it should not touch at all. When the honest answer is that you do
not need AI, it says so. That is the point.</p>
</div>
<div id="scanapp">
<form class="leadform" id="scanform" style="max-width:640px">
  <label>Your website<input type="text" name="url" id="f-url" required
    placeholder="yourbusiness.com" autocomplete="url" inputmode="url"></label>
  <label>Booking or scheduling link, optional<input type="text" name="booking" id="f-booking"
    placeholder="yourbusiness.com/book"></label>
  <label>A current job posting, optional but a strong signal<textarea name="jobs" id="f-jobs"
    placeholder="Paste a job post or its link"></textarea></label>
  <label>Email, optional. The scan takes 15 to 30 minutes of real research. Leave this and we
  will email your link the moment it is ready. One email, no list, no spam.
  <input type="email" name="notify" id="f-notify" placeholder="you@yourbusiness.com"></label>
  <div id="ts-slot"></div>
  <button class="cta gold" id="f-go" type="submit">SCAN MY BUSINESS</button>
  <p class="fineprint" id="f-err" style="color:#ff9e9e"></p>
</form>
<p class="fineprint">We fetch only your own public pages. We never fetch or reference another
company, and we never promise outcomes. The scan describes bottlenecks with a source for
every observation.</p>
</div>
<script>
(function(){
  var FN = "https://gsuvfpnyzebycqhsekus.supabase.co/functions/v1";
  var PUBKEY = "sb_publishable_7Ax5z5BRwIGspG4ok4Hv1Q_6ZpN5fnl";
  // Cloudflare Turnstile sitekey (public). Empty string = widget off. When the
  // matching secret is set server-side the gatekeeper requires the token.
  var TS_SITEKEY = "0x4AAAAAAD7e1lYKOUSxa5sV";
  var HEADERS = { "content-type": "application/json", "apikey": PUBKEY,
                  "authorization": "Bearer " + PUBKEY };
  var app = document.getElementById("scanapp");
  var params = new URLSearchParams(location.search);
  var token = params.get("token");
  var pre = params.get("url");
  var startedAt = Date.now();

  function esc(s){ return String(s == null ? "" : s).replace(/[&<>"]/g, function(c){
    return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }

  // ------------------------------ the contract ------------------------------
  // The routine's progress phases in order (scan_routine.md, THE PROGRESS
  // FEED). Every note the backend writes carries one of these on its "phase"
  // key, and the ring, the roster and the quips all read it from there.
  var PHASES = ["claim","footprint","industry","feasibility","assemble","critic","render","done"];
  var PHASE_PCT = { claim:6, footprint:24, industry:44, feasibility:62, assemble:72,
                    critic:84, render:95, done:100 };

  // Four agents run, so the page says four. Never inflate the crew.
  var AGENTS = [
    { k:"footprint", n:"FOOTPRINT",    r:"reads your own public pages",
      on:["footprint"] },
    { k:"industry",  n:"INDUSTRY",     r:"finds what already shipped in your field",
      on:["industry"] },
    { k:"mapper",    n:"FEASIBILITY",  r:"ladders each pocket to its lowest honest rung",
      on:["feasibility","assemble"] },
    { k:"critic",    n:"HONESTY GATE", r:"tries to kill anything it can't source",
      on:["critic"] }
  ];

  // The bears comment on the phase the feed is actually reporting.
  var QUIPS = {
    claim: ["Warming up. The bears are stretching.",
            "Queued. Bear one is already skeptical."],
    footprint: ["The bears are arguing about your booking flow.",
                "Bear two read your careers page and has opinions.",
                "Reading your actual pages. No guessing allowed in this rink."],
    industry: ["Off to see what your industry has already shipped.",
               "Bear one wants a source. Bear one always wants a source.",
               "They are hunting the published failures too. Those carry more signal."],
    feasibility: ["Bear one says rules first. Bear two wants an agent.",
                  "Somebody said the words voice agent and it got heated.",
                  "Bear one is checking whether a spreadsheet already does this."],
    assemble: ["They are laying the pockets out in order.",
               "Bear two is still lobbying for the chatbot."],
    critic: ["The honesty gate is trying to kill our own findings.",
             "Anything without a source is getting cut right now.",
             "Bear two wanted to add a chatbot. It did not survive review."],
    render: ["Writing your page. Nearly there.",
             "Setting the type. The bears are shaking hands."]
  };
  var SPARE = ["Real research takes real minutes. The bears are the entertainment.",
               "Still reading. Still refusing to make anything up.",
               "The bears agree on one thing, most of this is not an AI problem."];

  // The three calls the scan can make. No outcome is promised anywhere here.
  var CALLS = [
    "AI earns its place on this pocket. The scan names the lowest rung that clears the "
      + "bar and the human check that stays on it.",
    "A scale, a barcode, a plain rule, or software you already pay for does this better. "
      + "The scan says so, and it does not sell you a model.",
    "AI should not go near this one. Low volume, safety critical, or the data does not "
      + "exist. Naming these is what makes the rest worth reading."
  ];

  // Reared up on the hind legs, front paw swiping. The head is ONE smooth
  // shape tapering straight into a small black nose, with two small close set
  // eyes, no separate muzzle patch and no mouth line.
  var BEAR = '<svg viewBox="0 0 120 152" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
    + '<ellipse cx="32" cy="140" rx="17" ry="8" fill="#c6d5e9"/>'
    + '<ellipse cx="34" cy="114" rx="16" ry="26" fill="#cfdcee" transform="rotate(6 34 114)"/>'
    + '<ellipse cx="72" cy="96" rx="18" ry="9" fill="#c6d5e9" transform="rotate(20 72 96)"/>'
    + '<ellipse cx="60" cy="142" rx="18" ry="8" fill="#e2eaf6"/>'
    + '<ellipse cx="58" cy="116" rx="17" ry="27" fill="#e8eff9"/>'
    + '<ellipse cx="50" cy="86" rx="29" ry="34" fill="#f4f8ff"/>'
    + '<circle cx="50" cy="22" r="7.5" fill="#f4f8ff"/>'
    + '<circle cx="74" cy="17" r="7.5" fill="#f4f8ff"/>'
    + '<circle cx="50" cy="22" r="3.4" fill="#c9a9ae"/>'
    + '<circle cx="74" cy="17" r="3.4" fill="#c9a9ae"/>'
    + '<path fill="#f4f8ff" d="M40,44 C40,26 52,16 68,16 C82,16 94,22 99,32 '
    + 'C102,37 103,41 103,44 C103,49 100,52 94,54 C82,58 62,64 50,58 C42,54 40,50 40,44 Z"/>'
    + '<ellipse cx="99" cy="45" rx="4.6" ry="3.8" fill="#141c28"/>'
    + '<ellipse cx="97.8" cy="43.8" rx="1.3" ry="0.9" fill="#59647a"/>'
    + '<circle cx="66" cy="32" r="3" fill="#141c28"/>'
    + '<circle cx="80" cy="35" r="2.7" fill="#141c28"/>'
    + '<ellipse cx="86" cy="80" rx="20" ry="10" fill="#e8eff9" stroke="rgba(2,6,15,.2)" '
    + 'stroke-width="1.4" transform="rotate(-28 86 80)"/>'
    + '<circle cx="103" cy="69" r="6.5" fill="#d7e2f2" stroke="rgba(2,6,15,.2)" stroke-width="1.4"/>'
    + '</svg>';

  var CIRC = 263.9; // 2 * pi * r, r = 42
  var quipI = 0, callI = 0, quipT = null, callT = null, clockT = null, modalT = null;
  // The poll's own handle, so a hidden tab can stand the loop down and a
  // returning one can pick it straight back up.
  var pollT = null, pollDue = false;
  var lastPhase = "claim", modalUp = false;
  // How many notes the terminal has rendered, and the identity of the last one.
  // Together they answer "did this feed simply grow" in two comparisons, which
  // is what lets a new note be appended instead of the whole terminal rebuilt.
  var feedCount = 0, feedTail = null;
  // The run is over, one way or another. Nothing may paint, poll or pop after
  // this flips, which is what keeps the email modal off a finished report.
  var settled = false;
  // The most notes we have painted. progress is append only, so a reply
  // carrying fewer is a bad read, never news.
  var seen = 0, feedNotes = [];

  function store(k){ try { return localStorage.getItem(k) === "1"; } catch(e){ return false; } }
  function mark(k){ try { localStorage.setItem(k, "1"); } catch(e){} }
  // The decorative loop on its own. A backgrounded tab stops these and a tab
  // coming back restarts them, which must NOT touch the email timer: cancelling
  // that on every hide would mean anyone who glanced away in the first 45
  // seconds never got offered the email at all.
  function stopDecor(){
    clearInterval(quipT); clearInterval(callT); clearInterval(clockT);
  }
  // Every timer the page owns, including the two setTimeouts. An earlier
  // version listed only the intervals, so the 45s email modal survived the
  // teardown and dropped itself over finished reports.
  function stopTimers(){
    stopDecor(); clearTimeout(modalT); clearTimeout(pollT);
  }
  // The modal lives on document.body, so replacing the app does not remove it.
  // Every ending has to sweep it, or a modal opened a minute earlier sits on
  // top of the report or the error asking for an email.
  function dropModal(){
    var s = document.querySelectorAll(".sw-scrim");
    for (var k = 0; k < s.length; k++) {
      if (s[k].parentNode) { s[k].parentNode.removeChild(s[k]); }
    }
  }
  function hideHero(){
    var h = document.getElementById("scanhero");
    if (h) { h.style.display = "none"; }
  }

  function currentPhase(notes){
    var best = -1;
    for (var i = 0; i < notes.length; i++) {
      var j = PHASES.indexOf(notes[i] && notes[i].phase);
      if (j > best) { best = j; }
    }
    return best < 0 ? "claim" : PHASES[best];
  }

  // Creep a little inside a phase so a long step never looks frozen, but never
  // past the next phase's floor. The number on the ring stays honest.
  function pctFor(phase, mins){
    var base = PHASE_PCT[phase], next = PHASES[PHASES.indexOf(phase) + 1];
    if (base === undefined) { base = 6; }
    var ceil = next && PHASE_PCT[next] !== undefined ? PHASE_PCT[next] : 100;
    var creep = Math.min(ceil - base - 1, Math.max(0, mins - 1) * 1.2);
    return Math.min(100, Math.round(base + Math.max(0, creep)));
  }

  function cycleQuip(now){
    var q = document.getElementById("sw-quip");
    if (!q) { return; }
    var pool = (QUIPS[lastPhase] || []).concat(SPARE);
    var next = pool[quipI % pool.length];
    quipI++;
    if (now) { q.textContent = next; return; }
    q.style.opacity = 0;
    setTimeout(function(){ q.textContent = next; q.style.opacity = 1; }, 380);
  }

  function cycleCall(now){
    var line = document.getElementById("sw-line");
    if (!line) { return; }
    var i = callI % 3;
    for (var k = 0; k < 3; k++) {
      var c = document.getElementById("sw-chip" + k);
      if (c) { c.className = "sw-chip" + (k === i ? " lit" : ""); }
    }
    callI++;
    if (now) { line.textContent = CALLS[i]; return; }
    line.style.opacity = 0;
    setTimeout(function(){ line.textContent = CALLS[i]; line.style.opacity = 1; }, 380);
  }

  function shell(){
    hideHero();
    var flakes = "", i;
    for (i = 0; i < 16; i++) {
      flakes += '<div class="sw-flake" style="left:' + ((i * 6.3 + 3) % 97) +
        '%;animation-duration:' + (6 + (i % 5) * 2.2) + 's;animation-delay:-' +
        ((i % 7) * 1.3) + 's"></div>';
    }
    var roster = "";
    for (i = 0; i < AGENTS.length; i++) {
      roster += '<div class="sw-agent" id="sw-ag-' + AGENTS[i].k + '">' +
        '<span class="tick">DONE</span><span class="dot"></span>' +
        '<span class="nm">' + esc(AGENTS[i].n) + '</span>' +
        '<span class="role">' + esc(AGENTS[i].r) + '</span></div>';
    }
    app.innerHTML =
      '<div class="sw-head">' +
        '<div class="sw-ring" id="sw-ring">' +
          '<svg viewBox="0 0 96 96" aria-hidden="true"><defs>' +
          '<linearGradient id="swgrad" x1="0" y1="0" x2="1" y2="1">' +
          '<stop offset="0%" stop-color="#ffc72c"/><stop offset="100%" stop-color="#5ac8f0"/>' +
          '</linearGradient></defs>' +
          '<circle class="trk" cx="48" cy="48" r="42" fill="none" stroke-width="7"/>' +
          '<circle class="bar" id="sw-bar" cx="48" cy="48" r="42" fill="none" stroke-width="7" ' +
          'stroke-dasharray="' + CIRC + '" stroke-dashoffset="' + CIRC + '"/></svg>' +
          '<b id="sw-pct">0%</b>' +
        '</div>' +
        '<div class="sw-headtx"><h2 class="sw-h1">Deep scan running</h2>' +
        '<p>Four specialist agents are on this one. They read your own public pages, hunt ' +
        'published results in your industry anywhere in the world, ladder every pocket to its ' +
        'lowest honest rung, then try to kill anything they can\\\'t source.</p>' +
        '<div class="sw-clock" id="sw-clock"></div></div>' +
      '</div>' +
      '<p class="sw-lab">THE CREW ON YOUR SCAN</p>' +
      '<div class="sw-roster">' + roster + '</div>' +
      '<div class="sw-rink">' +
        // Two svg elements rather than one carrying two paths, because the
        // wave animation lives on the svg BOX now instead of on the path.
        // Animating transform on an SVG path forces a full layout every frame:
        // measured at 1200 layouts a minute sitting still, and moving the same
        // animation up to the svg element takes that to 81. Each svg carries
        // its own gradient so neither depends on an id defined in the other.
        '<div class="sw-aurs">' +
        '<svg class="sw-aur a" viewBox="0 0 400 200" preserveAspectRatio="none" aria-hidden="true">' +
        '<defs><linearGradient id="swau1" x1="0" y1="0" x2="0" y2="1">' +
        '<stop offset="0%" stop-color="#3ce6b4" stop-opacity=".42"/>' +
        '<stop offset="100%" stop-color="#3ce6b4" stop-opacity="0"/></linearGradient></defs>' +
        '<path fill="url(#swau1)" d="M0,12 C70,52 130,-14 200,22 C270,58 330,4 400,34 ' +
        'L400,132 L0,132 Z"/></svg>' +
        '<svg class="sw-aur b" viewBox="0 0 400 200" preserveAspectRatio="none" aria-hidden="true">' +
        '<defs><linearGradient id="swau2" x1="0" y1="0" x2="0" y2="1">' +
        '<stop offset="0%" stop-color="#5ac8f0" stop-opacity=".32"/>' +
        '<stop offset="100%" stop-color="#5ac8f0" stop-opacity="0"/></linearGradient></defs>' +
        '<path fill="url(#swau2)" d="M0,40 C80,4 150,66 220,34 C290,2 350,54 400,26 ' +
        'L400,150 L0,150 Z"/></svg></div>' +
        flakes +
        '<div class="sw-ice"></div>' +
        '<div class="sw-round" id="sw-round"></div>' +
        '<div class="sw-bear l">' + BEAR + '</div>' +
        '<div class="sw-bear r">' + BEAR + '</div>' +
        '<div class="sw-hit">WHUMP</div>' +
      '</div>' +
      '<p class="sw-quip" id="sw-quip"></p>' +
      '<div class="sw-stats">' +
        '<div class="sw-stat"><b id="sw-pages">0</b><span>YOUR PAGES READ</span></div>' +
        '<div class="sw-stat"><b id="sw-ind">0</b><span>INDUSTRY CHECKS</span></div>' +
        '<div class="sw-stat"><b id="sw-gate">0</b><span>HONESTY GATE ROUNDS</span></div>' +
      '</div>' +
      '<div class="sw-calls"><p class="sw-lab">THE THREE CALLS IT CAN MAKE</p>' +
        '<div class="sw-chips">' +
        '<span class="sw-chip" id="sw-chip0" style="--c:#3ce6b4">AI WOULD HELP HERE</span>' +
        '<span class="sw-chip" id="sw-chip1" style="--c:#5ac8f0">A RULE LIKELY WINS FIRST</span>' +
        '<span class="sw-chip" id="sw-chip2" style="--c:#8da2be">NOT AN AI JOB</span>' +
        '</div><p class="sw-line" id="sw-line"></p></div>' +
      '<div class="sw-term"><p class="sw-lab">LIVE FEED</p><div id="sw-feed"></div></div>' +
      '<p class="fineprint">Real research takes 15 to 30 minutes. Keep this tab open, or ' +
      'bookmark this link and come back to it. It stays at this address.</p>';

    cycleQuip(true);
    cycleCall(true);
    startTimers();
  }

  // The quips, the bear calls and the clock. Split out from shell() so a tab
  // coming back into view can restart exactly these without rebuilding the room.
  function startTimers(){
    stopDecor();
    if (settled || document.hidden) { return; }
    quipT = setInterval(function(){ cycleQuip(false); }, 7000);
    callT = setInterval(function(){ cycleCall(false); }, 4600);
    clockT = setInterval(tickClock, 20000);
  }

  function put(id, v){ var e = document.getElementById(id); if (e) { e.textContent = v; } }

  // Only the things that move because time passed. The 20s tick used to call
  // paint(), which recounted the whole feed and re-derived the terminal in
  // order to advance a minute counter. Everything else on this screen changes
  // when the FEED changes, which is what the poll already handles.
  function tickClock(){
    var mins = Math.max(0, Math.round((Date.now() - startedAt) / 60000));
    var pct = pctFor(lastPhase, mins);
    var bar = document.getElementById("sw-bar");
    if (bar) { bar.setAttribute("stroke-dashoffset", String(CIRC * (1 - pct / 100))); }
    put("sw-pct", pct + "%");
    // the site's own sky brightens as the run advances
    document.body.style.setProperty("--skyglow", String(0.5 + 0.5 * (pct / 100)));
    put("sw-clock", (mins < 1 ? "just started" : "watching for " + mins + " min") +
      ", usually 15 to 30");
  }

  function paint(progress){
    // Normalize once, here, and nowhere else. progress is a raw jsonb column
    // written by hand-composed SQL, so it can arrive as a non-array or carry a
    // null element. Everything downstream then works on a plain array of real
    // objects and cannot throw, which matters because a throw inside paint
    // used to kill the poll loop for the life of the tab.
    var notes = [], i;
    if (progress && Object.prototype.toString.call(progress) === "[object Array]") {
      for (i = 0; i < progress.length; i++) {
        if (progress[i]) { notes.push(progress[i]); }
      }
    }
    var phase = currentPhase(notes);
    if (phase !== lastPhase) {
      lastPhase = phase;
      quipI = 0;
      cycleQuip(false);
      var ring = document.getElementById("sw-ring");
      if (ring) {
        ring.classList.add("beat");
        setTimeout(function(){ ring.classList.remove("beat"); }, 1400);
      }
    }

    // Every count below is read straight off the feed the routine wrote.
    // Nothing here is decoration and nothing here is inflated.
    //
    // Counters read the note's kind when the routine set one, and fall back to
    // the old phase shape for rows written before kind existed. Counting kind
    // is what keeps these true once the feed runs dense: a critic round that
    // emits ten notes is still one round.
    // The fallback is decided PER NOTE, never once for the whole feed. A
    // single flag was wrong: one kinded note flipped it for everything, so
    // every kind-less note fell out of the totals at once and a tile could
    // drop from 14 to 0 mid run while its 14 lines sat in the feed below.
    //
    // sync:counters begin
    // scripts/scanner_sync_check.py cuts this block out and RUNS it against
    // probe feeds, so keep it self contained: read only `notes`, declare
    // everything else, and leave nPages, nInd and nGate holding the three tile
    // values. Rename any of that and the check tells you which one it lost.
    var nPages = 0, nInd = 0, nGate = 0;
    for (var ci = 0; ci < notes.length; ci++) {
      var kd = notes[ci].kind;
      if (kd) {
        if (kd === "page")        { nPages++; }
        else if (kd === "search") { nInd++; }
        else if (kd === "round")  { nGate++; }
      } else {
        var ph = notes[ci].phase, nt = notes[ci].note || "";
        if (ph === "footprint" && /^reading /i.test(nt)) { nPages++; }
        else if (ph === "industry") { nInd++; }
        else if (ph === "critic")   { nGate++; }
      }
    }
    // sync:counters end
    put("sw-pages", nPages); put("sw-ind", nInd); put("sw-gate", nGate);

    tickClock();
    var round = document.getElementById("sw-round");
    if (round) {
      round.innerHTML = "ROUND " + (PHASES.indexOf(phase) + 1) + " &middot; " +
        esc(phase.toUpperCase());
    }

    var at = PHASES.indexOf(phase);
    for (i = 0; i < AGENTS.length; i++) {
      var el = document.getElementById("sw-ag-" + AGENTS[i].k);
      if (!el) { continue; }
      var last = -1, working = false, j;
      for (j = 0; j < AGENTS[i].on.length; j++) {
        var idx = PHASES.indexOf(AGENTS[i].on[j]);
        if (idx > last) { last = idx; }
        if (AGENTS[i].on[j] === phase) { working = true; }
      }
      el.className = "sw-agent" + (working ? " on" : (last < at ? " did" : ""));
    }

    // The terminal is append only, so it is built append only. Rewriting
    // innerHTML restarted the swin slide on all nine rows for every note,
    // which under the dense feed meant the whole terminal flashed 60 to 120
    // times a run instead of one line arriving at a time. Rows already on
    // screen are left alone now and only genuinely new ones animate.
    //
    // The change test is two comparisons rather than a signature built over
    // every note, which was a 6 KB string concatenated on every poll and every
    // clock tick just to answer a yes or no question.
    var box = document.getElementById("sw-feed");
    if (box) {
      var tail = notes.length ? key(notes[notes.length - 1]) : "";
      // feedTail starts null, never "", so the very first paint of an empty
      // feed still renders the queued placeholder instead of an empty box.
      if (notes.length !== feedCount || tail !== feedTail) {
        // Grew from what is on screen, rather than changed underneath it.
        var grew = feedCount > 0 && notes.length > feedCount &&
                   notes[feedCount - 1] && key(notes[feedCount - 1]) === feedTail;
        if (grew) {
          for (i = Math.max(feedCount, notes.length - 9); i < notes.length; i++) {
            box.insertAdjacentHTML("beforeend", row(notes[i]));
          }
          while (box.children.length > 9) { box.removeChild(box.firstChild); }
        } else {
          var feed = "";
          for (i = Math.max(0, notes.length - 9); i < notes.length; i++) { feed += row(notes[i]); }
          box.innerHTML = feed || ('<div class="sw-ln"><span class="sw-t">now</span>' +
            '<span class="sw-x">queued, an agent is picking this up</span></div>');
        }
        feedCount = notes.length;
        feedTail = tail;
      }
    }
  }

  function key(n){ return n.at + "|" + n.note; }
  function row(n){
    return '<div class="sw-ln"><span class="sw-t">' + esc(n.at) +
      '</span><span class="sw-x">' + esc(n.note) + '</span></div>';
  }

  // --------------------- the leave-your-email moment ---------------------
  function emailModal(){
    // settled is the guard that matters. Offering to email someone their link
    // when the scan is already on their screen, or has already failed, reads
    // as the page not knowing what it just did.
    if (settled || modalUp || !token || store("swnotify." + token)) { return; }
    modalUp = true;
    var scrim = document.createElement("div");
    scrim.className = "sw-scrim";
    scrim.innerHTML = '<div class="sw-modal" role="dialog" aria-modal="true" ' +
      'aria-labelledby="sw-mh"><h3 id="sw-mh">This takes 15 to 30 minutes</h3>' +
      '<p>Real research is slow, and we would rather be slow than make something up. ' +
      'Leave your email and we will send your link the moment the scan finishes. ' +
      'One email, no list, no pitch.</p>' +
      '<div class="sw-row"><input id="sw-email" type="email" ' +
      'placeholder="you@yourbusiness.com" autocomplete="email">' +
      '<button class="cta gold" id="sw-send" type="button">SEND IT TO ME</button></div>' +
      '<p class="sw-err" id="sw-merr"></p>' +
      '<div class="sw-skip"><a id="sw-later">NO THANKS, I WILL WAIT HERE</a></div></div>';
    document.body.appendChild(scrim);

    // Dismissing is dismissing, however they do it. Only the NO THANKS link
    // used to be remembered, so Escape or a click on the backdrop brought the
    // same modal back 45 seconds into every later visit to the link. The
    // keydown listener comes off with it, so a closed modal stops holding a
    // detached subtree and its fetch closure alive.
    function onKey(e){ if (e.key === "Escape") { close(); } }
    function close(){
      mark("swnotify." + token);
      document.removeEventListener("keydown", onKey);
      if (scrim.parentNode) { scrim.parentNode.removeChild(scrim); }
    }
    scrim.querySelector("#sw-later").addEventListener("click", close);
    scrim.addEventListener("click", function(e){ if (e.target === scrim) { close(); } });
    document.addEventListener("keydown", onKey);
    var input = scrim.querySelector("#sw-email");
    if (input) { input.focus(); }

    scrim.querySelector("#sw-send").addEventListener("click", function(){
      var err = scrim.querySelector("#sw-merr"), btn = scrim.querySelector("#sw-send");
      var email = (input.value || "").trim();
      if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) {
        err.textContent = "that email does not look right"; return;
      }
      err.textContent = ""; btn.disabled = true; btn.textContent = "SAVING...";
      fetch(FN + "/scan-notify-me", { method: "POST", headers: HEADERS,
        body: JSON.stringify({ token: token, email: email }) })
        .then(function(r){ return r.json().then(function(d){ return { ok: r.ok, d: d }; }); })
        .then(function(x){
          if (!x.ok) { throw new Error(x.d.error || "could not save that"); }
          mark("swnotify." + token);
          var msg = x.d.already_done
            ? "Your scan is already finished, so it is loading on this page right now."
            : (x.d.already_set
                ? "An email is already attached to this scan, so the link is going there."
                : "We will email your link to " + esc(email) +
                  " the moment the scan finishes. You can close this tab.");
          scrim.querySelector(".sw-modal").innerHTML = '<h3>Saved</h3><p class="ok">' + msg +
            '</p><div class="sw-skip"><a id="sw-back">BACK TO THE BEARS</a></div>';
          scrim.querySelector("#sw-back").addEventListener("click", close);
        })
        .catch(function(ex){
          err.textContent = ex.message; btn.disabled = false; btn.textContent = "SEND IT TO ME";
        });
    });
  }

  function fail(head, msg){
    settled = true;
    stopTimers();
    dropModal();
    hideHero();
    app.innerHTML = '<div class="sw-head" style="margin-top:6vh"><div class="sw-headtx">' +
      '<h2 class="sw-h1">' + head + '</h2><p>' + msg + '</p>' +
      '<p class="fineprint"><a href="./">RUN IT AGAIN</a></p></div></div>';
  }

  function poll(){
    shell();
    paint([]);
    // Give them a beat to watch the bears before asking for anything. The
    // handle goes in modalT so stopTimers() can cancel it on every ending.
    modalT = setTimeout(emailModal, 45000);
    // A slow scan is never given up on. The page keeps the feed alive at a
    // steady 5s for as long as the run takes, because a long run is still a
    // running run. A self scheduling timeout rather than setInterval, so a
    // slow response can never stack requests on top of each other.
    //
    // The ONE stop is a two hour safety net, for a run that wedges without
    // ever reporting done or failed. Nothing else ends the loop, and two
    // hours is four times the top of a real run, so a scan that is merely
    // slow will never see it. It also bounds a forgotten tab.
    var started = Date.now(), STOP_AFTER = 7200000;
    // scan-result names three errors. Two of them never fix themselves, so
    // asking again for two hours only fabricates a waiting room for a scan
    // that is not running. "lookup failed" is the read breaking rather than
    // the scan, which can pass, so it is tolerated for two minutes first.
    var DEAD = { "not found": 1, "bad token": 1 }, readFails = 0;
    // A tab nobody is looking at is asked to stand down rather than keep
    // pulling the whole feed every five seconds. Two hours in a background tab
    // was 1440 requests and about 8 MB fetched for a screen nobody could see.
    // Coming back polls at once, so the room is current the moment it is
    // looked at rather than up to five seconds stale.
    function next(){
      clearTimeout(pollT);
      if (settled) { return; }
      if (document.hidden) { pollDue = true; return; }
      pollT = setTimeout(tick, 5000);
    }
    document.addEventListener("visibilitychange", function(){
      if (settled) { return; }
      if (document.hidden) {
        stopDecor();
        clearTimeout(pollT);
        pollDue = true;
        return;
      }
      startTimers();
      tickClock();          // the minute counter caught up in one step
      if (pollDue) { pollDue = false; tick(); }
    });
    function tick(){
      var httpOk = true;
      // `since` says how many notes we already hold, so the reply can carry
      // only what is new. An older deployment ignores it and sends the whole
      // feed, which still works, see the reader below.
      fetch(FN + "/scan-result?token=" + encodeURIComponent(token) + "&since=" + seen,
            { headers: HEADERS })
        .then(function(r){ httpOk = r.ok; return r.json(); })
        // A rejected fetch (offline, DNS, CORS, dropped connection) never runs
        // the handler above, so httpOk kept its initial true and the empty
        // object carried no d.error. Control then fell past the failure branch
        // to readFails = 0, and a reader who had lost connectivity watched a
        // fully animated, apparently-progressing room for the whole two-hour
        // STOP_AFTER instead of the two-minute give-up this is built around.
        .catch(function(){ httpOk = false; return {}; })
        .then(function(d){
          if (d.status === "done" || d.status === "degraded") {
            settled = true;
            stopTimers();
            dropModal();
            document.body.style.setProperty("--skyglow", "1");
            var f = document.createElement("iframe");
            f.setAttribute("sandbox", "allow-forms allow-popups allow-top-navigation-by-user-activation");
            f.className = "sw-frame";
            // A finished row with no html is reachable, so say something
            // rather than hand them a blank box with no way forward.
            f.srcdoc = d.html || "<!doctype html><meta charset='utf-8'>" +
              "<body style='background:#02060f;color:#f4f8ff;font:16px/1.6 system-ui,sans-serif;" +
              "padding:40px'><p>Your scan finished but the page did not come back with it. " +
              "Reload this link and it should appear.</p>";
            app.innerHTML = "";
            app.appendChild(f);
            return;
          }
          if (d.status === "failed") {
            fail("That scan did not finish", "It happens when a site blocks reading or the " +
                 "footprint is unreachable.");
            return;
          }
          if (d.error && DEAD[d.error]) {
            if (d.error === "bad token") {
              fail("That link is not a scan we have",
                   "The token in this address is not one we issued, so there is nothing here "
                   + "to watch. Usually it means the link got cut short on its way to you.");
            } else {
              fail("That scan did not finish", "It happens when a site blocks reading or the "
                   + "footprint is unreachable.");
            }
            return;
          }
          if (d.error || !httpOk) {
            // The read is failing rather than the scan. Ride it out briefly,
            // then stop rather than animate a room we cannot see into.
            readFails++;
            if (readFails > 24) {
              fail("We can't read your scan right now",
                   "The scan itself may well be fine. Our reader has been failing for two "
                   + "minutes, so this page will not learn anything by asking again. Open "
                   + "this link again in a few minutes.");
              return;
            }
            next();
            return;
          }
          readFails = 0;
          // The reply carries either the whole feed or only what is new since
          // the last poll, and says which by whether progress_from is there.
          // A deployment that predates the cursor sends the whole feed and no
          // progress_from, which reads here as "from 0", so both work.
          //
          // Repaint only on a reply that accounts for at least as much feed as
          // is already shown. progress is append only, so anything shorter is a
          // bad read, and painting it would flash the ring, the roster and
          // every counter back to zero. An empty array is truthy, so the check
          // this replaced let exactly that through.
          if (Object.prototype.toString.call(d.progress) === "[object Array]") {
            var from = (typeof d.progress_from === "number") ? d.progress_from : 0;
            var total = (typeof d.progress_len === "number")
              ? d.progress_len : from + d.progress.length;
            if (from === 0) {
              if (total >= seen) { seen = total; feedNotes = d.progress; paint(feedNotes); }
            } else if (from === seen && total >= seen) {
              if (d.progress.length) {
                seen = total;
                feedNotes = feedNotes.concat(d.progress);
                paint(feedNotes);
              }
            } else {
              // We and the server disagree about how much we hold. Ask for the
              // whole feed next time rather than stitching a gap into the
              // terminal and reporting counts with a hole in them.
              seen = 0;
            }
          }
          if (Date.now() - started > STOP_AFTER) {
            fail("This page has been watching for two hours",
                 "That is well past the longest real scan and nothing has come back, so it "
                 + "has stopped asking. If you left an email we will still send your link "
                 + "when it lands. Otherwise open this link again to pick the watch back up.");
            return;
          }
          next();
        })
        // The last line of defence. Anything thrown above lands here, and
        // without it the loop simply stopped, with no error on screen and the
        // two hour net dead too, because the net lives inside that handler.
        .catch(function(){ next(); });
    }
    next();
  }

  function wire(){
    if (pre) { document.getElementById("f-url").value = pre; }
    if (TS_SITEKEY) {
      document.getElementById("ts-slot").innerHTML =
        '<div class="cf-turnstile" data-sitekey="' + esc(TS_SITEKEY) + '" data-theme="dark"></div>';
      var s = document.createElement("script");
      s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js";
      s.async = true; s.defer = true;
      document.head.appendChild(s);
    }
    document.getElementById("scanform").addEventListener("submit", function(e){
      e.preventDefault();
      var btn = document.getElementById("f-go"), err = document.getElementById("f-err");
      // The gatekeeper is the only captcha authority. It fails closed when
      // captcha_required is true, so the browser sends whatever the widget
      // produced and lets the server decide. A blocked or failed widget must
      // not strand the form before the request can reach that decision.
      var tsToken = "";
      try {
        if (TS_SITEKEY && window.turnstile) { tsToken = turnstile.getResponse() || ""; }
      } catch (e) { tsToken = ""; }
      err.textContent = ""; btn.disabled = true; btn.textContent = "STARTING...";
      var early = document.getElementById("f-notify").value || null;
      fetch(FN + "/scan-request", { method: "POST", headers: HEADERS, body: JSON.stringify({
        url: document.getElementById("f-url").value,
        booking_url: document.getElementById("f-booking").value || null,
        jobs: document.getElementById("f-jobs").value || null,
        notify_email: early,
        turnstile_token: tsToken || null
      })}).then(function(r){ return r.json().then(function(d){ return { ok: r.ok, d: d }; }); })
      .then(function(x){
        if (!x.ok) { throw new Error(x.d.error || "could not start the scan"); }
        // They already left an address, so never nag them for it on the wait screen.
        if (early) { mark("swnotify." + x.d.token); }
        location.search = "?token=" + encodeURIComponent(x.d.token);
      }).catch(function(ex){
        err.textContent = ex.message;
        btn.disabled = false; btn.textContent = "SCAN MY BUSINESS";
        if (TS_SITEKEY && window.turnstile) { turnstile.reset(); }
      });
    });
  }

  if (token) { poll(); } else { wire(); }
})();
</script>"""
    ld = {"@context": "https://schema.org", "@graph": [
        org_ld(site_url),
        breadcrumb_ld(site_url, [("Alaska AI", ""), ("Scanner", "scan/")])]}
    return page("The Bottleneck Scanner - Alaska AI",
                "Drop your website and get an honest map of where AI would help your "
                "Alaska business, where a plain rule wins first, and where AI should "
                "not go at all. Free, no signup to see it.",
                body, "../", "scanner", today, site_url, "scan/", ld=ld)


def subscribe_page(today, site_url):
    """alaskaaihq.com/subscribe/, the one link the daily posts point at. A
    homepage is a menu, and a reader arriving from a post wants one thing.
    Every line here is checkable from the alerts ledger or the docket."""
    emails = alert_history()
    recent = "".join(
        f'<li><b>{esc(pretty_date(d))}</b> {esc(subj)}</li>' for d, subj in emails[:5])
    count_line = ""
    if emails:
        count_line = (f"<p class=\"prose\" data-reveal>{len(emails)} alerts since "
                      f"{esc(pretty_date(emails[-1][0]))}. The latest five.</p>"
                      f"<ul class=\"prose\" data-reveal>{recent}</ul>")
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>Know before <em>Alaska</em> decides</h1>
<p class="tag">One email when the public can still weigh in on an AI, data center or
power decision in Alaska, or when a vote is about to land.</p>
{subscribe_form()}
</div>
<h2 data-reveal>What you get</h2>
<p class="prose" data-reveal>Alaska AI tracks every AI infrastructure decision in the
state on <a class="proselink" href="../docket/">the docket</a>. When a comment window
opens or a decision is two days out, you get one short email with what it is, the date,
how the public can weigh in, and the source. Several in one day still arrive as one email.</p>
{count_line}
<h2 data-reveal>What you don't get</h2>
<p class="prose" data-reveal>No daily digest, no promotions, no sales follow up. Your
address sits with our newsletter provider and is used for these alerts only. One click
unsubscribes. The details are on the <a class="proselink" href="../privacy/">privacy page</a>.</p>
<h2 data-reveal>First on Telegram</h2>
<p class="prose" data-reveal>{TELEGRAM_LINE}, ahead of the email and every other
outlet. The channel is free to join in the Telegram app.</p>
<div class="ctarow" data-reveal><a class="cta ghost" href="{TELEGRAM_URL}" target="_blank"
rel="noopener">JOIN ON TELEGRAM</a></div>"""
    return page("Alaska AI Deadline Alerts - Know Before Alaska Decides",
                "One free email when a public comment window opens on an Alaska AI, data "
                "center or power decision, or when a vote is about to land.",
                body, "../", "", today, site_url, "subscribe/",
                crumbs=[("Alaska AI", ""), ("Deadline alerts", "subscribe/")])


def about_page(today, site_url):
    body = f"""<div class="hero editorial-row" style="min-height:auto;padding-top:9vh">
<div>
<h1>About Alaska AI</h1>
<p class="tag">Alaska AI is a daily publication and an AI studio focused on Alaska.
One team, two jobs.</p>
</div>
<img class="editorial-art" src="../editorial/northern-ridgeline-v1.webp"
width="960" height="480" alt="" aria-hidden="true" decoding="async" fetchpriority="low">
</div>
<div class="prose" data-reveal>
<h2>What Alaska AI is</h2>
<p>Alaska AI is a daily publication about the biggest technology shift of our
lifetimes, told from the only place we would tell it from. AI is arriving in
Alaska the way pipelines and railroads once did, as land leases, gas
contracts, utility votes and federal solicitations. Alaskans deserve to see
it coming, in plain English, with receipts.</p>
<p>Alaska AI is also a working AI studio. It builds agentic systems that run
whole workflows end to end, along with digital employees, paperwork engines,
assistants trained on a company's own files, and voice agents. All of it for
Alaska businesses, statewide. That work lives on the
<a href="../services/">services page</a>. Writing the beat every morning is
exactly why the studio knows what actually pays.</p>
<h2>Who runs it</h2>
<p>Alaska AI is lead by <a href="https://www.linkedin.com/in/talonsturgill">Talon
Sturgill</a>, born and raised in Anchorage. He is also the lead AI engineer for a large
Lower 48 lab serving enterprise clients, work he does remotely. Alaska AI brings that
expertise home to help Alaska businesses that rarely get access to it.</p>
<h2>How the work gets verified</h2>
<p>Alaska AI covers {count_word(len(TOPICS))} beats daily, verifying every number and quote
against primary sources. Each claim has a record, and every deck gets original
artwork drawn from code. We also maintain <a href="../docket/">the Alaska AI Docket</a>,
an open-data tracker of infrastructure decisions and opportunities for public input.</p>
<h2>The rules we work by</h2>
<p>The publication runs on receipts. The studio runs on four commitments,
written down here so clients can hold us to them.</p>
<p><strong>Your outcome outranks our invoice.</strong> The recommendation you
get is what we would do in your seat with our own money. Sometimes that is a
smaller build than you asked about, sometimes it is a hard call you have been
putting off, and sometimes it is the honest no, that AI does not pay in your
business yet. You get the same answer either way.</p>
<p><strong>Plain talk, both directions.</strong> Bad news arrives early and in
plain words. No soft versions, no jargon fog, no risk buried in an appendix.
We ask for the same back, a client who tells us straight gets problems fixed
while they are still small.</p>
<p><strong>We guard the build, even from the brief.</strong> Most AI projects
die of enthusiasm, the wrong first system, built too big, on data that was not
ready. We watch that happen across an industry every morning, so we know where
the road washes out before you can see it from inside your own operation. When
the exciting ask and the right build disagree, we say so and steer. That
judgment is most of what you are paying for.</p>
<p><strong>You will not chase us.</strong> A note to this desk gets a reply
within a business day and usually much sooner, a human reads everything and
the machines are on shift around the clock. Speed is respect, and we expect it
back. Slow answers stall more builds than hard problems do.</p>
<h2>Where to find us</h2>
<p>The decks ship daily on
<a href="https://www.linkedin.com/company/alaska-ai/">LinkedIn</a> and
<a href="https://www.tiktok.com/@alaskaai_">TikTok</a> under Alaska AI.
The docket and the articles live here. For the studio, start with
<a href="../services/">services</a> or write to docket@alaskaaihq.com.</p>
</div>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "url": f"{site_url}/about/",
         "name": "About Alaska AI",
         "about": {"@id": org_id(site_url)},
         "mainEntity": {"@id": f"{site_url}/about/#talon"}},
        org_ld(site_url),
        {"@type": "Person", "@id": f"{site_url}/about/#talon",
         "name": "Talon Sturgill", "jobTitle": "Lead AI Engineer",
         "worksFor": {"@id": org_id(site_url)},
         "url": f"{site_url}/about/",
         "birthPlace": {"@type": "Place", "name": "Anchorage, Alaska"},
         "sameAs": ["https://www.linkedin.com/in/talonsturgill",
                               "https://github.com/Talonsturgill"]}]}
    return page("About Alaska AI - AI News and an AI Studio in Anchorage",
                "Alaska AI is a daily publication on Alaska's AI beat and an AI studio "
                "in Anchorage, founded by Talon Sturgill. Every fact verified to its "
                "source.",
                body, "../", "about", today, site_url, "about/", ld=ld,
                crumbs=[("Alaska AI", ""), ("About", "about/")])


def not_found_page(today, site_url):
    body = """<div class="hero" style="min-height:56vh;padding-top:12vh">
<div class="chip kind">404</div>
<h1 style="margin-top:14px">Off the <em>trail</em></h1>
<p class="tag">This page does not exist, or it moved when the ice went out.
The stars will get you home.</p>
<div class="ctarow">
  <a class="cta gold" href="/">BACK HOME</a>
  <a class="cta ghost" href="/docket/">DOCKET</a>
  <a class="cta ghost" href="/archive/">ARTICLES</a>
</div>
</div>"""
    return page("Page not found - Alaska AI",
                "That page does not exist. The stars will get you home.",
                body, "/", "none", today, site_url, "404.html", noindex=True)


def touch_icon(out):
    """Copy the published 180px Alaska tile without platform-dependent PNG compression."""
    (out / "apple-touch-icon.png").write_bytes(
        (REPO / "assets/site/apple-touch-icon.png").read_bytes())


def load_videos():
    """The dispatch feed, read at build time, for the /watch/ pages.

    /videos/ is a single player page that loads its feed with JavaScript, so a
    crawler sees one page and none of the 100 plus videos in it. Each video
    gets its own crawlable page here, with VideoObject markup, which is what
    lets Google show a video result and a thumbnail for a search. The feed
    stays owned by alaska-ai-weekly and docs/videos/ is not touched, these
    pages are generated beside it."""
    try:
        d = json.loads((REPO / "docs" / "videos" / "videos.json").read_text())
    except Exception:
        return []
    base = str(d.get("media_base") or "")
    if not base.startswith("https://"):
        base = ""

    def _abs(u):
        # Older entries store a bare filename under media_base, which is how
        # the player page resolves them too.
        u = str(u or "").strip()
        if not u or u.startswith("https://"):
            return u
        if base and re.fullmatch(r"[A-Za-z0-9._-]+", u):
            return base + u
        return ""

    out, seen = [], set()
    for v in d.get("videos") or []:
        if not isinstance(v, dict):
            continue
        v = dict(v)
        for k in ("video", "video_mobile", "poster", "poster_thumb"):
            v[k] = _abs(v.get(k))
        vid = str(v.get("id") or "").strip()
        date = str(v.get("date") or "")[:10]
        if (not vid or vid in seen or not re.fullmatch(r"[A-Za-z0-9._-]+", vid)
                or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)
                or not str(v.get("video") or "").startswith("https://")):
            continue
        seen.add(vid)
        out.append(v)
    return out


def _video_text(text):
    t = house(text)
    t = re.sub(r"\bcannot\b", "can't", t)
    return re.sub(r"\bCannot\b", "Can't", t)


def watch_page(today, site_url, v, run_dates):
    vid, date = v["id"], v["date"][:10]
    title = _video_text(v.get("title") or "Alaska AI dispatch")
    caption = _video_text(v.get("caption") or "")
    # topic is the newsroom's working note (sourcing, killed quotes, angles) and
    # reads as such in public, so pages show the published caption only.
    topic = ""
    poster = v.get("poster") or v.get("poster_thumb") or ""
    thumb = v.get("poster_thumb") or poster or f"{site_url}/og.png"
    article = ""
    if date in run_dates:
        article = (f'<div class="ctarow" data-reveal>'
                   f'<a class="cta gold" href="../../archive/{date}/">ARTICLE FROM THIS DATE</a>'
                   f'<a class="cta ghost" href="../">EVERY VIDEO</a></div>')
    else:
        article = ('<div class="ctarow" data-reveal>'
                   '<a class="cta ghost" href="../">EVERY VIDEO</a></div>')
    src = esc(v.get("video_mobile") or v["video"])
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">{esc(pretty_date(date)).upper()} &middot; VIDEO</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">{esc(title)}</h1>
{f'<p class="tag">{esc(topic)}</p>' if topic else ''}
</div>
<div style="max-width:440px;margin:0 auto 28px">
<video controls playsinline preload="metadata" style="width:100%;height:auto;border-radius:10px;background:#000"
{f'poster="{esc(poster)}"' if poster else ''} src="{src}"></video>
</div>
{f'<div class="prose" data-reveal><p>{esc(caption)}</p></div>' if caption else ''}
{article}"""
    body += subscribe_html(compact=True)
    desc = caption or topic or title
    ld = {"@context": "https://schema.org", "@type": "VideoObject",
          "name": title,
          "description": desc[:500],
          "thumbnailUrl": [thumb],
          "uploadDate": date,
          "contentUrl": v["video"],
          "url": f"{site_url}/watch/{vid}/",
          "inLanguage": "en-US",
          "publisher": {"@id": org_id(site_url)}}
    if topic:
        ld["about"] = topic
    return page(f"{title} - Alaska AI video", _desc_clip(desc, 155, fallback=topic or title),
                body, "../../", "videos", today, site_url, f"watch/{vid}/",
                og_image=thumb, ld=ld,
                crumbs=[("Alaska AI", ""), ("Videos", "watch/"), (title, f"watch/{vid}/")])


def watch_index_page(today, site_url, videos):
    rows = "".join(
        f'<li style="margin:0 0 14px"><a href="{esc(v["id"])}/">'
        f'<b>{esc(_video_text(v.get("title") or "Alaska AI dispatch"))}</b></a>'
        f' <span style="opacity:.7">{esc(pretty_date(v["date"][:10]))}</span><br>'
        f'<span style="opacity:.85">{esc(_desc_clip(_video_text(v.get("caption") or ""), 160))}</span></li>'
        for v in videos)
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="chip kind">{len(videos)} VIDEOS</div>
<h1 style="font-size:clamp(34px,5vw,60px);margin-top:14px">Alaska AI news videos</h1>
<p class="tag">Every daily Alaska AI dispatch, newest first, each on its own page.</p>
</div>
<div class="ctarow" data-reveal><a class="cta gold" href="../videos/">OPEN THE PLAYER</a></div>
<div class="prose"><ul style="list-style:none;padding:0">{rows}</ul></div>"""
    ld = {"@context": "https://schema.org", "@type": "ItemList",
          "itemListElement": [{"@type": "ListItem", "position": i,
                               "url": f"{site_url}/watch/{v['id']}/"}
                              for i, v in enumerate(videos[:100], 1)]}
    return page("Alaska AI news videos, every daily dispatch",
                "Every daily Alaska AI news video, from state AI policy and data centers to "
                "the agencies buying AI, each with its own page and source article.",
                body, "../", "videos", today, site_url, "watch/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Videos", "watch/")])


def sitemap(site_url, runs, today, decisions=None, agency_records=None, bills=None,
            videos=None, gov_updated=None):
    """Truthful lastmod only: home, videos, docket, and archive genuinely
    change every build (new deck, new dispatch video, docket updates), deck
    pages carry their publish date, and services/about omit lastmod rather
    than fake a daily bump. Google ignores priority and changefreq, so
    neither is emitted."""
    iso = today.isoformat()
    entries = []
    # Beats and the source archive change whenever a deck lands on them, which
    # is every build that ships an article, so they carry a real lastmod too.
    fresh = ("", "videos/", "docket/", "bills/", "gas-watch/", "archive/", "topics/", "sources/")
    # contact/ sits with the static pages, no lastmod, because it changes when
    # the copy changes and not on a build. contact/thanks/ is deliberately
    # absent: it is noindex, and a confirmation page is not a search result.
    for u in fresh + ("services/", "scan/", "contact/", "about/", "subscribe/"):
        lm = f"<lastmod>{iso}</lastmod>" if u in fresh else ""
        entries.append(f"<url><loc>{site_url}/{u}</loc>{lm}</url>")
    for t in TOPICS:
        entries.append(f"<url><loc>{site_url}/topics/{t['slug']}/</loc>"
                       f"<lastmod>{iso}</lastmod></url>")
    for r in runs:
        entries.append(f"<url><loc>{site_url}/archive/{r['date']}/</loc>"
                       f"<lastmod>{r['date']}</lastmod></url>")
    # Each tracked decision carries its OWN last_updated, which is the date the
    # routine last re-verified it against a source. That is a truthful lastmod
    # per URL rather than a build-date bump across the whole docket.
    for it in (decisions or []):
        entries.append(f"<url><loc>{site_url}/docket/{it['id']}/</loc>"
                       f"<lastmod>{it['last_updated']}</lastmod></url>")
    # A bill's lastmod is the day its record last changed, not the build date.
    for b in (bills or []):
        lm = b.get("last_changed") or b.get("first_seen") or iso
        entries.append(f"<url><loc>{site_url}/bills/{b['id']}/</loc>"
                       f"<lastmod>{lm}</lastmod></url>")
    # The agency AI tracker. Its index changes with every sweep, and each record
    # carries the date it was last checked against its source.
    if agency_records is not None:
        entries.append(f"<url><loc>{site_url}/agency-ai/</loc><lastmod>{iso}</lastmod></url>")
        for rec in agency_records:
            entries.append(f"<url><loc>{site_url}/agency-ai/{rec['id']}/</loc>"
                           f"<lastmod>{rec['last_updated']}</lastmod></url>")
        for st in ab.lane_stories():
            entries.append(f"<url><loc>{site_url}/agency-ai/stories/{st['edition_id']}/</loc>"
                           f"<lastmod>{st['published']}</lastmod></url>")
    # The governor's AI promises, only on builds that publish it. Its lastmod
    # is the day the record last changed or was last checked.
    if gov_updated:
        entries.append(f"<url><loc>{site_url}/governor-ai/</loc><lastmod>{gov_updated}</lastmod></url>")
    if videos:
        entries.append(f"<url><loc>{site_url}/watch/</loc><lastmod>{iso}</lastmod></url>")
        for v in videos:
            entries.append(f"<url><loc>{site_url}/watch/{v['id']}/</loc>"
                           f"<lastmod>{v['date'][:10]}</lastmod></url>")
    for u in ("data/", "questions/", "privacy/"):
        entries.append(f"<url><loc>{site_url}/{u}</loc><lastmod>{iso}</lastmod></url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + "".join(entries) + "</urlset>")



def news_sitemap(site_url, runs, today):
    """A Google News sitemap of what this site published in the last two days
    (owner, December 6th, 2026, "We have to be on the first page of Google").
    Google reads a news sitemap for fresh articles and drops entries older than
    two days, so it holds only those. The title is the article's own headline,
    which is what a news sitemap asks for. An empty urlset is valid and is what
    a quiet day publishes."""
    cutoff = (today - timedelta(days=2)).isoformat()
    items = [(r["date"], f"{site_url}/archive/{r['date']}/", r["title"])
             for r in runs if r["date"] >= cutoff]
    for st in ab.lane_stories():
        pub = str(st.get("published") or "")[:10]
        title = st.get("title") or st.get("headline")
        if pub >= cutoff and title:
            items.append((pub, f"{site_url}/agency-ai/stories/{st['edition_id']}/", title))
    entries = "".join(
        f"<url><loc>{u}</loc><news:news><news:publication><news:name>Alaska AI</news:name>"
        f"<news:language>en</news:language></news:publication>"
        f"<news:publication_date>{d}</news:publication_date>"
        f"<news:title>{esc(t)}</news:title></news:news></url>"
        for d, u, t in sorted(items, reverse=True))
    return ('<?xml version="1.0" encoding="UTF-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">'
            + entries + "</urlset>")


GAS_WATCH_META = {
    "license": DATA_LICENSE,
    "license_label": DATA_LICENSE_LABEL,
    "attribution": "Alaska AI, https://alaskaaihq.com",
    "publisher": "Alaska AI",
    "spatial_coverage": "Southcentral Alaska, United States",
    "docket_item_id": "enstar-cook-inlet-gas-storage",
}


GAS_WATCH_FIELD_DOCS = {
    "date": "The CINGSA nomination day the record describes, ISO 8601.",
    "cingsa.inventory_mcf": "Measured working gas in Cook Inlet storage at end of day, thousand cubic feet.",
    "cingsa.inventory_pct_of_design": "Measured inventory as a percent of the field's design volume.",
    "cingsa.withdrawal_operating_mcfd": "Measured maximum daily withdrawal the field can deliver, thousand cubic feet per day.",
    "cingsa.inventory_delta_mcf": "Measured change in inventory across the day. Negative is a withdrawal.",
    "forecast": "Per day Anchorage forecast, mean temperature, heating degree days and modeled demand.",
    "derived.peak_modeled_demand_mmcfd": "Highest modeled regional demand in the forecast window, million cubic feet per day. Model output, not a measurement.",
    "reconciliation.non_cingsa_supply_mmcfd": "Derived daily gas supply from everything that is not CINGSA storage, obtained from the mass balance. Field production plus any Hilcorp storage movement combined. Published nowhere else.",
    "reconciliation.error": "Forecast heating degree days minus observed, the model's own daily accuracy check.",
    "model": "The demand coefficients that produced this record, carried per record so an old number stays reproducible.",
    "sources": "Provenance for every external fetch, with url, timestamp, http status and attempt count.",
    "verified": "True for fresh, validated inventory, design volume and inventory change. Capacity fields are validated independently and may be null. An unverified record carries no number forward from the day before.",
    "cingsa.data_status": "Complete or partial for validated inventory, unavailable for unverified storage. Partial means capacity fields could not be read; no replacement is inferred.",
    "cingsa.field_errors": "Unavailable capacity fields and dependent rates, with the source row, raw cell when available, or missing dependencies. A null is not zero.",
}


def gas_watch_ld(today, site_url, series, model, figs):
    """Dataset structured data for the gas watch.

    Without this the page is HTML that happens to link a JSON file. With it,
    Google Dataset Search, A11y and citation tools, and any model reading the
    page can tell what a row holds, how often it updates, what it may be reused
    for, and which fields are measured against which are modeled. That last
    distinction is the whole point of the dataset, so it belongs in the machine
    readable layer and not only in the prose.

    variableMeasured is where a scraper learns that non_cingsa_supply is
    derived and published nowhere else, which is the reason to cite us."""
    latest = gw.latest_verified(series)
    return {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "@id": f"{site_url}/gas-watch/#dataset",
        "name": "Cook Inlet Gas Watch",
        "alternateName": ["Southcentral Alaska natural gas storage tracker",
                          "Cook Inlet gas storage daily record"],
        "description": (
            "A daily numeric record of Southcentral Alaska's natural gas position. "
            "Measured Cook Inlet storage inventory and deliverability from the CINGSA "
            "public dashboard, modeled regional demand from Anchorage heating degree "
            "days, and the derived non CINGSA supply that falls out of the mass "
            "balance and is published nowhere else. CINGSA keeps no archive, so this "
            "series exists only because it is collected daily. It publishes no safety "
            "verdict, no shortfall prediction and no all clear."),
        "url": f"{site_url}/gas-watch/",
        "dateModified": figs.get("as_of", today.isoformat()),
        "datePublished": figs.get("first_date", today.isoformat()),
        "creator": org_ref(site_url),
        "publisher": org_ref(site_url),
        "maintainer": org_ref(site_url),
        "license": DATA_LICENSE,
        "isAccessibleForFree": True,
        "version": gw.SCHEMA_VERSION,
        "inLanguage": "en-US",
        "creativeWorkStatus": "Published",
        "accrualPeriodicity": "P1D",
        "keywords": [
            "Cook Inlet", "Southcentral Alaska", "natural gas storage", "CINGSA",
            "Alaska energy", "gas supply", "Enstar", "Anchorage", "heating degree days",
            "gas deliverability", "energy data", "open data", "Railbelt",
            "Alaska natural gas", "storage inventory", "gas shortfall", "Kenai"],
        "spatialCoverage": {
            "@type": "Place", "name": "Southcentral Alaska, United States",
            "geo": {"@type": "GeoShape", "box": "58.9 -154.0 62.5 -145.0"}},
        "temporalCoverage": (f"{series[0]['date']}/{figs.get('as_of', today.isoformat())}"
                             if series else today.isoformat()),
        # Derived from the model config, not typed. This sentence said the model
        # used "a published two point linear calibration, and is not fitted to
        # observed utility sendout" for hours after the least-squares refit
        # shipped, so the machine-readable layer contradicted the visible prose
        # two screens above it. gaswatch_build.underclaims() was written for
        # exactly that failure but only reads the config, and the routine's page
        # checker scopes to <main>, so nothing could see it. Reading the config
        # here means it cannot drift from the model again.
        "measurementTechnique": (
            "Storage inventory and deliverability are read daily from the CINGSA "
            "public dashboard and stamped with the source timestamp. Regional demand "
            "is modeled from the National Weather Service Anchorage forecast, "
            f"{model.get('fit_source', 'see the model config')}. "
            "Non CINGSA supply is derived from "
            "the mass balance, demand less measured storage withdrawal, using "
            "observed degree days one day in arrears. A failed fetch writes an "
            "explicit unverified record and carries no number forward."),
        "variableMeasured": [{"@type": "PropertyValue", "name": k, "description": v}
                             for k, v in GAS_WATCH_FIELD_DOCS.items()],
        "distribution": [
            {"@type": "DataDownload", "name": "The full series as JSON",
             "encodingFormat": "application/json",
             "contentUrl": f"{site_url}/gas-watch.json"},
        ],
        "includedInDataCatalog": {"@type": "DataCatalog", "name": "Alaska AI open data",
                                  "url": f"{site_url}/data/"},
        # Google checks every Dataset node on the page, a pointer included, so
        # this one carries the fields Search Console asked for on Dec 1.
        "isRelatedTo": {"@type": "Dataset", "@id": f"{site_url}/docket/#dataset",
                        "name": "The Alaska AI Docket",
                        "description": ("Every AI infrastructure decision in Alaska, "
                                        "with the deciding body, the dates that matter "
                                        "and a primary source for every fact."),
                        "creator": org_ref(site_url),
                        "license": DATA_LICENSE,
                        "url": f"{site_url}/docket/{GAS_WATCH_META['docket_item_id']}/"},
        "citation": (f"Alaska AI, Cook Inlet Gas Watch, {site_url}/gas-watch/, "
                     f"read {figs.get('as_of', today.isoformat())}."),
        **({"distributionSize": len(series)} if series else {}),
    }


def gas_watch_page(today, site_url, series, model, figs=None):
    """Cook Inlet Gas Watch, the live instrument beside the docket.

    The docket tracks decisions on a scale of months. This tracks the physical
    system on a scale of days. Siblings, not parent and child, which is why the
    series lives in its own ledger and its own feed rather than inside
    docket.json, whose schema is decision-centric and would break.

    Every figure on this page is computed in gaswatch_build.figures() from the
    committed record. numeral_lint() below refuses to ship a number that traces
    back to nothing, so no typed or remembered figure can reach a reader.

    WHY THE POWER PRICE IS HERE AND NOT ON THE DOCKET. It shipped on the docket
    first and that was the wrong page. The docket is a list of decisions and the
    retail price is not a decision, it is a measurement of the physical system,
    which is what this page is for. It also reads as an implied claim in the
    wrong place: a price sitting inside a list of data centre filings looks like
    it is being blamed on them, and the collector refuses to attribute for
    exactly that reason. Beside the gas that generates most of it, it is what it
    is, a second measured number about the same energy system."""
    body = gw.page_body(today, site_url, series, model, GAS_WATCH_META, figs=figs,
                        aside=pw.html(today))
    figs = gw.figures(series, model, figs)
    planted = gw.numeral_lint(
        body, gw.allowed_numerals(
            figs, model,
            [DATA_LICENSE_LABEL, gw.SCHEMA_VERSION] + pw.numerals(), series))
    if planted:
        db.fail("gas watch page carries numeral(s) no computation produced, "
                f"{sorted(set(planted))[:6]}. Every figure must come from "
                "gaswatch_build.figures() or from ledger/power.json.")
    desc = ("A daily numeric record of Southcentral Alaska's natural gas position. "
            "Measured Cook Inlet storage, modeled regional demand, the derived "
            "supply nobody else publishes, and what retail power costs. "
            "No safety verdict, ever.")
    return page("Cook Inlet Gas Watch", desc, body, "../", "gas", today, site_url,
                "gas-watch/", extra_css=gw.GW_CSS + pw.CSS,
                extra_js=gw.GW_JS + pw.JS,
                ld=gas_watch_ld(today, site_url, series, model, figs),
                crumbs=[("Home", ""), ("Gas Watch", "gas-watch/")])


def tracked_count_gate(pages):
    """Every surface that states how many decisions are tracked must state the
    same number.

    THIS SHIPPED WRONG. The stat row counted only the decisions still in
    progress while its own label said TRACKED, the about copy counted all of
    them, and the ask box counted all of them, so one page said seventeen in
    large numerals directly above a field offering to answer about twenty. A
    reader who notices that has no way to tell which number is the lie, and on
    a record whose entire value is being right, that is the most expensive
    kind of small error.

    The docket keeps a decided item rather than removing it, so the outcome
    stays checkable later. That is the rule, so a count of what is tracked
    includes them.
    """
    import re as _re
    seen = {}
    for rel, html in pages.items():
        for pat, what in (
            (r'<div class="n"[^>]*>(\d+)</div><div class="l">DECISIONS TRACKED</div>', "stat row"),
            (r'(\d+) AI infrastructure decisions in the state', "about copy"),
            (r'The docket tracks (\d+) Alaska decisions', "no match reply"),
        ):
            for m in _re.finditer(pat, html):
                seen.setdefault(int(m.group(1)), []).append(f"{rel} {what}")
    if len(seen) > 1:
        detail = "; ".join(f"{n} in {', '.join(sorted(set(w)))}" for n, w in sorted(seen.items()))
        db.fail("the site disagrees with itself about how many decisions are "
                f"tracked. {detail}")


def prose_colon_gate(rel, html):
    """House style bans colons in visible copy (clock times like 4:30 and
    URLs are not prose and pass). Fails the build if one slips in."""
    import re as _re
    txt = _re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", news_headlines.authored_html(html))
    txt = _re.sub(r"<[^>]+>", "\n", txt)
    txt = _re.sub(r"https?://\S+", " ", txt)
    txt = _re.sub(r"\d{1,2}:\d{2}", " ", txt)
    for line in txt.split("\n"):
        if ":" in line:
            db.fail(f"prose colon in {rel} near {line.strip()[:70]!r}")


def contraction_gate(rel, html):
    """House style writes "can't" and never "cannot", on the site too.

    THE RULE ALREADY EXISTED and only half of it was enforced. brand.yaml has
    banned "cannot" since 2026-07-30 and caption_check.py fails a caption or a
    slide that uses it, so the word was impossible in a carousel and free on
    every page of the site the carousel links to. Ten sentences had accumulated
    that way, including one in the copy shipped last week, and the maintainer
    found it before this gate did.

    A voice rule enforced on one surface is not a voice rule, it is a lint with
    a gap, and the gap is always the surface nobody wrote the check for.

    SHIPPED RUN COPY IS EXEMPT, for two reasons that each stand on their own. A
    deck page and a deck card render artifacts under runs/, and this repo does
    not rewrite what it has already published. They also carry quoted speech,
    which brand.yaml exempts anyway, because a source is allowed to write
    however it wrote. The exemption follows the CARD rather than the page, so a
    topic page is still gated on the prose it writes itself while the excerpts
    beneath it are left alone.

    A URL IS AN ADDRESS, NOT PROSE (2026-08-25). The sources page prints each
    citation's URL as visible text, and on this run one of them was the ADN's
    own slug for an op-ed titled "public safety cannot come at the expense of
    civil liberties". The gate read the slug as house copy and failed the build
    on a string this repo cannot change: rewriting it would break the citation,
    and the whole point of printing the URL is that a reader can go and check.
    Only http(s) runs are skipped, so every sentence anyone here actually wrote
    is still gated, including the prose that surrounds the link.
    """
    import re as _re
    if _re.fullmatch(r"archive/\d{4}-\d{2}-\d{2}/index\.html", rel):
        return
    txt = _re.sub(r'(?s)<a class="deck".*?</a>', " ", news_headlines.authored_html(html))
    txt = _re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", txt)
    txt = _re.sub(r"(?s)<!--.*?-->", " ", txt)
    txt = __import__("html").unescape(_re.sub(r"<[^>]+>", " ", txt))
    txt = _re.sub(r"https?://\S+", " ", txt)
    for m in _re.finditer(r"\bcannot\b", txt, _re.I):
        near = _re.sub(r"\s+", " ", txt[max(0, m.start() - 45):m.end() + 45]).strip()
        db.fail(f"'cannot' in visible copy on {rel}. House style writes "
                f"\"can't\" (brand.yaml contractions). Near {near!r}")


def power_placement_gate(pages):
    """The retail power price belongs to the gas watch, not to the docket.

    It shipped on the docket first and that was wrong twice over. The docket is
    a list of DECISIONS and a price is a measurement, and a price sitting inside
    a list of data centre filings reads as an accusation the collector refuses
    to make, since EIA does not publish who used the power or why the rate
    moved. Beside the gas that generates most of it, the same number is just a
    second measurement of one energy system.

    Gated rather than merely moved, because the reason it landed on the docket
    the first time was that the docket page is where new sections get added, and
    that gravity has not gone anywhere.
    """
    mark = "Current Power Costs"
    if mark not in pages.get("gas-watch/index.html", ""):
        db.fail("the gas watch page lost the retail power price. It is the "
                "page that carries measurements of the energy system.")
    for rel, html in pages.items():
        if rel != "gas-watch/index.html" and mark in html:
            db.fail(f"the retail power price is on {rel}. It belongs on the gas "
                    "watch page, beside the fuel that generates it, and nowhere "
                    "else. See power_placement_gate.")


def home_ask_problems(home):
    """What is wrong with the front page's ask box, as a list. Empty is right.

    THE BOX IS THE FOCAL POINT (owner, December 12th, 2026: "it should be the
    focal point... Ask being able to query the database is everything. That
    should be the main thing that you see when you go to our website"). It had
    been the last thing in the hero, under the buttons, the signup and the
    stats, about 800 pixels down, and the owner could barely find it.

    AND IT NEVER POSTS WITHOUT A PASS (the same night: "I put a question and it
    just errors out on pass the human check. It doesn't even work"). The client
    used to wait 15 seconds for the human check and then send the question
    with no pass, which the worker refuses every time. A reader waited out a
    check they could not see and was told to finish it.

    Gated rather than merely fixed, because the hero is where new sections get
    added and the next one would land above the box the same way the last four
    did. tests/home_ask.mjs holds the behaviour in a real browser, and this
    holds the page.
    """
    if not ASK_ENDPOINT:
        return []
    out = []
    at = home.find('<div class="hero')
    hero = home[at:] if at >= 0 else ""
    box = hero.find('id="hask"')
    if box < 0:
        return ["the front page has no ask box in its hero"]
    for mark, name in (('class="ctarow"', "the buttons"), ('class="subscribe"', "the signup"),
                       ('class="statrow"', "the stats")):
        other = hero.find(mark)
        if 0 <= other < box:
            out.append(f"the ask box sits under {name}. It is the focal point of the front "
                       "page and comes first in the hero, right under the headline.")
    if 'class="hasktry"' not in hero:
        out.append("the ask box offers no starter questions")
    js_at = home.find("function token(setStage)")
    js = home[js_at:home.find("/* A cited decision", js_at)] if js_at >= 0 else ""
    if not js:
        out.append("the ask box has no human check client")
    else:
        if "resolve('')" in js.split("if (!TS_SITEKEY) return Promise.resolve('');", 1)[-1]:
            out.append("the ask box gives up on the human check by resolving an empty pass, "
                       "which posts a question the worker always refuses")
        if "reject(humanErr(" not in js:
            out.append("the ask box has no failure path for the human check")
    for need, why in (("before-interactive-callback", "does not show the check when Cloudflare wants a tap"),
                      ("r.status === 403", "does not replace a pass the worker refused"),
                      ("docket/?q=", "offers no answer when the check can't finish")):
        if need not in home:
            out.append(f"the ask box {why}")
    return out


def home_ask_gate(pages):
    for problem in home_ask_problems(pages.get("index.html", "")):
        db.fail(problem + " See home_ask_problems.")


def build(today, out_dir, site_url=None, domain="", run_date=None):
    global THIS_YEAR, GOV_LIVE
    THIS_YEAR = today.year
    GOV_LIVE = gb.is_live()
    site_url = site_url or db.DEFAULT_SITE
    docket = load_docket(today)
    runs = load_runs()
    out = REPO / out_dir
    # Source art lives outside the generated tree. Read before writing any
    # output, so a missing source asset fails before a partial publication.
    editorial_assets = {
        name: (REPO / "assets/site/editorial" / name).read_bytes()
        for name in ("northern-ridgeline-v1.webp", "field-notebook-v1.webp")
    }

    # Feeds, Markdown mirrors and deck pages all want the same reconstructed
    # article, so build it once per run here rather than three times downstream.
    for r in runs:
        _, _, r["article_text"] = article_html(r)
        r["cover"] = f"{RAW}/runs/{r['date']}/og.jpg"

    gas_series = gw.load_series()
    gas_model = gw.gc.load_model(gw.MODEL_CONFIG)
    # Computed once here and handed to everything that needs it. The homepage
    # strip, the gas watch page, its feed and its numeral lint were each asking
    # for the same dict from the same two inputs, four full recomputations and
    # nine reparses of the 4,599 day weather record per build, on a build that
    # runs on every collector cron.
    gas_figs = gw.figures(gas_series, gas_model) if gas_model else None

    pages = {
        "index.html": home_page(today, site_url, docket, runs,
                                gas_series, gas_model, gas_figs),
        "docket/index.html": docket_page(today, site_url, docket),
        "gas-watch/index.html": gas_watch_page(today, site_url, gas_series,
                                              gas_model, gas_figs),
        "archive/index.html": archive_page(today, site_url, runs),
        "services/index.html": services_page(today, site_url),
        "services/thanks/index.html": services_thanks_page(today, site_url),
        "scan/index.html": scan_page(today, site_url),
        "contact/index.html": contact_page(today, site_url),
        "contact/thanks/index.html": contact_thanks_page(today, site_url),
        "about/index.html": about_page(today, site_url),
        "404.html": not_found_page(today, site_url),
    }
    # Standing beats and the source archive. Both are permanent URLs: a beat
    # page renders whether or not anything ran on it, so the link and the
    # ranking survive a quiet month instead of 404ing between stories.
    try:
        topics_ledger = json.loads((REPO / "ledger/topics.json").read_text())
    except Exception:
        topics_ledger = {}
    tindex = topic_index(runs, topics_ledger)
    docket_hits = {}
    for t in TOPICS:
        docket_hits[t["slug"]] = [
            d for d in docket[0]
            if any(term in " ".join([str(d.get("title") or ""),
                                     str(d.get("summary") or ""),
                                     str(d.get("kind") or ""),
                                     str(d.get("decider") or "")]).lower()
                   for term in t["terms"])]

    # The beat membership, inverted.
    #
    # Every article and every tracked decision belongs to at least one standing
    # beat, and until now neither said so. An article linked to the beats INDEX
    # and a decision page linked to no beat at all, so the seven pages that
    # collect a subject had nothing pointing at them from the pages that are the
    # subject. Inverting the two maps that already exist costs nothing and turns
    # a flat pile of pages into a cluster that reads as being about something.
    beats_for_run, beats_for_item = {}, {}
    for t in TOPICS:
        for r in tindex.get(t["slug"]) or []:
            beats_for_run.setdefault(r["date"], []).append(t)
        for d in docket_hits[t["slug"]]:
            beats_for_item.setdefault(d["id"], []).append(t)

    videos = load_videos()
    video_for_date = {}
    for v in videos:                       # newest first, so the first wins
        video_for_date.setdefault(v["date"][:10], v["id"])
    related_for_run = related_stories(runs, topics_ledger, beats_for_run)
    # Web-weight og cards and slides (scripts/web_images.py). Written only by
    # a build into the repo's own docs/; any other build reads what docs/ has,
    # so a scratch build emits the same pages as the real one.
    docs_dir = REPO / "docs"
    to_docs = out.resolve() == docs_dir.resolve()
    web_have = web_images.ensure(docs_dir, runs, pretty_date_year, write=to_docs)
    for r in runs:
        r["web"] = web_have.get(r["date"]) or {}
        r["watch_id"] = video_for_date.get(r["date"])
        pages[f"archive/{r['date']}/index.html"] = deck_page(
            today, site_url, r, beats_for_run.get(r["date"]) or [],
            related_for_run.get(r["date"]) or [])
    run_dates = {r["date"] for r in runs}
    if videos:
        pages["watch/index.html"] = watch_index_page(today, site_url, videos)
        for v in videos:
            pages[f"watch/{v['id']}/index.html"] = watch_page(today, site_url, v, run_dates)

    pages["topics/index.html"] = topics_index_page(today, site_url, tindex)
    for t in TOPICS:
        pages[f"topics/{t['slug']}/index.html"] = topic_page(
            today, site_url, t, tindex.get(t["slug"]) or [], docket_hits[t["slug"]][:8])
    pages["sources/index.html"] = sources_page(today, site_url, runs)
    # One canonical page per tracked decision, so an answer engine citing a
    # specific decision has a URL, a title and a lastmod for THAT decision
    # rather than an anchor on a shared page.
    pages["data/index.html"] = data_page(today, site_url, docket, runs,
                                        gas_series, gas_model)
    pages["questions/index.html"] = questions_page(today, site_url, docket)
    pages["privacy/index.html"] = privacy_page(today, site_url)
    pages["subscribe/index.html"] = subscribe_page(today, site_url)
    for _it in docket[0]:
        pages[f"docket/{_it['id']}/index.html"] = decision_page(
            today, site_url, _it, runs, beats_for_item.get(_it["id"]) or [])
    # The AI bill tracker. One index and one canonical page per bill, read
    # from the ledger the bill tracker cron writes. See scripts/bill_tracker.py.
    bills_led, bills, bill_sums = load_bills()
    coverage_record(today)
    pages["bills/index.html"] = bills_index_page(today, site_url, bills_led, bills, bill_sums)
    for _b in bills:
        pages[f"bills/{_b['id']}/index.html"] = bill_page(today, site_url, bills_led, _b, bill_sums)
    # How Alaska state agencies buy and use AI. Built here, not beside the
    # gates, so its pages pass the same punctuation and colon checks.
    agency_pages, agency_feed, agency_records = ab.pages(
        today, site_url, page, esc, house, db.fail, join=telegram_join_html())
    pages.update(agency_pages)
    # The governor's AI promises. Returns nothing while the ledger's live
    # switch is off, so it adds no page, feed or sitemap entry until then.
    gov_pages, gov_feed, gov_live = gb.pages(
        today, site_url, page, esc, house, db.fail, pretty_date, bills, _bill_stage,
        lambda b: bill_title(b, bill_sums))
    pages.update(gov_pages)

    # The shared bundle, written once and linked by every page. FONTPREFIX is
    # empty because relative url() in a stylesheet resolves against the
    # stylesheet's own location, and this file sits at the root beside fonts/.
    # GATE EVERY PAGE FIRST, THEN WRITE.
    #
    # These two ran in one loop, and db.fail is sys.exit(1), so a page failing
    # the punctuation or colon gate left docs/ half updated: the pages built
    # before it were new, the rest stale, and no feeds, sitemap, docket.json or
    # Markdown mirror were written at all, because those come after. The site
    # then disagreed with itself about what it contained, and the failure that
    # was supposed to stop a bad ship had already published part of one.
    #
    # An em dash in a source name is enough to trigger it, which is exactly the
    # case house() exists for and feeds_build was missing.
    # THE RUN DATE THE BUILD WAS ASKED FOR, recorded beside the date it was
    # built for (Codex P1, PR #422). The footer's UPDATED stamp is the clamped
    # date, which can sit a day or two behind the run date, so on its own it
    # can't tell a legitimate clamp from a build run with a stale --date.
    # site_fresh_check rebuilds with this run date and the stamp, so a build
    # asked for any other date differs from its rebuild in this one line.
    if run_date is not None:
        pages["index.html"] = pages["index.html"].replace(
            "<head>\n", f"<head>\n<!-- run-date {run_date.isoformat()} -->\n", 1)
    for rel, html in pages.items():
        bad = db.BANNED.findall(news_headlines.authored_html(html))
        if bad:
            db.fail(f"banned punctuation in {rel} {bad[:8]}")
        prose_colon_gate(rel, html)
        contraction_gate(rel, html)
    tracked_count_gate(pages)
    power_placement_gate(pages)
    home_ask_gate(pages)
    out.mkdir(parents=True, exist_ok=True)
    # Pillow is the one soft dependency, and without it grain_data_uri() returns
    # "" and this quietly wrote url(none) into the sheet every page loads. A
    # 2026-07-29 build on a box without Pillow stripped the film grain from all
    # 47 pages and the only trace was a one-line diff in site.css that a run
    # would have committed without noticing. Degrading the whole site's texture
    # is not a fallback, so say so instead.
    grain = db.grain_data_uri()
    if not grain:
        db.fail("no grain texture (Pillow missing). pip install Pillow, then "
                "rebuild. Shipping without it silently flattens every page.")
    (out / "site.css").write_text(
        SITE_CSS.replace("FONTPREFIX", "").replace("GRAIN_URI", grain))
    (out / "site.js").write_text(JS)
    (out / "editorial").mkdir(exist_ok=True)
    for name, content in editorial_assets.items():
        (out / "editorial" / name).write_bytes(content)
    for rel, html in pages.items():
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html)

    # The videos page is a static passthrough, owned outside this generator.
    # docs/videos/index.html is a hand-built, self-contained player (inline
    # CSS/JS; it fetches its feed at runtime) and docs/videos/videos.json is
    # that feed, data prepended daily by publish_feed.py in the
    # alaska-ai-weekly repo. Neither file is generated, reformatted, or
    # deleted here, ever. Building into a fresh out dir copies both over
    # byte for byte so the VIDEOS nav link on every page still resolves.
    videos_src = REPO / "docs" / "videos"
    if videos_src.is_dir():
        if (out / "videos").resolve() != videos_src.resolve():
            (out / "videos").mkdir(parents=True, exist_ok=True)
            for name in ("index.html", "videos.json"):
                f = videos_src / name
                if f.exists():
                    (out / "videos" / name).write_bytes(f.read_bytes())
    else:
        print("warning: docs/videos/ not found, the VIDEOS nav link will 404",
              file=sys.stderr)

    # The docket as a DATASET, not a dump. It used to carry only `updated` and
    # `items`, which told a consumer nothing about the contract, nothing about
    # what the fields mean, and never granted permission to reuse it, so nobody
    # could build on it and no catalogue could index it. The envelope below is
    # the contract: a version to pin, a license to rely on, field documentation
    # a human and a machine can both read, and the canonical URL of every item.
    feed = json.dumps({
        "name": "The Alaska AI Docket",
        "description": ("Every AI-infrastructure decision in Alaska. Land leases, "
                        "comment windows, utility votes, legislation and federal "
                        "solicitations, with the deciding body, the dates that "
                        "matter, whether the public has a way in, and a fetched "
                        "source for every fact."),
        "version": DOCKET_SCHEMA_VERSION,
        "updated": today.isoformat(),
        "canonical": f"{site_url}/docket.json",
        "documentation": f"{site_url}/data/",
        "license": DATA_LICENSE,
        "license_label": DATA_LICENSE_LABEL,
        "attribution": "Alaska AI, https://alaskaaihq.com",
        "publisher": "Alaska AI",
        "spatial_coverage": "Alaska, United States",
        "temporal_coverage": docket_temporal(docket[0]),
        "count": len(docket[0]),
        "fields": DOCKET_FIELD_DOCS,
        "enums": {
            "kind": sorted(db.KINDS),
            "status": sorted(db.STATUSES),
            "public_access": sorted(db.ACCESS),
            "key_dates.kind": sorted(db.DATE_KINDS),
        },
        # The reciprocal half of the gas watch cross reference. Emitted into
        # the feed rather than written into ledger/docket.json, so the two
        # datasets join by stable id without mutating a machine-maintained
        # ledger whose item count and schema other gates depend on. Additive,
        # which the docket's own version policy already allows for.
        "items": [
            dict(it, url=f"{site_url}/docket/{it['id']}/",
                 **({"related_dataset": f"{site_url}/gas-watch.json",
                     "related_dataset_page": f"{site_url}/gas-watch/"}
                    if it["id"] == GAS_WATCH_META["docket_item_id"] else {}))
            for it in docket[0]],
    }, indent=2)
    # The power series as open data beside the page that shows it, the same
    # contract every other number on this site ships under.
    pwr = REPO / "ledger" / "power.json"
    if pwr.exists():
        (out / "power.json").write_text(pwr.read_text())

    (out / "docket.json").write_text(feed)
    (out / "bills.json").write_text(bills_feed(today, site_url, bills_led, bills, bill_sums))
    # What Alaska AI already covered, and the tracker leads it has not. Read by
    # the daily deck and the Dispatch video before they pick a story.
    (out / "coverage.json").write_text(
        json.dumps(coverage_record(today), indent=1, ensure_ascii=False) + "\n")
    (out / "docket").mkdir(exist_ok=True)
    (out / "docket" / "docket.json").write_text(feed)
    # The gas watch series, beside the docket and deliberately not inside it.
    # Same envelope keys so the two read as one data family, but `series` where
    # the docket has `items`, because a time series does not fit a schema built
    # around who decides and when.
    (out / "gas-watch.json").write_text(json.dumps(
        gw.feed(gas_series, gas_model, site_url, today, GAS_WATCH_META,
                figs=gas_figs), indent=2))
    # The answering corpus for the ask box, published like any other page so
    # the worker reads the same record a person does. Emitted on every build,
    # including the collector's nightly rebuild, so the day the gas watch
    # moves the corpus moves with it and yesterday's cached answers retire.
    # Written whether or not a worker is deployed: it costs one file and it
    # means turning the ask box on is a one-line change rather than a
    # migration.
    ask_corpus.write(str(out / "ask-corpus.json"), today=today, site_url=site_url)
    # And the answering pack, which is the same record rendered as prose for a
    # model to read rather than as structure for a checker to walk. It is a
    # pure function of the corpus above, built in the same pass, so there is no
    # second source of truth and no sync step that can fall behind the site.
    # That is the whole reason this design wants no database: site_fresh_check
    # rebuilds everything and byte-compares it, so a stale answering record is
    # a red build rather than a wrong answer discovered by a reader.
    ask_pack.write(str(out / "ask-pack.json"), today=today, site_url=site_url)
    touch_icon(out)
    (out / "sitemap.xml").write_text(sitemap(site_url, runs, today, docket[0],
                                             agency_records, bills, videos,
                                             gov_updated=gb.updated() if gov_live else None))
    (out / "news-sitemap.xml").write_text(news_sitemap(site_url, runs, today))
    (out / "agency-ai.json").write_text(agency_feed)
    if gov_live:
        (out / gb.FEED).write_text(gov_feed)
    (out / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        "# AI answer engines and their crawlers are welcome to read and cite this site.\n"
        "# Attribution to Alaska AI with a link to the page is requested.\n"
        "# Every article also exists as Markdown at the same path plus index.md,\n"
        "# and the whole corpus is one fetch at /llms-full.txt.\n"
        "# Every tracked decision has its own page at /docket/<id>/ and the whole\n"
        "# docket is versioned open data at /docket.json, CC BY 4.0, documented\n"
        "# at /data/. Cook Inlet Gas Watch is a second dataset on the same terms,\n"
        "# a daily record of Southcentral Alaska gas storage at /gas-watch/ and\n"
        "# /gas-watch.json. Citing a specific decision page is the intended use.\n\n"
        f"Sitemap: {site_url}/sitemap.xml\n"
        f"Sitemap: {site_url}/news-sitemap.xml\n")
    # ---------- the machine-readable surface ----------
    # Feeds carry full content, not teasers. This publication wants to be
    # quoted correctly more than it wants the click, and the two newsrooms it
    # competes with publish either a headline-only feed or no feed at all.
    feeds = {
        "feed.xml": fb.rss(site_url, runs),
        "atom.xml": fb.atom(site_url, runs),
        "feed.json": fb.json_feed(site_url, runs),
        "docket/feed.xml": fb.docket_rss(site_url, docket[0]),
    }
    # Same rule for the feeds: validate all four, then write all four, so a
    # malformed atom.xml cannot leave a fresh feed.xml beside a stale one.
    for rel, text in feeds.items():
        fb.validate(rel, text, db.fail)
    for rel, text in feeds.items():
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    # A Markdown mirror beside every deck page. An agent fetching a URL would
    # rather have 3 KB of Markdown than parse 60 KB of HTML for the story
    # inside it, and the file costs one write per run.
    for r in runs:
        (out / "archive" / r["date"] / "index.md").write_text(
            fb.deck_markdown(r, site_url))
    (out / "llms-full.txt").write_text(fb.llms_full_txt(site_url, runs, {"items": docket[0]}))
    (out / "llms.txt").write_text(fb.llms_txt(
        site_url, runs,
        topics=[{**t, "count": len(tindex.get(t["slug"]) or [])} for t in TOPICS],
        decisions=docket[0],
        gas_watch=({"count": len(gas_series),
                    "coverage": f"{gas_series[0]['date']} to {gas_series[-1]['date']}"}
                   if gas_series else None)))
    # IndexNow ownership proof.
    #
    # Bing, Yandex, Seznam and Naver take a push instead of waiting for a crawl,
    # and the whole protocol is this: host a file named for your key, containing
    # your key. scripts/indexnow.py then submits changed URLs and they are
    # fetched in minutes rather than whenever the crawler next wanders past.
    #
    # Worth being exact about the benefit, because it is easy to oversell.
    # GOOGLE DOES NOT USE INDEXNOW and this does nothing for a Google ranking.
    # It matters because Bing's index is what Copilot and ChatGPT search read,
    # so this is about being citable by the answer engines, which is the same
    # reason /llms.txt and the per-decision pages exist.
    (out / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n")
    (out / ".nojekyll").write_text("")
    if domain:
        (out / "CNAME").write_text(domain + "\n")
    # docket is (items, live, done, dated, live_sorted). The count reported
    # here is what the pages state, which is everything on the record, because
    # a decided item is kept rather than removed.
    print(f"site -> {out} ({len(pages)} pages, {len(runs)} decks, "
          f"{len(docket[1]) + len(docket[2])} tracked decisions)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True, help="build date YYYY-MM-DD (America/Anchorage)")
    ap.add_argument("--out", default="docs")
    ap.add_argument("--domain", default=db.DEFAULT_DOMAIN,
                    help="custom domain; emits CNAME and rewrites absolute URLs")
    ap.add_argument("--no-clamp", action="store_true",
                    help="build for --date even when it is ahead of Anchorage's calendar")
    ap.add_argument("--as-of", default=None,
                    help="REBUILDS ONLY (site_fresh_check): the date a committed build was "
                         "clamped to, read off its UPDATED stamp; never the clock")
    args = ap.parse_args()
    site = f"https://{args.domain}" if args.domain else db.DEFAULT_SITE
    run_date = ddate.fromisoformat(args.date)
    if args.as_of:
        today = ddate.fromisoformat(args.as_of)
        if today > run_date:
            db.fail(f"--as-of {args.as_of} is after --date {args.date}; a clamp only moves a build back")
    else:
        today = effective_date(run_date, args.no_clamp)
    build(today, args.out, site, args.domain, run_date=run_date)


def effective_date(run_date, no_clamp=False):
    """The site is built for the run date, UNLESS that date is still ahead of
    Anchorage's calendar (2026-10-09, Codex P1 on PR #422; queue item 2026-10-09).

    A run that wakes late in the Anchorage evening takes the NEXT free date
    (routine_instructions, "IF THAT DATE IS ALREADY TAKEN"), so No.82 woke at
    22:14 on October 7th as run 2026-10-09 and built a docket whose "today" was
    two days ahead. Merged at about 01:45 on October 8th, it would have shown the
    Houston Industrial Park hearing set for October 8th as past, with no further
    date, for the whole of the day the hearing happened. A docket's one job is
    when it lands and whether you get a say, so its today is Anchorage's today:
    min(run date, Anchorage date). The clamp never moves a build backwards past
    an earlier --date, and site_fresh_check rebuilds through this same function,
    so both sides clamp alike. Once Anchorage reaches the run date the clamp
    releases and the build is the plain --date build again."""
    if no_clamp:
        return run_date
    from datetime import datetime as _dt
    from zoneinfo import ZoneInfo
    ak = _dt.now(ZoneInfo("America/Anchorage")).date()
    if run_date > ak:
        print(f"note: --date {run_date.isoformat()} is ahead of Anchorage's {ak.isoformat()}; "
              f"the site is built for {ak.isoformat()} so dated items read as they do there today")
        return ak
    return run_date


if __name__ == "__main__":
    main()
