// The damage board: her own ship, stood in the air over the panel, with the
// sea in her, the fires in her and the holes they came through drawn on her.
//
// It is the one place the state of the ship is read now that there is no bar to
// read it off. A hull is not a number that runs down -- she is compartments,
// and what a damage control officer wants to know is which of them are open to
// the sea, where the water is getting in, how far up it has come, and what is
// burning.
//
// Everything on it is drawn on her own shape. There used to be a row of
// coloured boxes standing inside the hull, one per compartment, each the full
// beam and a constant depth, and the colour of her damage was the colour of
// those boxes -- so a hit forward lit a slab that had nothing whatever to do
// with the shape of her bow, and the water in her was a rectangle in a ship.
// Her plating is welded one buffer per compartment (see interior.js), so the
// compartment that has been hit is shown by colouring the plating that is
// actually there; and her lines can be measured off those same buffers, so the
// water in her is the shape of the inside of the ship.

import * as THREE from '../../../vendor/three.module.js';
import { BoardRenderer } from './boardgl.js';
import { buildShip } from './ships.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { SECTIONS, freeboardOf } from '../../../shared/sim.js';
import { compartmentsOf, roomsOf } from '../../../shared/bulkheads.js';
import { ROW, LOG_CAP, HIT_KINDS } from '../../../shared/hitlog.js';
import { meshSection } from './interior.js';

// Sound, hurt, gone. Read straight off the compartment, so the board says the
// same thing the simulation does.
const SOUND = new THREE.Color(0x58c8e8);
const HURT = new THREE.Color(0xe2c14f);
const GONE = new THREE.Color(0xe2564f);
// Anything of hers that is not a length of hull -- her masts, her boats, the
// insides she is drawn with -- has no compartment to take a colour from.
const NEUTRAL = new THREE.Color(0x2f6d84);
// A compartment the sea has got into, and how a room drawn inside her goes as
// the water comes up over it.
const FLOODED = new THREE.Color(0x1b5fc4);

// How finely her lines are measured for the water: stations along her, levels
// up her side. Enough that the sea in her narrows into her bow and follows her
// bilge; few enough that the whole grid is a few thousand samples taken once,
// when the board is built.
const STATIONS = 64;
const LEVELS = 12;

/**
 * What the hit did, in one word, from the simulation's own name for it.
 *
 * `none` is a round that struck her and did not get in; `dent` opened her
 * plating without defeating her armour; `pen` got in. See resolveShellHit,
 * and hitlog.js for every kind there is.
 */
export const MARK_KIND = {
  shatter: 'none', ricochet: 'none', splash: 'none', dud: 'none', glance: 'none', strafe: 'none', scrape: 'none', wave: 'none',
  he: 'dent', bombTop: 'dent', rocket: 'dent', depth: 'dent',
  pen: 'pen', citadel: 'pen', overpen: 'pen', torpedo: 'pen',
  bomb: 'pen', bombGun: 'pen', magazine: 'pen', cook: 'pen',
  missile: 'pen', crash: 'pen', ram: 'pen', ground: 'pen', nuke: 'pen', monster: 'pen',
};

/** What colour each of those is drawn in. */
export const MARK_COLOUR = { none: 0xffffff, dent: 0xffa03a, pen: 0xff3a2a };

/** The middle of the ring round a hole. */
const DOT = new THREE.Color(0xfff3d6);

/** How far round the place her plating is lit, in metres. */
const TORE = {
  citadel: 5, torpedo: 7, bomb: 4.5, bombGun: 3.5, magazine: 9, cook: 4, overpen: 2.4, he: 2.2,
  missile: 5, crash: 3.5, ram: 5, ground: 5, depth: 3, rocket: 1.8, bombTop: 2.2, monster: 3.5, nuke: 0,
};

/** The most spaces any ship is divided into, for the shaders' lists (a test counts them). */
export const CELLS_MAX = 26;

/** A sound bulkhead, one strained and weeping, and one the sea walks through. */
const HEAD_SOUND = new THREE.Color(0x7fd4ec);
const HEAD_WEEPS = new THREE.Color(0xffc04a);
const HEAD_OPEN = new THREE.Color(0xff4a3a);
/** Hurt past this a bulkhead is open (BULKHEAD_OPENS in sim.js). */
const HEAD_GONE = 0.35;

/** Sound, damaged, barely in action, finished. */
const MOUNT_COLOUR = [0xffffff, 0xffe14a, 0xff8a2a, 0xff3a2a];

export class DamageBoard {
  /**
   * `plain` builds the hologram and nothing else: her shape, turnable, with
   * no water, no fires and no flow on her. That is what the arsenal panel
   * wants -- a ship to point at, not a damage board -- and it is the same
   * hull, the same lighting and the same drag-to-turn, so the two panels look
   * like two views of one ship rather than two different toys.
   */
  constructor(canvas, classId, { plain = false } = {}) {
    this.plain = plain;
    this.canvas = canvas;
    // One context shared by every board: see boardgl.js.
    this.renderer = new BoardRenderer(canvas);
    this.renderer.setClearColor(0x000000, 0);
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(34, 1.9, 1, 4000);
    this.scene.add(new THREE.HemisphereLight(0x9fd8ee, 0x0b1a24, 1.5));
    const key = new THREE.DirectionalLight(0xbfe8ff, 0.9);
    key.position.set(-0.4, 1, 0.6);
    this.scene.add(key);
    // How she is stood: turned about her mast, and tipped so you are looking
    // down on her. She turns herself until somebody takes hold of her, and
    // from then on she is theirs.
    this.spin = 0.6;
    this.tilt = 0.34;
    this.zoom = 1;
    this.held = false;
    this.time = 0;
    // What every hologram material on her reads: the clock, the scan running
    // along her, and the rig's own frame, so a band down her length stays on
    // her length however she is turned.
    this.U = {
      time: { value: 0 }, scan: { value: 0 }, span: { value: 4 },
      rigInv: { value: new THREE.Matrix4() },
      // How high the sea stands in each of her spaces, and where each begins,
      // bow to stern.
      cellZ: { value: new Float32Array(CELLS_MAX).fill(-1e6) },
      cellY: { value: new Float32Array(CELLS_MAX).fill(-1e4) },
    };
    this.grabbed(canvas);
    this.build(classId);
  }

