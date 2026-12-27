// The order of battle: where everything stands when the guns open.
//
// One chart of the battlefield a captain has chosen, with a token on it for
// every hull and every battery on both sides. Drag a token to move it, drag the
// handle off its bow to turn it. Ships go on water and guns go on land, and
// neither will sortie until every one of them is somewhere it can be.
//
// The chart is raised from the same world the battle will be fought in — the
// same seed, the same position, the same coastline — so what is drawn here is
// what is there when the fleets arrive, rather than a picture of it.

import { chartGrain } from './worldmap.js';
import {
  generateWorld, islandAt, islandRing, islandRadius, shoreDistance, MAP_HALF, isOpenSea, CHART_X,
  mainWater, nearestSea,
} from '../../shared/world.js';
import { shipClearance, afloatAt } from '../../shared/sim.js';
import { SHIP_CLASSES } from '../../shared/ships.js';
import { BATTERIES, tankRoom } from '../../shared/batteries.js';
import { BOMBERS } from '../../shared/bombers.js';
import {
  cityPlans, cityToWorld, worldToCity, siteOnWorks, WALL_WIDTH, MAX_CITIES, MAX_WALLS,
  TOWN_MIN_W, TOWN_MAX_W, TOWN_MIN_D, TOWN_MAX_D,
  MAX_AIRBASES, MAX_HARBORS, airbasesOf, harborsOf, berthAlong, worksName,
} from '../../shared/works.js';
import { dryLand, BARRACKS_MEN, MAX_BARRACKS } from '../../shared/infantry.js';

// What each kind of block is drawn as on the chart.
const BLOCK_INK = {
  square: '#b8a98a', centre: '#8f8a80', mid: '#8a6f5c', res: '#6f7a58', park: '#4f7a45', port: '#6c675d',
  field: '#5d7347', runway: '#9a9890', apron: '#7d7b74',
  station: '#a39784', works: '#5f5a52', pitch: '#55874a',
};

/** The works the board can ask for, each kind's list in `this.works`. */
const WORK_LIST = { city: 'cities', walls: 'walls', airbase: 'airbases', harbor: 'harbors' };
/** Which list a built site came out of. */
const listOfSite = (c) => (c.kind === 'airbase' ? 'airbases' : c.kind === 'harbor' ? 'harbors' : 'cities');
const kindOfSite = (c) => c.kind || 'city';
/** No works at all. */
const noWorks = () => ({ cities: [], walls: [], airbases: [], harbors: [] });
/** How far off a quay's face a ship let go is still taken alongside it. */
const DOCK_REACH = 260;

// The counter a ship or a gun is drawn as when the chart is zoomed right out,
// and the peg beside it you turn her by. Generous, because this has to work
// under a thumb. Zoomed in, a hull grows to her own length; see `bodyR`.
const BODY_R = 17;
const HANDLE_R = 13;

// How far in the chart will go. At 1 the whole battlefield is across the
// shorter side of the screen; at 14 a destroyer's token is about her own length.
// How far in the chart will go. Zoom 1 is the battlefield covering the screen
// edge to edge; the floor is worked out per screen (see `wholeZoom`) so that
// zooming out always reaches the whole field however square or long the screen
// happens to be.
const MAX_ZOOM = 14;

/** A name cut to fit, with an ellipsis where it was cut. */
function short(name, n) {
  return name.length > n ? `${name.slice(0, n - 1)}…` : name;
}

const TEAM = [
  { fill: '#2c5da8', line: '#8cc2ff', dim: 'rgba(44, 93, 168, 0.5)' },
  { fill: '#9c332e', line: '#ffa9a2', dim: 'rgba(156, 51, 46, 0.5)' },
];
const BAD = '#e2564f';

const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
const wrapTurn = (a) => Math.atan2(Math.sin(a), Math.cos(a));

// The largest round distance that still fits in `want` metres, out of the ones
// a chart is ruled in. Keeps the grid squares and the scale bar honest at any
// zoom without either of them growing past the space they were given.
const STEPS = [100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000];
const niceStep = (want) => {
  let out = STEPS[0];
  for (const v of STEPS) if (v <= want) out = v;
  return out;
};

/**
 * A chart of one battlefield with everybody's starting position on it.
 *
 * `onGo` is handed the layout when the captain is satisfied with it; `onBack`
 * takes them back to the briefing with nothing sent.
 */
export class LayoutMap {
  constructor({ onBack, onGo } = {}) {
    this.onBack = onBack;
    this.onGo = onGo;
    this.canvas = document.getElementById('lay-canvas');
    this.readout = document.getElementById('lay-readout');
    this.hint = document.getElementById('lay-hint');
    this.goBtn = document.getElementById('lay-go');
    this.autoBtn = document.getElementById('lay-auto');
    this.backBtn = document.getElementById('lay-back');
    if (!this.canvas) return;

    this.world = null;
    this.tokens = [];
    this.drag = null;
    this.dirty = false;
    this._size = null;
    // Where the chart is looking: the metres at the middle of the screen, and
    // how far in. Zoom 1 is the whole battlefield across the shorter side.
    this.view = { x: 0, z: 0, zoom: 1 };
    // The works ashore the captain asked for: `{ cities, walls }`, each a list
    // of seeds and the spots they were put down at. See shared/works.js.
    this.works = noWorks();
    // 'city', 'walls', 'airbase', 'harbor' or 'barracks' while the next tap on
    // the chart puts one down.
    this.placing = null;
    // The barracks the captain has put down, kept by where they are and
    // whose (0 his own side, 1 the enemy's) across visits to the chart; and
    // whose the next one is.
    this.barracksKept = [];
    this.barracksSide = 0;
    this.pointers = new Map();
    this.pinch = 0;
    this.bind();
  }

  // ------------------------------------------------------------- opening --

  /**
   * Raise the battlefield and lay everybody out in it.
   *
   * `req` is the battle request as the briefing built it, so the world here and
   * the world the server builds come out of the same four numbers.
   */
  show(req) {
    // What was already laid out, kept by what it is rather than by where it sat
    // in the list, so backing out to the briefing and coming forward again does
    // not throw the plan away just because one more destroyer joined.
    const kept = new Map();
    for (const t of this.tokens) kept.set(`${t.kind}:${t.classId}:${t.team}:${t.index}`, t);

    this.req = req;
    // A town sited for one stretch of coast means nothing on another.
    const where = `${req.mapId}|${req.seed}|${req.half}|${req.lon}|${req.lat}`;
    const moved = this.worksSig !== where;
    if (moved) this.works = noWorks();
    this.placing = null;
    this.worksSig = where;
    this.raise();
    this.half = this.world.half;

    // Team 0 is the captain's side and starts to the south, which is how the
    // simulation lays its own spawn lines out. In a multiplayer battle a
    // captain on the other side lays out side 1, at the north end, and his
    // board shows nothing of anybody else's: the sides are the field's own,
    // not his, so what he puts down is side 1's wherever it is raised.
    this.mp = !!req.mp;
    const T = req.mpSide === 1 ? 1 : 0;
    this.side = T;
    if (this.mp) this.barracksSide = T;
    this.tokens = [];
    const own = [req.classId, ...(req.allyClasses || [])];
    own.forEach((id, i) => this.tokens.push(this.shipToken(id, T, i, i === 0)));
    (req.enemyClasses || []).forEach((id, i) => this.tokens.push(this.shipToken(id, 1 - T, i, false)));
    // Out of sight of land there is nowhere to site a gun, so whatever batteries
    // were ordered are not put on the chart at all -- nor into the battle (see
    // server/setup.js).
    // A tank can still go to sea in a landing craft, so it is always on the
    // chart.
    const open = isOpenSea(this.world);
    (req.allyGuns || []).forEach((id, i) => { if (!open || BATTERIES[id]?.tank) this.tokens.push(this.gunToken(id, T, i)); });
    (req.enemyGuns || []).forEach((id, i) => { if (!open || BATTERIES[id]?.tank) this.tokens.push(this.gunToken(id, 1 - T, i)); });
    (req.allyBombers || []).forEach((id, i) => this.tokens.push(this.airToken(id, T, i)));
    // A barracks put down on another stretch of coast means nothing here.
    if (moved || open) this.barracksKept = [];
    (req.enemyBombers || []).forEach((id, i) => this.tokens.push(this.airToken(id, 1 - T, i)));

    this.auto();
    // A multiplayer captain's barracks are his own side's, all of them.
    if (this.mp) this.barracksKept = this.barracksKept.filter((b) => b.team === T);
    for (const b of this.barracksKept) this.tokens.push(this.barracksToken(b.team, b.x, b.z, b.heading));

    // What a captain laid out is his, and it is not thrown away lightly. The
    // plan is kept whenever the battlefield is still the same size — the berths
    // are metres from its centre, so they still mean what they meant — even if
    // he has since moved the battle to another stretch of sea. Anything that is
    // aground on the new coast comes back marked, with Sortie held until he has
    // moved it; that is a great deal better than silently re-forming a squadron
    // he spent a minute arranging.
    //
    // Only a change of *size* starts again, because then the berths are out of
    // the borders and there is nothing sensible to keep.
    const sig = `${req.mapId}|${req.seed}|${this.half}`;
    if (this.sizeSig === this.half) {
      for (const t of this.tokens) {
        const was = kept.get(`${t.kind}:${t.classId}:${t.team}:${t.index}`);
        if (!was) continue;
        t.x = was.x;
        t.z = was.z;
        t.heading = was.heading;
        if (Number.isInteger(was.dock)) t.dock = was.dock;
        if (Number.isInteger(was.base)) { t.base = was.base; t.slot = was.slot; }
        // A tank loaded into a landing craft stays loaded into her, if she is
        // still in the fleet.
        if (was.tank) {
          t.craft = null;
          if (was.craft) {
            const c = was.craft;
            const now = this.tokens.find((o) => o.kind === 'ship' && o.classId === c.classId && o.team === c.team && o.index === c.index);
            if (now && this.freeSlot(now, t) >= 0) { t.craft = now; t.slot = this.freeSlot(now, t); }
          }
        }
      }
      this.relink();
      for (const t of this.tokens) this.check(t);
    }
    // A different battlefield is looked at afresh; the same one keeps whatever
    // corner of it the captain had walked over to.
    if (this.worldSig !== sig) this.frameAll();
    this.worldSig = sig;
    this.sizeSig = this.half;

    this._size = null;
    this.dirty = true;
    this.paint();
  }

  /**
   * Raise the battlefield, with whatever works are asked for on it: the same
   * call, with the same numbers, the server makes. Called again whenever the
   * town or the walls change, because they change the ground.
   */
  raise() {
    const req = this.req;
    const w = this.works;
    const ask = w.cities.length || w.walls.length || w.airbases.length || w.harbors.length ? w : null;
    this.world = generateWorld(req.seed, req.mapId, req.time, req.half,
      Number.isFinite(req.lon) && Number.isFinite(req.lat)
        ? { lon: req.lon, lat: req.lat } : null,
      req.weather, !!req.fog, ask);
    this.plans = cityPlans(this.world);
    this.worksUi();
  }

  /** The town and wall buttons, as they stand. Out of sight of land there is nothing to build on. */
  worksUi() {
    if (typeof document === 'undefined') return;
    const box = document.getElementById('lay-works');
    if (box) box.hidden = isOpenSea(this.world);
    const set = (id, on, label) => {
      const b = document.getElementById(id);
      const x = document.getElementById(`${id}-x`);
      if (b) { b.textContent = label; b.classList.toggle('on', on); }
      if (x) x.hidden = !on;
    };
    const n = this.works.cities.length;
    const m = this.works.walls.length;
    set('lay-city', this.placing === 'city', n ? `+ Town (${n})` : '+ Town');
    set('lay-walls', this.placing === 'walls', m ? `+ Sea Walls (${m})` : '+ Sea Walls');
    const na = this.works.airbases.length;
    const nh = this.works.harbors.length;
    set('lay-airbase', this.placing === 'airbase', na ? `+ Air Base (${na})` : '+ Air Base');
    set('lay-harbor', this.placing === 'harbor', nh ? `+ Harbour (${nh})` : '+ Harbour');
    const nb = this.tokens.filter((t) => t.kind === 'barracks').length;
    set('lay-barracks', this.placing === 'barracks', nb ? `+ Barracks (${nb})` : '+ Barracks');
    const side = document.getElementById('lay-barracks-side');
    const nc = this.works.cities.length;
    if (side) {
      side.hidden = this.mp || !(nb || na || nc || this.placing === 'barracks' || this.placing === 'airbase' || this.placing === 'city');
    }
    document.getElementById('lay-barracks-ally')?.classList.toggle('on', this.barracksSide === 0);
    document.getElementById('lay-barracks-enemy')?.classList.toggle('on', this.barracksSide === 1);
    const bb = document.getElementById('lay-barracks');
    if (bb) bb.disabled = nb >= MAX_BARRACKS;
    for (const [id, k] of [['lay-city-x', n], ['lay-walls-x', m], ['lay-airbase-x', na], ['lay-harbor-x', nh], ['lay-barracks-x', nb]]) {
      const x = document.getElementById(id);
      if (x) x.hidden = !k;
    }
    const cb = document.getElementById('lay-city');
    if (cb) cb.disabled = n >= MAX_CITIES;
    const wb = document.getElementById('lay-walls');
    if (wb) wb.disabled = m >= MAX_WALLS;
    const ab = document.getElementById('lay-airbase');
    if (ab) ab.disabled = na >= MAX_AIRBASES;
    const hb = document.getElementById('lay-harbor');
    if (hb) hb.disabled = nh >= MAX_HARBORS;
  }

