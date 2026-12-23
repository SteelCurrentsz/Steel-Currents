// The town and the sea walls, as they are drawn -- and as they come down.
//
// Everything here is raised from the plan the simulation keeps (see
// shared/works.js): the same streets, the same buildings on the same
// footprints, the same walls along the same shore. What this adds is what
// they look like. Period facades -- brick with sash windows, stucco,
// limestone, Art Deco piers and spandrels, painted clapboard -- shopfronts and
// awnings, gabled and hipped and flat roofs, chimneys and water tanks, a
// church spire, a town hall with a portico and a clock tower, a cinema with
// its marquee, kerbs and pavements, street lamps, trees, benches, telephone
// kiosks, pillar boxes and motor cars at the kerb.
//
// And what is done to them. A building goes through the stages the
// simulation puts it through -- holed, gutted, falling, a heap of rubble --
// and each change is drawn as it happens: the floors pancaking down in a
// cloud of brick dust, pieces of it thrown out across the street and
// tumbling to rest on whatever they land on, fire in what is left. A lamp
// post near a burst goes over, a tree falls, a car is thrown on its side and
// burns. A sea wall chips, loses its parapet, and when a section is breached
// it goes down in a slide of broken concrete into the sea.
//
// Drawn in chunks of the town, one mesh per material each, so the whole of it
// is a few dozen draw calls and a building coming down rebuilds only the
// chunk it stands in.

import * as THREE from '../../../vendor/three.module.js';
import {
  cityPlans, buildingById, ruinOf, stageOf, STAGE, standingHeight, SURF, SURF_RISE, SURF_CELL, cityToWorld,
  wallSections, sectionSpan, WALL_WIDTH, PARAPET, worksFloor, wallAt,
} from '../../../shared/works.js';
import { groundHeight, rawGround } from '../../../shared/world.js';
import { Civilians } from './civilians.js';
import { Collapse } from './collapse.js';

// ---------------------------------------------------------------------------
// Textures, painted once
// ---------------------------------------------------------------------------

const TEX = {};
/** How many blackened patches the paving keeps; the oldest goes first. */
const SCORCH_MAX = 320;
const SIZE = 128;

function canvasTexture(key, paint, w = SIZE, h = SIZE) {
  if (TEX[key]) return TEX[key];
  if (typeof document === 'undefined') return null;
  const cv = document.createElement('canvas');
  cv.width = w;
  cv.height = h;
  const g = cv.getContext('2d');
  paint(g, w, h);
  const t = new THREE.CanvasTexture(cv);
  t.wrapS = THREE.RepeatWrapping;
  t.wrapT = THREE.RepeatWrapping;
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  TEX[key] = t;
  return t;
}

// A small fixed-seed generator, so the textures come out the same each load.
function rngOf(seed) {
  let s = seed >>> 0 || 1;
  return () => {
    s ^= s << 13; s >>>= 0;
    s ^= s >> 17;
    s ^= s << 5; s >>>= 0;
    return s / 4294967296;
  };
}

function grain(g, w, h, n, lo, hi, seed = 1) {
  const r = rngOf(seed);
  for (let i = 0; i < n; i++) {
    const v = Math.floor(lo + r() * (hi - lo));
    g.fillStyle = `rgba(${v},${v},${v},${0.06 + r() * 0.1})`;
    g.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2);
  }
}

// One bay of one floor of each kind of facade, in light neutral tones: the
// wall's own colour is laid over it by the vertex colours, so one painting
// serves every brick building in the town whatever its brick.
function sash(g, x, y, w, h, frame = '#eeeae0') {
  g.fillStyle = frame;
  g.fillRect(x - 3, y - 3, w + 6, h + 6);
  g.fillStyle = '#1d2630';
  g.fillRect(x, y, w, h);
  // A reflection of the sky in the top of the glass.
  const gr = g.createLinearGradient(0, y, 0, y + h);
  gr.addColorStop(0, 'rgba(150,170,190,0.35)');
  gr.addColorStop(1, 'rgba(20,30,40,0)');
  g.fillStyle = gr;
  g.fillRect(x, y, w, h);
  g.fillStyle = frame;
  g.fillRect(x, y + h / 2 - 1.5, w, 3);
  g.fillRect(x + w / 2 - 1.5, y, 3, h);
}

const FACADE = {
  brick: (g, w, h) => {
    g.fillStyle = '#d8d0c8';
    g.fillRect(0, 0, w, h);
    const r = rngOf(7);
    for (let y = 0; y < h; y += 6) {
      for (let x = ((y / 6) % 2) * 7 - 7; x < w; x += 14) {
        const v = 200 + Math.floor(r() * 40);
        g.fillStyle = `rgb(${v},${v - 8},${v - 14})`;
        g.fillRect(x + 1, y + 1, 12, 4);
      }
    }
    sash(g, w * 0.28, h * 0.22, w * 0.44, h * 0.52);
    g.fillStyle = '#ece6da';
    g.fillRect(w * 0.24, h * 0.17, w * 0.52, 5);
    g.fillRect(w * 0.24, h * 0.76, w * 0.52, 4);
  },
  stucco: (g, w, h) => {
    g.fillStyle = '#f1ece2';
    g.fillRect(0, 0, w, h);
    grain(g, w, h, 900, 180, 255, 3);
    sash(g, w * 0.3, h * 0.2, w * 0.4, h * 0.55, '#f8f5ee');
    // Shutters.
    g.fillStyle = '#9aa69a';
    g.fillRect(w * 0.16, h * 0.18, w * 0.11, h * 0.59);
    g.fillRect(w * 0.73, h * 0.18, w * 0.11, h * 0.59);
  },
  stone: (g, w, h) => {
    g.fillStyle = '#ece6d8';
    g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(120,110,95,0.35)';
    g.lineWidth = 1;
    for (let y = 0; y < h; y += 16) {
      g.beginPath(); g.moveTo(0, y + 0.5); g.lineTo(w, y + 0.5); g.stroke();
      for (let x = ((y / 16) % 2) * 20; x < w; x += 40) {
        g.beginPath(); g.moveTo(x + 0.5, y); g.lineTo(x + 0.5, y + 16); g.stroke();
      }
    }
    grain(g, w, h, 600, 150, 230, 5);
    sash(g, w * 0.3, h * 0.2, w * 0.4, h * 0.6, '#f4efe4');
    // A pediment over it.
    g.fillStyle = '#f6f2e8';
    g.beginPath();
    g.moveTo(w * 0.24, h * 0.17); g.lineTo(w * 0.5, h * 0.07); g.lineTo(w * 0.76, h * 0.17);
    g.closePath(); g.fill();
  },
  deco: (g, w, h) => {
    g.fillStyle = '#f2ede2';
    g.fillRect(0, 0, w, h);
    grain(g, w, h, 500, 190, 255, 9);
    // Piers running up the whole face, and a spandrel between the windows.
    g.fillStyle = '#fbf8f0';
    g.fillRect(0, 0, w * 0.14, h);
    g.fillRect(w * 0.86, 0, w * 0.14, h);
    g.fillStyle = 'rgba(0,0,0,0.12)';
    g.fillRect(w * 0.14, 0, 2, h);
    g.fillRect(w * 0.86 - 2, 0, 2, h);
    g.fillStyle = '#1b232b';
    g.fillRect(w * 0.2, h * 0.08, w * 0.6, h * 0.62);
    g.fillStyle = 'rgba(160,180,200,0.25)';
    g.fillRect(w * 0.2, h * 0.08, w * 0.6, h * 0.2);
    g.fillStyle = '#d8d0c0';
    for (let k = 1; k < 3; k++) g.fillRect(w * 0.2 + (w * 0.6 * k) / 3 - 1, h * 0.08, 2, h * 0.62);
    g.fillStyle = '#c9c1ae';
    g.fillRect(w * 0.2, h * 0.74, w * 0.6, h * 0.2);
    g.fillStyle = '#b8af99';
    for (let k = 0; k < 4; k++) g.fillRect(w * 0.24 + k * w * 0.14, h * 0.78, w * 0.08, h * 0.12);
  },
  wood: (g, w, h) => {
    g.fillStyle = '#f2efe8';
    g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(80,70,60,0.28)';
    for (let y = 3; y < h; y += 7) { g.beginPath(); g.moveTo(0, y + 0.5); g.lineTo(w, y + 0.5); g.stroke(); }
    sash(g, w * 0.3, h * 0.24, w * 0.4, h * 0.5, '#ffffff');
    g.fillStyle = '#f8f8f4';
    g.fillRect(0, 0, 5, h);
    g.fillRect(w - 5, 0, 5, h);
  },
  shop: (g, w, h) => {
    g.fillStyle = '#e8e2d6';
    g.fillRect(0, 0, w, h);
    // The fascia, the glass, a stallriser under it and a door to one side.
    g.fillStyle = '#3b3a36';
    g.fillRect(0, 0, w, h * 0.2);
    g.fillStyle = '#e9d9a8';
    g.fillRect(w * 0.12, h * 0.06, w * 0.76, h * 0.08);
    g.fillStyle = '#26323c';
    g.fillRect(w * 0.06, h * 0.26, w * 0.6, h * 0.5);
    g.fillStyle = 'rgba(170,190,205,0.3)';
    g.fillRect(w * 0.06, h * 0.26, w * 0.6, h * 0.16);
    g.fillStyle = '#5a4030';
    g.fillRect(w * 0.06, h * 0.76, w * 0.6, h * 0.2);
    g.fillStyle = '#4a3428';
    g.fillRect(w * 0.72, h * 0.3, w * 0.22, h * 0.7);
    g.fillStyle = '#26323c';
    g.fillRect(w * 0.76, h * 0.34, w * 0.14, h * 0.26);
  },
  warehouse: (g, w, h) => {
    FACADE.brick(g, w, h);
    g.fillStyle = '#d8d0c8';
    g.fillRect(w * 0.2, h * 0.15, w * 0.6, h * 0.65);
    g.fillStyle = '#4a3b30';
    g.fillRect(w * 0.3, h * 0.35, w * 0.4, h * 0.65);
    g.strokeStyle = 'rgba(0,0,0,0.4)';
    for (let x = w * 0.3; x < w * 0.7; x += 8) { g.beginPath(); g.moveTo(x, h * 0.35); g.lineTo(x, h); g.stroke(); }
    sash(g, w * 0.36, h * 0.12, w * 0.28, h * 0.14);
  },
};

const GROUND = {
  asphalt: (g, w, h) => {
    g.fillStyle = '#7a7a76';
    g.fillRect(0, 0, w, h);
    grain(g, w, h, 2400, 40, 200, 11);
  },
  slab: (g, w, h) => {
    g.fillStyle = '#c9c4b8';
    g.fillRect(0, 0, w, h);
    grain(g, w, h, 900, 120, 230, 13);
    g.strokeStyle = 'rgba(70,65,55,0.45)';
    for (let k = 0; k <= 2; k++) {
      g.beginPath(); g.moveTo(0, k * h / 2 + 0.5); g.lineTo(w, k * h / 2 + 0.5); g.stroke();
      g.beginPath(); g.moveTo(k * w / 2 + 0.5, 0); g.lineTo(k * w / 2 + 0.5, h); g.stroke();
    }
  },
  grass: (g, w, h) => {
    g.fillStyle = '#5f6838';
    g.fillRect(0, 0, w, h);
    const r = rngOf(17);
    for (let i = 0; i < 2600; i++) {
      const v = r();
      g.fillStyle = `rgba(${62 + v * 62},${72 + v * 58},${34 + v * 34},0.5)`;
      g.fillRect(r() * w, r() * h, 1, 2 + r() * 2);
    }
  },
  setts: (g, w, h) => {
    g.fillStyle = '#8e8a82';
    g.fillRect(0, 0, w, h);
    const r = rngOf(19);
    for (let y = 0; y < h; y += 8) {
      for (let x = ((y / 8) % 2) * 5; x < w; x += 10) {
        const v = 150 + Math.floor(r() * 60);
        g.fillStyle = `rgb(${v},${v - 4},${v - 10})`;
        g.fillRect(x + 1, y + 1, 8, 6);
      }
    }
  },
  gravel: (g, w, h) => {
    g.fillStyle = '#a49b88';
    g.fillRect(0, 0, w, h);
    grain(g, w, h, 3000, 70, 240, 23);
  },
  concrete: (g, w, h) => {
    g.fillStyle = '#c6c2b8';
    g.fillRect(0, 0, w, h);
    grain(g, w, h, 1800, 110, 230, 29);
    // The marks of the shuttering it was poured in.
    g.strokeStyle = 'rgba(80,75,65,0.22)';
    for (let y = 0; y < h; y += 32) { g.beginPath(); g.moveTo(0, y + 0.5); g.lineTo(w, y + 0.5); g.stroke(); }
    g.beginPath(); g.moveTo(0.5, 0); g.lineTo(0.5, h); g.stroke();
  },
  roof: (g, w, h) => {
    g.fillStyle = '#e4e0da';
    g.fillRect(0, 0, w, h);
    const r = rngOf(31);
    for (let y = 0; y < h; y += 10) {
      g.fillStyle = 'rgba(0,0,0,0.25)';
      g.fillRect(0, y, w, 2);
      for (let x = ((y / 10) % 2) * 6; x < w; x += 12) {
        g.fillStyle = `rgba(0,0,0,${0.05 + r() * 0.12})`;
        g.fillRect(x, y + 2, 1.5, 8);
      }
    }
  },
};

// ---------------------------------------------------------------------------
// Palettes
// ---------------------------------------------------------------------------

/** The wall colours a building's `wall` index picks from, and the facade each is painted with. */
const WALLS = [
  { k: 'brick', c: 0x9a5640 }, { k: 'brick', c: 0x86493a }, { k: 'brick', c: 0xa86a4a }, { k: 'brick', c: 0x7c5446 },
  { k: 'stucco', c: 0xe2d6b8 }, { k: 'stucco', c: 0xd9c9a4 }, { k: 'stucco', c: 0xe9e1cc },
  { k: 'stone', c: 0xd6ccb2 }, { k: 'stone', c: 0xc2b9a2 },
  { k: 'deco', c: 0xeee4cc }, { k: 'deco', c: 0xdcd2ba }, { k: 'deco', c: 0xd0c6b0 },
  { k: 'wood', c: 0xf0ece0 }, { k: 'wood', c: 0xa8bba8 }, { k: 'wood', c: 0xd2bd92 },
];
/** And the roofs: terracotta, dark slate, grey slate, weathered copper, tar. */
const ROOFS = [0xa0503a, 0x464a52, 0x62666c, 0x6b9a84, 0x45443f];
const CHAR = [0.08, 0.07, 0.065];
/** Whether the town is being drawn by night, with lights in its windows. */
let LIT = false;
/** The lamplight in a window: warm, and not all of it the same. */
const WINDOW_LIGHT = [[1, 0.78, 0.42], [1, 0.86, 0.58], [0.95, 0.7, 0.38], [0.85, 0.82, 0.7]];

// Vertex colours are read as linear light, and the palette above is written
// the way paint is seen: brought into linear here, or every wall in the town
// comes out pale and grey.
const lin = (v) => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
const col = (hex, k = 1) => [lin(((hex >> 16) & 255) / 255) * k, lin(((hex >> 8) & 255) / 255) * k, lin((hex & 255) / 255) * k];
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

// ---------------------------------------------------------------------------
// Geometry, welded per material
// ---------------------------------------------------------------------------

class Buf {
  constructor() { this.p = []; this.n = []; this.u = []; this.c = []; }

  tri(a, b, c, ua, ub, uc, ca, cb = ca, cc = ca) {
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2];
    const vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
    let nx = uy * vz - uz * vy;
    let ny = uz * vx - ux * vz;
    let nz = ux * vy - uy * vx;
    const l = Math.hypot(nx, ny, nz) || 1;
    nx /= l; ny /= l; nz /= l;
    this.p.push(...a, ...b, ...c);
    this.n.push(nx, ny, nz, nx, ny, nz, nx, ny, nz);
    this.u.push(...(ua || [0, 0]), ...(ub || [0, 0]), ...(uc || [0, 0]));
    this.c.push(...ca, ...cb, ...cc);
  }

  /**
   * A face with a normal of its own at each corner -- unless that strays far
   * from the face's own, at a hard edge the corner is shared across, when the
   * face's is used: a smooth wall stays smooth and a corner stays sharp.
   */
  triN(a, b, c, ua, ub, uc, col, na, nb, nc) {
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2];
    const vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
    let fx = uy * vz - uz * vy;
    let fy = uz * vx - ux * vz;
    let fz = ux * vy - uy * vx;
    const l = Math.hypot(fx, fy, fz) || 1;
    fx /= l; fy /= l; fz /= l;
    this.p.push(...a, ...b, ...c);
    for (const nn of [na, nb, nc]) {
      if (nn[0] * fx + nn[1] * fy + nn[2] * fz > 0.75) this.n.push(nn[0], nn[1], nn[2]);
      else this.n.push(fx, fy, fz);
    }
    this.u.push(...ua, ...ub, ...uc);
    this.c.push(...col, ...col, ...col);
  }

  /** A quad a-b-c-d, wound counter-clockwise as seen from the side it faces. */
  quad(a, b, c, d, uv = null, ca = [1, 1, 1], cb = ca, cc = cb, cd = cc) {
    const q = uv || [[0, 0], [1, 0], [1, 1], [0, 1]];
    this.tri(a, b, c, q[0], q[1], q[2], ca, cb, cc);
    this.tri(a, c, d, q[0], q[2], q[3], ca, cc, cd);
  }

  get empty() { return !this.p.length; }

  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(this.u, 2));
    g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3));
    g.computeBoundingSphere();
    return g;
  }
}

class Bufs {
  constructor() { this.m = new Map(); }
  get(k) { let b = this.m.get(k); if (!b) { b = new Buf(); this.m.set(k, b); } return b; }
  /** Into a group, one mesh per material. */
  meshes(mats) {
    const g = new THREE.Group();
    for (const [k, b] of this.m) {
      if (b.empty) continue;
      const mesh = new THREE.Mesh(b.geometry(), mats[k] || mats.plain);
      mesh.matrixAutoUpdate = false;
      g.add(mesh);
    }
    return g;
  }
}

/** A box, axis-aligned in a frame given by `F(a, y, c)`, into a buffer: sides and top, no bottom. */
function boxInto(buf, F, a0, a1, y0, y1, c0, c1, color, uvScale = 0) {
  const P = (a, y, c) => F(a, y, c);
  const uv = (s, t) => (uvScale ? [s * uvScale, t * uvScale] : [0, 0]);
  const w = a1 - a0, d = c1 - c0, h = y1 - y0;
  const Q = (p0, p1, p2, p3, len) => buf.quad(p0, p1, p2, p3, [uv(0, 0), uv(len, 0), uv(len, h), uv(0, h)], color);
  Q(P(a0, y0, c1), P(a1, y0, c1), P(a1, y1, c1), P(a0, y1, c1), w);
  Q(P(a1, y0, c0), P(a0, y0, c0), P(a0, y1, c0), P(a1, y1, c0), w);
  Q(P(a1, y0, c1), P(a1, y0, c0), P(a1, y1, c0), P(a1, y1, c1), d);
  Q(P(a0, y0, c0), P(a0, y0, c1), P(a0, y1, c1), P(a0, y1, c0), d);
  buf.quad(P(a0, y1, c1), P(a1, y1, c1), P(a1, y1, c0), P(a0, y1, c0), null, color);
}

/** An n-sided column or cone, from radius r0 at y0 to r1 at y1, round (a, c) in the frame. */
function cylInto(buf, F, a, c, r0, r1, y0, y1, color, n = 8, cap = true) {
  for (let i = 0; i < n; i++) {
    const t0 = (i / n) * Math.PI * 2;
    const t1 = ((i + 1) / n) * Math.PI * 2;
    const p0 = F(a + Math.cos(t0) * r0, y0, c + Math.sin(t0) * r0);
    const p1 = F(a + Math.cos(t1) * r0, y0, c + Math.sin(t1) * r0);
    const p2 = F(a + Math.cos(t1) * r1, y1, c + Math.sin(t1) * r1);
    const p3 = F(a + Math.cos(t0) * r1, y1, c + Math.sin(t0) * r1);
    if (r1 > 1e-4) buf.quad(p1, p0, p3, p2, null, color);
    else buf.tri(p1, p0, p3, null, null, null, color);
    if (cap && r1 > 1e-4) buf.tri(F(a, y1, c), p2, p3, null, null, null, color);
  }
}

/** A lump of something: a squashed icosahedron, for a tree's crown or a heap. */
function blobInto(buf, F, a, y, c, rx, ry, rz, color, seed = 1) {
  const g = new THREE.IcosahedronGeometry(1, 1);
  const p = g.attributes.position;
  // The geometry is unwelded -- each corner of each face its own vertex -- so
  // the roughness is keyed on where a corner is, not which vertex it is, or
  // every face would come apart from its neighbours.
  const jit = (x, yy, z) => {
    const h = Math.sin(Math.round(x * 97) * 12.9898 + Math.round(yy * 97) * 78.233 + Math.round(z * 97) * 37.719 + seed) * 43758.5453;
    return 0.85 + (h - Math.floor(h)) * 0.3;
  };
  const V = (i) => {
    const k = jit(p.getX(i), p.getY(i), p.getZ(i));
    return F(a + p.getX(i) * rx * k, y + p.getY(i) * ry * k, c + p.getZ(i) * rz * k);
  };
  for (let i = 0; i < p.count; i += 3) {
    const shade = 0.82 + 0.18 * ((p.getY(i) + 1) / 2);
    buf.tri(V(i), V(i + 1), V(i + 2), null, null, null, color.map((v) => v * shade));
  }
  g.dispose();
}

// ---------------------------------------------------------------------------
// Buildings
// ---------------------------------------------------------------------------

/** A building's own frame: a along its width, c out of its front, y up from the town's level. */
function frameOf(b, L) {
  const s = Math.sin(b.rot);
  const k = Math.cos(b.rot);
  return (a, y, c) => [b.x + k * a + s * c, L + y, b.z - s * a + k * c];
}

/** Bay width and floor height for a building's facade. */
function bayOf(b) {
  const bay = b.kind === 'warehouse' ? 4.6 : b.kind === 'house' || b.kind === 'terrace' ? 2.9
    : b.kind === 'hall' || b.kind === 'church' ? 4 : 3.2;
  return { bay, fh: Math.max(2.6, b.h / Math.max(1, b.floors)) };
}

