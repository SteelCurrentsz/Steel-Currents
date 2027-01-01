// Player preferences, persisted locally.

const KEY = 'steel-currents:settings';

const DEFAULTS = {
  name: 'Captain',
  ship: 'cleveland',
  volume: 70,
  sensitivity: 1,
  quality: 'medium',
  botSkill: 'regular',
  // The battle the title screen plays behind the menus (menu.js TITLE_SCENES).
  titleScene: 'tengo',
  shadows: true,
  // Whether your own guns kick the camera when they fire.
  recoil: true,
  // The penetration camera: the cut to her section when one of your rounds
  // strikes a ship. See render/pencam.js.
  penCam: true,
  // Whether a side's shells, torpedoes, charges, aircraft and stems hurt its
  // own ships. Off until a captain turns it on.
  friendlyFire: false,
  ultraRealism: false,
  // Ultra Graphics: the Ultra preset over whatever the render quality says
  // (finer sea and plating, more spray, the screen's full resolution), with
  // sun shadows, bloom and a colour grade (render/ultrafx.js). For a strong
  // computer. Potato mode wins over it.
  ultraGraphics: false,
  // Ultra Graphics Lite: the same sky, cloud, lightning, sun shafts, bloom,
  // grade, sunlit smoke and glittering sea, built to fit a tablet or an
  // ordinary computer (see the ultraLite preset). Ultra Graphics wins over it.
  ultraLite: false,
  // High's finishing chain left out: this device could not keep up with it (see
  // the check in main.js). Forgotten when a quality is chosen again.
  plainHigh: false,
  // Arcade battles see everything and shoot alike. These keep, in an arcade
  // battle, spotting (lookouts and radar sets have to find a ship before she
  // can be shot at) and radar's firing solution. Both off by default.
  arcadeSpotting: false,
  arcadeRadar: false,
  // Whether a Monster One nobody is conning -- one on his own side, and one
  // on the enemy's -- uses her atomic breath of her own accord.
  moBreathAlly: true,
  moBreathEnemy: true,
  // Potato mode: everything the picture can give up to keep a slow machine
  // smooth -- a lighter sea, thin smoke, small things not drawn -- while
  // keeping the picture sharp.
  // Over whatever the render quality says.
  potato: false,
  // The most frames a second: 60, 30, or 0 for all the screen will take.
  fpsCap: 0,
  // What a frame costs, in the corner (telemetry.js).
  figures: false,
  // How a carrier is stored, when a captain has re-balanced her in the yard.
  // Null means she sails with what her datasheet says.
  airGroup: null,
  // How the captain loads a VLS: { kind: cells }, or null for the datasheet's.
  vls: null,
  // How many soldiers the next landing craft commissioned embarks, or null
  // for a full well.
  troops: null,
};

let cache = null;

/**
 * What was stored, over the defaults.
 *
 * The switch for your own guns moving the camera used to be called `shake`,
 * when what it did was shake it. A captain who turned that off did not want
 * the camera moving when their guns fired, and that is still what they get.
 */
export function readSettings(stored = {}) {
  const out = { ...DEFAULTS, ...stored };
  if (stored.recoil === undefined && typeof stored.shake === 'boolean') out.recoil = stored.shake;
  delete out.shake;
  return out;
}

export function getSettings() {
  if (cache) return cache;
  try {
    cache = readSettings(JSON.parse(localStorage.getItem(KEY) || '{}'));
  } catch {
    cache = readSettings();
  }
  return cache;
}

export function setSettings(patch) {
  cache = { ...getSettings(), ...patch };
  try { localStorage.setItem(KEY, JSON.stringify(cache)); } catch { /* private mode */ }
  return cache;
}

