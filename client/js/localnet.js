// The battle service, running inside the browser tab instead of across a socket.
//
// A Room is plain simulation code with no server in it, so a standalone build
// can host one directly and hand it the same messages the WebSocket client
// sends. That keeps one codebase: `Net` and `LocalNet` present the same surface
// to `main.js`, and everything downstream — the HUD, the renderer, prediction —
// cannot tell which one it is talking to.
//
// There is no second human here, so both fleets are crewed by bot captains.

import { Room } from '../../server/room.js';
import { crewBattle } from '../../server/setup.js';
import { scoreboard } from '../../shared/protocol.js';
import { cleanAsk } from '../../shared/works.js';
import { poolDoctrine } from '../../shared/infantry.js';
import { setHitboxes, hitboxesReady } from '../../shared/hitbox.js';
import { fetchHitboxes } from './render/hitboxes.js';
import { Recording } from './recording.js';

// Where the battle's own thread is (see simworker.js), beside the page. The
// standalone build says where it put it, or that there is none -- a page
// opened from a file cannot start one -- and unbuilt, it is in js/.
const WORKER_URL = typeof __SIM_WORKER__ !== 'undefined' ? __SIM_WORKER__ : 'js/simworker.js';
// How long a battle asked for waits on the thread to come up before it is
// hosted in the page after all.
const WORKER_PATIENCE = 8000;

// What the soldiers have learned in battles on this device, kept between
// them where the page can keep anything (a battle on its own thread cannot
// reach the page's storage, and starts each time from what it was given).
const LESSONS_KEY = 'steel.infantry.lessons';
function localLessons() {
  try { return JSON.parse(globalThis.localStorage?.getItem(LESSONS_KEY) || 'null'); } catch { return null; }
}
function keepLocalLessons(room) {
  try {
    const l = room.infantryLessons?.();
    if (!l || !globalThis.localStorage) return;
    globalThis.localStorage.setItem(LESSONS_KEY, JSON.stringify(poolDoctrine(localLessons(), poolDoctrine(l[0], l[1]))));
  } catch { /* nowhere to keep it */ }
}

/**
 * The ships' shapes, which is what a round strikes (shared/hitbox.js): fetched
 * by whichever thread hosts the battle, once, before its first. Without them
 * -- no line, and none kept -- a battle goes by each class's plain outline.
 */
let shapes = null;
function haveShapes() {
  if (!shapes) {
    shapes = fetchHitboxes().then(setHitboxes,
      (e) => { shapes = null; console.warn('Steel Currents: no hit shapes', e); });
  }
  return shapes;
}

export class LocalNet extends EventTarget {
  /**
   * `worker: false` hosts the battle here, on the page's own thread, as it
   * always was. Otherwise, where the browser can, it is hosted on a thread of
   * its own (simworker.js) and this passes messages to and fro -- and falls
   * back to hosting it here if that thread cannot be started.
   */
  constructor(opts = {}) {
    super();
    // A battle hosted in this tab: no network between it and the picture.
    this.local = true;
    this.connected = false;
    this.ping = 0;
    this.room = null;
    this.worker = null;
    if (opts.worker !== false) this.spawn();
    this.player = {
      id: 1,
      name: 'Captain',
      team: 0,
      shipId: 0,
      room: null,
      alive: true,
      // The Room writes to the player the same way it writes to a socket; here
      // that lands straight in the client's event bus.
      send: (msg) => this.deliver(msg),
    };
  }

  // -- the battle's own thread ----------------------------------------------

  spawn() {
    if (!WORKER_URL || typeof Worker === 'undefined' || typeof window === 'undefined') return;
    let w;
    try { w = new Worker(WORKER_URL, { type: 'module' }); } catch { return; }
    this.worker = w;
    this.workerReady = false;
    this.pending = [];
    w.onmessage = (e) => this.fromWorker(e.data);
    w.onerror = (e) => {
      if (!this.workerReady) { e.preventDefault?.(); this.fallBack(); return; }
      console.error('Steel Currents: the battle thread failed', e.message || e);
    };
    // The heartbeat: the room there is stepped only while this page draws.
    let last = 0;
    const beat = (now) => {
      if (this.worker !== w) return;
      if (now - last > 100) { last = now; w.postMessage({ k: 'beat' }); }
      requestAnimationFrame(beat);
    };
    if (typeof requestAnimationFrame === 'function') requestAnimationFrame(beat);
  }

  /** The battle waits while this is true (the graphics card has dropped the picture). */
  get hold() { return !!this.held; }
  set hold(on) { this.held = !!on; this.worker?.postMessage({ k: 'hold', on: this.held }); }