/**
 * One face of a building: from corner (a0, c0) to (a1, c1) in its frame,
 * facing outward, in bays -- each bay its own column, so a gutted building's
 * walls can stand to a ragged edge rather than a ruled line. `tops[k]` is how
 * high bay k stands.
 */
function faceInto(bufs, F, key, tint, a0, c0, a1, c1, y0, tops, fh, shopBand = 0, inner = null, lit = null) {
  const n = tops.length;
  // Outward from the face, for the lit windows to stand a hair proud of it.
  const len = Math.hypot(a1 - a0, c1 - c0) || 1;
  const oa = (-(c1 - c0) / len) * 0.06;
  const oc = ((a1 - a0) / len) * 0.06;
  for (let k = 0; k < n; k++) {
    const f0 = k / n;
    const f1 = (k + 1) / n;
    const pa = a0 + (a1 - a0) * f0, pc = c0 + (c1 - c0) * f0;
    const qa = a0 + (a1 - a0) * f1, qc = c0 + (c1 - c0) * f1;
    const top = tops[k];
    if (top <= y0 + 0.05) continue;
    let y = y0;
    if (shopBand > 0 && top > y0 + shopBand) {
      bufs.get('shop').quad(F(pa, y, pc), F(qa, y, qc), F(qa, y + shopBand, qc), F(pa, y + shopBand, pc),
        [[0, 0], [1, 0], [1, 1], [0, 1]].map(([s, t]) => [s, 1 - t]), tint.map((v) => Math.min(1, v * 1.15)));
      y += shopBand;
    }
    const v0 = (y - y0) / fh;
    const v1 = (top - y0) / fh;
    // Painted rows run top-down in the canvas, so v is flipped.
    bufs.get(key).quad(F(pa, y, pc), F(qa, y, qc), F(qa, top, qc), F(pa, top, pc),
      [[0, -v0], [1, -v0], [1, -v1], [0, -v1]], tint);
    // By night, a light on in some of the windows: a room here and there,
    // more of them low down, where people are still up.
    if (lit) {
      const glow = bufs.get('lit');
      for (let f = y; f + fh * 0.8 <= top + 0.01; f += fh) {
        const storey = (f - y0) / fh;
        if (lit() > 0.42 - Math.min(0.2, storey * 0.03)) continue;
        const c = WINDOW_LIGHT[Math.floor(lit() * WINDOW_LIGHT.length)];
        const k = 0.55 + lit() * 0.45;
        const P = (s2, t2) => {
          const u = pa + (qa - pa) * s2 + oa;
          const w = pc + (qc - pc) * s2 + oc;
          return F(u, f + fh * t2, w);
        };
        glow.quad(P(0.3, 0.27), P(0.7, 0.27), P(0.7, 0.74), P(0.3, 0.74), null, c.map((v) => v * k));
      }
    }
    // The inside of the same wall, burned black, where the roof has gone.
    if (inner) {
      bufs.get('plain').quad(F(qa + inner[0], y0, qc + inner[1]), F(pa + inner[0], y0, pc + inner[1]),
        F(pa + inner[0], top, pc + inner[1]), F(qa + inner[0], top, qc + inner[1]), null, CHAR);
      // And the top of the wall, where it was broken off.
      bufs.get('plain').quad(F(pa, top, pc), F(qa, top, qc), F(qa + inner[0], top, qc + inner[1]),
        F(pa + inner[0], top, pc + inner[1]), null, tint.map((v) => v * 0.55));
    }
  }
}

/** A heap of what a building was, over its footprint and spilling past it. */
function heapInto(buf, F, w, d, H, tint, seed) {
  const r = rngOf(seed);
  const N = 7;
  const M = 7;
  const spill = 2.5 + H * 0.4;
  const pts = [];
  for (let j = 0; j <= M; j++) {
    const row = [];
    for (let i = 0; i <= N; i++) {
      const fa = i / N * 2 - 1;
      const fc = j / M * 2 - 1;
      const edge = Math.max(Math.abs(fa), Math.abs(fc));
      const a = fa * (w / 2 + spill);
      const c = fc * (d / 2 + spill);
      const h = edge >= 0.999 ? -0.15 : H * Math.pow(1 - edge, 0.7) * (0.65 + r() * 0.7);
      row.push([a + (edge < 0.999 ? (r() - 0.5) * 1.5 : 0), h, c + (edge < 0.999 ? (r() - 0.5) * 1.5 : 0)]);
    }
    pts.push(row);
  }
  const dust = [0.58, 0.55, 0.5];
  for (let j = 0; j < M; j++) {
    for (let i = 0; i < N; i++) {
      const p = [pts[j][i], pts[j][i + 1], pts[j + 1][i + 1], pts[j + 1][i]].map(([a, y, c]) => F(a, y, c));
      const k = r();
      const cc = mixc(tint, dust, 0.35 + k * 0.4).map((v) => v * (0.7 + r() * 0.3));
      buf.quad(p[0], p[3], p[2], p[1], null, cc);
    }
  }
}

/**
 * A building as it is seen from a long way off: a box of its own facade on
 * its own footprint, the bays tiled across it, and its roof as a lid or a
 * ridge. A dozen or two triangles where the building close to is hundreds
 * or, for a modelled landmark, thousands -- and from half a mile no one can
 * tell the difference. Ruins as a low heap, gone as nothing.
 */
function farInto(bufs, b, L, ruin) {
  const st = stageOf(ruin?.d || 0, !!ruin?.c);
  if (st === STAGE.cleared) {
    if (ruin?.fl) {
      const F = frameOf(b, L);
      bufs.get('plain').quad(F(-b.w / 2 - 1.5, 0.1, b.d / 2 + 1.5), F(b.w / 2 + 1.5, 0.1, b.d / 2 + 1.5),
        F(b.w / 2 + 1.5, 0.1, -b.d / 2 - 1.5), F(-b.w / 2 - 1.5, 0.1, -b.d / 2 - 1.5), null, [0.3, 0.28, 0.25]);
    }
    return;
  }
  const F = frameOf(b, L);
  const r = rngOf(b.seed);
  const pal = WALLS[b.wall] || WALLS[0];
  const d = ruin?.d || 0;
  const scorch = Math.min(0.7, d * 0.7) + (ruin?.f ? 0.1 : 0);
  // The same shade as the building drawn close to: the same dice, in the same order.
  const own = 0.88 + r() * 0.2;
  const warm = (r() - 0.5) * 0.06;
  const base = col(pal.c).map((v, k) => clamp(v * own * (1 + (k === 0 ? warm : k === 2 ? -warm : 0)), 0, 1));
  const tint = mixc(base, CHAR, scorch);
  const hw = b.w / 2;
  const hd = b.d / 2;
  if (st === STAGE.rubble) {
    boxInto(bufs.get('plain'), F, -hw - 1, hw + 1, 0, standingHeight(b, ruin) * 0.6, -hd - 1, hd + 1,
      mixc(tint, [0.58, 0.55, 0.5], 0.5));
    return;
  }
  const key = b.kind === 'warehouse' || b.kind === 'factory' ? 'warehouse' : pal.k;
  const { bay, fh } = bayOf(b);
  const top = st >= STAGE.falling ? b.h * 0.55 : b.h;
  const face = (a0, c0, a1, c1) => {
    const len = Math.hypot(a1 - a0, c1 - c0);
    const n = Math.max(1, Math.round(len / bay));
    const v = top / fh;
    bufs.get(key).quad(F(a0, 0, c0), F(a1, 0, c1), F(a1, top, c1), F(a0, top, c0), [[0, 0], [n, 0], [n, -v], [0, -v]], tint);
  };
  face(-hw, hd, hw, hd);
  face(hw, -hd, -hw, -hd);
  face(hw, hd, hw, -hd);
  face(-hw, -hd, -hw, hd);
  if (st >= STAGE.gutted) {
    bufs.get('plain').quad(F(-hw, top - 0.3, hd), F(hw, top - 0.3, hd), F(hw, top - 0.3, -hd), F(-hw, top - 0.3, -hd), null, CHAR);
    return;
  }
  const rc = col(ROOFS[b.roofCol] ?? ROOFS[0], 1 - scorch * 0.6);
  const pl = bufs.get('plain');
  const rise = b.roof === 'flat' || !(b.roofH > 0.3) ? 0 : b.roofH;
  if (!rise) {
    pl.quad(F(-hw, top, hd), F(hw, top, hd), F(hw, top, -hd), F(-hw, top, -hd), null, b.roof === 'flat' ? col(0x5a5852, 1 - scorch * 0.5) : rc);
  } else {
    // A ridge along the longer side.
    const along = b.w >= b.d;
    if (along) {
      pl.quad(F(-hw, top, hd), F(hw, top, hd), F(hw, top + rise, 0), F(-hw, top + rise, 0), null, rc);
      pl.quad(F(hw, top, -hd), F(-hw, top, -hd), F(-hw, top + rise, 0), F(hw, top + rise, 0), null, rc);
      pl.tri(F(hw, top, hd), F(hw, top, -hd), F(hw, top + rise, 0), null, null, null, tint);
      pl.tri(F(-hw, top, -hd), F(-hw, top, hd), F(-hw, top + rise, 0), null, null, null, tint);
    } else {
      pl.quad(F(hw, top, hd), F(hw, top, -hd), F(0, top + rise, -hd), F(0, top + rise, hd), null, rc);
      pl.quad(F(-hw, top, -hd), F(-hw, top, hd), F(0, top + rise, hd), F(0, top + rise, -hd), null, rc);
      pl.tri(F(-hw, top, hd), F(hw, top, hd), F(0, top + rise, hd), null, null, null, tint);
      pl.tri(F(hw, top, -hd), F(-hw, top, -hd), F(0, top + rise, -hd), null, null, null, tint);
    }
  }
  // A spire or a tower above the roof line, as a plain block, so the
  // skyline still reads from the sea.
  const tall = Number.isFinite(b.top) ? b.top - b.level : 0;
  if (tall > top + rise + 3) {
    const t = Math.min(hw, hd) * 0.35;
    boxInto(pl, F, -t, t, top, tall * 0.8, -t, t, tint);
    cylInto(pl, F, 0, 0, t * 1.2, 0, tall * 0.8, tall, rc, 4, false);
  }
  if (b.tiers) {
    for (const tr of b.tiers) {
      const tw = (b.w * tr.k) / 2;
      const td = (b.d * tr.k) / 2;
      boxInto(bufs.get(key), F, -tw, tw, top, tr.h, -td, td, tint, 1 / fh);
    }
  }
}

/**
 * Everything one building is drawn with, as it stands now, into `bufs`.
 */
/**
 * How a building is coloured and laid out, as buildingInto draws it: its
 * facade material, its shade (blackened as far as it has been knocked
 * about), its storey and bay, and its roof's colour.
 */
function lookOf(b, ruin) {
  const r = rngOf(b.seed);
  const pal = WALLS[b.wall] || WALLS[0];
  const d = ruin?.d || 0;
  const scorch = Math.min(0.7, d * 0.7) + (ruin?.f ? 0.1 : 0);
  const own = 0.88 + r() * 0.2;
  const warm = (r() - 0.5) * 0.06;
  const base = col(pal.c).map((v, k) => clamp(v * own * (1 + (k === 0 ? warm : k === 2 ? -warm : 0)), 0, 1));
  const tint = mixc(base, CHAR, scorch);
  const key = b.kind === 'warehouse' || b.kind === 'factory' ? 'warehouse' : pal.k;
  const { bay, fh } = bayOf(b);
  const roofTint = col(ROOFS[b.roofCol] ?? ROOFS[0], 1 - scorch * 0.6);
  return { key, tint, bay, fh, roofTint };
}

/**
 * A heap shelled until there is nothing left of it higher than a kerb: the
 * plot strewn with broken brick, a low scatter over its footprint and past it.
 */
function flattenedInto(buf, b, L) {
  const F = frameOf(b, L);
  const r = rngOf(b.seed ^ 0x5eed);
  const { tint } = lookOf(b, { d: 1 });
  const dust = [0.5, 0.48, 0.44];
  const hw = b.w / 2 + 1.5;
  const hd = b.d / 2 + 1.5;
  buf.quad(F(-hw, 0.06, hd), F(hw, 0.06, hd), F(hw, 0.06, -hd), F(-hw, 0.06, -hd), null, mixc(tint, dust, 0.6).map((v) => v * 0.7));
  const n = Math.min(24, 6 + Math.round((b.w * b.d) / 40));
  for (let k = 0; k < n; k++) {
    const a = (r() - 0.5) * b.w * 1.1;
    const c = (r() - 0.5) * b.d * 1.1;
    const sz = 0.4 + r() * 1.3;
    blobInto(buf, F, a, 0.05, c, sz, 0.15 + r() * 0.35, sz * (0.6 + r() * 0.8),
      mixc(tint, dust, 0.3 + r() * 0.5).map((v) => v * (0.6 + r() * 0.35)), k + 3);
  }
}

/** Shell holes where shells actually struck a wall: `scars` is [[side, t, y, s], ...]. */
function scarsInto(buf, b, F, scars) {
  const hw = b.w / 2;
  const hd = b.d / 2;
  const o = 0.07;
  for (const [side, t, y, s] of scars) {
    const P = side === 0 ? (u, v) => F(t + u, y + v, hd + o)
      : side === 1 ? (u, v) => F(-t - u, y + v, -hd - o)
        : side === 2 ? (u, v) => F(hw + o, y + v, -t - u)
          : (u, v) => F(-hw - o, y + v, t + u);
    const r = rngOf(((t * 1000) ^ (y * 7919)) >>> 0);
    // Ragged: eight points round the hole, each in or out a little.
    const pts = [];
    for (let k = 0; k < 8; k++) {
      const a = (k / 8) * Math.PI * 2;
      const q = s * 0.5 * (0.6 + r() * 0.55);
      pts.push(P(Math.cos(a) * q, Math.sin(a) * q));
    }
    const mid = P(0, 0);
    const hole = [0.04, 0.035, 0.03];
    const rim = [0.12, 0.1, 0.085];
    for (let k = 0; k < 8; k++) buf.tri(mid, pts[k], pts[(k + 1) % 8], null, null, null, hole, rim, rim);
  }
}

