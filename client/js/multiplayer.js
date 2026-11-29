// The Multiplayer button: the one place in the game that talks to the battle
// service.
//
// Every other battle -- campaign, arcade, staged, custom -- is fought alone,
// hosted in this tab by LocalNet. These four are fought against (or beside)
// other captains on other devices, so they get a socket of their own here, and
// it is opened only when this screen is. See server/mp.js for the modes.

import { Net } from './net.js';
import { MAP_PRESETS, TIMES, WEATHERS, WEATHER } from '../../shared/world.js';
import { SHIP_CLASSES } from '../../shared/ships.js';

export const MP_MODES = {
  arcadeFleet: {
    name: 'Arcade Fleet Multiplayer', fleet: true, arcade: true,
    blurb: 'Each captain commissions his own side: ships, coast guns, tanks, bombers, towns, air bases and barracks. Both sides see everything.',
  },
  customFleet: {
    name: 'Custom Fleet Multiplayer', fleet: true, arcade: false,
    blurb: 'The same, under custom battle rules: each side sees only what its lookouts, radar and aircraft find.',
  },
  fvf: {
    name: 'Fleet VS Fleet', fleet: false,
    blurb: 'One ship each and whatever she launches. One against one, or as many against as many as turn up. No bots.',
  },
  stations: {
    name: 'Battle Stations Co-Op', coop: true,
    blurb: 'Every captain aboard one Yamato, and every one of you can work any of her. Sink the American carriers, or stay afloat ten minutes.',
  },
};

