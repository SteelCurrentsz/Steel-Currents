// Bridge instruments: the conn keys and their panels, damage state, the plot
// and the feeds. Her guns are fought by her own officers and have no controls
// here; what a captain works is her speed, her aircraft and her damage control,
// and he lays her course off on the plot.

import { portOut, showMore } from './phonehud.js';
import { onTap } from './tap.js';
import { chartGrain } from './worldmap.js';
import { SHIP_CLASSES, radarSet, sonarSet } from '../../shared/ships.js';
import { MAP_HALF, islandRing, CHART_X, sightOf, radarWeatherOf } from '../../shared/world.js';
import { BATTERIES } from '../../shared/batteries.js';
import { BOMBERS } from '../../shared/bombers.js';
import { MPS_TO_KNOTS, clamp, wrapAngle, angleDelta, dist } from '../../shared/math.js';
import { SECTIONS, torpedoClear, layFloor, partyCount, MISSILE_CODE as MISSILE_CODES, samKinds } from '../../shared/sim.js';
import { SOURCES } from '../../shared/hitlog.js';
import { MISSILE_SHAPES } from './render/missiles.js';

/** The key each missile is fired on, by kind (see onKey in game.js). */
export const MISSILE_KEYS = {
  tomahawk: 'Z', harpoon: 'V', asroc: 'U', sm2: 'I', sm2er: 'O', sm3: 'Y', sunburn: 'V', uragan: 'I', vulcan: 'V', s300: 'O', osa: 'I', essm: 'I', ram: 'O', aster15: 'I', mistral: 'O', granit: 'V', kinzhal: 'I',
};
import {
  worksTargets, townTargetId, wallTargetId, wallSections, sectionSpan, wallDamage, cityToWorld,
} from '../../shared/works.js';

const $ = (id) => document.getElementById(id);

// Text written to the page only when it changes. Most of what the HUD shows is
// the same frame after frame, and writing a node -- even with what it already
// says -- makes the browser work its styles and its layout over again.
const setText = (el, v) => {
  if (!el) return;
  const t = v == null ? '' : String(v);
  if (el.textContent !== t) el.textContent = t;
};
const setHtml = (el, html) => {
  if (!el || el.__html === html) return;
  el.__html = html;
  el.innerHTML = html;
};
/** Text made safe to put into markup. */
const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

// The engine-room telegraph, bottom to top: astern, stop, and up through her
// speeds. The order is the lever's order, not an array's.
const NOTCHES = ['ASTERN', 'STOP', 'SLOW', 'HALF', 'FULL', 'FLANK'];

/**
 * What the next call-away will do, on the chip and on the button.
 *
 * Damage control goes in two stages and the difference matters a great deal:
 * the first gets the party to the bulkheads and shores what it can reach,
 * which slows the sea and does not stop it, and only the second gets the pumps
 * going. A captain has to be able to see which of the two he is about to
 * order, so the button says so.
 */
const DC_NEXT = ['SHORE', 'PUMPS', 'READY'];
const DC_ORDER = ['Shore up', 'Start pumps', 'Damage control'];

/** The jobs a damage control party is cycled through, and what its key says. */
const PARTY_CYCLE = [null, 'pump', 'repair', 'guns', 'engine'];
const PARTY_KEY = { '': 'STAND BY', auto: 'AUTO', pump: 'PUMPS', repair: 'REPAIR', guns: 'GUNS', engine: 'ENGINES' };

const PANEL_TITLES = {
  helm: 'ENGINE', dmg: 'DAMAGE', arms: 'ARSENAL', air: 'AIR GROUP',
  ship: 'DAMAGE CONTROL', lamps: 'SEARCH LIGHTS', human: 'HUMAN VIEW', targeting: 'TARGETING',
};

/** The pin put in her plan where the human view is to stand you. */
const PIN_ICON = `<svg viewBox="0 0 24 32" aria-hidden="true">
        <path d="M12 1.5c-5.8 0-10 4.3-10 9.9 0 7.3 10 19.1 10 19.1s10-11.8 10-19.1c0-5.6-4.2-9.9-10-9.9z"
              fill="currentColor" stroke="#10161c" stroke-width="1.4"/>
        <circle cx="12" cy="11.2" r="3.6" fill="#10161c"/>
      </svg>`;

/** The lighthouse a lamp is marked with on the plan. */
const LAMP_ICON = `<svg viewBox="0 0 32 32" aria-hidden="true" class="lamp-icon">
        <path d="M12.2 12.5h7.6l1.9 15.5H10.3z" fill="currentColor"/>
        <path d="M11.5 9h9v3.5h-9z" fill="none" stroke="currentColor" stroke-width="1.8"/>
        <path d="M13 9V6.6L16 4.6l3 2V9" fill="currentColor"/>
        <path d="M8.6 28.8h14.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        <path d="M23.2 8.4l5.4-2.2M23.2 12.2l5.4 2.2M8.8 8.4L3.4 6.2M8.8 12.2l-5.4 2.2"
              stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
      </svg>`;

const M_TO_YARDS = 1.09361;

/** What each of a bomber's gun positions is called on the gunner's key. */
const TURRET_LABEL = {
  nose: 'Nose', chin: 'Chin', dorsal: 'Mid-upper', ball: 'Ball',
  tail: 'Tail', gondola: 'Ventral', rear: 'Rear',
  upper: 'Fwd upper', lower: 'Fwd lower', aftupper: 'Aft upper', aftlower: 'Aft lower',
};

/** The top of the throttle ladder: a tenth over full power, which is emergency power. */
export const THROTTLE_MAX = 1.1;

/** What a mounting is allowed to engage, in the words a gunnery officer uses. */
const ROLE_LABEL = {
  surface: 'Surface', aa: 'Air', dp: 'Dual purpose', sub: 'Submarine',
};

/**
 * Everything she carries, in the order a gunnery officer would list it:
 * the main battery, the secondary, the light battery, and then whatever else
 * is aboard that goes off.
 *
 * Each entry is what the arsenal panel shows -- the mounting's name, its bore,
 * how long it takes to load, how far it reaches and what it may be laid on.
 */
/**
 * The mountings the targeting panel lays: every main turret, every secondary
 * mounting, every dual-purpose mounting of her light battery and every torpedo
 * bank -- and none of the light anti-aircraft guns. Each is `{ kind, i, label,
 * at }`: which of the model's lists it is in and where, a short name for its
 * button, and where her datasheet stands it.
 */
export function targetingMounts(cls) {
  const out = [];
  const name = (m, fallback) => (m.name && m.name.length <= 8 ? m.name : fallback);
  (cls.turrets || []).forEach((m, i) => out.push({ kind: 'main', i, label: name(m, `M${i + 1}`), at: m, group: 'Main' }));
  ((cls.secondary && cls.secondary.mounts) || []).forEach((m, i) => out.push({ kind: 'sec', i, label: name(m, `S${i + 1}`), at: m, group: 'Secondary' }));
  let at = 0, dp = 0;
  for (const g of (cls.aa && cls.aa.guns) || []) {
    if (g.role === 'dp') g.mounts.forEach((m, j) => out.push({ kind: 'dp', i: at + j, label: name(m, `DP${++dp}`), at: m, group: 'Dual purpose' }));
    at += g.mounts.length;
  }
  ((cls.torpedoes && cls.torpedoes.mounts) || []).forEach((m, i) => out.push({ kind: 'torp', i, label: name(m, `T${i + 1}`), at: m, group: 'Torpedoes' }));
  return out;
}

export function arsenal(cls) {
  const rows = [];
  const barrels = (mounts) => mounts.reduce((n, m) => n + (m.guns || 1), 0);
  // What the gun will go through, in millimetres of belt armour at a fighting
  // range. The armour-piercing round where there is one, because that is the
  // round the figure is about: high explosive is fused to burst on the plate
  // and its "penetration" is a sixth of the bore whatever the gun.
  const pierce = (battery) => {
    if (!battery || !battery.shells) return null;
    const ap = battery.shells.ap || battery.shells.he;
    return ap ? ap.pen : null;
  };
  const hasBoth = (battery) => !!(battery && battery.shells
    && battery.shells.ap && battery.shells.he);
  // A boat with no gun mounted has no main battery to list: the Landing
  // Craft Mechanized carries a stand-in gun so that anything asking every
  // class for one gets an answer, and it used to be listed as a weapon called
  // "None".
  if (cls.gun && cls.turrets?.length) {
    rows.push({
      name: cls.gun.name || `${cls.gun.caliber} mm`,
      caliber: cls.gun.caliber,
      barrels: barrels(cls.turrets),
      mounts: cls.turrets.length,
      reload: cls.gun.reload,
      range: cls.gun.range,
      role: cls.gun.role || 'surface',
      pen: pierce(cls.gun),
      // Which of her loading orders this battery answers to, when it has both
      // rounds to choose between.
      shell: hasBoth(cls.gun) ? 'main' : null,
      band: 'Main battery',
      specs: cls.turrets,
      // Which array on the wire says what condition each of these mountings
      // is in. Her main and secondary batteries are laid and fired mounting by
      // mounting and the simulation keeps state for each; her close-range guns
      // are not, so their condition is worked out from the piece of ship they
      // stand on.
      cond: 'gc',
    });
  }
  if (cls.secondary) {
    rows.push({
      name: cls.secondary.name,
      caliber: cls.secondary.caliber,
      barrels: barrels(cls.secondary.mounts),
      mounts: cls.secondary.mounts.length,
      reload: cls.secondary.reload,
      range: cls.secondary.range,
      role: cls.secondary.role || 'dp',
      pen: pierce(cls.secondary),
      shell: hasBoth(cls.secondary) ? 'sec' : null,
      band: 'Secondary battery',
      specs: cls.secondary.mounts,
      cond: 'sc',
    });
  }
  // Where each light gun's mountings start in the flat close-range battery.
  // The arsenal lists them gun type by gun type; the model builds them in the
  // same order and the simulation names them in the same order, and this is
  // what ties a row's third mounting to the ship's third mounting of that gun.
  let lightAt = 0;
  for (const g of (cls.aa && cls.aa.guns) || []) {
    rows.push({
      lightAt,
      name: g.name,
      caliber: g.caliber,
      barrels: barrels(g.mounts),
      mounts: g.mounts.length,
      reload: g.reload,
      range: g.range,
      role: g.role || 'aa',
      // An automatic gun has no shell table of its own: what a 40 mm will go
      // through is what any shell of that bore fused to burst on the plate
      // will, which is about a sixth of it.
      pen: Math.round(g.caliber / 6),
      band: 'Light battery',
      specs: g.mounts,
    });
    lightAt += g.mounts.length;
  }
  // Her anti-aircraft rocket launchers (the Hyuga's 12 cm, the Hood's UP),
  // a part of their own as every other weapon has: laid and fired by their
  // own crews (see stepAaRockets in sim.js), a ripple of the whole box at an
  // aeroplane's run. The row reads where they bear like any battery's.
  if (cls.aaRockets) {
    const A = cls.aaRockets;
    const n = A.mounts.length;
    rows.push({
      name: A.name,
      caliber: A.caliber,
      barrels: n * A.tubes,
      mounts: n,
      reload: A.reload,
      range: A.range,
      role: 'aa',
      pen: null,
      band: 'AA rockets',
      note: `${n} ${n === 1 ? 'launcher' : 'launchers'} of ${A.tubes} tubes · `
        + (A.kind === 'up' ? 'parachute mines on wires' : 'thermite shrapnel, burst ahead of her')
        + ' · laid by their own crews',
      specs: A.mounts.map((m) => ({ ...m, guns: A.tubes })),
      aaRockets: true,
    });
  }
  if (cls.torpedoes) {
    const T = cls.torpedoes;
    rows.push({
      name: T.name || 'Torpedo',
      caliber: T.caliber || 533,
      barrels: T.mounts.reduce((n, m) => n + m.tubes, 0),
      mounts: T.mounts.length,
      reload: T.reload,
      range: T.range,
      role: T.role || 'surface',
      // A torpedo does not go through armour. It goes off against her side
      // under the belt and opens thirty square metres of her to the sea, so
      // there is no penetration figure to give.
      pen: null,
      band: 'Torpedo tubes',
      specs: T.mounts.map((m) => ({ ...m, guns: m.tubes })),
      // Tubes have a second thing in their way besides their own training
      // gear: the ship they are bolted to. See torpedoClear.
      hull: cls,
    });
  }
  // Her anti-submarine rocket launchers. Her own fire control lays and fires
  // them (see stepRbu) unless somebody goes down to one: pressing one on her
  // lays it by hand, and it fires its ripple where he holds when he says so.
  // The row reads where they bear like any battery's.
  if (cls.rbu) {
    const R = cls.rbu;
    rows.push({
      name: R.name,
      caliber: R.caliber,
      barrels: R.mounts.length * R.tubes,
      mounts: R.mounts.length,
      reload: R.reload,
      range: R.range,
      // Ships, boats under the sea and the torpedoes running at her.
      role: 'sub',
      pen: null,
      band: 'ASW rockets',
      note: R.note || 'Fired by her own fire control, or laid by hand: torpedoes, submarines, ships',
      specs: R.mounts.map((m) => ({ ...m, guns: R.tubes })),
    });
  }
  // Her missiles: a row to each kind, its launchers and what she carries. A
  // missile is not laid on a bearing -- it turns onto its target once it is
  // off the rail -- so its row reads how many are left aboard instead.
  if (cls.missiles) {
    const M = cls.missiles;
    const cells = M.vls ? M.vls.cells.length : 0;
    Object.entries(M.kinds).forEach(([kind, K], slot) => {
      const launch = K.launch || (kind === 'tomahawk' ? 'box' : 'tube');
      const launchers = K.launchers || (launch === 'box' ? M.boxes.length : launch === 'vls' ? 2 : launch === 'rail' ? M.rails.filter((rl) => !rl[4] || rl[4] === kind).length
        : Math.round(M.tubes.filter((t) => !t[5] || t[5] === kind).length / 4));
      const role = K.role === 'sam' || K.role === 'abm' ? 'aa' : K.role === 'asroc' ? 'sub' : 'surface';
      rows.push({
        name: K.name,
        caliber: null,
        barrels: K.rounds,
        mounts: launchers,
        reload: K.interval,
        range: K.range,
        role,
        pen: null,
        band: 'Missiles',
        note: K.note || (launch === 'box' ? `${K.rounds} in ${launchers} armoured box launchers`
          : launch === 'vls' ? `${K.rounds} as sailed, in her ${cells}-cell Mk 41 VLS (loaded in the yard)`
            : launch === 'rail' ? `${K.rounds} for ${launchers} single-arm launchers`
              : `${K.rounds} in ${launchers} quadruple canisters`),
        missile: kind,
        vls: launch === 'vls',
        slot,
      });
    });
  }
  if (cls.depthCharges) {
    const D = cls.depthCharges;
    const racks = (D.racks || []).length;
    const throwers = (D.throwers || []).length;
    rows.push({
      name: D.name,
      caliber: null,
      barrels: racks + throwers,
      mounts: racks + throwers,
      reload: D.reload,
      // A depth charge has no range in the sense a gun has one: it goes into
      // the water where the ship is. What it has instead is a depth, and that
      // is the number a captain actually sets -- so the row carries the
      // hydrostat settings under it rather than a range. See
      // buildChargeControls.
      range: null,
      role: D.role || 'sub',
      // A depth charge does not pierce anything. It goes off under a boat and
      // crushes her, which is a different question entirely.
      pen: null,
      band: 'Depth charges',
      note: `${racks} racks, ${throwers} throwers, ${D.carried} carried`,
      // The racks and the throwers where they stand on her, so pressing the
      // row raises her with the gear lit up and one of them can be ordered to
      // let go on its own. Racks first, which is the order everything else
      // numbers them in. See chargeMounts.
      specs: [
        ...(D.racks || []).map((m) => ({ ...m, guns: 1 })),
        ...(D.throwers || []).map((m) => ({ ...m, guns: 1 })),
      ],
      // Which array on the wire carries a reload clock for each of them.
      charges: true,
    });
  }
  // Her Kaiten: six on her deck, each let go in turn and steered in by hand.
  if (cls.kaiten) {
    const K = cls.kaiten;
    rows.push({
      name: K.name,
      caliber: null,
      barrels: K.racks.length,
      mounts: K.racks.length,
      reload: null,
      range: null,
      role: 'surface',
      pen: null,
      band: 'Kaiten',
      note: `${K.carried} on deck, 30 kn, steered by hand; not reloaded`,
      specs: K.racks.map((m) => ({ ...m, angle: m.side > 0 ? Math.PI / 2 : -Math.PI / 2, arc: 0.3, guns: 1 })),
      kaiten: true,
    });
  }
  return rows;
}

/**
 * What the bridge you are standing on has its guns laid on.
 *
 * `shown` is the ship the camera is on -- your own, or whoever you have picked
 * off the plot and are watching. She picks her own target: her gunnery officer
 * does, whoever has the con, and she carries who it is in her snapshot. All
 * this does is find that ship on the plot and read her off it.
 *
 * The range is from `own` -- your own hull -- rather than from the bridge the
 * camera happens to be standing on. The plot in the corner is your chart table
 * and the mark in the middle of it is you; this is that same range written
 * out. Her speed is only there when your side has actually sighted her: a ship
 * that is a mark on the plot has a position and a heading and no more, and
 * guessing at her speed off those would be inventing it.
 *
 * Null when she is not shooting at anything, or when what she picked has since
 * gone down.
 */
export function readTarget(shown, snap, own) {
  if (!shown || !snap || !own || !shown.tg) return null;
  const her = snap.ships.find((s) => s.i === shown.tg)
    || (snap.contacts || []).find((s) => s.i === shown.tg);
  if (!her) return null;
  return {
    name: her.n || 'Contact',
    range: dist(own.x, own.z, her.x, her.z),
    speed: her.v === undefined ? null : Math.abs(her.v) * MPS_TO_KNOTS,
  };
}

class HudBase {
  constructor({ team, world, onLeave }) {
    this.team = team;
    this.world = world;
    this.el = {
      ownName: $('own-name'), condRow: $('cond-row'),
      integrity: $('integrity'), integrityLost: $('integrity-lost'),
      igRows: ['ig-structural', 'ig-flooding', 'ig-internal'].map((id) => {
        const row = $(id);
        return row ? { row, pct: row.querySelector('b'), fill: row.querySelector('.integrity-fill') } : null;
      }),
      status: $('status-row'),
      targetPlate: $('target-plate'), targetName: $('target-name'),
      shellCam: $('shell-cam'),
      timeWarp: $('time-warp'),
      timeWarpN: $('time-warp-n'),
      timeSlow: $('time-slow'), timeSlowN: $('time-slow-n'),
      aiCtl: $('ai-ctl'), aiCtlS: $('ai-ctl-s'),
      targetLine: $('target-line'),
      connKeys: $('conn-keys'), connPanel: $('conn-panel'),
      connTitle: $('conn-panel-title'), connSub: $('conn-panel-sub'),
      flyTake: $('fly-take'), cockpit: $('cockpit'), hudLeft: $('hud-left'),
      gunSeat: $('gun-seat'), gunnerFire: $('gunner-fire'),
      flySpeed: $('fly-speed'), flyAlt: $('fly-alt'), flyG: $('fly-g'),
      flyThr: $('fly-thr'), flyStall: $('fly-stall'),
      flyThrottle: $('fly-throttle'), flyThrottleFill: $('fly-throttle-fill'),
      flyThrottleKnob: $('fly-throttle-knob'),
      flySwipe: $('fly-swipe'), flyHint: $('fly-hint'),
      flyReticle: $('fly-reticle'), flyAim: $('fly-aim'), bombSight: $('bomb-sight'),
      bombSightHint: $('bomb-sight-hint'), flyLead: $('fly-lead'),
      flyFar: $('fly-far'), flyGuns2: $('fly-guns2'), flyZoom: $('fly-zoom'),
      flyAmmo: $('fly-ammo'), flyAmmo2: $('fly-ammo2'),
      flyIdentType: $('fly-ident-type'), flyIdentSub: $('fly-ident-sub'),
      flyDamage: $('fly-damage'), flyDamageBoard: $('fly-damage-board'),
      flyDamageParts: $('fly-damage-parts'),
      flyGuns: $('fly-guns'), flyDrop: $('fly-drop'), flyLeave: $('fly-leave'),
      flyArms: $('fly-arms'), flyBombCam: $('fly-bombcam'), flyMoves: $('fly-moves'),
      flyBrakes: $('fly-brakes'), flyWalk: $('fly-walk'),
      flyHover: $('fly-hover'),
      flyLock: $('fly-lock'), flyLockLabel: $('fly-lock-label'),
      flyLockOn: $('fly-lockon'), flyMsl: $('fly-msl'),
      flyChaff: $('fly-chaff'), flyChaffN: $('fly-chaff-n'),
      flyStores: $('fly-stores'), flyStoresList: $('fly-stores-list'),
      flyStoresLoad: $('fly-stores-load'), flySalvo: $('fly-salvo'),
      connBody: $('conn-panel-body'),
      timer: $('battle-timer'),
      killfeed: $('killfeed'),
      ribbons: $('ribbons'), scoreboard: $('scoreboard'),
      scoreTable: $('scoreboard-table'), minimap: $('minimap'), minimapWrap: $('minimap-wrap'),
      hudRight: $('hud-right'), hudTop: $('hud-top'),
      bigPlot: $('minimap-big'), plotTable: $('plot-table'),
      sink: $('sink-overlay'), reticle: $('reticle'),
      watchBanner: $('watch-banner'), watchWhat: $('watch-what'),
    };
    // The banner folds away to a tab and back; how it was left is kept.
    {
      const tuck = $('watch-tuck');
      const banner = this.el.watchBanner;
      const set = (on) => {
        if (!banner || !tuck) return;
        banner.classList.toggle('tucked', on);
        tuck.innerHTML = on ? '&#9666;' : '&#9656;';
        const say = on ? 'Show this bar' : 'Hide this bar';
        tuck.title = say;
        tuck.setAttribute('aria-label', say);
        tuck.setAttribute('aria-expanded', on ? 'false' : 'true');
      };
      let on = false;
      try { on = localStorage.getItem('steel-currents:watch-tucked') === '1'; } catch { /* not kept */ }
      set(on);
      if (tuck) {
        tuck.onclick = (e) => {
          e.stopPropagation();
          on = !banner.classList.contains('tucked');
          set(on);
          try { localStorage.setItem('steel-currents:watch-tucked', on ? '1' : '0'); } catch { /* not kept */ }
        };
      }
    }
    this.built = false;
    this.lastRibbon = 0;
    this.onPick = null;
    this.onToggleMap = null;
    this.watching = null;
    // The two plots: the one in the corner and the chart table in the middle.
    // Both are drawn from the same call, and each remembers what it drew -- in
    // its own box's pixels -- so a tap on either can be turned back into the
    // hull or the gun that was tapped.
    // Each carries its own view: how far in it is zoomed and what it is
    // centred on, in metres. The corner plot is always the whole battlefield;
    // the table is the one a captain works in close on.
    this.plots = [
      { cv: this.el.minimap, ctx: this.el.minimap.getContext('2d'), marks: [], view: { x: 0, z: 0, zoom: 1 } },
      { cv: this.el.bigPlot, ctx: this.el.bigPlot.getContext('2d'), marks: [], view: { x: 0, z: 0, zoom: 1 } },
    ];
    // The corner plot is the command table now, not a button that opens one:
    // it has the whole corner to itself and a ship on it is big enough to put a
    // finger on. Tap one of your own to take her under orders, tap open water
    // to send her there. The big table is still there, on M.
    this.bindPick(this.el.minimap, 0);
    // And the magnifier in its corner, which is the way to the big chart now
    // that the plot itself is a control.
    document.getElementById('plot-open')?.addEventListener('pointerdown', (e) => {
      e.preventDefault(); e.stopPropagation();
      this.onToggleMap?.();
    });
    this.bindTable();
    // Anywhere off the table puts it away, which is what a captain expects of
    // something laid over his bridge windows.
    this.el.plotTable.addEventListener('pointerdown', (e) => {
      if (e.target === this.el.plotTable) { e.preventDefault(); this.onToggleMap?.(); }
    });
    $('btn-leave').onclick = onLeave;
    // The way home once the action is over. Hidden until there is one.
    // The way home, in the corner from the first moment of the battle. Before
    // the battle is decided a press only asks again -- it is a small key in a
    // corner a thumb rests near -- and a second within a few seconds leaves.
    portOut(false);
    this.el.port = $('btn-port');
    if (this.el.port) {
      const key = this.el.port;
      key.hidden = false;
      key.textContent = 'Back To Port';
      key.classList.remove('arm');
      this.portDone = false;
      let armed = 0;
      key.onclick = () => {
        if (this.portDone || (armed && performance.now() - armed < 3500)) { onLeave(); return; }
        armed = performance.now();
        key.classList.add('arm');
        key.textContent = 'Leave battle?';
        clearTimeout(this.portTimer);
        this.portTimer = setTimeout(() => {
          armed = 0;
          key.classList.remove('arm');
          key.textContent = 'Back To Port';
        }, 3500);
      };
    }
  }

