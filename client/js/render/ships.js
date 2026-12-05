// Procedural low-poly warships. Every hull is generated from its class data, so
// a Fletcher really is a third the length of an Iowa and the turrets sit where
// the simulation says they do.

import * as THREE from '../../../vendor/three.module.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { buildInterior, bySection } from './interior.js';
import { sectionAt } from '../../../shared/sim.js';
import { mergeStatic, weldLoose } from './merge.js';
import { dressShip } from './textures.js';
import { loadZero } from './zeroModel.js';
import { loadSuisei } from './suiseiModel.js';
import { loadB5n } from './b5nModel.js';
import { fitTubes } from './tubes.js';
import { FUNNEL_MOUTHS, MOUTH_SAME } from './funnelMouths.js';
import { loadBf109 } from './bf109Model.js';
import { loadB29 } from './b29Model.js';
import { loadB52 } from './b52Model.js';
import { loadHeavies } from './heavyModels.js';
import { loadJu87 } from './ju87Model.js';
import { loadHellcat } from './hellcatModel.js';
import { loadAvenger } from './avengerModel.js';
import { loadDevastator } from './devastatorModel.js';
import { loadB25 } from './b25Model.js';
import { loadNavalAir } from './navalAirModel.js';
import { loadDauntless } from './dauntlessModel.js';
import { fitSeaplanes } from './seaplaneFit.js';
import { SEAPLANE_FITS } from './seaplaneFits.js';
import { composeDesign, donorsOf } from './composite.js';

/**
 * The ships built off the owner's sculpts, fetched when they are wanted.
 *
 * Each carries her hull as a few megabytes of data, and between them they are
 * forty -- nearly all of the game's weight. Imported up front, every byte of
 * that had to come down the wire before a line of the game ran, and a captain
 * on anything short of a fast line sat at "Casting off" for a minute or for
 * good. The harbour needs none of them, so they are fetched here: in the
 * background once the title screen is up, and waited for by the shipyard and
 * before a battle is joined.
 */
let buildMonsterOne;
let buildSpee, buildTakao, buildMaya, buildHood, buildKgv, buildSoyuz, buildHagen, buildMorosini, buildTillman, buildMissouri, buildRodney, buildBaltimore, buildMassachusetts, buildNorthCarolina,
  buildFuso, buildMutsu, buildAgincourt, buildKongo, buildBismarck, buildTirpitz, buildScharnhorst, buildMatsu, buildYukikaze,
  buildGrafZeppelin, buildShokaku, buildHornet, buildNimitz, buildFord, buildCdg, buildKuznetsov, buildLeviathan, buildCounty, buildIndianapolis, buildAlaska, buildDesMoines, buildBrooklyn, buildAjax, buildBorgia, buildSuzuya, buildYodo, buildMogami, buildLouisiana, buildOregon, buildScheer, buildTiconderoga, buildGuangzhou, buildBurke, buildSovremenny, buildSlava, buildLiberty, buildHiggins, buildLcm;
/**
 * The ships put together by krissShip.js off the owner's whole-ship models,
 * each builder by class once its module has loaded: every one of them is
 * built the same way (see buildModel).
 */
