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
                    'BLOCKED by scripts/mcp_publish_guard.py: this Alaska AI post would publish copy '
                    'that breaks the owner\'s caption rules. Nothing was sent. Fix the copy and send '
                    'again:\n- ' + '\n- '.join(problems) + '\n')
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