  /**
   * Make a plot pickable: a tap on it is a pick, a drag on it is not.
   *
   * The chart table has its own handling because it pans and zooms as well; the
   * corner plot does neither, so it only has to tell a tap from a smudge.
   */
  bindPick(cv, which) {
    let from = null;
    cv.addEventListener('pointerdown', (e) => {
      e.preventDefault(); e.stopPropagation();
      from = { x: e.clientX, y: e.clientY };
    });
    const up = (e) => {
      if (!from) return;
      const moved = Math.hypot(e.clientX - from.x, e.clientY - from.y);
      from = null;
      if (moved < 8) this.onPick?.(this.hitPlot(e, which), this.plotPoint(e, which));
    };
    cv.addEventListener('pointerup', up);
    cv.addEventListener('pointercancel', () => { from = null; });
  }

  /** Is the chart table up? */
  get mapBig() { return !this.el.plotTable.hidden; }

  /**
   * Working the chart table: drag it about, zoom into it, tap a contact on it.
   *
   * A drag and a tap arrive the same way, so they are told apart by how far the
   * finger went: under a few pixels is a tap on a contact, anything more was a
   * captain moving the chart under his hand and must not also send the camera
   * somewhere. Two fingers pinch, which is the only gesture on a chart that
   * everybody already knows.
   */
  bindTable() {
    const cv = this.el.bigPlot;
    const view = this.plots[1].view;
    const pointers = new Map();
    let moved = 0;
    let pinch = 0;

    const at = (e) => {
      const r = cv.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top, box: r.width || 1 };
    };
    // Metres per pixel at this zoom, which is what turns a drag into a course
    // over the ground.
    const perPx = (box) => ((this.world?.half || MAP_HALF) * 2) / (box * view.zoom);

    const clampView = (box) => {
      const H = this.world?.half || MAP_HALF;
      const half = (H * 2) / view.zoom / 2;
      const slack = Math.max(0, H - half);
      view.x = clamp(view.x, -slack, slack);
      view.z = clamp(view.z, -slack, slack);
      return box;
    };

    const zoomAt = (p, factor) => {
      const m = perPx(p.box);
      // What is under the finger before, and after: the difference is the pan
      // that keeps it under the finger.
      const bx = view.x + CHART_X * (p.x - p.box / 2) * m;
      const bz = view.z - (p.y - p.box / 2) * m;
      view.zoom = clamp(view.zoom * factor, 1, 12);
      const m2 = perPx(p.box);
      view.x = bx - CHART_X * (p.x - p.box / 2) * m2;
      view.z = bz + (p.y - p.box / 2) * m2;
      clampView(p.box);
    };

    cv.addEventListener('pointerdown', (e) => {
      e.preventDefault(); e.stopPropagation();
      cv.setPointerCapture?.(e.pointerId);
      pointers.set(e.pointerId, at(e));
      if (pointers.size === 1) { moved = 0; cv.classList.add('panning'); }
      if (pointers.size === 2) {
        const [a, b] = [...pointers.values()];
        pinch = Math.hypot(a.x - b.x, a.y - b.y);
      }
    });

    cv.addEventListener('pointermove', (e) => {
      const was = pointers.get(e.pointerId);
      if (!was) return;
      const now = at(e);
      pointers.set(e.pointerId, now);
      if (pointers.size === 2) {
        const [a, b] = [...pointers.values()];
        const d = Math.hypot(a.x - b.x, a.y - b.y);
        if (pinch > 4 && d > 4) {
          zoomAt({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, box: now.box }, d / pinch);
          moved += Math.abs(d - pinch);
        }
        pinch = d;
        return;
      }
      const m = perPx(now.box);
      view.x -= CHART_X * (now.x - was.x) * m;
      view.z += (now.y - was.y) * m;
      moved += Math.hypot(now.x - was.x, now.y - was.y);
      clampView(now.box);
    });

    const up = (e) => {
      if (!pointers.has(e.pointerId)) return;
      pointers.delete(e.pointerId);
      if (pointers.size === 0) {
        cv.classList.remove('panning');
        if (moved < 6) this.onPick?.(this.hitPlot(e, 1), this.plotPoint(e, 1));
      }
    };
    cv.addEventListener('pointerup', up);
    cv.addEventListener('pointercancel', up);

    cv.addEventListener('wheel', (e) => {
      e.preventDefault();
      zoomAt(at(e), Math.exp(-e.deltaY * 0.0016));
    }, { passive: false });

