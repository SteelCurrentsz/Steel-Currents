// The Premium Equipment store: what it takes to sail one of its hulls.
//
// In the iOS and Android apps Google AdMob (the @capacitor-community/admob
// plugin) pays for the game in two places:
//
//  * Passes. Each GATES entry below is a pass: watch its rewarded videos and
//    that part of the game is open for its hours, then it asks again. Each
//    Premium Equipment department has its own, and so does Modern equipment.
//  * An interstitial plays on the Results screen after every BATTLES_PER_AD'th
//    battle (the first is free, the second has the ad, and so on).
//
// In a browser there is no ad network, so everything stays free there.
//
// Before release, put the real ad unit IDs from the AdMob console into
// ADMOB below and set `testing` to false. The AdMob *app* IDs go in
// ios/App/App/Info.plist and the Android manifest (docs/ADS.md).

/**
 * AdMob settings. While `testing` is true every request is a test ad that
 * pays nothing, whatever the unit ID, so it is safe to carry real IDs here.
 * Steel Currents' own units are in for both iOS and Android. A unit ID is
 * only good in the app it was made in. Never
 * click a live ad on your own device: AdMob bans accounts for it.
 */
const ADMOB = {
  testing: true,
  rewarded: {
    ios: 'ca-app-pub-8205130858062893/7197347515', // Unlock passes
    android: 'ca-app-pub-8205130858062893/4126577028', // Unlock passes
  },
  interstitial: {
    ios: 'ca-app-pub-8205130858062893/7013961799', // After every second battle
    android: 'ca-app-pub-8205130858062893/8043313290', // After every second battle
  },
};

/**
 * The passes: how many rewarded videos open each, and for how many hours.
 * The four Premium Equipment departments are 2 videos for 5 hours each (8
 * to open the whole store); Modern equipment is 4 for 3; Modding is 4 for 5.
 * Add an entry here and ask for it with gateOpen / watchAdForGate.
 */
export const GATES = {
  ships: { ads: 2, hours: 5 },
  equipment: { ads: 2, hours: 5 },
  aircraft: { ads: 2, hours: 5 },
  special: { ads: 2, hours: 5 },
  modern: { ads: 4, hours: 3 },
  // Modding has no screen yet; its button asks for this pass once it does.
  modding: { ads: 4, hours: 5 },
};
/** An interstitial after every this-many'th battle: 2 is every second one. */
export const BATTLES_PER_AD = 2;

/**
 * Unlocks that are kept for good once their videos are watched: room for more
 * designs on the Modding screen. Five videos each.
 */
export const UPGRADES = {
  // Personal designs: 5 slots, 10 with this.
  mineSlots: { ads: 5 },
  // Designs saved from the market: 5 slots, 10 with this.
  savedSlots: { ads: 5 },
};

const GATES_KEY = 'steel-currents:ad-gates';
const UPGRADES_KEY = 'steel-currents:ad-upgrades';
const BATTLES_KEY = 'steel-currents:battles-fought';

/** Capacitor's native bridge, present only inside the iOS or Android app. */
function bridge() {
  const cap = globalThis.Capacitor;
  return cap?.isNativePlatform?.() && typeof cap.nativePromise === 'function' ? cap : null;
}

/** 'ios' or 'android' inside the app with the AdMob plugin; null otherwise. */
function adPlatform() {
  const cap = bridge();
  if (!cap) return null;
  const p = cap.getPlatform?.();
  if (!ADMOB.rewarded[p]) return null;
  if (cap.isPluginAvailable && !cap.isPluginAvailable('AdMob')) return null;
  return p;
}

/** Whether a premium hull has to be unlocked before she can sail. */
export const ADS_REQUIRED = adPlatform() !== null;

const admob = (method, options = {}) => bridge().nativePromise('AdMob', method, options);

// ------------------------------------------------------------ AdMob setup --

let ready = null;

/**
 * Start AdMob once: ask for GDPR/US-state consent where the law needs it
 * (Google's consent form, configured under Privacy & messaging in AdMob), ask
 * iOS for tracking permission, then initialise the SDK. Resolves whether ads
 * may be requested. Safe to call repeatedly.
 */
