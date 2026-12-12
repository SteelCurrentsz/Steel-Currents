// Checks for HMS Tiger, the I-53 and her Kaiten, taken out of test/run.js
// when the two ships were taken out of the game. Put them back in
// test/run.js (the Tiger's after the Agincourt's Great War yard check, the
// I-53's after the Nagato's) with the imports below at its top, and the
// Kaiten's import back with the other shared/sim.js imports.
//
// import { launchKaiten, driveKaiten, kaitenSpec } from '../shared/sim.js';
// import { buildTiger } from '../client/js/render/tiger.js';
// import { tigerSurfaceY, MOUNT_SEATS as TIGER_SEATS, gunPiece as tigerGun } from '../client/js/render/tigerHull.js';

check('the I-53 carries six bow tubes and six Kaiten, thirty knots and four times a Mark 14', () => {
  const I = SHIP_CLASSES.i53;
  assert.deepEqual(I.torpedoes.mounts.map((m) => m.tubes), [6]);
  assert.ok(I.torpedoes.inHull);
  assert.equal(I.kaiten.carried, 6);
  assert.equal(I.kaiten.racks.length, 6);
  const K = kaitenSpec(I);
  assert.ok(Math.abs(K.speed / KNOTS - 30) < 1e-9, `a Kaiten runs at ${K.speed / KNOTS} kn`);
  assert.equal(K.damage, 4 * SHIP_CLASSES.gato.torpedoes.damage, 'a Kaiten is not four Mark 14s');
  for (const c of Object.values(SHIP_CLASSES)) {
    // (The G7e, on its batteries, made thirty knots too: none is slower.)
    if (c.torpedoes) assert.ok(c.torpedoes.speed >= K.speed, `the ${c.id}'s torpedoes are slower than a Kaiten`);
  }
});

/** An I-53 and a ship ahead of her, on an open sea. */
function kaitenRange(gap = 2000, foeClass = 'fletcher') {
  const world = generateWorld(4242, 'open_ocean');
  world.islands = [];
  const state = createState(world, { mode: 'deathmatch' });
  const sub = addShip(state, { name: 'I', classId: 'i53', team: 0, index: 0 });
  const foe = addShip(state, { name: 'F', classId: foeClass, team: 1, index: 0 });
  sub.x = 0; sub.z = 0; sub.heading = 0; sub.notch = 1;
  foe.x = 0; foe.z = gap; foe.heading = Math.PI / 2; foe.notch = 1;
  return { state, sub, foe };
}

check('a Kaiten rolls off her deck over her side into the sea, then runs at thirty knots; six and no more', () => {
  const { state, sub } = kaitenRange();
  const tp = launchKaiten(state, sub);
  assert.equal(typeof tp, 'object', `not launched: ${tp}`);
  assert.equal(launchKaiten(state, sub), 'busy', 'a second went while the first was still on her deck');
  assert.equal(sub.ktLeft, 5);
  const rack = SHIP_CLASSES.i53.kaiten.racks[tp.kaiten.rack];
  // Pushed across her deck, staying alongside, before it is in the sea.
  let across = 0;
  for (let t = 0; t < 30 && tp.kaiten.phase === 'push'; t += DT) {
    step(state, DT);
    const lt = worldToLocal(tp.x - sub.x, tp.z - sub.z, sub.heading);
    across = Math.max(across, Math.abs(lt.x));
    assert.ok(Math.abs(lt.z - rack.z) < 0.5, 'it moved along her while it was being pushed off');
    assert.ok(tp.speed === 0 || tp.kaiten.phase !== 'push', 'it was running while still on her deck');
  }
  assert.equal(tp.kaiten.phase, 'run', 'it never went over her side');
  assert.ok(tp.age < 4, `it took ${tp.age.toFixed(1)} s to roll off her: it should just roll off`);
  assert.ok(across > SHIP_CLASSES.i53.hull.beam / 2, 'it went into the sea on her deck, not over her side');
  for (let t = 0; t < 15; t += DT) step(state, DT);
  assert.ok(Math.abs(tp.speed / KNOTS - 30) < 0.01, `it runs at ${(tp.speed / KNOTS).toFixed(1)} kn`);
  // The rest, one after another; then she has none.
  let n = 1;
  for (let t = 0; t < 200 && n < 6; t += DT) {
    if (typeof launchKaiten(state, sub) === 'object') n++;
    step(state, DT);
  }
  assert.equal(n, 6);
  assert.equal(sub.ktLeft, 0);
  assert.equal(sub.ktGone, 0b111111);
  assert.equal(launchKaiten(state, sub), 'empty', 'a seventh Kaiten');
  assert.equal(buildSnapshot(state, 0, sub.id).ships.find((s) => s.i === sub.id).kg, 0b111111, 'her cradles are not empty on the wire');
});

