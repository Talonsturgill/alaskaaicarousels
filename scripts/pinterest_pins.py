#!/usr/bin/env python3
"""Pinterest pins for Alaska AI.

Two modes.

compose (owner, December 6th, 2026: "make our Pinterest actually nice"). The cover of every Alaska
pin is one tall 2:3 pin, 1000 x 1500, designed for Pinterest. It leads with the story's own art or
map, carries a large keyword title and the story's hard number in the brand faces and colors
(config/brand.yaml tokens, the Fraunces, Manrope and JetBrains Mono families the site serves from
docs/fonts, read here from their TrueType masters in assets/fonts because Pillow can't open woff2),
and a small alaskaaihq.com mark at the bottom. The file carries PIN_DESIGN_MARK, which the posting
helper (scripts/upload_post_rest.py) requires on the first image of every Alaska pin.

    python3 scripts/pinterest_pins.py compose --hero art.png [--crop 0.1,0.4,1,1] \
        --title "Alaska Medicaid AI travel approvals" --number "77,540" \
        --number-label "travel approvals a year" [--kicker "ALASKA MEDICAID"] --out <dir>/pin-01.jpg

Pinterest's own guidance, read December 6th, 2026: "We recommend a 2:3 aspect ratio (1000 x 1500
pixels) for images" and "Fully vertical images and videos get more engagement"
(create.pinterest.com/product-features/how-to-create-pins). Text on the image is optional and
should let "the imagery take center stage", kept inside the safe zones so the app's buttons don't
cover it (create.pinterest.com/fundamentals). Pinterest's web feed shows a pin about 564 pixels
wide, so the title is sized and checked for that size, not for the full file.

slides (December 2nd, 2026). After the designed cover a deck pin may add up to four more slides.
Each is the whole slide, scaled and never cropped, over a blurred and darkened copy of itself.

    python3 scripts/pinterest_pins.py --out <dir> --first 2 slide-02.webp ... slide-05.webp
    python3 scripts/pinterest_pins.py --self-test

Prints JSON: the pins written (slides) or the layout it checked (compose).
"""
import argparse
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / 'assets' / 'fonts'
PIN_SIZE = (1000, 1500)
PIN_DESIGN_MARK = b'alaskaai-pin-design/1'  # scripts/upload_post_rest.py PIN_DESIGN_MARK
FEED_WIDTH = 564                             # how wide Pinterest's web feed shows a pin
# config/brand.yaml visual.tokens
DEEP_NIGHT = (2, 6, 15)       # deep_night #02060F
FLAG_GOLD = (255, 199, 44)    # flag_gold #FFC72C
SNOW = (244, 248, 255)        # snow #F4F8FF
LABEL = (204, 214, 228)
MARK_GREY = (138, 151, 166)   # quiet enough to read as a watermark, legible at feed size
BLUR_RADIUS = 36
SHADE = 0.55
QUALITY = 90
MARGIN = 64                   # side safe zone
BOTTOM_SAFE = 110             # the mark lives here and nothing else does
TITLE_MAX_LINES = 3
TITLE_PX = (88, 58)           # largest and smallest title size in the 1000-wide file
NUMBER_PX = (230, 120)
MIN_FEED_TITLE_PX = 30        # the smallest title, seen at 564 wide, still reads as a headline
MIN_CONTRAST = 7.0            # WCAG AAA for the title against what is behind it
TITLE_MAX_CHARS = 70


def font(name, size, axes=None):
    from PIL import ImageFont
    face = ImageFont.truetype(str(FONTS / name), size)
    if axes:
        face.set_variation_by_axes(axes)
    return face


def title_font(size):
    return font('Manrope-Var.ttf', size, [800])


def number_font(size):
    return font('Fraunces-Var.ttf', size, [144, 900, 0, 0])


def label_font(size):
    return font('Manrope-Var.ttf', size, [600])


def mono_font(size):
    return font('JetBrainsMono-Medium.ttf', size)


def wrap(draw, text, face, width):
    lines, line = [], ''
    for word in text.split():
        trial = (line + ' ' + word).strip()
        if draw.textlength(trial, font=face) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def fit_title(draw, title, width):
    """(size, lines) for the largest title size that wraps into TITLE_MAX_LINES with no word cut."""
    for size in range(TITLE_PX[0], TITLE_PX[1] - 1, -2):
        face = title_font(size)
        lines = wrap(draw, title, face, width)
        if len(lines) <= TITLE_MAX_LINES and all(draw.textlength(l, font=face) <= width for l in lines):
            return size, lines
    raise ValueError('the pin title does not fit %d lines at %dpx, shorten it' % (TITLE_MAX_LINES, TITLE_PX[1]))