function buildingInto(bufs, b, L, ruin, scars = null) {
  const st = stageOf(ruin?.d || 0, !!ruin?.c);
  if (st === STAGE.cleared) {
    if (ruin?.fl) flattenedInto(bufs.get('plain'), b, L);
    return;
  }
  const F = frameOf(b, L);
  const r = rngOf(b.seed);
  const pal = WALLS[b.wall] || WALLS[0];
  const d = ruin?.d || 0;
  // Smoke-blackened as it is knocked about, and black once it has burned.
  const scorch = Math.min(0.7, d * 0.7) + (ruin?.f ? 0.1 : 0);
  // No two buildings in a street quite the same colour: weathering, a newer
  // coat of paint, a different kiln's bricks.
  const own = 0.88 + r() * 0.2;
  const warm = (r() - 0.5) * 0.06;
  const base = col(pal.c).map((v, k) => clamp(v * own * (1 + (k === 0 ? warm : k === 2 ? -warm : 0)), 0, 1));
  const tint = mixc(base, CHAR, scorch);
  const key = b.kind === 'warehouse' || b.kind === 'factory' ? 'warehouse' : pal.k;
  if (b.roof === 'drum') { drumInto(bufs, b, F, tint, st, r); return; }
  const { bay, fh } = bayOf(b);
  const hw = b.w / 2;
  const hd = b.d / 2;

  if (st === STAGE.rubble) {
    heapInto(bufs.get('plain'), F, b.w, b.d, standingHeight(b, ruin), tint, b.seed);
    // A corner or two of it still standing out of the heap.
    for (const [sa, sc] of [[-1, -1], [1, 1]]) {
      if (r() < 0.4) continue;
      const h = Math.min(b.h, 3 + r() * Math.min(9, b.h * 0.4));
      const tops = [h, h * (0.4 + r() * 0.4)];
      const a0 = sa * hw;
      const c0 = sc * hd;
      faceInto(bufs, F, key, tint, a0, c0, a0 - sa * Math.min(b.w * 0.35, 6), c0, 0, tops, fh, 0, [0, -sc * 0.35]);
    }
    return;
  }

  // How high each bay of each face stands.
  const standing = st >= STAGE.gutted;
  const flat = b.roof === 'flat';
  const wallTop = b.h + (flat && !standing ? 0.9 : 0);
  const topsFor = (len) => {
    const n = Math.max(1, Math.round(len / bay));
    const out = [];
    for (let k = 0; k < n; k++) {
      if (st === STAGE.falling) out.push(b.h * (0.18 + r() * 0.42));
      else if (st === STAGE.gutted) out.push(b.h - r() * fh * 1.4);
      else out.push(wallTop);
    }
    return out;
  };
  const shop = b.extra?.shops && st < STAGE.falling ? Math.min(4.2, fh * 1.25) : 0;
  const inner = standing ? 0.35 : 0;
  // Lights in it by night, while there is anybody left in it to put them on.
  const lit = LIT && st < STAGE.gutted && !ruin?.f && LIVED.has(b.kind) ? rngOf(b.seed ^ 0x1197) : null;
  // Front, back, right, left: each wound so it faces out.
  faceInto(bufs, F, key, tint, -hw, hd, hw, hd, 0, topsFor(b.w), fh, shop, inner ? [0, -inner] : null, lit);
  faceInto(bufs, F, key, tint, hw, -hd, -hw, -hd, 0, topsFor(b.w), fh, 0, inner ? [0, inner] : null, lit);
  faceInto(bufs, F, key, tint, hw, hd, hw, -hd, 0, topsFor(b.d), fh, 0, inner ? [-inner, 0] : null, lit);
  faceInto(bufs, F, key, tint, -hw, -hd, -hw, hd, 0, topsFor(b.d), fh, 0, inner ? [inner, 0] : null, lit);
  if (st < STAGE.falling) {
    const pl = bufs.get('plain');
    // A plinth of darker stone or engineering brick along its foot, and on a
    // building of any height a string course over its ground floor.
    boxInto(pl, F, -hw - 0.07, hw + 0.07, 0, 0.65, -hd - 0.07, hd + 0.07, tint.map((v) => v * 0.62));
    if (b.floors >= 3 && b.h > 9 && (pal.k === 'stone' || pal.k === 'deco' || pal.k === 'stucco')) {
      const y = shop || fh;
      boxInto(pl, F, -hw - 0.1, hw + 0.1, y - 0.18, y + 0.18, -hd - 0.1, hd + 0.1, mixc(tint, [0.9, 0.88, 0.82], 0.35));
    }
  }

  // Holes the shells have made in it: black, and more of them the worse it is.
  if (st >= STAGE.hit) {
    const n = Math.round(d * 4 + (b.w + b.d) * d * 0.12);
    for (let k = 0; k < n; k++) {
      const side = Math.floor(r() * 4);
      const s = 1.2 + r() * Math.min(4.5, b.h * 0.3);
      const y = Math.min(b.h - s - 0.2, 0.5 + r() * b.h * 0.9);
      if (y < 0.3) continue;
      const len = side < 2 ? b.w : b.d;
      const t = (r() - 0.5) * (len - s - 1);
      const o = 0.06;
      const P = side === 0 ? (u, v) => F(t + u, y + v, hd + o)
        : side === 1 ? (u, v) => F(-t - u, y + v, -hd - o)
          : side === 2 ? (u, v) => F(hw + o, y + v, -t - u)
            : (u, v) => F(-hw - o, y + v, t + u);
      const j = () => (r() - 0.5) * s * 0.35;
      bufs.get('plain').quad(P(-s / 2 + j(), j()), P(s / 2 + j(), j()), P(s / 2 + j(), s + j()), P(-s / 2 + j(), s + j()), null, [0.05, 0.045, 0.04]);
    }
  }
  // And where the shells went in, as they went in.
  if (scars?.length && st < STAGE.falling) scarsInto(bufs.get('plain'), b, F, scars);

  if (standing) {
    // The floor of it, burned out, and in a building that has fallen in on
    // itself the heap of its floors inside its walls.
    bufs.get('plain').quad(F(-hw, 0.08, hd), F(hw, 0.08, hd), F(hw, 0.08, -hd), F(-hw, 0.08, -hd), null, CHAR);
    if (st === STAGE.falling) heapInto(bufs.get('plain'), (a, y, c) => F(a * 0.8, y, c * 0.8), b.w, b.d, b.h * 0.22, tint, b.seed + 1);
    // A church's spire and a town hall's clock tower outlast the roof.
    if (st === STAGE.gutted) extrasInto(bufs, b, F, tint, r, true);
    return;
  }

  // ---- the roof
  const rc = col(ROOFS[b.roofCol] ?? ROOFS[0], 1 - scorch * 0.6);
  const roof = bufs.get('roof');
  const eave = b.h;
  const o = 0.35;
  if (flat) {
    const ins = 0.3;
    roof.quad(F(-hw + ins, eave, hd - ins), F(hw - ins, eave, hd - ins), F(hw - ins, eave, -hd + ins), F(-hw + ins, eave, -hd + ins),
      [[0, 0], [b.w / 4, 0], [b.w / 4, b.d / 4], [0, b.d / 4]], col(0x5a5852, 1 - scorch * 0.5));
    // The inside of the parapet, and its coping.
    const pl = bufs.get('plain');
    const cap = mixc(tint, [0.85, 0.83, 0.78], 0.4);
    const P = [[-hw, hd], [hw, hd], [hw, -hd], [-hw, -hd]];
    const I = [[-hw + ins, hd - ins], [hw - ins, hd - ins], [hw - ins, -hd + ins], [-hw + ins, -hd + ins]];
    for (let k = 0; k < 4; k++) {
      const [a0, c0] = I[k];
      const [a1, c1] = I[(k + 1) % 4];
      pl.quad(F(a1, eave, c1), F(a0, eave, c0), F(a0, wallTop, c0), F(a1, wallTop, c1), null, tint.map((v) => v * 0.8));
      const [p0, q0] = P[k];
      const [p1, q1] = P[(k + 1) % 4];
      pl.quad(F(p0, wallTop, q0), F(p1, wallTop, q1), F(a1, wallTop, c1), F(a0, wallTop, c0), null, cap);
    }
    // A moulded cornice round the top, the way a building of the period
    // finished its parapet, on the ones that were built to be looked at.
    if (CORNICED.has(b.kind)) {
      boxInto(pl, F, -hw - 0.4, hw + 0.4, wallTop - 0.55, wallTop - 0.05, -hd - 0.4, hd + 0.4, cap.map((v) => v * 0.95));
      boxInto(pl, F, -hw - 0.25, hw + 0.25, wallTop - 0.85, wallTop - 0.55, -hd - 0.25, hd + 0.25, cap.map((v) => v * 0.8));
    }
    // What stands on a flat roof: the stair and lift housing, a ventilator
    // or two and the odd chimney pot.
    if (b.w * b.d > 180 && !b.tiers && b.kind !== 'stand') {
      const ha = (r() - 0.5) * (b.w - 6);
      const hc = (r() - 0.5) * (b.d - 6);
      boxInto(pl, F, ha - 1.6, ha + 1.6, wallTop, wallTop + 2.6, hc - 2, hc + 2, tint.map((v) => v * 0.9));
      boxInto(pl, F, ha - 1.8, ha + 1.8, wallTop + 2.6, wallTop + 2.8, hc - 2.2, hc + 2.2, [0.3, 0.3, 0.3]);
      const nv = 1 + Math.floor(r() * 3);
      for (let k = 0; k < nv; k++) {
        const va = (r() - 0.5) * (b.w - 3);
        const vc = (r() - 0.5) * (b.d - 3);
        cylInto(pl, F, va, vc, 0.35, 0.35, eave, eave + 1.4, [0.32, 0.33, 0.34], 6);
        cylInto(pl, F, va, vc, 0.55, 0.1, eave + 1.4, eave + 1.9, [0.28, 0.29, 0.3], 6, false);
      }
    }
    // Set back storeys, the way the zoning of the day made a tall building
    // step in as it rose.
    if (b.tiers) {
      let prevK = 1;
      let prevH = b.h;
      for (const t of b.tiers) {
        const tw = (b.w * t.k) / 2;
        const td = (b.d * t.k) / 2;
        const n = (len) => Array(Math.max(1, Math.round(len / bay))).fill(t.h);
        faceInto(bufs, F, key, tint, -tw, td, tw, td, prevH, n(tw * 2), fh);
        faceInto(bufs, F, key, tint, tw, -td, -tw, -td, prevH, n(tw * 2), fh);
        faceInto(bufs, F, key, tint, tw, td, tw, -td, prevH, n(td * 2), fh);
        faceInto(bufs, F, key, tint, -tw, -td, -tw, td, prevH, n(td * 2), fh);
        roof.quad(F(-tw, t.h, td), F(tw, t.h, td), F(tw, t.h, -td), F(-tw, t.h, -td), null, col(0x5a5852));
        prevK = t.k;
        prevH = t.h;
      }
      void prevK;
    }
  } else if (b.roof === 'arch') {
    // A hangar's barrel roof, sprung across its width and running from its
    // doors to its back wall, and the arch closed off over each end.
    const n = 12;
    const H = b.roofH;
    const prof = (k) => {
      const th = (k / n) * Math.PI;
      return [-(hw + o) * Math.cos(th), eave - 0.2 + H * Math.sin(th)];
    };
    for (let k = 0; k < n; k++) {
      const [a0, y0] = prof(k);
      const [a1, y1] = prof(k + 1);
      roof.quad(F(a0, y0, hd + o), F(a1, y1, hd + o), F(a1, y1, -hd - o), F(a0, y0, -hd - o),
        [[0, 0], [1, 0], [1, b.d / 3], [0, b.d / 3]], rc);
      // Its underside, so it is not paper from inside the doors.
      bufs.get('plain').quad(F(a0, y0, -hd - o), F(a1, y1, -hd - o), F(a1, y1, hd + o), F(a0, y0, hd + o), null, tint.map((v) => v * 0.45));
    }
    const pl = bufs.get('plain');
    for (const [c, s] of [[hd, 1], [-hd, -1]]) {
      for (let k = 0; k < n; k++) {
        const [a0, y0] = prof(k);
        const [a1, y1] = prof(k + 1);
        const A = Math.max(-hw, Math.min(hw, a0));
        const B = Math.max(-hw, Math.min(hw, a1));
        if (s > 0) pl.tri(F(0, eave, c), F(B, Math.max(eave, y1), c), F(A, Math.max(eave, y0), c), null, null, null, tint);
        else pl.tri(F(0, eave, c), F(A, Math.max(eave, y0), c), F(B, Math.max(eave, y1), c), null, null, null, tint);
      }
    }
  } else if (b.roof === 'saw') {
    // North lights: a run of sloped roofs with glazing in their steep faces.
    const n = Math.max(2, Math.round(b.w / 8));
    const tw = b.w / n;
    const H = b.roofH;
    const glass = [0.16, 0.2, 0.24];
    for (let k = 0; k < n; k++) {
      const a0 = -hw + k * tw;
      const a1 = a0 + tw;
      roof.quad(F(a0, eave, hd), F(a0, eave, -hd), F(a1, eave + H, -hd), F(a1, eave + H, hd), [[0, 0], [b.d / 3, 0], [b.d / 3, 2], [0, 2]], rc);
      bufs.get('plain').quad(F(a1, eave, -hd), F(a1, eave, hd), F(a1, eave + H, hd), F(a1, eave + H, -hd), null, glass);
      bufs.get('plain').tri(F(a0, eave, hd), F(a1, eave, hd), F(a1, eave + H, hd), null, null, null, tint);
      bufs.get('plain').tri(F(a1, eave, -hd), F(a0, eave, -hd), F(a1, eave + H, -hd), null, null, null, tint);
    }
  } else {
    // Gabled or hipped, the ridge along the longer side.
    const along = b.w >= b.d;
    const L1 = (along ? b.w : b.d) / 2 + o;
    const S1 = (along ? b.d : b.w) / 2 + o;
    const H = b.roofH;
    const hip = b.roof === 'hip' ? Math.min(L1 - 0.5, S1) : 0;
    // In the roof's own frame: x along the ridge, z across it.
    const R = along ? (x, y, z) => F(x, y, z) : (x, y, z) => F(z, y, -x);
    const ridge = eave + H;
    const uvs = (len) => [[0, 0], [len / 3, 0], [len / 3, S1 / 1.2], [0, S1 / 1.2]];
    const drop = 0.25;
    // The two long faces.
    roof.quad(R(-L1, eave - drop, S1), R(L1, eave - drop, S1), R(L1 - hip, ridge, 0), R(-L1 + hip, ridge, 0), uvs(L1 * 2), rc);
    roof.quad(R(L1, eave - drop, -S1), R(-L1, eave - drop, -S1), R(-L1 + hip, ridge, 0), R(L1 - hip, ridge, 0), uvs(L1 * 2), rc);
    if (hip > 0) {
      roof.tri(R(L1, eave - drop, S1), R(L1, eave - drop, -S1), R(L1 - hip, ridge, 0), [0, 0], [S1 / 1.5, 0], [S1 / 3, S1 / 1.2], rc);
      roof.tri(R(-L1, eave - drop, -S1), R(-L1, eave - drop, S1), R(-L1 + hip, ridge, 0), [0, 0], [S1 / 1.5, 0], [S1 / 3, S1 / 1.2], rc);
    } else {
      // The gable ends, in the wall itself.
      const g = bufs.get(key);
      const half = S1 - o;
      const v0 = -(b.h / fh);
      const v1 = -((b.h + H) / fh);
      const ends = [[L1 - o, 1], [-(L1 - o), -1]];
      for (const [x, sgn] of ends) {
        const a = R(x, eave, sgn * half);
        const c = R(x, eave, -sgn * half);
        const top = R(x, ridge - 0.15, 0);
        g.tri(a, c, top, [0, v0], [half * 2 / bay, v0], [half / bay, v1], tint);
      }
    }
    // The underside of the eaves, so the roof is not paper from below.
    bufs.get('plain').quad(R(L1, eave - drop, S1), R(-L1, eave - drop, S1), R(-L1, eave, S1 - o), R(L1, eave, S1 - o), null, tint.map((v) => v * 0.6));
    bufs.get('plain').quad(R(-L1, eave - drop, -S1), R(L1, eave - drop, -S1), R(L1, eave, -S1 + o), R(-L1, eave, -S1 + o), null, tint.map((v) => v * 0.6));
  }
  extrasInto(bufs, b, F, tint, r, false);
}

/** The kinds of building people live and work in, which show a light by night. */
const LIVED = new Set(['house', 'terrace', 'flats', 'office', 'tower', 'hall', 'hospital', 'school',
  'station', 'fire', 'cinema', 'control', 'church', 'market']);
/** The ones built with a cornice along the top of the parapet. */
const CORNICED = new Set(['office', 'flats', 'hall', 'hospital', 'cinema', 'fire', 'tower']);

/**
 * A gasholder: the round lift of the holder inside its cage of columns and
 * girders. As it is knocked about it settles into its tank; a heap like any
 * other once it has gone.
 */
function drumInto(bufs, b, F, tint, st, r) {
  const R = b.w / 2;
  const pl = bufs.get('plain');
  if (st === STAGE.rubble) {
    heapInto(pl, F, b.w, b.d, Math.max(1.5, b.h * 0.12), [0.3, 0.32, 0.3], b.seed);
    return;
  }
  const lift = st >= STAGE.falling ? 0.35 : st >= STAGE.gutted ? 0.6 : 1;
  const H = b.h * lift;
  const shell = mixc([0.36, 0.42, 0.37], tint, 0.25);
  // The tank it rises out of, and the lift itself with its crown.
  cylInto(pl, F, 0, 0, R + 0.4, R + 0.4, 0, 2.4, shell.map((v) => v * 0.8), 24);
  cylInto(pl, F, 0, 0, R, R, 2.4, H, shell, 24, false);
  for (let k = 1; k < 4; k++) cylInto(pl, F, 0, 0, R + 0.08, R + 0.08, (H * k) / 4 - 0.15, (H * k) / 4 + 0.15, shell.map((v) => v * 0.7), 24, false);
  cylInto(pl, F, 0, 0, R, R * 0.25, H, H + R * 0.12, shell.map((v) => v * 0.92), 24);
  if (st >= STAGE.gutted) cylInto(pl, F, 0, 0, R * 0.24, 0.1, H + R * 0.12, H + R * 0.13, CHAR, 12);
  // The guide frame: a ring of lattice columns and the girder round their tops.
  const cage = [0.24, 0.27, 0.26];
  const top = b.h + 3;
  const n = 10;
  for (let k = 0; k < n; k++) {
    if (st >= STAGE.falling && r() < 0.4) continue;
    const a = (k / n) * Math.PI * 2;
    const ca = Math.cos(a) * (R + 1.2);
    const cc = Math.sin(a) * (R + 1.2);
    boxInto(pl, F, ca - 0.35, ca + 0.35, 0, top, cc - 0.35, cc + 0.35, cage);
  }
  if (st < STAGE.falling) {
    for (const y of [top - 0.5, top * 0.55]) {
      for (let k = 0; k < n; k++) {
        const a0 = (k / n) * Math.PI * 2;
        const a1 = ((k + 1) / n) * Math.PI * 2;
        const p0 = [Math.cos(a0) * (R + 1.2), Math.sin(a0) * (R + 1.2)];
        const p1 = [Math.cos(a1) * (R + 1.2), Math.sin(a1) * (R + 1.2)];
        pl.quad(F(p0[0], y, p0[1]), F(p1[0], y, p1[1]), F(p1[0], y + 0.5, p1[1]), F(p0[0], y + 0.5, p0[1]), null, cage);
        pl.quad(F(p1[0], y, p1[1]), F(p0[0], y, p0[1]), F(p0[0], y + 0.5, p0[1]), F(p1[0], y + 0.5, p1[1]), null, cage);
      }
    }
  }
}

/** Chimneys, towers, porticoes, signs and the rest of what makes a building the one it is. */
function extrasInto(bufs, b, F, tint, r, ruined) {
  const pl = bufs.get('plain');
  const e = b.extra || {};
  const hw = b.w / 2;
  const hd = b.d / 2;
  const stone = mixc(tint, [0.9, 0.88, 0.82], 0.3);
  if (e.spire) {
    // The tower at the west end and its broach spire.
    const tc = hd - 3;
    boxInto(bufs.get('stone'), F, -3, 3, 0, b.h + 9, tc - 3, tc + 3, stone, 0.25);
    cylInto(bufs.get('roof'), F, 0, tc, 3.6, 0, b.h + 9, b.h + 9 + e.spire, col(ROOFS[2]), 8, false);
    pl.quad(F(-0.9, b.h + 3, tc + 3.05), F(0.9, b.h + 3, tc + 3.05), F(0.9, b.h + 6.5, tc + 3.05), F(-0.9, b.h + 6.5, tc + 3.05), null, [0.08, 0.08, 0.1]);
  }
  if (e.clock) {
    const top = b.h + e.clock;
    boxInto(bufs.get('stone'), F, -3.2, 3.2, b.h - 0.5, top, -3.2, 3.2, stone, 0.25);
    cylInto(bufs.get('roof'), F, 0, 0, 4.4, 0, top, top + 4.5, col(ROOFS[3]), 4, false);
    const fy = top - 3;
    for (const [fa, fc, ra, rcz] of [[0, 3.25, 1, 0], [0, -3.25, -1, 0], [3.25, 0, 0, -1], [-3.25, 0, 0, 1]]) {
      const P = (u, v) => F(fa + ra * u, fy + v, fc + rcz * u);
      pl.quad(P(-1.5, -1.5), P(1.5, -1.5), P(1.5, 1.5), P(-1.5, 1.5), null, [0.92, 0.9, 0.82]);
    }
  }
  if (ruined) return;
  if (e.portico) {
    // Six columns, an entablature and a pediment, up a flight of steps.
    const out = hd + 4.5;
    const H = Math.min(b.h * 0.8, 11);
    boxInto(pl, F, -12, 12, 0, 1.2, hd, out + 1.5, mixc(stone, [0.7, 0.7, 0.7], 0.2));
    for (let k = 0; k < 6; k++) cylInto(bufs.get('stone'), F, -10 + k * 4, out, 0.55, 0.5, 1.2, H, stone, 10);
    boxInto(bufs.get('stone'), F, -11.5, 11.5, H, H + 1.6, hd - 0.2, out + 0.9, stone, 0.25);
    const g = bufs.get('stone');
    g.tri(F(-11.5, H + 1.6, out + 0.9), F(11.5, H + 1.6, out + 0.9), F(0, H + 5, out + 0.9), null, null, null, stone);
    bufs.get('roof').quad(F(11.5, H + 1.6, out + 0.9), F(11.5, H + 1.6, hd - 0.2), F(0, H + 5, hd - 0.2), F(0, H + 5, out + 0.9), null, col(ROOFS[2]));
    bufs.get('roof').quad(F(-11.5, H + 1.6, hd - 0.2), F(-11.5, H + 1.6, out + 0.9), F(0, H + 5, out + 0.9), F(0, H + 5, hd - 0.2), null, col(ROOFS[2]));
  }
  if (e.flag) {
    cylInto(pl, F, 0, 0, 0.08, 0.06, b.h + (e.clock || 0) + 4.5, b.h + (e.clock || 0) + 12, [0.85, 0.85, 0.85], 4);
  }
  if (e.marquee) {
    // The canopy over the doors, lit underneath, and the name up the corner.
    boxInto(pl, F, -hw * 0.8, hw * 0.8, 3.6, 4.6, hd, hd + 3.2, [0.85, 0.75, 0.4]);
    boxInto(bufs.get('glow'), F, hw - 2.2, hw - 0.6, 5, b.h + 4, hd + 0.1, hd + 1.0, [1, 0.35, 0.25]);
  }
  if (e.awning) {
    const stripes = [[0.75, 0.2, 0.18], [0.92, 0.9, 0.84], [0.2, 0.42, 0.3], [0.86, 0.66, 0.2]];
    const s = stripes[Math.floor(r() * stripes.length)];
    pl.quad(F(-hw + 0.5, 2.7, hd + 1.9), F(hw - 0.5, 2.7, hd + 1.9), F(hw - 0.5, 3.6, hd + 0.05), F(-hw + 0.5, 3.6, hd + 0.05), null, s);
    pl.quad(F(hw - 0.5, 2.7, hd + 1.9), F(-hw + 0.5, 2.7, hd + 1.9), F(-hw + 0.5, 3.6, hd + 0.05), F(hw - 0.5, 3.6, hd + 0.05), null, s.map((v) => v * 0.6));
  }
  if (e.porch) {
    const pa = (r() - 0.5) * (b.w - 4);
    boxInto(pl, F, pa - 1.6, pa + 1.6, 2.6, 2.85, hd, hd + 2, [0.9, 0.9, 0.88]);
    for (const s of [-1, 1]) boxInto(pl, F, pa + s * 1.4 - 0.1, pa + s * 1.4 + 0.1, 0, 2.6, hd + 1.7, hd + 1.9, [0.95, 0.95, 0.92]);
  }
  if (e.stack) {
    // The works' chimney: round, tapering, banded near the top, and black
    // round its mouth from what has come out of it.
    const sa = hw - 3.2;
    const sc = -hd + 3.2;
    const brk = col(0x7c4434);
    cylInto(pl, F, sa, sc, 2.3, 2.3, 0, 2, brk.map((v) => v * 0.8), 10);
    cylInto(pl, F, sa, sc, 1.9, 1.15, 2, b.h + e.stack, brk, 10, false);
    cylInto(pl, F, sa, sc, 1.32, 1.32, b.h + e.stack - 2.2, b.h + e.stack - 1.6, brk.map((v) => v * 0.7), 10, false);
    cylInto(pl, F, sa, sc, 1.2, 1.2, b.h + e.stack - 0.9, b.h + e.stack, [0.08, 0.075, 0.07], 10, false);
  }
  if (e.cupola) {
    // A bell turret on the ridge.
    const y = b.h + b.roofH - 0.6;
    const white = [0.9, 0.89, 0.84];
    boxInto(pl, F, -1.1, 1.1, y, y + 2.4, -1.1, 1.1, white);
    pl.quad(F(-0.5, y + 0.8, 1.12), F(0.5, y + 0.8, 1.12), F(0.5, y + 2, 1.12), F(-0.5, y + 2, 1.12), null, [0.12, 0.12, 0.14]);
    cylInto(bufs.get('roof'), F, 0, 0, 1.7, 0, y + 2.4, y + 4.4, col(ROOFS[3]), 4, false);
    cylInto(pl, F, 0, 0, 0.05, 0.05, y + 4.4, y + 5.6, [0.3, 0.3, 0.3], 4);
  }
  if (e.cross) {
    // A red cross on white over the door.
    const y = b.h - 3.2;
    const P = (u, v) => F(u, y + v, hd + 0.09);
    pl.quad(P(-2, -2), P(2, -2), P(2, 2), P(-2, 2), null, [0.92, 0.92, 0.9]);
    const red = [0.7, 0.06, 0.05];
    const Q = (u, v) => F(u, y + v, hd + 0.12);
    pl.quad(Q(-1.5, -0.45), Q(1.5, -0.45), Q(1.5, 0.45), Q(-1.5, 0.45), null, red);
    pl.quad(Q(-0.45, -1.5), Q(0.45, -1.5), Q(0.45, 1.5), Q(-0.45, 1.5), null, red);
  }
  if (e.bays) {
    // The engine house doors, scarlet, and the station's name over them.
    const n = e.bays;
    const span = b.w * 0.86;
    for (let k = 0; k < n; k++) {
      const a0 = -span / 2 + (span * k) / n + 0.4;
      const a1 = -span / 2 + (span * (k + 1)) / n - 0.4;
      pl.quad(F(a0, 0.05, hd + 0.08), F(a1, 0.05, hd + 0.08), F(a1, 4.2, hd + 0.08), F(a0, 4.2, hd + 0.08), null, [0.58, 0.07, 0.05]);
      pl.quad(F(a0 + 0.3, 2.6, hd + 0.1), F(a1 - 0.3, 2.6, hd + 0.1), F(a1 - 0.3, 3.8, hd + 0.1), F(a0 + 0.3, 3.8, hd + 0.1), null, [0.15, 0.18, 0.22]);
    }
    boxInto(pl, F, -span / 2, span / 2, 4.5, 5.3, hd, hd + 0.15, [0.85, 0.83, 0.76]);
  }
  if (e.canopy) {
    // The forecourt's canopy on its iron columns, glazed down the middle.
    const span = b.w * 0.8;
    const out = 6;
    boxInto(pl, F, -span / 2, span / 2, 4.4, 4.75, hd, hd + out, [0.3, 0.32, 0.3]);
    pl.quad(F(-span / 2 + 1, 4.77, hd + out * 0.3), F(span / 2 - 1, 4.77, hd + out * 0.3), F(span / 2 - 1, 4.77, hd + out * 0.7), F(-span / 2 + 1, 4.77, hd + out * 0.7), null, [0.35, 0.45, 0.5]);
    for (let a = -span / 2 + 1; a <= span / 2 - 1; a += 7) cylInto(pl, F, a, hd + out - 0.6, 0.13, 0.11, 0, 4.4, [0.2, 0.24, 0.22], 6);
  }
  if (e.bigtank) {
    // A water tower's tank on top of its shaft, and the ladder up to it.
    const top = b.h;
    const tk = [0.62, 0.62, 0.58];
    cylInto(pl, F, 0, 0, 4.2, 5.4, top, top + 1.2, tk.map((v) => v * 0.85), 14);
    cylInto(pl, F, 0, 0, 5.4, 5.4, top + 1.2, top + 7, tk, 14, false);
    cylInto(bufs.get('roof'), F, 0, 0, 5.7, 0.4, top + 7, top + 8.6, col(ROOFS[2]), 14);
    boxInto(pl, F, -0.4, 0.4, 0, top + 1.2, hd + 0.05, hd + 0.25, [0.2, 0.2, 0.2]);
  }
  if (e.dormer && b.roof !== 'flat' && b.w >= b.d) {
    // A dormer in the front slope.
    const S1 = hd + 0.35;
    const H = b.roofH;
    const cf = S1 * 0.5;
    const y0 = b.h + H * 0.5 - 0.2;
    const y1 = y0 + 1.5;
    const da = (r() - 0.5) * Math.max(0, b.w - 4);
    boxInto(pl, F, da - 0.9, da + 0.9, y0, y1, cf - 1.6, cf, tint);
    pl.quad(F(da - 0.55, y0 + 0.3, cf + 0.02), F(da + 0.55, y0 + 0.3, cf + 0.02), F(da + 0.55, y1 - 0.25, cf + 0.02), F(da - 0.55, y1 - 0.25, cf + 0.02), null, [0.12, 0.14, 0.17]);
    const rc = col(ROOFS[b.roofCol] ?? ROOFS[0]);
    bufs.get('roof').quad(F(da + 1.05, y1, cf + 0.15), F(da + 1.05, y1, cf - 1.8), F(da, y1 + 0.75, cf - 1.8), F(da, y1 + 0.75, cf + 0.15), null, rc);
    bufs.get('roof').quad(F(da, y1 + 0.75, cf + 0.15), F(da, y1 + 0.75, cf - 1.8), F(da - 1.05, y1, cf - 1.8), F(da - 1.05, y1, cf + 0.15), null, rc);
  }
  if (e.stand) {
    // A grandstand's raked seating under its roof, open to the pitch.
    const rows = 6;
    for (let k = 0; k < rows; k++) {
      boxInto(pl, F, -hw + 0.4, hw - 0.4, 0, 0.6 + (rows - 1 - k) * 0.7, hd + k * 1.05, hd + (k + 1) * 1.05, k % 2 ? [0.5, 0.48, 0.44] : [0.56, 0.54, 0.5]);
    }
    boxInto(pl, F, -hw - 0.5, hw + 0.5, b.h - 0.3, b.h, -hd, hd + rows * 1.05 + 0.6, [0.34, 0.36, 0.38]);
    for (let a = -hw + 0.6; a <= hw - 0.5; a += 8) cylInto(pl, F, a, hd + rows * 1.05 + 0.3, 0.12, 0.12, 0, b.h - 0.3, [0.25, 0.27, 0.26], 6);
  }
  const brick = col(0x8a4a38);
  if (e.chimney || e.chimneys) {
    const n = e.chimneys ? Math.max(1, Math.floor(b.w / 7)) : 1;
    for (let k = 0; k < n; k++) {
      const ca = n === 1 ? b.w * (r() - 0.5) * 0.5 : -hw + (k + 0.5) * (b.w / n);
      boxInto(pl, F, ca - 0.4, ca + 0.4, b.h, b.h + b.roofH + 1.1, -0.4, 0.4, brick);
      boxInto(pl, F, ca - 0.5, ca + 0.5, b.h + b.roofH + 1.1, b.h + b.roofH + 1.3, -0.5, 0.5, brick.map((v) => v * 0.8));
    }
  }
  if (e.tank) {
    const ta = hw - 3;
    const tc = -hd + 3;
    for (const [sa, sc] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) boxInto(pl, F, ta + sa * 1 - 0.1, ta + sa * 1 + 0.1, b.h + 0.9, b.h + 3, tc + sc - 0.1, tc + sc + 0.1, [0.25, 0.22, 0.2]);
    cylInto(pl, F, ta, tc, 1.5, 1.5, b.h + 3, b.h + 5.6, [0.45, 0.33, 0.24], 10);
    cylInto(pl, F, ta, tc, 1.6, 0, b.h + 5.6, b.h + 6.6, [0.3, 0.25, 0.2], 10, false);
  }
  if (e.door) {
    // A hangar's doors: most of its front, steel, in leaves, shut.
    const dw = hw * 0.86;
    const dh = b.h * 0.9;
    const leaves = 6;
    for (let k = 0; k < leaves; k++) {
      const a0 = -dw + (2 * dw * k) / leaves + 0.08;
      const a1 = -dw + (2 * dw * (k + 1)) / leaves - 0.08;
      const shade = 0.34 + (k % 2) * 0.04;
      pl.quad(F(a0, 0.05, hd + 0.08), F(a1, 0.05, hd + 0.08), F(a1, dh, hd + 0.08), F(a0, dh, hd + 0.08), null, [shade, shade + 0.02, shade + 0.03]);
    }
    boxInto(pl, F, -dw - 0.3, dw + 0.3, dh, dh + 0.5, hd, hd + 0.3, [0.22, 0.24, 0.25]);
  }
  if (e.glass) {
    // A control tower's glazed cab, and the gallery round it.
    const g = Math.min(hw, hd) - 1;
    boxInto(pl, F, -hw - 0.6, hw + 0.6, b.h - 0.2, b.h + 0.15, -hd - 0.6, hd + 0.6, [0.8, 0.8, 0.78]);
    boxInto(pl, F, -g, g, b.h + 0.15, b.h + 3.2, -g, g, [0.18, 0.26, 0.32]);
    boxInto(pl, F, -g - 0.3, g + 0.3, b.h + 3.2, b.h + 3.6, -g - 0.3, g + 0.3, [0.85, 0.85, 0.82]);
  }
  if (e.mast) {
    const top = b.tiers ? b.tiers[b.tiers.length - 1].h : b.h + (e.glass ? 3.6 : 0);
    cylInto(pl, F, 0, 0, 0.35, 0.12, top, top + e.mast, [0.7, 0.7, 0.7], 6);
  }
}

