# Text schwärzen Plus 2.10.72

## Das Werkzeug heißt jetzt »Schwärzen«

Bisher stand dort »Kasten«. Das Werkzeug füllt **immer schwarz** und hat **keine Farbwahl** mehr —
so, wie es das Schwärzen verlangt. »Markieren« deckt das farbige Markieren ab. Auf Android hieß
das Werkzeug schon immer so; jetzt sind alle Fassungen gleich.

Der interne Name bleibt erhalten, damit früher gespeicherte Markierungen gültig bleiben.

## Rückfragen kommen nach vorn

Auf Windows blieb die Rückfrage »Was schwärzen?« hinter dem Hauptfenster und ließ sich nicht
bedienen. Sie holt sich jetzt nach dem Zeichnen nach vorn und behält ihre Sperre. Dasselbe gilt
für die vier anderen Dialoge (Text ansehen, Rahmen ziehen, Fortschritt, Schließen).

## Texterkennung: auf dem Mac ohne Zusatzinstallation

Auf macOS erkennt Apple Vision (deutsch und englisch) — Tesseract muß dort nicht installiert
werden. Auf Windows und Linux bleibt es bei Tesseract, das die Pakete mitbringen. Fremde
Programme starten jetzt mit gesäuberter Umgebung; scheitert die Erkennung, wird der Grund
**gemeldet** statt verschwiegen.

## Selbsttest im Programm

Knopf neben »Info« und Menüpunkt »Ablage → Selbsttest…«. Er prüft Fassung, Bauart,
Texterkennung, Schwärzen an einem Probebild und die Bibliotheken. Ohne Fenster:
`--selbsttest`; auf Windows schreibt er zusätzlich `selbsttest-bericht.txt`.

## Behoben in dieser Fassung

- **Linux: der Editor stürzte ab** (`PIL._tkinter_finder` fehlte im Paket) — Bildbearbeitung
  war dort nicht möglich. Baustufe ergänzt.
- **macOS-Bündel** trägt jetzt die richtige Fassung (vorher `0.0.0`) und eine saubere Kennung;
  im Image liegen zwei Apps: Apple Silicon und Intel.

## Nicht geprüft

- Windows und Ubuntu: die Fenster habe ich fotografiert, aber nicht jede Funktion angeklickt.
- Android: nicht auf einem echten Gerät (nur Emulator, Android 14).
- Der MacBook (Intel) wird nachgezogen, sobald er wieder läuft.
