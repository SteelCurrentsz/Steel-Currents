// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// The Higgins boat -- an LCVP, Landing Craft, Vehicle, Personnel.
//
// Thirty-six feet of oak and plywood on a flat, tunnel-sterned bottom, with a
// steel ramp for a bow. Her coxswain stands aft at a wheel to port of her
// engine box, with a gun cockpit either side abaft him, each with a
// .30-calibre M1919 Browning on its pintle; everything forward of them is the
// well, where up to thirty-six men stand until the ramp goes down on the beach.
//
// Her hull, well, coxswain's station, ramp and guns were modelled in Blender
// (build/ships/higgins.py) and cut for the game by
// build/prepare-landing-craft.mjs, in the Satsuma's colours. What
// landingCraft.js builds round them is everything that moves:
//
//   * her two Brownings, each a yoke that trains and a gun that elevates;
//   * her ramp, hinged across the foot of her bow, which falls forward onto
//     the sand when she is run up on a beach (see rampStep in the
//     simulation) and is wound back up when she comes off; and the two wire
//     cables it is lowered on, paying out from the heads of her bow frames.
import * as D from './higginsHull.data.js';
import { landingCraft } from './landingCraft.js';

const CRAFT = landingCraft({
  id: 'higgins',
  data: { brand: D.BRAND, hull: D.HIGGINS_HULL_B64, surface: D.HIGGINS_SURFACE, ramp: D.HIGGINS_RAMP, guns: D.HIGGINS_GUNS, lines: D.HIGGINS_LINES },
  wire: { head: 1.2, eye: 1.06, back: 0.22 },
});
export const buildHiggins = CRAFT.build;
export const higginsSurfaceY = CRAFT.surfaceY;
