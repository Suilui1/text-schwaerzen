# Text schwärzen Plus 2.10.49

## Das Bild bleibt beim Drehen

Julius: **„beim drehen ins querformat … ›bild konnte nicht geladen werden‹"**.

Ursache: Der Editor bekam das Bild **nur über ein statisches Feld** und keinen Dateipfad.
Beim Drehen baut Android die Activity neu, das Feld ist leer — der Editor schließt sich.
Jetzt legt der Aufrufer das Bild zusätzlich als Datei ab und übergibt den Pfad.

Zwei Gerätetests, beide grün: `drehenBehaeltDasBild` (Editor bleibt offen) und
`drehenOhneDateiZeigtDenFehler` (Gegenprobe über den alten Weg: Editor ist weg).
