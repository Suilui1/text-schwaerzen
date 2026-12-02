"""Prüft, daß Rechner-Fassung, Android-Fassung und Ankündigung dieselbe Nummer tragen.

Anlaß (30.11.2026): Beim Prüfen des gebauten DMG stand im App-Bündel 2.10.1, im PKG 2.10.1,
in build.gradle.kts versionName »2.10.2«, versionCode 55 — und ich hatte mehrfach »2.10.7«
gesagt. Ursache: Das Erhöhen der Fassung lief ins Leere, weil der Text nicht mehr paßte,
und KEINE Prüfung verglich die drei Stellen. Ein Nutzer sieht dann im Finder eine andere
Nummer als in der App.

Geprüft wird:
  1. __fassung__ in textschwaerzen/__init__.py
  2. versionName in android/app/build.gradle.kts
  3. versionCode ist eine Zahl ≥ 1 und steigt gegenüber notizen/android-versioncode.txt
  4. notizen/RELEASE.md nennt die Fassung (Ankündigung paßt)

Aufruf:  python3 tests/pruefe_fassungen.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
befunde: list[str] = []



# Windows-Python schreibt sonst cp1252 und bricht bei „→" oder „≥" ab (1.12.2026:
# auf Julius' Rechner gemessen — die Prüfung meldete dann FEHLER, obwohl die App in
# Ordnung war). Ausgabe deshalb auf UTF-8 stellen, egal auf welchem System.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def pruefe(ok: bool, was: str) -> None:
    print("  %-5s %s" % ("ok" if ok else "FEHLT", was))
    if not ok:
        befunde.append(was)


def main() -> int:
    init = (WURZEL / "textschwaerzen" / "__init__.py").read_text(encoding="utf-8")
    m = re.search(r'__fassung__\s*=\s*"([^"]+)"', init)
    rechner = m.group(1) if m else ""
    pruefe(bool(rechner), "Fassung im Quelltext lesbar (%s)" % (rechner or "—"))

    bau = (WURZEL / "android" / "app" / "build.gradle.kts").read_text(encoding="utf-8")
    name = re.search(r'versionName\s*=\s*"([^"]+)"', bau)
    code = re.search(r"versionCode\s*=\s*(\d+)", bau)
    android_name = name.group(1) if name else ""
    android_code = int(code.group(1)) if code else 0
    pruefe(android_name == rechner,
           "Android versionName ist gleich der Rechner-Fassung (%s / %s)"
           % (android_name or "—", rechner or "—"))
    pruefe(android_code >= 1, "versionCode ist gesetzt (%d)" % android_code)

    merker = WURZEL / "notizen" / "android-versioncode.txt"
    alt = int(merker.read_text(encoding="utf-8").strip()) if merker.exists() else 0
    pruefe(android_code >= alt,
           "versionCode ist nicht kleiner als zuletzt (%d ≥ %d)" % (android_code, alt))

    release = WURZEL / "notizen" / "RELEASE.md"
    if release.exists():
        text = release.read_text(encoding="utf-8")
        pruefe(rechner in text, "Ankündigung nennt die Fassung %s (%s)" % (rechner, release))
        # Eine Ankündigung ist für NUTZER (2.12.2026). Julius las in Obtainium einen Satz
        # über Preise und ein Zitat aus dem Gespräch und sagte: »der Satz ist dumm«.
        # Geprüft werden die Dateien, die WIRKLICH veröffentlicht werden — nicht das Archiv.
        for datei in (release, WURZEL / "notizen" / ("release-%s.md" % rechner),
                      WURZEL / "notizen" / ("release-%s-en.md" % rechner)):
            if not datei.exists():
                continue
            inhalt = datei.read_text(encoding="utf-8")
            zitate = inhalt.count("Julius")
            pruefe(zitate == 0, "%s ohne Zitat des Betreibers (%d)" % (datei.name, zitate))
            erste = inhalt.splitlines()[0] if inhalt.splitlines() else ""
            pruefe("http" not in erste, "%s ohne Adresse in der ersten Zeile" % datei.name)
            verboten = [w for w in ("kostet geld", "zu teuer", "ausgeschlossen") if w in inhalt]
            pruefe(not verboten, "%s ohne interne Erwägung (%s)"
                   % (datei.name, ", ".join(verboten) or "keine"))

    print()
    if befunde:
        print("%d Befund(e):" % len(befunde))
        for zeile in befunde:
            print("  · " + zeile)
        return 1
    print("Alle Fassungsangaben stimmen überein: %s (Android %d)" % (rechner, android_code))
    return 0


if __name__ == "__main__":
    sys.exit(main())
