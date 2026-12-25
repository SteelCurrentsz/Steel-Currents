// The Modding screen: the design dock, the captain's designs, the ones he
// saved off the market, and the market itself.
//
// A design is put together out of parts of the game's own ships -- one's
// hull, another's superstructure, a third's turrets, a fourth's boilers --
// and stands in the dock (dock.js) as she will be drawn at sea. The rules a
// design is held to are shared/modding.js; this file only shows them.
// Everything is worked out again on each change, so what the captain sees is
// always what the battle will build.
//
// A part off a Premium Equipment ship needs the Premium Ships pass, and a
// part off a missile-age ship the Modern pass (premium.js): to fit one, to
// save, show or sail a design that has one, and to get one off the market.

import { STORE_SAFE } from './storesafe.js';
import {
  catalog, stockBlueprint, evaluate, cleanBlueprint, hullLimits, registerDesign, designClass,
  lockOf, partLocks, turretVariants,
} from '../../shared/modding.js';
import { SHIP_CLASSES, radarSet } from '../../shared/ships.js';
import * as kept from './designs.js';
import { ADS_REQUIRED, gateOpen, upgradeState, watchAdForUpgrade } from './premium.js';
import { serviceHttp } from './net.js';
import { getSettings } from './settings.js';
import { Dock } from './dock.js';

const KNOTS = 0.514444;
const PREVIEW = 'mod_preview';
const PASS = { ships: 'Premium Ships', modern: 'Modern equipment' };
let hooks = {
  show: () => {}, toast: () => {}, click: () => {}, openYard: () => {}, askGate: async () => true,
};

/** Hand the screen what it needs from the rest of the game (main.js). */
export function initModding(h) {
  hooks = { ...hooks, ...h };
  for (const b of document.querySelectorAll('[data-mod-tab]')) {
    b.addEventListener('click', () => { hooks.click(); tab = b.dataset.modTab; render(); });
  }
}

let tab = 'design';
let draft = null;
let editing = null; // { index } of the own design being edited, if one is
let market = { sort: 'new', items: null, error: null, loading: false };
let dock = null;
let previewTimer = 0;

const $ = (id) => document.getElementById(id);
const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const fmt = (n) => Math.round(n).toLocaleString('en-US');

/** Open the screen, on the design in hand or a Fletcher as built. */
export function openModding() {
  if (!draft) draft = stockBlueprint('fletcher', 'My destroyer');
  hooks.show('modding');
  render();
}

/** Off the screen: the dock stops drawing. */
export function pauseModding() {
  dock?.stop();
}

function render() {
  for (const b of document.querySelectorAll('[data-mod-tab]')) {
    const t = b.dataset.modTab;
    b.classList.toggle('active', t === tab);
    b.setAttribute('aria-selected', t === tab ? 'true' : 'false');
    if (t === 'mine' || t === 'saved') {
      b.textContent = `${t === 'mine' ? 'Mine' : 'Saved'} ${kept.list(t).length}/${kept.capacity(t)}`;
    }
  }
  const body = $('modding-body');
  $('mod-dock').hidden = tab !== 'design';
  if (tab === 'design') {
    renderDesign(body);
    if (!dock) {
      dock = new Dock($('md-dock'), { onStatus: (s) => { $('md-dock-status').textContent = s; } });
      // A handle for the console, as window.__yard is for the yard.
      window.__dock = dock;
    }
    dock.start();
    showInDock(true);
  } else {
    dock?.stop();
    if (tab === 'market') renderMarket(body);
    else renderList(body, tab);
  }
}

/** The draft in the dock: after a moment's pause, so dragging a slider does not rebuild her at every step. */
function showInDock(now = false) {
  clearTimeout(previewTimer);
  previewTimer = setTimeout(() => {
    const cls = designClass(draft, captain(), { preview: true });
    if (!cls || !dock) return;
    cls.id = PREVIEW;
    SHIP_CLASSES[PREVIEW] = cls;
    dock.show(PREVIEW);
  }, now ? 0 : 350);
}

// --------------------------------------------------------------- locks --

