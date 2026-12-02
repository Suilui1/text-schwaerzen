#!/bin/bash
# Baut aus der fertigen App ein DMG (zum Ziehen) und ein PKG (zum Doppelklicken).
#
# Herkunft: `werkzeuge/baue_mac_installer.sh` aus dem Arbeitsbereich (26.11.2026). Dieses
# Skript war schon einmal da und wurde beim Neubau am 29.11.2026 übersehen — die drei
# Bequemlichkeiten fehlten danach: „Programme"-Verknüpfung im DMG, „So installieren.txt"
# und die Umlaut-Lösung im PKG.
#
# Aufruf: tools/baue_mac_installer.sh <App-Pfad> <Zielordner> [Fassung]
# Ergebnis: <Ziel>/Text-schwaerzen-macos.dmg und <Ziel>/Text-schwaerzen-macos.pkg
set -euo pipefail

APP="${1:?App-Pfad fehlt}"
ZIEL="${2:?Zielordner fehlt}"
FASSUNG="${3:-0.0.0}"
# Optional: Name im Paket (ohne Umlaute!) und Name nach der Installation.
# Die native Swift-App heißt „Text schwärzen" — pkgbuild kann Umlaute im Payload nicht,
# deshalb „Text schwaerzen.app" einpacken und im postinstall umbenennen.
NUTZLAST="${4:-Text-schwaerzen.app}"
ENDNAME="${5:-$NUTZLAST}"
NAME="${6:-Text-schwaerzen-macos}"

[ -d "$APP" ] || { echo "FEHLER: $APP ist kein Bündel"; exit 1; }
mkdir -p "$ZIEL"
APPNAME="$(basename "$APP" .app)"       # z. B. Text-schwaerzen

# ---------------------------------------------------------------- 1. DMG
echo "== 1. DMG =="
DMGORDNER="$(mktemp -d)"
trap 'rm -rf "$DMGORDNER"' EXIT
cp -R "$APP" "$DMGORDNER/"
ln -s /Applications "$DMGORDNER/Programme"
cat > "$DMGORDNER/So installieren.txt" <<TEXT
Text schwärzen — Fassung $FASSUNG — so installieren
=====================================================

Zwei Wege. Der erste ist der sauberste: dabei gehört das Programm DIR.
Beim .pkg (Weg B) läuft das Apple-Installationsprogramm als root — es braucht dein
Paßwort, und die App gehört anschließend trotzdem dir, weil das Paket sie übergibt.


A) Das .dmg — zum Ziehen (empfohlen: keine Administratorrechte nötig)
---------------------------------------------------------------------
1. Doppelklick auf Text-schwaerzen-macos.pkg.
2. macOS meldet: »… kann nicht geöffnet werden, weil Apple nicht prüfen kann, ob sie
   Schadsoftware enthält.« Darunter zwei Knöpfe: »In den Papierkorb« und »Fertig«.
   → »Fertig« wählen. (NICHT »In den Papierkorb« — der löscht das Paket.)
3. Apfelmenü → Systemeinstellungen → »Datenschutz & Sicherheit«.
   Nach unten scrollen bis zum Abschnitt »Sicherheit«.
   Dort steht die Meldung zum Paket mit dem Knopf »Dennoch öffnen«.
   → »Dennoch öffnen« drücken.
   (Der Knopf erscheint dort etwa eine Stunde lang nach dem Doppelklick.)
4. Jetzt erscheint ein ZWEITER Dialog — diesmal vom Installationsprogramm selbst.
   Auch dort »Dennoch öffnen« drücken.
5. Paßwort eingeben oder mit Touch ID bestätigen. Die Installation läuft durch.
6. Fertig: "$APPNAME" liegt in »Programme« und startet per Doppelklick.


B) Das .pkg — der Installer-Weg (fragt nach Paßwort)
---------------------------------------------------
1. Doppelklick auf das .dmg, das Fenster öffnet sich.
2. "$APPNAME" auf den Ordner »Programme« ziehen, Fenster schließen.
3. Beim ersten Start dasselbe wie oben ab Schritt 2: Doppelklick auf das Programm,
   »Fertig«, dann Systemeinstellungen → »Datenschutz & Sicherheit« → »Dennoch öffnen«,
   und im zweiten Dialog (vom Programm selbst) noch einmal »Dennoch öffnen«.
