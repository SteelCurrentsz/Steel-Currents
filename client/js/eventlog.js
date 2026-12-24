// The event log: a small box in the top left corner (under the missile radar,
// on a ship that has one) that says, a line at a time, what has just happened
// out there. It is kept in three books, by what was hurt:
//
//   Sea   everything done to ships: shells, bombs, torpedoes, missiles, depth
//         charges, collisions, fire, flooding, explosions aboard, and
//         every ship that goes down.
//   Air   everything done to aircraft, from the deck, from the shore and from
//         each other, and every one of them brought down.
//   Land  everything done to coast batteries and tanks, what of them it broke,
//         and every one of them silenced.
//
// What it says is the battle's own account (shared/battlelog.js), not worked
// out from the flashes. Pressing its title brings it up large in the middle of
// the screen with the whole battle's worth in it; the button in that one puts
// it back.
//
// It is written to the page at most a few times a second, not on every event:
// a battleship's salvo is nine hits in under a second, and a strafing flight
// is dozens, and each one written as it came would be a layout of the page
// for every one of them.

import { SHIP_CLASSES } from '../../shared/ships.js';
import { BATTERIES } from '../../shared/batteries.js';
import { BOMBERS } from '../../shared/bombers.js';
import { SECTIONS } from '../../shared/sim.js';
import { HIT_KINDS } from '../../shared/hitlog.js';
import { GUN_PARTS, GUN_PART_NAMES } from '../../shared/gunparts.js';
import { PART_NAMES as TANK_PARTS, CREW } from '../../shared/tankarmor.js';

const KEEP = 400;          // lines held for the large view, in each book: what is over goes, but never a loss while there is anything else
const SMALL = 4;           // lines shown in the corner
const FLUSH = 0.25;        // seconds between writes to the page
const MERGE = 8;           // the same thing again inside this is added to its line, not given another
const LOOK = 40;           // how many lines back it is looked for
const BARRAGE = 25;        // and a barrage at one aeroplane, which goes on, is one line for this long

const CATS = [['all', 'All'], ['sea', 'Sea'], ['air', 'Air'], ['land', 'Land']];
const CAT_OF = { s: 'sea', a: 'air', l: 'land' };
const ROLE = { fighter: 'Fighter', dive: 'Dive bomber', torpedo: 'Torpedo bomber', scout: 'Scout', aew: 'Early warning aircraft', level: 'Bomber', heavy: 'Heavy bomber' };

/** What struck an aeroplane, a gun or a tank. */
const WEAPON = {
  guns: 'Gunfire', gunners: "Gunners' fire", aa: 'Anti-aircraft fire', flak: 'Flak burst', thermite: 'Rocket burst', mine: 'Aerial mine',
  missile: 'Missile', nuke: 'Nuclear blast', near: 'Near miss', runDown: 'Run down', fire: 'Fire', bay: 'Bomb load blowing up',
  shell: 'Shell', bomb: 'Bomb', bombNear: 'Bomb close by', rocket: 'Rocket', rocketNear: 'Rocket close by', strafe: 'Strafing', crash: 'Aircraft crash', cook: 'Ready ammunition exploding',
  fell: 'Ground giving way', monster: 'Monster', grenade: 'Grenade',
};
const SHELL_ON = {
  pen: 'Penetration', shatter: 'No penetration', ricochet: 'Ricochet', he: 'High-explosive hit', blast: 'Blast', overpen: 'Overpenetration',
};
/** What of an aeroplane went, off the hit that did it. */
const AIR_BROKE = {
  fire: 'set on fire', leak: 'fuel tank holed', engine: 'engine knocked out', tanks: 'tanks shot out', wings: 'wings shot through',
  tail: 'tail shot away', crew: 'crew hit', body: 'fuselage broken', wingInL: 'left wing off', wingInR: 'right wing off',
  wingOutL: 'left wingtip off', wingOutR: 'right wingtip off', tailL: 'left tailplane off', tailR: 'right tailplane off',
  aft: 'back broken', prop: 'airscrew gone', turret: 'turret knocked out', armour: 'armour held',
};
/** How an aeroplane went, by how her frame gave and by what the battle says finished her. */
const AIR_HOW = { pilot: 'pilot killed', wing: 'wing torn off', tail: 'tail torn off', broke: 'back broken', blown: 'blew up', bay: 'bomb bay blew up' };
const AIR_END = {
  shot: 'shot down', flak: 'shot down', fighters: 'shot down', gunners: 'shot down', sam: 'shot down', pilot: 'shot down', guns: 'shot down',
  fire: 'burned and went down', dry: 'ran dry and went down', crippled: 'crippled and went down', blast: 'destroyed',
  fuel: 'ran out of fuel', nodeck: 'ditched, no deck to land on', crashed: 'crashed', rammed: 'flew into her target',
  collided: 'lost in a mid-air collision', sunk: 'wrecked on the water', hangar: 'destroyed in its hangar',
};
const GUN_STATE = { 1: 'damaged', 2: 'out of action', 3: 'wrecked' };
const SINK_KIND = { magazine: 'magazine explosion', shattered: 'shot to pieces', flooding: 'flooding', capsize: 'capsized', integrity: 'hull destroyed', nuke: 'nuclear blast' };
const GEAR = { radar: 'Radar', spot: 'Spotting tops', sonar: 'Sonar' };