  /** The thread would not start: everything goes on in the page, as it used to. */
  fallBack() {
    const queued = this.pending || [];
    clearTimeout(this.patience);
    try { this.worker?.terminate(); } catch { /* gone */ }
    this.worker = null;
    this.pending = null;
    for (const m of queued) this.send(m);
  }

  fromWorker(d) {
    if (!d) return;
    if (d.k === 'msg') { this.deliver(d.msg); return; }
    if (d.k === 'ready') {
      this.workerReady = true;
      clearTimeout(this.patience);
      const queued = this.pending || [];
      this.pending = [];
      for (const m of queued) this.worker.postMessage({ k: 'send', msg: m });
      return;
    }
    if (d.k === 'rec') {
      // The replay, kept here where it is played from: sealed on the battle's
      // thread, a piece at a time (recording.js), and what was not yet sealed
      // when it is asked for (finishRecording).
      if (d.start) { this.recording = new Recording({ ...d.start, id: d.id }); return; }
      const rec = this.recording;
      if (!rec || rec.id !== d.id) return;   // of the battle before
      if (d.chunk) rec.adopt(d.chunk);
      if (d.rest) {
        rec.frames = d.rest;
        rec.marks = d.marks;
        rec.size = d.size;
        rec.end = d.end;
        rec.full = d.full;
        this.gotRest?.();
      }
    }
  }

  /**
   * The recording of the last battle, whole: what the battle's thread has not
   * sent across yet is asked for. Null if there is none.
   */
  async finishRecording() {
    const rec = this.recording;
    if (!rec) return null;
    if (!this.worker) { await rec.work; return rec; }
    await new Promise((resolve) => {
      const t = setTimeout(resolve, 5000);
      this.gotRest = () => { clearTimeout(t); this.gotRest = null; resolve(); };
      this.worker.postMessage({ k: 'rest', id: rec.id });
    });
    return rec;
  }

  connect() {
    this.connected = true;
    this.emit('open');
    this.deliver({ t: 'hello', id: this.player.id, version: '1.25', rooms: [], offline: true });
  }

  deliver(msg) {
    if (msg.t === 'pong') { this.ping = Date.now() - msg.c; return; }
    this.emit(msg.t, msg);
    this.emit('*', msg);
  }

  emit(type, detail) { this.dispatchEvent(new CustomEvent(type, { detail })); }

  on(type, fn) {
    const h = (e) => fn(e.detail);
    this.addEventListener(type, h);
    return () => this.removeEventListener(type, h);
  }

  // -- the server's dispatch, minus the socket -------------------------------

  send(msg) {
    if (this.worker) {
      if (msg.t === 'ping') { this.deliver({ t: 'pong', c: msg.c }); return; }
      if (this.workerReady) { this.worker.postMessage({ k: 'send', msg }); return; }
      this.pending.push(msg);
      if (!this.patience) this.patience = setTimeout(() => { if (!this.workerReady) this.fallBack(); }, WORKER_PATIENCE);
      return;
    }
    // A battle asked for waits on the ships' shapes, and whatever is sent
    // after it waits behind it.
    const asks = msg.t === 'quickmatch' || msg.t === 'custom' || msg.t === 'joinRoom';
    if (msg.t !== 'ping' && (this.held || (asks && !hitboxesReady()))) {
      if (this.held) { this.held.push(msg); return; }
      const held = this.held = [msg];
      haveShapes().then(() => {
        this.held = null;
        for (const m of held) this.dispatch(m);
      });
      return;
    }
    this.dispatch(msg);
  }

  dispatch(msg) {
    switch (msg.t) {
      case 'ping':
        this.deliver({ t: 'pong', c: msg.c });
        break;

      case 'quickmatch':
        // No one else is out there to wait for, so skip the lobby clock and
        // put a full bot fleet on each side.
        this.startBattle({ ...msg, allies: 3, enemies: 4 }, { botSkill: 'regular', ff: !!msg.ff, ur: !!msg.ur });
        break;

      case 'custom':
        // Straight through, order of battle and all. What the briefing asked
        // for is what gets built -- the counts are clamped inside crewBattle,
        // which is the same clamp the socket build applies.
        this.startBattle(msg, {
          botSkill: msg.botSkill || 'regular',
          mode: msg.mode === 'deathmatch' ? 'deathmatch' : 'domination',
          mapId: msg.mapId,
          roomName: msg.roomName,
          time: msg.time,
          weather: msg.weather,
          fog: !!msg.fog,
          ff: !!msg.ff,
          ur: !!msg.ur,
          as: !!msg.as,
          ar: !!msg.ar,
          arcade: !!msg.arcade,
          staged: !!msg.staged,
          drill: !!msg.drill,
          seed: msg.seed,
          half: msg.half,
          lon: msg.lon,
          lat: msg.lat,
          works: msg.layout?.works,
        });
        break;

      case 'joinRoom':
        // Rooms are never shared in a standalone build, so this is a new battle.
        this.startBattle({ ...msg, allies: 3, enemies: 4 }, { botSkill: 'regular', ff: !!msg.ff, ur: !!msg.ur });
        break;

      case 'leave':
        this.closeRoom();
        this.deliver({ t: 'left' });
        break;

      case 'chat':
        break;

      default:
        if (this.room) this.room.command(this.player, msg);
    }
  }

