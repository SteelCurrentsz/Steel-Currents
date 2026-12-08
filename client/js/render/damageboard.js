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
 * What the shell did, in one word, from the simulation's own name for the hit.
 *
 * `none` is a round that struck her and did not get in; `dent` opened her
 * plating without defeating her armour; `pen` got in. See resolveShellHit.
 */
export const MARK_KIND = {
  shatter: 'none', ricochet: 'none', splash: 'none',
  he: 'dent',
  pen: 'pen', citadel: 'pen', overpen: 'pen', torpedo: 'pen',
  bomb: 'pen', magazine: 'pen', cook: 'pen',
};

/**
 * The compartments inside her, as fractions of her half-length.
 *
 * A warship is not five boxes. She is boiler rooms and engine rooms in the
 * middle of her, magazines under her turrets, shell rooms over the magazines
 * and the steering gear right aft under the counter -- and which of those the
 * sea has got into is the whole question when she is holed. `t0` and `t1` are
 * stations, forward positive, in fractions of her half-length; `lo` and `hi`
 * are heights as fractions of her depth from keel to main deck; `k` is the
 * length of hull the compartment belongs to, so it takes its condition from
 * the same figure the simulation keeps.
 *
 * These are the standard arrangement rather than any one ship's plans: engines
 * abaft the boilers, magazines under the turrets they feed, steering gear aft
 * of the after magazine. Every ship in the game is laid out that way, because
 * every ship of the period was.
 */
