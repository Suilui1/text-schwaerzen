# Text schwärzen Plus 2.10.63

## Der Bau prüft jetzt, was er wirklich hochgeladen hat

Neu in dieser Fassung ist nur die Prüfung selbst — am Programm ändert sich nichts.

- Das **fertige** Linux-Paket startet in Containern von Ubuntu 22.04 und Debian 12 und muß
  nachweislich schwärzen.
- Die **macOS-App** wird im Bau gestartet (vorher nie).
- **Jede Datei der Veröffentlichung** wird nach dem Hochladen abgerufen (HTTP 200, Größe
  plausibel), ebenso die drei Homebrew-Einträge. Antwortet eine nicht, bricht der Bau ab.

Diese drei Prüfungen haben beim Einbau zwei echte Fehler gefunden: ein Linux-Bündel, das nur
ab Ubuntu 24.04 lief, und eine Prüfung, die vor dem Hochladen lief und deshalb nur eine Datei
sah.
