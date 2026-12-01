# Text schwärzen Plus 2.10.33

The first **stable** release of Text schwärzen Plus. Everything is measured on real
systems — macOS, Windows 10, Ubuntu 26.04 and an Android 14 emulator.

## What changed since beta1 (2.10.26)

- **Windows: the editor works.** A stray empty window titled "tk" and a black drawing area
  were caused by the editor creating its window **without a parent**. Fixed; verified on a
  real Windows machine with screenshots before and after.
- **macOS: the automatic redaction works again.** The bundle pointed `TESSDATA_PREFIX` at
  its own small `tessdata` folder, which broke the system Tesseract — the app redacted
  **nothing** and said "nothing sensitive found". Measured: 0 changed pixels before,
  153,561 after.
- **One name for the result file.** Android wrote `-geschwaerzt.txt`, the desktop versions
  write `-bearbeitet` (English: `-edited`). Android now matches — verified on the device.
- **German umlauts in Android messages.** "Text geschwaerzt", "Woerter erkannt" and a raw
  `content://…` address as the save location are gone: "Text geschwärzt", "Wörter erkannt",
  "Gespeichert: Downloads/…".
- **Three ways to open a result** on Android went to Google Photos/Drive — all three now
  open the app's own editor.
- **Windows installer** with start menu, desktop shortcut and uninstaller.

## How it was tested

- Desktop (macOS, Windows, Ubuntu): 11, 11 and 12 automated suites green — every button,
  every dialog, PDF search across pages, text viewer with search, eight languages,
  rotation at 100/25/8/7 %, colour sets, byte- and pixel-identical results across systems.
- Android: five instrumented tests (UIAutomator) green — start window and menu, six colour
  sets, all eight languages, all seven tools, drawing, undo and "Done".

## Known limits

- The Android build does not yet have every tool of the desktop version.
- A glance at the result is still necessary: names without an address or number are not
  recognised reliably.
- The macOS app is not signed or notarised (no developer account) — right-click → Open.
