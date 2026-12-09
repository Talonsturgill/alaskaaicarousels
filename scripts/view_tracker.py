#!/usr/bin/env python3
"""view_tracker.py, the Alaska AI view loop (owner, December 3rd, 2026).

The owner asked for "view driven development": every Alaska AI post's views tracked every day,
and the daily routines leaning toward what wins. Before this, the watch routines only confirmed
that posts went out. Nothing measured which stories, formats, hooks, lengths or times earned
views, so the daily choices could not learn.

What it does, in one pass inside the existing daily run (PHASE 3.7 of
prompts/routine_instructions.md, no new automation):

  collect   Reads Upload-Post upload history for the alaska_ai profile, catalogs every Alaska post
            (platform, format, lane, beat, hook style, length, local hour), then reads per-post
            metrics. Stored copies (/post-analytics/cached) are free and read first. Live reads
            (/post-analytics/<request_id>) are spent only where a post has crossed an age
            checkpoint (1, 3, 7 and 21 days) without a snapshot, capped per run, and capped harder
            on X because X reads share the account's daily X allowance with X posting.
  score     Projects every post to its 7 day views with an age curve learned per platform
            (defaults until enough posts have early and late snapshots), divides by the platform's
            median to get a lift (1.0 is a typical post), and ranks each lever per platform:
            beat, hook style, caption length, format, lane, local time of day, weekday.
            Follows come first (owner's growth ask, December 8th, 2026): it also counts the
            follows each post earned (per post on TikTok and Instagram, Facebook's daily Page
            follows shared by views) and ranks beat, hook, length, format and lane by follows.
            Writes ledger/views/scorecard.json and the public docs/views.json, which the film
            routine in alaska-ai-weekly reads the same way it reads coverage.json.
  brief     Prints the plain text block the run reads before Phase 4 and carries in the Gmail
            draft: what wins and loses on each platform, and today's explore or exploit call.
  import    Seeds the store from saved Upload-Post JSON (history pages, cached or live analytics),
            for a development session that read them through the connector.

Read only against Upload-Post. Authentication is the cloud Network secret that
scripts/upload_post_rest.py relies on; this script never sees or sends a credential, never
writes to a provider and never retries a refused read.

  python3 scripts/view_tracker.py collect
  python3 scripts/view_tracker.py score
  python3 scripts/view_tracker.py brief
  python3 scripts/view_tracker.py self-test

Exit 0 on success. collect exits 0 with a BLOCKED line when Upload-Post can't be reached, so
the run carries on with yesterday's scorecard; score and brief never need the network.
"""
import argparse
import glob
import json
import math
import re
import statistics
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import post_windows  # noqa: E402  (shared Alaska time helpers)

CONFIG = REPO / 'config' / 'view_tracker.json'
STORE = REPO / 'ledger' / 'views'
POSTS = STORE / 'posts.json'
SNAPS = STORE / 'snapshots.jsonl'
SCORECARD = STORE / 'scorecard.json'
FOLLOWS = STORE / 'follows_daily.json'
PUBLIC = REPO / 'docs' / 'views.json'
SITE = 'https://alaskaaihq.com'

PLATFORMS = ('instagram', 'facebook', 'youtube', 'tiktok', 'linkedin', 'x', 'threads',
             'bluesky', 'pinterest', 'telegram')
# The metric each platform reports as reach of the post, in order of preference.
VIEW_FIELDS = {
    'instagram': ('views', 'plays', 'impressions', 'reach'),
    'facebook': ('views', 'video_views', 'impressions', 'reach'),
    'youtube': ('views',),
    'tiktok': ('views', 'play_count'),
    'linkedin': ('impressions', 'views'),
    'x': ('impressions', 'views', 'impression_count'),
    'threads': ('views', 'impressions'),
    'bluesky': ('views', 'impressions'),
    'pinterest': ('impressions', 'views', 'pin_click'),
    'telegram': ('views',),
}
ENGAGEMENT_FIELDS = ('likes', 'comments', 'shares', 'saves', 'reposts', 'retweets', 'replies',
                     'favorites', 'quotes')
LEVERS = ('beat', 'hook', 'length', 'format', 'lane', 'daypart', 'weekday')
# Followers a single post earned, as each platform reports it per post. Facebook reports follows
# only for the whole Page per day, so its follows come from Meta's daily count (collect reads it)
# and are shared out to the posts published in the days before (follow_credit below).
FOLLOW_FIELDS = ('new_followers', 'follows')
FOLLOW_LEVERS = ('beat', 'hook', 'length', 'format', 'lane')
RID = re.compile(r'^[A-Za-z0-9]{16,64}$')


# ---------------------------------------------------------------- small helpers

def now_utc():
    return datetime.now(timezone.utc)


def parse_time(value):
    if not value:
        return None
    text = str(value).strip().replace(' ', 'T')
    if text.endswith('Z'):
        text = text[:-1] + '+00:00'
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def iso(moment):
    return moment.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def load_config(path=CONFIG):
    return json.loads(Path(path).read_text())


def load_posts(path=POSTS):
    if not Path(path).exists():
        return {}
    return json.loads(Path(path).read_text()).get('posts', {})


def save_posts(posts, path=POSTS):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    body = {'_spec': 'Every Alaska AI post Upload-Post knows, keyed request_id:platform. Written only by '
                     'scripts/view_tracker.py. Views live in snapshots.jsonl.',
            'posts': dict(sorted(posts.items()))}
    Path(path).write_text(json.dumps(body, indent=1, ensure_ascii=False) + '\n')


def load_follows(path=FOLLOWS):
    """{platform: {YYYY-MM-DD: follows that day}} from the platform's own account counts."""
    if not Path(path).exists():
        return {}
    return json.loads(Path(path).read_text()).get('daily', {})


def save_follows(daily, path=FOLLOWS):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    body = {'_spec': 'New follows per day from each platform\'s own account count, for platforms '
                     'that report follows per Page rather than per post (Facebook, Meta Insights '
                     'page_daily_follows_unique, the day is the Page\'s Pacific day). Written only '
                     'by scripts/view_tracker.py.',
            'daily': {k: dict(sorted(v.items())) for k, v in sorted(daily.items())}}
    Path(path).write_text(json.dumps(body, indent=1) + '\n')


def follows_from_meta(payload):
    """Meta's page_daily_follows_unique series as {YYYY-MM-DD: count}. Each value's end_time is
    the midnight that closes the Page's day, so the day it counts is the one before."""
    out = {}
    body = unwrap(payload)
    for metric in (body.get('data') or []) if isinstance(body, dict) else []:
        if metric.get('name') != 'page_daily_follows_unique':
            continue
        for item in metric.get('values') or []:
            end, value = parse_time(item.get('end_time')), item.get('value')
            if end and isinstance(value, (int, float)) and not isinstance(value, bool):
                out[(end - timedelta(hours=12)).date().isoformat()] = int(value)
    return out


def load_snaps(path=SNAPS):
    if not Path(path).exists():
        return []
    rows = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except ValueError:
                continue
    return rows


