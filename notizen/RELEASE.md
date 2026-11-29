# Text schwärzen 2.10.3

**Behebt zwei Fehler, die Julius auf Windows 10 gesehen hat — und schließt die Lücke in den
Prüfungen, durch die sie unbemerkt blieben.**

## Das Editor-Fenster „Markieren"

**Abgeschnitten.** Die Fenstergröße stand fest auf `1100x760`. Auf einem 1366×768-Rechner
ist das mit Titelleiste und Taskleiste höher als der Bildschirm — die oberen Knopfreihen und
die untere Zeile waren weg. Jetzt richtet sich das Fenster nach dem Bildschirm
(92 % der Breite, 78 % der Höhe, mittig, mit Mindestgröße).

**Nicht im Design.** Der Editor benutzte reine System-Widgets ohne Farbsatz. Jetzt trägt er
dieselben fünf Farbsätze wie das Hauptfenster (Fläche, Schrift, Knöpfe, Felder, Rollbalken).

## Die Lücke in den Prüfungen

Die bisherige Editor-Prüfung zählte nur, wie viele Felder je Werkzeug bedienbar sind —
**Maße und Farben hatte sie nie angesehen**. Neu: `tests/pruefe_editor_fenster.py` prüft
- Fenster nicht breiter/höher als der Bildschirm,
- alle Kanten auf dem Bildschirm,
- Kopf- und Fußleiste innerhalb des Fensters,
- Fensterfläche und Knöpfe in der Farbsatzfarbe.

Sie läuft in der CI **auf einem 1366×768-Bildschirm** (xvfb) — genau der Größe, auf der der
Fehler auftrat.

## Außerdem

- **Verwischen** im Editor zerstört die Zeichen jetzt wirklich: Radius ein Drittel der kurzen
  Seite (mindestens 12), drei Durchgänge. Vorher war es ein Achtel — der Text blieb lesbar.
- Der eingebaute **Selbsttest mißt** die Schwärzung (helle Pixel je erkanntem Wort) und den
  Kontrast beim Verwischen, statt nur „läuft" zu melden.
