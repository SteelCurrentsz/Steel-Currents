// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// The Landing Craft Mechanized: an LCM(8), seventy-four feet of welded steel
// with a ramp for a bow.
//
// Her well is forty-two feet by fifteen, room for two Shermans nose to tail,
// cleated in two lanes with a bare one down its middle; her side decks run
// along it to her after deck, where her pilothouse stands over her engines.
// She carries no guns.
//
// Her hull, well, pilothouse and ramp were modelled in Blender off the Army's
// manual of her (build/ships/lcm.py) and cut for the game by
// build/prepare-landing-craft.mjs, in the Satsuma's colours. Her ramp and the
// two wires it hangs on are what moves of her (landingCraft.js).
import * as D from './lcmHull.data.js';
import { landingCraft } from './landingCraft.js';

const CRAFT = landingCraft({
  id: 'lcm',
  data: { brand: D.BRAND, hull: D.LCM_HULL_B64, surface: D.LCM_SURFACE, ramp: D.LCM_RAMP, guns: [], lines: D.LCM_LINES },
  wire: { head: 2.44, eye: 2.27, back: 0.55, girth: 0.014 },
  fall: 2.2, wind: 6.0,
});
export const buildLcm = CRAFT.build;
export const lcmSurfaceY = CRAFT.surfaceY;