def append_snaps(rows, path=SNAPS):
    old = load_snaps(path)
    existing = {(r['key'], r['at']) for r in old}
    with_follows = {(r['key'], r['at']) for r in old if 'follows' in r}
    # A snapshot stored before December 8th, 2026 dropped the post's follows. The same reading
    # with its follows is kept beside it, so follow scoring starts from the stored history.
    fresh = [r for r in rows if (r['key'], r['at']) not in existing
             or ('follows' in r and (r['key'], r['at']) not in with_follows)]
    if fresh:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'a') as handle:
            for row in sorted(fresh, key=lambda r: (r['at'], r['key'])):
                handle.write(json.dumps(row, sort_keys=True) + '\n')
    return len(fresh)


def unwrap(payload):
    """Accept a raw REST body or the connector's {result: ...} wrapper."""
    if isinstance(payload, dict) and 'result' in payload and isinstance(payload['result'], dict):
        return payload['result']
    return payload


# ---------------------------------------------------------------- classification

def words(text):
    return re.findall(r"[a-z0-9$][a-z0-9$'.,-]*", (text or '').lower())


def beat_of(text, beats):
    lowered = ' ' + re.sub(r'[^a-z0-9$ ]+', ' ', (text or '').lower()) + ' '
    lowered = re.sub(r'\s+', ' ', lowered)
    best, best_hits = 'other', 0
    for beat, terms in beats.items():
        hits = sum(lowered.count(' ' + term + ' ') for term in terms)
        if hits > best_hits:
            best, best_hits = beat, hits
    return best


def first_sentence(text):
    text = (text or '').strip()
    for line in text.splitlines():
        line = line.strip()
        if line:
            text = line
            break
    match = re.match(r'(.+?[.?!])(\s|$)', text)
    return (match.group(1) if match else text)[:240]


def hook_of(text):
    """The style of the opening line, the part a scroller reads before deciding."""
    first = first_sentence(text)
    if not first:
        return 'none'
    if first.endswith('?'):
        return 'question'
    if first.split()[0].lower() in {'who', 'what', 'why', 'how', 'where', 'which'}:
        return 'question'
    if first.lower().startswith(('from our', 'our ', 'we ')):
        return 'callback'
    head = [w.strip('.,;:') for w in first.split()[:6]]
    year = re.compile(r'^(19|20)[0-9]{2}$')  # a year names a date, not a count
    if re.match(r'^[$0-9]', first) or any(re.match(r'^[$]?[0-9][0-9,.]*%?$', w) and not year.match(w)
                                          for w in head):
        return 'number'
    lead = re.sub(r"[^A-Za-z']", '', first.split()[0]) if first.split() else ''
    if lead and lead[0].isupper() and lead.lower() not in {
            'the', 'a', 'an', 'this', 'that', 'it', 'there', 'in', 'on', 'at', 'when', 'what',
            'why', 'how', 'no', 'one', 'every', 'each', 'free', 'after', 'before'}:
        return 'named_actor'
    return 'statement'


def length_of(text):
    count = len(words(text))
    if count < 60:
        return 'short'
    if count <= 150:
        return 'medium'
    return 'long'


def daypart_of(local):
    hour = local.hour
    if 5 <= hour < 11:
        return 'morning'
    if 11 <= hour < 15:
        return 'midday'
    if 15 <= hour < 19:
        return 'afternoon'
    if 19 <= hour < 23:
        return 'evening'
    return 'night'


def placement_of(row):
    url = row.get('post_url') or ''
    title = row.get('post_title') or ''
    caption = row.get('post_caption') or ''
    if '/stories/' in url:
        return 'story'
    if re.search(r'\(\d+ of \d+\)|part \d+ of \d+', title, re.I):
        return 'story'
    # A Facebook Story has no permalink in Upload-Post history and a one-line caption. Every
    # Facebook feed post read through December 6th, 2026 had a URL, and a feed caption is held to
    # 150 characters or more by scripts/caption_gate.py. The old 80-character cut let six of the
    # film's Story segments (96 and 100 characters, posted a minute apart after the film) count as
    # feed films at 0 views and drag the Facebook film numbers down.
    if row.get('platform') == 'facebook' and not url and len(caption) < 150:
        return 'story'
    return 'feed'


def delivery_index(repo=REPO):
    """request_id -> (lane, edition) from this repository's own delivery records."""
    index = {}
    for lane, pattern in (('deck', 'runs/*/social_delivery.json'),
                          ('agency', 'stories/*/social_delivery.json'),
                          ('roundup', 'roundups/*/social_delivery.json')):
        for path in sorted(glob.glob(str(Path(repo) / pattern))):
            edition = Path(path).parent.name
            try:
                record = json.loads(Path(path).read_text())
            except (ValueError, OSError):
                continue
            stack = [record]
            while stack:
                item = stack.pop()
                if isinstance(item, dict):
                    rid = item.get('request_id')
                    if isinstance(rid, str) and RID.match(rid):
                        index[rid] = (lane, edition)
                    stack.extend(item.values())
                elif isinstance(item, list):
                    stack.extend(item)
    return index


def story_index(repo=REPO):
    """Story text per deck edition and per film title, for beat matching."""
    decks, films = {}, []
    topics = Path(repo) / 'ledger' / 'topics.json'
    if topics.exists():
        try:
            for entry in json.loads(topics.read_text()).get('entries', []):
                text = ' '.join([entry.get('topic', ''), entry.get('headline', ''),
                                 ' '.join(entry.get('entities', [])), ' '.join(entry.get('keywords', []))])
                decks[entry.get('run_date', '')] = text
        except (ValueError, OSError, AttributeError):
            pass
    videos = Path(repo) / 'docs' / 'videos' / 'videos.json'
    if videos.exists():
        try:
            for entry in json.loads(videos.read_text()).get('videos', []):
                films.append((entry.get('title', ''), ' '.join([
                    entry.get('topic', ''), entry.get('caption', ''), ' '.join(entry.get('entities', []))])))
        except (ValueError, OSError, AttributeError):
            pass
    return decks, films


def caption_key(text):
    """First 120 letters and digits of a caption, for matching one story's copies across formats."""
    return re.sub(r'[^a-z0-9]', '', (text or '').lower())[:120]


def deck_captions(history_rows):
    """Caption keys of every photo or document post. A deck goes out as photos or a PDF on
    TikTok and LinkedIn and as a voiced Reel on Facebook and Instagram with the same caption, so a
    video with one of these captions is the deck's Reel, not a film. Without this, every deck Reel
    from a run with no social_delivery.json (December 3rd and 4th, 2026, and the one-off posts)
    was scored as a film, which hid how slide Reels do."""
    keys = set()
    for row in history_rows:
        if row.get('media_type') in ('photo', 'document') and row.get('success') is True:
            key = caption_key(row.get('post_caption') or row.get('post_title'))
            if len(key) >= 60:
                keys.add(key)
    return keys


