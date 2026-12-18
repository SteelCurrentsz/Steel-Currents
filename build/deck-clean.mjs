// A flight deck's picture made clean: the model's texture under it is grime
// over paint, flaked stripes, smudges a ship's length across and speckle, and
// from any height it read as a dark deck with no lines on it (the Ford's,
// 18 Dec 2026). Here every marking is found by its paint (white, yellow or
// orange, red), its flakes and pinholes closed and its specks dropped, and laid
// again in flat paint with a soft edge a pixel wide, on a deck of one paint
// that keeps only its middling detail (blast deflectors, patches, the
// catapult tracks' edges) and loses the grime.
//
//   cleanDeck(rgb, W, H, opts) -> Buffer   rgb: W x H x 3 sRGB bytes
//
// Catapult tracks (steel strips, lighter than the deck and warm, never as
// bright as paint) are found too and laid in `track`, keeping a fifth of
// their own light and shade (the slot down the middle).
//
// opts: deck [r, g, b] the deck's paint; white, yellow, red the markings';
// detail (0.5) how much of the deck's middling detail is kept; outside (14)
// the brightness under which a pixel lies off the deck (left as it was).

/** A box blur of `a` (W x H) by radius r, weighted by `w` where given. */
function blur(a, W, H, r, w = null) {
  const S = new Float64Array((W + 1) * (H + 1)), N = w ? new Float64Array((W + 1) * (H + 1)) : null;
  for (let j = 0; j < H; j++) {
    let row = 0, rowN = 0;
    for (let i = 0; i < W; i++) {
      const o = j * W + i, k = w ? w[o] : 1;
      row += a[o] * k; if (N) rowN += k;
      S[(j + 1) * (W + 1) + i + 1] = S[j * (W + 1) + i + 1] + row;
      if (N) N[(j + 1) * (W + 1) + i + 1] = N[j * (W + 1) + i + 1] + rowN;
    }
  }
  const out = new Float32Array(W * H);
  for (let j = 0; j < H; j++) {
    const j0 = Math.max(0, j - r), j1 = Math.min(H, j + r + 1);
    for (let i = 0; i < W; i++) {
      const i0 = Math.max(0, i - r), i1 = Math.min(W, i + r + 1);
      const at = (T) => T[j1 * (W + 1) + i1] - T[j0 * (W + 1) + i1] - T[j1 * (W + 1) + i0] + T[j0 * (W + 1) + i0];
      const s = at(S);
      out[j * W + i] = N ? (at(N) > 1e-6 ? s / at(N) : 0) : s / ((j1 - j0) * (i1 - i0));
    }
  }
  return out;
}

/** A mask grown (`grow` > 0) or shrunk by r pixels, square. */
function morph(m, W, H, r, grow) {
  const b = blur(m, W, H, r);
  const out = new Uint8Array(W * H);
  for (let o = 0; o < W * H; o++) out[o] = grow ? (b[o] > 1e-4 ? 1 : 0) : (b[o] > 1 - 1e-4 ? 1 : 0);
  return out;
}

/** Drop the pieces of a mask smaller than `min` pixels. */
function despeck(m, W, H, min) {
  const seen = new Uint8Array(W * H), stack = [];
  for (let s = 0; s < W * H; s++) {
    if (!m[s] || seen[s]) continue;
    const comp = [];
    stack.push(s); seen[s] = 1;
    while (stack.length) {
      const o = stack.pop(); comp.push(o);
      const i = o % W, j = (o - i) / W;
      if (i > 0 && m[o - 1] && !seen[o - 1]) { seen[o - 1] = 1; stack.push(o - 1); }
      if (i < W - 1 && m[o + 1] && !seen[o + 1]) { seen[o + 1] = 1; stack.push(o + 1); }
      if (j > 0 && m[o - W] && !seen[o - W]) { seen[o - W] = 1; stack.push(o - W); }
      if (j < H - 1 && m[o + W] && !seen[o + W]) { seen[o + W] = 1; stack.push(o + W); }
    }
    if (comp.length < min) for (const o of comp) m[o] = 0;
  }
  return m;
}

/** Fill the holes in a mask (pieces of what is not in it) that are small and
 *  round: a flake out of a stripe, not the long gap between a double line. */