check('its pilot steers a Kaiten left and right, down, and up no further than the surface', () => {
  const { state, sub } = kaitenRange(20000);
  const tp = launchKaiten(state, sub);
  for (let t = 0; t < 30 && tp.kaiten.phase === 'push'; t += DT) step(state, DT);
  // Up to its speed first: a rudder bites as the water goes past it.
  for (let t = 0; t < 10; t += DT) step(state, DT);
  const h0 = tp.heading;
  driveKaiten(state, sub, tp.id, 1, 0);
  for (let t = 0; t < 5; t += DT) step(state, DT);
  assert.ok(angleDelta(h0, tp.heading) > 0.2, 'it would not come round to starboard');
  driveKaiten(state, sub, tp.id, -1, 0);
  for (let t = 0; t < 10; t += DT) step(state, DT);
  assert.ok(angleDelta(h0, tp.heading) < -0.2, 'it would not come round to port');
  driveKaiten(state, sub, tp.id, 0, 1);
  const d0 = tp.kaiten.depth;
  for (let t = 0; t < 5; t += DT) step(state, DT);
  assert.ok(tp.kaiten.depth > d0 + 3, 'it would not go down');
  driveKaiten(state, sub, tp.id, 0, -1);
  for (let t = 0; t < 30; t += DT) step(state, DT);
  assert.equal(tp.kaiten.depth, 0, 'it would not come up to the surface, or went past it');
  // Not another boat's to steer.
  const other = addShip(state, { name: 'O', classId: 'i53', team: 0, index: 1 });
  assert.ok(!driveKaiten(state, other, tp.id, 1, 1), 'another boat steered her Kaiten');
});

check('a Kaiten left to itself homes on a ship off its course, turning less hard than a modern homing torpedo', () => {
  const { state, sub, foe } = kaitenRange(1500);
  foe.x = 350; foe.z = 1400;
  const tp = launchKaiten(state, sub);
  const hp = foe.hp;
  let locked = false;
  for (let t = 0; t < 240 && foe.hp >= hp; t += DT) {
    step(state, DT);
    if (tp.kaiten.lock === foe.id) locked = true;
  }
  assert.ok(locked, 'it never found her');
  assert.ok(foe.hp < hp, 'it ran past her');
  const K = kaitenSpec(SHIP_CLASSES.i53);
  for (const c of Object.values(SHIP_CLASSES)) {
    const H = c.torpedoes && c.torpedoes.homing;
    if (H) assert.ok(H.turn > K.turn, `the ${c.id}'s homing torpedo turns no harder than a Kaiten`);
  }
});