// ---------------------------------------------------------------------------
// Street furniture
// ---------------------------------------------------------------------------

/** One prop's model, in its own frame with its foot at the origin, as a buffer. */
function propModel(t) {
  const b = new Buf();
  const F = (a, y, c) => [a, y, c];
  const iron = [0.12, 0.14, 0.13];
  switch (t) {
    case 'lamp':
      // A cast-iron standard: fluted base, post, crook and lantern.
      cylInto(b, F, 0, 0, 0.22, 0.14, 0, 1.0, iron, 8);
      cylInto(b, F, 0, 0, 0.07, 0.06, 1.0, 4.4, iron, 6);
      boxInto(b, F, -0.05, 0.05, 4.3, 4.4, 0, 0.55, iron);
      cylInto(b, F, 0, 0.55, 0.2, 0.28, 3.95, 4.3, iron, 6);
      break;
    case 'lampglass':
      cylInto(b, F, 0, 0.55, 0.16, 0.2, 3.6, 3.95, [1, 1, 1], 6);
      break;
    case 'tree':
      cylInto(b, F, 0, 0, 0.2, 0.14, 0, 3.4, [0.3, 0.24, 0.18], 6);
      blobInto(b, F, 0, 4.8, 0, 2.3, 2.1, 2.3, [0.150, 0.200, 0.075], 3);
      blobInto(b, F, 0.8, 5.9, 0.4, 1.5, 1.4, 1.5, [0.180, 0.235, 0.085], 5);
      break;
    case 'bigtree':
      cylInto(b, F, 0, 0, 0.32, 0.22, 0, 5, [0.32, 0.26, 0.19], 7);
      blobInto(b, F, 0, 7.2, 0, 3.8, 3.2, 3.8, [0.140, 0.190, 0.070], 7);
      blobInto(b, F, -1.4, 8.6, 0.8, 2.4, 2.1, 2.4, [0.170, 0.225, 0.080], 9);
      blobInto(b, F, 1.5, 8.2, -0.9, 2.2, 2, 2.2, [0.130, 0.175, 0.065], 11);
      break;
    case 'bench':
      boxInto(b, F, -0.9, 0.9, 0.42, 0.48, -0.22, 0.22, [0.45, 0.32, 0.2]);
      boxInto(b, F, -0.9, 0.9, 0.48, 0.9, -0.24, -0.18, [0.45, 0.32, 0.2]);
      for (const s of [-1, 1]) boxInto(b, F, s * 0.8 - 0.04, s * 0.8 + 0.04, 0, 0.45, -0.2, 0.2, iron);
      break;
    case 'car': {
      // A saloon of the thirties: long bonnet, upright cabin, running boards
      // and separate wings. White, to take the colour the instance is given.
      const body = [0.92, 0.92, 0.92];
      boxInto(b, F, -0.82, 0.82, 0.45, 1.05, -2.2, 2.2, body);
      boxInto(b, F, -0.75, 0.75, 1.05, 1.62, -1.35, 0.55, body);
      boxInto(b, F, -0.7, 0.7, 1.12, 1.52, -1.3, 0.5, [0.15, 0.18, 0.22]);
      boxInto(b, F, -0.95, 0.95, 0.32, 0.4, -1.4, 1.4, [0.1, 0.1, 0.1]);
      boxInto(b, F, -0.5, 0.5, 0.6, 1.0, 2.2, 2.32, [0.6, 0.6, 0.58]);
      for (const [sa, sc] of [[-1, -1.45], [1, -1.45], [-1, 1.45], [1, 1.45]]) {
        cylInto(b, (a, y, c) => [a, y, c], sa * 0.85, sc, 0.36, 0.36, 0, 0.0001, [0.05, 0.05, 0.05], 8, false);
        boxInto(b, F, sa * 0.85 - 0.12, sa * 0.85 + 0.12, 0, 0.72, sc - 0.36, sc + 0.36, [0.06, 0.06, 0.06]);
      }
      break;
    }
    case 'phone':
      boxInto(b, F, -0.5, 0.5, 0, 2.4, -0.5, 0.5, [0.72, 0.1, 0.08]);
      boxInto(b, F, -0.42, 0.42, 0.9, 2.1, 0.5, 0.52, [0.2, 0.25, 0.3]);
      cylInto(b, F, 0, 0, 0.62, 0.3, 2.4, 2.7, [0.72, 0.1, 0.08], 4, true);
      break;
    case 'pillar':
      cylInto(b, F, 0, 0, 0.28, 0.28, 0, 1.45, [0.72, 0.1, 0.08], 10);
      cylInto(b, F, 0, 0, 0.32, 0.1, 1.45, 1.7, [0.72, 0.1, 0.08], 10);
      break;
    case 'hydrant':
      cylInto(b, F, 0, 0, 0.14, 0.12, 0, 0.75, [0.75, 0.15, 0.1], 8);
      cylInto(b, F, 0, 0, 0.16, 0.02, 0.75, 0.9, [0.75, 0.15, 0.1], 8, false);
      break;
    case 'crane': {
      // A travelling portal crane: four legs straddling its rails, the
      // machinery house on the portal, and its jib out over the quay.
      const paint = [0.62, 0.42, 0.16];
      for (const [sa, sc] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
        boxInto(b, F, sa * 4 - 0.4, sa * 4 + 0.4, 0, 11, sc * 4 - 0.4, sc * 4 + 0.4, paint);
      }
      boxInto(b, F, -4.6, 4.6, 11, 12.4, -4.6, 4.6, paint);
      boxInto(b, F, -2.8, 2.8, 12.4, 17, -3.5, 2.5, [0.7, 0.68, 0.62]);
      boxInto(b, F, -2.9, 2.9, 17, 17.4, -3.6, 2.6, [0.3, 0.3, 0.3]);
      // The A-frame and the jib, raked up out over the water.
      boxInto(b, F, -0.5, 0.5, 17.4, 22, 0, 1, paint);
      const jib = (t) => [0, 15 + t * 14, 2.6 + t * 28];
      for (let k = 0; k < 6; k++) {
        const p0 = jib(k / 6);
        const p1 = jib((k + 1) / 6);
        boxInto(b, F, -0.45, 0.45, p0[1], p1[1] + 0.9, p0[2], p1[2], paint);
      }
      cylInto(b, F, 0, 30.4, 0.05, 0.05, 6, 29, [0.1, 0.1, 0.1], 3);
      boxInto(b, F, -0.5, 0.5, 5.4, 6, 29.9, 30.9, [0.15, 0.15, 0.15]);
      break;
    }
    case 'bollard':
      cylInto(b, F, 0, 0, 0.3, 0.26, 0, 0.6, [0.15, 0.15, 0.15], 8);
      cylInto(b, F, 0, 0, 0.38, 0.38, 0.6, 0.72, [0.15, 0.15, 0.15], 8);
      break;
    case 'kiosk':
      boxInto(b, F, -1.4, 1.4, 0, 2.4, -1.1, 1.1, [0.22, 0.38, 0.28]);
      boxInto(b, F, -1.2, 1.2, 1.0, 2.0, 1.1, 1.14, [0.85, 0.82, 0.7]);
      cylInto(b, F, 0, 0, 2.3, 0.2, 2.4, 3.3, [0.22, 0.38, 0.28], 6, false);
      break;
    case 'fountain': {
      const stone = [0.78, 0.75, 0.68];
      for (let k = 0; k < 16; k++) {
        const a0 = (k / 16) * Math.PI * 2;
        const a1 = ((k + 1) / 16) * Math.PI * 2;
        const R = 5.5;
        const p = (a, r, y) => [Math.cos(a) * r, y, Math.sin(a) * r];
        b.quad(p(a1, R, 0), p(a0, R, 0), p(a0, R, 0.7), p(a1, R, 0.7), null, stone);
        b.quad(p(a1, R, 0.7), p(a0, R, 0.7), p(a0, R - 0.5, 0.7), p(a1, R - 0.5, 0.7), null, stone);
        b.tri([0, 0.5, 0], p(a1, R - 0.5, 0.5), p(a0, R - 0.5, 0.5), null, null, null, [0.35, 0.5, 0.58]);
      }
      cylInto(b, F, 0, 0, 0.6, 0.45, 0, 2.2, stone, 10);
      cylInto(b, F, 0, 0, 1.8, 0.4, 2.2, 2.6, stone, 12);
      cylInto(b, F, 0, 0, 0.3, 0.1, 2.6, 3.6, [0.6, 0.75, 0.85], 8);
      break;
    }
    case 'statue':
      boxInto(b, F, -1.6, 1.6, 0, 0.6, -1.6, 1.6, [0.7, 0.68, 0.62]);
      boxInto(b, F, -1.0, 1.0, 0.6, 3.6, -1.0, 1.0, [0.78, 0.75, 0.68]);
      cylInto(b, F, 0, 0, 0.45, 0.35, 3.6, 5.4, [0.35, 0.45, 0.38], 8);
      blobInto(b, F, 0, 5.75, 0, 0.32, 0.38, 0.32, [0.35, 0.45, 0.38], 2);
      break;
    case 'bandstand': {
      const white = [0.92, 0.92, 0.88];
      cylInto(b, F, 0, 0, 5, 5, 0, 1, [0.75, 0.72, 0.66], 8);
      for (let k = 0; k < 8; k++) {
        const a = (k / 8) * Math.PI * 2;
        cylInto(b, F, Math.cos(a) * 4.5, Math.sin(a) * 4.5, 0.12, 0.12, 1, 4.2, white, 6);
      }
      cylInto(b, F, 0, 0, 5.6, 0, 4.2, 6.6, [0.35, 0.55, 0.45], 8, false);
      break;
    }
    case 'hedge':
      blobInto(b, F, 0, 0.55, 0, 1.75, 0.6, 0.55, [0.2, 0.33, 0.16], 13);
      break;
    case 'busstop': {
      // A shelter: a back panel, a roof on two posts, and the stop's flag.
      const frame = [0.2, 0.3, 0.24];
      for (const sa of [-1.5, 1.5]) boxInto(b, F, sa - 0.06, sa + 0.06, 0, 2.3, -0.7, -0.58, frame);
      boxInto(b, F, -1.6, 1.6, 0.2, 2.2, -0.72, -0.66, [0.45, 0.55, 0.6]);
      boxInto(b, F, -1.7, 1.7, 2.3, 2.42, -0.9, 0.5, frame);
      boxInto(b, F, -1.2, 1.2, 0.45, 0.52, -0.6, -0.3, [0.45, 0.32, 0.2]);
      cylInto(b, F, 2.2, 0.3, 0.05, 0.05, 0, 2.6, [0.6, 0.6, 0.6], 5);
      boxInto(b, F, 2.0, 2.4, 2.25, 2.75, 0.28, 0.32, [0.75, 0.12, 0.1]);
      break;
    }
    case 'hoarding':
      // An advertising hoarding: a poster on a board on two legs. The poster
      // takes the colour the instance is given.
      for (const sa of [-2.2, 2.2]) boxInto(b, F, sa - 0.1, sa + 0.1, 0, 4.2, -0.15, 0.05, [0.4, 0.4, 0.38]);
      boxInto(b, F, -3.2, 3.2, 1.2, 4.4, -0.1, 0.05, [0.92, 0.92, 0.92]);
      boxInto(b, F, -2.9, 2.9, 1.4, 4.2, 0.05, 0.09, [0.95, 0.95, 0.95]);
      break;
    case 'bus': {
      // A double-decker, scarlet, with a cream band and two decks of windows.
      const red = [0.62, 0.08, 0.06];
      boxInto(b, F, -1.25, 1.25, 0.35, 4.3, -4.6, 4.6, red);
      boxInto(b, F, -1.27, 1.27, 1.25, 2.2, -4.3, 4.2, [0.15, 0.18, 0.22]);
      boxInto(b, F, -1.27, 1.27, 2.9, 3.8, -4.4, 4.4, [0.15, 0.18, 0.22]);
      boxInto(b, F, -1.28, 1.28, 2.45, 2.7, -4.62, 4.62, [0.86, 0.8, 0.62]);
      for (const sc of [-3, 3]) for (const sa of [-1, 1]) boxInto(b, F, sa * 1.1 - 0.15, sa * 1.1 + 0.15, 0, 0.9, sc - 0.45, sc + 0.45, [0.06, 0.06, 0.06]);
      break;
    }
    case 'lorry': {
      // A lorry: the cab, the bonnet ahead of it and a flat bed under a
      // sheeted load. White, to take the colour the instance is given.
      const body = [0.9, 0.9, 0.9];
      boxInto(b, F, -1.1, 1.1, 0.7, 2.6, 1.4, 3.0, body);
      boxInto(b, F, -1.0, 1.0, 1.6, 2.4, 2.98, 3.02, [0.15, 0.18, 0.22]);
      boxInto(b, F, -0.75, 0.75, 0.7, 1.7, 3.0, 4.2, body);
      boxInto(b, F, -1.15, 1.15, 0.8, 1.05, -3.6, 1.4, [0.32, 0.28, 0.22]);
      boxInto(b, F, -1.05, 1.05, 1.05, 2.4, -3.4, 1.2, [0.42, 0.44, 0.36]);
      for (const sc of [-2.6, -1.4, 3.3]) for (const sa of [-1, 1]) boxInto(b, F, sa * 1.0 - 0.17, sa * 1.0 + 0.17, 0, 0.95, sc - 0.47, sc + 0.47, [0.06, 0.06, 0.06]);
      break;
    }
    case 'ambulance': {
      const cream = [0.88, 0.86, 0.78];
      boxInto(b, F, -1.0, 1.0, 0.45, 2.5, -2.6, 1.6, cream);
      boxInto(b, F, -0.85, 0.85, 0.45, 1.6, 1.6, 2.8, cream);
      boxInto(b, F, -0.9, 0.9, 1.6, 2.3, 1.55, 1.65, [0.15, 0.18, 0.22]);
      for (const sa of [-1, 1]) {
        boxInto(b, F, sa * 1.0 - 0.02, sa * 1.0 + 0.02, 1.3, 2.1, -1.2, -0.4, [0.7, 0.06, 0.05]);
        for (const sc of [-1.8, 1.9]) boxInto(b, F, sa * 0.9 - 0.15, sa * 0.9 + 0.15, 0, 0.75, sc - 0.38, sc + 0.38, [0.06, 0.06, 0.06]);
      }
      break;
    }
    case 'engine': {
      // A fire engine, with its ladder on top and its bell.
      const red = [0.66, 0.07, 0.05];
      boxInto(b, F, -1.1, 1.1, 0.5, 2.3, -3.4, 2.2, red);
      boxInto(b, F, -0.9, 0.9, 0.5, 1.7, 2.2, 3.4, red);
      boxInto(b, F, -1.0, 1.0, 1.7, 2.4, 2.15, 2.25, [0.15, 0.18, 0.22]);
      for (const sa of [-0.55, 0.55]) boxInto(b, F, sa - 0.06, sa + 0.06, 2.35, 2.5, -3.8, 2.0, [0.8, 0.78, 0.7]);
      for (let k = 0; k < 10; k++) boxInto(b, F, -0.55, 0.55, 2.38, 2.46, -3.6 + k * 0.6, -3.55 + k * 0.6, [0.8, 0.78, 0.7]);
      cylInto(b, F, 0.6, 2.6, 0.18, 0.08, 1.7, 2.0, [0.85, 0.7, 0.3], 8);
      for (const sc of [-2.4, 2.6]) for (const sa of [-1, 1]) boxInto(b, F, sa * 1.0 - 0.17, sa * 1.0 + 0.17, 0, 0.95, sc - 0.47, sc + 0.47, [0.06, 0.06, 0.06]);
      break;
    }
    case 'stall': {
      // A market stall: trestles, a counter of produce and a striped awning
      // that takes the instance's colour.
      boxInto(b, F, -1.4, 1.4, 0.85, 0.95, -0.7, 0.7, [0.55, 0.42, 0.28]);
      for (let k = 0; k < 6; k++) blobInto(b, F, -1.1 + k * 0.44, 1.05, 0.1, 0.2, 0.12, 0.25, k % 2 ? [0.7, 0.42, 0.15] : [0.35, 0.5, 0.18], k + 3);
      for (const [sa, sc] of [[-1.3, -0.6], [1.3, -0.6], [-1.3, 0.6], [1.3, 0.6]]) boxInto(b, F, sa - 0.05, sa + 0.05, 0, sc < 0 ? 2.3 : 2.0, sc - 0.05, sc + 0.05, [0.35, 0.28, 0.2]);
      b.quad(F(-1.5, 2.0, 0.85), F(1.5, 2.0, 0.85), F(1.5, 2.35, -0.75), F(-1.5, 2.35, -0.75), null, [0.95, 0.95, 0.95]);
      b.quad(F(1.5, 2.0, 0.85), F(-1.5, 2.0, 0.85), F(-1.5, 2.35, -0.75), F(1.5, 2.35, -0.75), null, [0.7, 0.7, 0.7]);
      break;
    }
    case 'goal': {
      const white = [0.95, 0.95, 0.92];
      for (const sa of [-3.66, 3.66]) boxInto(b, F, sa - 0.06, sa + 0.06, 0, 2.44, -0.06, 0.06, white);
      boxInto(b, F, -3.7, 3.7, 2.38, 2.5, -0.06, 0.06, white);
      b.quad(F(-3.66, 0, -1.8), F(3.66, 0, -1.8), F(3.66, 2.44, -0.05), F(-3.66, 2.44, -0.05), null, [0.75, 0.75, 0.72]);
      break;
    }
    case 'flag':
      cylInto(b, F, 0, 0, 0.03, 0.03, 0, 1.5, [0.9, 0.9, 0.9], 4);
      b.quad(F(0, 1.1, 0), F(0, 1.1, 0.45), F(0, 1.45, 0.45), F(0, 1.45, 0), null, [0.85, 0.75, 0.1]);
      b.quad(F(0, 1.1, 0.45), F(0, 1.1, 0), F(0, 1.45, 0), F(0, 1.45, 0.45), null, [0.85, 0.75, 0.1]);
      break;
    case 'crates':
      boxInto(b, F, -0.8, 0.8, 0, 1.2, -0.6, 0.6, [0.5, 0.38, 0.24]);
      boxInto(b, F, 0.85, 2.0, 0, 1.0, -0.5, 0.5, [0.45, 0.34, 0.22]);
      boxInto(b, F, -0.5, 0.5, 1.2, 2.1, -0.45, 0.45, [0.55, 0.42, 0.27]);
      cylInto(b, F, -1.5, 0.2, 0.35, 0.35, 0, 1.0, [0.25, 0.3, 0.28], 10);
      break;
    case 'clock':
      // A street clock on its column, outside the station.
      cylInto(b, F, 0, 0, 0.18, 0.12, 0, 3.4, [0.15, 0.18, 0.16], 8);
      boxInto(b, F, -0.45, 0.45, 3.4, 4.3, -0.2, 0.2, [0.15, 0.18, 0.16]);
      b.quad(F(-0.35, 3.5, 0.21), F(0.35, 3.5, 0.21), F(0.35, 4.2, 0.21), F(-0.35, 4.2, 0.21), null, [0.93, 0.92, 0.85]);
      b.quad(F(0.35, 3.5, -0.21), F(-0.35, 3.5, -0.21), F(-0.35, 4.2, -0.21), F(0.35, 4.2, -0.21), null, [0.93, 0.92, 0.85]);
      break;
    default:
      boxInto(b, F, -0.3, 0.3, 0, 1, -0.3, 0.3, [0.5, 0.5, 0.5]);
  }
  return b;
}