4. Ab jetzt startet es per Doppelklick.


Update über eine BESTEHENDE Installation
---------------------------------------
Das gilt für BEIDE Wege — für das .pkg genauso wie für das .dmg: Ist das Programm schon
installiert, genügt Doppelklick und Paßwort. Die Freigabe (Systemeinstellungen →
»Dennoch öffnen«) braucht es nur bei der ERSTEN Installation. macOS fragt nur dann
wieder, wenn das Programm zwischenzeitlich entfernt oder neu geladen wurde.

Warum das so ist
----------------
Das Programm ist nicht bei Apple angemeldet (kein Entwicklerkonto, das kostet jährlich).
macOS fragt deshalb EINMAL nach einer Freigabe. Danach fragt es nicht wieder.


Wenn etwas nicht klappt
-----------------------
· Kein »Dennoch öffnen« zu sehen: den Doppelklick wiederholen und sofort in die
  Systemeinstellungen gehen — der Knopf bleibt nur etwa eine Stunde stehen.
· Das Programm startet, zeigt aber kein Fenster: im Terminal
  »"$APPNAME"« von Hand starten und die Meldung an den Entwickler schicken.

TEXT
xattr -cr "$DMGORDNER" 2>/dev/null || true

rm -f "$ZIEL/$NAME.dmg"
# Erst das übliche Verfahren; auf dem CI-Läufer scheiterte es am Einhängen
# („No space left on device", obwohl Platz frei war) — dann das Verfahren ohne Einhängen.
if ! hdiutil create -quiet -volname "Text schwärzen" -srcfolder "$DMGORDNER" \
        -fs HFS+ -format UDZO -ov "$ZIEL/$NAME.dmg" 2>/dev/null; then
  echo "   hdiutil create scheiterte — makehybrid (ohne Einhängen)"
  rm -f "$ZIEL/$NAME.dmg"
  hdiutil makehybrid -hfs -hfs-volume-name "Text schwärzen" \
                     -o "$ZIEL/$NAME.dmg" "$DMGORDNER" >/dev/null
fi
echo "   $(ls -lh "$ZIEL/$NAME.dmg" | awk '{print $5}')  $NAME.dmg"

# ---------------------------------------------------------------- 2. PKG
echo "== 2. PKG =="
PKGORDNER="$(mktemp -d)"
SKRIPTE="$(mktemp -d)"
# pkgbuild kann KEINE Umlaute im Paketinhalt schreiben (26.11.2026 nachgewiesen:
# „Täst.app" bricht ab). Deshalb als „Text schwaerzen.app" einpacken und im
# postinstall umbenennen.
mkdir -p "$PKGORDNER/Applications"
# WICHTIG (30.11.2026): Auf dem Mac gibt es ZWEI Apps —
#   „Text schwärzen.app"   die native Swift-App (Text im Bild schwärzen, Editor)
#   „Text-schwaerzen.app"  die Tk-Fassung (Windows/Linux-Oberfläche, gleiche Funktionen)
# Mein erster PKG-Bau (2.10.7) installierte die Tk-App unter dem Namen der NATIVEN App und
# löschte sie dabei (postinstall: rm -rf "Text schwärzen.app") — Julius' native App war weg.
# Deshalb jetzt: eigener Name OHNE Umlaut (pkgbuild kann keine Umlaute im Payload),
# keine Umbenennung, und die native App wird nie angefaßt.
cp -R "$APP" "$PKGORDNER/Applications/$NUTZLAST"
chmod -R u+rwX,go+rX "$PKGORDNER"

