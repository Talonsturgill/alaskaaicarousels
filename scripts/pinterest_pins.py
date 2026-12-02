#!/usr/bin/env python3
"""Pinterest pins for the daily deck (owner, December 2nd, 2026).

Pinterest's own guide asks for vertical 2:3 pins, for example 1000 x 1500 pixels
(create.pinterest.com/fundamentals, read December 2nd, 2026). The deck's feed slides are 4:5.
This makes one 1000 x 1500 JPEG per slide: the whole slide, scaled and never cropped, over a
blurred and darkened copy of itself, the same treatment the deck Reel uses for its 9:16 frame.
No new artwork and no new text.

    python3 scripts/pinterest_pins.py --out runs/<date>/pinterest slide-01.jpg slide-02.jpg ...
    python3 scripts/pinterest_pins.py --self-test

Prints a JSON list of the pins it wrote, in slide order.
"""
import argparse
import json
from pathlib import Path
import sys
import tempfile

PIN_SIZE = (1000, 1500)
DEEP_NIGHT = (2, 6, 15)  # config/brand.yaml deep_night #02060F
BLUR_RADIUS = 36
SHADE = 0.55             # how far the blurred backdrop is pulled toward deep night
QUALITY = 90


def make_pin(source, target):
    from PIL import Image, ImageFilter
    width, height = PIN_SIZE
    with Image.open(source) as opened:
        slide = opened.convert('RGB')
    # Backdrop: cover the pin, blur, pull toward the brand's deep night.
    scale = max(width / slide.width, height / slide.height)
    cover = slide.resize((round(slide.width * scale), round(slide.height * scale)), Image.LANCZOS)
    left, top = (cover.width - width) // 2, (cover.height - height) // 2
    backdrop = cover.crop((left, top, left + width, top + height)).filter(ImageFilter.GaussianBlur(BLUR_RADIUS))
    backdrop = Image.blend(backdrop, Image.new('RGB', PIN_SIZE, DEEP_NIGHT), SHADE)
    # Foreground: the whole slide, fit inside the pin, centred.
    fit = min(width / slide.width, height / slide.height)
    front = slide.resize((round(slide.width * fit), round(slide.height * fit)), Image.LANCZOS)
    backdrop.paste(front, ((width - front.width) // 2, (height - front.height) // 2))
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    backdrop.save(target, 'JPEG', quality=QUALITY, optimize=True, progressive=True)
    return target


def build(slides, out):
    written = []
    for index, source in enumerate(slides, 1):
        written.append(str(make_pin(source, Path(out) / ('pin-%02d.jpg' % index))))
    return written


def self_test():
    from PIL import Image
    with tempfile.TemporaryDirectory() as root:
        source = Path(root) / 'slide.png'
        Image.new('RGB', (1080, 1350), (200, 160, 40)).save(source)
        pins = build([source, source], Path(root) / 'pins')
        assert [Path(p).name for p in pins] == ['pin-01.jpg', 'pin-02.jpg'], pins
        with Image.open(pins[0]) as pin:
            assert pin.size == PIN_SIZE, pin.size
            centre = pin.getpixel((500, 750))
            edge = pin.getpixel((500, 20))
        assert abs(centre[0] - 200) < 8 and abs(centre[2] - 40) < 8, centre  # the slide, untouched
        assert edge[0] < 120, edge  # the shaded backdrop above the slide
    print('pinterest_pins self-test OK')
    return 0


def main():
    parser = argparse.ArgumentParser(description='Make 1000x1500 Pinterest pins from deck slides.')
    parser.add_argument('--out', help='directory for pin-NN.jpg')
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('slides', nargs='*')
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.out or not args.slides:
        parser.error('--out and at least one slide are required')
    print(json.dumps(build(args.slides, args.out), indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
