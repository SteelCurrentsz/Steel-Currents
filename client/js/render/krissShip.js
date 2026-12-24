// A ship off one of the owner's whole-ship models, as build/kriss-hull.mjs
// cuts it: her hull, bridge, funnels, masts and deckhouses one painted mesh,
// and every mounting of hers the model draws -- turrets, gunhouses, banks of
// tubes, light guns -- in the frame of its own mounting, so that it trains and
// its barrels elevate; and, built here, whatever her datasheet carries that
// the model does not draw, her depth charge gear, her armour and her insides.
//
// Each such ship is a few lines (shimakaze.js, fubuki.js and the rest) that
// hand this her data module and what about her is her own: which of the
// model's mountings are her main battery, which her tubes, where her citadel
// runs. What is built here is the same for all of them:
//
//   * her main battery, each turret of her datasheet on the model's own
//     mounting nearest where the datasheet stands it;
//   * her secondaries and her light guns, each either the model's own (a
//     battery with `piece`, naming the kind it was cut as) or, where the model
//     has none, the fleet's own mounting of it (`build`, naming one of the
//     builders below), stood on her deck;
//   * her banks of tubes, the model's, firing on the simulation's clock;
//   * her depth charge rails and throwers where her datasheet stands them;
//   * her screws, the model's, which turn;
//   * her armour and her interior, fitted to her own lines.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as THREE from '../../../vendor/three.module.js';
import { arm, idleStow } from './mounts.js';
import { cutCards } from './cards.js';
import { mergeStatic, mergeMoving } from './merge.js';
import { dressShip, steelMap, woodMap, finish } from './textures.js';
import { satsumaMaps } from './satsumaLook.js';
import { buildInterior, bySection } from './interior.js';
import { bottomHold } from './bottomHold.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { lightMounts } from '../../../shared/sim.js';
import { box, cyl, strip, sheet } from './shipkit.js';
import { decodeSlices, heldWhileBuilding, decodePiece, surfaceOf } from './sculpt.js';
import { fiveInch38, fiveInch25, quadBofors, twinBofors, oerlikon, twinOerlikon } from './usnguns.js';
import { phalanx } from './phalanx.js';
import { triple25, twin25, single25 } from './ijnguns.js';
import { threeSeven, twoCm } from './kmguns.js';
import { fitTubes } from './tubes.js';

/** The fleet's own mountings, for a gun the model does not draw: (g, M, x, y, z, ry) => mounting. */
const BUILDERS = {
  fiveInch38, fiveInch25, quadBofors, twinBofors, oerlikon, twinOerlikon,
  triple25: (g, M, x, y, z, ry) => triple25(g, M, x, y + 0.3, z, ry),
  twin25: (g, M, x, y, z, ry) => twin25(g, M, x, y + 0.26, z, ry),
  single25: (g, M, x, y, z, ry) => single25(g, M, x, y, z, ry),
  threeSeven, twoCm, phalanx,
  twoCmSingle: (g, M, x, y, z, ry) => twoCm(g, M, x, y, z, ry, false),
};

/**
 * Everything about one ship. `id` is her class; `data` her hull data module
 * (`import * as D from './<ship>Hull.data.js'`); `paints` the colours of what
 * is built here (her guns, her gear); `main`, `tubes` the kinds her model's
 * turrets and banks were cut as; `armour` where her citadel runs:
 * `{ citadel: [z0, z1], deck, foot, inset, barbette, rows, stations, hug }`. `own` is for a ship
 * whose model draws less than she carries (the Surcouf's): `own.turrets(g,
 * ctx)` builds her main battery and `own.mountings(g, ctx)` the rest of her
 * guns and tubes -- `{ sec, aa, torp, caps }` -- in place of the model's, and
 * `own.after(g, ctx)` works whatever moves on her once they are built, and
 * `own.light(g, battery, spec, ctx, seat)` may build any one mounting of her
 * light battery itself (or return nothing for the model's own), on the seat
 * her model cut for the one it stands in place of (none for one on a
 * turret's roof, `spec.turret`).
 * `floor` is how far over her keel line her insides start: a model whose
 * keel is a bar under a rounder bottom (the Surcouf's) wants them higher.
 * `house` is her bridge structure's inside given by hand (houseInside in
 * interior.js), for a ship the walk up her upperworks finds no room in.
 * `look` is the maps her steel and teak are drawn with, and `sidePaint` the colour her model
 * paints her side, where that look has a picture of the whole of it (germanLook.js).
 * `skin` is her model itself (see skin.js), drawn in place of the painted
 * hull, mountings and screws cut here: what is cut still stands for her in
 * everything the game reckons with, and in her tests.
 */