check('the I-53 is drawn at her own beam and depth, and her Kaiten a metre across', () => {
  const built = buildShip('i53');
  const box = new THREE.Box3();
  built.group.updateMatrixWorld(true);
  built.group.traverse((o) => { if (o.isMesh && o.name !== 'kaiten' && !(o.material && o.material.transparent)) box.expandByObject(o); });
  const size = box.getSize(new THREE.Vector3());
  assert.ok(size.x < 10.5, `she is ${size.x.toFixed(1)} m across: her beam is 9.3`);
  assert.ok(Math.abs(size.z - 108.7) < 3, `she is ${size.z.toFixed(1)} m long`);
  assert.ok(box.min.y > -6.5, `her keel is ${(-box.min.y).toFixed(1)} m down`);
  let k = null;
  built.group.traverse((o) => { if (!k && o.name === 'kaiten') k = o; });
  assert.ok(k, 'no Kaiten on her deck');
  k.geometry.computeBoundingBox();
  const kb = k.geometry.boundingBox;
  assert.ok(kb.max.x - kb.min.x < 1.4, `a Kaiten is ${(kb.max.x - kb.min.x).toFixed(2)} m across`);
});

check('a Kaiten strikes four times as hard as a Mark 14, and goes under a keel if it is held too deep', () => {
  const hit = (depth) => {
    const { state, sub, foe } = kaitenRange(1500, 'baltimore');
    const tp = launchKaiten(state, sub);
    const hp = foe.hp;
    let struck = false;
    for (let t = 0; t < 200 && !struck; t += DT) {
      // His hands kept on it the whole way -- let go, it homes, and goes
      // to her draught by itself.
      if (tp.kaiten.phase === 'run') driveKaiten(state, sub, tp.id, 1e-3, clamp((depth - tp.kaiten.depth) * 2, -1, 1) || 1e-3);
      step(state, DT);
      struck = (state.events || []).some((e) => e.e === 'torpHit') || foe.hp < hp;
    }
    return { struck, loss: hp - foe.hp };
  };
  const shallow = hit(3);
  assert.ok(shallow.struck, 'it never struck her');
  const deep = hit(30);
  assert.ok(!deep.struck, 'it struck her from under her keel');
  // Against what a Mark 14 does to the same ship, the same way.
  const { state, foe } = kaitenRange(1500, 'baltimore');
  const hp = foe.hp;
  state.torps.push({ id: 999999, owner: -1, team: 0, x: foe.x, z: foe.z - 40, heading: 0, speed: 15, range: 4000, travelled: 0,
    damage: SHIP_CLASSES.gato.torpedoes.damage, detection: 1000, arming: 0, flood: 0.6, kind: 'mk15', age: 30 });
  for (let t = 0; t < 10 && foe.hp >= hp; t += DT) step(state, DT);
  const mk14 = hp - foe.hp;
  assert.ok(mk14 > 0, 'the Mark 14 did nothing');
  assert.ok(shallow.loss > 3 * mk14, `a Kaiten did ${shallow.loss.toFixed(0)} to a Mark 14's ${mk14.toFixed(0)}`);
});


check('HMS Tiger is in the Great War\'s yard, armed with four twin 13.5-inch, ten 6-inch and four submerged tubes', () => {
  assert.ok(WWI_ORDER.includes('tiger') && !WWII_ORDER.includes('tiger') && !MODERN_ORDER.includes('tiger'), 'she is not in the Great War yard alone');
  const cls = SHIP_CLASSES.tiger;
  assert.equal(cls.fullName, 'HMS Tiger');
  assert.equal(cls.typeName, 'Battlecruiser');
  assert.equal(cls.nation, 'gbr');
  assert.deepEqual(cls.turrets.map((t) => t.name), ['A', 'B', 'Q', 'X']);
  assert.ok(cls.turrets.every((t) => t.guns === 2 && Math.abs(t.x) < 0.1), 'a turret of hers is not a twin on her centreline');
  assert.equal(cls.gun.caliber, 343);
  assert.equal(cls.secondary.caliber, 152);
  assert.equal(cls.secondary.mounts.length, 10);
  assert.equal(cls.secondary.mounts.filter((m) => m.x < 0).length, 5, 'she has not five 6-inch a side');
  assert.equal(cls.aa.guns[0].caliber, 76);
  assert.equal(cls.aa.guns[0].mounts.length, 2);
  assert.ok(cls.torpedoes.inHull, 'her tubes are not submerged');
  assert.equal(cls.torpedoes.mounts.reduce((n, m) => n + m.tubes, 0), 4);
  assert.ok(cls.torpedoes.mounts.every((m) => m.my < -1), 'a tube of hers is not under the water');
  const built = buildTiger();
  assert.equal(built.turrets.length, 4);
  assert.equal(built.secMounts.length, 10);
  assert.equal(built.aaMounts.length, lightMounts(cls).length);
  assert.equal(built.torpMounts.length, 4);
  assert.ok(Math.abs(built.length - 214.6) < 0.01, `she is ${built.length} m long`);
  // Every turret and 3-inch of hers stands on her, not in the air.
  for (const [kind, list] of [['turret', TIGER_SEATS.turrets], ['3-inch', TIGER_SEATS.aa]]) {
    for (const st of list) {
      const y = st.seat ?? st.y;
      let top = -99;
      for (let r = 0; r <= 3; r += 0.5) {
        for (let a = 0; a < 8; a++) top = Math.max(top, tigerSurfaceY(st.x + r * Math.sin(a), st.z + r * Math.cos(a)));
      }
      assert.ok(top > y - 1.5, `her ${kind} at ${st.x}, ${st.z} stands ${y} m up over nothing (${top})`);
    }
  }
});

