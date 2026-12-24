// The closed-test build for Google Play.
//
// Built with STORE_SAFE=1 (see build/standalone.mjs and the Android workflow),
// the game leaves out what a store reviewer would turn it away for until each
// is finished:
//
//  * chat and the design market: Google Play wants players to be able to
//    report and block one another first;
//  * Monster One: her model is not in the package at all, and one that another
//    captain brings to a multiplayer battle is drawn as a plain hull;
//  * the Apple and Google Play sign-in buttons, which are not wired up.
//
// The Christmas event's site (server/event.js, this branch) leaves out the same,
// but keeps Monster One, model and all.
//
// Every other build -- the web game, the artifact, iOS -- is made without
// either, so these are false there and nothing in them changes.
const BUILT_SAFE = typeof __STORE_SAFE__ !== 'undefined' && !!__STORE_SAFE__;
/** Set by the page the event's site serves: `{ ends }`. */
export const EVENT = globalThis.__EVENT__ || null;
/** Chat, the design market and the unwired sign-ins left out. */
export const STORE_SAFE = BUILT_SAFE || !!EVENT;
/** Monster One left out. */
export const NO_MONSTER = BUILT_SAFE;
