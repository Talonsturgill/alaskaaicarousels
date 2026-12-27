"""Build the 2026-12-26 deck's per-platform captions and manifests (prepared, not sent).

Copy comes from out/2026-12-26/caption.txt and copy.json (released) and claims C09 to C23.
Run from the repo root: python3 out/2026-12-26/social/build_social.py
"""
import hashlib
import json
from pathlib import Path

REPO = Path('/home/user/alaskaaicarousels')
RUN = REPO / 'out/2026-12-26'
SOC = RUN / 'social'
EDITION = '2026-12-26'
CREDIT = ('Music "Comfortable Mystery" by Kevin MacLeod. Licensed under CC BY 4.0, '
          'trimmed and mixed for this video.')
CREDIT_SHORT = 'Music "Comfortable Mystery" by Kevin MacLeod. Licensed under CC BY 4.0.'
ALERT = {'kind': 'deadline', 'date': '2027-02-22'}

TALL = RUN / 'film/reel.mp4'
SQUARE = RUN / 'film/reel_square.mp4'
PIN = REPO / 'runs/2026-12-26/pinterest/pin-01.jpg'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def media(*paths):
    return [{'path': str(p), 'sha256': sha(p)} for p in paths]


released = (RUN / 'caption.txt').read_text().rstrip('\n')
copy = json.loads((RUN / 'copy.json').read_text())
assert copy['post_copy'].rstrip('\n') == released, 'caption.txt and copy.json post_copy differ'

# The released caption's deck_summary_line describes the slides. These four posts carry the film,
# so the fact-checker's film line (social/captions_check.json) replaces it there (C20, C12, C13, C22).
DECK_LINE = "An alarm panel lights both audit shares before a controller rack, a four-number card, Interior's costs and the Alaska reach."
FILM_LINE = 'An alarm panel lights both audit shares before an operator checklist, a controller rack, an Alaska map and the Arctic OCS audit card.'
assert released.count(DECK_LINE) == 1, 'deck summary line not found once in caption.txt'
film_caption = released.replace(DECK_LINE, FILM_LINE)

CAPTIONS = {
    # LinkedIn, Facebook, TikTok, YouTube: the released caption plus the credit, with the film line.
    'linkedin': film_caption + '\n\n' + CREDIT,
    'facebook': film_caption + '\n\n' + CREDIT,
    'tiktok': film_caption + '\n\n' + CREDIT,
    'youtube_description': film_caption + '\n\n' + CREDIT,
    'youtube_title': 'Offshore drilling OT cybersecurity rule proposed by BSEE',
    # Instagram: copy.json's released short caption (at most 55 words), then the credit.
    'instagram': copy['instagram_caption'].rstrip('\n') + '\n' + CREDIT,
    'x': ('27% of active offshore drilling rigs had a SEMS audit in three years, '
          "Interior's proposed rule says.\n"
          'It would have operators assess cyber risk in platform control systems. '
          'Comments close February 22nd, 2027.\n' + CREDIT_SHORT),
    'x_seg1': ("64 operators are assumed in Interior's analysis of its proposed offshore rule, "
               "and the rule doesn't say how many of them operate off Alaska.\n"
               'Alaska shows up in one audit clause for exploratory drilling on the Arctic OCS '
               'and a record of consultation with ANCSA corporations.'),
    'x_seg2': ('About $10,845 per company per year. That is what Interior estimates its proposed '
               'offshore OT cybersecurity rule would add.\n'
               'Its estimated total is $8,263,110 undiscounted, with 4,271 paperwork hours a year.'),
    'x_seg3': ('15% is the audit coverage requirement the proposed offshore safety rule describes.\n'
               'The same rule would have operators assess the cyber risk in their own '
               'platform control systems.\n'
               'Who do you think should check that assessment?'),
    'threads': ("50% of active drilling rigs had never been audited, Interior's own proposed "
                'offshore safety rule says. Only 27% had a SEMS audit in three years.\n\n'
                'The rule would have operators assess cyber risk in the systems that control platform '
                "equipment. It's control-system security, not AI.\n\n"
                'Alaska shows up in one audit clause for Arctic OCS exploratory drilling. '
                'Comments close February 22nd, 2027. Who should check their grade?\n' + CREDIT_SHORT),
    'bluesky': ('50% of active offshore drilling rigs had never been audited, a proposed Interior '
                'rule says. It would have operators assess OT cyber risk. Alaska is in it through '
                'one Arctic OCS audit clause.\n' + CREDIT_SHORT),
    'telegram': ('Comments on the proposed offshore OT cybersecurity rule close February 22nd, 2027.\n\n'
                 'The rule from BSEE and the Marine Minerals Administration at Interior was published '
                 'December 22nd. It would have offshore operators assess the cyber risk in their '
                 'operational technology, the hardware and software that monitor and control '
                 'platform equipment. The rule itself says only 27% of active drilling rigs had a '
                 'SEMS audit in three years and 50% had never been audited.\n\n'
                 'Alaska is in it through one audit clause for exploratory drilling on the Arctic OCS. '
                 'It is searchable as BSEE-2026-0331, and the docket is MMA-2026-0174.\n\n'
                 + CREDIT),
    'pinterest_title': 'Alaska Arctic OCS in BSEE Proposed Offshore OT Cybersecurity Rule',
    'pinterest_description': (
        'BSEE and the Marine Minerals Administration at Interior proposed a rule that would have '
        'offshore operators assess cybersecurity risk in their operational technology, the hardware '
        'and software that control platform equipment. The proposed rule says only 27% of active '
        'drilling rigs had a SEMS audit in three years. Alaska appears through one audit clause for '
        'exploratory drilling on the Arctic OCS, and comments are due February 22nd, 2027.'),
    'pinterest_alt_text': (
        'An alarm panel of square windows with 27 lit gold, over the title A proposed offshore OT '
        'cybersecurity rule from BSEE and the number 27% of active drilling rigs had a SEMS audit '
        'in three years, the rule says.'),
    'linkedin_first_comment': ('The full story and every source we checked '
                               'https://alaskaaihq.com/archive/2026-12-26/?c=li'),
}