check('the Tiger\'s 6-inch each train and lay in a port of her side, not fixed and not across her', () => {
  const cls = SHIP_CLASSES.tiger;
  const built = buildTiger();
  const cas = tigerGun('cas');
  for (const [i, spec] of cls.secondary.mounts.entries()) {
    const m = built.secMounts[i];
    // It trains: a mounting the scene turns, with a barrel that elevates.
    assert.ok(m.userData.dynamic && m.userData.gunNode && m.userData.gunNode !== m, `the 6-inch at ${spec.z} does not train and lay`);
    // Its ball is in her side, inboard of its port's face, and its barrel
    // comes out through the port.
    const seat = TIGER_SEATS.casemates.find((s) => Math.hypot(s.x - spec.x, s.z - spec.z) < 0.6);
    assert.ok(seat && Math.abs(seat.face) > Math.abs(seat.x), `the 6-inch at ${spec.x}, ${spec.z} has no port`);
    assert.ok(cas.muzzles[0][2] > Math.abs(seat.face - seat.x) + 2, 'its barrel does not reach out of its port');
    // And it fires out of its own side, never across her deck.
    assert.ok(Math.sign(spec.angle) === Math.sign(spec.x) && spec.arc < Math.PI / 2, `the 6-inch at ${spec.x}, ${spec.z} trains across her deck`);
  }
});

check('every gun on the Tiger trains inside its stops and fires only where her fire clears her', () => {
  const cls = SHIP_CLASSES.tiger;
  const far = solveBallistic(cls.gun, 12000, 12).elev;
  const fires = (t, b, el) => Math.abs(angleDelta(t.angle, b)) <= t.arc && layFloor(t.mask, b) <= el;
  // All four bear on either beam at a battle range.
  for (const t of cls.turrets) {
    for (const b of [Math.PI / 2, -Math.PI / 2]) {
      assert.ok(fires(t, b, far), `${t.name} cannot fire on her ${b > 0 ? 'port' : 'starboard'} beam`);
    }
  }
  surveyedArcsHold('tiger');
});

check('the Credits screen credits the models the Tiger is drawn from', () => {
  const html = readFileSync(new URL('../client/index.html', import.meta.url), 'utf8');
  const screen = html.slice(html.indexOf('id="screen-credits"'));
  assert.ok(screen.includes('HMS Tiger'), 'her models are not credited');
});


// From 'every torpedo is its own' (put back at its end):
  assert.equal(SHIP_CLASSES.i53.torpedoes.type, 'type95');
  assert.ok(SHIP_CLASSES.i53.torpedoes.speed > SHIP_CLASSES.gato.torpedoes.speed, 'a Type 95 is no faster than a Mark 14');
