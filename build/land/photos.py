"""The ground's photographs, fetched from Poly Haven (CC0): turf, the floor of a
wood, rock and turned earth. The sand is ground.py's own, for its ripples.

  python build/land/photos.py <out>      then ground.py <out>, then pack.mjs

Each is brought to the colour the shader was matched to (land.js, MEAN), and
its height map's contrast evened out.
"""
import io, json, os, sys, urllib.request
import numpy as np
from PIL import Image
OUT = sys.argv[1]
PHOTOS = {
    'turf': ('forrest_ground_01', (91, 85, 52)),
    'litter': ('forest_leaves_02', (68, 56, 38)),
    'rock': ('rock_face_03', (107, 103, 92)),
    'earth': ('brown_mud_dry', (92, 77, 58)),
}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'texture-fetch/1.0'}), timeout=60).read()


os.makedirs(f'{OUT}/photo', exist_ok=True)
for layer, (name, mean) in PHOTOS.items():
    files = json.loads(get(f'https://api.polyhaven.com/files/{name}'))
    pic = lambda k: Image.open(io.BytesIO(get(files[k]['1k']['jpg']['url'])))
    c = np.asarray(pic('Diffuse').convert('RGB')).astype(np.float32)
    # Half its own spread of colour is left it: the game's light is a grey one.
    c = c.mean(-1, keepdims=True) * .4 + c * .6
    c *= np.float32(mean) / c.mean((0, 1))
    h = np.asarray(pic('Displacement').convert('L')).astype(np.float32)
    h = 128 + (h - h.mean()) * 46 / max(h.std(), 1)
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f'{OUT}/photo/{layer}.png')
    Image.fromarray(np.clip(h, 0, 255).astype(np.uint8)).save(f'{OUT}/photo/{layer}-h.png')
    print(layer, name)