def classify(row, config, deliveries, decks, films, scheduled=None, deck_keys=None):
    platform = row.get('platform')
    rid = row.get('request_id')
    uploaded = parse_time(row.get('upload_timestamp'))
    published = uploaded
    if scheduled and scheduled.get(rid):
        run = parse_time(scheduled[rid])
        if run and (published is None or run > published):
            published = run
    title = row.get('post_title') or ''
    caption = row.get('post_caption') or title
    media = row.get('media_type') or 'unknown'
    placement = placement_of(row)
    lane, edition = deliveries.get(rid, (None, None))
    story = ''
    if lane == 'deck':
        story = decks.get(edition, '')
    if not lane:
        lowered = (title + ' ' + caption).lower()
        for film_title, film_story in films:
            if film_title and film_title.lower() in lowered:
                lane, story = 'film', film_story
                break
    if not lane and media == 'video' and deck_keys and caption_key(caption) in deck_keys:
        lane = 'deck'
    if not lane:
        lane = 'film' if media == 'video' else ('deck' if media in ('photo', 'document') else 'other')
    if placement == 'story':
        fmt = 'story_' + ('video' if media == 'video' else 'image')
    elif lane == 'deck':
        fmt = {'video': 'deck_reel', 'document': 'deck_pdf', 'photo': 'deck_photos',
               'text': 'text_post'}.get(media, 'deck_other')
    elif lane in ('agency', 'roundup'):
        fmt = lane + '_' + media
    else:
        fmt = {'video': 'film', 'text': 'text_post', 'photo': 'photo_post'}.get(media, media)
    local = post_windows.to_local(published) if published else None
    text_for_beat = ' '.join([story, title, caption])
    return {
        'request_id': rid,
        'platform': platform,
        'platform_post_id': row.get('platform_post_id'),
        'url': row.get('post_url'),
        'published': iso(published) if published else None,
        'local_hour': local.hour if local else None,
        'daypart': daypart_of(local) if local else None,
        'weekday': ('weekend' if local.weekday() >= 5 else 'weekday') if local else None,
        'media_type': media,
        'placement': placement,
        'lane': lane,
        'edition': edition,
        'format': fmt,
        'beat': beat_of(text_for_beat, config['beats']),
        'hook': hook_of(caption),
        'length': length_of(caption),
        'title': re.sub(r'\s+', ' ', title)[:140],
    }


def catalog(history_rows, config, posts, scheduled=None, repo=REPO):
    deliveries = delivery_index(repo)
    decks, films = story_index(repo)
    deck_keys = deck_captions(history_rows)
    added = 0
    for row in history_rows:
        if row.get('profile_username') != config['profile'] or row.get('success') is not True:
            continue
        rid, platform = row.get('request_id'), row.get('platform')
        if not (isinstance(rid, str) and RID.match(rid)) or platform not in PLATFORMS:
            continue
        key = rid + ':' + platform
        record = classify(row, config, deliveries, decks, films, scheduled, deck_keys)
        if key not in posts:
            added += 1
        else:
            # keep the earliest known publish time and any id learned later
            old = posts[key]
            record['platform_post_id'] = record['platform_post_id'] or old.get('platform_post_id')
            record['url'] = record['url'] or old.get('url')
        posts[key] = record
    return added


# ---------------------------------------------------------------- metrics

def views_of(platform, metrics):
    if not isinstance(metrics, dict):
        return None
    for field in VIEW_FIELDS.get(platform, ('views', 'impressions')):
        value = metrics.get(field)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return int(value)
    return None


def engagement_of(metrics):
    if not isinstance(metrics, dict):
        return None
    total = 0
    seen = False
    for field in ENGAGEMENT_FIELDS:
        value = metrics.get(field)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            total += int(value)
            seen = True
    return total if seen else None


def snapshot(key, platform, published, captured, metrics, source):
    views = views_of(platform, metrics)
    if views is None or captured is None:
        return None
    age = None
    if published:
        age = round((captured - published).total_seconds() / 3600, 1)
        if age < 0:
            return None
    row = {'key': key, 'at': iso(captured), 'age_h': age, 'views': views,
           'engagement': engagement_of(metrics), 'source': source}
    for field in ('avg_watch_seconds', 'reels_skip_rate', 'completion_rate', 'reach'):
        value = metrics.get(field)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            row[field] = round(float(value), 3)
    for field in ('shares', 'saves', 'profile_views'):
        value = metrics.get(field)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            row[field] = int(value)
    for field in FOLLOW_FIELDS:
        value = metrics.get(field)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            row['follows'] = int(value)
            break
    return row


def snaps_from_cached(payload, posts):
    rows = []
    body = unwrap(payload)
    for item in body.get('posts', []) if isinstance(body, dict) else []:
        rid, platform = item.get('request_id'), item.get('platform')
        key = '%s:%s' % (rid, platform)
        if key not in posts:
            continue
        published = parse_time(posts[key].get('published'))
        row = snapshot(key, platform, published, parse_time(item.get('captured_at')),
                       item.get('metrics'), 'cached')
        if row:
            rows.append(row)
    return rows


def snaps_from_live(payload, posts, read_at=None):
    rows = []
    body = unwrap(payload)
    if not isinstance(body, dict):
        return rows
    rid = (body.get('post') or {}).get('request_id')
    captured = parse_time(body.get('as_of')) or read_at or now_utc()
    for platform, entry in (body.get('platforms') or {}).items():
        key = '%s:%s' % (rid, platform)
        if key not in posts or not isinstance(entry, dict) or not entry.get('post_metrics'):
            continue
        published = parse_time(posts[key].get('published'))
        when = parse_time(entry.get('as_of')) or captured
        row = snapshot(key, platform, published, when, entry['post_metrics'], 'live')
        if row:
            rows.append(row)
    return rows


def latest_by_key(snaps):
    best = {}
    for row in snaps:
        if row.get('age_h') is None:
            continue
        old = best.get(row['key'])
        if old is None or row['age_h'] > old['age_h']:
            best[row['key']] = row
    return best


def due_reads(posts, snaps, config, now=None):
    """Feed posts that crossed an age checkpoint with no snapshot at or past it. Youngest
    checkpoint first (fresh signal for today's choices), then newest posts."""
    now = now or now_utc()
    latest = latest_by_key(snaps)
    horizon = config['history_days'] * 24
    due = []
    for key, post in posts.items():
        if post.get('placement') != 'feed' or not post.get('published'):
            continue
        age = (now - parse_time(post['published'])).total_seconds() / 3600
        if age > horizon:
            continue
        have = latest.get(key, {}).get('age_h', -1)
        crossed = [c for c in config['checkpoints_hours'] if age >= c and have < c * 0.9]
        if not crossed:
            continue
        due.append((min(crossed), -age, key))
    due.sort()
    return [key for _, _, key in due]


# ---------------------------------------------------------------- Upload-Post reads (collect)

def rest_get(path, send=None):
    import upload_post_rest  # the shared, credential-free transport
    send = send or upload_post_rest.transport
    status, body = send(path)
    return status, upload_post_rest.redact(body)