/** Whether a captain may use this part now; asks for its pass if not. */
async function mayUse(id) {
  const lock = lockOf(String(id || '').split(':')[0]);
  if (!lock || !ADS_REQUIRED || gateOpen(lock)) return true;
  return hooks.askGate(lock, PASS[lock]);
}

/** Every pass a design needs, asked for in turn. Resolves whether all are open. */
async function locksOk(bp) {
  if (!ADS_REQUIRED) return true;
  for (const lock of partLocks(bp)) {
    if (!gateOpen(lock) && !(await hooks.askGate(lock, PASS[lock]))) return false;
  }
  return true;
}

const lockLabel = (lock) => (lock ? ` · ${lock === 'ships' ? 'Premium' : 'Modern'}${ADS_REQUIRED && !gateOpen(lock) ? ' (locked)' : ''}` : '');

// ------------------------------------------------------------- design --

/** Where a design stands against every ship in the game, for the bars. */
let SCALE = null;
function scale() {
  if (SCALE) return SCALE;
  const s = { knots: 0, hp: 0, belt: 0, aa: 0, dpm: 0 };
  for (const h of catalog().hulls) {
    const c = SHIP_CLASSES[h.key];
    s.knots = Math.max(s.knots, c.maxSpeed / KNOTS);
    s.hp = Math.max(s.hp, c.hp);
    s.belt = Math.max(s.belt, c.armor.belt);
    s.aa = Math.max(s.aa, c.aa?.dps || 0);
    s.dpm = Math.max(s.dpm, dpm(c));
  }
  SCALE = s;
  return s;
}

/** Main-battery weight of fire: damage a minute, every barrel firing AP. */
function dpm(c) {
  const barrels = c.turrets.reduce((n, t) => n + t.guns, 0);
  return barrels * (c.gun.shells?.ap?.damage || 0) * 60 / Math.max(0.5, c.gun.reload);
}

function option(value, label, selected, lock = null) {
  return `<option value="${esc(value)}"${selected ? ' selected' : ''}>${esc(label)}${esc(lockLabel(lock))}</option>`;
}

const typeName = { DD: 'Destroyers', CL: 'Light cruisers', CA: 'Heavy cruisers', CB: 'Large cruisers', BB: 'Battleships' };
function byType(list, sel, label) {
  return ['DD', 'CL', 'CA', 'CB', 'BB'].map((t) => {
    const rows = list.filter((h) => SHIP_CLASSES[h.key].type === t);
    return rows.length ? `<optgroup label="${typeName[t]}">${rows.map((h) => option(h.key, label(h), h.key === sel, h.lock)).join('')}</optgroup>` : '';
  }).join('');
}

