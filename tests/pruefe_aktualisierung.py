"""Prüft den Weg „neue Fassung holen und ablegen" (Julius' Wahl 4b).

Anlaß (29.11.2026): Bis dahin öffnete der Hinweis-Knopf nur die Veröffentlichungsseite. Julius
wollte, daß die App das Paket selbst herunterlädt und ablegt — getauscht wird von Hand.
Geprüft wird ohne Netz:

  1. Entpacken einer ZIP in einen Zielordner (Datei liegt danach an der richtigen Stelle).
  2. Schutz gegen „..": ein bösartiger Eintrag wird übergangen.
  3. Die passende Datei wird je System gewählt (windows/macos/linux, nicht „alle-systeme").
  4. Ein unbekanntes Paket führt zu einer klaren Meldung, nicht zu einem Absturz.
  5. Der Zielordner trägt die Fassung im Namen (Text-schwaerzen-<Fassung>).

Aufruf:  python3 tests/pruefe_aktualisierung.py
"""
from __future__ import annotations

import sys
import tempfile
import zipfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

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
    from textschwaerzen import aktualisierung as a

    with tempfile.TemporaryDirectory() as ordner:
        ordner = Path(ordner)

        # 1. Sauberes ZIP
        paket = ordner / "Text-schwaerzen-windows.zip"
        with zipfile.ZipFile(paket, "w") as z:
            z.writestr("Text-schwaerzen/start.txt", "hallo")
        ziel = ordner / "ziel"
        a.entpacke(paket, ziel)
        pruefe((ziel / "Text-schwaerzen" / "start.txt").exists(),
               "ZIP wird in den Zielordner entpackt")

        # 2. Bösartiger Eintrag
        boese = ordner / "boese.zip"
        with zipfile.ZipFile(boese, "w") as z:
            z.writestr("../../ausserhalb.txt", "weg")
            z.writestr("ok.txt", "gut")
        ziel2 = ordner / "ziel2"
        a.entpacke(boese, ziel2)
        pruefe(not (ordner.parent.parent / "ausserhalb.txt").exists(),
               "Eintrag mit '..' wird nicht geschrieben")
        pruefe((ziel2 / "ok.txt").exists(), "harmloser Eintrag wird geschrieben")

        # 3. Auswahl je System
        assets = [{"name": "Text-schwaerzen-alle-systeme.zip"},
                  {"name": "Text-schwaerzen-windows.zip"},
                  {"name": "Text-schwaerzen-macos-rechner.zip"},
                  {"name": "Text-schwaerzen-macos.dmg"},
                  {"name": "Text-schwaerzen-linux.tar.gz"},
                  {"name": "Text-schwaerzen-linux.deb"},
                  {"name": "Text-schwaerzen-android.apk"}]
        for system, erwartet in (("windows", "Text-schwaerzen-windows.zip"),
                                 ("macos", "Text-schwaerzen-macos-rechner.zip"),
                                 ("linux", "Text-schwaerzen-linux.tar.gz")):
            gewaehlt = a.finde_archiv(assets, system)
            pruefe(gewaehlt is not None and gewaehlt["name"] == erwartet,
                   "%s bekommt %s" % (system, erwartet))
        pruefe(a.finde_archiv([{"name": "Text-schwaerzen-alle-systeme.zip"}], "windows") is None,
               "Sammelpaket wird nicht gewählt")

        # 4. Unbekanntes Paket
        kaputt = ordner / "kaputt.bin"
        kaputt.write_bytes(b"kein Paket")
        try:
            a.entpacke(kaputt, ordner / "ziel3")
            pruefe(False, "unbekanntes Paket meldet einen Fehler")
        except ValueError as fehler:
            pruefe("Unbekanntes Paket" in str(fehler), "unbekanntes Paket meldet einen Fehler")

        # 5. Zielordner
        weg = a.ziel_ordner("2.10.7")
        pruefe(weg.name == "Text-schwaerzen-2.10.7", "Zielordner trägt die Fassung (%s)" % weg.name)

    print()
    if befunde:
        print("%d Befund(e):" % len(befunde))
        for zeile in befunde:
            print("  · " + zeile)
        return 1
    print("Herunterladen und Ablegen arbeitet wie gewählt (4b)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
