// Multiplayer battles: the four modes the Multiplayer button offers, and the
// lobby each one is gathered in before it sails.
//
// Every other battle in the game is hosted in the captain's own tab (see
// client/js/localnet.js) and has nobody else in it. These are the only ones
// fought over the battle service, between captains on different devices:
//
//   arcadeFleet  Arcade Fleet Multiplayer. Each captain commissions his own
//                side's forces -- ships, coast guns, tanks, bombers, towns,
//                air bases, barracks -- and nothing of the other side's.
//                Both sides see everything, as in an arcade battle.
//   customFleet  Custom Fleet Multiplayer. The same, under custom battle
//                rules: each side sees what its lookouts see.
//   fvf          Fleet VS Fleet. One ship each and whatever she launches; as
//                many captains a side as turn up, one against one or a dozen
//                against a dozen. No bots.
//   stations     Battle Stations Co-Op. Every captain is aboard one Yamato,
//                and every one of them can work any of her: the helm, the
//                guns, the aircraft. Against a fleet of American carriers;
//                she wins by sinking them all or by staying afloat for ten
//                minutes.
//
// A lobby is joined by its code, and a battle is raised from it only when the
// host says so -- so the world, which depends on the towns everybody asked
// for, is generated once, with everybody's in it.

import { SHIP_CLASSES, PLAYABLE } from '../shared/ships.js';
import { BATTERIES } from '../shared/batteries.js';
import { BOMBERS } from '../shared/bombers.js';
import { MAP_PRESETS, TIMES, WEATHER } from '../shared/world.js';
import { cleanAsk } from '../shared/works.js';
import { setSurvival } from '../shared/sim.js';
import { scoreboard } from '../shared/protocol.js';

export const MP_MODES = {
  arcadeFleet: { name: 'Arcade Fleet Multiplayer', fleet: true, arcade: true, max: 8 },
  customFleet: { name: 'Custom Fleet Multiplayer', fleet: true, arcade: false, max: 8 },
  fvf: { name: 'Fleet VS Fleet', fleet: false, max: 24 },
  stations: { name: 'Battle Stations Co-Op', coop: true, max: 8 },
};

/** How long Battle Stations' Yamato has to stay afloat, in seconds of battle. */
export const HOLD_OUT = 600;
/** What she is up against: the carriers of a fast carrier task group. */
export const STATIONS_FLEET = ['essex', 'enterprise', 'hornet', 'lexington', 'essex', 'ranger'];

// Four characters, letters and figures, with none that read as another
// (no O or 0, no I or 1). A lobby has its code the moment it is opened --
// before the host has chosen what kind of battle it is -- so he can send it
// to his friends while he sets the rest up.
const CODE_LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
/** How many captains a lobby takes before its mode has been chosen. */
const OPEN_MAX = 24;
const modeOf = (lb) => (lb.mode ? MP_MODES[lb.mode] : null);
const maxOf = (lb) => modeOf(lb)?.max ?? OPEN_MAX;

const num = (v) => (Number.isFinite(v) ? v : undefined);
const shipIds = (a, cap) => (Array.isArray(a) ? a.filter((id) => typeof id === 'string' && SHIP_CLASSES[id]).slice(0, cap) : []);
const idsIn = (a, table, cap) => (Array.isArray(a) ? a.filter((id) => typeof id === 'string' && table[id]).slice(0, cap) : []);
const wingList = (a, n) => Array.from({ length: n }, (_, i) => (Array.isArray(a) && a[i] && typeof a[i] === 'object' ? a[i] : null));

/** The battlefield the host chose on his briefing, cleaned up. */
function cleanSettings(s = {}) {
  const mapId = MAP_PRESETS.some((m) => m.id === s.mapId) ? s.mapId : MAP_PRESETS[0].id;
  return {
    mapId,
    seed: Number.isFinite(s.seed) ? (s.seed >>> 0) : ((Math.random() * 0xffffffff) >>> 0),
    half: num(s.half),
    lon: num(s.lon),
    lat: num(s.lat),
    place: typeof s.place === 'string' ? s.place.slice(0, 60) : '',
    time: TIMES.includes(s.time) ? s.time : 'day',
    weather: WEATHER[s.weather] ? s.weather : 'sunny',
    fog: !!s.fog,
  };
}

