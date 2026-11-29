# Text schwärzen 2.10.9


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

## Was 2.10.8 ändert

- **Auswahlfelder im Editor waren unsichtbar.** Im Zustand »readonly« zeichnete das
  System-Thema einen HELLEN Hintergrund (#dcdad5), während die Schrift hell blieb —
  Pfeil-Stil, Farbe, Dicke und Anzeige wirkten abgeschaltet. Gemeldet von Julius:
  „optionen für pfeil nicht aktiv". Jetzt tragen die Felder in jedem Zustand die
  Farben des Farbsatzes. Die Prüfung mißt es (Feldfläche und Feldschrift je Zustand).

## Was 2.10.9 ändert

- **Das PKG faßt die native Mac-App nicht mehr an.** 2.10.7/2.10.8 installierten die
  Tk-Fassung als „Text schwärzen.app" — also unter dem Namen der nativen Swift-App, die
  dabei gelöscht wurde. Jetzt heißt die Tk-App im Paket und danach **„Text-schwaerzen.app"**;
  umbenannt oder gelöscht wird nichts mehr.
