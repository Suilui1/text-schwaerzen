#!/bin/bash
# Selbsttest der Python/Tk-Fassung von »Text schwärzen Plus« (macOS, Windows, Linux).
#
# Die Fassung läuft ohne Fenster über die Befehlszeile:  python -m textschwaerzen ...
# Geprüft wird jeder Modus, und jede Ausgabe wird Bildpunkt für Bildpunkt gegen die
# Quelle verglichen (tools/pruefe_schwaerzung.py) — nicht nur gedruckt.
#
# Anlaß 4.12.2026: Für die App und Android gab es Prüfungen, für die Python-Fassung
# nur ein Werkzeug ohne Aufrufer. Dieser Test verbindet beides.
#
# Aufruf:  werkzeuge/text_selbsttest_python.sh [--projekt PFAD]
# Rückgabe: 0 = alles in Ordnung · 1 = Befund
set -uo pipefail

HIER="$(cd "$(dirname "$0")" && pwd)"
PROJEKT="${PROJEKT:-$(dirname "$HIER")}"
PROBE="$HIER/probe.png"
PY="${PY:-python3}"
FEHLER=0
TEMP="$(mktemp -d)"
trap 'rm -rf "$TEMP"' EXIT

ok()   { echo "  [ok]   $*"; }
fehl() { echo "  [FEHL] $*"; FEHLER=$((FEHLER + 1)); }

echo "  Selbsttest: Text schwärzen Plus (Python/Tk — macOS, Windows, Linux)"
[ -f "$PROBE" ] || { fehl "Prüfbild fehlt: $PROBE"; exit 1; }
[ -d "$PROJEKT/textschwaerzen" ] || { fehl "Projekt fehlt: $PROJEKT"; exit 1; }
command -v tesseract > /dev/null || { fehl "tesseract fehlt (Texterkennung)"; exit 1; }
ok "tesseract $(tesseract --version 2>&1 | head -1 | awk '{print $2}')"

# Modus | zusätzliche Argumente
pruefe() {
  local modus="$1"; shift
  local ziel="$TEMP/$modus.png"
  if ! ( cd "$PROJEKT" && "$PY" -m textschwaerzen --bild "$PROBE" --modus "$modus" "$@" \
           --aus "$ziel" ) > "$TEMP/$modus.log" 2>&1; then
    fehl "Modus $modus: Aufruf fehlgeschlagen ($(tail -2 "$TEMP/$modus.log" | head -1))"
    return
  fi
  if [ ! -s "$ziel" ]; then
    fehl "Modus $modus: keine Ausgabedatei"
    return
  fi
  if "$PY" "$PROJEKT/tools/pruefe_schwaerzung.py" "$PROBE" "$ziel" --mindest 2000 \
       > "$TEMP/$modus.pruef" 2>&1; then
    ok "Modus $modus: $(grep -oE '[0-9]+ von [0-9]+' "$TEMP/$modus.pruef" | head -1) Bildpunkte verändert"
  else
    fehl "Modus $modus: nichts geschwärzt ($(tail -1 "$TEMP/$modus.pruef"))"
  fi
}

pruefe gezielt
pruefe alles
pruefe worte --worte "IONOS,186734"
pruefe bereich --behalten "40,30,820,240"

# Die Ausgabe darf nicht größer sein als nötig und muß lesbar bleiben
if [ -s "$TEMP/gezielt.png" ]; then
  GROESSE=$(stat -f%z "$TEMP/gezielt.png" 2>/dev/null || stat -c%s "$TEMP/gezielt.png")
  [ "$GROESSE" -gt 500 ] && ok "Ergebnisdatei geschrieben ($GROESSE Bytes)" || fehl "Ergebnisdatei zu klein"
fi

echo "  Ergebnis: $([ "$FEHLER" -eq 0 ] && echo "alles in Ordnung" || echo "$FEHLER Befund(e)")"
[ "$FEHLER" -eq 0 ] && exit 0 || exit 1
