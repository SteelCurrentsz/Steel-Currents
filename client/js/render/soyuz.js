// Sovetsky Soyuz (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Sovetsky Soyuz, the name ship of Project 23, laid down at Leningrad in 1938 and never
// finished: nine 406 mm in three triples, twelve 152 mm in six twins stepped along her side,
// eight 100 mm in four, eight round houses of four 37 mm, a tall tapering tower bridge, three
// main directors, two broad funnels and a catapult on her quarterdeck.
//
// She was modelled in Blender for the game (build/ships/soyuz.py), laid out over pictures the
// owner supplied, and nothing of anybody's model is in her. She is cut for it by
// build/prepare-soyuz-hull.mjs and put together by krissShip.js with her armour and her insides.
import * as D from './soyuzHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'soyuz', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skegs stand down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her 420 mm belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-82, 74], deck: 3.2, foot: -3.0, inset: 0.9, barbette: 6.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const soyuzSurfaceY = SHIP.surfaceY;
export const buildSoyuz = () => SHIP.build();
export const soyuzParts = SHIP.parts;