  /**
   * Press Town or Sea Walls and the next tap on the chart puts one down there;
   * press it again and it is not put down after all.
   */
  startPlacing(kind) {
    this.placing = this.placing === kind ? null : kind;
    this.hintOnce = this.placing === 'city'
      ? `Tap the chart where the${this.mp ? '' : this.barracksSide ? ' enemy' : ' allied'} town should stand, anywhere on land.${this.mp ? '' : ' Tap a town to change its side.'}`
      : this.placing === 'walls' ? 'Tap the chart by the shore that should be walled.'
        : this.placing === 'airbase' ? `Tap the chart on dry land for a${this.barracksSide ? 'n enemy' : 'n allied'} air base: a runway and hangars. Drop bombers on it to base them there.`
        : this.placing === 'harbor' ? 'Tap the chart by the shore for a harbour. Drop ships on its quay to dock them there.'
        : this.placing === 'barracks' ? `Tap the chart on land for a${this.barracksSide ? 'n enemy' : 'n allied'} barracks: ${BARRACKS_MEN} soldiers. Tap one to change sides.`
          : null;
    this.worksUi();
    this.dirty = true;
    this.paint();
  }

  /**
   * The works changed and the chart raised again for them. `at` puts a new
   * town or stretch of wall down there; with `index` too, it moves that town
   * instead. With `on` false the last one put down is taken away again.
   */
  setWorks(kind, on, at = null, index = -1) {
    if (!this.req) return;
    const seed = (Math.random() * 0xffffffff) >>> 0;
    const list = this.works[WORK_LIST[kind]];
    const spot = at ? { x: Math.round(at.x), z: Math.round(at.z) } : {};
    let added = -1;
    // Towns and walls are numbered together in the order they go down, so a
    // town put down on a wall is built round it rather than taking it away.
    const next = 1 + Math.max(-1, ...Object.values(this.works).flat().map((a) => a.n ?? -1));
    // An air base is somebody's: the side the toggle is on when it goes down.
    // And so is a town: allied or enemy, the side the toggle is on.
    const side = kind === 'airbase' || kind === 'city' ? (this.barracksSide === 1 ? { t: 1 } : {}) : {};
    if (!on) list.pop();
    else if (index >= 0 && list[index]) {
      const was = list[index];
      list[index] = {
        seed: was.seed, ...spot, n: was.n ?? next, ...(was.t === 1 ? { t: 1 } : {}),
        // A town keeps the size its corners were dragged out to.
        ...(Number.isFinite(was.w) ? { w: was.w, d: was.d } : {}),
      };
    } else { list.push({ seed, ...spot, n: next, ...side }); added = list.length - 1; }
    this.placing = null;
    this.raise();
    this.hintOnce = null;
    // One that came to nothing is not kept: it would only be another press of
    // the cross to get rid of something that is not there.
    if (added >= 0) {
      const built = kind === 'walls'
        ? (this.world.works?.walls || []).some((r) => r.set === added)
        : (this.world.works?.cities || []).some((c) => kindOfSite(c) === kind && c.ask === added);
      if (!built) {
        list.pop();
        this.raise();
        this.hintOnce = kind === 'city' ? 'There is no ground here with room for a town.'
          : kind === 'airbase' ? 'There is no level dry land near here long enough for a runway.'
            : kind === 'harbor' ? 'There is no clear shore near here to build a harbour on.'
              : 'There is no shore here a wall could be built along that is not walled already.';
      }
    }
    this.relink();
    for (const t of this.tokens) this.check(t);
    this.dirty = true;
    this.paint();
  }

  /**
   * A town's corners dragged out or in: the same town, on the same spot, at
   * `W` by `D`. If there is no room for it at that size it stays the size it
   * was, and the chart says so.
   */
  resizeTown(c, W, D) {
    const list = this.works.cities;
    const was = list[c.ask];
    if (!was) return;
    const x = Number.isFinite(was.x) ? was.x : Math.round(c.x);
    const z = Number.isFinite(was.z) ? was.z : Math.round(c.z);
    list[c.ask] = { ...was, x, z, w: Math.round(W), d: Math.round(D) };
    this.raise();
    const built = (this.world.works?.cities || []).some((q) => kindOfSite(q) === 'city' && q.ask === c.ask);
    if (!built) {
      list[c.ask] = was;
      this.raise();
      this.hintOnce = 'There is no room for a town that size here.';
    } else this.hintOnce = null;
    this.relink();
    for (const t of this.tokens) this.check(t);
    this.dirty = true;
    this.paint();
  }

  /** Is this point on the screen on a corner of a town? Returns a drag that sizes it, or null. */
  onTownCorner(p) {
    const reach = 16;
    for (const plan of this.plans || []) {
      const c = plan.city;
      if (c.kind) continue;
      for (const [a, e] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
        const w = cityToWorld(c, (a * plan.W) / 2, (e * plan.D) / 2);
        const q = this.toScreen(w.x, w.z);
        if (Math.hypot(q.x - p.x, q.y - p.y) <= reach) return { mode: 'size', plan, size: null };
      }
    }
    return null;
  }

  // ------------------------------------------------- harbours, air bases --

  /**
   * A ship let go near a harbour's quay goes alongside it, at the nearest
   * stretch of quay with room for her; a bomber let go over an air base of
   * her own side goes into one of its hangars, if there is one empty. Either
   * starts the battle there.
   */
  linkToken(t) {
    t.dock = null;
    t.base = null;
    if (t.kind === 'ship') {
      const cls = SHIP_CLASSES[t.classId] || SHIP_CLASSES.fletcher;
      for (const c of harborsOf(this.world)) {
        const { u, v } = worldToCity(c, t.x, t.z);
        if (Math.abs(u) > c.W / 2 + 40 || v < c.D / 2 - 60 || v > c.D / 2 + DOCK_REACH) continue;
        const spot = this.freeBerth(c, t, cls, u);
        if (!spot) { this.flash = `No room alongside the quay for ${t.name}.`; return; }
        t.x = spot.x; t.z = spot.z; t.heading = spot.heading;
        t.dock = c.index;
        this.check(t);
        this.flash = `${t.name} docked at the harbour. She sails when you give her way.`;
        return;
      }
    } else if (t.kind === 'air') {
      for (const plan of this.plans || []) {
        const c = plan.city;
        if (c.kind !== 'airbase') continue;
        const { u, v } = worldToCity(c, t.x, t.z);
        if (Math.abs(u) > c.W / 2 + 60 || Math.abs(v) > c.D / 2 + 60) continue;
        if ((c.side || 0) !== t.team) { this.flash = `That air base belongs to the ${c.side ? 'enemy' : 'allies'}. Tap it to change its side.`; return; }
        const hangars = plan.hangars || [];
        const used = new Set(this.tokens.filter((o) => o !== t && o.base === c.index).map((o) => o.slot));
        const k = hangars.findIndex((_, i) => !used.has(i));
        if (k < 0) { this.flash = 'Every hangar at that air base is full.'; return; }
        const h = hangars[k];
        t.x = h.x; t.z = h.z; t.heading = h.rot;
        t.base = c.index;
        t.slot = k;
        this.flash = `${t.name} in hangar ${k + 1}. She takes off down the runway when the battle starts.`;
        return;
      }
    }
  }

  /** The stretch of a quay nearest `u` with room for her that no other ship is lying at. */
  freeBerth(c, t, cls, u) {
    const len = cls.hull.length;
    const others = this.tokens.filter((o) => o !== t && o.kind === 'ship' && o.dock === c.index)
      .map((o) => ({ u: worldToCity(c, o.x, o.z).u, len: (SHIP_CLASSES[o.classId] || SHIP_CLASSES.fletcher).hull.length }));
    const room = c.W / 2 - len / 2 - 4;
    if (room < -len * 0.25) return null;
    let best = null;
    for (let k = -40; k <= 40; k++) {
      const uu = clamp(u + k * 10, -Math.max(0, room), Math.max(0, room));
      if (others.some((o) => Math.abs(o.u - uu) < (o.len + len) / 2 + 8)) continue;
      if (!best || Math.abs(uu - u) < Math.abs(best - u)) best = uu;
    }
    return best === null ? null : berthAlong(c, len, cls.hull.beam, best, t.heading);
  }

  /** After the works change: whatever was linked to a site that is gone, or moved, is let go or put back on it. */
  relink() {
    for (const t of this.tokens) {
      if (t.kind === 'ship' && Number.isInteger(t.dock)) {
        const c = this.world.works?.cities?.[t.dock];
        if (c?.kind !== 'harbor') { t.dock = null; this.check(t); continue; }
        const cls = SHIP_CLASSES[t.classId] || SHIP_CLASSES.fletcher;
        const spot = this.freeBerth(c, t, cls, worldToCity(c, t.x, t.z).u);
        if (spot) { t.x = spot.x; t.z = spot.z; t.heading = spot.heading; } else t.dock = null;
        this.check(t);
      } else if (t.kind === 'air' && Number.isInteger(t.base)) {
        const plan = this.plans?.[t.base];
        const h = plan?.city.kind === 'airbase' && (plan.city.side || 0) === t.team ? plan.hangars?.[t.slot] : null;
        if (h) { t.x = h.x; t.z = h.z; t.heading = h.rot; } else t.base = null;
      }
    }
  }

  /** An air base or a town over to the other side, and an air base's bombers out of its hangars. */
  flipAirbase(c) {
    const town = !c.kind;
    const ask = (town ? this.works.cities : this.works.airbases)[c.ask];
    if (!ask) return;
    if (ask.t === 1) delete ask.t; else ask.t = 1;
    this.raise();
    this.relink();
    this.flash = `${town ? 'Town' : 'Air base'} now ${ask.t === 1 ? 'enemy' : 'allied'}.`;
    this.worksUi();
    this.dirty = true;
    this.paint();
  }

  // ------------------------------------------------------------ barracks --

  /** A barracks counter: a hut on the chart, on land, on one side or the other. */
  barracksToken(team, x, z, heading = null) {
    const n = this.tokens.filter((t) => t.kind === 'barracks').length;
    return {
      kind: 'barracks', classId: 'barracks', team, index: n,
      name: team === 0 ? 'Barracks' : 'Enemy Barracks',
      x, z, heading: heading ?? (team === 0 ? 0 : Math.PI), ok: true, barracks: true,
    };
  }

  /** A barracks put down where the chart was tapped, if that is land. */
  addBarracksAt(at) {
    this.placing = null;
    const t = this.barracksToken(this.barracksSide, at.x, at.z);
    if (!this.check(t)) {
      this.hintOnce = 'A barracks has to stand on dry land.';
    } else {
      this.tokens.push(t);
      this.hintOnce = `${t.name}: ${BARRACKS_MEN} soldiers. Drag to move it, tap it to change sides.`;
    }
    this.keepBarracks();
    this.worksUi();
    this.dirty = true;
    this.paint();
  }

  /** Take the last barracks away. */
  removeBarracks() {
    const list = this.tokens.filter((t) => t.kind === 'barracks');
    const last = list[list.length - 1];
    if (last) this.tokens.splice(this.tokens.indexOf(last), 1);
    this.keepBarracks();
    this.worksUi();
    this.dirty = true;
    this.paint();
  }

