#!/usr/bin/env python3
"""Prüft, daß die Oberfläche KEINE Dialoge der Systemsprache zeigt.

Anlaß 1.12.2026: Julius schickte das Bildschirmfoto der Update-Rückfrage — in einer
deutschen Oberfläche standen dort »No« und »Yes«. `messagebox` beschriftet seine Knöpfe
in der Sprache des SYSTEMS, nicht der App. Dasselbe war beim Schließen-Dialog schon
einmal passiert; damals habe ich nur die eine Stelle repariert.

Diese Prüfung sucht deshalb die ganze Klasse: jedes `messagebox.askyesno`,
`askokcancel`, `askretrycancel` und `askquestion` in den Quellen ist ein Fund. Die
Rückfragen gehören auf `frage_knopf` mit den Katalog-Texten »k_ja«/»k_nein«.

Gegenprobe (eingebaut): eine erfundene Datei mit `messagebox.askyesno` muß anschlagen —
sonst prüft die Prüfung nichts.
"""
from __future__ import annotations

import io
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
QUELLEN = sorted((WURZEL / "textschwaerzen").glob("*.py"))
VERBOTEN = re.compile(r"messagebox\.(askyesno|askokcancel|askretrycancel|askquestion)\s*\(")

sys.stdout.reconfigure(encoding="utf-8")


def pruefe_quelle(text: str) -> list[int]:
    """Zeilen mit einem verbotenen Dialog (Kommentare zählen nicht)."""
    treffer = []
    for nummer, zeile in enumerate(text.splitlines(), start=1):
        blank = zeile.split("#", 1)[0]
        if VERBOTEN.search(blank):
            treffer.append(nummer)
    return treffer


def main() -> int:
    fehler: list[str] = []
    geprueft = 0
    for datei in QUELLEN:
        text = io.open(datei, encoding="utf-8").read()
        geprueft += 1
        for nummer in pruefe_quelle(text):
            fehler.append("%s:%d benutzt einen Dialog der Systemsprache"
                          % (datei.relative_to(WURZEL), nummer))

    # Gegenprobe: die Prüfung muß anschlagen, wenn so etwas dasteht
    probe = "x = messagebox.askyesno('Titel', 'Text')\n"
    if not pruefe_quelle(probe):
        fehler.append("Gegenprobe gescheitert: die Prüfung erkennt einen verbotenen "
                      "Dialog nicht")
    sauber = "# messagebox.askyesno steht nur im Kommentar\nwert = 1\n"
    if pruefe_quelle(sauber):
        fehler.append("Gegenprobe gescheitert: ein Kommentar wird als Fund gezählt")

    print("  ok    %d Quelldateien ohne Dialog der Systemsprache" % geprueft
          if not fehler else "  FEHL  %d Fund(e)" % len(fehler))
    for eintrag in fehler:
        print("        " + eintrag)
    print("\nDialoge der Systemsprache: %d" % len(fehler))
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
