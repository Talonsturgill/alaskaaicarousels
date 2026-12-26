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

The daily film (alaska-ai-weekly) posts through its own routine and leaves no claim here, so its
copies are found by story instead: every film in docs/videos/videos.json dated inside the window is
fingerprinted the way scripts/story_guard.py fingerprints a story, and each Alaska video post or
scheduled video in the 96 hours from the film's Alaska day that tells the same story, and that no
lane here claimed, counts for its platform. A failed film copy is retried here with retry_post. A
missing one is named in the run report, because the film routine queues its own posts and this
repository never writes to alaska-ai-weekly.

Usage:
  platform_coverage.py report  [--days 7] [--state FILE] [--history F ...] [--schedule F] [--films F] [--no-films] [--json]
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
FILM_FEED = REPO / 'docs' / 'videos' / 'videos.json'
FILM_HOURS = 96  # the film routine can post days after its date (2026-12-22's posted Dec 24th to 25th)
ALASKA_OFFSET = timedelta(hours=-9)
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
FILM_ACTION = {
    'failed': 'retry it with Upload-Post retry_post on its request_id',
    'missing': 'film lane: name it in the run report, the film routine (alaska-ai-weekly) queues its own posts',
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


def _body(result):
    """upload_post_rest.transport(path) returns (http_code, response); a non-200 read is refused."""
    code, response = result if isinstance(result, tuple) else (200, result)
    if code != 200:
        raise RuntimeError('provider read answered HTTP %s' % code)
    return response


def read_provider(history_files, schedule_file, pages=6):
    if history_files or schedule_file:
        history = [row for f in history_files or [] for row in _items(json.loads(Path(f).read_text()), 'history')]
        schedule = _items(json.loads(Path(schedule_file).read_text()), 'scheduled_posts', 'items') if schedule_file else []
        return history, schedule
    sys.path.insert(0, str(REPO / 'scripts'))
    import upload_post_rest as rest
    history = []
    for page in range(1, pages + 1):
        rows = _items(_body(rest.transport('/uploadposts/history?page=%d&limit=100' % page)), 'history')
        history += rows
        if len(rows) < 100:
            break
    schedule = _items(_body(rest.transport('/uploadposts/schedule')), 'scheduled_posts', 'items')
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
    # A retry_post upload is a new history row naming the one it retried; a failed post whose
    # retry published is live (2026-12-24: three YouTube retries read failed after going live).
    retried = {h['retry_of_request_id'] for h in history
               if h.get('retry_of_request_id') and h.get('success') is not None and not _failed(h.get('success'))}
    best = None
    for claim in claims:
        result = claim.get('result') or {}
        row = by_request.get(result.get('request_id')) or by_job.get(result.get('job_id'))
        if row is not None:
            state = 'failed' if _failed(row.get('success')) and row.get('request_id') not in retried else 'live'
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


# ------------------------------------------------------------------ the film lane

def read_films(path=None):
    path = Path(path) if path else FILM_FEED
    if not path.exists():
        return []
    data = json.loads(path.read_text())
    return data.get('videos', []) if isinstance(data, dict) else data


def _story_guard():
    sys.path.insert(0, str(REPO / 'scripts'))
    import story_guard
    return story_guard


def _row_text(row):
    parts = [str(row.get(k) or '') for k in ('post_title', 'title', 'post_caption', 'caption', 'description')]
    fields = row.get('fields')
    if isinstance(fields, dict):
        parts += [str(v) for k, v in fields.items() if isinstance(v, str) and
                  any(w in k.lower() for w in ('title', 'description', 'caption'))]
    return '\n'.join(p for p in parts if p)


def _is_video(row):
    kind = str(row.get('media_type') or row.get('post_type') or
               (row.get('fields') or {}).get('media_type') or '').lower()
    return 'video' in kind or kind == 'reels'


def _is_story(row):
    kinds = [row.get('facebook_media_type'), row.get('post_type'), (row.get('fields') or {}).get('media_type')]
    return any('stor' in str(k or '').lower() for k in kinds)


def film_check(films, state, history, schedule, since, platforms=PLATFORMS):
    """[{edition: 'film <id>', title, first, platforms, gaps}] for every film dated at or after
    `since`. A copy is an Alaska video, not a Story, posted or scheduled within FILM_HOURS of the
    film's Alaska day, that no lane here claimed and that tells the film's story."""
    sg = _story_guard()
    claimed = set()
    raw = state.get('deliveries', {})
    for item in (raw.values() if isinstance(raw, dict) else raw):
        result = item.get('result') or {}
        claimed.update(v for v in (result.get('request_id'), result.get('job_id')) if v)
    rows = []
    for row in history:
        if row.get('profile_username') in (None, PROFILE) and _is_video(row) and not _is_story(row):
            if not ({row.get('request_id'), row.get('job_id')} & claimed):
                at = _time(row.get('upload_timestamp'))
                state_ = 'failed' if _failed(row.get('success')) else 'live'
                if at:
                    rows.append((at, [row.get('platform')], state_, row.get('request_id'), _row_text(row)))
    for row in schedule:
        if row.get('profile_username') in (None, PROFILE) and _is_video(row) and not _is_story(row):
            if row.get('job_id') not in claimed:
                at = _time(row.get('scheduled_date'))
                if at:
                    rows.append((at, list(row.get('platforms') or [row.get('platform')]), 'queued',
                                 row.get('job_id'), _row_text(row)))
    picked = []
    for film in films:
        try:
            day = datetime.fromisoformat(str(film.get('date'))[:10]).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
        start = day - ALASKA_OFFSET
        if start + timedelta(days=1) < since:
            continue
        picked.append((film, start))
    if not picked:
        return []
    prints = [sg.fingerprint(' '.join([f.get('caption', ''), f.get('topic', '')]), f.get('entities', ()))
              for f, _ in picked]
    row_prints = [sg.fingerprint(text) for *_, text in rows]
    days = [(start + timedelta(hours=12)).date() for _, start in picked] + \
           [(at + ALASKA_OFFSET).date() for at, *_ in rows]
    sg.promote_names(prints + row_prints)
    idf = sg.idf_table(prints + row_prints, days)
    owner = {}
    for i, (at, plats, status, ref, _) in enumerate(rows):
        best = None
        for j, (film, start) in enumerate(picked):
            if not (start - timedelta(hours=2) <= at <= start + timedelta(hours=FILM_HOURS)):
                continue
            hit, score, *_ = sg.same_story(prints[j], row_prints[i], idf)
            if hit and (best is None or score > best[1]):
                best = (j, score)
        if best:
            owner.setdefault(best[0], []).append((plats, status, ref))
    rank = {'live': 3, 'queued': 2, 'failed': 1}
    report = []
    for j, (film, start) in sorted(enumerate(picked), key=lambda kv: kv[1][1]):
        found = {}
        for plats, status, ref in owner.get(j, []):
            for platform in plats:
                if platform not in found or rank[status] > rank[found[platform][0]]:
                    found[platform] = (status, ref)
        out, gaps = {}, []
        for platform in platforms:
            status, ref = found.get(platform, ('missing', None))
            out[platform] = {'status': status, 'ref': ref}
            if status not in DONE:
                gaps.append({'platform': platform, 'status': status, 'ref': ref, 'action': FILM_ACTION[status]})
        report.append({'edition': 'film %s' % film.get('id'), 'title': film.get('title'),
                       'first': start.isoformat(), 'platforms': out, 'gaps': gaps})
    return report


def render(report):
    lines = []
    for row in report:
        done = sum(1 for v in row['platforms'].values() if v['status'] in DONE)
        name = row['edition'] + ((' (%s)' % row['title']) if row.get('title') else '')
        lines.append('%s  %d/%d platforms live or queued' % (name, done, len(row['platforms'])))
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
    rep = check({'deliveries': bad}, [{'profile_username': PROFILE, 'request_id': 'f1', 'success': False},
                                      {'profile_username': PROFILE, 'request_id': 'f2', 'success': True,
                                       'retry_of_request_id': 'f1'}], [], since)
    ok('facebook' not in {g['platform'] for g in rep[0]['gaps']}, 'a failed post whose retry published reads live')
    rep = check({'deliveries': bad}, [{'profile_username': PROFILE, 'request_id': 'f1', 'success': False},
                                      {'profile_username': PROFILE, 'request_id': 'f2', 'success': False,
                                       'retry_of_request_id': 'f1'}], [], since)
    ok({g['platform']: g['status'] for g in rep[0]['gaps']}['facebook'] == 'failed', 'a failed retry still reads failed')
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
    film = {'id': 'two-piers', 'date': '2026-12-07', 'title': 'Two Piers',
            'caption': 'Petersburg Assembly widened its data center pause 4 to 3 after a 7 to 0 vote, '
                       'final vote December 14th at the former Ocean Beauty cannery site',
            'topic': 'Petersburg data center moratorium', 'entities': ['Petersburg', 'Ocean Beauty']}
    text = ('7 to 0, then 4 to 3. Petersburg Assembly widened its data center pause, final vote '
            'December 14th, Ocean Beauty cannery')
    other = 'Anchorage police Skydio drone pods, $50,000 memo, a public dashboard for every mission'
    def row(platform, req, words, at='2026-12-07T16:00:00Z', **kw):
        base = {'profile_username': PROFILE, 'platform': platform, 'request_id': req, 'success': True,
                'media_type': 'video', 'upload_timestamp': at, 'post_title': words}
        base.update(kw)
        return base
    live = [row(p, 'f-' + p, text) for p in PLATFORMS if p not in ('x', 'pinterest', 'telegram')]
    live.append(row('telegram', 'f-tg', text, success='False'))
    live.append(row('x', 'f-x-story', text, facebook_media_type='STORIES'))
    live.append(row('x', 'f-x-tx', text, profile_username='default'))
    live.append(row('pinterest', 'claimed', text))
    live.append(row('x', 'f-x-other', other))
    live.append(row('x', 'f-x-late', text, at='2026-12-12T12:00:00Z'))
    sched = [{'job_id': 'pin', 'profile_username': PROFILE, 'platforms': ['pinterest'], 'post_type': 'video',
              'scheduled_date': '2026-12-08T03:00:00', 'title': text}]
    state = {'deliveries': [claim('2026-12-07', 'pinterest', req='claimed')]}
    rep = film_check([film], state, live, [], since)
    gaps = {g['platform']: g['status'] for g in rep[0]['gaps']}
    ok(rep and rep[0]['edition'] == 'film two-piers', 'a film in the window gets its own row')
    ok(gaps.get('telegram') == 'failed', 'a failed film copy reads failed')
    ok(gaps.get('x') == 'missing', 'a Story, a Texas post, another story or a late post is no film copy')
    ok(gaps.get('pinterest') == 'missing', 'a post another lane claimed is not the film')
    ok(set(gaps) == {'x', 'pinterest', 'telegram'}, 'the film copies found count as live')
    rep = film_check([film], state, live, sched, since)
    ok('pinterest' not in {g['platform'] for g in rep[0]['gaps']}, 'a scheduled film copy reads queued')
    ok(film_check([dict(film, date='2026-11-20')], state, live, [], since) == [], 'an old film is skipped')
    print('platform_coverage self-test: 18 checks passed')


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
        if name == 'report':
            p.add_argument('--films', help='videos.json, default docs/videos/videos.json')
            p.add_argument('--no-films', action='store_true')
        if name == 'edition':
            p.add_argument('--edition', required=True)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.cmd:
        parser.error('report, edition or --self-test')
    since = datetime.now(timezone.utc) - timedelta(days=args.days if args.cmd == 'report' else 30)
    history, schedule = read_provider(args.history, args.schedule)
    state = read_state(args.state)
    report = check(state, history, schedule, since)
    if args.cmd == 'report' and not args.no_films:
        report += film_check(read_films(args.films), state, history, schedule, since)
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