  /** A barracks tapped: over to the other side. */
  flipBarracks(t) {
    t.team = 1 - t.team;
    t.name = t.team === 0 ? 'Barracks' : 'Enemy Barracks';
    t.heading = wrapTurn(t.heading + Math.PI);
    this.flash = `${t.name} now: ${t.team === 0 ? 'allied' : 'enemy'} troops.`;
    this.keepBarracks();
  }

  keepBarracks() {
    this.barracksKept = this.tokens.filter((t) => t.kind === 'barracks')
      .map((t) => ({ team: t.team, x: t.x, z: t.z, heading: t.heading }));
  }

  // ------------------------------------------------------------ load outs --

  /**
   * Everything laid out on the chart, to keep with a load out: where each
   * hull, gun, tank and squadron starts and which way it faces (a tank in a
   * landing craft by which craft and which slot), the works, and the barracks.
   */
  snapshot() {
    if (!this.req) return null;
    const key = (t) => ({ kind: t.kind, classId: t.classId, team: t.team, index: t.index });
    return {
      where: this.worksSig,
      tokens: this.tokens.filter((t) => t.kind !== 'barracks').map((t) => ({
        ...key(t), x: Math.round(t.x), z: Math.round(t.z), heading: Math.round(t.heading * 1000) / 1000,
        ...(t.tank && t.craft ? { craft: key(t.craft), slot: t.slot } : {}),
        ...(Number.isInteger(t.dock) ? { dock: t.dock } : {}),
        ...(Number.isInteger(t.base) ? { base: t.base, hs: t.slot || 0 } : {}),
      })),
      works: Object.fromEntries(Object.entries(this.works).map(([k, v]) => [k, v.slice()])),
      barracks: this.tokens.filter((t) => t.kind === 'barracks')
        .map((t) => ({ team: t.team, x: Math.round(t.x), z: Math.round(t.z), heading: t.heading })),
    };
  }

  /** Lay the chart out as a load out had it. Called after `show` with the same request. */
  restore(plan) {
    if (!plan || !this.req) return;
    if (plan.where && plan.where !== this.worksSig) return;
    const same = (a, b) => a && b && a.kind === b.kind && a.classId === b.classId && a.team === b.team && a.index === b.index;
    this.works = noWorks();
    for (const k of Object.keys(this.works)) {
      if (Array.isArray(plan.works?.[k])) this.works[k] = plan.works[k].slice();
    }
    this.raise();
    this.tokens = this.tokens.filter((t) => t.kind !== 'barracks');
    for (const p of plan.tokens || []) {
      const t = this.tokens.find((o) => same(o, p));
      if (!t || !Number.isFinite(p.x) || !Number.isFinite(p.z)) continue;
      t.x = p.x; t.z = p.z;
      if (Number.isFinite(p.heading)) t.heading = p.heading;
      t.dock = Number.isInteger(p.dock) ? p.dock : null;
      t.base = Number.isInteger(p.base) ? p.base : null;
      if (t.base !== null) t.slot = Number.isInteger(p.hs) ? p.hs : 0;
      if (t.tank) {
        t.craft = p.craft ? this.tokens.find((o) => same(o, p.craft)) || null : null;
        t.slot = p.slot || 0;
      }
    }
    for (const b of (plan.barracks || []).slice(0, MAX_BARRACKS)) {
      if (Number.isFinite(b.x) && Number.isFinite(b.z)) this.tokens.push(this.barracksToken(b.team === 1 ? 1 : 0, b.x, b.z, b.heading));
    }
    this.keepBarracks();
    for (const t of this.tokens) this.check(t);
    this.worksUi();
    this.dirty = true;
    this.paint();
  }

  /** Is this point on the screen inside a town? Returns a drag that moves it, or null. */
  onTown(p) {
    const w = this.fromScreen(p.x, p.y);
    for (const plan of this.plans || []) {
      const { u, v } = worldToCity(plan.city, w.x, w.z);
      if (Math.abs(u) > plan.W / 2 || Math.abs(v) > plan.D / 2) continue;
      // Moved by where it was asked for, so it lands where it is dropped.
      const ask = this.works[listOfSite(plan.city)][plan.city.ask];
      const ax = Number.isFinite(ask?.x) ? ask.x : plan.city.x;
      const az = Number.isFinite(ask?.z) ? ask.z : plan.city.z;
      return { mode: 'town', plan, dx: w.x - ax, dz: w.z - az, at: null, down: p };
    }
    return null;
  }

  /**
   * Everything the captain needs to read off the chart: what is on it, and
   * whether it can sail. Written on every repaint, because every repaint
   * follows something moving.
   */
  status() {
    const ships = this.tokens.filter((t) => t.kind === 'ship');
    const guns = this.tokens.filter((t) => t.kind === 'gun');
    const why = this.blocker();
    if (this.readout) {
      const T = this.side || 0;
      const mine = ships.filter((t) => t.team === T).length;
      const theirs = ships.length - mine;
      const myGuns = guns.filter((t) => t.team === T).length;
      const air = this.tokens.filter((t) => t.kind === 'air');
      const myAir = air.filter((t) => t.team === T).length;
      const across = Math.round((this.half * 2) / 0.9144 / 1000);
      const html = `<b>${this.req?.place || 'Open sea'}</b>`
        + `<span>${this.mp ? `${mine} of yours; the other side lays out its own` : `${mine} of yours against ${theirs}`}`
        + `${guns.length ? ` &middot; ${myGuns} of ${guns.length} batteries yours` : ''}`
        + `${air.length ? ` &middot; ${myAir} of ${air.length} squadrons yours` : ''}</span>`
        + `<span>${across}k yards across`
        + `${this.view.zoom > 1.01 ? ` &middot; &times;${this.view.zoom.toFixed(1)}` : ''}</span>`;
      // Only when it has actually changed. This runs on every repaint and a
      // repaint runs on every pointer move; writing the same words back invalidates
      // the layout, and the scale bar reads a box off the hint next time round.
      if (html !== this._readout) { this.readout.innerHTML = html; this._readout = html; }
    }
    if (this.hint) {
      // Five lines of instructions on a phone is a paragraph over the chart, so
      // the narrow screens get the short version of the same thing.
      const tight = (this.canvas.clientWidth || 1200) < 560;
      const text = why || this.hintOnce || this.flash || (this.director?.active ? this.director.hint() : null) || (tight
        ? 'Drag to move, the peg to turn. Ships afloat, guns ashore, tanks ashore or onto a landing craft.'
        : 'Drag to move, the peg off the bow to turn, the water to pan. '
          + 'Scroll or pinch to zoom. Ships on the water, guns ashore, '
          + 'tanks ashore or dropped on a landing craft that can carry them'
          + `${this.plans?.length ? ', in a town or on the walls too. Drag a town to move it, or its corners to size it.' : '.'}`);
      if (text !== this._hint) {
        this.hint.textContent = text;
        this.hint.classList.toggle('bad', !!why);
        this._hint = text;
      }
    }
    if (this.goBtn) this.goBtn.disabled = !!why;
  }

  shipToken(classId, team, index, mine) {
    const cls = SHIP_CLASSES[classId] || SHIP_CLASSES.fletcher;
    return {
      kind: 'ship', classId, team, mine, index,
      name: cls.name, type: cls.type,
      length: cls.hull.length,
      // What counts as afloat for her. The same figure the server checks the
      // berth against, so a hull the chart accepts is never moved on arrival.
      clearance: shipClearance(cls),
      x: 0, z: 0, heading: team === 0 ? 0 : Math.PI, ok: true,
    };
  }

  gunToken(batteryId, team, index) {
    const b = BATTERIES[batteryId] || BATTERIES.longues;
    return {
      kind: 'gun', classId: batteryId, team, mine: team === 0, index,
      name: b.name, type: b.bore,
      traverse: b.traverse ?? 120,
      // What the piece will reach, in metres. The chart draws its field of fire
      // to this and writes it under the counter, so the two agree.
      range: b.range,
      x: 0, z: 0, heading: team === 0 ? 0 : Math.PI, ok: true,
      // A tank: on land, or loaded into one of its own side's landing craft
      // (the craft's token) in one of the slots in her well.
      tank: !!b.tank, craft: null, slot: 0,
    };
  }

  /**
   * The first slot in a landing craft's well that this tank could go into,
   * or -1: none if she cannot carry it at all, or every slot is taken.
   */
  freeSlot(craft, tank) {
    if (!craft || craft.kind !== 'ship' || craft.team !== tank.team) return -1;
    const room = tankRoom(SHIP_CLASSES[craft.classId], tank.classId);
    for (let k = 0; k < room; k++) {
      if (!this.tokens.some((o) => o !== tank && o.tank && o.craft === craft && o.slot === k)) return k;
    }
    return -1;
  }

  /**
   * The hull of the tank's own side under a point on the screen, if any,
   * and the slot in her well it would go into (-1 if none).
   */
  craftUnder(p, tank) {
    let best = null;
    let bestD = Infinity;
    for (const o of this.tokens) {
      if (o.kind !== 'ship' || o.team !== tank.team) continue;
      const s = this.toScreen(o.x, o.z);
      const d = Math.hypot(p.x - s.x, p.y - s.y);
      if (d < this.bodyR(o) + 6 && d < bestD) { best = o; bestD = d; }
    }
    return best ? { t: best, slot: this.freeSlot(best, tank) } : null;
  }

  /** Where a token is drawn and picked up, on the screen. A loaded tank sits on her deck, beside her. */
  tokenScreen(t) {
    if (t.tank && t.craft) {
      const c = this.toScreen(t.craft.x, t.craft.z);
      const r = this.bodyR(t.craft);
      return { x: c.x + r * 0.55 + 12 + t.slot * 18, y: c.y - 12 };
    }
    return this.toScreen(t.x, t.z);
  }

  /**
   * A squadron of heavies, and the course she comes in on.
   *
   * She is neither a hull nor a gun: there is nothing under her to be right or
   * wrong, because she is at four thousand feet. What her counter says is
   * where she crosses the coast and which way she is heading, and that heading
   * is the run-in -- so a commander who turns her towards the anchorage is
   * doing the one thing that actually decides where her bombs go.
   */
  airToken(bomberId, team, index) {
    const b = BOMBERS[bomberId] || BOMBERS.lancaster;
    return {
      kind: 'air', classId: bomberId, team, mine: team === 0, index,
      name: b.name,
      type: b.gunship ? '105 mm' : b.cannon ? `${b.cannon.bore} mm` : `${(b.payload / 1000).toFixed(0)}k lb`,
      payload: b.payload,
      x: 0, z: 0, heading: team === 0 ? 0 : Math.PI, ok: true,
    };
  }

  // ------------------------------------------------------------- laying --