const KRISS = {};
/** And the carriers put together by carrier.js. */
const CARRIERS = {};
const SCULPTED = {
  // Not a ship: the Japanese, German and American carrier aircraft, off the
  // owner's sculpts. Every battle builds them to fly (planes.js) and the Shinano and
  // the Graf Zeppelin and the Enterprise carry them, so whichever ships are waited for, these
  // are too -- and they come first, ahead of the ships, when everything is
  // fetched behind the title screen.
  planes: () => Promise.all([loadZero(), loadSuisei(), loadB5n(), loadBf109(), loadJu87(),
    loadHellcat(), loadDauntless(), loadAvenger(), loadDevastator(), loadB25(), loadB29(), loadB52(), loadHeavies(), loadNavalAir()]),
  // The Admiral Scheer and her sister the Graf Spee, both off the model of the Scheer.
  scheer: () => import('./scheer.js').then((m) => { buildSpee = m.buildSpee; buildScheer = m.buildScheer; }),
  // The Takao and her sister the Maya, both off the model of the Atago.
  takao: () => import('./takao.js').then((m) => { buildTakao = m.buildTakao; buildMaya = m.buildMaya; }),
  hood: () => import('./hood.js').then((m) => { buildHood = m.buildHood; }),
  kgv: () => import('./kgv.js').then((m) => { buildKgv = m.buildKgv; }),
  soyuz: () => import('./soyuz.js').then((m) => { buildSoyuz = m.buildSoyuz; }),
  hagen: () => import('./hagen.js').then((m) => { buildHagen = m.buildHagen; }),
  morosini: () => import('./morosini.js').then((m) => { buildMorosini = m.buildMorosini; }),
  tillman: () => import('./tillman.js').then((m) => { buildTillman = m.buildTillman; }),
  // Monster One, out of the Premium Equipment store's Special department.
  monsterone: () => import('./monster.js').then((m) => { buildMonsterOne = m.buildMonsterOne; }),
  missouri: () => import('./missouri.js').then((m) => { buildMissouri = m.buildMissouri; }),
  rodney: () => import('./rodney.js').then((m) => { buildRodney = m.buildRodney; }),
  baltimore: () => import('./baltimore.js').then((m) => { buildBaltimore = m.buildBaltimore; }),
  northcarolina: () => import('./northcarolina.js').then((m) => { buildNorthCarolina = m.buildNorthCarolina; }),
  massachusetts: () => import('./massachusetts.js')
    .then((m) => { buildMassachusetts = m.buildMassachusetts; }),
  // The two Yamatos, each off her own whole-ship model (see yamato.js, musashi.js).
  yamato: () => import('./yamato.js').then((m) => { KRISS.yamato = m.buildYamato; }),
  musashi: () => import('./musashi.js').then((m) => { KRISS.musashi = m.buildMusashi; }),
  // And the super Yamato, on the Yamato's model grown (see satsuma.js).
  satsuma: () => import('./satsuma.js').then((m) => { KRISS.satsuma = m.buildSatsuma; }),
  // And the Satsuma, the Shikishima lengthened aft for a fourth turret (see satsuma2.js).
  satsuma2: () => import('./satsuma2.js').then((m) => { KRISS.satsuma2 = m.buildSatsuma2; }),
  fuso: () => import('./fuso.js').then((m) => { buildFuso = m.buildFuso; }),
  mutsu: () => import('./mutsu.js').then((m) => { buildMutsu = m.buildMutsu; }),
  nagato: () => import('./nagato.js').then((m) => { KRISS.nagato = m.buildNagato; }),
  agincourt: () => import('./agincourt.js').then((m) => { buildAgincourt = m.buildAgincourt; }),
  // And the Tiger, off the owner's models of her (see tiger.js).
  tiger: () => import('./tiger.js').then((m) => { KRISS.tiger = m.buildTiger; }),
  kongo: () => import('./kongo.js').then((m) => { buildKongo = m.buildKongo; }),
  matsu: () => import('./matsu.js').then((m) => { buildMatsu = m.buildMatsu; }),
  yukikaze: () => import('./yukikaze.js').then((m) => { buildYukikaze = m.buildYukikaze; }),
  fletcher: () => import('./fletcher.js').then((m) => { KRISS.fletcher = m.buildFletcher; }),
  evarts: () => import('./evarts.js').then((m) => { KRISS.evarts = m.buildEvarts; }),
  hclass: () => import('./hclass.js').then((m) => { KRISS.hclass = m.buildHClass; }),
  tribal: () => import('./tribal.js').then((m) => { KRISS.tribal = m.buildTribal; }),
  z1: () => import('./z1.js').then((m) => { KRISS.z1 = m.buildZ1; }),
  z57: () => import('./z57.js').then((m) => { KRISS.z57 = m.buildZ57; }),
  soldati: () => import('./soldati.js').then((m) => { KRISS.soldati = m.buildSoldati; }),
  fubuki: () => import('./fubuki.js').then((m) => { KRISS.fubuki = m.buildFubuki; }),
  tone: () => import('./tone.js').then((m) => { KRISS.tone = m.buildTone; }),
  aoba: () => import('./aoba.js').then((m) => { KRISS.aoba = m.buildAoba; }),
  agano: () => import('./agano.js').then((m) => { KRISS.agano = m.buildAgano; }),
  renown: () => import('./renown.js').then((m) => { KRISS.renown = m.buildRenown; }),
  repulse: () => import('./repulse.js').then((m) => { KRISS.repulse = m.buildRepulse; }),
  warspite: () => import('./warspite.js').then((m) => { KRISS.warspite = m.buildWarspite; }),
  revenge: () => import('./revenge.js').then((m) => { KRISS.revenge = m.buildRevenge; }),
  roma: () => import('./roma.js').then((m) => { KRISS.roma = m.buildRoma; }),
  doria: () => import('./doria.js').then((m) => { KRISS.doria = m.buildDoria; }),
  wichita: () => import('./wichita.js').then((m) => { KRISS.wichita = m.buildWichita; }),
  fargo: () => import('./fargo.js').then((m) => { KRISS.fargo = m.buildFargo; }),
  atlanta: () => import('./atlanta.js').then((m) => { KRISS.atlanta = m.buildAtlanta; }),
  pensacola: () => import('./pensacola.js').then((m) => { KRISS.pensacola = m.buildPensacola; }),
  neworleans: () => import('./neworleans.js').then((m) => { KRISS.neworleans = m.buildNewOrleans; }),
  furutaka: () => import('./furutaka.js').then((m) => { KRISS.furutaka = m.buildFurutaka; }),
  kitakami: () => import('./kitakami.js').then((m) => { KRISS.kitakami = m.buildKitakami; }),
  tenryu: () => import('./tenryu.js').then((m) => { KRISS.tenryu = m.buildTenryu; }),
  oyodo: () => import('./oyodo.js').then((m) => { KRISS.oyodo = m.buildOyodo; }),
  yubari: () => import('./yubari.js').then((m) => { KRISS.yubari = m.buildYubari; }),
  kirov: () => import('./kirov.js').then((m) => { KRISS.kirov = m.buildKirov; }),
  algerie: () => import('./algerie.js').then((m) => { KRISS.algerie = m.buildAlgerie; }),
  hannover: () => import('./hannover.js').then((m) => { KRISS.hannover = m.buildHannover; }),
  ushakov: () => import('./ushakov.js').then((m) => { KRISS.ushakov = m.buildUshakov; }),
  sevastopol: () => import('./sevastopol.js').then((m) => { KRISS.sevastopol = m.buildSevastopol; }),
  chapayev: () => import('./chapayev.js').then((m) => { KRISS.chapayev = m.buildChapayev; }),
  vanguard: () => import('./vanguard.js').then((m) => { KRISS.vanguard = m.buildVanguard; }),
  b65: () => import('./b65.js').then((m) => { KRISS.b65 = m.buildB65; }),
  napoli: () => import('./napoli.js').then((m) => { KRISS.napoli = m.buildNapoli; }),
  sanmartin: () => import('./sanmartin.js').then((m) => { KRISS.sanmartin = m.buildSanMartin; }),
  conde: () => import('./conde.js').then((m) => { KRISS.conde = m.buildConde; }),
  lorraine: () => import('./lorraine.js').then((m) => { KRISS.lorraine = m.buildLorraine; }),
  kurfurst: () => import('./kurfurst.js').then((m) => { KRISS.kurfurst = m.buildKurfurst; }),
  hildebrand: () => import('./hildebrand.js').then((m) => { KRISS.hildebrand = m.buildHildebrand; }),
  beowulf: () => import('./beowulf.js').then((m) => { KRISS.beowulf = m.buildBeowulf; }),
  frithjof: () => import('./frithjof.js').then((m) => { KRISS.frithjof = m.buildFrithjof; }),
  stalingrad: () => import('./stalingrad.js').then((m) => { KRISS.stalingrad = m.buildStalingrad; }),
  tosa: () => import('./tosa.js').then((m) => { KRISS.tosa = m.buildTosa; }),
  aki: () => import('./aki.js').then((m) => { KRISS.aki = m.buildAki; }),
  dido: () => import('./dido.js').then((m) => { KRISS.dido = m.buildDido; }),
  puertorico: () => import('./puertorico.js').then((m) => { KRISS.puertorico = m.buildPuertoRico; }),
  balao: () => import('./balao.js').then((m) => { KRISS.balao = m.buildBalao; }),
  akizuki: () => import('./akizuki.js').then((m) => { KRISS.akizuki = m.buildAkizuki; }),
  arkhangelsk: () => import('./arkhangelsk.js').then((m) => { KRISS.arkhangelsk = m.buildArkhangelsk; }),
  fiji: () => import('./fiji.js').then((m) => { KRISS.fiji = m.buildFiji; }),
  lion: () => import('./lion.js').then((m) => { KRISS.lion = m.buildLion; }),
  gato: () => import('./gato.js').then((m) => { KRISS.gato = m.buildGato; }),
  i53: () => import('./i53.js').then((m) => { KRISS.i53 = m.buildI53; }),
  cleveland: () => import('./cleveland.js').then((m) => { KRISS.cleveland = m.buildCleveland; }),
  sboat: () => import('./sboat.js').then((m) => { KRISS.sboat = m.buildSboat; }),
  surcouf: () => import('./surcouf.js').then((m) => { KRISS.surcouf = m.buildSurcouf; }),
  // The Iowa, off the owner's model of her sister the Missouri (see
  // iowaModel.js); iowa.js, her hull lofted through her lines, is what she
  // was drawn as before.
  iowa: () => import('./iowaModel.js').then((m) => { KRISS.iowa = m.buildIowaModel; }),
  trento: () => import('./trento.js').then((m) => { KRISS.trento = m.buildTrento; }),
  nakhimov: () => import('./nakhimov.js').then((m) => { KRISS.nakhimov = m.buildNakhimov; }),
  maine: () => import('./maine.js').then((m) => { KRISS.maine = m.buildMaine; }),
  nevada: () => import('./nevada.js').then((m) => { KRISS.nevada = m.buildNevada; }),
  ironduke: () => import('./ironduke.js').then((m) => { KRISS.ironduke = m.buildIronDuke; }),
  g3: () => import('./g3.js').then((m) => { KRISS.g3 = m.buildG3; }),
  n3: () => import('./n3.js').then((m) => { KRISS.n3 = m.buildN3; }),
  pt: () => import('./pt.js').then((m) => { KRISS.pt = m.buildPt; }),
  wasp: () => import('./wasp.js').then((m) => { CARRIERS.wasp = m.buildWasp; }),
  ryujo: () => import('./ryujo.js').then((m) => { CARRIERS.ryujo = m.buildRyujo; }),
  midwaycv: () => import('./midwaycv.js').then((m) => { CARRIERS.midwaycv = m.buildMidwayCV; }),
  bearn: () => import('./bearn.js').then((m) => { CARRIERS.bearn = m.buildBearn; }),
  aquila: () => import('./aquila.js').then((m) => { CARRIERS.aquila = m.buildAquila; }),
  tennessee: () => import('./tennessee.js').then((m) => { KRISS.tennessee = m.buildTennessee; }),
  shimakaze: () => import('./shimakaze.js').then((m) => { KRISS.shimakaze = m.buildShimakaze; }),
  yugumo: () => import('./yugumo.js').then((m) => { KRISS.yugumo = m.buildYugumo; }),
  samidare: () => import('./samidare.js').then((m) => { KRISS.samidare = m.buildSamidare; }),
  dunkerque: () => import('./dunkerque.js').then((m) => { KRISS.dunkerque = m.buildDunkerque; }),
  texas: () => import('./texas.js').then((m) => { KRISS.texas = m.buildTexas; }),
  newmexico: () => import('./newmexico.js').then((m) => { KRISS.newmexico = m.buildNewMexico; }),
  maryland: () => import('./maryland.js').then((m) => { KRISS.maryland = m.buildMaryland; }),
  pennsylvania: () => import('./pennsylvania.js').then((m) => { KRISS.pennsylvania = m.buildPennsylvania; }),
  ise: () => import('./ise.js').then((m) => { KRISS.ise = m.buildIse; }),
  hyuga: () => import('./hyuga.js').then((m) => { KRISS.hyuga = m.buildHyuga; }),
  owari: () => import('./owari.js').then((m) => { KRISS.owari = m.buildOwari; }),
  amagi: () => import('./amagi.js').then((m) => { KRISS.amagi = m.buildAmagi; }),
  type7c: () => import('./type7c.js').then((m) => { KRISS.type7c = m.buildType7c; }),
  type7c41: () => import('./type7c41.js').then((m) => { KRISS.type7c41 = m.buildType7c41; }),
  uclass3: () => import('./uclass3.js').then((m) => { KRISS.uclass3 = m.buildUclass3; }),
  implacable: () => import('./implacable.js').then((m) => { CARRIERS.implacable = m.buildImplacable; }),
  illustrious: () => import('./illustrious.js').then((m) => { CARRIERS.illustrious = m.buildIllustrious; }),
  hosho: () => import('./hosho.js').then((m) => { CARRIERS.hosho = m.buildHosho; }),
  soryu: () => import('./soryu.js').then((m) => { CARRIERS.soryu = m.buildSoryu; }),
  akagi: () => import('./akagi.js').then((m) => { CARRIERS.akagi = m.buildAkagi; }),
  taiho: () => import('./taiho.js').then((m) => { CARRIERS.taiho = m.buildTaiho; }),
  essex: () => import('./essex.js').then((m) => { CARRIERS.essex = m.buildEssex; }),
  lexington: () => import('./lexington.js').then((m) => { CARRIERS.lexington = m.buildLexington; }),
  ranger: () => import('./ranger.js').then((m) => { CARRIERS.ranger = m.buildRanger; }),
  enterprise: () => import('./enterprise.js').then((m) => { CARRIERS.enterprise = m.buildEnterprise; }),
  shinano: () => import('./shinano.js').then((m) => { CARRIERS.shinano = m.buildShinano; }),
  victory: () => import('./victory.js').then((m) => { KRISS.victory = m.buildVictory; }),
  bismarck: () => import('./bismarck.js')
    .then((m) => { buildBismarck = m.buildBismarck; buildTirpitz = m.buildTirpitz; }),
  scharnhorst: () => import('./scharnhorst.js').then((m) => { buildScharnhorst = m.buildScharnhorst; }),
  richelieu: () => import('./richelieu.js').then((m) => { KRISS.richelieu = m.buildRichelieu; }),
  hipper: () => import('./hipper.js').then((m) => { KRISS.hipper = m.buildHipper; }),
  grafzeppelin: () => import('./grafzeppelin.js').then((m) => { buildGrafZeppelin = m.buildGrafZeppelin; }),
  shokaku: () => import('./shokaku.js').then((m) => { buildShokaku = m.buildShokaku; }),
  hornet: () => import('./hornet.js').then((m) => { buildHornet = m.buildHornet; }),
  nimitz: () => import('./nimitz.js').then((m) => { buildNimitz = m.buildNimitz; }),
  ford: () => import('./ford.js').then((m) => { buildFord = m.buildFord; }),
  cdg: () => import('./cdg.js').then((m) => { buildCdg = m.buildCdg; }),
  kuznetsov: () => import('./kuznetsov.js').then((m) => { buildKuznetsov = m.buildKuznetsov; }),
  leviathan: () => import('./leviathan.js').then((m) => { buildLeviathan = m.buildLeviathan; }),
  county: () => import('./county.js').then((m) => { buildCounty = m.buildCounty; }),
  indianapolis: () => import('./indianapolis.js').then((m) => { buildIndianapolis = m.buildIndianapolis; }),
  alaska: () => import('./alaska.js').then((m) => { buildAlaska = m.buildAlaska; }),
  desmoines: () => import('./desmoines.js').then((m) => { buildDesMoines = m.buildDesMoines; }),
  ajax: () => import('./ajax.js').then((m) => { buildAjax = m.buildAjax; }),
  borgia: () => import('./borgia.js').then((m) => { buildBorgia = m.buildBorgia; }),
  suzuya: () => import('./suzuya.js').then((m) => { buildSuzuya = m.buildSuzuya; }),
  yodo: () => import('./yodo.js').then((m) => { buildYodo = m.buildYodo; }),
  mogami: () => import('./mogami.js').then((m) => { buildMogami = m.buildMogami; }),
  louisiana: () => import('./louisiana.js').then((m) => { buildLouisiana = m.buildLouisiana; }),
  oregon: () => import('./oregon.js').then((m) => { buildOregon = m.buildOregon; }),
  brooklyn: () => import('./brooklyn.js').then((m) => { buildBrooklyn = m.buildBrooklyn; }),
  ticonderoga: () => import('./ticonderoga.js').then((m) => { buildTiconderoga = m.buildTiconderoga; }),
  guangzhou: () => import('./guangzhou.js').then((m) => { buildGuangzhou = m.buildGuangzhou; }),
  burke: () => import('./burke.js').then((m) => { buildBurke = m.buildBurke; }),
  sovremenny: () => import('./sovremenny.js').then((m) => { buildSovremenny = m.buildSovremenny; }),
  slava: () => import('./slava.js').then((m) => { buildSlava = m.buildSlava; }),
  liberty: () => import('./liberty.js').then((m) => { buildLiberty = m.buildLiberty; }),
  higgins: () => import('./higgins.js').then((m) => { buildHiggins = m.buildHiggins; }),
  lcm: () => import('./vehicles.js').then((m) => { buildLcm = m.buildLcm; }),
};
// The module each class is drawn by, where it is not her own name.
const SCULPT_OF = { tirpitz: 'bismarck', spee: 'scheer', maya: 'takao' };
const fetched = new Map();
const ready = new Set();
// When each fetch last failed. With no signal every ask fails at once, and
// the battle asks again every frame for a hull it is drawing as a stand-in:
// one that failed is not asked for again until this has gone by.
const failed = new Map();
const RETRY = 15000;

