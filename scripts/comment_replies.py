#!/usr/bin/env python3
"""comment_replies.py, the Alaska AI comment playbook (owner, December 6th, 2026).

The owner switched on a playbook for people who come at us sideways in the comments: answer the
way he would in public, sharp and sourced, instead of a canned PR line. This file is the only
way a routine run writes a comment, and it holds the guarantees:

- Alaska profile only, and only under a comment that `candidates` read from one of our own posts
  in this run, so a reply can never land anywhere else.
- Never LinkedIn (it stays professional) and never X (replies there spend the daily X allowance
  the X series needs).
- At most MAX_PER_RUN replies a run, one per comment, ever. ledger/comment_replies.json is the
  never-reply-twice memory and only this script writes it.
- Every reply passes the owner's copy rules and voice_mode.problems(): no link, no dash, colon or
  semicolon, never team size or how the work gets done, never slang.

Contract: https://docs.upload-post.com/api/comments (read 2026-12-06). List is
GET /api/uploadposts/comments, reply is POST /api/uploadposts/comments/create with JSON
{platform, user, comment_id, message} (Facebook and TikTok also need post_id).
Authentication is injected by Claude cloud Network secrets for api.upload-post.com.
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / 'scripts'))

BASE = 'https://api.upload-post.com/api'
USER = 'alaska_ai'
PLATFORMS = ('instagram', 'facebook', 'youtube', 'tiktok', 'threads', 'bluesky')
NEEDS_POST_ID = ('facebook', 'tiktok')
MAX_PER_RUN = 5
MAX_READS = 40
MAX_CHARS = 280
OWN_HANDLES = {'alaskaai_', 'alaska_ai', 'alaskaaihq', 'alaska ai', 'alaskaaihq.com',
               'alaskaai.bsky.social'}  # the helper's own Bluesky site reply (December 6th run)
LEDGER = REPO / 'ledger' / 'comment_replies.json'
POSTS = REPO / 'ledger' / 'views' / 'posts.json'


def transport(path, body=None):
    """One curl call. Never follows redirects, never retries a write, never prints headers."""
    args = ['curl', '--disable', '--silent', '--show-error', '--retry', '0', '--connect-timeout', '30',
            '--max-time', '60', '--proto', '=https', '--header', 'Accept: application/json',
            '--write-out', '\n%{http_code}']
    if body is not None:
        args += ['--request', 'POST', '--header', 'Content-Type: application/json',
                 '--data-binary', json.dumps(body)]
    args.append(BASE + path)
    result = subprocess.run(args, capture_output=True, text=True, timeout=70, check=False)
    if result.returncode:
        raise RuntimeError('transport failed with curl exit %d' % result.returncode)
    raw, status = result.stdout.rsplit('\n', 1)
    try:
        return int(status), json.loads(raw)
    except ValueError:
        return int(status), {'error': 'non-JSON response'}


def load_ledger():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text())
    return {'_spec': 'Comments the Alaska routine has replied to. Written only by scripts/comment_replies.py.',
            'replies': []}


def recent_posts(days, now):
    data = json.loads(POSTS.read_text())
    cutoff = now - timedelta(days=days)
    out = []
    posts = data.get('posts', [])
    # view_tracker.py keeps posts keyed by '<request_id>:<platform>' (a dict), the
    # first live run on December 6th crashed iterating it as a list. Accept both.
    if isinstance(posts, dict):
        posts = list(posts.values())
    for p in posts:
        if not isinstance(p, dict):
            continue
        if p.get('platform') not in PLATFORMS or not p.get('platform_post_id'):
            continue
        try:
            when = datetime.fromisoformat(p['published'].replace('Z', '+00:00'))
        except (KeyError, ValueError, AttributeError):
            continue
        if when >= cutoff:
            out.append(p)
    out.sort(key=lambda p: p['published'], reverse=True)
    return out


def comment_text(c):
    return c.get('text') or c.get('message') or ''


def comment_author(c):
    u = c.get('user') or c.get('from') or c.get('author') or {}
    if isinstance(u, dict):
        return u.get('username') or u.get('name') or u.get('handle') or ''
    return c.get('username') or str(u)


def candidates(days, out, send=transport, now=None):
    now = now or datetime.now(timezone.utc)
    done = {(r['platform'], r['comment_id']) for r in load_ledger()['replies']}
    found, reads, errors = [], 0, []
    for p in recent_posts(days, now):
        if reads >= MAX_READS:
            break
        query = {'platform': p['platform'], 'user': USER, 'post_id': p['platform_post_id'], 'limit': 50}
        reads += 1
        status, resp = send('/uploadposts/comments?' + urlencode(query))
        if status != 200 or not resp.get('success', True):
            errors.append({'platform': p['platform'], 'post_id': p['platform_post_id'], 'http': status,
                           'error': resp.get('error_code') or resp.get('error') or resp.get('message')})
            continue
        for c in resp.get('comments') or []:
            cid = str(c.get('comment_urn') or c.get('id') or '')
            author = comment_author(c)
            if not cid or (p['platform'], cid) in done or author.lower().lstrip('@') in OWN_HANDLES:
                continue
            found.append({'platform': p['platform'], 'post_id': p['platform_post_id'], 'comment_id': cid,
                          'author': author, 'text': comment_text(c)[:500],
                          'timestamp': c.get('timestamp') or c.get('created_time'),
                          'post_title': (p.get('title') or '')[:160], 'post_url': p.get('url'),
                          'beat': p.get('beat')})
    report = {'read_utc': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'posts_read': reads,
              'comments': found, 'errors': errors}
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps(report, indent=2))
    return report


def reply_problems(message):
    import upload_post_rest as rest
    if not isinstance(message, str) or not message.strip():
        return ['reply needs text']
    problems = rest.owner_copy_problems(message, 'reply')
    if len(message) > MAX_CHARS:
        problems.append('reply is over %d characters' % MAX_CHARS)
    if '@' in message:
        problems.append('reply tags no one')
    if '#' in message:
        problems.append('reply carries no hashtag')
    return problems


def reply(plan_path, candidates_path, send=transport, now=None, dry_run=False):
    now = now or datetime.now(timezone.utc)
    plan = json.loads(Path(plan_path).read_text())
    listed = json.loads(Path(candidates_path).read_text())
    read = datetime.fromisoformat(listed['read_utc'].replace('Z', '+00:00'))
    if now - read > timedelta(hours=12):
        raise SystemExit('candidates file is older than 12 hours; read comments again first')
    known = {(c['platform'], c['comment_id']): c for c in listed['comments']}
    ledger = load_ledger()
    done = {(r['platform'], r['comment_id']) for r in ledger['replies']}
    results, sent = [], 0
    for item in plan:
        key = (item.get('platform'), str(item.get('comment_id')))
        row = {'platform': key[0], 'comment_id': key[1]}
        issues = reply_problems(item.get('message'))
        if key[0] not in PLATFORMS:
            issues.append('platform not in the playbook (LinkedIn and X never get replies)')
        if key not in known:
            issues.append('comment was not read from one of our posts in this run')
        if key in done:
            issues.append('already replied to this comment')
        if sent >= MAX_PER_RUN:
            issues.append('run already sent %d replies' % MAX_PER_RUN)
        if issues:
            results.append(dict(row, state='REFUSED', problems=issues))
            continue
        body = {'platform': key[0], 'user': USER, 'comment_id': key[1], 'message': item['message']}
        if key[0] in NEEDS_POST_ID:
            body['post_id'] = known[key]['post_id']
        if dry_run:
            results.append(dict(row, state='DRY_RUN', body=body))
            continue
        status, resp = send('/uploadposts/comments/create', body)
        ok = status == 200 and resp.get('success', False)
        sent += 1  # a refused write still counts against the cap, never retried
        results.append(dict(row, state='SENT' if ok else 'FAILED', http=status,
                            reply_id=resp.get('id') or (resp.get('result') or {}).get('comment_id'),
                            error=None if ok else (resp.get('error_code') or resp.get('error') or resp.get('message'))))
        if ok:
            ledger['replies'].append({'platform': key[0], 'comment_id': key[1],
                                      'post_id': known[key]['post_id'], 'message': item['message'],
                                      'kind': item.get('kind'), 'reply_id': results[-1]['reply_id'],
                                      'utc': now.strftime('%Y-%m-%dT%H:%M:%SZ')})
            done.add(key)
    if not dry_run:
        tmp = LEDGER.with_suffix('.tmp')
        tmp.write_text(json.dumps(ledger, indent=2) + '\n')
        os.replace(tmp, LEDGER)
    return results


def self_test():
    import tempfile
    global LEDGER, POSTS
    fails = []
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        LEDGER, POSTS = d / 'ledger.json', d / 'posts.json'
        now = datetime(2026, 12, 6, 12, tzinfo=timezone.utc)
        POSTS.write_text(json.dumps({'posts': [
            {'platform': 'instagram', 'platform_post_id': '111', 'published': '2026-12-05T08:00:00Z', 'title': 'a'},
            {'platform': 'linkedin', 'platform_post_id': 'urn:li:ugcPost:1', 'published': '2026-12-05T08:00:00Z'},
            {'platform': 'x', 'platform_post_id': '9', 'published': '2026-12-05T08:00:00Z'},
            {'platform': 'facebook', 'platform_post_id': '222', 'published': '2026-11-01T08:00:00Z'}]}))
        calls = []

        def fake(path, body=None):
            calls.append((path, body))
            if body is None:
                return 200, {'success': True, 'comments': [
                    {'id': 'c1', 'text': 'AI slop', 'user': {'username': 'troll'}},
                    {'id': 'c2', 'text': 'thanks', 'user': {'username': 'alaskaai_'}}]}
            return 200, {'success': True, 'id': 'r1'}
        out = d / 'c.json'
        rep = candidates(3, out, fake, now)
        if [c['comment_id'] for c in rep['comments']] != ['c1']:
            fails.append('candidates should list only the outside comment on the in-window Instagram post')
        # the real ledger/views/posts.json shape: posts keyed by id, not a list
        keyed = json.loads(POSTS.read_text())['posts']
        POSTS.write_text(json.dumps({'posts': {'%d:%s' % (i, q['platform']): q for i, q in enumerate(keyed)}}))
        rep = candidates(3, out, fake, now)
        if [c['comment_id'] for c in rep['comments']] != ['c1']:
            fails.append('candidates must read posts.json when posts is a dict keyed by id')
        POSTS.write_text(json.dumps({'posts': keyed}))
        if any('linkedin' in p or 'platform=x' in p for p, _ in calls):
            fails.append('LinkedIn and X must never be read for replies')
        plan = d / 'plan.json'
        plan.write_text(json.dumps([
            {'platform': 'instagram', 'comment_id': 'c1', 'message': 'Every number links to the filing it came from. Point at the one you think is wrong.'},
            {'platform': 'instagram', 'comment_id': 'c9', 'message': 'Fine reply'},
            {'platform': 'linkedin', 'comment_id': 'c1', 'message': 'Fine reply'}]))
        res = reply(plan, out, fake, now)
        if [r['state'] for r in res] != ['SENT', 'REFUSED', 'REFUSED']:
            fails.append('only the listed Instagram comment may be answered: %s' % [r['state'] for r in res])
        res2 = reply(plan, out, fake, now)
        if res2[0]['state'] != 'REFUSED':
            fails.append('a comment is never answered twice')
        for msg in ['We are one guy and a pile of AI agents.', 'Read it at alaskaaihq.com', 'Wrong: read it',
                    'no cap this is bussin']:
            if not reply_problems(msg):
                fails.append('reply rules missed: ' + msg)
        try:
            reply(plan, out, fake, now + timedelta(hours=13))
            fails.append('a stale candidates file must be refused')
        except SystemExit:
            pass
    for f in fails:
        print('FAIL', f)
    print('comment_replies self-test', 'clean' if not fails else 'FAILED')
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--self-test', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    c = sub.add_parser('candidates', help='read comments on our recent posts')
    c.add_argument('--days', type=int, default=3)
    c.add_argument('--out', required=True)
    r = sub.add_parser('reply', help='send the planned replies')
    r.add_argument('--plan', required=True)
    r.add_argument('--candidates', required=True)
    r.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    if args.self_test or args.cmd is None:
        return self_test()
    if args.cmd == 'candidates':
        rep = candidates(args.days, args.out)
        print('read %d posts, %d new outside comments, %d read errors' %
              (rep['posts_read'], len(rep['comments']), len(rep['errors'])))
        return 0
    res = reply(args.plan, args.candidates, dry_run=args.dry_run)
    print(json.dumps(res, indent=2))
    return 0 if all(r['state'] in ('SENT', 'DRY_RUN') for r in res) else 2


if __name__ == '__main__':
    sys.exit(main())