  /**
   * Take hold of her and turn her.
   *
   * A damage board you cannot turn is a picture of one side of a ship, and
   * the side you want is always the other one -- a hole in her starboard
   * quarter is behind the drawing. Drag to swing her round and to tip her over
   * so you can look down into her or up at her keel; pinch, or roll the wheel,
   * to come in closer. She stops turning herself the moment she is touched.
   */
  grabbed(canvas) {
    let last = null;
    let pinch = 0;
    // Where a touch went down and how far it has been dragged since. A drag
    // turns the ship; a tap that never became a drag is somebody pointing at
    // one of the mountings on her, and those are two different things done
    // with the same finger.
    let down = null;
    let moved = 0;
    const pts = new Map();
    // The panel scrolls and the chart pans; neither should happen because
    // somebody dragged the ship.
    canvas.style.touchAction = 'none';

    const turn = (dx, dy) => {
      this.held = true;
      this.spin -= dx * 0.011;
      // Not over the top: she tips from looking up at her keel to looking
      // straight down on her deck and stops there, because past either end
      // the drag reverses and it feels broken.
      this.tilt = Math.max(-0.6, Math.min(1.45, this.tilt + dy * 0.009));
    };
    const gap = () => {
      const [a, b] = [...pts.values()];
      return Math.hypot(a.x - b.x, a.y - b.y);
    };

    canvas.addEventListener('pointerdown', (e) => {
      // Capture is a convenience, not a requirement: a pointer id the browser
      // does not recognise as active throws, and losing the board to a stray
      // event is worse than losing the capture.
      try { canvas.setPointerCapture?.(e.pointerId); } catch { /* no capture */ }
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      last = { x: e.clientX, y: e.clientY };
      down = { x: e.clientX, y: e.clientY };
      moved = 0;
      if (pts.size === 2) pinch = gap();
      e.preventDefault();
    });
    canvas.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) return;
      const was = pts.get(e.pointerId);
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pts.size === 2) {
        // Two fingers: the gap between them is the zoom, and what is left of
        // the movement still turns her.
        const d = gap();
        if (pinch > 8 && d > 8) {
          this.zoom = Math.max(0.45, Math.min(3.2, this.zoom * (d / pinch)));
          pinch = d;
        }
        return;
      }
      turn(e.clientX - was.x, e.clientY - was.y);
      if (down) moved = Math.max(moved, Math.hypot(e.clientX - down.x, e.clientY - down.y));
      last = { x: e.clientX, y: e.clientY };
      e.preventDefault();
    });
    const up = (e) => {
      // A tap, not a drag: whoever it was is pointing at a mounting.
      if (down && moved < 6 && this.onMountPick) {
        const hit = this.mountAt(e.clientX, e.clientY);
        if (hit >= 0) this.onMountPick(hit);
      } else if (down && moved < 6 && this.onHitPick && e.type === 'pointerup') {
        const id = this.hitAt(e.clientX, e.clientY);
        this.select(id);
        this.onHitPick(id);
      }
      down = null;
      pts.delete(e.pointerId);
      if (pts.size < 2) pinch = 0;
      if (!pts.size) last = null;
    };
    canvas.addEventListener('pointerup', up);
    canvas.addEventListener('pointercancel', up);
    canvas.addEventListener('pointerleave', up);
    canvas.addEventListener('wheel', (e) => {
      this.zoom = Math.max(0.45, Math.min(3.2, this.zoom * Math.pow(1.12, -Math.sign(e.deltaY))));
      e.preventDefault();
    }, { passive: false });
    // Back to where she started: turning herself, on the beam, at full length.
    canvas.addEventListener('dblclick', () => {
      this.held = false;
      this.tilt = 0.34;
      this.zoom = 1;
    });
  }

  /**
   * Stand a hull on the board.
   *
   * Called again when the board is asked to show somebody else's ship -- a
   * captain watching another ship from her own bridge reads her condition,
   * and reading a Fletcher's compartments off a drawing of an Iowa is worse
   * than useless. Only the model is rebuilt; the renderer and the canvas it
   * is drawing into are kept, because a WebGL context is not a thing to throw
   * away and make again every time somebody taps the chart.
   */
  build(classId) {
    if (this.classId === classId) return;
    this.classId = classId;
    if (this.rig) {
      this.scene.remove(this.rig);
      this.rig.traverse((o) => {
        if (o.isMesh) { o.geometry?.dispose?.(); }
      });
    }

    const cls = SHIP_CLASSES[classId];
    this.cells = compartmentsOf(cls);
    this.len = cls.hull.length;
    this.beam = cls.hull.beam;
    this.draft = cls.hull.draft;

    this.rig = new THREE.Group();
    this.scene.add(this.rig);
    const built = buildShip(classId);
    this.hull = built.group;
    // Her lines, measured off the buffers she is drawn with, before she is put
    // in the rig -- once the rig is turning, a mesh's world matrix carries the
    // turn with it and every reading comes out somewhere else.
    this.hull.updateMatrixWorld(true);
    this.lines = measureLines(this.hull);
    // Her main deck: how much of her stands out of the water, worked out the
    // way the simulation works it out, so the board and the ship agree. It is
    // where her fires burn and where her upperworks begin; the water in her
    // has nothing to do with it and is measured off her keel and her waterline
    // instead.
    this.deck = freeboardOf(cls);

    // Her own model, drawn as a hologram: her shape in outline, lit from
    // within rather than by the sun. It is the ship, not a diagram of one --
    // and the compartment a piece of her belongs to is what colours it, so her
    // condition is drawn on her plating instead of on a box standing inside
    // her.
    this.painted = [];
    const deck = this.deck;
    // Glass, and only one thickness of it: her depth is laid down first and
    // then the nearest of her plating drawn over that, thin, brightest at its
    // edges. Whatever is inside her is drawn before either, so her bulkheads
    // and the sea in her are seen through her side. Drawn as a wire frame she
    // was a solid slug of colour at this size -- her models are hundreds of
    // thousands of plates -- and nothing inside her could be made out.
    const depthOnly = new THREE.MeshBasicMaterial({
      colorWrite: false, transparent: true, side: THREE.DoubleSide,
      polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1,
    });
    const firsts = [];
    this.hull.traverse((o) => {
      // Not her lamps' beams, nor the ring round her on the plot.
      if (o.userData.marker || o.userData.lamp !== undefined) { o.visible = false; return; }
      if (!o.isMesh) return;
      // Her insides are drawn as her bulkheads and her rooms instead.
      if (o.userData.mergeKey && o.userData.mergeKey.startsWith('in')) { o.visible = false; return; }
      const mat = new THREE.MeshBasicMaterial({
        color: NEUTRAL, transparent: true, opacity: 0.5, side: THREE.DoubleSide,
      });
      o.material = mat;
      o.renderOrder = 1;
      holoize(mat, this.U, true);
      firsts.push(o);
      let k = meshSection(o);
      if (k) {
        // Her upperworks are welded into whichever length of hull they stand
        // over, because that is where they are; but a bridge tower is not part
        // of the compartment under it, and a captain reading the board wants
        // to see the upperworks light up when the upperworks are hit. So
        // anything standing clear above her main deck takes its colour from
        // the superstructure instead of from the deck it is bolted to.
        o.geometry.computeBoundingBox();
        const mid = o.geometry.boundingBox.getCenter(new THREE.Vector3());
        o.localToWorld(mid);
        if (mid.y > deck + 1.5) k = 'works';
        this.painted.push({ mat, k });
      }
    });
    for (const o of firsts) {
      const d = o.clone(false);
      d.material = depthOnly;
      d.renderOrder = 0;
      o.parent.add(d);
    }
    // Where each of her spaces begins, for the shaders that tint her plating
    // where there is sea behind it.
    this.U.cellZ.value.fill(-1e6);
    this.U.cellY.value.fill(-1e4);
    this.cells.cells.slice(0, CELLS_MAX - 1).forEach((c, i) => { this.U.cellZ.value[i] = i === this.cells.cells.length - 1 ? -1e5 : c.z0; });
    // The arsenal's hologram never shows a hole, so it does not pay for this.
    this.plateBins = null;
    if (!this.plain) this.indexPlating();
    this.rig.add(this.hull);

    this.parts = {};
    for (const sec of SECTIONS) {
      if (sec.from === null) continue;
      const half = this.len / 2;
      this.parts[sec.k] = { z0: Math.max(-1, sec.from) * half, z1: Math.min(1, sec.to) * half };
    }
    // Every bulkhead she has, where it stands, from her keel up to her deck
    // and cut to her own section there: what holds the sea in the space it
    // got into. Coloured by the state it is in (see setBulkheads).
    this.buildBulkheads();

    // A plain hologram stops here: the rest of this is damage, and the
    // arsenal panel is not about damage.
    this.water = {};
    this.fires = {};
    this.flow = {};
    if (this.plain) {
      this.mounts = new THREE.Group();
      this.rig.add(this.mounts);
      this.frame(this.len);
      return;
    }

    // The sea in her: one body to each of her watertight spaces, cut to the
    // inside of the ship at that station, standing in the bottom of her and
    // rising as the space floods. The meshes are made as the sea gets in.
    this.cellWater = this.cells.cells.map((c) => ({ z0: c.z0, z1: c.z1, f: 0, y: null, body: null, top: null }));
    for (const sec of SECTIONS) if (sec.from !== null) this.water[sec.k] = { ...this.parts[sec.k], level: 0 };

    // Where she is burning. A fire is in a compartment, so it is drawn
    // standing on the length of deck that compartment is: tongues of flame
    // that grow with it and never stand still, smoke going up off them, and
    // -- once it has got down into her -- embers glowing inside her hull, as
    // deep as the fire has gone. A fire put out but still hot is the smoke
    // and a dull glow and no flame.
    this.fires = {};
    const flameMat = flameMaterial(this.U);
    const flameGeo = new THREE.ConeGeometry(this.beam * 0.075, this.beam * 0.34, 7, 1, true);
    flameGeo.translate(0, this.beam * 0.17, 0);
    const emberGeo = new THREE.IcosahedronGeometry(this.beam * 0.07, 0);
    const smokeGeo = new THREE.IcosahedronGeometry(this.beam * 0.09, 1);
    for (const sec of SECTIONS) {
      const g = new THREE.Group();
      g.visible = false;
      const mid = sec.from === null ? this.len * 0.03
        : (this.parts[sec.k].z0 + this.parts[sec.k].z1) / 2;
      const span = sec.from === null ? this.len * 0.3
        : this.parts[sec.k].z1 - this.parts[sec.k].z0;
      const y = sec.from === null ? deck + this.beam * 0.42 : deck;
      const flames = [];
      for (let i = 0; i < 9; i++) {
        // Not blended additively. A flame added to the blue she is drawn in
        // comes out white, and a white flame on a blue ship is a light rather
        // than a fire; laid over her instead, it stays the colour it is.
        const f = new THREE.Mesh(flameGeo, flameMat);
        const dz = (((i * 37) % 100) / 100 - 0.5) * span * 0.75;
        const hw = this.halfBeam(mid + dz, y) || this.beam * 0.4;
        f.position.set((((i * 53) % 100) / 100 - 0.5) * hw * 1.2, sec.from === null ? y : this.deckAt(mid + dz), mid + dz);
        f.userData.seed = i * 1.37;
        f.renderOrder = 4;
        g.add(f);
        flames.push(f);
      }
      // Inside her: as far down as the fire has got.
      const embers = [];
      for (let i = 0; i < 7; i++) {
        const e = new THREE.Mesh(emberGeo, new THREE.MeshBasicMaterial({
          color: 0xff7a2a, transparent: true, opacity: 0.8, depthWrite: false, depthTest: false,
        }));
        const dz = (((i * 41) % 100) / 100 - 0.5) * span * 0.7;
        const hw = this.halfBeam(mid + dz, Math.min(y, this.lines.wl)) || this.beam * 0.4;
        e.userData = { dz: mid + dz, dx: (((i * 29) % 100) / 100 - 0.5) * hw * 1.1, frac: ((i * 61) % 100) / 100, seed: i * 2.1 };
        e.renderOrder = 4;
        e.visible = false;
        g.add(e);
        embers.push(e);
      }
      // The smoke off it, going up and thinning.
      const smoke = [];
      for (let i = 0; i < 6; i++) {
        const m = new THREE.Mesh(smokeGeo, new THREE.MeshBasicMaterial({
          color: 0x4a5560, transparent: true, opacity: 0.4, depthWrite: false,
        }));
        m.userData = { dz: mid + (((i * 47) % 100) / 100 - 0.5) * span * 0.6, phase: i / 6 };
        m.renderOrder = 3;
        g.add(m);
        smoke.push(m);
      }
      // And the hoses on it, while a party is: water arcing in from her side.
      const spray = [];
      for (let i = 0; i < 8; i++) {
        const m = new THREE.Mesh(emberGeo, new THREE.MeshBasicMaterial({
          color: 0x9fefff, transparent: true, opacity: 0.85, depthWrite: false, depthTest: false,
        }));
        m.scale.setScalar(0.45);
        m.userData = { phase: i / 8, side: i % 2 ? 1 : -1 };
        m.renderOrder = 5;
        m.visible = false;
        g.add(m);
        spray.push(m);
      }
      this.rig.add(g);
      this.fires[sec.k] = { group: g, base: y, mid, span, flames, embers, smoke, spray,
        level: 0, deep: 0, hot: false, fought: false };
    }

    // Something going off below: a ring of light thrown out across her deck
    // from where it went, and gone again. See flash.
    this.blasts = [];
    this.blastGeo = new THREE.RingGeometry(0.82, 1, 40);

    // The sea running in through her plating, and running back out when the
    // pumps are going. A stream of chevrons on the side she was opened on,
    // marching in and down while she is making water and up and out while she
    // is losing it. This is the difference between "she has water in her" and
    // "she is still filling", which is the whole question at that moment.
    this.flow = {};
    for (const sec of SECTIONS) {
      if (sec.from === null) continue;
      const g = new THREE.Group();
      g.visible = false;
      const marks = [];
      for (let i = 0; i < 5; i++) {
        const m = new THREE.Mesh(chevron(this.beam * 0.1),
          new THREE.MeshBasicMaterial({
            color: 0xbfeaff, transparent: true, opacity: 0.9,
            side: THREE.DoubleSide, depthWrite: false, depthTest: false,
          }));
        m.renderOrder = 5;
        g.add(m);
        marks.push(m);
      }
      this.rig.add(g);
      this.flow[sec.k] = { group: g, marks };
    }

    // The rooms inside her.
    this.buildRooms();

    this.buildMarks();

    this.frame(this.len);
  }

  /** Stand off far enough to see the whole of her. */
  frame(len) {
    this.dist = len * 1.02;
  }

  /**
   * The rooms inside her, where they actually are.
   *
   * Each one is a box fitted to her own lines at its own stations -- a boiler
   * room in a cruiser is the width of a cruiser at that frame, not a rectangle
   * -- drawn in wire so you can see through her to the ones on the far side.
   * They take their condition from the length of hull they are in, and they go
   * under as the water comes up over their deckhead, which is the thing a
   * damage control officer is watching for: not that a compartment is making
   * water, but that the engine room is about to be lost.
   */
  buildRooms() {
    this.rooms = [];
    const half = this.len / 2;
    const keel = this.lines.keel;
    const depth = Math.max(1, this.deck - keel);
    for (const r of roomsOf(SHIP_CLASSES[this.classId])) {
      const z0 = r.t0 * half;
      const z1 = r.t1 * half;
      const y0 = keel + r.lo * depth;
      const y1 = keel + r.hi * depth;
      // How wide she is where the room stands, taken at its own deckhead so a
      // room in her bilges does not stick out through her turn of bilge.
      const mid = (z0 + z1) / 2;
      let wide = Infinity;
      for (const z of [z0, mid, z1]) {
        for (const y of [y0, (y0 + y1) / 2, y1]) {
          wide = Math.min(wide, halfBeamAt(this.lines, z, Math.min(y, this.lines.wl)));
        }
      }
      // Inboard of her plating: a compartment is inside the ship.
      const w = Math.max(0.6, wide * 0.82) * 2;
      const box = new THREE.BoxGeometry(w, y1 - y0, z1 - z0);
      const mat = new THREE.MeshBasicMaterial({
        color: SOUND.clone(), wireframe: true, transparent: true,
        opacity: 0.42, depthWrite: false,
      });
      holoize(mat, this.U);
      const mesh = new THREE.Mesh(box, mat);
      mesh.position.set(0, (y0 + y1) / 2, mid);
      mesh.renderOrder = -5;
      this.rig.add(mesh);
      this.rooms.push({ mesh, mat, k: r.k, cell: r.cell, name: r.name, y0, y1, z0, z1, hw: w / 2, hits: 0 });
    }
  }

  /**
   * Light up one battery on her, where it actually stands.
   *
   * `specs` are the mountings out of her datasheet -- the same numbers the
   * guns are laid and fired from -- so a captain pressing a weapon in the
   * arsenal sees which lumps of the ship in front of him are that weapon.
   * A ring on the deck at each mounting and a spike out of it, because a
   * marker flat on the deck is invisible from anywhere but straight above.
   */
  markMounts(specs, cond) {
    if (!this.mounts) return;
    for (const o of [...this.mounts.children]) {
      this.mounts.remove(o);
      o.geometry?.dispose?.();
      o.material?.dispose?.();
    }
    this.mountPins = [];
    if (!specs || !specs.length) return;
    const r = Math.max(1.4, this.beam * 0.1);
    for (let i = 0; i < specs.length; i++) {
      const m = specs[i];
      const x = m.x || 0;
      const y = m.my != null ? m.my : this.deck;
      const z = m.z || 0;
      const mat = new THREE.MeshBasicMaterial({
        color: 0xffffff, transparent: true, opacity: 0.95, depthTest: false,
      });
      const halo = new THREE.MeshBasicMaterial({
        color: 0xffffff, transparent: true, opacity: 0.34,
        side: THREE.DoubleSide, depthTest: false,
      });
      const pin = new THREE.Mesh(new THREE.SphereGeometry(r, 10, 8), mat);
      pin.position.set(x, y, z);
      pin.renderOrder = 6;
      this.mounts.add(pin);
      // The ring it stands in, laid flat on her deck under it, so the eye is
      // taken to the place on the ship rather than to a dot in the air.
      const ring = new THREE.Mesh(new THREE.RingGeometry(r * 1.6, r * 2.4, 20), halo);
      ring.rotation.x = -Math.PI / 2;
      ring.position.set(x, y - r * 0.6, z);
      ring.renderOrder = 6;
      this.mounts.add(ring);
      this.mountPins.push({ pin, ring });
    }
    this.setMountCondition(cond);
  }

  /**
   * Which mounting is under this point on the canvas, or -1 for none.
   *
   * The markers are small on a panel this size, so the ray is given a
   * generous threshold: a captain putting a finger on a turret is pointing at
   * the turret, not at a sphere three pixels across, and asking him to hit it
   * exactly would make the whole thing unusable on a telephone.
   */
  mountAt(clientX, clientY) {
    if (!this.mountPins || !this.mountPins.length) return -1;
    const r = this.canvas.getBoundingClientRect();
    if (!r.width || !r.height) return -1;
    const px = ((clientX - r.left) / r.width) * 2 - 1;
    const py = -((clientY - r.top) / r.height) * 2 + 1;
    this.camera.updateMatrixWorld();
    this.rig.updateMatrixWorld(true);
    // Project each marker to the screen and take the nearest one within reach,
    // which is steadier than a ray against a sphere the size of a pea.
    const v = new THREE.Vector3();
    let best = -1;
    let bestD = 0.17;
    for (let i = 0; i < this.mountPins.length; i++) {
      const pin = this.mountPins[i].pin;
      v.setFromMatrixPosition(pin.matrixWorld).project(this.camera);
      if (v.z > 1) continue;
      const d = Math.hypot(v.x - px, v.y - py);
      if (d < bestD) { bestD = d; best = i; }
    }
    return best;
  }

  /** Where a marker stands on the screen, for whoever wants to point at it. */
  pinAt(i) {
    const m = this.mountPins && this.mountPins[i];
    const r = this.canvas.getBoundingClientRect();
    if (!m || !r.width || !r.height) return null;
    this.camera.updateMatrixWorld();
    this.rig.updateMatrixWorld(true);
    const v = new THREE.Vector3().setFromMatrixPosition(m.pin.matrixWorld).project(this.camera);
    return v.z > 1 ? null : { x: r.left + (v.x + 1) * r.width / 2, y: r.top + (1 - v.y) * r.height / 2 };
  }

  /** Say who wants to know when a mounting is pointed at. */
  onPick(fn) { this.onMountPick = fn; }

  /**
   * What condition each of those mountings is in, in its own colour.
   *
   * White is a gun with nothing wrong with it. Yellow is one knocked about --
   * it still fires, slower. Orange is one barely in action. Red is one that is
   * finished, or that is standing over a magazine with the sea in it, and it
   * does not come back.
   *
   * Every mounting is coloured on its own. A turret shot out forward says
   * nothing whatever about the one aft, and the marker for the one aft goes on
   * being white -- which is the whole point of having a marker for each.
   */
  setMountCondition(cond) {
    if (!this.mountPins) return;
    for (let i = 0; i < this.mountPins.length; i++) {
      const c = MOUNT_COLOUR[(cond && cond[i]) || 0] || MOUNT_COLOUR[0];
      this.mountPins[i].pin.material.color.setHex(c);
      this.mountPins[i].ring.material.color.setHex(c);
    }
  }

  /** Say who wants to know when a hit is pointed at: its number, or 0 for none. */
  onHit(fn) { this.onHitPick = fn; }

  /**
   * Her bulkheads: one buffer of plates and one of their edges, whatever the
   * number of them, coloured a bulkhead at a time.
   */
  buildBulkheads() {
    const up = this.upperLines();
    const verts = [], edges = [];
    this.headRuns = [];
    for (const h of this.cells.heads) {
      const rows = [];
      for (let l = 0; l <= LEVELS; l++) {
        const y = this.lines.keel + (this.lines.wl - this.lines.keel) * (l / LEVELS);
        rows.push([y, halfBeamAt(this.lines, h.z, y) * 0.985]);
      }
      const s = Math.min(STATIONS - 1, Math.max(0, Math.floor((h.z - this.lines.minZ) / (this.lines.maxZ - this.lines.minZ) * STATIONS)));
      const top = this.deckAt(h.z) - 0.1;
      for (let l = 0; l < up.levels; l++) rows.push([this.lines.wl + (top - this.lines.wl) * ((l + 1) / up.levels), up.grid[s * up.levels + l] * 0.985]);
      const run = { v0: verts.length / 3, e0: edges.length / 3 };
      for (let l = 0; l + 1 < rows.length; l++) {
        const [y0, b0] = rows[l], [y1, b1] = rows[l + 1];
        verts.push(-b0, y0, h.z, b0, y0, h.z, b1, y1, h.z, -b0, y0, h.z, b1, y1, h.z, -b1, y1, h.z);
        edges.push(-b0, y0, h.z, -b1, y1, h.z, b0, y0, h.z, b1, y1, h.z);
      }
      const [yt, bt] = rows[rows.length - 1], [yk, bk] = rows[0];
      edges.push(-bt, yt, h.z, bt, yt, h.z, -bk, yk, h.z, bk, yk, h.z);
      run.v1 = verts.length / 3; run.e1 = edges.length / 3;
      this.headRuns.push(run);
    }
    const make = (list, Mat, Obj, extra) => {
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.Float32BufferAttribute(list, 3));
      geo.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array((list.length / 3) * 4), 4));
      const o = new Obj(geo, new Mat({ vertexColors: true, transparent: true, depthWrite: false, ...extra }));
      o.renderOrder = -6;
      this.rig.add(o);
      return o;
    };
    this.headPlates = make(verts, THREE.MeshBasicMaterial, THREE.Mesh, { side: THREE.DoubleSide });
    this.headEdges = make(edges, THREE.LineBasicMaterial, THREE.LineSegments, {});
    this.headKey = null;
    this.setBulkheads(null);
  }

  /** How high her deck is at a station: her own sheer where her insides were built to it. */
  deckAt(z) {
    const L = this.hull.userData.lines;
    const y = L && L.sheer ? L.sheer(Math.max(-1, Math.min(1, z / (this.len / 2)))) : NaN;
    return Number.isFinite(y) ? Math.max(this.lines.wl + 0.5, Math.min(y, this.deck + 6)) : this.deck;
  }

  /** How wide she is above her waterline, up to her deck: what `lines` leaves out, measured the same way. */
  upperLines() {
    const levels = 5;
    const grid = new Float32Array(STATIONS * levels);
    const { minZ, maxZ, wl } = this.lines;
    const tops = Array.from({ length: STATIONS }, (_, s) => this.deckAt(minZ + ((s + 0.5) / STATIONS) * (maxZ - minZ)));
    const v = new THREE.Vector3();
    this.hull.traverse((o) => {
      if (!o.isMesh || !o.geometry?.attributes?.position || !meshSection(o)) return;
      const P = o.geometry.attributes.position;
      for (let i = 0; i < P.count; i++) {
        v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld);
        if (v.y <= wl) continue;
        const s = Math.min(STATIONS - 1, Math.max(0, Math.floor((v.z - minZ) / (maxZ - minZ) * STATIONS)));
        if (v.y > tops[s] + 0.2) continue;
        const l = Math.min(levels - 1, Math.floor(((v.y - wl) / Math.max(0.5, tops[s] - wl)) * levels));
        const a = Math.min(Math.abs(v.x), this.beam * 0.62);
        if (a > grid[s * levels + l]) grid[s * levels + l] = a;
      }
    });
    for (let s = 0; s < STATIONS; s++) {
      let last = halfBeamAt(this.lines, minZ + ((s + 0.5) / STATIONS) * (maxZ - minZ), wl);
      for (let l = 0; l < levels; l++) {
        const at = s * levels + l;
        // A level with no corner of hers in it, or only a fitting's, stands on the one under it.
        if (grid[at] < last * 0.7) grid[at] = last;
        else last = grid[at];
      }
    }
    return { levels, grid };
  }

  /**
   * The state of each of her bulkheads, off the wire (`bh`, hundredths hurt,
   * bow to stern): sound, strained and weeping, or open to the sea.
   */
  setBulkheads(bh) {
    if (!this.headPlates) return;
    const key = bh ? bh.join() : '';
    if (key === this.headKey) return;
    this.headKey = key;
    const P = this.headPlates.geometry.attributes.color, E = this.headEdges.geometry.attributes.color;
    const c = new THREE.Color();
    this.headRuns.forEach((r, i) => {
      const v = bh ? (bh[i] || 0) / 100 : 0;
      if (v <= 0.05) c.copy(HEAD_SOUND);
      else if (v < HEAD_GONE) c.copy(HEAD_WEEPS);
      else c.copy(HEAD_OPEN);
      const a = v <= 0.05 ? 0.13 : v < HEAD_GONE ? 0.32 : 0.45;
      for (let k = r.v0; k < r.v1; k++) P.setXYZW(k, c.r, c.g, c.b, a);
      for (let k = r.e0; k < r.e1; k++) E.setXYZW(k, c.r, c.g, c.b, v <= 0.05 ? 0.5 : 1);
    });
    P.needsUpdate = true;
    E.needsUpdate = true;
  }

  /**
   * The marks on her: a ring lying on the plating at the very place each hit
   * landed, a bright spot in it where it opened her, a second ring round one that is
   * below her waterline; and her own plating lit round it. One draw to each,
   * however many hits she has taken.
   *
   *   white   struck her and did not get in -- shattered on the armour, or
   *           came off it at too fine an angle to bite
   *   orange  opened her plating and did not defeat her armour
   *   red     got in -- through the belt, through the deck, or under her
   */
  buildMarks() {
    const mr = this.markR = Math.max(1.3, Math.min(2.6, this.beam * 0.075));
    const layer = (geo, opacity, order) => {
      const m = new THREE.InstancedMesh(geo, new THREE.MeshBasicMaterial({
        color: 0xffffff, transparent: true, opacity, depthTest: false, depthWrite: false, side: THREE.DoubleSide,
      }), LOG_CAP + 1);
      m.count = 0;
      m.frustumCulled = false;
      m.renderOrder = order;
      m.setColorAt(0, new THREE.Color(0xffffff));
      // On the far side of her it is seen through her, and drawn fainter. And
      // it leans toward the eye off the plate it is on: laid flat, a hit on
      // her deck was a line a pixel thick from abeam.
      m.material.onBeforeCompile = (sh) => {
        sh.vertexShader = 'varying float vFace;\n' + sh.vertexShader.replace('#include <begin_vertex>',
          '#include <begin_vertex>\n  vFace = (modelViewMatrix * instanceMatrix * vec4(0.0, 0.0, 1.0, 0.0)).z;')
          .replace('#include <project_vertex>', `vec4 mvPosition = modelViewMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0);
  {
    float big = length(instanceMatrix[0].xyz);
    vec3 fN = normalize((modelViewMatrix * instanceMatrix * vec4(0.0, 0.0, 1.0, 0.0)).xyz);
    vec3 fE = normalize(-mvPosition.xyz);
    fN = normalize((dot(fN, fE) < 0.0 ? -fN : fN) + 0.9 * fE);
    vec3 fU = normalize(cross(fN, abs(fN.x) < 0.9 ? vec3(1.0, 0.0, 0.0) : vec3(0.0, 1.0, 0.0)));
    mvPosition.xyz += (fU * transformed.x + cross(fN, fU) * transformed.y) * big;
  }
  gl_Position = projectionMatrix * mvPosition;`);
        sh.fragmentShader = 'varying float vFace;\n' + sh.fragmentShader.replace('#include <color_fragment>',
          '#include <color_fragment>\n  diffuseColor.a *= vFace > 0.0 ? 1.0 : 0.35;');
      };
      m.material.customProgramCacheKey = () => 'dmg-mark-2';
      this.rig.add(m);
      return m;
    };
    this.markLayers = {
      ring: layer(new THREE.RingGeometry(mr * 0.66, mr, 24), 1, 8),
      fill: layer(new THREE.CircleGeometry(mr * 0.36, 16), 1, 9),
      wet: layer(new THREE.RingGeometry(mr * 1.22, mr * 1.46, 20), 0.9, 8),
    };
    // The one that is picked: a wide ring round it and a line up out of her.
    this.pickRing = new THREE.Mesh(new THREE.RingGeometry(mr * 1.8, mr * 2.2, 28), new THREE.MeshBasicMaterial({
      color: 0xffffff, transparent: true, opacity: 1, depthTest: false, depthWrite: false, side: THREE.DoubleSide,
    }));
    this.pickRing.renderOrder = 10;
    this.pickRing.visible = false;
    this.rig.add(this.pickRing);
    this.holo = {};
    for (const what of ['pen', 'dent']) {
      const mesh = new THREE.Mesh(new THREE.BufferGeometry(), scorch(MARK_COLOUR[what], what === 'pen' ? 0.75 : 0.5));
      mesh.renderOrder = 2;
      mesh.frustumCulled = false;
      mesh.visible = false;
      this.rig.add(mesh);
      this.holo[what] = mesh;
    }
    this.hitKey = null;
    this.placed = new Map();
    this.marked = [];
    this.toPlace = [];
    this.picked = 0;
  }

  /**
   * Every hit she has taken, off her damage book: its entries (see ROW in
   * hitlog.js), in her own frame. `key` is whose book it is. Hits already on
   * the board stay where they are; new ones are laid on her plating a few a
   * frame (stepMarks).
   */
  setHits(key, book) {
    if (!this.markLayers) return;
    const who = `${key}|${this.classId}`;
    const k = `${who}|${book ? book.v : 0}`;
    if (k === this.hitKey) return;
    const fresh = this.hitWho !== who || this.hitKey === null;
    if (fresh) { this.placed.clear(); this.hitWho = who; this.picked = 0; }
    this.hitKey = k;
    this.marked = [];
    this.toPlace = [];
    for (const row of (book && book.rows) || []) {
      if (row[ROW.x] === null) continue;
      const id = row[ROW.id];
      const have = this.placed.get(id);
      if (have) { have.row = row; this.marked.push(have); } else this.toPlace.push(row);
    }
    if (this.placed.size > this.marked.length) {
      const keep = new Set(this.marked.map((m) => m.id));
      for (const id of [...this.placed.keys()]) if (!keep.has(id)) this.placed.delete(id);
    }
    this.old = fresh || !!this.old;
    this.markDirty = this.holoDirty = true;
  }

  /** Which hit is under this point on the canvas: its number, or 0. The nearest within a finger's breadth. */
  hitAt(clientX, clientY) {
    const r = this.canvas.getBoundingClientRect();
    if (!r.width || !r.height || !this.marked) return 0;
    this.camera.updateMatrixWorld();
    this.rig.updateMatrixWorld(true);
    const v = new THREE.Vector3();
    let best = 0, bestD = 22;
    for (const m of this.marked) {
      v.copy(m.p).applyMatrix4(this.rig.matrixWorld).project(this.camera);
      const d = Math.hypot((v.x * 0.5 + 0.5) * r.width - (clientX - r.left), (0.5 - v.y * 0.5) * r.height - (clientY - r.top));
      if (d < bestD) { bestD = d; best = m.id; }
    }
    return best;
  }

  /**
   * Pick out one hit by its number (0 for none). `turn` swings her round so
   * the side of her it is on, or her deck, faces the eye.
   */
  select(id, turn = false) {
    this.picked = id || 0;
    this.turnTo = null;
    const m = id && this.placed && this.placed.get(id);
    if (!m || !turn) return;
    this.held = true;
    const flat = Math.abs(m.n.y) > 0.75;
    const side = Math.sign(Math.abs(m.p.x) > 0.5 ? m.p.x : m.n.x || 1);
    const want = flat ? this.spin : -side * Math.PI / 2;
    // The short way round.
    const d = Math.atan2(Math.sin(want - this.spin), Math.cos(want - this.spin));
    this.turnTo = { spin: this.spin + d, tilt: flat ? (m.n.y > 0 ? 0.95 : -0.55) : m.p.y < 0 ? 0.02 : 0.2 };
  }

  /**
   * Lay the hits still waiting onto her: the nearest plate of hers to where
   * the battle says each one struck, and the way that plate faces. A few to
   * a frame, so a ship with hundreds in her opens the board without a hitch.
   */
  stepMarks(dt) {
    if (!this.markLayers) return;
    for (let n = 0; n < 10 && this.toPlace.length; n++) {
      const row = this.toPlace.shift();
      const m = this.place(row);
      m.age = this.old ? 9 : 0;
      this.placed.set(m.id, m);
      this.marked.push(m);
      this.markDirty = this.holoDirty = true;
    }
    if (!this.toPlace.length) this.old = false;
    // The newest hit throbs for a few seconds, so it is seen which it is.
    let live = false;
    for (const m of this.marked) if (m.age < 4) { m.age += dt; live = true; }
    if (this.markDirty || live) this.drawMarks();
    if (this.holoDirty && !this.toPlace.length) this.drawHolo();
    const p = this.picked && this.placed.get(this.picked);
    this.pickRing.visible = !!p;
    if (p) {
      this.pickRing.position.copy(p.p).addScaledVector(p.n, 0.3);
      this.pickRing.quaternion.copy(p.q);
      this.pickRing.scale.setScalar(this.markScale(p) * (1.05 + 0.2 * Math.sin(this.time * 6)));
      this.pickRing.material.opacity = 0.75 + 0.25 * Math.sin(this.time * 6);
    }
    if (this.turnTo) {
      const k = 1 - Math.exp(-dt * 6);
      this.spin += (this.turnTo.spin - this.spin) * k;
      this.tilt += (this.turnTo.tilt - this.tilt) * k;
      if (Math.abs(this.turnTo.spin - this.spin) < 0.004 && Math.abs(this.turnTo.tilt - this.tilt) < 0.004) this.turnTo = null;
    }
  }

  /** One hit, on the plate of hers it struck. */
  place(row) {
    const kind = row[ROW.kind];
    const at = new THREE.Vector3(row[ROW.x], row[ROW.y], row[ROW.z]);
    const what = MARK_KIND[kind] || 'pen';
    // As far as a hit can stand off the plate it is marked on: an explosion
    // inside her is where it is, and is not dragged out to her side.
    const inside = kind === 'cook' || kind === 'magazine';
    const near = inside ? null : this.nearestPlate(at, 6);
    const n = near ? near.n : new THREE.Vector3(0, 1, 0);
    const p = near ? near.p : at;
    // Looking out of her: away from her centreline, or up off her deck.
    if (near && (Math.abs(n.y) > 0.6 ? n.y * (p.y < this.lines.keel * 0.6 ? -1 : 1) : n.x * p.x) < 0) n.negate();
    const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), n);
    const K = HIT_KINDS[kind] || {};
    // A light round's mark is a small one, a torpedo's is not.
    const cal = row[ROW.cal];
    const size = kind === 'strafe' ? 0.4 : K.by === 'shell' ? Math.max(0.5, Math.min(1.25, 0.42 + (cal || 200) / 480))
      : ['torpedo', 'magazine', 'missile', 'bomb', 'ram'].includes(kind) ? 1.35 : 0.9;
    const r = Math.max(0.8, (TORE[kind] ?? 3.2) * (K.by === 'shell' && cal ? Math.min(1, 0.4 + cal / 400) : 1));
    const tris = what === 'none' ? null : this.platesNear(p, r);
    return { id: row[ROW.id], row, p, n, q, what, size, tris, r, wet: p.y < 0.7, age: 9 };
  }

  /** The point of her plating nearest this one, and the way it faces. */
  nearestPlate(at, reach) {
    if (!this.plateBins) return null;
    const { BIN, bins } = this.plateBins;
    let best = reach * reach, tri = -1, from = null;
    const T = new THREE.Triangle(), c = new THREE.Vector3(), out = new THREE.Vector3();
    // How far a coordinate is outside the span of a plate's three corners.
    const off = (a, p, q, r) => Math.max(0, Math.min(p, q, r) - a, a - Math.max(p, q, r));
    // From the place itself outward, so what is near is found first and all
    // but a handful of the rest are passed over on their boxes.
    const home = Math.floor(at.z / BIN), wide = Math.ceil(reach / BIN) + 1;
    for (let k = 0; k <= wide * 2; k++) {
      const list = bins.get(home + (k % 2 ? 1 : -1) * Math.ceil(k / 2));
      if (!list) continue;
      for (let i = 0; i < list.length; i += 9) {
        const dy = off(at.y, list[i + 1], list[i + 4], list[i + 7]);
        if (dy * dy >= best) continue;
        const dx = off(at.x, list[i], list[i + 3], list[i + 6]), dz = off(at.z, list[i + 2], list[i + 5], list[i + 8]);
        if (dx * dx + dy * dy + dz * dz >= best) continue;
        T.a.fromArray(list, i); T.b.fromArray(list, i + 3); T.c.fromArray(list, i + 6);
        T.closestPointToPoint(at, c);
        const e = c.distanceToSquared(at);
        if (e < best) { best = e; tri = i; from = list; out.copy(c); }
      }
    }
    if (tri < 0) return null;
    T.a.fromArray(from, tri); T.b.fromArray(from, tri + 3); T.c.fromArray(from, tri + 6);
    const n = T.getNormal(new THREE.Vector3());
    if (n.lengthSq() < 0.5) n.set(0, 1, 0);
    return { p: out, n };
  }

  /** The rings, where they are and in their colours. */
  /** How big one is drawn: its own size on her, but never under five pixels or so across her picture. */
  markScale(m) {
    const least = (this.pxM || 0) * (3.4 + 2.2 * Math.min(1.35, m.size));
    return Math.max(m.size, least / this.markR);
  }

  drawMarks() {
    this.markDirty = false;
    const { ring, fill, wet } = this.markLayers;
    const M = new THREE.Matrix4(), s = new THREE.Vector3(), p = new THREE.Vector3(), c = new THREE.Color();
    let nr = 0, nf = 0, nw = 0;
    for (const m of this.marked) {
      if (nr >= LOG_CAP) break;
      const young = Math.max(0, 1 - m.age / 4);
      const k = this.markScale(m) * (1 + young * (0.9 + 0.5 * Math.sin(m.age * 9)));
      M.compose(p.copy(m.p).addScaledVector(m.n, 0.12), m.q, s.setScalar(k));
      c.setHex(MARK_COLOUR[m.what]);
      ring.setMatrixAt(nr, M);
      ring.setColorAt(nr++, c);
      if (m.what !== 'none') { fill.setMatrixAt(nf, M); fill.setColorAt(nf++, c.lerp(DOT, m.what === 'pen' ? 0.8 : 0.25)); }
      if (m.wet) { wet.setMatrixAt(nw, M); wet.setColorAt(nw++, c.setHex(0x4fd2ff)); }
    }
    for (const [l, n] of [[ring, nr], [fill, nf], [wet, nw]]) {
      l.count = n;
      l.visible = n > 0;
      l.instanceMatrix.needsUpdate = true;
      if (l.instanceColor) l.instanceColor.needsUpdate = true;
    }
  }

  /** Her own plating round every hit that opened it, each plate knowing the hit it is lit by. */
  drawHolo() {
    this.holoDirty = false;
    for (const what of ['pen', 'dent']) {
      const mesh = this.holo[what];
      // The newest have it if there is more than a phone should be given.
      const lots = [];
      let n = 0;
      for (let i = this.marked.length - 1; i >= 0 && n < 600000; i--) {
        const m = this.marked[i];
        if (m.what === what && m.tris && m.tris.length) { lots.push(m); n += m.tris.length; }
      }
      const all = new Float32Array(n), at = new Float32Array((n / 3) * 4);
      let o = 0;
      for (const m of lots) {
        all.set(m.tris, o);
        for (let k = o / 3; k < (o + m.tris.length) / 3; k++) { at[k * 4] = m.p.x; at[k * 4 + 1] = m.p.y; at[k * 4 + 2] = m.p.z; at[k * 4 + 3] = m.r; }
        o += m.tris.length;
      }
      mesh.geometry.dispose();
      mesh.geometry.setAttribute('position', new THREE.BufferAttribute(all, 3));
      mesh.geometry.setAttribute('aHit', new THREE.BufferAttribute(at, 4));
      mesh.visible = n > 0;
    }
  }

  /**
   * Her plating, filed by where it is along her, so the triangles round a hole
   * can be found without going through every triangle in the ship.
   */
  indexPlating() {
    const BIN = 4;
    const bins = new Map();
    const v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
    this.hull.traverse((o) => {
      if (!o.isMesh || !o.geometry?.attributes?.position || !meshSection(o)) return;
      const P = o.geometry.attributes.position;
      const I = o.geometry.index;
      const n = I ? I.count : P.count;
      for (let t = 0; t + 2 < n; t += 3) {
        for (let j = 0; j < 3; j++) v[j].fromBufferAttribute(P, I ? I.getX(t + j) : t + j).applyMatrix4(o.matrixWorld);
        const b = Math.floor((v[0].z + v[1].z + v[2].z) / 3 / BIN);
        let list = bins.get(b);
        if (!list) bins.set(b, list = []);
        list.push(v[0].x, v[0].y, v[0].z, v[1].x, v[1].y, v[1].z, v[2].x, v[2].y, v[2].z);
      }
    });
    // Kept as plain floats: a battleship's plating is a couple of hundred
    // thousand triangles, and a phone has the memory for them that way.
    for (const [b, list] of bins) bins.set(b, Float32Array.from(list));
    this.plateBins = { BIN, bins };
  }

  /**
   * The plating round a hole: the triangles of her own hull within `r` of it.
   * That piece of her, and nothing round it.
   */
  platesNear(p, r) {
    if (!this.plateBins || r <= 0) return null;
    const { BIN, bins } = this.plateBins;
    const out = [];
    const r2 = r * r;
    for (let b = Math.floor((p.z - r) / BIN) - 1; b <= Math.floor((p.z + r) / BIN) + 1; b++) {
      const list = bins.get(b);
      if (!list) continue;
      for (let i = 0; i < list.length && out.length < 45000; i += 9) {
        // Any part of the plate, not only its corners: a strake forty metres
        // long goes past a hole with neither end of it near.
        let d = 0;
        for (let k = 0; k < 3; k++) {
          const a = [p.x, p.y, p.z][k], u = list[i + k], v = list[i + k + 3], w = list[i + k + 6];
          const e = Math.max(0, Math.min(u, v, w) - a, a - Math.max(u, v, w));
          d += e * e;
        }
        const near = d < r2;
        if (near) for (let j = 0; j < 9; j++) out.push(list[i + j]);
      }
    }
    return Float32Array.from(out);
  }

  /** Her half-beam at a station and a height, off her own plating. */
  halfBeam(z, y) {
    return halfBeamAt(this.lines, z, y);
  }

  /**
   * How much sea is in her: `wt` by the five lengths she is counted in, `cw`
   * by each of her own watertight spaces, bow to stern, both in hundredths.
   *
   * Drawn as water standing in the shape of the inside of her: a body cut to
   * her own section at every station of the space it is in, filling from the
   * keel up and stopping at the bulkheads that are holding it.
   */
  setWater(wt, cw) {
    if (!wt || !this.cellWater) return;
    this.wt = wt;
    SECTIONS.forEach((sec, i) => {
      if (this.water[sec.k]) this.water[sec.k].level = Math.max(0, Math.min(1, (wt[i] || 0) / 100));
    });
    this.cellWater.forEach((w, i) => {
      // Off a server that does not say, each space has its length's share.
      const sec = this.water[this.cells.cells[i].sec];
      const f = cw ? Math.max(0, Math.min(1, (cw[i] || 0) / 100)) : sec ? sec.level : 0;
      const on = f > 0.004;
      w.f = f;
      w.y = on ? waterTop(this.lines, f) : null;
      this.U.cellY.value[i] = on ? w.y : -1e4;
      if (on && !w.body) this.makeWater(w);
      if (!w.body) return;
      w.body.visible = w.top.visible = on;
      if (!on || Math.abs(f - (w.drawn ?? -1)) < 0.0015) return;
      // Only when it has moved enough to see: the shape is cut from her lines.
      w.drawn = f;
      fillTo(w.body.geometry, this.lines, w.z0, w.z1, w.y, 4);
      capAt(w.top.geometry, this.lines, w.z0, w.z1, w.y, 4);
      w.body.material.uniforms.uOpacity.value = 0.4 + f * 0.3;
      // A few inches in the bilge is a film, and drawn as one.
      w.top.material.uniforms.uOpacity.value = 0.25 + 0.6 * Math.min(1, f * 7);
    });
  }

  /** The sea in one space, and the surface of it: a bright sheet where the water actually stands. */
  makeWater(w) {
    w.body = new THREE.Mesh(new THREE.BufferGeometry(), waterMaterial(this.U, 0x1b5fc4, 0.55, false));
    w.top = new THREE.Mesh(new THREE.BufferGeometry(), waterMaterial(this.U, 0x9fe6ff, 0.85, true));
    w.body.renderOrder = -4;
    w.top.renderOrder = -3;
    this.rig.add(w.body, w.top);
  }

  /**
   * Which of her compartments are alight, in ninths; how far down into her
   * each fire has got (`fd`, ninths); which are out but still hot (`fh`); and
   * which her parties are on (`pa`, her own ship's only).
   */
  setFires(fr, fd, fh, pa) {
    if (!this.fires) return;
    const on = new Set();
    for (const p of pa || []) {
      const m = /^fire:(\w+)/.exec(p[1] || '');
      if (m) on.add(m[1]);
    }
    SECTIONS.forEach((sec, i) => {
      const f = this.fires[sec.k];
      if (!f) return;
      const v = fr ? Math.max(0, Math.min(1, (fr[i] || 0) / 9)) : 0;
      f.level = v;
      f.deep = fd ? Math.max(0, Math.min(1, (fd[i] || 0) / 9)) : 0;
      f.hot = !!(fh && fh[i]);
      f.fought = on.has(sec.k);
      f.group.visible = v > 0.02 || f.hot;
    });
  }

  /**
   * Something has gone off below in compartment `k`, at station `lz`: a ring
   * of light thrown out across her deck from it, and the rooms there lit.
   */
  flash(k, lz) {
    if (!this.rig || !this.blastGeo) return;
    const sec = SECTIONS.find((q) => q.k === k);
    const z = Number.isFinite(lz) ? lz
      : sec && this.parts[k] ? (this.parts[k].z0 + this.parts[k].z1) / 2 : 0;
    const y = sec && sec.from === null ? this.deck + this.beam * 0.42 : this.deck;
    for (let j = 0; j < 2; j++) {
      const m = new THREE.Mesh(this.blastGeo, new THREE.MeshBasicMaterial({
        color: j ? 0xffd27a : 0xff6a2a, transparent: true, opacity: 1,
        side: THREE.DoubleSide, depthWrite: false, depthTest: false,
      }));
      m.rotation.x = -Math.PI / 2;
      m.position.set(0, y + 0.3, z);
      m.renderOrder = 6;
      this.rig.add(m);
      this.blasts.push({ m, t: -j * 0.18, k });
    }
    for (const r of this.rooms || []) if (r.k === k) r.flashT = 0.6;
  }

  /** The rings going out across her deck, and fading. */
  stepBlasts(dt) {
    if (!this.blasts) return;
    for (let i = this.blasts.length - 1; i >= 0; i--) {
      const b = this.blasts[i];
      b.t += dt;
      const u = Math.max(0, b.t) / 0.9;
      if (u >= 1) {
        this.rig.remove(b.m);
        b.m.material.dispose();
        this.blasts.splice(i, 1);
        continue;
      }
      const r = 0.5 + u * this.beam * 1.4;
      // Longer along her than across: the deck carries it.
      b.m.scale.set(r * 0.7, r * 1.6, 1);
      b.m.material.opacity = b.t < 0 ? 0 : (1 - u) * (1 - u);
    }
  }

  /**
   * Where the sea is running, and which way.
   *
   * `fw` is what the wire carries: how hard each compartment is making water,
   * in ninths, negative where the pumps are winning. `fs` is the side of her
   * that compartment was opened on. A stream that is coming in runs in through
   * her plating and down into the water standing in her; one that is going out
   * runs the other way, which is what the second call-away of the damage
   * control party buys and the only visible difference it makes.
   */
  setFlow(fw, fs) {
    if (!this.flow) return;
    SECTIONS.forEach((sec, i) => {
      const fl = this.flow[sec.k];
      if (!fl) return;
      const rate = fw ? (fw[i] || 0) / 9 : 0;
      fl.rate = rate;
      fl.side = (fs && fs[i]) || 1;
      fl.group.visible = Math.abs(rate) > 0.02;
    });
  }

  /**
   * The colour of her plating and her rooms.
   *
   * It used to be each whole length of hull painted by what was left of it,
   * so one round into her midships turned the middle third of the ship red.
   * What is damaged is the piece a round went into, and that is drawn where
   * it went in (see hole). Her plating stays the colour of sound plating; a
   * room inside her lights up only for the rounds that got into that room.
   */
  setCondition(sec) {
    if (!this.painted) return;
    void sec;
    // How hot each length of her plating is: a fire on her deck lights the
    // plating it is on, a fire down in her the rooms it is in, and a fire put
    // out but still hot glows dull red and pulses.
    const heat = (k, inside) => {
      const f = this.fires && this.fires[k];
      if (!f) return 0;
      if (f.level > 0.02) return Math.min(1, f.level * (inside ? 0.3 + f.deep : 0.95 - f.deep * 0.3));
      return f.hot ? 0.18 + 0.1 * Math.sin(this.time * 2.2) : 0;
    };
    for (const p of this.painted) {
      p.mat.color.copy(SOUND);
      p.mat.opacity = 0.62;
      p.mat.userData.heat.value = heat(p.k, false);
      p.mat.userData.wet.value = p.k !== 'works' ? 1 : 0;
    }
    for (const r of this.rooms || []) {
      const f = Math.min(1, (r.hits || 0) / 3);
      const col = f <= 0 ? SOUND.clone()
        : f < 0.67 ? SOUND.clone().lerp(HURT, Math.min(1, f * 1.5)) : HURT.clone().lerp(GONE, (f - 0.67) / 0.33);
      r.mat.color.copy(col);
      r.mat.opacity = 0.26 + f * 0.5;
      r.mat.userData.heat.value = heat(r.k, true);
      // A burst in there: white, and gone in half a second.
      if (r.flashT > 0) {
        r.mat.color.lerp(new THREE.Color(0xfff1c8), Math.min(1, r.flashT / 0.6));
        r.mat.opacity = Math.max(r.mat.opacity, 0.9 * r.flashT / 0.6);
      }
    }
  }

  /**
   * The water, as far as the rooms inside her are concerned.
   *
   * A room is lost when the sea is over its deckhead, and it is worth seeing
   * that happen: the engine room going under is the moment she stops, and it
   * is not the same moment as the compartment around it starting to make
   * water. Called with the same figures the water bodies are drawn from.
   */
  drownRooms(wt) {
    if (!wt || !this.rooms) return;
    for (const r of this.rooms) {
      const w = this.cellWater[r.cell];
      const level = w && w.y !== null ? w.y : -1e4;
      // How much of the room is under, from its own deck to its own deckhead.
      const wet = Math.max(0, Math.min(1, (level - r.y0) / Math.max(0.001, r.y1 - r.y0)));
      r.wet = wet;
      // Down into the blue the water is drawn in as she fills, so a room the
      // sea has taken reads as flooded rather than as merely damaged.
      if (wet > 0.02) r.mat.color.lerp(FLOODED, wet * 0.85);
    }
  }

  /** `sec` is the wire's [integrity 0-100, penetrations] per compartment. */
  update(sec, dt) {
    this.time += dt;
    // She turns herself slowly until somebody takes hold of her.
    if (!this.held) this.spin += dt * 0.24;
    if (!this.plain) this.stepMarks(dt);
    this.rig.rotation.y = this.spin;
    this.rig.rotation.x = this.tilt;
    // The hologram's clock, and the scan going down her from stem to stern
    // every few seconds.
    this.rig.updateMatrixWorld(true);
    this.U.time.value = this.time;
    this.U.rigInv.value.copy(this.rig.matrixWorld).invert();
    const run = this.len * 1.4;
    this.U.scan.value = run / 2 - ((this.time * this.len * 0.28) % (run * 1.6));
    this.U.span.value = this.len * 0.035;
    for (const r of this.rooms || []) if (r.flashT > 0) r.flashT -= dt;
    if (this.plain) {
      // The markers breathe, so the eye finds them on a ship drawn in wire.
      const pulse = 0.72 + Math.sin(this.time * 3.4) * 0.24;
      for (const o of this.mounts.children) o.material.opacity = pulse * (o.geometry.type === 'RingGeometry' ? 0.45 : 1);
    } else {
      this.setCondition(sec);
      this.drownRooms(this.wt);
      this.stepFires(dt);
      this.stepBlasts(dt);
      this.stepFlow();
    }
    const w = this.canvas.clientWidth || 300;
    const h = this.canvas.clientHeight || 160;
    // Sharper than the page's own pixels on a screen that has them, and no
    // further than half as many again: it is a small picture.
    const pr = Math.min(1.5, (typeof devicePixelRatio === 'number' && devicePixelRatio) || 1);
    if (this.canvas.width !== Math.floor(w * pr) || this.canvas.height !== Math.floor(h * pr)) {
      this.renderer.setPixelRatio(pr);
      this.renderer.setSize(w, h, false);
      this.camera.aspect = w / Math.max(1, h);
      this.camera.updateProjectionMatrix();
    }
    const d = this.dist / this.zoom;
    // Metres to a pixel of the picture at the middle of her, for her marks:
    // however small she is drawn, a hit on her can be seen.
    const px = (2 * d * Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2))) / Math.max(1, h);
    if (!this.pxM || Math.abs(px / this.pxM - 1) > 0.05) { this.pxM = px; this.markDirty = true; }
    this.camera.position.set(0, d * 0.34, d);
    this.camera.lookAt(0, 0, 0);
    this.renderer.render(this.scene, this.camera);
  }

  /**
   * Flames that never stand still and grow with the fire under them; embers
   * inside her as deep as it has got; smoke going up off it; and the hoses.
   */
  stepFires(dt) {
    if (!this.fires) return;
    void dt;
    const T = this.time;
    const depth = Math.max(1, this.deck - this.lines.keel);
    for (const k of Object.keys(this.fires)) {
      const f = this.fires[k];
      if (!f.group.visible) continue;
      const v = f.level || 0;
      const lit = v > 0.02;
      // Fewer tongues for a small fire, all of them for a big one.
      const n = lit ? Math.max(2, Math.ceil(f.flames.length * Math.min(1, 0.25 + v))) : 0;
      f.flames.forEach((m, i) => {
        m.visible = i < n;
        if (!m.visible) return;
        const s = m.userData.seed;
        const wob = 0.7 + 0.3 * Math.sin(T * (6.1 + s) + s * 3.1) * Math.sin(T * (3.3 + s * 0.5));
        const w = 0.55 + v * 0.8;
        m.scale.set(w, (0.45 + v * 1.7) * wob, w);
        m.rotation.z = Math.sin(T * 2.3 + s) * 0.12;
        m.rotation.x = Math.sin(T * 1.9 + s * 2) * 0.1;
      });
      // Embers inside her: from her deck down as far as it has gone.
      const deep = lit ? f.deep : f.hot ? Math.max(0.2, f.deep) : 0;
      f.embers.forEach((e, i) => {
        e.visible = deep > 0.05 && i < Math.ceil(f.embers.length * Math.min(1, deep + 0.2));
        if (!e.visible) return;
        const u = e.userData;
        const y = f.base - depth * 0.85 * deep * u.frac;
        e.position.set(u.dx, y, u.dz);
        const p = 0.55 + 0.45 * Math.sin(T * (3.1 + u.seed) + u.seed * 4);
        e.scale.setScalar((0.5 + v * 0.8) * (0.7 + 0.5 * p));
        e.material.color.setHex(lit ? (p > 0.6 ? 0xffb347 : 0xff5a1f) : 0xb83a1a);
        e.material.opacity = lit ? 0.45 + 0.45 * p : 0.25 + 0.2 * p;
      });
      // Smoke: thick and dark off a big fire, a thin grey thread off a hot one.
      const thick = lit ? 0.4 + v * 0.6 : 0.3;
      f.smoke.forEach((m) => {
        const u = (T * (lit ? 0.32 : 0.2) + m.userData.phase) % 1;
        m.position.set(Math.sin(u * 5 + m.userData.phase * 9) * this.beam * 0.12,
          f.base + this.beam * (0.25 + u * (0.9 + v * 1.4)), m.userData.dz + u * this.beam * 0.25);
        m.scale.setScalar((0.6 + u * 1.8) * thick);
        m.material.opacity = (lit ? 0.3 : 0.16) * Math.sin(Math.PI * u) * thick;
        m.material.color.setHex(lit && v > 0.5 ? 0x2d3238 : 0x56606a);
      });
      // The hoses: water thrown in from either side of her onto it.
      const hw = this.halfBeam(f.mid, f.base) || this.beam * 0.45;
      f.spray.forEach((m) => {
        m.visible = f.fought;
        if (!m.visible) return;
        const u = (T * 1.4 + m.userData.phase) % 1;
        const sx = m.userData.side * hw;
        m.position.set(sx * (1 - u), f.base + this.beam * (0.12 + Math.sin(Math.PI * u) * 0.35),
          f.mid + Math.sin(m.userData.phase * 20) * f.span * 0.25);
        m.material.opacity = 0.9 * Math.sin(Math.PI * u);
      });
    }
  }

  /** The streams, marching in through her plating or back out of it. */
  stepFlow() {
    if (!this.flow) return;
    for (const sec of SECTIONS) {
      const fl = this.flow[sec.k];
      if (!fl || !fl.group.visible) continue;
      const w = this.water[sec.k];
      // At the space of that length with the most sea in it, which is where
      // she is open.
      let zm = (w.z0 + w.z1) / 2, most = 0.004;
      for (const i of this.cells.by[sec.k]) if (this.cellWater[i].f > most) { most = this.cellWater[i].f; zm = (this.cellWater[i].z0 + this.cellWater[i].z1) / 2; }
      // Where it comes in: on the side she was opened on, at the waterline,
      // which is where a hole that matters is. Where it is going: down into
      // whatever is standing in the compartment already.
      const half = this.halfBeam(zm, 0) || this.beam * 0.5;
      const inflow = fl.rate > 0;
      const ax = fl.side * half, ay = 0;
      const bx = fl.side * half * 0.18;
      const by = waterTop(this.lines, Math.max(0.06, most));
      const speed = 0.35 + Math.min(1, Math.abs(fl.rate)) * 1.1;
      fl.marks.forEach((m, i) => {
        // Marching along the run, one behind the other, and round again.
        let u = ((this.time * speed + i / fl.marks.length) % 1);
        if (!inflow) u = 1 - u;
        m.position.set(ax + (bx - ax) * u, ay + (by - ay) * u, zm);
        // Pointing the way the water is going.
        m.rotation.z = Math.atan2(by - ay, bx - ax) * (inflow ? 1 : -1)
          + (fl.side < 0 ? Math.PI : 0);
        // Fading in at the plating and out at the water, so the stream reads
        // as a run rather than as five beads on a wire.
        m.material.opacity = 0.25 + 0.75 * Math.sin(Math.PI * u);
      });
      // Going in is the sea; coming out is the pumps beating it. Every mark
      // carries its own material -- they fade independently along the run --
      // so every one of them has to be told.
      const hue = inflow ? 0xbfeaff : 0x7fe0a0;
      for (const m of fl.marks) m.material.color.setHex(hue);
    }
  }

  dispose() {
    this.renderer.dispose();
    // Its canvas is thrown away with the panel, and a context left alive
    // with it counts against the handful a page may hold: past that the
    // browser drops the oldest, which may be the battle's own.
    this.renderer.forceContextLoss();
  }
}