    const key = (id, fn) => document.getElementById(id)?.addEventListener('pointerdown', (e) => {
      e.preventDefault(); e.stopPropagation(); fn();
    });
    const middle = () => ({ x: cv.clientWidth / 2, y: cv.clientWidth / 2, box: cv.clientWidth || 1 });
    key('plot-in', () => zoomAt(middle(), 1.5));
    key('plot-out', () => zoomAt(middle(), 1 / 1.5));
    key('plot-fit', () => { view.x = 0; view.z = 0; view.zoom = 1; });
  }

  /**
   * What was under a tap on the plot, or null for open water.
   *
   * The plot is small and a finger is not, so the pick radius is generous and
   * the nearest mark inside it wins. Batteries are tested first: they do not
   * move, so a captain who wants one has aimed at it.
   */
  hitPlot(e, which = 0) {
    const plot = this.plots[which];
    const el = plot.cv;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return null;
    // Marks are plotted in the box's own pixels, so a tap needs no conversion.
    const px = e.clientX - r.left;
    const py = e.clientY - r.top;
    const reach = Math.max(18, r.width * 0.055);
    // A division in line abreast is a few pixels wide on this plot and your own
    // hull is in the middle of it, so a straight nearest-mark pick keeps
    // landing on yourself — which is the one answer that does nothing. Ranked
    // instead: a gun ashore, then somebody else's hull, then your own, and the
    // nearest inside each rank.
    // A pin of the player's own comes before everything: it is what a double
    // tap is for, and it is usually sitting on top of the ship it is laid on.
    const rank = (m) => (m.kind === 'pin' ? -1 : m.kind === 'battery' || m.kind === 'plane'
      || m.kind === 'bomber' || m.kind === 'torp' ? 0
      // A rifleman under the finger before the hull he is near -- there are
      // a great many of them and each is a speck -- but after a gun or a tank.
      : m.kind === 'soldier' || m.kind === 'barracks' ? 0.7
      : m.kind === 'town' || m.kind === 'wall' ? 1.5
        : m.id === this.selfId ? 2 : 1);
    let best = null;
    for (const mark of plot.marks) {
      const d = Math.hypot(mark.x - px, mark.y - py);
      if (d > reach) continue;
      if (!best || rank(mark) < rank(best) || (rank(mark) === rank(best) && d < best.d)) {
        best = { ...mark, d };
      }
    }
    return best
      ? { kind: best.kind, id: best.id, name: best.name, team: best.team }
      : null;
  }

  /** Where on the battlefield a tap on a plot landed, in metres. */
  plotPoint(e, which = 0) {
    const plot = this.plots[which];
    const r = plot.cv.getBoundingClientRect();
    if (!r.width) return null;
    const size = plot.cv.clientWidth || 240;
    const H = this.world?.half || MAP_HALF;
    const scale = (size / (H * 2)) * plot.view.zoom;
    return {
      x: plot.view.x + (CHART_X * ((e.clientX - r.left) - size / 2)) / scale,
      z: plot.view.z - ((e.clientY - r.top) - size / 2) / scale,
    };
  }

  /** Which ship the chart is conning, so she can be ringed. */
  setSelected(id) { this.selected = id ?? null; }

  /**
   * The fleets-and-squadrons key and its bar. `on` has `toggle`, `form` and
   * `split`, each of which the battle answers.
   */
  bindGrouping(on) {
    const key = (id, fn) => document.getElementById(id)?.addEventListener('pointerdown', (e) => {
      e.preventDefault(); e.stopPropagation(); fn();
    });
    key('group-key', () => on.toggle());
    key('group-form', () => on.form());
    key('group-split', () => on.split());
    this.setGrouping(null);
  }

  /**
   * What has been picked to form a group, `{ kind, ids }`, or null when the
   * plot is not picking. The plot rings what is picked.
   */
  setGrouping(pick) {
    this.groupPick = pick;
    const btn = document.getElementById('group-key');
    const bar = document.getElementById('group-bar');
    const what = document.getElementById('group-what');
    if (btn) btn.setAttribute('aria-pressed', pick ? 'true' : 'false');
    if (!bar) return;
    bar.hidden = !pick;
    if (!pick) return;
    const nb = (pick.bids || []).length;
    const n = pick.ids.length + nb;
    const noun = pick.kind === 'plane' ? (n === 1 ? 'aircraft' : 'aircraft')
      : (n === 1 ? 'ship' : 'ships');
    if (what) {
      what.textContent = n
        ? `${n} ${noun} picked${nb ? ` (${nb} heavy)` : ''} · ${pick.kind === 'plane' ? 'squadron' : 'fleet'}`
        : 'Tap ships, flights or bombers, yours or the enemy\'s';
    }
    const form = document.getElementById('group-form');
    const split = document.getElementById('group-split');
    if (form) form.disabled = n < 2;
    if (split) split.disabled = n < 1;
  }

  /** The Attack key and its bar's Cease key. */
  bindAttack(on) {
    const key = (id, fn) => document.getElementById(id)?.addEventListener('pointerdown', (e) => {
      e.preventDefault(); e.stopPropagation(); fn();
    });
    key('attack-key', () => on.toggle());
    key('attack-cease', () => on.cease());
    this.setAttacking(null);
  }

  /**
   * What has been picked to attack with, `{ units: [{ k, i }] }`, or null
   * when the plot is not picking for an attack. The plot rings what is picked.
   */
  setAttacking(pick) {
    this.attackPick = pick;
    const btn = document.getElementById('attack-key');
    const bar = document.getElementById('attack-bar');
    const what = document.getElementById('attack-what');
    if (btn) btn.setAttribute('aria-pressed', pick ? 'true' : 'false');
    if (!bar) return;
    bar.hidden = !pick;
    if (!pick) return;
    const n = pick.units.length;
    if (what) {
      what.textContent = pick.breath
        ? `Monster One · tap enemy ships to mark them for her atomic breath${pick.marked ? ` (${pick.marked} marked)` : ''}`
        : n
        ? `${n} ${pick.team == null || pick.team === this.team ? '' : 'enemy '}picked · now tap ${pick.team == null || pick.team === this.team ? 'an enemy' : 'one of ours'}, a town or a wall`
        : pick.anySide
          ? 'Tap ships, aircraft or batteries of either side'
          : 'Tap your own ships, aircraft or batteries';
    }
    const cease = document.getElementById('attack-cease');
    if (cease) cease.disabled = n < 1;
  }

  /** The ships marked for Monster One's breath, in order, for the plot to ring. */
  setBreathMarks(ids) { this.breathMarks = ids && ids.length ? ids : null; }

  /** Which contact the camera is watching, so the plot can ring it. */
  setWatching(watch) { this.watching = watch; }

  // ------------------------------------------------------- missile radar ----

  /**
   * The missile radar's controls: fire one of each kind she carries (by its
   * code), step the target on, ride a missile in (by id), lay the next on a
   * ship off the scope (by id), and let her Aegis fire on its own or not.
   */
  bindMissiles({ fire, next, ride, target, aegis }) {
    const box = $('msl-radar');
    if (!box) return;
    this.msl = {
      box, scope: $('msl-scope'), mode: $('msl-mode'), target: $('msl-target'),
      fire: $('msl-fire'), hint: $('msl-hint'), air: $('msl-air'), airKey: '', fireKey: '',
      buttons: [], auto: null,
      pick: { ride, target }, view: null, sweep: 0,
    };
    this.msl.fire.onclick = (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      if (b.dataset.aegis) { aegis?.(); return; }
      if (b.dataset.k) fire(b.dataset.k);
    };
    $('msl-next').onclick = () => next();
    this.msl.air.onclick = (e) => {
      const b = e.target.closest('button[data-i]');
      if (b) ride(Number(b.dataset.i));
    };
    // A tap on the scope: the nearest of her missiles under it is ridden in;
    // failing that, the nearest enemy under it is the next one's target.
    this.msl.scope.addEventListener('pointerdown', (e) => {
      const v = this.msl.view;
      if (!v) return;
      const r = this.msl.scope.getBoundingClientRect();
      const px = ((e.clientX - r.left) / r.width) * 2 - 1, py = ((e.clientY - r.top) / r.height) * 2 - 1;
      const wx = v.cx + px * v.R, wz = v.cz - py * v.R;
      const near = (list) => {
        let best = null, bd = v.R * 0.09;
        for (const q of list) {
          const d = Math.hypot(q.x - wx, q.z - wz);
          if (d < bd) { bd = d; best = q; }
        }
        return best;
      };
      const m = near(v.mine.filter((q) => !q.a));
      if (m) { ride(m.i); return; }
      const t = near(v.foes);
      if (t) target(t.i);
    });
  }

  /**
   * Her fire buttons, one a kind in her datasheet's order, and her Aegis
   * switch if she has a VLS: built again only when she is a different ship.
   */
  buildMissileButtons(cls) {
    const M = this.msl;
    const kinds = Object.entries(cls.missiles.kinds);
    // Her own fire control's switch, if she has surface-to-air missiles for
    // it to fire: Aegis on a ship with a VLS, her own name for it otherwise.
    const vls = samKinds(cls).length > 0;
    const fcs = cls.missiles.fcs || 'AEGIS';
    const key = `${cls.id}`;
    if (key === M.fireKey) return;
    M.fireKey = key;
    M.fire.innerHTML = kinds.map(([k, K]) => `<button type="button" data-k="${MISSILE_CODES[k] || 'h'}">`
      + `<span>${K.short || k.toUpperCase()}</span><b>${K.rounds}</b><i></i></button>`).join('')
      + (vls ? `<button type="button" class="aegis" data-aegis="1"><span>${fcs}</span><b>AUTO</b></button>` : '');
    M.fire.classList.toggle('many', kinds.length + (vls ? 1 : 0) > 2);
    M.buttons = [...M.fire.querySelectorAll('button[data-k]')].map((el, i) => ({
      el, q: el.querySelector('b'), c: el.querySelector('i'), K: kinds[i][1],
    }));
    M.auto = M.fire.querySelector('button[data-aegis]');
    M.hint.textContent = `${kinds.map(([k, K]) => `${MISSILE_KEYS[k] || '?'} ${K.short || k}`).join(' · ')}`
      + `${vls ? ` · L ${fcs === 'AEGIS' ? 'Aegis' : 'auto SAM'}` : ''} · N target · J ride`;
  }

  /** The missile radar, redrawn: null takes it down. */
  setMissiles(d) {
    const M = this.msl;
    if (!M) return;
    if (!d) { if (!M.box.hidden) M.box.hidden = true; return; }
    if (M.box.hidden) M.box.hidden = false;
    this.buildMissileButtons(d.cls);
    M.buttons.forEach((b, i) => {
      const left = d.left ? d.left[i] ?? 0 : b.K.rounds;
      const cool = d.cool ? d.cool[i] ?? 0 : 0;
      setText(b.q, left);
      b.el.classList.toggle('empty', !left);
      b.c.style.width = `${Math.round((1 - Math.min(1, cool / (b.K.interval || 1))) * 100)}%`;
    });
    if (M.auto) {
      const on = d.auto !== false;
      M.auto.classList.toggle('on', on);
      M.auto.querySelector('b').textContent = on ? 'AUTO' : 'HOLD';
    }
    const km = (m) => `${(m / 1000).toFixed(1)} km`;
    M.target.textContent = d.target
      ? `${SHIP_CLASSES[d.target.c]?.name || d.target.name || 'enemy'} · ${km(d.targetRange)}`
      : 'AUTO · NEAREST';
    setText(M.mode, d.riding ? `RIDING ${MISSILE_SHAPES[d.riding.k]?.name.toUpperCase() || 'MISSILE'}` : 'OWN SHIP');
    // Her missiles in the air, as keys to ride them by.
    const key = d.mine.map((m) => `${m.i}${m.a ? 'a' : ''}`).join(',') + `|${d.riding ? d.riding.i : 0}`;
    if (key !== M.airKey) {
      M.airKey = key;
      M.air.innerHTML = d.mine.map((m, n) => `<button type="button" data-i="${m.i}" class="${d.riding && d.riding.i === m.i ? 'on' : ''}">`
        + `${m.k.toUpperCase()}${n + 1}${m.a ? ' ↑' : ''}</button>`).join('');
    }
    this.drawMissileScope(d);
  }

  /** The scope: round the missile being ridden, or round her. North up. */
  drawMissileScope(d) {
    const M = this.msl;
    const cv = M.scope;
    const ctx = cv.getContext('2d');
    const W = cv.width, H = cv.height, C = W / 2;
    const me = d.me;
    if (!me) return;
    const ships = d.snap ? d.snap.ships : [];
    const foes = ships.filter((q) => q.a && q.tm !== d.team);
    const ride = d.riding;
    const cx = ride ? ride.x : me.x, cz = ride ? ride.z : me.z;
    let R = 6000;
    if (!ride) {
      let far = d.target ? Math.hypot(d.target.x - cx, d.target.z - cz) : 0;
      for (const m of d.mine) far = Math.max(far, Math.hypot(m.x - cx, m.z - cz));
      R = Math.min(32000, Math.max(6000, far * 1.15));
    }
    // And what is not a ship that a missile can be laid on: guns ashore and
    // aircraft, as the game hands them over (see missileTargets).
    const others = d.others || [];
    M.view = { cx, cz, R, mine: d.mine, foes: [...foes, ...others] };
    const X = (x) => C + ((x - cx) / R) * C;
    const Y = (z) => C - ((z - cz) / R) * C;
    ctx.clearRect(0, 0, W, H);
    ctx.save();
    ctx.beginPath(); ctx.arc(C, C, C - 1, 0, Math.PI * 2); ctx.clip();
    // Its rings and its sweep.
    ctx.strokeStyle = 'rgba(120, 230, 170, 0.25)';
    ctx.lineWidth = 1;
    for (const f of [1 / 3, 2 / 3, 1]) { ctx.beginPath(); ctx.arc(C, C, (C - 2) * f, 0, Math.PI * 2); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(C, 0); ctx.lineTo(C, H); ctx.moveTo(0, C); ctx.lineTo(W, C); ctx.stroke();
    M.sweep = (M.sweep + 0.09) % (Math.PI * 2);
    const g = ctx.createConicGradient ? ctx.createConicGradient(M.sweep - Math.PI / 2, C, C) : null;
    if (g) {
      g.addColorStop(0, 'rgba(120, 230, 170, 0.28)');
      g.addColorStop(0.12, 'rgba(120, 230, 170, 0)');
      g.addColorStop(1, 'rgba(120, 230, 170, 0)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
    ctx.fillStyle = 'rgba(120, 230, 170, 0.55)';
    ctx.font = '600 15px sans-serif';
    ctx.fillText(`${(R / 1000).toFixed(R < 10000 ? 1 : 0)} km`, 8, H - 10);
    // The ships: hers green, the enemy's red, her target ringed.
    const arrow = (x, y, h, len, col, w = 2) => {
      ctx.strokeStyle = col; ctx.lineWidth = w;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.sin(h) * len, y - Math.cos(h) * len); ctx.stroke();
    };
    for (const q of ships) {
      if (!q.a) continue;
      const own = q.tm === d.team;
      const x = X(q.x), y = Y(q.z);
      ctx.fillStyle = q.i === me.i ? '#8dffb6' : own ? '#4fd08a' : '#ff6a55';
      ctx.beginPath(); ctx.arc(x, y, q.i === me.i ? 6 : 4.5, 0, Math.PI * 2); ctx.fill();
      arrow(x, y, q.h, 10, ctx.fillStyle, 1.5);
      if (d.target && q.i === d.target.i) {
        ctx.strokeStyle = '#ffb347'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(x, y, 10, 0, Math.PI * 2); ctx.stroke();
      }
    }
    // Guns ashore as squares, aircraft as small triangles.
    for (const q of others) {
      const x = X(q.x), y = Y(q.z);
      ctx.fillStyle = '#ff6a55';
      ctx.beginPath();
      if (q.tk === 'a') { ctx.moveTo(x, y - 5); ctx.lineTo(x + 4.5, y + 4); ctx.lineTo(x - 4.5, y + 4); ctx.closePath(); } else ctx.rect(x - 3.5, y - 3.5, 7, 7);
      ctx.fill();
      if (d.target && q.i === d.target.i) {
        ctx.strokeStyle = '#ffb347'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(x, y, 10, 0, Math.PI * 2); ctx.stroke();
      }
    }
    // Every missile in the air: hers yellow, laid on their ships; the
    // enemy's red; the one being ridden bright, with its line to its mark.
    for (const m of d.all) {
      if (m.a) continue;
      const mine = m.o === me.i;
      const x = X(m.x), y = Y(m.z);
      const on = ride && m.i === ride.i;
      if (on || (mine && !ride)) {
        const t = ships.find((q) => q.i === m.tg);
        if (t) {
          ctx.setLineDash([4, 4]);
          ctx.strokeStyle = on ? 'rgba(255, 214, 120, 0.9)' : 'rgba(255, 214, 120, 0.35)';
          ctx.lineWidth = 1;
          ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(X(t.x), Y(t.z)); ctx.stroke();
          ctx.setLineDash([]);
        }
      }
      ctx.fillStyle = mine ? (on ? '#fff3c4' : '#ffd678') : m.tm === d.team ? '#bfe8ff' : '#ff4a3a';
      ctx.beginPath(); ctx.arc(x, y, on ? 4.5 : 3, 0, Math.PI * 2); ctx.fill();
      arrow(x, y, m.h, on ? 12 : 8, ctx.fillStyle, on ? 2 : 1.5);
    }
    ctx.restore();
  }

  /**
   * The plate in the lower left that says what the camera is riding when it
   * is not a ship -- `{ what, sub, team }`, or null to put it away.
   */
  setSpecPlate(info) {
    const el = document.getElementById('spec-plate');
    if (!el) return;
    const key = info ? `${info.what}|${info.sub}|${info.team}` : '';
    if (key === this.specKey) return;
    this.specKey = key;
    el.hidden = !info;
    if (!info) return;
    document.getElementById('spec-what').textContent = info.what;
    document.getElementById('spec-sub').textContent = info.sub || '';
    el.classList.toggle('t0', info.team === this.team);
    el.classList.toggle('t1', info.team != null && info.team !== this.team);
  }

  /**
   * The banner that names what the camera has gone to look at, and says which
   * way you are looking at it from -- aboard her, or standing off her.
   */
  setWatchBanner(watch, pov = true) {
    const el = this.el.watchBanner;
    if (!el) return;
    el.hidden = !watch;
    if (!watch) return;
    // Riding a round is neither being aboard something nor standing off it,
    // and there is no bridge on a shell to swap to, so the swap goes away.
    const shell = watch.kind === 'shell';
    const missile = watch.kind === 'missile';
    const kaiten = watch.kind === 'kaiten';
    this.el.watchWhat.textContent = shell
      ? `Riding ${watch.name}'s salvo`
      : missile ? `Riding ${watch.name} \u00b7 N retarget \u00b7 J next`
        : kaiten ? `${watch.name} \u00b7 A/D steer \u00b7 W up \u00b7 S down \u00b7 let go to home \u00b7 X next \u00b7 H back`
          : `${pov ? 'Aboard' : 'Watching'} ${watch.name}`;
    const swap = document.getElementById('watch-swap');
    if (swap) swap.hidden = shell || missile || kaiten;
  }

  buildFor(classId) {
    const cls = SHIP_CLASSES[classId];
    this.cls = cls;
    // Whose ship the plate at the bottom is reading. Your own until you pick
    // somebody else off the chart; see setShown.
    this.shown = cls;

    // What a captain still does himself. Three keys, and each raises one panel.
    this.keys = {};
    for (const el of this.el.connKeys.querySelectorAll('.conn-key')) {
      this.keys[el.dataset.panel] = el;
      // The dive key is not a panel. It is an order, and it is given by
      // pressing it: surfaced, periscope depth, deep, and round again.
      if (el.dataset.panel === 'dive') {
        // The key outlives the battle: the last one's hold on it goes first.
        el.untap?.abort();
        el.untap = new AbortController();
        onTap(el, () => this.onDive?.(), el.untap);
        continue;
      }
      el.onclick = () => this.togglePanel(el.dataset.panel);
    }
    this.panel = null;
    this.acts = {};

    this.built = true;
    this.showKeys(cls);
  }

  /**
   * The keys a ship actually has. No aircraft aboard, no air key -- hidden
   * rather than taken away, because the next ship read out on this plate may
   * be a carrier.
   */
  showKeys(cls) {
    if (!this.keys) return;
    if (this.keys.air) this.keys.air.hidden = !cls.planes;
    // And the dive key, which only a boat has at all.
    if (this.keys.dive) this.keys.dive.hidden = !cls.dive;
  }

  /** What pressing the dive key does. Set by the battle. */
  onDiveOrder(fn) { this.onDive = fn; }

  /**
   * Read out somebody else's ship.
   *
   * Everything on the plate -- her name and class, her compartments, her
   * telegraph, her arsenal -- is her own. It used to be yours whoever you were
   * watching, so a captain standing on a destroyer's bridge was shown a
   * battleship's condition and a battleship's guns.
   *
   * Panels are built against a class, so whatever is up comes down and is
   * built again for her the next time it is raised.
   */
  setShown(classId) {
    const cls = SHIP_CLASSES[classId];
    if (!this.built || !cls || cls === this.shown) return;
    this.shown = cls;
    this.showKeys(cls);
    if (this.panel) {
      const was = this.panel;
      this.togglePanel(was);
      // 'air' on a ship that has none has no key to raise it; anything else
      // comes straight back up, built for her.
      if (was !== 'air' || cls.planes) this.togglePanel(was);
    }
  }

  /**
   * The keys themselves: her speed on the helm key, and a mark on the others
   * when there is something waiting to be done.
   */
  paintKeys(own) {
    const kn = Math.abs(own.v * MPS_TO_KNOTS);
    if (this.keys.helm) {
      setText(this.keys.helm.querySelector('span'), `${kn.toFixed(0)} KN`);
    }
    if (this.keys.air) {
      const ready = (own.sq || []).filter((q) => q === 0).length;
      this.keys.air.classList.toggle('due', ready > 0);
      this.keys.air.classList.toggle('spent', ready === 0);
    }
    if (this.keys.ship) {
      const hurt = (own.f || 0) + (own.fl || 0) > 0;
      this.keys.ship.classList.toggle('due', hurt && own.rc <= 0);
    }
    // The boat's air, on the key that spends it. A bar rather than a number,
    // because what a captain needs off it is how much is left and not how many
    // seconds -- and the colour when there is not much, because at that point
    // it is the only thing that matters.
    if (this.keys.dive && !this.keys.dive.hidden) {
      const D = this.shown.dive;
      const air = own.ox == null ? D.oxygen : own.ox;
      const frac = Math.max(0, Math.min(1, air / D.oxygen));
      const fill = document.getElementById('air-fill');
      if (fill) fill.style.width = `${(frac * 100).toFixed(1)}%`;
      // And the gauge over the key, with the figure on it.
      const pct = Math.round(frac * 100);
      const gauge = document.getElementById('o2-gauge');
      if (gauge && gauge.dataset.pct !== String(pct)) {
        gauge.dataset.pct = String(pct);
        gauge.setAttribute('aria-valuenow', String(pct));
        gauge.classList.toggle('low', frac < 0.5);
        const o2 = document.getElementById('o2-fill');
        if (o2) o2.style.width = `${pct}%`;
        const n = document.getElementById('o2-pct');
        setText(n, `${pct}%`);
      }
      const depth = own.d || 0;
      const label = document.getElementById('dive-label');
      // Under water, how deep she is; on the surface, the key's own name.
      if (label) {
        label.textContent = depth < 0.6 ? 'DIVE'
          : Math.abs(depth - D.periscope) < 1.5 ? 'SCOPE'
            : `${depth.toFixed(0)} M`;
      }
      this.keys.dive.classList.toggle('under', depth >= 0.6);
      this.keys.dive.classList.toggle('gasping', depth >= 0.6 && frac < 0.25);
    }
  }

  /**
   * Her condition on the ship plate, in a line of plain English.
   *
   * There used to be a row of six little meters here, one per compartment,
   * each with the name of a magazine or a boiler room on it. That is an
   * inventory rather than a damage report, and it is the second one on the
   * screen: the damage board above draws the same six compartments on a
   * drawing of the ship, where a hole is in a place instead of being a number
   * beside a label. So the plate says what a bridge messenger would say --
   * how many holes are in her and what the worst of it is -- and anybody who
   * wants to know which compartment opens the board.
   */
  paintCondition(sec) {
    if (!this.condCount) {
      this.el.condRow.innerHTML = '';
      this.condCount = document.createElement('span');
      this.el.condRow.appendChild(this.condCount);
    }
    let holes = 0;
    let gone = 0;
    SECTIONS.forEach((s, i) => {
      const c = (sec && sec[i]) || [100, 0];
      holes += c[1];
      if (c[0] <= 0) gone++;
    });
    const worst = Math.min(...SECTIONS.map((s, i) => ((sec && sec[i]) ? sec[i][0] : 100)));
    const bits = [];
    if (holes) bits.push(`${holes} hole${holes === 1 ? '' : 's'}`);
    if (gone) bits.push(`${gone} compartment${gone === 1 ? '' : 's'} open`);
    if (!bits.length) bits.push(worst >= 99 ? 'sound' : `${worst}%`);
    setText(this.condCount, bits.join(' · '));
  }

  /**
   * Her integrity: structure, flooding, fire and weapons added up, out of a
   * hundred, and the part of the track she can never get back hatched off.
   */
  paintIntegrity(own) {
    const el = this.el;
    if (!el.integrity || !el.igRows) return;
    const pc = (v) => `${v < 10 ? v.toFixed(1) : Math.round(v)}%`;
    // Flooding is read finer at the bottom end: the first tonnes of sea in a
    // cruiser are a few hundredths of her, and a bar reading 0.0% beside a
    // FLOODING chip says she is dry when she is not.
    const pcFlood = (v) => (v > 0 && v < 0.01 ? '<0.01%' : v < 1 ? `${v.toFixed(2)}%` : pc(v));
    // Off an older server, the one figure stands in for her structure.
    const ic = own.ic || [own.ig ?? 1000, 0, 1000];
    const [st, , inn] = ic.map((v) => Math.max(0, Math.min(1000, v)) / 10);
    // Flooding comes finer than tenths of a per cent off a newer server (icf).
    const fl = own.icf != null ? Math.max(0, Math.min(100, own.icf / 100)) : Math.max(0, Math.min(1000, ic[1])) / 10;
    const cap = Math.max(0, Math.min(1000, own.igc ?? 1000)) / 10;
    const [rs, rf, ri] = el.igRows;
    const paint = (r, v, shown, warn, bad) => {
      if (!r) return;
      setText(r.pct, shown);
      r.fill.style.width = `${v}%`;
      r.row.classList.toggle('warn', warn && !bad);
      r.row.classList.toggle('bad', bad);
    };
    // A bar past the point the simulation counts it destroyed says so: two
    // of the three destroyed and she goes down (see barsDestroyed).
    const gone = ' \u2014 DESTROYED';
    paint(rs, st, pc(st) + (st <= 2 ? gone : ''), st < 55, st < 25);
    // The part of her structure she can never be mended back to.
    if (el.integrityLost) el.integrityLost.style.width = `${100 - cap}%`;
    // Flooding fills as she fills: an arrow says whether it is still coming in.
    const trend = own.icr > 0 ? ' \u25B2' : own.icr < 0 ? ' \u25BC' : '';
    paint(rf, fl, pcFlood(fl) + trend + (fl >= 90 ? gone : ''), fl > 35, fl > 70);
    if (rf) rf.row.classList.toggle('rising', own.icr > 0);
    paint(ri, inn, pc(inn) + (inn <= 6 ? gone : ''), inn < 55, inn < 25);
    el.integrity.classList.toggle('sinking', own.sn != null);
  }

  /** Whatever panel is up, showing the state it is a control for. */
  paintPanel(own) {
    if (this.panel === 'helm') {
      const kn = Math.abs(own.v * MPS_TO_KNOTS);
      const deg = ((wrapAngle(own.h) * 180) / Math.PI + 360) % 360;
      this.el.connSub.textContent =
        `${kn.toFixed(1)} kn · ${String(Math.round(deg)).padStart(3, '0')}°`;
      (this.teleRows || []).forEach((r, i) => {
        r.classList.toggle('on', own.notch === 0 ? i === 0 : i > 0 && i <= own.notch);
      });
      return;
    }
    if (this.panel === 'dmg') {
      // No meters. Her condition is read off the ship herself, on the board
      // above: a row of six bars labelled "forward magazine" and "after
      // boiler room" is an inventory, not a damage report. What a damage
      // control officer wants is to see where she is open and where the water
      // has got to, on a drawing of the ship -- so that is all there is, and
      // the line under it is the summary a messenger would give.
      let holes = 0;
      SECTIONS.forEach((s, i) => {
        holes += ((own.sec && own.sec[i]) || [100, 0])[1];
      });
      // Holes if she has any; failing that, the worst compartment aboard. She
      // can be badly knocked about by splinters and near misses without one
      // shell having got inside her, and saying "sound" to that is a lie.
      const worst = Math.min(...SECTIONS.map((s, i) => (own.sec && own.sec[i] ? own.sec[i][0] : 100)));
      this.el.connSub.textContent = holes
        ? `${holes} penetration${holes === 1 ? '' : 's'}`
        : worst >= 99 ? 'sound' : `${worst}% worst`;
      return;
    }
    const set = (k, text, cls) => {
      const el = this.acts[k];
      if (!el) return;
      el.querySelector('b').textContent = text;
      el.classList.toggle('ready', cls === 'ready');
      el.classList.toggle('active', cls === 'active');
      el.classList.toggle('spent', cls === 'spent');
    };
    if (this.panel === 'air') {
      const ready = (own.sq || []).filter((q) => q === 0).length;
      const soon = (own.sq || []).filter((q) => q > 0);
      set('air', ready > 0 ? `×${ready}` : soon.length ? `${Math.ceil(Math.min(...soon))}s` : '—',
        ready > 0 ? 'ready' : 'spent');
      // Said on the key the moment it is pressed; the battle confirms it a
      // moment later, and until then the key is not argued with.
      const auto = this.autoHold > performance.now() ? !!this.autoWant : !!own.al;
      this.autoOn = auto;
      set('auto', auto ? 'ON' : 'OFF', auto ? 'active' : 'ready');
      set('plane', 'PL', 'ready');
      setText(this.el.connSub, `${ready} ready`);
      return;
    }
    if (this.panel === 'arms') { this.paintArsenal(own); return; }
    // What the next call-away will do, not what the last one did: the first
    // shores the holes and buys her time, and it takes a second to get the
    // pumps going. A captain has to be able to see which one he is about to
    // order.
    const stage = Math.min(2, own.dc || 0);
    set('repair', own.rc > 0 ? `${Math.ceil(own.rc)}s` : DC_NEXT[stage],
      own.rc <= 0 ? 'ready' : 'spent');
    const rep = this.acts.repair && this.acts.repair.querySelector('span');
    if (rep) rep.textContent = DC_ORDER[stage];
    set('smoke', `×${own.smk ?? 0}`,
      own.sm === 1 ? 'active' : (own.smk ?? 0) > 0 ? 'ready' : 'spent');
    set('dock', own.dk === 2 ? 'FAST' : own.dk === 3 || own.dk === 5 ? 'OFF' : own.dk === 1 || own.dk === 4 ? 'IN' : 'GO', own.dk ? 'active' : 'ready');
    const dsp = this.acts.dock && this.acts.dock.querySelector('span');
    if (dsp) dsp.textContent = own.dk ? 'Cast off (K)' : 'Dock (K)';
    this.paintParties(own);
    const hurt = (own.f || 0) + (own.fl || 0);
    this.el.connSub.textContent = stage >= 2 && (own.fl || 0)
      ? `pumping, ${own.fl} flooded`
      : hurt ? `${hurt} to fight` : 'sound';
  }

  /**
   * What to do when something on a conn panel is pressed.
   *
   * One handler for the lot: 'notch' with a number for the telegraph, and a
   * name for everything else -- 'air', 'plane', 'repair', 'smoke'.
   */
  onConn(fn) { this.connFn = fn; }

  /**
   * Say whether the battle is decided. The key is in the corner the whole
   * time (see the constructor); once the action is over one press of it takes
   * you home instead of two.
   *
   * Nothing else changes: the sea, the wrecks and the smoke go on being
   * drawn, the plot still works and the camera still walks. It is a key, not
   * a curtain.
   */
  showPortKey(on) {
    this.portDone = !!on;
    portOut(on);
    if (!this.el.port) return;
    this.el.port.hidden = false;
    if (on) {
      clearTimeout(this.portTimer);
      this.el.port.classList.remove('arm');
      this.el.port.textContent = 'Back To Port';
    }
  }

  /** Raise a panel, or lower the one that is up. */
  togglePanel(which) {
    this.panel = this.panel === which ? null : which;
    if (this.panel) showMore(false);
    for (const [k, el] of Object.entries(this.keys || {})) {
      el.classList.toggle('on', k === this.panel);
    }
    this.el.connPanel.hidden = !this.panel;
    this.el.connPanel.classList.toggle('wide', this.panel === 'dmg' || this.panel === 'targeting');
    this.el.connPanel.classList.toggle('dmg', this.panel === 'dmg');
    this.el.connPanel.classList.toggle('tall', this.panel === 'arms' || this.panel === 'ship');
    if (!this.panel) return;
    setText(this.el.connTitle, PANEL_TITLES[this.panel] || '');
    this.el.connBody.innerHTML = '';
    this.acts = {};
    if (this.panel === 'helm') this.buildHelmPanel();
    else if (this.panel === 'dmg') this.buildDamagePanel();
    else if (this.panel === 'arms') this.buildArsenalPanel();
    else if (this.panel === 'lamps') this.buildLampPanel();
    else if (this.panel === 'human') this.buildHumanPanel();
    else if (this.panel === 'targeting') this.buildTargetingPanel();
    else this.buildActionPanel(this.panel);
    if (this.lastOwn) this.paintPanel(this.lastOwn);
  }

  /** The telegraph, as the lever it is: astern at the bottom, flank at the top. */
  buildHelmPanel() {
    const rows = document.createElement('div');
    rows.className = 'tele-rows';
    this.teleRows = NOTCHES.map((label, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'tele-row' + (i === 0 ? ' astern' : '');
      b.innerHTML = `<span>${label}</span><i></i>`;
      b.onclick = () => this.connFn?.('notch', i);
      rows.appendChild(b);
      return b;
    });
    this.el.connBody.appendChild(rows);
    const note = document.createElement('p');
    note.className = 'conn-note';
    setText(note, 'Course is laid off on the plot');
    this.el.connBody.appendChild(note);
  }

  /**
   * The damage board: her own hull stood in the air, and what is open in her.
   *
   * Built the first time it is asked for -- it carries a renderer of its own,
   * and a captain who never presses the wrench should never pay for one.
   */
  buildDamagePanel() {
    const wrap = document.createElement('div');
    wrap.className = 'board-wrap';
    const cv = document.createElement('canvas');
    cv.className = 'board-canvas';
    wrap.appendChild(cv);
    // Her picture and what is said of it now, and beside or under them (a
    // phone on its side has no room underneath) the book of what hit her.
    const left = document.createElement('div');
    left.className = 'board-left';
    left.appendChild(wrap);
    this.el.connBody.appendChild(left);
    // What is burning and how deep, and the fire main: a line of chips.
    this.boardStat = document.createElement('div');
    this.boardStat.className = 'board-status';
    this.boardStatKey = '';
    left.appendChild(this.boardStat);
    // No list of meters underneath. The board is the ship, and what is left of
    // each compartment and how much water is in it is drawn on her. Under it
    // is what a drawing cannot say: what did the damage, and every hit there
    // has been, by name. See boardReport.
    this.boardRows = null;
    const note = document.createElement('p');
    note.className = 'conn-note';
    setText(note, 'Drag to turn her · tap a hit to read it');
    left.appendChild(note);
    this.boardRep = document.createElement('div');
    this.boardRep.className = 'board-report';
    this.el.connBody.appendChild(this.boardRep);
    this.reportStale = true;
    this.onBoard?.(cv);
  }

  /** Say who wants to know when a hit in the list is picked. */
  onHitRow(fn) { this.onHitPicked = fn; }

  /**
   * Under the damage board: what has cost her what, the spaces the sea is in
   * and the bulkheads that are going, and every hit on her, newest first.
   * `r` is put together in game.js (paintDamage).
   */
  boardReport(r) {
    const el = this.boardRep;
    if (!el || !el.isConnected) return;
    this.reportStale = false;
    const make = (cls, text, tag = 'div') => {
      const e = document.createElement(tag);
      e.className = cls;
      if (text != null) e.textContent = text;
      return e;
    };
    const pc = (v) => (v >= 10 ? `${Math.round(v)}%` : v >= 0.1 ? `${v.toFixed(1)}%` : v > 0 ? '<0.1%' : '\u2014');
    const out = document.createDocumentFragment();
    if (r.wet.length || r.heads.length) {
      out.append(make('br-head', 'Watertight compartments'));
      const box = make('br-wet');
      for (const w of r.wet) {
        const c = make('br-space');
        c.append(make('br-fill'), make('', w.name, 'span'), make('', w.pct >= 100 ? 'Flooded' : `${w.pct}%`, 'b'));
        c.firstChild.style.width = `${w.pct}%`;
        box.append(c);
      }
      for (const h of r.heads) box.append(make(h.open ? 'br-bulk open' : 'br-bulk', `Bulkhead ${h.open ? 'breached' : 'leaking'}: ${h.name}`));
      out.append(box);
    }
    if (r.sources.length) {
      out.append(make('br-head', 'Damage taken from'));
      const most = r.sources[0][1];
      for (const [k, v] of r.sources) {
        const row = make('br-src');
        const bar = make('br-bar');
        const fill = make(`br-in src-${k}`);
        fill.style.width = `${Math.max(2, (v / most) * 100)}%`;
        bar.append(fill);
        row.append(make('', SOURCES[k] || k, 'span'), bar, make('', pc(v), 'b'));
        out.append(row);
      }
    }
    // What is picked is opened out, and stays where the list was scrolled to.
    const was = el.querySelector('.br-hits');
    const top = was ? was.scrollTop : 0, repTop = el.scrollTop;
    out.append(make('br-head', r.hits.length ? `Hits (${r.hits.length})` : 'No hits taken'));
    const list = make('br-hits');
    let on = null;
    for (const h of r.hits) {
      const b = make(`br-hit ${h.tone}${h.id === r.picked ? ' on' : ''}`, null, 'button');
      b.type = 'button';
      b.append(make('br-dot', null, 'i'), make('br-what', h.what, 'span'), make('br-pct', pc(h.pct), 'b'),
        make('br-where', [h.where, h.deep, h.by && `from ${h.by}`, h.at].filter(Boolean).join(' \u00b7 '), 'small'));
      if (h.mark) b.onclick = () => this.onHitPicked?.(h.id);
      if (h.id === r.picked) on = b;
      list.append(b);
    }
    out.append(list);
    el.replaceChildren(out);
    list.scrollTop = top;
    el.scrollTop = repTop;
    if (on && this.reportPick !== r.picked) {
      // Whichever of them scrolls: the list, or (a phone on its side) all of it.
      const box = list.scrollHeight > list.clientHeight + 1 ? list : el;
      const a = on.getBoundingClientRect(), b = box.getBoundingClientRect();
      if (a.top < b.top || a.bottom > b.bottom) box.scrollTop += a.top - b.top - 20;
    }
    this.reportPick = r.picked;
  }

  /**
   * The line under the damage board: each fire by compartment, marked where
   * it has got down into her; each compartment out but still hot; and how
   * long the fire main has left. Rebuilt only when it changes.
   */
  boardStatus(s) {
    const el = this.boardStat;
    if (!el || !el.isConnected) return;
    const chips = [];
    SECTIONS.forEach((sec, i) => {
      const f = (s?.fr?.[i] || 0);
      const d = (s?.fd?.[i] || 0);
      if (f > 0) chips.push([d >= 4 ? 'bs-deep' : 'bs-fire', `${d >= 4 ? 'Below decks' : 'Fire'}: ${sec.name}`]);
      else if (s?.fh?.[i]) chips.push(['bs-hot', `Smouldering: ${sec.name}`]);
    });
    if (s?.fm > 0) chips.push(['bs-main', `Fire main ${s.fm}s`]);
    if (!chips.length) chips.push(['bs-clear', 'No fires']);
    const key = chips.map((c) => c.join(':')).join('|');
    if (key === this.boardStatKey) return;
    this.boardStatKey = key;
    el.innerHTML = '';
    for (const [cls, text] of chips) {
      const span = document.createElement('span');
      span.className = cls;
      span.textContent = text;
      el.appendChild(span);
    }
  }

  /**
   * The cockpit, flown the way War Thunder flies an aeroplane from a thumb.
   *
   * There is no stick. A drag started anywhere that is not a button moves the
   * view -- drag left and it looks left, drag up and it looks up -- and a
   * small four-point marker sits in the middle of it. The aeroplane flies
   * herself onto the marker (see `instruct` in render/aero.js): she rolls,
   * pulls and treads the rudder to put her nose where the player is looking.
   * The hollow ring is where her guns are actually pointed, so it trails the
   * marker while she comes round and sits on it once she is there.
   *
   * It used to be a swipe that was the stick itself, and the stick ran the
   * way a stick runs: thumb right rolled her into a turn that the chase
   * camera showed going left, and thumb down was nose up. Everybody who flew
   * her flew her backwards.
   *
   * `aimX` and `aimY` collect how far the thumb has moved, in pixels, since
   * the game last took them; the game turns them into an angle.
   *
   * Everything is pointer events rather than touch events, so it works the
   * same under a finger and under a mouse.
   */
  bindCockpit(fns) {
    this.fly = {
      throttle: 1, firing: false, aimX: 0, aimY: 0, zoom: false, held: false,
      // The free camera: how far it has been dragged round her, and whether
      // it is being held there.
      lookX: 0, lookY: 0, looking: false, lookKey: false,
    };
    this.flyFns = fns || {};
    const el = this.el;
    if (!el.flySwipe) return;

    // ---- the aim ---------------------------------------------------------
    // One finger, or the left mouse key, is the view she flies after: drag it
    // anywhere -- up through the vertical and over, round behind her -- and
    // she follows it there. A second finger on the glass, the right mouse key,
    // or C held down at a desk turns the camera round her instead, to look
    // about without touching her course; let go and it swings back.
    const ptrs = new Map();
    el.flySwipe.addEventListener('contextmenu', (ev) => ev.preventDefault());
    // On an iPad a thumb held down through a long turn is a long press, and
    // Safari's answer to one -- a text selection, the magnifier, a callout --
    // took the touches from then on: lifting the finger did not give them
    // back, nor did leaving the aeroplane. Its touch events are refused here
    // (pointer events still come), and anything it had selected is let go.
    const unselect = () => { try { window.getSelection?.()?.removeAllRanges(); } catch { /* none */ } };
    for (const k of ['touchstart', 'touchmove']) {
      el.flySwipe.addEventListener(k, (ev) => { if (ev.cancelable) ev.preventDefault(); }, { passive: false });
    }
    el.flySwipe.addEventListener('selectstart', (ev) => ev.preventDefault());
    el.cockpit?.addEventListener('selectstart', (ev) => ev.preventDefault());
    this.unselect = unselect;
    el.flySwipe.addEventListener('pointerdown', (ev) => {
      unselect();
      // The first finger of a fresh touch, or a mouse key pressed with none
      // held: nothing else can still be down, so anything left in the list
      // is a finger whose lifting was never heard. Left there, it made every
      // drag after it a two-finger look, and she could no longer be steered.
      if (ev.isPrimary || ev.pointerType === 'mouse') ptrs.clear();
      ptrs.set(ev.pointerId, { x: ev.clientX, y: ev.clientY, look: ev.button === 2 });
      try { el.flySwipe.setPointerCapture(ev.pointerId); } catch { /* gone already */ }
      this.fly.held = true;
      // Said once, then out of the way.
      if (el.flyHint) el.flyHint.classList.add('gone');
      ev.preventDefault();
    });
    el.flySwipe.addEventListener('pointermove', (ev) => {
      let p = ptrs.get(ev.pointerId);
      // A finger still down that the surface has lost hold of (its capture
      // taken away mid-drag) is picked up again where it is, rather than
      // ignored until it is lifted -- which froze the aim, and her with it,
      // in the middle of a hard turn.
      if (!p) {
        const down = ev.pointerType === 'mouse' ? (ev.buttons & 3) : (ev.buttons || ev.pressure > 0);
        if (!down) return;
        p = { x: ev.clientX, y: ev.clientY, look: !!(ev.buttons & 2) && ev.pointerType === 'mouse' };
        ptrs.set(ev.pointerId, p);
        this.fly.held = true;
        return;
      }
      const dx = ev.clientX - p.x;
      const dy = ev.clientY - p.y;
      p.x = ev.clientX;
      p.y = ev.clientY;
      // With two down, both fingers move the camera together: half each.
      if (p.look || this.fly.lookKey) { this.fly.lookX += dx; this.fly.lookY += dy; }
      else if (ptrs.size > 1) { this.fly.lookX += dx / 2; this.fly.lookY += dy / 2; }
      else { this.fly.aimX += dx; this.fly.aimY += dy; }
      this.fly.looking = p.look || this.fly.lookKey || ptrs.size > 1;
    });
    // Lost capture is not a finger lifted: it may still be down and moving,
    // and is picked up again above if it is.
    for (const k of ['pointerup', 'pointercancel', 'lostpointercapture']) {
      el.flySwipe.addEventListener(k, (ev) => {
        ptrs.delete(ev.pointerId);
        if (!ptrs.size) { this.fly.held = false; this.fly.looking = !!this.fly.lookKey; }
      });
    }

    // ---- the throttle ----------------------------------------------------
    // Up the ladder from idle to full, and the last notch over the red line is
    // emergency power: a tenth more than the engine is rated for, for as long
    // as the thumb holds it there.
    let thrId = null;
    const thrAt = (ev) => {
      const r = el.flyThrottle.getBoundingClientRect();
      const u = clamp(1 - (ev.clientY - r.top) / r.height, 0, 1);
      this.setThrottle(u * THROTTLE_MAX);
    };
    el.flyThrottle.addEventListener('pointerdown', (ev) => {
      thrId = ev.pointerId;
      el.flyThrottle.setPointerCapture(ev.pointerId);
      thrAt(ev);
      ev.preventDefault();
    });
    el.flyThrottle.addEventListener('pointermove', (ev) => {
      if (ev.pointerId === thrId) thrAt(ev);
    });
    for (const k of ['pointerup', 'pointercancel']) {
      el.flyThrottle.addEventListener(k, (ev) => { if (ev.pointerId === thrId) thrId = null; });
    }

    // ---- the triggers ----------------------------------------------------
    // Two of them, one under each thumb. Either one fires; she stops when
    // neither is held.
    const down = new Set();
    const paint = () => {
      this.fly.firing = down.size > 0;
      el.flyGuns.classList.toggle('on', down.has(el.flyGuns));
      if (el.flyGuns2) el.flyGuns2.classList.toggle('on', down.has(el.flyGuns2));
    };
    const trigger = (btn) => {
      if (!btn) return;
      btn.addEventListener('pointerdown', (ev) => {
        btn.setPointerCapture(ev.pointerId);
        down.add(btn);
        paint();
        ev.preventDefault();
      });
      for (const k of ['pointerup', 'pointercancel', 'lostpointercapture']) {
        btn.addEventListener(k, () => { down.delete(btn); paint(); });
      }
    };
    trigger(el.flyGuns);
    trigger(el.flyGuns2);
    this.releaseTriggers = () => { down.clear(); paint(); };
    if (el.flyZoom) {
      el.flyZoom.onclick = () => {
        this.fly.zoom = !this.fly.zoom;
        el.flyZoom.classList.toggle('on', this.fly.zoom);
      };
    }
    // The set pieces, each its own key.
    this.moveKeys = el.flyMoves ? [...el.flyMoves.querySelectorAll('[data-move]')] : [];
    for (const btn of this.moveKeys) {
      btn.addEventListener('pointerdown', (ev) => {
        ev.preventDefault();
        this.flyFns.move?.(btn.dataset.move);
      });
    }
    el.flyDrop.onclick = () => this.flyFns.drop?.();
    // The release selector: a station tapped is the one the release goes
    // to, and the switch under them is single or ripple.
    if (el.flyStoresList) {
      el.flyStoresList.addEventListener('click', (ev) => {
        const b = ev.target.closest('[data-store]');
        if (b) this.flyFns.pickStore?.(b.dataset.store);
      });
    }
    if (el.flySalvo) el.flySalvo.onclick = () => this.flyFns.salvo?.();
    el.flyLeave.onclick = () => this.flyFns.leave?.();
    // Her armament, in the cockpit. The same panel the bridge raises with the
    // ARSENAL key, listing what this aeroplane carries instead of what the
    // ship carries -- and pressing a turret in it puts you in that turret.
    if (el.flyArms) el.flyArms.onclick = () => this.togglePanel('arms');
    if (el.flyBombCam) el.flyBombCam.onclick = () => this.flyFns.bombCam?.();
    if (el.flyBrakes) el.flyBrakes.onclick = () => this.flyFns.brakes?.();
    if (el.flyWalk) el.flyWalk.onclick = () => this.flyFns.walk?.();
    if (el.flyHover) el.flyHover.onclick = () => this.flyFns.hover?.();
    if (el.flyLockOn) el.flyLockOn.onclick = () => this.flyFns.lock?.();
    if (el.flyMsl) el.flyMsl.onclick = () => this.flyFns.missile?.();
    if (el.flyChaff) el.flyChaff.onclick = () => this.flyFns.chaff?.();
    el.flyTake.onclick = () => this.flyFns.take?.();
    // The gunner's seat, and his trigger: held down for as long as the thumb
    // is on it, the same as the cockpit's.
    if (el.gunSeat) el.gunSeat.onclick = () => this.flyFns.gunner?.();
    if (el.gunnerFire) {
      const btn = el.gunnerFire;
      btn.addEventListener('pointerdown', (ev) => {
        btn.setPointerCapture(ev.pointerId);
        this.gunHeld = true;
        btn.classList.add('held');
        ev.preventDefault();
      });
      for (const k of ['pointerup', 'pointercancel', 'lostpointercapture']) {
        btn.addEventListener(k, () => { this.gunHeld = false; btn.classList.remove('held'); });
      }
    }
  }

  /**
   * The gunner's key: offered while an aeroplane with a gunner's seat is
   * being watched, reading LEAVE GUN while somebody is in it, with the FIRE
   * key beside it when there is no cockpit on the glass to fire from.
   */
  setGunner(offer, seated, fire, next = null, at = null) {
    const el = this.el;
    if (!el.gunSeat) return;
    const show = (!!offer || seated) && !this.flying;
    el.gunSeat.hidden = !show;
    // What a press does: into the first seat, on to the next turret, or out.
    const name = (k) => (TURRET_LABEL[k] || k || '').toUpperCase();
    const label = seated
      ? (next ? `${name(at)} ▸ ${name(next)}` : 'LEAVE GUN')
      : offer === 'rear' ? 'REAR GUNNER' : offer === 'gunsight' ? 'GUN SIGHT' : `${name(offer)} GUNNER`;
    if (show && el.gunSeat.textContent !== label) el.gunSeat.firstElementChild.textContent = label;
    el.gunnerFire.hidden = !fire;
    if (!fire && this.gunHeld) { this.gunHeld = false; el.gunnerFire.classList.remove('held'); }
  }

  /** Offer the set pieces, or not: a heavy bomber has none. */
  setMoves(on) {
    if (this.el.flyMoves) this.el.flyMoves.hidden = !on;
  }

  /** Light the key for a set piece while she flies it. */
  flashMove(kind) {
    for (const btn of this.moveKeys || []) {
      const on = btn.dataset.move === kind;
      btn.classList.toggle('on', on);
      if (on) {
        clearTimeout(btn.flashT);
        btn.flashT = setTimeout(() => btn.classList.remove('on'), 900);
      }
    }
  }

  /** Put the throttle somewhere, and the knob with it. 0 to THROTTLE_MAX. */
  setThrottle(t) {
    const el = this.el;
    this.fly.throttle = clamp(t, 0, THROTTLE_MAX);
    const u = this.fly.throttle / THROTTLE_MAX;
    if (el.flyThrottleFill) el.flyThrottleFill.style.height = `${u * 100}%`;
    if (el.flyThrottleKnob) el.flyThrottleKnob.style.bottom = `${u * 100}%`;
    if (el.flyThrottle) el.flyThrottle.classList.toggle('wep', this.fly.throttle > 1.001);
    setText(el.flyThr, Math.round(this.fly.throttle * 100));
  }

  /**
   * The sights, moved to where they are: the marker, the ring and the lead,
   * each in screen pixels or null to hide it.
   */
  /**
   * The bomb aimer's crosshair, at a point in screen pixels, or null to take
   * it down. `away` dims it once the stick has gone; `hint` is the line over
   * it saying what the DROP key will do next.
   */
  placeBombSight(at, away = false, hint = '') {
    const el = this.el;
    if (!el.bombSight) return;
    el.bombSight.hidden = !at;
    if (el.bombSightHint) {
      el.bombSightHint.hidden = !at || !hint;
      setText(el.bombSightHint, hint);
    }
    if (!at) return;
    el.bombSight.classList.toggle('away', away);
    el.bombSight.style.left = `${at.x}px`;
    el.bombSight.style.top = `${at.y}px`;
  }

  placeSights(aim, ring, lead, far) {
    const el = this.el;
    const put = (node, at) => {
      if (!node) return;
      if (!at) { node.style.visibility = 'hidden'; return; }
      node.style.visibility = '';
      node.style.left = `${at.x}px`;
      node.style.top = `${at.y}px`;
    };
    put(el.flyAim, aim);
    put(el.flyReticle, ring);
    if (el.flyLead) {
      el.flyLead.hidden = !lead;
      if (lead) {
        el.flyLead.style.transform = `translate(${lead.x}px, ${lead.y}px)`;
        el.flyLead.classList.toggle('near', !!lead.near);
      }
    }
    if (el.flyFar) el.flyFar.hidden = !far;
  }

  /**
   * Rounds left in the belt in her guns, on both triggers -- or, while a new
   * belt is going in, the seconds until it is.
   */
  setAmmo(n, reload = 0) {
    const el = this.el;
    const txt = reload > 0 ? `\u21bb${Math.ceil(reload)}s`
      : n === Infinity ? '\u221e' : String(Math.max(0, Math.round(n)));
    for (const [a, b] of [[el.flyAmmo, el.flyGuns], [el.flyAmmo2, el.flyGuns2]]) {
      if (a && a.textContent !== txt) a.textContent = txt;
      if (b) {
        b.classList.toggle('empty', n <= 0 || reload > 0);
        b.classList.toggle('reloading', reload > 0);
      }
    }
  }

  /** Raise or lower the "take this aeroplane" button. */
  setFlyOffer(on) {
    if (this.el.flyTake) this.el.flyTake.hidden = !on;
  }

  /**
   * What this aeroplane fights with, on the buttons.
   *
   * A fighter has no bomb and no torpedo, and a DROP key that does nothing at
   * all when it is pressed is worse than no key: it says she is carrying
   * something. So the key carries the name of what is actually on the rack,
   * and a fighter does not get one.
   */
  setArmament(what, spent = false) {
    const el = this.el;
    if (!el.flyDrop) return;
    if (!what) { el.flyDrop.hidden = true; return; }
    el.flyDrop.hidden = false;
    // Two lines on the key: what it does, and what to.
    const [verb, ...rest] = String(what).split(' ');
    const html = rest.length ? `${esc(verb)}<br><small>${esc(rest.join(' '))}</small>` : esc(verb);
    setHtml(el.flyDrop, html);
    el.flyDrop.classList.toggle('spent', !!spent);
  }

  /**
   * The release selector: a plate down the left of the glass with a station
   * for every store her load out put on her -- her bombs, her rockets, her
   * torpedo, each kind of missile on her rails -- a lamp lit on the one the
   * release goes to, how many of each are left, and the single / ripple
   * switch under them. An empty list takes it down.
   */
  setStores(list, sel, salvo, loadName = '') {
    const el = this.el;
    if (!el.flyStores) return;
    const has = Array.isArray(list) && list.length > 0;
    el.flyStores.hidden = !has;
    if (!has) { this.storesSig = ''; return; }
    const sig = JSON.stringify([list.map((s) => [s.id, s.n]), sel, salvo, loadName]);
    if (sig === this.storesSig) return;
    this.storesSig = sig;
    if (el.flyStoresLoad) setText(el.flyStoresLoad, loadName ? loadName.replace(/ Load Out$/i, '') : '');
    if (el.flyStoresList) {
      el.flyStoresList.innerHTML = list.map((s, i) => `<button type="button" class="fly-store${s.id === sel ? ' on' : ''}${s.n > 0 ? '' : ' spent'}" data-store="${esc(s.id)}" data-kind="${esc(s.kind)}">
        <i class="fly-store-lamp"></i><span class="fly-store-key">${i + 1}</span>
        <span class="fly-store-name">${esc(s.label)}</span><b class="fly-store-n">${s.n}</b></button>`).join('');
    }
    if (el.flySalvo) {
      const one = salvo === 'single';
      el.flySalvo.classList.toggle('single', one);
      const cur = list.find((s) => s.id === sel);
      // Nothing to choose on a missile or a torpedo: they go one way.
      el.flySalvo.disabled = !cur || cur.kind === 'missile' || cur.kind === 'torpedo';
      const t = el.flySalvo.querySelector('span');
      if (t) setText(t, one ? 'SINGLE' : 'RIPPLE');
    }
  }

  /**
   * Her dive brakes, on the key: there only on a type that has them, lit
   * while they are selected out.
   */
  setBrakes(has, out = false) {
    const b = this.el.flyBrakes;
    if (!b) return;
    b.hidden = !has;
    b.classList.toggle('on', !!has && !!out);
  }

  /** The key down out of a heavy's cockpit and into the body of her: a heavy only. */
  setWalkAboard(on) {
    if (this.el.flyWalk) this.el.flyWalk.hidden = !on;
  }

  /**
   * The hover hold on the head of the throttle: there only on a machine that
   * can hang in the air, lit while she is holding.
   */
  setHover(has, on = false) {
    const b = this.el.flyHover;
    if (!b) return;
    b.hidden = !has;
    b.classList.toggle('on', !!has && !!on);
  }

  /**
   * Who she is: her type in the bottom left corner, and the ship she came off
   * under it. A pilot flying one of the carrier's Avengers from a destroyer's
   * bridge has to be told which aeroplane he has.
   */
  setFlightIdent(type, from) {
    if (this.el.flyIdentType) this.el.flyIdentType.textContent = type || '';
    if (this.el.flyIdentSub) this.el.flyIdentSub.textContent = from || '';
  }

  /**
   * Her condition, along the bottom: a line of her parts, each lit by what
   * has happened to it, under the hologram.
   *
   * `dm` is the report off the wire -- six part fractions, then fire, leak and
   * fuel. Nothing at all while she is whole except the names, held right back,
   * because a pilot with an undamaged aeroplane does not want six labels
   * shouting at him.
   */
  paintFlightDamage(dm, names) {
    const box = this.el.flyDamageParts;
    if (!box) return;
    if (!this.dmgChips || this.dmgChips.length !== names.length) {
      setText(box, '');
      this.dmgChips = names.map((n) => {
        const el = document.createElement('span');
        setText(el, n);
        box.appendChild(el);
        return el;
      });
    }
    const fire = dm ? (dm[6] || 0) : 0;
    this.dmgChips.forEach((el, i) => {
      const f = dm ? (dm[i] ?? 1) : 1;
      el.classList.toggle('gone', f <= 0);
      el.classList.toggle('hurt', f > 0 && f < 0.66);
    });
    if (this.dmgChips.length) {
      // A machine alight says so on every part of her that is burning, which
      // in practice is the one the fire is in.
      const seat = fire > 0.02 ? this.dmgChips[1] : null;
      for (const el of this.dmgChips) el.classList.toggle('fire', el === seat);
    }
  }

  /**
   * The missile seeker's box, at a point in screen pixels, or null to take it
   * down: open and amber while it is taking the target, closed and red once
   * it has it.
   */
  placeLock(at, locked = false, label = '') {
    const el = this.el;
    if (!el.flyLock) return;
    el.flyLock.hidden = !at;
    if (!at) return;
    el.flyLock.style.transform = `translate(${at.x}px, ${at.y}px)`;
    el.flyLock.classList.toggle('locked', !!locked);
    if (el.flyLockLabel && el.flyLockLabel.textContent !== label) el.flyLockLabel.textContent = label;
  }

  /** The missile keys: there only on an aeroplane with missiles, and what is left on her rails. */
  setFlyMissiles(has, label = '') {
    const el = this.el;
    if (el.flyLockOn) el.flyLockOn.hidden = !has;
    if (el.flyMsl) {
      el.flyMsl.hidden = !has;
      el.flyMsl.title = label;
      el.flyMsl.classList.toggle('spent', has && !label);
    }
  }

  /**
   * The chaff key: there only on a modern aeroplane, with the salvos left in
   * her dispenser; `n` null takes it away.
   */
  setChaff(n) {
    const el = this.el;
    if (!el.flyChaff) return;
    const has = Number.isFinite(n);
    if (el.flyChaff.hidden === has) el.flyChaff.hidden = !has;
    if (!has) return;
    const t = String(n);
    if (el.flyChaffN && el.flyChaffN.textContent !== t) el.flyChaffN.textContent = t;
    el.flyChaff.classList.toggle('spent', n <= 0);
  }

  /** The sight goes red when there is something under it. */
  setSightHot(on) {
    if (this.el.flyReticle) this.el.flyReticle.classList.toggle('hot', !!on);
  }

  /**
   * In the cockpit, or back on the bridge.
   *
   * `flightId` is the flight being flown, so the plot can ring her: a pilot
   * wants the same corner chart everybody else has and wants himself on it.
   */
  setCockpit(on, flightId = 0) {
    this.flying = on ? flightId : 0;
    // Whatever a long press left selected goes with the old flight.
    try { window.getSelection?.()?.removeAllRanges(); } catch { /* none */ }
    if (this.el.cockpit) this.el.cockpit.hidden = !on;
    if (this.el.connKeys) this.el.connKeys.style.display = on ? 'none' : '';
    // Her condition is a thing for her bridge, and it is not the pilot's.
    if (this.el.hudLeft) this.el.hudLeft.style.display = on ? 'none' : '';
    // The clock is the fleet's and not the pilot's.
    if (this.el.hudTop) this.el.hudTop.style.display = on ? 'none' : '';
    // The plot stays. It used to be taken away with everything else, on the
    // grounds that it owns the top right corner of the sky and swallows every
    // swipe that starts there -- and now that a swipe anywhere is the stick,
    // that was a corner of the screen the aeroplane could not be flown from.
    // But a pilot with no chart cannot find the fleet he took off from, so the
    // answer is to leave the chart and stop it taking the swipe: `flying` puts
    // the whole corner out of reach of a finger and takes the bridge's own
    // keys off it, leaving the plot itself, which is all he needs.
    if (this.el.hudRight) this.el.hudRight.classList.toggle('flying', !!on);
    // The arsenal panel is the one thing from the bridge a pilot keeps, because
    // it is the only way to get from one of his own turrets to another.
    if (this.el.connPanel) this.el.connPanel.classList.toggle('in-cockpit', !!on);
    if (on) {
      this.panel = null;
      if (this.el.connPanel) this.el.connPanel.hidden = true;
      for (const k of Object.values(this.keys || {})) k.classList.remove('on');
      this.setFlyOffer(false);
      // Full throttle on the way in: nobody takes an aeroplane to idle it.
      this.setThrottle(1);
      // And nothing left over from the last time somebody flew.
      this.fly.aimX = 0;
      this.fly.aimY = 0;
      this.fly.held = false;
      this.fly.zoom = false;
      if (this.el.flyZoom) this.el.flyZoom.classList.remove('on');
      this.releaseTriggers?.();
      if (this.el.flyHint) this.el.flyHint.classList.remove('gone');
      this.setSightHot(false);
      this.setBrakes(false);
      this.setHover(false);
      this.setStores(null);
    }
  }

  /** What the pilot reads: speed, height, what the wing is carrying. */
  paintCockpit(p) {
    const el = this.el;
    if (!el.flySpeed || !p) return;
    setText(el.flySpeed, Math.round(p.v * 3.6));
    setText(el.flyAlt, Math.round(p.y));
    setText(el.flyG, p.g.toFixed(1));
    el.flyStall.hidden = p.stall < 0.25;
    el.flyDrop.classList.toggle('spent', !p.armed);
  }

  /** Say who builds the hologram, so the HUD need not import a renderer. */
  onDamageBoard(fn) { this.onBoard = fn; }

  /**
   * Targeting: a key for each of her guns and torpedo banks, and her own
   * model -- the ship you are on or watching -- which a drag turns round and a
   * pinch brings in, with her turrets trained as they are. The battle hands it a renderer the first
   * time it is raised (see onTargetingBoard).
   */
  buildTargetingPanel() {
    // A key for every gun she lays and every torpedo bank she has, over the
    // picture: press one and it is ringed on her; press it again and it is not.
    const bar = document.createElement('div');
    bar.className = 'target-guns';
    let group = null;
    this.targetKeys = [];
    for (const t of targetingMounts(this.shown || {})) {
      if (t.group !== group) {
        group = t.group;
        const h = document.createElement('span');
        h.className = 'target-band';
        setText(h, group);
        bar.appendChild(h);
      }
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'target-gun';
      setText(b, t.label);
      b.title = `${t.group} ${t.label}`;
      this.dragGun(b, t, 0);
      bar.appendChild(b);
      this.targetKeys.push({ t, el: b });
    }
    this.targetPick = null;
    this.el.connBody.appendChild(bar);
    // A box for every enemy ship in sight. A gun's key dragged onto one puts
    // that gun on her; dragged out of her box and let go anywhere else, it is
    // given back to her gunnery officer.
    const foes = document.createElement('div');
    foes.className = 'target-foes';
    const none = document.createElement('p');
    none.className = 'conn-note target-none';
    setText(none, 'No enemy in sight');
    foes.appendChild(none);
    this.el.connBody.appendChild(foes);
    this.targetFoes = { el: foes, none, boxes: new Map() };
    const wrap = document.createElement('div');
    wrap.className = 'board-wrap target-wrap';
    const cv = document.createElement('canvas');
    cv.className = 'board-canvas';
    wrap.appendChild(cv);
    this.el.connBody.appendChild(wrap);
    this.onTarget?.(cv);
  }

  /**
   * Make a gun's key draggable. A tap rings it on her model; a drag carries
   * it, and let go over an enemy's box it is put on her -- let go anywhere
   * else, a key that was already on a ship (`from` her id) is taken off her.
   */
  dragGun(el, t, from) {
    el.style.touchAction = 'none';
    el.addEventListener('pointerdown', (e) => {
      e.preventDefault();
      const x0 = e.clientX, y0 = e.clientY;
      let ghost = null;
      const move = (ev) => {
        if (!ghost && Math.hypot(ev.clientX - x0, ev.clientY - y0) < 7) return;
        if (!ghost) {
          ghost = el.cloneNode(true);
          ghost.classList.add('target-ghost');
          document.body.appendChild(ghost);
        }
        ghost.style.left = `${ev.clientX}px`;
        ghost.style.top = `${ev.clientY}px`;
        const over = document.elementFromPoint(ev.clientX, ev.clientY)?.closest?.('.target-foe');
        for (const b of this.targetFoes?.boxes.values() || []) b.el.classList.toggle('drop', b.el === over);
      };
      const up = (ev) => {
        window.removeEventListener('pointermove', move);
        window.removeEventListener('pointerup', up);
        window.removeEventListener('pointercancel', up);
        for (const b of this.targetFoes?.boxes.values() || []) b.el.classList.remove('drop');
        if (!ghost) {
          // A second tap on the same key, quickly: switch the mounting off,
          // or back on. The first tap has already rung it on her model.
          const now = performance.now();
          const last = this.lastGunTap;
          if (last && last.kind === t.kind && last.i === t.i && now - last.at < 350) {
            this.lastGunTap = null;
            this.onTargetOff?.(t, !this.targetOff?.has(`${t.kind}:${t.i}`));
            return;
          }
          this.lastGunTap = { kind: t.kind, i: t.i, at: now };
          // A tap: ring it on her model, or stop ringing it.
          const on = this.targetPick?.kind !== t.kind || this.targetPick?.i !== t.i;
          this.targetPick = on ? t : null;
          for (const k of this.targetKeys || []) k.el.classList.toggle('on', !!this.targetPick && k.t.kind === t.kind && k.t.i === t.i);
          this.onTargetPick?.(this.targetPick);
          return;
        }
        ghost.remove();
        const over = document.elementFromPoint(ev.clientX, ev.clientY)?.closest?.('.target-foe');
        const to = over ? Number(over.dataset.ship) : 0;
        if (to && to !== from) this.onTargetAssign?.(t, to);
        else if (!over && from) this.onTargetAssign?.(t, 0);
      };
      window.addEventListener('pointermove', move);
      window.addEventListener('pointerup', up);
      window.addEventListener('pointercancel', up);
    });
  }

  /**
   * The enemy boxes, kept up to date: who is in sight, how far off, and which
   * of her guns are on each -- greyed where the ship is out of that gun's reach.
   * `foes` is `[{ i, n, c, d }]`, `assign` her assignments off the wire, and
   * `reach(t)` the range of the mounting a key stands for.
   */
  paintTargetFoes(foes, assign, reach, off = [], lost = []) {
    const T = this.targetFoes;
    if (!T || this.panel !== 'targeting') return;
    const keys = this.targetKeys || [];
    // Switched off by her captain, or gone for good: either way the key is red.
    this.targetOff = new Set(off);
    const dead = (t) => this.targetOff.has(`${t.kind}:${t.i}`) || lost.includes(`${t.kind}:${t.i}`);
    const seen = new Set();
    for (const f of foes) {
      seen.add(f.i);
      let b = T.boxes.get(f.i);
      if (!b) {
        const el = document.createElement('div');
        el.className = 'target-foe';
        el.dataset.ship = String(f.i);
        el.innerHTML = '<div class="tf-head"><span class="tf-name"></span><span class="tf-range"></span></div>'
          + '<div class="tf-guns"></div>';
        T.el.appendChild(el);
        b = { el, name: el.querySelector('.tf-name'), range: el.querySelector('.tf-range'),
          guns: el.querySelector('.tf-guns'), sig: null };
        T.boxes.set(f.i, b);
      }
      // A town or a wall says how much of it is still standing.
      const label = f.works ? `${f.n} · ${Math.round((f.left ?? 1) * 100)}% standing` : f.n;
      if (b.name.textContent !== label) b.name.textContent = label;
      b.el.classList.toggle('works', !!f.works);
      setText(b.range, `${Math.round(f.d * M_TO_YARDS).toLocaleString()} yd`);
      // Her guns on this ship, in the order the bar has them.
      const on = keys.filter((k) => assign && assign[`${k.t.kind}:${k.t.i}`] === f.i);
      const sig = on.map((k) => `${k.t.kind}${k.t.i}:${f.d > reach(k.t) ? 1 : 0}${dead(k.t) ? 'x' : ''}`).join(',');
      if (sig !== b.sig) {
        b.sig = sig;
        b.guns.innerHTML = '';
        for (const k of on) {
          const g = document.createElement('button');
          g.type = 'button';
          g.className = 'target-gun linked' + (f.d > reach(k.t) ? ' idle' : '') + (dead(k.t) ? ' off' : '');
          setText(g, k.t.label);
          g.title = f.d > reach(k.t) ? `${k.t.label}: out of range, idle` : `${k.t.label}: firing on ${f.n}`;
          this.dragGun(g, k.t, f.i);
          b.guns.appendChild(g);
        }
        if (!on.length) {
          const hint = document.createElement('span');
          hint.className = 'tf-hint';
          setText(hint, 'Drop a gun here');
          b.guns.appendChild(hint);
        }
      }
    }
    for (const [id, b] of T.boxes) {
      if (seen.has(id)) continue;
      b.el.remove();
      T.boxes.delete(id);
    }
    T.none.hidden = foes.length > 0;
    // And on the bar: a key that is on a ship says so.
    for (const k of keys) {
      k.el.classList.toggle('linked', !!(assign && assign[`${k.t.kind}:${k.t.i}`]));
      const out = dead(k.t);
      k.el.classList.toggle('off', out);
      k.el.title = `${k.t.group} ${k.t.label}`
        + (lost.includes(`${k.t.kind}:${k.t.i}`) ? ' -- out of action'
          : out ? ' -- switched off (double-tap to switch on)' : ' -- double-tap to switch off');
    }
  }

  /** What double-tapping a gun's key does: switch it off, or on. Set by the battle. */
  onTargetingOff(fn) { this.onTargetOff = fn; }

  /** What dropping a gun on an enemy's box does. Set by the battle. */
  onTargetingAssign(fn) { this.onTargetAssign = fn; }

  /** What builds the targeting panel's picture. Set by the battle. */
  onTargetingBoard(fn) { this.onTarget = fn; }

  /** What picking a mounting on the targeting bar does. Set by the battle. */
  onTargetingPick(fn) { this.onTargetPick = fn; }

  /**
   * The arsenal: every gun, tube and charge aboard, and what each may engage.
   *
   * Read off the class rather than off the snapshot, because it is her
   * armament and not her state: what she carries does not change during an
   * action. Ranges are in yards, which is what a gunnery officer would have
   * been given them in.
   */
  buildArsenalPanel() {
    this.armsRows = [];
    const list = document.createElement('div');
    list.className = 'arms-list';
    let band = null;
    // An aeroplane's armament when there is an aeroplane in hand -- flown or
    // watched -- and the ship's otherwise. The rows are the same shape either
    // way, so the panel does not care which it has been given: what changes is
    // what pressing one of them does. See `setAirArsenal`.
    for (const w of (this.airArms || arsenal(this.shown))) {
      if (w.band !== band) {
        band = w.band;
        const h = document.createElement('div');
        h.className = 'arms-band';
        setText(h, band);
        list.appendChild(h);
      }
      const row = document.createElement('div');
      row.className = 'arms-row';
      const mounts = w.mounts > 1 && w.barrels !== w.mounts
        ? `${w.barrels} barrels in ${w.mounts} mounts`
        : `${w.barrels} ${w.barrels === 1 ? 'mount' : 'mounts'}`;
      const stats = [];
      if (w.caliber) stats.push(['Calibre', `${w.caliber} mm`]);
      if (w.reload != null) {
        stats.push(['Reload', w.reload >= 1 ? `${w.reload.toFixed(1)} s` : `${Math.round(60 / w.reload)} rpm`]);
      }
      if (w.range != null) {
        stats.push(['Range', `${Math.round(w.range * M_TO_YARDS).toLocaleString()} yd`]);
      }
      if (w.pen != null) stats.push(['Penetration', `${w.pen} mm`]);
      stats.push(['Target', ROLE_LABEL[w.role] || w.role]);
      row.innerHTML = `<div class="arms-name">${w.name}</div>`
        + `<div class="arms-sub">${w.note || mounts}</div>`
        + `<dl class="arms-stats">${stats
          .map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>`
        + (w.missile ? '<div class="arms-bear"></div>'
          : !w.specs ? ''
          // A battery with two rounds to choose between carries the order
          // beside its bearing: armour-piercing or high explosive.
          : w.shell ? '<div class="arms-line"><div class="arms-bear"></div>'
            + '<div class="arms-shell" role="group" aria-label="Shell">'
            + '<button type="button" data-s="ap" title="Armour-piercing">AP</button>'
            + '<button type="button" data-s="he" title="High explosive">HE</button></div></div>'
          : '<div class="arms-bear"></div>');
      list.appendChild(row);
      const entry = { w, el: row.querySelector('.arms-bear'), row };
      this.armsRows.push(entry);
      if (w.shell) {
        entry.shellEls = [...row.querySelectorAll('.arms-shell button')];
        for (const b of entry.shellEls) {
          b.addEventListener('click', (e) => {
            // The order, and not a look at the battery on the hologram.
            e.stopPropagation();
            entry.shellWant = { s: b.dataset.s, at: performance.now() };
            this.paintShell(entry, entry.shellOwn);
            this.onShellPick?.(w.shell, b.dataset.s);
          });
          b.addEventListener('keydown', (e) => e.stopPropagation());
        }
      }
      // The depth charge gear is worked and not laid, so its row carries the
      // controls rather than a bearing: what the pistols are wound to, the
      // order to let go, and whether her own anti-submarine officer may attack
      // a sonar contact without being asked.
      if (w.charges) this.buildChargeControls(entry);
      if (w.kaiten) this.buildKaitenControls(entry);
      // Press it and she appears underneath with that battery lit up on her.
      //
      // A list of guns tells you what she carries and not where any of it is,
      // and "eight 5 inch in four sponsons" means nothing until you have seen
      // which four lumps of the ship they are. Press it again and she goes
      // away, because the list is what the panel is for.
      if (w.specs || w.turret) {
        row.classList.add('clickable');
        row.tabIndex = 0;
        // A ship's battery raises her hologram with that battery lit up on it;
        // an aeroplane's turret is gone to directly, because there are four of
        // them and a picture of a Lancaster would not tell you which.
        const show = () => (w.turret
          ? this.onAirGun?.(w)
          : this.showArsenalShip(entry));
        row.addEventListener('click', show);
        row.addEventListener('keydown', (e) => {
          if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(); }
        });
      }
    }
    // And her fire control's eyes, listed as her guns are: her radar set and
    // her spotting tops. Not for an aeroplane's armament.
    if (!this.airArms) this.buildGearRows(list);
    this.el.connBody.appendChild(list);
    this.armsList = list;
  }

  /**
   * The arsenal's fire control rows: her radar, her sonar and her spotting
   * tops, each with what it does and what state it is in. Pressing the radar
   * opens its firing solution on the ship her guns are on; pressing the sonar
   * opens its scope; pressing the spotting tops opens what her lookouts can
   * see at present.
   */
  buildGearRows(list) {
    const cls = this.shown;
    const set = radarSet(cls);
    const band = document.createElement('div');
    band.className = 'arms-band';
    setText(band, 'Fire control');
    list.appendChild(band);
    const grade = { modern: 'Modern set', late: 'Late-war set', early: 'Early-war set' };
    const make = (k, name, sub, stats) => {
      const row = document.createElement('div');
      row.className = 'arms-row clickable arms-gear';
      row.tabIndex = 0;
      row.innerHTML = `<div class="arms-name">${name}</div>`
        + `<div class="arms-sub">${sub}</div>`
        + (stats.length ? `<dl class="arms-stats">${stats
          .map(([key, v, id]) => `<div><dt>${key}</dt><dd${id ? ` data-k="${id}"` : ''}>${v}</dd></div>`).join('')}</dl>` : '')
        + '<div class="arms-bear"></div>'
        + '<div class="arms-fc" hidden></div>';
      list.appendChild(row);
      const entry = {
        gear: k, row, el: row.querySelector('.arms-bear'), box: row.querySelector('.arms-fc'),
        dd: Object.fromEntries([...row.querySelectorAll('dd[data-k]')].map((d) => [d.dataset.k, d])),
        w: { band: 'Fire control' },
      };
      const show = () => {
        entry.open = !entry.open;
        entry.box.hidden = !entry.open;
        row.classList.toggle('on', entry.open);
        if (this.lastOwn) this.paintGear(entry, this.lastOwn);
      };
      row.addEventListener('click', show);
      row.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(); }
      });
      this.armsRows.push(entry);
      return entry;
    };
    if (set.range > 0) {
      make('radar', 'Radar', `${grade[set.grade] || 'Radar set'} · press for firing solution`, [
        ['Range', '', 'range'],
        ['Accuracy', `+${Math.round(set.accuracy * 100)}% max`],
        ['Contact', `${set.sweep} s to hold`],
        ['Solution', set.solve >= 1.5 ? 'Fast' : set.solve >= 1 ? 'Steady' : 'Slow'],
      ]);
    } else {
      make('radar', 'Radar', 'None fitted: she ranges by eye and rangefinder alone', []);
    }
    const S = sonarSet(cls);
    if (S) {
      const e = make('sonar', 'Sonar', `${S.set} · press for scope`, [
        ['Submarines', '', 'sub'],
        ['Torpedoes', '', 'torp'],
        ['Type', S.kind === 'passive' ? 'Listening' : 'Active'],
        ['Hears below', `${Math.round(S.speed / 0.514444)} kn`],
      ]);
      this.buildSonarScope(e);
    } else {
      make('sonar', 'Sonar', 'None fitted: her escorts do her listening', []);
    }
    make('spot', 'Spotting tops', 'Rangefinders, director and lookouts · press for detail', [
      ['Destroyer', '', 'dd'],
      ['Battleship', '', 'bb'],
    ]);
  }

  /** What a radar set or spotting top is in, off its two numbers on the wire. */
  gearState(hurt10, off) {
    if (hurt10 < 0) return { cond: 1, text: 'Sound', cls: '' };
    const h = hurt10 / 10;
    if (off > 0) return { cond: 0, text: `Knocked out · ${off} s`, cls: 'masked' };
    if (h >= 3) return { cond: 0, text: 'Wrecked · needs a damage control party on GUNS', cls: 'masked' };
    if (h >= 2) return { cond: 1 - 0.2 * h, text: 'Badly damaged', cls: 'part' };
    if (h > 0) return { cond: 1 - 0.2 * h, text: 'Damaged', cls: 'part' };
    return { cond: 1, text: 'Sound', cls: '' };
  }

  /** A fire control row, every frame: its state, its reach now, and its detail if open. */
  paintGear(entry, own) {
    const cls = this.shown;
    const fc = own.fc || [-1, 0, -1, 0, 0, 0];
    const world = this.world;
    const yd = (m) => `${Math.round(m * M_TO_YARDS).toLocaleString()} yd`;
    if (entry.gear === 'radar') {
      const set = radarSet(cls);
      if (!(set.range > 0)) {
        entry.el.textContent = 'No radar';
        entry.el.className = 'arms-bear masked';
        if (entry.open) entry.box.innerHTML = '<p>No set, no solution: her fall of shot is as her guns and her rangefinders make it.</p>';
        return;
      }
      const st = fc[0] < 0 ? { cond: 1, text: 'Sound', cls: '' } : this.gearState(fc[0], fc[1]);
      const live = !(world?.arcade && !world.arcadeRadar);
      const reach = set.range * st.cond * radarWeatherOf(world, set.resist);
      if (entry.dd.range) entry.dd.range.textContent = live ? (reach > 0 ? yd(reach) : 'Out') : 'Off in Arcade';
      const sol = Math.max(0, Math.min(1000, fc[4] || 0)) / 10;
      const on = fc[5] ? this.nameOf(fc[5]) : '';
      entry.el.textContent = !live ? 'Not used in Arcade battles'
        : st.cond <= 0 ? st.text
          : `${st.text} · Solution ${Math.round(sol)}%${on ? ` on ${on}` : ''}`;
      entry.el.className = `arms-bear ${!live ? 'masked' : st.cls}`;
      if (entry.open) {
        const acc = live && st.cond > 0 ? set.accuracy * (sol / 100) * st.cond : 0;
        entry.box.innerHTML = '<div class="arms-fc-head"><span>FIRING SOLUTION</span>'
          + `<b>${Math.round(sol)}%</b></div>`
          + `<div class="arms-fc-bar"><i style="width:${sol}%"></i></div>`
          + `<p>${!live ? 'Radar accuracy is off for Arcade battles (Settings).'
            : st.cond <= 0 ? 'The set is out: no solution until it is back in action.'
              : on ? `On ${on}. Fall of shot ${Math.round(acc * 100)}% tighter than by eye.`
                : 'No target: lay her guns on an enemy ship to start a solution.'}</p>`
          + '<p class="arms-fc-note">Builds while the set holds the target and the guns fire at her. '
          + 'Main and secondary guns both shoot tighter on her, and secondaries in local control go for her when she bears. '
          + 'Switching to another ship starts again from 0%.</p>';
      }
      return;
    }
    if (entry.gear === 'sonar') { this.paintSonar(entry, own); return; }
    const st = fc[2] < 0 ? { cond: 1, text: 'Sound', cls: '' } : this.gearState(fc[2], fc[3]);
    const all = !!world?.arcade && !world.arcadeSpot;
    const f = st.cond <= 0 ? 0.55 : 1 - (1 - st.cond) * 0.6;
    const sight = sightOf(world) * f;
    const at = (id, fallback) => (SHIP_CLASSES[id]?.concealment || fallback) * sight;
    if (entry.dd.dd) entry.dd.dd.textContent = all ? 'Always seen' : yd(at('fletcher', 5800));
    if (entry.dd.bb) entry.dd.bb.textContent = all ? 'Always seen' : yd(at('iowa', 15900));
    entry.el.textContent = all ? 'Every ship in sight in Arcade battles'
      : `${st.text} · lookouts at ${Math.round(f * 100)}%`;
    entry.el.className = `arms-bear ${all ? '' : st.cls}`;
    if (entry.open) {
      entry.box.innerHTML = all
        ? '<p>Spotting is off for Arcade battles (Settings): every ship is in sight.</p>'
        : `<p>She sights a ship at that ship's concealment range, times the weather (${Math.round(sightOf(world) * 100)}% now)`
          + ` and what her tops have left (${Math.round(f * 100)}%). A ship firing, burning or showing a light is seen further out.</p>`
          + (st.cond <= 0 ? '<p>Her tops are out: only the bridge lookouts are keeping watch.</p>' : '');
    }
  }

  /** The sonar row's scope and its list of contacts, built once and drawn into. */
  buildSonarScope(entry) {
    entry.box.innerHTML = '<div class="arms-fc-head"><span>SONAR SCOPE</span><b></b></div>'
      + '<div class="arms-sonar"><canvas width="320" height="320" role="img" aria-label="Sonar scope, her bow at the top"></canvas>'
      + '<ol class="arms-sonar-list"></ol></div>'
      + '<p class="arms-fc-note"></p>';
    entry.count = entry.box.querySelector('b');
    entry.scope = entry.box.querySelector('canvas');
    entry.list = entry.box.querySelector('ol');
    entry.note = entry.box.querySelector('p');
    entry.drawnAt = 0;
  }

  /**
   * The sonar row, every frame: what state the set is in, how far it hears
   * now, and what it has. `own.sn` is its hurt, the seconds it is out for,
   * whether she is too fast for it and its reach; `own.sp` its contacts.
   */
  paintSonar(entry, own) {
    const S = sonarSet(this.shown);
    if (!S) {
      setText(entry.el, 'No sonar');
      entry.el.className = 'arms-bear masked';
      if (entry.open && !entry.told) {
        entry.told = true;
        entry.box.innerHTML = '<p>No set: she finds a submarine or a torpedo by eye, or by what a ship of her side hears.</p>';
      }
      return;
    }
    const [hurt, off, deaf, reach] = own.sn || [0, 0, 0, S.range];
    const st = this.gearState(hurt, off);
    const pings = own.sp || [];
    const arcade = !!this.world?.arcade && !this.world.arcadeSpot;
    const dead = st.cond <= 0;
    const yd = (m) => `${Math.round(m * M_TO_YARDS).toLocaleString()} yd`;
    const quiet = dead ? 'Out' : deaf ? 'Too fast' : '';
    setText(entry.dd.sub, quiet || yd(reach));
    setText(entry.dd.torp, quiet || yd(reach * (S.torp / S.range)));
    const subs = pings.reduce((n, p) => n + (p[0] ? 0 : 1), 0);
    const fish = pings.length - subs;
    const has = [subs && `${subs} submarine${subs > 1 ? 's' : ''}`, fish && `${fish} torpedo${fish > 1 ? 'es' : ''}`]
      .filter(Boolean).join(' · ');
    setText(entry.el, dead ? st.text
      : deaf ? `Deaf at this speed · slow below ${Math.round(S.speed / 0.514444)} kn`
        : `${st.text} · ${has || 'No contact'}`);
    const cls = `arms-bear ${dead ? 'masked' : deaf || has ? 'part' : st.cls}`;
    if (entry.el.className !== cls) entry.el.className = cls;
    if (!entry.open) return;
    // A dozen times a second is all a scope wants.
    const now = performance.now();
    if (now - entry.drawnAt < 80) return;
    entry.drawnAt = now;
    setText(entry.count, `${pings.length}`);
    // A listening set knows the bearing and can only guess at the range.
    const rough = S.kind === 'passive';
    // A spread running in together is one line, and the submarines come first:
    // eight fish off one boat must not crowd the boat off the list.
    const lines = pings.filter((p) => !p[0]).map((p) => ({ p, n: 1 }));
    const spreads = [];
    for (const p of pings) {
      if (!p[0]) continue;
      const with_ = spreads.find(({ p: q }) => Math.abs(q[2] - p[2]) < 200
        && Math.abs(Math.atan2(Math.sin(q[3] - p[3]), Math.cos(q[3] - p[3]))) < 0.14);
      if (with_) with_.n++; else spreads.push({ p, n: 1 });
    }
    lines.splice(Math.max(1, 5 - spreads.length), 0, ...spreads);
    const rows = lines.slice(0, 5).map(({ p, n }) => {
      const deg = (Math.round((p[3] * 180) / Math.PI) + 360) % 360;
      const range = rough ? `~${(Math.round((p[2] * M_TO_YARDS) / 200) * 200).toLocaleString()} yd` : yd(p[2]);
      return `<li class="${p[0] ? 'fish' : 'sub'}"><b>${!p[0] ? 'Submarine' : n > 1 ? `${n} torpedoes` : 'Torpedo'}</b>`
        + `<span>${String(deg).padStart(3, '0')}° · ${range}${p[0] || rough ? '' : ` · ${p[4]} m deep`}</span></li>`;
    });
    const left = lines.slice(5).reduce((k, l) => k + l.n, 0);
    if (left) rows.push(`<li><span>and ${left} more</span></li>`);
    setHtml(entry.list, rows.join('') || `<li><span>${dead ? 'Set out of action' : deaf ? 'Own noise only' : 'Nothing heard'}</span></li>`);
    setText(entry.note, `${rough ? 'Listens only: bearings, off her bow, are good; ranges are rough, and a slow boat is hard to hear. '
      : 'Bearings are off her bow. '}${S.tail ? 'Her towed set hears astern as well. ' : 'Blind astern, through her own screws. '}`
      + `${arcade ? 'In Arcade battles every submarine and torpedo is in sight already.'
        : 'What she holds is on her whole side\'s plot.'}`);
    this.drawSonar(entry.scope, S, dead || deaf ? 0 : reach, pings, now);
  }

  /** The scope: her bow at the top, rings of range, the baffles astern, and what she has. */
  drawSonar(cv, S, reach, pings, now) {
    const g = cv.getContext('2d');
    if (!g) return;
    const c = cv.width / 2;
    const R = c - 10;
    const full = Math.max(S.range, S.torp);
    g.clearRect(0, 0, cv.width, cv.height);
    g.save();
    g.beginPath();
    g.arc(c, c, R, 0, Math.PI * 2);
    g.fillStyle = '#04140f';
    g.fill();
    g.clip();
    // What she cannot hear: abaft the arc of the set, unless she tows a tail.
    if (!S.tail) {
      g.beginPath();
      g.moveTo(c, c);
      g.arc(c, c, R, 2.62 - Math.PI / 2, Math.PI * 2 - 2.62 - Math.PI / 2);
      g.closePath();
      g.fillStyle = 'rgba(154,166,178,0.16)';
      g.fill();
    }
    // The ping going out, on a set that sends one.
    if (reach > 0 && S.kind === 'active') {
      const u = (now % 2600) / 2600;
      g.beginPath();
      g.arc(c, c, u * R * Math.min(1, (reach * (S.torp / S.range > 1 ? S.torp / S.range : 1)) / full), 0, Math.PI * 2);
      g.strokeStyle = `rgba(111,211,160,${(0.75 * (1 - u)).toFixed(3)})`;
      g.lineWidth = 4;
      g.stroke();
    }
    g.lineWidth = 1.5;
    g.strokeStyle = 'rgba(111,211,160,0.28)';
    for (const k of [1 / 3, 2 / 3]) { g.beginPath(); g.arc(c, c, R * k, 0, Math.PI * 2); g.stroke(); }
    g.beginPath();
    g.moveTo(c, c - R); g.lineTo(c, c + R);
    g.moveTo(c - R, c); g.lineTo(c + R, c);
    g.stroke();
    // How far she hears a boat now, in this sea and with this damage.
    if (reach > 0) {
      g.beginPath();
      g.arc(c, c, R * Math.min(1, reach / full), 0, Math.PI * 2);
      g.setLineDash([7, 7]);
      g.strokeStyle = 'rgba(230,207,156,0.75)';
      g.stroke();
      g.setLineDash([]);
    }
    // Herself.
    g.fillStyle = '#e6cf9c';
    g.beginPath();
    g.moveTo(c, c - 11); g.lineTo(c + 5, c + 9); g.lineTo(c - 5, c + 9);
    g.closePath();
    g.fill();
    // And the contacts: a boat a diamond, a torpedo a short bar pointing in.
    for (const p of pings) {
      const r = R * Math.min(0.97, p[2] / full);
      const x = c + Math.sin(p[3]) * r;
      const y = c - Math.cos(p[3]) * r;
      g.save();
      g.translate(x, y);
      if (p[0]) {
        g.rotate(p[3]);
        g.fillStyle = '#f0a640';
        g.fillRect(-3, -10, 6, 20);
      } else {
        g.rotate(Math.PI / 4);
        g.fillStyle = '#e2564f';
        g.fillRect(-8, -8, 16, 16);
        g.strokeStyle = '#fff3d4';
        g.lineWidth = 1.5;
        g.strokeRect(-8, -8, 16, 16);
      }
      g.restore();
    }
    g.restore();
    g.beginPath();
    g.arc(c, c, R, 0, Math.PI * 2);
    g.strokeStyle = 'rgba(111,211,160,0.7)';
    g.lineWidth = 2.5;
    g.stroke();
  }

  /** A ship's name off the last snapshot, for the radar row. */
  nameOf(id) {
    const snap = this.lastSnap;
    const s = snap && ((snap.ships || []).find((q) => q.i === id) || (snap.contacts || []).find((q) => q.i === id));
    return s ? (s.n || SHIP_CLASSES[s.c]?.name || '') : '';
  }

  /**
   * The depth charge gear's own controls, under its row in the arsenal.
   *
   * It is the one thing aboard that is not laid on anything, so it gets no
   * bearing readout and no gun sight. What it gets is what a captain actually
   * orders: the depth the pistols are wound to, the word to let go, and
   * whether the racks may be fired on a sonar contact without him.
   */
  buildChargeControls(entry) {
    const D = this.shown.depthCharges;
    if (!D) return;
    const box = document.createElement('div');
    box.className = 'arms-dc';
    // The hydrostats. Shallow for a boat caught diving, deep for one that has
    // had time to get down -- and a charge set deeper takes longer to get
    // there, which is the whole of the decision.
    const sets = document.createElement('div');
    sets.className = 'arms-dc-sets';
    entry.setEls = [];
    for (const d of D.settings) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'arms-dc-set';
      setText(b, `${d} m`);
      b.onclick = (e) => { e.stopPropagation(); this.onCharges?.({ k: 'set', d }); };
      sets.appendChild(b);
      entry.setEls.push({ b, d });
    }
    box.appendChild(sets);
    const fire = document.createElement('button');
    fire.type = 'button';
    fire.className = 'arms-dc-fire';
    fire.innerHTML = '<span>RELEASE PATTERN</span><b></b>';
    fire.onclick = (e) => { e.stopPropagation(); this.onCharges?.({ k: 'drop' }); };
    box.appendChild(fire);
    entry.fireEl = fire;
    const auto = document.createElement('button');
    auto.type = 'button';
    auto.className = 'arms-dc-auto';
    auto.innerHTML = '<span>ATTACK ON SONAR</span><b></b>';
    auto.onclick = (e) => {
      e.stopPropagation();
      this.onCharges?.({ k: 'auto', on: !entry.autoOn });
    };
    box.appendChild(auto);
    entry.autoEl = auto;
    // And what the set has hold of, which is the only thing telling a captain
    // there is anything down there at all.
    const ping = document.createElement('div');
    ping.className = 'arms-dc-sonar';
    box.appendChild(ping);
    entry.pingEl = ping;
    entry.row.appendChild(box);
  }

  /** The Kaiten row's one control: the word to let the next one go. */
  buildKaitenControls(entry) {
    const box = document.createElement('div');
    box.className = 'arms-dc';
    const go = document.createElement('button');
    go.type = 'button';
    go.className = 'arms-dc-fire';
    go.innerHTML = '<span>LAUNCH KAITEN</span><b></b>';
    go.onclick = (e) => { e.stopPropagation(); this.onKaitenGo?.(); };
    box.appendChild(go);
    entry.fireEl = go;
    entry.row.appendChild(box);
  }

  /** Say what pressing the launch-Kaiten key does. */
  onKaiten(fn) { this.onKaitenGo = fn; }

  /** The Kaiten row, every frame: how many are still on her deck. */
  paintKaiten(entry, own) {
    const K = this.shown.kaiten;
    if (!K) return;
    let gone = 0;
    for (let k = own.kg || 0; k; k >>= 1) gone += k & 1;
    const left = Math.max(0, K.carried - gone);
    if (entry.el) {
      entry.el.textContent = left <= 0 ? 'All launched' : `${left} of ${K.carried} on deck · X to launch`;
      entry.el.classList.toggle('masked', left <= 0);
    }
    if (entry.fireEl) {
      entry.fireEl.classList.toggle('spent', left <= 0);
      entry.fireEl.querySelector('b').textContent = left > 0 ? `${left}` : '';
    }
  }

  /** Say what pressing a battery's AP or HE key does. */
  onShell(fn) { this.onShellPick = fn; }

  /**
   * Light whichever round a battery is loaded with.
   *
   * What was just pressed wins for a moment over what the last snapshot said,
   * so the key lights on the press and not a round trip later.
   */
  paintShell(entry, loaded) {
    if (!entry.shellEls) return;
    const want = entry.shellWant;
    let on = loaded || 'ap';
    if (want) {
      if (want.s === loaded || performance.now() - want.at > 1500) entry.shellWant = null;
      else on = want.s;
    }
    for (const b of entry.shellEls) {
      b.classList.toggle('on', b.dataset.s === on);
      b.setAttribute('aria-pressed', b.dataset.s === on ? 'true' : 'false');
    }
  }

  /** Say what pressing the depth charge controls does. */
  onDepthCharges(fn) { this.onCharges = fn; }

  /**
   * The depth charge row, every frame: what is left in the stowage, what the
   * pistols are wound to, whether anything is loaded, and the sonar.
   */
  paintCharges(entry, own) {
    const { w } = entry;
    const D = this.shown.depthCharges;
    if (!D) return;
    const left = own.dcl == null ? D.carried : own.dcl;
    const cd = own.dcm || [];
    const ready = w.specs.reduce((n, _, i) => n + ((cd[i] || 0) <= 0 ? 1 : 0), 0);
    if (entry.el) {
      entry.el.textContent = left <= 0
        ? 'Stowage empty'
        : ready === 0 ? 'Reloading' : `${ready} of ${w.barrels} loaded · ${left} charges`;
      entry.el.classList.toggle('masked', left <= 0);
      entry.el.classList.toggle('part', left > 0 && ready < w.barrels);
    }
    const set = own.dcs == null ? D.set : own.dcs;
    for (const s of entry.setEls || []) s.b.classList.toggle('on', s.d === set);
    if (entry.fireEl) {
      entry.fireEl.classList.toggle('spent', left <= 0 || ready === 0);
      entry.fireEl.querySelector('b').textContent = ready ? `${ready}` : '';
    }
    entry.autoOn = own.dca == null ? true : !!own.dca;
    if (entry.autoEl) {
      entry.autoEl.classList.toggle('on', entry.autoOn);
      entry.autoEl.querySelector('b').textContent = entry.autoOn ? 'ON' : 'OFF';
    }
    if (entry.pingEl) {
      if (own.so) {
        const deg = ((own.so[1] * 180) / Math.PI + 360) % 360;
        entry.pingEl.textContent = `SONAR CONTACT  ${this.formatRange(own.so[0])}  `
          + `${Math.round(deg).toString().padStart(3, '0')}°`;
        entry.pingEl.classList.add('on');
      } else {
        setText(entry.pingEl, 'No contact');
        entry.pingEl.classList.remove('on');
      }
    }
  }

  /**
   * Show the ship under the weapon that was pressed, with it lit up on her.
   *
   * One hologram, moved from row to row rather than one per battery: it
   * carries a renderer and a whole ship model, and there is no reason to have
   * five of them when only one can be looked at.
   */
  showArsenalShip(entry) {
    const open = this.armsShown === entry;
    if (this.armsWrap && this.armsWrap.parentNode) {
      this.armsWrap.parentNode.removeChild(this.armsWrap);
    }
    for (const r of this.armsRows) if (!r.gear) r.row.classList.toggle('on', false);
    this.armsShown = open ? null : entry;
    if (open) return;
    entry.row.classList.add('on');
    if (!this.armsWrap) {
      this.armsWrap = document.createElement('div');
      this.armsWrap.className = 'board-wrap arms-board';
      const cv = document.createElement('canvas');
      cv.className = 'board-canvas';
      this.armsWrap.appendChild(cv);
      this.armsCanvas = cv;
      // A hologram of a gun is worth looking at; a hologram you can press to
      // go and stand at that gun is worth knowing about.
      const hint = document.createElement('p');
      hint.className = 'arms-hint';
      setText(hint, 'Press a mounting to man it');
      this.armsWrap.appendChild(hint);
    }
    entry.row.insertAdjacentElement('afterend', this.armsWrap);
    this.onArms?.(this.armsCanvas, entry.w.specs, entry.w);
    // On a small screen she would open under the foot of the panel. Once she
    // has been laid out: before that she has no height to bring into view.
    const wrap = this.armsWrap;
    setTimeout(() => { if (this.armsShown === entry) wrap.scrollIntoView?.({ block: 'nearest' }); }, 150);
  }

  /** Say who builds the arsenal hologram, so the HUD need not import one. */
  onArsenalBoard(fn) { this.onArms = fn; }

  /**
   * List an aeroplane's armament instead of a ship's, or go back to the ship.
   *
   * `rows` are the same shape the ship's arsenal produces, so everything the
   * panel does with them is unchanged; a row with a `turret` on it is a
   * mounting somebody can go and sit in, and pressing it says so.
   */
  setAirArsenal(rows) {
    const was = this.airArms;
    this.airArms = rows && rows.length ? rows : null;
    // Only rebuild when it has actually changed, or the panel flickers and
    // loses whatever the finger was on every frame.
    const key = (r) => (r ? r.map((w) => w.name).join('|') : '');
    if (key(was) === key(this.airArms)) return;
    if (this.panel === 'arms') {
      this.el.connBody.innerHTML = '';
      this.buildArsenalPanel();
    }
  }

  /** Say what happens when a gun on an aeroplane is pressed. */
  onAirArsenal(fn) { this.onAirGun = fn; }

  /** Grey out the turrets that have been shot out, by name. */
  setAirGunsOut(names) {
    const out = names || [];
    for (const r of this.armsRows || []) {
      if (!r.w.turret) continue;
      r.row.classList.toggle('out', out.includes(r.w.turret));
    }
  }

  /** Light the turret that is being manned, so the list says where you are. */
  setAirGun(name) {
    this.airGunAt = name || null;
    for (const r of this.armsRows || []) {
      r.row.classList.toggle('manned', !!name && r.w.turret === name);
    }
  }

  /**
   * Put the gun sight up, or take it down.
   *
   * `gun` is the mounting being held. Her close-range battery gets no trigger,
   * because it does not have one: an automatic gun fires for as long as it is
   * laid, and the only decision its layer makes is when to stop.
   */
  /**
   * Her searchlights, on a plan of her from overhead: a lighthouse where each
   * lamp stands, lit if the lamp is, and a tap on one goes to it. What is
   * drawn comes from the battle (see Battle.lampPanel), which has the model.
   */
  buildLampPanel() {
    const info = this.onLampPlan?.();
    const wrap = document.createElement('div');
    wrap.className = 'lamp-plan';
    if (!info || !info.lamps.length) {
      const p = document.createElement('p');
      p.className = 'conn-note';
      setText(p, 'No searchlights left on her');
      this.el.connBody.appendChild(p);
      return;
    }
    const ship = document.createElement('div');
    ship.className = 'lamp-ship';
    // Her proportions, so the plan is her shape and not a stretched one.
    ship.style.aspectRatio = `${info.halfX} / ${info.halfZ}`;
    if (info.image) {
      info.image.className = 'lamp-ship-img';
      ship.appendChild(info.image);
    } else {
      const hull = document.createElement('div');
      hull.className = 'lamp-ship-hull';
      ship.appendChild(hull);
    }
    this.lampKeys = info.lamps.map((l, k) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'lamp-key' + (l.on ? ' on' : '');
      b.title = l.name;
      b.setAttribute('aria-label', l.name);
      b.innerHTML = LAMP_ICON;
      // Port is the left of the plan and the bow its top.
      b.style.left = `${((1 - l.x / info.halfX) / 2) * 100}%`;
      b.style.top = `${((1 - l.z / info.halfZ) / 2) * 100}%`;
      // Stood out off her side, the side the lamp is on, so a pair on a
      // narrow bridge are two keys and not one on top of the other.
      if (l.side) b.style.transform = `translateX(${l.side > 0 ? -22 : 22}px)`;
      b.onclick = () => this.onLampPick?.(k);
      ship.appendChild(b);
      return b;
    });
    wrap.appendChild(ship);
    this.el.connBody.appendChild(wrap);
    const note = document.createElement('p');
    note.className = 'conn-note';
    setText(note, 'Tap a light to stand behind it');
    this.el.connBody.appendChild(note);
  }

  /**
   * The human view: her plan from overhead, a tap on it puts a pin in her
   * deck, and Deploy -- live only once there is a pin -- stands you there.
   * Bridge, beside it, puts you in her wheelhouse.
   * What is drawn, and whether a place is on her, comes from the battle (see
   * Battle.humanPanel).
   */
  buildHumanPanel() {
    const info = this.onHumanPlan?.();
    const body = this.el.connBody;
    if (!info) {
      const p = document.createElement('p');
      p.className = 'conn-note';
      setText(p, 'There is nothing of her left to stand on');
      body.appendChild(p);
      return;
    }
    const bar = document.createElement('div');
    bar.className = 'human-bar';
    const go = document.createElement('button');
    go.type = 'button';
    go.className = 'human-deploy';
    setText(go, 'Deploy');
    go.disabled = true;
    bar.appendChild(go);
    // Straight up to her bridge: no pin wanted, it is always the same place.
    const up = document.createElement('button');
    up.type = 'button';
    up.className = 'human-deploy human-bridge';
    setText(up, 'Bridge');
    up.onclick = () => this.onHumanBridge?.();
    bar.appendChild(up);
    // Off her altogether: into the town, if the battle has one, or onto the
    // nearest land to her, island or coast.
    if (info.town) {
      const town = document.createElement('button');
      town.type = 'button';
      town.className = 'human-deploy human-bridge';
      setText(town, 'Town');
      town.onclick = () => this.onHumanAshore?.('town');
      bar.appendChild(town);
    }
    if (info.land) {
      const land = document.createElement('button');
      land.type = 'button';
      land.className = 'human-deploy human-bridge';
      setText(land, 'Ashore');
      land.onclick = () => this.onHumanAshore?.('land');
      bar.appendChild(land);
    }
    const said = document.createElement('span');
    said.className = 'human-said';
    setText(said, 'No place picked');
    bar.appendChild(said);
    body.appendChild(bar);

    const wrap = document.createElement('div');
    wrap.className = 'lamp-plan';
    const ship = document.createElement('div');
    ship.className = 'lamp-ship human-ship';
    ship.style.aspectRatio = `${info.halfX} / ${info.halfZ}`;
    if (info.image) {
      info.image.className = 'lamp-ship-img';
      ship.appendChild(info.image);
    } else {
      const hull = document.createElement('div');
      hull.className = 'lamp-ship-hull';
      ship.appendChild(hull);
    }
    const pin = document.createElement('div');
    pin.className = 'human-pin';
    pin.hidden = true;
    pin.innerHTML = PIN_ICON;
    ship.appendChild(pin);
    let at = null;
    ship.addEventListener('click', (e) => {
      const r = ship.getBoundingClientRect();
      if (!r.width || !r.height) return;
      const fx = (e.clientX - r.left) / r.width;
      const fy = (e.clientY - r.top) / r.height;
      // Port is the left of the plan and the bow its top: her +x and +z.
      const x = info.halfX * (1 - 2 * fx);
      const z = info.halfZ * (1 - 2 * fy);
      if (!info.onShip(x, z)) {
        this.alert('Put the pin on her deck');
        return;
      }
      at = { x, z };
      pin.hidden = false;
      pin.style.left = `${fx * 100}%`;
      pin.style.top = `${fy * 100}%`;
      go.disabled = false;
      setText(said, info.describe ? info.describe(x, z) : 'Place picked');
    });
    go.onclick = () => { if (at) this.onHumanDeploy?.(at.x, at.z); };
    wrap.appendChild(ship);
    body.appendChild(wrap);
    const note = document.createElement('p');
    note.className = 'conn-note';
    setText(note, 'Tap her deck to put a pin in it, then Deploy');
    body.appendChild(note);
  }

  /** On your own two feet, or not: `man` is { where } or null. */
  setHumanSight(man) {
    const el = this.el.humanSight || (this.el.humanSight = document.getElementById('human-sight'));
    const stick = this.el.humanStick || (this.el.humanStick = document.getElementById('human-stick'));
    if (stick) stick.hidden = !man;
    document.getElementById('screen-battle')?.classList.toggle('human', !!man);
    if (!man) this.centreStick();
    if (!el) return;
    el.hidden = !man;
    if (!man) return;
    const where = document.getElementById('human-where');
    if (where && where.textContent !== man.where) where.textContent = man.where;
  }

  /** The same stick, for driving a tank in hand: up, or put away. */
  setTankStick(on) {
    const stick = this.el.humanStick || (this.el.humanStick = document.getElementById('human-stick'));
    if (stick) stick.hidden = !on;
    document.getElementById('screen-battle')?.classList.toggle('tank', !!on);
    if (!on) this.centreStick();
  }

  /**
   * The stick over the ship plate. `this.stick` is where it is pushed, each
   * of x (right) and y (forward) from -1 to 1, and back to nothing the
   * moment the thumb comes off it.
   */
  bindHumanStick(onJump) {
    this.stick = { x: 0, y: 0 };
    const pad = document.getElementById('human-stick');
    const knob = document.getElementById('human-stick-knob');
    document.getElementById('human-jump')?.addEventListener('pointerdown', (e) => {
      e.preventDefault();
      onJump?.();
    });
    if (!pad || !knob) return;
    let held = null;
    const put = (e) => {
      const r = pad.getBoundingClientRect();
      const R = r.width / 2;
      let dx = e.clientX - (r.left + R);
      let dy = e.clientY - (r.top + R);
      const d = Math.hypot(dx, dy);
      const max = R * 0.62;
      if (d > max) { dx *= max / d; dy *= max / d; }
      knob.style.transform = `translate(${dx}px, ${dy}px)`;
      this.stick.x = dx / max;
      this.stick.y = -dy / max;
    };
    pad.addEventListener('pointerdown', (e) => {
      e.preventDefault();
      e.stopPropagation();
      held = e.pointerId;
      // A mouse dragging the stick is moving the window's mouse too, and that
      // is not a turn of the head; the battle throws it away while this is set.
      this.stickMouse = e.pointerType === 'mouse';
      try { pad.setPointerCapture(e.pointerId); } catch { /* gone already */ }
      put(e);
    });
    pad.addEventListener('pointermove', (e) => { if (e.pointerId === held) { e.preventDefault(); put(e); } });
    const end = (e) => {
      if (e.pointerId !== held) return;
      held = null;
      this.stickMouse = false;
      this.centreStick();
    };
    pad.addEventListener('pointerup', end);
    pad.addEventListener('pointercancel', end);
    pad.addEventListener('lostpointercapture', end);
    // A mouse held down on the stick is not a drag on the sea.
    pad.addEventListener('mousedown', (e) => e.stopPropagation());
  }

  centreStick() {
    if (this.stick) { this.stick.x = 0; this.stick.y = 0; }
    const knob = document.getElementById('human-stick-knob');
    if (knob) knob.style.transform = '';
  }

  /** Which of the lamps on the plan are lit, while it is up. */
  setLampsLit(states) {
    if (this.panel !== 'lamps' || !this.lampKeys) return;
    this.lampKeys.forEach((b, k) => b.classList.toggle('on', !!(states && states[k] && states[k].on)));
  }

  /** Standing behind a searchlight, or not: `lamp` is { name, on } or null. */
  setLampSight(lamp) {
    const el = this.el.lampSight || (this.el.lampSight = document.getElementById('lamp-sight'));
    if (!el) return;
    el.hidden = !lamp;
    if (!lamp) return;
    const name = document.getElementById('lamp-name');
    if (name) name.textContent = lamp.name;
    const sw = document.getElementById('lamp-switch');
    if (sw) {
      setText(sw, lamp.on ? 'Light off' : 'Light on');
      sw.classList.toggle('on', !!lamp.on);
    }
  }

  setGunSight(gun) {
    const el = this.el.gunSight || (this.el.gunSight = document.getElementById('gun-sight'));
    const fire = this.el.sightFire || (this.el.sightFire = document.getElementById('gun-fire'));
    if (!el) return;
    el.hidden = !gun;
    if (fire) fire.hidden = !gun || !!gun.auto;
    if (!gun && this.el.gunRead) this.el.gunRead.textContent = '';
  }

  /**
   * What the sight says: the range she is laid at and whether she can get
   * there at all.
   *
   * Yards, like every other range in the game, because a gunnery officer works
   * in yards. A mounting laid outside its own arc says so and the sight goes
   * red -- a gun on the stops is still a gun, and the man on it has to be able
   * to see that it is on them.
   */
  setGunReading(gun, at, own) {
    const el = this.el.gunSight || (this.el.gunSight = document.getElementById('gun-sight'));
    const read = this.el.gunRead || (this.el.gunRead = document.getElementById('gun-read'));
    if (!el || !gun || !at) return;
    const yards = Math.round((at.range || 0) * 1.0936);
    const beyond = at.range > (gun.range || 0);
    // Whether her own structure is in the way, which the ship works out and
    // the wire reports as the mounting not being laid.
    const masked = beyond || !at.onSea && !gun.auto;
    el.classList.toggle('masked', !!masked);
    const bits = [`${yards.toLocaleString()} yd`];
    // Who she is laid on, when the sight is on a hull rather than on water.
    if (at.name) bits.unshift(at.name.toUpperCase());
    if (gun.auto) bits.push('AUTO');
    else if (own && own.cd && gun.kind === 'main') {
      const cd = own.cd[gun.id ?? gun.index];
      bits.push(cd > 0 ? `RELOAD ${cd.toFixed(1)}` : 'READY');
    } else if (own && own.sd && gun.kind === 'sec') {
      const cd = own.sd[gun.id ?? gun.index];
      bits.push(cd > 0 ? `RELOAD ${cd.toFixed(1)}` : 'READY');
    } else if (own && own.tp && gun.kind === 'torp') {
      const cd = own.tp[gun.id ?? gun.index];
      bits.push(cd > 0 ? `RELOAD ${Math.round(cd)}` : 'READY');
    } else if (own && own.rr && gun.kind === 'rbu') {
      const cd = own.rr[gun.id ?? gun.index];
      bits.push(cd > 0 ? `RELOAD ${Math.round(cd)}` : 'READY');
    }
    if (beyond) bits.push('OUT OF RANGE');
    setText(read, bits.join('   '));
    const fire = this.el.sightFire || (this.el.sightFire = document.getElementById('gun-fire'));
    if (fire && !gun.auto) {
      const i = gun.id ?? gun.index;
      const cd = gun.kind === 'main' ? own?.cd?.[i]
        : gun.kind === 'sec' ? own?.sd?.[i]
          : gun.kind === 'rbu' ? own?.rr?.[i] : own?.tp?.[i];
      fire.classList.toggle('spent', !!(cd > 0) || beyond);
    }
  }

  /**
   * How much of each battery can be laid on where she is aiming.
   *
   * This is the firing arcs made visible. A ship steering straight at her
   * target has half her guns masked by her own bow and the panel says so; put
   * the wheel over and watch the count come up. It is the single most useful
   * thing a gunnery officer knows and there was no way to see it.
   */
  paintArsenal(own) {
    if (!this.armsRows || !this.armsRows.length) return;
    const world = Math.atan2((own.ax ?? own.x) - own.x, (own.az ?? own.z) - own.z);
    const local = wrapAngle(world - own.h);
    let onMain = 0;
    let ofMain = 0;
    for (const entry of this.armsRows) {
      const { w, el } = entry;
      if (entry.gear) { this.paintGear(entry, own); continue; }
      if (w.missile) {
        const left = own.mq ? own.mq[w.slot] : w.barrels;
        if (el) {
          // A VLS is loaded as her captain chose, so its rows read what is
          // in the cells, not what the datasheet sails with.
          el.textContent = left > 0 ? (w.vls ? `${left} in her cells` : `${left} of ${w.barrels} aboard`)
            : w.vls ? 'None in her cells' : 'All expended';
          el.classList.toggle('masked', left === 0);
          el.classList.toggle('part', !w.vls && left > 0 && left < w.barrels);
        }
        continue;
      }
      if (!w.specs) continue;
      // The depth charge gear does not bear on anything: it is worked, not
      // laid, and its row reads what is loaded and what the sonar has.
      if (w.charges) { this.paintCharges(entry, own); continue; }
      if (w.kaiten) { this.paintKaiten(entry, own); continue; }
      if (w.shell) {
        entry.shellOwn = w.shell === 'main' ? own.st : (own.ss || own.st);
        this.paintShell(entry, entry.shellOwn);
      }
      if (!el) continue;
      let on = 0;
      for (const m of w.specs) {
        // A tube fixed on her deck bears on whatever its homing fish can be
        // fired at (see fireTorpedoes), and is clear of her as it is mounted.
        if (m.fixed) {
          if (Math.abs(angleDelta(m.angle, local)) <= (m.fire ?? 0.35)) on += m.guns || 1;
          continue;
        }
        if (Math.abs(angleDelta(m.angle, local)) > m.arc) continue;
        // A bank of tubes trained down her own forecastle bears on nothing.
        if (w.hull && !torpedoClear(w.hull, m, local)) continue;
        // Nor does a turret laid across her own bridge, however far round it
        // trains.
        if (layFloor(m.mask, local) === Infinity) continue;
        on += m.guns || 1;
      }
      if (w.band === 'Main battery') { onMain = on; ofMain = w.barrels; }
      el.textContent = on === w.barrels
        ? 'All bearing'
        : on === 0 ? 'Masked — cannot bear' : `${on} of ${w.barrels} bearing`;
      el.classList.toggle('masked', on === 0);
      el.classList.toggle('part', on > 0 && on < w.barrels);
    }
    this.el.connSub.textContent = ofMain
      ? `${onMain} of ${ofMain} bearing` : '';
  }

  /** The air group, or the damage control parties. */
  buildActionPanel(which) {
    const cls = this.shown;
    // A carrier sends a strike; a cruiser shoots a scout off a catapult, and
    // calling that a strike oversells four Kingfishers considerably.
    const air = cls.planes && cls.planes.group ? 'Launch strike' : 'Launch scout';
    // And under the strike key, on a carrier, the one that has her air officer
    // fly them off himself as each strike is ranged.
    const list = which === 'air'
      ? [{ k: 'air', label: air },
        ...(cls.planes && cls.planes.group ? [{ k: 'auto', label: 'Auto launch' }] : []),
        { k: 'plane', label: 'Pilot view' }]
      : [{ k: 'repair', label: 'Damage control' },
        ...(cls.smokeCharges ? [{ k: 'smoke', label: 'Make smoke' }] : []),
        // Into harbour, where there is one: alongside, the dockyard makes
        // good her damage.
        ...(this.world?.works?.cities?.some((c) => c.kind === 'harbor') ? [{ k: 'dock', label: 'Dock (K)' }] : [])];
    for (const a of list) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'conn-act';
      b.innerHTML = `<span>${a.label}</span><b></b>`;
      b.onclick = () => this.connFn?.(a.k);
      this.el.connBody.appendChild(b);
      this.acts[a.k] = b;
    }
    if (which !== 'air') this.buildParties();
  }

  /**
   * Her damage control parties, under the call-away: one row each, with the
   * job it has been given on a key that changes it, and under that what it
   * is actually doing.
   */
  buildParties() {
    const n = partyCount(this.shown);
    const band = document.createElement('div');
    band.className = 'arms-band';
    setText(band, 'DAMAGE CONTROL PARTIES');
    this.el.connBody.appendChild(band);
    this.partyRows = [];
    for (let i = 0; i < n; i++) {
      const row = document.createElement('div');
      row.className = 'party-row';
      row.innerHTML = `<div class="party-head"><span class="party-name">No. ${i + 1} party</span>`
        + '<button type="button" class="party-job">STAND BY</button></div>'
        + '<div class="party-on">Unoccupied</div>';
      const key = row.querySelector('.party-job');
      key.onclick = () => {
        const now = this.partyJobs?.[i] ?? null;
        const at = PARTY_CYCLE.indexOf(now === 'auto' ? null : now);
        const job = PARTY_CYCLE[(at + 1) % PARTY_CYCLE.length];
        // Said on the key at once; the battle confirms it a moment later.
        (this.partyJobs || (this.partyJobs = []))[i] = job;
        this.partyHold = (this.partyHold || []);
        this.partyHold[i] = performance.now() + 900;
        setText(key, PARTY_KEY[job || '']);
        this.connFn?.('party', { i, job });
      };
      this.el.connBody.appendChild(row);
      this.partyRows.push({ row, key, on: row.querySelector('.party-on') });
    }
  }

  /** What a party is doing, in words, off what the wire says it is on. */
  partyDoing(on) {
    if (!on) return 'Unoccupied';
    const [what, a, b] = on.split(':');
    const name = (k) => (SECTIONS.find((q) => q.k === k)?.name || k).toLowerCase();
    if (what === 'pump') return `Pumping out the ${name(a)}`;
    if (what === 'trim') return `Counter-flooding -- ${name(a)}`;
    if (what === 'fire') return `Fighting a fire -- ${name(a)}`;
    if (what === 'hole') return `Patching holes -- ${name(a)}`;
    if (what === 'hull') return `Repairing the ${name(a)}`;
    if (what === 'engine') return 'Repairing the engines';
    if (what === 'steering') return 'Repairing the steering gear';
    if (what === 'gear') return `Repairing the ${{ radar: 'radar', sonar: 'sonar' }[a] || 'spotting tops'}`;
    if (what === 'gun') {
      const i = Number(b);
      if (a === 'main') {
        const t = this.shown?.turrets?.[i];
        return `Repairing ${t && t.name ? `${t.name} turret` : `turret ${i + 1}`}`;
      }
      return `Repairing secondary mount ${i + 1}`;
    }
    return 'Unoccupied';
  }

  /** The party rows, off the snapshot. */
  paintParties(own) {
    if (!this.partyRows || !own.pa) return;
    this.partyJobs = this.partyJobs || [];
    const now = performance.now();
    this.partyRows.forEach((r, i) => {
      const p = own.pa[i];
      if (!p) return;
      const held = this.partyHold && this.partyHold[i] > now;
      if (!held) {
        this.partyJobs[i] = p[0] || null;
        setText(r.key, PARTY_KEY[p[0] || '']);
      }
      r.key.classList.toggle('on', !!(held ? this.partyJobs[i] : p[0]));
      const text = this.partyDoing(p[1]);
      if (r.on.textContent !== text) r.on.textContent = text;
      r.on.classList.toggle('idle', !p[1]);
    });
  }

  /**
   * A range, in yards.
   *
   * Every distance in the game is in yards, because that is the unit the guns
   * are laid in, the unit the rangefinders read in and the unit written on the
   * chart scale -- and a readout that says 11.5 km beside a plot whose bar says
   * 2,200 yd is two different ships in the same battle.
   *
   * Rounded the way a range is called: to the nearest ten close in, and to the
   * nearest fifty once it is a gunnery range, because nobody calls a range to
   * the yard at twelve thousand.
   */
  formatRange(m) {
    const yd = m * M_TO_YARDS;
    const step = yd < 1000 ? 10 : 50;
    return `${(Math.round(yd / step) * step).toLocaleString('en-US')} yd`;
  }

  /**
   * What the bridge you are standing on is shooting at.
   *
   * Her name, and under it how far she is from your own hull and how fast she
   * is going. The range is yours rather than the spectated ship's on purpose:
   * the plot in the corner is your chart table and the mark in the middle of
   * it is you, and this is that same range written out.
   *
   * Her speed is only there when your side can actually see her. A ship
   * nobody has sighted is a mark on the plot with a position and a heading,
   * and guessing at her speed off two of those would be inventing it.
   */
  /**
   * The shell camera key, beside the target plate.
   *
   * Shown only when the ship being watched has something in the air to
   * follow: a key that does nothing when it is pressed is worse than no key.
   * `on` lights it while the camera is riding a round.
   */
  setShellCam(available, on) {
    // The bridge's key, and the pilot's. They do the same thing and are in two
    // places because the bridge's keys are not on screen while he is flying.
    const el = this.el.shellCam;
    if (el) {
      el.hidden = !available;
      el.classList.toggle('on', !!on);
    }
    const fly = this.el.flyBombCam;
    if (fly) {
      fly.hidden = !available;
      fly.classList.toggle('on', !!on);
    }
  }

  /** What the shell key does when it is pressed. */
  bindShellCam(fn) {
    if (this.el.shellCam) this.el.shellCam.onclick = () => fn();
  }

  /**
   * The speed key, beside the shell key: how many times faster than life the
   * battle is running. Lit whenever it is running fast.
   */
  setTimeWarp(scale) {
    const el = this.el.timeWarp;
    if (!el) return;
    const fast = scale >= 1 ? scale : 1;
    if (this.el.timeWarpN) this.el.timeWarpN.textContent = `${fast}\u00d7`;
    el.classList.toggle('on', scale > 1);
    el.title = scale > 1 ? `Running at ${scale}\u00d7 speed` : 'Speed up time';
    // The slow key shows the slow motion, and one when there is none.
    const slow = this.el.timeSlow;
    if (slow) {
      const k = scale < 1 ? scale : 1;
      if (this.el.timeSlowN) this.el.timeSlowN.textContent = `${k}\u00d7`;
      slow.classList.toggle('on', scale < 1);
      slow.title = scale < 1 ? `Slow motion: ${scale}\u00d7 speed` : 'Slow motion';
    }
  }

  /** What the speed key does when it is pressed. */
  bindTimeWarp(fn) {
    if (this.el.timeWarp) this.el.timeWarp.onclick = () => fn();
  }

  /** What the slow key does when it is pressed. */
  bindTimeSlow(fn) {
    if (this.el.timeSlow) this.el.timeSlow.onclick = () => fn();
  }

  /**
   * The AI Control key: shown only where it can be used (a battle of his own),
   * and showing which of its three settings the battle is on -- 'on', 'ships'
   * (off for the ships only) or 'all' (off completely).
   */
  setAiControl(mode, shown = true) {
    const el = this.el.aiCtl;
    if (!el) return;
    const m = mode === 'ships' || mode === 'all' ? mode : 'on';
    el.hidden = !shown;
    el.setAttribute('aria-pressed', m === 'on' ? 'true' : 'false');
    el.dataset.mode = m;
    el.setAttribute('aria-label', m === 'on' ? 'AI Control: on'
      : m === 'ships' ? 'AI Control: off for ships' : 'AI Control: off completely');
    el.title = m === 'on' ? 'AI Control is on. Press to turn it off for the ships'
      : m === 'ships' ? 'AI Control is off for the ships: they go only where you send them. Press to turn it off completely'
        : 'AI Control is off completely: nothing acts unless you order it. Press to turn it back on';
    if (this.el.aiCtlS) this.el.aiCtlS.innerHTML = m === 'on' ? 'ON' : m === 'ships' ? 'SHIPS<br>OFF' : 'ALL<br>OFF';
  }

  /** What the AI Control key does when it is pressed. */
  bindAiControl(fn) {
    if (this.el.aiCtl) this.el.aiCtl.onclick = () => fn();
  }

  setTarget(t) {
    const el = this.el.targetPlate;
    if (!el) return;
    el.classList.toggle('idle', !t);
    setText(this.el.targetName, t ? t.name : 'NO TARGET');
    if (!t) { setText(this.el.targetLine, ''); return; }
    const kn = t.speed === null ? null : `${t.speed.toFixed(0)} KN`;
    setText(this.el.targetLine, kn
      ? `${this.formatRange(t.range)} · ${kn}`
      : this.formatRange(t.range));
  }

  update(own, snap) {
    if (!this.built || !own) return;
    const cls = this.shown;

    setText(this.el.ownName, `${own.n || ''} · ${cls.name} (${cls.type})`);
    // Her condition, in a line: how many holes are in her and how much of her
    // is open. Where they are is on the board, drawn on the ship.
    this.paintCondition(own.sec);
    this.paintIntegrity(own);

    const chips = [];
    if (own.f) chips.push(`<span class="status-chip fire">FIRE ×${own.f}</span>`);
    if (own.fl) chips.push(`<span class="status-chip flood">FLOODING ×${own.fl}</span>`);
    if (own.eng) chips.push('<span class="status-chip engine">ENGINE</span>');
    if (own.str) chips.push('<span class="status-chip steering">STEERING</span>');
    // Her radar set or her spotting tops out of action.
    if (own.fc) {
      if (own.fc[0] >= 0 && (own.fc[1] > 0 || own.fc[0] >= 30)) chips.push('<span class="status-chip engine">RADAR</span>');
      if (own.fc[2] >= 0 && (own.fc[3] > 0 || own.fc[2] >= 30)) chips.push('<span class="status-chip engine">SPOTTING</span>');
    }
    if (own.sn && (own.sn[1] > 0 || own.sn[0] >= 30)) chips.push('<span class="status-chip engine">SONAR</span>');
    setHtml(this.el.status, chips.join(''));

    this.lastOwn = own;
    // Kept for the arsenal's radar row, which names the ship its solution is on.
    this.lastSnap = snap;
    this.paintKeys(own);
    if (this.panel) this.paintPanel(own);

    if (snap) {
      // Time in action, counting up. It used to count down to a hooter that
      // ended the battle on points; there is no hooter and there are no
      // points, so what a clock is for now is telling you how long you have
      // been at it.
      const t = Math.max(0, snap.time);
      setText(this.el.timer, `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`);
    }
  }

  ribbon(text, cls = '') {
    const el = document.createElement('div');
    el.className = `ribbon ${cls}`;
    setText(el, text);
    this.el.ribbons.appendChild(el);
    setTimeout(() => el.remove(), 2400);
    while (this.el.ribbons.children.length > 7) this.el.ribbons.firstChild.remove();
  }

  // The big red words across the screen are gone from the game: what happens
  // is seen on the ship, the plot and the ribbons. The game still says what it
  // would have announced, to anything listening (the checks do), and draws
  // nothing.
  alert(_text) {}

  kill(killerName, killerTeam, victimName, victimTeam) {
    const el = document.createElement('div');
    el.className = 'kill-row';
    el.innerHTML = `<span class="k${killerTeam === this.team ? 0 : 1}">${killerName}</span>
      <span class="muted"> sank </span>
      <span class="k${victimTeam === this.team ? 0 : 1}">${victimName}</span>`;
    this.el.killfeed.appendChild(el);
    setTimeout(() => el.remove(), 9000);
    while (this.el.killfeed.children.length > 6) this.el.killfeed.firstChild.remove();
  }

  showScoreboard(roster, ownId, show) {
    this.el.scoreboard.classList.toggle('show', show);
    if (!show || !roster) return;
    const rows = roster
      .slice()
      .sort((a, b) => a.team - b.team || b.dmg - a.dmg)
      .map((r) => `<tr class="t${r.team === this.team ? 0 : 1}${r.alive ? '' : ' dead'}${r.id === ownId ? ' you' : ''}">
        <td>${r.type}</td><td>${r.name}${r.bot ? ' <span class="muted">AI</span>' : ''}</td>
        <td>${SHIP_CLASSES[r.cls].name}</td><td>${r.kills} kills</td>
        <td>${r.dmg.toLocaleString()} dmg</td><td>${r.hits} hits</td><td>${r.cits} cit</td></tr>`)
      .join('');
    this.el.scoreTable.innerHTML =
      `<tr><th></th><th>Captain</th><th>Ship</th><th></th><th></th><th></th><th></th></tr>${rows}`;
  }

  setSunk(sunk) { this.el.sink.classList.toggle('show', sunk); }

  toggleMap(big) { this.el.plotTable.hidden = !big; }

  /**
   * The plot: own ship, contacts, torpedo tracks, capture zones, islands.
   *
   * Drawn into every plot that is on screen -- the corner one always, the chart
   * table when it is up -- from the one call, so the two can never disagree.
   */
  drawMinimap(own, ships, snap) {
    for (const plot of this.plots) {
      if (plot.cv.offsetParent === null && plot.cv !== this.el.minimap) { plot.marks = []; continue; }
      this.paintPlot(plot, own, ships, snap);
    }
  }

  /**
   * The pins our own batteries have put in the chart.
   *
   * A mortar is laid on a point, not a ship, and that point is drawn: the pin
   * where the bomb is going, a dashed leg back to the ship it was plotted on
   * when its crew put it there -- which is the lead they are giving her -- and
   * a ring where the last bomb is still in the air, counting down to when it
   * comes down. The pin of the battery the player has in hand is his own and
   * is drawn in the chart's yellow; it is the one mark a double tap takes out.
   * Our own side only: the snapshot carries nobody else's.
   */
  paintPins(ctx, marks, snap, ships, toX, toY, k, size) {
    const MODE = { s: 'STILL', m: 'LEAD', t: 'TURN', h: '' };
    for (const g of (snap && snap.batteries) || []) {
      if (g.tm !== this.team || !g.al) continue;
      const mine = this.commandBat === g.i;
      if (g.st) {
        const sx = toX(g.st[0]), sy = toY(g.st[1]);
        ctx.save();
        ctx.strokeStyle = 'rgba(240,166,64,0.8)';
        ctx.lineWidth = 1.2;
        ctx.setLineDash([2 * k, 2 * k]);
        ctx.beginPath();
        ctx.arc(sx, sy, 9 * k, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);
        if (size > 200) {
          ctx.fillStyle = 'rgba(240,166,64,0.95)';
          ctx.font = `${Math.round(8.5 * k)}px ui-monospace, monospace`;
          ctx.textAlign = 'left';
          ctx.textBaseline = 'middle';
          ctx.fillText(`${Math.ceil(g.st[2])}s`, sx + 11 * k, sy);
        }
        ctx.restore();
      }
      if (!g.pn) continue;
      const [x0, z0, m, tid] = g.pn;
      const x = toX(x0), y = toY(z0);
      const tint = mine ? '#e6cf9c' : '#f0a640';
      ctx.save();
      // The leg the crew are leading her by.
      if (tid) {
        const t = ships.find((q) => q.i === tid) || ((snap && snap.contacts) || []).find((q) => q.i === tid);
        if (t) {
          ctx.strokeStyle = 'rgba(240,166,64,0.6)';
          ctx.lineWidth = 1.1;
          ctx.setLineDash([3 * k, 3 * k]);
          ctx.beginPath();
          ctx.moveTo(toX(t.x), toY(t.z));
          ctx.lineTo(x, y);
          ctx.stroke();
          ctx.setLineDash([]);
        }
      }
      // A map pin: a head on a point, the point on the spot.
      const r = 4.2 * k;
      const hy = y - 9 * k;
      ctx.fillStyle = tint;
      ctx.strokeStyle = 'rgba(8,24,42,0.9)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x - r * 0.8, hy + r * 0.5);
      ctx.arc(x, hy, r, Math.PI * 0.8, Math.PI * 0.2);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = 'rgba(8,24,42,0.9)';
      ctx.beginPath();
      ctx.arc(x, hy, r * 0.38, 0, Math.PI * 2);
      ctx.fill();
      if (MODE[m] && size > 200) {
        ctx.fillStyle = tint;
        ctx.font = `${Math.round(8 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(MODE[m], x + 7 * k, hy);
      }
      ctx.restore();
      if (mine) marks.push({ kind: 'pin', id: g.i, x, y: hy, name: 'Pin', team: g.tm });
    }
  }

  /**
   * The towns and the sea walls, as the plot knows them: each town its block
   * of streets, shaded by how much of it is still standing, and each wall its
   * line along the shore, a section at a time -- grey and solid where it is
   * sound, going over to red as it is knocked about, and broken where it has
   * been breached. Each of them is a mark, so a tap on one watches it (and a
   * tap on one at the guns of a battery lays them on it).
   */
  paintWorks(ctx, marks, toX, toY, k, size, snap) {
    const world = this.world;
    if (!world?.works) return;
    const list = worksTargets(world, snap ? snap.time || 0 : 0);
    const label = size > 200;
    for (const c of world.works.cities || []) {
      const t = list.find((q) => q.id === townTargetId(c.index ?? 0));
      const corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => cityToWorld(c, (a * c.W) / 2, (b * c.D) / 2));
      const left = t ? t.left : 1;
      ctx.save();
      ctx.beginPath();
      corners.forEach((p, i) => (i ? ctx.lineTo(toX(p.x), toY(p.z)) : ctx.moveTo(toX(p.x), toY(p.z))));
      ctx.closePath();
      ctx.fillStyle = `rgba(${Math.round(120 + 80 * left)},${Math.round(80 + 105 * left)},${Math.round(70 + 80 * left)},0.45)`;
      ctx.fill();
      ctx.strokeStyle = t && !t.alive ? 'rgba(140,140,140,0.8)' : 'rgba(230,207,156,0.9)';
      ctx.lineWidth = 1.2;
      ctx.setLineDash([3 * k, 2 * k]);
      ctx.stroke();
      ctx.setLineDash([]);
      const x = toX(c.x), y = toY(c.z);
      // A little block of houses, so it reads as a town at any zoom.
      ctx.fillStyle = 'rgba(230,207,156,0.95)';
      const r = 3.2 * k;
      ctx.fillRect(x - r * 1.5, y - r * 0.2, r, r * 1.2);
      ctx.fillRect(x - r * 0.3, y - r, r * 1.1, r * 2);
      ctx.fillRect(x + r * 0.95, y - r * 0.5, r * 0.9, r * 1.5);
      if (label && t) {
        ctx.font = `${Math.round(8.5 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        ctx.fillText(`${t.name.toUpperCase()} ${Math.round(left * 100)}%`, x, y + r * 1.6);
      }
      ctx.restore();
      if (t) marks.push({ kind: 'town', id: t.id, x, y, name: t.name, team: -1 });
    }
    (world.works.walls || []).forEach((run, ri) => {
      const n = wallSections(run);
      ctx.save();
      ctx.lineCap = 'round';
      ctx.lineWidth = Math.max(2.2, 3 * k);
      for (let s = 0; s < n; s++) {
        const d = wallDamage(world, ri, s);
        const [k0, k1] = sectionSpan(run, s);
        if (d >= 1) {
          ctx.strokeStyle = 'rgba(226,86,79,0.55)';
          ctx.setLineDash([1.5 * k, 3 * k]);
        } else {
          ctx.strokeStyle = `rgba(${Math.round(190 + 50 * d)},${Math.round(190 - 120 * d)},${Math.round(180 - 120 * d)},0.95)`;
          ctx.setLineDash([]);
        }
        ctx.beginPath();
        for (let q = k0; q <= k1; q++) {
          const px = toX(run.pts[q][0]), py = toY(run.pts[q][1]);
          if (q === k0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.stroke();
      }
      ctx.restore();
      const t = list.find((q) => q.id === wallTargetId(ri));
      const mid = run.pts[Math.floor(run.pts.length / 2)];
      const x = toX(mid[0]), y = toY(mid[1]);
      if (label && t) {
        ctx.save();
        ctx.fillStyle = 'rgba(210,210,200,0.95)';
        ctx.font = `${Math.round(8 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText(`${t.name.toUpperCase()} ${Math.round(t.left * 100)}%`, x, y - 4 * k);
        ctx.restore();
      }
      if (t) {
        marks.push({ kind: 'wall', id: t.id, x, y, name: t.name, team: -1 });
        // And the ends, so the whole length of a long wall can be picked.
        for (const q of [run.pts[0], run.pts[run.pts.length - 1]]) {
          marks.push({ kind: 'wall', id: t.id, x: toX(q[0]), y: toY(q[1]), name: t.name, team: -1 });
        }
      }
    });
  }

  /** What the plot draws under everything that moves. See paintPlot. */
  paintChart(ctx, store, size, toX, toY, H, scale) {
    ctx.setTransform(store / size, 0, 0, store / size, 0, 0);
    ctx.clearRect(0, 0, size, size);
    // The same sheet as the deployment chart, in the slate of a plotting
    // table's sea (see CHART in worldmap.js), kept deep so the plots on it read.
    ctx.fillStyle = 'rgba(40, 62, 68, 0.86)';
    ctx.fillRect(0, 0, size, size);
    chartGrain(ctx, 0, 0, size, size, 0.4);

    // The grid is laid on the battlefield, not on the canvas, so it stays put
    // under the chart when it is panned and gives a captain something to judge
    // a range by when he has zoomed in.
    ctx.strokeStyle = 'rgba(214, 192, 140, 0.18)';
    ctx.lineWidth = 1;
    const step = (H * 2) / 8;
    for (let i = -8; i <= 8; i++) {
      const w = i * step;
      const px = toX(w); const py = toY(w);
      if (px >= 0 && px <= size) { ctx.beginPath(); ctx.moveTo(px, 0); ctx.lineTo(px, size); ctx.stroke(); }
      if (py >= 0 && py <= size) { ctx.beginPath(); ctx.moveTo(0, py); ctx.lineTo(size, py); ctx.stroke(); }
    }
    // The border of the battlefield: past it there is nothing to fight over,
    // and when the chart is zoomed in it is the only thing that says so.
    ctx.strokeStyle = 'rgba(214, 192, 140, 0.5)';
    ctx.strokeRect(Math.min(toX(-H), toX(H)), toY(H), H * 2 * scale, H * 2 * scale);

    // The islands, in the shape the hulls run aground on rather than as the
    // circles they used to be plotted as.
    ctx.fillStyle = 'rgba(179, 159, 114, 0.95)';
    for (const isle of this.world.islands) {
      const ring = islandRing(isle);
      ctx.beginPath();
      ring.forEach(([x, z], i) => {
        if (i === 0) ctx.moveTo(toX(x), toY(z)); else ctx.lineTo(toX(x), toY(z));
      });
      ctx.closePath();
      ctx.fill();
    }
    // The real coastline, the shape the chart drew it: a captain looking at
    // the plot has to see the same headland the lookouts do. Filled even-odd
    // in one path, so a lake or an inland sea comes out as the water it is.
    const land = this.world.land || [];
    if (land.length) {
      ctx.beginPath();
      for (const ring of land) {
        if (ring.length < 3) continue;
        ctx.moveTo(toX(ring[0][0]), toY(ring[0][1]));
        for (let i = 1; i < ring.length; i++) ctx.lineTo(toX(ring[i][0]), toY(ring[i][1]));
        ctx.closePath();
      }
      ctx.fill('evenodd');
      // Its coast inked in, as the chart's is.
      ctx.strokeStyle = 'rgba(46, 34, 20, 0.9)';
      ctx.lineWidth = 1;
      ctx.stroke();
    }
  }

  paintPlot(plot, own, ships, snap) {
    const ctx = plot.ctx;
    // The plot is drawn in the pixels it is actually shown at.
    //
    // It used to be a fixed three-hundred-and-twenty-pixel canvas squeezed into
    // whatever box the stylesheet gave it, which on a phone is about a hundred:
    // a destroyer's counter came out at two pixels across and a gun ashore at
    // two and a half, which is to say invisible. Sizing the backing store to
    // the box -- times the screen's own pixel ratio, so it stays sharp -- means
    // a mark drawn six pixels wide is six pixels wide on the glass.
    const cv = plot.cv;
    const dpr = Math.min(2.5, window.devicePixelRatio || 1);
    const size = Math.max(64, Math.round(cv.clientWidth || 240));
    const store = Math.round(size * dpr);
    if (cv.width !== store || cv.height !== store) { cv.width = store; cv.height = store; }
    ctx.setTransform(store / size, 0, 0, store / size, 0, 0);
    // And the marks come down a little on a small plot, so a division in line
    // abreast is still four counters rather than one blob.
    const k = clamp(size / 240, 0.7, 1.15);
    const H = this.world?.half || MAP_HALF;
    const view = plot.view;
    const scale = (size / (H * 2)) * view.zoom;
    // The sea as it looks from overhead: north up, and world -x to the right
    // (see CHART_X). Drawn with +x to the right it was the battle in a mirror,
    // every contact on the wrong side of her.
    const toX = (x) => size / 2 + CHART_X * (x - view.x) * scale;
    const toY = (z) => size / 2 - (z - view.z) * scale;

    // The sea, the grid, the border and the land do not move unless the plot
    // does, and the coast of a real place is thousands of points: they are
    // drawn once into a layer of their own and laid down each frame, and
    // drawn again only when the plot is sized, panned or zoomed.
    const key = `${store}|${size}|${view.x}|${view.z}|${view.zoom}|${H}`;
    if (!plot.base || plot.baseKey !== key || plot.baseWorld !== this.world) {
      const base = plot.base || (plot.base = document.createElement('canvas'));
      base.width = store; base.height = store;
      this.paintChart(base.getContext('2d'), store, size, toX, toY, H, scale);
      plot.baseKey = key;
      plot.baseWorld = this.world;
    }
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, store, store);
    ctx.drawImage(plot.base, 0, 0);
    ctx.setTransform(store / size, 0, 0, store / size, 0, 0);

    const marks = [];
    plot.marks = marks;
    if (snap) {
      ctx.strokeStyle = 'rgba(226,233,242,0.8)';
      ctx.lineWidth = 1.4;
      for (const tp of snap.torps) {
        ctx.beginPath();
        ctx.moveTo(toX(tp.x), toY(tp.z));
        ctx.lineTo(toX(tp.x + Math.sin(tp.h) * 380), toY(tp.z + Math.cos(tp.h) * 380));
        ctx.stroke();
        // And each one can be picked off the plot and followed, whoever's it is.
        if (!tp.a) marks.push({ kind: 'torp', id: tp.i, x: toX(tp.x), y: toY(tp.z), name: 'Torpedo', team: tp.tm });
      }
    }
    this.selfId = own ? own.i : 0;

    // The town and the sea walls, under everything else that is on the plot.
    this.paintWorks(ctx, marks, toX, toY, k, size, snap);

    // The guns ashore, plotted as the fixed marks they are: a square, because
    // nothing on this plot that moves is drawn as one.
    for (const g of (snap && snap.batteries) || []) {
      const x = toX(g.x), y = toY(g.z);
      const r = 4.6 * k;
      ctx.fillStyle = !g.al ? 'rgba(120,120,120,0.7)'
        : g.tm === this.team ? '#6fd3a0' : '#e2564f';
      ctx.fillRect(x - r, y - r, r * 2, r * 2);
      // A hollow surround, so a battery reads as a battery at a glance and is
      // a big enough thing to put a finger on.
      ctx.strokeStyle = ctx.fillStyle;
      ctx.lineWidth = 1;
      ctx.strokeRect(x - r * 1.9, y - r * 1.9, r * 3.8, r * 3.8);
      if (g.al) {
        // Which way it is laid, so a captain can see what he must not cross.
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x + CHART_X * Math.sin(g.h + g.a) * 14 * k, y - Math.cos(g.h + g.a) * 14 * k);
        ctx.stroke();
      }
      marks.push({ kind: 'battery', id: g.i, x, y, name: BATTERIES[g.b]?.name || 'Battery', team: g.tm, ot: g.ot });
    }

    // The barracks, and the men out of them: a dot a man, in his side's
    // colour, and the man in hand in the chart's yellow. Our own squads'
    // orders as a faint line to where they are going -- marked where it was
    // Opus that gave them.
    for (const [id, tm, bx, bz, , alive] of (snap && snap.bk) || []) {
      const x = toX(bx), y = toY(bz);
      const r = 5 * k;
      ctx.fillStyle = !alive ? 'rgba(120,120,120,0.7)' : tm === this.team ? '#6fd3a0' : '#e2564f';
      ctx.beginPath();
      ctx.arc(x, y + r * 0.4, r, Math.PI, 0);
      ctx.closePath();
      ctx.fill();
      marks.push({ kind: 'barracks', id, x, y, name: 'Barracks', team: tm });
    }
    if (snap && snap.sq && snap.sd) {
      const at = new Map();
      for (const s of snap.sd) {
        if (s[1] !== this.team) continue;
        const a = at.get(s[14]) || { x: 0, z: 0, n: 0 };
        a.x += s[2]; a.z += s[3]; a.n++;
        at.set(s[14], a);
      }
      for (const [id, , ox, oz, opus] of snap.sq.sq || []) {
        const a = at.get(id);
        if (!a || !a.n) continue;
        ctx.save();
        ctx.strokeStyle = opus ? 'rgba(214,166,255,0.55)' : 'rgba(111,211,160,0.3)';
        ctx.lineWidth = 1;
        ctx.setLineDash([2 * k, 3 * k]);
        ctx.beginPath();
        ctx.moveTo(toX(a.x / a.n), toY(a.z / a.n));
        ctx.lineTo(toX(ox), toY(oz));
        ctx.stroke();
        ctx.restore();
      }
    }
    for (const s of (snap && snap.sd) || []) {
      const x = toX(s[2]), y = toY(s[3]);
      const mine = this.commandSol === s[0];
      ctx.fillStyle = mine ? '#e6cf9c' : s[1] === this.team ? '#6fd3a0' : '#e2564f';
      const r = (mine ? 2.6 : 1.5) * k;
      ctx.fillRect(x - r, y - r, r * 2, r * 2);
      marks.push({ kind: 'soldier', id: s[0], x, y, name: 'Rifleman', team: s[1] });
    }

    // Everything afloat, wherever it is. A hull the lookouts have sighted is a
    // filled counter; one the plot knows about but nobody has eyes on is drawn
    // hollow, so a captain can still tell a report from a sighting -- but both
    // are on the plot, at any range, which is what a plot is for.
    const afloat = [
      ...ships.map((s) => ({ s, seen: true })),
      ...((snap && snap.contacts) || []).map((s) => ({ s, seen: false })),
    ];
    for (const { s, seen } of afloat) {
      const self = own && s.i === own.i;
      const tint = self ? '#e6cf9c' : s.tm === this.team ? '#6fd3a0' : '#e2564f';
      const x = toX(s.x), y = toY(s.z);
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(CHART_X * s.h);
      ctx.beginPath();
      ctx.moveTo(0, -7 * k); ctx.lineTo(4 * k, 5.6 * k); ctx.lineTo(-4 * k, 5.6 * k);
      ctx.closePath();
      if (seen) {
        ctx.fillStyle = tint;
        ctx.fill();
        // An outline in the sea's own colour, so two hulls in company still
        // read as two: a solid counter loses its neighbour on a plot this small.
        ctx.strokeStyle = 'rgba(8,24,42,0.85)';
        ctx.lineWidth = 1;
      } else {
        ctx.strokeStyle = tint;
        ctx.lineWidth = 1.5;
      }
      ctx.stroke();
      ctx.restore();
      if (self) {
        // Firing arc of the main battery, so you can see what will bear.
        ctx.strokeStyle = 'rgba(230,207,156,0.35)';
        ctx.beginPath();
        ctx.arc(x, y, this.cls.gun.range * scale, 0, Math.PI * 2);
        ctx.stroke();
      }
      // The course she has been given, drawn from her to the point on the
      // chart it was laid off at. An order you cannot see is an order you
      // cannot tell you have given.
      if (s.wx !== undefined && s.wz !== undefined) {
        const wx = toX(s.wx), wy = toY(s.wz);
        const chosen = s.i === this.selected;
        ctx.save();
        ctx.strokeStyle = chosen ? 'rgba(230,207,156,0.9)' : 'rgba(111,211,160,0.45)';
        ctx.lineWidth = chosen ? 1.8 : 1.2;
        ctx.setLineDash([5 * k, 4 * k]);
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(wx, wy);
        ctx.stroke();
        // The head, laid on the bearing of the leg it ends.
        ctx.setLineDash([]);
        const a = Math.atan2(wy - y, wx - x);
        const h = 7 * k;
        ctx.beginPath();
        ctx.moveTo(wx, wy);
        ctx.lineTo(wx - Math.cos(a - 0.42) * h, wy - Math.sin(a - 0.42) * h);
        ctx.moveTo(wx, wy);
        ctx.lineTo(wx - Math.cos(a + 0.42) * h, wy - Math.sin(a + 0.42) * h);
        ctx.stroke();
        ctx.restore();
      }
      // Her fleet, beside her, so a captain can see which ships go together.
      // The enemy's fleets too, in red, once any have been formed.
      if (s.fg) {
        ctx.fillStyle = s.tm === this.team ? '#6fd3a0' : '#e0786a';
        ctx.font = `${Math.round(9 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(`F${s.fg}`, x + 8 * k, y + 8 * k);
      }
      // Picked to go into a fleet: a broken ring, in the chart's own yellow.
      if (this.groupPick && this.groupPick.kind === 'ship' && this.groupPick.ids.includes(s.i)) {
        ctx.save();
        ctx.strokeStyle = '#e6cf9c';
        ctx.lineWidth = 1.8;
        ctx.setLineDash([3 * k, 3 * k]);
        ctx.beginPath();
        ctx.arc(x, y, 15 * k, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      }
      // And a ring round the ship the chart is currently conning.
      if (s.i === this.selected) {
        ctx.strokeStyle = '#e6cf9c';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(x, y, 11 * k, 0, Math.PI * 2);
        ctx.stroke();
      }
      marks.push({ kind: 'ship', id: s.i, x, y, name: s.n || 'Contact', team: s.tm, ot: s.ot });
    }

    this.paintPins(ctx, marks, snap, ships, toX, toY, k, size);

    // Aircraft, both sides. A squadron is over the map for a minute or two and
    // decides an action while it is there, so it belongs on the plot as much as
    // anything that floats -- and it can be watched, which is the only way to
    // see a strike go in from anywhere but underneath it.
    for (const pl of (snap && snap.planes) || []) {
      const x = toX(pl.x), y = toY(pl.z);
      // The one being flown is picked out in the same yellow the camera's own
      // mark uses: a pilot reads this chart to find out where he is, and a
      // green wing among a dozen green wings does not tell him.
      const mine = this.flying && pl.i === this.flying;
      ctx.strokeStyle = mine ? '#e6cf9c' : pl.tm === this.team ? '#6fd3a0' : '#e2564f';
      ctx.lineWidth = mine ? 2.2 : 1.6;
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(CHART_X * pl.h);
      // A swept pair of wings: unmistakably not a hull, at four pixels.
      ctx.beginPath();
      ctx.moveTo(-6.5 * k, 3.8 * k); ctx.lineTo(0, -5 * k); ctx.lineTo(6.5 * k, 3.8 * k);
      ctx.stroke();
      if (mine) {
        ctx.beginPath();
        ctx.arc(0, 0, 11 * k, 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.restore();
      // Her squadron, and where it has been sent.
      if (pl.wg) {
        ctx.fillStyle = pl.tm === this.team ? '#6fd3a0' : '#e0786a';
        ctx.font = `${Math.round(9 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(`S${pl.wg}`, x + 8 * k, y + 8 * k);
      }
      if (pl.vx !== undefined && pl.vz !== undefined && pl.tm === this.team) {
        ctx.save();
        ctx.strokeStyle = 'rgba(111,211,160,0.5)';
        ctx.lineWidth = 1.1;
        ctx.setLineDash([2 * k, 4 * k]);
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(toX(pl.vx), toY(pl.vz));
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.beginPath();
        ctx.arc(toX(pl.vx), toY(pl.vz), 4 * k, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      }
      if (this.groupPick && this.groupPick.kind === 'plane' && this.groupPick.ids.includes(pl.i)) {
        ctx.save();
        ctx.strokeStyle = '#e6cf9c';
        ctx.lineWidth = 1.8;
        ctx.setLineDash([3 * k, 3 * k]);
        ctx.beginPath();
        ctx.arc(x, y, 14 * k, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      }
      marks.push({
        kind: 'plane', id: pl.i, x, y,
        name: `${pl.n} aircraft`, team: pl.tm, ot: pl.ot,
      });
    }

    // The heavy squadrons. They are not carrier aircraft and they are not
    // plotted as any: a fighter is a swept vee a few pixels across, a heavy is
    // a straight-winged cross with her four engines on it, because the two
    // things mean entirely different orders. She is drawn a good deal larger
    // than a flight for the same reason a bomber counter on a real plot was
    // larger -- there are three of her in the mark and she is the slowest and
    // most predictable thing over the battlefield, so a captain wants to see
    // her coming from the far side of the chart.
    for (const bm of (snap && snap.bombers) || []) {
      const x = toX(bm.x), y = toY(bm.z);
      // The one being flown is picked out in the same yellow the camera's own
      // mark uses, for the same reason a pilot needs it: one green cross among
      // six green crosses does not tell him which one he is in.
      const mine = this.flying && bm.i === this.flying;
      const tint = mine ? '#e6cf9c' : bm.tm === this.team ? '#6fd3a0' : '#e2564f';
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(CHART_X * bm.h);
      ctx.strokeStyle = tint;
      ctx.lineWidth = mine ? 2.3 : 1.7;
      // Fuselage, nose to tail.
      ctx.beginPath();
      ctx.moveTo(0, -7 * k); ctx.lineTo(0, 6.5 * k);
      // The mainplane, straight and long.
      ctx.moveTo(-9 * k, -0.6 * k); ctx.lineTo(9 * k, -0.6 * k);
      // And the tailplane, which is what tells her apart from a cross.
      ctx.moveTo(-4 * k, 5.4 * k); ctx.lineTo(4 * k, 5.4 * k);
      ctx.stroke();
      // Her engines, as many pips a side as she actually turns airscrews. A
      // Betty is a twin and reads as one; a Lancaster is a four and reads as
      // one, without a word of text on the chart.
      const eng = (BOMBERS[bm.b] && BOMBERS[bm.b].engines || '').match(/^(\d+)/);
      const pairs = Math.max(1, Math.min(2, Math.round((eng ? +eng[1] : 4) / 2)));
      ctx.fillStyle = tint;
      for (let i = 1; i <= pairs; i++) {
        const ex = (3.2 + i * 2.9) * k;
        ctx.fillRect(-ex - 1.1 * k, -1.9 * k, 2.2 * k, 2.6 * k);
        ctx.fillRect(ex - 1.1 * k, -1.9 * k, 2.2 * k, 2.6 * k);
      }
      if (mine) {
        ctx.beginPath();
        ctx.arc(0, 0, 14 * k, 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.restore();
      // How many of her are left, right beside the mark: a squadron that has
      // lost two over the target is a different proposition from a full one,
      // and the mark itself cannot say so.
      if ((bm.n || 1) > 1) {
        ctx.fillStyle = tint;
        ctx.font = `${Math.round(9 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(`x${bm.n}`, x + 11 * k, y - 7 * k);
      }
      // Her squadron, where it has been sent, and whether she is picked for
      // one -- the same three marks a carrier flight gets.
      if (bm.wg) {
        ctx.fillStyle = bm.tm === this.team ? '#6fd3a0' : '#e0786a';
        ctx.font = `${Math.round(9 * k)}px ui-monospace, monospace`;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(`S${bm.wg}`, x + 11 * k, y + 8 * k);
      }
      if (bm.vx !== undefined && bm.vz !== undefined && bm.tm === this.team) {
        ctx.save();
        ctx.strokeStyle = 'rgba(111,211,160,0.5)';
        ctx.lineWidth = 1.1;
        ctx.setLineDash([2 * k, 4 * k]);
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(toX(bm.vx), toY(bm.vz));
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.beginPath();
        ctx.arc(toX(bm.vx), toY(bm.vz), 4 * k, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      }
      if (this.groupPick && this.groupPick.kind === 'plane' && (this.groupPick.bids || []).includes(bm.i)) {
        ctx.save();
        ctx.strokeStyle = '#e6cf9c';
        ctx.lineWidth = 1.8;
        ctx.setLineDash([3 * k, 3 * k]);
        ctx.beginPath();
        ctx.arc(x, y, 17 * k, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      }
      marks.push({
        kind: 'bomber', id: bm.i, x, y,
        name: `${bm.n} ${(BOMBERS[bm.b] && BOMBERS[bm.b].name) || 'bombers'}`,
        team: bm.tm, ot: bm.ot,
      });
    }

    // What has been ordered onto what off the plot: a red line from each of
    // your own units to the thing it was sent at, with a ring on the thing.
    // An order you cannot see is an order you cannot tell you have given.
    ctx.save();
    ctx.strokeStyle = 'rgba(226,86,79,0.75)';
    ctx.lineWidth = 1.2;
    for (const m of marks) {
      if (!m.ot || m.team !== this.team) continue;
      const t = marks.find((q) => q.id === m.ot && q.team !== this.team && q.kind !== 'pin' && q.kind !== 'torp');
      if (!t) continue;
      ctx.setLineDash([6 * k, 3 * k]);
      ctx.beginPath();
      ctx.moveTo(m.x, m.y);
      ctx.lineTo(t.x, t.y);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.beginPath();
      ctx.arc(t.x, t.y, 9 * k, 0, Math.PI * 2);
      ctx.stroke();
    }
    // And what is picked for an attack not yet given: a broken red ring.
    if (this.attackPick) {
      ctx.strokeStyle = '#e2564f';
      ctx.lineWidth = 1.8;
      ctx.setLineDash([3 * k, 3 * k]);
      for (const u of this.attackPick.units) {
        const m = marks.find((q) => q.kind === u.k && q.id === u.i);
        if (!m) continue;
        ctx.beginPath();
        ctx.arc(m.x, m.y, 16 * k, 0, Math.PI * 2);
        ctx.stroke();
      }
    }
    // Ships marked for Monster One's atomic breath: a blue ring and a cross
    // on each, numbered in the order she will breathe at them.
    if (this.breathMarks && this.breathMarks.length) {
      ctx.strokeStyle = '#58d6ff';
      ctx.fillStyle = '#58d6ff';
      ctx.lineWidth = 1.8;
      ctx.setLineDash([]);
      ctx.font = `${Math.round(10 * k)}px sans-serif`;
      this.breathMarks.forEach((id, n) => {
        const m = marks.find((q) => q.kind === 'ship' && q.id === id);
        if (!m) return;
        const r = 18 * k;
        ctx.beginPath();
        ctx.arc(m.x, m.y, r, 0, Math.PI * 2);
        for (const [ax, ay] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
          ctx.moveTo(m.x + ax * r * 0.6, m.y + ay * r * 0.6);
          ctx.lineTo(m.x + ax * r * 1.35, m.y + ay * r * 1.35);
        }
        ctx.stroke();
        ctx.fillText(String(n + 1), m.x + r * 0.9, m.y - r * 0.9);
      });
    }
    ctx.restore();

    // A ring round whatever the camera is looking at, so it is obvious where
    // the view has gone and what to tap to get out of it.
    if (this.watching) {
      const mark = marks.find((m) => m.kind === this.watching.kind && m.id === this.watching.id);
      if (mark) {
        ctx.strokeStyle = '#e6cf9c';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.arc(mark.x, mark.y, 13 * k, 0, Math.PI * 2);
        ctx.stroke();
      }
    }
  }
}

// Every listener a HUD puts on the page comes off again with it.
//
// The HUD is built afresh for every battle, but the buttons, the chart and the
// cockpit it wires up are the page's own and outlive it. Each battle added its
// handlers alongside the last one's and nothing ever took them away, so after
// a few actions a single tap on the chart ran every previous battle's handler
// too -- steering ships in fights long over -- and each of those kept its
// whole battle in memory. So whatever the HUD, or any of its methods, adds
// with addEventListener is tied to one AbortController, and disposing the HUD
// takes all of it off at once.
const realAdd = EventTarget.prototype.addEventListener;
let listening = null;
if (!EventTarget.prototype.__hudScoped) {
  EventTarget.prototype.__hudScoped = true;
  EventTarget.prototype.addEventListener = function addEventListener(type, fn, opts) {
    if (listening && !(opts && typeof opts === 'object' && opts.signal)) {
      opts = opts && typeof opts === 'object' ? { ...opts, signal: listening } : { capture: !!opts, signal: listening };
    }
    return realAdd.call(this, type, fn, opts);
  };
}
function within(signal, fn) {
  const was = listening;
  listening = signal;
  try { return fn(); } finally { listening = was; }
}
for (const name of Object.getOwnPropertyNames(HudBase.prototype)) {
  if (name === 'constructor') continue;
  const d = Object.getOwnPropertyDescriptor(HudBase.prototype, name);
  if (typeof d.value !== 'function') continue;
  const f = d.value;
  // Without a closure or a copy of the arguments made for it: several of
  // these are called every frame, and each call used to leave garbage behind.
  HudBase.prototype[name] = function () {
    if (!(this && this.abort)) return f.apply(this, arguments);
    const was = listening;
    listening = this.abort.signal;
    try { return f.apply(this, arguments); } finally { listening = was; }
  };
}

export class Hud extends HudBase {
  constructor(opts) {
    const abort = new AbortController();
    within(abort.signal, () => super(opts));
    this.abort = abort;
  }

  /** Off the page: every listener this HUD added comes off with it. */
  dispose() {
    this.abort.abort();
    // And the handlers it put on the page's own buttons as properties, which
    // would otherwise hold the finished battle until the next one took the
    // buttons over.
    const el = this.el || {};
    const own = [document.getElementById('btn-leave'), el.port, el.flyDrop, el.flyLeave,
      el.flyArms, el.flyBombCam, el.flyTake, el.gunSeat, el.shellCam, el.timeWarp, el.timeSlow, el.aiCtl, ...Object.values(this.keys || {})];
    for (const n of own) if (n) n.onclick = null;
    clearTimeout(this.portTimer);
    if (el.port) { el.port.hidden = true; el.port.classList.remove('arm'); }
  }
}
