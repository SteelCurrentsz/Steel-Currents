// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Iowa (BB-61), as she ran in the summer of 1945. Nine 16-inch in three triples,
// twenty 5-inch/38 in ten twins, nineteen quadruple Bofors (one goes round on No.3's
// roof) and fifty-two Oerlikons, two funnels, two catapults and the crane at her stern.
//
// Her hull is off the Navy's own booklet of general plans for her class and her upperworks are
// traced off the owner's pictures of her, all modelled in Blender (build/ships/), cut for the game by
// build/prepare-iowa-hull.mjs, and are put together by krissShip.js with her armour and
// her insides.
import * as D from './iowaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'iowa', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her skegs stand down where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-80, 70], deck: 3.7, foot: -4.6, inset: 0.5, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const iowaSurfaceY = SHIP.surfaceY;
export const buildIowaModel = () => SHIP.build();
export const iowaParts = SHIP.parts;
