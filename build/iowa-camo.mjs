// The Iowa's camouflage: a dazzle of the Measure 32 kind, in the colours USS
// Tillman wears in the game (her model's own pictures, measured): her pale
// blue-grey, the darker grey of the patches on her sides, a navy blue, and
// the dark deck blue of her decks.
//
// The pattern is bands slanting across her, fore and aft, each side its own
// (a dazzle is never the same on both sides), broken again along a line
// about her 01 level, so that her hull and her upperworks do not line up.
// A point's colour is how many of its side's band edges it lies forward of,
// and whether it is above that line, counted round PATTERN: crossing any one
// edge changes it, so no two patches that touch are alike.
//
// Every edge is a plane she is cut along (kriss-hull.mjs `cutPlanes`), so a
// face is wholly one colour and every line of the pattern is straight.
// Her decks and every face of hers that looks up are deck blue; the roofs of
// her gunhouses are her pale grey, as the Tillman's are.
import { BOOT } from './kriss-paints.mjs';

export const IOWA_PAINTS = {
  light: 0x8a9ba4,  // the Tillman's pale blue-grey
  mid: 0x5f6b72,    // the darker grey of her patches
  dark: 0x3e4b57,   // navy blue
  deck: 0x2f3a44,   // her deck blue
  boot: 0x17181b,
  bottom: 0x4f2620,
  screw: 0x6f5a3c,  // bronze
};

// Each edge: [z at her waterline, metres it runs forward for every metre up].
const STARBOARD = [[-112, 0.9], [-88, -0.7], [-64, 1.1], [-41, -0.5], [-19, 0.8], [4, -1.0],
  [27, 0.6], [49, -0.9], [73, 1.2], [97, -0.6], [118, 0.8]];
const PORT = [[-120, -0.8], [-97, 1.0], [-75, -0.6], [-52, 0.9], [-28, -1.1], [-6, 0.7],
  [16, -0.8], [40, 1.0], [62, -0.7], [86, 0.9], [110, -1.0]];
// The break about her 01 level: y = SPLIT[0] + SPLIT[1] * z.
const SPLIT = [10.5, 0.02];
const PATTERN = ['light', 'mid', 'light', 'dark', 'light', 'mid'];

/**
 * A dazzle: `starboard` and `port` its band edges, each [z at her waterline,
 * metres it runs forward for every metre up]; `split` the break about her 01
 * level, y = split[0] + split[1] * z; `pattern` its colours round. Gives the
 * colour at a point of her side, the planes she is cut along, and her paint.
 * (The Montana's is drawn this way too: see build/prepare-montana-hull.mjs.)
 */
export function dazzle({ starboard, port, split, pattern }) {
  const at = (z, y, side) => {
    const edges = side >= 0 ? starboard : port;
    let n = 0;
    for (const [zb, s] of edges) if (z > zb + s * y) n++;
    if (y > split[0] + split[1] * z) n++;
    return pattern[n % pattern.length];
  };
  const planes = [
    ...[[starboard, [-0.3, 40]], [port, [-40, 0.3]]].flatMap(([edges, x]) => edges.map(([zb, s]) => {
      const l = Math.hypot(1, s);
      const z = [zb + s * Y0, zb + s * Y1].sort((a, b) => a - b);
      return { n: [0, -s / l, 1 / l], d: zb / l, box: { x, y: [Y0, Y1], z } };
    })),
    (() => { const n = unit([0, 1, -split[1]]); return { n, d: split[0] * n[1], box: { y: [split[0] - 4, split[0] + 4] } }; })(),
  ];
  const paint = (f) => {
    if (f.kind === 'screw') return 'screw';
    if (f.cy < -0.02) return 'bottom';
    if (f.cy < BOOT && (f.shell || Math.abs(f.cx) > f.half - 1.5)) return 'boot';
    if (f.up) return f.kind ? 'light' : (f.cy > 2 ? 'deck' : at(f.cz, f.cy, f.cx));
    return at(f.cz, f.cy, f.cx);
  };
  return { at, planes, paint };
}

const unit = (v) => { const l = Math.hypot(...v); return v.map((c) => c / l); };
const Y0 = -1, Y1 = 60;
const IOWA = dazzle({ starboard: STARBOARD, port: PORT, split: SPLIT, pattern: PATTERN });
/** The colour of her side at (z, y), on her starboard side (side > 0) or her port side. */
export const camoAt = IOWA.at;
/** The planes the pattern's edges lie in, each kept to its own side of her. */
export const CAMO_PLANES = IOWA.planes;
export const iowaPaint = IOWA.paint;