/**
 * One captain's own side, as his briefing and his plotting board wrote it:
 * the hull he takes, the rest of his fleet, his guns and tanks, his bombers,
 * and where all of it starts. Only his own -- the board in a multiplayer
 * battle shows nothing of anybody else's.
 */
function cleanForces(f = {}, team) {
  const classId = PLAYABLE.includes(f.classId) ? f.classId : (SHIP_CLASSES[f.classId] ? f.classId : 'fletcher');
  const allyClasses = shipIds(f.allyClasses, 24);
  const lay = f.layout && typeof f.layout === 'object' ? f.layout : {};
  return {
    classId,
    allyClasses,
    wing: f.wing && typeof f.wing === 'object' ? f.wing : null,
    allyWings: wingList(f.allyWings, allyClasses.length),
    allyGuns: idsIn(f.allyGuns, BATTERIES, 12),
    allyBombers: idsIn(f.allyBombers, BOMBERS, 12),
    // How many fly in each squadron (1 or 3), kept paired with the types that
    // survived the check above.
    allyBomberN: (Array.isArray(f.allyBombers) ? f.allyBombers : [])
      .map((id, i) => [id, Array.isArray(f.allyBomberN) && f.allyBomberN[i] === 1 ? 1 : 3])
      .filter(([id]) => typeof id === 'string' && BOMBERS[id]).slice(0, 12).map(([, n]) => n),
    airGroup: f.airGroup && typeof f.airGroup === 'object' ? f.airGroup : undefined,
    vls: f.vls && typeof f.vls === 'object' ? f.vls : undefined,
    layout: {
      allies: Array.isArray(lay.allies) ? lay.allies : null,
      allyGuns: Array.isArray(lay.allyGuns) ? lay.allyGuns : null,
      allyBombers: Array.isArray(lay.allyBombers) ? lay.allyBombers : null,
      // Barracks are his own side's, whatever the board was asked.
      barracks: (Array.isArray(lay.barracks) ? lay.barracks : []).slice(0, 8)
        .map((b) => (b && typeof b === 'object' ? { ...b, side: team === 1 ? 'enemy' : 'ally' } : null)).filter(Boolean),
      works: cleanAsk(lay.works),
    },
    team,
  };
}

/** How many bomber squadrons a captain may bring to Fleet VS Fleet. */
export const FVF_BOMBERS = 3;

/** A Fleet VS Fleet captain's squadrons off the wire: known types, 1 or 3 each. */
export function cleanFvfBombers(list) {
  return (Array.isArray(list) ? list : [])
    .filter((b) => b && typeof b.id === 'string' && BOMBERS[b.id])
    .slice(0, FVF_BOMBERS)
    .map((b) => ({ id: b.id, n: b.n === 1 || BOMBERS[b.id].flight === 1 ? 1 : 3 }));
}

/** How many things a captain is bringing, for the lobby's roster. */
const forceCount = (f) => (f ? 1 + f.allyClasses.length + f.allyGuns.length + f.allyBombers.length : 0);

