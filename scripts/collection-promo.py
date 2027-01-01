"""Create a silent, still-only 4K reel under 30 seconds.

Run `uv run scripts/collection-promo.py` from the gallery directory.
The script uses FFmpeg and the installed Manrope font package.
"""
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=11", "fonttools[woff]>=4.55"]
# ///
import argparse
import json
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ORDER = [
    'Gruvbox', 'Amber Console', 'Ayu Dark', 'Solarized', 'Evergreen Dark', 'Medusa', 'Elysian', 'Dunes', 'Gruvbox v3', 'Geiger', 'Gameboy', 'Coffee', 'Everforest', 'Romakase', 'Trollsk', 'Zenburn',
    'Kanagawa Dragon', 'Nord', 'One Dark', 'GitHub Dark', 'Darcula', 'Vantablack',
    'Monokai', 'Sakura', 'Romance', 'Aura', 'Tokyo Night', 'Kaiju', 'SynthWave ’84', 'Dracula', 'Palenight', 'Catppuccin',
    'Lupine', 'Romakase Light', 'Tokyo Night Day', 'Catppuccin Latte', 'Light Owl', 'Coffee Day', 'Dunes Day', 'One Light',
    'GitHub Light', 'White', 'Material Lighter', 'Ayu Light', 'Solarized Light',
    'Gruvbox Light', 'Everforest Light', 'Evergreen Light', 'Dayfox', 'PaperColor Light',
    'Kanagawa Lotus', 'Flexoki', 'Rosé Pine Dawn', 'Ayu Mirage',
    'Horizon', 'Rosé Pine', 'Night Owl', 'Material Ocean', 'Poimandres',
    'Fire Goat Dark', 'Fire Goat Light', 'Ethereal Light', 'Ethereal Dark', 'Omarchy',
]
WIDTH, HEIGHT = 3840, 2160
TILE_W, TILE_H, GAP = 1728, 972, 16
LEFT = (WIDTH - 2 * TILE_W - GAP) // 2
TOP = HEIGHT - 2 * TILE_H - GAP - 46


def font_file(directory):
    font = TTFont('node_modules/@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2')
    font.flavor = None
    path = directory / 'Manrope.ttf'
    font.save(path)
    return path


def face(path, size, weight):
    font = ImageFont.truetype(str(path), size)
    font.set_variation_by_axes([weight])
    return font


def compose(group, number, fonts):
    canvas = Image.new('RGB', (WIDTH, HEIGHT), '#101010')
    draw = ImageDraw.Draw(canvas)
    brand, title, counter = fonts
    cy = TOP // 2 + 4
    draw.text((LEFT, cy), 'Pristine', font=brand, anchor='lm', fill='#ffffff')
    draw.text((WIDTH // 2, cy), group['name'], font=title, anchor='mm', fill='#ffffff')
    draw.text((WIDTH - LEFT, cy), f'{number:02}  /  {len(ORDER)}', font=counter, anchor='rm', fill='#e7e7e5')
    # Render the five palette chips at double size for smooth edges.
    swatches = Image.new('RGBA', (432, 110))
    dots = ImageDraw.Draw(swatches)
    for i, color in enumerate(group['colors']):
        x = 9 + 81 * i
        dots.ellipse((x, 9, x + 92, 101), fill=color, outline='#ffffff40', width=2)
    swatches = swatches.resize((216, 55), Image.Resampling.LANCZOS)
    canvas.paste(swatches, (WIDTH - LEFT - 436, cy - 27), swatches)
    for i, scene in enumerate(group['works']):
        with Image.open(f"public/previews/{scene['id']}.webp") as art:
            assert art.width >= TILE_W and art.height >= TILE_H
            tile = art.resize((TILE_W, TILE_H), Image.Resampling.LANCZOS)
        x = LEFT + (i % 2) * (TILE_W + GAP)
        y = TOP + (i // 2) * (TILE_H + GAP)
        canvas.paste(tile, (x, y))
    return canvas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path.home() / 'Videos/Pristine-Collection-4K.mp4')
    parser.add_argument('--proof', type=Path)
    args = parser.parse_args()
    # The reel uses only the four main scenes from each scheme.
    groups = {g['name']: {**g, 'works': g['works'][:4]} for g in json.loads(Path('src/collection.json').read_text())}
    assert set(ORDER) == groups.keys() and len(groups) == len(ORDER)
    frames = min(30, 900 // len(ORDER))
    assert all(len(g['works']) == 4 for g in groups.values())
    assert len({w['id'] for g in groups.values() for w in g['works']}) == 4 * len(ORDER)
    if args.out.exists():
        parser.error(f'{args.out} already exists.')
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        folder = Path(tmp)
        font = font_file(folder)
        fonts = face(font, 61, 800), face(font, 83, 730), face(font, 45, 580)
        if args.proof:
            args.proof.mkdir(exist_ok=True, parents=True)
        for i, name in enumerate(ORDER, 1):
            frame = compose(groups[name], i, fonts)
            frame.save(folder / f'{i:02}.png', compress_level=1)
            if args.proof:
                frame.resize((960, 540), Image.Resampling.LANCZOS).save(args.proof / f'{i:02}.png')
        render = folder / 'reel.mp4'
        run(['ffmpeg', '-loglevel', 'error', '-framerate', f'30/{frames}', '-start_number', '1',
             '-i', folder / '%02d.png', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,fps=30',
             '-c:v', 'libx264', '-threads', '8', '-preset', 'fast', '-crf', '14', '-g', str(frames),
             '-keyint_min', str(frames), '-sc_threshold', '0', '-colorspace', 'bt709', '-color_trc', 'bt709',
             '-color_primaries', 'bt709', '-movflags', '+faststart', '-an', '-metadata',
             f'title=Pristine | {4 * len(ORDER)} wallpapers in {len(ORDER)} color schemes', render], check=True)
        render.rename(args.out)


if __name__ == '__main__':
    main()
