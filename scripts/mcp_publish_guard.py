#!/usr/bin/env python3
"""Refuse an Alaska AI post sent through the Upload-Post MCP tools before it goes out.

WHY THIS EXISTS (owner, December 7th, 2026). The three Alaska velocity catch-up posts of that
afternoon went out through the Upload-Post MCP tools (upload_photos), not through
scripts/upload_post_rest.py, because the session that made them had no REST key. The caption gate
lives in upload_post_rest.build(), so it never ran on that path. Worse, the per-platform captions
the session wrote (platformOptions.linkedinTitle, facebookTitle, telegramTitle) were ignored for a
photo post, and LinkedIn, Facebook and Telegram each published the short top-level `title`, a one
line X-length caption on the owner's hero platform. The session had run caption_gate.py on its own
caption FILES, which were fine, so the check passed while the published field was wrong. The owner
had caught the same failure on December 6th. His words on the 7th: "we've already had this
discussion before, and the same mistake happened... it's literally happening again."

So this guard runs as a Claude Code PreToolUse hook on every Upload-Post publish and edit tool
(.claude/settings.json), reads the exact arguments the tool is about to send, works out the text
each platform will really publish, and runs the shared caption gate on THAT text. It blocks the
call (exit 2) when any platform would publish a thin, headline-only or rule-breaking caption, or
when a per-platform caption override for LinkedIn, Facebook or Telegram would be ignored.

As a PostToolUse hook it reads the tool's result and fails loudly when Upload-Post reports an
ignored text override, so a mapping change on their side is caught on the first post.

`readback PLATFORM FILE` checks a caption read back from the live post (get_media, or the
Telegram page) the same way, and every one-off and velocity post is read back that way.

SOUND CHECK AND MOTION CHECK (owner, December 8th, 2026: "all I want is for you to watch and listen
to the video before it goes out and make sure it's good"). On upload_video for alaska_ai the guard
also reads the media and refuses it unless scripts/sound_check.py and scripts/motion_check.py pass.
A local path or videoBase64 is checked directly (a passing <video>.checks.json with the same SHA-256
is reused). A URL is checked through the local render it was staged from, recorded with
`python3 scripts/sound_check.py --staged URL VIDEO` once both checks pass, whose <video>.checks.json
must still match; failing that the guard downloads the URL and checks the bytes. Media it can
neither find nor read is refused. The Pinterest-only cut skips only the music-from-the-start rule.

THE DIRECTOR'S ROOM (owner, December 8th, 2026: "I need a bullshit slideshow to never be made" and
"If something fails, it just needs to get improved until it passes"). The same media must also carry
a passing final verdict for its SHA-256 from scripts/director_room.py, the edit loop over the
playbook in knowledge/VIDEO_PLAYBOOK.md. An owner-asked post (`_operator`) is not exempt.

Only the profile alaska_ai is checked. Anything else passes untouched.
Self-test: python3 scripts/mcp_publish_guard.py --self-test
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import caption_gate  # noqa: E402

PROFILE = 'alaska_ai'
TOOLS = {
    'mcp__Upload-Post__upload_photos': 'photos',
    'mcp__Upload-Post__upload_video': 'video',
    'mcp__Upload-Post__upload_document': 'document',
    'mcp__Upload-Post__upload_text': 'text',
    'mcp__Upload-Post__edit_post': 'edit',
    'mcp__Upload-Post__edit_scheduled': 'edit',
}
# Seen live on December 7th, 2026: on a photo post these three published the top-level `title`
# and ignored their *Title override. Until Upload-Post shows otherwise, their caption must be the
# call's own `title` (post them in their own call when their copy differs from the others).
TITLE_ONLY = ('linkedin', 'facebook', 'telegram')
# Overrides the same posts honored (read back the same day).
OVERRIDES = {
    'instagram': ('instagramTitle', 'instagramDescription'),
    'threads': ('threadsTitle',),
    'bluesky': ('blueskyTitle',),
    'x': ('xTitle',),
    'tiktok': ('tiktokDescription', 'tiktokTitle'),
    'pinterest': ('pinterestDescription', 'pinterestTitle'),
    'youtube': ('youtubeDescription',),
}
# Floors the shared gate leaves to each lane. Telegram's one line on December 7th is why it has one.
EXTRA_FLOORS = {'telegram': 150}


def _is_story(opts):
    return 'STORIES' in (str(opts.get('facebookMediaType', '')), str(opts.get('instagramMediaType', '')))


def _floor_block(platform, text, label):
    floor = EXTRA_FLOORS.get(platform)
    if floor:
        import re
        plain = re.sub(r'<[^<>\n]*>', '', text or '').strip()
        if len(plain) < floor:
            return ['%s on %s is %d characters, a full post needs %d' % (label, platform, len(plain), floor)]
    return []


def published_texts(args, kind):
    """Map platform -> list of (field, text) that platform may publish for this call."""
    title = args.get('title') or ''
    desc = args.get('description') or ''
    opts = args.get('platformOptions') or {}
    out, problems = {}, []
    for platform in args.get('platforms') or []:
        fields = []
        if platform in TITLE_ONLY:
            for key in (platform + 'Title', platform + 'Description'):
                val = opts.get(key)
                if val and val.strip() != title.strip():
                    problems.append(
                        'platformOptions.%s is ignored on %s for this call: Upload-Post publishes the '
                        'top-level title there (the one-line LinkedIn, Facebook and Telegram posts of '
                        'December 7th, 2026). Post %s in its own call with its full caption as `title`.'
                        % (key, platform, platform))
            if title:
                fields.append(('title', title))
            if desc:
                fields.append(('description', desc))
        else:
            picked = next((opts[k] for k in OVERRIDES.get(platform, ()) if opts.get(k)), None)
            if platform == 'youtube':
                fields.append(('youtube_title', opts.get('youtubeTitle') or title))
                fields.append(('description', picked or desc))
            else:
                fields.append(('title', picked or title or desc))
        out[platform] = [(f, t) for f, t in fields if t]
        if not out[platform]:
            problems.append('%s has no caption at all in this call' % platform)
    return out, problems


VIDEO_PROBLEMS = None   # sound_check.video_problems, loaded on first use; the self-test swaps in a fake
DOWNLOAD_LIMIT = 400 * 1024 * 1024


ROOM_PROBLEMS = None    # director_room.verdict_problems, loaded on first use; the self-test swaps in a fake


def _room_problems(path):
    global ROOM_PROBLEMS
    if ROOM_PROBLEMS is None:
        import director_room
        ROOM_PROBLEMS = director_room.verdict_problems
    return ['director\'s room: %s' % p for p in ROOM_PROBLEMS(path)]


def _video_problems():
    global VIDEO_PROBLEMS
    if VIDEO_PROBLEMS is None:
        import sound_check
        VIDEO_PROBLEMS = sound_check.video_problems
    return VIDEO_PROBLEMS


def _staged(url):
    """(local path, sha256) recorded for a staged URL by sound_check.py --staged, or None."""
    import hashlib
    index = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         'out', 'video_checks', 'staged.json')
    try:
        entry = json.load(open(index)).get(url)
    except (OSError, ValueError, AttributeError):
        return None
    if not isinstance(entry, dict) or not os.path.isfile(entry.get('path') or ''):
        return None
    h = hashlib.sha256()
    with open(entry['path'], 'rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
    if h.hexdigest() != entry.get('sha256'):
        return None
    return entry['path'], entry['sha256']


def video_media_problems(args):
    """Problems with the video an alaska_ai upload_video call would publish; [] when it may go."""
    import base64
    import tempfile
    import urllib.request
    platforms = args.get('platforms') or []
    voice_only = bool(platforms) and all(p == 'pinterest' for p in platforms)
    check = _video_problems()
    where = args.get('videoPathOrUrl') or ''
    if args.get('videoBase64'):
        data = args['videoBase64']
        if data.startswith('data:'):
            data = data.split(',', 1)[-1]
        with tempfile.TemporaryDirectory(prefix='guard_video_') as tmp:
            path = os.path.join(tmp, args.get('videoFilename') or 'video.mp4')
            with open(path, 'wb') as out:
                out.write(base64.b64decode(data))
            return list(check(path, voice_only=voice_only, use_sidecar=False)) + _room_problems(path)
    if not where:
        return ['the call names no video, so it cannot be listened to or watched']
    if where.startswith(('http://', 'https://')):
        staged = _staged(where)
        if staged:
            return list(check(staged[0], voice_only=voice_only)) + _room_problems(staged[0])
        try:
            with tempfile.TemporaryDirectory(prefix='guard_video_') as tmp:
                path = os.path.join(tmp, 'video.mp4')
                with urllib.request.urlopen(where, timeout=60) as resp, open(path, 'wb') as out:
                    got = 0
                    for block in iter(lambda: resp.read(1 << 20), b''):
                        got += len(block)
                        if got > DOWNLOAD_LIMIT:
                            raise ValueError('over %d MB' % (DOWNLOAD_LIMIT // (1024 * 1024)))
                        out.write(block)
                return list(check(path, voice_only=voice_only, use_sidecar=False)) + _room_problems(path)
        except Exception as exc:  # noqa: BLE001 - any failure to read means refuse
            return ['the video at %s could not be read (%s) and no checked local render is staged for it; '
                    'run scripts/sound_check.py and scripts/motion_check.py on the render, then '
                    '`python3 scripts/sound_check.py --staged URL VIDEO`' % (where, exc)]
    if not os.path.isfile(where) or not os.access(where, os.R_OK):
        return ['the video %s is not readable here, so it cannot be listened to or watched' % where]
    return list(check(where, voice_only=voice_only)) + _room_problems(where)


def check_call(tool, args):
    """Return a list of problems; empty means the call may go."""
    kind = TOOLS.get(tool)
    if not kind or (args or {}).get('user') != PROFILE:
        return []
    if kind == 'edit':
        platform = args.get('platform')
        text = args.get('text')
        if not text:
            return []
        r = caption_gate.review(platform, text, kind='edit', rewrite=False, hooks=False)
        return list(r.blocks) + _floor_block(platform, text, 'the edit')
    opts = args.get('platformOptions') or {}
    placement = 'story' if _is_story(opts) else 'feed'
    texts, problems = published_texts(args, kind)
    x_text = None
    if 'x' in texts and texts['x']:
        x_text = texts['x'][0][1]
    for platform, fields in texts.items():
        for field, text in fields:
            short = field == 'youtube_title' or placement == 'story'
            r = caption_gate.review(platform, text, kind=kind, placement=placement, field=field,
                                    rewrite=False, allow_short=short,
                                    headline=args.get('title') if field == 'description' else None,
                                    x_text=x_text if platform in ('linkedin', 'facebook', 'telegram')
                                    and platform != 'x' else None)
            problems += r.blocks
            if not short:
                problems += _floor_block(platform, text, field)
    if kind == 'video':
        problems += ['sound and motion check: %s' % p for p in video_media_problems(args)]
    seen, unique = set(), []
    for p in problems:
        if p not in seen:
            seen.add(p)
            unique.append(p)
    return unique


def ignored_text_options(response):
    """Text overrides Upload-Post says it did not send."""
    found = []
    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == 'ignored_platform_options':
                    items = v if isinstance(v, list) else [v]
                    for item in items:
                        name = item if isinstance(item, str) else json.dumps(item)
                        if any(w in name for w in ('Title', 'Description', 'title', 'description')):
                            found.append(name)
                else:
                    walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, str) and 'ignored_platform_options' in node:
            try:
                walk(json.loads(node))
            except ValueError:
                pass
    walk(response)
    return found


def hook(mode):
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    tool = event.get('tool_name', '')
    args = event.get('tool_input') or {}
    if tool not in TOOLS or args.get('user') != PROFILE:
        return 0
    try:
        if mode == 'pre':
            problems = check_call(tool, args)
            if problems:
                sys.stderr.write(
                    'BLOCKED by scripts/mcp_publish_guard.py: this Alaska AI post breaks the owner\'s '
                    'caption rules or failed its sound and motion check. Nothing was sent. Fix the copy, '
                    'or re-render the video (never post it as it is), and send again:\n- '
                    + '\n- '.join(problems) + '\n')
                return 2
            return 0
        found = ignored_text_options(event.get('tool_response'))
        if found:
            sys.stderr.write(
                'WARNING from scripts/mcp_publish_guard.py: Upload-Post ignored these caption '
                'overrides, so those platforms published the top-level title: %s. Read the live '
                'post back now with get_media and fix it with edit_post.\n' % ', '.join(found))
            return 2
        return 0
    except Exception as exc:  # fail closed on a publish, open on a result
        sys.stderr.write('mcp_publish_guard.py could not check this call (%r). Nothing was sent.\n' % exc)
        return 2 if mode == 'pre' else 0


def readback(platform, path):
    text = open(path, encoding='utf-8').read()
    r = caption_gate.review(platform, text, kind='readback', rewrite=False, hooks=False)
    problems = list(r.blocks) + _floor_block(platform, text, 'the live post')
    print(json.dumps({'platform': platform, 'ok': not problems, 'chars': len(text.strip()),
                      'problems': problems}, indent=1))
    return 1 if problems else 0


def self_test():
    full_li = ('$40 an hour is the Kodiak Island Borough rate for public records research, with the '
               'first five hours free each month. ' * 3 + '\n\n' +
               'A deputy clerk said many requests lately look AI generated. Public testimony is set '
               'for December 17th and the Assembly voted 4 to 0 to introduce it. ' * 2).strip()
    short = '$40 an hour for Kodiak records research'
    base = {'user': PROFILE, 'photosPathsOrUrls': ['https://x/a.jpg']}

    # The December 7th failure: short title, LinkedIn copy in an override that is ignored.
    call = dict(base, platforms=['linkedin', 'facebook', 'telegram', 'instagram'], title=short,
                platformOptions={'linkedinTitle': full_li, 'instagramTitle': short})
    probs = check_call('mcp__Upload-Post__upload_photos', call)
    assert any('linkedinTitle is ignored' in p for p in probs), probs
    assert any('full post needs 400' in p for p in probs), probs
    assert any('on telegram' in p and 'needs 150' in p for p in probs), probs

    # LinkedIn alone with its full caption as title passes the floor.
    call = dict(base, platforms=['linkedin'], title=full_li)
    probs = check_call('mcp__Upload-Post__upload_photos', call)
    assert not any('needs 400' in p or 'ignored' in p for p in probs), probs

    # Other profiles are never touched.
    assert check_call('mcp__Upload-Post__upload_photos', dict(call, user='texas', title='x')) == []

    # An edit to a one-line LinkedIn post is refused, a full one is not.
    assert check_call('mcp__Upload-Post__edit_post',
                      {'user': PROFILE, 'platform': 'linkedin', 'post_id': '1', 'text': short})
    assert not any('needs 400' in p for p in check_call(
        'mcp__Upload-Post__edit_post', {'user': PROFILE, 'platform': 'linkedin', 'post_id': '1',
                                        'text': full_li}))

    # The result check names ignored text overrides.
    resp = {'result': {'ignored_platform_options': ['linkedinTitle', 'facebookPageId']}}
    assert ignored_text_options(resp) == ['linkedinTitle'], ignored_text_options(resp)
    assert ignored_text_options({'result': {'success': True}}) == []
    # Video: the sound and motion check runs on the media the call would publish.
    global VIDEO_PROBLEMS
    seen = []

    def fake(path, voice_only=False, kind='auto', use_sidecar=True):
        seen.append((os.path.basename(path), voice_only))
        return ['motion: only 1 composition(s), this is a still picture'] if 'still' in path else []
    global ROOM_PROBLEMS
    saved = VIDEO_PROBLEMS
    saved_room = ROOM_PROBLEMS
    VIDEO_PROBLEMS = fake
    ROOM_PROBLEMS = lambda path: [] if 'roomed' in str(path) or 'film' in str(path) else ['no passing verdict']
    try:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            still, film = os.path.join(tmp, 'still.mp4'), os.path.join(tmp, 'film.mp4')
            for p in (still, film):
                open(p, 'wb').write(b'x')
            vbase = {'user': PROFILE, 'platforms': ['youtube'], 'title': full_li,
                     'platformOptions': {'youtubeTitle': short}, 'description': full_li}
            probs = check_call('mcp__Upload-Post__upload_video', dict(vbase, videoPathOrUrl=still))
            assert any('still picture' in p for p in probs), probs
            probs = check_call('mcp__Upload-Post__upload_video', dict(vbase, videoPathOrUrl=film))
            assert not any('sound and motion' in p for p in probs), probs
            probs = check_call('mcp__Upload-Post__upload_video',
                               dict(vbase, videoPathOrUrl=os.path.join(tmp, 'gone.mp4')))
            assert any('not readable here' in p for p in probs), probs
            probs = check_call('mcp__Upload-Post__upload_video',
                               dict(vbase, videoPathOrUrl='https://invalid.invalid/staged/abc.mp4'))
            assert any('could not be read' in p for p in probs), probs
            import base64
            probs = check_call('mcp__Upload-Post__upload_video',
                               dict(vbase, videoBase64=base64.b64encode(b'x').decode(), videoFilename='still.mp4'))
            assert any('still picture' in p for p in probs), probs
            check_call('mcp__Upload-Post__upload_video',
                       dict(vbase, platforms=['pinterest'], videoPathOrUrl=film,
                            platformOptions={'pinterestDescription': full_li}))
            assert seen[-1] == ('film.mp4', True), seen
            # A video that passes both checks still needs the room's verdict, owner ask or not.
            loose = os.path.join(tmp, 'clean.mp4')
            open(loose, 'wb').write(b'x')
            probs = check_call('mcp__Upload-Post__upload_video', dict(vbase, videoPathOrUrl=loose,
                                                                       _operator={'message_id': 'cmsg_x', 'words': 'post it'}))
            assert any("director's room" in p for p in probs), probs
            # Another profile's video is never opened.
            n = len(seen)
            check_call('mcp__Upload-Post__upload_video', dict(vbase, user='texas', videoPathOrUrl=still))
            assert len(seen) == n
    finally:
        VIDEO_PROBLEMS = saved
        ROOM_PROBLEMS = saved_room
    print('mcp_publish_guard self-test passed')
    return 0


def main(argv):
    if argv[:1] == ['--self-test']:
        return self_test()
    if argv[:1] in (['pre'], ['post']):
        return hook(argv[0])
    if argv[:1] == ['readback'] and len(argv) == 3:
        return readback(argv[1], argv[2])
    sys.stderr.write(__doc__)
    return 64


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