export function createMultiplayer({ createRoom, crewBattle, doctrine }) {
  const lobbies = new Map();   // code -> lobby

  const newCode = () => {
    for (;;) {
      let c = '';
      for (let i = 0; i < 4; i++) c += CODE_LETTERS[Math.floor(Math.random() * CODE_LETTERS.length)];
      if (!lobbies.has(c)) return c;
    }
  };

  const summary = (lb) => ({
    code: lb.code, mode: lb.mode, name: modeOf(lb)?.name || 'Choosing a battle',
    host: lb.members.get(lb.hostId)?.player.name || 'Captain',
    players: lb.members.size, max: maxOf(lb),
    place: lb.settings.place || '',
  });

  const openList = () => [...lobbies.values()]
    .filter((lb) => lb.phase === 'lobby' && lb.members.size < maxOf(lb)).map(summary);

  function broadcast(lb, msg) {
    for (const m of lb.members.values()) m.player.send(msg);
  }

  function sendLobby(lb) {
    const members = [...lb.members.values()].map((m) => ({
      id: m.player.id, name: m.player.name, team: m.team, ready: !!m.ready,
      host: m.player.id === lb.hostId, cls: m.forces?.classId || m.classId || null,
      forces: forceCount(m.forces),
      // Fleet VS Fleet: the bomber squadrons he is bringing beside his ship.
      bm: lb.mode === 'fvf' ? m.bombers || [] : undefined,
    }));
    for (const m of lb.members.values()) {
      m.player.send({
        t: 'mpLobby', code: lb.code, mode: lb.mode, name: modeOf(lb)?.name || 'Multiplayer Battle',
        settings: lb.settings, members, you: m.player.id, host: m.player.id === lb.hostId,
      });
    }
  }

  /** The side with fewer captains on it, the host's first when they are even. */
  function lighterSide(lb) {
    if (modeOf(lb)?.coop) return 0;
    const n = [0, 0];
    for (const m of lb.members.values()) n[m.team]++;
    return n[1] < n[0] ? 1 : 0;
  }

  function leave(player) {
    const lb = player.lobby;
    if (!lb) return;
    player.lobby = null;
    lb.members.delete(player.id);
    if (!lb.members.size) { lobbies.delete(lb.code); return; }
    if (lb.hostId === player.id) {
      lb.hostId = lb.members.keys().next().value;
      broadcast(lb, { t: 'chat', sys: 1, from: 'Lobby', msg: `${lb.members.get(lb.hostId).player.name} is the host now.` });
    }
    broadcast(lb, { t: 'chat', sys: 1, from: 'Lobby', msg: `${player.name} has left.` });
    sendLobby(lb);
  }

  function join(player, lb, name) {
    if (player.room) player.room.leave(player.id);
    player.room = null;
    if (player.lobby && player.lobby !== lb) leave(player);
    player.name = String(name || player.name || 'Captain').slice(0, 18);
    player.lobby = lb;
    lb.members.set(player.id, {
      player, team: lighterSide(lb), ready: false, forces: null,
      classId: lb.mode === 'fvf' ? 'fletcher' : null,
      bombers: [],
    });
    broadcast(lb, { t: 'chat', sys: 1, from: 'Lobby', msg: `${player.name} has come aboard.` });
    sendLobby(lb);
  }

  /** Why the host cannot start yet, or '' if he can. */
  function blocker(lb) {
    const mode = modeOf(lb);
    if (!mode) return 'Choose what kind of battle this is first.';
    const members = [...lb.members.values()];
    if (members.some((m) => !m.ready && m.player.id !== lb.hostId)) return 'Not everyone is ready.';
    if (mode.fleet && !lb.settings.fixed) return 'Set the battlefield and commission your own forces first.';
    if (mode.fleet && members.some((m) => !m.forces)) return 'Every captain has to commission his forces first.';
    if (!mode.coop) {
      const n = [0, 0];
      for (const m of members) n[m.team]++;
      if (!n[0] || !n[1]) return 'There has to be a captain on each side.';
    }
    return '';
  }

  /**
   * The kind of battle settled, or changed: everybody's forces and readiness
   * start again, because what they had was for another battle.
   */
  function setMode(lb, mode) {
    lb.mode = mode;
    const M = MP_MODES[mode];
    lb.settings = mode === 'stations'
      ? { ...cleanSettings({ ...lb.settings, mapId: 'open_ocean' }), place: 'Open ocean', fixed: true }
      : mode === 'fvf'
        ? { ...cleanSettings(lb.settings), place: MAP_PRESETS.find((p) => p.id === lb.settings.mapId)?.name || '', fixed: true }
        : { ...cleanSettings(lb.settings), fixed: false };
    for (const m of lb.members.values()) {
      m.forces = null;
      m.ready = false;
      m.bombers = [];
      if (M.coop) m.team = 0;
      if (mode === 'fvf' && !m.classId) m.classId = 'fletcher';
    }
  }

  /** The 'joined' message a captain gets once his battle has been raised. */
  function sendJoined(player, room) {
    player.send({
      t: 'joined', room: room.summary(), world: room.world, shipId: player.shipId, team: player.team,
      mode: room.mode, phase: room.phase, roster: scoreboard(room.state), mp: room.mp,
    });
  }

  function startFleet(lb) {
    const mode = MP_MODES[lb.mode];
    const members = [...lb.members.values()].sort((a, b) => (a.player.id === lb.hostId ? -1 : b.player.id === lb.hostId ? 1 : 0));
    // Everybody's works in one ask, each captain's after the last, and a note
    // of where his began so the quays and hangars he docked his own at can be
    // found again among everybody's.
    const all = { cities: [], walls: [], airbases: [], harbors: [] };
    const offsets = new Map();
    members.forEach((m, k) => {
      const w = m.forces.layout.works;
      offsets.set(m, { harbors: all.harbors.length, airbases: all.airbases.length });
      if (!w) return;
      for (const key of Object.keys(all)) {
        for (const a of w[key] || []) all[key].push({ ...a, n: (a.n ?? 0) + k * 1000 });
      }
    });
    const s = lb.settings;
    const room = createRoom({
      name: `${MP_MODES[lb.mode].name} ${lb.code}`,
      arcade: !!mode.arcade, mode: 'domination', mapId: s.mapId, maxPlayers: mode.max,
      private: true, autoStart: false, botSkill: 'regular',
      time: s.time, weather: s.weather, fog: s.fog, seed: s.seed, half: s.half,
      place: Number.isFinite(s.lon) && Number.isFinite(s.lat) ? { lon: s.lon, lat: s.lat } : undefined,
      works: all.cities.length + all.walls.length + all.airbases.length + all.harbors.length ? all : null,
      mp: lb.mode,
    });
    const built = room.world.works?.cities || [];
    const siteOf = (kind, ask) => built.findIndex((c) => c.kind === kind && c.ask === ask);
    members.forEach((m, k) => {
      const f = m.forces;
      const off = offsets.get(m);
      // A berth alongside one of his own quays, or a squadron in one of his
      // own hangars, put to the same quay or hangar among everybody's.
      const link = (b) => {
        if (!b || typeof b !== 'object') return b;
        const out = { ...b };
        delete out.d; delete out.b;
        if (Number.isInteger(b.dk)) { const i = siteOf('harbor', off.harbors + b.dk); if (i >= 0) out.d = i; }
        if (Number.isInteger(b.bk)) { const i = siteOf('airbase', off.airbases + b.bk); if (i >= 0) { out.b = i; out.k = b.k; } }
        return out;
      };
      const req = {
        ...f,
        enemyClasses: [], enemyWings: [], enemyGuns: [], enemyBombers: [], enemyBomberN: [],
        allies: f.allyClasses.length, enemies: 0,
        layout: {
          allies: f.layout.allies?.map(link) || null,
          allyGuns: f.layout.allyGuns,
          allyBombers: f.layout.allyBombers?.map(link) || null,
          barracks: f.layout.barracks,
        },
        botSkill: 'regular',
      };
      const res = crewBattle(room, req, (at) => {
        const r = room.join(m.player, { name: m.player.name, classId: f.classId, team: m.team, at });
        return r.error ? { error: r.error } : { team: m.player.team };
      }, { absolute: true, doctrine: k === 0 ? doctrine() : null });
      if (res?.error) m.player.send({ t: 'error', msg: res.error });
    });
    return room;
  }

  function startFvf(lb) {
    const s = lb.settings;
    const room = createRoom({
      name: `Fleet VS Fleet ${lb.code}`, mode: 'deathmatch', mapId: s.mapId, time: s.time,
      weather: s.weather, fog: s.fog, maxPlayers: MP_MODES.fvf.max, private: true, autoStart: false, mp: 'fvf',
    });
    // Each captain's squadrons start over his own end of the field, spread
    // across it captain by captain so nobody's take off in a heap.
    const seen = [0, 0];
    for (const m of lb.members.values()) {
      const r = room.join(m.player, { name: m.player.name, classId: m.classId, team: m.team });
      if (r.error) { m.player.send({ t: 'error', msg: r.error }); continue; }
      const half = room.state.world.half;
      for (const b of m.bombers || []) {
        const k = seen[m.team]++;
        const x = ((k % 6) - 2.5) * half * 0.12;
        room.addBomberOnTeam(m.team, b.id, { x, z: (m.team === 0 ? -half : half) * (0.92 - Math.floor(k / 6) * 0.04) }, b.n);
      }
    }
    return room;
  }

  function startStations(lb) {
    const s = lb.settings;
    const room = createRoom({
      name: `Battle Stations ${lb.code}`, mode: 'deathmatch', mapId: 'open_ocean', time: s.time,
      weather: s.weather, maxPlayers: MP_MODES.stations.max, private: true, autoStart: false,
      botSkill: 'veteran', mp: 'stations',
    });
    const members = [...lb.members.values()];
    const host = members.find((m) => m.player.id === lb.hostId) || members[0];
    const { ship } = room.join(host.player, { name: 'Yamato', classId: 'yamato', team: 0 });
    for (const m of members) if (m !== host) room.seatCrew(m.player, ship);
    // A carrier for every hand aboard her, and three to start with.
    const n = Math.min(STATIONS_FLEET.length, 2 + members.length);
    for (let i = 0; i < n; i++) room.addBotOnTeam(1, 'veteran', STATIONS_FLEET[i]);
    setSurvival(room.state, 0, HOLD_OUT);
    room.broadcastRoster();
    return room;
  }

  /** A word from Fleet HQ once a minute in Battle Stations: how long is left. */
  function holdOutClock(room) {
    let said = 0;
    const timer = setInterval(() => {
      if (room.phase !== 'battle') { if (room.phase === 'ended' || !room.timer) clearInterval(timer); return; }
      const left = Math.ceil((HOLD_OUT - room.state.t) / 60);
      if (left > 0 && left < 10 && left !== said) {
        said = left;
        room.broadcast({ t: 'chat', sys: 1, from: 'Fleet HQ', msg: `Hold out ${left} more minute${left === 1 ? '' : 's'}.` });
      }
    }, 1000);
  }

  function start(lb) {
    const room = lb.mode === 'fvf' ? startFvf(lb) : lb.mode === 'stations' ? startStations(lb) : startFleet(lb);
    lb.phase = 'battle';
    lobbies.delete(lb.code);
    room.start();
    for (const m of lb.members.values()) {
      m.player.lobby = null;
      if (m.player.room === room) sendJoined(m.player, room);
    }
    if (lb.mode === 'stations') {
      room.broadcast({ t: 'chat', sys: 1, from: 'Fleet HQ', msg: 'Carrier strikes inbound. Sink them all, or stay afloat for ten minutes.' });
      holdOutClock(room);
    }
  }

  /** Every multiplayer message the service takes. True if it was one. */
  function handle(player, msg) {
    const lb = player.lobby;
    const me = lb?.members.get(player.id);
    switch (msg.t) {
      case 'mpList':
        player.send({ t: 'mpList', lobbies: openList() });
        return true;

      case 'mpHost': {
        // A lobby and its code first, and nothing else: what kind of battle
        // it is, and where, the host settles once it is open (see mpMode).
        if (player.lobby) leave(player);
        const fresh = {
          code: newCode(), mode: null, hostId: player.id, phase: 'lobby',
          settings: { ...cleanSettings(msg.settings), fixed: false }, members: new Map(),
        };
        lobbies.set(fresh.code, fresh);
        join(player, fresh, msg.name);
        fresh.members.get(player.id).team = 0;
        if (MP_MODES[msg.mode]) setMode(fresh, msg.mode);
        sendLobby(fresh);
        return true;
      }

      case 'mpMode': {
        if (!me || player.id !== lb.hostId) return true;
        if (!MP_MODES[msg.mode]) { player.send({ t: 'error', msg: 'There is no such battle.' }); return true; }
        if (lb.members.size > MP_MODES[msg.mode].max) {
          player.send({ t: 'error', msg: `${MP_MODES[msg.mode].name} takes ${MP_MODES[msg.mode].max} captains at most.` });
          return true;
        }
        if (lb.mode !== msg.mode) {
          setMode(lb, msg.mode);
          broadcast(lb, { t: 'chat', sys: 1, from: 'Lobby', msg: `The host has chosen ${MP_MODES[msg.mode].name}.` });
        }
        sendLobby(lb);
        return true;
      }

      case 'mpJoin': {
        const code = String(msg.code || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
        const to = lobbies.get(code);
        if (!to || to.phase !== 'lobby') { player.send({ t: 'error', msg: 'There is no battle forming under that code.' }); return true; }
        if (to.members.size >= maxOf(to) && !to.members.has(player.id)) {
          player.send({ t: 'error', msg: 'That battle is full.' });
          return true;
        }
        if (!to.members.has(player.id)) join(player, to, msg.name);
        else sendLobby(to);
        return true;
      }

      case 'mpLeave':
        leave(player);
        player.send({ t: 'mpLeft' });
        return true;

      case 'mpSide': {
        if (!me || !lb.mode || MP_MODES[lb.mode].coop) return true;
        const team = msg.team === 1 ? 1 : 0;
        if (me.team !== team) {
          me.team = team;
          // What he laid out was laid out for the other end of the field.
          me.forces = null;
          me.ready = false;
        }
        sendLobby(lb);
        return true;
      }

      case 'mpShip': {
        if (!me || lb.mode !== 'fvf') return true;
        if (PLAYABLE.includes(msg.classId)) me.classId = msg.classId;
        sendLobby(lb);
        return true;
      }

      // Fleet VS Fleet: the bomber squadrons he brings beside his ship, each
      // a type and a flight of three or one. Which ones he may have (the
      // modern and premium ones behind their passes) is his own game's to
      // decide, as it is for his ship.
      case 'mpBombers': {
        if (!me || lb.mode !== 'fvf') return true;
        me.bombers = cleanFvfBombers(msg.bombers);
        sendLobby(lb);
        return true;
      }

      case 'mpForces': {
        if (!me || !modeOf(lb)?.fleet) return true;
        // The host's first forces set the battlefield, off his briefing: the
        // place, the hour, the weather. Everybody else lays out on that.
        if (player.id === lb.hostId && msg.settings) {
          const next = cleanSettings(msg.settings);
          const was = lb.settings;
          const moved = !was.fixed || ['mapId', 'seed', 'half', 'lon', 'lat'].some((k) => was[k] !== next[k]);
          lb.settings = { ...next, fixed: true };
          if (moved) {
            for (const o of lb.members.values()) if (o !== me && o.forces) { o.forces = null; o.ready = false; }
          }
        } else if (!lb.settings.fixed) {
          player.send({ t: 'error', msg: 'Wait for the host to set the battlefield first.' });
          return true;
        }
        me.forces = cleanForces(msg.forces, me.team);
        me.ready = true;
        sendLobby(lb);
        return true;
      }

      case 'mpSettings': {
        // Only the host, and only what does not move anybody's plan: the
        // hour and the weather for every mode, and the theatre for the one
        // mode nobody lays anything out in.
        if (!me || player.id !== lb.hostId) return true;
        const was = lb.settings;
        const next = cleanSettings({ ...was, ...msg.settings });
        lb.settings = {
          ...was, time: next.time, weather: next.weather, fog: next.fog,
          ...(lb.mode === 'fvf' ? { mapId: next.mapId, place: MAP_PRESETS.find((p) => p.id === next.mapId)?.name || '' } : {}),
          fixed: was.fixed,
        };
        sendLobby(lb);
        return true;
      }

      case 'mpReady': {
        if (!me) return true;
        if (!lb.mode) { player.send({ t: 'error', msg: 'The host has not chosen the battle yet.' }); return true; }
        if (MP_MODES[lb.mode].fleet && !me.forces) {
          player.send({ t: 'error', msg: 'Commission your forces first.' });
          return true;
        }
        me.ready = msg.on !== false;
        sendLobby(lb);
        return true;
      }

      case 'mpStart': {
        if (!me) return true;
        if (player.id !== lb.hostId) { player.send({ t: 'error', msg: 'Only the host can start the battle.' }); return true; }
        const why = blocker(lb);
        if (why) { player.send({ t: 'error', msg: why }); return true; }
        try {
          start(lb);
        } catch (e) {
          console.error('multiplayer battle would not start', e);
          broadcast(lb, { t: 'error', msg: 'The battle could not be raised.' });
        }
        return true;
      }

      case 'chat': {
        if (player.room || !lb) return false;
        const text = String(msg.msg || '').slice(0, 140).trim();
        if (text) broadcast(lb, { t: 'chat', from: player.name, team: modeOf(lb)?.coop ? 0 : me.team, msg: text });
        return true;
      }

      default:
        return false;
    }
  }

  return { handle, leave, lobbies };
}