function sculptOf(classId) {
  const k = SCULPT_OF[classId] || classId;
  return SCULPTED[k] ? k : null;
}

/** What has to be fetched before a class can be built. The Shinano and the
 *  Shokaku carry the aircraft on their decks and in their hangars. */
function needs(classId) {
  // A design off the Modding screen is drawn from the ships her parts came
  // off (composite.js): every one of them has to be in first.
  const design = SHIP_CLASSES[classId]?.custom;
  if (design) return [...new Set(donorsOf(SHIP_CLASSES[classId]).flatMap(needs))];
  const k = sculptOf(classId);
  return [...(k ? [k] : []), ...(['wasp', 'ryujo', 'midwaycv', 'bearn', 'aquila', 'shinano', 'shokaku', 'hosho', 'soryu', 'akagi', 'taiho', 'hornet', 'nimitz', 'ford', 'cdg', 'kuznetsov', 'essex', 'lexington', 'ranger', 'enterprise', 'surcouf', 'illustrious', 'aki', 'hyuga'].includes(classId) || SEAPLANE_FITS[classId] ? ['planes'] : [])];
}

/** Whether a class can be built now, without waiting for anything. */
export function shipReady(classId) {
  return needs(classId).every((k) => ready.has(k));
}

/** Whether a battle with these classes in it can be joined now: every one of
 *  them, and the aircraft every battle builds to fly (planes.js). */
export function fleetReady(classIds) {
  return ready.has('planes') && classIds.every(shipReady);
}

/**
 * Fetch whatever these classes need -- every sculpted ship, given none -- and
 * resolve when all of it is in. `onEach(done, of)` is told as each one lands.
 * A fetch that fails is forgotten, so the next ask tries it again -- or, for
 * an ask made `quiet` (a hull drawn as a stand-in, asked after every frame),
 * the next one after RETRY.
 */
export function loadShips(classIds = Object.keys(SCULPTED), onEach = null, { quiet = false, background = false } = {}) {
  const keys = [...new Set(['planes', ...classIds.flatMap(needs)])];
  let done = 0;
  // Anything asked for in earnest holds back what is only fetched for later
  // -- the preload behind the title screen, and the offline worker saving
  // every file -- until it is in: on a slow line they shared it four ways,
  // and the ships a battle was waiting on came down at a quarter of it.
  const wanted = !background && keys.some((k) => !ready.has(k));
  if (wanted) holdBackground(+1);
  const all = Promise.all(keys.map((k) => {
    if (!fetched.has(k)) {
      if (quiet && Date.now() - (failed.get(k) || -Infinity) < RETRY) {
        return Promise.reject(new Error(`Steel Currents: ${k} could not be fetched`));
      }
      fetched.set(k, SCULPTED[k]().then(() => { ready.add(k); failed.delete(k); },
        (e) => { fetched.delete(k); failed.set(k, Date.now()); throw e; }));
    }
    return fetched.get(k).then(() => { done++; onEach?.(done, keys.length); });
  }));
  if (wanted) all.finally(() => holdBackground(-1)).catch(() => {});
  return all;
}

// How many earnest asks are outstanding, and the preload's wait for none.
let wantedNow = 0;
let clear = null;
function holdBackground(d) {
  const was = wantedNow;
  wantedNow += d;
  const worker = typeof navigator !== 'undefined' && navigator.serviceWorker?.controller;
  if (!was && wantedNow) worker?.postMessage({ t: 'hold' });
  if (was && !wantedNow) {
    worker?.postMessage({ t: 'go' });
    clear?.();
    clear = null;
  }
}
/**
 * Hold everything fetched only for later -- the offline worker saving every
 * hull, the preload -- for as long as a battle is being fought. A hull the
 * battle itself is waiting on (a stand-in being replaced) still comes down.
 */
let quiet = false;
export function quietDuringBattle(on) {
  on = !!on;
  if (on === quiet) return;
  quiet = on;
  holdBackground(on ? +1 : -1);
}
function lineClear() {
  if (!wantedNow) return Promise.resolve();
  return new Promise((resolve) => {
    const before = clear;
    clear = () => { before?.(); resolve(); };
  });
}