/** What goes on wheels, and burns and is thrown over by a burst rather than knocked down. */
const VEHICLES = new Set(['car', 'lorry', 'bus', 'ambulance', 'engine']);
/** Lorries' paint: works liveries, darker and duller than a private car's. */
const LORRY_COLOURS = [0x3d4a36, 0x6a5232, 0x2e3e5c, 0x6e2a20, 0x5a5a52, 0x8a7a50];
/** Posters on the hoardings, and the stripes of the stall awnings. */
const POSTERS = [0xc8a040, 0x3b6ea8, 0xb84030, 0x5a8a50];
const AWNINGS = [0xb83a30, 0x2f6a48, 0x2e4f8a, 0xc49030];

const CAR_COLOURS = [0x1c1c1e, 0x2a3b2e, 0x5a1e1a, 0x24304a, 0x7a7466, 0x3e2f24];

// ---------------------------------------------------------------------------
// The view
// ---------------------------------------------------------------------------

const CHUNK = 140;
/** Inside this far (metres past a chunk's edge) a chunk of the town is drawn in full. */
const LOD_NEAR = 480;
/** Past this, not drawn at all. */
const LOD_GONE = 14000;
/** How far either side of a line the switch is held, so it does not flicker. */
const LOD_SLACK = 40;
/** Street furniture is drawn inside this far of the edge of its patch of town. */
const PROPS_NEAR = 520;
/** The patches the heavy furniture -- trees, vehicles, hedges, lamps -- is drawn in, metres. */
const PROP_CELL = 400;
const HEAVY_PROPS = new Set(['tree', 'bigtree', 'car', 'lorry', 'bus', 'hedge', 'lamp', 'ambulance', 'engine', 'crane', 'stall']);
/** Past this far from the edge of its patch, a tree or a vehicle is drawn as a stand-in (lowProp). */
const PROP_LOW = 150;
/** Cars and buses on the move are drawn inside this far of the eye. */
const TRAFFIC_NEAR = 700;
const DEBRIS_MAX = 2000;
const tmpM = new THREE.Matrix4();
const tmpQ = new THREE.Quaternion();
const tmpE = new THREE.Euler();
const tmpV = new THREE.Vector3();
const tmpS = new THREE.Vector3();
const tmpC = new THREE.Color();

/**
 * A tree or a vehicle as it is drawn from a hundred and fifty metres and
 * more: its own size, as a couple of boxes or a trunk and a lump of crown,
 * a few dozen triangles where the model is eight or nine hundred.
 */
function lowProp(t, full) {
  full.computeBoundingBox();
  const bb = full.boundingBox;
  const buf = new Buf();
  const F = (a, y, c) => [a, y, c];
  const [x0, y0, z0] = [bb.min.x, bb.min.y, bb.min.z];
  const [x1, y1, z1] = [bb.max.x, bb.max.y, bb.max.z];
  const H = y1 - y0;
  if (t === 'tree' || t === 'bigtree') {
    const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
    const rx = (x1 - x0) / 2, rz = (z1 - z0) / 2;
    const tw = Math.max(0.15, Math.min(rx, rz) * 0.12);
    boxInto(buf, F, cx - tw, cx + tw, y0, y0 + H * 0.45, cz - tw, cz + tw, [0.22, 0.16, 0.1]);
    blobInto(buf, F, cx, y0 + H * 0.64, cz, rx * 0.95, H * 0.36, rz * 0.95, [0.120, 0.160, 0.058], 3);
  } else {
    // A body, and a cab or a glasshouse on it: white, so the instance's own
    // paint comes through as it does on the model.
    const long = (z1 - z0) >= (x1 - x0);
    boxInto(buf, F, x0, x1, y0 + H * 0.12, y0 + H * 0.6, z0, z1, [0.85, 0.85, 0.85]);
    if (long) boxInto(buf, F, x0 + (x1 - x0) * 0.08, x1 - (x1 - x0) * 0.08, y0 + H * 0.6, y1, z0 + (z1 - z0) * 0.25, z1 - (z1 - z0) * 0.3, [0.3, 0.32, 0.34]);
    else boxInto(buf, F, x0 + (x1 - x0) * 0.25, x1 - (x1 - x0) * 0.3, y0 + H * 0.6, y1, z0 + (z1 - z0) * 0.08, z1 - (z1 - z0) * 0.08, [0.3, 0.32, 0.34]);
    boxInto(buf, F, x0 + 0.05, x1 - 0.05, y0, y0 + H * 0.14, z0 + 0.1, z1 - 0.1, [0.06, 0.06, 0.06]);
  }
  return buf.geometry();
}

export class WorksView {
  /**
   * `fx` is the battle's effects (dust, smoke, splashes); `flames` its fires.
   */
  constructor(scene, world, { effects = null, flames = null, time = 'day' } = {}) {
    this.scene = scene;
    this.world = world;
    this.fx = effects;
    this.flames = flames;
    this.night = time === 'night' || time === 'dusk';
    LIT = this.night;
    this.group = new THREE.Group();
    this.group.name = 'works';
    scene.add(this.group);
    this.mats = this.materials();
    this.plans = cityPlans(world);
    this.chunks = new Map();
    this.dirty = new Set();
    this.falling = [];
    this.recent = new Map();
    this.smoulder = 0;
    // What each building looked like when it was last drawn, so a change can
    // be drawn as a change. Not read off the world: in a standalone build the
    // world is the simulation's own, and it has already moved on by the time
    // the event arrives.
    this.known = new Map();
    for (const id in world.ruin?.b || {}) this.known.set(Number(id), { ...world.ruin.b[id] });
    if (this.plans.length) {
      for (const plan of this.plans) {
        this.surface(plan);
        for (const b of plan.buildings) {
          const k = this.chunkOf(b);
          if (!this.chunks.has(k)) this.chunks.set(k, { list: [], group: null });
          this.chunks.get(k).list.push(b);
        }
      }
      for (const [k, ch] of this.chunks) {
        // Its middle and its reach, for how far off it is.
        let x = 0, z = 0;
        for (const b of ch.list) { x += b.x; z += b.z; }
        ch.cx = x / ch.list.length;
        ch.cz = z / ch.list.length;
        ch.cy = ch.list[0].level;
        ch.r = Math.max(...ch.list.map((b) => Math.hypot(b.x - ch.cx, b.z - ch.cz) + Math.hypot(b.w, b.d) / 2));
        ch.near = true;
        this.buildChunk(k);
      }
      // Each town's middle and reach, for its furniture and its traffic.
      this.sites = this.plans.map((plan) => { const o = cityToWorld(plan.city, 0, 0); return { plan, x: o.x, z: o.z, r: Math.hypot(plan.W, plan.D) / 2 }; });
      this.props();
      this.traffic();
      // The people in its streets. See civilians.js.
      try { this.civilians = new Civilians(scene, world, this.plans); } catch (e) { this.civilians = null; }
    }
    this.walls = [];
    this.wallDirty = new Set();
    this.wallTops = this.intactTops();
    (world.works?.walls || []).forEach((_, ri) => this.buildWall(ri));
    this.debris = this.debrisField();
    // Walls, floors and roofs coming down in pieces (see collapse.js), and
    // where the shells have gone into the walls still standing.
    this.collapser = new Collapse(this.group, world, this.mats, effects);
    this.scars = new Map();
    this.scarDirty = new Set();
    this.scarT = 0;
    this.eye = null;
  }

  materials() {
    const std = (map, extra = {}) => new THREE.MeshStandardMaterial({
      map, vertexColors: true, roughness: 0.92, metalness: 0, ...extra,
    });
    const m = {};
    // Painted at twice the ground's size: a facade is looked at from the
    // street, close to, and at a hundred and twenty-eight pixels a bay its
    // bricks and glazing bars went to mush.
    for (const k of Object.keys(FACADE)) m[k] = std(canvasTexture(`f-${k}`, FACADE[k], 256, 256));
    m.roof = std(canvasTexture('g-roof', GROUND.roof));
    m.plain = std(null);
    // The marks the battle leaves on the sea walls: laid over the faces they
    // mark, seen from either side whichever way a run was traced.
    m.scar = std(null, {
      side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3,
    });
    m.glow = new THREE.MeshBasicMaterial({ vertexColors: true });
    // A lit window: a hair in front of its wall, and drawn over it.
    m.lit = new THREE.MeshBasicMaterial({
      vertexColors: true, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    });
    const ground = (k) => std(canvasTexture(`g-${k}`, GROUND[k]), {
      polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    });
    m.asphalt = ground('asphalt');
    m.slab = ground('slab');
    m.grass = ground('grass');
    m.setts = ground('setts');
    m.gravel = ground('gravel');
    m.kerb = std(canvasTexture('g-slab', GROUND.slab));
    m.concrete = std(canvasTexture('g-concrete', GROUND.concrete));
    return m;
  }

  chunkOf(b) {
    return `${b.city},${Math.floor(b.u / CHUNK)},${Math.floor(b.v / CHUNK)}`;
  }

  /** (Re)build one chunk of the town as it now stands. */
  buildChunk(k) {
    const ch = this.chunks.get(k);
    if (!ch) return;
    if (ch.group) {
      this.group.remove(ch.group);
      ch.group.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
    }
    const bufs = new Bufs();
    LIT = this.night;
    for (const b of ch.list) buildingInto(bufs, b, b.level, ruinOf(this.world, b.id), this.scars?.get(b.id));
    ch.group = bufs.meshes(this.mats);
    ch.group.visible = ch.near !== false;
    this.group.add(ch.group);
    // The far one is made again from what is standing now, when it is next wanted.
    this.dropFar(ch);
    if (!ch.group.visible) this.buildFar(ch);
  }

  /** The chunk as it is seen from far off: see farInto. */
  buildFar(ch) {
    this.dropFar(ch);
    const bufs = new Bufs();
    for (const b of ch.list) farInto(bufs, b, b.level, ruinOf(this.world, b.id));
    ch.far = bufs.meshes(this.mats);
    this.group.add(ch.far);
  }

  dropFar(ch) {
    if (!ch.far) return;
    this.group.remove(ch.far);
    ch.far.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
    ch.far = null;
  }

  /**
   * Detail by distance. A chunk of the town inside a few hundred metres of
   * the eye is drawn as it is; further off it is drawn as boxes (farInto),
   * and past the edge of the world nobody can see, not at all. A town's
   * street furniture and its traffic are only drawn near it: a car is a
   * pixel at a kilometre, and a town's worth of them are a quarter of a
   * million triangles.
   */
  lod(camera) {
    const eye = camera?.position;
    if (!eye) return;
    for (const ch of this.chunks.values()) {
      if (!ch.group) continue;
      const d = Math.max(0, Math.hypot(ch.cx - eye.x, ch.cz - eye.z, (ch.cy - eye.y) * 0.5) - ch.r);
      const near = ch.near ? d < LOD_NEAR + LOD_SLACK : d < LOD_NEAR - LOD_SLACK;
      const gone = d > LOD_GONE;
      if (near !== ch.near) ch.near = near;
      ch.group.visible = near && !gone;
      if (!near && !gone && !ch.far) this.buildFar(ch);
      if (ch.far) ch.far.visible = !near && !gone;
    }
    for (const s of this.propLods || []) {
      const d = Math.max(0, Math.hypot(s.x - eye.x, s.z - eye.z, (eye.y - (s.y ?? eye.y)) * 0.5) - s.r);
      s.near = s.near ? d < PROPS_NEAR + LOD_SLACK : d < PROPS_NEAR - LOD_SLACK;
      for (const m of s.meshes) {
        m.visible = s.near;
        // Close to, the model; further off, its stand-in.
        const want = d > PROP_LOW && m.userData.low ? m.userData.low : m.userData.full;
        if (want && m.geometry !== want) m.geometry = want;
      }
    }
    // The traffic: on while any town is near enough for any of it to be seen.
    const anyNear = (this.sites || []).some((s) => Math.hypot(s.x - eye.x, s.z - eye.z) - s.r < TRAFFIC_NEAR);
    for (const m of this.carMeshes || []) m.visible = anyNear;
    this.trafficOn = anyNear;
    this.eye = eye;
  }

  // ---- the ground: streets, pavements and kerbs, lawns and paving

