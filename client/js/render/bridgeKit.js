// The bridge kit: everything that stands on a bridge, her periscopes and her
// searchlights, as modelled in Blender (build/bridges/).
//
// The models carry no colours of their own. Every corner of them says which of
// fifteen things it is made of -- her paint, brass, teak, leather -- and how
// much is over it, and the navy whose ship it is says what colour those are.
// So one set of models does for every navy, and everything standing on a bridge
// goes to the card as one mesh in one material.
//
// The faces -- compass cards, telegraph dials, charts, radar scopes -- are
// drawn on one sheet here, and are one more mesh.

import * as THREE from '../../../vendor/three.module.js';

/** What each slot is made of, where no navy says otherwise: colour, roughness, metal. */
const STUFF = {
  paint: [0xb9beb6, 0.55, 0], brass: [0xb98f45, 0.3, 1], steel: [0x9aa0a5, 0.36, 1], black: [0x17191b, 0.42, 0],
  wood: [0x6d4527, 0.45, 0], red: [0xa3281f, 0.45, 0], leather: [0x46301f, 0.5, 0], cream: [0xd9d2bb, 0.5, 0],
  glass: [0x22303a, 0.08, 0], trim: [0x3a4046, 0.5, 0.2], glow: [0xffd9a0, 0.6, 0], rubber: [0x141414, 0.85, 0],
  mirror: [0x8f9aa3, 0.12, 1], canvas: [0xb9b093, 0.9, 0], green: [0x1f6a42, 0.45, 0],
};

/** What the kit's shading asks of the hour: 0 by day, 1 in the middle of the night. */
export const KIT_UNIFORMS = { uKitNight: { value: 0 } };

const sets = { bridge: null, lamp: null };
const loading = {};

function open(m) {
  const raw = m.B64;
  let bytes;
  if (typeof Buffer !== 'undefined') bytes = new Uint8Array(Buffer.from(raw, 'base64'));
  else {
    const s = atob(raw);
    bytes = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) bytes[i] = s.charCodeAt(i);
  }
  return { slots: m.SLOTS, kit: m.KIT, buf: bytes.buffer, base: bytes.byteOffset, parts: new Map() };
}

/** Have the bridge fittings in: asked for when a man first goes up to a bridge. */
export function loadBridgeKit() {
  loading.bridge ||= import('./bridgeKit.data.js').then((m) => (sets.bridge = open(m)))
    .catch((e) => { loading.bridge = null; throw e; });
  return loading.bridge;
}
/** And the searchlights, which every ship carries. */
export function loadLampKit() {
  loading.lamp ||= import('./lampKit.data.js').then((m) => (sets.lamp = open(m)))
    .catch((e) => { loading.lamp = null; throw e; });
  return loading.lamp;
}
export const bridgeKitReady = () => !!sets.bridge;
export const lampKitReady = () => !!sets.lamp;

const setOf = (name) => (name.startsWith('sl_') ? sets.lamp : sets.bridge);
/** A piece as it was packed: { parts, faces, size }, or null. */
export function piece(name) { return setOf(name)?.kit[name] || null; }

/** One part's corners: positions in metres, normals, slots, shade and triangles. */
export function partOf(name, part = 'body') {
  const set = setOf(name);
  const p = set?.kit[name]?.parts[part];
  if (!p) return null;
  const key = `${name}/${part}`;
  if (set.parts.has(key)) return set.parts.get(key);
  let [o, n, m] = p;
  o += set.base;
  const at = p.length > 3 ? p.slice(3) : [0, 0, 0];
  const pos = new Float32Array(n * 3);
  const q = new Int16Array(set.buf, o, n * 3);
  for (let i = 0; i < n * 3; i++) pos[i] = q[i] / 4000;
  o += n * 6;
  const nrm = new Int8Array(set.buf, o, n * 3);
  o += n * 3;
  const slot = new Uint8Array(set.buf, o, n);
  o += n;
  const ao = new Uint8Array(set.buf, o, n);
  o += n;
  o += o & 1;
  const index = new Uint16Array(set.buf, o, m);
  const out = { pos, nrm, slot, ao, index, at };
  set.parts.set(key, out);
  return out;
}

/** How much room a piece takes on the deck, in its own frame: [x0, z0, x1, z1, height]. */
export function footprint(name) {
  const k = piece(name);
  if (!k) return [-0.3, -0.3, 0.3, 0.3, 1];
  if (k.foot) return k.foot;
  const b = [9, 9, -9, -9, 0];
  for (const part of Object.keys(k.parts)) {
    const p = partOf(name, part);
    for (let i = 0; i < p.pos.length; i += 3) {
      const x = p.pos[i] + p.at[0], y = p.pos[i + 1] + p.at[1], z = p.pos[i + 2] + p.at[2];
      if (x < b[0]) b[0] = x; if (x > b[2]) b[2] = x;
      if (z < b[1]) b[1] = z; if (z > b[3]) b[3] = z;
      if (y > b[4]) b[4] = y;
    }
  }
  k.foot = b;
  return b;
}

// ---------------------------------------------------------- the material --

/** What a surface may have drawn on it: planking, linoleum in strips, tread plate, a grating. */
export const PATTERN = { none: 0, planks: 1, lino: 2, tread: 3, grating: 4 };