// `plating` is how small a piece of a ship's side is, in square metres, and so
// how small a hole a shell can make in her. It costs vertices: a fleet carrier
// cut to a metre and a half is a quarter of a million triangles, which is
// nothing on a desktop and a great deal on a telephone.
// `wakeMap` is how many texels square each of the two wake patches gets. The
// near one is a kilometre across, so 1024 is a metre a texel -- fine enough to
// draw the shoulder of a bow wave. It is the one number that decides how
// detailed a wake can be, because a wake is a picture of the water now.
export const QUALITY = {
  low: { oceanSegments: 140, oceanSize: 22000, pixelRatio: 1, shadows: false, particles: 0.5, drawDistance: 26000, plating: 8, wakeMap: 512 },
  medium: { oceanSegments: 260, oceanSize: 26000, pixelRatio: 1.25, shadows: 1024, particles: 1, drawDistance: 30000, plating: 3, wakeMap: 1024 },
  // Potato: the frame rate over everything else -- but not by drawing fewer
  // pixels. Dropping the resolution is what made it look like a pixelated
  // old game; what it gives up instead is work per pixel and per object. The
  // lightweight sea (fewer octaves of chop and foam), a third of its
  // vertices, a quarter of the smoke and spray, a shorter horizon, coarse
  // plating, small things left out and coarse copies of the rest sooner, and
  // half the wake map's texels. Drawn at the screen's own pixel (never under
  // nine in ten of it), with every frame shown.
  potato: { oceanSegments: 96, oceanSize: 18000, pixelRatio: 1, shadows: false, particles: 0.25, drawDistance: 20000, plating: 14, wakeMap: 256,
    cullPx: 2, lodPx: 3, floor: 0.9, oceanLite: true },
  // `post`: the finishing chain (render/ultrafx.js) without the sun's shafts.
  high: { oceanSegments: 420, oceanSize: 30000, pixelRatio: 1.5, shadows: 2048, post: true, particles: 1.7, drawDistance: 34000, plating: 1.6, wakeMap: 2048 },
  // Ultra Graphics: High and then some, and the screen's own pixels up to a
  // ratio of two. `ultra` turns on all of render/ultrafx.js: shafts, bloom and
  // a colour grade. Small things are kept to a finer size before they are
  // left out or drawn coarser.
  ultra: { oceanSegments: 560, oceanSize: 34000, pixelRatio: 2, shadows: 'ultra', particles: 2.2, drawDistance: 38000, plating: 1.2, wakeMap: 2048,
    cullPx: 0.3, lodPx: 1.5, floor: 0.8, ultra: true },
  // Ultra Graphics Lite: every one of Ultra's effects, at a cost an iPad or an
  // ordinary computer can carry. What makes Ultra too heavy for one is mostly
  // memory and pixels. Lite draws the HDR frame at 1.25 pixels a point, with the
  // shadows redrawn every other frame and a shorter march for the sun's shafts,
  // and a sea and plating between Medium and High. Never under 0.85 of a pixel
  // a point: at 0.7 a ship on an iPad was all steps (28 Dec 2026). The shafts' shorter march and
  // the mirror drawn one frame in four pay toward it.
  ultraLite: { oceanSegments: 320, oceanSize: 30000, pixelRatio: 1.25, shadows: 2048, particles: 1.3, drawDistance: 32000, plating: 2.5, wakeMap: 1024,
    floor: 0.85, ultra: 'lite' },
};

/** The name of the preset in force: potato mode over the chosen quality. */
export function qualityName(s = getSettings()) {
  if (s.potato) return 'potato';
  if (s.ultraGraphics) return 'ultra';
  if (s.ultraLite) return 'ultraLite';
  return QUALITY[s.quality] ? s.quality : 'medium';
}

/** The finishing chain the settings ask for: 'full', 'lite', 'high' or null. Potato mode wins. */
export function fxWanted(s = getSettings()) {
  if (s.potato) return null;
  if (s.ultraGraphics) return 'full';
  if (s.ultraLite) return 'lite';
  return s.quality === 'high' && !s.plainHigh ? 'high' : null;
}

/** The preset in force. */
export function currentQuality(s = getSettings()) {
  return QUALITY[qualityName(s)];
}

/**
 * How many times smaller each way a model's own pictures are opened: 2 on the light presets, and on
 * any other where what is drawn is a phone's or a small tablet's size and could not show the rest (a 2048 picture is
 * 21 MB on the card, half of one 5: on Ultra Lite, a tablet's nine were 144 MB more for nothing seen).
 */
export function pictureShare() {
  const q = currentQuality();
  if (q.particles < 1) return 2;
  if (typeof window === 'undefined' || !window.innerWidth) return 1;
  return Math.max(window.innerWidth, window.innerHeight) * Math.min(q.pixelRatio, window.devicePixelRatio || 1) < 1500 ? 2 : 1;
}
