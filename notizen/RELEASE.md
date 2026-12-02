# Text schwärzen Plus 2.10.52

## Android über Obtainium — ohne Google Play

Julius: **»google ist ausgeschlossen kostet geld«**, danach **»GitHub + Obtainium«**.

Die Android-Fassung liegt ab 2.10.50 als **eigene Datei** an jeder Veröffentlichung:
`Text-schwaerzen-android.apk`. Damit läßt sie sich mit **Obtainium** installieren und aktuell
halten — ein freies Programm, das Veröffentlichungen aus GitHub liest:

1. Obtainium installieren (APK aus dessen Veröffentlichung)
2. In Obtainium auf `+` tippen und `https://github.com/Suilui1/text-schwaerzen-plus` einfügen
3. Hinzufügen → installieren

Danach meldet Obtainium jede neue Fassung selbst.

## Was sich am Paket geändert hat

- **Nur noch echte Telefone:** Die Bibliotheken für x86 und x86_64 (Emulatoren) waren
  mitgepackt. Das APK schrumpft von **65,8 MB auf 32,2 MB** (gemessen am geladenen Paket).
- **Mit eigenem Schlüssel gebaut:** Die Bau-Automatik erzeugte ein Debug-Paket mit dem
  Standardschlüssel des Bau-Rechners — bei jedem Lauf ein anderer, deshalb hätte Obtainium
  Updates verweigert. Jetzt wird das Keystore-Secret ausgepackt (lag seit 24.11. bereit) und
  `assembleRelease` gebaut; ein Prüfschritt kontrolliert die Signatur bei jedem Bau.
  Signatur: `CN=Text schwaerzen`, SHA-256 `05c2cf7f…` — **derselbe Schlüssel wie bisher**,
  deshalb klappt das Aktualisieren ohne Deinstallieren.
- `versionCode 99`, `versionName 2.10.52`.

## Unverändert

Erkennung (ML Kit, auf dem Gerät), Schwärzen in Bildern und PDFs, Wortauswahl, acht
Sprachen der Oberfläche — und: die App braucht **kein Netz** und **keine Berechtigungen**.