let KIT_MAT = null;
/** The one material everything of the kit wears. */
export function kitMaterial() {
  if (KIT_MAT) return KIT_MAT;
  const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, metalness: 1 });
  m.name = 'bridge-kit';
  m.userData.ownPaint = true;
  m.onBeforeCompile = (s) => {
    s.uniforms.uKitNight = KIT_UNIFORMS.uKitNight;
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
attribute vec4 aCol;
attribute vec4 aSurf;
varying vec4 vKitCol;
varying vec4 vKitSurf;
varying vec3 vKitP;
varying vec3 vKitN;`).replace('#include <begin_vertex>', `#include <begin_vertex>
vKitCol = aCol;
vKitSurf = aSurf;
vKitP = position;
vKitN = normal;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
uniform float uKitNight;
varying vec4 vKitCol;
varying vec4 vKitSurf;
varying vec3 vKitP;
varying vec3 vKitN;
float kitHash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float kitNoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(kitHash(i), kitHash(i + vec2(1.0, 0.0)), f.x), mix(kitHash(i + vec2(0.0, 1.0)), kitHash(i + vec2(1.0, 1.0)), f.x), f.y);
}
// A dark line at every whole number of c, w wide, gone soft where it is too fine to see.
float kitLine(float c, float w) {
  float fw = fwidth(c) + 1e-5;
  float d = abs(fract(c + 0.5) - 0.5);
  return (1.0 - smoothstep(w * 0.5, w * 0.5 + fw * 1.4, d)) * min(1.0, w * 1.5 / fw);
}`).replace('#include <color_fragment>', `
vec3 kitBase = pow(vKitCol.rgb, vec3(2.2));
int kitPat = int(vKitSurf.z * 255.0 + 0.5);
float kitRough = vKitSurf.x;
float kitWorn = kitNoise(vKitP.xz * 1.7 + vKitP.y * 1.3) * 0.6 + kitNoise(vKitP.xz * 9.0 + vKitP.yy * 7.0) * 0.4;
if (kitPat == 1) {
  float n = vKitP.x / 0.13, id = floor(n);
  float butt = vKitP.z / 3.2 + kitHash(vec2(id, 3.0));
  kitBase *= 0.86 + 0.24 * kitHash(vec2(id, floor(butt))) + 0.10 * (kitNoise(vec2(vKitP.x * 90.0, vKitP.z * 3.0)) - 0.5);
  float l = max(kitLine(n, 0.06), kitLine(butt, 0.0025));
  kitBase = mix(kitBase, vec3(0.012, 0.011, 0.010), l * 0.85);
} else if (kitPat == 2) {
  float l = max(kitLine(vKitP.x / 1.2 + 0.5, 0.006), kitLine(vKitP.z / 2.4, 0.003));
  kitBase = mix(kitBase * (0.92 + 0.14 * kitWorn), kitBase * 0.35, l);
  kitRough = mix(kitRough, kitRough * 0.75, kitWorn);
} else if (kitPat == 3) {
  vec2 q = vKitP.xz / 0.045; vec2 c = floor(q); vec2 f = fract(q) - 0.5;
  if (mod(c.x + c.y, 2.0) > 0.5) f = vec2(f.y, -f.x);
  float st = 1.0 - smoothstep(0.0, 0.12, max(abs(f.x + f.y) * 0.7 - 0.06, abs(f.x - f.y) * 0.7 - 0.3));
  float far = clamp(fwidth(q.x) * 1.6, 0.0, 1.0);
  kitBase *= 0.9 + 0.35 * mix(st, 0.35, far) + 0.12 * (kitWorn - 0.5);
} else if (kitPat == 4) {
  float l = max(kitLine(vKitP.x / 0.055, 0.55), kitLine(vKitP.z / 0.055, 0.22));
  kitBase *= 0.35 + 0.75 * l;
} else kitBase *= 0.95 + 0.1 * kitWorn;
diffuseColor.rgb = kitBase;
`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(kitRough + 0.12 * (kitWorn - 0.5), 0.05, 1.0);')
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor = vKitSurf.y;')
      .replace('#include <emissivemap_fragment>', `
