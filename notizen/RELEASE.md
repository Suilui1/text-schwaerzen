# Text schwärzen Plus 2.10.57

## Die Linux-Fassung startet jetzt auch auf älteren Rechnern

Das mitgelieferte Linux-Programm stürzte auf Rechnern mit älteren Prozessoren sofort ab
(»Ungültiger Maschinenbefehl«). Gemessen wurde das auf einem Intel i5 von 2012 — der Rechner,
auf dem es auffiel. Das `.deb` mit den Python-Quellen lief dort die ganze Zeit.

**Behoben:** Das Linux-Programm wird jetzt mit dem Python der Distribution gebaut, nicht mit
einer Fassung, die neuere Prozessorbefehle voraussetzt. Es läuft damit auch auf Rechnern, die
kein AVX2 können.

Betroffen war nur das **Linux-Programm** (`Text-schwaerzen-Plus-linux.tar.gz`). Windows, macOS
und Android sind unverändert.