def collect(config, send=None, now=None, log=print):
    now = now or now_utc()
    posts = load_posts()
    snaps = load_snaps()
    cutoff = now - timedelta(days=config['history_days'])
    history, scheduled = [], {}
    for page in range(1, config['max_history_pages'] + 1):
        status, body = rest_get('/uploadposts/history?page=%d&limit=100' % page, send)
        if not 200 <= status < 300:
            log('BLOCKED: history page %d read failed with HTTP %d' % (page, status))
            break
        body = unwrap(body)
        rows = body.get('history', []) if isinstance(body, dict) else []
        for item in body.get('in_progress', []) if isinstance(body, dict) else []:
            if item.get('profile_username') == config['profile'] and item.get('run_date'):
                scheduled[item.get('request_id')] = item['run_date']
        history.extend(rows)
        oldest = min((parse_time(r.get('upload_timestamp')) for r in rows if r.get('upload_timestamp')),
                     default=None)
        if not rows or (oldest and oldest < cutoff):
            break
    added = catalog(history, config, posts, scheduled)

    cached_rows, cursor = [], None
    since = cutoff.strftime('%Y-%m-%d')
    for _ in range(10):
        query = 'user=%s&limit=200&since=%s' % (config['profile'], since)
        if cursor:
            query += '&cursor=' + re.sub(r'[^A-Za-z0-9_=-]', '', cursor)
        status, body = rest_get('/uploadposts/post-analytics/cached?' + query, send)
        if not 200 <= status < 300:
            log('cached analytics read failed with HTTP %d, live reads only' % status)
            break
        cached_rows.extend(snaps_from_cached(body, posts))
        body = unwrap(body)
        cursor = body.get('next_cursor') if isinstance(body, dict) else None
        if not (isinstance(body, dict) and body.get('has_more') and cursor):
            break
    stored = append_snaps(cached_rows)
    snaps = load_snaps()

    live, live_x, done_rids = 0, 0, set()
    for key in due_reads(posts, snaps, config, now):
        if live >= config['max_live_reads']:
            break
        rid, platform = key.split(':', 1)
        if platform == 'x':
            # Live X reads spend the Upload-Post plan's daily X allowance, the one that pays for
            # posting (10 X posts failed on Dec 7th, 2026 after X reads used it up). X views come
            # from the free stored copies above only.
            continue
        if rid in done_rids or not RID.match(rid):
            continue
        status, body = rest_get('/uploadposts/post-analytics/%s?platform=%s' % (rid, platform), send)
        live += 1
        done_rids.add(rid)
        if status == 429:
            log('live analytics rate limit reached after %d reads, stopping for today' % live)
            break
        if 200 <= status < 300:
            stored += append_snaps(snaps_from_live(body, posts))
        time.sleep(0.5 if send is None else 0)
    save_posts(posts)

    # Facebook has no per-post follow count, so read the Page's daily new follows once a run
    # (one read, not an X read). Upload-Post's own profile snapshot is not used for this: its
    # Facebook follower number jumped from 164 to 310 between December 4th and 5th, 2026 while
    # Meta's own count moved from 310 to 311.
    follow_days = 0
    query = 'user=%s&metric=page_daily_follows_unique&period=day&since=%s&until=%s' % (
        config['profile'], since, (now + timedelta(days=1)).strftime('%Y-%m-%d'))
    status, body = rest_get('/uploadposts/facebook/insights?' + query, send)
    if 200 <= status < 300:
        series = follows_from_meta(body)
        if series:
            daily = load_follows()
            daily.setdefault('facebook', {}).update(series)
            save_follows(daily)
            follow_days = len(series)
    else:
        log('Facebook daily follows read failed with HTTP %d, scoring with stored follows' % status)
    summary = {'posts_cataloged': len(posts), 'new_posts': added, 'history_rows_read': len(history),
               'snapshots_added': stored, 'live_reads': live, 'live_reads_x': live_x,
               'facebook_follow_days': follow_days}
    log('VIEW TRACKER collect ' + json.dumps(summary, sort_keys=True))
    return summary


# ---------------------------------------------------------------- scoring

def interpolate(curve, age):
    points = sorted(curve)
    if age >= points[-1][0]:
        return points[-1][1]
    for (a0, f0), (a1, f1) in zip(points, points[1:]):
        if a0 <= age <= a1:
            if a1 == a0:
                return f1
            return f0 + (f1 - f0) * (age - a0) / (a1 - a0)
    return points[0][1]


def learn_curves(posts, snaps, default):
    """Per platform: when 8 or more posts have a snapshot under 36 hours and another past
    120 hours, scale the default curve's early points by the observed median ratio."""
    by_key = {}
    for row in snaps:
        if row.get('age_h') is not None:
            by_key.setdefault(row['key'], []).append(row)
    ratios = {}
    for key, rows in by_key.items():
        early = [r for r in rows if 12 <= r['age_h'] <= 36]
        late = [r for r in rows if r['age_h'] >= 120]
        if early and late and max(late, key=lambda r: r['age_h'])['views'] > 0:
            platform = posts.get(key, {}).get('platform')
            e = min(early, key=lambda r: abs(r['age_h'] - 24))
            l = max(late, key=lambda r: r['age_h'])
            ratios.setdefault(platform, []).append(min(1.0, e['views'] / max(1, l['views'])))
    curves = {}
    for platform in PLATFORMS:
        sample = ratios.get(platform, [])
        if len(sample) >= 8:
            observed = statistics.median(sample)
            scale = observed / interpolate(default, 24) if interpolate(default, 24) else 1.0
            curve = [[a, min(1.0, f * scale) if a < 168 else 1.0] for a, f in default]
            curves[platform] = {'curve': curve, 'learned_from': len(sample)}
        else:
            curves[platform] = {'curve': default, 'learned_from': 0}
    return curves


def project(post, latest_row, curves, min_age):
    if not latest_row or latest_row.get('age_h') is None or latest_row['age_h'] < min_age:
        return None
    fraction = interpolate(curves[post['platform']]['curve'], latest_row['age_h'])
    if fraction <= 0:
        return None
    return latest_row['views'] / fraction


def summarize(values):
    values = sorted(values)
    return {'n': len(values), 'median_lift': round(statistics.median(values), 2),
            'mean_log2_lift': round(statistics.fmean(math.log2(max(v, 0.05)) for v in values), 2)}


