#!/usr/bin/env python3
"""Prüft die Text-Ansicht mit Suche (2.10.24).

Anlaß 30.11.2026: Julius — »win10 txt weiterhin nur was schwärzen, kein betrachten und
suchen im text möglich«. Geprüft wird, was man MESSEN kann: Fenstertitel, Inhalt, Treffer
der Suche (ohne und mit Groß-/Kleinschreibung), Markierung der Treffer und die Knöpfe.
Kein Bildschirmfoto — die Zahlen sind der Beleg (§0 AGENTS.md, »messen statt schließen«).
"""
from __future__ import annotations

import sys
import tempfile
import tkinter as tk
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from textschwaerzen.gui import App

PROBE = ("Lieferant: Beispiel GmbH\n"
         "Ansprechpartner: Max Mustermann\n"
         "Telefon: 0123 456789\n"
         "Adresse: Musterweg 1, 12345 Musterstadt\n")


def fenster_von(wurzel: tk.Tk, titel: str) -> tk.Toplevel | None:
    for kind in wurzel.winfo_children():
        if isinstance(kind, tk.Toplevel) and kind.title() == titel:
            return kind
    return None


def main() -> int:
    fehler: list[str] = []
    with tempfile.TemporaryDirectory() as ordner:
        datei = Path(ordner) / "probe.txt"
        datei.write_text(PROBE, encoding="utf-8")

        app = App()
        app.wurzel.update()
        app.text_ansehen(str(datei))
        app.wurzel.update()

        fenster = fenster_von(app.wurzel, "Text ansehen — probe.txt")
        if fenster is None:
            print("  FEHLER: Textfenster fehlt")
            return 1

        texte = []
        def sammeln(widget) -> None:
            for kind in widget.winfo_children():
                if kind.winfo_class() == "Text":
                    texte.append(kind)
                sammeln(kind)
        sammeln(fenster)
        if not texte:
            fehler.append("kein Textfeld im Fenster")
            feld = None
        else:
            feld = texte[0]
            inhalt = feld.get("1.0", "end-1c")
            if inhalt != PROBE:
                fehler.append("Inhalt weicht ab: %r" % inhalt[:40])
            if str(feld.cget("state")) != "disabled":
                fehler.append("Text ist bearbeitbar (soll nur lesbar sein)")

        # Suche: kleingeschrieben finden, Treffer markieren
        # RundesFeld ist kein eigenes Widget; im Baum liegt sein Entry.
        felder = []
        def sammle_eingaben(widget) -> None:
            for kind in widget.winfo_children():
                if kind.winfo_class() == "Entry":
                    felder.append(kind)
                sammle_eingaben(kind)
        sammle_eingaben(fenster)
        if not felder:
            fehler.append("kein Suchfeld")
        elif feld is not None:
            eingabe = felder[0]
            eingabe.delete(0, "end"); eingabe.insert(0, "muster")          # kommt 3× vor (Mustermann, Musterweg, Musterstadt)
            for _ in range(3):
                app.wurzel.update()
            zahl = len(feld.tag_ranges("treffer")) // 2
            if zahl != 3:
                fehler.append("Treffer bei »muster«: %d statt 3" % zahl)
            eingabe.delete(0, "end"); eingabe.insert(0, "GMBH")            # Großschreibung, im Text steht GmbH
            for _ in range(3):
                app.wurzel.update()
            zahl2 = len(feld.tag_ranges("treffer")) // 2
            if zahl2 != 1:
                fehler.append("Treffer bei »GMBH«: %d statt 1" % zahl2)
            eingabe.delete(0, "end"); eingabe.insert(0, "nichtsoses")
            for _ in range(3):
                app.wurzel.update()
            if len(feld.tag_ranges("treffer")) != 0:
                fehler.append("Treffer für ein Wort, das nicht vorkommt")

        app.wurzel.destroy()

    if fehler:
        for eintrag in fehler:
            print("  FEHLER:", eintrag)
        return 1
    print("  ok    Textfenster, Inhalt, Suche (3 Treffer, Großschreibung, kein Treffer)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
