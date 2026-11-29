# Text schwärzen 2.10.1

**Behebt einen ernsten Fehler beim Schwärzen von Bildern.** Gefunden, nachdem Julius
gemeldet hat: „Verwischen geht nicht."

## Was falsch war

Die Kästen wurden **Wort für Wort** gezeichnet. Dadurch blieben die Zwischenräume weiß,
und Buchstaben, die die Texterkennung nicht zum Wort zählte (am Wortrand), standen weiter
lesbar da — im Bild war nach dem Schwärzen noch ein „s" zu sehen.

## Was jetzt gilt

Je erkannter Zeile wird **ein durchgehender Kasten** vom ersten bis zum letzten Wort
gezeichnet, mit Rand nach allen Seiten. Damit ist die Zeile vollständig unkenntlich.

Dasselbe gilt für „Wörter ankreuzen" (etwas größerer Rand).

## Außerdem

- Beim Schwärzen von **Textdateien** sagt die App jetzt, wo das Ergebnis liegt
  (`…-geschwaerzt.txt`). Vorher stand der Ort nirgends.

## Grenze, ehrlich

Die Prüfungen dieses Projekts hatten **nie das Ergebnisbild angesehen** — sie prüften, ob
die App läuft, nicht ob die Schwärzung greift. Das ist die Lücke, durch die dieser Fehler
bis in eine Veröffentlichung kam.