/**
 * Her lines, off the buffers she is drawn with.
 *
 * A grid: how far out her plating stands at every station along her and every
 * level up her, so the water inside her can be cut to the inside of the ship
 * instead of to a box. Taken once when the board is built, from the same
 * welded meshes the hull is drawn from, so it is her shape and not a guess at
 * it -- a hull with a fine bow and a transom stern comes out with a fine bow
 * and a transom stern.
 *
 * From her keel up to her waterline, and no further, because that is what the
 * water in her is measured against: a compartment the wire calls full holds
 * the volume the simulation gives it, and that is her underwater box (see
 * sectionVolume). Water standing to her waterline is a compartment pressed
 * full, which is the right thing for the board to draw.
 */
export function measureLines(hull) {
  let minZ = Infinity, maxZ = -Infinity, minY = Infinity, maxY = -Infinity;
  const meshes = [];
  const v = new THREE.Vector3();
  hull.traverse((o) => {
    if (!o.isMesh || !o.geometry?.attributes?.position) return;
    if (!meshSection(o)) return;
    meshes.push(o);
    const pos = o.geometry.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld);
      if (v.z < minZ) minZ = v.z;
      if (v.z > maxZ) maxZ = v.z;
      if (v.y < minY) minY = v.y;
      if (v.y > maxY) maxY = v.y;
    }
  });
  if (!meshes.length) return { minZ: -1, maxZ: 1, keel: -1, wl: 0, top: 1, grid: null };
  const keel = minY;
  const wl = 0;
  const grid = new Float32Array(STATIONS * LEVELS);
  for (const o of meshes) {
    const pos = o.geometry.attributes.position;
    for (let p = 0; p < pos.count; p++) {
      v.fromBufferAttribute(pos, p).applyMatrix4(o.matrixWorld);
      if (v.y > wl) continue;
      const s = Math.min(STATIONS - 1, Math.max(0,
        Math.floor((v.z - minZ) / (maxZ - minZ) * STATIONS)));
      const l = Math.min(LEVELS - 1, Math.max(0,
        Math.floor((v.y - keel) / Math.max(0.001, wl - keel) * LEVELS)));
      const a = Math.abs(v.x);
      if (a > grid[s * LEVELS + l]) grid[s * LEVELS + l] = a;
    }
  }
  // A level with nothing in it -- a station where her plating happens to have
  // no vertex at that height -- takes the one below it, so the section is
  // continuous from the keel up rather than pinching to nothing in the middle.
  // Then downward as well, because the flat of her bottom is drawn with far
  // fewer vertices than her side and the lowest levels are the sparse ones.
  for (let s = 0; s < STATIONS; s++) {
    let last = 0;
    for (let l = 0; l < LEVELS; l++) {
      const at = s * LEVELS + l;
      if (grid[at] <= 0.01) grid[at] = last;
      else last = grid[at];
    }
    last = 0;
    for (let l = LEVELS - 1; l >= 0; l--) {
      const at = s * LEVELS + l;
      if (grid[at] <= 0.01) grid[at] = last * 0.6;
      else last = grid[at];
    }
  }
  return { minZ, maxZ, keel, wl, top: maxY, grid };
}

