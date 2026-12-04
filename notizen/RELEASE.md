# Text schwärzen Plus 2.10.72

## Ein Selbsttest, den man findet

Bis jetzt gab es Prüfungen nur im Bau — im Programm war keiner zu sehen. Jetzt sitzt er
**im Fenster**: als Knopf neben »Info« und als Menüpunkt »Ablage → Selbsttest…«.

Er prüft, was sich am laufenden Programm messen läßt, und zeigt das Ergebnis im Fenster
(mit »Bericht kopieren«): Fassung, Bauart des Programms, die Texterkennung, das Schwärzen
an einem selbst gezeichneten Probebild — mit Bildpunktvergleich — und die mitgelieferten
Bibliotheken. Ohne Fenster geht es auch: `--selbsttest` auf der Befehlszeile.

## Die Mac-App wieder mit ihrem Menü — und auf beiden Mac-Arten

Die zuletzt ausgelieferte Mac-Fassung war nur für Apple Silicon gebaut und startete auf
Intel-Macs nicht. Im Image liegen deshalb **zwei Apps**:

- **Text schwärzen Plus (Apple Silicon).app** für M1 bis M4
- **Text schwärzen Plus (Intel).app** für Intel-Macs

Beide haben das gewohnte Fenster: Datei öffnen…, Ergebnis-Ordner wählen…, Zuletzt geöffnet,
Zuletzt bearbeitet, Sprache (acht Sprachen), Aussehen, Beenden.

## Texterkennung auf dem Mac ohne Zusatzinstallation

Auf macOS erkennt **Apple Vision** die Wörter (deutsch und englisch) — Tesseract muß dort
nicht mehr installiert werden. Auf Windows und Linux bleibt es bei Tesseract, das die
Pakete mitbringen.

## Was schon gemessen ist

- Selbsttest auf einem Intel-MacBook: Fassung, Bauart, Vision, Schwärzen (4 % → 47 %),
  PDF, Zertifikate — ohne Befund.
- Selbsttest beider Mac-Apps direkt aus dem Image — ohne Befund.
- Android: versionCode 117, mit dem eigenen Schlüssel signiert.
