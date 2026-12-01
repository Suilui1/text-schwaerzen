# Text schwärzen Plus 2.10.33

Die erste **gültige** Fassung von Text schwärzen Plus. Alles auf echten Systemen gemessen —
macOS, Windows 10, Ubuntu 26.04 und einem Android-14-Emulator.

## Was seit beta1 (2.10.26) geschah

- **Windows: der Editor funktioniert.** Ein leeres Fenster „tk" und eine schwarze
  Zeichenfläche entstanden, weil der Editor sein Fenster **ohne Elternfenster** erzeugte.
  Behoben und auf einem echten Windows-Rechner mit Bildschirmfotos vorher/nachher belegt.
- **macOS: die Automatik schwärzt wieder.** Das Bündel setzte `TESSDATA_PREFIX` auf seinen
  eigenen kleinen `tessdata`-Ordner und brach damit das System-Tesseract — die App
  schwärzte **nichts** und meldete „nichts Sensibles gefunden". Gemessen: 0 veränderte
  Bildpunkte vorher, 153.561 nachher.
- **Ein Name für die Ergebnisdatei.** Android schrieb `-geschwaerzt.txt`, die Rechner
  schreiben `-bearbeitet`. Android gleicht jetzt an — am Gerät geprüft.
- **Deutsche Umlaute in Android-Meldungen.** „Text geschwaerzt", „Woerter erkannt" und eine
  rohe `content://`-Adresse als Speicherort sind weg: „Text geschwärzt", „Wörter erkannt",
  „Gespeichert: Downloads/…".
- **Drei Wege zum Öffnen eines Ergebnisses** auf Android führten zu Google Photos/Drive —
  alle drei öffnen jetzt den eigenen Editor.
- **Windows-Installer** mit Startmenü, Schreibtisch-Verknüpfung und Deinstallation.

## Wie geprüft wurde

- Rechner (macOS, Windows, Ubuntu): 11, 11 und 12 automatische Prüfreihen grün — jeder
  Knopf, jeder Dialog, PDF-Suche über alle Seiten, Textansicht mit Suche, acht Sprachen,
  Drehen bei 100/25/8/7 %, Farbsätze, Byte- und pixelgleiche Ergebnisse über alle Systeme.
- Android: fünf Gerätetests (UIAutomator) grün — Startfenster und Menü, sechs Farbsätze,
  alle acht Sprachen, alle sieben Werkzeuge, Zeichnen, Rückgängig und „Fertig".

## Grenzen

- Die Android-Fassung hat noch nicht alle Werkzeuge der Rechner-Fassung.
- Ein Blick auf das Ergebnis bleibt nötig: Namen ohne Adresse oder Nummer erkennt die
  Automatik nicht sicher.
- Die Mac-App ist nicht signiert und nicht notarisiert (kein Entwicklerkonto) —
  Rechtsklick → Öffnen.
