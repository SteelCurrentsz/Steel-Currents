// The Premium Equipment store: what it takes to sail one of its hulls.
//
// In the iOS and Android apps a captain unlocks a premium hull by watching a
// rewarded video from Google AdMob (the @capacitor-community/admob plugin). A
// hull once unlocked stays unlocked on that device. In a browser there is no
// ad network yet, so every premium hull stays free to sail there.
//
// Before release, put the real ad unit IDs from the AdMob console into
// ADMOB below and set `testing` to false. The AdMob *app* IDs go in
// ios/App/App/Info.plist and the Android manifest (docs/ADS.md).

/**
 * AdMob settings. The unit IDs are Google's public test units, which always
 * fill with a test ad and pay nothing. Never click a live ad on your own
 * device: AdMob bans accounts for it, which is what test mode is for.
 */
const ADMOB = {
  testing: true,
  rewarded: {
    ios: 'ca-app-pub-3940256099942544/1712485313',
    android: 'ca-app-pub-3940256099942544/5224354917',
  },
};

const KEY = 'steel-currents:premium-unlocked';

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

// Start the SDK and load the first video as soon as the game opens, so the
// store's Watch ad button plays at once rather than after a load.
if (ADS_REQUIRED) setTimeout(loadRewarded, 3000);

// -------------------------------------------------------------- unlocking --

function unlockedSet() {
  try {
    const raw = JSON.parse(globalThis.localStorage?.getItem(KEY) || '[]');
    return new Set(Array.isArray(raw) ? raw : []);
  } catch {
    return new Set();
  }
}

/** Whether this captain can sail the premium hull `id` now. */
export function premiumUnlocked(id) {
  return !ADS_REQUIRED || unlockedSet().has(id);
}

let showing = false;

/**
 * The advertisement, played through to the end. Resolves true once the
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
 * Watch an ad to unlock the premium hull `id`. Resolves whether she is
 * unlocked afterwards.
 */
export async function unlockWithAd(id) {
  if (premiumUnlocked(id)) return true;
  if (!(await playRewardedAd())) return false;
  const set = unlockedSet();
  set.add(id);
  try { globalThis.localStorage?.setItem(KEY, JSON.stringify([...set])); } catch { /* private mode */ }
  return true;
}
