// The films' pictures (blasts, fires, splashes, a bow's spray), opened, handed
// to the graphics card and let go of.
//
// Opened, one is sixteen megabytes or so of plain pixels, and three.js holds
// on to what a texture was made from for as long as the texture lives: a
// hundred megabytes and more kept twice over. So the picture goes the moment
// the card has it. What it was opened from (a few hundred kilobytes of JPEG)
// is kept, and should the card lose everything they are all opened again.

import * as THREE from '../../../vendor/three.module.js';

const opened = [];

/** Whether this card keeps pictures in ASTC, which most phones and tablets do and few desktops. */
let astc = false;
export function sheetsFor(gl) {
  try { astc = !!gl.getExtension('WEBGL_compressed_texture_astc'); } catch { astc = false; }
}
/**
 * A film's sheets as such a card keeps them (build/prepare-film-astc.py): a
 * sixth of the bytes on it, at the film's full size. `ask` fetches the module;
 * null where the card has no use for it, or the build has not got it.
 */
export async function packedSheets(ask) {
  if (!astc) return null;
  try { return (await ask()).ASTC; } catch { return null; }
}

/**
 * One sheet, `scale` of its size, for `uniform`; put on the end of `queue`
 * once it is open. `rest` is the shade that stands for nothing on it.
 */
export async function openSheet(uniform, uri, { scale = 1, mips = true, rest = 0, queue, packed = null, name = '' }) {
  const it = { uniform, uri, scale, mips, rest, queue, t: null };
  const p = packed && packed[name];
  if (p) {
    packed[name] = null;     // (nobody else's, and tens of megabytes of text between them)
    it.t = fromPacked(p, scale);
    queue.push([uniform, it.t]);
  } else await open(it);
  opened.push(it);
}

function bytesOf(b64) {
  if (typeof Uint8Array.fromBase64 === 'function') return Uint8Array.fromBase64(b64);
  const s = atob(b64), out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
  return out;
}

/** A sheet and its smaller copies, already in the card's own form. The light presets have it from the half size down. */
function fromPacked({ w, h, data }, scale) {
  const all = bytesOf(data), levels = [];
  for (let from = 0, skip = scale <= 0.5 ? 1 : 0; ; skip--) {
    const n = Math.ceil(w / 5) * Math.ceil(h / 5) * 16;
    if (skip <= 0) levels.push({ data: all.subarray(from, from + n), width: w, height: h });
    from += n;
    if (w === 1 && h === 1) break;
    w = Math.max(1, w >> 1); h = Math.max(1, h >> 1);
  }
  const t = new THREE.CompressedTexture(levels, levels[0].width, levels[0].height, THREE.RGBA_ASTC_5x5_Format);
  t.colorSpace = THREE.NoColorSpace;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  t.magFilter = THREE.LinearFilter;
  t.onUpdate = () => { t.onUpdate = null; t.mipmaps.length = 0; };
  t.userData.shared = true;
  t.needsUpdate = true;
  return t;
}

async function open(it) {
  const { uri, scale, mips } = it;
  const img = new Image();
  img.src = uri;
  await img.decode();
  let src = img;
  if (scale < 1 && mips) {
    src = document.createElement('canvas');
    src.width = Math.round(img.width * scale);
    src.height = Math.round(img.height * scale);
    src.getContext('2d').drawImage(img, 0, 0, src.width, src.height);
  }
  const t = new THREE.Texture(src);
  t.colorSpace = THREE.NoColorSpace;
  t.minFilter = mips ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter;
  t.magFilter = THREE.LinearFilter;
  t.generateMipmaps = mips;
  t.onUpdate = () => {
    t.onUpdate = null;
    // A canvas keeps its pixels till it is collected, whoever has let go of it.
    if (src !== img) src.width = src.height = 0;
    t.source.data = { width: 0, height: 0 };
  };
  // Every scene shares it: none may take it off the card when it is done.
  t.userData.shared = true;
  t.needsUpdate = true;
  it.t = t;
  it.queue.push([it.uniform, t]);
}

const blanks = new Map();
/** The card has lost what it held: plain stand-ins now, and each sheet opened again. */
export async function reopenSheets() {
  // Every one of them at once, before a frame is drawn: what it was made from
  // is gone, and there is nothing to send up again.
  const again = opened.filter((it) => it.t && it.uniform.value === it.t);   // (one still waiting its turn has its picture yet)
  for (const it of again) {
    const v = it.rest;
    if (!blanks.has(v)) { const b = new THREE.DataTexture(new Uint8Array([v, v, v, 255]), 1, 1); b.needsUpdate = true; blanks.set(v, b); }
    it.uniform.value = blanks.get(v);
    it.scale = Math.min(it.scale, 0.5);   // (it was too much for the card once)
    it.t.dispose();
    it.t = null;
  }
  for (const it of again) {
    try { await open(it); } catch (e) { console.warn('Steel Currents: a film would not open again', e); }
  }
}
