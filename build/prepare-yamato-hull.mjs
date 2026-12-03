// donotredo: the Yamato is finished and checked (no holes, no misshapes,
// nothing extra). Leave her model and this file as they are when the ships
// are redone before release.
//
// IJN Yamato off the owner's model of her -- "Yamato" by vvmilleriii
// (https://skfb.ly/pzJ8Q), under Creative Commons Attribution 4.0 -- through
// build/kriss-hull.mjs, by her description in build/yamato-config.mjs.
//
//   node build/prepare-yamato-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { yamatoConfig } from './yamato-config.mjs';

await prepare(yamatoConfig());
