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



# Windows-Python schreibt sonst cp1252 und bricht bei „→" oder „≥" ab (1.12.2026:
# auf Julius' Rechner gemessen — die Prüfung meldete dann FEHLER, obwohl die App in
# Ordnung war). Ausgabe deshalb auf UTF-8 stellen, egal auf welchem System.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def _druecke_ansehen(app) -> None:
    """Drückt im offenen Rückfrage-Fenster den Knopf »Ansehen und suchen«."""
    for fenster in app.wurzel.winfo_children():
        if not isinstance(fenster, tk.Toplevel):
            continue
        for kind in fenster.winfo_children():
            for knopf in _alle_knopfe(kind):
                try:
                    if "Ansehen" in str(knopf.cget("text")):
                        knopf.invoke()
                        fenster.destroy()          # Aufruf kehrt zurück
                        return
                except Exception:
                    pass


def _alle_dialoge_zu(app) -> None:
    """Schließt offene Rückfrage-Fenster, damit der Aufruf zurückkehrt."""
    for fenster in app.wurzel.winfo_children():
        if isinstance(fenster, tk.Toplevel):
            try:
                fenster.destroy()
            except Exception:
                pass


def _alle_knopfe(widget):
    for kind in widget.winfo_children():
        if kind.winfo_class() in ("Button", "Canvas"):
            yield kind
        yield from _alle_knopfe(kind)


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

        # Der WEG DES KNOPFES, nicht nur die Methode (30.11.2026): Julius —
        # »txt ansehen und suchen öffnet nichts«. Ursache war, daß der Dialog nur den
        # Dateinamen weitergab. Deshalb hier: Knopf drücken und nachsehen, was ankommt.
        # Den Knopfweg nachbilden: der Rückfrage-Dialog ruft bei »Ansehen und suchen«
        # den Rückruf auf, ohne sich zu schließen. Hier wird genau dieser Rückruf
        # ausgelöst und geprüft, was bei der Ansicht ankommt. (Ein Klick auf den
        # gezeichneten Knopf scheidet aus: RunderKnopf ist eine Leinwand ohne invoke.)
        gesehen: list[str] = []
        echt_ansehen = app.text_ansehen
        echt_knopf = app.frage_knopf
        app.text_ansehen = lambda pfad: gesehen.append(pfad)       # type: ignore[assignment]

        def knopf_ersatz(titel, optionen, dateiname="", bei_ansehen=None):
            if bei_ansehen is not None:
                bei_ansehen()
            return None

        app.frage_knopf = knopf_ersatz                              # type: ignore[assignment]
        app.frage_modus_text(str(datei))
        app.text_ansehen = echt_ansehen                              # type: ignore[assignment]
        app.frage_knopf = echt_knopf                                 # type: ignore[assignment]
        if not gesehen:
            fehler.append("Knopf »Ansehen und suchen« ruft die Ansicht nicht auf")
        elif not Path(gesehen[0]).is_file():
            fehler.append("Die Ansicht bekommt keinen gültigen Pfad: %r" % (gesehen[0],))

        app.wurzel.destroy()

    if fehler:
        for eintrag in fehler:
            print("  FEHLER:", eintrag)
        return 1
    print("  ok    Textfenster, Inhalt, Suche (3 Treffer, Großschreibung, kein Treffer)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
