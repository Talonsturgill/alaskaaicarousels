# Deck 2026-12-25 social send plan (prepared, nothing sent). Run from the repo root. Record in prep.json.
1. Fill the Reel (the one open field), from the last section of out/2026-12-25/room/handoff.md: `python3 out/2026-12-25/social/fill_reel.py <reel.mp4> <reel_square.mp4>`
2. Room verdict and checks on both files: `python3 scripts/sound_check.py` / `motion_check.py` pass and the SHA is in out/video_checks/room_verdicts.json (the helper refuses otherwise).
3. Before EACH upload: `python3 scripts/upload_post_rest.py state --repository Talonsturgill/alaskaaicarousels --edition-id 2026-12-25 > out/2026-12-25/social/state_pre_$p.json`
4. Dry run all: `for p in linkedin facebook instagram tiktok youtube x x_seg1 threads bluesky pinterest telegram; do python3 scripts/upload_post_rest.py upload --manifest out/2026-12-25/social/manifests/$p.json --receipt-dir out/2026-12-25/social --dry-run > out/2026-12-25/social/dry_$p.txt; done`
5. Send ONE at a time in this order (exit 3 = accepted, read the receipt, never retry): linkedin facebook instagram tiktok youtube x x_seg1 threads bluesky pinterest telegram
   `python3 scripts/upload_post_rest.py upload --manifest out/2026-12-25/social/manifests/$p.json --receipt-dir out/2026-12-25/social > out/2026-12-25/social/send_$p.txt`
6. x_seg1 (16:45Z slot) must go before 16:15Z, or it is X SERIES SKIPPED. X segments 2 and 3 are HELD by the X budget (x_count.txt).
7. Confirm each job: `python3 scripts/upload_post_rest.py read status --query job_id=<job_id>`; then `platform_coverage.py edition --edition 2026-12-25` exits 0 and runs/2026-12-25/social_delivery.json is written.