int kitWhat = int(vKitSurf.w * 255.0 + 0.5);
bool kitIn = mod(float(kitWhat), 2.0) > 0.5;
if (kitWhat >= 2) totalEmissiveRadiance += mix(vec3(0.85, 0.72, 0.5), vec3(1.0, 0.09, 0.03), uKitNight);
else if (kitIn) totalEmissiveRadiance += kitBase * vKitCol.a * mix(vec3(0.08), vec3(0.045, 0.010, 0.006), uKitNight);`)
      .replace('#include <aomap_fragment>', `
{
  // Under a deckhead the sun comes in by the windows, not through the roof.
  float shut = kitIn ? 0.26 : 1.0;
  float ao = vKitCol.a;
  reflectedLight.directDiffuse *= shut * mix(ao, 1.0, 0.35);
  reflectedLight.directSpecular *= shut * ao;
  // What light there is comes in at the windows: forward most of all, and less of it further aft.
  float win = kitIn ? 0.85 + 1.15 * max(0.0, vKitN.z) + 0.5 * abs(vKitN.x) + 0.45 * max(0.0, vKitN.y) * exp(min(0.0, vKitP.z) * 0.45) : 1.0;
  reflectedLight.indirectDiffuse *= ao * win;
  // Bright metal and polished wood show what is round them: the sky over a
  // dark deck, or the windows of the room.
  vec3 r = inverseTransformDirection(reflect(-geometryViewDir, normal), viewMatrix);
  float up = kitIn ? smoothstep(-0.25, 0.1, r.y) * (1.0 - 0.75 * smoothstep(0.25, 0.7, r.y)) : smoothstep(-0.35, 0.45, r.y);
  float fr = pow(1.0 - clamp(dot(normal, geometryViewDir), 0.0, 1.0), 5.0);
  vec3 f0 = mix(vec3(0.04), kitBase, metalnessFactor);
  vec3 f = f0 + (max(vec3(1.0 - roughnessFactor), f0) - f0) * fr;
  reflectedLight.indirectSpecular += irradiance * RECIPROCAL_PI * f * ao * mix(0.32, mix(1.75, 0.95, roughnessFactor), up);
}`);
  };
  m.customProgramCacheKey = () => 'bridge-kit-1';
  KIT_MAT = m;
  return m;
}

// ---------------------------------------------------------- the sheet of faces --

const SHEET_W = 2048, SHEET_H = 1024;
const TELEGRAPH = {
  usa: ['FULL', '2/3', '1/3', 'STOP', '1/3', '2/3', 'STD', 'FULL', 'FLANK'],
  gbr: ['FULL', 'HALF', 'SLOW', 'STOP', 'SLOW', 'HALF', 'FULL'],
  ger: ['VOLLE', 'HALBE', 'LANGS.', 'STOP', 'KLEINE', 'HALBE', 'GROSSE', 'ÄUSSERST'],
  jpn: ['後進', '半速', '微速', '停止', '微速', '半速', '原速', '強速', '最大'],
  fra: ['TOUTE', 'DEMI', 'LENTE', 'STOP', 'LENTE', 'DEMI', 'TOUTE'],
  ned: ['VOL', 'HALF', 'LANGZ.', 'STOP', 'LANGZ.', 'HALF', 'VOL'],
  ita: ['TUTTA', 'MEZZA', 'ADAGIO', 'FERMA', 'ADAGIO', 'MEZZA', 'TUTTA'],
  sov: ['ПОЛНЫЙ', 'СРЕДНИЙ', 'МАЛЫЙ', 'СТОП', 'МАЛЫЙ', 'СРЕДНИЙ', 'ПОЛНЫЙ'],
  chn: ['全速', '半速', '微速', '停车', '微速', '半速', '全速'],
  arg: ['TODA', 'MEDIA', 'POCA', 'PARA', 'POCA', 'MEDIA', 'TODA'],
};
/** Astern and ahead, as each navy's telegraph says them. */
const WAYS = {
  usa: ['BACK', 'AHEAD'], gbr: ['ASTERN', 'AHEAD'], ger: ['ZURÜCK', 'VORAUS'], jpn: ['後', '前'], fra: ['ARRIÈRE', 'AVANT'],
  ned: ['ACHTERUIT', 'VOORUIT'], ita: ['INDIETRO', 'AVANTI'], sov: ['НАЗАД', 'ВПЕРЁД'], chn: ['后退', '前进'], arg: ['ATRÁS', 'AVANTE'],
};
const WORDS = {
  rudder: { gbr: 'WHEEL', ger: 'RUDER', fra: 'BARRE', ita: 'TIMONE', sov: 'РУЛЬ', jpn: '舵角', chn: '舵角', ned: 'ROER', arg: 'TIMÓN', usa: 'RUDDER' },
  rpm: { ger: 'U/MIN', fra: 'TOURS', ita: 'GIRI', sov: 'ОБ/МИН', jpn: '回転', chn: '转速', ned: 'TOEREN', arg: 'R.P.M.', usa: 'R.P.M.', gbr: 'R.P.M.' },
  knots: { ger: 'KNOTEN', fra: 'NŒUDS', ita: 'NODI', sov: 'УЗЛЫ', jpn: '節', chn: '节', ned: 'KNOPEN', arg: 'NUDOS', usa: 'KNOTS', gbr: 'KNOTS' },
  depth: { ger: 'METER', fra: 'MÈTRES', usa: 'FEET', gbr: 'FEET' },
};

// Where on the sheet each is: x, y, w, h in pixels.
const CELL = {};
['tele', 'rudder', 'compass', 'rpm', 'knots', 'heel', 'clock', 'baro', 'bearing', 'selector', 'amps', 'depth', 'ppi', 'plain']
  .forEach((k, i) => { CELL[k] = [(i % 8) * 256, Math.floor(i / 8) * 256, 256, 256]; });
Object.assign(CELL, {
  chart: [0, 512, 768, 512], plot: [768, 512, 640, 440], ppi2: [1408, 512, 320, 192], conn: [1728, 512, 320, 192],
  nav: [1408, 704, 320, 192], eng: [1728, 704, 320, 192],
});

function drawSheet(c, nation, sub) {
  c.fillStyle = '#e9e3cf';
  c.fillRect(0, 0, SHEET_W, SHEET_H);
  const cell = (k, fn) => {
    const [x, y, w, h] = CELL[k];
    c.save();
    c.beginPath(); c.rect(x, y, w, h); c.clip();
    c.translate(x, y);
    fn(w, h);
    c.restore();
  };
  const face = (bg = '#ece6d3', ink = '#141414') => { c.fillStyle = bg; c.fillRect(0, 0, 256, 256); c.fillStyle = ink; c.strokeStyle = ink; c.textAlign = 'center'; c.textBaseline = 'middle'; };
  const on = (a, r) => [128 + Math.sin(a) * r, 128 - Math.cos(a) * r];
  const tick = (a, r0, r1, w) => { c.lineWidth = w; c.beginPath(); c.moveTo(...on(a, r0)); c.lineTo(...on(a, r1)); c.stroke(); };
  const word = (t, a, r, px, turn = true) => { c.save(); c.translate(...on(a, r)); if (turn) c.rotate(a); c.font = `bold ${px}px sans-serif`; c.fillText(t, 0, 0); c.restore(); };
  const scale = (from, to, a0, a1, step, sub2, title, px = 22, opts = {}) => {
    const n = Math.round((to - from) / step);
    for (let i = 0; i <= n * sub2; i++) tick(a0 + (a1 - a0) * i / (n * sub2), i % sub2 ? 106 : 98, 118, i % sub2 ? 2 : 4);
    for (let i = 0; i <= n; i++) word(String(opts.abs ? Math.abs(from + i * step) : from + i * step), a0 + (a1 - a0) * i / n, 80, px, false);
    c.font = 'bold 17px sans-serif'; c.fillText(title, 128, 178);
  };
  const w = (k) => WORDS[k][nation] || WORDS[k].gbr;
  // The telegraph: sectors, astern to the left and ahead to the right, as rung.
  cell('tele', () => {
    face('#efe9d8');
    const T = TELEGRAPH[nation] || TELEGRAPH.gbr, n = T.length, mid = T.findIndex((t) => /STOP|停止|СТОП|停车|FERMA|PARA/.test(t));
    const at = (i) => (i < mid ? -2.3 * (mid - i) / mid : 2.3 * (i - mid) / (n - 1 - mid));
    for (let i = 0; i < n; i++) {
      const half = 2.3 / (i < mid ? mid : n - 1 - mid) / 2, a = at(i);
      c.fillStyle = i === mid ? '#a3281f' : i < mid ? '#e8d7c8' : '#dfe6da';
      c.beginPath(); c.moveTo(128, 128); c.arc(128, 128, 122, a - half - Math.PI / 2, a + half - Math.PI / 2); c.closePath(); c.fill();
      c.strokeStyle = '#141414'; tick(a - half, 44, 122, 2.5); tick(a + half, 44, 122, 2.5);
      c.fillStyle = i === mid ? '#fff' : '#141414';
      c.font = 'bold 24px sans-serif';
      word(T[i], a, 96, Math.max(11, Math.min(24, 24 * half * 2 * 84 / (c.measureText(T[i]).width + 6))));
    }
    c.fillStyle = '#efe9d8'; c.beginPath(); c.arc(128, 128, 46, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#141414'; c.font = 'bold 13px sans-serif';
    const [bk, ah] = WAYS[nation] || WAYS.gbr;
    word(bk, -1.2, 60, 12); word(ah, 1.2, 60, 12);
    c.fillText(ah.length > 1 ? '' : '', 128, 220);
  });
  cell('rudder', () => {
    face();
    // To port is to the left; the scale lies over the top of the dial.
    for (let d = -35; d <= 35; d += 5) { c.strokeStyle = d < 0 ? '#9c1f17' : d > 0 ? '#14603a' : '#141414'; tick(d / 35 * 1.9, d % 10 ? 104 : 94, 118, d % 10 ? 3 : 5); }
    for (let d = -30; d <= 30; d += 10) { c.fillStyle = d < 0 ? '#9c1f17' : d > 0 ? '#14603a' : '#141414'; word(String(Math.abs(d)), d / 35 * 1.9, 76, 22, false); }
    c.fillStyle = '#141414'; c.font = 'bold 18px sans-serif'; c.fillText(w('rudder'), 128, 188);
  });
  cell('compass', () => {
    face('#f0ead9');
    for (let d = 0; d < 360; d += 5) tick(d * Math.PI / 180, d % 10 ? 112 : 104, 124, d % 10 ? 1.6 : 3);
    for (let d = 0; d < 360; d += 30) word(d % 90 ? String(d).padStart(3, '0') : 'NESW'[d / 90], d * Math.PI / 180, 86, d % 90 ? 19 : 32);
    c.strokeStyle = '#141414'; c.lineWidth = 1.5; c.beginPath(); c.arc(128, 128, 62, 0, 7); c.stroke();
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, r = i % 2 ? 34 : 56; c.fillStyle = i ? '#26364a' : '#a3281f'; c.beginPath(); c.moveTo(...on(a, r)); c.lineTo(...on(a + 0.39, 14)); c.lineTo(128, 128); c.closePath(); c.fill(); c.globalAlpha = 0.45; c.beginPath(); c.moveTo(...on(a, r)); c.lineTo(...on(a - 0.39, 14)); c.lineTo(128, 128); c.closePath(); c.fill(); c.globalAlpha = 1; }
  });
  cell('rpm', () => { face('#17191b', '#ece6d3'); scale(0, 400, -2.3, 2.3, 50, 5, w('rpm'), 18); });
  cell('knots', () => { face('#17191b', '#ece6d3'); scale(0, 40, -2.3, 2.3, 5, 5, w('knots')); });
  cell('heel', () => { face(); for (let d = -40; d <= 40; d += 5) tick(Math.PI + d / 40 * 1.1, d % 10 ? 106 : 96, 118, d % 10 ? 2 : 4); for (let d = -40; d <= 40; d += 10) word(String(Math.abs(d)), Math.PI + d / 40 * 1.1, 78, 20, false); c.lineWidth = 5; c.beginPath(); c.moveTo(128, 60); c.lineTo(128, 214); c.stroke(); });
  cell('clock', () => { face(); for (let i = 0; i < 60; i++) tick(i / 30 * Math.PI, i % 5 ? 112 : 102, 120, i % 5 ? 2 : 5); for (let i = 1; i <= 12; i++) word(String(i), i / 6 * Math.PI, 84, 28, false); if (sub) { c.font = '11px sans-serif'; for (let i = 13; i <= 24; i++) word(String(i), i / 6 * Math.PI, 58, 13, false); } });
  cell('baro', () => { face(); scale(28, 31, -2.2, 2.2, 1, 10, 'BAROMETER', 26); });
  cell('bearing', () => { face('#17191b', '#ece6d3'); for (let d = 0; d < 360; d += 5) tick(d * Math.PI / 180, d % 10 ? 110 : 102, 122, d % 10 ? 1.6 : 3); for (let d = 0; d < 360; d += 30) word(String(d), d * Math.PI / 180, 82, 20, false); c.strokeStyle = '#d8b25a'; tick(0.7, 0, 96, 5); tick(4.1, 0, 60, 4); });
  cell('selector', () => { face('#17191b', '#ece6d3'); for (let i = 0; i < 12; i++) { word(String(i + 1), i / 6 * Math.PI, 96, 26, false); } c.lineWidth = 3; c.beginPath(); c.arc(128, 128, 72, 0, 7); c.stroke(); });
  cell('amps', () => { face(); scale(0, 200, -1.6, 1.6, 50, 5, 'AMPERES', 22); tick(0.7, 0, 92, 5); });
  cell('depth', () => { face('#17191b', '#ece6d3'); if (WORDS.depth[nation] === 'FEET' || nation === 'gbr') scale(0, 450, -2.3, 2.3, 50, 5, 'FEET', 18); else scale(0, 200, -2.3, 2.3, 25, 5, w('depth'), 18); });
  const scope = (cx, cy, R, seed) => {
    const g = c.createRadialGradient(cx, cy, 4, cx, cy, R);
    g.addColorStop(0, '#0f4526'); g.addColorStop(1, '#04160c');
    c.fillStyle = g; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill();
    c.strokeStyle = 'rgba(90,255,150,0.35)'; c.lineWidth = 1.2;
    for (let i = 1; i < 5; i++) { c.beginPath(); c.arc(cx, cy, R * i / 4.2, 0, 7); c.stroke(); }
    c.fillStyle = 'rgba(130,255,180,0.9)';
    for (const [a, d] of [[0.6, 0.6], [2.4, 0.45], [4.4, 0.7], [5.2, 0.34]]) { c.beginPath(); c.arc(cx + Math.cos(a + seed) * R * d, cy + Math.sin(a + seed) * R * d, R * 0.022, 0, 7); c.fill(); }
    for (let k = 0; k < 22; k++) { c.fillStyle = `rgba(110,255,160,${0.012 + k * 0.007})`; c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, R, -1.4 + k * 0.02, -1.38 + k * 0.02 + 0.03); c.fill(); }
  };
  cell('ppi', () => { c.fillStyle = '#020604'; c.fillRect(0, 0, 256, 256); scope(128, 128, 124, 0); });
  cell('plain', () => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, 256, 256); });
  const sheet = (k, seed, glass) => cell(k, (W, H) => {
    c.fillStyle = glass ? '#d9dccb' : '#ebe4cb'; c.fillRect(0, 0, W, H);
    let r = seed; const rnd = () => { r = (r * 9301 + 49297) % 233280; return r / 233280; };
    c.strokeStyle = 'rgba(70,90,120,0.4)'; c.lineWidth = 1;
    for (let x = 0; x < W; x += 48) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); }
    for (let y = 0; y < H; y += 48) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
    if (!glass) {
      for (let k2 = 0; k2 < 3; k2++) {
        c.fillStyle = ['#c9dbe0', '#d8e4df', '#d6c79a'][k2]; c.beginPath(); c.moveTo(0, H * 0.1);
        const off = [70, 34, 0][k2]; let q = seed + 7; const rr = () => { q = (q * 9301 + 49297) % 233280; return q / 233280; };
        for (let x = 0; x <= W * 0.5; x += 14) c.lineTo(x + off * 0.4, H * (0.1 + rr() * 0.09) + x * 0.35 + off);
        c.lineTo(W * 0.34 + off, H); c.lineTo(0, H); c.closePath(); c.fill();
        if (k2 === 2) { c.strokeStyle = '#5b4b2a'; c.lineWidth = 2; c.stroke(); }
      }
      c.fillStyle = 'rgba(40,60,90,0.75)'; c.font = '12px serif';
      for (let i = 0; i < 150; i++) c.fillText(String(Math.round(6 + rnd() * 90)), W * (0.42 + rnd() * 0.56), H * (0.05 + rnd() * 0.9));
    }
    c.strokeStyle = '#8c2f86'; c.lineWidth = 1.4;
    for (const R of [70, 58]) { c.beginPath(); c.arc(W * 0.82, H * 0.74, R, 0, 7); c.stroke(); }
    for (let i = 0; i < 72; i++) { const a = i / 36 * Math.PI, r0 = i % 6 ? 64 : 56; c.beginPath(); c.moveTo(W * 0.82 + Math.cos(a) * r0, H * 0.74 + Math.sin(a) * r0); c.lineTo(W * 0.82 + Math.cos(a) * 70, H * 0.74 + Math.sin(a) * 70); c.stroke(); }
    c.strokeStyle = '#23262a'; c.lineWidth = 2; c.beginPath(); c.moveTo(W * 0.48, H * 0.94); c.lineTo(W * 0.62, H * 0.6); c.lineTo(W * 0.95, H * 0.3); c.stroke();
    for (const t of [0.2, 0.5, 0.8]) { const x = W * (0.48 + 0.14 * t), y = H * (0.94 - 0.34 * t); c.beginPath(); c.moveTo(x - 6, y - 3); c.lineTo(x + 6, y + 3); c.stroke(); c.fillStyle = '#23262a'; c.font = 'bold 12px sans-serif'; c.fillText(`${8 + Math.round(t * 5)}00`, x + 12, y + 4); }
    if (glass) { c.strokeStyle = '#a3281f'; c.beginPath(); c.moveTo(W * 0.9, H * 0.1); c.lineTo(W * 0.5, H * 0.4); c.lineTo(W * 0.2, H * 0.36); c.stroke(); c.strokeStyle = '#1d4f8f'; c.beginPath(); c.moveTo(W * 0.1, H * 0.9); c.lineTo(W * 0.34, H * 0.62); c.lineTo(W * 0.42, H * 0.5); c.stroke(); }
  });
  sheet('chart', 1234, false);
  sheet('plot', 777, true);
  const screen = (k, fn) => cell(k, (W, H) => { c.fillStyle = '#07121a'; c.fillRect(0, 0, W, H); c.textAlign = 'left'; c.textBaseline = 'middle'; fn(W, H); });
  screen('ppi2', (W, H) => { scope(H / 2 + 4, H / 2, H / 2 - 8, 1.2); c.fillStyle = '#7df0b0'; c.font = '12px monospace'; ['RNG  24 NM', 'HDG  047.2', 'SPD  18.4', 'TRK 1204', 'CPA  3.1', 'TCPA 14:20'].forEach((t, i) => c.fillText(t, H + 20, 24 + i * 24)); });
  screen('conn', (W) => { c.strokeStyle = '#9fd4ff'; c.fillStyle = '#9fd4ff'; c.lineWidth = 2; c.beginPath(); c.arc(W / 2, 110, 66, Math.PI, 0); c.stroke(); for (let i = 0; i <= 18; i++) { const a = Math.PI + i / 18 * Math.PI; c.beginPath(); c.moveTo(W / 2 + Math.cos(a) * 66, 110 + Math.sin(a) * 66); c.lineTo(W / 2 + Math.cos(a) * (i % 3 ? 60 : 54), 110 + Math.sin(a) * (i % 3 ? 60 : 54)); c.stroke(); } c.font = 'bold 26px monospace'; c.textAlign = 'center'; c.fillText('047.2', W / 2, 92); c.font = '14px monospace'; c.fillStyle = '#7df0b0'; c.fillText('18.4 KN   RUD 02S  DPT 112', W / 2, 150); c.fillStyle = '#e2b84c'; c.fillRect(24, 172, 120, 8); c.fillStyle = '#7df0b0'; c.fillRect(W - 144, 172, 90, 8); });
  screen('nav', (W, H) => { c.fillStyle = '#123247'; c.fillRect(0, 0, W, H); c.fillStyle = '#b79a55'; c.beginPath(); c.moveTo(0, 0); c.lineTo(110, 0); c.lineTo(86, 60); c.lineTo(120, 110); c.lineTo(60, H); c.lineTo(0, H); c.fill(); c.strokeStyle = 'rgba(160,210,240,0.35)'; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(130 + i * 26, 0); c.quadraticCurveTo(110 + i * 34, H / 2, 90 + i * 40, H); c.stroke(); } c.strokeStyle = '#ff6fd0'; c.lineWidth = 2; c.beginPath(); c.moveTo(150, H); c.lineTo(200, 100); c.lineTo(300, 40); c.stroke(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(190, 116); c.lineTo(184, 130); c.lineTo(196, 130); c.fill(); });
  screen('eng', (W, H) => { c.font = '12px monospace'; ['GTM 1A', 'GTM 1B', 'GTM 2A', 'GTM 2B', 'SHAFT 1', 'SHAFT 2'].forEach((t, i) => { const y = 24 + i * 28; c.fillStyle = '#9fd4ff'; c.fillText(t, 14, y); c.fillStyle = '#16303f'; c.fillRect(90, y - 7, 180, 14); c.fillStyle = i === 2 ? '#e2b84c' : '#7df0b0'; c.fillRect(90, y - 7, [120, 132, 96, 128, 150, 146][i], 14); }); });
}

const SHEETS = new Map();
/** The faces' material for one navy; plain cream where there is no canvas. */
export function faceMaterial(nation, sub = false) {
  const key = `${nation}:${sub ? 1 : 0}`;
  if (SHEETS.has(key)) return SHEETS.get(key);
  let map = null;
  if (typeof document !== 'undefined') {
    const cv = document.createElement('canvas');
    cv.width = SHEET_W; cv.height = SHEET_H;
    drawSheet(cv.getContext('2d'), nation, sub);
    map = new THREE.CanvasTexture(cv);
    map.colorSpace = THREE.SRGBColorSpace;
    map.anisotropy = 8;
  }
  const m = new THREE.MeshLambertMaterial({ color: 0xffffff, map, emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.16 });
  m.userData.ownPaint = true;
  m.userData.keep = true;
  SHEETS.set(key, m);
  return m;
}
/** Drawn again when it is next wanted: a sheet is 11 MB on the card. */
export function dropSheets() {
  for (const m of SHEETS.values()) { m.map?.dispose(); m.dispose(); }
  SHEETS.clear();
}

// ---------------------------------------------------------- putting it together --

const C = new THREE.Color();
const srgb = (hex) => [(hex >> 16) & 255, (hex >> 8) & 255, hex & 255];
/** What a flat face's four numbers say. */
export const SURF = (rough, metal, pattern = 0, inside = 0, glow = 0) => [Math.round(rough * 255), Math.round(metal * 255), pattern, (inside ? 1 : 0) + (glow ? 2 : 0)];

/** A navy's colours for the kit: `own` is { slot: 0xrrggbb | [colour, rough, metal] }. */
export function palette(own = {}) {
  const out = {};
  for (const k in STUFF) {
    const o = own[k];
    out[k] = Array.isArray(o) ? [o[0], o[1] ?? STUFF[k][1], o[2] ?? STUFF[k][2]] : [o ?? STUFF[k][0], STUFF[k][1], STUFF[k][2]];
  }
  return out;
}

/**
 * Pieces and plates gathered into one mesh. `inside` says whether there is a
 * deckhead over it, which keeps the sun off.
 */
export class Assembly {
  constructor(pal, inside = true) {
    this.pal = pal;
    this.inside = inside;
    this.chunks = [];
    this.n = 0;
    this.m = 0;
  }

  raw(pos, nrm, col, surf, index) {
    this.chunks.push({ pos, nrm, col, surf, index });
    this.n += pos.length / 3;
    this.m += index.length;
  }

  /** One part of a piece, by `mat` (a Matrix4) from the piece's frame. */
  part(name, part, mat, inside = this.inside) {
    const p = partOf(name, part);
    if (!p) return;
    const set = setOf(name);
    const n = p.pos.length / 3;
    const pos = new Float32Array(n * 3), nrm = new Int8Array(n * 4), col = new Uint8Array(n * 4), surf = new Uint8Array(n * 4);
    const e = mat.elements;
    const look = set.slots.map((s) => { const [c, r, m] = this.pal[s]; return [...srgb(c), ...SURF(r, m, 0, inside, s === 'glow')]; });
    const flip = mat.determinant() < 0;
    for (let i = 0; i < n; i++) {
      const x = p.pos[i * 3], y = p.pos[i * 3 + 1], z = p.pos[i * 3 + 2];
      pos[i * 3] = e[0] * x + e[4] * y + e[8] * z + e[12];
      pos[i * 3 + 1] = e[1] * x + e[5] * y + e[9] * z + e[13];
      pos[i * 3 + 2] = e[2] * x + e[6] * y + e[10] * z + e[14];
      const a = p.nrm[i * 3], b = p.nrm[i * 3 + 1], c = p.nrm[i * 3 + 2];
      const nx = e[0] * a + e[4] * b + e[8] * c, ny = e[1] * a + e[5] * b + e[9] * c, nz = e[2] * a + e[6] * b + e[10] * c;
      const l = 127 / (Math.hypot(nx, ny, nz) || 1);
      nrm[i * 4] = nx * l; nrm[i * 4 + 1] = ny * l; nrm[i * 4 + 2] = nz * l;
      const k = look[p.slot[i]];
      col[i * 4] = k[0]; col[i * 4 + 1] = k[1]; col[i * 4 + 2] = k[2]; col[i * 4 + 3] = p.ao[i];
      surf[i * 4] = k[3]; surf[i * 4 + 1] = k[4]; surf[i * 4 + 2] = k[5]; surf[i * 4 + 3] = k[6];
    }
    let index = p.index;
    if (flip) { index = p.index.slice(); for (let i = 0; i < index.length; i += 3) { const t = index[i]; index[i] = index[i + 1]; index[i + 1] = t; } }
    this.raw(pos, nrm, col, surf, index);
  }

  /** A flat four-cornered plate, its corners in turn as seen from the side it faces. */
  quad(a, b, c, d, slot, { ao = 255, pattern = 0, inside = this.inside, rough = null, glow = 0 } = {}) {
    const [hex, r, m] = Array.isArray(slot) ? slot : this.pal[slot];
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    if (Math.hypot(nx, ny, nz) < 1e-9) { const wx = c[0] - a[0], wy = c[1] - a[1], wz = c[2] - a[2]; nx = uy * wz - uz * wy; ny = uz * wx - ux * wz; nz = ux * wy - uy * wx; }
    const l = Math.hypot(nx, ny, nz);
    if (l < 1e-9) return;
    const k = 127 / l, s = SURF(rough ?? r, m, pattern, inside, glow), h = srgb(hex);
    const aos = Array.isArray(ao) ? ao : [ao, ao, ao, ao];
    const nrm = new Int8Array(16), col = new Uint8Array(16), surf = new Uint8Array(16);
    for (let i = 0; i < 4; i++) {
      nrm[i * 4] = nx * k; nrm[i * 4 + 1] = ny * k; nrm[i * 4 + 2] = nz * k;
      col.set(h, i * 4); col[i * 4 + 3] = aos[i];
      surf.set(s, i * 4);
    }
    this.raw(new Float32Array([...a, ...b, ...c, ...d]), nrm, col, surf, new Uint16Array([0, 1, 2, 0, 2, 3]));
  }

  /** A box between two corners. */
  box(x0, y0, z0, x1, y1, z1, slot, o) {
    this.quad([x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], slot, o);
    this.quad([x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], slot, o);
    this.quad([x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], slot, o);
    this.quad([x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], slot, o);
    this.quad([x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], slot, o);
    this.quad([x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], slot, o);
  }

  geometry() {
    const g = new THREE.BufferGeometry();
    const pos = new Float32Array(this.n * 3), nrm = new Int8Array(this.n * 4), col = new Uint8Array(this.n * 4), surf = new Uint8Array(this.n * 4);
    const index = this.n > 65535 ? new Uint32Array(this.m) : new Uint16Array(this.m);
    let v = 0, t = 0;
    for (const c of this.chunks) {
      pos.set(c.pos, v * 3); nrm.set(c.nrm, v * 4); col.set(c.col, v * 4); surf.set(c.surf, v * 4);
      for (let i = 0; i < c.index.length; i++) index[t + i] = c.index[i] + v;
      v += c.pos.length / 3; t += c.index.length;
    }
    this.chunks.length = 0;
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    g.setAttribute('normal', new THREE.BufferAttribute(nrm, 4, true));
    g.setAttribute('aCol', new THREE.BufferAttribute(col, 4, true));
    g.setAttribute('aSurf', new THREE.BufferAttribute(surf, 4, true));
    g.setIndex(new THREE.BufferAttribute(index, 1));
    g.computeBoundingSphere();
    return g;
  }
}

/** One part of a piece as a mesh of its own, for what moves. */
export function partMesh(name, part, pal, inside = true) {
  const a = new Assembly(pal, inside);
  a.part(name, part, new THREE.Matrix4());
  const m = new THREE.Mesh(a.geometry(), kitMaterial());
  const p = partOf(name, part);
  m.position.set(...p.at);
  m.userData.dynamic = true;
  return m;
}

/** The frame a face is drawn in: x across it to the viewer's right, y up it, z out of it. */
export function faceFrame(f, out = new THREE.Matrix4()) {
  const n = new THREE.Vector3(...f.n).normalize();
  const u = new THREE.Vector3(...f.u);
  u.addScaledVector(n, -u.dot(n)).normalize();
  const r = new THREE.Vector3().crossVectors(u, n);
  return out.makeBasis(r, u, n).setPosition(...f.c);
}

/** Flat faces off the sheet, gathered into one mesh: round ones and square. */
export class Faces {
  constructor() { this.pos = []; this.nrm = []; this.uv = []; this.index = []; }

  add(f, mat) {
    const [x, y, w, h] = CELL[f.k] || CELL.plain;
    const pts = [];
    if (f.r) { pts.push([0, 0]); for (let i = 0; i <= 28; i++) { const a = i / 28 * Math.PI * 2; pts.push([Math.cos(a), Math.sin(a)]); } } else pts.push([-1, -1], [1, -1], [1, 1], [-1, 1]);
    const sx = f.r || f.w / 2, sy = f.r || f.h / 2, base = this.pos.length / 3;
    const v = new THREE.Vector3(), n = new THREE.Vector3(0, 0, 1).transformDirection(mat);
    for (const [a, b] of pts) {
      v.set(a * sx, b * sy, 0).applyMatrix4(mat);
      this.pos.push(v.x, v.y, v.z);
      this.nrm.push(n.x, n.y, n.z);
      // A round face is cut a hair inside its square, so none of the next one shows.
      const k = f.r ? 0.97 : 0.995;
      this.uv.push((x + w * (0.5 + a * k / 2)) / SHEET_W, 1 - (y + h * (0.5 - b * k / 2)) / SHEET_H);
    }
    if (f.r) for (let i = 1; i <= 28; i++) this.index.push(base, base + i, base + i + 1);
    else this.index.push(base, base + 1, base + 2, base, base + 2, base + 3);
  }

  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.pos, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(this.nrm, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(this.uv, 2));
    g.setIndex(this.index);
    return g;
  }
}

/**
 * The paint on a ship round some places on her, as a colour: the middle one of
 * the grey corners of her plating near them. Her own grey where nothing tells.
 */
const PAINTS = new Map();
export function paintNear(view, places, fallback = 0x6f787e) {
  const key = view.classId || view.cls?.id;
  if (view.group.userData.lampPaint !== undefined) return view.group.userData.lampPaint;
  if (key && PAINTS.has(key)) return PAINTS.get(key);
  const got = [], v = new THREE.Vector3(), m = new THREE.Matrix4(), inv = new THREE.Matrix4();
  view.group.updateWorldMatrix(true, false);
  inv.copy(view.group.matrixWorld).invert();
  view.group.traverse((o) => {
    if (!o.isMesh || o.isInstancedMesh || o.visible === false || got.length > 3000) return;
    const mat = Array.isArray(o.material) ? o.material[0] : o.material, col = o.geometry?.attributes.color, pos = o.geometry?.attributes.position;
    if (!mat?.color || !col || !pos || !mat.vertexColors || mat.transparent) return;
    o.updateWorldMatrix(true, false);
    m.multiplyMatrices(inv, o.matrixWorld);
    const step = Math.max(1, Math.floor(pos.count / 60000));
    for (let i = 0; i < pos.count; i += step) {
      v.fromBufferAttribute(pos, i).applyMatrix4(m);
      for (const p of places) {
        if (Math.abs(v.x - p.x) > 3 || Math.abs(v.z - p.z) > 3 || v.y < p.y - 2.5 || v.y > p.y + 3) continue;
        const r = col.getX(i) * mat.color.r, g = col.getY(i) * mat.color.g, b = col.getZ(i) * mat.color.b, hi = Math.max(r, g, b);
        // Greys only, and none of the blacks: her paint, not a lens or a liferaft.
        if (hi > 0.03 && hi - Math.min(r, g, b) < hi * 0.4) got.push([r + g + b, r, g, b]);
        break;
      }
    }
  });
  let hex = fallback;
  if (got.length > 12) {
    got.sort((a, b) => a[0] - b[0]);
    const q = got[got.length >> 1];
    hex = C.setRGB(q[1], q[2], q[3]).getHex();
  }
  if (key) PAINTS.set(key, hex);
  return hex;
}

/** On a design made in the yard, where the ship her upperworks came off is on her (see composite.js); else null. */
export function superAtOf(group) {
  let at = null;
  group?.traverse?.((o) => { if (!at && o.userData.superAt) at = o.userData.superAt; });
  return at;
}