export const ROOMS = [
  { name: 'Forward magazine', k: 'fwd', t0: 0.26, t1: 0.50, lo: 0.0, hi: 0.34 },
  { name: 'Forward shell room', k: 'fwd', t0: 0.28, t1: 0.48, lo: 0.34, hi: 0.58 },
  { name: 'Boiler room', k: 'mid', t0: 0.02, t1: 0.19, lo: 0.0, hi: 0.62 },
  { name: 'Engine room', k: 'mid', t0: -0.18, t1: 0.0, lo: 0.0, hi: 0.58 },
  { name: 'After magazine', k: 'aft', t0: -0.52, t1: -0.30, lo: 0.0, hi: 0.34 },
  { name: 'After shell room', k: 'aft', t0: -0.50, t1: -0.32, lo: 0.34, hi: 0.58 },
  { name: 'Steering gear', k: 'stern', t0: -0.88, t1: -0.72, lo: 0.0, hi: 0.42 },
];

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
    this.hull.traverse((o) => {
      if (!o.isMesh) return;
      // Normal blending, not additive: a wireframe hull drawn additively over
      // itself saturates, and what came out was a white slug rather than a
      // ship. Her shape has to survive being lit from inside.
      // Her plating carries the reading and everything else is context: her
      // frames, her machinery, her boats and her masts are held right back, or
      // the whole ship is a ball of wire at the size this panel is and the one
      // compartment that has been opened is lost in it.
      const mat = new THREE.MeshBasicMaterial({
        color: NEUTRAL, wireframe: true, transparent: true, opacity: 0.075,
        depthWrite: false,
      });
      o.material = mat;
      holoize(mat, this.U);
      let k = meshSection(o);
      if (k) {
        mat.opacity = 0.22;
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
    // The arsenal's hologram never shows a hole, so it does not pay for this.
    this.plateBins = null;
    if (!this.plain) this.indexPlating();
    this.rig.add(this.hull);

    // The bulkheads she is divided by, drawn at her own section rather than as
    // a rectangle the full beam: the division between one compartment and the
    // next is a real place on the ship and it is worth seeing where it is.
    this.parts = {};
    for (const sec of SECTIONS) {
      if (sec.from === null) continue;
      const half = this.len / 2;
      const z0 = Math.max(-1, sec.from) * half;
      const z1 = Math.min(1, sec.to) * half;
      this.parts[sec.k] = { z0, z1 };
      const bh = new THREE.Mesh(
        sectionPlane(this.lines, z1),
        new THREE.MeshBasicMaterial({
          color: 0x7fd4ec, transparent: true, opacity: 0.16,
          side: THREE.DoubleSide, depthWrite: false,
        }),
      );
      this.rig.add(bh);
    }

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

    // The sea in her: one body per compartment, cut to the inside of the ship
    // at that station, standing in the bottom of her and rising as she floods.
    for (const sec of SECTIONS) {
      if (sec.from === null) continue;
      const { z0, z1 } = this.parts[sec.k];
      const body = new THREE.Mesh(new THREE.BufferGeometry(),
        waterMaterial(this.U, 0x1b5fc4, 0.55, false));
      body.visible = false;
      body.renderOrder = 2;
      this.rig.add(body);
      // The surface of it. A body of blue inside a blue ship is hard to read
      // at the size this panel is; a bright sheet where the water actually
      // stands is not, and that level is the number a damage control officer
      // is after.
      const top = new THREE.Mesh(new THREE.BufferGeometry(),
        waterMaterial(this.U, 0x9fe6ff, 0.85, true));
      top.visible = false;
      top.renderOrder = 3;
      this.rig.add(top);
      this.water[sec.k] = { body, top, z0, z1, level: 0 };
    }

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
        f.position.set((((i * 53) % 100) / 100 - 0.5) * hw * 1.2, y, mid + dz);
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

    // Where she has been holed. Marks are added as the hits come in.
    this.marks = new THREE.Group();
    this.rig.add(this.marks);
    // Her own plating, lit where it has been holed. See paintHole.
    this.holo = new THREE.Group();
    this.rig.add(this.holo);
    this.holoMat = {
      pen: [
        new THREE.MeshBasicMaterial({ color: 0xff2a1a, wireframe: true, transparent: true, opacity: 0.95, depthTest: false, depthWrite: false }),
        new THREE.MeshBasicMaterial({ color: 0xff2a1a, transparent: true, opacity: 0.4, depthTest: false, depthWrite: false, side: THREE.DoubleSide }),
      ],
      dent: [
        new THREE.MeshBasicMaterial({ color: 0xffa03a, wireframe: true, transparent: true, opacity: 0.85, depthTest: false, depthWrite: false }),
        new THREE.MeshBasicMaterial({ color: 0xffa03a, transparent: true, opacity: 0.25, depthTest: false, depthWrite: false, side: THREE.DoubleSide }),
      ],
    };
    this.hitKey = null;
    // Big enough to read at this range, and drawn over the hull rather than
    // behind it: a hole you cannot see is not much of a damage board.
    // A circle on her plating where the round struck, because that is what a
    // hit looks like on a damage report: a ring drawn round the place, not a
    // bead stuck to her side.
    const mr = Math.max(2, this.beam * 0.11);
    this.markGeo = new THREE.RingGeometry(mr * 0.52, mr, 18);
    // Three of them, and what tells them apart is what the shell did rather
    // than where it landed.
    //
    //   white   struck her and did not get in -- shattered on the armour, or
    //           came off it at too fine an angle to bite
    //   orange  opened her plating and did not defeat her armour: she is
    //           dented and holed there and her armour held
    //   red     got in -- through the belt, through the deck, or under her
    //
    // It used to be the height of the hole that chose the colour, which told a
    // captain something he could already see and nothing at all about whether
    // his armour was doing its job.
    this.markMat = {
      none: new THREE.MeshBasicMaterial({
        color: 0xffffff, transparent: true, opacity: 0.92, depthTest: false,
        side: THREE.DoubleSide,
      }),
      dent: new THREE.MeshBasicMaterial({
        color: 0xffa03a, transparent: true, opacity: 0.95, depthTest: false,
        side: THREE.DoubleSide,
      }),
      pen: new THREE.MeshBasicMaterial({
        color: 0xff3a2a, transparent: true, opacity: 0.97, depthTest: false,
        side: THREE.DoubleSide,
      }),
    };
    // And a ring round the ring for one below her waterline, because that is
    // where the sea is getting in and it is a different problem.
    this.wetGeo = new THREE.RingGeometry(mr * 1.25, mr * 1.55, 18);
    // The hole itself, filled in inside the ring: the spot it went in, solid,
    // and no wider than the ring round it -- that piece of her, and not the
    // length of hull it happens to be in.
    this.patchGeo = new THREE.CircleGeometry(mr * 0.54, 22);
    this.patchMat = {
      dent: new THREE.MeshBasicMaterial({
        color: 0xffa03a, transparent: true, opacity: 0.32, depthTest: false,
        side: THREE.DoubleSide, depthWrite: false,
      }),
      pen: new THREE.MeshBasicMaterial({
        color: 0xff2a1a, transparent: true, opacity: 0.9, depthTest: false,
        side: THREE.DoubleSide, depthWrite: false,
      }),
    };
    this.wetMat = new THREE.MeshBasicMaterial({
      color: 0x4fd2ff, transparent: true, opacity: 0.8, depthTest: false,
      side: THREE.DoubleSide,
    });

    this.frame(this.len);
  }

  /** Stand off far enough to see the whole of her. */
  frame(len) {
    this.dist = len * 1.15;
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
    for (const r of ROOMS) {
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
      mesh.renderOrder = 1;
      this.rig.add(mesh);
      this.rooms.push({ mesh, mat, k: r.k, name: r.name, y0, y1, z0, z1, hw: w / 2, hits: 0 });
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

  /**
   * A hole in her, at the point on her own hull where the shell went in.
   *
   * Wherever it went in. A hole used to be pushed out onto her side whatever
   * the shell had actually hit, so a bomb through her quarterdeck and a shell
   * into her bridge both came out as marks on her waterline -- which is the
   * one place neither of them was. Her plating is measured, so the mark can be
   * put on the plating nearest where the round stopped: her side, her deck or
   * her upperworks, as the case may be.
   */
  /**
   * Every hole she has, off the battle: `[lx, ly, lz, kind]` each, in her own
   * frame. Drawn afresh whenever the list or the ship on the board changes,
   * so a board rebuilt for another ship and back does not lose her holes.
   */
  setHits(key, list) {
    const k = `${key}|${this.classId}|${list ? list.v || list.length : 0}`;
    if (k === this.hitKey || !this.marks) return;
    this.hitKey = k;
    this.marks.clear();
    for (const o of this.holo.children) o.geometry.dispose();
    this.holo.clear();
    for (const h of list || []) this.hole(h[0], h[1], h[2], h[3]);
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
   * The plating round a hole, drawn in the hologram itself: the triangles of
   * her own hull within reach of it, red for a round that got in and orange
   * for one her armour stopped. That piece of her, and nothing round it.
   */
  paintHole(x, y, z, r, what) {
    const mats = this.holoMat && this.holoMat[what];
    if (!mats || !this.plateBins) return;
    const { BIN, bins } = this.plateBins;
    const out = [];
    const r2 = r * r;
    for (let b = Math.floor((z - r) / BIN) - 1; b <= Math.floor((z + r) / BIN) + 1; b++) {
      const list = bins.get(b);
      if (!list) continue;
      for (let i = 0; i < list.length; i += 9) {
        let near = false;
        for (let j = 0; j < 9 && !near; j += 3) {
          const dx = list[i + j] - x, dy = list[i + j + 1] - y, dz = list[i + j + 2] - z;
          near = dx * dx + dy * dy + dz * dz < r2;
        }
        if (near) for (let j = 0; j < 9; j++) out.push(list[i + j]);
      }
    }
    if (!out.length) return;
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(out, 3));
    for (const [i, m] of mats.entries()) {
      const mesh = new THREE.Mesh(geo, m);
      mesh.renderOrder = 4 - i;
      this.holo.add(mesh);
    }
  }

  hole(lx, ly, lz, kind = 'pen') {
    while (this.marks.children.length > 90) {
      this.marks.remove(this.marks.children[0]);
    }
    const wet = ly < 0.4;
    const what = MARK_KIND[kind] || 'pen';
    const m = new THREE.Mesh(this.markGeo, this.markMat[what]);
    m.renderOrder = 3;
    const half = this.halfBeam(lz, ly);
    // Out onto her side only if it was in her side. A round that stopped near
    // her centreline was in her deck or her upperworks and the mark belongs
    // where it stopped.
    const out = Math.abs(lx) > half * 0.55;
    const y = Math.max(-this.draft * 1.1, Math.min(this.lines.top, ly));
    const g = new THREE.Group();
    g.position.set(out ? Math.sign(lx || 1) * half : lx, y, lz);
    // Lying on the plating it went through: on her side the circle faces
    // outboard, on her deck it faces up. A ring drawn edge-on to the eye is a
    // line, which is no mark at all.
    if (out) g.rotation.y = Math.sign(lx || 1) * Math.PI / 2;
    else g.rotation.x = -Math.PI / 2;
    // And her own plating there, lit in the hologram: as far round the hole
    // as the round tore it open.
    const tore = { citadel: 5, torpedo: 7, bomb: 4.5, magazine: 9, cook: 4, overpen: 2.4, he: 2.2 }[kind] ?? 3.2;
    this.paintHole(g.position.x, g.position.y, g.position.z, Math.max(tore, this.beam * 0.05), what);
    g.add(m);
    if (this.patchMat[what]) {
      const p = new THREE.Mesh(this.patchGeo, this.patchMat[what]);
      p.renderOrder = 2;
      g.add(p);
    }
    // The red is the spot it went in and nothing else. The room it went into
    // used to light up as well, and a room is the length of a compartment --
    // a whole engine room, a whole magazine -- so one round turned a third of
    // her red and the spot it struck was lost in it.
    if (wet) {
      const w = new THREE.Mesh(this.wetGeo, this.wetMat);
      w.renderOrder = 3;
      g.add(w);
    }
    this.marks.add(g);
  }

  /** Her half-beam at a station and a height, off her own plating. */
  halfBeam(z, y) {
    return halfBeamAt(this.lines, z, y);
  }

  /**
   * How much sea is in each compartment, in tenths.
   *
   * Drawn as water standing in the shape of the inside of her: a body cut to
   * her own section at every station of the compartment, filling from the keel
   * up. It is the one thing a damage control officer actually needs to see and
   * the one thing a row of hit-point bars cannot show him.
   */
  setWater(wt) {
    if (!wt || !this.water) return;
    // Kept, so the rooms inside her can be drowned off the same figures on the
    // same frame rather than a frame behind. See drownRooms.
    this.wt = wt;
    SECTIONS.forEach((sec, i) => {
      const w = this.water[sec.k];
      if (!w) return;
      const f = Math.max(0, Math.min(1, (wt[i] || 0) / 100));
      w.level = f;
      const on = f > 0.01;
      if (!on) w.y = null;
      w.body.visible = on;
      w.top.visible = on;
      if (!on) return;
      // Only when it has moved enough to see: the geometry is rebuilt from her
      // lines, and rebuilding it for a thousandth of a metre a frame is work
      // nobody is going to look at.
      if (Math.abs(f - (w.drawn ?? -1)) < 0.0015) return;
      w.drawn = f;
      const y = waterTop(this.lines, f);
      fillTo(w.body.geometry, this.lines, w.z0, w.z1, y);
      capAt(w.top.geometry, this.lines, w.z0, w.z1, y);
      w.body.material.uniforms.uOpacity.value = 0.4 + f * 0.3;
      w.y = y;
    });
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
      p.mat.opacity = 0.2;
      p.mat.userData.heat.value = heat(p.k, false);
      const w = p.k !== 'works' && this.water && this.water[p.k];
      p.mat.userData.wet.value = w && w.y != null ? w.y : -1e4;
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
      const i = SECTIONS.findIndex((q) => q.k === r.k);
      if (i < 0) continue;
      const level = waterTop(this.lines, Math.max(0, Math.min(1, (wt[i] || 0) / 100)));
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
    if (this.canvas.width !== w || this.canvas.height !== h) {
      this.renderer.setSize(w, h, false);
      this.camera.aspect = w / Math.max(1, h);
      this.camera.updateProjectionMatrix();
    }
    const d = this.dist / this.zoom;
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
      const zm = (w.z0 + w.z1) / 2;
      // Where it comes in: on the side she was opened on, at the waterline,
      // which is where a hole that matters is. Where it is going: down into
      // whatever is standing in the compartment already.
      const half = this.halfBeam(zm, 0) || this.beam * 0.5;
      const inflow = fl.rate > 0;
      const ax = fl.side * half, ay = 0;
      const bx = fl.side * half * 0.18;
      const by = waterTop(this.lines, Math.max(0.06, w.level || 0));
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
export function fillTo(geo, lines, z0, z1, y) {
  const n = 10;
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
function capAt(geo, lines, z0, z1, y) {
  const n = 10;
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

/** A bulkhead at a station, cut to her section there. */
function sectionPlane(lines, z) {
  const geo = new THREE.BufferGeometry();
  const verts = [];
  const k = lines.keel;
  for (let l = 0; l < LEVELS; l++) {
    const y0 = k + (lines.wl - k) * (l / LEVELS);
    const y1 = k + (lines.wl - k) * ((l + 1) / LEVELS);
    const b0 = halfBeamAt(lines, z, y0), b1 = halfBeamAt(lines, z, y1);
    verts.push(-b0, y0, z, b0, y0, z, b1, y1, z);
    verts.push(-b0, y0, z, b1, y1, z, -b1, y1, z);
  }
  setPositions(geo, verts);
  return geo;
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
 * water standing inside her (`userData.wet`, a height in her own frame).
 * Still a MeshBasicMaterial, so its colour and opacity are set as before.
 */
function holoize(mat, U) {
  mat.userData.heat = { value: 0 };
  mat.userData.wet = { value: -1e4 };
  mat.onBeforeCompile = (sh) => {
    sh.uniforms.uTime = U.time;
    sh.uniforms.uScan = U.scan;
    sh.uniforms.uSpan = U.span;
    sh.uniforms.uRigInv = U.rigInv;
    sh.uniforms.uHeat = mat.userData.heat;
    sh.uniforms.uWet = mat.userData.wet;
    sh.vertexShader = 'uniform mat4 uRigInv;\nvarying vec3 vHP;\n' + sh.vertexShader.replace(
      '#include <begin_vertex>',
      '#include <begin_vertex>\n  vHP = (uRigInv * modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = 'uniform float uTime, uScan, uSpan, uHeat, uWet;\nvarying vec3 vHP;\n'
      + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  float band = exp(-pow((vHP.z - uScan) / max(0.5, uSpan), 2.0));
  float lines = 0.78 + 0.22 * step(0.45, fract(vHP.y * 0.8 - uTime * 0.35));
  diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.82, 0.98, 1.0), band * 0.6);
  diffuseColor.a *= lines * (1.0 + band * 1.6);
  if (vHP.y < uWet) {
    float d = clamp((uWet - vHP.y) * 0.5, 0.0, 1.0);
    float ripple = 0.85 + 0.15 * sin(vHP.z * 0.9 + uTime * 2.4);
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.02, 0.2, 1.0) * ripple, 0.55 + 0.3 * d);
    diffuseColor.a = max(diffuseColor.a, 0.34);
  }
  if (uHeat > 0.001) {
    float fl = 0.55 + 0.45 * sin(uTime * 9.0 + vHP.z * 0.8 + vHP.y * 1.7) * sin(uTime * 5.7 - vHP.x * 2.3 + vHP.z * 0.31);
    vec3 hot = mix(vec3(0.8, 0.02, 0.003), vec3(1.0, 0.36, 0.03), fl);
    float h = clamp(uHeat, 0.0, 1.0);
    diffuseColor.rgb = mix(diffuseColor.rgb, hot, min(0.92, h * 1.25));
    diffuseColor.a = mix(diffuseColor.a, 0.22 + 0.35 * fl, h * 0.8);
  }`);
  };
  mat.customProgramCacheKey = () => 'dmg-holo-1';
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
    : 'vec3 col = uColor * (0.85 + 0.25 * c); float a = uOpacity * (0.85 + 0.15 * c);'}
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
