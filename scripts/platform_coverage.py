#!/usr/bin/env python3
"""Every Alaska AI story on every Alaska platform (owner, December 8th, 2026).

Owner, verbatim: "No post should ever. skip platforms." and "it shouldn't just block that, it
should if it finds that, it should fix it and make sure the post is going to all platforms...
they don't all have to get posted at the same time, but they at least all have to be queued...
I'm not spending all this time and money creating all of this just for you to reduce our
exposure."

This is the check that finds a story that missed a platform, so the run that finds it queues it.
It reads, it never posts:

- the durable delivery claims on refs/heads/claude/social-delivery-state-v1 (every edition of every
  lane that goes through scripts/upload_post_rest.py: deck, velocity, agency stories, roundups),
- Upload-Post history and the schedule, to tell a claim that went live or is queued from one that
  failed.

For each Alaska edition first claimed inside the window it prints, per platform, one of
  live       published (history says success)
  queued     scheduled with Upload-Post, or accepted and not yet in history
  failed     history says it failed: retry it (Upload-Post retry_post on its request_id)
  unknown    claimed with no provider answer: reconcile it, never resubmit blind
  missing    never claimed: queue it with a fresh manifest for that platform
and a work order of what to do about each gap. `edition` exits 1 while any platform of one edition
is missing, failed or unknown, so a lane can't call itself done with a platform left off.

The queueing itself goes through the helper as any other post does, so it gets the caption gate,
the posting window, human pace, the per-platform story guard and the X allowance. A backfilled
platform lands in its own next window, never all at once. YouTube takes video only: an edition with
no Reel is reported as needing one (`needs_video`), which the run renders with deck_reel.py and its
voice before it queues YouTube.

Usage:
  platform_coverage.py report  [--days 7] [--state FILE] [--history F ...] [--schedule F] [--json]
  platform_coverage.py edition --edition <id> [same sources]
  platform_coverage.py --self-test
With no --history and --schedule it reads them live through upload_post_rest.transport, which only
the routine environment can do.
"""
import argparse
import json
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PROFILE = 'alaska_ai'
STATE_REF = 'refs/heads/claude/social-delivery-state-v1'
PLATFORMS = ('youtube', 'facebook', 'instagram', 'tiktok', 'linkedin', 'bluesky', 'threads',
             'pinterest', 'telegram', 'x')
VIDEO_ONLY = {'youtube'}
DONE = {'live', 'queued'}
ACTION = {
    'missing': 'queue it: one manifest for this platform, dry run, then upload',
    'failed': 'retry it with Upload-Post retry_post on its request_id, or queue a fresh manifest if the media is gone',
    'unknown': 'reconcile the receipt against history before anything else, never resubmit blind',
    'needs_video': 'render the voiced Reel (deck_reel.py), then queue YouTube',
}


def _time(value):
    if not value:
        return None
    text = str(value).strip().replace('Z', '+00:00')
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def _failed(value):
    return value is False or str(value).strip().lower() == 'false'


def _items(raw, *keys):
    data = raw.get('result', raw) if isinstance(raw, dict) else raw
    if isinstance(data, dict):
        for key in keys:
            if isinstance(data.get(key), list):
                return data[key]
        return []
    return data or []


# ------------------------------------------------------------------ sources

def read_state(path=None):
    if path:
        return json.loads(Path(path).read_text())
    subprocess.run(['git', '-C', str(REPO), 'fetch', '-q', 'origin',
                    STATE_REF + ':refs/coverage-read/state'], check=True)
    out = subprocess.run(['git', '-C', str(REPO), 'show', 'refs/coverage-read/state:state.json'],
                         check=True, capture_output=True).stdout
    return json.loads(out)


def read_provider(history_files, schedule_file, pages=6):
    if history_files or schedule_file:
        history = [row for f in history_files or [] for row in _items(json.loads(Path(f).read_text()), 'history')]
        schedule = _items(json.loads(Path(schedule_file).read_text()), 'scheduled_posts', 'items') if schedule_file else []
        return history, schedule
    sys.path.insert(0, str(REPO / 'scripts'))
    import upload_post_rest as rest
    history = []
    for page in range(1, pages + 1):
        rows = _items(rest.transport('GET', '/uploadposts/history?page=%d&limit=100' % page), 'history')
        history += rows
        if len(rows) < 100:
            break
    schedule = _items(rest.transport('GET', '/uploadposts/schedule'), 'scheduled_posts', 'items')
    return history, schedule


# ------------------------------------------------------------------ the check