/**
 * How high the water stands in a compartment that is `f` full.
 *
 * Between her keel and her waterline, because that is what the wire's figure
 * is a fraction of: the simulation measures a compartment's volume as her
 * underwater box (see sectionVolume), so pressed full means full to her
 * waterline. Filling to her main deck instead drew a ship reported half full
 * with the sea standing well above the sea she is floating in.
 */
export function waterTop(lines, f) {
  const k = Math.max(0, Math.min(1, f));
  return lines.keel + (lines.wl - lines.keel) * k;
}

/** How far out her plating stands at a station and a height. */
export function halfBeamAt(lines, z, y) {
  if (!lines.grid) return 1;
  const s = Math.min(STATIONS - 1, Math.max(0,
    Math.floor((z - lines.minZ) / (lines.maxZ - lines.minZ) * STATIONS)));
  const l = Math.min(LEVELS - 1, Math.max(0,
    Math.floor((y - lines.keel) / Math.max(0.001, lines.wl - lines.keel) * LEVELS)));
  return lines.grid[s * LEVELS + l];
}

/**
 * The water in one compartment, filled to a height.
 *
 * Written straight into the buffer rather than made again: the level moves
 * every frame a compartment is filling, and a new geometry a frame is a new
 * upload a frame for nothing.
 */
