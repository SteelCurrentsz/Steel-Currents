// IJN Ise off the owner's model of her sister -- "Japanese Battleship Hyuga"
// by kriss50 (https://skfb.ly/ptuAM), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- as build/ise-config.mjs describes
// her.
//
//   node build/prepare-ise-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { iseConfig } from './ise-config.mjs';

await prepare(iseConfig());
