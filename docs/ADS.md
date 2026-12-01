# Ads: AdMob rewarded videos

In the iOS and Android apps, ads pay for the game in three places: passes,
Steel Scraps and the interstitial. In a browser there are no ads and
everything is free.

**Passes** (rewarded videos the captain chooses to watch). Each pass opens
for a number of hours, then asks again:

| Pass | Opens | Videos | Lasts |
| --- | --- | --- | --- |
| Ships | Premium Equipment > Ships (and the Premium hulls in the yard) | 2 | 5 hours |
| Equipment | Premium Equipment > Equipment | 2 | 5 hours |
| Aircraft | Premium Equipment > Aircraft | 2 | 5 hours |
| Special | Premium Equipment > Special | 2 | 5 hours |
| Modern | The Modern era in the ship yard and the bomber yard | 4 | 3 hours |
| Modding | The Modding screen (docs/MODDING.md) | 4 | 5 hours |

**Permanent unlocks** (premium.js, `UPGRADES`): 5 videos each, kept for good.

| Unlock | Gives |
| --- | --- |
| mineSlots | Own designs on the Modding screen: 5 slots become 10 |
| savedSlots | Designs saved from the market: 5 slots become 10 |

Opening the whole store takes 8 videos. The numbers are the `GATES` table at
the top of `client/js/premium.js`; change them there. Modding's pass is in that
table too.

**Steel Scraps** (the currency; premium.js, `SCRAPS`). The balance shows on
the title screen under the fullscreen button. Earned two ways:

| Way | Pays | Limit |
| --- | --- | --- |
| Premium Equipment > Steel Scraps: one rewarded video | 100 | 10 videos, then a 12-hour rest before the round starts over |
| Every second battle fought to its Results screen, however long | 50 | None. Pays in a browser too |

Scraps are kept on the device (localStorage `steel-currents:scraps`), like the
passes. `spendScraps(n)` takes them for anything sold later.

**Interstitial** (a full-screen ad on the Results screen). The first battle has
no ad, the second has one, the third none, the fourth one, and so on
(`BATTLES_PER_AD = 2`). A battle left before its end shows no ad.

The code is in `client/js/premium.js`. It talks to the
[`@capacitor-community/admob`](https://github.com/capacitor-community/admob)
plugin through Capacitor's native bridge, so nothing is bundled into the web
build. On start it asks for consent (Google's UMP form) where the law needs
it, shows Apple's tracking prompt on iOS, initialises AdMob and loads the first
video in the background.

**As shipped it uses Google's test IDs**, which always show a test ad and pay
nothing. Do everything below before release.

## 1. AdMob account

1. Sign up at <https://admob.google.com> and add payment details.
2. **Apps > Add app**, once for iOS and once for Android. Each gets an
   **app ID** like `ca-app-pub-1234567890123456~1234567890`.
3. In each app, **Ad units > Add ad unit**: one **Rewarded** and one
   **Interstitial**. Each gets an **ad unit ID** like
   `ca-app-pub-1234567890123456/1234567890`.
4. **Privacy & messaging**: create a GDPR message and a US state regulations
   message for both apps. Without them the consent form never appears and ads
   in Europe earn little or nothing.

## 2. Put the IDs in

| What | Where |
| --- | --- |
| iOS rewarded unit ID | `ADMOB.rewarded.ios` in `client/js/premium.js` |
| iOS interstitial unit ID | `ADMOB.interstitial.ios` in `client/js/premium.js` |
| Android rewarded unit ID | `ADMOB.rewarded.android` in `client/js/premium.js` |
| Android interstitial unit ID | `ADMOB.interstitial.android` in `client/js/premium.js` |
| Go live | `ADMOB.testing = false` in `client/js/premium.js` |
| iOS app ID | `GADApplicationIdentifier` in `ios/App/App/Info.plist` |
| Android app ID | the Android manifest, below |

While testing on your own phone with real IDs, keep `testing: true`, or add
your device as a test device in AdMob (**Settings > Test devices**). Clicking
live ads on your own device gets AdMob accounts banned.

### iOS

`Info.plist` already has the app ID key, the tracking prompt text
(`NSUserTrackingUsageDescription`) and Google's own SKAdNetwork ID. Paste the
full list of SKAdNetwork IDs from
<https://developers.google.com/admob/ios/quick-start#update_your_infoplist>
into `SKAdNetworkItems` so that ads from Google's partner networks can be
attributed, which raises what they pay.

Then on the Mac: `npm install && npm run sync:ios`. Xcode fetches the Google
Mobile Ads SDK through Swift Package Manager the first time.

In App Store Connect, under **App Privacy**, declare that the app collects
**Device ID**, **Advertising Data**, **Product Interaction** and **Coarse
Location** for **Third-Party Advertising**, and that it tracks users.

### Android

The `android/` project is generated (`npx cap add android`) and not tracked,
so after generating it add this under `<application>` in
`android/app/src/main/AndroidManifest.xml`:

```xml
<meta-data
  android:name="com.google.android.gms.ads.APPLICATION_ID"
  android:value="@string/admob_app_id" />
```

and this to `android/app/src/main/res/values/strings.xml` (the value shown is
Google's test app ID):

```xml
<string name="admob_app_id">ca-app-pub-3940256099942544~3347511713</string>
```

In Play Console, answer **Contains ads: Yes** and declare the Advertising ID
in the Data safety form.

## 3. app-ads.txt

Already done: `client/app-ads.txt` holds the publisher line
(`google.com, pub-8205130858062893, DIRECT, f08c47fec0942fa0`) and the server
serves it at `https://steelcurrents.com/app-ads.txt`. It only needs the
site deployed, and `https://steelcurrents.com` entered as the developer website
in both store listings. AdMob checks it a few days after the app is live.

## 4. Check before you submit

- `ONLY='In the app' npm test` passes.
- On a phone with test IDs: open the Premium Equipment store, tap a locked
  department, and watch two ads; it then reads **Open** with its time left.
  Close an ad early and it does not count. Fight two battles to a finish: the
  second shows an interstitial.
- `docs/PRIVACY_POLICY.md` (section 6.5 covers AdMob, 6.4 the design market) is published at the
  privacy URL in both store listings.