export function fillTo(geo, lines, z0, z1, y, n = 10) {
  const verts = [];
  const at = (j) => z0 + (z1 - z0) * (j / n);
  const quad = (a, b, c, d) => {
    verts.push(...a, ...b, ...c, ...a, ...c, ...d);
  };
  for (let j = 0; j < n; j++) {
    const za = at(j), zb = at(j + 1);
    const ba = halfBeamAt(lines, za, y), bb = halfBeamAt(lines, zb, y);
    const ka = halfBeamAt(lines, za, lines.keel), kb = halfBeamAt(lines, zb, lines.keel);
    const k = lines.keel;
    // Starboard side, port side, the bottom and the top, each following her
    // section: the water is the shape of the room it is standing in.
    quad([ka, k, za], [ba, y, za], [bb, y, zb], [kb, k, zb]);
    quad([-kb, k, zb], [-bb, y, zb], [-ba, y, za], [-ka, k, za]);
    quad([-ka, k, za], [ka, k, za], [kb, k, zb], [-kb, k, zb]);
    quad([-ba, y, za], [-bb, y, zb], [bb, y, zb], [ba, y, za]);
  }
  // The two ends of it, so a compartment half full does not look through into
  // the next one.
  for (const [z, s] of [[z0, -1], [z1, 1]]) {
    const b = halfBeamAt(lines, z, y);
    const kb = halfBeamAt(lines, z, lines.keel);
    const k = lines.keel;
    if (s > 0) quad([-kb, k, z], [-b, y, z], [b, y, z], [kb, k, z]);
    else quad([kb, k, z], [b, y, z], [-b, y, z], [-kb, k, z]);
  }
  setPositions(geo, verts);
}