def fit_number(draw, number, width):
    for size in range(NUMBER_PX[0], NUMBER_PX[1] - 1, -5):
        if draw.textlength(number, font=number_font(size)) <= width:
            return size
    raise ValueError('the pin number does not fit at %dpx, shorten it' % NUMBER_PX[1])


def luminance(rgb):
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def pixels_of(image):
    raw = image.convert('RGB').tobytes()
    return [tuple(raw[i:i + 3]) for i in range(0, len(raw), 3)]


def brightest(image, box):
    """The brightest background colour inside a box, by the 95th percentile of luminance."""
    w, h = max(1, box[2] - box[0]), max(1, box[3] - box[1])
    region = image.crop(box).convert('RGB').resize((64, max(1, round(64 * h / w))))
    pixels = sorted(pixels_of(region), key=luminance)
    return pixels[max(0, int(len(pixels) * 0.95) - 1)] if pixels else DEEP_NIGHT


def hero_layer(hero, crop, height):
    """The story's art, cropped to the hero band and cover-fit, never stretched."""
    from PIL import Image
    with Image.open(hero) as opened:
        art = opened.convert('RGB')
    if crop:
        x0, y0, x1, y1 = crop
        if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
            raise ValueError('--crop is x0,y0,x1,y1 as fractions of the hero image')
        art = art.crop((round(x0 * art.width), round(y0 * art.height), round(x1 * art.width), round(y1 * art.height)))
    width = PIN_SIZE[0]
    scale = max(width / art.width, height / art.height)
    cover = art.resize((max(width, round(art.width * scale)), max(height, round(art.height * scale))), Image.LANCZOS)
    left, top = (cover.width - width) // 2, (cover.height - height) // 3  # keep the upper part, where art sits
    return cover.crop((left, top, left + width, top + height))


def compose(hero, title, out, number=None, number_label=None, kicker=None, crop=None):
    """Write the designed cover pin and return the layout it checked."""
    from PIL import Image, ImageDraw
    title = ' '.join((title or '').split())
    if not title or len(title) > TITLE_MAX_CHARS:
        raise ValueError('the pin title is 1 to %d characters' % TITLE_MAX_CHARS)
    for text in (title, number or '', number_label or '', kicker or ''):
        if any(mark in text for mark in ('—', '–', ';', ':')):
            raise ValueError('no dash, colon or semicolon on a pin: %r' % text)
    width, height = PIN_SIZE
    text_width = width - 2 * MARGIN
    canvas = Image.new('RGB', PIN_SIZE, DEEP_NIGHT)
    draw = ImageDraw.Draw(canvas)

    # Measure the text block, bottom up, so the art gets every pixel the words don't need.
    size, lines = fit_title(draw, title, text_width)
    line_gap = round(size * 1.08)
    title_h = line_gap * len(lines)
    number_size = fit_number(draw, number, text_width) if number else 0
    number_h = round(number_size * 1.04)  # Fraunces figures and the comma tail need the room
    label_size = 34
    label_lines = wrap(draw, number_label, label_font(label_size), text_width) if number_label else []
    if len(label_lines) > 2:
        raise ValueError('the number label wraps past two lines, shorten it')
    block = (title_h + (number_h + 18 if number else 0)
             + (len(label_lines) * 44 + 10 if label_lines else 0) + 40)
    block_top = height - BOTTOM_SAFE - block
    if block_top < height * 0.38:
        raise ValueError('the words take more than 62 percent of the pin, the art must lead')

    # The art fills down to just past the top of the text block, then fades into deep night.
    hero_h = min(height, block_top + 260)
    canvas.paste(hero_layer(hero, crop, hero_h), (0, 0))
    fade_from = max(0, block_top - 280)
    shade = Image.new('L', PIN_SIZE, 0)
    shade_draw = ImageDraw.Draw(shade)
    for y in range(fade_from, height):
        t = min(1.0, (y - fade_from) / max(1, block_top + 10 - fade_from))
        shade_draw.line([(0, y), (width, y)], fill=round(255 * (t ** 1.6)))
    if kicker:  # a soft scrim under the kicker
        for y in range(0, 170):
            shade_draw.line([(0, y), (width, y)], fill=round(170 * (1 - y / 170)))
    canvas = Image.composite(Image.new('RGB', PIN_SIZE, DEEP_NIGHT), canvas, shade)
    draw = ImageDraw.Draw(canvas)

    # Contrast is measured on what is actually behind the title, then held.
    y = block_top + 20
    title_box = (MARGIN, y, width - MARGIN, y + title_h)
    ratio = contrast(SNOW, brightest(canvas, title_box))
    if ratio < MIN_CONTRAST:
        raise ValueError('the title has %.1f:1 contrast over the art, below %.1f:1' % (ratio, MIN_CONTRAST))

    for line in lines:
        draw.text((MARGIN, y), line, font=title_font(size), fill=SNOW)
        y += line_gap
    number_box = None
    if number:
        y += 18
        number_box = (MARGIN, y, width - MARGIN, y + number_h)
        draw.text((MARGIN - 4, y - round(number_size * 0.14)), number, font=number_font(number_size), fill=FLAG_GOLD)
        y += number_h
    for line in label_lines:
        y += 4
        draw.text((MARGIN, y), line, font=label_font(label_size), fill=LABEL)
        y += 40
    if kicker:
        draw.text((MARGIN, 58), kicker.upper(), font=mono_font(26), fill=FLAG_GOLD)

    # The mark: a small four-point star and the domain, centred in the bottom safe zone.
    mark = 'alaskaaihq.com'
    face = mono_font(26)
    mark_w = draw.textlength(mark, font=face)
    x0 = (width - mark_w - 30) / 2
    cy = height - 58
    star = [(x0 + 9, cy - 11), (x0 + 12, cy - 3), (x0 + 20, cy), (x0 + 12, cy + 3), (x0 + 9, cy + 11),
            (x0 + 6, cy + 3), (x0 - 2, cy), (x0 + 6, cy - 3)]
    draw.polygon(star, fill=FLAG_GOLD)
    draw.text((x0 + 30, cy), mark, font=face, fill=MARK_GREY, anchor='lm')

    feed = size * FEED_WIDTH / width
    if feed < MIN_FEED_TITLE_PX:
        raise ValueError('the title reads %.0fpx in the feed, under %dpx' % (feed, MIN_FEED_TITLE_PX))
    target = Path(out)
    target.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(target, 'JPEG', quality=QUALITY, optimize=True, progressive=True, comment=PIN_DESIGN_MARK)
    return {'pin': str(target), 'size': list(PIN_SIZE), 'title_px': size, 'title_lines': lines,
            'title_px_in_feed': round(feed, 1), 'title_contrast': round(ratio, 1),
            'number_px': number_size or None, 'art_height': hero_h, 'text_top': block_top,
            'title_box': list(title_box), 'number_box': list(number_box) if number_box else None}


