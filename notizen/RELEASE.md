# Text schwärzen Plus 2.10.60

## Der Bau prüft jetzt, was er ausliefert

Zwei Fehler der letzten Tage wären so nicht bis zu euch gekommen:

- Das Linux-Programm startete auf älteren Rechnern nicht (»Ungültiger Maschinenbefehl«).
  Der Prüflauf im Bau lief auf **demselben** Rechner, der das Paket gebaut hat — dort
  funktionierte es. Jetzt startet das **fertige** Paket zusätzlich in Containern älterer
  Verteilungen (Ubuntu 22.04, Debian 12) und muß nachweislich schwärzen.
- Das macOS-Paket wurde im Bau **nie gestartet**. Jetzt läuft es dort und muß Bildpunkte
  ändern.
- Der Homebrew-Eintrag zeigte einmal auf eine gelöschte Fassung; `brew install` lief in einen
  404. Jetzt ruft der Bau **jede** Download-Adresse der Veröffentlichung und der Casks ab und
  bricht ab, wenn eine nicht mit 200 antwortet.

Am Programm selbst ändert sich nichts.
