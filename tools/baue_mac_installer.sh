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
Text schwärzen — Fassung $FASSUNG

1. Das Symbol „$APPNAME" auf den Ordner „Programme" ziehen.
2. Das Fenster schließen (das DMG wird ausgeworfen).

3. Beim ERSTEN Start — ab macOS 15, also auch macOS 26 und 27:
   Doppelklick auf „$APPNAME". macOS meldet: »… kann nicht geöffnet werden, weil
   Apple nicht prüfen kann, ob sie Schadsoftware enthält.«

   Dann:
     a) Apfelmenü → Systemeinstellungen
     b) Datenschutz & Sicherheit → Abschnitt „Sicherheit"
     c) Dort steht die Meldung zu „$APPNAME" mit dem Knopf „Dennoch öffnen"
     d) „Dennoch öffnen" → mit Touch ID oder Paßwort bestätigen
     e) Das Programm noch einmal starten — ab jetzt mit Doppelklick.

   Warum nicht der Rechtsklick? Bis macOS 14 half: rechte Maustaste → „Öffnen" →
   im Dialog noch einmal „Öffnen". Seit macOS 15 fehlt dieser zweite Knopf; der Weg
   führt über die Systemeinstellungen. Beides ist dasselbe: eine einmalige Freigabe.

   Grund: Das Programm ist nicht bei Apple angemeldet (kein Entwicklerkonto).
   Nach der Freigabe fragt macOS nicht wieder.

Das Programm rechnet auf dem Gerät; nur die Update-Prüfung geht auf Klick ins Netz.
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
# Quarantäne entfernen. Umbenennen NUR, wenn der Paketname ohne Umlaut ist und ein
# anderer Zielname gewünscht wurde (native App: „Text schwaerzen.app" → „Text schwärzen.app").
QUELLE="/Applications/$NUTZLAST"
ZIELNAME="/Applications/$ENDNAME"
# RIEGEL (30.11.2026): Hier stand bisher nur \`rm -rf "\$ZIELNAME"\`. Wenn am Zielort eine
# ANDERE App lag, wurde sie damit gelöscht — bei 2.10.7 ist so die native App verschwunden.
# Jetzt wird die Kennung verglichen; gehört der Zielort einer anderen App, bricht die
# Installation ab, statt zu löschen.
if [ "\$QUELLE" != "\$ZIELNAME" ] && [ -d "\$QUELLE" ]; then
  if [ -d "\$ZIELNAME" ]; then
    ALT=\$(/usr/libexec/PlistBuddy -c "Print :CFBundleIdentifier" "\$ZIELNAME/Contents/Info.plist" 2>/dev/null || echo "?")
    NEU=\$(/usr/libexec/PlistBuddy -c "Print :CFBundleIdentifier" "\$QUELLE/Contents/Info.plist" 2>/dev/null || echo "?")
    # Erlaubt ist das Ersetzen UNSERER Apps (de.julius-k.text…, z. B. der alten
    # Tk-Fassung 2.10.10 mit noch alter Kennung). Fremde Apps werden nie gelöscht.
    case "\$ALT" in de.julius-k.text*) ALT="\$NEU" ;; esac
    if [ "\$ALT" != "\$NEU" ] && [ "\$ALT" != "?" ]; then
      echo "ABBRUCH: \$ZIELNAME gehört einer anderen App (Kennung \$ALT, dieses Paket: \$NEU)."
      echo "  Es wird nichts gelöscht. Bitte den Ordner von Hand entfernen und neu installieren."
      exit 1
    fi
  fi
  /bin/rm -rf "\$ZIELNAME"
  /bin/mv "\$QUELLE" "\$ZIELNAME"
fi
/usr/bin/xattr -dr com.apple.quarantine "\$ZIELNAME" 2>/dev/null || true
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