cat > "$SKRIPTE/postinstall" <<SKRIPT
#!/bin/bash
# Nach der Installation: Quarantäne entfernen und — falls nötig — umbenennen.
#
# GRUNDREGEL SEIT 1.12.2026: Dieses Skript endet IMMER mit 0. Julius sah
# »Installation fehlgeschlagen« — ein Skript, das beim Umbenennen scheitert, darf die
# Installation nicht scheitern lassen; schlimmstenfalls steht die App unter ihrem
# ASCII-Namen da. (Vorher: exit 1 bei fremder Kennung, und ein hartes rm -rf.)
#
# \$2 ist das Zielvolume (bei einer normalen Installation »/«) — vorher stand hier fest
# »/Applications«, was bei einem anderen Volume ins Leere greift.
ZIEL="\$2"
[ -n "\$ZIEL" ] || ZIEL="/"
QUELLE="\$ZIEL/Applications/$NUTZLAST"
ZIELNAME="\$ZIEL/Applications/$ENDNAME"

if [ -d "\$QUELLE" ] && [ "\$QUELLE" != "\$ZIELNAME" ]; then
  /bin/rm -rf "\$ZIELNAME" 2>/dev/null
  if ! /bin/mv "\$QUELLE" "\$ZIELNAME" 2>/dev/null; then
    # Zweiter Versuch: kopieren statt verschieben
    /bin/cp -R "\$QUELLE" "\$ZIELNAME" 2>/dev/null && /bin/rm -rf "\$QUELLE" 2>/dev/null
  fi
fi
/usr/bin/xattr -dr com.apple.quarantine "\$ZIELNAME" 2>/dev/null
/usr/bin/xattr -dr com.apple.quarantine "\$QUELLE" 2>/dev/null

# BESITZ AN DEN NUTZER (2.12.2026). Das Installationsprogramm läuft als root, deshalb
# gehörte die App danach root:wheel — und ließ sich nur noch mit Paßwort ersetzen.
# Julius: »warum ist die app in root gelandet«. Die App gehört dem, der angemeldet ist.
NUTZER="\$(/usr/bin/stat -f%Su /dev/console 2>/dev/null)"
case "\$NUTZER" in
  ""|root|loginwindow) ;;
  *) /usr/sbin/chown -R "\$NUTZER" "\$ZIELNAME" 2>/dev/null ;;
esac
exit 0
SKRIPT
chmod 755 "$SKRIPTE/postinstall"

rm -f "$ZIEL/$NAME.pkg"
pkgbuild --quiet --root "$PKGORDNER" --identifier "de.julius-k.text-schwaerzen-rechner" \
         --version "$FASSUNG" --install-location "/" --scripts "$SKRIPTE" \
         "$ZIEL/$NAME.pkg"
rm -rf "$PKGORDNER" "$SKRIPTE"
echo "   $(ls -lh "$ZIEL/$NAME.pkg" | awk '{print $5}')  $NAME.pkg"

# ---------------------------------------------------------------- 3. Kontrolle
echo "== 3. Kontrolle =="
PRUEF="$(mktemp -d)"
# Einhängepunkt aus der Antwort von hdiutil lesen (nicht raten): die letzte Spalte ist der Pfad.
VOL="$(hdiutil attach -nobrowse -readonly "$ZIEL/$NAME.dmg" 2>/dev/null \
       | sed -n 's|^.*\(/Volumes/.*\)$|\1|p' | head -1)"
if [ -n "$VOL" ] && [ -d "$VOL" ]; then
  if true; then
    ANZAHL="$(ls -1 "$VOL" | wc -l | tr -d ' ')"
    LINK="$(ls -l "$VOL" | grep -c 'Programme -> /Applications' || true)"
    echo "   DMG: $ANZAHL Einträge, Programme-Verknüpfung: $LINK"
    if [ "$ANZAHL" -lt 3 ] || [ "$LINK" -lt 1 ]; then
      echo "   FEHLER: DMG unvollständig"; hdiutil detach "$VOL" >/dev/null 2>&1; exit 1
    fi
    hdiutil detach "$VOL" >/dev/null 2>&1
  fi
fi
pkgutil --payload-files "$ZIEL/$NAME.pkg" | grep -q "Applications/$NUTZLAST" \
  && echo "   PKG: App liegt unter Applications/" \
  || { echo "   FEHLER: PKG ohne App"; exit 1; }
rm -rf "$PRUEF"
echo "   fertig"
