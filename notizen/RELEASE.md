# Text schwärzen 2.10.7


**Neu: ein DMG für den Mac** — bisher gab es nur ein ZIP. Julius fragte: „wo sind die mac
installer dmg pkg".

## Was jetzt dabei ist

- **`Text-schwaerzen-macos.dmg`** — öffnen, App in den Programme-Ordner ziehen, fertig.
  Inhalt wie im ZIP: App, `tessdata` (Texterkennung, damit nichts nachinstalliert werden muß)
  und die README.
- **Ad-hoc-Signatur** der App (`codesign --sign -`), damit Gatekeeper nicht in jedem Fall
  blockt.

## Grenze, ehrlich

Eine **echte** Signatur und die Notarisierung bei Apple brauchen das Entwicklerkonto
(99 € im Jahr). Ohne sie kann macOS beim ersten Start „unbekannter Entwickler" melden; dann
hilft Rechtsklick → „Öffnen" oder Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch
öffnen". Ein **PKG-Installierer** ist bewußt nicht dabei: Das Programm sucht `tessdata`
neben der App; ein PKG müßte die Sprachdatei zuerst in das App-Bündel verschieben. Das ist
ein eigener Schritt, kein Nebenprodukt.
