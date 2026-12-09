#!/usr/bin/env python3
"""Video first on every Alaska AI post (owner, December 8th, 2026).

Owner, verbatim: "I want, like, video first. I don't want a bunch of static images, like, here and
there is okay... out of our last 5 posts... 4 of them are static... Not anybody can make really good
AI generated video. And that's what we do well. So I want to index toward that for everything that
we do."

So on every Alaska feed platform that takes video, the default post is a coded, voiced video
(Remotion or deck_reel.py from the painted library, the Gemini voice and the music rotation). A still
image or document post is allowed "here and there": at most ALLOWANCE of the last WINDOW posts on
that platform, counting the one about to go, may be static. Past that the helper refuses it, unless
the manifest names a real fallback (the Gemini voice failed, or the Reel did not render), which the
receipt records.

Not counted and never refused: Pinterest (a pin is a designed image, and its video copy is silent),
text posts (the X series lines, Telegram alerts), Stories, and the owner's own ask.

Reads only. upload_post_rest.upload() calls check() with the history and schedule the story guard
already read, so it costs no extra request. Self-test: python3 scripts/format_mix.py --self-test
"""
import argparse
import json
import sys
from datetime import datetime, timezone

PROFILE = 'alaska_ai'
WINDOW = 5          # "out of our last 5 posts"
ALLOWANCE = 1       # "here and there is okay": one still in five, the one about to go included
STATIC = {'photo', 'photos', 'image', 'images', 'document', 'carousel'}
VIDEO = {'video', 'reel', 'reels'}
EXEMPT_PLATFORMS = {'pinterest'}
VIDEO_PLATFORMS = ('facebook', 'instagram', 'tiktok', 'youtube', 'linkedin', 'x', 'threads',
                   'bluesky', 'telegram')
FALLBACKS = {'no_voice', 'render_failed', 'gate_refused'}  # gate_refused: the velocity ladder's photo rung (December 9th)


def kind_of(media):
    """'static', 'video' or None (text, unknown) for a media or post type."""
    media = str(media or '').strip().lower()
    if media in STATIC:
        return 'static'
    if media in VIDEO:
        return 'video'
    return None


def _time(value):
    if not value:
        return None
    text = str(value).strip().replace('Z', '+00:00')
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def _truthy_failure(value):
    return value is False or str(value).strip().lower() == 'false'


def recent(history, schedule, platform, profile=PROFILE):
    """[(time, 'static'|'video')] for this profile's feed posts on this platform, live and queued,
    oldest first. Text posts and Stories don't count either way."""
    rows = []
    for item in history or []:
        if item.get('profile_username') != profile or item.get('platform') != platform:
            continue
        if _truthy_failure(item.get('success')):
            continue
        if str(item.get('facebook_media_type') or '').upper() == 'STORIES':
            continue
        kind = kind_of(item.get('media_type'))
        at = _time(item.get('upload_timestamp'))
        if kind and at:
            rows.append((at, kind))
    for item in schedule or []:
        if item.get('profile_username') != profile or platform not in (item.get('platforms') or []):
            continue
        kind = kind_of(item.get('post_type'))
        at = _time(item.get('scheduled_date'))
        if kind and at:
            rows.append((at, kind))
    rows.sort(key=lambda r: r[0])
    return rows


def check(platform, media_type, history, schedule, when=None, fallback=None, operator=False,
          placement='feed', profile=PROFILE):
    """None when the post may go, else the reason it is refused."""
    kind = kind_of(media_type)
    if kind != 'static' or profile != PROFILE or platform in EXEMPT_PLATFORMS or placement != 'feed':
        return None
    if operator:
        return None  # the owner's own ask goes out as he asked (December 8th, 2026)
    if fallback in FALLBACKS:
        return None
    when = _time(when) or datetime.now(timezone.utc)
    before = [k for at, k in recent(history, schedule, platform, profile) if at <= when]
    last = before[-(WINDOW - 1):]
    stills = last.count('static') + 1
    if stills > ALLOWANCE:
        return ('video first (owner, December 8th, 2026): this would be still number %d in the last %d '
                'Alaska %s posts, and the allowance is %d. Post the voiced Reel, or name the fallback '
                '(no_voice or render_failed) if the voice or the render failed'
                % (stills, len(last) + 1, platform, ALLOWANCE))
    return None


def mix(history, schedule, profile=PROFILE, n=10):
    """Per platform: the last n kinds, newest last, and the still share."""
    out = {}
    for platform in VIDEO_PLATFORMS:
        kinds = [k for _, k in recent(history, schedule, platform, profile)][-n:]
        if kinds:
            out[platform] = {'last': kinds, 'stills': kinds.count('static'), 'of': len(kinds)}
    return out