  /** Put everything somewhere it can legally be. */
  auto() {
    // Formed up afresh, nothing is left alongside a quay or in a hangar.
    for (const t of this.tokens) { t.dock = null; t.base = null; }
    const ships = this.tokens.filter((t) => t.kind === 'ship');
    // The same two lines the simulation forms its fleets up on, opened out to
    // suit the battlefield: four hundred yards between hulls is right at sea
    // and unreadable on a plan of forty thousand, and a captain cannot drag a
    // ship he cannot pick out of the huddle.
    const spacing = clamp(this.half / 8, 420, 2600);
    const back = Math.min(this.half, MAP_HALF) - 900;
    const laid = [];
    for (const t of ships) {
      const sign = t.team === 0 ? -1 : 1;
      const wantX = ((t.index % 8) - 3.5) * spacing;
      const wantZ = sign * back - sign * Math.floor(t.index / 8) * Math.max(500, spacing * 0.6);
      const berth = this.float(wantX, wantZ, t.clearance, SHIP_CLASSES[t.classId], t.team === 0 ? 0 : Math.PI, laid);
      laid.push(berth);
      t.x = berth.x;
      t.z = berth.z;
      t.heading = t.team === 0 ? 0 : Math.PI;
    }
    // The guns want ground, and the best ground is the highest they can find on
    // their own side of the field: a battery is sited for the sight line.
    // A tank goes into a landing craft of its own side that can take it, if
    // there is one with room; otherwise ashore with the guns.
    for (const t of this.tokens) {
      if (!t.tank) continue;
      t.craft = null;
      for (const c of ships.filter((o) => o.team === t.team)) {
        const k = this.freeSlot(c, t);
        if (k >= 0) { t.craft = c; t.slot = k; break; }
      }
    }
    const guns = this.tokens.filter((t) => t.kind === 'gun' && !t.craft);
    if (guns.length) {
      const spots = this.landSpots(guns.length * 2 + 4);
      // Ground inside what the chart can show, the same way landSpots ranks it:
      // a gun the captain cannot see is a gun he cannot move.
      const box = this.homeBox();
      const home = (o) => clamp(
        Math.min(box.x * 0.86 - Math.abs(o.x), box.z * 0.86 - Math.abs(o.z)),
        -this.half, this.half * 0.3,
      ) * 1.6;
      for (const t of guns) {
        const side = t.team === 0 ? -1 : 1;
        const worth = (o) => o.score + home(o)
          + (Math.sign(o.z) === side ? 900 : 0);
        // The best of them it can actually stand on: a spot right on the
        // border is land, but not a berth the chart will let it sail from.
        const wanted = spots
          .filter((s) => !s.taken)
          .sort((a, bb) => worth(bb) - worth(a))
          .find((s) => { t.x = s.x; t.z = s.z; return this.check(t); });
        if (wanted) {
          wanted.taken = true;
          t.x = wanted.x;
          t.z = wanted.z;
        } else {
          // No ground anywhere on this battlefield. The gun goes on its own
          // side of the middle and comes up marked, which tells the captain
          // what is wrong far better than putting it somewhere plausible and
          // letting him find out later.
          t.x = 0;
          t.z = side * this.half * 0.5;
        }
        // Laid across the battlefield, which is where the ships will be.
        t.heading = Math.atan2(-t.x, -t.z);
      }
    }
    // The heavies, in line abreast on their own side's centre line, about
    // halfway between their fleet and the middle of the battlefield: they are
    // a stream on its way across, and that is where one is.
    //
    // Both halves of that are fixes. They used to be spread with one running
    // index across both sides at once, so with three squadrons each the first
    // three went to one corner of the chart and the last three to the other
    // and neither group was over its own fleet. And they used to sit four
    // hundred metres from the border, which is hard against the top and bottom
    // edges of the chart -- half a counter off the paper, and nothing a
    // commander could see at a glance or get a finger on.
    const airGap = clamp(this.half / 9, 700, 2400);
    for (const team of [0, 1]) {
      const air = this.tokens.filter((t) => t.kind === 'air' && t.team === team);
      const sign = team === 0 ? -1 : 1;
      air.forEach((t, i) => {
        t.x = (i - (air.length - 1) / 2) * airGap;
        t.z = sign * this.half * 0.55;
        t.heading = team === 0 ? 0 : Math.PI;
      });
    }
    for (const t of this.tokens) this.check(t);
  }

  /**
   * The nearest water with sea room for a hull of this size, starting from
   * where we wanted to put her. Walked outward in rings, the way the
   * simulation walks its own spawn line off a headland.
   *
   * On the water the battle is on, not a pond or the far side of an isthmus,
   * and clear of the hulls already `laid`, as long as there is room for that.
   */
  float(x, z, pad, cls = null, heading = 0, laid = []) {
    const edge = this.half - 200;
    const cx = clamp(x, -edge, edge);
    const cz = clamp(z, -edge, edge);
    // Afloat, keel and all, when the hull is known: the same test the server
    // puts her berth to, so a ship the chart lays out is never aground on it.
    const ok = (px, pz) => (cls ? afloatAt(this.world, cls, px, pz, heading)
      : !islandAt(this.world, px, pz, pad));
    const { mine } = mainWater(this.world);
    const apart = (gap) => (px, pz) => laid.every((o) => Math.hypot(o.x - px, o.z - pz) >= gap);
    const free = apart(400);
    if (ok(cx, cz) && mine(cx, cz) && free(cx, cz)) return { x: cx, z: cz };
    for (let r = pad; r <= Math.min(this.half, 1500); r += pad) {
      for (let a = 0; a < 16; a++) {
        const th = (a / 16) * Math.PI * 2;
        const nx = clamp(cx + Math.cos(th) * r, -edge, edge);
        const nz = clamp(cz + Math.sin(th) * r, -edge, edge);
        if (ok(nx, nz) && mine(nx, nz) && free(nx, nz)) return { x: nx, z: nz };
      }
    }
    // Further off than that, wherever it is.
    for (const gap of [400, 250, 150, 0]) {
      const clear = apart(gap);
      const at = nearestSea(this.world, cx, cz, (px, pz) => clear(px, pz) && ok(px, pz));
      if (at) return at;
    }
    return { x: cx, z: cz };
  }

  /**
   * How far inland a point is, in metres. Zero or less at sea.
   *
   * Exact for an invented island -- the rim is a closed shape and the distance
   * to it is arithmetic -- and off the collision mask for a real coastline,
   * which is one piece of land with no middle to measure from.
   */
  landDepth(x, z) {
    for (const i of this.world.islands || []) {
      const dx = x - i.x;
      const dz = z - i.z;
      const d = Math.hypot(dx, dz);
      if (d > (i.rmax || i.r)) continue;
      const R = islandRadius(i, Math.atan2(dx, dz));
      if (d < R) return R - d;
    }
    const m = shoreDistance(this.world, x, z);
    return m > 0 ? m : 0;
  }

  /**
   * Walk a point to the middle of the ground it is standing on.
   *
   * A battery dropped on the rim of an island is a token half in the water with
   * a finger-sized target on a phone, and the first thing a captain has to do
   * is drag it somewhere sensible. So it is put somewhere sensible: a few steps
   * of hill-climbing on how far inland it is, which walks it up to the fattest
   * part of whatever it is on and stops there.
   */
  inland(x, z) {
    let best = { x, z, d: this.landDepth(x, z) };
    let step = Math.max(90, this.half / 40);
    for (let pass = 0; pass < 22 && step > 25; pass++) {
      let moved = false;
      for (let a = 0; a < 8; a++) {
        const th = (a / 8) * Math.PI * 2;
        const nx = best.x + Math.cos(th) * step;
        const nz = best.z + Math.sin(th) * step;
        const d = this.landDepth(nx, nz);
        if (d > best.d) { best = { x: nx, z: nz, d }; moved = true; }
      }
      if (!moved) step *= 0.55;
    }
    return best;
  }

  /**
   * Ground worth putting a gun on.
   *
   * Two kinds of land answer here and they are found in different ways. A real
   * coastline is one piece and the question is where on it to build, so it is
   * walked on a grid and scored by how far inland each cell is. Invented
   * islands are small and far apart -- a grid coarse enough to cross the
   * battlefield steps clean over them -- so each one offers its own middle.
   *
   * Everything that comes out of here has been walked to the middle of its own
   * ground first, so a battery is never sited on a beach it has to be dragged
   * off before it can be aimed.
   */
  landSpots(want) {
    // A gun in the corner of the battlefield is off the side of the chart when
    // it opens, under its furniture, and a nuisance to get a finger on. So a
    // spot is ranked on how far inside the *visible* part of the field it is as
    // well as on how far inland: `homeBox` is what the screen can show at the
    // chart's own zoom, and ground within it is what a captain can reach
    // without doing anything first.
    //
    // Preferred, not required. An island field with land only in the corners is
    // still somewhere to put a gun, and being told there is nowhere at all
    // would be worse than a drag.
    const box = this.homeBox();
    const home = (x, z) => Math.min(
      box.x * 0.86 - Math.abs(x),
      box.z * 0.86 - Math.abs(z),
    );
    const rank = (o) => o.score + clamp(home(o.x, o.z), -this.half, this.half * 0.3) * 1.6;

    const out = [];
    for (const i of this.world.islands || []) {
      if (i.r < 110) continue;                     // a rock, not a gun position
      // The middle of an island is the middle of the island, which is also the
      // summit and the flattest ground on it.
      out.push({ x: i.x, z: i.z, score: Math.min(i.r, 1800) + 400, taken: false });
    }
    // The sea walls, which were built to put guns on: their walkway is level
    // and looks straight out to sea.
    for (const run of this.world.works?.walls || []) {
      for (let k = 6; k < run.pts.length - 6; k += 14) {
        out.push({ x: run.pts[k][0], z: run.pts[k][1], score: 2100, taken: false, wall: true });
      }
    }
    // And the ground itself, walked on a grid. Two hundred metres inland at
    // least: a cell on the beach is land the mask agrees is land and nowhere to
    // put a gun.
    {
      const step = Math.max(240, this.half / 26);
      for (let z = -this.half + step; z < this.half; z += step) {
        for (let x = -this.half + step; x < this.half; x += step) {
          const d = this.landDepth(x, z);
          if (d < 200) continue;
          out.push({ x, z, score: Math.min(d, 1800), taken: false });
        }
      }
    }
    out.sort((a, b) => rank(b) - rank(a));
    // Thinned, so the batteries are spread over the battlefield rather than
    // stacked in the middle of the largest island. If that leaves too few, the
    // rest are taken as they come: crowded is better than in the sea.
    const kept = [];
    const apart = this.half / 12;
    for (const s of out) {
      if (kept.length >= want) break;
      if (kept.some((k) => Math.hypot(k.x - s.x, k.z - s.z) < apart)) continue;
      kept.push(s);
    }
    for (const s of out) {
      if (kept.length >= want) break;
      if (!kept.includes(s)) kept.push(s);
    }
    // And each of them walked to the middle of its own ground -- but a gun on
    // a wall stays on the wall.
    for (const s of kept) {
      if (s.wall) continue;
      const mid = this.inland(s.x, s.z);
      s.x = mid.x;
      s.z = mid.z;
    }
    return kept;
  }

  /** Is this token somewhere it is allowed to be? */
  check(t) {
    const inside = Math.abs(t.x) < this.half - 200 && Math.abs(t.z) < this.half - 200;
    if (t.kind === 'ship') {
      // Sea room for her own length, so she is not sitting on a shoal. Islands
      // and the real shore are both land here -- a hull does not care which
      // kind of ground she is on when she is on it.
      // And water under her whole keel: a berth on an island's shelf that a
      // destroyer floats on is the bottom for a battleship.
      const cls = SHIP_CLASSES[t.classId];
      // Alongside a quay she is where a quay is built for her to be.
      t.ok = Number.isInteger(t.dock) || (inside && (cls ? afloatAt(this.world, cls, t.x, t.z, t.heading)
        : !islandAt(this.world, t.x, t.z, t.clearance)));
      t.shoal = inside && !t.ok && !islandAt(this.world, t.x, t.z, t.clearance);
    } else if (t.tank && t.craft) {
      // In a landing craft's well: wherever she is, it is.
      t.x = t.craft.x;
      t.z = t.craft.z;
      t.heading = t.craft.heading;
      t.ok = this.tokens.includes(t.craft) && tankRoom(SHIP_CLASSES[t.craft.classId], t.classId) > t.slot;
    } else if (t.kind === 'barracks') {
      // On dry ground a man can stand on, back from the water.
      t.ok = inside && dryLand(this.world, t.x, t.z);
    } else if (t.kind === 'air') {
      // Nothing under a bomber is wrong: she is four thousand feet over it.
      // All the chart asks of her is that she starts on the battlefield.
      t.ok = inside;
    } else {
      // Ashore, or on the town's paving or a sea wall's walkway -- which on a
      // real coast can stand right at the water's edge, closer in than the
      // land mask can tell.
      t.ok = inside && (!!islandAt(this.world, t.x, t.z, 0)
        || !!(this.world.works && siteOnWorks(this.world, t.x, t.z, BATTERIES[t.classId]?.span ?? 10)));
    }
    return t.ok;
  }

  /** What is stopping the sortie, or '' when nothing is. */
  blocker() {
    const bad = this.tokens.filter((t) => !t.ok);
    if (!bad.length) return '';
    const ship = bad.find((t) => t.kind === 'ship');
    if (ship) {
      return ship.shoal
        ? `${ship.name} is in water too shallow for her. Move her into deeper water.`
        : `${ship.name} is aground. Ships go on the water.`;
    }
    const hut = bad.find((t) => t.kind === 'barracks');
    if (hut) return `${hut.name} is not on dry land. Barracks go ashore.`;
    const air = bad.find((t) => t.kind === 'air');
    if (air) return `${air.name} is off the battlefield. Bring her inside it.`;
    if (bad[0].tank) return `${bad[0].name} has no ground under it. Put it ashore, or drop it on a landing craft that can carry it.`;
    return `${bad[0].name} has no ground under it. Batteries go ashore.`;
  }

