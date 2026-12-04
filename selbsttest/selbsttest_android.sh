#!/bin/bash
# Ausführlicher Selbsttest der Android-Fassung von »Text schwärzen Plus«.
#
# Was er tut (und warum):
#   1. JVM-Tests   — die Kernlogik (Prüfung, Schwärzung, Texte, Rechtschreibung) ohne Gerät.
#   2. Emulator    — der AVD »jamman-test« wird gestartet (mit Fenster, sofern gewünscht).
#   3. Gerätetests — die Instrumentiert-Tests laufen auf dem Emulator.
#   4. Start       — die App wird geöffnet, auf Absturz geprüft und fotografiert.
#
# Anlaß 4.12.2026: Die macOS-App war nur arm64 und startete auf Intel nicht; niemand hatte
# die Architektur geprüft. Für Android fehlte ein Prüflauf, der Bau, Tests und Start verbindet.
#
# Aufruf:  werkzeuge/text_selbsttest_android.sh [--ohne-fenster] [--ohne-emulator]
# Rückgabe: 0 = alles in Ordnung · 1 = Befund
set -uo pipefail

SDK="$HOME/Library/Android/sdk"
HIER="$(cd "$(dirname "$0")" && pwd)"
PROJEKT="${PROJEKT:-$(dirname "$HIER")/android}"
PAKET="de.juliusk.textschwaerzen"
FENSTER=1
EMULATOR=1
for arg in "$@"; do
  case "$arg" in
    --ohne-fenster) FENSTER=0 ;;
    --ohne-emulator) EMULATOR=0 ;;
  esac
done

FEHLER=0
ok()   { echo "  [ok]   $*"; }
fehl() { echo "  [FEHL] $*"; FEHLER=$((FEHLER + 1)); }

echo "  Selbsttest: Text schwärzen Plus (Android)"
[ -x "$SDK/emulator/emulator" ] || { fehl "Android-Emulator fehlt: $SDK/emulator"; exit 1; }
[ -d "$PROJEKT" ] || { fehl "Projekt fehlt: $PROJEKT"; exit 1; }
cd "$PROJEKT" || exit 1

# 1. Bauen (Debug-APK) und JVM-Tests
echo "  1. Bauen und JVM-Tests"
if timeout 1800 gradle --offline :app:assembleDebug :app:testDebugUnitTest > /tmp/android-bau.log 2>&1; then
  ok "Bau und JVM-Tests ohne Fehler"
else
  fehl "Bau oder JVM-Tests fehlgeschlagen (siehe /tmp/android-bau.log)"
  grep -E "FAILED|error:|AssertionError" /tmp/android-bau.log | head -5 | sed 's/^/         /'
fi
ANZAHL=$(/usr/bin/python3 - <<'PY'
import glob, xml.etree.ElementTree as ET
n = f = 0
for pfad in glob.glob("app/build/test-results/testDebugUnitTest/*.xml"):
    r = ET.parse(pfad).getroot()
    n += int(r.get("tests", 0)); f += int(r.get("failures", 0)) + int(r.get("errors", 0))
print("%d %d" % (n, f))
PY
)
ok "JVM-Tests: ${ANZAHL% *} Tests, ${ANZAHL#* } Fehler"

# 2. Emulator
if [ "$EMULATOR" = "1" ]; then
  echo "  2. Emulator"
  if ! adb devices | grep -q "emulator-.*device"; then
    ARGS=" -avd jamman-test -no-audio -no-boot-anim -gpu auto"
    [ "$FENSTER" = "0" ] && ARGS="$ARGS -no-window"
    ( cd "$SDK" && nohup ./emulator/emulator $ARGS > /tmp/android-emulator.log 2>&1 & )
    for _ in $(seq 1 40); do
      [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
      sleep 10
    done
  fi
  if [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; then
    ok "Emulator bereit: Android $(adb shell getprop ro.build.version.release | tr -d '\r')"
    # Sprache fest auf Deutsch (4.12.2026): Der AVD stand auf Französisch, die Gerätetests
    # suchen aber deutsche Beschriftungen (»Fertig«, »Markieren«, »Farbe«) — zwei Tests
    # fielen deshalb um, ohne daß die App etwas falsch machte.
    SPRACHE="$(adb shell getprop persist.sys.locale 2>/dev/null | tr -d '\r')"
    if [ "$SPRACHE" != "de-DE" ]; then
      adb root > /dev/null 2>&1
      adb shell setprop persist.sys.locale de-DE > /dev/null 2>&1
      adb reboot > /dev/null 2>&1
      for _ in $(seq 1 30); do
        [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
        sleep 10
      done
      ok "Sprache auf de-DE gestellt und Emulator neu gestartet"
    else
      ok "Sprache: de-DE"
    fi
  else
    fehl "Emulator nicht gebootet"
  fi
fi

# 3. Gerätetests
if [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; then
  echo "  3. Gerätetests (Instrumentiert)"
  if timeout 1800 gradle --offline :app:connectedDebugAndroidTest > /tmp/android-geraet.log 2>&1; then
    ok "Gerätetests ohne Fehler"
  else
    TREFFER=$(grep -c "FAILED " /tmp/android-geraet.log)
    fehl "$TREFFER Gerätetest(s) fehlgeschlagen (siehe /tmp/android-geraet.log)"
    grep -B1 -A2 "AssertionError" /tmp/android-geraet.log | head -12 | sed 's/^/         /'
  fi

  # 4. Start und Absturzprüfung
  echo "  4. Start der App"
  adb install -r app/build/outputs/apk/debug/app-debug.apk > /tmp/android-install.log 2>&1
  adb logcat -c 2>/dev/null
  adb shell am start -W -n "$PAKET/.MainActivity" > /tmp/android-start.log 2>&1
  sleep 6
  if adb shell pidof "$PAKET" > /dev/null 2>&1; then
    ok "App läuft (Prozess vorhanden)"
  else
    fehl "App läuft nicht"
  fi
  if adb logcat -d 2>/dev/null | grep -q "FATAL EXCEPTION"; then
    fehl "Absturz im Protokoll (FATAL EXCEPTION)"
  else
    ok "kein Absturz im Protokoll"
  fi
  adb exec-out screencap -p > /tmp/android-start.png 2>/dev/null && \
    ok "Bildschirmfoto: /tmp/android-start.png ($(stat -f%z /tmp/android-start.png) Bytes)"
else
  echo "  3./4. Gerätetests und Start übersprungen (kein Emulator)"
fi

echo "  Ergebnis: $([ "$FEHLER" -eq 0 ] && echo "alles in Ordnung" || echo "$FEHLER Befund(e)")"
[ "$FEHLER" -eq 0 ] && exit 0 || exit 1
