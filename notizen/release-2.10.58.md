# Text schwärzen Plus 2.10.58

## Das Linux-Programm läuft wieder auf älteren Rechnern

Das mitgelieferte Linux-Programm (`Text-schwaerzen-Plus-linux.tar.gz`) startete auf Rechnern
mit älteren Prozessoren nicht: Es brach sofort mit »Ungültiger Maschinenbefehl« ab. Gemessen
wurde das auf einem Intel i5 von 2012 — dem Rechner, auf dem es auffiel. Das `.deb` mit den
Python-Quellen lief dort die ganze Zeit.

**Ursache:** Das Programm wurde auf einem Bausystem mit neuerem Python gebaut, und dessen
Programmbibliothek setzt Prozessorbefehle voraus, die erst neuere Geräte können.

**Behoben:** Der Linux-Bau läuft jetzt auf einem älteren Bausystem mit dem Python der
Distribution. Das Programm startet damit auch auf Rechnern ohne diese Befehle.

Betroffen war nur das **Linux-Programm**. Windows, macOS und Android sind unverändert.
