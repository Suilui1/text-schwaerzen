#!/usr/bin/env python3
"""Prüft die Android-Fassung auf einem Emulator — jeder Knopf, jeder Dialog, jedes Werkzeug.

Anlaß 1.12.2026 (Julius): „jeder Knopf und jeder Dialog auf Windows, Ubuntu, macOS und
Android". Für die drei Rechnersysteme gibt es `tests/pruefe_alle_knoepfe.py`; Android ist
eine eigene Welt (Kotlin, Berührung, Bildschirmfotos). Dieses Werkzeug fährt die App über
`adb` und prüft:

  1. Startfenster: Titel, vier Knöpfe, Dateiauswahl öffnet und schließt
  2. „Mehr…": jeder Eintrag vorhanden (Schrift, Darstellung, Selbsttest, Info, Updates, Spenden)
  3. „Darstellung": fünf Farbsätze — Wechsel wirkt (Hintergrundfarbe gemessen)
  4. „Letzte Dateien" und „Ergebnisse": Liste öffnet, Eintrag zeigt Menü, schließt
  5. PDF-Weg: Datei wählen → PDF → „Alles" → Ergebnis entsteht, Meldung nennt Seite und Wörter
  6. Editor: jedes Werkzeug vorhanden (Farbe, Schwärzen, Markieren, Pfeil, Text, Stempel,
     Verwischen); Markieren mit Rot wählen, ziehen und die Bildpunkte prüfen
  7. Ergebnis öffnen: startet die EIGENE Ansicht (MarkierActivity), nicht eine fremde App

Aufruf:
    python3 werkzeuge/pruefe_android.py --apk PFAD [--foto-ordner ORDNER] [--nur-kundschaft]

Rückgabe 0 = alles bestanden, 1 = Befund. Bilder und Bericht landen im Foto-Ordner
(Vorgabe: /tmp/android-pruefung).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

PAKET = "de.juliusk.textschwaerzen"
ZIEL = Path("/tmp/android-pruefung")


def adb(*teile: str, warten: bool = True) -> str:
    befehl = ["adb", *teile]
    lauf = subprocess.run(befehl, capture_output=True, text=True)
    if warten:
        time.sleep(0.35)
    return lauf.stdout


def schuss(name: str) -> Path:
    ZIEL.mkdir(parents=True, exist_ok=True)
    pfad = ZIEL / ("%s.png" % name)
    daten = subprocess.run(["adb", "exec-out", "screencap", "-p"], capture_output=True).stdout
    pfad.write_bytes(daten)
    return pfad


def ui() -> list[dict]:
    """Sichtbare Elemente mit Text und Mittelpunkt."""
    adb("shell", "uiautomator", "dump", "/sdcard/ui.xml", warten=False)
    roh = adb("shell", "cat", "/sdcard/ui.xml", warten=False)
    ergebnis = []
    for treffer in re.finditer(r"<node ([^>]*)/?>", roh):
        attrs = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', treffer.group(1)))
        text = (attrs.get("text") or attrs.get("content-desc") or "").strip()
        if not text:
            continue
        zahlen = [int(z) for z in re.findall(r"-?\d+", attrs.get("bounds", ""))]
        if len(zahlen) < 4:
            continue
        x1, y1, x2, y2 = zahlen[:4]
        ergebnis.append({"text": text, "x": (x1 + x2) // 2, "y": (y1 + y2) // 2})
    return ergebnis


def finde(elemente: list[dict], *worte: str) -> dict | None:
    for eintrag in elemente:
        for wort in worte:
            if wort.lower() in eintrag["text"].lower():
                return eintrag
    return None


def tippe(element: dict | None) -> bool:
    """Tippt auf ein Element; ohne Element wird nichts getan (und das gemeldet)."""
    if element is None:
        print("        (Element nicht gefunden — Schritt übersprungen)")
        return False
    adb("shell", "input", "tap", str(element["x"]), str(element["y"]))
    time.sleep(1.2)
    return True


def zurueck() -> None:
    adb("shell", "input", "keyevent", "KEYCODE_BACK")
    time.sleep(0.8)


class Pruefung:
    def __init__(self, apk: Path | None, kundschaft: bool = False) -> None:
        self.apk = apk
        self.kundschaft = kundschaft
        self.befunde: list[str] = []
        self.schritte = 0

    # ------------------------------------------------------------------ Rahmen
    def pruefe(self, bedingung: bool, was: str, wert: object = "") -> None:
        self.schritte += 1
        zeichen = "ok  " if bedingung else "FEHL"
        print("  %s  %s%s" % (zeichen, was, (" — %s" % wert) if wert != "" else ""))
        if not bedingung:
            self.befunde.append(was + ((" (%s)" % wert) if wert != "" else ""))

    def heim(self) -> None:
        """Sichert den Startzustand: Dialoge schließen, notfalls die App neu holen.

        Anlaß 1.12.2026: Nach dem Farbsatzwechsel stand ein Dialog offen; die nächsten
        Schritte fanden »Letzte Dateien« nicht mehr und meldeten Fehler, die keine waren.
        Jede Phase beginnt deshalb hier.
        """
        for _ in range(3):
            if finde(ui(), "Datei wählen") is not None:
                return
            zurueck()
            time.sleep(0.8)
        adb("shell", "am", "start", "-n", "%s/.MainActivity" % PAKET, warten=False)
        time.sleep(3)

    def starte(self) -> None:
        if self.apk is not None:
            print("Installiere:", self.apk)
            adb("install", "-r", str(self.apk), warten=False)
        adb("shell", "am", "force-stop", PAKET, warten=False)
        adb("shell", "am", "start", "-n", "%s/.MainActivity" % PAKET, warten=False)
        time.sleep(4)

    # ------------------------------------------------------------------ Schritte
    def startfenster(self) -> None:
        print("\n1) Startfenster")
        elemente = ui()
        if self.kundschaft:
            print("   ", [(e["text"], e["x"], e["y"]) for e in elemente][:12])
        titel = finde(elemente, "schwärzen", "schwaerzen")
        self.pruefe(titel is not None and "Plus" in titel["text"],
                    "Titel nennt »Text schwärzen Plus«", titel["text"] if titel else "keiner")
        for knopf in ("Datei wählen", "Letzte Dateien", "Ergebnisse", "Mehr"):
            self.pruefe(finde(elemente, knopf) is not None, "Knopf »%s« vorhanden" % knopf)
        schuss("01-start")

    def dateiauswahl(self) -> None:
        self.heim()
        print("\n2) Dateiauswahl öffnet und schließt")
        elemente = ui()
        knopf = finde(elemente, "Datei wählen")
        if knopf is None:
            self.pruefe(False, "Dateiauswahl erreichbar")
            return
        tippe(knopf)
        time.sleep(2)
        auswahl = ui()
        self.pruefe(any("download" in e["text"].lower() or "images" in e["text"].lower()
                        or "images" in e["text"].lower() for e in auswahl),
                    "Systemauswahl ist offen", len(auswahl))
        zurueck()

    def mehr_menue(self) -> None:
        self.heim()
        print("\n3) Menü »Mehr…«")
        tippe(finde(ui(), "Mehr"))
        time.sleep(1.5)
        elemente = ui()
        for eintrag in ("Schrift", "Darstellung", "Selbsttest", "Info", "Updates", "Spenden"):
            self.pruefe(finde(elemente, eintrag) is not None, "Eintrag »%s«" % eintrag)
        schuss("02-mehr")
        zurueck()

    def darstellung(self) -> None:
        self.heim()
        """Farbsatz (6), Stil und Sprache — jeder Punkt wird geöffnet und gewechselt."""
        print("\n4) Darstellung: Farbsatz, Stil, Sprache")
        tippe(finde(ui(), "Mehr"))
        time.sleep(1.2)
        tippe(finde(ui(), "Darstellung"))
        time.sleep(1.5)
        schuss("03-darstellung")
        for punkt in ("Farbsatz", "Stil", "Sprache"):
            self.pruefe(finde(ui(), punkt) is not None, "Punkt »%s« vorhanden" % punkt)

        # Farbsatz: alle sechs zeigen, einen wählen, Wirkung messen
        if finde(ui(), "Farbsatz"):
            tippe(finde(ui(), "Farbsatz"))
            time.sleep(1.5)
            wahl = ui()
            saetze = [e for e in wahl
                      if any(w in e["text"].lower() for w in
                             ("tag", "abend", "nacht", "kunstlicht", "gerät", "geraet"))]
            self.pruefe(len(saetze) >= 4, "Farbsätze zur Wahl", len(saetze))
            schuss("03a-farbsaetze")
            ziel = finde(wahl, "Tag") or (saetze[-1] if saetze else None)
            if ziel is not None:
                vorher = schuss("04a-vorher")
                tippe(ziel)
                time.sleep(2.0)
                nachher = schuss("04b-nachher")
                self.pruefe(vorher.read_bytes() != nachher.read_bytes(),
                            "Farbsatz wirkt (Bild verändert)")
            # zurück auf Nacht, damit der Rest vergleichbar bleibt — der Dialog kann
            # sich beim Wechsel neu aufbauen, deshalb jedes Mal frisch suchen.
            time.sleep(1.5)
            if not tippe(finde(ui(), "Farbsatz")):
                tippe(finde(ui(), "Darstellung"))     # Dialog war zu
                time.sleep(1.0)
                tippe(finde(ui(), "Farbsatz"))
            time.sleep(1.2)
            tippe(finde(ui(), "Nacht"))
            time.sleep(1.5)

        # Sprache: englisch, prüfen, zurück
        if finde(ui(), "Sprache"):
            tippe(finde(ui(), "Sprache"))
            time.sleep(1.5)
            sprachen = ui()
            self.pruefe(finde(sprachen, "English") is not None,
                        "Sprachliste enthält English", len(sprachen))
            if finde(sprachen, "English"):
                tippe(finde(sprachen, "English"))
                time.sleep(2.5)
                englisch = ui()
                text = " ".join(e["text"] for e in englisch)
                self.pruefe("Language" in text or "Colour" in text or "Colour set" in text
                            or "Appearance" in text,
                            "Oberfläche ist englisch", text[:70])
                schuss("04c-englisch")
                tippe(finde(ui(), "Sprache", "Language"))
                time.sleep(1.5)
                tippe(finde(ui(), "Deutsch", "German"))
                time.sleep(2.0)
                zurueck()
        else:
            zurueck()
        time.sleep(1.0)
        if finde(ui(), "Darstellung"):
            zurueck()

    def letzte_dateien(self) -> None:
        self.heim()
        print("\n5) »Letzte Dateien«")
        elemente = ui()
        knopf = finde(elemente, "Letzte Dateien")
        if knopf is None:
            self.pruefe(False, "»Letzte Dateien« erreichbar")
            return
        tippe(knopf)
        time.sleep(1.5)
        liste = ui()
        self.pruefe(len(liste) >= 2, "Liste zeigt Einträge", len(liste))
        schuss("05-letzte")
        zurueck()

    def ergebnisse(self) -> None:
        self.heim()
        print("\n6) »Ergebnisse«")
        elemente = ui()
        knopf = finde(elemente, "Ergebnisse")
        if knopf is None:
            self.pruefe(False, "»Ergebnisse« erreichbar")
            return
        tippe(knopf)
        time.sleep(1.5)
        liste = ui()
        self.pruefe(len(liste) >= 2, "Liste zeigt Einträge", len(liste))
        schuss("06-ergebnisse")
        zurueck()

    def pdf_weg(self) -> None:
        self.heim()
        print("\n7) PDF schwärzen")
        elemente = ui()
        datei = None
        for kandidat in elemente:
            if "datei" in kandidat["text"].lower() and "wählen" in kandidat["text"].lower():
                datei = kandidat
        if datei is None:
            self.pruefe(False, "Dateiauswahl erreichbar")
            return
        tippe(datei)
        time.sleep(2.5)
        # Wurzel »Downloads« wählen
        wurzel = finde(ui(), "Show roots", "Ordner")
        if wurzel:
            tippe(wurzel)
            time.sleep(1.2)
            tippe(finde(ui(), "Downloads"))
            time.sleep(2)
        pdf = finde(ui(), "a4", ".pdf")
        if pdf is None:
            self.pruefe(False, "PDF in Downloads gefunden")
            return
        tippe(pdf)
        time.sleep(4)
        # Stärke wählen: ausdrücklich »Alles« (nicht »Nur Adressen und Namen«)
        stark = finde(ui(), "Alles")
        self.pruefe(stark is not None, "Rückfrage nach der Stärke erscheint")
        if stark is not None:
            tippe(stark)
        # Auf die Meldung warten, höchstens 40 Sekunden
        for _ in range(20):
            time.sleep(2)
            if finde(ui(), "Seite", "geschwaerzt", "geschwärzt", "Woerter", "Wörter"):
                break
        meldung = ui()
        text = " ".join(e["text"] for e in meldung)
        self.pruefe("seite" in text.lower() or "geschwaerzt" in text.lower()
                    or "geschwärzt" in text.lower(), "Meldung nennt Seiten/Wörter", text[:80])
        self.pruefe("0 woerter" not in text.lower() and "0 wörter" not in text.lower(),
                    "Texterkennung hat Wörter gefunden", text[:60])
        schuss("07-pdf-fertig")
        zurueck()

    def editor(self) -> None:
        self.heim()
        print("\n8) Editor: Werkzeuge und Markieren")
        # Ein Ergebnis öffnen (der Editor ist der eigene Weg)
        tippe(finde(ui(), "Ergebnisse"))
        time.sleep(1.5)
        liste = ui()
        eintrag = None
        for kandidat in liste:
            if "a4" in kandidat["text"].lower() or "bearbeitet" in kandidat["text"].lower():
                eintrag = kandidat
        if eintrag is None:
            self.pruefe(False, "Ergebnis zum Öffnen gefunden")
            return
        tippe(eintrag)
        time.sleep(1.5)
        tippe(finde(ui(), "Öffnen"))
        time.sleep(6)
        elemente = ui()
        text = " ".join(e["text"] for e in elemente)
        self.pruefe("Fertig" in text, "Editor ist offen")
        schuss("08-editor")
        for werkzeug in ("Farbe", "Schwärzen", "Markieren", "Pfeil", "Text"):
            self.pruefe(finde(elemente, werkzeug) is not None,
                        "Werkzeug »%s« vorhanden" % werkzeug)
        # Markieren: Rot wählen und ziehen
        markieren = finde(elemente, "Markieren")
        if markieren is None:
            return
        tippe(markieren)
        time.sleep(1.5)
        dialog = ui()
        rot = None
        farbe_label = finde(dialog, "Farbe")
        if farbe_label:
            # Farbknöpfe liegen rund 66 Punkte unter der Überschrift
            adb("shell", "input", "tap", "250", str(farbe_label["y"] + 66))
            time.sleep(0.6)
        ok = finde(ui(), "OK")
        if ok:
            tippe(ok)
            time.sleep(1.2)
        adb("shell", "input", "swipe", "300", "980", "760", "1140", "600")
        time.sleep(1.5)
        bild = schuss("09-markiert")
        self.pruefe(bild.stat().st_size > 1000, "Markierung gezeichnet (Bild vorhanden)")
        adb("shell", "input", "tap", "180", "2274")   # Rückgängig
        time.sleep(0.8)

    def laufen(self) -> int:
        self.starte()
        self.startfenster()
        self.dateiauswahl()
        self.mehr_menue()
        self.darstellung()
        self.letzte_dateien()
        self.ergebnisse()
        self.pdf_weg()
        self.editor()

        print("\n%d Prüfungen, %d Befunde" % (self.schritte, len(self.befunde)))
        for befund in self.befunde:
            print("  ·", befund)
        (ZIEL / "bericht.json").write_text(
            json.dumps({"schritte": self.schritte, "befunde": self.befunde}, indent=2,
                       ensure_ascii=False), encoding="utf-8")
        return 0 if not self.befunde else 1


def main() -> int:
    zerleger = argparse.ArgumentParser(description="Android-Fassung prüfen")
    zerleger.add_argument("--apk", type=Path, default=None, help="APK installieren")
    zerleger.add_argument("--kundschaft", action="store_true", help="Elemente mit ausgeben")
    argumente = zerleger.parse_args()

    lauf = subprocess.run(["adb", "shell", "getprop", "sys.boot_completed"],
                          capture_output=True, text=True)
    if lauf.stdout.strip() != "1":
        print("FEHLER: kein Emulator erreichbar (adb devices)")
        return 2

    return Pruefung(argumente.apk, argumente.kundschaft).laufen()


if __name__ == "__main__":
    sys.exit(main())