function renderDesign(body) {
  const cat = catalog();
  const bp = cleanBlueprint(draft) || stockBlueprint('fletcher');
  draft = bp;
  const lim = hullLimits(bp.hull);
  const hull = SHIP_CLASSES[bp.hull];
  const variants = turretVariants(bp.main.gun);
  const gunOpts = (list, sel, none) => (none ? option('', 'None', !sel) : '')
    + list.map((g) => option(g.key, `${g.name} (${g.caliber} mm${g.perMount ? `, ${g.perMount}/mount` : ''}${g.variants ? `, ${g.variants.join('/')}-gun` : ''}), ${g.from}`, g.key === sel, g.lock)).join('');
  const torpOpts = option('', 'None', !bp.torp.gun)
    + cat.torpedoes.map((t) => option(t.key, `${t.name} (${t.tubes} tubes), ${t.from}`, t.key === bp.torp.gun, t.lock)).join('');
  const slots = hull.turrets.map((t, i) => `<label class="mod-slot"><span>Turret ${esc(t.name ?? i + 1)}</span>
      <select data-slot="${i}">${[0, ...variants].map((n) => option(n, n ? `${n}-gun turret` : 'Removed', bp.main.slots[i] === n)).join('')}</select></label>`).join('');
  const aaRows = [0, 1, 2].map((k) => {
    const a = bp.aa[k] || { gun: '', mounts: 0 };
    return `<div class="mod-row"><select data-aa="${k}">${gunOpts(cat.aa, a.gun, true)}</select>
      <input type="number" min="0" max="${lim.aa}" value="${a.mounts}" data-aa-mounts="${k}" aria-label="Mounts"></div>`;
  }).join('');
  const range = (key, label, max, value) => `<label class="mod-range"><span>${label}</span>
      <input type="range" min="0" max="${max}" step="1" value="${value}" data-armor="${key}">
      <output>${value} mm</output></label>`;

  body.innerHTML = `
  <div class="mod-grid">
    <div class="mod-form">
      <label class="field"><span>Name</span><input id="md-name" maxlength="32" value="${esc(bp.name)}"></label>
      <fieldset class="mod-set"><legend>Hull</legend>
        <select id="md-hull">${byType(cat.hulls, bp.hull, (h) => `${h.name}, ${fmt(h.displacement)} t`)}</select>
        <small class="mod-note">Her plating, decks and barbettes. Choosing one starts from that ship as she was built.</small></fieldset>
      <fieldset class="mod-set"><legend>Superstructure</legend>
        <select data-k="superstructure">${byType(cat.superstructures, bp.superstructure, (b) => `${b.name}, radar ${(b.radar / 1000).toFixed(1)} km`)}</select>
        <small class="mod-note">Bridge, fire control, funnels and masts off another ship, scaled to fit. A bigger one sees further and lays the guns better, but it is heavy, carried high, and easy to spot.</small></fieldset>
      <fieldset class="mod-set"><legend>Machinery</legend>
        <select data-k="plant">${byType(cat.plants, bp.plant, (p) => `${p.name}, ${fmt(p.power)} shp, ${fmt(p.weight)} t`)}</select>
        <small class="mod-note">Boilers and turbines off another ship. More power is more weight.</small></fieldset>
      <fieldset class="mod-set"><legend>Main battery</legend>
        <select data-k="main">${gunOpts(cat.main, bp.main.gun, false)}</select>
        <div class="mod-slots">${slots}</div>
        <small class="mod-note">Turrets come as their ship carried them. Each stands on one of this hull's barbettes.</small>
      </fieldset>
      <fieldset class="mod-set"><legend>Secondary battery</legend>
        <div class="mod-row"><select data-k="sec">${gunOpts(cat.secondary, bp.sec.gun, true)}</select>
          <input type="number" min="0" max="${lim.sec}" value="${bp.sec.mounts}" data-n="sec" aria-label="Mounts"></div>
        <small class="mod-note">Mounts (up to ${lim.sec}).</small>
      </fieldset>
      <fieldset class="mod-set"><legend>Anti-aircraft guns</legend>${aaRows}
        <small class="mod-note">Gun and number of mounts (up to ${lim.aa} each).</small></fieldset>
      <fieldset class="mod-set"><legend>Torpedoes</legend>
        <div class="mod-row"><select data-k="torp"${lim.torp ? '' : ' disabled'}>${torpOpts}</select>
          <input type="number" min="0" max="${lim.torp}" value="${bp.torp.mounts}" data-n="torp" aria-label="Banks"${lim.torp ? '' : ' disabled'}></div>
        <small class="mod-note">${lim.torp ? `Banks (up to ${lim.torp}).` : 'This hull has no room for torpedo banks.'}</small>
      </fieldset>
      <fieldset class="mod-set"><legend>Armour</legend>
        <label class="field"><span>Copy a ship's armour scheme</span><select id="md-armor-from">${option('', 'Choose a ship…', true)}${byType(cat.hulls, '', (h) => `${h.name}, ${SHIP_CLASSES[h.key].armor.belt} mm belt`)}</select></label>
        ${range('belt', 'Belt', lim.armor.belt, bp.armor.belt)}
        ${range('deck', 'Deck', lim.armor.deck, bp.armor.deck)}
        ${range('bow', 'Bow and stern', lim.armor.bow, bp.armor.bow)}
        ${range('superstructure', 'Superstructure', lim.armor.superstructure, bp.armor.superstructure)}
      </fieldset>
    </div>
    <aside class="mod-stats" id="md-stats"></aside>
  </div>
  <div class="mod-actions">
    <button class="btn" type="button" id="md-save">${editing ? 'Save changes' : 'Save to my designs'}</button>
    <button class="btn ghost" type="button" id="md-view">View at sea</button>
    ${STORE_SAFE ? '' : '<button class="btn ghost" type="button" id="md-publish">Publish to market</button>'}
    <button class="btn ghost" type="button" id="md-new">Start over</button>
  </div>`;

  // Every control writes into the draft and the figures and the dock follow.
  const changed = () => { renderStats(); showInDock(); };
  // A part that needs a pass is only fitted once the pass is open.
  const pick = (el, apply, before) => el.addEventListener('change', async (e) => {
    const v = e.target.value;
    if (!(await mayUse(v))) { e.target.value = before(); return; }
    apply(v);
  });
  $('md-name').addEventListener('input', (e) => { draft.name = e.target.value; });
  pick($('md-hull'), (v) => {
    hooks.click();
    const name = draft.name;
    draft = stockBlueprint(v);
    if (name && !/\(as built\)$/.test(name)) draft.name = name;
    renderDesign(body);
    showInDock(true);
  }, () => draft.hull);
  pick(body.querySelector('[data-k="superstructure"]'), (v) => { draft.superstructure = v; changed(); }, () => draft.superstructure);
  pick(body.querySelector('[data-k="plant"]'), (v) => { draft.plant = v; changed(); }, () => draft.plant);
  pick(body.querySelector('[data-k="main"]'), (v) => {
    draft.main.gun = v;
    // Her turrets as the new gun's ship carried them.
    draft = cleanBlueprint(draft);
    renderDesign(body);
    showInDock();
  }, () => draft.main.gun);
  for (const s of body.querySelectorAll('[data-slot]')) {
    s.addEventListener('change', (e) => { draft.main.slots[Number(s.dataset.slot)] = Number(e.target.value); changed(); });
  }
  pick(body.querySelector('[data-k="sec"]'), (v) => {
    draft.sec.gun = v || null;
    if (draft.sec.gun && !draft.sec.mounts) { draft.sec.mounts = 2; body.querySelector('[data-n="sec"]').value = 2; }
    changed();
  }, () => draft.sec.gun || '');
  body.querySelector('[data-n="sec"]').addEventListener('input', (e) => { draft.sec.mounts = Number(e.target.value) || 0; changed(); });
  pick(body.querySelector('[data-k="torp"]'), (v) => {
    draft.torp.gun = v || null;
    if (draft.torp.gun && !draft.torp.mounts) { draft.torp.mounts = 1; body.querySelector('[data-n="torp"]').value = 1; }
    changed();
  }, () => draft.torp.gun || '');
  body.querySelector('[data-n="torp"]').addEventListener('input', (e) => { draft.torp.mounts = Number(e.target.value) || 0; changed(); });
  const aaRead = () => {
    draft.aa = [0, 1, 2].map((k) => ({
      gun: body.querySelector(`[data-aa="${k}"]`).value,
      mounts: Number(body.querySelector(`[data-aa-mounts="${k}"]`).value) || 0,
    })).filter((a) => a.gun && a.mounts > 0);
    changed();
  };
  [0, 1, 2].forEach((k) => {
    const sel = body.querySelector(`[data-aa="${k}"]`);
    let was = sel.value;
    sel.addEventListener('change', async () => {
      if (!(await mayUse(sel.value))) { sel.value = was; return; }
      was = sel.value;
      const n = body.querySelector(`[data-aa-mounts="${k}"]`);
      if (sel.value && !Number(n.value)) n.value = 2;
      aaRead();
    });
    body.querySelector(`[data-aa-mounts="${k}"]`).addEventListener('input', aaRead);
  });
  const armorInputs = body.querySelectorAll('[data-armor]');
  for (const el of armorInputs) {
    el.addEventListener('input', (e) => {
      draft.armor[el.dataset.armor] = Number(e.target.value);
      el.nextElementSibling.textContent = `${e.target.value} mm`;
      changed();
    });
  }
  pick($('md-armor-from'), (v) => {
    const a = SHIP_CLASSES[v]?.armor;
    if (!a) return;
    for (const el of armorInputs) {
      const k = el.dataset.armor;
      const mm = Math.min(Number(el.max), a[k] ?? 0);
      draft.armor[k] = mm;
      el.value = mm;
      el.nextElementSibling.textContent = `${mm} mm`;
    }
    changed();
  }, () => '');
  $('md-save').addEventListener('click', () => { hooks.click(); saveDraft(); });
  $('md-view').addEventListener('click', () => { hooks.click(); viewAtSea(draft); });
  $('md-publish')?.addEventListener('click', () => { hooks.click(); publish(draft); });
  $('md-new').addEventListener('click', () => {
    hooks.click();
    editing = null;
    draft = stockBlueprint(draft.hull);
    renderDesign(body);
    showInDock(true);
  });
  renderStats();
}

