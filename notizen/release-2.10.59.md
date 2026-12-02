# Text schwärzen Plus 2.10.59

## Zwei Dinge: Linux auf älteren Rechnern, und eine Zeile, die abgeschnitten war

**Das Linux-Programm** (`Text-schwaerzen-Plus-linux.tar.gz`) startete auf Rechnern mit
älteren Prozessoren nicht — es brach sofort mit »Ungültiger Maschinenbefehl« ab. Gemessen auf
einem Intel i5 von 2012. Ursache: gebaut auf einem Bausystem, dessen Programmbibliothek
neuere Prozessorbefehle voraussetzt. Der Linux-Bau läuft jetzt auf einem älteren Bausystem mit
dem Python der Distribution. Das `.deb` war nie betroffen.

**Die Statuszeile im Markier-Fenster** war einzeilig und wurde rechts abgeschnitten: deutsch
fehlte »änderbar)«, japanisch »ます）«. Sie darf jetzt zwei Zeilen — gemessen in acht Sprachen.

Alles andere bleibt: Erkennung auf dem Gerät, Schwärzen in Bildern und PDFs, kein Netz,
keine Berechtigungen.
