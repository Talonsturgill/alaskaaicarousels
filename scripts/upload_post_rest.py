#!/usr/bin/env python3
"""Narrow Upload-Post REST transport for the released daily edition.

Authentication is injected by Claude cloud Network secrets for api.upload-post.com.
No credential argument, environment lookup, Authorization header, redirect or retry.
The director still owns release gates, account verification, the edition lease,
provider-history reconciliation and verification of each actual published post.
Social ownership uses a separate durable Git intent, never the production lease.
Official contract: https://docs.upload-post.com/api/upload-video (2026-11-10).
Document comments: https://docs.upload-post.com/api/upload-document/ (2026-11-15).
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from upload_post_state import GitState
import format_mix
import human_pace
import post_windows
import story_guard
import x_series
from urllib.parse import urlencode, urlsplit, urlunsplit, parse_qsl

BASE = 'https://api.upload-post.com/api'
# SEVEN DAY STORY RULE (owner, December 7th, 2026): every real Alaska post is checked against the last
# 7 days of Upload-Post history, the queue and the lane ledgers before its claim. A repeat raises and
# nothing is sent. Tests swap this hook; nothing else may.
STORY_GUARD = story_guard.publish_check
# HUMAN PACE (owner, December 8th, 2026): every real Alaska upload sits at least
# human_pace.MIN_SPACING_MINUTES from that profile's other posts on the same platform, moved
# later and never dropped. Tests swap this hook; None turns it off.
HUMAN_PACE = True
# SOUND CHECK AND MOTION CHECK (owner, December 8th, 2026: "all I want is for you to watch and listen
# to the video before it goes out and make sure it's good", and "Why did you take a still image and
# add a voice on it and music and call it a video?"). Every real Alaska video is listened to by
# scripts/sound_check.py and watched by scripts/motion_check.py before its claim; a failure raises
# and nothing is sent. A passing <video>.checks.json with the video's SHA-256 is reused. Tests swap
# this hook; None turns it off.
VIDEO_CHECKS = True
# THE DIRECTOR'S ROOM AND THE EDIT LOOP (owner, December 8th, 2026: "I need a bullshit slideshow to
# never be made. I just want it made correctly from the get go" and "If something fails, it just
# needs to get improved until it passes"). Every real Alaska video needs a passing final verdict for
# its exact bytes (SHA-256) from scripts/director_room.py, which holds the playbook in
# knowledge/VIDEO_PLAYBOOK.md. The owner's own ask (`operator`) skips timing and the repeat check,
# never this. Tests swap this hook; None turns it off.
ROOM_VERDICT = True
ROUTES = {
    'users': ('/uploadposts/users', set()),
    'facebook-pin': ('/uploadposts/users/facebook-page', {'profile_username'}),
    'linkedin-pin': ('/uploadposts/users/linkedin-page', {'profile_username'}),
    'facebook-pages': ('/uploadposts/facebook/pages', {'profile'}),
    'linkedin-pages': ('/uploadposts/linkedin/pages', {'profile'}),
    'tiktok-settings': ('/uploadposts/tiktok/settings', {'profile'}),
    'pinterest-boards': ('/uploadposts/pinterest/boards', {'profile'}),
    'history': ('/uploadposts/history', {'page', 'limit'}),
    'status': ('/uploadposts/status', {'request_id', 'job_id'}),
    'media': ('/uploadposts/media', {'user', 'platform', 'page_urn', 'limit', 'cursor'}),
    'linkedin-comments': ('/uploadposts/comments', {'user', 'post_id'}),
    # Every job still waiting to publish, any profile and any source (owner, December 6th, 2026:
    # the velocity lane counts X posts against the real cap from live numbers, scheduled included).
    'scheduled': ('/uploadposts/schedule', set()),
}
BRANDS = {
    'Talonsturgill/alaska-ai-weekly': ('alaska_ai', '117084989', 'video'),
    'Talonsturgill/alaskaaicarousels': ('alaska_ai', '117084989', 'carousel'),
    'Talonsturgill/TexasAIDispatch': ('default', '78748279', 'video'),
    'Talonsturgill/TexasAIDocket': ('default', '78748279', 'carousel'),
}
# Explicit supported subset. Unknown fields fail closed, never silently ignored.
OPTIONS = {
    'video': {
        'description', 'first_comment', 'media_type', 'facebook_media_type',
        'facebook_page_id', 'video_state', 'target_linkedin_page_id', 'visibility',
        'youtube_title', 'youtube_description', 'privacyStatus',
        'linkedin_description', 'facebook_description', 'post_mode', 'privacy_level',
        'is_ai_generated', 'is_aigc', 'containsSyntheticMedia',
        'selfDeclaredMadeForKids', 'brand_content_toggle', 'brand_organic_toggle',
        'disable_comment', 'disable_duet', 'disable_stitch',
        'made_with_ai',
        'threads_topic_tag', 'threads_is_made_with_ai', 'threads_alt_text',
        'bluesky_alt_text', 'bluesky_tags',
        'pinterest_board_id', 'pinterest_description', 'pinterest_alt_text', 'pinterest_link',
        'pinterest_cover_image_key_frame_time',
        'telegram_disable_notification', 'discord_alt_text',
    },
    'photos': {
        'description', 'first_comment', 'media_type', 'facebook_media_type',
        'facebook_page_id', 'target_linkedin_page_id', 'visibility',
        'linkedin_description', 'post_mode', 'privacy_level', 'tiktok_description',
        'auto_add_music', 'is_ai_generated', 'brand_content_toggle',
        'brand_organic_toggle', 'disable_comment',
        'x_thread_image_layout', 'made_with_ai',
        'threads_topic_tag', 'threads_is_made_with_ai',
        'bluesky_alt_text', 'bluesky_gallery', 'bluesky_tags',
        'pinterest_board_id', 'pinterest_description', 'pinterest_alt_text', 'pinterest_link',
        'telegram_disable_notification', 'discord_alt_text',
    },
    'document': {'description', 'target_linkedin_page_id', 'visibility',
                 'first_comment', 'linkedin_first_comment'},
    'text': {'made_with_ai',  # X series text posts (scripts/x_series.py)
             'telegram_disable_notification'},  # the Telegram text alert (slot "alert")
}
# Only outbound public copy, never comment text, upload media or receipts.
PUBLIC_COPY_FIELDS = ('description', 'facebook_description', 'linkedin_description',
                      'tiktok_description', 'youtube_description', 'youtube_title')
SUBSCRIBE_URL = 'https://alaskaaihq.com/subscribe/?c=%s'
SUBSCRIBE_CTA = ('Get a free email when the public can still weigh in on Alaska AI decisions '
                 + SUBSCRIBE_URL)

# Comment ALERT (owner, December 2nd, 2026). Two set days a week, the deck's Instagram feed
# post ends with one useful ask. An account-wide Upload-Post auto-DM rule on alaskaai_ answers
# every comment containing ALERT with the deadline alerts signup link. Never every post, so the
# ask stays useful and never reads as a gimmick. Days are Alaska local days of the post itself.
ALERT_DAYS = {1: 'Tuesday', 4: 'Friday'}
ALERT_ASK = ('Comment ALERT and we will DM you the free signup for Alaska AI deadline alerts, '
             'so you hear before a public comment window closes.')


def guard_fields(fields):
    """The copy the story guard reads: the fields without the helper's own ALERT_ASK.

    No.135, December 7th, 2026: the Tuesday Instagram caption carried ALERT_ASK, and so did the
    December 4th (Friday) Instagram post, so that fixed sentence alone made a new story read as a
    repeat of an unrelated one and the post was refused. Boilerplate the helper adds is not the
    story, so it never counts as a shared signal."""
    return {k: (v.replace(ALERT_ASK, '').strip() if isinstance(v, str) else v)
            for k, v in fields.items()}


# No follow line (owner, December 3rd, 2026). A closing line like "Follow for a new Alaska AI
# story every day." makes the publication read like an automation. Until December 6th this helper
# deleted such a line silently, which hid the writer that kept making it. Now the caption gate
# (caption_gate.follow_lines) refuses it at the dry run, so the copy is fixed where it is written.


# THE DECK FORMAT ON EACH PLATFORM (owner, December 6th, 2026: put the effort into video over slide
# decks on Facebook, Instagram and TikTok, and double down on what works on each platform).
# ledger/views read that day: decks as photo slides earned a median lift of 0.03 on Facebook and 0.04
# on Instagram (18 posts each, the weakest format on the account), the first deck Reels 0.30 and 0.41
# (1 each), films 1.22 and 1.54. On TikTok the photo carousel held its own (0.84 over 21 posts against
# 1.00 for 29 films, mean views 194 against 140) and no deck Reel had run there yet. So:
#   Facebook, Instagram   the voiced Reel, always (photos only as a logged fallback, below)
#   TikTok                photos and the voiced Reel on alternate Alaska days of the edition until
#                         the scorecard holds DECK_FORMAT_MIN_N of each, then whichever wins there
#   YouTube               the Reel (no photo carousel exists), LinkedIn the PDF
# Once a platform has DECK_FORMAT_MIN_N scored posts in both formats, the higher median lift wins,
# so a format that loses stops being posted without anyone editing this file. It holds for the
# nightly deck (an edition named <YYYY-MM-DD> in its own slot), never for the other lanes.
DECK_SCORECARD = Path(__file__).resolve().parents[1] / 'ledger' / 'views' / 'scorecard.json'
DECK_FORMATS = {'facebook': 'video', 'instagram': 'video', 'tiktok': 'video'}
DECK_FORMAT_MIN_N = 5
DECK_EDITION = re.compile(r'\d{4}-\d{2}-\d{2}')
# Photos may stand in for the Reel only for one of these, named in the manifest's "fallback".
# A Reel with no Gemini voice never posts (every video has a voice); the photos post instead.
DECK_FALLBACKS = {
    'no_voice': 'the Gemini voice failed, so the photo slides post in place of a silent Reel',
    'render_failed': 'the Reel did not render, so the photo slides post in its place',
}
# A velocity story whose film can't post still goes up that day as a photo post (THE FALLBACK
# LADDER, owner, December 9th, 2026: "you keep on finding like an exit from the loop that does not
# include getting the job done"). One strong image and full per-platform captions, never a silent
# video, so it takes "photos" and names why.
VELOCITY_FALLBACKS = {
    'no_voice': 'the Gemini voice failed, so the story posts as one strong photo the same day',
    'render_failed': 'the film did not render or build, so the story posts as one strong photo the same day',
    'gate_refused': 'the film was refused twice by its gates, so the story posts as one strong photo the same day',
}
# A real platform cap (X budget, YouTube daily limit, Instagram quota) moves one platform's copy of
# a velocity edition to a later paced time, scripts/velocity.py x-room or defer, never drops it.
# The manifest carries that time as "not_before"; it may only be later than the window and at most
# this far ahead.
NOT_BEFORE_HORIZON = timedelta(hours=72)
FALLBACK_LOG = []
# deck_reel.py writes <video>.reel.json beside every Reel it renders: the video's SHA-256 and the
# voice it carries. The helper reads it so an unvoiced Reel can never reach a platform.
REEL_FACTS_SUFFIX = '.reel.json'


def deck_format_stats(platform, scorecard=None):
    """{'video': {...}, 'photos': {...}} from the platform's format lever, {} when unreadable."""
    try:
        card = json.loads(Path(scorecard or DECK_SCORECARD).read_text())
        values = card['platforms'][platform]['levers']['format']['values']
    except (OSError, ValueError, KeyError, TypeError):
        return {}
    if not isinstance(values, dict):
        return {}
    return {kind: values[name] for kind, name in (('video', 'deck_reel'), ('photos', 'deck_photos'))
            if isinstance(values.get(name), dict)}


def deck_format(platform, edition_id, scorecard=None):
    """(media_type, why) the nightly deck must post on this feed platform. Video first on every
    Alaska platform (owner, December 8th, 2026, "I want, like, video first... index toward that for
    everything that we do"), so the scorecard no longer hands a platform back to photos. Photos
    stand in only for a named fallback, and scripts/format_mix.py refuses a still past one in five."""
    stats = deck_format_stats(platform, scorecard)
    n_video = int((stats.get('video') or {}).get('n') or 0)
    n_photos = int((stats.get('photos') or {}).get('n') or 0)
    return 'video', ('%s video first, the voiced Reel (deck Reel %d scored posts, photos %d)'
                     % (platform, n_video, n_photos))


def deck_formats(edition_id, scorecard=None):
    """Every feed platform's deck format for one nightly edition, for the routine to read first."""
    result = {platform: dict(zip(('media_type', 'why'), deck_format(platform, edition_id, scorecard)))
              for platform in DECK_FORMATS}
    result['youtube'] = {'media_type': 'video', 'why': 'YouTube takes no photo carousel'}
    result['linkedin'] = {'media_type': 'video', 'why': 'video first, the square voiced Reel; the PDF '
                          'only as the occasional still that scripts/format_mix.py allows'}
    for platform in ('x', 'threads', 'bluesky', 'telegram'):
        result[platform] = {'media_type': 'video', 'why': 'video first, the voiced Reel'}
    result['pinterest'] = {'media_type': 'photos', 'why': 'a designed pin, silent; exempt from the mix'}
    return result


