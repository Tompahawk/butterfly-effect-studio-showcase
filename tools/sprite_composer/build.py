#!/usr/bin/env python3
"""Optional external utility: numbered overlays + one fixed hex -> one sprite strip.

Missing inputs are filled with defaults; invalid/corrupt images are reported.
"""
import argparse
from pathlib import Path
import re
from PIL import Image

MIN_RANKS = 6
DEFAULT_SIZE = (128, 128)


def build(name: str, root: Path) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
        raise ValueError("-n must use letters, digits, underscore or hyphen")
    input_dir = root / "input"
    frames_dir = input_dir / "frames"
    candidates = [input_dir / "back.png", frames_dir / "back.png", root / "def_pack.png"]
    background_path = next((p for p in candidates if p.is_file()), None)
    if background_path is None:
        # A valid release bundles def_pack.png. This makes even a copied script resilient.
        print("WARNING: def_pack.png missing; using a transparent 128x128 background")
        background = Image.new("RGBA", DEFAULT_SIZE, (0, 0, 0, 0))
    else:
        with Image.open(background_path) as im:
            background = im.convert("RGBA")
        if background_path.name == 'def_pack.png':
            print("INFO: back.png absent; using def_pack.png")
    width, height = background.size
    if (width,height) != DEFAULT_SIZE:
        raise ValueError(f'Background must be exactly {DEFAULT_SIZE}; got {(width,height)}')

    # Only exact numbered PNGs are input frames; unrelated files are ignored.
    available = {}
    if frames_dir.is_dir():
        for path in frames_dir.iterdir():
            if path.is_file() and path.suffix.lower() == '.png' and path.stem.isdecimal():
                number = int(path.stem)
                if 1 <= number <= MIN_RANKS:
                    available[number] = path

    count = MIN_RANKS
    strip = Image.new('RGBA', (width * count, height * 2), (0, 0, 0, 0))
    fallback = None
    initial = available[min(available)] if available else None
    cached = {}
    substitutions = []
    for number in range(1, count + 1):
        if number in available:
            fallback = available[number]
        source = fallback or initial
        if source is None:
            foreground = Image.new('RGBA', (width, height), (0, 0, 0, 0))
            substitutions.append(f'{number}: background only')
        else:
            if source not in cached:
                with Image.open(source) as im:
                    if im.size != (width, height):
                        raise ValueError(f'{source.name} is {im.size}, expected {(width,height)}')
                    cached[source] = im.convert('RGBA')
            foreground = cached[source]
            if number not in available:
                substitutions.append(f'{number}: {source.name}')
        strip.paste(Image.alpha_composite(background, foreground), ((number - 1) * width, 0))

    # Second row: optional 128x128 RGBA role images; transparent means absent.
    for index, role in enumerate(('floor','wall','roof')):
        role_path = input_dir / f'{role}.png'
        if role_path.is_file():
            with Image.open(role_path) as im:
                if im.size != DEFAULT_SIZE:
                    raise ValueError(f'{role_path.name} must be {DEFAULT_SIZE}, got {im.size}')
                strip.paste(im.convert('RGBA'), (index * width, height))

    output_dir = root / 'result'
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / f'{name}_ranks.png'
    strip.save(output)
    print(f'Created {output}: {count} frames, {width}x{height} each')
    if substitutions:
        print('Filled missing frames: ' + ', '.join(substitutions))
    return output


def main():
    parser = argparse.ArgumentParser(description='Combine numbered frame PNGs with the shared 2D hex background.')
    parser.add_argument('-n', '--name', required=True, help='Output key, e.g. temple_city')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    try:
        build(args.name, args.root)
    except (ValueError, OSError) as exc:
        parser.exit(1, f'ERROR: {exc}\n')


if __name__ == '__main__':
    main()