const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const inches = (mm) => `${(mm / 25.4).toFixed(1)} in`;
const clock = (t) => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`;
const pct = (p) => (p >= 100 ? `${Math.round(p / 10)}%` : `${(p / 10).toFixed(1)}%`);
const section = (k) => SECTIONS.find((s) => s.k === k)?.name || '';

/** The book last open, kept from one battle to the next. */
let lastTab = 'all';

export class EventLog {
  /**
   * `who(id)` is { captain, ship, team, cls } for a ship in the battle, or
   * null; `team` is the side the player is on; `planes` and `missiles` what
   * each type is called.
   */
  constructor({ who, team, clock, planes = {}, missiles = {} }) {
    this.who = who;
    this.team = team;
    this.planes = planes;
    this.missiles = missiles;
    this.clock = clock || (() => performance.now() / 1000);
    this.books = { sea: [], air: [], land: [] };
    this.counts = { sea: 0, air: 0, land: 0 };
    this.seq = 0;
    this.t = 0;
    this.tab = lastTab;
    this.dirty = false;
    this.due = 0;
    this.sunk = new Set();
    this.big = false;
    const $ = (id) => (typeof document !== 'undefined' && document.getElementById ? document.getElementById(id) : null);
    this.el = {
      box: $('event-log'),
      title: $('ev-title'),
      tabs: $('ev-tabs'),
      list: $('ev-list'),
      shrink: $('ev-shrink'),
      radar: $('msl-radar'),
    };
    const { box, title, shrink, radar, tabs } = this.el;
    if (!box || typeof window === 'undefined') { this.el.box = null; return; }
    box.hidden = false;
    box.classList.remove('big');
    if (this.el.list) this.el.list.innerHTML = '';
    if (tabs) {
      tabs.innerHTML = CATS.map(([k, n]) => `<button type="button" role="tab" data-ev="${k}" class="ev-tab ev-${k}">${n}<i></i></button>`).join('');
      this.tabEls = Object.fromEntries([...tabs.querySelectorAll('[data-ev]')].map((b) => [b.dataset.ev, b]));
      this.onTab = (e) => {
        const b = e.target.closest?.('[data-ev]');
        if (!b) return;
        e.stopPropagation();
        this.setTab(b.dataset.ev);
      };
      tabs.addEventListener('click', this.onTab);
    }
    this.onTitle = (e) => { e.stopPropagation(); this.setBig(!this.big); };
    this.onShrink = (e) => { e.stopPropagation(); this.setBig(false); };
    this.onKey = (e) => { if (this.big && e.code === 'Escape') { e.stopPropagation(); this.setBig(false); } };
    title?.addEventListener('click', this.onTitle);
    shrink?.addEventListener('click', this.onShrink);
    window.addEventListener('keydown', this.onKey, true);
    this.onResize = () => this.place();
    window.addEventListener('resize', this.onResize);
    // Under the missile radar whenever it is up, wherever its height ends.
    if (radar && typeof ResizeObserver === 'function') {
      this.ro = new ResizeObserver(() => this.place());
      this.ro.observe(radar);
    }
    this.place();
    this.render();
  }

  /** One book, or all three. */
  setTab(k) {
    this.tab = lastTab = k;
    if (this.el.list) this.el.list.scrollTop = 0;
    this.render();
  }

  /**
   * Down the corner, below the missile radar if she has one up. The column it
   * is in (.hud-stack) does the placing now; all that is left here is to clear
   * whatever an older placing left on it.
   */
  place() {
    const { box } = this.el;
    if (!box) return;
    box.style.top = '';
    box.style.left = '';
  }

  setBig(on) {
    this.big = on;
    const { box, shrink } = this.el;
    if (!box) return;
    box.classList.toggle('big', on);
    if (shrink) shrink.hidden = !on;
    this.el.title?.setAttribute('aria-expanded', on ? 'true' : 'false');
    this.render();
  }

  // ---------------------------------------------------------- entries ----

  tag(text, team) {
    const side = team == null || team < 0 ? '' : team === this.team ? ' class="al"' : ' class="en"';
    return `<b${side}>${esc(text)}</b>`;
  }

  /** Whoever it was, by name: [sort, id, type, team, owner], as battlelog.js sends it. */
  name(v) {
    if (!v) return '';
    const [sort, id, type, team, owner] = v;
    if (sort === 's') return this.tag(this.who(id)?.ship || SHIP_CLASSES[type]?.name || 'A ship', team);
    if (sort === 'b') return this.tag(BATTERIES[type]?.name || 'Shore battery', team);
    if (sort === 'h') return this.tag(BOMBERS[type]?.name || 'Heavy bomber', team);
    const from = owner ? this.who(owner)?.ship : '';
    return this.tag(`${this.planes[type] || BOMBERS[type]?.name || ROLE[type] || 'Aircraft'}${from ? ` (${from})` : ''}`, team);
  }

  /** What it was done with. */
  weapon(ev) {
    const { w, k, cal } = ev;
    if (w === 'missile' && k) return esc(this.missiles[k] || 'Missile');
    if (ev.d === 's') {
      const K = HIT_KINDS[w];
      if (w === 'strafe') return `${cal ? `${cal} mm ` : ''}${cal ? 'strafing' : 'Strafing'}`;
      return `${cal && K?.by !== 'torpedo' && K?.by !== 'missile' ? `${cal} mm ` : ''}${K ? K.name : 'Hit'}`;
    }
    const n = w === 'shell' && SHELL_ON[k] ? `shell, ${SHELL_ON[k].toLowerCase()}` : WEAPON[w] || 'Hit';
    return cal ? `${cal} mm ${n[0].toLowerCase()}${n.slice(1)}` : n[0].toUpperCase() + n.slice(1);
  }

  /** What it broke, in words. */
  broke(ev) {
    if (!ev.br?.length) return '';
    if (ev.d === 'a') return ev.br.map((k) => AIR_BROKE[k]).filter(Boolean).join(', ');
    const id = ev.v[2];
    return [...new Set(ev.br.map((x) => {
      if (Array.isArray(x)) return `${GUN_PART_NAMES[GUN_PARTS[id]?.[x[0]]] || 'gun'} ${GUN_PARTS[id]?.[x[0]] === 'crew' && x[1] === 3 ? 'killed' : GUN_STATE[x[1]] || 'hit'}`;
      const n = TANK_PARTS[x] || x;
      return CREW.includes(x) ? `${n.toLowerCase()} killed` : `${n.toLowerCase()} out`;
    }))].join(', ');
  }

  /**
   * A line in one of the books. `make` writes it from what has been added up
   * in it so far: the same thing again soon after goes on the same line.
   */
  push(cat, key, make, sum = {}, t = null, { merge = MERGE, keep = false } = {}) {
    const now = this.clock();
    const book = this.books[cat];
    this.dirty = true;
    if (t !== null) this.t = Math.max(this.t, t);
    for (let i = book.length - 1; key && i >= 0 && i >= book.length - LOOK; i--) {
      const q = book[i];
      if (q.key !== key || now - q.at > merge) continue;
      for (const k in sum) {
        if (Array.isArray(sum[k])) q.sum[k] = [...new Set([...q.sum[k], ...sum[k]])];
        else q.sum[k] = (q.sum[k] || 0) + sum[k];
      }
      q.times++;
      q.at = now;
      q.html = make(q.sum, q.times);
      return;
    }
    const s = { ...sum };
    book.push({ cat, key, sum: s, times: 1, at: now, t: this.t, i: ++this.seq, keep, html: make(s, 1) });
    this.counts[cat]++;
    if (book.length > KEEP) book.splice(Math.max(0, book.findIndex((l) => !l.keep)), 1);
  }

  /** Anything the battle sends that belongs in a book. */
  note(ev) {
    switch (ev.e) {
      case 'blow': this.blow(ev); break;
      case 'lost': this.lost(ev); break;
      case 'sinking': case 'sink': this.sinking(ev); break;
      case 'fire': if (!ev.re) this.aboard(ev, 'Fire has broken out', section(ev.at)); break;
      case 'flood': this.aboard(ev, 'Flooding', section(ev.at)); break;
      case 'magFire': this.aboard(ev, 'Magazine on fire', section(ev.at)); break;
      case 'bombFlood': this.aboard(ev, ev.how === 2 ? 'Bottom blown out by a bomb' : 'Bottom plating sprung by a bomb', ''); break;
      case 'gear': this.aboard(ev, `${GEAR[ev.k] || 'Gear'} knocked out`, ''); break;
      case 'bombMount': if (ev.pen) this.aboard(ev, 'Gun blown up by a bomb', ''); break;
      case 'flakOut': this.aboard(ev, ev.dead ? 'Anti-aircraft gun destroyed' : 'Anti-aircraft gun out of action', ''); break;
      case 'break': this.aboard(ev, 'Broken in two', ''); break;
      case 'saved': this.aboard(ev, 'Saved from sinking', ''); break;
      default:
    }
  }

  /** Something that has happened aboard a ship. */
  aboard(ev, what, where) {
    const w = this.who(ev.ship);
    if (!w) return;
    const ship = this.tag(w.ship, w.team);
    this.push('sea', `${what}|${ev.ship}|${where}`, (_, n) => `${ship} · ${what}${n > 1 ? ` <i>×${n}</i>` : ''}${where ? ` · ${where}` : ''}`);
  }

  /** A blow, or a string of them: who, with what, on whom, where, what it broke and what it cost. */
  blow(ev) {
    const cat = CAT_OF[ev.d];
    if (!cat || !ev.v) return;
    const by = this.name(ev.s);
    const on = this.name(ev.v);
    const where = ev.sec ? section(ev.sec) : '';
    const broke = this.broke(ev);
    const cost = (S) => (S.p >= 0.5 || S.hp >= 1
      ? `<em>${ev.d === 'a' ? `${pct(S.p)} dmg` : `${Math.round(S.hp).toLocaleString('en-US')} dmg (${pct(S.p)})`}</em>` : '<em>no damage</em>');
    // A barrage has no count worth giving -- it is as many as the clock ticked
    // -- and is one line on one aeroplane, whichever of them put it up.
    const stream = ev.d === 'a' && /^(aa|guns|gunners)$/.test(ev.w);
    const key = stream ? `${ev.v[1]}|${ev.w}|${ev.s ? ev.s[3] : ''}`
      : `${ev.v[1]}|${ev.w}|${ev.k || ''}|${ev.cal || ''}|${ev.sec || ''}|${ev.s ? ev.s[1] : ''}|${broke}`;
    const line = (...parts) => parts.filter(Boolean).join(' · ');
    if (ev.c) {
      const what = {
        fire: 'Burning', flood: 'Taking on water', border: 'Out of bounds', ground: 'Aground',
      }[ev.w] || 'Damage';
      this.push(cat, key, (S) => line(on, what, cost(S)), { p: ev.p, hp: ev.hp }, ev.t);
      return;
    }
    const what = this.weapon(ev);
    const more = ev.o ? ` +${ev.o} more` : '';
    // What went up aboard her, went aground or was struck by the sea is her own affair.
    const own = ev.d === 's' && !by && /^(cook|magazine|ground|wave)$/.test(ev.w);
    this.push(cat, key, (S) => line(
      own ? `${on} · ${what}${S.n > 1 ? ` <i>×${S.n}</i>` : ''}` : `${by ? `${by}${more} · ` : ''}${what} on ${on}${!stream && S.n > 1 ? ` <i>×${S.n}</i>` : ''}`,
      where, S.br.join(', '), cost(S), ev.mm ? `met ${inches(ev.mm)}` : '',
    ), { p: ev.p, hp: ev.hp, n: ev.n, br: broke ? broke.split(', ') : [] }, ev.t, { merge: stream ? BARRAGE : MERGE });
  }

  /** One gone: an aeroplane, a gun or a tank. */
  lost(ev) {
    const cat = CAT_OF[ev.d];
    if (!cat || !ev.v) return;
    const on = this.name(ev.v);
    const by = this.name(ev.s);
    const withWhat = ev.w && ev.why !== 'fire' ? this.weapon(ev) : '';
    let what;
    let how = '';
    if (ev.d === 'a') {
      what = AIR_END[ev.why] || 'shot down';
      how = AIR_HOW[ev.how] || '';
    } else {
      const tank = !!BATTERIES[ev.v[2]]?.tank;
      what = ev.why === 'aboard' ? 'lost with the ship carrying it' : tank ? 'knocked out' : 'silenced';
      if (ev.why === 'brewUp') how = 'ammunition exploded';
      else if (ev.why === 'fire') how = 'burned out';
    }
    const left = ev.d === 'a' && ev.left > 0 ? `${ev.left} still flying` : '';
    const key = `lost|${ev.v[1]}|${ev.why}|${ev.how || ''}|${ev.s ? ev.s[1] : ''}|${ev.w || ''}`;
    this.push(cat, key, (_, n) => `<span class="ev-sink">${[
      `${on}${n > 1 ? ` <i>×${n}</i>` : ''} ${what}${by ? `${/shot down|out|silenced|destroyed/.test(what) ? ' by' : ', hit by'} ${by}` : ''}`, withWhat, how, left].filter(Boolean).join(' · ')}</span>`, {}, ev.t, { keep: true });
  }

  /** She is going down: "Captain, Ship is Sinking". Once a ship. */
  sinking(ev) {
    const id = ev.ship;
    if (this.sunk.has(id)) return;
    this.sunk.add(id);
    const w = this.who(id);
    const ship = this.tag(w?.ship || 'Unknown', w?.team);
    const captain = esc(w?.captain || 'Unknown captain');
    const k = ev.by && ev.by !== id ? this.who(ev.by) : null;
    const how = SINK_KIND[ev.kind];
    this.push('sea', `sink${id}`, () => `<span class="ev-sink">${captain}, ${ship} is Sinking${how ? ` · ${how}` : ''}${k ? ` · by ${this.tag(k.ship, k.team)}` : ''}</span>`, {}, null, { keep: true });
  }

  // ------------------------------------------------------------ paint ----

  update(dt, t = null) {
    if (t !== null) this.t = t;
    if (!this.dirty) return;
    this.due -= dt;
    if (this.due > 0) return;
    this.due = FLUSH;
    this.dirty = false;
    this.render();
  }

  render() {
    const { list, box } = this.el;
    if (!list || !box) return;
    let lines = this.tab === 'all'
      ? [...this.books.sea, ...this.books.air, ...this.books.land].sort((a, b) => a.i - b.i) : this.books[this.tab];
    lines = lines.slice(this.big ? -KEEP : -SMALL).reverse();
    list.innerHTML = lines.map((l) => `<li class="ev-${l.cat}">${this.big ? `<time>${clock(l.t)}</time>` : ''}<div>${l.html}</div></li>`).join('')
      || '<li class="ev-none">Nothing to report yet</li>';
    const total = this.counts.sea + this.counts.air + this.counts.land;
    for (const [k] of CATS) {
      const b = this.tabEls?.[k];
      if (!b) continue;
      const n = k === 'all' ? total : this.counts[k];
      b.lastElementChild.textContent = n ? String(n) : '';
      b.classList.toggle('on', k === this.tab);
      b.setAttribute('aria-selected', k === this.tab ? 'true' : 'false');
    }
  }

  dispose() {
    const { box, title, shrink, tabs } = this.el;
    if (this.onTab) tabs?.removeEventListener('click', this.onTab);
    title?.removeEventListener('click', this.onTitle);
    shrink?.removeEventListener('click', this.onShrink);
    if (this.onKey) {
      window.removeEventListener('keydown', this.onKey, true);
      window.removeEventListener('resize', this.onResize);
    }
    this.ro?.disconnect();
    if (box) { box.hidden = true; box.classList.remove('big'); box.style.top = ''; box.style.left = ''; }
    if (this.el.list) this.el.list.innerHTML = '';
  }
}
