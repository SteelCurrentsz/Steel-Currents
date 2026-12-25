// The deployment chart: pick where the battle is fought.
//
// A full-screen chart of the world with four pins on it. They are the corners
// of the battlefield: drag any one and the box changes shape, and the water
// inside the four of them is what the fleets will fight over. Any corner may
// stand on land, or all four: what is asked is that somewhere inside the
// battlefield there is a body of water any ship in the game could lie in. The
// question is put to the battlefield itself, raised as the server raises it,
// so the chart can never pass a place the fleets could not form up in.

import { drawWorld, waterSquareKm } from './worldmap.js';
import { waterName } from './waters.js';
import { EAST_X } from '../../shared/coast.js';
import {
  generateWorld, islandRing, theatreFor, battlefieldSeed, battlefieldHalf,
  hasSeaRoom, nearestSea,
} from '../../shared/world.js';

// The battlefield is at most seventy thousand yards on a side, which is a
// shade under sixty-four kilometres. It cannot be made smaller than a gunnery
// range across, or there would be nothing to manoeuvre in.
export const BATTLE_YARDS = 70000;
export const BATTLE_KM = (BATTLE_YARDS * 0.9144) / 1000;
const MIN_YARDS = 8000;
const MIN_KM = (MIN_YARDS * 0.9144) / 1000;

const MIN_ZOOM = 1;
const MAX_ZOOM = 220;

const KM_PER_DEG = 111.32;
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
/** Degrees of longitude per kilometre at a latitude. */
const lonKm = (lat) => 1 / (KM_PER_DEG * Math.max(0.08, Math.cos((lat * Math.PI) / 180)));

export class DeployMap {
  /**
   * @param onPick called with {lon, lat, name, km, room, pins} whenever a
   *        corner settles.
   */
  constructor({ onPick, onClose } = {}) {
    this.onPick = onPick;
    this.onClose = onClose;
    this.canvas = document.getElementById('deploy-canvas');
    this.readout = document.getElementById('deploy-readout');
    this.hint = document.getElementById('deploy-hint');
    if (!this.canvas) return;

    // Somewhere with sea room to start. The four corners come up as a square
    // of half the largest field, which leaves room to drag them out.
    this.view = { lon: 0, lat: 10, zoom: 1 };
    this.setBox(-30, 45, BATTLE_KM * 0.5);
    this.held = -1;               // which corner is under the finger
    this.badTap = false;          // the last tap was somewhere with no water near it
    this.valid = true;            // is there water in the box for ships to fight on
    this.dragging = null;         // 'pin' | 'pan' | null
    this.pointers = new Map();
    this.pinch = 0;
    // Nothing to paint until show() has been given a battlefield and a scale.
    // Left dirty, the render loop paints the chart once at whatever the view
    // happens to be before show() sets it, and that first paint is a whole
    // world of coastline thrown away a frame later.
    this.dirty = false;

    this.bind();
  }

  // ------------------------------------------------------------------ box --

  /** Lay the four corners out as a square of `km` a side, centred on a point. */
  setBox(lon, lat, km) {
    const dLat = km / 2 / KM_PER_DEG;
    const dLon = (km / 2) * lonKm(lat);
    // Clockwise from the north-west, so the outline draws without crossing.
    this.pins = [
      { lon: lon - dLon, lat: lat + dLat },
      { lon: lon + dLon, lat: lat + dLat },
      { lon: lon + dLon, lat: lat - dLat },
      { lon: lon - dLon, lat: lat - dLat },
    ];
  }

  /** The centre of the four corners. */
  get centre() {
    const n = this.pins.length;
    let lon = 0;
    let lat = 0;
    for (const p of this.pins) { lon += p.lon; lat += p.lat; }
    return { lon: lon / n, lat: lat / n };
  }

