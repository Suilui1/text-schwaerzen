# Text schwärzen Plus 2.10.68

## Die App läuft wieder auf Intel-Macs

Die zuletzt ausgelieferte Fassung war **nur für Apple Silicon** gebaut. Auf einem Intel-Mac
verweigerte macOS den Start: „… auf diesem Mac nicht unterstützt". Die 2.9.0 lief dort noch —
seitdem war der Intel-Teil verlorengegangen.

Diese Fassung ist **wieder universell**: `x86_64 arm64`, geprüft direkt vom Image.

## Drei Selbsttests, unabhängig voneinander

- **macOS-App** (`selbsttest/selbsttest_macos.py`): Architektur, Signatur, Wirkung (gezielt und
  alles), Standfestigkeit, Fehlerfall — gegen ein Prüfbild, Bildpunkt für Bildpunkt verglichen.
- **Android** (`selbsttest/selbsttest_android.sh`): Bau, JVM-Tests, Gerätetests auf dem
  Emulator, Start und Absturzprüfung, Bildschirmfoto.
- **Python/Tk** (`selbsttest/selbsttest_python.sh`, macOS/Windows/Linux): alle vier Modi, jede
  Ausgabe gegen die Quelle geprüft.

## Behoben

- **`WindowLeaked`:** Ein Dialog konnte auf einer bereits beendeten Ansicht erscheinen.
- **Gerätetests** waren sprachabhängig (der Emulator stand auf Französisch) und prüften den
  Editor, ohne auf ihn zu warten.
- **Bau-Skript:** Es schrieb die Fassung fest auf 2.9.0, rief den Kopflauf mit `--bild` statt
  `--test` auf und baute nach `Text schwärzen.app` — ohne „Plus".

## Die Pakete dieser Fassung

| System | Datei | Was darin ist |
|---|---|---|
| macOS | `Text-schwaerzen-macos.dmg` · `.pkg` | App 2.10.68, **x86_64 + arm64** |
| Windows | `Text-schwaerzen-Plus-windows-setup.exe` · `-windows.zip` | Rechner-Fassung mit Python und Sprachmodellen |
| Linux | `Text-schwaerzen-Plus-linux.tar.gz` · `-linux-installer.tar.gz` | Rechner-Fassung, dazu ein `.deb` im Installer-Paket |
| Android | `Text-schwaerzen-android.apk` | versionCode 116, versionName 2.10.68, mit dem eigenen Schlüssel signiert |