def reel_voice_problem(item):
    """Why this Reel may not post (no facts file, another video, no voice), or None."""
    facts_path = Path(item['path'] + REEL_FACTS_SUFFIX)
    try:
        facts = json.loads(facts_path.read_text())
    except (OSError, ValueError):
        return ('no %s beside the Reel; render it with scripts/deck_reel.py, which records the voice'
                % facts_path.name)
    if not isinstance(facts, dict) or facts.get('sha256') != item['sha256']:
        return ('%s belongs to another render of this Reel; render it again (a square cut beside the '
                'voiced film: python3 scripts/deck_reel.py --square-of <tall.mp4> --square-out %s '
                '[--square-window Y:H])' % (facts_path.name, Path(item['path']).name))
    voice = facts.get('voice')
    if not isinstance(voice, str) or not voice.strip() or voice.startswith('none'):
        return 'the Reel has no Gemini voice (%s)' % (voice or 'none recorded')
    return None


# SOURCES GO IN THE FIRST COMMENT (owner, December 6th, 2026). On a LinkedIn post that ended
# with a sources line: "I previously told you to put the sources in as the first comment on the
# post. You're like adding this weird line that's definitely gonna draw down our engagement."
# So a sources line never reaches a LinkedIn or Facebook post body. Whatever a prompt, a one-off
# or a stale run supplies, the last step before the network moves it into the first comment.
SOURCE_LINE = re.compile(
    r'^\s*(?:sources?\s+(?:are|is|include|includes)\b|sources?\s*[.,]|source\s+(?=(?-i:[A-Z0-9]))'
    r'|(?:sources|source)\s*$)', re.IGNORECASE)
SOURCE_SENTENCE = re.compile(r'(?:(?<=[.!?])\s+)(Sources?\s+(?:are|is|include|includes)\b[^\n]*)$')
SOURCE_COMMENT_PLATFORMS = {'linkedin', 'facebook'}


def split_sources(value):
    """(copy without any sources line, [the sources lines]). Story sentences stay where they are."""
    if not isinstance(value, str):
        return value, []
    kept, found = [], []
    for line in value.split('\n'):
        if SOURCE_LINE.match(line) and len(line.strip()) <= 300:
            found.append(line.strip())
            continue
        tail = SOURCE_SENTENCE.search(line)
        if tail:
            found.append(tail.group(1).strip())
            line = line[:tail.start()].rstrip()
        kept.append(line)
    if not found:
        return value, []
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(l.rstrip() for l in kept)).strip(), found


def sources_to_comment(platform, title, options):
    """Move sources lines out of every copy field into the head of the platform's first comment."""
    found = []
    title, moved = split_sources(title)
    found += moved
    for key in list(options):
        if key in PUBLIC_COPY_FIELDS or key.endswith(('_description', '_title', '_caption')):
            options[key], moved = split_sources(options[key])
            found += [line for line in moved if line not in found]
    if found:
        head = '\n'.join(dict.fromkeys(found))
        key = 'linkedin_first_comment' if platform == 'linkedin' and 'linkedin_first_comment' in options else 'first_comment'
        comment = options.get(key)
        options[key] = head if not (isinstance(comment, str) and comment.strip()) else head + '\n\n' + comment
    return title, options


def alert_ask(title, platform, placement, slot, segment_index, user, scheduled_date, now):
    """Return the Instagram caption with the ALERT ask added on an ALERT day, else unchanged."""
    if (user != 'alaska_ai' or platform != 'instagram' or placement != 'feed'
            or slot != 'carousel' or segment_index != 0):
        return title
    if re.search(r'\bALERT\b', title):
        return title
    moment = (datetime.fromisoformat(scheduled_date.replace('Z', '+00:00'))
              if scheduled_date else now)
    if post_windows.to_local(moment).weekday() not in ALERT_DAYS:
        return title
    return title.rstrip() + '\n\n' + ALERT_ASK


PUBLIC_URL = re.compile(
    r'(?:\b[a-z][a-z0-9+.-]*://|\bwww\.|'
    r'(?<![\w@-])(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+'
    r'(?:[a-z]{2,63}|xn--[a-z0-9-]+)(?![\w-]))', re.I)
ENDPOINTS = {'video': ('/upload', 'video'), 'photos': ('/upload_photos', 'photos[]'),
             'document': ('/upload_document', 'document'), 'text': ('/upload_text', None)}


def CLOCK():
    """Current UTC time. Tests replace it; nothing else should."""
    return datetime.now(timezone.utc)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


# X (Twitter), owner's request 2026-11-30. One post per call like every other platform.
# Free (non-Premium) X: 280 weighted characters, up to 4 images per post, video up to 140 s.
# Upload-Post strips URLs from X copy and first comments unless a paid add-on is on, so the
# X copy carries no link and no first comment is sent (a link-only comment would post empty).
X_MAX_WEIGHT = 280
X_MAX_VIDEO_SECONDS = 140
X_MAX_VIDEO_BYTES = 512 * 1024 * 1024
X_MAX_IMAGE_BYTES = 5 * 1024 * 1024
X_OPTIONS = {'x_thread_image_layout', 'made_with_ai'}
# The owner's standing rules for anything published under their name.
X_BANNED_CHARACTERS = {'—': 'em dash', '–': 'en dash', ';': 'semicolon', ':': 'colon'}
X_NOT_THIS_THAT = re.compile(
    r"\b(?:it|this|that)(?:['’]s| is)\s+not\b[^.!?\n]*?[,;]\s*(?:it|this|that)(?:['’]s| is)\b", re.I)
X_ANY_URL = re.compile(
    r'(?:[a-z][a-z0-9+.-]*://|\bwww\.|(?<![\w@-])(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+'
    r'(?:[a-z]{2,63}|xn--[a-z0-9-]+)(?![\w-]))', re.I)


def x_weight(text):
    """X's weighted length: Latin and common punctuation count 1, everything else 2."""
    import unicodedata
    total = 0
    for char in unicodedata.normalize('NFC', text):
        code = ord(char)
        light = (code <= 4351 or 8192 <= code <= 8205 or 8208 <= code <= 8223
                 or 8242 <= code <= 8247)
        total += 1 if light else 2
    return total


def owner_copy_problems(text, label):
    """The owner's standing rules for anything published under their name."""
    problems = []
    if X_ANY_URL.search(text):
        problems.append(label + ' must carry no link or domain')
    for char, name in X_BANNED_CHARACTERS.items():
        if char in text:
            problems.append(label + ' contains a ' + name)
    if re.search(r'\bpattern', text, re.I):
        problems.append(label + ' uses the word pattern')
    if X_NOT_THIS_THAT.search(text):
        problems.append(label + ' uses the "it is not X, it is Y" construction')
    # Voice mode (owner, December 6th, 2026): never say or hint how big the newsroom is or how
    # the work gets done, never play the brand down, never slang. Holds on every post.
    import voice_mode
    problems += voice_mode.problems(text, label)
    return problems


def x_copy_problems(text):
    problems = []
    if not isinstance(text, str) or not text.strip():
        return ['X post needs text']
    if x_weight(text) > X_MAX_WEIGHT:
        problems.append('X post is over 280 weighted characters')
    problems += owner_copy_problems(text, 'X post')
    if len(re.findall(r'(?<!\w)#\w+', text)) > 1:
        problems.append('X post carries more than one hashtag')
    return problems


def x_video_seconds(path):
    try:
        result = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                 '-of', 'default=noprint_wrappers=1:nokey=1', str(path)],
                                capture_output=True, text=True, timeout=60, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise ValueError('X video duration could not be probed') from None
    try:
        return float(result.stdout.strip())
    except ValueError:
        raise ValueError('X video duration could not be probed') from None


def x_contract(platform, placement, kind, media, title, options):
    """Validate an X post in place; refuse X-only options anywhere else."""
    if platform != 'x':
        require(not (options.keys() & X_OPTIONS), 'X options on another platform')
        return
    require(placement == 'feed', 'X has no Story placement')
    require(kind in {'photos', 'video', 'text'}, 'X takes photos, one video or text, not a document')
    problems = x_copy_problems(title)
    require(not problems, '; '.join(problems))
    # No reply is sent: a link-only reply is emptied by the provider, and a plain reply adds nothing.
    options.pop('first_comment', None)
    if kind == 'text':
        require(not media, 'an X text post carries no media')
        require('x_thread_image_layout' not in options, 'x_thread_image_layout is for photos')
    elif kind == 'photos':
        for item in media:
            require(Path(item['path']).suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'},
                    'X images must be JPEG, PNG or WebP')
            require(Path(item['path']).stat().st_size <= X_MAX_IMAGE_BYTES, 'X image over 5 MB')
        layout = options.get('x_thread_image_layout')
        if len(media) > 4:
            require(isinstance(layout, str), 'more than 4 X images needs x_thread_image_layout')
        if layout is not None:
            require(isinstance(layout, str) and re.fullmatch(r'[0-4](?:,[0-4])*', layout),
                    'x_thread_image_layout must be comma-separated counts of 0 to 4')
            counts = [int(n) for n in layout.split(',')]
            require(sum(counts) == len(media), 'x_thread_image_layout must add up to the image count')
            require(counts[0] >= 1, 'the first X post must carry an image')
    else:
        require('x_thread_image_layout' not in options, 'x_thread_image_layout is for photos')
        path = Path(media[0]['path'])
        require(path.stat().st_size <= X_MAX_VIDEO_BYTES, 'X video over 512 MB')
        require(x_video_seconds(path) <= X_MAX_VIDEO_SECONDS,
                'X video over 140 s, the free-account limit')


# Threads, Bluesky, Pinterest, Telegram and Discord (owner, December 1st, 2026). Each is one more
# feed destination, posted after every other platform and only when `connected` shows that
# platform bound to this profile and not needing reauthorization. Limits come from the
# Upload-Post docs read December 1st, 2026 (upload-photo, upload-video, photo-requirements,
# video-requirements, upload-text) and are rounded down where a doc is vague. The post text is
# the manifest `title`; a platform `*_title` override is refused, so the checked text is the
# text that posts.
MB = 1000 * 1000
NEW_PLATFORMS = ('threads', 'bluesky', 'pinterest', 'telegram', 'discord')
NEW_PLATFORM_NAMES = {'threads': 'Threads', 'bluesky': 'Bluesky', 'pinterest': 'Pinterest',
                      'telegram': 'Telegram', 'discord': 'Discord'}
BRAND_SITE = 'https://alaskaaihq.com/'
NEW_PLATFORM_LIMITS = {
    # text: post text limit in `measure` units (code points never undercount graphemes, and
    # Telegram counts UTF-16 units). images: per post. alt: per alt text, None for no alt text.
    'threads': {'text': 500, 'measure': 'chars', 'images': 20, 'image_bytes': 8 * MB,
                'image_types': {'.jpg', '.jpeg', '.png'}, 'video_seconds': (0, 300),
                'video_bytes': 1000 * MB, 'video_types': {'.mp4', '.mov'}, 'alt': 1000},
    'bluesky': {'text': 300, 'measure': 'chars', 'images': 10, 'image_bytes': 10 * MB,
                'image_types': {'.jpg', '.jpeg', '.png', '.webp'}, 'video_seconds': (1, 600),
                'video_bytes': 300 * MB, 'video_types': {'.mp4', '.mpeg', '.webm', '.mov'}, 'alt': 1000},
    'pinterest': {'text': 100, 'measure': 'chars', 'images': 5, 'image_bytes': 20 * MB,
                  'image_types': {'.jpg', '.jpeg', '.png', '.webp'}, 'video_seconds': (4, 900),
                  'video_bytes': 2000 * MB, 'video_types': {'.mp4', '.mov', '.m4v'}, 'alt': 500},
    'telegram': {'text': 1024, 'measure': 'utf16', 'images': 10, 'image_bytes': 10 * MB,
                 'image_types': {'.jpg', '.jpeg', '.png', '.webp'}, 'video_seconds': (0, None),
                 'video_bytes': 50 * MB, 'video_types': {'.mp4', '.mov'}, 'alt': None},
    # Discord's own cap is the server's upload limit, 10 MB on a server without boosts, and it
    # counts the whole message, so the image cap is also the total for all attachments.
    'discord': {'text': 2000, 'measure': 'chars', 'images': 10, 'image_bytes': 10 * MB,
                'image_types': {'.jpg', '.jpeg', '.png', '.webp'}, 'video_seconds': (0, None),
                'video_bytes': 10 * MB, 'video_types': {'.mp4', '.mov', '.webm'}, 'alt': 1024},
}
PINTEREST_DESCRIPTION_MAX = 500
PINTEREST_FILM = 'dispatch_master_pinterest.mp4'
PINTEREST_IMAGE_BOX = ((600, 900), (2000, 3000))
NEW_PLATFORM_OPTIONS = {
    'threads': {'photos': {'threads_topic_tag', 'threads_is_made_with_ai'},
                'video': {'threads_topic_tag', 'threads_is_made_with_ai', 'threads_alt_text'}},
    'bluesky': {'photos': {'bluesky_alt_text', 'bluesky_gallery', 'bluesky_tags'},
                'video': {'bluesky_alt_text', 'bluesky_tags'}},
    'pinterest': {'photos': {'pinterest_board_id', 'pinterest_description', 'pinterest_alt_text',
                             'pinterest_link'},
                  'video': {'pinterest_board_id', 'pinterest_description', 'pinterest_alt_text',
                            'pinterest_link', 'pinterest_cover_image_key_frame_time'}},
    'telegram': {'photos': {'telegram_disable_notification'},
                 'video': {'telegram_disable_notification'},
                 'text': {'telegram_disable_notification'}},
    'discord': {'photos': {'discord_alt_text'}, 'video': {'discord_alt_text'}},
}
NEW_OPTIONS = set().union(*(names for kinds in NEW_PLATFORM_OPTIONS.values() for names in kinds.values()))
ALT_SEPARATORS = {'bluesky': '||', 'discord': '|'}  # one alt text per image, in order
NEW_BANNED_WORDS = re.compile(r'\b(?:gaps?|matters|patterns?)\b', re.I)
MONTHS = r'(?:January|February|March|April|May|June|July|August|September|October|November|December)'
BARE_DATE = re.compile(r'\b' + MONTHS + r'\.?\s+\d{1,2}(?!\d|st\b|nd\b|rd\b|th\b)')
DAY_FIRST_DATE = re.compile(r'\b\d{1,2}(?:st|nd|rd|th)?\s+(?:of\s+)?' + MONTHS + r'\b')