  /**
   * How far the box reaches, in kilometres east-west and north-south. The
   * battlefield the game lays out is square, so the longer of the two is what
   * it has to cover.
   */
  extent() {
    const lats = this.pins.map((p) => p.lat);
    const lons = this.pins.map((p) => p.lon);
    const c = this.centre;
    const dLat = Math.max(...lats) - Math.min(...lats);
    const dLon = Math.max(...lons) - Math.min(...lons);
    return {
      w: dLon / lonKm(c.lat),
      h: dLat * KM_PER_DEG,
    };
  }

  /**
   * Whether there is water inside the battlefield any ship could lie in.
   *
   * Raising a battlefield is a few milliseconds, more on a phone, so while a
   * corner is under the finger (`live`) it is only looked at as often as leaves
   * the drag smooth; what the box settles on is always looked at.
   */
  checkPins(live = false) {
    const t0 = performance.now();
    if (live && t0 < (this.checkAt || 0)) return this.valid;
    this.valid = hasSeaRoom(live ? this.raise('solomon_narrows').world : this.preview(true).world);
    const t1 = performance.now();
    this.checkAt = t1 + Math.max(60, (t1 - t0) * 8);
    return this.valid;
  }

  // --------------------------------------------------------------- geometry --

  /**
   * How big the canvas is on the page.
   *
   * Cached, because reading clientWidth forces the browser to settle the
   * layout before it can answer, and this is read from the projection — which
   * means once per pin, once per corner, once per hit test, dozens of times in
   * the course of drawing one chart. It is thrown away whenever the canvas
   * could have changed size: on a resize, and at the top of every repaint.
   */
  get size() {
    if (!this._size) {
      this._size = {
        w: this.canvas.clientWidth || 1200,
        h: this.canvas.clientHeight || 800,
      };
    }
    return this._size;
  }

  scale() { return (this.size.w / 360) * this.view.zoom; }

  toScreen(lon, lat) {
    const { w, h } = this.size;
    const s = this.scale();
    // Longitude wraps: draw the pin on whichever copy of the world is in view.
    let dl = lon - this.view.lon;
    while (dl > 180) dl -= 360;
    while (dl < -180) dl += 360;
    return { x: w / 2 + dl * s, y: h / 2 - (lat - this.view.lat) * s };
  }

  toWorld(x, y) {
    const { w, h } = this.size;
    const s = this.scale();
    let lon = this.view.lon + (x - w / 2) / s;
    while (lon > 180) lon -= 360;
    while (lon < -180) lon += 360;
    return { lon, lat: clamp(this.view.lat - (y - h / 2) / s, -89.5, 89.5) };
  }

  // ---------------------------------------------------------------- controls --