export function krissShip({ id, data, paints = {}, main = 'main', tubes = 'tubes', armour: arm0 = {}, gear = {}, own = {}, floor = 0.12, skin = null, look = null, sidePaint = null, weathered = false, lift = true, pieces = {}, holdBottom = false, house = null }) {
  const D = data;
  const CLS = SHIP_CLASSES[id];
  const LOA = CLS.hull.length;
  const BEAM = CLS.hull.beam;
  const P = {
    steel: 0x7c8086, steelDark: 0x55595e, gun: 0x7c8086, gunDark: 0x4a4e53,
    deckDark: 0x5a4a3c, canvas: 0x8c8a7c, glass: 0x25303a, armour: 0x4d555c,
    brass: 0x9c7f4a, boat: 0x8a8b86, cave: 0x1c1c1c, ...paints,
  };
  const MATS = {};
  const M = new Proxy({}, { get: (_, k) => { if (!MATS[k]) MATS[k] = new THREE.MeshLambertMaterial({ color: P[k] ?? P.steel }); return MATS[k]; } });

  // ------------------------------------------------------- her hull ----
  const slices = heldWhileBuilding(() => decodeSlices(D.HULL_B64));
  const surface = surfaceOf(D.SURFACE);
  let meanPaint = null;
  function paintMean() {
    if (meanPaint !== null) return meanPaint;
    let sum = 0, n = 0;
    for (const geo of slices()) {
      const c = geo.getAttribute('color');
      const p = geo.getAttribute('position');
      if (!c) continue;
      for (let i = 0; i < c.count; i++) {
        if (p && p.getY(i) < 0.3) continue;
        sum += 0.2126 * c.getX(i) + 0.7152 * c.getY(i) + 0.0722 * c.getZ(i);
        n++;
      }
    }
    meanPaint = n ? sum / n : 0;
    return meanPaint;
  }
  let mats = null;
  function materials() {
    if (mats) return mats;
    // `look: 'satsuma'`: the Satsuma's weathered plating and teak (see
    // satsumaLook.js), for a ship built afresh with no pictures of her own.
    // A function there: the maps of a look of its own (germanLook.js).
    const L = look === 'satsuma' ? satsumaMaps({ weathered }) : typeof look === 'function' ? look() : null;
    const plate = (L && L.steel) || steelMap();
    const planks = (L && L.wood) || woodMap();
    mats = {
      plating: new THREE.MeshPhongMaterial({ vertexColors: true, map: plate, specularMap: plate, specular: 0x3a4148, shininess: 30, side: THREE.DoubleSide }),
      deck: new THREE.MeshPhongMaterial({ vertexColors: true, map: planks, specularMap: planks, specular: 0x16181c, shininess: 5, side: THREE.DoubleSide }),
      sheet: new THREE.MeshPhongMaterial({ vertexColors: true, map: plate, specularMap: plate, specular: 0x3a4148, shininess: 30, side: THREE.DoubleSide }),
    };
    // The streaks down her side, a picture of the whole of it to port and to starboard: her
    // side's coordinates are metres along her and up her (merge.js), so the picture is laid
    // by its own scale, and costs her two more draws.
    if (L && L.side && sidePaint) for (const [k, up] of [['port', 0.5], ['starboard', 0]]) {
      const { z: [z0, z1], y: [y0, y1] } = L.span;
      const on = L.side.clone();
      on.source = L.side.source;
      (L.side.userData.laid ||= []).push(on);
      on.repeat.set(1 / (z1 - z0), 0.5 / (y1 - y0));
      on.offset.set(-z0 / (z1 - z0), up - (0.5 * y0) / (y1 - y0));
      mats[k] = new THREE.MeshPhongMaterial({ vertexColors: true, map: on, specularMap: on, specular: 0x3a4148, shininess: 30, side: THREE.DoubleSide });
      mats[k].userData.tag = 'P';
      finish(mats[k]);
    }
    // Tagged, so a look at her (build/shot.html) can say which a face is drawn with.
    mats.plating.userData.tag = 'P'; mats.deck.userData.tag = 'D'; mats.sheet.userData.tag = 'S';
    finish(mats.plating);
    finish(mats.sheet);
    finish(mats.deck, 'wood');
    return mats;
  }
  // `holdBottom`: her insides held inside her bottom as she is drawn
  // (bottomHold.js), where her keel line is a skeg's or bar keel's foot and a
  // floor laid flat across off it comes out through her plating beside it.
  let bottomCache = null;
  function heldShellAt(t, y) {
    if (!bottomCache) bottomCache = bottomHold(slices());
    return Math.min(shellAt(t, y), bottomCache(zAt(t), y));
  }
  /** A piece of her as [what is not her side, her side to port, to starboard]: her side is what
   *  her model paints `sidePaint`, a colour nothing else of hers has. */
  function sides(geo) {
    const P = geo.attributes.position, C = geo.attributes.color, I = geo.index;
    const lin = new THREE.Color(sidePaint);
    const want = [lin.r, lin.g, lin.b].map((v) => Math.round(v * 255));
    const is = (i) => Math.abs(C.getX(i) * 255 - want[0]) < 1.6 && Math.abs(C.getY(i) * 255 - want[1]) < 1.6 && Math.abs(C.getZ(i) * 255 - want[2]) < 1.6;
    const lists = [[], [], []];
    for (let t = 0; t < I.count; t += 3) {
      const a = I.getX(t), b = I.getX(t + 1), c = I.getX(t + 2);
      const k = is(a) && is(b) && is(c) ? (P.getX(a) + P.getX(b) + P.getX(c) > 0 ? 1 : 2) : 0;
      lists[k].push(a, b, c);
    }
    if (!lists[1].length && !lists[2].length) return [geo, null, null];
    return lists.map((list) => {
      if (!list.length) return null;
      const at = new Map(), order = [];
      const index = list.map((v) => { let q = at.get(v); if (q === undefined) { at.set(v, q = order.length); order.push(v); } return q; });
      const out = new THREE.BufferGeometry();
      for (const name of Object.keys(geo.attributes)) {
        const A = geo.attributes[name], n = A.itemSize, arr = new A.array.constructor(order.length * n);
        for (let i = 0; i < order.length; i++) for (let c = 0; c < n; c++) arr[i * n + c] = A.array[order[i] * n + c];
        out.setAttribute(name, new THREE.BufferAttribute(arr, n, A.normalized));
      }
      out.setIndex(order.length > 65535 ? new THREE.Uint32BufferAttribute(index, 1) : new THREE.Uint16BufferAttribute(index, 1));
      out.userData = { ...geo.userData };
      return out;
    });
  }
  function hullModel(g) {
    const m = materials();
    for (const geo of slices()) {
      const on = [m.plating, m.deck, m.sheet][geo.userData.surface] || m.plating;
      if (!m.port || on === m.deck) { g.add(new THREE.Mesh(geo, on)); continue; }
      const [rest, port, starboard] = sides(geo);
      for (const [part, mat] of [[rest, on], [port, m.port], [starboard, m.starboard]]) if (part) g.add(new THREE.Mesh(part, mat));
    }
  }
  const guns = new Map();
  function gunPiece(kind, ix = -1) {
    // Each mounting as her model draws it, where it has its own piece.
    // `pieces`: a kind drawn off another model in place of what her model
    // drew on its seats (the owner's AK-630 on the Slava's).
    // A number there: drawn as that one, not written out twice.
    const each = !pieces[kind] && ix >= 0 && D.GUNS[kind] && D.GUNS[kind].each;
    if (each && typeof each[ix] === 'number') ix = each[ix];
    const own = each && each[ix];
    const key = own ? `${kind}#${ix}` : kind;
    if (!guns.has(key)) {
      const p = own || pieces[kind] || D.GUNS[kind];
      if (!p) throw new Error(`${id} has no ${kind} cut from her model`);
      guns.set(key, {
        house: decodePiece(p.house), guns: p.guns ? decodePiece(p.guns) : null,
        trunnion: p.trunnion, muzzles: p.muzzles, pitch: p.pitch, roof: p.roof,
        // `yaw`: the bearing the model drew its barrels on before the piece
        // was turned to look along +Z (build/elevate-whole.mjs).
        yaw: p.yaw || 0, yaws: p.yaws || null,
      });
    }
    return guns.get(key);
  }

  // ------------------------------------------------------ her lines ----
  const L = D.LINES;
  const along = (z) => Math.max(0, Math.min(L.nz - 1.0001, (z - L.z0) / L.dz));
  const lerp = (arr, f) => {
    const i = Math.floor(f);
    const u = f - i;
    return arr[i] * (1 - u) + arr[Math.min(arr.length - 1, i + 1)] * u;
  };
  const zAt = (t) => (t * LOA) / 2;
  function keelY(t) {
    const f = along(zAt(t));
    const i = Math.floor(f);
    const a = L.keel[i] > 50 ? L.keel[Math.min(L.nz - 1, i + 1)] : L.keel[i];
    const b = L.keel[Math.min(L.nz - 1, i + 1)] > 50 ? a : L.keel[Math.min(L.nz - 1, i + 1)];
    const u = f - i;
    return a * (1 - u) + b * u;
  }
  const deckOver = (t) => lerp(L.deck, along(zAt(t)));
  function shellAt(t, y) {
    const f = along(zAt(t));
    const gg = Math.max(0, Math.min(L.ny - 1.0001, (y - L.y0) / L.dy));
    const i = Math.floor(f);
    const j = Math.floor(gg);
    const u = f - i;
    const v = gg - j;
    const at = (a, b) => L.half[Math.min(L.nz - 1, a) * L.ny + Math.min(L.ny - 1, b)];
    return (at(i, j) * (1 - u) + at(i + 1, j) * u) * (1 - v) + (at(i, j + 1) * (1 - u) + at(i + 1, j + 1) * u) * v;
  }
  const LINES = { loa: LOA, sheer: deckOver, keelY, shellAt, zAt };
  const deckAt = (z, x = 0) => surface.surfaceY(x, z);

  // ----------------------------------------------------- mountings ----
  const stowed = (m) => (m.rest === undefined ? m.angle : m.rest);
  function sculpted(g, kind, x, y, z, rest, trainRate, name, ix = -1) {
    const piece = gunPiece(kind, ix);
    const m = new THREE.Group();
    m.position.set(x, y, z);
    // A piece turned to look along its barrels stands as the model drew it
    // until it is laid (`stow` in lightGun).
    const yaw = piece.yaws && ix >= 0 ? (piece.yaws[ix] ?? piece.yaw) : piece.yaw;
    m.rotation.y = rest + yaw;
    m.userData.drawnYaw = yaw;
    m.userData.rest = 0;
    m.userData.dynamic = true;
    m.userData.mounting = true;
    m.userData.trainRate = trainRate;
    if (name) m.userData.name = name;
    const skinKey = skinning && ix >= 0 && skin.has(`${kind}#${ix}`) ? `${kind}#${ix}` : null;
    if (skinKey) m.userData.skinKey = skinKey;
    else m.add(new THREE.Mesh(piece.house, materials().sheet));
    const cradle = new THREE.Group();
    cradle.position.set(...piece.trunnion);
    cradle.rotation.x = -piece.pitch;
    if (piece.guns && !skinKey) cradle.add(new THREE.Mesh(piece.guns, materials().sheet));
    m.add(cradle);
    arm(m, cradle, piece.muzzles);
    g.add(m);
    return m;
  }
  /** The model's mounting of a kind nearest where her datasheet stands one. */
  function seatFor(kind, x, z, what) {
    const list = D.MOUNTS[kind] || [];
    let best = null, bd = Infinity;
    for (const s of list) {
      const d = Math.hypot(s.x - x, s.z - z);
      if (d < bd) { bd = d; best = s; }
    }
    if (!best || bd > 0.8) throw new Error(`the ${CLS.name} has a ${what} at ${x}, ${z} her model does not`);
    return { ...best, ix: (D.MOUNTS[kind] || []).indexOf(best) };
  }
  function mainBattery(g) {
    // A turret drawn as another kind of mounting than her others (`piece`:
    // the Matsu's single 12.7 cm forward, her twin aft) is that kind's.
    const turrets = CLS.turrets.map((t) => {
      const kind = t.piece || main;
      const s = seatFor(kind, t.x, t.z, 'turret');
      return sculpted(g, kind, s.x, s.y, s.z, stowed(t), CLS.gun.traverse, t.name, s.ix);
    });
    g.userData.turrets = turrets;
    // Her searchlights wear her own steel (bridgeKit.js paintNear).
    if (typeof look === 'function') g.userData.lampPaint = paints.steel;
    return turrets;
  }
  function offTheTub(g, a, ry) {
    const tub = a.parent;
    if (tub === g) return a;
    a.removeFromParent();
    a.position.set(tub.position.x, tub.position.y + a.position.y, tub.position.z);
    a.rotation.y = ry;
    g.add(a);
    return a;
  }
  /** One mounting of a battery: the model's own, or the fleet's, on her deck. */
  function lightGun(g, battery, spec, trainRate) {
    let a;
    // A gun of hers drawn off another model, on the seat her own model cut
    // for the one it stands in place of (`own.light`, the Satsuma's).
    const mine = own.light && own.light(g, battery, spec, ctx, battery.piece && !spec.turret ? seatFor(battery.piece, spec.x, spec.z, `${battery.caliber} mm`) : null);
    if (mine) {
      a = mine;
      a.userData.mounting = true;
      a.userData.dynamic = true;
      a.userData.trainRate = a.userData.trainRate || trainRate;
    } else if (battery.piece && spec.copy) {
      // `copy`: one more of the model's own, stood on her deck where her
      // datasheet puts one the model does not draw.
      const y = spec.y ?? surface.seatY(spec.x, spec.z, 0.6);
      a = sculpted(g, battery.piece, spec.x, y, spec.z, stowed(spec), trainRate, undefined, 0);
    } else if (battery.piece) {
      const s = seatFor(battery.piece, spec.x, spec.z, `${battery.caliber} mm`);
      a = sculpted(g, battery.piece, s.x, s.y, s.z, stowed(spec), trainRate, undefined, s.ix);
    } else {
      const make = BUILDERS[battery.build];
      if (!make) throw new Error(`no mounting ${battery.build} for the ${CLS.name}'s ${battery.name}`);
      const y = spec.y ?? surface.seatY(spec.x, spec.z, 0.6);
      a = offTheTub(g, make(g, M, spec.x, y, spec.z, stowed(spec)), stowed(spec));
      a.userData.mounting = true;
      a.userData.trainRate = a.userData.trainRate || trainRate;
    }
    // A gun on a turret's roof (`spec.turret`) goes round with the turret:
    // the scene puts it where its spot on the roof has trained to each frame
    // (see `ride` in scene.js). The spot is measured with the turret trained
    // the way the model drew it.
    // ('sec 2' names her third secondary mounting: the Scharnhorst's
    // 3.7 cm twins on her forward 15 cm turrets' roofs.)
    const onSec = typeof spec.turret === 'string' && /^sec \d+$/.test(spec.turret);
    const carrier = spec.turret && !mine && (onSec ? (g.userData.secMounts || [])[+spec.turret.slice(4)]
      : (g.userData.turrets || []).find((t) => t.userData.name === spec.turret));
    if (carrier) {
      const x = a.position.x - carrier.position.x, z = a.position.z - carrier.position.z;
      const c = Math.cos(-carrier.rotation.y), sn = Math.sin(-carrier.rotation.y);
      a.userData.ride = { turret: carrier, x: x * c + z * sn, y: a.position.y - carrier.position.y, z: -x * sn + z * c };
    }
    a.userData.rest = 0;
    // Stowed with its barrels where the model drew them (`drawnYaw`).
    a.userData.sector = { angle: spec.angle, arc: spec.arc, stow: idleStow(stowed(spec), spec, a.userData.drawnYaw) };
    // and started there: drawn outside its arc, it was caught out of it
    if (a.userData.drawnYaw) a.rotation.y = a.userData.sector.stow;
    a.userData.stops = battery.elev || null;
    a.userData.lift = spec.lift || null;
    if (battery.ciws) a.userData.ciws = true;
    return a;
  }
  function mountings(g) {
    const sec = (CLS.secondary ? CLS.secondary.mounts : []).map((spec) => {
      const m = lightGun(g, { ...CLS.secondary, piece: spec.piece || CLS.secondary.piece, build: spec.build || CLS.secondary.build }, spec, CLS.secondary.traverse);
      m.userData.trainRate = CLS.secondary.traverse;
      return m;
    });
    g.userData.secMounts = sec;
    const aa = [];
    for (const gun of CLS.aa.guns) for (const spec of gun.mounts) aa.push(lightGun(g, gun, spec, gun.caliber >= 40 ? 1.4 : 2.4));
    if (aa.length !== lightMounts(CLS).length) throw new Error(`the ${CLS.name} built a light battery her datasheet does not list`);
    // Her anti-aircraft rocket mountings (the Hyuga's 12 cm, the Hood's UP):
    // the model's own, trained and elevated off the wire. One on a turret's
    // roof rides it round (`turret`); one the model does not draw is a copy
    // of the one it does (`copy`).
    const AR = CLS.aaRockets;
    g.userData.rocketMounts = AR ? AR.mounts.map((spec, i) => {
      const m = lightGun(g, AR, spec, AR.traverse);
      m.userData.trainRate = AR.traverse;
      m.userData.name = `${AR.short || AR.name} ${i + 1}`;
      return m;
    }) : [];
    const torp = CLS.torpedoes ? CLS.torpedoes.mounts.map((spec) => {
      // A submarine's tubes are in her hull, their outer doors the model's
      // own: nothing to cut and nothing that trains -- each bank is where
      // its doors are, and a fish comes out of the door it is fired from.
      if (CLS.torpedoes.inHull) {
        const m = new THREE.Group();
        m.position.set(spec.x, 0, spec.z);
        m.rotation.y = spec.angle;
        m.userData.rest = 0;
        m.userData.mounting = true;
        m.userData.name = `tubes ${spec.id + 1}`;
        m.userData.trainRate = 0;
        arm(m, m, spec.bores);
        g.add(m);
        return m;
      }
      // A bank the model draws shut in a torpedo room under her upper deck,
      // its fish going out through her side there (`spec.port`; the Tone's):
      // the bank stays in her hull as the model drew it, and what trains and
      // fires is the launcher behind her side -- nothing to be seen of it but
      // the fish, each lying wholly inside her until it is pushed out.
      if (spec.port) {
        const L = spec.launch || CLS.torpedoes.launch;
        const m = new THREE.Group();
        m.position.set(spec.x, spec.my - (L.lift || 0), spec.z);
        m.rotation.y = stowed(spec);
        m.userData.rest = 0;
        m.userData.dynamic = true;
        m.userData.mounting = true;
        m.userData.name = `${spec.x > 0 ? 'port' : 'starboard'} tubes`;
        m.userData.trainRate = CLS.torpedoes.traverse;
        const cradle = new THREE.Group();
        m.add(cradle);
        arm(m, cradle, L.lanes.map((x) => [x, 0, L.muzzle]));
        m.userData.bores = L.lanes.map((x) => [x, 0, 0, L.muzzle]);
        g.add(m);
        return m;
      }
      const s = seatFor(tubes, spec.x, spec.z, 'bank of tubes');
      const piece = gunPiece(tubes, s.ix);
      const m = new THREE.Group();
      m.position.set(s.x, s.y, s.z);
      m.rotation.y = stowed(spec);
      m.userData.rest = 0;
      m.userData.dynamic = true;
      m.userData.mounting = true;
      m.userData.name = `tubes ${spec.id + 1}`;
      m.userData.trainRate = CLS.torpedoes.traverse;
      m.add(new THREE.Mesh(piece.house, materials().sheet));
      const cradle = new THREE.Group();
      m.add(cradle);
      arm(m, cradle, piece.muzzles);
      g.add(m);
      return m;
    }) : [];
    // Her anti-submarine launchers, where her model draws them: a Hedgehog's
    // bed is fixed on her deck and is never trained (`laid` false), it is
    // pointed by her helm.
    const R = CLS.rbu;
    const rbu = R && R.piece ? R.mounts.map((spec, i) => {
      const s = seatFor(R.piece, spec.x, spec.z, R.name);
      const m = sculpted(g, R.piece, s.x, s.y, s.z, stowed(spec), R.traverse, `${R.name} ${i + 1}`, s.ix);
      m.userData.sector = { angle: spec.angle, arc: spec.arc, stow: stowed(spec) };
      if (R.fixed) m.userData.laid = false;
      return m;
    }) : [];
    g.userData.secMounts = sec;
    g.userData.aaMounts = aa;
    g.userData.torpMounts = torp;
    g.userData.rbuMounts = rbu;
    return { sec, aa, torp, rbu };
  }

  // -------------------------------------------------- depth charges ----
  // Her rails over her stern with the charges nose to tail on them, and her
  // throwers on her quarterdeck, each where her datasheet stands it: the
  // simulation drops the charges from those stations.
  const DC = CLS.depthCharges;
  const DRUM = { r: 0.24, len: 0.66 };
  function drum(g, x, y, z, upright = false) {
    const c = cyl(g, M.gunDark, DRUM.r, DRUM.r, DRUM.len, x, y, z, 12);
    if (!upright) c.rotation.x = Math.PI / 2;
    return c;
  }
  function depthCharges(g) {
    // Her model draws her racks and her K-guns itself: nothing built over them.
    if (!DC || gear.model) return;
    const RAIL = gear.rail ?? 4.2;
    for (const r of DC.racks) {
      const n = 8;
      const z0 = r.z + RAIL, z1 = r.z - 0.6;
      for (let i = 0; i < n; i++) {
        const za = z0 + ((z1 - z0) * i) / n, zb = z0 + ((z1 - z0) * (i + 1)) / n;
        const ya = deckAt(za, r.x), yb = deckAt(zb, r.x);
        for (const rail of [-0.26, 0.26]) {
          const len = Math.hypot(zb - za, yb - ya) + 0.02;
          const b = box(g, M.steelDark, 0.08, 0.28, len, r.x + rail, (ya + yb) / 2 + 0.24, (za + zb) / 2);
          b.rotation.x = Math.atan2(yb - ya, za - zb);
        }
      }
      for (let i = 0; i < 5; i++) {
        const z = r.z + RAIL - 0.6 - i * 0.75;
        drum(g, r.x, deckAt(z, r.x) + 0.55, z);
      }
      const ry = deckAt(r.z, r.x);
      box(g, M.steelDark, 0.8, 0.5, 0.5, r.x, ry + 0.25, r.z + 0.1);
    }
    for (const t of DC.throwers) {
      const sgn = Math.sign(t.x) || 1;
      const k = new THREE.Group();
      k.position.set(t.x, deckAt(t.z, t.x), t.z);
      k.rotation.z = -sgn * 0.5;
      g.add(k);
      box(k, M.steelDark, 0.7, 0.14, 0.7, 0, 0.07, 0);
      cyl(k, M.gunDark, 0.22, 0.3, 1.2, 0, 0.7, 0, 12);
      drum(k, 0, 1.5, 0);
    }
  }

  // ------------------------------------------------------ her armour ----
  const AR = { citadel: [-LOA * 0.25, LOA * 0.25], deck: 2.0, foot: -1.5, inset: 0.4, barbette: 0, ...arm0 };
  function armour(g) {
    const inside = (o) => { o.userData.inside = o.userData.held = true; return o; };
    // `hug`: each point of the belt taken at the narrowest of her lines within
    // that many metres along her and up and down her, so it stays inside a
    // side that steps in sharply (the Aki's bulge, a dent at her bow).
    const H = AR.hug || 0;
    const line = (z, y) => shellAt((2 * z) / LOA, y);
    const at = (z, y, in_) => Math.max(0.4, (H ? Math.min(line(z, y), line(z - H, y), line(z + H, y), line(z, y - H), line(z, y + H)) : line(z, y)) - in_);
    // `stations`: how many lengths her belt is laid in; 30 by default (at 60
    // one landed on the Fuso's quarter, where her lines are fuller than her
    // plating), more where her side steps sharply along her length.
    const N = AR.stations || 30;
    const [z0, z1] = AR.citadel;
    const deck = AR.deck, foot = AR.foot;
    // Her armour deck at `deck`, but never above her own deck: where her
    // weather deck runs lower than that (a quarterdeck a step down, a well),
    // it stood up through her planking as a grey sheet. Read off her surface
    // across her breadth, a well or hatch more than 3 m down left out.
    const topAt = (z) => {
      // Across her whole breadth: measured at `deck` alone, where her deck
      // runs lower than that (the New Orleans's quarterdeck, 3.7 m under a
      // 5.8 m armour deck) she is narrow there, only her barbette's top was
      // read, and the armour stood up through her planking round No.3.
      const hw = Math.max(at(z, deck, AR.inset), at(z, 0, AR.inset), at(z, (deck + foot) / 2, AR.inset));
      let low = Infinity;
      for (let u = -1; u <= 1.001; u += 0.1) {
        const sy = surface.surfaceY(u * hw, z);
        if (sy != null && Number.isFinite(sy) && sy > deck - 3) low = Math.min(low, sy);
      }
      return Math.max(foot + 0.5, Math.min(deck, low - 0.25));
    };
    const tops = new Map();
    const top = (z) => { const k = Math.round(z * 100); if (!tops.has(k)) tops.set(k, topAt(z)); return tops.get(k); };
    const side = strip();
    // `rows`: the belt laid in that many bands from her foot to its top, each
    // edge on her lines, so it follows a side that steps in under her
    // waterline (the Aki's knuckle) rather than running straight through it
    // and out past her plating. One band, as every ship was cut, by default.
    const ROWS = Math.max(1, AR.rows || 1);
    const yAt = (t, r) => foot + ((t - foot) * r) / ROWS;
    for (let i = 0; i < N; i++) {
      const za = z0 + ((z1 - z0) * i) / N, zb = z0 + ((z1 - z0) * (i + 1)) / N;
      const ta = top(za), tb = top(zb);
      for (let r = 0; r < ROWS; r++) {
        const a0 = yAt(ta, r), a1 = yAt(ta, r + 1), b0 = yAt(tb, r), b1 = yAt(tb, r + 1);
        for (const sgn of [-1, 1]) {
          side.quad([sgn * at(za, a1, AR.inset), a1, za], [sgn * at(za, a0, AR.inset), a0, za],
            [sgn * at(zb, b0, AR.inset), b0, zb], [sgn * at(zb, b1, AR.inset), b1, zb], [-sgn, 0, 0]);
        }
      }
    }
    inside(side.mesh(g, M.armour));
    // `lining: { y: [lo, hi], z: [from, to], inset, paint }`: a skin a hand
    // inside her outermost plating over that band, for a model whose bulge
    // is an open shell with plates left out (the Tennessee's): seen where
    // they are missing, her plating, not the far side of her.
    if (AR.lining) {
      const L0 = AR.lining, liner = strip(), NZ = 60, NY = 12;
      const [la, lb] = L0.z || AR.citadel, [ya, yb] = L0.y, ins = L0.inset ?? 0.15;
      for (let i = 0; i < NZ; i++) {
        const za = la + ((lb - la) * i) / NZ, zb = la + ((lb - la) * (i + 1)) / NZ;
        for (let j = 0; j < NY; j++) {
          const y0 = ya + ((yb - ya) * j) / NY, y1 = ya + ((yb - ya) * (j + 1)) / NY;
          for (const sgn of [-1, 1]) {
            // Looking out, at whoever looks in through her plating.
            liner.quad([sgn * at(zb, y1, ins), y1, zb], [sgn * at(zb, y0, ins), y0, zb],
              [sgn * at(za, y0, ins), y0, za], [sgn * at(za, y1, ins), y1, za], [sgn, 0, 0]);
          }
        }
      }
      liner.mesh(g, M[L0.paint || 'cave']).userData.inside = true;
    }
    for (const up of [true, false]) inside(sheet(g, M.armour, z0, z1, (z) => at(z, top(z), AR.inset), (z) => top(z) + (up ? 0.05 : -0.05), N, up));
    if (AR.barbette) {
      for (const s of D.MOUNTS[main] || []) {
        // Up to her deck and no higher: above it the barbette is the model's
        // own, and a cylinder of armour stood round it shows.
        const t = Math.min(s.y - 0.3, deckOver((2 * s.z) / LOA) - 0.15), b = top(Math.min(z1, Math.max(z0, s.z)));
        if (t <= b) continue;
        inside(cyl(g, M.armour, AR.barbette, AR.barbette, t - b, s.x, (t + b) / 2, s.z, 20));
      }
    }
  }

  // ------------------------------------------------------ her screws ----
  let screwGeo = null;
  function screws(g) {
    if (!screwGeo) screwGeo = D.SCREWS.map((s) => decodePiece(s.piece));
    D.SCREWS.forEach((s, i) => {
      const hub = new THREE.Group();
      hub.position.set(s.x, s.y, s.z);
      hub.userData.dynamic = true;
      hub.userData.screw = { hand: s.x < 0 ? -1 : 1 };
      if (skinning && skin.has(`screw#${i}`)) for (const m of skin.meshes(`screw#${i}`)) hub.add(m);
      else hub.add(new THREE.Mesh(screwGeo[i], materials().sheet));
      g.add(hub);
    });
  }

  // ------------------------------------------------------ her cards ----
  // What her model draws as cut-out cards (see `cards` in build/kriss-hull.mjs):
  // railings and aerial wires, cut out of their strips by their own picture
  // so only the rail and the wire are left, and glass, which is seen through.
  const cards = cutCards(D.CARDS, P);

  // ------------------------------------------------- her tube doors ----
  // A submarine's outer doors, the model's own, each on its hinge outboard of
  // its tube: the dive step swings them open when a tube fires (see stepDive
  // in scene.js), bow doors and stern doors each their own way. Each `hand`
  // is the side its hinge is on, turned so the door opens out, clear of the
  // mouth of its tube.
  function tubeDoors(g) {
    const caps = { bow: [], stern: [] };
    (D.MOUNTS.cap || []).forEach((s, i) => {
      const hinge = new THREE.Group();
      hinge.position.set(s.x, s.y, s.z);
      hinge.userData.dynamic = true;
      hinge.add(new THREE.Mesh(gunPiece('cap', i).house, materials().sheet));
      g.add(hinge);
      (s.z > 0 ? caps.bow : caps.stern).push({ node: hinge, hand: s.x > 0 ? -1 : 1 });
    });
    // A model that draws no doors of its own (the Balao's, the Gato's): a
    // plain door over the mouth of each tube her datasheet bores, hinged on
    // its outboard edge as the model's own are.
    if (!(D.MOUNTS.cap || []).length && CLS.torpedoes && CLS.torpedoes.inHull) {
      const plate = new THREE.BoxGeometry(0.62, 0.62, 0.05);
      for (const spec of CLS.torpedoes.mounts) {
        const c = Math.cos(spec.angle), s = Math.sin(spec.angle);
        for (const [bx, by, bz] of spec.bores || []) {
          // Where the mouth is in her own frame; the door square across it
          // and hinged on its outboard edge, the side of her the tube is on.
          const x = spec.x + bx * c + bz * s;
          const z = spec.z - bx * s + bz * c;
          const side = x >= 0 ? 1 : -1;
          const hinge = new THREE.Group();
          hinge.position.set(x + side * 0.31, spec.my + by, z);
          hinge.userData.dynamic = true;
          const door = new THREE.Mesh(plate, M.steelDark);
          door.position.x = -side * 0.31;
          hinge.add(door);
          g.add(hinge);
          (spec.z > 0 ? caps.bow : caps.stern).push({ node: hinge, hand: side > 0 ? -1 : 1 });
        }
      }
    }
    return caps;
  }

  // --------------------------------------------------------- build ----
  const STATIC = [['hull', hullModel], ['depthCharges', depthCharges], ['armour', armour], ['screws', screws]];
  // Whether what is being built is drawn in her skin: her ship is, the
  // pieces her tests measure are not.
  let skinning = false;
  const MOUNT_AT = (kind, ix) => (D.MOUNTS[kind] || [])[ix] || null;
  /** Her skin over what the welds left: her hull, and every mounting's house and barrels. */
  function dressSkin(g) {
    g.traverse((o) => {
      const key = o.userData && o.userData.skinKey;
      if (!key) return;
      // A mounting drawn off a model of its own (the Satsuma's 51 cm) carries
      // that model's skin; every other one is drawn off hers.
      const sk = o.userData.skin || skin;
      if (!sk) return;
      // Each in the frame it was cut in: where the skin's seat and trunnion
      // were, which for a ship cut bigger than her skin (the Satsuma's) may
      // be a hand off where her own cut puts them.
      const [kind, ix] = key.split('#');
      const seat = MOUNT_AT(kind, +ix);
      const at = sk.frame(key), k = sk.scale;
      const off = new THREE.Vector3();
      if (at && at.seat && seat) {
        const dx = at.seat.x * k - seat.x, dz = at.seat.z * k - seat.z, c = Math.cos(-seat.rest), sn = Math.sin(-seat.rest);
        off.set(dx * c + dz * sn, at.seat.y * k - seat.y, -dx * sn + dz * c);
      }
      for (const m of sk.meshes(key)) { m.position.copy(off); o.add(m); }
      const cradle = o.userData.gunNode;
      const gat = sk.frame(`${key}/guns`);
      if (cradle && cradle !== o) {
        const d = new THREE.Vector3();
        if (gat && gat.trunnion) d.set(off.x, gat.trunnion[1] * k - cradle.position.y + off.y, gat.trunnion[2] * k - cradle.position.z + off.z);
        for (const m of sk.meshes(`${key}/guns`)) { m.position.copy(d); cradle.add(m); }
      }
    });
  }
  /**
   * Her insides kept inside her model's own shell. They are built off her
   * lines, a metre apart along her and half a metre up her; where she fines
   * away to her stem, her counter and her skeg, a box cut to the breadth at
   * one station stands out of her at the next. Every point of them is held
   * a hand inside her side at its own station and height -- the narrower of
   * her breadths either side of it -- and above her keel.
   */
  function insideHer(g) {
    g.updateMatrixWorld(true);
    const inv = g.matrixWorld.clone().invert();
    const v = new THREE.Vector3();
    const tOf = (z) => Math.max(-1, Math.min(1, (2 * z) / LOA));
    const bAt = skin.bottomAt();
    const under = (x, z) => {
      let lo = null;
      for (const [dx, dz] of [[0, 0], [-0.5, 0], [0.5, 0], [0, -0.5], [0, 0.5]]) {
        const b = bAt(x + dx, z + dz);
        if (b !== null && (lo === null || b > lo)) lo = b;
      }
      return lo;
    };
    // Her breadth as her lines have it and as her model's own faces have
    // it, the narrower, either side of the point and over and under it.
    const wide = skin.breadthAt();
    const room = (z, y, side = 0) => {
      let r = Infinity;
      for (const dz of [-1.2, -0.6, 0, 0.6, 1.2]) r = Math.min(r, shellAt(tOf(z + dz), y));
      for (const dz of [-0.4, 0, 0.4]) for (const dy of [-0.2, 0, 0.2]) for (const sd of side ? [side] : [-1, 1]) r = Math.min(r, wide(z + dz, y + dy, sd));
      return Math.min(r, shellAt(tOf(z), y - 0.3), shellAt(tOf(z), y + 0.3)) - 0.3;
    };
    const near = (p) => p.y < deckOver(tOf(p.z)) - 0.05 && (Math.abs(p.x) > room(p.z, p.y, Math.sign(p.x)) - 1.2 || Math.abs(p.z) > LOA * 0.36);
    function fine(o, m) {
      const src = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry;
      // Its position first: what is measured and cut by.
      const names = ['position', ...Object.keys(src.attributes).filter((n) => n !== 'position')];
      const A = names.map((n) => src.attributes[n]);
      const out = names.map(() => []);
      let cut = 0;
      const vals = (a, i) => { const r = []; for (let c = 0; c < a.itemSize; c++) r.push(a.array[i * a.itemSize + c]); return r; };
      const lerp = (x, y) => x.map((v, c) => (v + y[c]) / 2);
      const push = (tri) => tri.forEach((vert) => vert.forEach((val, ai) => out[ai].push(...val)));
      const split = (tri, depth) => {
        // tri: three vertices, each an array of attribute values; [0] the position.
        const w = tri.map((vt) => new THREE.Vector3(...vt[0]).applyMatrix4(m));
        const e = [w[0].distanceTo(w[1]), w[1].distanceTo(w[2]), w[2].distanceTo(w[0])];
        const longest = Math.max(...e);
        if (depth > 18 || longest < 1.0 || !w.some(near)) { push(tri); return; }
        cut++;
        const k = e.indexOf(longest), a = tri[k], b = tri[(k + 1) % 3], c = tri[(k + 2) % 3];
        const mid = a.map((val, ai) => lerp(val, b[ai]));
        split([a, mid, c], depth + 1);
        split([mid, b, c], depth + 1);
      };
      const n = A[0].count;
      for (let t = 0; t < n; t += 3) split([t, t + 1, t + 2].map((i) => A.map((a) => vals(a, i))), 0);
      if (!cut) return;
      const geo = new THREE.BufferGeometry();
      names.forEach((nm, ai) => geo.setAttribute(nm, new THREE.BufferAttribute(new (A[ai].array.constructor)(out[ai]), A[ai].itemSize, A[ai].normalized)));
      o.geometry = geo;
    }
    // Where a face taken out whole is put, as a point: low in her, never over her deck.
    const lo0 = (p) => Math.min(Math.max(p.y, keelY(tOf(p.z)) + 0.5), deckOver(tOf(p.z)) - 0.3);
    g.traverse((o) => {
      if (!o.isMesh) return;
      let inside = false;
      for (let n = o; n && n !== g; n = n.parent) if (n.userData && n.userData.inside) { inside = true; break; }
      if (!inside) return;
      const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
      const back = m.clone().invert();
      // A long face whose corners are inside her can still cut across where
      // she hollows between them: such faces near her side are cut small
      // first, so each corner of them can be held inside her.
      fine(o, m);
      // Each point a hand inside her; and a face any point of which would
      // have to go further than that to get inside her is taken out whole:
      // drawn in to her side it would be a sheet stretched across her.
      if (o.geometry.index) o.geometry = o.geometry.toNonIndexed();
      const pos = o.geometry.attributes.position;
      let moved = null;
      const to = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
      for (let t = 0; t + 2 < pos.count; t += 3) {
        let far = 0, any = false;
        for (let k = 0; k < 3; k++) {
          v.fromBufferAttribute(pos, t + k).applyMatrix4(m);
          to[k].copy(v);
          // Only below her deck: what stands over it (a deckhouse's insides)
          // is inside her superstructure, which her lines do not draw.
          if (v.y > deckOver(tOf(v.z)) - 0.05) continue;
          const b = under(v.x, v.z);
          const lo = Math.max(keelY(tOf(v.z - 1)), keelY(tOf(v.z)), keelY(tOf(v.z + 1)), b === null ? -Infinity : b) + 0.3;
          const y = Math.max(v.y, lo);
          const r = Math.max(0, room(v.z, y, Math.sign(v.x) || 1));
          const x = Math.sign(v.x) * Math.min(Math.abs(v.x), r);
          if (x === v.x && y === v.y) continue;
          any = true;
          far = Math.max(far, Math.hypot(x - v.x, y - v.y));
          to[k].set(x, y, v.z);
        }
        if (!any) continue;
        if (!moved) { o.geometry = o.geometry.clone(); moved = o.geometry.attributes.position; }
        if (far > 0.6) for (let k = 1; k < 3; k++) to[k].copy(to[0].set(0, lo0(to[0]), to[0].z));
        for (let k = 0; k < 3; k++) { to[k].applyMatrix4(back); moved.setXYZ(t + k, to[k].x, to[k].y, to[k].z); }
      }
      if (moved) { moved.needsUpdate = true; o.geometry.computeBoundingBox(); o.geometry.computeBoundingSphere(); }
    });
  }
  function build(extra = null) {
    skinning = !!skin;
    try { return built(extra); } finally { skinning = false; }
  }
  function built(extra) {
    const g = new THREE.Group();
    for (const [name, b] of STATIC) if (!(skinning && name === 'hull')) b(g);
    if (extra) extra(g, ctx);
    // Her insides kept under her decks as the model draws them: nothing of
    // them showing through where a deck steps down.
    buildInterior(g, { loa: LOA, shellAt: holdBottom ? heldShellAt : shellAt, keelY: (t) => keelY(t) + floor, sheer: deckOver, zAt, roofAt: surface.surfaceY, house,
      openTop: (z) => deckOver((2 * z) / LOA) - 0.2,
      plating: skinning ? () => { const h = new THREE.Group(); STATIC.find(([n]) => n === 'hull')[1](h); return h; } : null });
    if (skinning) insideHer(g);
    mergeStatic(g, bySection(LOA));
    // After the weld, which knows nothing of a picture on a mesh.
    if (skinning) skin.hull(g, LOA / skin.scale);
    const cardMeshes = skinning ? [] : cards(g);
    let turrets, tubeCaps;
    if (own.turrets) {
      turrets = own.turrets(g, ctx);
      g.userData.turrets = turrets;
    // Her searchlights wear her own steel (bridgeKit.js paintNear).
    if (typeof look === 'function') g.userData.lampPaint = paints.steel;
    } else turrets = mainBattery(g);
    if (own.mountings) {
      const m = own.mountings(g, ctx);
      g.userData.secMounts = m.sec || [];
      g.userData.aaMounts = m.aa || [];
      g.userData.torpMounts = m.torp || [];
      g.userData.rbuMounts = [];
      g.userData.rocketMounts = [];
      tubeCaps = m.caps || null;
    } else {
      mountings(g);
      tubeCaps = CLS.dive ? tubeDoors(g) : null;
    }
    if (own.after) own.after(g, ctx);
    mergeMoving(g);
    // Hers, and any mounting drawn off another model's skin (`own.light`:
    // the Satsuma's guns on the Ise and the Hyuga, see yamatoGuns.js).
    dressSkin(g);
    g.userData.classId = id;
    if (D.BRAND) g.userData.brand = D.BRAND;
    // How light her paint is over her waterline, off her hull as the model
    // paints it: what ships.js lightens a dark ship by (see lighten there).
    // `lift: false`: her paint is the shade it is meant to be (the Satsuma's,
    // on the Ise and the Hyuga), and not to be lightened as a dark ship's is.
    // A number: how light she is to be taken to be, so she is lifted to the
    // lightness of a ship she is meant to match (the Iowa to the Tillman).
    g.userData.paintMean = typeof lift === 'number' ? lift : lift ? paintMean() : 1;
    if (tubeCaps) g.userData.tubeCaps = tubeCaps;
    if (g.userData.torpMounts.length && !CLS.torpedoes.inHull) g.userData.step = fitTubes(g, g.userData.torpMounts, CLS.torpedoes);
    dressShip(g);
    return {
      group: g, turrets, length: LOA, beam: BEAM, deckY: deckOver(0),
      secMounts: g.userData.secMounts || [], aaMounts: g.userData.aaMounts || [], torpMounts: g.userData.torpMounts || [],
      rbuMounts: g.userData.rbuMounts || [], rocketMounts: g.userData.rocketMounts || [],
      cards: cardMeshes, tubeCaps,
    };
  }
  /** Every piece of her and where it sits, for the tests. */
  function parts() {
    const out = [];
    const builders = [...STATIC,
      ['mainBattery', own.turrets ? (g) => own.turrets(g, ctx) : mainBattery],
      ['mountings', own.mountings ? (g) => own.mountings(g, ctx) : mountings]];
    for (const [name, b] of builders) {
      const g = new THREE.Group();
      b(g);
      g.updateMatrixWorld(true);
      g.traverse((o) => {
        if (!o.isMesh || !o.geometry) return;
        let moving = false;
        for (let n = o; n; n = n.parent) if (n.userData && n.userData.dynamic) { moving = true; break; }
        o.geometry.computeBoundingBox();
        const lb = o.geometry.boundingBox;
        const bb = lb.clone().applyMatrix4(o.matrixWorld);
        out.push({ from: name, min: [bb.min.x, bb.min.y, bb.min.z], max: [bb.max.x, bb.max.y, bb.max.z], size: [lb.max.x - lb.min.x, lb.max.y - lb.min.y, lb.max.z - lb.min.z], moving });
      });
    }
    return out;
  }
  const charges = () => (DC ? [...DC.racks, ...DC.throwers].map(({ x, z }) => ({ x, z })) : []);
  const ctx = {
    CLS, LOA, BEAM, M, P, materials, gunPiece, sculpted, surfaceY: surface.surfaceY, seatY: surface.seatY, deckAt,
    zAt, keelY, deckOver, shellAt, LINES, MOUNT_SEATS: D.MOUNTS, SCREWS: D.SCREWS, MEASURED: D.MEASURED, EXTRA: D.EXTRA,
    build, parts, charges, stowed, skin, hull: hullModel,
  };
  return ctx;
}