  surface(plan) {
    const { nu, nv, surf, W, D, level: L, city } = plan;
    const KIND = {
      [SURF.road]: 'asphalt', [SURF.walk]: 'slab', [SURF.lawn]: 'grass', [SURF.plaza]: 'setts',
      [SURF.yard]: 'gravel', [SURF.path]: 'gravel', [SURF.median]: 'grass',
      [SURF.runway]: 'slab', [SURF.mark]: 'slab',
    };
    const TILE = { asphalt: 6, slab: 3, grass: 5, setts: 2.5, gravel: 4 };
    const bufs = new Bufs();
    const P = (u, y, v) => {
      const w = cityToWorld(city, u, v);
      return [w.x, y, w.z];
    };
    const uvAt = (u, v, k) => {
      const w = cityToWorld(city, u, v);
      return [w.x / TILE[k], w.z / TILE[k]];
    };
    // Row by row, each run of one kind of surface as one quad.
    for (let j = 0; j < nv; j++) {
      let i = 0;
      while (i < nu) {
        const t = surf[j * nu + i];
        let e = i + 1;
        while (e < nu && surf[j * nu + e] === t) e++;
        if (t) {
          const k = KIND[t];
          const y = L + 0.04 + SURF_RISE[t];
          const u0 = -W / 2 + i * SURF_CELL;
          const u1 = -W / 2 + e * SURF_CELL;
          const v0 = -D / 2 + j * SURF_CELL;
          const v1 = v0 + SURF_CELL;
          const c = t === SURF.path ? [0.92, 0.86, 0.74] : t === SURF.median ? [0.95, 1, 0.95]
            : t === SURF.runway ? [0.58, 0.58, 0.56] : t === SURF.mark ? [1, 1, 1] : [1, 1, 1];
          bufs.get(k).quad(P(u0, y, v1), P(u1, y, v1), P(u1, y, v0), P(u0, y, v0),
            [uvAt(u0, v1, k), uvAt(u1, v1, k), uvAt(u1, v0, k), uvAt(u0, v0, k)], c);
        }
        i = e;
      }
    }
    // Kerbs: wherever two cells meet at different heights, the face between them.
    const rise = (i, j) => (i < 0 || j < 0 || i >= nu || j >= nv ? -1 : surf[j * nu + i] ? SURF_RISE[surf[j * nu + i]] : -1);
    const kerb = bufs.get('kerb');
    const stoneC = [0.82, 0.8, 0.76];
    for (let j = 0; j < nv; j++) {
      for (let i = 0; i < nu; i++) {
        const h = rise(i, j);
        if (h < 0) continue;
        const v0 = -D / 2 + j * SURF_CELL;
        const u0 = -W / 2 + i * SURF_CELL;
        // Each face is drawn by the higher cell, facing the lower one.
        for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
          const o = rise(i + di, j + dj);
          if (o < 0 || o >= h - 0.01) continue;
          const yl = L + 0.04 + o;
          const yh = L + 0.04 + h;
          let a, b2;
          if (di === 1) { a = [u0 + SURF_CELL, v0 + SURF_CELL]; b2 = [u0 + SURF_CELL, v0]; }
          if (di === -1) { a = [u0, v0]; b2 = [u0, v0 + SURF_CELL]; }
          if (dj === 1) { a = [u0, v0 + SURF_CELL]; b2 = [u0 + SURF_CELL, v0 + SURF_CELL]; }
          if (dj === -1) { a = [u0 + SURF_CELL, v0]; b2 = [u0, v0]; }
          kerb.quad(P(a[0], yl, a[1]), P(b2[0], yl, b2[1]), P(b2[0], yh, b2[1]), P(a[0], yh, a[1]),
            [[0, 0], [1, 0], [1, 0.1], [0, 0.1]], stoneC);
        }
      }
    }
    const g = bufs.meshes(this.mats);
    g.traverse((o) => { if (o.isMesh) o.renderOrder = 1; });
    this.group.add(g);
  }

  // ---- street furniture

  props() {
    this.prop = [];
    // Every town's furniture together, one instanced mesh to a kind of it,
    // each piece with the town it stands in.
    // One instanced mesh to a kind of it in each town, so a town off the
    // screen or far away is not drawn at all (see lod).
    const types = {};
    const all = {};
    for (const plan of this.plans) {
      for (const p of plan.props) {
        const t = p.t === 'tree' && p.big ? 'bigtree' : p.t;
        const cell = HEAVY_PROPS.has(t) ? `${Math.floor(p.u / PROP_CELL)},${Math.floor(p.v / PROP_CELL)}` : 'all';
        const key = `${t}|${this.plans.indexOf(plan)}|${cell}`;
        (types[key] || (types[key] = [])).push({ p, plan });
        (all[t] || (all[t] = [])).push({ p, plan });
      }
    }
    const geos = {};
    const mats = {};
    const vehMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, metalness: 0.3 });
    this.inst = {};
    this.lampMeshes = [];
    for (const [key, list] of Object.entries(types)) {
      const t = key.split('|')[0];
      const site = Number(key.split('|')[1]);
      const geo = geos[t] || (geos[t] = propModel(t).geometry());
      const low = HEAVY_PROPS.has(t) && t !== 'lamp' && t !== 'hedge' && t !== 'stall'
        ? (geos[`low:${t}`] || (geos[`low:${t}`] = lowProp(t, geo))) : null;
      const mat = mats[t] || (mats[t] = VEHICLES.has(t) ? vehMat : this.mats.plain);
      const mesh = new THREE.InstancedMesh(geo, mat, list.length);
      mesh.userData.site = site;
      mesh.userData.full = geo;
      mesh.userData.low = low;
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      const entries = list.map(({ p, plan }, k) => {
        const rise = SURF_RISE[plan.surfAt(p.u, p.v)] || 0;
        const e = {
          p, t, k, mesh, x: p.x, y: plan.level + 0.04 + rise, z: p.z, yaw: p.yaw,
          tilt: 0, tiltDir: 0, spin: 0, roll: 0, gone: false, burnt: false, fallMax: 0,
        };
        this.prop.push(e);
        return e;
      });
      mesh.userData.entries = entries;
      this.inst[key] = mesh;
      if (t === 'lamp') this.lampMeshes.push(mesh);
      // The ones painted one at a time: each car and lorry its own colour,
      // each poster and awning its own. The rest of the vehicles are painted
      // in their model, and start white so a fire can blacken them.
      const pal = t === 'car' ? CAR_COLOURS : t === 'lorry' ? LORRY_COLOURS
        : t === 'hoarding' ? POSTERS : t === 'stall' ? AWNINGS : null;
      if (pal || VEHICLES.has(t)) {
        entries.forEach((e) => {
          if (pal) tmpC.setHex(pal[(e.p.c || 0) % pal.length]); else tmpC.setRGB(1, 1, 1);
          mesh.setColorAt(e.k, tmpC);
        });
      }
      entries.forEach((e) => this.place(e));
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
      mesh.computeBoundingSphere();
      this.group.add(mesh);
    }
    // The lamps' glass: lit at dusk and through the night.
    if (this.lampMeshes.length) {
      const gGeo = propModel('lampglass').geometry();
      const gMat = new THREE.MeshBasicMaterial({ color: this.night ? 0xffd890 : 0xb8c2c8 });
      for (const lm of this.lampMeshes) {
        const glass = new THREE.InstancedMesh(gGeo, gMat, lm.count);
        glass.userData.site = lm.userData.site;
        lm.userData.glass = glass;
        lm.userData.entries.forEach((e) => this.place(e));
        glass.instanceMatrix.needsUpdate = true;
        glass.computeBoundingSphere();
        this.group.add(glass);
      }
    }
    // Where each patch of furniture is, and how far it reaches, for drawing
    // it only near the eye (see lod).
    this.propLods = [];
    for (const m of this.group.children) {
      const entries = m.isInstancedMesh && m.userData.entries;
      if (!entries?.length) continue;
      let x = 0, z = 0;
      for (const e of entries) { x += e.x; z += e.z; }
      x /= entries.length; z /= entries.length;
      let r = 0;
      for (const e of entries) r = Math.max(r, Math.hypot(e.x - x, e.z - z));
      const meshes = m.userData.glass ? [m, m.userData.glass] : [m];
      this.propLods.push({ meshes, x, z, r: r + 6, near: true });
    }
    void all;
    this.moving = new Set();
    // Anything standing where a building has already been cleared, or one is
    // already down, goes as it would have.
    for (const b of this.plans.flatMap((plan) => plan.buildings)) {
      const r = ruinOf(this.world, b.id);
      if (r?.c) this.clearProps(b.x, b.z, Math.hypot(b.w, b.d) / 2 + 2);
    }
  }

  // ---- traffic

  /**
   * Motor cars and buses going about the town's streets, up and down every
   * one of them on their own side of the road -- until the shelling starts
   * near them. Only drawn: nothing in the battle knows they are there.
   */
  traffic() {
    const lanes = [];
    for (const plan of this.plans) {
      if (plan.city.kind) continue;
      const { W, D } = plan;
      for (const st of plan.across || []) {
        for (const dir of [1, -1]) {
          lanes.push({ plan, along: 'v', at: st.at + dir * (st.w / 4 + (st.kind === 'boulevard' ? 4 : 0)), lo: -D / 2, hi: D / 2, dir });
        }
      }
      for (const st of plan.along || []) {
        for (const dir of [1, -1]) {
          lanes.push({ plan, along: 'u', at: st.at - dir * (st.w / 4), lo: -W / 2, hi: W / 2, dir });
        }
      }
    }
    const rng = rngOf(lanes.length * 7919 + 13);
    this.cars = [];
    for (const lane of lanes) {
      const n = Math.max(0, Math.round(((lane.hi - lane.lo) / 220) * (0.5 + rng())));
      for (let k = 0; k < n && this.cars.length < 500; k++) {
        this.cars.push({
          lane, s: lane.lo + rng() * (lane.hi - lane.lo), v: 6 + rng() * 6,
          bus: rng() < 0.06, c: Math.floor(rng() * CAR_COLOURS.length), gone: false,
        });
      }
    }
    if (!this.cars.length) return;
    const mk = (t, list) => {
      if (!list.length) return null;
      const mesh = new THREE.InstancedMesh(propModel(t).geometry(),
        new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, metalness: 0.3 }), list.length);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      list.forEach((car, k) => {
        car.mesh = mesh;
        car.k = k;
        if (t === 'car') tmpC.setHex(CAR_COLOURS[car.c]); else tmpC.setRGB(1, 1, 1);
        mesh.setColorAt(k, tmpC);
      });
      mesh.frustumCulled = false;
      this.group.add(mesh);
      (this.carMeshes || (this.carMeshes = [])).push(mesh);
      return mesh;
    };
    mk('car', this.cars.filter((c) => !c.bus));
    mk('bus', this.cars.filter((c) => c.bus));
    this.stepTraffic(0);
  }

  stepTraffic(dt) {
    if (!this.cars?.length) return;
    const touched = new Set();
    // Only the cars near the eye are drawn, packed into the front of their
    // mesh: the rest cost nothing at all, not even a vertex.
    const eye = this.eye;
    const slot = new Map();
    for (const m of this.carMeshes || []) slot.set(m, 0);
    for (const car of this.cars) {
      const L = car.lane;
      if (!car.gone) {
        car.s += car.v * L.dir * dt;
        if (car.s > L.hi) car.s = L.lo + (car.s - L.hi);
        if (car.s < L.lo) car.s = L.hi - (L.lo - car.s);
      }
      const u = L.along === 'v' ? L.at : car.s;
      const v = L.along === 'v' ? car.s : L.at;
      const plan = L.plan;
      // Only where there is street to drive on: off the end of the town, or
      // where a building has come down across the road, it is not drawn.
      const on = !car.gone && plan.surfAt(u, v) === SURF.road && !this.blocked(plan, u, v);
      if (on) {
        const w = cityToWorld(plan.city, u, v);
        const yaw = plan.city.rot + (L.along === 'v' ? (L.dir > 0 ? 0 : Math.PI) : (L.dir > 0 ? Math.PI / 2 : -Math.PI / 2));
        car.x = w.x;
        car.z = w.z;
        tmpE.set(0, yaw, 0);
        tmpQ.setFromEuler(tmpE);
        tmpM.compose(tmpV.set(w.x, plan.level + 0.04, w.z), tmpQ, tmpS.set(1, 1, 1));
      }
      touched.add(car.mesh);
      if (!on || (eye && Math.hypot(car.x - eye.x, car.z - eye.z) > TRAFFIC_NEAR)) continue;
      const k = slot.get(car.mesh);
      slot.set(car.mesh, k + 1);
      car.mesh.setMatrixAt(k, tmpM);
      // Its own colour in the slot, if somebody else's was there last.
      const owner = car.mesh.userData.owner || (car.mesh.userData.owner = []);
      if (owner[k] !== car) {
        owner[k] = car;
        if (car.mesh.instanceColor) {
          if (!car.bus) tmpC.setHex(CAR_COLOURS[car.c]); else tmpC.setRGB(1, 1, 1);
          car.mesh.setColorAt(k, tmpC);
          car.mesh.instanceColor.needsUpdate = true;
        }
      }
    }
    for (const m of touched) {
      m.count = slot.get(m) ?? m.count;
      m.instanceMatrix.needsUpdate = true;
    }
  }

  /** Whether a heap of rubble lies across the street at a point of a town. */
  blocked(plan, u, v) {
    if (!this.rubbleAt) return false;
    const list = this.rubbleAt.get(plan);
    if (!list) return false;
    for (const q of list) if (Math.abs(q.u - u) < q.r && Math.abs(q.v - v) < q.r) return true;
    return false;
  }

  /** Put one prop's instance where and how it now is. */
  place(e) {
    if (e.gone) {
      tmpM.makeScale(0, 0, 0);
    } else {
      // Over on its side about its foot, toward `tiltDir`, then turned on its own axis.
      tmpE.set(0, e.yaw + e.spin, 0);
      tmpQ.setFromEuler(tmpE);
      if (e.tilt || e.roll) {
        const ax = tmpV.set(Math.cos(e.tiltDir), 0, -Math.sin(e.tiltDir));
        const q2 = new THREE.Quaternion().setFromAxisAngle(ax, e.tilt + e.roll);
        tmpQ.premultiply(q2);
      }
      tmpS.set(1, 1, 1);
      tmpM.compose(tmpV.set(e.x, e.y, e.z), tmpQ, tmpS);
    }
    e.mesh.setMatrixAt(e.k, tmpM);
    e.mesh.instanceMatrix.needsUpdate = true;
    const glass = e.mesh.userData.glass;
    if (glass) {
      glass.setMatrixAt(e.k, tmpM);
      glass.instanceMatrix.needsUpdate = true;
    }
  }

  /** Hide whatever street furniture stands inside a circle: the ground has been cleared for a gun. */
  clearProps(x, z, r) {
    if (!this.prop) return;
    for (const e of this.prop) {
      if (e.gone || Math.hypot(e.x - x, e.z - z) > r) continue;
      e.gone = true;
      this.place(e);
    }
  }

  /**
   * A burst at (x, z): street furniture near it is knocked flat, away from
   * it, and a car near enough is thrown over and set alight.
   */
  blast(x, z, cal = 152, y = null) {
    this.scorch(x, z, cal);
    if (!this.prop) return;
    const reach = 3 + cal / 22;
    // The traffic stops for good once the shells are falling in the streets:
    // anything near enough is gone, and everything else in that town pulls
    // over and is left where it stopped.
    for (const car of this.cars || []) {
      if (car.gone || car.x === undefined) continue;
      const d = Math.hypot(car.x - x, car.z - z);
      if (d < reach * 1.5) {
        car.gone = true;
        this.spray(car.x, (car.lane.plan.level || 0) + 1, car.z, 8, [0.2, 0.2, 0.2], 0.3);
      } else if (d < 900) car.v = 0;
    }
    for (const e of this.prop) {
      if (e.gone) continue;
      const d = Math.hypot(e.x - x, e.z - z);
      if (d > reach) continue;
      const away = Math.atan2(e.x - x, e.z - z);
      const near = 1 - d / reach;
      if (VEHICLES.has(e.t)) {
        if (!e.burnt) {
          e.burnt = true;
          tmpC.setRGB(0.07, 0.06, 0.055);
          e.mesh.setColorAt(e.k, tmpC);
          e.mesh.instanceColor.needsUpdate = true;
        }
        if (near > 0.45 && !e.fallMax) {
          // Thrown: over on its side or its roof, and shoved along.
          e.fallMax = near > 0.75 ? Math.PI : Math.PI / 2;
          e.tiltDir = away;
          e.vel = { x: Math.sin(away) * 6 * near, z: Math.cos(away) * 6 * near, y: 3 * near };
          this.moving.add(e);
        }
        continue;
      }
      if (['bench', 'hydrant', 'bollard', 'hedge', 'crates', 'stall', 'flag'].includes(e.t)
        || (['fountain', 'statue', 'bandstand', 'kiosk', 'busstop'].includes(e.t) && near > 0.6)) {
        e.gone = true;
        this.place(e);
        this.spray(e.x, e.y + 0.5, e.z, 6, [0.5, 0.48, 0.45], 0.35);
        continue;
      }
      if (['fountain', 'statue', 'bandstand', 'kiosk', 'busstop', 'goal'].includes(e.t)) continue;
      if (e.fallMax) continue;
      // Lamps, trees, telephone kiosks and pillar boxes go over.
      e.fallMax = e.t === 'tree' || e.t === 'bigtree' ? 1.38 : 1.5;
      e.tiltDir = away;
      e.omega = 0.4 + near * 1.6;
      this.moving.add(e);
    }
    void y;
  }

  /**
   * A burst on paving -- a street, a runway, a harbour's apron -- digs no
   * crater (see blastWorks), but it does not leave the concrete as it was: a
   * broken, blackened patch where it went off, which stays.
   */
  scorch(x, z, cal = 152) {
    if (!this.plans.length) return;
    let on = false;
    for (const plan of this.plans) {
      const c = plan.city;
      const s = Math.sin(c.rot), k = Math.cos(c.rot);
      const dx = x - c.x, dz = z - c.z;
      const u = k * dx - s * dz, v = s * dx + k * dz;
      if (Math.abs(u) <= plan.W / 2 && Math.abs(v) <= plan.D / 2) { on = true; break; }
    }
    if (!on) return;
    if (!this.scorches) {
      const geo = new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2);
      // Black in the middle, going ragged and brown toward the edge.
      let map = null;
      if (typeof document !== 'undefined') {
        const cv = document.createElement('canvas');
        cv.width = cv.height = 128;
        const g2 = cv.getContext('2d');
        const grd = g2.createRadialGradient(64, 64, 4, 64, 64, 64);
        grd.addColorStop(0, 'rgba(10,9,8,0.95)');
        grd.addColorStop(0.45, 'rgba(25,22,18,0.8)');
        grd.addColorStop(0.8, 'rgba(60,52,42,0.35)');
        grd.addColorStop(1, 'rgba(60,52,42,0)');
        g2.fillStyle = grd;
        g2.fillRect(0, 0, 128, 128);
        // Broken concrete and grit through it.
        for (let i = 0; i < 260; i++) {
          const a = Math.random() * Math.PI * 2;
          const d = Math.random() ** 0.7 * 58;
          g2.fillStyle = `rgba(${Math.random() < 0.5 ? '15,13,11' : '95,90,82'},${0.25 + Math.random() * 0.5})`;
          g2.fillRect(64 + Math.cos(a) * d, 64 + Math.sin(a) * d, 1 + Math.random() * 3, 1 + Math.random() * 3);
        }
        map = new THREE.CanvasTexture(cv);
        map.colorSpace = THREE.SRGBColorSpace;
      }
      const mesh = new THREE.InstancedMesh(geo, new THREE.MeshLambertMaterial({
        map, color: map ? 0xffffff : 0x1a1714, transparent: true, opacity: map ? 1 : 0.6, depthWrite: false,
        polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1,
      }), SCORCH_MAX);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.frustumCulled = false;
      mesh.count = 0;
      // Under the blood and what lies in it.
      mesh.renderOrder = 1;
      this.group.add(mesh);
      this.scorches = { mesh, next: 0 };
    }
    const S = this.scorches;
    const r = Math.min(10, 1 + cal / 70);
    const g = groundHeight(this.world, x, z) + (worksFloor(this.world, x, z).rise || 0) + 0.06;
    tmpQ.setFromAxisAngle(tmpV.set(0, 1, 0), Math.random() * Math.PI * 2);
    tmpM.compose(tmpV.set(x, g, z), tmpQ, tmpS.set(r, 1, r * (0.75 + Math.random() * 0.4)));
    S.mesh.setMatrixAt(S.next, tmpM);
    S.next = (S.next + 1) % SCORCH_MAX;
    S.mesh.count = Math.min(SCORCH_MAX, Math.max(S.mesh.count, S.next === 0 ? SCORCH_MAX : S.next));
    S.mesh.instanceMatrix.needsUpdate = true;
    // And the broken concrete thrown out of it.
    this.spray(x, g + 0.3, z, Math.min(18, 4 + Math.round(cal / 40)), [0.5, 0.49, 0.46], 0.25 + cal / 1500, 6 + cal / 60, 4);
  }

  /** Knock over everything inside a falling building's footprint and round its foot. */
  underFall(b) {
    if (!this.prop) return;
    const R = Math.hypot(b.w, b.d) / 2 + 3;
    for (const e of this.prop) {
      if (e.gone || e.fallMax) continue;
      if (Math.hypot(e.x - b.x, e.z - b.z) > R) continue;
      e.fallMax = 1.45;
      e.tiltDir = Math.atan2(e.x - b.x, e.z - b.z);
      e.omega = 0.8;
      this.moving.add(e);
    }
  }

  stepProps(dt) {
    if (!this.moving || !this.moving.size) return;
    for (const e of this.moving) {
      if (e.vel) {
        // A car in the air: on its own momentum and gravity, until it is down.
        e.x += e.vel.x * dt;
        e.z += e.vel.z * dt;
        e.vel.y -= 9.8 * dt;
        const floor = groundHeight(this.world, e.x, e.z) + 0.04;
        e.y += e.vel.y * dt;
        e.tilt = Math.min(e.fallMax, e.tilt + dt * 4);
        if (e.y <= floor) {
          e.y = floor;
          // On a steep bank it does not stop where it lands: it slides on
          // down until the ground will hold it.
          const sx = (groundHeight(this.world, e.x + 1, e.z) - groundHeight(this.world, e.x - 1, e.z)) / 2;
          const sz = (groundHeight(this.world, e.x, e.z + 1) - groundHeight(this.world, e.x, e.z - 1)) / 2;
          const sl = Math.hypot(sx, sz);
          if (sl > 0.32 && Math.abs(e.vel.y) < 1.5) {
            const cos = 1 / Math.sqrt(1 + sl * sl);
            const a = 9.8 * (sl * cos - 0.25 * cos) / sl;
            e.vel.x = e.vel.x * Math.exp(-dt * 0.8) - sx * a * dt;
            e.vel.z = e.vel.z * Math.exp(-dt * 0.8) - sz * a * dt;
            e.vel.y = 0;
            if (groundHeight(this.world, e.x, e.z) < 0) { e.gone = true; e.vel = null; this.moving.delete(e); }
          } else {
            e.vel.x *= 0.5;
            e.vel.z *= 0.5;
            if (Math.abs(e.vel.y) < 1.5 && e.tilt >= e.fallMax) { e.vel = null; this.moving.delete(e); }
            e.vel && (e.vel.y = -e.vel.y * 0.2);
          }
        }
      } else {
        // A post going over: angular acceleration that grows as it leans,
        // the way anything falls that is pinned at its foot.
        e.omega += (9.8 / 3) * Math.sin(Math.max(0.12, e.tilt)) * dt;
        e.tilt += e.omega * dt;
        if (e.tilt >= e.fallMax) {
          e.tilt = e.fallMax;
          // A little bounce, then still.
          if (e.omega > 1.2) e.omega = -e.omega * 0.18;
          else { this.moving.delete(e); if (e.t !== 'tree' && e.t !== 'bigtree') this.spray(e.x + Math.sin(e.tiltDir) * 3, e.y + 0.3, e.z + Math.cos(e.tiltDir) * 3, 3, [0.3, 0.3, 0.3], 0.2); }
        }
      }
      this.place(e);
    }
  }

  // ---- sea walls

  /** Every wall point's walkway height with the walls intact, kept for drawing a breach against. */
  intactTops() {
    const w = this.world;
    const runs = w.works?.walls || [];
    if (!runs.length) return [];
    const held = w.ruin?.w;
    if (w.ruin) w.ruin.w = {};
    const out = runs.map((run) => run.pts.map(([x, z]) => groundHeight(w, x, z)));
    if (w.ruin) w.ruin.w = held;
    return out;
  }

  buildWall(ri) {
    const run = this.world.works.walls[ri];
    const old = this.walls[ri];
    if (old) {
      this.group.remove(old);
      old.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
    }
    const bufs = new Bufs();
    const conR = bufs.get('concrete');
    const rubR = bufs.get('plain');
    const pts = run.pts;
    const tops = this.wallTops[ri];
    const W2 = run.width / 2;
    const n = wallSections(run);
    const dmg = (s) => this.world.ruin?.w?.[ri * 1000 + s]?.d || 0;
    const secOf = (k) => Math.min(n - 1, Math.floor(k / 2));
    // One cross-section per point: back edge, walkway, parapet, sea face, foot.
    const cross = pts.map(([x, z, nx, nz], k) => {
      const T = tops[k];
      const F = [x + nx * W2, z + nz * W2];
      const B = [x - nx * W2, z - nz * W2];
      // The bottom of the berth in front of it, dredged (see berthFloor):
      // the face goes all the way down to it.
      const sea = groundHeight(this.world, F[0] + nx * 5, F[1] + nz * 5);
      const foot = Math.max(-26, Math.min(sea, -0.6) - 2.5);
      const back = Math.min(T - 0.3, rawGround(this.world, B[0] - nx * 2, B[1] - nz * 2)) - 1.2;
      const batter = (T + PARAPET - foot) * 0.1;
      return { x, z, nx, nz, T, F, B, foot, back, batter };
    });
    const P = (q, off, y) => [q.x + q.nx * off, y, q.z + q.nz * off];
    let s0 = 0;
    // Every face is one-sided and wound for a run whose sea lies on its left
    // as it goes. A run traced off a real coast goes whichever way the trace
    // found it, so on one going the other way each quad is turned round --
    // otherwise its faces point into the wall and the wall cannot be seen
    // from outside at all.
    const turned = (buf) => ({
      quad: (p0, p1, p2, p3, uv, cc) => buf.quad(p3, p2, p1, p0, uv && [uv[3], uv[2], uv[1], uv[0]], cc),
    });
    for (let k = 0; k < pts.length - 1; k++) {
      const a = cross[k];
      const b = cross[k + 1];
      const sec = secOf(k);
      const d = dmg(sec);
      const left = (a.nz + b.nz) * (b.x - a.x) - (a.nx + b.nx) * (b.z - a.z) >= 0;
      const con = left ? conR : turned(conR);
      const rub = left ? rubR : turned(rubR);
      const len = Math.hypot(b.x - a.x, b.z - a.z);
      const s1 = s0 + len;
      // Each section poured on its own, a shade different from the next,
      // and blackened the more it has been hit.
      const shade = (0.9 + ((sec * 7919) % 13) / 130) * (1 - Math.min(0.55, d * 0.55));
      const c = [shade, shade * 0.99, shade * 0.96];
      const u = (s) => s / 4;
      if (d >= 1) {
        // Breached: a slide of broken concrete from the back of the wall out
        // into the sea, lower than the walkway was by two-thirds.
        const r = rngOf(ri * 1000 + sec + 1);
        const prof = (q) => {
          const R = Math.max(q.back + 1, q.T * 0.38);
          return [
            [-W2, Math.max(q.back, R - 0.5)],
            [-W2 * 0.4, R + (r() - 0.5) * 1.2],
            [W2 * 0.2, R * 0.85 + (r() - 0.5) * 1.5],
            [W2 + 3, R * 0.45],
            [W2 + q.batter + 3 + R * 0.6, q.foot + 1],
          ];
        };
        const pa = prof(a);
        const pb = prof(b);
        for (let m = 0; m < pa.length - 1; m++) {
          // One shade for the slab, not one per channel: drawn per channel it
          // came out pink and green.
          const k = 0.75 + r() * 0.25;
          const cc = mixc([0.55, 0.53, 0.5], c, 0.4).map((v) => v * k);
          rub.quad(P(a, pa[m][0], pa[m][1]), P(a, pa[m + 1][0], pa[m + 1][1]), P(b, pb[m + 1][0], pb[m + 1][1]), P(b, pb[m][0], pb[m][1]), null, cc);
        }
        // The faces of the sections either side, where they were broken off.
        const tx = b.x - a.x;
        const tz = b.z - a.z;
        if (k > 0 && secOf(k - 1) !== sec && dmg(secOf(k - 1)) < 1) this.wallEnd(conR, a, W2, tx, tz, c);
        if (k + 1 < pts.length - 1 && secOf(k + 1) !== sec && dmg(secOf(k + 1)) < 1) this.wallEnd(conR, b, W2, -tx, -tz, c);
        s0 = s1;
        continue;
      }
      // The parapet goes first: chipped, then gone.
      const par = d >= 0.6 ? 0.25 : d >= 0.4 ? PARAPET * 0.6 : PARAPET;
      const IN = W2 - 1;
      // Walkway.
      con.quad(P(a, -W2, a.T), P(a, IN, a.T), P(b, IN, b.T), P(b, -W2, b.T),
        [[u(s0), -W2 / 4], [u(s0), IN / 4], [u(s1), IN / 4], [u(s1), -W2 / 4]], c);
      // Parapet: inside, coping, then the sea face all the way down.
      con.quad(P(a, IN, a.T), P(a, IN, a.T + par), P(b, IN, b.T + par), P(b, IN, b.T),
        [[u(s0), 0], [u(s0), par / 4], [u(s1), par / 4], [u(s1), 0]], c);
      con.quad(P(a, IN, a.T + par), P(a, W2, a.T + par), P(b, W2, b.T + par), P(b, IN, b.T + par), null, c.map((v) => v * 1.05));
      con.quad(P(a, W2, a.T + par), P(a, W2 + a.batter, a.foot), P(b, W2 + b.batter, b.foot), P(b, W2, b.T + par),
        [[u(s0), (a.T + par) / 4], [u(s0), a.foot / 4], [u(s1), b.foot / 4], [u(s1), (b.T + par) / 4]], c.map((v) => v * 0.92));
      // The back of it, down to the ground behind.
      con.quad(P(a, -W2, a.back), P(a, -W2, a.T), P(b, -W2, b.T), P(b, -W2, b.back),
        [[u(s0), a.back / 4], [u(s0), a.T / 4], [u(s1), b.T / 4], [u(s1), b.back / 4]], c.map((v) => v * 0.85));
      // A dark line where one section's pour meets the next.
      if (k > 0 && secOf(k - 1) !== sec) {
        rub.quad(P(a, -W2 - 0.02, a.T + 0.03), P(a, W2 + 0.02, a.T + 0.03), P(a, W2 + 0.02, a.T + 0.13), P(a, -W2 - 0.02, a.T + 0.13), null, [0.25, 0.25, 0.24]);
      }
      s0 = s1;
    }
    const e0 = cross[0];
    const e1 = cross[1];
    const z0 = cross[cross.length - 2];
    const z1 = cross[cross.length - 1];
    if (dmg(0) < 1) this.wallEnd(conR, e0, W2, e0.x - e1.x, e0.z - e1.z, [0.85, 0.84, 0.8]);
    if (dmg(n - 1) < 1) this.wallEnd(conR, z1, W2, z1.x - z0.x, z1.z - z0.z, [0.85, 0.84, 0.8]);
    this.wallScars(bufs.get('scar'), ri, cross, W2, n, dmg, secOf);
    const g = bufs.meshes(this.mats);
    this.walls[ri] = g;
    this.group.add(g);
  }

  /**
   * What the battle has done to a run of wall that is still standing: where
   * every hit it remembers went, and what the whole of a section looks like
   * once it has had enough of them.
   *
   * A round on the walkway leaves a blast crater -- a scorched pit, broken
   * slabs heaped round its lip, cracks running out from it -- and a round
   * against the sea face a gouge out of the concrete, and the coping over it
   * knocked off onto the walkway. A section knocked half to pieces is cracked
   * right across; three-quarters gone, its face is spalling away to the
   * steel. All of it is laid just over the faces it marks, so nothing has to
   * be cut out of the wall to draw it.
   */
  wallScars(buf, ri, cross, W2, n, dmg, secOf) {
    const world = this.world;
    const run = world.works.walls[ri];
    const ruin = world.ruin?.w || {};
    const scorch = [0.11, 0.105, 0.1];
    const char = [0.2, 0.19, 0.18];
    const raw = [0.52, 0.5, 0.47];
    const lerpQ = (a, b, t) => ({
      x: a.x + (b.x - a.x) * t, z: a.z + (b.z - a.z) * t,
      nx: a.nx + (b.nx - a.nx) * t, nz: a.nz + (b.nz - a.nz) * t,
      T: a.T + (b.T - a.T) * t, foot: a.foot + (b.foot - a.foot) * t,
      batter: a.batter + (b.batter - a.batter) * t,
    });
    // A point on the wall's own frame: `along` the run from point k, `off`
    // out towards the sea, `y` up.
    const P = (q, tx, tz, along, off, y) => [q.x + tx * along + q.nx * off, y, q.z + tz * along + q.nz * off];
    const dirAt = (k) => {
      const a = cross[Math.min(k, cross.length - 2)];
      const b = cross[Math.min(k, cross.length - 2) + 1];
      const L = Math.hypot(b.x - a.x, b.z - a.z) || 1;
      return [(b.x - a.x) / L, (b.z - a.z) / L];
    };
    // A heap of broken slab: tumbled blocks, each a box turned its own way.
    const chunk = (cx, cy, cz, sz, rnd, color) => {
      const yaw = rnd() * Math.PI;
      const s = Math.sin(yaw);
      const c = Math.cos(yaw);
      const w = sz * (0.6 + rnd() * 0.8);
      const d = sz * (0.5 + rnd() * 0.7);
      const h = sz * (0.35 + rnd() * 0.5);
      const F = (a, y, cc) => [cx + c * a + s * cc, cy + y, cz - s * a + c * cc];
      const k = 0.8 + rnd() * 0.35;
      boxInto(buf, F, -w / 2, w / 2, -h * 0.3, h, -d / 2, d / 2, color.map((v) => v * k));
    };
    for (let sec = 0; sec < n; sec++) {
      const d = dmg(sec);
      if (d >= 1) continue;
      const rnd = rngOf(ri * 7919 + sec * 31 + 5);
      const [k0, k1] = sectionSpan(run, sec);
      // Cracked right across, and the more of it the further it has gone.
      if (d >= 0.45) {
        const cracks = Math.round(2 + (d - 0.45) * 10);
        for (let m = 0; m < cracks; m++) {
          const k = Math.min(k1 - 1, k0 + Math.floor(rnd() * Math.max(1, k1 - k0)));
          const t = rnd();
          const q = lerpQ(cross[k], cross[k + 1], t);
          const [tx, tz] = dirAt(k);
          const wob = (rnd() - 0.5) * 4;
          const wide = 0.12 + d * 0.25;
          const y = q.T + 0.03;
          buf.quad(P(q, tx, tz, wob - wide, -W2, y), P(q, tx, tz, -wide, W2 - 1, y),
            P(q, tx, tz, wide, W2 - 1, y), P(q, tx, tz, wob + wide, -W2, y), null, scorch);
          // Down the sea face as well, from the coping towards the foot.
          const yf = q.T + PARAPET;
          const out = W2 + 0.04;
          const deep = (yf - q.foot) * (0.25 + d * 0.5);
          buf.quad(P(q, tx, tz, -wide, out, yf), P(q, tx, tz, wob * 0.5 - wide, out + q.batter * (deep / (yf - q.foot || 1)), yf - deep),
            P(q, tx, tz, wob * 0.5 + wide, out + q.batter * (deep / (yf - q.foot || 1)), yf - deep), P(q, tx, tz, wide, out, yf), null, scorch);
        }
      }
      // Spalling: the face coming away in sheets, raw concrete under it.
      if (d >= 0.7) {
        for (let k = k0; k < k1; k++) {
          const a = cross[k];
          const b = cross[k + 1];
          const [tx, tz] = dirAt(k);
          const L = Math.hypot(b.x - a.x, b.z - a.z);
          for (let m = 0; m < 2; m++) {
            const q = lerpQ(a, b, rnd());
            const half = L * (0.1 + rnd() * 0.15);
            const y1 = q.T + PARAPET * 0.5 - rnd() * 1.5;
            const y0 = Math.max(q.foot + 1, y1 - 2 - rnd() * (q.T * 0.5));
            const f = (y) => W2 + 0.06 + q.batter * ((q.T + PARAPET - y) / Math.max(1, q.T + PARAPET - q.foot));
            buf.quad(P(q, tx, tz, -half, f(y1), y1), P(q, tx, tz, -half, f(y0), y0),
              P(q, tx, tz, half, f(y0), y0), P(q, tx, tz, half, f(y1), y1), null, raw.map((v) => v * 0.85));
          }
        }
      }
      // And every hit it remembers.
      for (const [x, z, r0] of ruin[ri * 1000 + sec]?.h || []) {
        // A little bigger than the hole itself: the scorching round it is
        // what is seen from a ship.
        const r = r0 * 1.25;
        const at = wallAt(world, x, z, 14);
        if (!at || at.run !== ri) continue;
        const k = at.seg;
        const q = lerpQ(cross[k], cross[k + 1], at.t);
        const [tx, tz] = dirAt(k);
        const off = clamp(at.across, -W2 + r * 0.5, W2 + 2);
        const rr = rngOf(Math.round(x * 13) ^ Math.round(z * 7));
        if (off < W2 - 1 - r * 0.4) {
          // On the walkway: a scorched pit, darkest in the middle, ragged at
          // its edge, and the slabs it threw up lying round it.
          const y = q.T + 0.05;
          const ring = [];
          const sides = 9;
          for (let m = 0; m < sides; m++) {
            const ang = (m / sides) * Math.PI * 2;
            const rad = r * (0.75 + rr() * 0.45);
            ring.push([Math.cos(ang) * rad, Math.sin(ang) * rad]);
          }
          const C = P(q, tx, tz, 0, off, y);
          for (let m = 0; m < sides; m++) {
            const [a0, c0] = ring[m];
            const [a1, c1] = ring[(m + 1) % sides];
            // The outer burn, and inside it the hole itself.
            buf.tri(C, P(q, tx, tz, a1, off + c1, y), P(q, tx, tz, a0, off + c0, y), null, null, null, char);
            buf.tri(P(q, tx, tz, 0, off, y + 0.01), P(q, tx, tz, a1 * 0.55, off + c1 * 0.55, y + 0.01),
              P(q, tx, tz, a0 * 0.55, off + c0 * 0.55, y + 0.01), null, null, null, scorch);
          }
          // Cracks out from it across the slabs.
          for (let m = 0; m < 3; m++) {
            const ang = rr() * Math.PI * 2;
            const len = r * (1.6 + rr() * 1.6);
            const ca = Math.cos(ang), sa = Math.sin(ang);
            const w = 0.09 + r * 0.02;
            buf.quad(P(q, tx, tz, ca * r * 0.7 - sa * w, off + sa * r * 0.7 + ca * w, y + 0.005),
              P(q, tx, tz, ca * r * 0.7 + sa * w, off + sa * r * 0.7 - ca * w, y + 0.005),
              P(q, tx, tz, ca * len, off + sa * len, y + 0.005),
              P(q, tx, tz, ca * len, off + sa * len, y + 0.005), null, scorch);
          }
          // The lip: broken slab heaped round it.
          const pieces = Math.min(7, 2 + Math.round(r));
          for (let m = 0; m < pieces; m++) {
            const ang = rr() * Math.PI * 2;
            const rad = r * (0.85 + rr() * 0.5);
            const p = P(q, tx, tz, Math.cos(ang) * rad, off + Math.sin(ang) * rad, y);
            chunk(p[0], p[1], p[2], 0.35 + r * 0.16, rr, raw);
          }
        } else {
          // Against the sea face: a gouge out of it, and the coping over it
          // knocked onto the walkway behind.
          const yc = clamp(q.T - r * 0.4, q.foot + r, q.T + PARAPET);
          const f = (y) => W2 + 0.08 + q.batter * ((q.T + PARAPET - y) / Math.max(1, q.T + PARAPET - q.foot));
          const h = r * 0.9;
          const w = r * 1.1;
          buf.quad(P(q, tx, tz, -w, f(yc + h), Math.min(q.T + PARAPET, yc + h)), P(q, tx, tz, -w * 0.7, f(yc - h), yc - h),
            P(q, tx, tz, w * 0.7, f(yc - h), yc - h), P(q, tx, tz, w, f(yc + h), Math.min(q.T + PARAPET, yc + h)), null, char);
          buf.quad(P(q, tx, tz, -w * 0.5, f(yc + h * 0.5) + 0.01, yc + h * 0.5), P(q, tx, tz, -w * 0.4, f(yc - h * 0.6) + 0.01, yc - h * 0.6),
            P(q, tx, tz, w * 0.4, f(yc - h * 0.6) + 0.01, yc - h * 0.6), P(q, tx, tz, w * 0.5, f(yc + h * 0.5) + 0.01, yc + h * 0.5), null, scorch);
          if (yc + h > q.T) {
            const pieces = Math.min(5, 1 + Math.round(r * 0.7));
            for (let m = 0; m < pieces; m++) {
              const p = P(q, tx, tz, (rr() - 0.5) * w * 2, W2 - 2 - rr() * 4, q.T);
              chunk(p[0], p[1], p[2], 0.3 + r * 0.12, rr, raw);
            }
          }
        }
      }
    }
  }

  /**
   * The end of a run of wall, or the broken face beside a breach: its whole
   * cross-section, facing along (tx, tz).
   */
  wallEnd(buf, q, W2, tx, tz, c) {
    const P = (off, y) => [q.x + q.nx * off, y, q.z + q.nz * off];
    const p = [P(-W2, q.back), P(W2 + q.batter, q.foot), P(W2, q.T + PARAPET), P(-W2, q.T)];
    const ux = p[1][0] - p[0][0], uy = p[1][1] - p[0][1], uz = p[1][2] - p[0][2];
    const vx = p[2][0] - p[0][0], vy = p[2][1] - p[0][1], vz = p[2][2] - p[0][2];
    const nx = uy * vz - uz * vy;
    const nz = ux * vy - uy * vx;
    if (nx * tx + nz * tz >= 0) buf.quad(p[0], p[1], p[2], p[3], null, c);
    else buf.quad(p[0], p[3], p[2], p[1], null, c);
  }

  // ---- debris

  debrisField() {
    const geo = new THREE.BoxGeometry(1, 1, 1);
    const mesh = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ roughness: 0.95 }), DEBRIS_MAX);
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    mesh.count = 0;
    mesh.frustumCulled = false;
    this.group.add(mesh);
    for (let k = 0; k < DEBRIS_MAX; k++) mesh.setColorAt(k, tmpC.setRGB(0.5, 0.5, 0.5));
    return { mesh, list: [] };
  }

  /**
   * Throw `n` pieces of something out from (x, y, z): brick, stone, glass,
   * concrete. Each flies on its own momentum, tumbles, lands on whatever is
   * under it -- the street, a heap, the sea -- bounces, slides and lies there.
   */
  spray(x, y, z, n, color, size = 0.6, speed = 9, up = 6, push = null) {
    const D = this.debris;
    for (let k = 0; k < n; k++) {
      if (D.list.length >= DEBRIS_MAX) {
        // The oldest piece lying on the ground makes way.
        const at = D.list.findIndex((p) => p.rest);
        if (at < 0) return;
        D.list.splice(at, 1);
      }
      const a = Math.random() * Math.PI * 2;
      const v = speed * (0.3 + Math.random() * 0.9);
      const s = size * (0.4 + Math.random() * 1.1);
      // Driven downwind by a blast, when there is one: `push` is [ux, uz, v],
      // the way it is blowing and how hard.
      const pv = push ? push[2] * (0.45 + Math.random() * 0.9) : 0;
      D.list.push({
        x, y, z,
        vx: Math.sin(a) * v + (push ? push[0] * pv : 0), vz: Math.cos(a) * v + (push ? push[1] * pv : 0), vy: up * (0.4 + Math.random()),
        rx: Math.random() * 6, ry: Math.random() * 6, rz: Math.random() * 6,
        wx: (Math.random() - 0.5) * 14, wy: (Math.random() - 0.5) * 14, wz: (Math.random() - 0.5) * 14,
        sx: s * (0.7 + Math.random() * 0.8), sy: s * (0.4 + Math.random() * 0.6), sz: s * (0.6 + Math.random() * 0.8),
        c: color.map((cc) => cc * (0.75 + Math.random() * 0.4)),
        rest: false, life: 70 + Math.random() * 50,
      });
    }
  }

  stepDebris(dt) {
    const D = this.debris;
    const m = D.mesh;
    let w = 0;
    for (let k = 0; k < D.list.length; k++) {
      const p = D.list[k];
      p.life -= dt;
      if (p.life <= 0) continue;
      if (!p.rest) {
        p.vy -= 9.8 * dt;
        p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
        p.rx += p.wx * dt; p.ry += p.wy * dt; p.rz += p.wz * dt;
        const g = groundHeight(this.world, p.x, p.z);
        if (g < 0 && p.y < 0) {
          // Into the sea.
          if (p.sx > 0.5 && this.fx && Math.random() < 0.3) this.fx.splash(p.x, p.z, 20 + p.sx * 30);
          continue;
        }
        const floor = Math.max(0, g + (worksFloor(this.world, p.x, p.z).rise || 0)) + p.sy / 2;
        if (p.y <= floor) {
          p.y = floor;
          if (Math.abs(p.vy) < 1.2) {
            // Lying on the ground. Where it is steep -- a hillside, the face of
            // a heap, a bank down to the water -- it does not stop: it slides
            // on down until the ground is gentle enough to hold it.
            const sx = (groundHeight(this.world, p.x + 1, p.z) - groundHeight(this.world, p.x - 1, p.z)) / 2;
            const sz = (groundHeight(this.world, p.x, p.z + 1) - groundHeight(this.world, p.x, p.z - 1)) / 2;
            const sl = Math.hypot(sx, sz);
            const cos = 1 / Math.sqrt(1 + sl * sl);
            const sin = sl * cos;
            p.vy = 0;
            if (sl > 0.32 && !(worksFloor(this.world, p.x, p.z).rise > 0)) {
              const a = 9.8 * (sin - 0.22 * cos) / sl;
              p.vx = p.vx * Math.exp(-dt * 0.8) - sx * a * dt;
              p.vz = p.vz * Math.exp(-dt * 0.8) - sz * a * dt;
              p.wx *= 0.98; p.wz *= 0.98;
            } else {
              p.vx *= 0.6; p.vz *= 0.6; p.wx *= 0.5; p.wy *= 0.5; p.wz *= 0.5;
              if (Math.hypot(p.vx, p.vz) < 0.4) { p.rest = true; p.rx = Math.round(p.rx / (Math.PI / 2)) * (Math.PI / 2); p.rz = Math.round(p.rz / (Math.PI / 2)) * (Math.PI / 2); }
            }
          } else {
            p.vy = -p.vy * 0.28;
            p.vx *= 0.7; p.vz *= 0.7;
          }
        }
      }
      D.list[w++] = p;
      // Lying there; in its last few seconds, settling out of sight.
      const fade = Math.min(1, p.life / 6);
      tmpE.set(p.rx, p.ry, p.rz);
      tmpQ.setFromEuler(tmpE);
      tmpM.compose(tmpV.set(p.x, p.y - (1 - fade) * p.sy, p.z), tmpQ, tmpS.set(p.sx, p.sy, p.sz));
      m.setMatrixAt(w - 1, tmpM);
      m.setColorAt(w - 1, tmpC.setRGB(p.c[0], p.c[1], p.c[2]));
    }
    D.list.length = w;
    m.count = w;
    m.instanceMatrix.needsUpdate = true;
    if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }

  // ---- what the battle does to it

  /** A shell into a building: a burst on its face and pieces of it across the street. */
  hit(ev) {
    const b = buildingById(this.world, ev.id);
    const pal = b ? col((WALLS[b.wall] || WALLS[0]).c) : [0.6, 0.55, 0.5];
    const n = Math.min(40, 6 + Math.round((ev.cal || 152) / 25));
    this.spray(ev.x, ev.y, ev.z, n, pal, 0.35 + (ev.cal || 152) / 900, 7 + (ev.cal || 152) / 40, 5);
    // Glass, out of every window near it.
    this.spray(ev.x, ev.y + 1, ev.z, Math.round(n / 2), [0.5, 0.6, 0.65], 0.15, 6, 3);
    this.blast(ev.x, ev.z, ev.cal || 152);
    if (b) this.wound(b, ev);
  }

  /**
   * Where a shell went into a wall: the bay it struck blown out of the face
   * and thrown across the street, and a hole left in the wall where it was.
   */
  wound(b, ev) {
    const ru = ruinOf(this.world, b.id);
    if (stageOf(ru?.d || 0, !!ru?.c) >= STAGE.falling) return;
    const y = (ev.y ?? b.level + 3) - b.level;
    if (y < 0.4 || y > b.h + 0.5) return;
    const s = Math.sin(b.rot);
    const k = Math.cos(b.rot);
    const dx = ev.x - b.x;
    const dz = ev.z - b.z;
    const a = k * dx - s * dz;
    const c = s * dx + k * dz;
    const hw = b.w / 2;
    const hd = b.d / 2;
    // The face it struck: the one it is nearest, for its size.
    let side;
    let t;
    if (Math.abs(c) / hd >= Math.abs(a) / hw) { side = c >= 0 ? 0 : 1; t = side === 0 ? a : -a; }
    else { side = a >= 0 ? 2 : 3; t = side === 2 ? -c : c; }
    const len = side < 2 ? b.w : b.d;
    const cal = ev.cal || 152;
    const sz = Math.min(len * 0.5, b.h * 0.6, 0.9 + cal / 90);
    t = clamp(t, -len / 2 + sz / 2, len / 2 - sz / 2);
    const list = this.scars.get(b.id) || [];
    list.push([side, t, clamp(y, sz / 2, b.h - sz / 2), sz]);
    if (list.length > 24) list.shift();
    this.scars.set(b.id, list);
    this.scarDirty.add(this.chunkOf(b));
    // The bay itself, out into the street.
    if (this.eye && Math.hypot(b.x - this.eye.x, b.z - this.eye.z) > 2500) return;
    const nx = side === 0 ? s : side === 1 ? -s : side === 2 ? k : -k;
    const nz = side === 0 ? k : side === 1 ? -k : side === 2 ? -s : s;
    const yaw = b.rot + (side === 0 ? 0 : side === 1 ? Math.PI : side === 2 ? Math.PI / 2 : -Math.PI / 2);
    const look = lookOf(b, ru);
    this.collapser.knockOut(b, ev.x + nx * 0.3, ev.y, ev.z + nz * 0.3, { yaw, nx, nz }, cal, look.key, look.tint, look.fh, look.bay);
  }

  /** What the server said has been done to a building or a section of wall. */
  ruin(ev) {
    let was = null;
    if (ev.k === 'b') {
      was = this.known.get(ev.id) || null;
      this.known.set(ev.id, { d: ev.d, f: ev.f || 0, ...(ev.c ? { c: 1 } : {}) });
    }
    if (ev.k === 'w') {
      // Drawn again on the next frame, once for every hit that came in on it,
      // rather than once for each of them: a wall under a battleship's
      // broadside takes nine rounds in a second.
      this.wallDirty.add(ev.run);
      const run = this.world.works.walls[ev.run];
      if (!run) return;
      const [k0, k1] = sectionSpan(run, ev.sec);
      const [ax, az, nx, nz] = run.pts[k0];
      const [bx, bz] = run.pts[k1];
      const x = (ax + bx) / 2;
      const z = (az + bz) / 2;
      const T = this.wallTops[ev.run]?.[k0] || run.top;
      if (ev.d >= 1) {
        // The section going: a slide of concrete into the sea, and the dust of it.
        for (let k = 0; k < 4; k++) this.spray(x + nx * (k * 4), T * 0.8, z + nz * (k * 4), 30, [0.66, 0.64, 0.6], 1.1, 10, 7);
        if (this.fx) {
          for (let k = 0; k < 6; k++) this.fx.dust(x + nx * (k * 5 - 8), T * 0.6, z + nz * (k * 5 - 8), 4);
          this.fx.splash(x + nx * (run.width / 2 + 8), z + nz * (run.width / 2 + 8), 500);
        }
      } else {
        this.spray(ev.x ?? x, (ev.y || T) + 0.5, ev.z ?? z, 14, [0.68, 0.66, 0.62], 0.5, 8, 5);
      }
      return;
    }
    const b = buildingById(this.world, ev.id);
    if (!b) return;
    const st = stageOf(ev.d, !!ev.c);
    const before = stageOf(was?.d || 0, !!was?.c);
    // An atomic shock: not brought down where it stood but blown away from
    // the burst, and the street round it with it.
    const blown = ev.nk > 0.2 && ev.bx != null && st > before && st >= STAGE.falling && before !== STAGE.cleared;
    if (blown) {
      this.blownAway(b, was, ev);
      this.dirty.add(this.chunkOf(b));
      this.recent.set(b.id, 150);
      return;
    }
    if (st === STAGE.cleared) {
      this.clearProps(b.x, b.z, Math.hypot(b.w, b.d) / 2 + 2);
      // A heap pounded flat: the last of it thrown about in its own dust.
      if (ev.fl && before === STAGE.rubble) {
        const pal = col((WALLS[b.wall] || WALLS[0]).c);
        const R = Math.hypot(b.w, b.d) / 2;
        this.spray(b.x, b.level + 1.5, b.z, Math.min(40, 10 + Math.round(R)), pal, 0.5, 8, 6);
        if (this.fx) for (let k = 0; k < 3; k++) this.fx.dust(b.x + (Math.random() - 0.5) * R, b.level + 1, b.z + (Math.random() - 0.5) * R, 2 + R / 8);
      }
      this.scars.delete(b.id);
    }
    if (st !== before) {
      // The floors going down: what stood a moment ago, sinking into its own
      // dust while the new heap comes up under it.
      if ((st === STAGE.falling || st === STAGE.rubble) && before < st && before !== STAGE.cleared) {
        this.collapse(b, was, ev, st);
      }
      this.dirty.add(this.chunkOf(b));
      this.recent.set(b.id, 150);
    }
  }

  collapse(b, was, ev = null, st = STAGE.rubble) {
    // What comes down blocks the street in front of it.
    const plan = this.plans.find((q) => q.city.index === b.city);
    if (plan) {
      if (!this.rubbleAt) this.rubbleAt = new Map();
      if (!this.rubbleAt.has(plan)) this.rubbleAt.set(plan, []);
      this.rubbleAt.get(plan).push({ u: b.u, v: b.v, r: Math.max(b.w, b.d) / 2 + 6 });
    }
    const L = b.level;
    const h = standingHeight(b, was);
    this.scars.delete(b.id);
    if (!this.breakUp(b, was, ev, st)) {
      const bufs = new Bufs();
      buildingInto(bufs, b, b.level, was || null);
      const g = bufs.meshes(this.mats);
      // Re-centred on its own foot, so it can be sunk and tipped about it.
      g.traverse((o) => { if (o.isMesh) { o.geometry.translate(-b.x, -L, -b.z); o.matrixAutoUpdate = true; } });
      g.position.set(b.x, L, b.z);
      this.group.add(g);
      this.falling.push({
        g, b, t: 0, T: 1.8 + h / 22, h,
        axis: new THREE.Vector3(Math.random() - 0.5, 0, Math.random() - 0.5).normalize(),
        lean: (Math.random() - 0.3) * 0.18,
      });
    }
    this.underFall(b);
    // A gasholder goes up as it comes down.
    if (b.kind === 'gasholder' && this.fx) {
      this.fx.explosion(b.x, L + h * 0.8, b.z, 2.6);
      this.flames?.at(`town${b.id}`, b.x, L + 4, b.z, 1, Math.min(28, b.w));
    }
    const pal = col((WALLS[b.wall] || WALLS[0]).c);
    const R = Math.hypot(b.w, b.d) / 2;
    for (let k = 0; k < 10; k++) {
      const a = (k / 10) * Math.PI * 2;
      this.spray(b.x + Math.sin(a) * R * 0.6, L + h * 0.5, b.z + Math.cos(a) * R * 0.6, 6, pal, 0.5 + h / 60, 6 + h / 8, 3);
    }
    if (this.fx) {
      const n = Math.min(10, 3 + Math.round(R / 6));
      for (let k = 0; k < n; k++) {
        const a = Math.random() * Math.PI * 2;
        this.fx.dust(b.x + Math.sin(a) * R * 0.8, L + 1 + Math.random() * h * 0.4, b.z + Math.cos(a) * R * 0.8, 2.5 + R / 8);
      }
    }
  }

  /**
   * Bring a building down in pieces (see collapse.js): what of it stood and
   * now comes down -- the upper storeys of one falling in, the whole of one
   * going to a heap -- broken into its bays and floors. False when it is too
   * far off to be worth it, or is not a box (a gasholder), or there is no
   * room: the caller sinks it whole instead.
   */
  breakUp(b, was, ev, st) {
    if (b.roof === 'drum') return false;
    if (this.eye && Math.hypot(b.x - this.eye.x, b.z - this.eye.z) > 3000) return false;
    const before = stageOf(was?.d || 0, !!was?.c);
    const look = lookOf(b, was);
    const top = standingHeight(b, was);
    // A building falling in loses its upper storeys; its walls stand below.
    const y0 = st === STAGE.falling ? b.h * 0.5 : 0;
    const y1 = before >= STAGE.falling ? Math.min(top, b.h * 0.6) : b.h;
    let dir = null;
    if (ev && ev.bx != null) {
      const dx = ev.bx - b.x;
      const dz = ev.bz - b.z;
      const l = Math.hypot(dx, dz);
      if (l > 0.5) dir = [dx / l, dz / l];
    }
    return this.collapser.bringDown({
      b, y0, y1, key: look.key, tint: look.tint, fh: look.fh, bay: look.bay,
      roof: before >= STAGE.gutted ? null : b.roof === 'flat' ? 'flat' : 'pitched', roofTint: look.roofTint, dir,
    });
  }

  /**
   * A building in the path of an atomic shock: the whole of it shoved over
   * away from the burst and torn apart as it goes, its pieces thrown far
   * downwind -- brick, glass and timber strewn for hundreds of metres -- and
   * everything in the street round it thrown with it. `ev.nk` is how hard the
   * blast was pushing, nought to one.
   */
  blownAway(b, was, ev) {
    let ux = b.x - ev.bx;
    let uz = b.z - ev.bz;
    const L = Math.hypot(ux, uz);
    if (L < 1) { const a = Math.random() * Math.PI * 2; ux = Math.sin(a); uz = Math.cos(a); } else { ux /= L; uz /= L; }
    const nk = Math.min(1, ev.nk || 0.5);
    const h = Math.max(4, standingHeight(b, was));
    const R = Math.hypot(b.w, b.d) / 2;
    const pal = col((WALLS[b.wall] || WALLS[0]).c);
    // Scorched on the side that faced the flash.
    const burnt = mixc(pal, CHAR, 0.35 + 0.4 * nk);
    // What stood, moving off its foot. Only so many at once: a town under a
    // bomb is hundreds of them, and the ones past that go up as pieces only.
    if (this.falling.length < 60) {
      const bufs = new Bufs();
      buildingInto(bufs, b, b.level, was || null);
      const g = bufs.meshes(this.mats);
      const Lv = b.level;
      g.traverse((o) => { if (o.isMesh) { o.geometry.translate(-b.x, -Lv, -b.z); o.matrixAutoUpdate = true; } });
      g.position.set(b.x, Lv, b.z);
      this.group.add(g);
      const v = 18 + 55 * nk;
      this.falling.push({
        g, b, t: 0, T: 1.1 + h / 45 + 0.8 * (1 - nk), h,
        // Tipped over about its foot, top first, away from the burst.
        axis: new THREE.Vector3(uz, 0, -ux),
        blown: {
          ux, uz, nk, pal: burnt,
          x: 0, y: 0, z: 0,
          vx: ux * v, vz: uz * v, vy: 2 + 9 * nk,
          spin: 0.9 + 2.2 * nk, shed: 0,
        },
      });
    }
    // Torn off it at once: the face toward the burst, the roof, the glass.
    const push = 25 + 75 * nk;
    const n = Math.min(70, 16 + Math.round(R * 0.9 + h * 0.6));
    for (let k = 0; k < 6; k++) {
      const yy = b.level + h * (0.15 + 0.75 * (k / 5));
      this.spray(b.x - ux * R * 0.5, yy, b.z - uz * R * 0.5, Math.round(n / 6), burnt, 0.5 + h / 50, 6, 4 + 6 * nk, [ux, uz, push]);
    }
    this.spray(b.x, b.level + h, b.z, Math.round(n / 3), [0.5, 0.6, 0.65], 0.18, 5, 6, [ux, uz, push * 1.2]);
    this.spray(b.x, b.level + h * 0.9, b.z, Math.round(n / 4), [0.32, 0.22, 0.16], 0.4, 5, 7, [ux, uz, push]);
    if (this.fx) {
      const m = Math.min(6, 2 + Math.round(R / 8));
      for (let k = 0; k < m; k++) {
        const s = k / m;
        this.fx.dust(b.x + ux * R * (s * 3), b.level + 1 + Math.random() * h * 0.5, b.z + uz * R * (s * 3), 3 + R / 6);
      }
    }
    this.fling(b, ux, uz, nk);
  }

  /** Everything in the street round a building the blast has taken, thrown the way it went. */
  fling(b, ux, uz, nk) {
    if (!this.prop) return;
    const R = Math.hypot(b.w, b.d) / 2 + 12;
    const dir = Math.atan2(ux, uz);
    for (const e of this.prop) {
      if (e.gone || Math.hypot(e.x - b.x, e.z - b.z) > R) continue;
      if (e.t === 'car') {
        if (!e.burnt) {
          e.burnt = true;
          tmpC.setRGB(0.07, 0.06, 0.055);
          e.mesh.setColorAt(e.k, tmpC);
          e.mesh.instanceColor.needsUpdate = true;
        }
        const v = (12 + 40 * nk) * (0.6 + Math.random() * 0.7);
        e.fallMax = Math.PI;
        e.tiltDir = dir;
        e.vel = { x: ux * v, z: uz * v, y: 3 + 9 * nk * Math.random() };
        this.moving.add(e);
        continue;
      }
      if (nk > 0.55 || ['bench', 'hydrant', 'bollard', 'kiosk', 'bandstand'].includes(e.t)) {
        e.gone = true;
        this.place(e);
        this.spray(e.x, e.y + 1, e.z, 4, [0.4, 0.36, 0.3], 0.35, 4, 4, [ux, uz, 20 + 50 * nk]);
        continue;
      }
      if (e.fallMax) continue;
      e.fallMax = e.t === 'tree' || e.t === 'bigtree' ? 1.45 : 1.55;
      e.tiltDir = dir;
      e.omega = 2 + 4 * nk;
      this.moving.add(e);
    }
  }

  stepFalling(dt) {
    for (let k = this.falling.length - 1; k >= 0; k--) {
      const f = this.falling[k];
      f.t += dt;
      if (f.blown) {
        const B = f.blown;
        const s = Math.min(1, f.t / f.T);
        // Shoved bodily along, slowed by what it drags across, and falling.
        const drag = Math.exp(-1.4 * dt);
        B.vx *= drag; B.vz *= drag;
        B.vy -= 9.8 * dt;
        B.x += B.vx * dt; B.z += B.vz * dt; B.y = Math.max(-f.h * 0.3, B.y + B.vy * dt);
        f.g.position.set(f.b.x + B.x, f.b.level + B.y, f.b.z + B.z);
        f.g.setRotationFromAxisAngle(f.axis, Math.min(1.7, B.spin * f.t * (0.5 + f.t)));
        // Coming apart as it goes: less of it with every moment.
        const e = s * s;
        f.g.scale.set(Math.max(0.05, 1 - 0.7 * e), Math.max(0.03, 1 - 0.9 * e), Math.max(0.05, 1 - 0.7 * e));
        B.shed += dt * (14 + 22 * B.nk);
        if (B.shed >= 1) {
          const m = Math.floor(B.shed);
          B.shed -= m;
          const up = f.h * (1 - e) * Math.random();
          this.spray(f.g.position.x + B.ux * up * 0.6, f.b.level + up * 0.8 + 1, f.g.position.z + B.uz * up * 0.6,
            m, B.pal, 0.4 + f.h / 70, 5, 4, [B.ux, B.uz, 20 + 50 * B.nk]);
        }
        if (this.fx && Math.random() < dt * 5) {
          this.fx.dust(f.g.position.x, f.b.level + 1 + Math.random() * f.h * 0.3, f.g.position.z, 2.5 + Math.hypot(f.b.w, f.b.d) / 14);
        }
        if (s >= 1) {
          this.group.remove(f.g);
          f.g.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
          this.falling.splice(k, 1);
        }
        continue;
      }
      const s = Math.min(1, f.t / f.T);
      // Slowly at first and then all at once: a building comes down at the
      // speed things fall.
      const e = s * s;
      f.g.scale.y = Math.max(0.02, 1 - e * 0.97);
      f.g.position.y = f.b.level - e * 0.4;
      f.g.setRotationFromAxisAngle(f.axis, f.lean * e);
      if (this.fx && Math.random() < dt * 6) {
        const a = Math.random() * Math.PI * 2;
        const R = Math.hypot(f.b.w, f.b.d) / 2;
        this.fx.dust(f.b.x + Math.sin(a) * R, f.b.level + f.h * (1 - e) * 0.5, f.b.z + Math.cos(a) * R, 2 + R / 10);
      }
      if (s >= 1) {
        this.group.remove(f.g);
        f.g.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
        this.falling.splice(k, 1);
      }
    }
  }

  /**
   * What Monster One has of the works in her hands (see readLump in
   * shared/monster.js), as a group centred on its own middle, its own
   * axes the town's: the whole building as it stood, with the ground it was
   * torn out of still under it, if she pulled it up whole; a ragged block of
   * its walls, broken off top and bottom, if she tore a piece off it; or a
   * slab of a sea wall's concrete.
   */
  lumpMesh(L) {
    const bufs = new Bufs();
    const b = L.k === 'b' ? buildingById(this.world, L.id) : null;
    const earth = [0.36, 0.29, 0.21];
    const hw = L.w / 2, hd = L.d / 2, hh = L.h / 2;
    const r = rngOf((L.id * 2654435761) >>> 0);
    if (b && L.whole) {
      // As it stood, on its own plot, brought round to its own middle.
      const g0 = new Bufs();
      buildingInto(g0, b, 0, null);
      for (const [k, buf] of g0.m) {
        const out = bufs.get(k);
        for (let i = 0; i < buf.p.length; i += 3) out.p.push(buf.p[i] - b.x, buf.p[i + 1] - hh, buf.p[i + 2] - b.z);
        out.n.push(...buf.n); out.u.push(...buf.u); out.c.push(...buf.c);
      }
      // The ground it came up out of, clinging under it.
      const s = Math.sin(b.rot), k = Math.cos(b.rot);
      const Fb = (a, y, c) => [k * a + s * c, y - hh, -s * a + k * c];
      const dirt = bufs.get('plain');
      dirt.quad(Fb(-hw, 0, -hd), Fb(hw, 0, -hd), Fb(hw, 0, hd), Fb(-hw, 0, hd), null, earth);
      for (let n = 0; n < 5; n++) {
        blobInto(dirt, Fb, (r() - 0.5) * L.w * 0.8, -0.5, (r() - 0.5) * L.d * 0.8,
          2 + r() * hw * 0.4, 1 + r() * 2.5, 2 + r() * hd * 0.4, earth.map((v) => v * (0.8 + r() * 0.3)), n + 1);
      }
    } else {
      const F = (a, y, c) => [a, y, c];
      const pal = b ? col((WALLS[b.wall] || WALLS[0]).c) : [0.68, 0.66, 0.62];
      const key = !b ? 'concrete' : b.kind === 'warehouse' || b.kind === 'factory' ? 'warehouse' : (WALLS[b.wall] || WALLS[0]).k;
      const face = bufs.get(key);
      const fh = 3.2;
      // Its sides, to a broken edge along the top.
      const tops = [0, 1, 2, 3].map(() => hh * (0.55 + r() * 0.45));
      const side = (a0, c0, a1, c1, t0, t1) => {
        const len = Math.hypot(a1 - a0, c1 - c0);
        const uv = b ? [[0, 0], [len / 3.2, 0], [len / 3.2, -(t1 + hh) / fh], [0, -(t0 + hh) / fh]] : null;
        face.quad(F(a0, -hh, c0), F(a1, -hh, c1), F(a1, t1, c1), F(a0, t0, c0), uv, pal);
      };
      side(-hw, hd, hw, hd, tops[0], tops[1]);
      side(hw, hd, hw, -hd, tops[1], tops[2]);
      side(hw, -hd, -hw, -hd, tops[2], tops[3]);
      side(-hw, -hd, -hw, hd, tops[3], tops[0]);
      // The broken top and bottom: floors and rubble, and torn concrete.
      const broke = bufs.get('plain');
      const dark = pal.map((v) => v * 0.55);
      broke.quad(F(-hw, tops[0], hd), F(hw, tops[1], hd), F(hw, tops[2], -hd), F(-hw, tops[3], -hd), null, dark);
      broke.quad(F(-hw, -hh, -hd), F(hw, -hh, -hd), F(hw, -hh, hd), F(-hw, -hh, hd), null, b ? earth : dark);
      for (let n = 0; n < 4; n++) {
        blobInto(broke, F, (r() - 0.5) * L.w * 0.7, hh * 0.5, (r() - 0.5) * L.d * 0.7,
          1 + r() * hw * 0.35, 0.8 + r() * 1.5, 1 + r() * hd * 0.35, dark.map((v) => v * (0.8 + r() * 0.4)), n + 7);
      }
    }
    const g = bufs.meshes(this.mats);
    g.name = 'monster-lump';
    return g;
  }

  /** What she tore apart in her hands, coming down out of them at (x, y, z). */
  shred(L, x, y, z) {
    const b = L && L.k === 'b' ? buildingById(this.world, L.id) : null;
    const pal = b ? col((WALLS[b.wall] || WALLS[0]).c) : [0.68, 0.66, 0.62];
    const size = Math.cbrt(Math.max(1, (L?.w || 10) * (L?.d || 10) * (L?.h || 10)));
    for (let k = 0; k < 6; k++) this.spray(x, y - k * 2, z, 18 + Math.round(size), pal, 0.6 + size / 25, 7 + size / 4, 3);
    this.spray(x, y, z, 20, [0.5, 0.6, 0.65], 0.2, 6, 4);
    this.spray(x, y, z, 16, [0.32, 0.22, 0.16], 0.45, 6, 3);
    if (this.fx) for (let k = 0; k < 4; k++) this.fx.dust(x + (Math.random() - 0.5) * size, y - k * 6, z + (Math.random() - 0.5) * size, 3 + size / 6);
  }

  /** Called when the ground has been redrawn: walls are re-cut against it. */
  groundChanged() {
    (this.world.works?.walls || []).forEach((_, ri) => this.buildWall(ri));
  }

  update(dt, camera) {
    if (this.wallDirty.size) {
      for (const ri of this.wallDirty) this.buildWall(ri);
      this.wallDirty.clear();
    }
    if (this.dirty.size) {
      for (const k of this.dirty) this.buildChunk(k);
      this.dirty.clear();
    }
    // Detail by distance, a few times a second: see lod.
    this.lodT = (this.lodT || 0) - dt;
    if (this.lodT <= 0) { this.lodT = 0.2; this.lod(camera); }
    this.eye = camera?.position || this.eye;
    this.stepFalling(dt);
    this.collapser.step(dt);
    // The walls the shells have holed, drawn again a couple of times a second
    // at most: a street under a broadside takes a dozen rounds in a second.
    this.scarT -= dt;
    if (this.scarDirty.size && this.scarT <= 0) {
      this.scarT = 0.5;
      for (const k of this.scarDirty) this.buildChunk(k);
      this.scarDirty.clear();
    }
    this.stepProps(dt);
    // The traffic only drives where there is anybody near enough to see it.
    if (this.trafficOn !== false) this.stepTraffic(dt);
    this.stepDebris(dt);
    this.civilians?.update(dt, camera);
    if (!this.plans.length) return;
    // Fire, in the burning buildings nearest the eye: flame out of the
    // windows and the roof, and the smoke of a town alight.
    const eye = camera?.position;
    const burning = [];
    for (const key in this.world.ruin?.b || {}) {
      const r = this.world.ruin.b[key];
      if (!r.f) continue;
      const b = buildingById(this.world, Number(key));
      if (!b) continue;
      burning.push({ b, r, d: eye ? Math.hypot(b.x - eye.x, b.z - eye.z) : 0 });
    }
    burning.sort((a, b) => a.d - b.d);
    for (const { b, r } of burning.slice(0, 14)) {
      const h = standingHeight(b, r);
      this.flames?.at(`town${b.id}`, b.x, b.level + Math.max(2, h * 0.7), b.z, 0.55 + r.d * 0.4, Math.min(28, Math.max(b.w, b.d) * 0.8));
    }
    // And what has come down lately goes on smoking.
    this.smoulder -= dt;
    if (this.smoulder <= 0 && this.fx) {
      this.smoulder = 0.45;
      for (const [id, t] of this.recent) {
        const left = t - 0.45;
        if (left <= 0) { this.recent.delete(id); continue; }
        this.recent.set(id, left);
        const b = buildingById(this.world, id);
        if (!b || (eye && Math.hypot(b.x - eye.x, b.z - eye.z) > 4000)) continue;
        const h = standingHeight(b, ruinOf(this.world, id));
        this.fx.wreckSmoke(b.x + (Math.random() - 0.5) * b.w * 0.5, b.level + h + 1, b.z + (Math.random() - 0.5) * b.d * 0.5, 0);
      }
    }
  }

  dispose() {
    this.collapser?.dispose();
    this.civilians?.dispose();
    this.scene.remove(this.group);
    this.group.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
  }
}