  bind() {
    const el = this.canvas;

    const local = (e) => {
      const r = el.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    };

    this.onDown = (e) => {
      const p = local(e);
      this.pointers.set(e.pointerId, p);
      if (this.pointers.size === 2) {
        this.pinch = this.spread();
        // A corner let go of by a second finger has settled where it is.
        if (this.dragging === 'pin') this.settle();
        this.dragging = null;
        return;
      }
      // The nearest corner, if the finger is anywhere near one. A generous
      // grab radius: the pins are the point of this screen, and on a phone a
      // twelve-pixel target is not one.
      this.held = this.nearestPin(p, 40);
      this.dragging = this.held >= 0 ? 'pin' : 'pan';
      this.downAt = p;
      try { el.setPointerCapture(e.pointerId); } catch { /* not capturable */ }
    };

    this.onMove = (e) => {
      const prev = this.pointers.get(e.pointerId);
      if (!prev) return;
      const p = local(e);
      this.pointers.set(e.pointerId, p);

      if (this.pointers.size === 2 && this.pinch > 0) {
        const now = this.spread();
        this.zoomAt(this.midpoint(), now / Math.max(1, this.pinch));
        this.pinch = now;
        return;
      }
      const s = this.scale();
      if (this.dragging === 'pan') {
        this.view.lon -= (p.x - prev.x) / s;
        this.view.lat += (p.y - prev.y) / s;
        this.normalise();
        this.dirty = true;
      } else if (this.dragging === 'pin') {
        this.movePin(this.held, this.toWorld(p.x, p.y + 14));
      }
    };

    this.onUp = (e) => {
      this.pointers.delete(e.pointerId);
      if (this.pointers.size < 2) this.pinch = 0;
      // A tap on open water carries the whole box there, shape and all.
      // Hunting for a forty-pixel grab circle is no way to work a chart on a
      // phone, and a tap is a pan that went nowhere, so the two never collide.
      if (this.dragging === 'pan' && this.downAt) {
        const p = local(e);
        if (Math.hypot(p.x - this.downAt.x, p.y - this.downAt.y) < 6) {
          const to = this.toWorld(p.x, p.y);
          // A tap into the middle of a continent, with no water in reach of
          // the box, is a slip and not an order: the box stays where it was.
          const was = this.pins;
          this.moveBox(to);
          if (!hasSeaRoom(this.raise('solomon_narrows').world)) {
            this.pins = was;
            this.settle();
            this.badTap = true;
            this.dirty = true;
            this.dragging = null;
            this.held = -1;
            try { el.releasePointerCapture(e.pointerId); } catch { /* gone */ }
            return;
          }
          // Bring the chart with it. The corners are the whole of this screen,
          // and a box carried to a spot off to one side and then zoomed away
          // from is a box the captain has to go hunting for.
          this.view.lon = this.centre.lon;
          this.view.lat = this.centre.lat;
          this.normalise();
          this.settle();
        }
      }
      if (this.dragging === 'pin') this.settle();
      this.dragging = null;
      this.held = -1;
      try { el.releasePointerCapture(e.pointerId); } catch { /* already gone */ }
    };

    this.onWheel = (e) => {
      e.preventDefault();
      const r = el.getBoundingClientRect();
      this.zoomAt({ x: e.clientX - r.left, y: e.clientY - r.top },
        e.deltaY < 0 ? 1.18 : 1 / 1.18);
    };

    el.addEventListener('pointerdown', this.onDown);
    el.addEventListener('pointermove', this.onMove);
    el.addEventListener('pointerup', this.onUp);
    el.addEventListener('pointercancel', this.onUp);
    el.addEventListener('wheel', this.onWheel, { passive: false });

    document.getElementById('deploy-in')?.addEventListener('click', () => this.zoom(1.5));
    document.getElementById('deploy-out')?.addEventListener('click', () => this.zoom(1 / 1.5));

    this.onKey = (e) => {
      if (!document.getElementById('screen-map')?.classList.contains('active')) return;
      if (e.code === 'Equal' || e.code === 'NumpadAdd') this.zoom(1.5);
      else if (e.code === 'Minus' || e.code === 'NumpadSubtract') this.zoom(1 / 1.5);
    };
    window.addEventListener('keydown', this.onKey);

    this.onResize = () => { this._size = null; this.dirty = true; };
    window.addEventListener('resize', this.onResize);
  }

  spread() {
    const [a, b] = [...this.pointers.values()];
    return Math.hypot(a.x - b.x, a.y - b.y);
  }

  midpoint() {
    const [a, b] = [...this.pointers.values()];
    return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
  }

  /** Zoom about a point on the canvas, so what is under the finger stays put. */
  zoomAt(p, factor) {
    const before = this.toWorld(p.x, p.y);
    this.view.zoom = clamp(this.view.zoom * factor, MIN_ZOOM, MAX_ZOOM);
    const after = this.toWorld(p.x, p.y);
    this.view.lon += before.lon - after.lon;
    this.view.lat += before.lat - after.lat;
    this.normalise();
    this.dirty = true;
  }

