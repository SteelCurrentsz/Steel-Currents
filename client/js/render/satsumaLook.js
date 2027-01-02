// The Satsuma's look, worn by the G3, the N3 and the PT boat: her weathered
// plating and her worn teak, out of the Yamato's own pictures (see
// build/prepare-satsuma-look.mjs), in place of the plating and planking
// textures.js draws for every other ship.
//
// They are multiply maps like those (see unitGain there): brought to the same
// gain, so a ship keeps her own paint and gains the Yamato's weathering. Laid
// mirrored, so a tile cut out of a bigger picture shows no seam where it
// repeats. The pictures load in a moment after the page does; until then the
// tile is a plain one of unit gain, and a ship built in that moment takes
// them as soon as they come.
import * as THREE from '../../../vendor/three.module.js';
import { STEEL, WOOD } from './satsumaLook.data.js';
import { unitGain } from './textures.js';

/**
 * The Satsuma's grey and teak for a ship's guns and gear, as krissShip's
 * `paints`, for every ship worn in her colours (build/kriss-paints.mjs,
 * SATSUMA_PAINTS and inSatsuma).
 */
export const SATSUMA_GEAR = { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 };

const made = new Map();

/** Teak after a year at sea: holystoned and salted, most of its orange gone. `k` is how much. */
function bleach(g, w, h, k) {
  const img = g.getImageData(0, 0, w, h), d = img.data;
  for (let i = 0; i < d.length; i += 4) {
    const l = 0.299 * d[i] + 0.587 * d[i + 1] + 0.114 * d[i + 2];
    for (let c = 0; c < 3; c++) d[i + c] += (l - d[i + c]) * k;
  }
  g.putImageData(img, 0, 0);
}

function tile({ src, metres }, knee, grey = 0) {
  const c = document.createElement('canvas');
  c.width = 4; c.height = 4;
  const g = c.getContext('2d');
  g.fillStyle = '#e8e8e8';
  g.fillRect(0, 0, 4, 4);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = THREE.MirroredRepeatWrapping;
  t.wrapT = THREE.MirroredRepeatWrapping;
  t.repeat.set(1 / metres[0], 1 / metres[1]);
  t.anisotropy = 4;
  const img = new Image();
  img.onload = () => { img.onload = null;   // or the picture keeps the ship it was first drawn on
    const full = document.createElement('canvas');
    full.width = img.width; full.height = img.height;
    const fg = full.getContext('2d', { willReadFrequently: true });
    fg.drawImage(img, 0, 0);
    if (grey) bleach(fg, img.width, img.height, grey);
    unitGain(fg, img.width, 232, knee, img.height);
    // The stand-in may be on the card already, and its size there is fixed: a
    // picture of another size put into it is refused, and her steel stayed
    // plain. So it is let go of, and this goes up as a picture of its own.
    t.dispose();
    t.source = new THREE.Source(full);
    t.needsUpdate = true;
  };
  img.src = src;
  return t;
}

/**
 * Her plating and her teak, as `{ steel, wood }`; null where there is no DOM
 * to draw them in. `weathered`: every streak of rust and grime and every seam
 * of the pictures at its full strength, as they are on the Satsuma herself,
 * rather than softened over its lights to sit under another ship's paint.
 */
export function satsumaMaps({ weathered = false } = {}) {
  const key = weathered ? 'weathered' : 'soft';
  if (made.has(key)) return made.get(key);
  const knee = weathered ? 1 : 0.42;
  const maps = typeof document === 'undefined' || typeof Image === 'undefined' ? null : { steel: tile(STEEL, knee), wood: tile(WOOD, knee, 0.6) };
  made.set(key, maps);
  return maps;
}