def editions(state, since):
    """{edition: {'first': time, 'claims': {platform: [delivery, ...]}, 'kinds': set()}} for Alaska
    feed claims first made at or after `since`."""
    out = {}
    raw = state.get('deliveries', {})
    for item in (raw.values() if isinstance(raw, dict) else raw):
        ident = item.get('identity') or {}
        if ident.get('user') != PROFILE or ident.get('placement') not in (None, 'feed'):
            continue
        if ident.get('segment_index', 0) != 0:
            continue   # X series extras ride on the main X post
        at = _time(item.get('started_at'))
        entry = out.setdefault(ident['edition_id'], {'first': at, 'claims': defaultdict(list)})
        if at and (entry['first'] is None or at < entry['first']):
            entry['first'] = at
        entry['claims'][ident['platform']].append(item)
    return {e: v for e, v in out.items() if v['first'] and v['first'] >= since}


def status_of(claims, history, schedule):
    """One platform's status from its claims and what the provider shows for them."""
    by_request = {h.get('request_id'): h for h in history if h.get('request_id')}
    by_job = {h.get('job_id'): h for h in history if h.get('job_id')}
    queued = {s.get('job_id') for s in schedule}
    best = None
    for claim in claims:
        result = claim.get('result') or {}
        row = by_request.get(result.get('request_id')) or by_job.get(result.get('job_id'))
        if row is not None:
            state = 'failed' if _failed(row.get('success')) else 'live'
        elif result.get('job_id') and result['job_id'] in queued:
            state = 'queued'
        elif result.get('state') == 'ACCEPTED':
            state = 'queued'   # accepted and not in history yet
        elif result.get('state') in {'FAILED', 'REJECTED'}:
            state = 'failed'
        else:
            state = 'unknown'
        rank = {'live': 3, 'queued': 2, 'failed': 1, 'unknown': 0}
        if best is None or rank[state] > rank[best[0]]:
            best = (state, result.get('request_id') or result.get('job_id'))
    return best or ('missing', None)


def video_made(entry, history, schedule):
    """True when any platform of this edition carries a video, so YouTube can take the same Reel."""
    refs = {v for cs in entry['claims'].values() for c in cs
            for v in ((c.get('result') or {}).get('request_id'), (c.get('result') or {}).get('job_id')) if v}
    rows = [h for h in history if h.get('request_id') in refs or h.get('job_id') in refs]
    rows += [s for s in schedule if s.get('job_id') in refs]
    return any(str(r.get('media_type') or r.get('post_type') or '').lower() == 'video' for r in rows)


def check(state, history, schedule, since, platforms=PLATFORMS):
    """[{edition, first, platforms: {p: {status, ref}}, gaps: [{platform, status, action}]}]"""
    history = [h for h in history if h.get('profile_username') in (None, PROFILE)]
    schedule = [s for s in schedule if s.get('profile_username') in (None, PROFILE)]
    report = []
    for edition, entry in sorted(editions(state, since).items(), key=lambda kv: kv[1]['first']):
        rows, gaps = {}, []
        has_video = video_made(entry, history, schedule)
        for platform in platforms:
            status, ref = status_of(entry['claims'].get(platform, []), history, schedule)
            rows[platform] = {'status': status, 'ref': ref}
            if status in DONE:
                continue
            key = 'needs_video' if (status == 'missing' and platform in VIDEO_ONLY and not has_video) else status
            gaps.append({'platform': platform, 'status': status, 'ref': ref, 'action': ACTION[key]})
        report.append({'edition': edition, 'first': entry['first'].isoformat(),
                       'platforms': rows, 'gaps': gaps})
    return report


def render(report):
    lines = []
    for row in report:
        done = sum(1 for v in row['platforms'].values() if v['status'] in DONE)
        lines.append('%s  %d/%d platforms live or queued' % (row['edition'], done, len(row['platforms'])))
        for gap in row['gaps']:
            lines.append('    %-10s %-8s %s%s' % (gap['platform'], gap['status'], gap['action'],
                                                ('  [' + gap['ref'] + ']') if gap['ref'] else ''))
    if not any(r['gaps'] for r in report):
        lines.append('every edition is live or queued on every platform')
    return '\n'.join(lines)


# ------------------------------------------------------------------ self test