def velocity_problem(post, recorded):
    """Why a velocity ledger row may not be still art, or None. `recorded` is the ledger's posts."""
    if post.get('format') != 'art':
        return None
    if post.get('fallback') in FALLBACKS:
        return None
    last = [p.get('format') for p in recorded][-(WINDOW - 1):]
    stills = sum(1 for f in last if f in ('art', 'slides')) + 1
    if stills > ALLOWANCE:
        return ('video first (owner, December 8th, 2026): still art would be number %d in the last %d '
                'velocity posts. Make the voiced film, or set fallback to no_voice or render_failed '
                'with the reason' % (stills, len(last) + 1))
    return None


def _load(path):
    data = json.loads(open(path).read())
    data = data.get('result', data) if isinstance(data, dict) else data
    if isinstance(data, dict):
        return data.get('history') or data.get('scheduled_posts') or data.get('items') or []
    return data


def self_test():
    def ok(cond, label):
        if not cond:
            raise SystemExit('FAIL ' + label)
    hist = [{'profile_username': PROFILE, 'platform': 'instagram', 'media_type': 'video',
             'upload_timestamp': '2026-12-0%dT10:00:00Z' % d, 'success': True} for d in (1, 2, 3)]
    ok(check('instagram', 'photos', hist, [], when='2026-12-04T00:00:00Z') is None,
       'one still after three videos is allowed')
    hist.append({'profile_username': PROFILE, 'platform': 'instagram', 'media_type': 'photo',
                 'upload_timestamp': '2026-12-04T10:00:00Z', 'success': 'True'})
    ok(check('instagram', 'photos', hist, [], when='2026-12-05T00:00:00Z'),
       'a second still inside five is refused')
    ok(check('instagram', 'video', hist, [], when='2026-12-05T00:00:00Z') is None, 'video always goes')
    ok(check('instagram', 'photos', hist, [], when='2026-12-05T00:00:00Z', fallback='no_voice') is None,
       'a named fallback goes')
    ok(check('instagram', 'photos', hist, [], when='2026-12-05T00:00:00Z', operator=True) is None,
       "the owner's own ask goes")
    ok(check('pinterest', 'photos', hist, []) is None, 'Pinterest is exempt')
    ok(check('x', 'text', hist, []) is None, 'text is not counted')
    ok(check('instagram', 'photos', hist, [], placement='story') is None, 'Stories are exempt')
    ok(check('instagram', 'photos', hist, [], profile='default') is None, 'Alaska only')
    sched = [{'profile_username': PROFILE, 'platforms': ['tiktok'], 'post_type': 'photo',
              'scheduled_date': '2026-12-08T20:30:00'}]
    ok(check('tiktok', 'photos', [], sched, when='2026-12-09T00:00:00Z'), 'a queued still counts')
    ok(check('tiktok', 'photos', [], sched, when='2026-12-08T00:00:00Z') is None,
       'a still queued later than this post does not count against it')
    failed = [{'profile_username': PROFILE, 'platform': 'threads', 'media_type': 'photo',
               'upload_timestamp': '2026-12-03T10:00:00Z', 'success': 'False'}]
    ok(check('threads', 'photos', failed, [], when='2026-12-04T00:00:00Z') is None,
       'a failed post never counts')
    led = [{'format': 'film'}, {'format': 'film'}, {'format': 'art'}]
    ok(velocity_problem({'format': 'art'}, led), 'second still art in five velocity posts refused')
    ok(velocity_problem({'format': 'art', 'fallback': 'no_voice'}, led) is None, 'fallback art allowed')
    ok(velocity_problem({'format': 'film'}, led) is None, 'film allowed')
    ok(velocity_problem({'format': 'art'}, [{'format': 'film'}] * 4) is None, 'one in five allowed')
    print('format_mix self-test: 15 checks passed')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--self-test', action='store_true')
    sub = parser.add_subparsers(dest='command')
    rep = sub.add_parser('report', help='the last posts per platform, still or video')
    rep.add_argument('--history', required=True)
    rep.add_argument('--schedule', required=True)
    chk = sub.add_parser('check', help='may this post go as a still')
    chk.add_argument('--history', required=True)
    chk.add_argument('--schedule', required=True)
    chk.add_argument('--platform', required=True)
    chk.add_argument('--media-type', required=True)
    chk.add_argument('--when')
    chk.add_argument('--fallback')
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    if args.command == 'report':
        print(json.dumps(mix(_load(args.history), _load(args.schedule)), indent=1))
        return 0
    if args.command == 'check':
        problem = check(args.platform, args.media_type, _load(args.history), _load(args.schedule),
                        when=args.when, fallback=args.fallback)
        print(problem or 'OK')
        return 1 if problem else 0
    parser.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