/**
 * Fetch, behind the title screen, what every battle needs: the aircraft.
 *
 * It used to import every sculpted ship here, one after another, so the yard
 * and the first battle found them in. But an imported module is never let go
 * of, and a hull is megabytes of data: by the time the preload had run, the
 * page was holding four hundred megabytes of ships nobody had asked for --
 * which is what took a phone or a tablet down in the middle of a one-on-one.
 * A ship is now brought in when she is wanted (the yard, the briefing, a
 * battle), and the files themselves are still kept on the device by the
 * service worker (client/sw.js), so that is a read from disk, not the line.
 */
export async function preloadShips() {
  await lineClear();
  try { await loadShips([], null, { background: true }); } catch { /* tried again when it is wanted */ }
}

const PALETTE = {
  hull: 0x8e969d,
  hullDark: 0x767e85,
  deck: 0x6f767d,
  boot: 0x2b3138,
  antifoul: 0x7c2c23,
  super: 0x9aa2a9,
  turret: 0x8b9299,
  turretTop: 0x40454b,
  barrel: 0x5e646a,
  funnel: 0x7a8188,
  funnelCap: 0x2c3035,
  mast: 0x585e64,
  flightDeck: 0x676d73,
  stripe: 0xd9dde0,
  plane: 0x2f4d7a,
  wood: 0x8a7a5f,
};

function mat(color, opts = {}) {
  return new THREE.MeshStandardMaterial({
    color, flatShading: true, roughness: opts.roughness ?? 0.78,
    metalness: opts.metalness ?? 0.08, ...opts.extra,
  });
}

const MATS = {};
function sharedMat(key, color, opts) {
  if (!MATS[key]) MATS[key] = mat(color, opts);
  return MATS[key];
}

/** Half-beam at normalised station t (-1 stern .. +1 bow). */
function halfBeamAt(t, beam, type) {
  const b = beam * 0.5;
  if (t >= 0) {
    // Fine entry forward; carriers and battleships carry their beam further aft.
    const start = type === 'CV' ? 0.62 : 0.42;
    if (t <= start) return b;
    const k = (t - start) / (1 - start);
    return b * Math.max(0.04, 1 - Math.pow(k, 1.7));
  }
  const a = -t;
  if (a <= 0.72) return b * (1 - 0.06 * a);
  const k = (a - 0.72) / 0.28;
  return b * (0.94 - 0.42 * Math.pow(k, 1.4));
}

/**
 * Builds the hull as three stacked strips: antifouling below the waterline, the
 * boot topping stripe at it, and painted freeboard above.
 */
function buildHull(cls) {
  const { length: L, beam: B, draft: D } = cls.hull;
  const type = cls.type;
  const freeboard = type === 'DD' ? 5.5 : type === 'CV' ? 12 : 8.5 + B * 0.08;
  const stations = 34;
  const group = new THREE.Group();

  const rings = [];
  for (let i = 0; i <= stations; i++) {
    const t = -1 + (2 * i) / stations;
    const z = (t * L) / 2;
    const w = halfBeamAt(t, B, type);
    // Sheer: the deck rises toward the bow, as on any real hull.
    const sheer = freeboard + Math.pow(Math.max(0, t), 2) * (type === 'CV' ? 0.6 : 2.4);
    const keelRise = Math.pow(Math.abs(t), 3.2) * D * 0.85;
    rings.push({ z, w, deckY: sheer, keelY: -D + keelRise, keelW: Math.max(0.5, w * 0.22) });
  }

  // Her plating is built in bands, one per compartment, rather than as one
  // sheet from stem to stern. It is the same geometry either way -- but a
  // compartment blown out of her can only have its plating taken off if that
  // plating is its own mesh. See interior.js.
  const bandOf = (t) => sectionAt(t);
  const build = (yTop, yBot, wTopKey, wBotKey, color, key) => {
    const bands = new Map();
    for (let i = 0; i < stations; i++) {
      const a = rings[i], b = rings[i + 1];
      const t = -1 + (2 * (i + 0.5)) / stations;
      const band = bandOf(t);
      let pos = bands.get(band);
      if (!pos) bands.set(band, (pos = []));
      for (const side of [1, -1]) {
        const ax = a[wTopKey] * side, bx = b[wTopKey] * side;
        const ax2 = a[wBotKey] * side, bx2 = b[wBotKey] * side;
        const ay = yTop(a), by = yTop(b), ay2 = yBot(a), by2 = yBot(b);
        // Wound so each face looks outboard: these were the other way round,
        // which turned the plating's faces in towards the keel, so it was
        // culled from outside and a generated hull was drawn hollow -- every
        // compartment in her showing through her sides.
        if (side === 1) {
          pos.push(ax, ay, a.z, bx2, by2, b.z, ax2, ay2, a.z);
          pos.push(ax, ay, a.z, bx, by, b.z, bx2, by2, b.z);
        } else {
          pos.push(ax, ay, a.z, ax2, ay2, a.z, bx2, by2, b.z);
          pos.push(ax, ay, a.z, bx2, by2, b.z, bx, by, b.z);
        }
      }
    }
    const out = [];
    for (const pos of bands.values()) {
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
      geo.computeVertexNormals();
      out.push(new THREE.Mesh(geo, sharedMat(key + cls.id, color)));
    }
    return out;
  };

  // Freeboard, boot topping and underwater body.
  for (const m of build((r) => r.deckY, () => 0.9, 'w', 'w', PALETTE.hull, 'hull')) group.add(m);
  for (const m of build(() => 0.9, () => -0.9, 'w', 'w', PALETTE.boot, 'boot')) group.add(m);
  for (const m of build(() => -0.9, (r) => r.keelY, 'w', 'keelW', PALETTE.antifoul, 'anti')) group.add(m);

  // Deck plating, in the same bands.
  const deckBands = new Map();
  for (let i = 0; i < stations; i++) {
    const a = rings[i], b = rings[i + 1];
    const band = bandOf(-1 + (2 * (i + 0.5)) / stations);
    let deckPos = deckBands.get(band);
    if (!deckPos) deckBands.set(band, (deckPos = []));
    // Wound to face up, for the same reason as the plating above.
    deckPos.push(-a.w, a.deckY, a.z, b.w, b.deckY, b.z, a.w, a.deckY, a.z);
    deckPos.push(-a.w, a.deckY, a.z, -b.w, b.deckY, b.z, b.w, b.deckY, b.z);
  }
  for (const deckPos of deckBands.values()) {
    const deckGeo = new THREE.BufferGeometry();
    deckGeo.setAttribute('position', new THREE.Float32BufferAttribute(deckPos, 3));
    deckGeo.computeVertexNormals();
    group.add(new THREE.Mesh(deckGeo, sharedMat('deck' + cls.id, PALETTE.deck)));
  }

  return { group, freeboard, rings };
}

/**
 * The same lines `buildHull` generates, as the three functions the interior
 * builder wants: her half-breadth at a station and a height, her keel, and her
 * deck. Written once here rather than twice, so the inside of a generated hull
 * cannot drift out of the plating that is drawn round it.
 */
function genericHull(cls, freeboard) {
  const { length: L, beam: B, draft: D } = cls.hull;
  const type = cls.type;
  const sheer = (t) => freeboard + Math.pow(Math.max(0, t), 2) * (type === 'CV' ? 0.6 : 2.4);
  const keelY = (t) => -D + Math.pow(Math.abs(t), 3.2) * D * 0.85;
  return {
    loa: L,
    sheer,
    keelY,
    // The plating is a straight-sided ring at each station, so the half-breadth
    // does not vary with height except right down on the keel, where the strake
    // tucks in to the flat of the bottom.
    shellAt: (t, y) => {
      const w = halfBeamAt(t, B, type);
      const k = keelY(t);
      if (y <= k) return 0;
      if (y >= -0.9) return w;
      return Math.max(0.5, w * 0.22) + (w - Math.max(0.5, w * 0.22)) * ((y - k) / Math.max(0.1, -0.9 - k));
    },
  };
}

function box(w, h, d, color, key) {
  return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), sharedMat(key, color));
}

function cyl(rt, rb, h, color, key, seg = 10) {
  return new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), sharedMat(key, color));
}

