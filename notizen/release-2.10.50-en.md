# Text schwärzen Plus 2.10.50 — Android via Obtainium

## Android without Google Play

The Android build now ships as its **own file** on every release:
`Text-schwaerzen-android.apk`. That allows installing and updating it with **Obtainium**, a
free app that reads releases from GitHub:

1. Install Obtainium (APK from its own releases)
2. In Obtainium tap `+` and paste `https://github.com/Suilui1/text-schwaerzen-plus`
3. Add → install

From then on Obtainium reports every new version.

## What changed in the package

- **Real phones only:** the libraries for x86 and x86_64 (emulators) were included. The APK
  shrinks from **65.8 MB to 32.2 MB**.
- **Built with the project key:** the automation used to produce a debug package signed with
  the build machine's default key — a different one on every run, which makes Obtainium refuse
  updates. It is now signed with the project key (the same as before, `CN=Text schwaerzen`),
  and a verification step checks the signature on every build.
- `versionCode 98`, `versionName 2.10.50`.

## Unchanged

Recognition (on-device ML Kit), redaction in images and PDFs, the word selection, all eight
interface languages — and: the app needs **no network** and **no permissions**.
