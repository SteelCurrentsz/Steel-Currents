// Owari (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Owari, a battleship of the game's own on the Ise's lines, never laid down: twelve 41 cm in
// six twin turrets, sixteen 14 cm in casemates, eight twin 12.7 cm, twenty-four triple and six
// twin 25 mm, two uptakes trunked into one stack and a Type 21 on her pagoda.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/owari.py),
// cut for the game by build/prepare-owari-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './owariHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'owari', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from forward of No.1's barbette to abaft No.6's, her armour deck over it, and the
  // barbettes of her six turrets.
  armour: { citadel: [-74, 67], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const owariSurfaceY = SHIP.surfaceY;
export const buildOwari = () => SHIP.build();
export const owariParts = SHIP.parts;
