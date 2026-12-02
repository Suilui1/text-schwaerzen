# Text schwärzen Plus 2.10.55

## Was sich ändert

Nichts am Programm selbst — nur am Installationspaket für macOS.

**Wer das `.pkg` benutzt, bemerkt einen Unterschied:** Die App gehört nach der Installation
dem angemeldeten Benutzer und nicht mehr `root`. Damit lassen sich spätere Fassungen ohne
Paßwort ersetzen und aktualisieren.

Der Grund war ein Fehler in der Nachbereitung des Pakets: Sie sollte den Besitz übergeben, der
Befehl wurde aber beim **Bauen** ausgewertet statt beim Installieren — und lief dort ins Leere.

Wer die **DMG** benutzt, war nie betroffen: Beim Ziehen gehört die App ohnehin dem Benutzer.