function bar(frac, cls = '') {
  return `<div class="mod-bar ${cls}"><i style="width:${Math.round(Math.max(0, Math.min(1, frac)) * 100)}%"></i></div>`;
}

function renderStats() {
  const el = $('md-stats');
  if (!el) return;
  const ev = evaluate(draft);
  if (!ev.blueprint) { el.innerHTML = '<p class="mod-bad">This design cannot be read.</p>'; return; }
  const c = designClass(draft, '', { preview: true });
  const st = ev.stats;
  const sc = scale();
  const limit = st.design * 1.1;
  const over = st.displacement > limit;
  const w = st.weights;
  const gun = c.gun;
  const rows = [
    ['Speed', `${st.knots} kn · ${fmt(st.power)} shp`, bar(st.knots / sc.knots)],
    ['Firepower', `${st.barrels} × ${esc(gun.name)} · ${fmt(dpm(c))} dmg/min`, bar(dpm(c) / sc.dpm)],
    ['Range', `${(gun.range / 1000).toFixed(1)} km`, ''],
    ['Armour', `${draft.armor.belt} mm belt · ${draft.armor.deck} mm deck`, bar(draft.armor.belt / sc.belt)],
    ['Hit points', fmt(c.hp), bar(c.hp / sc.hp)],
    ['Anti-aircraft', `${c.aa.dps} dps`, bar(c.aa.dps / Math.max(1, sc.aa))],
    ['Spotted at', `${(c.concealment / 1000).toFixed(1)} km`, ''],
    ['Radar', radarLine(c), ''],
    ['Turning', `${(c.turnRate * 57.3).toFixed(1)}°/s`, ''],
    ['Superstructure', st.superScale < 0.999 ? `scaled to ${Math.round(st.superScale * 100)}%` : 'full size', ''],
  ];
  const locked = ADS_REQUIRED ? ev.locks.filter((l) => !gateOpen(l)) : [];
  el.innerHTML = `
    <h3 class="mod-h">Displacement</h3>
    <div class="mod-weight${over ? ' over' : ''}">
      <div class="mod-bar big"><i style="width:${Math.min(100, (st.displacement / limit) * 100).toFixed(1)}%"></i>
        <b style="left:${((st.design / limit) * 100).toFixed(1)}%"></b></div>
      <p><strong>${fmt(st.displacement)} t</strong> of ${fmt(st.design)} t design · ${fmt(limit)} t most</p>
    </div>
    <h3 class="mod-h">Stability</h3>
    ${bar(st.topRatio / st.topLimit, st.topRatio > st.topLimit ? 'bad' : st.roll > 0.25 ? 'warn' : '')}
    <p class="mod-note">${Math.round(st.topRatio * 100)}% of her weight carried high; this hull capsizes past ${Math.round(st.topLimit * 100)}%.</p>
    <table class="mod-table">${rows.map(([k, v, b]) => `<tr><th>${k}</th><td>${v}${b}</td></tr>`).join('')}</table>
    <h3 class="mod-h">Where the tonnes go</h3>
    <table class="mod-table small">${[
    ['Hull, fuel and crew', w.hull], ['Armour', w.armor], ['Main battery', w.main], ['Secondary battery', w.secondary],
    ['Anti-aircraft', w.aa], ['Torpedoes', w.torpedoes], ['Machinery', w.machinery], ['Superstructure', w.bridge],
  ].map(([k, v]) => `<tr><th>${k}</th><td>${fmt(v)} t</td></tr>`).join('')}</table>
    ${ev.problems.map((p) => `<p class="mod-bad">${esc(p)}</p>`).join('')}
    ${ev.warnings.map((p) => `<p class="mod-warn">${esc(p)}</p>`).join('')}
    ${locked.map((l) => `<p class="mod-warn">Uses ${PASS[l]} parts: saving or sailing her needs that pass open.</p>`).join('')}
    ${ev.ok ? '<p class="mod-good">Ready to sail.</p>' : ''}`;
}

