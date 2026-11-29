# Text schwärzen 2.10.0

**Erste Fassung ohne Vorab-Kennzeichnung.** Rechner (Windows, Linux, macOS) und Android,
acht Sprachen, dieselben fünf Farbsätze wie das JamMan-Werkzeug.

## Was neu ist

- **Acht Sprachen** auf allen Plattformen: Deutsch, Englisch, Französisch, Spanisch,
  Chinesisch, Italienisch, Portugiesisch, Japanisch. Die Android-App hat eine eigene
  Sprachwahl (im Dialog „Darstellung"), die unabhängig von der Systemsprache gilt.
- **Fünf Farbsätze** auch auf Android: Tag, Abend, Nacht, Kunstlicht neutral,
  Kunstlicht warm — samt Dialogen in der Palettenfarbe.
- **Spendenknopf** wie im JamMan-Werkzeug, im Dialog „Mehr".
- **Android:** keine festen deutschen Texte mehr — alle 111 Texte je Sprache aus einer
  Tabelle; Sprache, die das Gerät nicht kennt, fällt auf Englisch zurück.
- **Sicherheit:** `allowBackup=false` (hier liegen ungeschwärzte Bilder), Dateien werden
  ausdrücklich geschlossen, XML nur ohne DTD und bis 2 MB.
- **Geprüft:** Die Prüfskripte laufen jetzt bei jeder Änderung in der CI
  (Oberfläche, 78 Dialoge, Gestaltung) — vorher nur auf dem Rechner des Entwicklers.

## Grenzen

- Die Android-App läuft ab Android 7 (minSdk 24); getestet im Emulator (Android 14).
- Auf echter Hardware ist die Android-Fassung noch nicht erprobt.
- Übersetzungen sind maschinell geprüft (Vollständigkeit, Platzhalter, Einheitlichkeit,
  Anrede) — nicht von Muttersprachlern gegengelesen.