def follow_credit(posts, snaps, daily, window, now):
    """{key: follows} for feed posts published in the window, and which platforms measured them.

    TikTok (new_followers) and Instagram (follows) report follows per post: the latest snapshot
    that carries the field counts. Facebook reports follows only per Page per day, so each day's
    new follows are shared among the Facebook feed posts published that day or the two days
    before, in proportion to their views. That sharing is an estimate, and the scorecard says so."""
    credit, measured = {}, {}
    best = {}
    for row in snaps:
        if 'follows' in row and row.get('age_h') is not None:
            old = best.get(row['key'])
            if old is None or row['age_h'] > old['age_h']:
                best[row['key']] = row
    latest = latest_by_key(snaps)
    in_window = {k: p for k, p in posts.items() if p.get('placement') == 'feed' and p.get('published')
                 and window <= parse_time(p['published']) <= now}
    for key, post in in_window.items():
        if post['platform'] != 'facebook' and key in best:
            credit[key] = float(best[key]['follows'])
            measured[post['platform']] = 'per post'
    fb_days = (daily or {}).get('facebook') or {}
    fb_posts = [(k, p) for k, p in in_window.items() if p['platform'] == 'facebook']
    if fb_days and fb_posts:
        measured['facebook'] = 'Page daily follows shared by views (estimate)'
        for key, _ in fb_posts:
            credit.setdefault(key, 0.0)
        for day, count in fb_days.items():
            if not count:
                continue
            end = datetime.fromisoformat(day).date()
            near = [(k, max(1, latest.get(k, {}).get('views') or 1)) for k, p in fb_posts
                    if 0 <= (end - parse_time(p['published']).date()).days <= 2]
            total = sum(v for _, v in near)
            for k, v in near:
                credit[k] += count * v / total
    return credit, measured


def follow_card(posts, snaps, daily, config, now):
    """Which beats, hooks, lengths, formats and lanes earn followers. A value's lift is its
    follows against what its posts' platforms would earn on average, (follows + 1) / (expected + 1),
    with each post capped at follow_cap_per_post so one breakout can't decide a beat alone."""
    window = now - timedelta(days=config['baseline_days'])
    credit, measured = follow_credit(posts, snaps, daily, window, now)
    cap = float(config.get('follow_cap_per_post', 5))
    by_platform = {}
    for key, value in credit.items():
        platform = posts[key]['platform']
        row = by_platform.setdefault(platform, {'follows': 0.0, 'posts_measured': 0, 'capped': 0.0,
                                                'source': measured.get(platform)})
        row['follows'] += value
        row['capped'] += min(value, cap)
        row['posts_measured'] += 1
    rate = {p: r['capped'] / r['posts_measured'] for p, r in by_platform.items() if r['posts_measured']}
    levers = {}
    for lever in FOLLOW_LEVERS:
        groups = {}
        for key, value in credit.items():
            post = posts[key]
            group = groups.setdefault(post.get(lever) or 'unknown', {'n': 0, 'follows': 0.0, 'expected': 0.0})
            group['n'] += 1
            group['follows'] += min(value, cap)
            group['expected'] += rate.get(post['platform'], 0.0)
        table = {v: {'n': g['n'], 'follows': round(g['follows'], 1), 'expected': round(g['expected'], 1),
                     'lift': round((g['follows'] + 1) / (g['expected'] + 1), 2)} for v, g in groups.items()}
        levers[lever] = dict(sorted(table.items(), key=lambda i: (-i[1]['lift'], -i[1]['n'])))
    top = sorted(((v, k) for k, v in credit.items() if v >= 0.5), reverse=True)[:5]
    total = sum(r['follows'] for r in by_platform.values())
    return {
        'window_days': config['baseline_days'],
        'total': round(total, 1),
        'by_platform': {p: {'follows': round(r['follows'], 1), 'posts_measured': r['posts_measured'],
                            'source': r['source']}
                        for p, r in sorted(by_platform.items(), key=lambda i: -i[1]['follows'])},
        'levers': levers,
        'top_posts': [{'title': posts[k]['title'][:90], 'platform': posts[k]['platform'],
                       'beat': posts[k].get('beat'), 'format': posts[k].get('format'),
                       'published': posts[k].get('published'), 'follows': round(v, 1)} for v, k in top],
    }


HOLD_TARGET = 30.0      # percent of Instagram viewers gone by second 3; the daily film's November range was 19 to 46
HOLD_BAD = 50.0


def hold_card(posts, latest, window):
    """The first 3 seconds (December 9th, 2026). Instagram's reels_skip_rate is the share of viewers
    who leave a Reel before second 3. Through November the daily film lost 19 to 46 percent there;
    from December 2nd the slide deck Reels and the still one-off posts lost 68 to 96 percent and none
    passed 180 views, and the view tables alone did not show why. This card puts that number in front
    of every lane each night: the median by lane, format and hook, and every Reel over 50 percent."""
    rows = []
    for key, post in posts.items():
        if post.get('platform') != 'instagram' or post.get('placement') != 'feed':
            continue
        published = parse_time(post.get('published'))
        if published is None or published < window:
            continue
        skip = (latest.get(key) or {}).get('reels_skip_rate')
        if not isinstance(skip, (int, float)):
            continue
        rows.append((post, float(skip), (latest.get(key) or {}).get('views')))
    if not rows:
        return {}
    by = {}
    for lever in ('lane', 'format', 'hook'):
        groups = {}
        for post, skip, _ in rows:
            groups.setdefault(post.get(lever) or 'unknown', []).append(skip)
        by[lever] = dict(sorted(((v, {'n': len(x), 'median_skip_3s': round(statistics.median(x), 1)})
                                 for v, x in groups.items()), key=lambda i: i[1]['median_skip_3s']))
    worst = sorted((r for r in rows if r[1] >= HOLD_BAD), key=lambda r: -r[1])
    return {
        'platform': 'instagram',
        'what': 'percent of viewers who left before second 3 (lower is better)',
        'target_under': HOLD_TARGET,
        'reels': len(rows),
        'median_skip_3s': round(statistics.median(r[1] for r in rows), 1),
        'by': by,
        'over_50': [{'title': p['title'][:90], 'lane': p.get('lane'), 'format': p.get('format'),
                     'published': p.get('published'), 'skip_3s': round(sk, 1), 'views': v, 'url': p.get('url')}
                    for p, sk, v in worst[:8]],
    }


