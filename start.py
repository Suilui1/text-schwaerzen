"""Einstiegspunkt für das gepackte Programm (PyInstaller).

Ohne diese Datei kennt PyInstaller den Startpunkt nicht: `python -m textschwaerzen`
funktioniert nur in der Entwicklung.
"""
import sys

from textschwaerzen.__main__ import befehlszeile_sicher, starte_oberflaeche

if __name__ == "__main__":
    # --selbsttest (4.12.2026): Der Selbsttest soll auch im gepackten Programm ohne
    # Fenster laufen — sonst läßt er sich weder messen noch prüfen.
    if len(sys.argv) > 1 and sys.argv[1] == "--selbsttest":
        from textschwaerzen.selbsttest import haupt
        sys.exit(haupt())
    if len(sys.argv) > 1 and sys.argv[1] in ("--bild", "--pdf", "--text", "--help", "-h"):
        sys.exit(befehlszeile_sicher(sys.argv[1:]))
    sys.exit(starte_oberflaeche())