/** One rotating main-battery turret with its barrels. */
function buildTurret(cls, spec, deckY) {
  const cal = cls.gun.caliber / 1000;
  // A 16-inch triple sits on an 11 m barbette; a 5-inch twin on about 3 m.
  const scale = Math.max(0.8, cal * 9);
  const g = new THREE.Group();
  const barbette = cyl(scale * 1.5, scale * 1.6, 1.6, PALETTE.turret, 'bar' + cls.id, 12);
  barbette.position.y = 0.8;
  g.add(barbette);

  const face = box(scale * 2.7, scale * 1.7, scale * 3.4, PALETTE.turret, 'tur' + cls.id);
  face.position.y = 1.6 + scale * 0.85;
  g.add(face);
  const roof = box(scale * 2.5, 0.35, scale * 3.1, PALETTE.turretTop, 'turt' + cls.id);
  roof.position.y = 1.6 + scale * 1.7;
  g.add(roof);

  const barrelLen = cal * 47;
  for (let i = 0; i < spec.guns; i++) {
    const off = (i - (spec.guns - 1) / 2) * scale * 0.95;
    const b = cyl(cal * 0.85, cal * 1.05, barrelLen, PALETTE.barrel, 'brl' + cls.id, 8);
    b.rotation.x = Math.PI / 2;
    b.position.set(off, 1.6 + scale * 0.85, scale * 1.7 + barrelLen / 2);
    g.add(b);
    // A hint of muzzle recoil geometry keeps the silhouette from looking like pipes.
    const cap = cyl(cal * 1.0, cal * 1.0, cal * 1.8, PALETTE.turretTop, 'cap' + cls.id, 8);
    cap.rotation.x = Math.PI / 2;
    cap.position.set(off, 1.6 + scale * 0.85, scale * 1.7 + barrelLen - cal);
    g.add(cap);
  }
  g.position.set(spec.x, deckY, spec.z);
  g.rotation.y = spec.angle;
  return g;
}

function addSuperstructure(group, cls, deckY) {
  const { length: L, beam: B } = cls.hull;
  const s = cls.hull.superstructure;
  const type = cls.type;

  if (type === 'CV') {
    // Flight deck first: a slab wider than the hull, then the island to starboard.
    const deck = box(B * 1.12, 1.1, L * 0.97, PALETTE.flightDeck, 'fd' + cls.id);
    deck.position.set(0, deckY + 1.2, L * 0.01);
    group.add(deck);
    const stripe = box(0.9, 0.2, L * 0.72, PALETTE.stripe, 'st' + cls.id);
    stripe.position.set(-B * 0.06, deckY + 1.85, 0);
    group.add(stripe);

    const island = box(B * 0.22, 9, L * 0.16, PALETTE.super, 'isl' + cls.id);
    island.position.set(B * 0.42, deckY + 6.5, L * 0.06);
    group.add(island);
    const bridge = box(B * 0.16, 3.4, L * 0.07, PALETTE.super, 'ibr' + cls.id);
    bridge.position.set(B * 0.42, deckY + 12.4, L * 0.1);
    group.add(bridge);
    const stack = box(B * 0.15, 7, L * 0.05, PALETTE.funnel, 'ifn' + cls.id);
    stack.position.set(B * 0.44, deckY + 12, L * 0.0);
    group.add(stack);
    const mast = cyl(0.25, 0.4, 16, PALETTE.mast, 'imt' + cls.id, 6);
    mast.position.set(B * 0.42, deckY + 20, L * 0.03);
    group.add(mast);

    // Aircraft parked on deck, the detail that makes a carrier read as a carrier.
    for (let i = 0; i < 6; i++) {
      const plane = new THREE.Group();
      const body = box(1.1, 0.9, 8.5, PALETTE.plane, 'pl' + cls.id);
      const wing = box(10.5, 0.4, 1.9, PALETTE.plane, 'pl' + cls.id);
      wing.position.z = 0.6;
      const tail = box(3.4, 0.35, 1.2, PALETTE.plane, 'pl' + cls.id);
      tail.position.z = -3.6;
      plane.add(body, wing, tail);
      plane.position.set(
        (i % 2 === 0 ? -1 : 1) * B * 0.24,
        deckY + 2.3,
        -L * 0.34 + Math.floor(i / 2) * L * 0.16,
      );
      plane.rotation.y = (i % 2 === 0 ? -1 : 1) * 0.22;
      group.add(plane);
    }
    return;
  }

  const superWidth = B * 0.62;
  // The deckhouses stand clear of her turrets. They used to go at the same
  // fractions of her length whatever she carried, which suits nobody's real
  // layout: a Baltimore's second turret and her third were built into them.
  // Each is drawn over the longest stretch of its own part of the deck that
  // no barbette stands on, and where there is none to speak of, as it was.
  const tr = Math.max(0.8, ((cls.gun?.caliber || 127) / 1000) * 9) * 1.6 + 1.5;
  const zones = (cls.turrets || []).map((t) => [t.z - tr, t.z + tr]);
  const clearOf = (lo, hi) => {
    let parts = [[lo, hi]];
    for (const [a, b] of zones) {
      parts = parts.flatMap(([p, q]) => (b <= p || a >= q ? [[p, q]]
        : [[p, Math.min(q, a)], [Math.max(p, b), q]].filter(([x, y]) => y - x > 0.5)));
    }
    const best = parts.sort((x, y) => (y[1] - y[0]) - (x[1] - x[0]))[0];
    return best && best[1] - best[0] >= (hi - lo) * 0.35 ? best : [lo, hi];
  };
  const [f0, f1] = clearOf(L * 0.04, L * 0.24);
  const fz = (f0 + f1) / 2;
  const fLen = Math.min(L * 0.16, f1 - f0);
  // Forward superstructure block and bridge tower.
  const fwd = box(superWidth, 6 * s, fLen, PALETTE.super, 'sfw' + cls.id);
  fwd.position.set(0, deckY + 3 * s, fz);
  group.add(fwd);
  const fUp = Math.min(fz + L * 0.02, fz + fLen / 2 - L * 0.0375);
  const bridge = box(superWidth * 0.78, 4.5 * s, Math.min(L * 0.075, fLen * 0.7), PALETTE.super, 'sbr' + cls.id);
  bridge.position.set(0, deckY + 6 * s + 2.2 * s, fUp);
  group.add(bridge);
  const conning = box(superWidth * 0.5, 3.4 * s, Math.min(L * 0.045, fLen * 0.45), PALETTE.super, 'scn' + cls.id);
  conning.position.set(0, deckY + 10.5 * s + 1.6 * s, fUp);
  group.add(conning);

  // Director on top, then a lattice mast.
  const dir = cyl(1.5 * s, 1.7 * s, 2.2 * s, PALETTE.turretTop, 'dir' + cls.id, 8);
  dir.position.set(0, deckY + 14 * s, fUp);
  group.add(dir);
  const mastH = (type === 'BB' ? 26 : type === 'DD' ? 16 : 20) * (0.7 + s * 0.3);
  const mast = cyl(0.22, 0.5, mastH, PALETTE.mast, 'mst' + cls.id, 6);
  mast.position.set(0, deckY + 14 * s + mastH / 2, fUp - L * 0.015);
  group.add(mast);
  const yard = box(B * 0.5, 0.25, 0.25, PALETTE.mast, 'yrd' + cls.id);
  yard.position.set(0, deckY + 14 * s + mastH * 0.78, fUp - L * 0.015);
  group.add(yard);
  // Radar array: the aerial that separates a 1944 refit from a 1939 ship.
  const radar = box(B * 0.2, 2.4, 0.3, PALETTE.mast, 'rdr' + cls.id);
  radar.position.set(0, deckY + 14 * s + mastH * 0.95, fUp - L * 0.015);
  group.add(radar);

  // Funnels.
  const funnels = type === 'DD' ? 2 : type === 'BB' ? 1 : 2;
  for (let i = 0; i < funnels; i++) {
    const fz = funnels === 1 ? L * 0.02 : L * (0.06 - i * 0.16);
    const fh = 8 * s;
    const f = cyl(B * 0.11, B * 0.13, fh, PALETTE.funnel, 'fnl' + cls.id, 10);
    f.position.set(0, deckY + fh / 2 + 1.5, fz);
    f.rotation.x = -0.05;
    group.add(f);
    const cap = cyl(B * 0.115, B * 0.115, 0.8, PALETTE.funnelCap, 'fcp' + cls.id, 10);
    cap.position.set(0, deckY + fh + 1.6, fz);
    group.add(cap);
  }

  // Aft deckhouse, clear of the after turrets the same way.
  const [a0, a1] = clearOf(-L * 0.28, -L * 0.1);
  const aft = box(superWidth * 0.85, 4.4 * s, Math.min(L * 0.12, a1 - a0), PALETTE.super, 'saf' + cls.id);
  aft.position.set(0, deckY + 2.2 * s, (a0 + a1) / 2);
  group.add(aft);

  // Secondary and AA mounts along the waist. Each is its own group, because
  // each of them trains: a gun that cannot be pointed is scenery.
  const aaMounts = [];
  const aaCount = type === 'BB' ? 8 : type === 'DD' ? 3 : 6;
  for (let i = 0; i < aaCount; i++) {
    for (const side of [-1, 1]) {
      const z = L * (0.24 - (i / aaCount) * 0.5);
      const mount = new THREE.Group();
      mount.position.set(side * B * 0.38, deckY + 1.2, z);
      mount.rotation.y = side * 1.2;
      mount.userData.dynamic = true;
      mount.userData.rest = mount.rotation.y;
      group.add(mount);
      aaMounts.push(mount);
      mount.add(cyl(1.1, 1.3, 1.6, PALETTE.turretTop, 'aa' + cls.id, 8));
      const barrels = box(0.35, 0.35, 3.2, PALETTE.barrel, 'aab' + cls.id);
      barrels.position.set(0, 0.9, 1.4);
      mount.add(barrels);
    }
  }
  group.userData.aaMounts = aaMounts;

  // Torpedo tubes on the centreline for the ships that carry them. They train
  // on their own ring, so the bank is a group of its own too.
  const torpMounts = [];
  if (cls.torpedoes) {
    for (const m of cls.torpedoes.mounts) {
      const bank = new THREE.Group();
      bank.position.set(m.x, deckY + 1.6, m.z);
      bank.rotation.y = m.angle;
      bank.userData.dynamic = true;
      bank.userData.rest = m.angle;
      group.add(bank);
      torpMounts.push(bank);
      bank.add(box(2.6, 1.8, 7.5, PALETTE.turretTop, 'tt' + cls.id));
    }
  }
  group.userData.torpMounts = torpMounts;
}

