// What is handed to the graphics card, watched on its way there.
//
// Two things are done with it. First, a surface's normals go up as four bytes
// a corner rather than twelve (ten bits a way, signed: finer than the eye or
// the light can tell), which the card unpacks by itself. The game's own copy
// stays in full floats, so nothing that works on a hull (the damage, the
// welding, the casts) knows of it. Second, the bytes are added up, so the
// figures in telemetry.js are of what was really asked for and not a guess.
//
// Only the calls that make or fill something are watched all the time. The
// ones that draw are watched while the figures are up (`countDraws`).

import * as THREE from '../../../vendor/three.module.js';

const ARRAY = 0x8892, ELEMENTS = 0x8893, FLOAT = 0x1406, PACKED = 0x8D9F;   // INT_2_10_10_10_REV

/** The arrays that hold normals, and nothing else. */
const normals = new WeakSet();
const setAttribute = THREE.BufferGeometry.prototype.setAttribute;
THREE.BufferGeometry.prototype.setAttribute = function (name, a) {
  const arr = a && a.isBufferAttribute && !a.isInterleavedBufferAttribute ? a.array : null;
  if (arr instanceof Float32Array) {
    if (name === 'normal' && a.itemSize === 3) normals.add(arr);
    else if (normals.has(arr)) normals.delete(arr);   // read as something else as well: left whole
  }
  return setAttribute.call(this, name, a);
};

let scratch = new Int32Array(0);
/**
 * `n` normals of `src` from the `from`th, packed into the scratch array. False
 * if any is longer than one (so not a normal, whatever it is called), unless
 * `hold`, when it is held to one.
 */
function pack(src, from, n, hold) {
  if (scratch.length < n) scratch = new Int32Array(Math.max(n, Math.min(65536, scratch.length * 2)));
  for (let i = 0, o = from * 3; i < n; i++, o += 3) {
    let x = src[o], y = src[o + 1], z = src[o + 2];
    if (!(x <= 1.002 && x >= -1.002 && y <= 1.002 && y >= -1.002 && z <= 1.002 && z >= -1.002)) {
      if (!hold) return false;
      x = x > 1 ? 1 : x < -1 ? -1 : x || 0; y = y > 1 ? 1 : y < -1 ? -1 : y || 0; z = z > 1 ? 1 : z < -1 ? -1 : z || 0;
    }
    x = Math.round(x * 511); y = Math.round(y * 511); z = Math.round(z * 511);
    if (x > 511) x = 511; else if (x < -511) x = -511;
    if (y > 511) y = 511; else if (y < -511) y = -511;
    if (z > 511) z = 511; else if (z < -511) z = -511;
    scratch[i] = (x & 1023) | ((y & 1023) << 10) | ((z & 1023) << 20);
  }
  return true;
}
/** For the tests: one normal there and back, as the card reads it. */
export function roundTrip(x, y, z) {
  if (!pack([x, y, z], 0, 1, true)) return null;
  const v = scratch[0], s = (k) => Math.max(-1, ((v >> k) << 22 >> 22) / 511);
  return [s(0), s(10), s(20)];
}

// Bytes a texel, by the card's own name for each kind.
const BYTES = {
  0x8229: 1, 0x8231: 1, 0x8232: 1, 0x8D48: 1, 0x1909: 1, 0x1906: 1, 0x81A5: 2, 0x822B: 2, 0x822D: 2, 0x8D62: 2,
  0x81A6: 4, 0x88F0: 4, 0x8CAC: 4, 0x822E: 4, 0x822F: 4, 0x8058: 4, 0x8C43: 4, 0x8C3A: 4, 0x8059: 4, 0x1908: 4, 0x1907: 4,
  0x8051: 4, 0x8C41: 4, 0x8236: 4, 0x8235: 4, 0x8CAD: 8, 0x8230: 8, 0x881A: 8, 0x8D7C: 4, 0x8D76: 8, 0x8D70: 16, 0x8814: 16,
};
const per = (f) => BYTES[f] || 4;
// ASTC goes by the block, sixteen bytes each, of so many texels.
const BLOCKS = [[4, 4], [5, 4], [5, 5], [6, 5], [6, 6], [8, 5], [8, 6], [8, 8], [10, 5], [10, 6], [10, 8], [10, 10], [12, 10], [12, 12]];
const area = (f, w, h) => {
  const b = f >= 0x93B0 && f <= 0x93BD ? BLOCKS[f - 0x93B0] : null;
  return b ? Math.ceil(w / b[0]) * Math.ceil(h / b[1]) * 16 : w * h * per(f);
};
const side = (t) => (t >= 0x8515 && t <= 0x851A ? 0x8513 : t);   // a cube's six faces are the cube

