# Android: building and testing with only a phone

Nothing here needs a computer. GitHub builds the app on its own servers
(`.github/workflows/android.yml`).

## Get a test build onto an Android phone

1. On GitHub (the website or app), open the repository, then **Actions**, then
   **Android test build**.
2. Open the newest run. If it has no green tick, start one with **Run
   workflow**. That button only shows once the workflow file is on the
   repository's default branch; until then the build runs by itself whenever
   `android/` or the workflow changes on the development branch.
3. At the bottom of the run's page, under **Artifacts**, download
   `steel-currents-debug-apk`. It is a zip (about 230 MB): open it and tap the
   `.apk` inside.
4. Android asks to allow installing from this source. Allow it, then install.

This is a **debug** build. It is for testing only and cannot go on Google Play.

## What it shows

It uses Google's test ad IDs, so every ad is a clearly labelled test ad that
pays nothing. Try the same checks as on iOS (`docs/ADS.md`, section 4).

## The Google Play bundle

Each cloud build also makes `steel-currents-release-aab`, the `.aab` bundle
Google Play takes, and prints the download size Play would show in the build
log (step "Measure the Play download size").

**Size, measured:** about **237 MB** compressed. Google's size-limits page
(Play Console help, "Maximum size limits") could not be read from the build
environment; search summaries of it give 500 MB for an app's main module and
treat 200 MB only as the point where people on mobile data see a warning. So
this should go through as it is. If Play's upload page does refuse the size,
the fix is to move the game's files into a Play Asset Delivery "install-time
asset pack" (a `gamedata` module in `android/`), which Capacitor reads the same
way. Check the current figures in Play Console before relying on any of this.

**Signing:** Play only takes a bundle signed with an *upload key*. The key is
in the repository as `android/upload.jks.enc`, encrypted with a long random
password. The cloud build opens it with one GitHub secret, and signs the
bundle with it:

| Secret (GitHub > Settings > Secrets and variables > Actions) | What |
| --- | --- |
| `ANDROID_KEYSTORE_PASSWORD` | the password that opens the key (the same password is the key's own) |

Without that secret the bundle is unsigned, and Play refuses it. The key's
name inside is `upload`. The password is not written anywhere in the
repository, so keep a copy somewhere safe; if it is lost, nothing can open the
key, and a new upload key has to be made and registered with Google. The
repository is public, so the password must stay secret: anyone can download the
encrypted file.

With Play App Signing (on by default for new apps) Google keeps the key that
signs what players get; the upload key only proves an upload is yours, and a
lost one can be reset through Play Console support.

The version code of each bundle is the build's run number, so every upload is
higher than the last.

## The closed-test build (branch `android-closed-test`)

This branch is built with `STORE_SAFE=1`, which leaves out of the Android app
what Google Play would turn away until it is finished: chat, the design market
(and the Saved tab it fills), Monster One and her model, and the Apple and
Google Play sign-in buttons. The switch is `client/js/storesafe.js`; without it
the same code builds the full game. `test/storesafe-check.mjs` runs in each
build and compares the app with the web game. Ads stay on Google's test ads.
Run it from Actions > Android test build > Run workflow, on this branch.

## Before Google Play

These are still to do:

1. **Real ads:** `testing: false` in `client/js/premium.js`, once the test
   build has been tried on a phone. The Android AdMob app and both units are
   already in.
2. **Upload key:** add the `ANDROID_KEYSTORE_PASSWORD` secret above.
3. **Play Console:** create the app (package `com.steelcurrents.game`), the
   store listing, content rating, the Data safety form (it collects the device
   advertising ID and uses AdMob), the privacy policy link, and the ads
   declaration ("Contains ads: Yes").
4. **Testing before the public release:** per Google's help page, a personal
   developer account created after 13 November 2023 must run a **closed test
   with at least 12 testers opted in for 14 continuous days** before it can
   apply for production access. Organization accounts are said to be exempt.
   Check the current rule in Play Console.
5. **Icons:** the launcher icon and splash screen are still Capacitor's
   defaults; the store listing also needs a 512 px icon, a feature graphic and
   screenshots.
