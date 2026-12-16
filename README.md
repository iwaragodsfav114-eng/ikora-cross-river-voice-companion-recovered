# Ikora — Cross River Voice Companion (APK recovery)

This repository contains a **clean reconstruction** of the Ikora Android app from the supplied `ikora--cross-river-voice-companion-1.0.0.apk`, plus the original recoverable APK artifacts. It is not represented as the original source repository: production APKs contain compiled JavaScript/Hermes bytecode and generated native resources, not the original TypeScript file tree.

## Why Ikora exists

Ikora is designed as a voice-first companion for Cross River users. The evidence recovered from the bundle points to three connected jobs: a conversational daily check-in, practical questions for farmers and extension agents, and private health-note capture. The app reduces the friction of typing, provides a simple prompt such as “What are you feeling?”, and supports a sync-backed experience when the user chooses to connect.

## Observed feature set

- **Voice-first input:** the APK requests `RECORD_AUDIO` and uses Expo Audio.
- **Daily routine:** a guided conversational check-in flow is present in the bundle.
- **Farmer and extension agent support:** prompts include crop/animal questions and the phrase “What has changed on the leaves this week?”.
- **Private health notes:** the bundle includes “private health notes”, note deletion, and “This note is not a diagnosis.” language.
- **Sync/session infrastructure:** the build contains an Ikora API base URL, authentication/session strings, and `/api/ikora/health-sync`.
- **Cross-platform Expo foundation:** SDK 58, Expo Router, React Native, Expo Audio, Expo Video, and portrait orientation are present in the build config.

## Run the reconstruction

```bash
npm install
npx expo start
```

The reconstruction deliberately keeps the API call in `lib/api.ts` behind a small typed boundary. The original request contract was not recoverable as readable source, so adjust that adapter against the deployed backend before using it in production.

## Recovery artifacts

- `recovered/index.android.bundle` — original Hermes/React Native Android bundle extracted from the APK.
- `recovered/app.config.json` — original Expo app configuration extracted from the APK.
- `recovered/feature-evidence.txt` — readable strings and route/API evidence.
- `docs/recovery-notes.md` — limits, provenance, and next steps.
- `video/ikora-demo.mp4` — narrated feature walkthrough.

## Important provenance and safety note

Only publish this repository if you own the app or have permission to reverse engineer and redistribute its code/assets. Do not commit production credentials, session tokens, private user data, or the APK’s signing keys.