function fillHoles(m, W, H, maxArea, maxSpan) {
  const seen = new Uint8Array(W * H), stack = [];
  for (let s = 0; s < W * H; s++) {
    if (m[s] || seen[s]) continue;
    const comp = [];
    let i0 = W, i1 = 0, j0 = H, j1 = 0, big = false;
    stack.push(s); seen[s] = 1;
    while (stack.length) {
      const o = stack.pop();
      if (!big) comp.push(o);
      if (comp.length > maxArea) big = true;
      const i = o % W, j = (o - i) / W;
      i0 = Math.min(i0, i); i1 = Math.max(i1, i); j0 = Math.min(j0, j); j1 = Math.max(j1, j);
      if (i > 0 && !m[o - 1] && !seen[o - 1]) { seen[o - 1] = 1; stack.push(o - 1); }
      if (i < W - 1 && !m[o + 1] && !seen[o + 1]) { seen[o + 1] = 1; stack.push(o + 1); }
      if (j > 0 && !m[o - W] && !seen[o - W]) { seen[o - W] = 1; stack.push(o - W); }
      if (j < H - 1 && !m[o + W] && !seen[o + W]) { seen[o + W] = 1; stack.push(o + W); }
    }
    if (!big && Math.max(i1 - i0, j1 - j0) < maxSpan) for (const o of comp) m[o] = 1;
  }
  return m;
}