  // ---------------------------------------------------------- projection --

  get size() {
    if (!this._size) {
      // A sensible box even with no canvas to measure, so the layout rules can
      // be exercised — and reasoned about — without a browser under them.
      this._size = {
        w: this.canvas?.clientWidth || 1200,
        h: this.canvas?.clientHeight || 800,
      };
    }
    return this._size;
  }

  /**
   * Metres to pixels at zoom 1: the battlefield covering the screen.
   *
   * The battlefield is square and a screen is not, so this is laid to the
   * *longer* side. There is then no chart table round the chart — the whole
   * viewport is sea a captain can put a ship on — at the cost of the short way
   * running off the top and bottom, or off the sides, until he zooms out.
   */
  get fitScale() {
    const { w, h } = this.size;
    return Math.max(1e-6, Math.max(w, h) / (this.half * 2));
  }

  /**
   * The zoom at which the whole battlefield is in frame, borders and all.
   *
   * Below 1 by exactly the screen's aspect: on a square screen there is nothing
   * to give up and it is 1, on a long one it is the ratio of the sides. This is
   * the floor for zooming out and what the fit key goes to.
   */
  get wholeZoom() {
    const { w, h } = this.size;
    return Math.min(1, Math.min(w, h) / Math.max(w, h));
  }

  get scale() { return this.fitScale * this.view.zoom; }

  toScreen(x, z) {
    const { w, h } = this.size;
    const s = this.scale;
    // North up and world -x to the right, the way the sea looks from overhead
    // (see CHART_X).
    return { x: w / 2 + CHART_X * (x - this.view.x) * s, y: h / 2 - (z - this.view.z) * s };
  }

  fromScreen(px, py) {
    const { w, h } = this.size;
    const s = this.scale;
    return { x: this.view.x + (CHART_X * (px - w / 2)) / s, z: this.view.z - (py - h / 2) / s };
  }

  /**
   * How big a token is drawn, in pixels.
   *
   * A hull is drawn to her own length once the chart is zoomed in far enough
   * for that to be bigger than the counter — which is the point of zooming in.
   * Below that she stays a counter, because a destroyer at forty thousand
   * yards to the inch is smaller than the ink.
   */
  bodyR(t) {
    if (t.kind === 'air') return BODY_R * 0.86;
    if (t.tank && t.craft) return BODY_R * 0.5;
    if (t.kind === 'barracks') return BODY_R * 0.8;
    if (t.kind !== 'ship') return BODY_R * 0.72;
    return clamp((t.length * this.scale) / 2, BODY_R, BODY_R * 3.2);
  }

  /** How far off the bow the peg you turn her by sits. */
  handleOut(t) { return this.bodyR(t) + 23; }

  // --------------------------------------------------------------- view --

  /**
   * Keep the battlefield within reach.
   *
   * Zoomed out far enough to see the whole of it there is nothing to pan to,
   * so the view is pinned to the middle. Zoomed in, the centre of the screen
   * may go as far as the border and no further — which lets a captain work
   * right into a corner without ever losing the field off the side.
   */
  clampView() {
    const { w, h } = this.size;
    const s = this.scale;
    const slackX = Math.max(0, this.half - w / (2 * s));
    const slackZ = Math.max(0, this.half - h / (2 * s));
    this.view.x = clamp(this.view.x, -slackX, slackX);
    this.view.z = clamp(this.view.z, -slackZ, slackZ);
  }

  /** Zoom about a point on the canvas, so what is under the finger stays put. */
  zoomAt(p, factor) {
    const before = this.fromScreen(p.x, p.y);
    this.view.zoom = clamp(this.view.zoom * factor, this.wholeZoom, MAX_ZOOM);
    const after = this.fromScreen(p.x, p.y);
    this.view.x += before.x - after.x;
    this.view.z += before.z - after.z;
    this.clampView();
    this.dirty = true;
  }

  /**
   * The zoom keys work about the middle of the screen, which is what a captain
   * expects while he is looking at something.
   *
   * If that leaves nothing of his on the screen the chart walks to the nearest
   * token instead. The fleets form up on two lines a long way either side of
   * the middle of the field, so zooming in on the centre lands in empty ocean
   * every time, and hunting for your own ships is no way to write an order of
   * battle. Scrolling and pinching are anchored on the finger and are left
   * alone: those go where they were aimed.
   */
  zoom(factor) {
    const { w, h } = this.size;
    this.zoomAt({ x: w / 2, y: h / 2 }, factor);
    if (!this.onScreen()) this.lookAt(this.nearestToken());
  }

  /** Is any token visible at all? */
  onScreen() {
    const { w, h } = this.size;
    return this.tokens.some((t) => {
      const p = this.toScreen(t.x, t.z);
      const r = this.bodyR(t) + 20;
      return p.x > -r && p.x < w + r && p.y > -r && p.y < h + r;
    });
  }

  /** Whatever is closest to where the chart is already looking. */
  nearestToken() {
    let best = null;
    let bestD = Infinity;
    for (const t of this.tokens) {
      const d = Math.hypot(t.x - this.view.x, t.z - this.view.z);
      if (d < bestD) { best = t; bestD = d; }
    }
    return best;
  }

  /** Put something in the middle of the screen. */
  lookAt(t) {
    if (!t) return;
    this.view.x = t.x;
    this.view.z = t.z;
    this.clampView();
    this.dirty = true;
  }

  /** Back to the whole battlefield, borders and all, centred. */
  fit() {
    this.view = { x: 0, z: 0, zoom: this.wholeZoom };
    this.dirty = true;
  }

  /**
   * How much of the battlefield is on the screen at the chart's own zoom,
   * measured in metres either side of the middle.
   *
   * The long axis is the whole field and the short one is however much of it
   * the screen's shape leaves room for. Everything laid out automatically is
   * kept inside this, so that opening the chart shows the captain his whole
   * order of battle without a single square of the screen going to waste.
   */
  homeBox() {
    const { w, h } = this.size;
    const s = this.fitScale;
    return {
      x: Math.min(this.half, w / (2 * s)),
      z: Math.min(this.half, h / (2 * s)),
    };
  }

  /**
   * The band of screen the chart has to itself, in pixels from the top.
   *
   * The heading and the row of buttons are drawn over the chart, so a token
   * behind either of them is a token a captain has to work around. Measured
   * rather than guessed: they are sized by the stylesheet and change with the
   * screen.
   */
  clearBand(span = null) {
    const { w, h } = this.size;
    const rect = (sel) => {
      const el = document.querySelector(sel);
      if (!el || el.hidden) return null;
      const r = el.getBoundingClientRect();
      return r.height > 2 ? r : null;
    };
    const head = rect('#screen-lay .deploy-head');
    const foot = rect('.lay-actions');
    const hint = rect('#lay-hint');
    // Only what lies across the chart counts. Given the column of screen the
    // fleets are actually going to stand in, a panel is charged for in full if
    // it reaches into that column and not at all if it does not: on a phone
    // held sideways the buttons run down the left-hand edge and the fleets form
    // up in the middle, and the two never meet. Without a column to go on, a
    // panel is charged at the fraction of the width it covers instead.
    const across = (r) => {
      if (!r) return 0;
      if (span) return r.right > span.x0 && r.left < span.x1 ? 1 : 0;
      return Math.min(1, r.width / w);
    };
    const top = head ? Math.min(h * 0.35, (head.bottom + 6) * across(head)) : 0;
    const under = Math.min(
      foot ? h - (h - foot.top) * across(foot) : h,
      hint ? h - (h - hint.top) * across(hint) : h,
    );
    const bottom = Math.max(h * 0.65, under - 6);
    return { top, bottom };
  }

  /**
   * The view the chart opens on: as much chart as the screen will take, with
   * the whole order of battle standing clear of the chart's own furniture.
   *
   * Zoom 1 is the battlefield covering the screen, so nothing of the table
   * shows — and the automatic layout keeps every gun inside what zoom 1 can
   * show. The fleets form up on the simulation's own two lines, which on a
   * screen that is much wider than it is tall can reach past the heading and
   * the buttons; only then does this give a little of the screen back, and only
   * as much as it has to. The fit key still opens out to the borders.
   */
  frameAll() {
    const { w, h } = this.size;
    if (!this.tokens.length) { this.view = { x: 0, z: 0, zoom: 1 }; this.dirty = true; return; }
    let x0 = Infinity; let x1 = -Infinity;
    let z0 = Infinity; let z1 = -Infinity;
    for (const t of this.tokens) {
      if (t.x < x0) x0 = t.x;
      if (t.x > x1) x1 = t.x;
      if (t.z < z0) z0 = t.z;
      if (t.z > z1) z1 = t.z;
    }
    // Room for the token itself, its name and a gun's arc, in metres.
    const pad = Math.max(700, this.half * 0.035);
    // What has to be on the screen is the tokens. The padding round them is
    // room for their names, and it is given up before a single square of the
    // chart is: zoom 1 is the battlefield covering the screen edge to edge with
    // none of the table showing, and the only thing worth coming down off it
    // for is a ship the captain would otherwise not be able to see at all.
    const bareX = Math.max(600, x1 - x0);
    const bareZ = Math.max(600, z1 - z0);
    const onScreen = Math.min(w / bareX, h / bareZ) / this.fitScale;
    const zoom = clamp(Math.min(onScreen, 1), this.wholeZoom, 1);
    const s = this.fitScale * zoom;
    // Where in the screen the order of battle stands. The heading and the
    // buttons are drawn over the chart, so the fleets are nudged clear of them
    // -- but only of the ones that actually lie over the column of screen the
    // fleets occupy, and only as far as the room left over allows. Standing a
    // ship off the bottom edge to dodge a heading in the far corner would be a
    // poor trade.
    const colHalf = Math.min(w, (bareX + pad * 2) * s) / 2;
    const band = this.clearBand({ x0: w / 2 - colHalf, x1: w / 2 + colHalf });
    const want = ((band.top + band.bottom) / 2 - h / 2) / s;
    const slack = Math.max(0, (h - (bareZ + pad * 2) * s) / 2) / s;
    this.view = {
      x: (x0 + x1) / 2,
      z: (z0 + z1) / 2 + clamp(want, -slack, slack),
      zoom,
    };
    this.clampView();
    this.dirty = true;
  }

  // ------------------------------------------------------------ pointers --

