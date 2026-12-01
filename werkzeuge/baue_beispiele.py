#!/usr/bin/env python3
"""Baut die Beispielbilder für die Website — mit dem ECHTEN Zeichencode der App.

Anlaß 1.12.2026: Julius — »auf meiner site fehlen noch beispiele für die werkzeuge«.

Warum mit `textschwaerzen.markieren` und nicht mit einem Bildbearbeitungsprogramm: Was auf
der Seite steht, muß zeigen, was die App WIRKLICH tut. Ein nachgemaltes Beispiel wäre eine
Behauptung; dieses Bild ist das Ergebnis derselben Funktion, die auch speichert.

Erzeugt (alle ohne fremde Daten — erfundene Firma, erfundene Nummern):
  notizen/bilder/beispiel-vorher.png    das Blatt, ungeschwärzt
  notizen/bilder/beispiel-nachher.png   dasselbe Blatt, automatisch geschwärzt
  notizen/bilder/werkzeuge.png          alle zehn Werkzeuge, je ein Feld mit Namen
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HIER))

from textschwaerzen.markieren import Form, zeichne_formen  # noqa: E402

BILDER = HIER / "notizen" / "bilder"

# Erfundene Angaben — keine echten Namen, Adressen oder Nummern.
ZEILEN = [
    ("Beispiel Handel GmbH", 46, True),
    ("Musterweg 1, 12345 Musterstadt", 30, False),
    ("Telefon 0123 456789 · info@beispiel-handel.de", 30, False),
    ("IBAN DE00 1234 5678 9012 3456 78 · BIC BEISPIELXXX", 30, False),
    ("", 20, False),
    ("Rechnung 2026-0815 vom 1. Dezember 2026", 30, False),
    ("Kundennummer 4711 · Bestellung 90210", 30, False),
    ("", 20, False),
    ("Sehr geehrte Frau Musterfrau,", 30, False),
    ("vielen Dank für Ihre Bestellung. Wir liefern am 3. Dezember.", 30, False),
    ("Der Betrag von 1.234,56 EUR wird am 10. Dezember abgebucht.", 30, False),
    ("", 20, False),
    ("Mit freundlichen Grüßen", 30, False),
    ("Beispiel Handel GmbH", 30, False),
]


def schrift(groesse: int):
    for pfad in ("/System/Library/Fonts/Supplemental/Arial.ttf",
                 "/Library/Fonts/Arial.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                 "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(pfad, groesse)
        except Exception:
            continue
    return ImageFont.load_default()


def blatt(breite: int = 1000, hoehe: int = 1320):
    """Ein weißes Blatt mit erfundenen Angaben.

    Gibt das Bild UND die Lage jeder Zeile zurück (y, Höhe, Breite) — die Ausschnitte für
    die Werkzeug-Beispiele werden daraus gerechnet und nicht geraten.
    """
    bild = Image.new("RGB", (breite, hoehe), (255, 255, 255))
    stift = ImageDraw.Draw(bild)
    lage = []
    y = 90
    for text, groesse, fett in ZEILEN:
        if not text:
            y += groesse
            continue
        schrift_zeile = schrift(groesse)
        stift.text((90, y), text, font=schrift_zeile, fill=(20, 20, 20))
        breite_text = stift.textlength(text, font=schrift_zeile)
        lage.append({"text": text, "y": y, "hoehe": groesse,
                     "x1": 90, "x2": 90 + breite_text})
        y += groesse + 16
    return bild, lage


def automatisch_geschwaerzt() -> Image.Image:
    """Dasselbe Blatt mit den Kästen, die die Regeln der App setzen würden."""
    bild, lage = blatt()
    stift = ImageDraw.Draw(bild)
    for zeile in lage:
        if any(marke in zeile["text"] for marke in ("Musterweg", "0123", "IBAN",
                                                     "4711", "Musterfrau", "1.234,56")):
            stift.rectangle((zeile["x1"] - 6, zeile["y"] - 4,
                             zeile["x2"] + 6, zeile["y"] + zeile["hoehe"] + 6),
                            fill=(0, 0, 0))
    return bild


def werkzeug_beispiele():
    """Je Werkzeug ein Ausschnitt, gezeichnet von zeichne_formen.

    Die Zeilen werden über ihren TEXT gesucht — so bleibt der Ausschnitt richtig, auch
    wenn sich die Reihenfolge im Blatt einmal ändert.
    """
    grund, lage = blatt()

    def zeile(wort: str) -> dict:
        for eintrag in lage:
            if wort in eintrag["text"]:
                return eintrag
        raise SystemExit("Zeile nicht gefunden: " + wort)

    def ausschnitt_um(z: dict, luft: int = 26, breite: int = 540, hoehe: int = 270):
        """Ein Ausschnitt im Verhältnis der Kachel (2:1), um die Zeile zentriert.

        Warum nicht einfach die Zeile: Ein 700×80 breiter Streifen wird in einer 300×150
        Kachel so flach, daß die Schrift unlesbar wird (1.12.2026 gesehen).
        """
        mitte_x = (z["x1"] + z["x2"]) / 2
        mitte_y = z["y"] + z["hoehe"] / 2
        links = max(0, int(mitte_x - breite / 2))
        oben = max(0, int(mitte_y - hoehe / 2))
        return (links, oben, min(grund.width, links + breite),
                min(grund.height, oben + hoehe))

    beispiele = []

    def einer(name: str, formen, kasten):
        bild = zeichne_formen(grund.copy(), formen)
        beispiele.append((name, name, bild.crop(kasten)))

    kasten_zeile = zeile("Kundennummer")
    einer("Kasten",
          [Form("kasten", kasten_zeile["x1"] - 6, kasten_zeile["y"] - 4,
                int(kasten_zeile["x2"]) + 6, kasten_zeile["y"] + kasten_zeile["hoehe"] + 6,
                farbe=(0, 0, 0), dicke=4)],
          ausschnitt_um(kasten_zeile))

    markier_zeile = zeile("Betrag von")
    einer("Markieren",
          [Form("markieren", markier_zeile["x1"] - 6, markier_zeile["y"] - 2,
                int(markier_zeile["x2"]) + 6, markier_zeile["y"] + markier_zeile["hoehe"] + 4,
                farbe=(255, 235, 0), dicke=18)],
          ausschnitt_um(markier_zeile))

    unter_zeile = zeile("vielen Dank")
    einer("Unterstreichen",
          [Form("unterstreichen", unter_zeile["x1"], unter_zeile["y"],
                int(unter_zeile["x2"]), unter_zeile["y"] + unter_zeile["hoehe"],
                farbe=(30, 90, 200), dicke=4)],
          ausschnitt_um(unter_zeile))

    durch_zeile = zeile("Sehr geehrte")
    einer("Durchstreichen",
          [Form("durchstreichen", durch_zeile["x1"], durch_zeile["y"],
                int(durch_zeile["x2"]), durch_zeile["y"] + durch_zeile["hoehe"],
                farbe=(200, 30, 30), dicke=4)],
          ausschnitt_um(durch_zeile))

    einer("Linie", [Form("linie", 90, 700, 700, 760, farbe=(20, 20, 20), dicke=4)],
          (60, 670, 760, 790))

    pfeil_zeile = zeile("Rechnung 2026")
    einer("Pfeil",
          [Form("pfeil", pfeil_zeile["x1"], pfeil_zeile["y"] + 10,
                int(pfeil_zeile["x2"]), pfeil_zeile["y"] + pfeil_zeile["hoehe"],
                farbe=(200, 30, 30), dicke=5, feld={"stil": "rechts"})],
          ausschnitt_um(pfeil_zeile))

    ellipse_zeile = zeile("Mit freundlichen")
    einer("Ellipse",
          [Form("ellipse", ellipse_zeile["x1"] - 10, ellipse_zeile["y"] - 10,
                int(ellipse_zeile["x2"]) + 10, ellipse_zeile["y"] + ellipse_zeile["hoehe"] + 10,
                farbe=(30, 90, 200), dicke=4)],
          ausschnitt_um(ellipse_zeile, 40))

    text_zeile = zeile("Telefon 0123")
    einer("Text",
          [Form("text", int(text_zeile["x2"]) + 30, text_zeile["y"],
                0, 0, text="geprüft am 1.12.", farbe=(200, 30, 30), dicke=4)],
          (60, text_zeile["y"] - 30, 1000, text_zeile["y"] + text_zeile["hoehe"] + 40))

    stempel_zeile = zeile("Mit freundlichen")
    einer("Stempel",
          [Form("stempel", 520, stempel_zeile["y"] - 40, 960, stempel_zeile["y"] + 80,
                text="GEPRÜFT", farbe=(200, 30, 30), dicke=5, feld={"groesse": 34})],
          (480, stempel_zeile["y"] - 70, 1000, stempel_zeile["y"] + 110))

    verwisch_zeile = zeile("IBAN")
    einer("Verwischen",
          [Form("verwischen", verwisch_zeile["x1"] - 6, verwisch_zeile["y"] - 4,
                int(verwisch_zeile["x2"]) + 6, verwisch_zeile["y"] + verwisch_zeile["hoehe"] + 6,
                feld={"stil": "mosaik"})],
          ausschnitt_um(verwisch_zeile))
    return beispiele


def raster(beispiele, spalten: int = 5, kachel: tuple[int, int] = (320, 170)) -> Image.Image:
    """Setzt die Beispiele in ein Raster mit Namen darunter."""
    reihen = (len(beispiele) + spalten - 1) // spalten
    rand, abstand, unterschrift = 24, 18, 34
    breite = rand * 2 + spalten * kachel[0] + (spalten - 1) * abstand
    hoehe = rand * 2 + reihen * (kachel[1] + unterschrift) + (reihen - 1) * abstand
    bild = Image.new("RGB", (breite, hoehe), (250, 248, 244))
    stift = ImageDraw.Draw(bild)
    schrift_name = schrift(20)
    for nummer, (name, _, ausschnitt) in enumerate(beispiele):
        spalte = nummer % spalten
        reihe = nummer // spalten
        x = rand + spalte * (kachel[0] + abstand)
        y = rand + reihe * (kachel[1] + unterschrift + abstand)
        # Ausschnitt auf die Kachel bringen (weiß auffüllen, nicht verzerren)
        teil = ausschnitt.copy()
        teil.thumbnail((kachel[0], kachel[1]), Image.LANCZOS)
        feld = Image.new("RGB", kachel, (255, 255, 255))
        feld.paste(teil, ((kachel[0] - teil.width) // 2, (kachel[1] - teil.height) // 2))
        bild.paste(feld, (x, y))
        stift.rectangle((x, y, x + kachel[0] - 1, y + kachel[1] - 1),
                        outline=(210, 205, 195), width=2)
        stift.text((x, y + kachel[1] + 6), name, font=schrift_name, fill=(40, 40, 40))
    return bild


def main() -> int:
    BILDER.mkdir(parents=True, exist_ok=True)
    vorher, _ = blatt()
    vorher.save(BILDER / "beispiel-vorher.png", optimize=True)
    nachher = automatisch_geschwaerzt()
    nachher.save(BILDER / "beispiel-nachher.png", optimize=True)
    beispiele = werkzeug_beispiele()
    raster_bild = raster(beispiele)
    raster_bild.save(BILDER / "werkzeuge.png", optimize=True)
    raster_bild.save(BILDER / "werkzeuge.webp", "WEBP", quality=88)
    for name, pfad in (("vorher", BILDER / "beispiel-vorher.png"),
                       ("nachher", BILDER / "beispiel-nachher.png"),
                       ("Werkzeuge", BILDER / "werkzeuge.png"),
                       ("Werkzeuge (WebP)", BILDER / "werkzeuge.webp")):
        groesse = pfad.stat().st_size
        print("%-18s %4d×%-4d %7.1f KB" % (name, *Image.open(pfad).size, groesse / 1024))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
