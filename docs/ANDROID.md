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

## Before Google Play

These are all still to do:

1. **AdMob:** add the Android app (package name `com.steelcurrents.game`),
   create its **Rewarded** and **Interstitial** units, and give the four IDs to
   be put in `ADMOB.rewarded.android`, `ADMOB.interstitial.android` and
   `android/app/src/main/res/values/strings.xml` (`admob_app_id`).
2. **Size:** the game's files are about 230 MB. As far as we know Google Play
   holds the main part of an app to 200 MB, so the models need moving into
   Play's "asset packs" (or trimming) before a release build will be accepted.
   Check the current limit in Play Console when you get there.
3. **Signing:** Play needs a signed release bundle (`.aab`). That needs an
   upload key kept as a GitHub secret.
4. **Play Console:** a new personal developer account has to run a closed test
   with a number of testers for a couple of weeks before it can publish
   publicly. Check the current rule in Play Console.
5. **Icons:** the launcher icon and splash screen are still Capacitor's
   defaults.
6. Data safety form, content rating and the privacy policy link.