def make_pin(source, target):
    """A deck slide, whole and uncropped, over a blurred, darkened copy of itself."""
    from PIL import Image, ImageFilter
    width, height = PIN_SIZE
    with Image.open(source) as opened:
        slide = opened.convert('RGB')
    scale = max(width / slide.width, height / slide.height)
    cover = slide.resize((round(slide.width * scale), round(slide.height * scale)), Image.LANCZOS)
    left, top = (cover.width - width) // 2, (cover.height - height) // 2
    backdrop = cover.crop((left, top, left + width, top + height)).filter(ImageFilter.GaussianBlur(BLUR_RADIUS))
    backdrop = Image.blend(backdrop, Image.new('RGB', PIN_SIZE, DEEP_NIGHT), SHADE)
    fit = min(width / slide.width, height / slide.height)
    front = slide.resize((round(slide.width * fit), round(slide.height * fit)), Image.LANCZOS)
    backdrop.paste(front, ((width - front.width) // 2, (height - front.height) // 2))
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    backdrop.save(target, 'JPEG', quality=QUALITY, optimize=True, progressive=True)
    return target


def build(slides, out, first=1):
    written = []
    for index, source in enumerate(slides, first):
        written.append(str(make_pin(source, Path(out) / ('pin-%02d.jpg' % index))))
    return written


def self_test():
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as root:
        source = Path(root) / 'slide.png'
        Image.new('RGB', (1080, 1350), (200, 160, 40)).save(source)
        pins = build([source, source], Path(root) / 'pins', first=2)
        assert [Path(p).name for p in pins] == ['pin-02.jpg', 'pin-03.jpg'], pins
        with Image.open(pins[0]) as pin:
            assert pin.size == PIN_SIZE, pin.size
            centre, edge = pin.getpixel((500, 750)), pin.getpixel((500, 20))
        assert abs(centre[0] - 200) < 8 and abs(centre[2] - 40) < 8, centre
        assert edge[0] < 120, edge
        assert PIN_DESIGN_MARK not in Path(pins[0]).read_bytes()  # a slide pin is never a designed cover

        # A busy, bright hero: the hardest case for the title.
        hero = Path(root) / 'hero.png'
        art = Image.new('RGB', (1600, 1200), (235, 240, 250))
        paint = ImageDraw.Draw(art)
        for i in range(0, 1600, 80):
            paint.rectangle([i, 300, i + 40, 1200], fill=(255, 210, 90) if i % 160 else (90, 140, 220))
        art.save(hero)
        out = Path(root) / 'pin-01.jpg'
        layout = compose(hero, 'Alaska Medicaid travel approvals go to AI first', out,
                         number='77,540', number_label='travel authorizations in one year',
                         kicker='Alaska Medicaid', crop=(0, 0, 1, 1))
        assert PIN_DESIGN_MARK in out.read_bytes()[:256 * 1024]
        with Image.open(out) as pin:
            assert pin.size == PIN_SIZE and pin.format == 'JPEG', pin.size
            feed = pin.resize((FEED_WIDTH, round(FEED_WIDTH * 1.5)))
            # Seen at feed size, the title's glyphs are snow on deep night: real contrast.
            x0, y0, x1, y1 = [round(v * FEED_WIDTH / PIN_SIZE[0]) for v in layout['title_box']]
            pixels = sorted(pixels_of(feed.crop((x0, y0, x1, y1))), key=luminance)
            dark, light = pixels[len(pixels) // 10], pixels[-max(1, len(pixels) // 50)]
            assert contrast(dark, light) >= 7, (dark, light)
            art_band = pixels_of(pin.crop((0, 150, 1000, 450)).resize((100, 30)))
            assert sum(map(luminance, art_band)) / len(art_band) > 0.3  # the art leads, not buried in shade
        assert layout['title_px_in_feed'] >= MIN_FEED_TITLE_PX, layout
        assert layout['title_contrast'] >= MIN_CONTRAST, layout
        assert 1 <= len(layout['title_lines']) <= TITLE_MAX_LINES, layout
        assert MARGIN <= layout['title_box'][0] and layout['title_box'][2] <= PIN_SIZE[0] - MARGIN
        assert layout['number_box'][3] < PIN_SIZE[1] - BOTTOM_SAFE, layout
        assert layout['text_top'] >= PIN_SIZE[1] * 0.38, layout
        # No number, no kicker, the longest title allowed: still one pin that fits.
        compose(hero, 'Alaska data centers on the North Slope and the lease nobody voted on', Path(root) / 'plain.jpg')
        for bad in ({'title': 'x' * 71}, {'title': 'Alaska AI: the plan'}, {'title': 'Alaska AI — now'},
                    {'title': 'Alaska ' + 'supercalifragilisticexpialidocious ' * 3},
                    {'title': 'Alaska data centers', 'number': '1,234,567,890,123'},
                    {'title': 'Alaska data centers', 'number': '9', 'number_label': 'word ' * 40}):
            try:
                compose(hero, out=Path(root) / 'bad.jpg', **bad)
            except ValueError:
                continue
            raise AssertionError('compose accepted %r' % bad)
    print('pinterest_pins self-test OK')
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['compose']:
        parser = argparse.ArgumentParser(description='Compose the designed 1000x1500 Alaska pin cover.')
        parser.add_argument('--hero', required=True, help="the story's own art or map")
        parser.add_argument('--crop', help='x0,y0,x1,y1 fractions of the hero to use, to lead with the art')
        parser.add_argument('--title', required=True, help='the keyword title, Alaska first, at most 70 characters')
        parser.add_argument('--number', help="the story's hard number, as it reads (77,540 or $47,642.93)")
        parser.add_argument('--number-label', help='what the number counts, one short line')
        parser.add_argument('--kicker', help='a short subject line at the top')
        parser.add_argument('--out', required=True, help='the pin file, pin-01.jpg')
        args = parser.parse_args(argv[1:])
        crop = tuple(float(v) for v in args.crop.split(',')) if args.crop else None
        if crop is not None and len(crop) != 4:
            parser.error('--crop takes four fractions')
        print(json.dumps(compose(args.hero, args.title, args.out, args.number, args.number_label,
                                 args.kicker, crop), indent=1))
        return 0
    parser = argparse.ArgumentParser(description='Make 1000x1500 Pinterest pins from deck slides.')
    parser.add_argument('--out', help='directory for pin-NN.jpg')
    parser.add_argument('--first', type=int, default=1,
                        help='number of the first pin written (2 after a designed cover)')
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('slides', nargs='*')
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.out or not args.slides:
        parser.error('--out and at least one slide are required')
    print(json.dumps(build(args.slides, args.out, args.first), indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
