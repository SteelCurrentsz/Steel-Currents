// (Remodeled) Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Sevastopol, the second heavy cruiser of the Soviet Union's Project 69, laid down at Nikolayev
// in 1939 and never launched. Nine 305 mm in three triples, eight 152 mm in four twins, twelve
// 100 mm in six, four quadruple 37 mm, a tall tower under her main director and her boats between her funnels.
//
// She was modelled in Blender for the game (build/ships/sevastopol.py), her upperworks traced
// off the owner's pictures of her (sevastopol_up.py), and nothing of anybody's model is in her. She is cut for it
// by build/prepare-sevastopol-hull.mjs and put together by krissShip.js with her armour and her
// insides.
import * as D from './sevastopolHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'sevastopol', data: D,
  // In the Satsuma's colours and her look (satsumaLook.js), on clean plating.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her skeg stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her 230 mm belt over her machinery and her magazines, her armour deck
  // over it, and her barbettes.
  armour: { citadel: [-82, 78], deck: 2.4, foot: -2.6, inset: 0.8, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const sevastopolSurfaceY = SHIP.surfaceY;
export const buildSevastopol = () => SHIP.build();
export const sevastopolParts = SHIP.parts;