  bind() {
    const el = this.canvas;
    const at = (e) => {
      const r = el.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    };

    /** The token under the finger, and whether it was taken by body or handle. */
    const pick = (p) => {
      let best = null;
      let bestD = Infinity;
      // While a staged battle is being scripted the chart shows every ship
      // where the script has her, and that is where she is picked up.
      for (const t of this.director?.shown() || this.tokens) {
        const s = this.tokenScreen(t);
        const out = this.handleOut(t);
        const hx = s.x + Math.sin(CHART_X * t.heading) * out;
        const hy = s.y - Math.cos(CHART_X * t.heading) * out;
        const dh = Math.hypot(p.x - hx, p.y - hy);
        if (dh < HANDLE_R + 8 && dh < bestD) { best = { t, mode: 'turn' }; bestD = dh; }
        const db = Math.hypot(p.x - s.x, p.y - s.y);
        // Ties go to the one on top -- the last drawn -- so a counter lying
        // over another can always be picked back up.
        if (db < this.bodyR(t) + 8 && db <= bestD) { best = { t, mode: 'move' }; bestD = db; }
      }
      return best;
    };

    const down = (e) => {
      const p = at(e);
      this.flash = null;
      this.pointers.set(e.pointerId, p);
      // Two fingers is always a pinch, whatever the first one had hold of.
      if (this.pointers.size === 2) {
        this.pinch = this.spread();
        this.drag = null;
        return;
      }
      const hit = pick(p);
      // Scripting, a token is picked rather than moved, and the water is
      // panned -- or tapped, which is the script's (see `up`).
      if (this.director?.active) {
        if (hit && this.director.pick(hit.t)) { e.preventDefault(); return; }
        this.drag = { mode: 'pan', from: p, start: p };
        el.classList.add('panning');
        try { el.setPointerCapture(e.pointerId); } catch { /* not capturable */ }
        e.preventDefault();
        return;
      }
      // Putting a town or a wall down: a tap is where it goes, and a drag
      // still pans the chart.
      if (this.placing) {
        this.drag = { mode: 'pan', from: p, start: p, place: this.placing };
        el.classList.add('panning');
        try { el.setPointerCapture(e.pointerId); } catch { /* not capturable */ }
        e.preventDefault();
        return;
      }
      // A town, sized by its corners or picked up by anywhere inside it.
      const town = !hit ? this.onTownCorner(p) || this.onTown(p) : null;
      // Nothing under the finger: the chart itself is dragged instead.
      this.drag = hit || town || { mode: 'pan', from: p };
      // Where a tank was picked up from, to go back to if it is let go over a
      // landing craft that cannot take it.
      if (hit && hit.t.tank) hit.from = { x: hit.t.x, z: hit.t.z, craft: hit.t.craft, slot: hit.t.slot };
      // Where a barracks was pressed, to tell a tap from a drag.
      if (hit && hit.t.kind === 'barracks') hit.down = p;
      if (hit) {
        // The one being moved is drawn last, so it is on top of whatever it is
        // being dragged over.
        this.tokens.splice(this.tokens.indexOf(hit.t), 1);
        this.tokens.push(hit.t);
      }
      el.classList.toggle('panning', !hit && !town);
      try { el.setPointerCapture(e.pointerId); } catch { /* not capturable */ }
      this.dirty = true;
      e.preventDefault();
    };

    const move = (e) => {
      const prev = this.pointers.get(e.pointerId);
      if (!prev) return;
      const p = at(e);
      this.pointers.set(e.pointerId, p);

      if (this.pointers.size === 2 && this.pinch > 0) {
        const now = this.spread();
        this.zoomAt(this.midpoint(), now / Math.max(1, this.pinch));
        this.pinch = now;
        e.preventDefault();
        return;
      }
      if (!this.drag) return;
      if (this.drag.mode === 'size') {
        // Dragged out about its middle: the corner under the finger, and the
        // one across from it mirrored.
        const c = this.drag.plan.city;
        const w = this.fromScreen(p.x, p.y);
        const { u, v } = worldToCity(c, w.x, w.z);
        const W = clamp(Math.abs(u) * 2, TOWN_MIN_W, TOWN_MAX_W);
        const D = clamp(Math.abs(v) * 2, TOWN_MIN_D, TOWN_MAX_D);
        this.drag.size = { W, D };
        const yd = (m) => Math.round(m / 0.9144 / 10) * 10;
        this.hintOnce = `Let go for a town ${yd(W).toLocaleString('en-US')} by ${yd(D).toLocaleString('en-US')} yards.`;
      } else if (this.drag.mode === 'town') {
        const w = this.fromScreen(p.x, p.y);
        this.drag.at = { x: w.x - this.drag.dx, z: w.z - this.drag.dz };
        this.drag.shift = { x: w.x, z: w.z };
        this.hintOnce = `Let go to build the ${worksName(this.drag.plan.city).toLowerCase()} here.`;
      } else if (this.drag.mode === 'pan') {
        const s = this.scale;
        this.view.x -= (CHART_X * (p.x - prev.x)) / s;
        this.view.z += (p.y - prev.y) / s;
        this.clampView();
      } else if (this.drag.mode === 'move') {
        const t = this.drag.t;
        // Picked up off a quay or out of a hangar, it is not there any more.
        t.dock = null;
        t.base = null;
        // A tank picked up out of a landing craft is unloaded from her.
        if (t.tank && t.craft) t.craft = null;
        if (t.tank) {
          const c = this.craftUnder(p, t);
          this.hintOnce = c ? (c.slot >= 0 ? `Let go to load it into ${c.t.name}.`
            : `${c.t.name} cannot carry a ${t.name}.`) : null;
        }
        const w = this.fromScreen(p.x, p.y);
        t.x = clamp(w.x, -this.half + 150, this.half - 150);
        t.z = clamp(w.z, -this.half + 150, this.half - 150);
        this.check(t);
      } else {
        const t = this.drag.t;
        const s = this.toScreen(t.x, t.z);
        t.heading = Math.atan2(CHART_X * (p.x - s.x), s.y - p.y);
        this.check(t);
      }
      this.dirty = true;
      e.preventDefault();
    };

    const up = (e) => {
      // A tap on the water, not a drag across it: the script's.
      const d = this.drag;
      if (d && d.start && this.director?.active && this.pointers.size === 1) {
        const p = at(e);
        if (Math.hypot(p.x - d.start.x, p.y - d.start.y) < 7) this.director.tapSea(this.fromScreen(p.x, p.y));
      }
      if (d && d.place && this.pointers.size === 1) {
        const p = at(e);
        if (Math.hypot(p.x - d.start.x, p.y - d.start.y) < 7) {
          this.pointers.delete(e.pointerId);
          this.drag = null;
          el.classList.remove('panning');
          try { el.releasePointerCapture(e.pointerId); } catch { /* already gone */ }
          if (d.place === 'barracks') this.addBarracksAt(this.fromScreen(p.x, p.y));
          else this.setWorks(d.place, true, this.fromScreen(p.x, p.y));
          return;
        }
      }
      this.pointers.delete(e.pointerId);
      if (this.pointers.size < 2) this.pinch = 0;
      this.drag = null;
      // A barracks tapped rather than dragged changes sides; dragged, it is
      // kept where it was put.
      if (d && d.t && d.t.kind === 'barracks') {
        const p = at(e);
        if (d.mode === 'move' && d.down && Math.hypot(p.x - d.down.x, p.y - d.down.y) < 6 && !this.mp) this.flipBarracks(d.t);
        this.keepBarracks();
        this.worksUi();
      }
      // A tank let go over a landing craft of its own side is loaded into
      // her, if she can carry it and has room; over one that cannot, it
      // stays where it was dropped and the chart says why.
      if (d && d.mode === 'move' && d.t.tank) {
        const c = this.craftUnder(at(e), d.t);
        this.hintOnce = null;
        if (c && c.slot >= 0) {
          d.t.craft = c.t;
          d.t.slot = c.slot;
        } else if (c) {
          this.flash = `${c.t.name} cannot carry a ${d.t.name}${tankRoom(SHIP_CLASSES[c.t.classId], d.t.classId) ? ': her well is full' : ''}.`;
          // Back where it came from.
          if (d.from) {
            d.t.x = d.from.x;
            d.t.z = d.from.z;
            d.t.craft = d.from.craft;
            d.t.slot = d.from.slot;
          }
        }
        this.check(d.t);
      }
      if (d && d.mode === 'size') {
        this.hintOnce = null;
        if (d.size) this.resizeTown(d.plan.city, d.size.W, d.size.D);
      }
      if (d && d.mode === 'town') {
        this.hintOnce = null;
        const c = d.plan.city;
        const p = at(e);
        // An air base tapped rather than dragged goes over to the other side.
        // So does a town. In a multiplayer battle neither does: everything a
        // captain puts down there is his own side's.
        const tapped = d.down && Math.hypot(p.x - d.down.x, p.y - d.down.y) < 6;
        if ((c.kind === 'airbase' || !c.kind) && tapped && !this.mp) this.flipAirbase(c);
        else if (d.at) this.setWorks(kindOfSite(c), true, d.at, c.ask);
      }
      // A ship let go by a harbour's quay is taken alongside it, and a
      // bomber let go over her own side's air base is put in its hangars.
      if (d && d.mode === 'move' && (d.t.kind === 'ship' || d.t.kind === 'air')) this.linkToken(d.t);
      el.classList.remove('panning');
      try { el.releasePointerCapture(e.pointerId); } catch { /* already gone */ }
      this.dirty = true;
    };

    this.onWheel = (e) => {
      e.preventDefault();
      this.zoomAt(at(e), e.deltaY < 0 ? 1.18 : 1 / 1.18);
    };

    el.addEventListener('pointerdown', down);
    el.addEventListener('pointermove', move);
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
    el.addEventListener('wheel', this.onWheel, { passive: false });

    document.getElementById('lay-in')?.addEventListener('click', () => this.zoom(1.5));
    document.getElementById('lay-out')?.addEventListener('click', () => this.zoom(1 / 1.5));
    document.getElementById('lay-fit')?.addEventListener('click', () => this.fit());

    this.onKey = (e) => {
      if (!document.getElementById('screen-lay')?.classList.contains('active')) return;
      if (e.code === 'Equal' || e.code === 'NumpadAdd') this.zoom(1.5);
      else if (e.code === 'Minus' || e.code === 'NumpadSubtract') this.zoom(1 / 1.5);
      else if (e.code === 'Digit0' || e.code === 'Numpad0') this.fit();
    };
    window.addEventListener('keydown', this.onKey);

    document.getElementById('lay-city')?.addEventListener('click', () => this.startPlacing('city'));
    document.getElementById('lay-city-x')?.addEventListener('click', () => this.setWorks('city', false));
    document.getElementById('lay-walls')?.addEventListener('click', () => this.startPlacing('walls'));
    document.getElementById('lay-walls-x')?.addEventListener('click', () => this.setWorks('walls', false));
    document.getElementById('lay-airbase')?.addEventListener('click', () => this.startPlacing('airbase'));
    document.getElementById('lay-airbase-x')?.addEventListener('click', () => this.setWorks('airbase', false));
    document.getElementById('lay-harbor')?.addEventListener('click', () => this.startPlacing('harbor'));
    document.getElementById('lay-harbor-x')?.addEventListener('click', () => this.setWorks('harbor', false));
    document.getElementById('lay-barracks')?.addEventListener('click', () => this.startPlacing('barracks'));
    document.getElementById('lay-barracks-x')?.addEventListener('click', () => this.removeBarracks());
    const sideBtn = (id, team) => document.getElementById(id)?.addEventListener('click', () => {
      this.barracksSide = team;
      if (this.placing === 'barracks') {
        this.hintOnce = `Tap the chart on land for a${team ? 'n enemy' : 'n allied'} barracks: ${BARRACKS_MEN} soldiers.`;
      }
      this.worksUi();
      this.dirty = true;
      this.paint();
    });
    sideBtn('lay-barracks-ally', 0);
    sideBtn('lay-barracks-enemy', 1);
    if (this.backBtn) this.backBtn.onclick = () => this.onBack?.();
    if (this.autoBtn) {
      this.autoBtn.onclick = () => { this.auto(); this.dirty = true; this.paint(); };
    }
    if (this.goBtn) {
      this.goBtn.onclick = () => { if (!this.blocker()) this.onGo?.(this.result()); };
    }
    this.onResize = () => { this._size = null; this.clampView(); this.dirty = true; };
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

  // -------------------------------------------------------------- paint --

  update() {
    if (this.dirty) this.paint();
  }

  paint() {
    if (!this.canvas || !this.world) return;
    this.dirty = false;
    // Written before anything is drawn, because the scale bar is placed off the
    // hint's box and the hint is what has just changed. Reading it after would
    // put the bar where the words used to be -- and since the chart only
    // repaints when something moves, it would stay there.
    this.status();
    this._size = null;
    const { w, h } = this.size;
    if (!(w > 0) || !(h > 0)) { this.dirty = true; return; }
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    this.canvas.width = Math.round(w * dpr);
    this.canvas.height = Math.round(h * dpr);
    const ctx = this.canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);

    const s = this.scale;
    const half = this.half * s;
    const mid = this.toScreen(0, 0);
    const cx = mid.x;
    const cy = mid.y;

    // Off the chart: the table the chart is lying on. Everything outside the
    // battlefield's borders is drawn darker so that the borders read as the
    // edge of the water a captain is allowed to fight over, not as the edge of
    // the screen.
    // A chart table: dark wood under the sheet.
    ctx.fillStyle = '#1b150e';
    ctx.fillRect(0, 0, w, h);

    // The sea inside them.
    ctx.save();
    ctx.beginPath();
    ctx.rect(cx - half, cy - half, half * 2, half * 2);
    ctx.clip();
    // Inked the way the deployment chart is (see CHART in worldmap.js), a
    // shade deeper so the pegs and names laid on it stay clear.
    ctx.fillStyle = '#2b4349';
    ctx.fillRect(cx - half, cy - half, half * 2, half * 2);

    // The land, exactly as the simulation will raise it. Clipped to the
    // borders with the sea, so an island that straddles one is cut off at it.
    ctx.fillStyle = '#b39f72';
    ctx.strokeStyle = '#2e2214';
    ctx.lineWidth = 1;
    if (this.world.land?.length) {
      const path = new Path2D();
      for (const ring of this.world.land) {
        ring.forEach(([x, z], i) => {
          const p = this.toScreen(x, z);
          if (i === 0) path.moveTo(p.x, p.y); else path.lineTo(p.x, p.y);
        });
        path.closePath();
      }
      ctx.fill(path, 'evenodd');
      ctx.stroke(path);
    }
    for (const i of this.world.islands || []) {
      const p = this.toScreen(i.x, i.z);
      // Off the side of the screen entirely: nothing to draw, and at close
      // zoom on a big field that is most of them.
      const reach = i.r * 1.34 * s;
      if (p.x + reach < 0 || p.x - reach > w || p.y + reach < 0 || p.y - reach > h) continue;
      // The outline the simulation collides with, not a circle round it: a
      // battery is placed on this shape and has to be standing on the ground
      // the shells will find.
      const ring = islandRing(i);
      ctx.beginPath();
      ring.forEach(([x, z], k) => {
        const q = this.toScreen(x, z);
        if (k === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y);
      });
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    this.drawWorks(ctx, s);

    // A grid at a round number of metres, picked so the squares stay about a
    // finger apart however far the chart is zoomed in.
    const gridM = niceStep(150 / s);
    const x0 = Math.max(-this.half, this.view.x - w / (2 * s));
    const x1 = Math.min(this.half, this.view.x + w / (2 * s));
    const z0 = Math.max(-this.half, this.view.z - h / (2 * s));
    const z1 = Math.min(this.half, this.view.z + h / (2 * s));
    ctx.strokeStyle = 'rgba(214, 192, 140, 0.17)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    for (let g = Math.ceil(x0 / gridM) * gridM; g <= x1; g += gridM) {
      const px = cx + g * s;
      ctx.moveTo(px, cy - half); ctx.lineTo(px, cy + half);
    }
    for (let g = Math.ceil(z0 / gridM) * gridM; g <= z1; g += gridM) {
      const py = cy - g * s;
      ctx.moveTo(cx - half, py); ctx.lineTo(cx + half, py);
    }
    ctx.stroke();
    chartGrain(ctx, cx - half, cy - half, half * 2, half * 2);
    ctx.restore();

    // The border itself, over the top of everything inside it.
    ctx.strokeStyle = 'rgba(230, 207, 156, 0.55)';
    ctx.lineWidth = 2;
    ctx.strokeRect(cx - half, cy - half, half * 2, half * 2);

    // Whose end of the field is whose, so a captain knows which way is theirs.
    // Printed on the chart rather than pinned to the screen: they belong to the
    // battlefield and they move with it. Down the right-hand edge, clear of the
    // hint line that runs across the foot of the screen.
    ctx.font = '600 12px "National Park", "Arial Narrow", sans-serif';
    ctx.letterSpacing = '0.2em';
    ctx.textAlign = 'right';
    ctx.fillStyle = 'rgba(140, 194, 255, 0.6)';
    ctx.fillText('YOUR END', cx + half - 12, cy + half - 14);
    ctx.fillStyle = 'rgba(255, 169, 162, 0.6)';
    ctx.fillText('ENEMY END', cx + half - 12, cy - half + 22);
    ctx.letterSpacing = '0px';

    // Scripting, the tokens are drawn where the script has them at the moment
    // on the scrubber, with their courses under them and the cameras over.
    const shown = this.director?.shown() || this.tokens;
    this.director?.under(ctx);
    for (const t of shown) this.drawToken(ctx, t);
    this.drawNames(ctx, shown);
    this.director?.over(ctx);

    // The scale bar, because a plan without one says nothing about range. This
    // one belongs to the view rather than to the chart -- it says what the
    // current zoom is worth -- so it is pinned to the corner of the screen.
    const barM = niceStep(150 / s);
    const bw = barM * s;
    let bx = 18;
    // Kept above the hint line rather than at a fixed height off the foot: on a
    // phone that line runs to four rows and a bar underneath it lands in the
    // middle of the words.
    const hintTop = this.hint ? this.hint.getBoundingClientRect().top : h;
    const by = Math.max(40, Math.min(h - 96, hintTop - 18));
    // On a short screen it comes up beside the heading, never under it.
    const head = document.querySelector('.lay-screen .deploy-head')?.getBoundingClientRect();
    if (head && by < head.bottom + 8) bx = head.right + 14;
    ctx.strokeStyle = 'rgba(230, 207, 156, 0.75)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(bx, by); ctx.lineTo(bx + bw, by);
    ctx.moveTo(bx, by - 4); ctx.lineTo(bx, by + 4);
    ctx.moveTo(bx + bw, by - 4); ctx.lineTo(bx + bw, by + 4);
    ctx.stroke();
    ctx.fillStyle = 'rgba(230, 207, 156, 0.8)';
    ctx.textAlign = 'left';
    ctx.font = '11px "National Park", "Arial Narrow", sans-serif';
    ctx.fillText(`${Math.round(barM / 0.9144 / 100) * 100} yd`, bx + bw + 8, by + 4);
  }