async function saveDraft() {
  const ev = evaluate(draft);
  if (!ev.ok) { hooks.toast(ev.problems[0] || 'She cannot be built like that.'); return; }
  if (!(await locksOk(ev.blueprint))) return;
  const entry = { blueprint: ev.blueprint, author: captain() };
  let res = kept.put('mine', entry, editing ? editing.index : null);
  if (res.full) {
    const slot = await chooseSlot('mine', 'Replace which design?');
    if (slot == null) return;
    res = kept.put('mine', entry, slot);
  }
  if (res.ok) {
    editing = null;
    hooks.toast(`${ev.blueprint.name} saved. Find her in the yard under My designs.`);
    render();
  }
}

/** A design on the water in the yard: to be looked over, and got if `get` is given. */
async function viewAtSea(bp, get = null) {
  const ev = evaluate(bp);
  if (!ev.ok) { hooks.toast(ev.problems[0] || 'She cannot be built like that.'); return; }
  const id = registerDesign(ev.blueprint, captain());
  if (!id) return;
  hooks.openYard('ally', {
    order: [id], at: id, from: 'modding',
    preview: get ? { label: 'Get this design', onPick: get } : { label: 'Back to the dock', onPick: async () => true },
  });
}

const captain = () => String(getSettings().name || 'Captain').slice(0, 24);

