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


def export(work, destination):
    name = work['id']
    if args.missing and all(Path(path).is_file() for path in (
        destination / f'{name}-6k.jpg', destination / f'{name}-mobile.jpg',
        f'public/previews/{name}-mobile.webp', f'public/previews/{name}-small.webp',
    )):
        return
    if name == 'dot-hands':
        # The original dot grid needs one resample. A center crop loses both hands.
        original = Image.open('artworks/0-dot-hands.jpg').convert('RGB')
        desktop = ImageOps.fit(original, (6144, 3456), Image.Resampling.LANCZOS)
        source = ImageOps.fit(original, (2048, 1152), Image.Resampling.LANCZOS)
        source.save(f'public/previews/{name}.webp', lossless=True)
        mobile = Image.new('RGB', (1620, 3456), 'black')
        hands = ImageOps.fit(original, (1620, 1300), Image.Resampling.LANCZOS)
        mobile.paste(hands, (0, (mobile.height - hands.height) // 2))
    else:
        source = Image.open(f'public/previews/{name}.webp')
        if source.size != (2048, 1152):
            raise ValueError(f'Expected a 2048 × 1152 source for {name}.')
        desktop = upscale(source)
        left = round(desktop.width * work['focus'] / 100) - 810
        mobile = desktop.crop((left, 0, left + 1620, desktop.height))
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
