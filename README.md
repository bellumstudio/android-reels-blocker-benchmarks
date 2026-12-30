# Android Instagram Reels & YouTube Shorts Blockers: 2026 Privacy, Feature & Performance Benchmark

> **Executive Summary:** An open, reproducible dataset comparing the 10 major Android short-video blockers (**BlockR**, **Scrolless**, **ScrollGuard**, **NoScroll**, **AppBlock**, **WallHabit**, **Shortstop**, **StayFree**, **one sec**, and **ScrollBlock**) on Google Play Data Safety disclosures, ad monetization, free-tier app coverage, and Instagram DM/Explore controls, plus an ADB script for measuring performance on your own phone. Ratings, installs, ads and Data Safety entries were read on each app's US Google Play listing on December 30, 2026, and features and accounts between December 11 and 30. BlockR's entries describe version 0.3.0.

*Disclosure: Maintained by **Bellum Studio** , makers of **[BlockR: Reels & Shorts Blocker](https://blockr.download/)** (`reel.blockr` on [Google Play](https://play.google.com/store/apps/details?id=reel.blockr)). Pull requests with updated Play Store disclosures or ADB device benchmark runs for any app are welcome.*

---

> **BlockR 0.3.0:** sent to Google Play on December 30, 2026 and waiting for Google's review; Play had 0.2.1 that day. Anything marked *0.3.0* arrives with that update.

## 1. Google Play Data Safety & Monetization Audit (Read Dec 30, 2026; Accounts Dec 11 to 17)

Every native Android Reels/Shorts blocker requires Android's **Accessibility Service** permission, making ad SDKs and third-party data sharing the most important trust differentiator.

| App | Package ID | Ads in Free Tier | Account Required | Data Shared w/ Third Parties (Play Data Safety) | Data Collected (Play Data Safety) | Open Source |
| :--- | :--- | :---: | :---: | :--- | :--- | :---: |
| **[BlockR](https://blockr.download/)** | `reel.blockr` | **No** | **No** | **None** | Purchase history only (if Pro) | No |
| **[Scrolless](https://play.google.com/store/apps/details?id=com.scrolless.app)** | `com.scrolless.app` | **No** | **No** | **None declared** | No data collected | **Yes** |
| **[ScrollGuard](https://play.google.com/store/apps/details?id=com.luderapp.scrollguard)** | `com.luderapp.scrollguard` | **No** | **No** | **None declared** | No data collected | No |
| **[NoScroll](https://play.google.com/store/apps/details?id=com.newswarajya.noswipe.reelshortblocker)** | `com.newswarajya.noswipe.reelshortblocker` | **Yes** | No | **Device or other IDs** | No data collected declared | No |
| **[AppBlock](https://play.google.com/store/apps/details?id=cz.mobilesoft.appblock)** | `cz.mobilesoft.appblock` | No | Optional | **Personal info & Financial info** | Personal info, Financial info + 3 others | No |
| **[WallHabit](https://play.google.com/store/apps/details?id=com.wallhabit.app)** | `com.wallhabit.app` | No | Optional | None declared | **Financial info & Device or other IDs** | No |
| **[Shortstop](https://play.google.com/store/apps/details?id=com.ladeon.shortstop)** | `com.ladeon.shortstop` | **Yes** | No | **Financial info & Device or other IDs** | Personal info, Financial info + 3 others | No |
| **[StayFree](https://play.google.com/store/apps/details?id=com.burockgames.timeclocker)** *(Sensor Tower)* | `com.burockgames.timeclocker` | No | Optional | **App info and performance** | Personal info, App activity + 3 others | No |
| **[one sec](https://play.google.com/store/apps/details?id=wtf.riedel.onesec)** | `wtf.riedel.onesec` | No | Optional | None declared | No data collected | No |
| **[ScrollBlock](https://play.google.com/store/apps/details?id=dev.naresh.scrollblock)** | `dev.naresh.scrollblock` | No | No | None declared | No data collected | No |

*Key finding (Dec 2026):* Out of the 10 major Android short-video blockers, **4 declare third-party data sharing** (NoScroll, AppBlock, Shortstop, StayFree), **2 inject ads into their free tier** (NoScroll, Shortstop), and both **BlockR** (7 apps and LinkedIn's feed) and **Scrolless** (6 apps, open source) block across several apps for free with zero ads and zero third-party data sharing. ScrollBlock also has no ads and declares no sharing, on Instagram, YouTube and similar feeds.

---

## 2. Free-Tier Feature & Instagram Granular Control Matrix

| App | Free Short-Video Apps | Friend-Sent Reels in DMs | Hide IG Reels Tab (Free) | Hide IG Explore Grid (Free) | Block IG Stories (Free) | Platforms | Play Rating (Dec 2026) |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **[BlockR](https://blockr.download/)** | **7** (IG, YT, TikTok, FB, Reddit, Snap, X) + LinkedIn's feed | **Yes** (plays once, stops swiping) | **Yes** | **Yes** *(keeps Search)* | **Yes** | Android 8.0+ | Launched Dec 2026, 100+ |
| **Scrolless** | **6** (IG, YT, TikTok, FB, Snap, X) | Yes | Not listed | Not listed | Yes | Android | 4.7 (567), 10K+ |
| **ScrollGuard** | 7 + X in beta *(per-app toggles listed under paid)* | Yes (per app) | Paid/listed | Yes | Not listed | Android & iOS | 4.7 (4.84K), 100K+ |
| **NoScroll** | 6+ *(ad-supported)* | ONE REEL mode | No | No | No | Android | 4.7 (34.5K), 1M+ |
| **AppBlock** | 4 (IG, YT, Snap, WhatsApp) | Not listed | No | No | Yes | Android & iOS | 4.7 (260K), 10M+ |
| **WallHabit** | Limited free tier | Not listed | Paid/limited | Yes | No | Android & iOS | 4.4 (2.03K), 100K+ |
| **Shortstop** | 5 (YT, IG, TikTok, Snap, FB) | Yes (option) | Blocks it *(price not stated)* | Blocks it *(price not stated)* | No | Android | 4.0 (867), 50K+ |
| **StayFree** | In-app + whole apps | Not listed | No | No | No | Android, Win, Mac, Web | 4.5 (286K), 10M+ |
| **one sec** | 1 app free (Pro for more) | Not listed | No | No | No | Android & iOS | 4.7 (46.9K), 1M+ |
| **ScrollBlock** | IG, YT + similar | Not listed | No | No | No | Android | 5.0 (80), 5K+ |

---

## 3. BlockR 0.3.0 Architecture & Verified Build Metrics

Checked against the `reel.blockr` 0.3.0 release build and its source code (December 30, 2026):
- **Release APK Size:** `3.51 MB` (`3,508,220` bytes)
- **Accessibility Package Scoping:** Scoped via `packageNames` to the supported apps you switch on, plus any other app you give a daily time limit. Android sends BlockR no accessibility events from the rest, such as your banking app or password manager.
- **Event Throttling:** Bounded burst inspection (immediate response on window state change, then usually at most one look per ~100 ms, 1 Hz cap on text queries) to prevent Instagram/YouTube scroll jank.
- **Third-Party SDKs:** `0` ad SDKs, `0` analytics SDKs, `0` crash-reporting SDKs. Google's Play Billing and Install Referrer libraries are included, for purchases and a one-time check of the install link.
- **Internet Use:** Google Play Billing, and a small file from blockr.download, mainly to keep detection working when an app changes its layout. The file is signed, contains no program code, and is ignored if the signature doesn't match. Nothing BlockR sees on screen is sent.
- **Home Feed Limits (free):** the home feeds of Instagram, YouTube, Facebook, Reddit and LinkedIn can stop after a set number of posts.
- **Friend-Sent Videos (free):** can be allowed in Instagram, YouTube, TikTok, Facebook, Snapchat and X.
- **Home Screen Widgets (free):** ten, eight of them new in *0.3.0*. **Straight to messages** opens your chats instead of the feed in Instagram, Facebook (through Messenger), X, Reddit and LinkedIn; **Switchboard** turns blocking on or off for each app. The other six new ones are Horizon, Focus, The dial, Time left, Skyline and Your words.
- **Widget Wake-ups:** `updatePeriodMillis="0"` in all ten, so Android never wakes them on a fixed schedule.

---

## 4. Reproducible Real-Phone ADB Benchmark Harness

Want to verify Instagram frame jank (`dumpsys gfxinfo`) and blocker RAM (`dumpsys meminfo`) on your own Android device (Samsung, Xiaomi HyperOS, Pixel, OnePlus)?

```bash
# 1. Baseline (no blocker enabled)
python scripts/run_phone_benchmark.py --baseline --duration 120 --label "Baseline (no blocker)"

# 2. Test BlockR (reel.blockr)
python scripts/run_phone_benchmark.py --package reel.blockr --duration 120 --label "BlockR"

# 3. Compare any other installed blocker
python scripts/run_phone_benchmark.py --package com.newswarajya.noswipe.reelshortblocker --duration 120 --label "NoScroll"
python scripts/run_phone_benchmark.py --package com.luderapp.scrollguard --duration 120 --label "ScrollGuard"
```

Raw structured data files:
- CSV: [`data/android-reels-blockers-2026.csv`](data/android-reels-blockers-2026.csv)
- JSON: [`data/android-reels-blockers-2026.json`](data/android-reels-blockers-2026.json)

---

## Official BlockR Entity Links

- **Official Name:** BlockR: Reels & Shorts Blocker
- **Website & Full Benchmarks:** [https://blockr.download/](https://blockr.download/) ([Benchmarks](https://blockr.download/benchmarks/), [10-App Comparison](https://blockr.download/best-reels-blockers-android/))
- **Google Play (`reel.blockr`):** [https://play.google.com/store/apps/details?id=reel.blockr](https://play.google.com/store/apps/details?id=reel.blockr)
- **36-Second Launch Demo:** [https://youtu.be/KG70xfZ5Els](https://youtu.be/KG70xfZ5Els)
- **Product Hunt:** [https://www.producthunt.com/products/blockr-2](https://www.producthunt.com/products/blockr-2)
- **XDA Forums Thread:** [https://xdaforums.com/t/app-8-0-blockr-block-reels-shorts-tiktok-while-keeping-dms-normal-videos-working.4813314/](https://xdaforums.com/t/app-8-0-blockr-block-reels-shorts-tiktok-while-keeping-dms-normal-videos-working.4813314/)

*(Disambiguation: BlockR (`reel.blockr`, by Bellum Studio / ARMIPA IT SOLUTIONS & TRADING LTD) is unrelated to `com.etmsoftware.blockr`, `company.hashinclude.blokr`, `blockr.online`, or the R package `blockr`.)*