// --------------------------------------------------------------- lists --

async function upgrade(which) {
  const name = which === 'mine' ? 'mineSlots' : 'savedSlots';
  const r = await watchAdForUpgrade(name);
  if (!r.earned) hooks.toast('The ad was not watched to the end. Try again in a moment.');
  else if (r.owned) hooks.toast('Five more slots, for good.');
  else hooks.toast(`${r.watched} of ${r.needed} watched.`);
  render();
}

function renderList(body, which) {
  const items = kept.list(which);
  const cap = kept.capacity(which);
  const u = upgradeState(which === 'mine' ? 'mineSlots' : 'savedSlots');
  const more = u.owned ? '' : `<button class="btn" type="button" id="md-more">Watch ad ${u.watched + 1} of ${u.needed}: +5 slots for good</button>`;
  body.innerHTML = `
    <div class="mod-listhead"><p>${items.length} of ${cap} slots used.${u.owned ? '' : ` Watch ${u.needed} ads to make it ${cap + kept.EXTRA_SLOTS}, for good.`}</p>${more}</div>
    ${items.length ? '' : `<p class="mod-note">${which === 'mine' ? 'Nothing here yet. Design one on the Design tab.' : 'Nothing saved yet. Find designs on the Market tab.'}</p>`}
    <div class="mod-cards">${items.map((e, i) => card(e.blueprint, e.author, which === 'mine'
    ? [['edit', 'Edit in dock'], ['view', 'View at sea'], ...(STORE_SAFE ? [] : [['publish', 'Publish']]), ['delete', 'Delete']]
    : [['copy', 'Copy to my designs'], ['view', 'View at sea'], ['delete', 'Delete']], i)).join('')}</div>`;
  $('md-more')?.addEventListener('click', () => { hooks.click(); upgrade(which); });
  for (const b of body.querySelectorAll('[data-act]')) {
    b.addEventListener('click', async () => {
      hooks.click();
      const i = Number(b.dataset.i);
      const e = items[i];
      if (b.dataset.act === 'edit') { draft = structuredClone(e.blueprint); editing = { index: i }; tab = 'design'; render(); }
      if (b.dataset.act === 'view') { if (await locksOk(e.blueprint)) viewAtSea(e.blueprint); }
      if (b.dataset.act === 'publish') publish(e.blueprint);
      if (b.dataset.act === 'delete') { kept.remove(which, i); hooks.toast(`${e.blueprint.name} deleted.`); render(); }
      if (b.dataset.act === 'copy') {
        let res = kept.put('mine', { blueprint: { ...e.blueprint }, author: e.author });
        if (res.full) {
          const slot = await chooseSlot('mine', 'Replace which of your designs?');
          if (slot == null) return;
          res = kept.put('mine', { blueprint: { ...e.blueprint }, author: e.author }, slot);
        }
        if (res.ok) { hooks.toast('Copied to My designs.'); render(); }
      }
    });
  }
}

