/**
 * Her damage book: every single thing that struck her, what it was, where on
 * her it struck and what it did.
 *
 * It is written once, in the simulation, at the moment of the blow (logHit in
 * sim.js) and in her own frame -- metres, x to her port side,
 * y up from the model's zero with her waterline at 1, z forward of amidships
 * -- so the damage board, the target picture and the list under the board all
 * show the same hits in the same places, and none of them guesses.
 *
 * A row goes over the wire as an array, in this order.
 */
export const ROW = { id: 0, kind: 1, x: 2, y: 3, z: 4, dmg: 5, cal: 6, sec: 7, cell: 8, t: 9, n: 10, by: 11, lv: 12, of: 13 };

/** How many hits are kept for one ship: more than any ship lives to take. */
export const LOG_CAP = 400;

/**
 * Every kind of blow: what to call it, which source its damage is counted
 * under, and whether it opened her (`in`) or only marked her.
 */
export const HIT_KINDS = {
  citadel: { name: 'Citadel hit', by: 'shell', in: 1 },
  pen: { name: 'Penetration', by: 'shell', in: 1 },
  overpen: { name: 'Overpenetration', by: 'shell', in: 1 },
  he: { name: 'High-explosive hit', by: 'shell', in: 1 },
  splash: { name: 'No penetration', by: 'shell' },
  shatter: { name: 'Shell shattered', by: 'shell' },
  ricochet: { name: 'Ricochet', by: 'shell' },
  rocket: { name: 'Rocket', by: 'rocket', in: 1 },
  strafe: { name: 'Strafed', by: 'strafe' },
  torpedo: { name: 'Torpedo', by: 'torpedo', in: 1 },
  dud: { name: 'Torpedo, not armed yet', by: 'torpedo' },
  glance: { name: 'Torpedo glanced off', by: 'torpedo' },
  bomb: { name: 'Bomb', by: 'bomb', in: 1 },
  bombTop: { name: 'Bomb, stopped on top', by: 'bomb' },
  bombGun: { name: 'Bomb on a gun', by: 'bomb', in: 1 },
  missile: { name: 'Missile', by: 'missile', in: 1 },
  depth: { name: 'Depth charge', by: 'depth', in: 1 },
  crash: { name: 'Aircraft crash', by: 'crash', in: 1 },
  ram: { name: 'Collision', by: 'ram', in: 1 },
  scrape: { name: 'Scraped', by: 'ram' },
  ground: { name: 'Grounding', by: 'ground', in: 1 },
  cook: { name: 'Explosion aboard', by: 'cook', in: 1 },
  magazine: { name: 'Magazine explosion', by: 'magazine', in: 1 },
  nuke: { name: 'Nuclear blast', by: 'nuke', in: 1 },
  wave: { name: 'Struck by a wave', by: 'wave' },
  monster: { name: 'Monster', by: 'monster', in: 1 },
};

/** Where her damage came from, in the order it is listed. */
export const SOURCES = {
  shell: 'Shells', torpedo: 'Torpedoes', bomb: 'Bombs', rocket: 'Rockets', missile: 'Missiles',
  strafe: 'Strafing', depth: 'Depth charges', crash: 'Crashes', ram: 'Collisions', ground: 'Grounding',
  magazine: 'Magazine', cook: 'Explosions aboard', fire: 'Fire', flood: 'Flooding',
  nuke: 'Nuclear', wave: 'Heavy seas', monster: 'Monster', border: 'Out of bounds',
};

/** Damage that is counted as it is done, not by the hit: what her fires, the sea and her own explosions do. */
export const COUNTED = {
  fire: 'fire', flood: 'flood', border: 'border', grounding: 'ground', cook: 'cook', magazine: 'magazine', nuke: 'nuke', wave: 'wave',
};
