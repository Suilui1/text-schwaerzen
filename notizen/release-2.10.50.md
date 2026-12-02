# Text schwärzen Plus 2.10.50 — Android über Obtainium

## Android ohne Google Play

Die Android-Fassung liegt ab jetzt als **eigene Datei** an jeder Veröffentlichung:
`Text-schwaerzen-android.apk`. Damit kann man sie mit **Obtainium** installieren und
aktuell halten — ein freies Programm, das Veröffentlichungen aus GitHub liest:

1. Obtainium installieren (APK aus dessen Veröffentlichung)
2. In Obtainium auf `+` tippen und `https://github.com/Suilui1/text-schwaerzen-plus` einfügen
3. Hinzufügen → installieren

Danach meldet Obtainium jede neue Fassung selbst.

## Was sich am Paket geändert hat

- **Nur noch echte Telefone:** Die Bibliotheken für x86 und x86_64 (Emulatoren) waren
  mitgepackt. Das APK schrumpft dadurch von **65,8 MB auf 32,2 MB**.
- **Mit eigenem Schlüssel gebaut:** Bisher entstand in der Bau-Automatik ein Debug-Paket mit
  dem Standardschlüssel des Bau-Rechners — bei jedem Lauf ein anderer. Obtainium hätte
  Updates deshalb verweigert. Jetzt wird mit dem Projekt-Schlüssel signiert (derselbe wie
  bisher, `CN=Text schwaerzen`), und ein Prüfschritt kontrolliert die Signatur bei jedem Bau.
- `versionCode 98`, `versionName 2.10.50`.

## Unverändert

Die Erkennung (ML Kit, auf dem Gerät), das Schwärzen in Bildern und PDFs, die Wortauswahl,
alle acht Sprachen der Oberfläche — und: die App braucht **kein Netz** und **keine
Berechtigungen**.
