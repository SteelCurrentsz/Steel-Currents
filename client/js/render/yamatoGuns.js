// The Satsuma's light guns on another ship's seats: the Yamato's own 12.7 cm
// Type 89 twin in its shielded gunhouse, and her open 25 mm Type 96 triple,
// every face of them with its own picture, as her model draws them (the
// Satsuma carries the Yamato's; see build/prepare-yamato-guns.mjs). The Ise
// and the Hyuga carry the same two guns, so they are drawn in these, each on
// the seat the ship's own model cut for hers (`own.light`, see krissShip.js).
import * as THREE from '../../../vendor/three.module.js';
import * as S from './yamatoGuns.data.js';
import { skinOf } from './skin.js';
import { arm } from './mounts.js';

const SKIN = skinOf(S);
const G = Object.fromEntries(S.GROUPS.map((g) => [g.key, g]));
/** The frame they are drawn in: their own, the seat each stands on (dressSkin moves nothing). */
const OWN = { scale: 1, frame: () => null, has: (k) => SKIN.has(k), meshes: (k) => SKIN.meshes(k), ready: () => SKIN.ready() };

/** The Yamato's mounting `key` ('ha' or 'triple') on `seat`, trained to her stowed bearing. */
export function yamatoGun(g, key, seat, rest) {
  const m = new THREE.Group();
  m.position.set(seat.x, seat.y, seat.z);
  m.rotation.y = rest;
  m.userData.skin = OWN;
  m.userData.skinKey = key;
  // Its barrels are the gunhouse's own faces, and stand as the model draws
  // them; the cradle carries where they fire from.
  arm(m, m, G[key].muzzles);
  g.add(m);
  return m;
}

/**
 * An `own.light` for krissShip: her 25 mm triples drawn as the Satsuma's;
 * anything else her own model's -- her 12.7 cm (the Ise class's open twins
 * behind a shield, not the Yamato's enclosed gunhouse) and her 25 mm twins
 * and singles, which the Yamato's model has none of.
 */
export function satsumaGuns(g, battery, spec, ctx, seat) {
  if (!seat || spec.turret) return null;
  const rest = ctx.stowed(spec);
  if (battery.caliber === 25 && /triple/.test(battery.name)) return yamatoGun(g, 'triple', seat, rest);
  return null;
}

/** Once their pictures have come in. */
export const yamatoGunsReady = () => SKIN.ready();
