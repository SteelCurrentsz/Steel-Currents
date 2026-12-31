# iPhone and iPad: test build to TestFlight

What is set up, what is left, and the steps on the Mac. Apple's rules below
were read on Apple's own pages on 22 December 2026; check them again before a
later release.

## What is set

| | |
| --- | --- |
| Bundle ID | `com.steelcurrents.game` (the same name as Android) |
| Version, build | 1.0, build 1. The build number goes up by one with every upload |
| Oldest iOS | 15 |
| Devices | iPhone and iPad |
| Icon, launch screen | The game's own (`ios/App/App/Assets.xcassets`) |
| Ads | Steel Currents' own AdMob app and unit IDs, held to test ads by `ADMOB.testing` in `client/js/premium.js` |
| Tracking prompt | Text in `Info.plist`; asked for in `client/js/premium.js` |
| Ad network IDs | Google's full list of 50, in `Info.plist` |

The AdMob plugin is held at **8.2.1** on purpose. From 8.3 on it brings in
`webview-native-ui/engine`, which carries a private Apple API (its own notes say
so), and App Review guideline 2.5.1 allows public APIs only. The game uses
nothing that 8.2.1 lacks.

No privacy manifest of the app's own is needed: the app shell uses none of
Apple's listed APIs, and Capacitor, the plugin and Google's SDK bring theirs.

## What Apple asks for

- **Xcode 26 or later** with the iOS 26 SDK. From April 2027, the iOS 27 SDK
  (Xcode 27, which needs macOS 26.6 or later).
- **Apple Developer Program membership**, for TestFlight and the App Store.
- **TestFlight:** up to 100 internal testers (people on your App Store Connect
  team), with no review. External testers, up to 10,000, wait for Apple to
  approve the first build. A build lasts 90 days.

## First build, on the Mac

1. In Terminal, in the game's folder:
   ```bash
   git pull
   npm install
   npm run open:ios
   ```
   This builds the game, copies it into the app and opens Xcode. Node 22 or
   later is needed. The first time, wait while Xcode fetches its packages.
2. **Xcode > Settings > Accounts:** add the Apple Account that has the membership.
3. In the left column pick **App**, then the target **App**, then **Signing &
   Capabilities**. Tick **Automatically manage signing** and pick your **Team**.
4. Plug in the iPhone, pick it at the top of the window and press **Run**. On
   the phone, turn on Developer Mode if it asks (Settings > Privacy & Security).
5. Play the checks below on the phone.
6. At the top pick **Any iOS Device (arm64)**, then **Product > Archive**.
7. In the Organizer: **Distribute App > App Store Connect > Upload**.

Later builds: raise **Build** under the target's **General** tab, then steps 1, 6
and 7.

## Checks on the phone

- The icon and launch screen are Steel Currents'.
- A large battle on an older iPhone and on an iPad, for memory: watch the
  memory gauge in Xcode. iPad Safari used to close the page here.
- The tracking prompt appears once. Saying no still leaves everything working.
- Two rewarded videos open a department. An ad closed early does not count. The
  second battle shows an ad. All of them say they are test ads.
- Airplane mode: a battle still starts.
- A phone call or a switch to another app, then back: the game carries on.

## App Store Connect

1. **Apps > + > New App:** iOS, the name, English, bundle ID
   `com.steelcurrents.game`, any SKU.
2. **TestFlight:** when the build has finished processing, answer the
   encryption question, make an internal group and add yourself.
3. For the App Store itself:
   - Screenshots: at least one for iPhone, 2622 x 1206 or 2556 x 1179, and one
     for a 13-inch iPad, 2752 x 2064 or 2732 x 2048 (landscape sizes).
   - Description, keywords, support address and privacy policy address: shared
     with Google Play.
   - App Privacy: Device ID, Advertising Data, Product Interaction and Coarse
     Location, for third-party advertising, used for tracking (`docs/ADS.md`).
   - Age rating questions, price (free) and, for the EU, trader status.

## Before App Review (not needed for internal testing)

1. **Privacy policy link inside the app** (guideline 5.1.1). There is none yet.
2. **Multiplayer chat and the design market** (guideline 1.2): players write to
   each other and publish names and designs, so Apple wants a filter, a report
   button, a way to block someone and a contact address. Or leave both out of the
   first iPhone version.
3. **Reporting a bad ad** (guideline 2.5.18): a way to do it from the app.
4. **Ad privacy choices:** a button that opens Google's form again
   (`showPrivacyOptionsForm`), and the messages set up in AdMob.
5. **Real ads:** `testing: false`, after the phone checks.
6. **Unfinished screens** (guideline 2.1): Campaign says it is coming soon.
7. **Age rating:** answer for the blood, severed limbs and civilian deaths the
   game shows.
