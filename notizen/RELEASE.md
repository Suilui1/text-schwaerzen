# Text schwärzen Plus 2.10.61

## Das Linux-Programm läuft jetzt ab Ubuntu 22.04 und Debian 12

Der Rauchtest im Bau hat es gefunden, bevor es euch traf:

```
Failed to load Python shared library 'libpython3.12.so.1.0':
libm.so.6: version `GLIBC_2.38' not found
```

Das Bündel war auf einem sehr neuen Bausystem gebaut und verlangte deshalb **glibc 2.38**
(Ubuntu 24.04). Auf Ubuntu 22.04 und Debian 12 startete es gar nicht.

**Behoben:** Der Linux-Bau läuft jetzt auf Ubuntu 22.04 mit dem Python der Distribution.
Das fertige Programm startet damit ab **Ubuntu 22.04 / Debian 12** — geprüft, indem es in
Containern genau dieser beiden Verteilungen läuft und nachweislich schwärzt
(153 561 Bildpunkte, in beiden gleich).

## Der Bau prüft jetzt, was er ausliefert

- Das **fertige** Linux-Paket startet in Containern älterer Verteilungen und muß schwärzen.
- Die **macOS-App** wird im Bau gestartet (vorher nie).
- **Jede Download-Adresse** der Veröffentlichung und der Homebrew-Einträge wird abgerufen;
  antwortet eine nicht mit 200, bricht der Bau ab.

Am Programm selbst ändert sich nichts.
