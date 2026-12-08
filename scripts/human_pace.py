#!/usr/bin/env python3
"""HUMAN PACE, enforced in code (owner, December 8th, 2026).

"no platform should be uploading tons of things within 60 seconds. No platform should upload
things faster than a human can, because we don't wanna trip the wires and show everybody that
we're AI channels... we wanna make sure that we're not getting flagged as AI slop, 'cause we're
really not."

Every real Alaska AI upload is held at least MIN_SPACING_MINUTES from every other post of the
same Upload-Post profile on the same platform, published or scheduled. YouTube gets the widest
spacing because it locked a sibling brand's channel after 11 uploads in under a day.

A post is only ever moved later, never dropped. A move that crosses the end of the Alaska day
still returns the moved time, so a posting day is never skipped. Different platforms never hold
each other up.

scripts/upload_post_rest.py applies it to every real alaska_ai upload, the owner's own ask
included, from the Upload-Post history and schedule the story guard already reads plus this
container's own sends (LOG), which the history can't show yet.

Self-test: python3 scripts/human_pace.py --self-test
"""
import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Minutes between two posts of one profile on one platform. The owner changes these here.
MIN_SPACING_MINUTES = {
    'x': 20,
    'threads': 20,
    'bluesky': 20,
    'telegram': 20,
    'linkedin': 20,
    'facebook': 20,
    'instagram': 20,
    'tiktok': 20,
    'pinterest': 20,
    'youtube': 120,
}
DEFAULT_MINUTES = 20
# This container's own accepted sends, newest last. History and the schedule can't show an
# immediate post that went out seconds ago, so the helper records each one here.
LOG = Path(os.environ.get('HUMAN_PACE_LOG', '/tmp/human_pace_sent.json'))
LOG_HOURS = 6


def spacing(platform):
    return timedelta(minutes=MIN_SPACING_MINUTES.get(str(platform or '').lower(), DEFAULT_MINUTES))


def _utc(moment):
    if moment.tzinfo is None:
        return moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def next_slot(platform, proposed, existing, now=None):
    """The earliest time at or after `proposed` (None means now) that sits at least the
    platform's spacing from every time in `existing`, that profile's published and scheduled
    posts on that platform. Only ever later, never dropped."""
    step = spacing(platform)
    when = _utc(proposed or now or datetime.now(timezone.utc))
    times = sorted(_utc(t) for t in existing if t is not None)
    while True:
        close = [t for t in times if abs(when - t) < step]
        if not close:
            return when
        when = max(close) + step


def ceil_second(moment):
    """Upload-Post takes whole seconds. Round up so the spacing is never shaved."""
    if moment.microsecond:
        moment = moment.replace(microsecond=0) + timedelta(seconds=1)
    return moment


def recent_sends(platform, profile, now=None):
    now = _utc(now or datetime.now(timezone.utc))
    try:
        rows = json.loads(LOG.read_text())
    except (OSError, ValueError):
        return []
    out = []
    for row in rows if isinstance(rows, list) else []:
        try:
            at = _utc(datetime.fromisoformat(str(row['at']).replace('Z', '+00:00')))
        except (KeyError, TypeError, ValueError):
            continue
        if row.get('platform') == platform and row.get('profile') == profile and at > now - timedelta(hours=LOG_HOURS):
            out.append(at)
    return out


def remember(platform, profile, at, now=None):
    now = _utc(now or datetime.now(timezone.utc))
    try:
        rows = json.loads(LOG.read_text())
        rows = rows if isinstance(rows, list) else []
    except (OSError, ValueError):
        rows = []
    rows.append({'platform': platform, 'profile': profile, 'at': _utc(at).isoformat()})
    keep = []
    for row in rows:
        try:
            if _utc(datetime.fromisoformat(str(row['at']).replace('Z', '+00:00'))) > now - timedelta(hours=LOG_HOURS):
                keep.append(row)
        except (KeyError, TypeError, ValueError):
            continue
    try:
        LOG.write_text(json.dumps(keep))
    except OSError:
        pass


def self_test():
    failures = []

    def expect(name, condition):
        print(('PASS ' if condition else 'FAIL ') + name)
        if not condition:
            failures.append(name)

    base = datetime(2026, 12, 8, 21, 0, tzinfo=timezone.utc)
    expect('an empty history keeps the proposed time', next_slot('x', base, []) == base)
    moved = next_slot('x', base + timedelta(seconds=30), [base])
    expect('two X posts 30 seconds apart are spread to at least 20 minutes',
           moved - base >= timedelta(minutes=20) and moved == base + timedelta(minutes=20))
    expect('another platform never blocks', next_slot('linkedin', base + timedelta(seconds=30), [])
           == base + timedelta(seconds=30))
    yt = next_slot('youtube', base + timedelta(minutes=30), [base])
    expect('YouTube waits its wider 120 minutes', yt == base + timedelta(minutes=120))
    chain = next_slot('instagram', base, [base, base + timedelta(minutes=15), base + timedelta(minutes=34)])
    expect('a run of close posts moves past all of them', chain == base + timedelta(minutes=54))
    later = next_slot('facebook', base, [base + timedelta(minutes=5)])
    expect('a post scheduled just after also counts', later == base + timedelta(minutes=25))
    expect('a post far enough before leaves the time alone',
           next_slot('threads', base, [base - timedelta(minutes=20)]) == base)
    late = datetime(2026, 12, 9, 8, 55, tzinfo=timezone.utc)  # 11:55 PM Alaska
    expect('a move past the end of the Alaska day is still a time, never a drop',
           next_slot('x', late, [late]) == late + timedelta(minutes=20))
    expect('None means now', next_slot('x', None, [], now=base) == base)
    expect('whole seconds round up', ceil_second(base + timedelta(microseconds=1)) == base + timedelta(seconds=1))
    global LOG
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        saved, LOG = LOG, Path(tmp) / 'sent.json'
        remember('x', 'alaska_ai', base, now=base)
        expect('a send in this container is remembered', recent_sends('x', 'alaska_ai', now=base) == [base])
        expect('remembered sends stay per platform', recent_sends('threads', 'alaska_ai', now=base) == [])
        LOG = saved
    print('human_pace self-test: %s' % ('OK' if not failures else '%d FAILED' % len(failures)))
    return 1 if failures else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description='Human pace spacing between posts on one platform.')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    print(json.dumps({'minutes': {**{p: DEFAULT_MINUTES for p in MIN_SPACING_MINUTES}, **MIN_SPACING_MINUTES}},
                     indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