/** The surface of the water in one compartment: a sheet at her own section. */
function capAt(geo, lines, z0, z1, y, n = 10) {
  const verts = [];
  for (let j = 0; j < n; j++) {
    const za = z0 + (z1 - z0) * (j / n);
    const zb = z0 + (z1 - z0) * ((j + 1) / n);
    const ba = halfBeamAt(lines, za, y), bb = halfBeamAt(lines, zb, y);
    verts.push(-ba, y, za, ba, y, za, bb, y, zb);
    verts.push(-ba, y, za, bb, y, zb, -bb, y, zb);
  }
  setPositions(geo, verts);
}

/** An arrowhead, pointing along +x, for the streams. */
function chevron(r) {
  const geo = new THREE.BufferGeometry();
  setPositions(geo, [
    r, 0, 0, -r * 0.7, r * 0.7, 0, -r * 0.25, 0, 0,
    r, 0, 0, -r * 0.25, 0, 0, -r * 0.7, -r * 0.7, 0,
  ]);
  return geo;
}

/**
 * Put a list of triangles into a buffer, growing it only when it must.
 *
 * No normals: everything the board draws is unlit -- it is a hologram, and a
 * hologram is not shaded by anything -- so working them out for the water
 * every time the level moves would be a per-frame cost for a buffer nothing
 * reads.
 */