function addRailings(group, cls, rings, deckY) {
  const pts = [];
  for (const side of [-1, 1]) {
    for (let i = 1; i < rings.length; i++) {
      const a = rings[i - 1], b = rings[i];
      pts.push(a.w * side, a.deckY + 1.1, a.z, b.w * side, b.deckY + 1.1, b.z);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
  const line = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: 0xb9c1c8, transparent: true, opacity: 0.5 }));
  group.add(line);
}

/**
 * @returns {{group: THREE.Group, turrets: THREE.Group[], length:number, beam:number, deckY:number}}
 */
/**
 * Put a ship's close-range mountings in the order her datasheet names them.
 *
 * Everything that addresses one light mounting -- the arsenal panel, the sight
 * a captain stands at, the simulation that decides whether it can bear --
 * numbers them by flattening her datasheet's light battery, gun type by gun
 * type. A model built from that datasheet comes out in the same order for
 * nothing; a model whose light guns were placed by hand does not, and then
 * pressing the third Bofors puts the camera on a mounting somewhere else on
 * the ship.
 *
 * So the built mountings are matched to the named ones by where they actually
 * stand, and handed back in the datasheet's order. Every ship carries every
 * mounting her sheet names her with, and a check says so; where one did not,
 * the slot would be left empty rather than filled with the nearest wrong gun,
 * and the sight falls back to the datasheet's own position.
 */
function orderLightMounts(cls, built) {
  const named = [];
  for (const g of (cls.aa && cls.aa.guns) || []) for (const m of g.mounts) named.push(m);
  if (!named.length || !built || !built.length) return built || [];
  const at = new THREE.Vector3();
  const where = built.map((m) => {
    m.updateWorldMatrix(true, false);
    at.setFromMatrixPosition(m.matrixWorld);
    return { m, x: at.x, z: at.z };
  });
  const taken = new Set();
  return named.map((spec) => {
    let best = null;
    let bestD = 3.0;
    for (let i = 0; i < where.length; i++) {
      if (taken.has(i)) continue;
      const d = Math.hypot(where[i].x - (spec.x || 0), where[i].z - spec.z);
      if (d < bestD) { bestD = d; best = i; }
    }
    if (best === null) return null;
    taken.add(best);
    return where[best].m;
  });
}

export function buildShip(classId) {
  const built = buildShipModel(classId);
  if (shipReady(classId)) laySoot(built.group, classId);
  weldLoose(built.group, handedOver(built));
  lighten(built.group);
  return built;
}

/**
 * How light, on average, a ship is drawn: the linear luminance of her paint
 * over all of her, the lighter ships' own -- a cruiser in light grey, a
 * Kriegsmarine destroyer. A ship painted darker -- a submarine's black,
 * Measure 21's navy blue, the Imperial Navy's grey -- drew as a black shape on
 * the sea with every gun and platform on her lost in it; she is lifted to it,
 * by no more than MAX_LIFT. A ship already that light is drawn as painted.
 */
export const LIGHT_SHIP = 0.33;
const MAX_LIFT = 8;
/** The mean luminance of a geometry's own colours, worked out once. */
const VC_MEAN = new WeakMap();
const lum = (r, g, b) => 0.2126 * r + 0.7152 * g + 0.0722 * b;
function vcMean(geo) {
  if (VC_MEAN.has(geo)) return VC_MEAN.get(geo);
  const c = geo.getAttribute('color');
  const p = geo.getAttribute('position');
  let v = 1;
  if (c && c.count) {
    // What is seen of her: her paint over the waterline. The red under it is
    // most of a hull's points and none of what anyone looks at.
    let sum = 0, n = 0, all = 0;
    for (let i = 0; i < c.count; i++) {
      const l = lum(c.getX(i), c.getY(i), c.getZ(i));
      all += l;
      if (p && p.getY(i) < 0.3) continue;
      sum += l; n++;
    }
    v = n ? sum / n : all / c.count;
  }
  VC_MEAN.set(geo, v);
  return v;
}
/** Whether a mesh is part of what is seen of her: not her insides, nothing see-through. */
function outside(o, group) {
  for (let n = o; n && n !== group; n = n.parent) if (n.userData && n.userData.inside) return false;
  return o.name !== 'funnel mouths';
}

/**
 * Lift a dark ship's paint, all of it in proportion, until she is as light on
 * average as LIGHT_SHIP: her colours keep their order, so her boot topping is
 * still darker than her side and her deck than her plating. Her materials are
 * her own copies, so no other ship is changed by it.
 */
function lighten(group) {
  // Her own paint is what her model is painted with, where she has one (the
  // meshes coloured point by point); the fittings built on her in a colour of
  // their own -- a deck cargo of Kaiten -- do not say how dark
  // she is.
  const tally = { model: [0, 0], all: [0, 0] };
  group.traverse((o) => {
    if (!o.isMesh || !o.geometry || !outside(o, group)) return;
    const m = [].concat(o.material)[0];
    if (!m || !m.color || m.transparent) return;
    const pos = o.geometry.getAttribute('position');
    if (!pos) return;
    const tris = o.geometry.index ? o.geometry.index.count / 3 : pos.count / 3;
    const own = !!m.vertexColors;
    const tint = lum(m.color.r, m.color.g, m.color.b) * (own ? vcMean(o.geometry) : 1);
    for (const k of own ? ['model', 'all'] : ['all']) { tally[k][0] += tint * tris; tally[k][1] += tris; }
  });
  // A ship off one of the owner's models has measured her own paint as it was
  // cut (krissShip.js); any other, here.
  let mean = group.userData.paintMean;
  if (!(mean > 0)) {
    const [sum, n] = tally.model[1] ? tally.model : tally.all;
    if (!n) return 1;
    mean = sum / n;
    group.userData.paintMean = mean;
  }
  const k = Math.min(MAX_LIFT, LIGHT_SHIP / Math.max(mean, 1e-3));
  if (k < 1.05) return 1;
  const copies = new Map();
  const lifted = (m) => {
    if (!m || !m.color || m.transparent) return m;
    let c = copies.get(m);
    if (!c) {
      c = m.clone();
      c.color.multiplyScalar(k);
      // A model's skin whose pictures have not come in yet (skin.js puts
      // them on its own material when they do, and sets its colour then):
      // the copy follows it, lifted as it is.
      if (m.userData.skin) c.userData.liftedFrom = m;
      copies.set(m, c);
    }
    return c;
  };
  const follow = (mat) => {
    const from = mat && mat.userData.liftedFrom;
    if (!from || (mat.map === from.map && mat.normalMap === from.normalMap)) return;
    mat.map = from.map;
    mat.normalMap = from.normalMap;
    mat.normalScale.copy(from.normalScale);
    mat.color.copy(from.color).multiplyScalar(k);
    mat.needsUpdate = true;
  };
  group.traverse((o) => {
    // (A Kaiten on her deck is drawn in its own paint, as it is in the sea.)
    if (!o.isMesh || o.name === 'funnel mouths' || o.name === 'kaiten') return;
    o.material = Array.isArray(o.material) ? o.material.map(lifted) : lifted(o.material);
    if ([].concat(o.material).some((mat) => mat && mat.userData.liftedFrom)) {
      const before = o.onBeforeRender;
      o.onBeforeRender = function (...a) {
        for (const mat of [].concat(this.material)) follow(mat);
        return before.apply(this, a);
      };
    }
  });
  group.userData.lifted = k;
  return k;
}

/**
 * A plate of soot under the rim of each funnel her model leaves open, so a
 * captain looking down one sees its black mouth and not the deck, the sea or
 * the backs of her own plating through it (build/funnel-mouths.mjs).
 */