BSKY_ALT = ('A narrated film. A panel of drilling rig windows lights 27% gold and 50% red, an '
            'operator checklist reads OT cybersecurity risk assessment, would be required, the '
            'Alaska Arctic coast appears beside an Arctic OCS exploratory drilling audit card, and '
            'the panel returns under a public comment period sign.')


def base(platform, kind, items, title, options=None, segment=0):
    return {'repository': 'Talonsturgill/alaskaaicarousels', 'edition_id': EDITION, 'user': 'alaska_ai',
            'platform': platform, 'placement': 'feed', 'segment_index': segment, 'media_type': kind,
            'media': items, 'title': title, 'options': options or {}, 'alert': dict(ALERT)}


FEED = SOC / 'feed'
MANIFESTS = {
    'telegram': base('telegram', 'video', media(SQUARE), CAPTIONS['telegram']),
    'linkedin': base('linkedin', 'video', media(SQUARE), CAPTIONS['linkedin'],
                     {'target_linkedin_page_id': '117084989', 'visibility': 'PUBLIC',
                      'first_comment': CAPTIONS['linkedin_first_comment']}),
    'facebook': base('facebook', 'video', media(TALL), CAPTIONS['facebook'],
                     {'facebook_page_id': '2003130316607965'}),
    'instagram': base('instagram', 'video', media(TALL), CAPTIONS['instagram']),
    'tiktok': base('tiktok', 'video', media(TALL), CAPTIONS['tiktok'],
                   {'post_mode': 'DIRECT_POST', 'privacy_level': 'PUBLIC_TO_EVERYONE'}),
    'youtube': base('youtube', 'video', media(TALL), CAPTIONS['youtube_title'],
                    {'youtube_title': CAPTIONS['youtube_title'],
                     'youtube_description': CAPTIONS['youtube_description'], 'privacyStatus': 'public'}),
    'x': base('x', 'video', media(SQUARE), CAPTIONS['x']),
    'x_seg1': base('x', 'photos', media(FEED / 'slide-06.jpg'), CAPTIONS['x_seg1'], segment=1),
    'x_seg2': base('x', 'text', [], CAPTIONS['x_seg2'], segment=2),
    'x_seg3': base('x', 'photos', media(FEED / 'slide-04.jpg'), CAPTIONS['x_seg3'], segment=3),
    'threads': base('threads', 'video', media(TALL), CAPTIONS['threads']),
    'bluesky': base('bluesky', 'video', media(TALL), CAPTIONS['bluesky'],
                    {'bluesky_tags': 'Alaska,AlaskaNews,OTSecurity,Cybersecurity,OffshoreSafety',
                     'bluesky_alt_text': BSKY_ALT}),
    'pinterest': base('pinterest', 'photos', media(PIN), CAPTIONS['pinterest_title'],
                      {'pinterest_description': CAPTIONS['pinterest_description'],
                       'pinterest_alt_text': CAPTIONS['pinterest_alt_text'],
                       'pinterest_board_id': '257760847362320801'}),
}

if __name__ == '__main__':
    (SOC / 'captions').mkdir(parents=True, exist_ok=True)
    (SOC / 'manifests').mkdir(parents=True, exist_ok=True)
    for name, text in CAPTIONS.items():
        (SOC / 'captions' / (name + '.txt')).write_text(text + '\n')
    for name, manifest in MANIFESTS.items():
        (SOC / 'manifests' / (name + '.json')).write_text(json.dumps(manifest, indent=1) + '\n')
    print(len(CAPTIONS), 'captions,', len(MANIFESTS), 'manifests')