function setPositions(geo, verts) {
  const have = geo.attributes.position;
  if (have && have.array.length === verts.length) {
    have.array.set(verts);
    have.needsUpdate = true;
  } else {
    geo.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3));
  }
  geo.computeBoundingSphere();
}

/**
 * Make one of her hologram materials a hologram: a scan of light that runs
 * down her length, faint scanlines up her, plating that glows where a fire is
 * on it (`userData.heat`, 0 to 1) and goes the colour of the sea below the
 * water standing in the space inside her there (`cellZ`, `cellY`), where
 * `userData.wet` is 1.
 * Still a MeshBasicMaterial, so its colour and opacity are set as before.
 */
function holoize(mat, U, glass = false) {
  mat.userData.heat = { value: 0 };
  mat.userData.wet = { value: 0 };
  mat.onBeforeCompile = (sh) => {
    sh.uniforms.uTime = U.time;
    sh.uniforms.uScan = U.scan;
    sh.uniforms.uSpan = U.span;
    sh.uniforms.uRigInv = U.rigInv;
    sh.uniforms.uHeat = mat.userData.heat;
    sh.uniforms.uWet = mat.userData.wet;
    sh.uniforms.uCellZ = U.cellZ;
    sh.uniforms.uCellY = U.cellY;
    sh.vertexShader = `uniform mat4 uRigInv;\nuniform float uWet, uCellZ[${CELLS_MAX}], uCellY[${CELLS_MAX}];\nvarying vec3 vHP;\nvarying float vSea;\nvarying vec3 vEye;\n` + sh.vertexShader.replace(
      '#include <begin_vertex>',
      '#include <begin_vertex>\n  vHP = (uRigInv * modelMatrix * vec4(transformed, 1.0)).xyz;\n  vEye = (modelViewMatrix * vec4(transformed, 1.0)).xyz;'
      + `\n  vSea = -1e4;\n  if (uWet > 0.5) for (int i = 0; i < ${CELLS_MAX}; i++) if (vHP.z >= uCellZ[i]) { vSea = uCellY[i]; break; }`);
    sh.fragmentShader = 'uniform float uTime, uScan, uSpan, uHeat;\nvarying vec3 vHP;\nvarying float vSea;\nvarying vec3 vEye;\n'
      + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  float band = exp(-pow((vHP.z - uScan) / max(0.5, uSpan), 2.0));
  float lines = 0.78 + 0.22 * step(0.45, fract(vHP.y * 0.8 - uTime * 0.35));
  ${glass ? `// The way this plate faces, off the plate itself: lit from over the eye's
  // shoulder, and bright where she turns away.
  vec3 fn = normalize(cross(dFdx(vEye), dFdy(vEye)));
  if (dot(fn, vEye) > 0.0) fn = -fn;
  float lit = max(0.0, dot(fn, normalize(vec3(-0.35, 0.75, 0.55))));
  float rim = 1.0 - max(0.0, dot(fn, normalize(-vEye)));
  diffuseColor.rgb *= 0.35 + 1.1 * lit + 0.9 * rim * rim;
  diffuseColor.a *= 0.55 + 0.5 * lit + 0.6 * rim * rim;` : ''}
  diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.82, 0.98, 1.0), band * ${glass ? '0.22' : '0.6'});
  diffuseColor.a *= lines * (1.0 + band * ${glass ? '0.5' : '1.6'});
  if (vHP.y < vSea) {
    float d = clamp((vSea - vHP.y) * 0.5, 0.0, 1.0);
    float ripple = 0.93 + 0.07 * sin(vHP.z * 0.9 + uTime * 2.4);
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.02, 0.2, 1.0) * ripple, 0.55 + 0.3 * d);
    diffuseColor.a = max(diffuseColor.a, 0.34);
  }
  if (uHeat > 0.001) {
    float fl = 0.55 + 0.45 * sin(uTime * 9.0 + vHP.z * 0.8 + vHP.y * 1.7) * sin(uTime * 5.7 - vHP.x * 2.3 + vHP.z * 0.31);
    vec3 hot = mix(vec3(0.8, 0.02, 0.003), vec3(1.0, 0.36, 0.03), fl);
    // (A small fire is its flames; only a big one has her plating glowing.)
    float h = smoothstep(${glass ? '0.45, 1.1' : '0.0, 1.0'}, uHeat);
    diffuseColor.rgb = mix(diffuseColor.rgb, hot, min(0.92, h * 1.25));
    diffuseColor.a = mix(diffuseColor.a, 0.22 + 0.35 * fl, h * 0.8);
  }`);
  };
  mat.customProgramCacheKey = () => (glass ? 'dmg-glass-3' : 'dmg-holo-3');
}

/** Her plating burnt round a hit: brightest at the hole, gone at the edge of what it tore. `aHit` is the place and how far. */
function scorch(colour, opacity) {
  return new THREE.ShaderMaterial({
    uniforms: { uColor: { value: new THREE.Color(colour) }, uOpacity: { value: opacity } },
    vertexShader: `attribute vec4 aHit; varying vec3 vP; varying vec4 vHit;
