# /// script
# requires-python = ">=3.11,<3.15"
# dependencies = ["opencv-contrib-python-headless==4.13.0.92", "pillow>=11"]
# ///
"""Run `uv run scripts/export.py` from the project root to rebuild the downloads."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import urllib.request

import cv2
import numpy as np
from PIL import Image, ImageOps

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--missing', action='store_true', help='Export only incomplete wallpaper sets.')
args = parser.parse_args()

model = Path('.cache/FSRCNN_x3.pb')
model.parent.mkdir(exist_ok=True)
if not model.exists():
    urllib.request.urlretrieve(
        'https://raw.githubusercontent.com/Saafke/FSRCNN_Tensorflow/master/models/FSRCNN_x3.pb', model
    )
if sha256(model.read_bytes()).hexdigest() != 'efd38655a815908c6c8954db6052f128e76a735f1de657894c477d0dc0b64481':
    raise ValueError('The FSRCNN model checksum does not match.')

cv2.setNumThreads(8)
network = cv2.dnn_superres.DnnSuperResImpl_create()
network.readModel(str(model))
network.setModel('fsrcnn', 3)
plates = Path('artworks/romance')
masters = [Path('artworks/tokyo-night'), Path('artworks/gruvbox'), Path('artworks/rose-pine'), Path('artworks/github-dark'), Path('artworks/github-light'), Path('artworks/ayu-dark'), Path('artworks/ayu-mirage'), Path('artworks/ayu-light'), Path('artworks/romakase'), Path('artworks/romakase-light'), Path('artworks/sakura'), Path('artworks/aura'), Path('artworks/omarchy'), Path('artworks/kaiju'), Path('artworks/medusa'), Path('artworks/coffee'), Path('artworks/coffee-day'), Path('artworks/elysian'), Path('artworks/catppuccin'), Path('artworks/dunes'), Path('artworks/dunes-day'), Path('artworks/gruvbox-v3'), Path('artworks/geiger'), Path('artworks/gameboy')]


def upscale(source):
    # Overlap adjacent strips so the model sees detail across each seam.
    pixels = np.array(source.convert('RGB'))[:, :, ::-1]
    height, width = pixels.shape[:2]
    output = np.empty((height * 3, width * 3, 3), dtype=np.uint8)
    for start in range(0, height, 192):
        stop = min(start + 192, height)
        top = max(0, start - 12)
        strip = network.upsample(pixels[top:stop + 12])
        output[start*3:stop*3] = strip[(start-top)*3:(stop-top)*3]
    return Image.fromarray(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))


def portrait(desktop, work):
    # Wide subjects need a taller canvas. Continue the sky and ground outside the image.
    width = round(desktop.width * work.get('portraitWidth', 0) / 100) or 1620
    left = round(desktop.width * work['focus'] / 100) - width // 2
    crop = desktop.crop((left, 0, left + width, desktop.height))
    if width == 1620:
        return crop
    height = round(desktop.height * 1620 / width)
    art = np.array(crop.resize((1620, height), Image.Resampling.LANCZOS))
    top = (3456 - height) // 2
    bottom = 3456 - height - top
    if work['id'] in ('mothlight', 'starlane', 'windglass'):
        # Continue the sky or water from a clear area of the original photograph.
        # Keep the wings, fins and car at the same scale on both axes.
        if work['id'] == 'starlane':
            top = 3456 - height
            field = desktop.crop((left, 0, left + width, 720))
        elif work['id'] == 'mothlight':
            top = 920
            field = desktop.crop((0, 0, 1640, 1840))
        else:
            field = desktop.crop((3840, 0, 6144, 3456))
        bottom = 3456 - height - top
        canvas = np.empty((3456, 1620, 3), dtype=np.uint8)
        edge = min(244, top // 2)
        border = np.array(field.resize((1620, top + bottom + 2 * edge), Image.Resampling.LANCZOS))
        canvas[:top] = border[:top]
        fade = np.sin(np.linspace(0, np.pi / 2, edge))[:, None, None] ** 2
        art[:edge] = art[:edge] * fade + border[top:top + edge] * (1 - fade)
        if bottom:
            canvas[-bottom:] = border[-bottom:]
            art[-edge:] = art[-edge:] * (1 - fade) + border[-bottom - edge:-bottom] * fade
        canvas[top:top + height] = art
    elif work['id'] in ('dingwei', 'kilnfire'):
        # Taper the black lacquer edges into the surrounding negative space.
        canvas = np.zeros((3456, 1620, 3), dtype=np.uint8)
        edge = min(130, height // 9)
        fade = np.sin(np.linspace(0, np.pi / 2, edge))[:, None, None] ** 2
        art[:edge] = art[:edge] * fade
        art[-edge:] = art[-edge:] * fade[::-1]
        canvas[top:top + height] = art
    else:
        # Sample texture from the xuan paper, with a soft transition at the edges.
        canvas = np.empty((3456, 1620, 3), dtype=np.uint8)
        paper = np.array(desktop.crop((1081, 12, 1255, 116)))
        tile = np.concatenate((paper, paper[:, ::-1]), axis=1)
        tile = np.concatenate((tile, tile[::-1]), axis=0)
        canvas[:] = np.tile(tile, (17, 5, 1))[:3456, :1620]
        if work['id'] == 'firstspring':
            # The branch enters from the right just below the top margin.
            top = 390
            bottom = 3456 - height - top
        edge = round(height * .12)
        alpha = np.ones(height)
        if top:
            alpha[:edge] = np.sin(np.linspace(0, np.pi / 2, edge)) ** 2
        if bottom:
            alpha[-edge:] = np.sin(np.linspace(np.pi / 2, 0, edge)) ** 2
        field = canvas[top:top + height]
        alpha = alpha[:, None, None]
        field[:] = field * (1 - alpha) + art * alpha
    return Image.fromarray(canvas)


def export(work, destination):
    name = work['id']
    if args.missing and all(Path(path).is_file() for path in (
        destination / f'{name}-6k.jpg', destination / f'{name}-mobile.jpg',
        f'public/previews/{name}-mobile.webp', f'public/previews/{name}-small.webp',
    )):
        return
    if name == 'omarchy':
        # Both crops share the central carving. The phone crop includes more sky and water.
        with Image.open('artworks/omarchy.webp') as original:
            source = ImageOps.fit(original, (2048, 1152), Image.Resampling.LANCZOS)
            mobile = ImageOps.fit(original, (1620, 3456), Image.Resampling.LANCZOS)
        source.save('public/previews/omarchy.webp', quality=96, method=5)
        desktop = upscale(source)
    elif name == 'dot-hands':
        # The original dot grid needs one resample. A center crop loses both hands.
        original = Image.open('artworks/0-dot-hands.jpg').convert('RGB')
        desktop = ImageOps.fit(original, (6144, 3456), Image.Resampling.LANCZOS)
        source = ImageOps.fit(original, (2048, 1152), Image.Resampling.LANCZOS)
        source.save(f'public/previews/{name}.webp', lossless=True)
        mobile = Image.new('RGB', (1620, 3456), 'black')
        hands = ImageOps.fit(original, (1620, 1300), Image.Resampling.LANCZOS)
        mobile.paste(hands, (0, (mobile.height - hands.height) // 2))
    elif (plates / f'{name}.png').is_file():
        # Romance is pixel art with a desktop plate and a phone plate. Scale each cell with no filter.
        with Image.open(plates / f'{name}.png') as plate:
            desktop = plate.convert('RGB').resize((6144, 3456), Image.Resampling.NEAREST)
        with Image.open(plates / f'{name}-mobile.png') as plate:
            mobile = plate.convert('RGB').resize((1620, 3456), Image.Resampling.NEAREST)
        source = desktop.resize((2048, 1152), Image.Resampling.BOX)
        source.save(f'public/previews/{name}.webp', quality=96, method=5)
    elif master_path := next((folder / f'{name}.webp' for folder in masters if (folder / f'{name}.webp').is_file()), None):
        # These masters are already 6K. Use them without a second upscale.
        with Image.open(master_path) as master:
            desktop = master.convert('RGB')
        source = desktop.resize((2048, 1152), Image.Resampling.LANCZOS)
        source.save(f'public/previews/{name}.webp', quality=96, method=5)
        # A crop would cut a wordmark. Such a master has its own phone plate.
        plate = master_path.with_name(f'{name}-mobile.webp')
        mobile = Image.open(plate).convert('RGB') if plate.is_file() else portrait(desktop, work)
    else:
        source = Image.open(f'public/previews/{name}.webp')
        if source.size != (2048, 1152):
            raise ValueError(f'Expected a 2048 × 1152 source for {name}.')
        desktop = upscale(source)
        mobile = portrait(desktop, work)
    for size, image in [('6k', desktop), ('mobile', mobile)]:
        image.save(destination / f'{name}-{size}.jpg', quality=96, subsampling=0, optimize=True)
    mobile.resize((810, 1728), Image.Resampling.LANCZOS).save(f'public/previews/{name}-mobile.webp', quality=88)
    source.resize((544, 306), Image.Resampling.LANCZOS).save(f'public/previews/{name}-small.webp', quality=85)
    print(name, flush=True)


for scheme in json.loads(Path('src/collection.json').read_text()):
    # Release assets stay outside the Pages artifact to keep it under 1 GB.
    folder = Path('.cache/releases') / scheme['release'] if scheme.get('release') else Path('public/wallpapers')
    folder.mkdir(parents=True, exist_ok=True)
    for work in scheme['works']:
        export(work, folder)
