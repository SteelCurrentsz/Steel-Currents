// RN Napoli (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Napoli, a large cruiser that never was: nine 254 mm in three triples, twelve 152 mm in
// four, six stabilised 90 mm, two banks of tubes, on a thirty-four knot hull.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/napoli.py,
// napoli_guns.py), cut for the game by build/prepare-napoli-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './napoliHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'napoli', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-68, 56], deck: 4.0, foot: -2.6, inset: 0.5, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const napoliSurfaceY = SHIP.surfaceY;
export const buildNapoli = () => SHIP.build();
export const napoliParts = SHIP.parts;