def score(config, now=None, posts=None, snaps=None, daily=None):
    now = now or now_utc()
    posts = load_posts() if posts is None else posts
    snaps = load_snaps() if snaps is None else snaps
    daily = load_follows() if daily is None else daily
    curves = learn_curves(posts, snaps, config['age_curve_default'])
    latest = latest_by_key(snaps)
    window = now - timedelta(days=config['baseline_days'])
    scored = []
    for key, post in posts.items():
        if post.get('placement') != 'feed' or not post.get('published'):
            continue
        if parse_time(post['published']) < window:
            continue
        projected = project(post, latest.get(key), curves, config['min_age_hours_to_score'])
        if projected is None:
            continue
        scored.append((key, post, projected))
    platforms = {}
    for platform in PLATFORMS:
        rows = [(k, p, v) for k, p, v in scored if p['platform'] == platform]
        if not rows:
            continue
        baseline = statistics.median(v for _, _, v in rows)
        floor = max(baseline, 1.0)
        lifted = [(k, p, v, v / floor) for k, p, v in rows]
        levers = {}
        for lever in LEVERS:
            groups = {}
            for _, p, _, lift in lifted:
                groups.setdefault(p.get(lever) or 'unknown', []).append(lift)
            table = {value: summarize(values) for value, values in groups.items()}
            ranked = sorted(table.items(), key=lambda item: (-item[1]['median_lift'], -item[1]['n']))
            levers[lever] = {
                'values': dict(ranked),
                'winners': [v for v, s in ranked if s['n'] >= config['min_samples']
                            and s['median_lift'] >= config['winner_lift'] and len(groups) > 1],
                'losers': [v for v, s in ranked if s['n'] >= config['min_samples']
                           and s['median_lift'] <= config['loser_lift'] and len(groups) > 1],
            }
        top = sorted(lifted, key=lambda item: -item[2])[:5]
        platforms[platform] = {
            'posts_scored': len(rows),
            'baseline_7d_views': round(baseline, 1),
            'total_projected_7d_views': int(sum(v for _, _, v in rows)),
            'age_curve_learned_from': curves[platform]['learned_from'],
            'levers': levers,
            'top_posts': [{'title': p['title'][:90], 'format': p['format'], 'beat': p['beat'],
                           'hook': p['hook'], 'published': p['published'], 'url': p.get('url'),
                           'projected_7d_views': int(v), 'lift': round(l, 2)} for _, p, v, l in top],
        }
    # Cross-platform story levers: each post's lift counted once, weighted by its platform's share
    # of all projected views, so a beat that wins where the audience is counts for more.
    share_total = sum(p['total_projected_7d_views'] for p in platforms.values()) or 1
    weights = {k: v['total_projected_7d_views'] / share_total for k, v in platforms.items()}
    overall = {}
    for lever in ('beat', 'hook', 'length', 'format', 'lane'):
        groups = {}
        for platform, data in platforms.items():
            floor = max(data['baseline_7d_views'], 1.0)
            for key, post, projected in scored:
                if post['platform'] != platform:
                    continue
                groups.setdefault(post.get(lever) or 'unknown', []).append(
                    (math.log2(max(projected / floor, 0.05)), weights[platform]))
        table = {}
        for value, items in groups.items():
            total_w = sum(w for _, w in items) or 1e-9
            table[value] = {'n': len(items),
                            'weighted_lift': round(2 ** (sum(l * w for l, w in items) / total_w), 2)}
        overall[lever] = dict(sorted(table.items(), key=lambda item: -item[1]['weighted_lift']))
    card = {
        'name': 'Alaska AI view scorecard',
        'description': 'Which Alaska AI posts earn views on which platform, projected to 7 days and '
                       'divided by each platform median. A lift of 1.0 is a typical post.',
        'updated': iso(now),
        'canonical': SITE + '/views.json',
        'baseline_days': config['baseline_days'],
        'posts_cataloged': len(posts),
        'posts_scored': len(scored),
        'platform_share_of_views': {k: round(v, 3) for k, v in sorted(weights.items(), key=lambda i: -i[1])},
        'overall': overall,
        'platforms': platforms,
        'follows': follow_card(posts, snaps, daily, config, now),
        'first_3_seconds': hold_card(posts, latest, window),
        'today': explore_call(now, config),
        'how_to_use': 'Follows outrank views (owner, December 8th, 2026: growth is followers). Lean '
                      'the story, hook, length and format toward what earns follows in the follows '
                      'table, and use the view tables to break ties and to read format and timing. '
                      'Never trade a fact, a source, a house rule or a platform norm for a winner. On '
                      'an explore day try one lever the scorecard has not proven, and say which.',
    }
    return card


def explore_call(now, config):
    """Deterministic explore days so the loop keeps testing without overfitting. With the
    default share of 0.25, every fourth Alaska day is an explore day."""
    local_day = post_windows.to_local(now).date()
    period = max(2, round(1 / max(config['explore_share'], 0.01)))
    explore = local_day.toordinal() % period == 0
    return {'alaska_date': local_day.isoformat(), 'mode': 'explore' if explore else 'exploit'}


def write_score(card):
    STORE.mkdir(parents=True, exist_ok=True)
    SCORECARD.write_text(json.dumps(card, indent=1, ensure_ascii=False) + '\n')
    public = {k: card[k] for k in ('name', 'description', 'updated', 'canonical', 'baseline_days',
                                   'posts_scored', 'platform_share_of_views', 'overall', 'today',
                                   'how_to_use') if k in card}
    if card.get('first_3_seconds'):
        public['first_3_seconds'] = {k: card['first_3_seconds'][k]
                                     for k in ('platform', 'what', 'target_under', 'reels', 'median_skip_3s', 'by')}
    if card.get('follows'):
        public['follows'] = {k: card['follows'][k] for k in ('window_days', 'total', 'by_platform', 'levers')}
    public['platforms'] = {
        p: {'posts_scored': d['posts_scored'], 'baseline_7d_views': d['baseline_7d_views'],
            'winners': {lever: d['levers'][lever]['winners'] for lever in LEVERS},
            'losers': {lever: d['levers'][lever]['losers'] for lever in LEVERS},
            'top_posts': [{k: t[k] for k in ('title', 'format', 'beat', 'hook', 'projected_7d_views', 'lift')}
                          for t in d['top_posts'][:3]]}
        for p, d in card['platforms'].items()}
    PUBLIC.parent.mkdir(parents=True, exist_ok=True)
    PUBLIC.write_text(json.dumps(public, indent=1, ensure_ascii=False) + '\n')


# ---------------------------------------------------------------- brief