function startAds() {
  if (!ready) {
    ready = (async () => {
      let consent = { canRequestAds: true };
      try {
        consent = await admob('requestConsentInfo', {});
        if (consent.isConsentFormAvailable && consent.status === 'REQUIRED') {
          consent = await admob('showConsentForm', {});
        }
      } catch (e) {
        // Consent could not be asked (offline, or no message set up in the
        // AdMob console yet). Ads may still be requested; Google decides.
        console.warn('AdMob consent:', e?.message || e);
      }
      if (adPlatform() === 'ios') {
        try {
          const { status } = await admob('trackingAuthorizationStatus', {});
          if (status === 'notDetermined') await admob('requestTrackingAuthorization', {});
        } catch { /* older iOS: nothing to ask */ }
      }
      await admob('initialize', { initializeForTesting: ADMOB.testing });
      return consent.canRequestAds !== false;
    })().catch((e) => {
      console.warn('AdMob did not start:', e?.message || e);
      ready = null; // try again next time
      return false;
    });
  }
  return ready;
}

let loaded = null;

/** Load a rewarded video into the SDK, ahead of need. Resolves whether one is loaded. */
function loadRewarded() {
  if (!loaded) {
    loaded = (async () => {
      if (!(await startAds())) return false;
      await admob('prepareRewardVideoAd', {
        adId: ADMOB.rewarded[adPlatform()],
        isTesting: ADMOB.testing,
      });
      return true;
    })().catch((e) => {
      console.warn('AdMob rewarded load failed:', e?.message || e);
      loaded = null;
      return false;
    });
  }
  return loaded;
}

// Interstitial: loaded ahead of need, like the rewarded video, but only once
// the next battle's end will want it.
let interstitial = null;

function loadInterstitial() {
  if (!interstitial) {
    interstitial = (async () => {
      if (!(await startAds())) return false;
      await admob('prepareInterstitial', {
        adId: ADMOB.interstitial[adPlatform()],
        isTesting: ADMOB.testing,
      });
      return true;
    })().catch((e) => {
      console.warn('AdMob interstitial load failed:', e?.message || e);
      interstitial = null;
      return false;
    });
  }
  return interstitial;
}

function store(key, fallback) {
  try {
    const raw = globalThis.localStorage?.getItem(key);
    return raw == null ? fallback : JSON.parse(raw);
  } catch {
    return fallback;
  }
}

function save(key, value) {
  try { globalThis.localStorage?.setItem(key, JSON.stringify(value)); } catch { /* private mode */ }
}

const battlesFought = () => Math.max(0, Math.floor(Number(store(BATTLES_KEY, 0)) || 0));

// Start the SDK and load the first video as soon as the game opens, so the
// store's Watch ad button plays at once rather than after a load.
if (ADS_REQUIRED) {
  setTimeout(loadRewarded, 3000);
  if ((battlesFought() + 1) % BATTLES_PER_AD === 0) setTimeout(loadInterstitial, 4000);
}

// ----------------------------------------------------------- the passes --

function readGate(name) {
  const g = store(GATES_KEY, {})?.[name];
  return { watched: Math.max(0, Math.floor(Number(g?.watched) || 0)), until: Number(g?.until) || 0 };
}

function writeGate(name, g) {
  const all = store(GATES_KEY, {}) || {};
  all[name] = g;
  save(GATES_KEY, all);
}

/** Whether the pass `name` is open to this captain now. Always, in a browser. */
export function gateOpen(name) {
  return !ADS_REQUIRED || readGate(name).until > Date.now();
}

/**
 * Where the captain stands on a pass: `open`, `msLeft` of it if open, and how
 * many of the `needed` videos are watched toward the next one.
 */
export function gateState(name) {
  const rule = GATES[name];
  if (!rule) throw new Error(`no such pass: ${name}`);
  const g = readGate(name);
  const msLeft = Math.max(0, g.until - Date.now());
  return { ads: ADS_REQUIRED, open: !ADS_REQUIRED || msLeft > 0, msLeft, watched: g.watched, needed: rule.ads, hours: rule.hours };
}