const SOOT = new THREE.MeshStandardMaterial({ color: 0x1a1b1d, roughness: 1, metalness: 0 });
function laySoot(group, classId) {
  const mouths = FUNNEL_MOUTHS[classId] || FUNNEL_MOUTHS[MOUTH_SAME[classId]];
  if (!mouths) return;
  const pos = [];
  for (const [y, cx, cz, ring] of mouths) {
    const n = ring.length / 2;
    for (let k = 0; k < n; k++) {
      const j = (k + 1) % n;
      // a fan from her middle, wound to face up
      pos.push(cx, y, cz, ring[k * 2], y, ring[k * 2 + 1], ring[j * 2], y, ring[j * 2 + 1]);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.computeVertexNormals();
  const mesh = new THREE.Mesh(geo, SOOT);
  mesh.name = 'funnel mouths';
  group.add(mesh);
}

/**
 * Everything a built ship hands the scene to work -- her turrets, her
 * mountings, her lifts, and whatever she hung on her own userData -- which
 * weldLoose has to leave exactly as it is.
 */
function handedOver(built) {
  const out = new Set();
  const add = (v, depth = 0) => {
    if (!v || depth > 2) return;
    if (v.isObject3D) { out.add(v); return; }
    if (Array.isArray(v)) { for (const x of v) add(x, depth + 1); return; }
    if (typeof v === 'object' && Object.getPrototypeOf(v) === Object.prototype) {
      for (const k in v) add(v[k], depth + 1);
    }
  };
  for (const k in built) if (k !== 'group') add(built[k]);
  // And anything any part of her keeps a hand on: a mounting that knows its
  // own barrels, a catapult that knows its car.
  built.group.traverse((o) => { for (const k in o.userData) add(o.userData[k]); });
  return out;
}

/** A class drawn as her generated hull whether or not her sculpt is in: what
 *  a battle joined before it landed draws her as. */
export function buildStandIn(classId) {
  const cls = SHIP_CLASSES[classId] || SHIP_CLASSES.fletcher;
  const built = buildGenerated(cls);
  armTubes(built, cls);
  weldLoose(built.group, handedOver(built));
  return built;
}

export function buildShipModel(classId) {
  const built = buildModel(classId);
  armTubes(built, SHIP_CLASSES[classId] || SHIP_CLASSES.fletcher);
  armCatapults(built, classId);
  return built;
}

/**
 * Give a ship whose model drew a catapult -- with her scout sat on it, or
 * bare -- one that works: the model's own scout cut away, a car and a scout
 * on the girder, and the launch played on the simulation's clock like every
 * other catapult's (see seaplaneFit.js). Only her own sculpt: the stand-in a
 * battle draws before it lands has no girder to put her on.
 */
function armCatapults(built, classId) {
  const g = built.group;
  const fit = SEAPLANE_FITS[classId];
  const cls = SHIP_CLASSES[classId];
  if (!fit || g.userData.deck || !cls || !cls.planes || !shipReady(classId)) return;
  const before = g.userData.step;
  fitSeaplanes(g, fit, cls.planes.deckRun);
  const cats = g.userData.step;
  if (before) g.userData.step = (t) => { before(t); cats(t); };
  built.deckPlane = g.userData.deckPlane;
}

/**
 * Give her tubes something to fire. A ship whose model has not already set up
 * its own (the Tirpitz's, the Matsu's) has its banks fitted here, off the
 * muzzles each was armed with and the launch her datasheet gives it, so every
 * torpedo in the game is seen leaving the tube it was fired from.
 */
function armTubes(built, cls) {
  const g = built.group;
  const banks = built.torpMounts || [];
  if (!cls.torpedoes || !banks.length || g.userData.fireTubes) return;
  if (!cls.torpedoes.launch && !cls.torpedoes.mounts.some((m) => m.launch)) return;
  const tubes = fitTubes(g, banks, cls.torpedoes);
  const before = g.userData.step;
  g.userData.step = before ? (t) => { before(t); tubes(t); } : tubes;
}

function buildModel(classId) {
  const cls = SHIP_CLASSES[classId] || SHIP_CLASSES.fletcher;
  // A sculpt that has not come down -- no signal, or one too weak to bring
  // five megabytes of hull in before the captain gives up waiting -- is no
  // reason to keep him out of the battle. She is drawn as the hull generated
  // off her class data instead: her length, her beam and her turrets where
  // the simulation has them, which is all a battle needs of her.
  if (!shipReady(cls.id)) return buildGenerated(cls);
  // A design: put together from her donors' own models, or, if that goes
  // wrong, drawn off her numbers as any ship whose model has not come is.
  if (cls.custom) {
    try {
      return composeDesign(cls, buildModel);
    } catch (e) {
      console.warn(`Steel Currents: ${cls.name} drawn plain:`, e);
      return buildGenerated(cls);
    }
  }
  // And the two Panzerschiffe, the Graf Spee and the Admiral Scheer: the
  // owner's model of the Scheer, each armed off her own datasheet.
  if (cls.id === 'spee' || cls.id === 'scheer') {
    const built = cls.id === 'spee' ? buildSpee() : buildScheer();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
      deckPlane: built.deckPlane,
    };
  }

  // And the Bismarck: the owner's sculpts of her hull, her forward
  // superstructure and her guns, with what stood abaft her funnel built to her
  // plans.
  // The owner's sculpts of her, with her tubes on her deck.
  if (cls.id === 'scharnhorst') {
    const built = buildScharnhorst();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  if (cls.id === 'bismarck') {
    const built = buildBismarck();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And her sister, drawn off her model with her tubes on her deck.
  if (cls.id === 'tirpitz') {
    const built = buildTirpitz();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Matsu: the owner's sculpts of her hull, her guns and her tubes.
  if (cls.id === 'matsu') {
    const built = buildMatsu();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the carriers carrier.js puts together off the owner's models: the
  // Essex and the Lexington, runway, lifts, hangar and all.
  if (CARRIERS[cls.id]) {
    const built = CARRIERS[cls.id]();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
      flightDeckY: built.flightDeckY,
    });
    return {
      group: built.group, turrets: built.turrets, lifts: built.lifts,
      deckPlane: built.deckPlane,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts), torpMounts: [],
    };
  }

  // And the ships krissShip.js puts together off the owner's whole-ship
  // models -- the Shimakaze and her sisters: hull, guns, tubes and all.
  if (KRISS[cls.id]) {
    const built = KRISS[cls.id]();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
      tubeCaps: built.tubeCaps || null,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
      // A submarine's bow and stern caps, which the scene swings when a
      // tube fires (see stepDive in scene.js).
      tubeCaps: built.tubeCaps || null,
      // The aeroplane on her deck, where she works her own (the Surcouf's).
      deckPlane: built.deckPlane || undefined,
    };
  }

  // And the Yukikaze: the owner's sculpts of her hull, her twin, her triple
  // and her tubes.
  if (cls.id === 'yukikaze') {
    const built = buildYukikaze();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Kongo: the owner's sculpts of her hull and superstructure, her
  // bridge and every gun she carried.
  if (cls.id === 'kongo') {
    const built = buildKongo();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Fuso: the owner's sculpts of her hull, her superstructure, her
  // bridge and every gun she carried.
  if (cls.id === 'fuso') {
    const built = buildFuso();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Higgins boat: the owner's model of her in its own colours, her
  // two Brownings aft, and the ramp in her bow that goes down on the beach.
  if (cls.id === 'higgins') {
    const built = buildHiggins();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: [], torpMounts: [],
    };
  }

  // And the Landing Craft Mechanized: the owner's model of her, painted haze
  // grey, and the ramp across her bow that goes down on the beach. No guns.
  if (cls.id === 'lcm') {
    const built = buildLcm();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: [],
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: [], torpMounts: [],
    };
  }

  // And the Mutsu, the owner's model of her before her rebuilding: her
  // trunked fore funnel and her pagoda, her four turrets and her casemates.
  if (cls.id === 'mutsu') {
    const built = buildMutsu();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }
  // And the Agincourt, the owner's model of her as she fought at Jutland:
  // her seven turrets, her casemates and her submerged tubes.
  if (cls.id === 'agincourt') {
    const built = buildAgincourt();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Takao, whose castle of a bridge and three turrets forward are the
  // whole of what she looks like, and the Maya, her sister with No.3 landed.
  if (cls.id === 'takao' || cls.id === 'maya') {
    const built = cls.id === 'maya' ? buildMaya() : buildTakao();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Massachusetts, the owner's sculpt of her with the Baltimore's
  // 5-inch round her superstructure.
  if (cls.id === 'massachusetts') {
    const built = buildMassachusetts();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Baltimore, whose 5-inch is the owner's own sculpt of the mount.
  if (cls.id === 'baltimore') {
    const built = buildBaltimore();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Hood: the owner's sculpts of her hull, her superstructure and
  // every gun and tube she carried.
  if (cls.id === 'hood') {
    const built = buildHood();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the King George V: the owner's sculpts of her hull, her
  // superstructure and every gun she carried.
  if (cls.id === 'kgv') {
    const built = buildKgv();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // Monster One: the owner's model of her, rigged, and everything that
  // drives it on her group (see monster.js).
  if (cls.id === 'monsterone') {
    const built = buildMonsterOne();
    return {
      group: built.group, turrets: [], monster: built.monster,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: [], torpMounts: [],
    };
  }

  // And the Tillman: the owner's model of her hull, her superstructure, her
  // catapults and every gun she carries.
  if (cls.id === 'tillman') {
    const built = buildTillman();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Missouri as she was in 1991: the owner's model of her, her guns,
  // her Phalanx and her box launchers.
  if (cls.id === 'missouri') {
    const built = buildMissouri();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Guangzhou: the owner's model of her hull, her superstructure, her
  // guns, her rocket launchers and her torpedo tubes.
  if (cls.id === 'guangzhou') {
    const built = buildGuangzhou();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [], rbuMounts: built.rbuMounts || [],
    };
  }

  // And the Sovremenny: the owner's model of her hull, her superstructure,
  // her launchers, her guns and her RBUs, and her torpedo tubes.
  if (cls.id === 'sovremenny') {
    const built = buildSovremenny();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [], rbuMounts: built.rbuMounts || [],
    };
  }

  // And the Liberty ship: the owner's model of her in its own paint, her
  // 4-inch as the model drew it, and the owner's Oerlikons.
  if (cls.id === 'liberty') {
    const built = buildLiberty();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts), torpMounts: [],
    };
  }

  // And the Slava: the owner's model of her hull, her superstructure, her
  // launchers, her AK-130 and her RBUs, and the owner's AK-630s.
  if (cls.id === 'slava') {
    const built = buildSlava();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [], rbuMounts: built.rbuMounts || [],
    };
  }

  // And the Arleigh Burke: the model's hull, her superstructure, her gun,
  // her Phalanx, her Mk 38s and her Mk 32 tubes.
  if (cls.id === 'burke') {
    const built = buildBurke();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Ticonderoga: the owner's model of her hull, her superstructure,
  // her guns and her torpedo launchers, and her Phalanx off the owner's own.
  if (cls.id === 'ticonderoga') {
    const built = buildTiconderoga();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Leviathan: the owner's model of her hull, her superstructure and
  // every gun she carried.
  if (cls.id === 'leviathan') {
    const built = buildLeviathan();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Suzuya, the Yodo, the Mogami, the Louisiana and the Oregon: the
  // owner's models of their hulls, their bridges, their funnels and every
  // gun they carry.
  const textured = {
    suzuya: buildSuzuya, yodo: buildYodo, mogami: buildMogami, louisiana: buildLouisiana, oregon: buildOregon,
  }[cls.id];
  if (textured) {
    const built = textured();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Cesare Borgia: the owner's model of her hull, her bridge, her
  // funnels and every gun and tube she carries.
  if (cls.id === 'borgia') {
    const built = buildBorgia();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Ajax: the owner's model of her hull, her bridge, her funnel and
  // every gun and tube she carried.
  if (cls.id === 'ajax') {
    const built = buildAjax();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Alaska: the owner's model of her -- her hull, her bridge, her
  // funnel and every gun she was completed with.
  if (cls.id === 'alaska') {
    const built = buildAlaska();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Des Moines: the owner's model of her sister Salem -- her hull,
  // her bridge, her two funnels and every gun the class was completed with.
  if (cls.id === 'desmoines') {
    const built = buildDesMoines();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Indianapolis: the owner's model of her -- her hull, her bridge,
  // her two funnels and every gun she carried in 1945.
  if (cls.id === 'indianapolis') {
    const built = buildIndianapolis();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the North Carolina: the owner's model of her -- her hull, her
  // superstructure, her turrets and her 5-inch twins -- with the Bofors and
  // the Oerlikons she carried in 1945.
  if (cls.id === 'northcarolina') {
    const built = buildNorthCarolina();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Brooklyn: the owner's model of her -- her hull, her bridge, her
  // two funnels and her turrets -- with the 5"/25s, the catapults and the
  // light guns she carried that it does not draw.
  if (cls.id === 'brooklyn') {
    const built = buildBrooklyn();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the County: the owner's model of the Sussex -- her hull, her bridge,
  // her three funnels and every gun and tube she carried.
  if (cls.id === 'county') {
    const built = buildCounty();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Morosini: the owner's model of her hull, her superstructure and
  // every gun she carried.
  if (cls.id === 'morosini') {
    const built = buildMorosini();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  // And the Hagen: the owner's model of her hull, her superstructure, every
  // gun she carried and her tubes.
  if (cls.id === 'hagen') {
    const built = buildHagen();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Sovetsky Soyuz: the owner's model of her hull, her
  // superstructure and every gun she carried.
  if (cls.id === 'soyuz') {
    const built = buildSoyuz();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: [],
    };
  }

  if (cls.id === 'rodney') {
    const built = buildRodney();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
    });
    return {
      group: built.group, turrets: built.turrets,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: built.secMounts || [], aaMounts: orderLightMounts(cls, built.aaMounts),
      torpMounts: built.torpMounts || [],
    };
  }

  // And the Graf Zeppelin: the owner's sculpt of her, her runway laid afresh
  // over it, three lifts that run and two hangars under them.
  if (cls.id === 'grafzeppelin') {
    const built = buildGrafZeppelin();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
      flightDeckY: built.flightDeckY,
    });
    return {
      group: built.group, turrets: built.turrets, lifts: built.lifts,
      deckPlane: built.deckPlane,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts), torpMounts: [],
    };
  }

  // And the Shokaku: the owner's model of her, her runway laid afresh over
  // it, three lifts that run and two hangars under them.
  if (cls.id === 'shokaku') {
    const built = buildShokaku();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
      flightDeckY: built.flightDeckY,
    });
    return {
      group: built.group, turrets: built.turrets, lifts: built.lifts,
      deckPlane: built.deckPlane,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts), torpMounts: [],
    };
  }

  // And the Hornet: the owner's model of her, her runway laid afresh over
  // it, three lifts that run, a hangar under them and sixteen B-25s on deck.
  if (cls.id === 'hornet') {
    const built = buildHornet();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
      flightDeckY: built.flightDeckY,
    });
    return {
      group: built.group, turrets: built.turrets, lifts: built.lifts,
      deckPlane: built.deckPlane,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts), torpMounts: [],
    };
  }

  // And the Nimitz and the Ford: the owner's models of them, their Phalanx,
  // Sea Sparrow and RAM, and their deck cycles off their bow catapults. And
  // the Charles de Gaulle, off the owner's model of her the same way, with
  // her Sadrals and her two catapults.
  if (cls.id === 'nimitz' || cls.id === 'ford' || cls.id === 'cdg' || cls.id === 'kuznetsov') {
    const built = cls.id === 'ford' ? buildFord() : cls.id === 'cdg' ? buildCdg() : cls.id === 'kuznetsov' ? buildKuznetsov() : buildNimitz();
    Object.assign(built.group.userData, {
      classId: cls.id, length: built.length, beam: built.beam, deckY: built.deckY,
      flightDeckY: built.flightDeckY,
    });
    return {
      group: built.group, turrets: built.turrets, lifts: built.lifts,
      deckPlane: built.deckPlane,
      length: built.length, beam: built.beam, deckY: built.deckY,
      secMounts: [], aaMounts: orderLightMounts(cls, built.aaMounts), torpMounts: [],
      rbuMounts: built.rbuMounts || [],
    };
  }

  return buildGenerated(cls);
}

/** Her hull generated off her class data, for a class with no model of its
 *  own or one whose sculpt has not been fetched. */
function buildGenerated(cls) {
  const root = new THREE.Group();
  const { group: hull, freeboard, rings } = buildHull(cls);
  root.add(hull);

  const deckY = freeboard;
  addSuperstructure(root, cls, deckY);
  addRailings(root, cls, rings, deckY);

  const turrets = cls.turrets.map((spec) => {
    const t = buildTurret(cls, spec, cls.type === 'CV' ? deckY + 1.6 : deckY);
    // She is welded down now, so anything that trains has to say so.
    t.userData.dynamic = true;
    root.add(t);
    return t;
  });

  // Her insides, fitted to the same lines the plating was generated from, and
  // the weld split one buffer per compartment so a compartment blown out of
  // her shows what is behind the plating. See interior.js.
  //
  // The turrets are put on after this and are marked dynamic, so they train
  // and are never welded down.
  buildInterior(root, genericHull(cls, freeboard));
  mergeStatic(root, bySection(cls.hull.length));

  // Assigned into, not over: buildInterior left her lines on her and the
  // renderer reads them back.
  Object.assign(root.userData,
    { classId: cls.id, length: cls.hull.length, beam: cls.hull.beam, deckY });
  // Steel where she is plated and planking where she is decked. The bespoke
  // models dress themselves; this is the generated hull.
  dressShip(root);
  return { group: root, turrets, length: cls.hull.length, beam: cls.hull.beam, deckY };
}

export { PALETTE };