  /**
   * The zoom buttons work about the battlefield rather than about the middle
   * of the view. Anchoring on the view centre lets the box slide out of frame
   * and then walks away from it, which is no use at all on a screen whose
   * whole purpose is four corners that have to be dragged.
   */
  zoom(factor) {
    this.zoomAt(this.toScreen(this.centre.lon, this.centre.lat), factor);
  }

  normalise() {
    while (this.view.lon > 180) this.view.lon -= 360;
    while (this.view.lon < -180) this.view.lon += 360;
    // Do not let the chart run off the top or bottom of the world.
    const half = (this.size.h / 2) / this.scale();
    this.view.lat = clamp(this.view.lat, Math.min(0, -90 + half), Math.max(0, 90 - half));
  }

  // ------------------------------------------------------------------ pins --

  /** The corner nearest a point on the canvas, or -1 if none is within reach. */
  nearestPin(p, reach) {
    let best = -1;
    let bd = reach;
    this.pins.forEach((pin, i) => {
      const q = this.toScreen(pin.lon, pin.lat);
      const d = Math.hypot(p.x - q.x, p.y - q.y + 14);
      if (d < bd) { bd = d; best = i; }
    });
    return best;
  }

  /**
   * Put one corner somewhere. It goes alone: the other three stay where they
   * were, so the four of them can be worked into any shape a captain wants —
   * a rectangle, a diamond, a wedge running along a coast. Only the corner
   * under the finger moves.
   */
  setCorner(i, lon, lat) {
    this.pins[i] = { lon, lat: clamp(lat, -89, 89) };
  }

  /**
   * Drag one corner, held to the seventy-thousand-yard limit. The limit is on
   * how far the four of them reach between them, so a corner can be taken as
   * far as it likes in any direction until the box is as wide or as deep as
   * the game will lay out, and then no further — and the other three are not
   * dragged along to enforce it.
   */
  movePin(i, at) {
    if (i < 0) return;
    // What the other three already reach, in degrees.
    let lo = { lon: Infinity, lat: Infinity };
    let hi = { lon: -Infinity, lat: -Infinity };
    this.pins.forEach((p, k) => {
      if (k === i) return;
      lo.lon = Math.min(lo.lon, p.lon); hi.lon = Math.max(hi.lon, p.lon);
      lo.lat = Math.min(lo.lat, p.lat); hi.lat = Math.max(hi.lat, p.lat);
    });

    const c = this.centre;
    // lonKm gives degrees of longitude to the kilometre, so a distance in
    // kilometres becomes a span in degrees by multiplying, not dividing.
    const degLon = lonKm(c.lat);
    const degLat = 1 / KM_PER_DEG;
    const maxLon = BATTLE_KM * degLon;
    const maxLat = BATTLE_KM * degLat;

    // Anywhere that keeps the whole box inside the limit.
    let lon = clamp(at.lon, hi.lon - maxLon, lo.lon + maxLon);
    let lat = clamp(at.lat, hi.lat - maxLat, lo.lat + maxLat);
    // And a floor under it, so a corner dropped on top of another one does not
    // leave a battlefield with no sea room in it.
    const minLon = MIN_KM * degLon;
    const minLat = MIN_KM * degLat;
    if (hi.lon - lo.lon < minLon && lon > lo.lon - minLon && lon < hi.lon + minLon) {
      lon = lon < (lo.lon + hi.lon) / 2 ? lo.lon - minLon : hi.lon + minLon;
    }
    if (hi.lat - lo.lat < minLat && lat > lo.lat - minLat && lat < hi.lat + minLat) {
      lat = lat < (lo.lat + hi.lat) / 2 ? lo.lat - minLat : hi.lat + minLat;
    }

    this.setCorner(i, lon, lat);
    this.badTap = false;
    this.checkPins(true);
    this.result = null;
    this.dirty = true;
  }

