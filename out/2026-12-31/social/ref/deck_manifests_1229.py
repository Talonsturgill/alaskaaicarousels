#!/usr/bin/env python3
"""Write the No.148 deck manifests (out/2026-12-29/social/manifests). Usage: deck_manifests.py TALL SQUARE [--no-alert]"""
import hashlib, json, sys
from pathlib import Path
R = Path("/home/user/alaskaaicarousels"); D = R / "out/2026-12-29"; S = D / "social"; C = S / "captions"
tall, sq = Path(sys.argv[1]), Path(sys.argv[2])
alert = None if "--no-alert" in sys.argv else {"kind": "breaking", "date": "2027-01-01"}
cap = lambda n: (C / f"{n}.txt").read_text().strip()
med = lambda *ps: [{"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in ps]
pin = R / "runs/2026-12-29/pinterest/pin-01.jpg"
slide = lambda n: R / f"out/2026-12-29/social/feed/slide-{n:02d}.jpg"
out = S / "manifests"; out.mkdir(parents=True, exist_ok=True)
for f in out.glob("*.json"): f.unlink()
base = {"repository": "Talonsturgill/alaskaaicarousels", "edition_id": "2026-12-29", "user": "alaska_ai", "placement": "feed", "segment_index": 0}
def w(name, **m):
    m = {**base, **m}
    if alert: m["alert"] = alert
    (out / f"{name}.json").write_text(json.dumps(m, indent=1)); print(name)
w("linkedin", platform="linkedin", media_type="video", media=med(sq), title=cap("linkedin"),
  options={"target_linkedin_page_id": "117084989", "first_comment": cap("linkedin_comment"), "visibility": "PUBLIC"})
w("facebook", platform="facebook", media_type="video", media=med(tall), title=cap("facebook"), options={"facebook_page_id": "2003130316607965"})
w("instagram", platform="instagram", media_type="video", media=med(tall), title=cap("instagram"))
w("tiktok", platform="tiktok", media_type="video", media=med(tall), title=cap("tiktok"),
  options={"post_mode": "DIRECT_POST", "privacy_level": "PUBLIC_TO_EVERYONE"})
w("youtube", platform="youtube", media_type="video", media=med(tall), title=cap("youtube_title"),
  options={"youtube_title": cap("youtube_title"), "youtube_description": cap("youtube"), "privacyStatus": "public"})
w("x", platform="x", media_type="video", media=med(tall), title=cap("x"), options={})
w("x-1", platform="x", segment_index=1, media_type="photos", media=med(slide(2)), title=cap("x1"), options={})
w("x-2", platform="x", segment_index=2, media_type="text", media=[], title=cap("x2"), options={})
w("x-3", platform="x", segment_index=3, media_type="photos", media=med(slide(7)), title=cap("x3"), options={})
w("threads", platform="threads", media_type="video", media=med(tall), title=cap("threads"))
w("bluesky", platform="bluesky", media_type="video", media=med(tall), title=cap("bluesky"),
  options={"bluesky_tags": "Alaska,AlaskaNews,AlaskaFisheries,AI,Fisheries"})
w("telegram", platform="telegram", media_type="video", media=med(tall), title=cap("telegram"))
w("pinterest", platform="pinterest", media_type="photos", media=med(pin), title=cap("pinterest_title"),
  options={"pinterest_description": cap("pinterest"), "pinterest_alt_text": cap("pinterest_alt"), "pinterest_board_id": "257760847362320801"})
