// IJN Ise off the owner's model of her sister -- "Japanese Battleship Hyuga"
// by kriss50 (https://skfb.ly/ptuAM), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- as build/ise-config.mjs describes
// her.
//
//   node build/prepare-ise-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { iseConfig } from './ise-config.mjs';

// At the owner's asking: the model leaves a slot open right through her
// abaft her funnel, from her deck up under its platforms, and sky showed
// through it. Closed on her centreline.
await prepare({ ...iseConfig(), plates: [{ x: 0, y: [7.0, 12.8], z: [-5.4, -2.1] }] });