  /**
   * The towns and the sea walls, as a chart shows them: the walls as a broad
   * grey line along the shore, each town's blocks tinted by what they are,
   * and -- zoomed in far enough to make them out -- every building on its
   * own footprint.
   */
  drawWorks(ctx, s) {
    const works = this.world.works;
    if (!works) return;
    const line = (pts) => {
      ctx.beginPath();
      pts.forEach(([x, z], k) => {
        const q = this.toScreen(x, z);
        if (k === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y);
      });
    };
    // The towns first and the walls over them: a town's waterfront block is
    // filled out to its edges, and drawn last it painted out the wall along it.
    for (const plan of this.plans || []) this.drawTown(ctx, s, plan);
    for (const run of works.walls) {
      line(run.pts);
      ctx.lineCap = 'butt';
      ctx.lineJoin = 'round';
      ctx.strokeStyle = 'rgba(30, 34, 38, 0.85)';
      ctx.lineWidth = Math.max(4, WALL_WIDTH * s + 2);
      ctx.stroke();
      ctx.strokeStyle = '#b9b4a6';
      ctx.lineWidth = Math.max(2.5, WALL_WIDTH * s);
      ctx.stroke();
    }
  }

  /** One town on the chart, and a ghost of it where it is being dragged. */
  drawTown(ctx, s, plan) {
    const c = plan.city;
    const quad = (u0, u1, v0, v1) => {
      ctx.beginPath();
      [[u0, v0], [u1, v0], [u1, v1], [u0, v1]].forEach(([u, v], k) => {
        const w = cityToWorld(c, u, v);
        const q = this.toScreen(w.x, w.z);
        if (k === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y);
      });
      ctx.closePath();
    };
    // The streets: the town's paving, wherever it is on dry land.
    ctx.fillStyle = 'rgba(58, 58, 54, 0.55)';
    for (const b of plan.blocks) {
      if (b.land <= 0.25) continue;
      quad(b.u0 - 6, b.u1 + 6, b.v0 - 6, b.v1 + 6);
      ctx.fill();
    }
    for (const b of plan.blocks) {
      if (b.land <= 0.25) continue;
      quad(b.u0, b.u1, b.v0, b.v1);
      ctx.fillStyle = BLOCK_INK[b.kind] || BLOCK_INK.res;
      ctx.globalAlpha = 0.5 + 0.5 * Math.min(1, b.land);
      ctx.fill();
      ctx.globalAlpha = 1;
    }
    // Buildings, once they are bigger than a pixel or two.
    if (s > 0.35) {
      ctx.fillStyle = 'rgba(28, 26, 24, 0.75)';
      for (const b of plan.buildings) {
        const sn = Math.sin(b.rot);
        const cs = Math.cos(b.rot);
        ctx.beginPath();
        [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([a, e], k) => {
          const x = b.x + cs * a * b.w / 2 + sn * e * b.d / 2;
          const z = b.z - sn * a * b.w / 2 + cs * e * b.d / 2;
          const q = this.toScreen(x, z);
          if (k === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y);
        });
        ctx.closePath();
        ctx.fill();
      }
    }
    // Its outline and its name, and a ghost of it where it is being dragged.
    ctx.strokeStyle = 'rgba(230, 207, 156, 0.7)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([5, 4]);
    quad(-plan.W / 2, plan.W / 2, -plan.D / 2, plan.D / 2);
    ctx.stroke();
    const d = this.drag;
    if (d && d.mode === 'town' && d.at && d.plan === plan) {
      const ask = this.works[listOfSite(c)][c.ask];
      const ox = d.at.x - (Number.isFinite(ask?.x) ? ask.x : c.x);
      const oz = d.at.z - (Number.isFinite(ask?.z) ? ask.z : c.z);
      ctx.beginPath();
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([a, e], k) => {
        const w = cityToWorld(c, a * plan.W / 2, e * plan.D / 2);
        const q = this.toScreen(w.x + ox, w.z + oz);
        if (k === 0) ctx.moveTo(q.x, q.y); else ctx.lineTo(q.x, q.y);
      });
      ctx.closePath();
      ctx.strokeStyle = 'rgba(255, 233, 180, 0.95)';
      ctx.stroke();
    }
    // The size it is being dragged out to.
    if (d && d.mode === 'size' && d.plan === plan && d.size) {
      quad(-d.size.W / 2, d.size.W / 2, -d.size.D / 2, d.size.D / 2);
      ctx.strokeStyle = 'rgba(255, 233, 180, 0.95)';
      ctx.stroke();
    }
    ctx.setLineDash([]);
    // A town's corners, to drag it bigger or smaller by -- the same way the
    // battlefield's own corners are dragged on the chart of the world.
    if (!c.kind && !this.director?.active) {
      for (const [a, e] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
        const sized = d && d.mode === 'size' && d.plan === plan && d.size;
        const w = cityToWorld(c, (a * (sized ? d.size.W : plan.W)) / 2, (e * (sized ? d.size.D : plan.D)) / 2);
        const q = this.toScreen(w.x, w.z);
        ctx.beginPath();
        ctx.arc(q.x, q.y, sized ? 7 : 5.5, 0, Math.PI * 2);
        ctx.fillStyle = sized ? 'rgba(255, 233, 180, 0.95)' : 'rgba(230, 207, 156, 0.85)';
        ctx.fill();
        ctx.strokeStyle = 'rgba(40, 34, 26, 0.9)';
        ctx.lineWidth = 1.5;
        ctx.stroke();
      }
    }
    const mid = this.toScreen(c.x, c.z);
    ctx.font = '600 12px "National Park", "Arial Narrow", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillStyle = 'rgba(255, 240, 210, 0.85)';
    const label = c.kind === 'airbase' ? `AIR BASE · ${c.side ? 'ENEMY' : 'ALLIED'}`
      : !c.kind ? `${worksName(c).toUpperCase()} · ${c.side ? 'ENEMY' : 'ALLIED'}` : worksName(c).toUpperCase();
    if (c.kind === 'airbase' || !c.kind) ctx.fillStyle = c.side ? 'rgba(255, 150, 130, 0.95)' : 'rgba(170, 210, 255, 0.95)';
    ctx.fillText(label, mid.x, mid.y - Math.max(10, (plan.D / 2) * s) - 6);
    // What is linked to it: the ships alongside, the bombers in its hangars.
    const n = this.tokens.filter((t) => (c.kind === 'harbor' ? t.dock : t.base) === c.index && Number.isInteger(c.index)).length;
    if (c.kind && n) {
      ctx.font = '11px "National Park", "Arial Narrow", sans-serif';
      ctx.fillText(c.kind === 'harbor' ? `${n} docked` : `${n} in hangars`, mid.x, mid.y - Math.max(10, (plan.D / 2) * s) + 8);
    }
  }

  drawToken(ctx, t) {
    if (t.tank && t.craft) this.check(t);
    const p = this.tokenScreen(t);
    const col = TEAM[t.team];
    // Her heading as the chart shows it: the same angle from north, turned the
    // way the chart's x runs.
    const sh = CHART_X * t.heading;
    const sin = Math.sin(sh);
    const cos = Math.cos(sh);
    const r = this.bodyR(t);
    const out = this.handleOut(t);

    // A gun's field of fire, so what it is pointed at means something. A
    // tank in a landing craft has none yet, and no peg: it goes where she goes.
    if (t.tank && t.craft) {
      ctx.strokeStyle = 'rgba(230, 207, 156, 0.7)';
      ctx.lineWidth = 1.2;
      const c = this.toScreen(t.craft.x, t.craft.z);
      ctx.beginPath();
      ctx.moveTo(c.x, c.y);
      ctx.lineTo(p.x, p.y);
      ctx.stroke();
    }
    if (t.kind === 'gun' && !(t.tank && t.craft)) {
      const half = ((t.traverse >= 360 ? 360 : t.traverse) / 2) * (Math.PI / 180);
      // Drawn to the gun's own range on the ground, not to a fixed number of
      // pixels. It used to be four and a half counter-widths whatever the
      // chart was showing, which meant the wedge was a different distance every
      // time the captain zoomed -- a picture of the range that changed while he
      // watched, and told him nothing about how far the gun would actually
      // shoot. In metres it is the same stretch of sea at every zoom.
      const reach = Math.max(r * 1.6, (t.range || 12000) * this.scale);
      // Canvas angles run from +x and clockwise on a y-down canvas, and the
      // heading runs from +z and clockwise on the chart, so the two differ by a
      // quarter turn.
      const a0 = sh - half - Math.PI / 2;
      const a1 = sh + half - Math.PI / 2;
      ctx.strokeStyle = t.ok ? col.dim : 'rgba(226, 86, 79, 0.55)';
      if (t.traverse >= 360) {
        // A mounting that points anywhere has nothing to say about bearing, so
        // all it draws is how far it shoots: a ring, not a disc. Filling in the
        // whole circle at the gun's real range put a wash over half the chart
        // and hid the sea the captain was trying to read.
        ctx.lineWidth = 1.2;
        ctx.globalAlpha = 0.6;
        ctx.beginPath();
        ctx.arc(p.x, p.y, reach, 0, Math.PI * 2);
        ctx.stroke();
      } else {
        // A limited mounting has a bearing worth showing, so the wedge is
        // filled -- faintly, because there may be a dozen of them.
        ctx.beginPath();
        ctx.moveTo(p.x, p.y);
        ctx.arc(p.x, p.y, reach, a0, a1);
        ctx.closePath();
        ctx.fillStyle = t.ok ? col.dim : 'rgba(226, 86, 79, 0.32)';
        ctx.globalAlpha = 0.16;
        ctx.fill();
        ctx.globalAlpha = 0.6;
        ctx.lineWidth = 1.2;
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }

    // The handle it is turned by, and the shaft joining it to the body. Not
    // while the chart is a script: nothing is turned by hand there.
    if (!t.noHandle && !(t.tank && t.craft)) {
      const hx = p.x + sin * out;
      const hy = p.y - cos * out;
      ctx.strokeStyle = 'rgba(230, 207, 156, 0.55)';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(p.x + sin * r, p.y - cos * r);
      ctx.lineTo(hx, hy);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(hx, hy, HANDLE_R * 0.55, 0, Math.PI * 2);
      ctx.fillStyle = '#e6cf9c';
      ctx.fill();
    }

    // The body. A ship the script has already sunk is drawn as a ghost.
    ctx.save();
    if (t.gone) ctx.globalAlpha = 0.3;
    ctx.translate(p.x, p.y);
    // Screen y runs down while z runs up, and screen x runs the way CHART_X
    // says, so the heading goes on the canvas as the chart shows it.
    ctx.rotate(sh);
    ctx.beginPath();
    if (t.kind === 'ship') {
      // A hull: pointed at the bow, square at the transom, and about as fine
      // as the real one -- her beam is roughly a seventh of her length.
      const beam = r * 0.36;
      ctx.moveTo(0, -r);
      ctx.lineTo(beam, -r * 0.45);
      ctx.lineTo(beam * 0.92, r * 0.88);
      ctx.lineTo(-beam * 0.92, r * 0.88);
      ctx.lineTo(-beam, -r * 0.45);
      ctx.closePath();
    } else if (t.kind === 'air') {
      // A bomber, from above: a long wing, a slim body and a tailplane. Drawn
      // rather than a circle with a letter in it, because a commander reading
      // a chart with three kinds of counter on it should be able to tell them
      // apart at a glance and without a key.
      const sp = r * 1.35;
      ctx.moveTo(0, -r * 0.95);                       // nose
      ctx.lineTo(r * 0.17, -r * 0.30);
      ctx.lineTo(sp, r * 0.02);                       // starboard tip
      ctx.lineTo(sp * 0.94, r * 0.26);
      ctx.lineTo(r * 0.17, r * 0.24);
      ctx.lineTo(r * 0.15, r * 0.62);
      ctx.lineTo(r * 0.62, r * 0.80);                 // tailplane
      ctx.lineTo(r * 0.60, r * 0.98);
      ctx.lineTo(-r * 0.60, r * 0.98);
      ctx.lineTo(-r * 0.62, r * 0.80);
      ctx.lineTo(-r * 0.15, r * 0.62);
      ctx.lineTo(-r * 0.17, r * 0.24);
      ctx.lineTo(-sp * 0.94, r * 0.26);
      ctx.lineTo(-sp, r * 0.02);
      ctx.lineTo(-r * 0.17, -r * 0.30);
      ctx.closePath();
    } else if (t.kind === 'barracks') {
      // A barracks: a Quonset hut seen end on, its door to the front.
      ctx.moveTo(-r * 0.9, r * 0.7);
      ctx.lineTo(-r * 0.9, -r * 0.05);
      ctx.arc(0, -r * 0.05, r * 0.9, Math.PI, 0);
      ctx.lineTo(r * 0.9, r * 0.7);
      ctx.closePath();
    } else if (t.tank) {
      // A tank: a square hull with its gun out over the front.
      ctx.rect(-r * 0.75, -r * 0.9, r * 1.5, r * 1.8);
    } else {
      // A gun: a drum with a barrel out of it.
      ctx.arc(0, 0, r, 0, Math.PI * 2);
    }
    ctx.fillStyle = t.ok ? col.fill : BAD;
    ctx.fill();
    ctx.lineWidth = t.mine ? 2.4 : 1.4;
    ctx.strokeStyle = t.ok ? col.line : '#ffd9d6';
    ctx.stroke();
    if (t.kind === 'gun') {
      ctx.beginPath();
      ctx.moveTo(0, -r * 0.7);
      ctx.lineTo(0, -r * 1.75);
      ctx.lineWidth = 4;
      ctx.stroke();
    }
    ctx.restore();
  }

  /**
   * The names, in a pass of their own so that a label can be dropped when it
   * would land on one already written. A squadron in line abreast puts three
   * hulls inside a centimetre of chart, and three names on top of each other
   * say less than one name does.
   *
   * Walked from the top of the pile down, so whatever was last picked up keeps
   * its name whoever else it has been dragged over.
   */
  drawNames(ctx, tokens = this.tokens) {
    ctx.font = '600 10px "National Park", "Arial Narrow", sans-serif';
    ctx.textAlign = 'center';
    const taken = [];
    const clear = (x, y) => !taken.some((s) => Math.abs(s.x - x) < 52 && Math.abs(s.y - y) < 11);
    for (let i = tokens.length - 1; i >= 0; i--) {
      const t = tokens[i];
      const p = this.tokenScreen(t);
      // Under the token, unless the token is pointed that way -- a hull steering
      // down the chart has her peg where her name would go, so the name goes
      // over her head instead.
      const r = this.bodyR(t);
      const over = Math.cos(t.heading) < 0;
      const base = over ? p.y - r - 9 : p.y + r + 13;
      const away = over ? -11 : 11;
      // A line further off, then two, before the name is given up: a division
      // in line abreast then reads as a stepped column rather than one blot.
      let y = base;
      let room = clear(p.x, y);
      for (let step = 1; !room && step <= 2; step++) {
        y = base + step * away;
        room = clear(p.x, y);
      }
      // Off the side of the screen: nothing to write.
      if (!room || p.x < -80 || p.x > this.size.w + 80 || y < 0 || y > this.size.h) continue;
      taken.push({ x: p.x, y });
      ctx.fillStyle = t.ok ? 'rgba(240, 232, 214, 0.9)' : '#ffd9d6';
      const label = t.tank && t.craft ? `${short(t.name, 14)} · in ${short(t.craft.name, 18)}`
        : t.kind === 'gun' && t.range
        // The gun's range, in the yards the rest of the chart is measured in.
        // A figure, not a picture of one: it says the same thing whatever the
        // chart is zoomed to.
        ? `${short(t.name, 18)} · ${Math.round(t.range / 0.9144 / 100) * 100} yd`
        : short(t.name, 20);
      ctx.fillText(label, p.x, y);
    }
  }

  /**
   * The layout, in the shape the battle request carries it.
   *
   * The ship berths are read by the server and the fleets start on them. The
   * battery berths go with them, but nothing on the other end reads those yet:
   * the simulation has no shore-battery entity, so a coast gun is chosen,
   * counted and sited here and takes no part in the fighting.
   */
  /**
   * One side's guns and tanks, each at its place in the briefing's list --
   * so a battery left off the chart in open sea does not move every tank
   * after it onto the wrong berth -- and a loaded tank with the hull it is
   * in (her place in her fleet, as the chart numbers it) and its slot.
   */
  gunBerths(team) {
    const out = [];
    for (const t of this.tokens) {
      if (t.kind !== 'gun' || t.team !== team) continue;
      out[t.index] = {
        x: Math.round(t.x), z: Math.round(t.z),
        h: Math.round(t.heading * 1000) / 1000,
        ...(t.tank && t.craft ? { c: t.craft.index, s: t.slot } : {}),
      };
    }
    for (let i = 0; i < out.length; i++) if (!out[i]) out[i] = null;
    return out;
  }

  /**
   * One multiplayer captain's own side, off the board: his berths alone, in
   * the shape server/mp.js takes. A quay or a hangar he docked something at
   * is named by which of *his* harbours or air bases it is (`dk`, `bk`), not
   * by its number among the works on his board -- the battle raises
   * everybody's works together, and the numbers are different there.
   */
  mpResult() {
    const r = this.result();
    const T = this.side || 0;
    const cities = this.world?.works?.cities || [];
    const link = (b) => {
      if (!b) return b;
      const out = { ...b };
      delete out.d; delete out.b;
      if (Number.isInteger(b.d) && cities[b.d]?.kind === 'harbor') out.dk = cities[b.d].ask;
      if (Number.isInteger(b.b) && cities[b.b]?.kind === 'airbase') { out.bk = cities[b.b].ask; out.k = b.k; }
      return out;
    };
    return {
      allies: (T ? r.enemies : r.allies).map(link),
      allyGuns: T ? r.enemyGuns : r.allyGuns,
      allyBombers: (T ? r.enemyBombers : r.allyBombers).map(link),
      barracks: r.barracks.filter((b) => (b.side === 'enemy' ? 1 : 0) === T),
      works: r.works,
    };
  }

  result() {
    const pick = (kind, team) => this.tokens
      .filter((t) => t.kind === kind && t.team === team)
      .sort((a, b) => a.index - b.index)
      .map((t) => ({
        x: Math.round(t.x), z: Math.round(t.z),
        h: Math.round(t.heading * 1000) / 1000,
        // Alongside which harbour's quay, or in which air base's hangars: the
        // site's number among the works, which the server raises the same.
        ...(Number.isInteger(t.dock) ? { d: t.dock } : {}),
        ...(Number.isInteger(t.base) ? { b: t.base, k: t.slot || 0 } : {}),
      }));
    return {
      allies: pick('ship', 0),
      enemies: pick('ship', 1),
      allyGuns: this.gunBerths(0),
      enemyGuns: this.gunBerths(1),
      allyBombers: pick('air', 0),
      enemyBombers: pick('air', 1),
      // The barracks, and whose: fifty men out of each. See infantry.js.
      barracks: this.tokens.filter((t) => t.kind === 'barracks').map((t) => ({
        x: Math.round(t.x), z: Math.round(t.z), h: Math.round(t.heading * 1000) / 1000,
        side: t.team === 0 ? 'ally' : 'enemy',
      })),
      // The town and the walls, by their seeds: the server raises the same
      // ones off the same numbers.
      works: this.world?.works ? {
        cities: this.works.cities.slice(),
        walls: this.works.walls.slice(),
        airbases: this.works.airbases.slice(),
        harbors: this.works.harbors.slice(),
      } : null,
    };
  }
}