  closeRoom() {
    if (!this.room) return;
    keepLocalLessons(this.room);
    this.room.onEmpty = () => {};
    this.room.close();
    this.room = null;
    this.player.room = null;
  }

  startBattle(msg, opts) {
    this.closeRoom();
    const room = new Room({
      name: opts.roomName || 'Skirmish',
      mode: opts.mode || 'domination',
      mapId: opts.mapId,
      maxPlayers: 12,
      private: true,
      autoStart: false,
      botSkill: opts.botSkill,
      time: opts.time,
      weather: opts.weather,
      fog: !!opts.fog,
      friendlyFire: !!opts.ff,
      ultraRealism: !!opts.ur,
      arcade: !!opts.arcade,
      arcadeSpot: !!opts.as,
      arcadeRadar: !!opts.ar,
      staged: !!opts.staged,
      drill: !!opts.drill,
      seed: Number.isFinite(opts.seed) ? (opts.seed >>> 0) : undefined,
      half: Number.isFinite(opts.half) ? opts.half : undefined,
      // Where on the earth this is being fought, which is what puts the real
      // coastline into the battlefield.
      place: (Number.isFinite(opts.lon) && Number.isFinite(opts.lat))
        ? { lon: opts.lon, lat: opts.lat } : undefined,
      works: cleanAsk(opts.works),
      onEmpty: () => { this.room = null; },
    });
    this.room = room;

    this.player.name = String(msg.name || 'Captain').slice(0, 18);
    this.player.director = false;
    // A staged battle has a director rather than a captain: no ship of his
    // own, so the hull the briefing put first in the line sails with the rest
    // of the fleet instead of under him, with the berth and the air group
    // that were hers.
    let req = msg;
    if (opts.staged) {
      const layout = msg.layout || {};
      req = {
        ...msg,
        allyClasses: [msg.classId, ...(msg.allyClasses || [])],
        allyWings: [msg.wing || null, ...(msg.allyWings || [])],
        wing: null,
        layout: { ...layout, allies: [null, ...(layout.allies || [])] },
      };
    }
    // The fleets, the guns ashore and the berths off the order-of-battle
    // chart, out of the same setup.js the socket build runs. This used to be a
    // second copy that had never learned about the chart, so a captain who laid
    // his squadron out and pressed Sortie found it back on the spawn line with
    // no artillery on the coast at all.
    // As many hulls as the briefing lets a captain commission (FLEET_MAX):
    // her own and twenty-four more, against twenty-five. It used to stop at
    // eight a side here, and the rest of a fleet the chart had laid out
    // never put to sea -- a cap from before the simulation and the drawing
    // could carry a fleet action of that size.
    const out = crewBattle(room, { ...req, botSkill: opts.botSkill }, (at) => {
      if (opts.staged) return room.seatDirector(this.player);
      const res = room.join(this.player, {
        name: this.player.name, classId: msg.classId, team: msg.team, at,
      });
      return res.error ? { error: res.error } : { team: this.player.team };
    }, { allies: opts.staged ? 25 : 24, enemies: 25, guns: 12, doctrine: localLessons() });
    if (out && out.error) { this.deliver({ t: 'error', msg: out.error }); return; }
    const stage = opts.staged ? room.stageScript(msg.script) : null;

    const joined = {
      t: 'joined',
      room: room.summary(),
      world: room.world,
      shipId: this.player.shipId,
      team: this.player.team,
      mode: room.mode,
      phase: room.phase,
      roster: scoreboard(room.state),
      director: !!opts.staged,
      stage,
    };
    this.record(room, joined, opts.staged ? 'Staged Battle' : opts.arcade ? 'Arcade Battle' : 'Custom Battle');
    this.deliver(joined);
    room.start();
  }

  /**
   * Keep the battle for the replay.
   *
   * Everything the room says, to anybody, from the first tick: the whole of
   * the battle as a director would have seen it, whichever side the captain
   * was on. Each message is kept as the text it would have gone down a
   * socket as, which is the smallest form of it a page can hold and one that
   * cannot be changed under the recording by whoever reads it afterwards.
   */
  record(room, joined, title) {
    const rec = new Recording({ title, joined: { ...joined, shipId: -1, team: 0, director: true } });
    this.recording = rec;
    room.recorder = (msg) => { if (!rec.full && msg) rec.push(JSON.stringify(msg)); };
  }
}