def brief(card):
    lines = ['VIEW SCORECARD, %s (Alaska date %s, %s day)' % (
        card['updated'][:10], card['today']['alaska_date'], card['today']['mode'].upper())]
    shares = card.get('platform_share_of_views', {})
    lines.append('  %d posts scored over %d days. Share of projected views: %s' % (
        card['posts_scored'], card['baseline_days'],
        ', '.join('%s %d%%' % (p, round(s * 100)) for p, s in shares.items() if s >= 0.01) or 'none yet'))
    follows = card.get('follows') or {}
    if follows.get('by_platform'):
        lines.append('  FOLLOWS COME FIRST. %s new follows over %d days: %s.' % (
            follows['total'], follows['window_days'],
            ', '.join('%s %s (%s)' % (p, r['follows'], r['source'])
                      for p, r in follows['by_platform'].items())))
        for lever in ('beat', 'format', 'hook'):
            ranked = [(v, r) for v, r in follows['levers'].get(lever, {}).items() if r['n'] >= 3]
            if len(ranked) >= 2:
                lines.append('  follows by %s: best %s' % (lever, ', '.join(
                    '%s %.2fx (%s follows, n=%d)' % (v, r['lift'], r['follows'], r['n']) for v, r in ranked[:3]))
                    + '; worst %s' % ', '.join('%s %.2fx (n=%d)' % (v, r['lift'], r['n']) for v, r in ranked[-2:]))
        for post in follows.get('top_posts', [])[:3]:
            lines.append('  earned follows: "%s" (%s, %s, %s follows)' % (
                post['title'][:60], post['platform'], post['beat'], post['follows']))
    hold = card.get('first_3_seconds') or {}
    if hold:
        lines.append('  FIRST 3 SECONDS (Instagram, share of viewers gone by second 3, want under %d%%): '
                     'median %s%% over %d Reels; by lane %s; by format %s.' % (
                         hold['target_under'], hold['median_skip_3s'], hold['reels'],
                         ', '.join('%s %s%% (n=%d)' % (v, r['median_skip_3s'], r['n'])
                                   for v, r in hold['by']['lane'].items()),
                         ', '.join('%s %s%% (n=%d)' % (v, r['median_skip_3s'], r['n'])
                                   for v, r in hold['by']['format'].items())))
        for post in hold['over_50'][:3]:
            lines.append('  lost %s%% by second 3: "%s" (%s, %s views). Open the next one moving from '
                         'frame 0, never on a held slide, title or still.' % (
                             post['skip_3s'], post['title'][:60], post['format'], post['views']))
    for lever in ('beat', 'hook', 'length', 'format'):
        table = card['overall'].get(lever, {})
        ranked = [(v, s) for v, s in table.items() if s['n'] >= 3]
        if len(ranked) >= 2:
            best, worst = ranked[0], ranked[-1]
            lines.append('  %s, all platforms: best %s (%.2fx, n=%d), worst %s (%.2fx, n=%d)' % (
                lever, best[0], best[1]['weighted_lift'], best[1]['n'],
                worst[0], worst[1]['weighted_lift'], worst[1]['n']))
    for platform, data in sorted(card['platforms'].items(), key=lambda i: -shares.get(i[0], 0)):
        wins = ['%s=%s' % (lever, ','.join(data['levers'][lever]['winners']))
                for lever in LEVERS if data['levers'][lever]['winners']]
        loses = ['%s=%s' % (lever, ','.join(data['levers'][lever]['losers']))
                 for lever in LEVERS if data['levers'][lever]['losers']]
        top = data['top_posts'][0] if data['top_posts'] else None
        lines.append('  %s: median post %s views at 7 days (n=%d). Wins %s. Loses %s.%s' % (
            platform, int(data['baseline_7d_views']), data['posts_scored'],
            '; '.join(wins) or 'nothing proven yet', '; '.join(loses) or 'nothing proven yet',
            (' Top: "%s" (%s, %d views, %.1fx)' % (top['title'][:60], top['format'],
                                                    top['projected_7d_views'], top['lift'])) if top else ''))
    if card['today']['mode'] == 'explore':
        lines.append('  TODAY IS AN EXPLORE DAY: keep every rule, but try one lever value the '
                     'scorecard has not proven (a hook style, length or beat with n under 3) and '
                     'record it in runs/<date>/view_choices.json.')
    else:
        lines.append('  TODAY IS AN EXPLOIT DAY: among stories that pass every editorial gate, '
                     'prefer the beat, format and hook that earn follows; views break ties.')
    return '\n'.join(lines)


# ---------------------------------------------------------------- import (development seeding)

def import_files(config, history_files, analytics_files):
    posts = load_posts()
    rows, scheduled = [], {}
    for path in history_files:
        body = unwrap(json.loads(Path(path).read_text()))
        rows.extend(body.get('history', []))
        for item in body.get('in_progress', []):
            if item.get('profile_username') == config['profile'] and item.get('run_date'):
                scheduled[item.get('request_id')] = item['run_date']
    added = catalog(rows, config, posts, scheduled)
    save_posts(posts)
    stored = 0
    for path in analytics_files:
        text = Path(path).read_text()
        payloads = ([json.loads(line) for line in text.splitlines() if line.strip()]
                    if str(path).endswith('.jsonl') else [json.loads(text)])
        for payload in payloads:
            body = unwrap(payload)
            if isinstance(body, dict) and 'posts' in body:
                stored += append_snaps(snaps_from_cached(payload, posts))
            else:
                stored += append_snaps(snaps_from_live(payload, posts))
    print(json.dumps({'posts_cataloged': len(posts), 'new_posts': added, 'snapshots_added': stored}))


# ---------------------------------------------------------------- self-test

