# Text schwärzen Plus 2.10.44

## Das Verwischen ist in der Vorschau sichtbar

Julius: **„auch hier verwischen auswahl nicht sichtbar"** (Android, Foto aus einem Auto).
Gemessene Ursache: Der Weichzeichner rechnete in voller Auflösung — bei 4000 × 3000 Punkten
mit dem Radius der doppelten kurzen Seite, siebenmal. Das dauerte Sekunden; solange stand
nur der grüne Umriß im Fenster.

Jetzt rechnet er auf höchstens 640 Punkten und wird danach wieder großgezeichnet:
**Kontrast 255 → 0 in 135 ms** auf einem 4000 × 3000-Foto (Gerätetest `VerwischZeit`).