  /**
   * Hold the box to its limits about its own centre. Needed after it is
   * carried somewhere else as well as after a corner is dragged: a box of
   * fixed degrees covers more ground the nearer the equator it is taken, so a
   * seventy-thousand-yard field moved south would otherwise quietly grow.
   */
  clampBox() {
    // A box with no width to it cannot be scaled back out — nought times
    // anything is nought — so it is laid out afresh instead. It only happens
    // if something has squashed it flat, but a battlefield with no sea room in
    // it is not something to leave lying about.
    const e0 = this.extent();
    if (e0.w < MIN_KM * 0.02 || e0.h < MIN_KM * 0.02) {
      const c0 = this.centre;
      this.setBox(c0.lon, clamp(c0.lat, -80, 80), MIN_KM * 2);
      return;
    }
    for (let pass = 0; pass < 3; pass++) {
      const e = this.extent();
      const c = this.centre;
      const f = (size) => (size > BATTLE_KM ? BATTLE_KM / size
        : (size < MIN_KM ? MIN_KM / Math.max(size, 1e-6) : 1));
      const fw = f(e.w);
      const fh = f(e.h);
      if (fw === 1 && fh === 1) break;
      this.pins = this.pins.map((p) => ({
        lon: c.lon + (p.lon - c.lon) * fw,
        lat: clamp(c.lat + (p.lat - c.lat) * fh, -89, 89),
      }));
    }
  }

  /** Carry the whole box somewhere else, keeping its shape. */
  moveBox(at) {
    const c = this.centre;
    // The whole box has to stay on the chart, so the limit is on where its
    // centre may go rather than on each corner. Clamping the corners flattens
    // the box against the pole instead of stopping it at one.
    const lats = this.pins.map((p) => p.lat);
    const up = Math.max(...lats) - c.lat;
    const down = c.lat - Math.min(...lats);
    const lat = clamp(at.lat, -89 + down, 89 - up);
    // Carried by the ground it covers, not by the degrees it spans. A box of
    // fixed longitude is a different size at every latitude, so translating in
    // degrees would have it swell on the way to the equator and pinch shut on
    // the way to the pole.
    const from = lonKm(c.lat);
    const to = lonKm(lat);
    this.pins = this.pins.map((p) => ({
      lon: at.lon + ((p.lon - c.lon) / from) * to,
      lat: p.lat + (lat - c.lat),
    }));
    this.clampBox();
    this.result = null;
    this.dirty = true;
  }

  /**
   * Work out what the four corners have settled on. Only done on release: the
   * sea-room search runs a few hundred point-in-polygon tests and has no
   * business running on every pointermove.
   */
  settle() {
    this.badTap = false;
    const c = this.centre;
    const e = this.extent();
    // The game lays a square field out, so it has to reach the longer side.
    const km = clamp(Math.max(e.w, e.h), MIN_KM, BATTLE_KM);
    this.result = {
      lon: c.lon,
      lat: c.lat,
      name: waterName(c.lon, c.lat),
      km,
      w: e.w,
      h: e.h,
      // How much clear water there is round the middle, which is what decides
      // whether this is an open-ocean action or a fight through islands. It is
      // not the same question as how big a box the captain has drawn.
      room: waterSquareKm(c.lon, c.lat, BATTLE_KM),
      pins: this.pins.map((p) => ({ lon: p.lon, lat: p.lat })),
    };
    // With no water in it for a ship it is not a battlefield, and is not handed
    // on: the last good one stands until the corners take some in.
    if (this.checkPins()) {
      // Named for the water the battle is on when the middle is ashore.
      if (!(this.result.room > 0)) {
        const p = this.preview();
        const at = nearestSea(p.world, 0, 0);
        const sea = at && this.fieldToLonLat(p, at.x, at.z);
        if (sea) this.result.name = waterName(sea.lon, sea.lat);
      }
      this.onPick?.(this.result);
    } else this.result.name = 'Inland';
    this.dirty = true;
    this.paintReadout();
  }