const TIME_NAMES = { dawn: 'Dawn', day: 'Day', dusk: 'Dusk', night: 'Night' };
const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export class Multiplayer {
  /**
   * `show(name)` puts a screen up; `onBriefing(mp)` opens the custom briefing
   * for a fleet mode; `onJoined(m, net)` takes a battle the service raised.
   */
  constructor({ show, current, toast, click, getSettings, setSettings, buildShipPicker, onBriefing, onJoined, inBattle }) {
    Object.assign(this, { show, current, toast, click, getSettings, setSettings, buildShipPicker, onBriefing, onJoined, inBattle });
    this.net = null;
    this.lobby = null;       // the last mpLobby message, while in one
    this.battle = false;     // in a battle the service is running
    this.chatLog = [];
    this.bind();
  }

  // ---------------------------------------------------------------- link --

  link() {
    if (this.net) { this.net.connect(); return this.net; }
    // Served by the battle service, the service is wherever the page came
    // from; a standalone build (an artifact, the apps) names the public one.
    // eslint-disable-next-line no-undef
    const net = new Net(typeof __MP_SERVER__ !== 'undefined' && __MP_SERVER__ ? __MP_SERVER__ : undefined);
    this.net = net;
    net.on('open', () => { this.state(''); net.send({ t: 'mpList' }); if (this.lobby) net.send({ t: 'mpJoin', code: this.lobby.code, name: this.name() }); });
    net.on('close', () => this.state('No connection to the battle service. Trying again…'));
    net.on('mpList', (m) => this.renderList(m.lobbies || []));
    net.on('mpLobby', (m) => this.onLobby(m));
    net.on('mpLeft', () => { this.lobby = null; });
    net.on('chat', (m) => this.onChat(m));
    net.on('error', (m) => {
      this.toast(m.msg || 'The battle service refused that.');
      this.startDone();
    });
    net.on('joined', (m) => {
      this.lobby = null;
      this.battle = true;
      this.startDone();
      // Nothing left holding the keys from the lobby: a chat line still
      // focused there, now off the screen, swallowed the Enter that should
      // have opened the battle's.
      document.activeElement?.blur?.();
      this.chatUi();
      this.onJoined(m, net);
    });
    net.connect();
    this.state('Connecting to the battle service…');
    return net;
  }

  send(m) {
    const net = this.link();
    if (!net.connected) { this.toast('Not connected to the battle service yet.'); return false; }
    net.send(m);
    return true;
  }

  name() { return (this.getSettings().name || 'Captain').slice(0, 18); }

  state(text) {
    const el = document.getElementById('mp-state');
    if (el) { el.textContent = text; el.hidden = !text; }
  }

  // ------------------------------------------------------------- screens --

  open() {
    document.getElementById('mp-name').value = this.getSettings().name || 'Captain';
    this.link();
    if (this.net.connected) this.net.send({ t: 'mpList' });
    this.show(this.lobby ? 'mplobby' : 'mp');
  }

  bind() {
    const $ = (id) => document.getElementById(id);
    $('mp-name').oninput = (e) => this.setSettings({ name: e.target.value || 'Captain' });
    $('mp-host').onclick = () => { this.click(); this.host(); };
    // The host's choice of battle, in his lobby -- with the code already up.
    for (const b of document.querySelectorAll('[data-mp]')) {
      b.onclick = () => { this.click(); this.send({ t: 'mpMode', mode: b.dataset.mp }); };
    }
    $('mp-join').onclick = () => {
      this.click();
      const code = $('mp-code').value.trim().toUpperCase();
      if (code.length < 4) { this.toast('A battle code is four letters.'); return; }
      this.send({ t: 'mpJoin', code, name: this.name() });
    };
    $('mp-code').addEventListener('keydown', (e) => { if (e.key === 'Enter') $('mp-join').click(); });
    $('mp-refresh').onclick = () => { this.click(); this.send({ t: 'mpList' }); };
    $('mp-list').addEventListener('click', (e) => {
      const row = e.target.closest?.('[data-code]');
      if (!row) return;
      this.click();
      this.send({ t: 'mpJoin', code: row.dataset.code, name: this.name() });
    });
    $('mp-back').onclick = () => { this.click(); this.show('title'); };

    $('mpl-leave').onclick = () => {
      this.click();
      this.send({ t: 'mpLeave' });
      this.lobby = null;
      this.chatLog = [];
      this.show('mp');
    };
    $('mpl-side-0').onclick = () => { this.click(); this.send({ t: 'mpSide', team: 0 }); };
    $('mpl-side-1').onclick = () => { this.click(); this.send({ t: 'mpSide', team: 1 }); };
    $('mpl-forces').onclick = () => { this.click(); this.commission(); };
    $('mpl-ready').onclick = () => {
      this.click();
      const me = this.me();
      if (!me) return;
      if (MP_MODES[this.lobby.mode].fleet && !me.forces) { this.commission(); return; }
      this.send({ t: 'mpReady', on: !me.ready });
    };
    // Start always answers. A button that is simply switched off says
    // nothing on a phone, where the note saying why is off the bottom of the
    // screen: it says what is still wanted instead, and once it has been
    // pressed, that the battle is being raised.
    $('mpl-start').onclick = () => {
      this.click();
      const why = this.lobby ? this.blocker() : 'You are not in a lobby.';
      if (why) { this.toast(why); return; }
      if (this.starting) return;
      if (this.send({ t: 'mpStart' })) {
        this.starting = true;
        $('mpl-start').textContent = 'Raising the battle…';
        this.toast('Raising the battle…');
        clearTimeout(this.startWait);
        this.startWait = setTimeout(() => {
          this.starting = false;
          $('mpl-start').textContent = 'Start Battle';
          if (this.lobby) this.toast('The battle service did not answer. Try Start again.');
        }, 30000);
      }
    };
    $('mpl-copy').onclick = () => {
      this.click();
      const code = this.lobby?.code;
      if (!code) return;
      navigator.clipboard?.writeText(code).then(() => this.toast(`Code ${code} copied.`), () => this.toast(`The code is ${code}.`));
    };
    const settings = (k) => (e) => this.send({ t: 'mpSettings', settings: { [k]: k === 'fog' ? e.target.checked : e.target.value } });
    const fill = (id, list) => { $(id).innerHTML = list.map(([v, n]) => `<option value="${esc(v)}">${esc(n)}</option>`).join(''); };
    fill('mpl-map', MAP_PRESETS.map((p) => [p.id, p.name]));
    fill('mpl-time', TIMES.map((t) => [t, TIME_NAMES[t] || t]));
    fill('mpl-weather', WEATHERS.map((w) => [w, WEATHER[w]?.name || w]));
    $('mpl-map').onchange = settings('mapId');
    $('mpl-time').onchange = settings('time');
    $('mpl-weather').onchange = settings('weather');
    $('mpl-fog').onchange = settings('fog');

    // The chat: one line to type in, under the lobby's roster and over the
    // battle. Enter opens it in a battle and sends what was typed; Escape
    // puts it away. Keys typed into it go nowhere else -- a captain saying
    // "wait" must not put the helm hard over.
    const input = $('mp-chat-input');
    for (const el of [input, $('mpl-chat-input')]) {
      el.addEventListener('keydown', (e) => {
        e.stopPropagation();
        if (e.key === 'Escape') { el.value = ''; el.blur(); }
      });
      el.addEventListener('keyup', (e) => e.stopPropagation());
    }
    const submit = (el) => (e) => {
      e.preventDefault();
      const text = el.value.trim();
      el.value = '';
      if (text) this.send({ t: 'chat', msg: text });
      if (el === input) el.blur();
    };
    $('mp-chat-form').addEventListener('submit', submit(input));
    $('mpl-chat-form').addEventListener('submit', submit($('mpl-chat-input')));
    input.addEventListener('blur', () => $('mp-chat').classList.remove('typing'));
    $('mp-chat-open').onclick = () => this.openChat();
    $('mp-chat-log').onclick = () => { if (!$('mp-chat').classList.contains('typing')) this.openChat(); };
    window.addEventListener('keydown', (e) => {
      if (!this.battle || !this.inBattle() || e.key !== 'Enter') return;
      const el = document.activeElement;
      if (/^(INPUT|SELECT|TEXTAREA)$/.test(el?.tagName) && el.offsetParent !== null) return;
      e.preventDefault();
      this.openChat();
    });
  }

  /** Start has been answered, one way or the other. */
  startDone() {
    this.starting = false;
    clearTimeout(this.startWait);
    const b = document.getElementById('mpl-start');
    if (b) b.textContent = 'Start Battle';
  }

  openChat() {
    const input = document.getElementById('mp-chat-input');
    try { document.exitPointerLock?.(); } catch { /* not locked */ }
    document.getElementById('mp-chat').classList.add('typing');
    input.focus();
  }

  renderList(list) {
    const el = document.getElementById('mp-list');
    if (!list.length) { el.innerHTML = '<p class="muted">No battles forming. Host one, or ask a friend for their code.</p>'; return; }
    el.innerHTML = list.map((l) => `<button class="room-row" type="button" data-code="${esc(l.code)}">`
      + `<b>${esc(l.code)}</b><span>${esc(l.name)}</span><span>${esc(l.host)}'s</span>`
      + `<span>${l.players}/${l.max}</span></button>`).join('');
  }

  /**
   * Host a battle: a lobby, and its code, at once. What kind of battle it is
   * and where it is fought are chosen in the lobby, with the code already on
   * the screen to be sent to whoever is wanted in it.
   */
  host() {
    this.link();
    if (this.send({ t: 'mpHost', name: this.name(), settings: { time: 'day', weather: 'sunny' } })) {
      this.toast('Opening a lobby…');
    }
  }

  /** Commission (or re-commission) this captain's forces for the lobby he is in. */
  commission() {
    const L = this.lobby;
    if (!L || !L.mode) return;
    const M = MP_MODES[L.mode];
    const me = this.me();
    // The host sets the battlefield on his own briefing, the first time he
    // commissions; after that it is fixed for him too once anybody else has
    // laid out on it. Everybody else waits for it.
    const othersLaid = L.members.some((p) => p.id !== L.you && p.forces);
    const free = L.host && (!L.settings.fixed || !othersLaid);
    if (!free && !L.settings.fixed) { this.toast('Wait for the host to set the battlefield first.'); return; }
    this.onBriefing({ mode: L.mode, name: M.name, arcade: !!M.arcade, side: me?.team || 0, locked: free ? null : L.settings });
  }

  /** The plotting board's Sortie, in a fleet mode: the forces go to the lobby. */
  submitForces(req, plan) {
    const forces = {
      classId: req.classId, allyClasses: req.allyClasses, wing: req.wing, allyWings: req.allyWings,
      allyGuns: req.allyGuns, allyBombers: req.allyBombers, airGroup: req.airGroup, vls: req.vls, layout: plan,
    };
    const settings = this.lobby?.host ? {
      mapId: req.mapId, seed: req.seed, half: req.half, lon: req.lon, lat: req.lat, place: req.place,
      time: req.time, weather: req.weather, fog: req.fog,
    } : undefined;
    if (this.send({ t: 'mpForces', forces, settings })) {
      this.toast('Your forces are commissioned. Ready.');
      this.show('mplobby');
    }
  }

  /** Back off the briefing: to the lobby if there is one, otherwise to the Multiplayer screen. */
  back() {
    this.show(this.lobby ? 'mplobby' : 'mp');
  }

  /** What the plotting board's Sortie key says, for this captain. */
  goLabel() {
    return 'Ready';
  }

  me() { return this.lobby?.members.find((m) => m.id === this.lobby.you) || null; }

  // --------------------------------------------------------------- lobby --

  onLobby(m) {
    const first = !this.lobby || this.lobby.code !== m.code;
    this.lobby = m;
    if (first) {
      this.chatLog = this.chatLog.slice(-20);
      this.renderChat();
    }
    this.renderLobby();
    const cur = this.current();
    if (first || cur === 'mp') this.show('mplobby');
  }

  renderLobby() {
    const L = this.lobby;
    if (!L) return;
    const $ = (id) => document.getElementById(id);
    const M = MP_MODES[L.mode] || null;
    const me = this.me();
    $('mpl-title').textContent = M ? M.name : 'Multiplayer Battle';
    $('mpl-sub').textContent = M ? M.blurb
      : L.host ? 'Send the code to your friends, and choose the battle while they come aboard.'
        : 'You are aboard. The host is choosing the battle.';
    $('mpl-code').textContent = L.code;
    // The kind of battle: the host's to choose, and to change while it is
    // still forming; everybody else is shown what he chose.
    $('mpl-modes').hidden = !L.host;
    $('mpl-mode-wait').hidden = L.host || !!M;
    $('mpl-mode-field').hidden = !L.host && !!M;
    for (const b of document.querySelectorAll('#mpl-modes [data-mp]')) b.classList.toggle('on', b.dataset.mp === L.mode);
    // Nothing else is settled until it has been chosen.
    for (const id of ['mpl-side-field', 'mpl-field-field', 'mpl-ship-field']) $(id).hidden = !M;
    $('mpl-forces').hidden = true;
    $('mpl-ready').hidden = true;
    $('mpl-start').hidden = !L.host;
    if (!M) {
      this.renderRoster(L, null);
      $('mpl-start').classList.add('waiting');
      $('mpl-note').textContent = L.host ? 'Choose a battle above.' : 'Waiting for the host to choose the battle.';
      return;
    }
    // Sides: none in Battle Stations, where everybody is aboard her.
    $('mpl-side-field').hidden = !!M.coop;
    $('mpl-side-0').classList.toggle('on', me?.team === 0);
    $('mpl-side-1').classList.toggle('on', me?.team === 1);
    // The battlefield: the host's to set, everybody's to read. A fleet
    // battle's is set on the host's briefing and cannot move after, because
    // every captain has laid his forces out on it.
    const s = L.settings;
    $('mpl-map').value = s.mapId;
    $('mpl-time').value = s.time;
    $('mpl-weather').value = s.weather;
    $('mpl-fog').checked = !!s.fog;
    for (const id of ['mpl-map', 'mpl-time', 'mpl-weather', 'mpl-fog']) $(id).disabled = !L.host || (!!M.fleet);
    $('mpl-map-wrap').hidden = L.mode !== 'fvf';
    $('mpl-place').textContent = M.fleet ? (s.fixed ? (s.place || 'Open sea') : 'Set by the host on his briefing')
      : L.mode === 'stations' ? 'Open ocean, out of sight of land' : '';
    // A ship of his own, in Fleet VS Fleet.
    $('mpl-ship-field').hidden = L.mode !== 'fvf';
    if (L.mode === 'fvf' && me && this.shipPicked !== me.cls) {
      this.shipPicked = me.cls;
      this.buildShipPicker($('mpl-ships'), me.cls, (id) => { this.shipPicked = id; this.send({ t: 'mpShip', classId: id }); });
    }
    this.renderRoster(L, M);
    // The keys at the foot.
    $('mpl-forces').hidden = !M.fleet;
    $('mpl-forces').disabled = !!M.fleet && !L.host && !s.fixed;
    $('mpl-forces').textContent = me?.forces ? 'Change My Forces' : 'Commission My Forces';
    $('mpl-ready').hidden = !!L.host;
    $('mpl-ready').textContent = me?.ready ? 'Not Ready' : 'Ready';
    $('mpl-start').hidden = !L.host;
    const why = this.blocker();
    $('mpl-start').classList.toggle('waiting', !!why);
    $('mpl-note').textContent = why || (L.host ? 'Everyone is ready.' : 'Waiting for the host to start the battle.');
  }

  /** The captains aboard: a column a side, or the one crew. */
  renderRoster(L, M) {
    const $ = (id) => document.getElementById(id);
    if (!M) {
      const list = L.members.map((p) => `<li class="${p.id === L.you ? 'you' : ''}"><span class="nm">${esc(p.name)}`
        + `${p.host ? ' <i title="Host">&#9733;</i>' : ''}</span><span class="what"></span><span class="rdy"></span></li>`).join('');
      $('mpl-team-0').innerHTML = `<h4>Aboard</h4><ul>${list}</ul>`;
      $('mpl-team-1').innerHTML = '<h4>Sides</h4><ul><li class="muted">Taken once the battle is chosen</li></ul>';
      return;
    }
    const row = (p) => `<li class="${p.id === L.you ? 'you' : ''}">`
      + `<span class="nm">${esc(p.name)}${p.host ? ' <i title="Host">&#9733;</i>' : ''}</span>`
      + `<span class="what">${M.fleet ? (p.forces ? `${p.forces} commissioned` : 'commissioning…')
        : L.mode === 'fvf' ? esc(SHIP_CLASSES[p.cls]?.name || '') : 'at her stations'}</span>`
      + `<span class="rdy">${p.ready || p.host ? '&#10003;' : ''}</span></li>`;
    const side = (t) => L.members.filter((p) => (M.coop ? true : p.team === t)).map(row).join('') || '<li class="muted">Nobody yet</li>';
    $('mpl-team-0').innerHTML = `<h4>${M.coop ? 'Yamato\'s crew' : 'Allied side'}</h4><ul>${side(0)}</ul>`;
    $('mpl-team-1').innerHTML = M.coop
      ? '<h4>Against</h4><ul><li>American fast carrier task group</li><li class="muted">A carrier more for every hand aboard</li></ul>'
      : `<h4>Enemy side</h4><ul>${side(1)}</ul>`;
  }

  /** Why the host cannot start yet -- the same rules the service applies. */
  blocker() {
    const L = this.lobby;
    const M = MP_MODES[L.mode];
    if (!M) return 'Choose a battle above.';
    if (M.fleet && !L.settings.fixed) return 'Commission your forces: that sets the battlefield for everyone.';
    if (L.members.some((p) => !p.ready && !p.host)) return 'Waiting for every captain to be ready.';
    if (M.fleet && L.members.some((p) => !p.forces)) return 'Waiting for every captain to commission his forces.';
    if (!M.coop && (!L.members.some((p) => p.team === 0) || !L.members.some((p) => p.team === 1))) {
      return 'There has to be a captain on each side. Give a friend the code.';
    }
    return '';
  }

  // ---------------------------------------------------------------- chat --

  onChat(m) {
    this.chatLog.push({ from: m.from, msg: m.msg, team: m.team, sys: !!m.sys, at: Date.now() });
    if (this.chatLog.length > 60) this.chatLog.shift();
    this.renderChat();
  }

  renderChat() {
    const html = this.chatLog.map((c) => `<p class="${c.sys ? 'sys' : `t${c.team === 1 ? 1 : 0}`}">`
      + `<b>${esc(c.from)}</b> ${esc(c.msg)}</p>`).join('');
    for (const id of ['mp-chat-log', 'mpl-chat-log']) {
      const el = document.getElementById(id);
      if (!el) continue;
      el.innerHTML = html;
      el.scrollTop = el.scrollHeight;
    }
    // Fresh lines show over the battle for a while, then fade.
    const box = document.getElementById('mp-chat');
    if (box) {
      box.classList.add('fresh');
      clearTimeout(this.fade);
      this.fade = setTimeout(() => box.classList.remove('fresh'), 9000);
    }
  }

  chatUi() {
    document.getElementById('mp-chat').hidden = !this.battle;
    cancelAnimationFrame(this.placeFrame);
    if (this.battle) {
      const loop = () => { this.placeChat(); this.placeFrame = requestAnimationFrame(loop); };
      loop();
    }
  }

  /**
   * The chat sits in the top left, under the event log -- or under the
   * missile radar, or in the corner, whichever of them is up -- and as wide
   * as what it sits under, so it is always in sight and never over the ship.
   */
  placeChat() {
    const box = document.getElementById('mp-chat');
    if (!box || box.hidden) return;
    let above = null;
    for (const id of ['event-log', 'msl-radar']) {
      const el = document.getElementById(id);
      if (!el || el.hidden || el.classList.contains('big')) continue;
      const r = el.getBoundingClientRect();
      if (r.height > 0 && (!above || r.bottom > above.bottom)) above = r;
    }
    let top = above ? Math.round(above.bottom + 6) : 12;
    let left = above ? Math.round(above.left) : 12;
    const width = above ? Math.max(170, Math.round(above.width)) : 250;
    // Down to her own plate, on the left, and no further: on a phone there
    // is not much between the two, and the chat gives up lines rather than
    // cover her bars. With no room for two lines it goes alongside instead.
    const plate = document.querySelector('.ship-plate');
    const pr = plate && plate.offsetParent !== null ? plate.getBoundingClientRect() : null;
    const BUTTON = 24;
    let room = pr && pr.height > 0 && pr.left < left + width ? pr.top - 6 - top - BUTTON : 999;
    if (room < 30 && above) {
      top = Math.round(above.top);
      left = Math.round(above.right + 6);
      room = 999;
    }
    const tall = Math.max(30, Math.min(room, 70));
    const at = `${top},${left},${width},${tall}`;
    if (box.dataset.at !== at) {
      box.dataset.at = at;
      box.style.top = `${top}px`;
      box.style.left = `${left}px`;
      box.style.width = `${width}px`;
      box.style.setProperty('--chat-tall', `${tall}px`);
    }
  }

  /** The battle is over and the captain has gone back to port. */
  leaveBattle() {
    if (!this.battle) return;
    this.battle = false;
    this.chatLog = [];
    this.renderChat();
    this.chatUi();
    this.net?.send({ t: 'leave' });
  }
}