function card(bp, author, actions, i, extra = '') {
  const ev = evaluate(bp);
  const b = ev.blueprint;
  const hull = SHIP_CLASSES[b?.hull];
  const gun = SHIP_CLASSES[b?.main.gun]?.gun;
  const st = ev.stats;
  const locks = ev.locks || [];
  const locked = ADS_REQUIRED ? locks.filter((l) => !gateOpen(l)) : [];
  const parts = b ? `${esc(hull?.name || '')} hull · ${esc(SHIP_CLASSES[b.superstructure]?.name || '')} superstructure · ${esc(SHIP_CLASSES[b.plant]?.name || '')} machinery` : '';
  return `<div class="ship-card mod-card">
    <div class="type">${esc(hull?.typeName || '')}${author ? ` · by ${esc(author)}` : ''}${locks.map((l) => ` · <span class="mod-lock">${PASS[l]}${locked.includes(l) ? ' 🔒' : ''}</span>`).join('')}</div>
    <div class="nm">${esc(bp.name)}</div>
    <div class="bl">${st ? `${st.barrels} × ${esc(gun?.name || '')} · ${st.knots} kn · ${b.armor.belt} mm belt · ${fmt(st.displacement)} t` : ''}${extra}</div>
    <div class="bl mod-parts">${parts}</div>
    ${ev.ok ? '' : '<div class="mod-bad">Cannot be built under the current rules.</div>'}
    <div class="ps-btns">${actions.map(([a, label]) => `<button class="btn${a === 'delete' ? ' ghost' : ''}" type="button" data-act="${a}" data-i="${i}">${label}</button>`).join('')}</div>
  </div>`;
}

/** A full list: which design the new one replaces. Resolves its index, or null. */
function chooseSlot(which, title) {
  const box = $('slot-pick');
  const items = kept.list(which);
  $('slot-title').textContent = title;
  $('slot-sub').textContent = `All ${items.length} slots are full.`;
  $('slot-choices').innerHTML = items.map((e, i) => `<button class="btn era-btn" type="button" data-slot-i="${i}">${esc(e.blueprint.name)}<em>${esc(SHIP_CLASSES[e.blueprint.hull]?.name || '')}</em></button>`).join('');
  box.hidden = false;
  return new Promise((resolve) => {
    const done = (v) => { box.hidden = true; resolve(v); };
    for (const b of box.querySelectorAll('[data-slot-i]')) b.onclick = () => { hooks.click(); done(Number(b.dataset.slotI)); };
    $('slot-cancel').onclick = () => { hooks.click(); done(null); };
  });
}

// -------------------------------------------------------------- market --

const api = (path) => `${serviceHttp()}${path}`;

async function loadMarket() {
  if (STORE_SAFE) return;
  market = { ...market, loading: true, error: null };
  render();
  try {
    const r = await fetch(api(`/api/market?sort=${market.sort}`), { cache: 'no-store' });
    if (!r.ok) throw new Error(String(r.status));
    const d = await r.json();
    market = { ...market, items: Array.isArray(d.items) ? d.items : [], loading: false };
  } catch {
    market = { ...market, items: null, loading: false, error: 'Could not reach the market. It needs an internet connection.' };
  }
  if (tab === 'market') render();
}