const watched = new WeakMap();

/** Watch a context from here on. Once each; a new one after a loss is watched afresh. */
export function watchCard(gl) {
  if (!gl || !gl.bufferData || watched.has(gl)) return watched.get(gl) || null;
  const s = {
    gl, tex: 0, buf: 0, rb: 0, nTex: 0, nBuf: 0, calls: 0, tris: 0,
    texOf: new Map(), bufOf: new Map(), rbOf: new Map(),
  };
  watched.set(gl, s);
  const after = (name, fn) => {
    const was = gl[name];
    if (!was) return;
    gl[name] = function (...a) { const r = was.apply(gl, a); fn(a, r); return r; };
  };

  // -- buffers --
  let vertex = null, other = {};
  let vao = null;
  const indexOf = new WeakMap(), noVao = {};
  after('bindVertexArray', (a) => { vao = a[0]; });
  const bindBuffer = gl.bindBuffer;
  gl.bindBuffer = function (t, b) {
    if (t === ARRAY) vertex = b; else if (t === ELEMENTS) indexOf.set(vao || noVao, b); else other[t] = b;
    bindBuffer.call(gl, t, b);
  };
  const bound = (t) => (t === ARRAY ? vertex : t === ELEMENTS ? indexOf.get(vao || noVao) : other[t]);
  const holds = (b, n) => {
    if (!b) return;
    const was = s.bufOf.get(b);
    if (was === undefined) s.nBuf++;
    s.buf += n - (was || 0);
    s.bufOf.set(b, n);
  };
  const packed = new WeakSet();
  const bufferData = gl.bufferData, bufferSubData = gl.bufferSubData, pointer = gl.vertexAttribPointer;
  gl.bufferData = function (t, d, usage, ...rest) {
    const b = bound(t);
    if (t === ARRAY && b && !rest.length && normals.has(d) && d.length && d.length % 3 === 0 && pack(d, 0, d.length / 3, false)) {
      const n = d.length / 3;
      packed.add(b);
      bufferData.call(gl, t, scratch, usage, 0, n);
      holds(b, n * 4);
      if (scratch.length > 65536) scratch = new Int32Array(0);
      return;
    }
    if (b) packed.delete(b);
    bufferData.call(gl, t, d, usage, ...rest);
    holds(b, typeof d === 'number' ? d : rest[1] ? rest[1] * d.BYTES_PER_ELEMENT : d ? d.byteLength : 0);
  };
  gl.bufferSubData = function (t, off, d, from = 0, count = 0) {
    if (t === ARRAY && vertex && packed.has(vertex)) {
      // Whole corners, whatever stretch of numbers was named.
      const a = Math.floor(from / 3), z = Math.ceil((from + (count || d.length - from)) / 3);
      const at = (off / 4 - from) / 3 + a;
      if (z > a) { pack(d, a, z - a, true); bufferSubData.call(gl, t, at * 4, scratch, 0, z - a); }
      return;
    }
    if (count) bufferSubData.call(gl, t, off, d, from, count);
    else bufferSubData.call(gl, t, off, d, from);
  };
  gl.vertexAttribPointer = function (i, size, type, norm, stride, off) {
    if (type === FLOAT && vertex && packed.has(vertex)) pointer.call(gl, i, 4, PACKED, true, 0, off / 3);
    else pointer.call(gl, i, size, type, norm, stride, off);
  };
  after('deleteBuffer', ([b]) => { const n = s.bufOf.get(b); if (n !== undefined) { s.buf -= n; s.nBuf--; s.bufOf.delete(b); } });

  // -- textures --
  let unit = 0;
  const units = [];
  after('activeTexture', ([u]) => { unit = u; });
  after('bindTexture', ([t, x]) => { (units[unit] ||= {})[t] = x; });
  const texture = (t) => units[unit] && units[unit][side(t)];
  const level = (t, key, bytes) => {
    const x = texture(t);
    if (!x) return;
    let e = s.texOf.get(x);
    if (!e) { s.texOf.set(x, e = { all: 0, at: new Map() }); s.nTex++; }
    const was = e.at.get(key) || 0;
    e.at.set(key, bytes);
    e.all += bytes - was;
    s.tex += bytes - was;
  };
  const chain = (t, n, w, h, d, deep, f, faces) => {
    let sum = 0;
    for (let i = 0; i < n; i++) sum += area(f, Math.max(1, w >> i), Math.max(1, h >> i)) * (deep ? Math.max(1, d >> i) : d);
    level(t, 'store', sum * faces);
  };
  after('texStorage2D', ([t, n, f, w, h]) => chain(t, n, w, h, 1, false, f, t === 0x8513 ? 6 : 1));
  after('texStorage3D', ([t, n, f, w, h, d]) => chain(t, n, w, h, d, t === 0x806F, f, 1));
  after('texImage2D', (a) => {
    const src = a[5], w = a.length > 6 ? a[3] : src?.videoWidth || src?.width || 0, h = a.length > 6 ? a[4] : src?.videoHeight || src?.height || 0;
    level(a[0], `${a[0]}:${a[1]}`, w * h * per(a[2]));
  });
  after('texImage3D', (a) => level(a[0], `${a[1]}`, a[3] * a[4] * a[5] * per(a[2])));
  after('compressedTexImage2D', (a) => level(a[0], `${a[0]}:${a[1]}`, a[6]?.byteLength || 0));
  after('generateMipmap', ([t]) => {
    const e = s.texOf.get(texture(t));
    if (!e || e.at.has('store')) return;
    level(t, 'mips', (e.all - (e.at.get('mips') || 0)) / 3);
  });
  after('deleteTexture', ([x]) => { const e = s.texOf.get(x); if (e) { s.tex -= e.all; s.nTex--; s.texOf.delete(x); } });

  // -- what is drawn into and never read --
  let rbo = null;
  after('bindRenderbuffer', (a) => { rbo = a[1]; });
  const rb = (n) => { if (rbo) { s.rb += n - (s.rbOf.get(rbo) || 0); s.rbOf.set(rbo, n); } };
  after('renderbufferStorage', ([, f, w, h]) => rb(w * h * per(f)));
  after('renderbufferStorageMultisample', ([, n, f, w, h]) => rb(Math.max(1, n) * w * h * per(f)));
  after('deleteRenderbuffer', ([x]) => { s.rb -= s.rbOf.get(x) || 0; s.rbOf.delete(x); });

  return s;
}

