# Text schwärzen Plus 2.10.55

## Die Besitzübergabe im Paket lief ins Leere — jetzt richtig

Julius fragte: **»ist die root problematik für das text tool pkg gelöst?«** — die ehrliche
Antwort war **nein**, und das ausgelieferte Paket hat es gezeigt:

```sh
NUTZER="runner"        # beim BAU eingesetzt — der Benutzer des Bau-Rechners
```

Mein `$(/usr/bin/stat -f%Su /dev/console)` stand in einer **unquotierten** Vorlage und wurde
deshalb schon beim Bauen ausgewertet. Auf jedem anderen Rechner gibt es keinen Benutzer
»runner«, der `chown` schlug still fehl — die App wäre wieder root geblieben.

**Behoben:** Das Kommando ist entschärft (`\$(…)`), steht also als Text im Paket und wird
**beim Installieren** ausgewertet. Nachgewiesen mit einer Probe-Vorlage: das erzeugte Skript
enthält `$(/usr/bin/stat -f%Su /dev/console)` und ruft beim Laufen den angemeldeten Benutzer ab.

Derselbe Fehler steckte **nicht** im JamMan-Paket — dort ist die Vorlage seit jeher in
Anführungszeichen gesetzt, deshalb stand die Abfrage dort schon richtig.

## Was das praktisch bedeutet

Nach einer Installation mit dem `.pkg` gehört die App dem angemeldeten Benutzer. Ersetzen und
Aktualisieren braucht danach **kein Paßwort** mehr. Wer das Paket gar nicht will: die DMG
macht es von Anfang an so.