  /** Open the chart on a battlefield that has already been chosen. It comes up
   *  at world scale with the box in the middle of it, and is zoomed in from
   *  there to place the corners exactly. */
  show(at) {
    if (at?.pins?.length === 4) {
      this.pins = at.pins.map((p) => ({ lon: p.lon, lat: p.lat }));
      this.clampBox();
      this.result = null;
    } else if (at) {
      this.setBox(at.lon, at.lat, clamp(at.km || BATTLE_KM * 0.5, MIN_KM, BATTLE_KM));
      this.result = null;
    }
    const c = this.centre;
    this.view.lon = c.lon;
    this.view.lat = c.lat;
    // Framed on the box rather than on the world. Four corners that have to be
    // dragged are no use at a scale where the whole battlefield is half a
    // pixel across; zooming out to find another sea is one gesture away.
    this._size = null;
    this.view.zoom = this.zoomForBox(0.34);
    this.normalise();
    if (!this.result) this.settle();
    this.dirty = true;
    this.paintReadout();
    this.paint();
  }

  /**
   * The battlefield this box will actually produce.
   *
   * The same seed, the same theatre and the same half-width the briefing sends
   * and the server raises, so what is drawn inside the box here is the land the
   * fleets will be laid out on and the land they will fight over. Built once
   * per box and kept: it is a coastline clip and an island scatter, and the box
   * is dragged at sixty frames a second.
   */
  preview(fresh = false) {
    // Raising it clips a coastline and scatters an island field, which is a few
    // milliseconds -- fine once, ruinous sixty times a second. While a corner is
    // under the finger the last one stands; it is rebuilt when the box settles.
    if (!fresh && this._preview && (this.dragging || this.pointers.size)) return this._preview;
    const c = this.centre;
    const e = this.extent();
    const km = clamp(Math.max(e.w, e.h), MIN_KM, BATTLE_KM);
    this._preview = this.raise(theatreFor({ lat: c.lat, room: this.result?.room, km }), this._preview);
    return this._preview;
  }

  /** The battlefield the box makes in a theatre; `was` handed back if it is that one. */
  raise(mapId, was = null) {
    const c = this.centre;
    const e = this.extent();
    const half = battlefieldHalf(clamp(Math.max(e.w, e.h), MIN_KM, BATTLE_KM));
    const seed = battlefieldSeed(c.lon, c.lat);
    const key = `${seed}|${mapId}|${half}`;
    if (was?.key === key) return was;
    return {
      key,
      half,
      lon: c.lon,
      lat: c.lat,
      world: generateWorld(seed, mapId, null, half, { lon: c.lon, lat: c.lat }, null),
    };
  }

  /** Battlefield metres to degrees, about the middle of the box. */
  fieldToLonLat(p, x, z) {
    const mPerLat = KM_PER_DEG * 1000;
    const mPerLon = mPerLat * Math.max(0.02, Math.cos((p.lat * Math.PI) / 180));
    return { lon: p.lon + (EAST_X * x) / mPerLon, lat: p.lat + z / mPerLat };
  }

  /** The zoom that puts the box across `frac` of the shorter side of the view. */
  zoomForBox(frac) {
    const { w, h } = this.size;
    const e = this.extent();
    const deg = Math.max(
      e.h / KM_PER_DEG,
      e.w * lonKm(this.centre.lat),
      0.02,
    );
    const wanted = (frac * Math.min(w, h)) / deg;       // pixels per degree
    return clamp((wanted * 360) / w, MIN_ZOOM, MAX_ZOOM);
  }

