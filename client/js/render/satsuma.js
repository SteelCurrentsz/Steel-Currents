// IJN Satsuma: a "super Yamato", on the Yamato's own hull drawn bigger.
//
// The Design A-150 that was to follow the Yamatos was never built, and what
// is known of her is guesswork: around 90,000 tonnes at deep load against the
// Yamato's 72,000, on a hull of the Yamato's own form. So the Satsuma is the
// Yamato's hull -- the owner's model of her, as yamato.js draws it -- scaled
// alike in every direction, keeping her lines exactly: a hull a quarter again
// as heavy, at the same block and the same proportions, is the cube root of
// 1.25 (about 1.076) bigger each way. That makes her
//
//   283 m over all  (Yamato 263 m)
//    41.9 m beam    (Yamato 38.9 m)
//    11.2 m draught (Yamato 10.4 m)
//
// Only her hull for now: her tower, funnel and mainmast with it, as the
// Yamato's are, but none of the Yamato's guns.
import { buildYamato, LOA as YAMATO_LOA, BEAM as YAMATO_BEAM } from './yamato.js';

/** How much bigger than the Yamato she is drawn, every way. */
export const SATSUMA_SCALE = 283 / 263;
export const LOA = YAMATO_LOA * SATSUMA_SCALE;
export const BEAM = YAMATO_BEAM * SATSUMA_SCALE;
export const DRAUGHT = 10.4 * SATSUMA_SCALE;

/** Her hull, alone: the Yamato's, every mounting of hers taken off, scaled up. */
export function buildSatsumaHull() {
  const ship = buildYamato();
  const g = ship.group;
  const off = [];
  g.traverse((o) => { if (o !== g && o.userData && o.userData.mounting) off.push(o); });
  for (const o of off) o.removeFromParent();
  // y = 0 is her waterline; scaling about it sinks her keel to her own draught.
  g.scale.setScalar(SATSUMA_SCALE);
  g.userData.classId = 'satsuma';
  return { group: g, length: LOA, beam: BEAM, draught: DRAUGHT };
}
