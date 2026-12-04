// The Satsuma's look, for the ships built afresh off a reference model rather
// than cut from one of their own (the G3, the N3, the PT boat): her weathered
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

let maps;

function tile({ src, metres }) {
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
  img.onload = () => {
    const full = document.createElement('canvas');
    full.width = img.width; full.height = img.height;
    const fg = full.getContext('2d', { willReadFrequently: true });
    fg.drawImage(img, 0, 0);
    unitGain(fg, img.width, 232, 0.42, img.height);
    t.image = full;
    t.needsUpdate = true;
  };
  img.src = src;
  return t;
}

/** Her plating and her teak, as `{ steel, wood }`; null where there is no DOM to draw them in. */
export function satsumaMaps() {
  if (maps !== undefined) return maps;
  maps = typeof document === 'undefined' || typeof Image === 'undefined' ? null : { steel: tile(STEEL), wood: tile(WOOD) };
  return maps;
}