/** The card has lost all it held: nothing is on it, whatever was asked of it. */
export function cardLost(gl) {
  const s = watched.get(gl);
  if (!s) return;
  s.tex = s.buf = s.rb = s.nTex = s.nBuf = 0;
  s.texOf.clear(); s.bufOf.clear(); s.rbOf.clear();
}

/** The bytes a context holds now, the picture's own buffers with them. */
export function cardHolds(gl) {
  const s = watched.get(gl);
  if (!s) return null;
  const c = gl.canvas, at = gl.getContextAttributes?.() || {};
  // Front and back, and what is drawn into: colour and depth, four times over if smoothed.
  const px = gl.drawingBufferWidth * gl.drawingBufferHeight, screen = px * 8 + px * 8 * (at.antialias ? 4 : 1);
  return {
    textures: s.tex, buffers: s.buf, targets: s.rb, screen, total: s.tex + s.buf + s.rb + screen,
    nTextures: s.nTex, nBuffers: s.nBuf, width: c.width, height: c.height,
  };
}

/** Count what is drawn, or stop. Nothing is in the way of a draw while it is off. */
export function countDraws(gl, on) {
  const s = watched.get(gl);
  if (!s) return null;
  const names = ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced', 'drawRangeElements'];
  if (!on) { if (s.counting) { for (const n of names) delete gl[n]; s.counting = false; } return s; }
  if (s.counting) return s;
  s.counting = true;
  const tris = (mode, n) => (mode === 4 ? n / 3 : mode === 5 || mode === 6 ? Math.max(0, n - 2) : 0);
  const count = { drawArrays: (a) => tris(a[0], a[2]), drawElements: (a) => tris(a[0], a[1]), drawArraysInstanced: (a) => tris(a[0], a[2]) * a[3], drawElementsInstanced: (a) => tris(a[0], a[1]) * a[4], drawRangeElements: (a) => tris(a[0], a[3]) };
  for (const n of names) {
    const was = gl[n];
    gl[n] = function (...a) { s.calls++; s.tris += count[n](a); return was.apply(gl, a); };
  }
  return s;
}