def self_test():
    config = load_config()
    assert hook_of('Alaska added about half the world\'s new lake area.') == 'named_actor'
    assert hook_of('2 to 16 polar bear dens, and FWS estimates 8.') == 'number'
    assert hook_of('Should a council ask about the AI on the record?') == 'question'
    assert hook_of('From our October 31 report: four undersea cables.') == 'callback'
    assert hook_of('The proposed terms for infrared polar bear den flights.') == 'statement'
    assert hook_of("Who watches Alaska's fishing boats in 2027") == 'question'
    assert beat_of('Polar bear dens and FWS flights', config['beats']) == 'wildlife_fisheries'
    assert beat_of('A 3 GW gas-powered data center on the North Slope', config['beats']) == 'energy_data_centers'
    assert placement_of({'platform': 'instagram', 'post_url': 'https://www.instagram.com/stories/x/'}) == 'story'
    assert placement_of({'platform': 'facebook', 'post_url': None, 'post_title': 'The Map Swelled (2 of 3)'}) == 'story'
    assert placement_of({'platform': 'facebook', 'post_url': None, 'post_caption':
                         'An avalanche model built to wait for the forecaster. Follow for a new Alaska AI story every day.'}) == 'story'
    assert placement_of({'platform': 'facebook', 'post_url': 'https://www.facebook.com/reel/1'}) == 'feed'
    curve = config['age_curve_default']
    assert abs(interpolate(curve, 24) - 0.6) < 1e-9 and interpolate(curve, 400) == 1.0
    assert abs(interpolate(curve, 48) - 0.725) < 1e-9
    # end to end on synthetic data: number hooks on instagram earn three times the rest
    now = datetime(2026, 12, 3, 12, tzinfo=timezone.utc)
    posts, snaps = {}, []
    for i in range(8):
        key = 'r%016d:instagram' % i
        published = now - timedelta(days=3 + i)
        posts[key] = {'platform': 'instagram', 'placement': 'feed', 'published': iso(published),
                      'title': 'post %d' % i, 'format': 'deck_reel', 'lane': 'deck',
                      'beat': 'energy_data_centers' if i % 2 else 'wildlife_fisheries',
                      'hook': 'number' if i < 4 else 'statement', 'length': 'medium',
                      'daypart': 'evening', 'weekday': 'weekday', 'url': None}
        snaps.append({'key': key, 'at': iso(now), 'age_h': (now - published).total_seconds() / 3600,
                      'views': 300 if i < 4 else 100, 'engagement': 1, 'source': 'live'})
    card = score(config, now=now, posts=posts, snaps=snaps)
    ig = card['platforms']['instagram']
    assert ig['levers']['hook']['winners'] == ['number'], ig['levers']['hook']
    assert ig['levers']['hook']['losers'] == ['statement'], ig['levers']['hook']
    assert card['overall']['hook']['number']['weighted_lift'] > card['overall']['hook']['statement']['weighted_lift']
    assert 'instagram' in brief(card)
    assert card['first_3_seconds'] == {}, card['first_3_seconds']
    # the first 3 seconds: slide deck Reels that lose 85 percent show up above the films that lose 30
    for i, key in enumerate(sorted(posts)):
        snaps.append({'key': key, 'at': iso(now), 'age_h': 200 + i, 'views': 100,
                      'reels_skip_rate': 85.0 if i < 4 else 30.0})
        if i >= 4:
            posts[key] = dict(posts[key], format='film', lane='film')
    hcard = score(config, now=now, posts=posts, snaps=snaps)['first_3_seconds']
    assert hcard['by']['format']['deck_reel']['median_skip_3s'] == 85.0, hcard
    assert hcard['by']['format']['film']['median_skip_3s'] == 30.0, hcard
    assert len(hcard['over_50']) == 4 and hcard['over_50'][0]['format'] == 'deck_reel', hcard
    assert 'FIRST 3 SECONDS' in brief(dict(card, first_3_seconds=hcard))
    # due reads: a 30 hour old post with only a 2 hour snapshot is due at the 24 hour checkpoint
    key = 'a%016d:facebook' % 1
    posts2 = {key: {'platform': 'facebook', 'placement': 'feed', 'published': iso(now - timedelta(hours=30))}}
    assert due_reads(posts2, [{'key': key, 'at': iso(now), 'age_h': 2, 'views': 1}], config, now) == [key]
    assert due_reads(posts2, [{'key': key, 'at': iso(now), 'age_h': 25, 'views': 1}], config, now) == []
    # collect against a fake transport: no network, X reads capped
    calls = []

    def fake(path):
        calls.append(path)
        if path.startswith('/uploadposts/history'):
            return 200, {'history': [], 'in_progress': []}
        return 200, {'posts': [], 'has_more': False}
    global load_posts, load_snaps, save_posts, append_snaps
    saved = (load_posts, load_snaps, save_posts, append_snaps)
    load_posts, load_snaps = (lambda path=None: {}), (lambda path=None: [])
    save_posts, append_snaps = (lambda posts, path=None: None), (lambda rows, path=None: 0)
    try:
        summary = collect(config, send=fake, now=now, log=lambda *_: None)
    finally:
        load_posts, load_snaps, save_posts, append_snaps = saved
    assert summary['live_reads'] == 0 and calls[0].startswith('/uploadposts/history')
    # follows: TikTok per post, Facebook shared from the Page's daily count by views
    posts3 = {
        'a%015dtt:tiktok' % 1: {'platform': 'tiktok', 'placement': 'feed', 'published': iso(now - timedelta(days=5)),
                                'title': 'rail', 'beat': 'business_economy', 'format': 'deck_photos', 'lane': 'deck',
                                'hook': 'number', 'length': 'medium'},
        'a%015dtt:tiktok' % 2: {'platform': 'tiktok', 'placement': 'feed', 'published': iso(now - timedelta(days=6)),
                                'title': 'glacier', 'beat': 'science_climate', 'format': 'film', 'lane': 'film',
                                'hook': 'number', 'length': 'medium'},
        'a%015dfb:facebook' % 3: {'platform': 'facebook', 'placement': 'feed', 'published': iso(now - timedelta(days=4)),
                                  'title': 'big film', 'beat': 'science_climate', 'format': 'film', 'lane': 'film',
                                  'hook': 'number', 'length': 'medium'},
        'a%015dfb:facebook' % 4: {'platform': 'facebook', 'placement': 'feed', 'published': iso(now - timedelta(days=4)),
                                  'title': 'small deck', 'beat': 'business_economy', 'format': 'deck_reel', 'lane': 'deck',
                                  'hook': 'number', 'length': 'medium'},
    }
    keys = sorted(posts3)
    snaps3 = [{'key': keys[0], 'at': iso(now), 'age_h': 120, 'views': 1600, 'follows': 11},
              {'key': keys[1], 'at': iso(now), 'age_h': 144, 'views': 700, 'follows': 0},
              {'key': keys[2], 'at': iso(now), 'age_h': 96, 'views': 900},
              {'key': keys[3], 'at': iso(now), 'age_h': 96, 'views': 100}]
    day = (now - timedelta(days=3)).date().isoformat()
    credit, measured = follow_credit(posts3, snaps3, {'facebook': {day: 10}}, now - timedelta(days=30), now)
    assert credit[keys[0]] == 11 and credit[keys[1]] == 0, credit
    assert abs(credit[keys[2]] - 9) < 1e-9 and abs(credit[keys[3]] - 1) < 1e-9, credit
    assert measured['facebook'].endswith('(estimate)') and measured['tiktok'] == 'per post'
    fcard = follow_card(posts3, snaps3, {'facebook': {day: 10}}, config, now)
    assert fcard['total'] == 21.0 and fcard['top_posts'][0]['follows'] == 11.0, fcard
    # the 11-follow post is capped at follow_cap_per_post, so one breakout can't decide a beat
    assert fcard['levers']['beat']['business_economy']['follows'] == 6.0, fcard['levers']['beat']
    assert 'FOLLOWS COME FIRST' in brief(dict(card, follows=fcard))
    assert follows_from_meta({'data': [{'name': 'page_daily_follows_unique', 'values': [
        {'value': 6, 'end_time': '2026-11-25T08:00:00+0000'}]}]}) == {'2026-11-24': 6}
    # a deck's Reel carries the deck's caption, so it scores as a deck and not as a film
    caption = 'H.R. 2347 cleared Congress December 1st with a final score of House 249 to 176 and more.'
    rows = [{'media_type': 'photo', 'success': True, 'post_caption': caption}]
    reel = {'platform': 'instagram', 'request_id': 'b' * 32, 'media_type': 'video', 'post_caption': caption,
            'post_url': 'https://www.instagram.com/reel/x/', 'upload_timestamp': '2026-12-04 04:00:00'}
    assert classify(reel, config, {}, {}, [], None, deck_captions(rows))['format'] == 'deck_reel'
    assert classify(reel, config, {}, {}, [], None, set())['format'] == 'film'
    print('view_tracker self-test: OK')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('collect')
    sub.add_parser('score')
    sub.add_parser('brief')
    sub.add_parser('self-test')
    imp = sub.add_parser('import')
    imp.add_argument('--history', nargs='*', default=[])
    imp.add_argument('--analytics', nargs='*', default=[])
    args = parser.parse_args()
    config = load_config()
    if args.command == 'self-test':
        return self_test()
    if args.command == 'collect':
        try:
            collect(config)
        except (RuntimeError, OSError, ValueError, ImportError) as error:
            print('BLOCKED: view tracker collect could not read Upload-Post (%s). Score from the '
                  'stored history instead.' % error)
        return 0
    if args.command == 'import':
        import_files(config, args.history, args.analytics)
        return 0
    if args.command == 'score':
        card = score(config)
        write_score(card)
        print(brief(card))
        return 0
    if args.command == 'brief':
        if not SCORECARD.exists():
            print('VIEW SCORECARD: none yet. Run collect and score first.')
            return 0
        print(brief(json.loads(SCORECARD.read_text())))
        return 0
    return 2


if __name__ == '__main__':
    sys.exit(main())
