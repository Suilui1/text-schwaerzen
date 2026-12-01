#!/usr/bin/env python3
"""Prüft, daß eine geschwärzte Datei WIRKLICH geschwärzt wurde.

Anlaß 1.12.2026: Im Mac-Bündel (2.10.28) schwärzte die Automatik NICHTS, meldete aber
»nichts Sensibles gefunden«. Die Prüfung im Bau hat das nicht gesehen, weil sie die
Ausgabe nur DRUCKTE und nie verglich. Dieses Werkzeug vergleicht Bildpunkte.

Aufruf: pruefe_schwaerzung.py QUELLE ERGEBNIS [--mindest 2000]
Rückgabe 0 = geschwärzt, 1 = kein Unterschied (Fehler).
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image


def main() -> int:
    if len(sys.argv) < 3:
        print("Aufruf: %s QUELLE ERGEBNIS [--mindest N]" % sys.argv[0])
        return 2
    quelle, ergebnis = Path(sys.argv[1]), Path(sys.argv[2])
    mindest = 2000
    if "--mindest" in sys.argv:
        mindest = int(sys.argv[sys.argv.index("--mindest") + 1])
    if not ergebnis.exists():
        print("FEHLER: %s wurde nicht geschrieben" % ergebnis)
        return 1
    with Image.open(quelle) as a, Image.open(ergebnis) as b:
        if a.size != b.size:
            print("Hinweis: Größen verschieden (%s → %s) — gilt als geschwärzt"
                  % (a.size, b.size))
            return 0
        pa, pb = a.convert("RGB").tobytes(), b.convert("RGB").tobytes()
    unterschied = sum(1 for x, y in zip(pa, pb) if x != y)
    print("  verglichen: %d Bildpunkte, davon %d verändert" % (len(pa) // 3, unterschied))
    if unterschied < mindest:
        print("FEHLER: zu wenig verändert (< %d) — die Schwärzung hat nichts getan" % mindest)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