def self_test():
    def ok(cond, label):
        if not cond:
            raise SystemExit('FAIL ' + label)

    def claim(edition, platform, state='ACCEPTED', req=None, job=None, seg=0, placement='feed',
              user=PROFILE, at='2026-12-07T08:00:00+00:00'):
        result = {'state': state} if state else {}
        if req:
            result['request_id'] = req
        if job:
            result['job_id'] = job
        return {'identity': {'edition_id': edition, 'platform': platform, 'placement': placement,
                             'segment_index': seg, 'user': user, 'repository': 'r'},
                'result': result, 'started_at': at}

    since = datetime(2026, 12, 1, tzinfo=timezone.utc)
    full = [claim('2026-12-06', p, req='r-' + p) for p in PLATFORMS]
    hist = [{'profile_username': PROFILE, 'platform': p, 'request_id': 'r-' + p, 'success': True}
            for p in PLATFORMS]
    rep = check({'deliveries': full}, hist, [], since)
    ok(rep and rep[0]['gaps'] == [], 'an edition live everywhere has no gaps')

    part = [claim('2026-12-07', p, req='q-' + p) for p in PLATFORMS if p not in ('x', 'youtube')]
    part.append(claim('2026-12-07', 'tiktok', state=None))
    rep = check({'deliveries': part}, [], [], since)
    gaps = {g['platform']: g for g in rep[0]['gaps']}
    ok(set(gaps) == {'x', 'youtube'}, 'missing X and YouTube are the gaps, accepted ones are queued')
    ok('Reel' in gaps['youtube']['action'], 'YouTube with no video anywhere needs a Reel')
    ok(gaps['x']['status'] == 'missing', 'a platform never claimed reads missing')

    bad = [claim('2026-12-07', 'facebook', req='f1')]
    vid = [claim('2026-12-07', 'facebook', req='v1')]
    rep = check({'deliveries': vid}, [{'profile_username': PROFILE, 'request_id': 'v1', 'success': True,
                                       'media_type': 'video'}], [], since)
    ok('Reel' not in {g['platform']: g for g in rep[0]['gaps']}['youtube']['action'],
       'an edition with a video only needs YouTube queued')
    rep = check({'deliveries': bad}, [{'profile_username': PROFILE, 'request_id': 'f1', 'success': 'False'}], [], since)
    ok({g['platform']: g['status'] for g in rep[0]['gaps']}['facebook'] == 'failed', 'a failed post reads failed')
    rep = check({'deliveries': [claim('2026-12-07', 'facebook', state=None)]}, [], [], since)
    ok({g['platform']: g['status'] for g in rep[0]['gaps']}['facebook'] == 'unknown', 'no provider answer reads unknown')
    rep = check({'deliveries': [claim('2026-12-07', 'facebook', state=None),
                                claim('2026-12-07', 'facebook', req='ok')]},
                [{'profile_username': PROFILE, 'request_id': 'ok', 'success': True}], [], since)
    ok('facebook' not in {g['platform'] for g in rep[0]['gaps']}, 'a later live claim wins over an unknown one')

    rep = check({'deliveries': [claim('2026-12-07', 'x', job='j1', state='SCHEDULED')]}, [],
                [{'job_id': 'j1', 'profile_username': PROFILE}], since)
    ok('x' not in {g['platform'] for g in rep[0]['gaps']}, 'a scheduled job reads queued')

    noise = [claim('2026-12-07', 'instagram', placement='story'), claim('2026-12-07', 'x', seg=2),
             claim('2026-12-07', 'x', user='default'), claim('2026-11-20', 'x', at='2026-11-21T08:00:00+00:00')]
    ok(check({'deliveries': noise}, [], [], since) == [], 'Stories, X series extras, Texas and old editions are ignored')
    print('platform_coverage self-test: 11 checks passed')


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--self-test', action='store_true')
    sub = parser.add_subparsers(dest='cmd')
    for name in ('report', 'edition'):
        p = sub.add_parser(name)
        p.add_argument('--days', type=float, default=7)
        p.add_argument('--state')
        p.add_argument('--history', nargs='*')
        p.add_argument('--schedule')
        p.add_argument('--json', action='store_true')
        if name == 'edition':
            p.add_argument('--edition', required=True)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.cmd:
        parser.error('report, edition or --self-test')
    since = datetime.now(timezone.utc) - timedelta(days=args.days if args.cmd == 'report' else 30)
    history, schedule = read_provider(args.history, args.schedule)
    report = check(read_state(args.state), history, schedule, since)
    if args.cmd == 'edition':
        report = [r for r in report if r['edition'] == args.edition]
        if not report:
            print('%s has no Alaska delivery claims yet: every platform is missing' % args.edition)
            sys.exit(1)
    print(json.dumps(report, indent=1) if args.json else render(report))
    if args.cmd == 'edition' and report[0]['gaps']:
        sys.exit(1)


if __name__ == '__main__':
    main()
