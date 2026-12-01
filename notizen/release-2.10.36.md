# Text schwärzen Plus 2.10.36

## Behoben: „Ja"/„Nein" statt „Yes"/„No"

Julius schickte das Bildschirmfoto der Update-Rückfrage: in einer deutschen Oberfläche
standen **„No"** und **„Yes"**. Ursache: `messagebox` beschriftet seine Knöpfe in der Sprache
des **Systems**, nicht der App.

Jetzt haben **alle** Rückfragen eigene Knöpfe aus dem Sprachkatalog: Ja/Nein, Yes/No,
Oui/Non, Sí/No, Sì/No, Sim/Não, はい/いいえ, 是/否. Drei Stellen waren betroffen:
Update-Prüfung (zwei Wege) und Löschen einer Ergebnisdatei (zwei Wege).

**Riegel:** `tests/pruefe_systemsprache.py` durchsucht alle Quellen und schlägt an, mit
Gegenprobe. Gemessen: 0 Funde; mit absichtlichem Fehler 1 Fund, danach wieder 0.