export function cleanDeck(rgb, W, H, opts = {}) {
  const deck = (opts.deck || [66, 70, 77]).map((v) => v / 255);
  const paints = [
    (opts.white || [214, 214, 208]).map((v) => v / 255),
    (opts.yellow || [206, 162, 38]).map((v) => v / 255),
    (opts.red || [156, 42, 34]).map((v) => v / 255),
  ];
  const detail = opts.detail ?? 0.45, outside = (opts.outside ?? 14) / 255;
  const n = W * H;
  const L = new Float32Array(n), sat = new Float32Array(n), on = new Uint8Array(n);
  const cls = [new Uint8Array(n), new Uint8Array(n), new Uint8Array(n)];
  for (let o = 0; o < n; o++) {
    const r = rgb[o * 3] / 255, g = rgb[o * 3 + 1] / 255, b = rgb[o * 3 + 2] / 255;
    L[o] = 0.2126 * r + 0.7152 * g + 0.0722 * b;
    sat[o] = Math.max(r, g, b) - Math.min(r, g, b);
    on[o] = (r + g + b) / 3 > outside ? 1 : 0;
  }
  // The deck round each pixel, its markings left out of the reckoning.
  const dark = new Float32Array(n);
  for (let o = 0; o < n; o++) dark[o] = on[o] && L[o] < 0.5 ? 1 : 0;
  const bg = blur(L, W, H, 15, dark);
  // Catapult tracks: steel strips, lighter than the deck and a little warm,
  // not as bright as paint (warmth and brightness read over a few pixels, as
  // the picture's colour is coarse).
  const warmRaw = new Float32Array(n);
  for (let o = 0; o < n; o++) warmRaw[o] = (rgb[o * 3] + rgb[o * 3 + 1]) / 510 - rgb[o * 3 + 2] / 255;
  const warm = blur(warmRaw, W, H, 2), Lb = blur(L, W, H, 2);
  let track = new Uint8Array(n);
  for (let o = 0; o < n; o++) {
    track[o] = on[o] && sat[o] < 0.16 && Lb[o] > 0.55 && Lb[o] < 0.84 && warm[o] > (opts.trackWarm ?? 0.012) && L[o] > bg[o] + 0.15 ? 1 : 0;
  }
  // A track is wide and long: what is left after opening it by two pixels,
  // and of some length; then closed by fourteen, over the stretches of it bright
  // enough to have been taken for paint.
  track = despeck(morph(morph(morph(morph(track, W, H, 2, true), W, H, 2, false), W, H, 2, false), W, H, 2, true), W, H, opts.trackMin ?? 300);
  track = morph(morph(track, W, H, 14, true), W, H, 14, false);
  const colour = new Uint8Array(n), hue = new Float32Array(n);
  for (let o = 0; o < n; o++) {
    if (!on[o]) continue;
    const r = rgb[o * 3] / 255, g = rgb[o * 3 + 1] / 255, b = rgb[o * 3 + 2] / 255;
    if (sat[o] > 0.13 && r > b + 0.1 && r > 0.25) { colour[o] = 1; hue[o] = (g - b) / Math.max(1e-6, r - b); }
    else if (sat[o] < 0.16 && L[o] > Math.max(0.5, bg[o] + 0.2) && !(track[o] && Lb[o] < 0.84)) cls[0][o] = 1;
  }
  // Flakes and pinholes filled and specks dropped; closed by a pixel only and
  // nothing opened, so a line a pixel or two wide (a lift's edge) stays whole
  // and a double line stays two.
  cls[0] = morph(morph(cls[0], W, H, 1, true), W, H, 1, false);
  cls[0] = despeck(fillHoles(cls[0], W, H, opts.holeArea ?? 90, opts.holeSpan ?? 14), W, H, 12);
  // No paint on a track: its bright stipple is steel, and a line across the
  // deck stops at the track's edges, as on the ship. A pixel round the track
  // goes with it, so no sliver of white is left along its sides.
  {
    const near = morph(track, W, H, 1, true);
    for (let o = 0; o < n; o++) if (cls[0][o] && near[o]) { cls[0][o] = 0; track[o] = 1; }
    cls[0] = despeck(cls[0], W, H, 12);
  }
  // Ragged edges smoothed: each pixel takes what most of the nine round it are.
  for (let pass = 0; pass < 2; pass++) {
    const b = blur(Float32Array.from(cls[0]), W, H, 1);
    for (let o = 0; o < n; o++) cls[0][o] = b[o] > 0.5 ? 1 : 0;
  }
  const col = despeck(morph(morph(colour, W, H, 1, true), W, H, 1, false), W, H, 6);
  // Each coloured piece one paint, by its hue as a whole: a lift's red edge is
  // flecked with orange and the deck's yellow stripes with red.
  {
    const seen = new Uint8Array(n), stack = [];
    for (let s0 = 0; s0 < n; s0++) {
      if (!col[s0] || seen[s0]) continue;
      const comp = []; let hs = 0, hn = 0;
      stack.push(s0); seen[s0] = 1;
      while (stack.length) {
        const o = stack.pop(); comp.push(o);
        if (colour[o]) { hs += hue[o]; hn++; }
        const i = o % W, j = (o - i) / W;
        for (const q of [i > 0 ? o - 1 : -1, i < W - 1 ? o + 1 : -1, j > 0 ? o - W : -1, j < H - 1 ? o + W : -1]) {
          if (q >= 0 && col[q] && !seen[q]) { seen[q] = 1; stack.push(q); }
        }
      }
      const c = hn && hs / hn > (opts.redBelow ?? 0.32) ? 1 : 2;
      for (const o of comp) cls[c][o] = 1;
    }
  }
  // A painted pixel is taken by one paint only: colour over white.
  for (let o = 0; o < n; o++) if (cls[1][o] || cls[2][o]) cls[0][o] = 0;
  // Her deck edge (catwalk gratings, rails seen from overhead, a band of
  // `edge` pixels in from where the picture ends) is left as it was.
  const offDeck = new Uint8Array(n);
  for (let o = 0; o < n; o++) {
    const i = o % W, j = (o - i) / W;
    offDeck[o] = !on[o] || i === 0 || j === 0 || i === W - 1 || j === H - 1 ? 1 : 0;
  }
  const edgeBand = morph(offDeck, W, H, opts.edge ?? 12, true);
  // The deck's own tone: its markings filled with the deck round them, then
  // only its middling detail kept (under a metre's grain and a ship's-length
  // smudge both go).
  const Lm = new Float32Array(n), w = new Float32Array(n);
  for (let o = 0; o < n; o++) {
    const painted = cls[0][o] || cls[1][o] || cls[2][o];
    Lm[o] = painted ? bg[o] : L[o];
    w[o] = on[o] ? 1 : 0;
  }
  const fine = blur(Lm, W, H, 3, w), wide = blur(Lm, W, H, 22, w);
  const soft = cls.map((m) => blur(Float32Array.from(m), W, H, 1));
  const softTrack = blur(Float32Array.from(track), W, H, 1);
  const trackPaint = (opts.track || [132, 134, 136]).map((v) => v / 255);
  const out = Buffer.from(rgb);
  for (let o = 0; o < n; o++) {
    if (!on[o] || edgeBand[o]) continue;
    const d = Math.max(-0.06, Math.min(0.06, fine[o] - wide[o])) * detail;
    let px = deck.map((v) => v * (1 + d / 0.3));
    const ta = softTrack[o];
    if (ta > 0) {
      const k = 0.8 + 0.2 * Math.min(1.4, Lb[o] / 0.7);
      px = px.map((v, c) => v * (1 - ta) + trackPaint[c] * k * ta);
    }
    for (let c = 0; c < 3; c++) {
      const a = soft[c][o];
      if (a <= 0) continue;
      px = px.map((v, k) => v * (1 - a) + paints[c][k] * a);
    }
    for (let k = 0; k < 3; k++) out[o * 3 + k] = Math.round(Math.max(0, Math.min(1, px[k])) * 255);
  }
  return out;
}
