// The ships' hit shapes (shared/hitbox.js), fetched when a battle is first
// hosted here. A file of its own beside the data because the published build
// lays every file flat and carries only the data files named from beside them
// (`./x.data.js`: see build/standalone.mjs); named from anywhere else it is
// left behind.
export const fetchHitboxes = () => import('./hitboxes.data.js').then((m) => m.HITBOXES);