let showing = false;

/**
 * A rewarded video, played through to the end. Resolves true once the
 * captain has watched it all and earned the reward; false if none could be
 * loaded or they closed it early.
 */
async function playRewardedAd() {
  if (!ADS_REQUIRED || showing) return false;
  showing = true;
  try {
    if (!(await loadRewarded())) return false;
    loaded = null; // this one is spent, whatever happens next
    // Resolves when the reward is earned; rejects if the ad fails to show
    // or is closed before the end.
    await admob('showRewardVideoAd', {});
    return true;
  } catch (e) {
    console.warn('AdMob rewarded show:', e?.message || e);
    return false;
  } finally {
    showing = false;
    loadRewarded(); // have the next one ready
  }
}

/**
 * Watch one video toward the pass `name`. It opens on the last video it needs
 * and the count starts again for the next time. `earned` says whether this
 * video counted; the rest is gateState(name).
 */
export async function watchAdForGate(name) {
  const rule = GATES[name];
  if (!rule) throw new Error(`no such pass: ${name}`);
  if (gateOpen(name)) return { ...gateState(name), earned: false };
  const earned = await playRewardedAd();
  if (earned) {
    const g = readGate(name);
    g.watched += 1;
    if (g.watched >= rule.ads) { g.watched = 0; g.until = Date.now() + rule.hours * 3600 * 1000; }
    writeGate(name, g);
  }
  return { ...gateState(name), earned };
}

// -------------------------------------------------- permanent unlocks --

function readUpgrade(name) {
  const u = store(UPGRADES_KEY, {})?.[name];
  return { watched: Math.max(0, Math.floor(Number(u?.watched) || 0)), owned: !!u?.owned };
}

/** Whether the permanent unlock `name` is this captain's. Always, in a browser. */
export function upgradeOwned(name) {
  return !ADS_REQUIRED || readUpgrade(name).owned;
}

/** Where the captain stands on a permanent unlock: owned, or so many videos of so many. */
export function upgradeState(name) {
  const rule = UPGRADES[name];
  if (!rule) throw new Error(`no such unlock: ${name}`);
  const u = readUpgrade(name);
  return { ads: ADS_REQUIRED, owned: !ADS_REQUIRED || u.owned, watched: u.owned ? rule.ads : u.watched, needed: rule.ads };
}

/**
 * Watch one video toward the permanent unlock `name`. It is the captain's for
 * good on the last one. `earned` says whether this video counted.
 */
export async function watchAdForUpgrade(name) {
  const rule = UPGRADES[name];
  if (!rule) throw new Error(`no such unlock: ${name}`);
  if (upgradeOwned(name)) return { ...upgradeState(name), earned: false };
  const earned = await playRewardedAd();
  if (earned) {
    const u = readUpgrade(name);
    u.watched += 1;
    if (u.watched >= rule.ads) u.owned = true;
    const all = store(UPGRADES_KEY, {}) || {};
    all[name] = u;
    save(UPGRADES_KEY, all);
  }
  return { ...upgradeState(name), earned };
}

// ----------------------------------------------------- after each battle --

/**
 * A battle has gone to a finish and its Results screen is up. Every
 * BATTLES_PER_AD'th one plays an interstitial over it. Resolves whether one
 * played; never throws, and never holds the captain up if no ad is ready.
 */
export async function afterBattle() {
  if (!ADS_REQUIRED) return false;
  const n = battlesFought() + 1;
  save(BATTLES_KEY, n);
  const next = () => { if ((n + 1) % BATTLES_PER_AD === 0) loadInterstitial(); };
  if (n % BATTLES_PER_AD !== 0) { next(); return false; }
  try {
    if (!(await loadInterstitial())) return false;
    interstitial = null; // this one is spent, whatever happens next
    await admob('showInterstitial', {});
    return true;
  } catch (e) {
    console.warn('AdMob interstitial show:', e?.message || e);
    return false;
  } finally {
    next();
  }
}