def copy_length(text, measure):
    import unicodedata
    if measure == 'utf16':
        return len(text.encode('utf-16-le')) // 2
    return len(unicodedata.normalize('NFC', text))


def new_copy_problems(text, label, edition_id, limit=None, measure='chars', hashtags=1):
    """The owner's rules for anything published under their name, plus the brand's own."""
    if not isinstance(text, str) or not text.strip():
        return [label + ' needs text']
    problems = []
    if limit is not None and copy_length(text, measure) > limit:
        problems.append('%s is over %d characters' % (label, limit))
    problems += owner_copy_problems(text, label)
    if NEW_BANNED_WORDS.search(text):
        problems.append(label + ' uses a banned word (gap, matters, pattern)')
    if re.search(r'\bcannot\b', text, re.I):
        problems.append(label + " writes cannot, write can't")
    if re.search(r'@\[|\]\(urn:', text):
        problems.append('organization tags belong only in LinkedIn text, not ' + label)
    if BARE_DATE.search(text) or DAY_FIRST_DATE.search(text):
        problems.append(label + ' writes a date without the ordinal, month first ("August 10th")')
    year = edition_id[:4] if isinstance(edition_id, str) and re.match(r'\d{4}-', edition_id) else None
    if year and re.search(r'\b' + MONTHS + r'\s+\d{1,2}(?:st|nd|rd|th),?\s+' + year + r'\b', text):
        problems.append(label + ' writes the current year after a date')
    if hashtags is not None and len(re.findall(r'(?<!\w)#\w+', text)) > hashtags:
        problems.append('%s carries more than %d hashtag' % (label, hashtags))
    return problems


