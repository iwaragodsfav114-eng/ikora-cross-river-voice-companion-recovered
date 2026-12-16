# Recovery notes

## Input

`ikora--cross-river-voice-companion-1.0.0.apk`, Android package version 1.0.0, supplied by the project owner.

## What was recoverable

The APK is an Expo/React Native Android build. The main JavaScript is stored as a Hermes bytecode bundle at `assets/index.android.bundle`; the Expo config is stored at `assets/app.config`. The package also includes generated native libraries and compiled Android resources.

## What was not recoverable exactly

The original TypeScript/JavaScript source files, git history, package lockfile, tests, design files, server implementation, and exact API request schemas were not embedded as plain source. The app screens in `app/` are therefore a maintainable reconstruction based on evidence, not a byte-for-byte decompilation.

## Evidence used

- App name: `Ikora — Cross River Voice Companion`.
- Backend: `https://ikora-i6kftzj9.manus.space`.
- Audio permissions: `RECORD_AUDIO`, `MODIFY_AUDIO_SETTINGS`, foreground media playback.
- Key strings: `DAILY ROUTINE`, `FARMER & EXTENSION AGENT`, `private health notes`, `What are you feeling?`, crop/animal prompts, and `health-sync`.
- Framework: Expo SDK 58, Expo Router, Expo Audio, Expo Video, React Native.

## Recommended next steps

1. Confirm ownership and licensing for the original app and all bundled assets.
2. Connect the repository to the original backend contract and authentication provider.
3. Test microphone permission, offline note storage, sync retry, and deletion behavior on a physical Android device.
4. Replace inferred UI copy and mode behavior with approved product requirements.
5. Add tests and a fresh signing configuration rather than reusing the APK certificate.
