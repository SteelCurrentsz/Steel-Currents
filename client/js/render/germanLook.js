// The paint a German ship made for the game in Blender wears: weathered plating, worn teak
// and the streaks of rust and salt down her side (build/ships/weather.py), for krissShip's
// `look`. Multiply maps, like the Satsuma's (satsumaLook.js): her own paint shows through.
import * as THREE from '../../../vendor/three.module.js';
import { STEEL, WOOD, SIDE } from './germanLook.data.js';
import { tile } from './satsumaLook.js';

/** Her guns and gear, as krissShip's `paints`. */
export const GERMAN_GEAR = { steel: 0xa4a7a9, steelDark: 0x52585d, gun: 0x606a6e, gunDark: 0x515557, deckDark: 0x867d71 };

let made;
/** `{ steel, wood, side }`; null where there is no DOM to draw them in. `side` is laid once
 *  over the whole of her side (`span`), on whatever her model paints `sidePaint`. */
export function germanMaps() {
  if (made !== undefined) return made;
  if (typeof document === 'undefined' || typeof Image === 'undefined') return (made = null);
  const side = tile({ src: SIDE.src, metres: [1, 1] }, 1, THREE.ClampToEdgeWrapping);
  side.anisotropy = 8;
  return (made = {
    steel: tile(STEEL, 1, THREE.RepeatWrapping), wood: tile(WOOD, 1, THREE.RepeatWrapping), side, span: SIDE,
  });
}
