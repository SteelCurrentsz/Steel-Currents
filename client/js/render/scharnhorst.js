// DONOTREDO: the Scharnhorst is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// KMS Scharnhorst off KojfDiscord's model of her (CC BY 4.0, credited on the
// Credits screen), cut by build/prepare-scharnhorst2-hull.mjs: her three 28 cm
// triples, her four 15 cm twins and four shielded singles, her seven 10.5 cm
// twins, her flak and her two triple banks of tubes are the model's own. The
// 3.7 cm twins on her forward 15 cm turrets and on Bruno ride round with them
// (`turret` on their mounts in ships.js).
import * as D from './scharnhorst2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SCHARNHORST = krissShip({
  id: 'scharnhorst', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft Caesar's barbette to forward of Anton's, her armour
  // deck over it, and the barbettes of her three turrets.
  armour: { citadel: [-72, 68], deck: 2.6, foot: -2.4, inset: 0.5, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SCHARNHORST;
export const scharnhorstSurfaceY = SCHARNHORST.surfaceY;
export const buildScharnhorst = () => SCHARNHORST.build();
/** Every piece of her and where it sits, for the tests. */
export const scharnhorstParts = () => SCHARNHORST.parts();