/**
 * Take a design off the market into the saved list -- only with every pass
 * its parts need open. Resolves whether it was taken.
 */
async function getFromMarket(it) {
  if (!(await locksOk(it.blueprint))) return false;
  const entry = { blueprint: it.blueprint, author: it.author, marketId: it.id };
  let res = kept.put('saved', entry);
  if (res.full) {
    const slot = await chooseSlot('saved', 'Replace which saved design?');
    if (slot == null) return false;
    res = kept.put('saved', entry, slot);
  }
  if (!res.ok) return false;
  hooks.toast(`${it.blueprint.name} saved. Find her in the yard under My designs.`);
  fetch(api(`/api/market/${encodeURIComponent(it.id)}/save`), { method: 'POST' }).catch(() => {});
  render();
  return true;
}

function renderMarket(body) {
  if (!market.items && !market.loading && !market.error) { loadMarket(); return; }
  const items = market.items || [];
  body.innerHTML = `
    <div class="mod-listhead">
      <label class="field mod-inline"><span>Sort</span><select id="md-sort">
        ${option('new', 'Newest', market.sort === 'new')}${option('top', 'Most saved', market.sort === 'top')}</select></label>
      <button class="btn ghost" type="button" id="md-refresh">Refresh</button>
    </div>
    <p class="mod-note">See a design on the water before you get it. Designs built with Premium or Modern parts need that pass open to get.</p>
    ${market.loading ? '<p class="mod-note">Loading the market…</p>' : ''}
    ${market.error ? `<p class="mod-bad">${esc(market.error)}</p>` : ''}
    ${!market.loading && !market.error && !items.length ? '<p class="mod-note">Nobody has published a design yet. Be the first: Publish one from My designs.</p>' : ''}
    <div class="mod-cards">${items.map((it, i) => card(it.blueprint, it.author,
    [['sea', 'View at sea'], ['get', 'Get']], i, ` · saved ${fmt(it.saves || 0)}×`)).join('')}</div>`;
  $('md-sort').addEventListener('change', (e) => { market.sort = e.target.value; loadMarket(); });
  $('md-refresh').addEventListener('click', () => { hooks.click(); loadMarket(); });
  for (const b of body.querySelectorAll('[data-act]')) {
    b.addEventListener('click', () => {
      hooks.click();
      const it = items[Number(b.dataset.i)];
      if (b.dataset.act === 'sea') viewAtSea(it.blueprint, () => getFromMarket(it));
      else getFromMarket(it);
    });
  }
}

async function publish(bp) {
  if (STORE_SAFE) return;
  const ev = evaluate(bp);
  if (!ev.ok) { hooks.toast(ev.problems[0] || 'She cannot be built like that.'); return; }
  if (!(await locksOk(ev.blueprint))) return;
  try {
    // Sent as plain text so the browser need not ask the service first
    // whether it may (the app's page is not the service's own).
    const r = await fetch(api('/api/market'), {
      method: 'POST', headers: { 'Content-Type': 'text/plain' },
      body: JSON.stringify({ blueprint: ev.blueprint, author: captain() }),
    });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(d.error || 'The market turned it down.');
    hooks.toast(`${ev.blueprint.name} is on the market.`);
    market.items = null;
  } catch (e) {
    hooks.toast(e.message && e.message !== 'Failed to fetch' ? e.message : 'Could not reach the market. It needs an internet connection.');
  }
}

/** Her set as the stat sheet reads it: reach, kind, and how long it takes to hold a contact. */
function radarLine(c) {
  const set = radarSet(c);
  if (!(set.range > 0)) return 'none';
  const kind = { modern: 'modern', late: 'late-war', early: 'early-war' }[set.grade] || '';
  return `${(set.range / 1000).toFixed(1)} km · ${kind} · ${set.sweep} s to hold a contact`;
}
