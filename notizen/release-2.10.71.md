# Text schwärzen Plus 2.10.71

## Selbsttest im Programm — und auf allen vier Systemen gemessen

Der Selbsttest ist jetzt dort, wo man ihn sucht: als **Knopf neben »Info«** und als
**Menüpunkt »Ablage → Selbsttest…«**. Er prüft Fassung, Bauart des Programms, die
Texterkennung, das Schwärzen an einem selbst gezeichneten Probebild (Bildpunktvergleich)
und die mitgelieferten Bibliotheken. Wer keine Konsole hat — Windows —, bekommt den Bericht
zusätzlich als `selbsttest-bericht.txt` neben das Programm.

Gemessen auf allen vier Systemen, jeweils ohne Befund:

| System | Ergebnis |
|---|---|
| macOS Apple Silicon | Schwärzen 4 % → 44 % |
| macOS Intel | Schwärzen 4 % → 44 % |
| Windows 10 | Schwärzen 4 % → 44 %, mitgeliefertes Tesseract gefunden |
| Ubuntu 26.04 | Schwärzen 4 % → 43 % |

## Was dabei gefunden und behoben wurde

- **Das Mac-Image enthielt nur Apple Silicon** — auf Intel-Macs startete die App nicht.
  Jetzt liegen **zwei Apps** im Image: *(Apple Silicon).app* und *(Intel).app*.
- **Auf Linux schwärzte das Paket nichts.** Tesseract arbeitete auf demselben Rechner,
  die App fand aber keinen Text und meldete »nichts Sensibles gefunden«. Ursache: im
  PyInstaller-Paket wird `LD_LIBRARY_PATH` auf die entpackten Bibliotheken gesetzt; das
  System-Tesseract scheitert daran. Jetzt starten fremde Programme mit sauberer Umgebung —
  und ein Fehlschlag wird **gemeldet** statt verschwiegen.
- **Auf Windows meldete der Selbsttest fälschlich »Texterkennung fehlt«**, obwohl Tesseract
  im Paket liegt. Er sucht jetzt dort, wo das Programm es ablegt.
- **Texterkennung auf dem Mac ohne Zusatzinstallation:** Apple Vision erkennt die Wörter
  (deutsch und englisch); Tesseract muß dort nicht installiert werden.

## Pakete

| System | Datei |
|---|---|
| macOS | `Text-schwaerzen-macos.dmg` · `.pkg` — **zwei Apps im Image** |
| Windows | `Text-schwaerzen-Plus-windows-setup.exe` · `-windows.zip` |
| Linux | `Text-schwaerzen-Plus-linux.tar.gz` · `-linux-installer.tar.gz` |
| Android | `Text-schwaerzen-android.apk` (versionCode 119) |

## Nicht geprüft

- Die Fenster auf Windows und Ubuntu: dort lief nur der kopflose Selbsttest. Die
  Mac-Oberfläche hat der Betreiber selbst gesehen, die Bedienung von Windows und Linux nicht.
- Das Android-APK auf einem echten Gerät (nur der Emulator mit Android 14).