  paintReadout() {
    if (!this.readout) return;
    const r = this.result;
    if (!r) { this.readout.textContent = ''; return; }
    const yd = (km) => Math.round((km * 1000) / 0.9144 / 100) * 100;
    const ns = r.lat >= 0 ? 'N' : 'S';
    const ew = r.lon >= 0 ? 'E' : 'W';
    const confined = this.valid && r.room < r.km - 0.05;
    this.readout.innerHTML =
      `<b>${r.name}</b><span>${Math.abs(r.lat).toFixed(2)}&deg;${ns} `
      + `${Math.abs(r.lon).toFixed(2)}&deg;${ew}</span>`
      + `<span>${yd(r.w).toLocaleString('en-US')} &times; `
      + `${yd(r.h).toLocaleString('en-US')} yd`
      + `${confined ? ' &mdash; confined water' : ''}</span>`;
  }

  // ------------------------------------------------------------------ paint --

  /** Repaint if anything has changed. Called from the render loop. */
  update() {
    if (this.dirty) this.paint();
  }

  paint() {
    if (!this.canvas) return;
    // Painting is what `dirty` was asking for, so it is answered here rather
    // than in update(). Opening the chart used to draw the whole world twice —
    // once from show() and again on the next frame, because show() set the flag
    // and then painted without clearing it.
    this.dirty = false;
    this._size = null;
    const { w, h } = this.size;
    drawWorld(this.canvas, {
      focus: [this.view.lon, this.view.lat],
      zoom: this.view.zoom,
      graticule: true,
      showWaters: true,
      showPlaces: this.view.zoom < 40,
    });

    const ctx = this.canvas.getContext('2d');
    const pts = this.pins.map((q) => this.toScreen(q.lon, q.lat));
    const ok = this.valid;
    // Plotted in grease pencil: navy blue for a good box, red for one that is not.
    const line = ok ? 'rgba(22, 34, 82, 0.92)' : 'rgba(170, 30, 22, 0.92)';
    const wash = ok ? 'rgba(22, 34, 82, 0.10)' : 'rgba(170, 30, 22, 0.12)';

    // The battlefield: the water inside the four corners, hatched so it reads
    // as a claimed area rather than as an empty frame drawn on the chart.
    const area = new Path2D();
    area.moveTo(pts[0].x, pts[0].y);
    for (let i = 1; i < pts.length; i++) area.lineTo(pts[i].x, pts[i].y);
    area.closePath();

    ctx.save();
    ctx.fillStyle = wash;
    ctx.fill(area);
    ctx.clip(area);
    // Slanted lines across it, on a grid anchored to the top-left corner of the
    // canvas so the hatch stays put while the box is dragged over it — but only
    // the lines that can actually cross the box, and only over the height of it.
    // Hatching the whole canvas and letting the clip throw the rest away is two
    // hundred full-length strokes to fill a rectangle a fifth of the screen.
    let x0 = Infinity; let x1 = -Infinity;
    let y0 = Infinity; let y1 = -Infinity;
    for (const q of pts) {
      if (q.x < x0) x0 = q.x;
      if (q.x > x1) x1 = q.x;
      if (q.y < y0) y0 = q.y;
      if (q.y > y1) y1 = q.y;
    }
    ctx.strokeStyle = ok ? 'rgba(22, 34, 82, 0.30)' : 'rgba(170, 30, 22, 0.34)';
    ctx.lineWidth = 1;
    const step = 14;
    ctx.beginPath();
    const kFrom = Math.floor((x0 - y1) / step) * step;
    for (let k = kFrom; k <= x1 - y0; k += step) {
      ctx.moveTo(k + y0, y0);
      ctx.lineTo(k + y1, y1);
    }
    ctx.stroke();
    ctx.restore();

    ctx.strokeStyle = line;
    ctx.lineWidth = 1.6;
    ctx.setLineDash([7, 5]);
    ctx.stroke(area);
    ctx.setLineDash([]);

    // The square the game will actually lay out, which has to reach the longer
    // side of whatever shape the captain has drawn.
    if (this.result) {
      const c = this.toScreen(this.centre.lon, this.centre.lat);
      const s = this.scale();
      const halfLat = this.result.km / 2 / KM_PER_DEG;
      const halfLon = (this.result.km / 2) * lonKm(this.centre.lat);
      const bw = halfLon * 2 * s;
      const bh = halfLat * 2 * s;
      if (bw > 10) {
        ctx.strokeStyle = 'rgba(154, 166, 178, 0.35)';
        ctx.lineWidth = 1;
        ctx.setLineDash([2, 4]);
        ctx.strokeRect(c.x - bw / 2, c.y - bh / 2, bw, bh);
        ctx.setLineDash([]);
      }

      // And the land inside it.
      //
      // A stretch of open ocean is not empty when the fleets get there: the
      // battlefield scatters islands over water the world chart shows as blank,
      // and a captain who picks a spot here is entitled to see the ground he
      // will be laying his batteries on rather than meeting it for the first
      // time on the order-of-battle chart. Raised from the same seed the
      // briefing sends and the server builds from, so this is that land and not
      // an impression of it.
      if (bw > 34) {
        const p = this.preview();
        const isles = p.world.islands || [];
        if (isles.length) {
          ctx.save();
          ctx.beginPath();
          ctx.rect(c.x - bw / 2, c.y - bh / 2, bw, bh);
          ctx.clip();
          ctx.fillStyle = 'rgba(63, 90, 58, 0.92)';
          ctx.strokeStyle = 'rgba(159, 182, 154, 0.8)';
          ctx.lineWidth = 1;
          for (const isle of isles) {
            const ring = islandRing(isle);
            ctx.beginPath();
            ring.forEach(([mx, mz], i) => {
              const ll = this.fieldToLonLat(p, mx, mz);
              const q = this.toScreen(ll.lon, ll.lat);
              if (i === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y);
            });
            ctx.closePath();
            ctx.fill();
            if (bw > 120) ctx.stroke();
          }
          ctx.restore();
        }
      }
    }

    // The corners. Each is a teardrop standing on the point it marks, with a
    // ring on the water under it so the exact spot is not hidden by the pin.
    pts.forEach((q) => {
      const col = ok ? '#16224f' : '#aa1e16';
      ctx.save();
      ctx.translate(q.x, q.y);
      ctx.shadowColor = 'rgba(0, 0, 0, 0.6)';
      ctx.shadowBlur = 6;
      ctx.shadowOffsetY = 2;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.bezierCurveTo(-11, -12, -13, -24, 0, -30);
      ctx.bezierCurveTo(13, -24, 11, -12, 0, 0);
      ctx.closePath();
      ctx.fillStyle = col;
      ctx.fill();
      ctx.shadowColor = 'transparent';
      ctx.beginPath();
      ctx.arc(0, -20, 4.4, 0, Math.PI * 2);
      ctx.fillStyle = '#0b1a26';
      ctx.fill();
      ctx.restore();

      ctx.strokeStyle = col;
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.ellipse(q.x, q.y, 7, 3, 0, 0, Math.PI * 2);
      ctx.stroke();
    });

    if (this.hint) {
      const trouble = !ok || !!this.badTap;
      this.hint.textContent = this.badTap
        ? 'There is no water near there for ships to fight on.'
        : (ok
          ? 'Drag the four corners to set the battlefield, on water or land, or '
            + 'tap the chart to move the whole of it. Scroll or pinch to zoom.'
          : 'There is no water in here a ship could fit in. Move a corner until '
            + 'the box takes some in.');
      this.hint.classList.toggle('bad', trouble);
    }
  }

  dispose() {
    const el = this.canvas;
    if (!el) return;
    el.removeEventListener('pointerdown', this.onDown);
    el.removeEventListener('pointermove', this.onMove);
    el.removeEventListener('pointerup', this.onUp);
    el.removeEventListener('pointercancel', this.onUp);
    el.removeEventListener('wheel', this.onWheel);
    window.removeEventListener('keydown', this.onKey);
    window.removeEventListener('resize', this.onResize);
  }
}