void main() { vP = position; vHit = aHit; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform vec3 uColor; uniform float uOpacity; varying vec3 vP; varying vec4 vHit;
void main() {
  float d = distance(vP, vHit.xyz) / vHit.w;
  if (d > 1.0) discard;
  gl_FragColor = vec4(uColor, uOpacity * (1.0 - smoothstep(0.35, 1.0, d)));
}`,
    transparent: true, side: THREE.DoubleSide, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1,
  });
}

/**
 * The sea inside her: a body of it, or the sheet on top. Light moving
 * through it, and on the sheet a ripple running across, so it reads as water
 * rather than as a blue box.
 */
function waterMaterial(U, colour, opacity, surface) {
  return new THREE.ShaderMaterial({
    uniforms: {
      uTime: U.time, uColor: { value: new THREE.Color(colour) },
      uOpacity: { value: opacity },
    },
    vertexShader: `varying vec3 vP;
void main() { vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float uTime, uOpacity; uniform vec3 uColor; varying vec3 vP;
void main() {
  float c = sin(vP.z * 0.55 + uTime * 1.7) * sin(vP.x * 1.3 - uTime * 1.1) + sin(vP.z * 1.3 - vP.x * 0.7 + uTime * 2.3) * 0.5;
  ${surface
    ? 'float r = 0.5 + 0.5 * sin(vP.z * 1.6 - uTime * 3.0 + sin(vP.x * 2.0) * 1.5); vec3 col = mix(uColor, vec3(1.0), r * 0.3 + c * 0.08); float a = uOpacity * (0.75 + 0.25 * r);'
    : 'vec3 col = uColor * (0.9 + 0.1 * c); float a = uOpacity * (0.85 + 0.15 * c);'}
  gl_FragColor = vec4(col, a);
}`,
    transparent: true, side: THREE.DoubleSide, depthWrite: false,
  });
}

/**
 * A tongue of flame: white-gold at its root, orange, and red at its tip where
 * it thins out, flickering up its length.
 */
function flameMaterial(U) {
  return new THREE.ShaderMaterial({
    uniforms: { uTime: U.time },
    vertexShader: `varying vec2 vUv; varying vec3 vW;
void main() { vUv = uv; vW = (modelMatrix * vec4(position, 1.0)).xyz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float uTime; varying vec2 vUv; varying vec3 vW;
void main() {
  float y = vUv.y;
  float f = 0.75 + 0.25 * sin(uTime * 14.0 + vW.x * 3.0 + vW.z * 2.0 + y * 9.0);
  vec3 col = mix(vec3(1.0, 0.86, 0.35), vec3(1.0, 0.42, 0.06), smoothstep(0.0, 0.4, y));
  col = mix(col, vec3(0.8, 0.08, 0.02), smoothstep(0.4, 1.0, y));
  float a = (1.0 - smoothstep(0.5, 1.0, y)) * 0.95 * f;
  gl_FragColor = vec4(col, a);
}`,
    transparent: true, side: THREE.DoubleSide, depthWrite: false,
  });
}