def probe_values(path, entries, label):
    """ffprobe, failing closed: a missing, hung or unreadable probe refuses the post."""
    try:
        result = subprocess.run(['ffprobe', '-v', 'error', *entries,
                                 '-of', 'default=noprint_wrappers=1:nokey=1', str(path)],
                                capture_output=True, text=True, timeout=60, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise ValueError(label + ' could not be probed') from None
    if result.returncode:
        raise ValueError(label + ' could not be probed')
    return result.stdout.split()


def media_seconds(path, name):
    values = probe_values(path, ['-show_entries', 'format=duration'], name + ' video duration')
    try:
        seconds = float(values[0])
    except (IndexError, ValueError):
        raise ValueError(name + ' video duration could not be probed') from None
    require(seconds == seconds and 0 < seconds < float('inf'), name + ' video duration could not be probed')
    return seconds


def image_size(path, name):
    values = probe_values(path, ['-select_streams', 'v:0', '-show_entries', 'stream=width,height'],
                          name + ' image size')
    try:
        width, height = int(values[0]), int(values[1])
    except (IndexError, ValueError):
        raise ValueError(name + ' image size could not be probed') from None
    return width, height


# Threads, tuned for Threads (owner, December 1st, 2026). Sources read December 1st, 2026:
# Meta's Threads API docs (one topic tag per post, sent as its own field; an in-text hashtag is
# the "not preferred" way and only the first one counts), Meta's March 2025 note that posts with
# a topic "generally receive more views", and Buffer's 2025 Threads data (link posts have the
# lowest median engagement). So every post carries the brand topic tag through the API, no
# hashtag in the text and no link in the post, and the signup link goes in a reply under it.
# Each brand keeps its own topic and its own signup link: Alaska AI's reply is the alerts signup,
# and Texas sends a reply only when its routine writes one, pointing at its own site.
THREADS_TOPIC_TAGS = {'alaska_ai': 'Alaska', 'default': 'Texas'}
THREADS_REPLIES = {'alaska_ai': SUBSCRIBE_CTA % 'th'}
THREADS_REPLY_SITES = {'alaska_ai': 'alaskaaihq.com', 'default': 'texasaidocket.com'}


def threads_native(options, reply, check, user, edition_id=None, repo=None):
    require(user in THREADS_TOPIC_TAGS, 'Threads needs a bound brand profile')
    brand_tag = THREADS_TOPIC_TAGS[user]
    tag = options.setdefault('threads_topic_tag', brand_tag)
    require(tag == brand_tag, 'the Threads topic tag for this brand is always ' + brand_tag)
    if reply is None:
        reply = site_cta(edition_id, 'th', repo) if user == 'alaska_ai' else THREADS_REPLIES.get(user)
    if reply is None:
        return
    require(isinstance(reply, str), 'the Threads reply must be text')
    links = [word for word in reply.split() if PUBLIC_URL.search(word)]
    site = THREADS_REPLY_SITES[user]
    require(len(links) == 1 and re.match(r'https://(?:www\.)?' + re.escape(site) + r'(?:/|$)', links[0]),
            'the Threads reply carries exactly one link, to https://' + site + '/')
    check(' '.join(word for word in reply.split() if word not in links), 'Threads reply', 400, hashtags=0)
    options['first_comment'] = reply


# Bluesky, Pinterest and Telegram, each in its own shape (owner, December 2nd, 2026). Sources read
# December 2nd, 2026:
# - Bluesky does not depromote links (COO Rose Wang, quoted by eMarketer) and sends publishers
#   real referral traffic, but a Bluesky post holds one embed. The slides or the film stay in the
#   post and the site link rides in a reply, where Upload-Post resolves it into a link card. Hidden
#   tags feed custom feeds and search, and the language tag puts the post in English feeds.
# - Telegram pushes every channel post to every subscriber. A bold first line is the channel
#   headline (HTML parse mode). The film carries one URL button under the video. An album cannot
#   carry a button (Bot API sendMediaGroup), so the deck's link goes in a reply under the album.
# - Pinterest is search. Pinterest's own guide asks for a link to the page that matches the pin,
#   so the deck pin opens that edition's archive page and the film pin opens the films page.
SOCIAL_REPLY_TAGS = {'bluesky': 'bs', 'telegram': 'tg'}
SITE_LINK = re.compile(r'https://(?:www\.)?alaskaaihq\.com(?:/|$)')
TELEGRAM_BUTTON = 'Get free deadline alerts'
ARCHIVE_ROOT = Path(__file__).resolve().parent.parent / 'docs' / 'archive'


def site_reply(reply, label, check, limit=None, measure='chars'):
    """A reply that carries exactly one alaskaaihq.com link and otherwise keeps the copy rules."""
    require(isinstance(reply, str) and reply.strip(), label + ' must be text')
    words = reply.split()
    links = [word for word in words if PUBLIC_URL.search(word)]
    require(len(links) == 1 and bool(SITE_LINK.match(links[0])),
            label + ' carries exactly one link, to https://alaskaaihq.com/')
    require(limit is None or copy_length(reply, measure) <= limit, '%s is over %d characters' % (label, limit or 0))
    check(' '.join(word for word in words if word not in links), label, hashtags=0)
    return reply


def bluesky_native(options, reply, check, edition_id=None, repo=None):
    reply = site_cta(edition_id, SOCIAL_REPLY_TAGS['bluesky'], repo) if reply is None else reply
    options['first_comment'] = site_reply(reply, 'Bluesky reply', check, 300)
    options['bluesky_langs'] = 'en'


def telegram_native(options, title, kind, reply, check, edition_id=None, repo=None, alert=None):
    require(not re.search(r'[<>&]', title), 'Telegram text has no <, > or &, write "and"')
    head, _, rest = title.partition('\n')
    options['telegram_title'] = '<b>' + head.strip() + '</b>' + ('\n' + rest if rest else '')
    options['telegram_parse_mode'] = 'HTML'
    if alert is not None and alert.get('date'):
        # The alert angle: the Telegram post names the date that is still ahead, house form.
        require(ordinal_date(alert['date']) in title,
                'a Telegram alert names its date, "%s", in the post' % ordinal_date(alert['date']))
    if kind == 'text':
        require(reply is None, 'the Telegram text alert carries its page as a button, send no first_comment')
        button = {'text': TELEGRAM_ALERT_BUTTON, 'url': alert['url'] + '?c=' + SOCIAL_REPLY_TAGS['telegram']}
        options['telegram_reply_markup'] = json.dumps({'inline_keyboard': [[button]]}, separators=(',', ':'))
        options['telegram_link_preview'] = False
        return
    if kind == 'video':
        require(reply is None, 'the Telegram film carries the signup button, send no first_comment')
        page = story_page(edition_id, repo)
        button = ({'text': TELEGRAM_STORY_BUTTON, 'url': page + '?c=' + SOCIAL_REPLY_TAGS['telegram']} if page
                  else {'text': TELEGRAM_BUTTON, 'url': SUBSCRIBE_URL % SOCIAL_REPLY_TAGS['telegram']})
        options['telegram_reply_markup'] = json.dumps({'inline_keyboard': [[button]]}, separators=(',', ':'))
    else:
        reply = site_cta(edition_id, SOCIAL_REPLY_TAGS['telegram'], repo) if reply is None else reply
        options['first_comment'] = site_reply(reply, 'Telegram reply', check, 1024, 'utf16')
        options['telegram_first_comment_as_reply'] = True


def pinterest_destination(kind, edition_id):
    """The page that matches the pin (owner, December 6th, 2026: every pin links to its own page).
    scripts/pinterest_route.py decides it from this checkout: the edition's archive page, the agency
    story or record it tells, else the best matching topic page, and the home page only when no
    page matches better. A video pin from this repository is the films page; the film repository
    links its pins to each film's own watch page."""
    return pinterest_route(kind, edition_id)['link']


def pinterest_route(kind, edition_id):
    """{'link', 'subject', 'board_name', ...} for an Alaska pin of this repository."""
    if kind == 'video':
        return {'link': BRAND_SITE + 'videos/', 'subject': None, 'board_name': None}
    import pinterest_route as routes
    docs = ARCHIVE_ROOT.parent
    found = routes.route(edition_id, docs, docs.parent / 'ledger')
    # The page is always on alaskaaihq.com, whatever the route module returns.
    require(urlsplit(found['link']).scheme == 'https' and urlsplit(found['link']).hostname == 'alaskaaihq.com',
            'the Pinterest link must be a page on alaskaaihq.com')
    return found


# Pinterest-native pins (owner, December 6th, 2026). Each Alaska image pin is one tall 2:3 pin,
# 1000 x 1500, its cover designed for Pinterest by scripts/pinterest_pins.py compose (the story's
# own art, a large keyword title and the hard number, a small alaskaaihq.com mark), which writes
# PIN_DESIGN_MARK into the file. The pin title opens with the words people search, which on this
# account always name Alaska. The description is two or three plain sentences with no hashtag.
PIN_SIZE = (1000, 1500)
PIN_DESIGN_MARK = b'alaskaai-pin-design/1'
PIN_TITLE_MIN = 20
ALASKA_WORD = re.compile(r"^alaska(?:'s|n|ns)?$", re.I)


def designed_pin(path):
    """True when the image carries the compose mark scripts/pinterest_pins.py writes."""
    with Path(path).open('rb') as stream:
        return PIN_DESIGN_MARK in stream.read(256 * 1024)


def pinterest_title_problems(title):
    words = re.findall(r"[A-Za-z0-9'$,.%]+", title or '')
    problems = []
    if len((title or '').strip()) < PIN_TITLE_MIN:
        problems.append('the Pinterest title is under %d characters, say what the pin is' % PIN_TITLE_MIN)
    if not any(ALASKA_WORD.match(word.strip(".,'")) for word in words[:3]):
        problems.append('the Pinterest title opens with the words people search, Alaska in the first '
                        'three words ("Alaska data centers ...")')
    if re.search(r'[?!]|\.\.\.|\u2026', title or ''):
        problems.append('the Pinterest title is a plain search line, no question, exclamation or ellipsis')
    return problems


def pinterest_description_problems(text):
    problems = []
    sentences = re.findall(r'[.!?](?=\s+["A-Z0-9$]|\s*$)', (text or '').strip())
    if not 2 <= len(sentences) <= 3:
        problems.append('the Pinterest description is two or three sentences, it has %d' % len(sentences))
    alaska = len(re.findall(r"\bAlaska(?:'s|n|ns)?\b", text or '', re.I))
    if not 1 <= alaska <= 2:
        problems.append('the Pinterest description names Alaska once, naturally (it does %d times)' % alaska)
    return problems


# Back to the full story (owner, December 6th, 2026). "We have to be on the first page of Google."
# Where this edition has its own article page on alaskaaihq.com, the link under the post sends the
# reader to that page, which carries the whole story, every source it was checked against, three
# related stories and the alerts signup. Visits from social are what tell a search engine a page is
# worth reading. An edition with no page of its own (a film, a velocity post, the weekly roundup)
# keeps the alerts signup link. The ?c= tag lets the site's own counter attribute the visit, and
# the page's canonical drops it for search.
AGENCY_STORY_ROOT = ARCHIVE_ROOT.parent / 'agency-ai' / 'stories'
STORY_CTA = 'The full story and every source we checked %s?c=%s'
TELEGRAM_STORY_BUTTON = 'Read the full story'


STORY_REPO = 'Talonsturgill/alaskaaicarousels'


def story_page(edition_id, repo=STORY_REPO):
    """The edition's own article page on alaskaaihq.com when it is built, otherwise None. Only this
    repository's editions have one: the film of the same date in alaska-ai-weekly is another story."""
    if repo != STORY_REPO:
        return None
    edition = edition_id if isinstance(edition_id, str) else ''
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', edition) and (ARCHIVE_ROOT / edition / 'index.html').is_file():
        return BRAND_SITE + 'archive/' + edition + '/'
    if (re.fullmatch(r'\d{4}-\d{2}-\d{2}-agency-[a-z0-9-]+', edition)
            and (AGENCY_STORY_ROOT / edition / 'index.html').is_file()):
        return BRAND_SITE + 'agency-ai/stories/' + edition + '/'
    return None


def site_cta(edition_id, tag, repo=STORY_REPO):
    """The default Alaska link line: the full story where the edition has a page, else signup."""
    page = story_page(edition_id, repo)
    return STORY_CTA % (page, tag) if page else SUBSCRIBE_CTA % tag


VELOCITY_SLOTS = {'velocity_1', 'velocity_2', 'velocity_3'}

# VIDEO FIRST RECUT (owner, December 8th, 2026: "I want, like, video first... out of our last 5
# posts... 4 of them are static"). A still post of an edition that is still only SCHEDULED may be
# replaced by that edition's voiced Reel. The manifest carries
#   "recut": {"replaces": ["<job_id of the still on this platform>", ...], "reason": "..."}
# and segment index RECUT_SEGMENT, so its delivery claim is new while the edition stays the same
# (its ledger line and its story are its own). upload() refuses it unless every replaced job was
# this edition's own claim on this platform and is no longer in the schedule: cancel the still
# first, so the story never goes out twice on one platform.
RECUT_SEGMENT = 90


def recut_contract(manifest):
    recut = manifest.get('recut')
    if recut is None:
        require(manifest.get('segment_index') != RECUT_SEGMENT, 'segment %d is only for a recut' % RECUT_SEGMENT)
        return None
    require(isinstance(recut, dict) and set(recut) == {'replaces', 'reason'}, 'recut takes replaces and reason')
    require(isinstance(recut['replaces'], list) and recut['replaces']
            and all(isinstance(j, str) and re.fullmatch(r'[0-9a-f]{32}', j) for j in recut['replaces']),
            'recut replaces names the scheduled job ids of the stills it replaces')
    require(isinstance(recut['reason'], str) and len(recut['reason'].strip()) >= 20, 'recut needs a reason')
    require(manifest.get('user') == 'alaska_ai' and manifest.get('placement') == 'feed'
            and manifest.get('media_type') == 'video' and manifest.get('segment_index') == RECUT_SEGMENT,
            'a recut is an Alaska feed video in segment %d' % RECUT_SEGMENT)
    return recut


def recut_check(manifest, store, send):
    """The stills a recut replaces were this edition's own claims on this platform and are gone
    from the schedule. Raises otherwise, before anything is claimed or sent."""
    replaces = set(manifest['recut']['replaces'])
    mine = [entry for entry in store.records(manifest['edition_id'])
            if entry['identity']['platform'] == manifest['platform']]
    own = {(entry.get('result') or {}).get('job_id') for entry in mine}
    # A claim whose provider answer was lost (UNKNOWN, no job id) may name its job only when no
    # other delivery anywhere in the state holds that job.
    lost = any(not (entry.get('result') or {}).get('job_id') for entry in mine)
    taken = {(entry.get('result') or {}).get('job_id') for entry in store.records()} - own
    strays = {job for job in replaces - own if not lost or job in taken}
    require(not strays, 'recut replaces %s, which are not this edition\'s own %s posts'
            % (sorted(strays), manifest['platform']))
    response = send('/uploadposts/schedule')
    require(isinstance(response, tuple) and 200 <= response[0] < 300, 'recut needs a readable schedule')
    queued = {item.get('job_id') for item in response_rows(response, 'scheduled_posts')}
    require(not replaces & queued, 'cancel the still first: %s is still scheduled' % sorted(replaces & queued))


def recut_cancel(manifest, store, send, delete):
    """Cancel the scheduled still a recut replaces (DELETE /uploadposts/schedule/<job_id>). Only an
    Alaska still of this edition, on this platform, still in the schedule. Run it only after the
    edition's Reel rendered and its dry run passed, then upload the Reel."""
    require(manifest.get('user') == 'alaska_ai' and manifest.get('recut'), 'recut-cancel takes an Alaska recut manifest')
    job = manifest['recut']['replaces']
    require(len(job) == 1, 'cancel one still per call')
    job = job[0]
    response = send('/uploadposts/schedule')
    require(isinstance(response, tuple) and 200 <= response[0] < 300, 'recut-cancel needs a readable schedule')
    rows = [r for r in response_rows(response, 'scheduled_posts') if r.get('job_id') == job]
    require(rows, 'job %s is not scheduled (already published or cancelled)' % job)
    row = rows[0]
    require(row.get('profile_username') == 'alaska_ai' and row.get('platforms') == [manifest['platform']],
            'job %s is not an Alaska %s post' % (job, manifest['platform']))
    require(str(row.get('post_type')).lower() != 'video', 'job %s is already a video' % job)
    mine = [entry for entry in store.records(manifest['edition_id'])
            if entry['identity']['platform'] == manifest['platform']]
    own = {(entry.get('result') or {}).get('job_id') for entry in mine}
    lost = any(not (entry.get('result') or {}).get('job_id') for entry in mine)
    taken = {(entry.get('result') or {}).get('job_id') for entry in store.records()} - own
    require(job in own or (lost and job not in taken), 'job %s is not this edition\'s own post' % job)
    status, body = delete('/uploadposts/schedule/' + job)
    require(200 <= status < 300, 'cancel of %s answered HTTP %d' % (job, status))
    return {'cancelled': job, 'platform': manifest['platform'], 'edition_id': manifest['edition_id']}


def response_rows(response, key):
    data = response[1] if isinstance(response, tuple) else response
    data = data.get('result', data) if isinstance(data, dict) else data
    if isinstance(data, dict):
        data = data.get(key) or data.get('items') or []
    return data if isinstance(data, list) else []


def parse_utc(value):
    """A UTC datetime from an ISO string, or None."""
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        moment = datetime.fromisoformat(value.strip().replace('Z', '+00:00'))
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def velocity_number(edition_id):
    """1, 2 or 3 for a velocity edition <YYYY-MM-DD>-velocity-<n>, otherwise None."""
    match = re.fullmatch(r'\d{4}-\d{2}-\d{2}-velocity-([123])', edition_id) if isinstance(edition_id, str) else None
    return int(match.group(1)) if match else None


# BREAKING ALERTS LAND ON TELEGRAM FIRST (owner, December 6th, 2026). The channel's reason to
# exist is that an alert-worthy Alaska AI item (a deadline, a comment window opening, a breaking
# development) reaches it before any other outlet. A manifest carries "alert" for such an item:
#   {"kind": "deadline" | "window-open" | "breaking", "date": "<YYYY-MM-DD still ahead>",
#    "url": "<the alaskaaihq.com page for it>"}
# The docket alert (scripts/docket_alerts.py) is one Telegram text post in slot "alert", edition
# <date>-alert, sent right before the subscriber email. A velocity post, an agency story or the
# deck on an alert-worthy story carries the same "alert" on every platform's manifest (never the
# weekly roundup, which looks back). The order is enforced
# here and in post_windows.plan: the Telegram post goes out at once, every other platform waits at
# least post_windows.ALERT_GAP, and upload() refuses any other platform of an alert edition until
# its Telegram delivery is claimed (or Telegram is not connected). The Telegram copy is the alert
# angle: a deadline or window alert names its date, which must still be ahead, in the house form.
ALERT_KINDS = {'deadline', 'window-open', 'breaking'}
ALERT_DATED = {'deadline', 'window-open'}
ALERT_EDITION = re.compile(r'\d{4}-\d{2}-\d{2}-alert')
ALERT_PAGE = re.compile(r'https://alaskaaihq\.com/[a-z0-9/._-]*')
TELEGRAM_ALERT_BUTTON = 'Read the full record'


def alaska_today():
    return post_windows.to_local(CLOCK()).date()


def ordinal_date(iso):
    from datetime import date as _date
    day = _date.fromisoformat(iso)
    suffix = 'th' if 10 <= day.day % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(day.day % 10, 'th')
    return '%s %d%s' % (day.strftime('%B'), day.day, suffix)


def alert_contract(manifest, slot):
    """Validate the manifest's alert block, or the lack of one. Returns the alert or None."""
    alert = manifest.get('alert')
    edition = manifest.get('edition_id')
    if slot == 'alert':
        require(isinstance(edition, str) and ALERT_EDITION.fullmatch(edition),
                'the alert slot is for the docket alert edition <date>-alert only')
        require(alert is not None, 'the alert slot needs an alert block')
    if alert is None:
        require(not (isinstance(edition, str) and ALERT_EDITION.fullmatch(edition)),
                'an alert edition (<date>-alert) needs an alert block and the alert slot')
        return None
    require(manifest['repository'] == STORY_REPO and manifest['user'] == 'alaska_ai',
            'alerts are for the Alaska deck repository only')
    require(slot != 'roundup', 'the weekly roundup is a look back, never an alert')
    require(isinstance(alert, dict) and set(alert) <= {'kind', 'date', 'url'} and 'kind' in alert,
            'alert is {"kind", "date", "url"}')
    require(alert['kind'] in ALERT_KINDS, 'alert kind must be deadline, window-open or breaking')
    date = alert.get('date')
    require(date is not None or alert['kind'] not in ALERT_DATED,
            'a %s alert carries the date that is still ahead' % alert['kind'])
    if date is not None:
        require(isinstance(date, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', date), 'alert date is YYYY-MM-DD')
        require(date >= alaska_today().isoformat(), 'an alert date must still be ahead, not ' + date)
    url = alert.get('url')
    require(url is None or (isinstance(url, str) and ALERT_PAGE.fullmatch(url)),
            'alert url is an alaskaaihq.com page with no query')
    require(url is not None or slot != 'alert', 'the Telegram text alert needs the url of its page')
    return alert


def telegram_first(manifest, store, send):
    """An alert's other platforms post only after its Telegram post is claimed. Telegram not
    connected, or its status unreadable, lets them go (a dead channel never holds an alert)."""
    if manifest['platform'] == 'telegram':
        return 'telegram first'
    records = store.records(manifest['edition_id']) if hasattr(store, 'records') else []
    if any(entry.get('identity', {}).get('platform') == 'telegram' for entry in records):
        return 'telegram claimed first'
    try:
        status = connected_status(manifest['user'], send=send)
    except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired):
        return 'telegram status unreadable, posting without it'
    state = (status.get('telegram') or {}).get('state')
    require(state != 'CONNECTED',
            'a breaking alert goes to Telegram first: upload this edition\'s Telegram post before '
            + manifest['platform'])
    return 'telegram %s, posting without it' % (state or 'unknown').lower()


def new_platform_contract(platform, placement, kind, media, title, options, edition_id, user=None, repo=None,
                          boards=None, alert=None):
    """Validate a Threads, Bluesky, Pinterest, Telegram or Discord post in place; refuse their
    options anywhere else."""
    if platform not in NEW_PLATFORMS:
        require(not (options.keys() & NEW_OPTIONS),
                'Threads, Bluesky, Pinterest, Telegram or Discord options on another platform')
        return
    name, limits = NEW_PLATFORM_NAMES[platform], NEW_PLATFORM_LIMITS[platform]
    require(placement == 'feed', name + ' has no Story placement')
    text_alert = kind == 'text' and platform == 'telegram' and alert is not None and alert.get('url')
    require(kind in {'photos', 'video'} or text_alert, name + ' takes photos or one video, not a document')
    # Threads, Bluesky and Telegram keep a link-free post and carry one site link in a reply (or,
    # for the Telegram film, a button). Pinterest carries it in the pin link. Discord stands alone.
    reply = options.pop('first_comment', None)
    extra = options.keys() - NEW_PLATFORM_OPTIONS[platform][kind]
    require(not extra, 'unsupported %s option: %s' % (name, ', '.join(sorted(extra))))

    def check(text, label, limit=None, measure='chars', hashtags=1):
        problems = new_copy_problems(text, label, edition_id, limit, measure, hashtags)
        require(not problems, '; '.join(problems))

    alaska_pin = platform == 'pinterest' and user == 'alaska_ai'
    check(title, 'Pinterest title' if platform == 'pinterest' else name + ' post',
          limits['text'], limits['measure'], hashtags=0 if platform == 'threads' or alaska_pin else 1)
    if platform == 'threads':
        threads_native(options, reply, check, user, edition_id, repo)
    elif platform == 'bluesky' and user == 'alaska_ai':
        bluesky_native(options, reply, check, edition_id, repo)
    elif platform == 'telegram' and user == 'alaska_ai':
        telegram_native(options, title, kind, reply, check, edition_id, repo, alert)
    for key in ('threads_is_made_with_ai', 'bluesky_gallery', 'telegram_disable_notification'):
        require(key not in options or type(options[key]) is bool, key + ' must be true or false')
    if platform == 'pinterest':
        board = options.get('pinterest_board_id')
        require(isinstance(board, str) and bool(re.fullmatch(r'[0-9]{1,32}', board)),
                'Pinterest needs the brand board ID from the connected check')
        if 'pinterest_description' in options:
            check(options['pinterest_description'], 'Pinterest description', PINTEREST_DESCRIPTION_MAX,
                  hashtags=0 if alaska_pin else 1)
        found = pinterest_route(kind, edition_id) if alaska_pin else {'link': BRAND_SITE}
        destination = found['link']
        require(options.get('pinterest_link', destination) in {BRAND_SITE, destination},
                'the Pinterest link must be ' + destination)
        options['pinterest_link'] = destination
        if alaska_pin:
            # One board per pin, by subject, by name from the live board list (owner, December 6th,
            # 2026), the brand board for anything unclear. Never a hard-coded board ID.
            import pinterest_route as routes
            brand = pick_pinterest_board(boards) if boards is not None else (None, 'not read')
            require(brand[0] is not None, 'Alaska Pinterest needs the live board list (%s)' % brand[1])
            board_id, board_name = routes.pick_board(boards, found.get('subject'), brand)
            require(board in {brand[0], board_id},
                    'this pin belongs on the board %s (%s), not %s' % (board_name, board_id, board))
            options['pinterest_board_id'] = board_id
            problems = pinterest_title_problems(title)
            if kind == 'photos':
                require('pinterest_description' in options, 'an Alaska pin carries pinterest_description')
            if 'pinterest_description' in options:
                problems += pinterest_description_problems(options['pinterest_description'])
            require(not problems, '; '.join(problems))
        frame = options.get('pinterest_cover_image_key_frame_time')
        require(frame is None or (type(frame) is int and 0 <= frame <= 900),
                'pinterest_cover_image_key_frame_time must be whole seconds into the video')
        # Pinterest matched the CC BY Kevin MacLeod bed in a pin's video and muted it (owner,
        # December 3rd, 2026). Every other platform keeps that track and its credit. Pinterest
        # takes Alaska video only as the film's music-free cut, which scripts/pinterest_cut.py
        # makes, and the deck lanes send Pinterest images only.
        if kind == 'video' and user == 'alaska_ai':
            require([Path(item['path']).name for item in media] == [PINTEREST_FILM],
                    'Alaska Pinterest video must be the music-free cut ' + PINTEREST_FILM
                    + ' (scripts/pinterest_cut.py), never a video with the music bed')
    if 'threads_topic_tag' in options:
        tag = options['threads_topic_tag']
        require(isinstance(tag, str) and 1 <= len(tag) <= 50 and not re.search(r'[.&]', tag),
                'threads_topic_tag must be 1 to 50 characters with no period or ampersand')
        check(tag, 'Threads topic tag', hashtags=None)
    if 'bluesky_tags' in options:
        tags = options['bluesky_tags']
        parts = [part.strip() for part in tags.split(',')] if isinstance(tags, str) else []
        require(0 < len(parts) <= 8 and all(re.fullmatch(r'#?\S{1,64}', part) for part in parts),
                'bluesky_tags must be 1 to 8 comma-separated tags of up to 64 characters, no spaces')
        check(tags, 'Bluesky tags', hashtags=None)
    alt_key = platform + '_alt_text'
    if alt_key in options:
        value = options[alt_key]
        require(isinstance(value, str), alt_key + ' must be text')
        separator = ALT_SEPARATORS.get(platform) if kind == 'photos' else None
        parts = value.split(separator) if separator else [value]
        require(len(parts) <= len(media), alt_key + ' has more entries than media')
        for part in parts:
            check(part, name + ' alt text', limits['alt'], hashtags=None)
    if kind == 'photos':
        require(len(media) <= limits['images'], '%s takes at most %d images per post' % (name, limits['images']))
        total, sizes = 0, set()
        for item in media:
            path = Path(item['path'])
            require(path.suffix.lower() in limits['image_types'],
                    '%s images must be %s' % (name, ', '.join(sorted(limits['image_types']))))
            size = path.stat().st_size
            total += size
            require(size <= limits['image_bytes'], '%s image over %d MB' % (name, limits['image_bytes'] // MB))
            if platform == 'pinterest':
                width, height = image_size(path, name)
                (low_w, low_h), (high_w, high_h) = PINTEREST_IMAGE_BOX
                require(low_w <= width <= high_w and low_h <= height <= high_h,
                        'Pinterest images must be 600x900 to 2000x3000 pixels')
                if alaska_pin:
                    require((width, height) == PIN_SIZE,
                            'Alaska pins are 2:3, 1000 x 1500 (scripts/pinterest_pins.py), not %dx%d' % (width, height))
                sizes.add((width, height))
        if alaska_pin:
            require(designed_pin(media[0]['path']),
                    'the first Alaska pin is the designed cover from scripts/pinterest_pins.py compose, '
                    'never a reused square or a deck slide on a blur')
        require(len(sizes) <= 1, 'a Pinterest carousel needs images of one size')
        if platform == 'discord':
            require(total <= limits['image_bytes'], 'Discord attachments over 10 MB in total')
        if platform == 'bluesky' and len(media) > 4:
            require(options.get('bluesky_gallery', True) is True, 'more than 4 Bluesky images needs bluesky_gallery')
            options['bluesky_gallery'] = True
    elif kind == 'text':
        require(not media, 'the Telegram text alert carries no media')
    else:
        path = Path(media[0]['path'])
        require(path.suffix.lower() in limits['video_types'],
                '%s video must be %s' % (name, ', '.join(sorted(limits['video_types']))))
        require(path.stat().st_size <= limits['video_bytes'],
                '%s video over %d MB' % (name, limits['video_bytes'] // MB))
        low, high = limits['video_seconds']
        seconds = media_seconds(path, name)
        require(seconds >= low, '%s video under %d s' % (name, low))
        require(high is None or seconds <= high, '%s video over %s s' % (name, high))


def pick_pinterest_board(response):
    """The one board named like the brand, or None and the reason."""
    boards = response.get('boards') if isinstance(response, dict) else None
    if not isinstance(boards, list):
        return None, 'Pinterest boards could not be read'

    def key(board):
        name = board.get('name')
        return re.sub(r'[^a-z0-9]', '', name.lower()) if isinstance(name, str) else ''
    valid = [board for board in boards if isinstance(board, dict)
             and re.fullmatch(r'[0-9]{1,32}', str(board.get('id', '')))]
    exact = [board for board in valid if key(board) in {'alaskaai', 'alaskaaihq'}]
    close = [board for board in valid if key(board).startswith('alaskaai')]
    for group in (exact, close):
        if len(group) == 1:
            return str(group[0]['id']), group[0]['name']
        if len(group) > 1:
            return None, 'more than one Pinterest board is named like the brand'
    return None, 'no Pinterest board named like the brand (Alaska AI)'


def account_status(users, user):
    """Which new platforms have an account bound to this profile. Anything unclear is not connected."""
    profiles = users.get('profiles') if isinstance(users, dict) else None
    matches = [p for p in profiles if isinstance(p, dict) and p.get('username') == user] if isinstance(profiles, list) else []
    result = {}
    for platform in NEW_PLATFORMS:
        name = NEW_PLATFORM_NAMES[platform]
        if len(matches) != 1:
            result[platform] = {'state': 'NOT_CONNECTED', 'reason': 'profile %s not found once in users' % user}
            continue
        profile = matches[0]
        accounts = profile.get('social_accounts')
        account = accounts.get(platform) if isinstance(accounts, dict) else None
        if not (isinstance(account, dict) and account) and not (isinstance(account, str) and account.strip()):
            result[platform] = {'state': 'NOT_CONNECTED', 'reason': 'no %s account on profile %s' % (name, user)}
        elif profile.get('reauth_required') is True or (isinstance(account, dict) and account.get('reauth_required') is True):
            result[platform] = {'state': 'NOT_CONNECTED', 'reason': '%s needs reauthorization' % name}
        else:
            result[platform] = {'state': 'CONNECTED'}
    return result


def new_platform_status(users, user, boards=None):
    """Which new platforms the bound profile can post to now; Pinterest also needs a brand board."""
    result = account_status(users, user)
    if result['pinterest']['state'] == 'CONNECTED':
        board_id, detail = pick_pinterest_board(boards)
        if board_id:
            import pinterest_route as routes
            subjects = {name: routes.pick_board(boards, key)[0] for key, name in routes.BOARDS.items()}
            result['pinterest'] = {'state': 'CONNECTED', 'board_id': board_id, 'board_name': detail,
                                   'subject_boards': {k: v for k, v in subjects.items() if v}}
        else:
            result['pinterest'] = {'state': 'NO_BOARD', 'reason': detail}
    return result


def linkedin_mentions(platform, title, options):
    """Organization tags (owner, November 30th, 2026) only in LinkedIn text, only from the
    verified registry with the Page's exact name. Any other platform gets plain text."""
    import linkedin_mentions as mentions
    linkedin_text = {'linkedin_description'} | ({'title', 'description'} if platform == 'linkedin' else set())
    for field, value in [('title', title), *((k, options[k]) for k in PUBLIC_COPY_FIELDS if k in options)]:
        if field in linkedin_text:
            issues = mentions.problems(value)
            require(not issues, 'LinkedIn organization tag refused in %s: %s' % (field, '; '.join(issues)))
        else:
            require(not re.search(r'@\[|\]\(urn:', value), 'organization tags belong only in LinkedIn text: ' + field)


# The caption gate (owner, December 6th, 2026): "If I have rules and I give them to you ... why
# would you not put them in the code?" Every Alaska upload passes scripts/caption_gate.py here,
# right after the LinkedIn tag check and before anything reaches Upload-Post. It rewrites what it can
# (a source line or bare link moves to the LinkedIn first comment, dashes, semicolons and colons,
# the LinkedIn opening joined into one paragraph past the fold) and refuses what only a writer
# can fix (a thin or headline-only post, a link inside a sentence, a disclosure). Every rewrite
# is printed and kept in CAPTION_GATE_LOG so the run report and the receipt carry it.
CAPTION_GATE_LOG = []


def gate_captions(manifest, options, platform, kind, placement):
    import caption_gate
    comment_key = None
    if platform == 'linkedin':
        comment_key = 'linkedin_first_comment' if 'linkedin_first_comment' in options else 'first_comment'
    elif platform == 'facebook' and placement == 'feed':
        comment_key = 'first_comment'
    copy = {'title': manifest['title'],
            **{k: v for k, v in options.items() if k in caption_gate.BODY_FIELDS}}
    if comment_key and comment_key in options:
        copy[comment_key] = options[comment_key]
    gated, fixes, blocks = caption_gate.review_fields(platform, kind, placement, copy, comment_key)
    require(not blocks, 'caption gate refused ' + platform + ': ' + '; '.join(blocks))
    for line in fixes:
        CAPTION_GATE_LOG.append('%s %s: %s' % (manifest.get('edition_id'), platform, line))
        print('caption gate fixed %s %s: %s' % (manifest.get('edition_id'), platform, line), file=sys.stderr)
    options = dict(options)
    for key, value in gated.items():
        if key != 'title' and (key in options or key == comment_key):
            options[key] = value
    return dict(manifest, title=gated['title']), options


def build(manifest, boards=None):
    """Validate a single bound destination and return path, fields, media, identity. `boards` is
    the live Pinterest board list (GET pinterest/boards), which an Alaska pin needs."""
    require(isinstance(manifest, dict), 'manifest must be an object')
    required = {'repository', 'edition_id', 'user', 'platform', 'placement',
                'segment_index', 'media_type', 'media', 'title'}
    require(required <= manifest.keys() <= required | {'options', 'slot', 'fallback', 'alert', 'operator', 'recut',
                                                        'not_before'},
            'invalid manifest fields')
    repo = manifest['repository']
    require(repo in BRANDS, 'repository is not an authorized daily routine')
    user, organization, routine = BRANDS[repo]
    # An agency-find story posts from the deck repo in its own window (owner, December 2nd, 2026),
    # and so does the weekly roundup (scripts/weekly_roundup.py), whose edition is <date>-weekly.
    slot = manifest.get('slot', routine)
    require(slot == routine or (routine == 'carousel' and slot in {'news', 'news_2', 'roundup', 'alert', *VELOCITY_SLOTS}),
            'slot must be news, news_2, roundup, alert or velocity_1 to velocity_3, and only for the deck repository')
    require((slot == 'roundup') == (isinstance(manifest.get('edition_id'), str)
                                    and manifest['edition_id'].endswith('-weekly')),
            'the roundup slot is for the weekly roundup edition (<date>-weekly) only, and it always uses it')
    # The velocity lane (owner, December 6th, 2026): three posts a day, edition <date>-velocity-<n>,
    # each always in its own slot velocity_<n>. See prompts/velocity_routine.md.
    velocity = velocity_number(manifest.get('edition_id'))
    # X alone may move a velocity post to a LATER velocity slot, the one scripts/velocity.py x-room
    # names when the live X count leaves no room at its own slot (owner, Dec 6: schedule into the
    # next free slot, real cap only).
    require((slot in VELOCITY_SLOTS) == (velocity is not None)
            and (velocity is None or slot == 'velocity_%d' % velocity
                 or (manifest.get('platform') == 'x' and int(slot[-1]) > velocity)),
            'a velocity edition (<date>-velocity-<n>) uses slot velocity_<n> (X may take a later '
            'velocity slot), and only velocity editions may use those slots')
    require(manifest['user'] == user, 'profile does not match repository')
    alert = alert_contract(manifest, slot)
    require(isinstance(manifest['edition_id'], str) and manifest['edition_id'].strip(), 'edition ID required')
    platform, placement, kind = (manifest[k] for k in ('platform', 'placement', 'media_type'))
    require(platform in {'facebook', 'linkedin', 'instagram', 'tiktok', 'youtube', 'x', *NEW_PLATFORMS}, 'unsupported platform')
    require(placement in {'feed', 'story'}, 'unsupported placement')
    require(type(manifest['segment_index']) is int and manifest['segment_index'] >= 0, 'invalid segment index')
    # X series (owner, December 2nd, 2026): on Alaska X, feed segments 1 and up are the extra
    # standalone posts of one story, each in its own slot. See scripts/x_series.py.
    recut = recut_contract(manifest)
    series = placement == 'feed' and manifest['segment_index'] > 0 and recut is None
    require(not series or (platform == 'x' and user == 'alaska_ai' and slot == routine
                           and manifest['segment_index'] in x_series.SERIES[routine]),
            'feed segment index must be zero, except an Alaska X series post in its x_series.py slot')
    require(kind in ENDPOINTS, 'unsupported media type')
    if series:
        require(kind in x_series.series_kinds(routine, manifest['segment_index']),
                'X series segment %d takes %s' % (manifest['segment_index'],
                                                  ' or '.join(x_series.series_kinds(routine, manifest['segment_index']))))
    elif slot == 'alert':
        require(platform == 'telegram' and placement == 'feed' and kind == 'text',
                'the alert slot is one Telegram feed text post')
    else:
        require(kind != 'text', 'text posts are only for the Alaska X series and the Telegram alert')
        require(kind == 'video' if routine == 'video' else kind in {'document', 'photos', 'video'}, 'media does not match routine')
    # The deck ships as a short voiced Reel (owner, November 30th, 2026), and from December 8th
    # video first on every platform (scripts/format_mix.py holds stills to one in five).
    nightly_deck = (routine == 'carousel' and slot == routine and velocity is None and not series
                    and placement == 'feed' and manifest['user'] == user == 'alaska_ai'
                    and isinstance(manifest.get('edition_id'), str)
                    and DECK_EDITION.fullmatch(manifest['edition_id']) is not None)
    # Video first on every Alaska platform (owner, December 8th, 2026): the Reel may go to any feed.
    reel_platforms = {'instagram', 'facebook', 'youtube', 'tiktok', 'linkedin', 'x', *NEW_PLATFORMS}
    require(routine != 'carousel' or kind != 'video' or (placement == 'feed' and platform in reel_platforms),
            'a deck Reel goes to a feed, never a Story')
    fallback = manifest.get('fallback')
    if nightly_deck and platform in DECK_FORMATS:
        expected, why = deck_format(platform, manifest['edition_id'])
        if kind == expected:
            require(fallback is None, 'fallback is only for photo slides that replace the Reel')
        else:
            require(expected == 'video' and kind == 'photos' and fallback in DECK_FALLBACKS,
                    'the nightly deck posts %s on %s today (%s); photos stand in for the Reel only with '
                    '"fallback" set to %s' % (expected, platform, why, ' or '.join(sorted(DECK_FALLBACKS))))
            note = '%s %s: photos in place of the Reel, %s' % (manifest['edition_id'], platform,
                                                               DECK_FALLBACKS[fallback])
            if note not in FALLBACK_LOG:
                FALLBACK_LOG.append(note)
                print('deck fallback ' + note, file=sys.stderr)
    elif velocity is not None and fallback is not None:
        # The ladder's photo rung: the story posts as photos, never as a video carrying a fallback.
        require(kind == 'photos' and fallback in VELOCITY_FALLBACKS,
                'a velocity fallback is the photo post: media_type photos and "fallback" set to %s'
                % ' or '.join(sorted(VELOCITY_FALLBACKS)))
        note = '%s %s: a photo post in place of the film, %s' % (manifest['edition_id'], platform,
                                                                 VELOCITY_FALLBACKS[fallback])
        if note not in FALLBACK_LOG:
            FALLBACK_LOG.append(note)
            print('velocity fallback ' + note, file=sys.stderr)
    else:
        require(fallback is None, 'fallback is only for the nightly deck on Facebook, Instagram or TikTok, '
                'and for a velocity photo post')
    require(kind != 'document' or (platform == 'linkedin' and placement == 'feed'), 'documents require LinkedIn feed')
    require(kind != 'photos' or platform != 'youtube', 'YouTube cannot publish a photo carousel')
    # A velocity post on LinkedIn is its standalone hero art, or the PDF when slides truly win.
    # On LinkedIn the Reel is the default (video first, December 8th, 2026) and the PDF the occasional still.
    require(routine != 'carousel' or platform != 'linkedin' or kind in {'document', 'video'}
            or (velocity is not None and kind == 'photos'), 'LinkedIn carousel takes the Reel or the released PDF')
    require(placement != 'story' or platform in {'facebook', 'instagram'}, 'unsupported Story destination')
    media = manifest['media']
    require(isinstance(media, list) and (media or kind == 'text'), 'ordered media list required')
    require(kind == 'text' or (kind == 'photos' and placement == 'feed') or len(media) == 1, 'one media item required')
    if series and kind == 'photos':
        require(len(media) == 1, 'an X series image post carries exactly one image')
    if platform == 'x' and user == 'alaska_ai':
        # Every Alaska X post is one post, never a thread: X ranks a thread by its first post
        # and the cap counts every tweet of it. Up to 4 images, the most one X post holds.
        require(len(media) <= 4, 'an Alaska X post carries at most 4 images, never a thread')
        require('x_thread_image_layout' not in manifest.get('options', {}),
                'Alaska X posts are single posts; x_thread_image_layout is refused')
    for item in media:
        require(isinstance(item, dict) and set(item) == {'path', 'sha256'}, 'media needs local path and sha256; remote URLs are not accepted')
        require(isinstance(item['sha256'], str) and re.fullmatch('[a-f0-9]{64}', item['sha256']), 'invalid media SHA256')
        path = Path(item['path'])
        require(path.is_file(), 'media file missing')
        require(file_hash(path) == item['sha256'], 'local media hash mismatch')
        if routine == 'carousel' and kind == 'video' and user == 'alaska_ai':
            # Every Reel carries the Gemini voice (owner, December 5th and 6th, 2026). With none,
            # the photos post where photos go and YouTube skips it, never a silent Reel.
            problem = reel_voice_problem(item)
            require(problem is None, 'a Reel without the Gemini voice never posts: %s. Post the photo '
                    'slides where photos go (the nightly deck with "fallback": "no_voice"), skip YouTube, '
                    'and log it' % problem)
    require(isinstance(manifest['title'], str) and manifest['title'].strip(), 'title/caption required')
    options = dict(manifest.get('options', {}))
    require(options.keys() <= OPTIONS[kind], 'unsupported REST option')
    require(all(isinstance(v, (str, bool, int)) for v in options.values()), 'options must be scalar values')
    if user == 'alaska_ai':
        linkedin_mentions(platform, manifest['title'], options)
        if placement == 'story' or platform == 'tiktok':
            # Other placements are intentionally optional; no comment-capability
            # proof is carried in this manifest, so publish without a link.
            options.pop('first_comment', None)
            options.pop('linkedin_first_comment', None)
        elif platform in {'facebook', 'instagram', 'youtube'}:
            # The default link comment asks for the email (owner, December 1st, 2026).
            # The ?c= tag lets the site's own counter attribute the visit.
            # From December 6th, 2026 it sends the reader to the edition's full story where the
            # edition has its own page (site_cta), and asks for the email everywhere else.
            options.setdefault('first_comment', site_cta(manifest['edition_id'], {
                'facebook': 'fb', 'instagram': 'ig', 'youtube': 'yt'}[platform], repo))
        if placement == 'feed' and platform in SOURCE_COMMENT_PLATFORMS:
            title, options = sources_to_comment(platform, manifest['title'], options)
            require(title.strip(), 'title/caption must contain text besides a sources line')
            manifest = dict(manifest, title=title)
        # The caption gate runs last, after the first comments are set and any sources line has
        # moved to the head of the first comment, so it sees the copy exactly as it will post.
        manifest, options = gate_captions(manifest, options, platform, kind, placement)
        for field, value in [('title', manifest['title']),
                             *((k, options[k]) for k in PUBLIC_COPY_FIELDS if k in options)]:
            require(isinstance(value, str) and not PUBLIC_URL.search(value),
                    'Alaska social post body must be link-free: ' + field)
            import voice_mode
            issues = voice_mode.problems(value, field)
            require(not issues, '; '.join(issues))
    if kind == 'document':
        for key in ('first_comment', 'linkedin_first_comment'):
            if key in options:
                require(isinstance(options[key], str) and options[key].strip(),
                        key + ' must be nonempty text')
        if repo == 'Talonsturgill/alaskaaicarousels':
            # Validate the actual outbound fields, including the media title.
            # Never silently rewrite released copy, or claim/send an unsafe manifest.
            description = options.get('description', '')
            require(isinstance(description, str) and description.strip(),
                    'LinkedIn carousel needs the released caption in description')
            for text in (manifest['title'], description):
                require(not re.search(r'\balaskaaihq\.com\b', text, re.I),
                        'LinkedIn website link belongs in the native first comment, not title/description')
            comment = options.get('linkedin_first_comment', options.get('first_comment', ''))
            require(bool(re.search(r'https://(?:www\.)?alaskaaihq\.com(?=[/?#\s]|$)', comment, re.I)),
                    'LinkedIn effective first comment must include https://alaskaaihq.com/')

    x_contract(platform, placement, kind, media, manifest['title'], options)
    new_platform_contract(platform, placement, kind, media, manifest['title'], options, manifest['edition_id'], user, repo,
                          boards, alert)

    def fixed(key, value):
        require(key not in options or options[key] == value, 'conflicting placement/account option: ' + key)
        options[key] = value

    if platform == 'linkedin':
        urn = 'urn:li:organization:' + organization
        require(options.get('target_linkedin_page_id', urn) in {organization, urn},
                'LinkedIn organization does not match repository')
        options['target_linkedin_page_id'] = urn
        fixed('visibility', 'PUBLIC')
    else:
        require('target_linkedin_page_id' not in options and 'visibility' not in options,
                'LinkedIn options on another platform')
    if platform == 'facebook':
        expected_page = '2003130316607965' if user == 'alaska_ai' else '113073681274871'
        require(str(options.get('facebook_page_id', '')) == expected_page, 'verified bound Facebook Page ID required')
        reel = 'REELS' if routine == 'carousel' else 'VIDEO'  # the deck Reel is capped at 88 s, inside the Facebook Reels 90 s limit
        fixed('facebook_media_type', 'STORIES' if placement == 'story' else (reel if kind == 'video' else 'POSTS'))
        if kind == 'video':
            fixed('video_state', 'PUBLISHED')
    else:
        require(not any(k.startswith('facebook_') or k == 'video_state' for k in options), 'Facebook options on another platform')
    if platform == 'instagram':
        fixed('media_type', 'STORIES' if placement == 'story' else ('REELS' if kind == 'video' else 'IMAGE'))
    else:
        require('media_type' not in options, 'Instagram media_type on another platform')
    if platform == 'tiktok':
        fixed('post_mode', 'DIRECT_POST')
        fixed('privacy_level', 'PUBLIC_TO_EVERYONE')
        # TikTok refuses a photo post whose title runs past 90 characters (the 2026-12-06 deck
        # failed at the provider with "Maximum allowed is 90" after its claim, so no retry was
        # possible). Refuse it here, before the claim: a short title, the full caption in
        # tiktok_description.
        require(kind != 'photos' or len(manifest['title']) <= 90,
                'TikTok photo title is %d characters, TikTok allows 90. Put a short number-first '
                'title in title and the full caption in tiktok_description' % len(manifest['title']))
    else:
        require('post_mode' not in options and 'privacy_level' not in options, 'TikTok options on another platform')
    if platform == 'youtube':
        fixed('privacyStatus', 'public')
        require(bool(options.get('youtube_description')), 'YouTube needs separate description')
    elif 'privacyStatus' in options:
        raise ValueError('YouTube privacy on another platform')
    fields = {'user': user, 'platform[]': platform, 'title': manifest['title'], **options}
    schedule = {}
    operator = manifest.get('operator')
    if operator is not None:
        # The owner's own ask (December 8th, 2026: "my rules should never block what I'm doing").
        # It goes out now, with no posting window, and story_guard steps aside, logged.
        problem = story_guard.operator_problem(operator)
        require(problem is None, problem or '')
    if user == 'alaska_ai' and operator is None:
        # Posting windows (owner, December 2nd, 2026). Every Alaska upload is scheduled into
        # its platform's best daily window in Alaska time. See scripts/post_windows.py.
        if series:
            schedule = x_series.plan(routine, manifest['segment_index'], now=CLOCK())
        else:
            schedule = post_windows.plan(platform, slot, placement, manifest['segment_index'], now=CLOCK(),
                                         alert=alert is not None)
    not_before = manifest.get('not_before')
    if not_before is not None:
        # A platform cap moved this copy later (velocity.py x-room or defer). Later only, never
        # earlier than its window, never dropped, and the human pace below still applies.
        require(velocity is not None and user == 'alaska_ai' and operator is None,
                'not_before is only for a velocity copy moved by a real platform cap')
        moved = parse_utc(not_before)
        require(moved is not None, 'not_before must be a UTC ISO time')
        planned = parse_utc(schedule.get('scheduled_date')) or CLOCK()
        require(moved >= planned and moved <= CLOCK() + NOT_BEFORE_HORIZON,
                'not_before must be at or after the copy\'s own window and within 72 hours')
        if moved > planned:
            schedule = dict(schedule, scheduled_date=moved.strftime('%Y-%m-%dT%H:%M:%SZ'))
    if user == 'alaska_ai':
        for key in ('title', 'description'):
            if key in fields:
                fields[key] = alert_ask(fields[key], platform, placement, slot, manifest['segment_index'],
                                        user, schedule.get('scheduled_date'), CLOCK())
    if schedule.get('scheduled_date'):
        # Scheduled uploads answer 202 with a job_id. Upload-Post's scheduler publishes them,
        # the same path the owner's scheduled X posts used on December 1st, 2026.
        fields['scheduled_date'] = schedule['scheduled_date']
    elif kind != 'document':
        fields['async_upload'] = True
    identity = {k: manifest[k] for k in ('repository', 'edition_id', 'user', 'platform', 'placement', 'segment_index')}
    return ENDPOINTS[kind][0], fields, media, identity


def transport(path, fields=None, media=(), media_field=None):
    """One curl invocation. Never follow redirects, read curlrc, or retry writes."""
    args = ['curl', '--disable', '--silent', '--show-error', '--retry', '0',
            '--connect-timeout', '30', '--max-time', '180', '--proto', '=https',
            '--request', 'POST' if fields is not None else 'GET',
            '--header', 'Accept: application/json', '--write-out', '\n%{http_code}']
    if fields is not None:
        for key, value in fields.items():
            value = str(value).lower() if isinstance(value, bool) else str(value)
            args += ['--form-string', key + '=' + value]
        for item in media:
            # curl form syntax needs quoted/escaped filenames, not shell quoting.
            path_value = str(Path(item['path']).resolve()).replace('\\', '\\\\').replace('"', '\\"')
            args += ['--form', media_field + '=@"' + path_value + '"']
    args.append(BASE + path)
    result = subprocess.run(args, capture_output=True, text=True, timeout=190, check=False)
    if result.returncode:
        # Do not expose curl stderr, proxy details or any request headers.
        raise RuntimeError('transport failed with curl exit ' + str(result.returncode))
    raw, status = result.stdout.rsplit('\n', 1)
    code = int(status)
    try:
        response = json.loads(raw)
    except (ValueError, TypeError):
        raise RuntimeError('non-JSON provider response; HTTP ' + str(code)) from None
    return code, response


def redact(value):
    """Keep reconciliation metadata, omit unnecessary account email addresses."""
    sensitive = {'user_email', 'access_token', 'refresh_token', 'api_key', 'token',
                 'authorization', 'client_secret', 'password', 'secret', 'session_cookie',
                 'session_token', 'id_token', 'cookie', 'set-cookie'}
    if isinstance(value, dict):
        return {key: redact(item) for key, item in value.items() if key.lower() not in sensitive}
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, str) and value.startswith(('https://', 'http://')):
        parsed = urlsplit(value)
        query = parse_qsl(parsed.query, keep_blank_values=True)
        secret_query = sensitive | {'sig', 'signature', 'x-amz-signature', 'x-amz-credential',
                                    'x-amz-security-token', 'x-goog-signature', 'x-goog-credential'}
        if any(key.lower() in secret_query for key, _ in query):
            return urlunsplit((parsed.scheme, parsed.hostname or '', parsed.path, 'REDACTED', ''))
    return value


def read(route, query, send=transport):
    path, allowed = ROUTES[route]
    require(query.keys() <= allowed, 'unsupported read query')
    # X bills every read (post stats, media lists, comments) against the Upload-Post plan's shared
    # daily X allowance, the same one that pays for publishing. On December 7th, 2026 live X reads
    # used it up and 10 Texas and Alaska X posts failed with x_daily_budget_reached. Never read X live.
    require(str(query.get('platform', '')).lower() != 'x', 'X is never read live: reads spend the daily X posting budget')
    if route == 'status':
        require(len(query) == 1 and bool(next(iter(query.values()), '')), 'supply one request_id or job_id')
    if route == 'history':
        require(query.get('limit', '10') in {'10', '20', '50', '100'}, 'history limit must be 10, 20, 50 or 100')
        require(str(query.get('page', '1')).isdigit() and int(query.get('page', '1')) >= 1, 'history page must be positive')
    if route in {'facebook-pin', 'linkedin-pin'}:
        require(query.get('profile_username') in {'alaska_ai', 'default'}, 'bound profile required')
    if route == 'tiktok-settings':
        require(bool(query.get('profile')), 'TikTok profile required')
    if route == 'pinterest-boards':
        require(query.get('profile') in {'alaska_ai', 'default'}, 'bound profile required')
    if route == 'media':
        require(bool(query.get('user')) and bool(query.get('platform')), 'media user and platform required')
        if query['platform'] == 'linkedin':
            require(query.get('page_urn') in {'117084989', '78748279'}, 'bound LinkedIn organization required')
    if route == 'linkedin-comments':
        require(query.get('user') == 'alaska_ai', 'bound Alaska profile required')
        require(bool(re.fullmatch(r'urn:li:(?:activity|share|ugcPost):[0-9]+', query.get('post_id', ''))),
                'published LinkedIn post URN required')
        query = {**query, 'platform': 'linkedin'}
    if query:
        path += '?' + urlencode(query)
    status, response = send(path)
    return status, redact(response)


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_json(stream, value):
    stream.write(canonical(value) + '\n')
    stream.flush()
    os.fsync(stream.fileno())


def save_local_receipt(receipt, info):
    temp = receipt.with_suffix('.response.tmp')
    with temp.open('x', encoding='utf-8') as stream:
        write_json(stream, info)
    os.replace(temp, receipt)
    sync_directory(receipt.parent)


def compact_receipt(info):
    """Public minimal recovery data; never persist raw provider content to Git."""
    result = {'state': info['state']}
    if info.get('fallback') in DECK_FALLBACKS:
        result['fallback'] = info['fallback']
    scheduled = info.get('scheduled_date')
    if isinstance(scheduled, str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', scheduled):
        result['scheduled_date'] = scheduled
    if 'http_status' in info:
        result['http_status'] = info['http_status']
    for key in ('request_id', 'job_id'):
        value = info.get(key)
        if isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_.:-]{1,256}', value):
            result[key] = value
    # Each request has exactly one bound platform. A synchronous provider result
    # may put its public identifiers directly or under a platform/results object.
    def visit(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == 'platform_post_id' and isinstance(item, str) and re.fullmatch(r'[A-Za-z0-9_.:-]{1,256}', item):
                    result.setdefault(key, item)
                elif key == 'post_url' and isinstance(item, str):
                    url = urlsplit(item)
                    host = (url.hostname or '').lower()
                    allowed = ('facebook.com', 'instagram.com', 'linkedin.com', 'tiktok.com', 'youtube.com', 'youtu.be',
                               'x.com', 'twitter.com', 'threads.net', 'threads.com', 'bsky.app', 'pinterest.com',
                               'pin.it', 't.me', 'discord.com')
                    if (url.scheme == 'https' and not url.username and not url.password and
                            any(host == domain or host.endswith('.' + domain) for domain in allowed)
                            and redact(item) == item):
                        result.setdefault(key, item)
                elif isinstance(item, (dict, list)):
                    visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)
    response = info.get('response')
    if info.get('endpoint') == '/upload_document':
        # The documented document result names these post_id/url. A nested
        # first-comment result must never be mistaken for the parent post.
        platform_result = response if isinstance(response, dict) else {}
        results = platform_result.get('results')
        if isinstance(results, dict):
            platform_result = results.get('linkedin', {})
        if isinstance(platform_result, dict):
            visit({'platform_post_id': platform_result.get('post_id', platform_result.get('platform_post_id')),
                   'post_url': platform_result.get('url', platform_result.get('post_url'))})
    else:
        visit(response)
    return result


def pinterest_boards(manifest, send=transport):
    """The live board list for an Alaska pin (read-only), else None."""
    if not (isinstance(manifest, dict) and manifest.get('platform') == 'pinterest'
            and manifest.get('user') == 'alaska_ai'):
        return None
    status, response = read('pinterest-boards', {'profile': 'alaska_ai'}, send=send)
    require(200 <= status < 300, 'Pinterest boards read failed with HTTP %d' % status)
    return response


def human_pace_fields(manifest, fields, send):
    """HUMAN PACE (owner, December 8th, 2026). Move this post to the first time at least
    human_pace.spacing() from every other post of its profile on its platform, from the history
    and schedule the story guard reads (same cache) plus this container's own sends. Only later,
    never dropped. Returns the record for the receipt, or None when the time stands."""
    platform = manifest['platform']
    profile = manifest['user']
    now = CLOCK()
    scheduled = fields.get('scheduled_date')
    proposed = story_guard.parse_time(scheduled) if scheduled else now
    unread = None
    try:
        items = story_guard.coverage(send, now=now)
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        # Never dropped: an unreadable history paces on this container's own sends alone, and
        # the receipt says so. The story guard still refuses an ordinary post it can't check.
        items, unread = [], type(error).__name__ + ': ' + str(error)[:160]
    existing = [story_guard.parse_time(i.get('at')) for i in items
                if i.get('kind') in ('live', 'scheduled') and platform in story_guard.platforms_of(i)]
    existing += human_pace.recent_sends(platform, profile, now=now)
    moved = human_pace.next_slot(platform, proposed, existing, now=now)
    if moved <= proposed:
        return {'unread': unread} if unread else None
    when = human_pace.ceil_second(moved)
    fields['scheduled_date'] = when.strftime('%Y-%m-%dT%H:%M:%SZ')
    fields.pop('async_upload', None)
    return {'from': scheduled or 'now', 'to': fields['scheduled_date'],
            'local': post_windows.to_local(when).strftime('%a %Y-%m-%d %H:%M %Z'),
            'minutes': int(human_pace.spacing(platform).total_seconds() // 60),
            'reason': 'another %s post sits inside the human pace spacing' % platform,
            **({'unread': unread} if unread else {})}


FORMAT_MIX = True


def video_check_problems(manifest):
    """Why this Alaska video may not post (sound_check.py and motion_check.py), or []. The Pinterest
    cut carries no music by design, so only its music-from-the-start rule is skipped."""
    if manifest.get('media_type') != 'video' or manifest.get('user') != 'alaska_ai':
        return []
    import sound_check  # numpy and ffmpeg are needed only here
    voice_only = manifest.get('platform') == 'pinterest'
    problems = []
    for item in manifest.get('media') or []:
        path = Path(item['path'])
        problems += ['%s %s' % (path.name, p) for p in sound_check.video_problems(path, voice_only=voice_only)]
    return problems


def room_verdict_problems(manifest):
    """Why this Alaska video has no passing verdict from the director's room and its edit loop, or []."""
    if manifest.get('media_type') != 'video' or manifest.get('user') != 'alaska_ai':
        return []
    import director_room
    problems = []
    for item in manifest.get('media') or []:
        path = Path(item['path'])
        problems += ['%s %s' % (path.name, p) for p in director_room.verdict_problems(path)]
    return problems


def format_mix_check(manifest, fields, send):
    """VIDEO FIRST (owner, December 8th, 2026). Refuse an Alaska still past the allowance in
    scripts/format_mix.py, from the history page and schedule the story guard reads (same
    memoized read). A still with a named fallback, a Pinterest pin, a Story and the owner's own
    ask always go. An unreadable history never blocks a post here: the story guard already
    refuses one it can't check."""
    kind = manifest['media_type']
    if format_mix.kind_of(kind) != 'static':
        return
    try:
        status, history = send('/uploadposts/history?page=1&limit=100')
        status2, schedule = send('/uploadposts/schedule')
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
        return
    if not (200 <= status < 300 and 200 <= status2 < 300):
        return

    def rows(data, *keys):
        data = data.get('result', data) if isinstance(data, dict) else {}
        for key in keys:
            if isinstance(data.get(key), list):
                return data[key]
        return []
    problem = format_mix.check(manifest['platform'], kind, rows(history, 'history', 'items', 'posts'),
                               rows(schedule, 'scheduled_posts', 'items', 'posts'),
                               when=fields.get('scheduled_date'), fallback=manifest.get('fallback'),
                               operator=bool(manifest.get('operator')), placement=manifest['placement'],
                               profile=manifest['user'])
    require(problem is None, problem or '')


def upload(manifest, receipt_dir, dry_run=False, send=transport, state_store=None, boards=None):
    if boards is None:
        boards = pinterest_boards(manifest, send)
    path, fields, media, identity = build(manifest, boards)
    paced = None
    guard_send = send
    if HUMAN_PACE and not dry_run and manifest['user'] == 'alaska_ai':
        # One read of the history and schedule serves both the pacing and the story guard.
        reads = {}

        def guard_send(route, *args, **kwargs):
            if args or kwargs:
                return send(route, *args, **kwargs)
            if route not in reads:
                reads[route] = send(route)
            return reads[route]
        paced = human_pace_fields(manifest, fields, guard_send)
    if FORMAT_MIX and not dry_run and manifest['user'] == 'alaska_ai':
        format_mix_check(manifest, fields, guard_send)
    if VIDEO_CHECKS and not dry_run and manifest['user'] == 'alaska_ai':
        problems = video_check_problems(manifest)
        require(not problems, 'this Alaska video failed its sound and motion check, so it re-renders and '
                'never posts (scripts/sound_check.py, scripts/motion_check.py; the contact sheet is '
                '<video>.sheet.jpg):\n  ' + '\n  '.join(problems))
    if ROOM_VERDICT and not dry_run and manifest['user'] == 'alaska_ai':
        # The owner's own ask (operator) is not exempt: it skips timing and the repeat check, never quality.
        problems = room_verdict_problems(manifest)
        require(not problems, 'this Alaska video has no passing verdict from the director\'s room and its edit '
                'loop, so it does not post. Plan it in the room, render the approved plan and run '
                '`scripts/director_room.py cut` until it passes (knowledge/VIDEO_PLAYBOOK.md):\n  '
                + '\n  '.join(problems))
    receipt = Path(receipt_dir) / ('upload-post-' + digest(identity) + '.json')
    fingerprint = digest({'identity': identity, 'media_sha256': [m['sha256'] for m in media],
                          'media_type': manifest['media_type'], 'fields': fields})
    info = {'identity': identity, 'fingerprint': fingerprint, 'endpoint': path,
            'receipt': str(receipt), 'state': 'UNKNOWN',
            'started_at': datetime.now(timezone.utc).isoformat()}
    if fields.get('scheduled_date'):
        # Accepted means queued for this time, not published. Verify after it passes.
        info['scheduled_date'] = fields['scheduled_date']
    if paced:
        info['human_pace'] = paced
    if manifest.get('fallback'):
        # Photos in place of the Reel (THE DECK FORMAT): the receipt names why, so the run report does.
        info['fallback'] = manifest['fallback']
    comment = fields.get('linkedin_first_comment', fields.get('first_comment'))
    if isinstance(comment, str) and comment.strip():
        # Submission is not comment delivery. Keep this UNKNOWN even on HTTP
        # 200 / overall success; the director must read back the actual comment.
        info['first_comment'] = {'state': 'UNKNOWN',
                                 'text_sha256': hashlib.sha256(comment.encode()).hexdigest()}
    if manifest.get('alert') is not None:
        info['alert_order'] = 'telegram first'
    if dry_run:
        return {**info, 'state': 'DRY_RUN', 'fields': fields, 'media': media}
    require(receipt.parent.is_dir(), 'existing edition scratch directory required')
    if STORY_GUARD is not None:
        verdict = STORY_GUARD(manifest, guard_fields(fields), receipt_dir, guard_send)
        info['story_guard'] = verdict['verdict'] if verdict else 'not checked: exempt or not Alaska'
    store = state_store or GitState(Path(__file__).resolve().parents[1], manifest['repository'])
    if manifest.get('recut') is not None:
        recut_check(manifest, store, guard_send)
        info['recut'] = manifest['recut']
    if manifest.get('alert') is not None:
        info['alert_order'] = telegram_first(manifest, store, send)
    # Local receipts from older runs still block automatic re-submission. The
    # remote intent is created first so a rejected CAS cannot leave a misleading
    # local network-attempt marker; no POST is possible without that durable claim.
    require(not receipt.exists() and not receipt.is_symlink(),
            'delivery already attempted; reconcile existing receipt/history, never resubmit')
    claim = store.claim(identity, fingerprint)
    info['social_claim'] = claim
    # A crash or local-write failure here leaves the remote UNKNOWN intent intact.
    # Another container must reconcile it, never take over or repeat the POST.
    with receipt.open('x', encoding='utf-8') as stream:
        write_json(stream, info)
    sync_directory(receipt.parent)
    try:
        build(manifest, boards)  # Verify bytes again after remote claim latency.
        code, response = send(path, fields, media, ENDPOINTS[manifest['media_type']][1])
        info.update(http_status=code, response=redact(response))
        info['state'] = 'ACCEPTED' if 200 <= code < 300 else 'UNKNOWN'
        if HUMAN_PACE and manifest['user'] == 'alaska_ai' and info['state'] == 'ACCEPTED':
            sent_at = story_guard.parse_time(fields.get('scheduled_date')) or CLOCK()
            human_pace.remember(manifest['platform'], manifest['user'], sent_at)
        if isinstance(response, dict):
            for key in ('request_id', 'job_id'):
                if response.get(key):
                    info[key] = response[key]
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        info['error'] = type(error).__name__ + ': transport outcome uncertain; reconcile before retry'
    # Retain the returned request ID before any slower Git metadata operation.
    info['remote_receipt_saved'] = False
    save_local_receipt(receipt, info)
    # Remote response persistence may retry only metadata CAS, never the POST.
    # If it fails, retain local evidence and the durable remote UNKNOWN intent.
    try:
        store.save_result(claim, compact_receipt(info))
        info['remote_receipt_saved'] = True
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired):
        info['remote_receipt_saved'] = False
        info['durability_error'] = 'Remote receipt uncertain; preserve local response and reconcile original request. Never resubmit.'
    save_local_receipt(receipt, info)
    return info


def connected_status(user, send=transport):
    """Read users (and Pinterest boards when Pinterest is connected). Never writes."""
    status, users = read('users', {}, send=send)
    require(200 <= status < 300, 'users read failed with HTTP %d' % status)
    result = account_status(users, user)
    boards = None
    if result['pinterest']['state'] == 'CONNECTED':
        status, response = read('pinterest-boards', {'profile': user}, send=send)
        boards = response if 200 <= status < 300 else None
    return new_platform_status(users, user, boards)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    get = sub.add_parser('read')
    get.add_argument('route', choices=ROUTES)
    get.add_argument('--query', action='append', default=[], metavar='KEY=VALUE')
    post = sub.add_parser('upload')
    post.add_argument('--manifest', required=True)
    post.add_argument('--receipt-dir', required=True)
    post.add_argument('--dry-run', action='store_true')
    connected = sub.add_parser('connected', help='Read-only: which of Threads, Bluesky, Pinterest, Telegram and Discord can post now')
    connected.add_argument('--repository', required=True, choices=BRANDS)
    formats = sub.add_parser('deck-format', help='Read-only: which media type the nightly deck posts on each feed platform')
    formats.add_argument('--edition', required=True, help='the nightly edition, YYYY-MM-DD')
    cancel = sub.add_parser('recut-cancel', help='Cancel the one scheduled still a recut manifest replaces')
    cancel.add_argument('--manifest', required=True)
    state = sub.add_parser('state')
    state.add_argument('--repository', required=True, choices=BRANDS)
    state.add_argument('--edition-id')
    state.add_argument('--initialize', action='store_true', help='Verify/create only the separate empty social state branch; never publish')
    args = parser.parse_args()
    try:
        if args.command == 'state':
            store = GitState(Path(__file__).resolve().parents[1], args.repository)
            if args.initialize:
                store.initialize()
            print(canonical(store.records(args.edition_id)))
            return 0
        if args.command == 'recut-cancel':
            import caption_audit
            m = json.loads(Path(args.manifest).read_text())
            build(m)
            store = GitState(Path(__file__).resolve().parents[1], m['repository'])
            print(canonical(recut_cancel(m, store, transport,
                                         lambda path: caption_audit.transport(path, 'DELETE'))))
            return 0
        if args.command == 'deck-format':
            require(DECK_EDITION.fullmatch(args.edition) is not None, 'edition must be YYYY-MM-DD')
            print(json.dumps(deck_formats(args.edition), indent=2))
            return 0
        if args.command == 'connected':
            print(canonical(connected_status(BRANDS[args.repository][0])))
            return 0
        if args.command == 'read':
            pairs = [item.split('=', 1) for item in args.query]
            require(all(len(item) == 2 for item in pairs), 'query must be KEY=VALUE')
            require(len(dict(pairs)) == len(pairs), 'duplicate query key')
            status, response = read(args.route, dict(pairs))
            print(canonical({'http_status': status, 'response': response}))
            return 0 if 200 <= status < 300 else 2
        result = upload(json.loads(Path(args.manifest).read_text()), args.receipt_dir, args.dry_run)
        if result.get('state') == 'ACCEPTED':
            # This run published: its paid Gemini outputs shipped (owner, December 8th, 2026).
            import paid_outputs
            paid_outputs.count_published()
        print(canonical(result))
        return 0 if result['state'] == 'DRY_RUN' else 3  # 3 = reconciliation required, not publication success
    except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print('BLOCKED: ' + str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
