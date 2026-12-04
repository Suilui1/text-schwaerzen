#!/usr/bin/env python3
"""Ausführlicher Selbsttest für »Text schwärzen Plus« — eigenständig, ohne JamMan-Prüfung.

Anlaß 4.12.2026: Die ausgelieferte 2.10.67 war nur arm64; auf einem Intel-Mac startete sie
nicht (»auf diesem Mac nicht unterstützt«). Keine Prüfung sah die Architektur an, und der
kopflose Test der App (--test) wurde von niemandem aufgerufen. Dieser Test schließt beides
und läuft unabhängig von jeder anderen Prüfung.

Aufruf:      python3 werkzeuge/text_selbsttest.py [--app PFAD] [--probe BILD] [--still]
Rückgabe:    0 = in Ordnung · 1 = Befund · 0 mit Hinweis auf anderen Systemen (App nur macOS)
"""
import argparse
import os
import plistlib
import subprocess
import sys
import tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
STANDARD_APP = os.path.expanduser("~/Applications/Text schwärzen Plus.app")
ALT_APP = os.path.expanduser("~/Applications/Text schwärzen.app")
INSTALLIERT = "/Applications/Text schwärzen Plus.app"
STANDARD_PROBE = os.path.join(HIER, "probe.png")

TEXTFLAECHE = [(40, 30, 860, 260)]     # die vier Textzeilen im Prüfbild
HARMLOS = [(60, 310, 820, 360)]        # einfarbiges grünes Feld


def maß_dunkel(bild, kaesten):
    gesamt = treffer = 0
    for (x0, y0, x1, y1) in kaesten:
        for x in range(x0, x1, 3):
            for y in range(y0, y1, 3):
                r, g, b = bild.getpixel((x, y))[:3]
                gesamt += 1
                if max(r, g, b) < 60:
                    treffer += 1
    return (treffer / gesamt) if gesamt else 0.0


def unveraendert(a, b, kaesten):
    for (x0, y0, x1, y1) in kaesten:
        for x in range(x0, x1, 3):
            for y in range(y0, y1, 3):
                if a.getpixel((x, y))[:3] != b.getpixel((x, y))[:3]:
                    return False
    return True


def main():
    t = argparse.ArgumentParser()
    t.add_argument("--app", default=STANDARD_APP)
    t.add_argument("--probe", default=STANDARD_PROBE)
    t.add_argument("--still", action="store_true", help="nur Rückgabewert, keine Ausgabe")
    a = t.parse_args()

    def sag(text=""):
        if not a.still:
            print(text)

    befunde = 0

    def gut(text):
        sag("  [ok]   " + text)

    def schlecht(text):
        nonlocal befunde
        befunde += 1
        sag("  [FEHL] " + text)

    sag("  Selbsttest: Text schwärzen Plus")
    if sys.platform != "darwin":
        sag("  [Hinweis] Die App gibt es nur für macOS — hier %s, Test entfällt." % sys.platform)
        return 0

    # 1. Bündel und Programm
    # Der Name steht im Bündel (CFBundleExecutable) — am 4.12.2026 hieß er
    # »Text-schwaerzen-Plus«, ein fest angenommener Name fand die App nicht.
    plist = os.path.join(a.app, "Contents", "Info.plist")
    try:
        with open(plist, "rb") as f:
            _daten = plistlib.load(f)
        _exe = _daten.get("CFBundleExecutable", "BildSchwaerzen")
    except Exception:
        _exe = "BildSchwaerzen"
    binary = os.path.join(a.app, "Contents", "MacOS", _exe)
    if not os.path.exists(binary) and os.path.isdir(INSTALLIERT):
        a.app = INSTALLIERT
        _exe = "Text-schwaerzen-Plus"
        binary = os.path.join(a.app, "Contents", "MacOS", _exe)
    if not os.path.exists(binary):
        schlecht("App nicht gefunden: %s" % a.app)
        sag("  Ergebnis: 1 Befund(e)"); return 1
    gut("Bündel vorhanden: %s" % a.app)

    # 2. Architektur — der Fehler von heute
    arten = subprocess.run(["lipo", "-archs", binary], capture_output=True, text=True).stdout.split()
    fehlend = [x for x in ("x86_64", "arm64") if x not in arten]
    if fehlend:
        schlecht("Architektur %s — es fehlt %s; Intel-Macs starten die App nicht"
                 % (" ".join(arten), ", ".join(fehlend)))
    else:
        gut("Architektur: %s (Intel und Apple Silicon)" % " ".join(arten))

    # 3. Signatur
    sig = subprocess.run(["codesign", "--verify", "--deep", "--strict", a.app],
                         capture_output=True, text=True)
    if sig.returncode == 0:
        gut("Signatur gültig (codesign --verify)")
    else:
        schlecht("Signatur ungültig: %s" % (sig.stderr.strip()[:120]))

    # 4. Fassung und Kennung im Bündel
    try:
        with open(plist, "rb") as f:
            daten = plistlib.load(f)
        fassung = daten.get("CFBundleShortVersionString", "")
        kennung = daten.get("SchwaerzenKennung", "")
        if fassung:
            gut("Fassung im Bündel: %s%s" % (fassung, " · Kennung " + kennung if kennung else ""))
        else:
            schlecht("keine Fassung im Bündel")
    except Exception as f:
        schlecht("Info.plist nicht lesbar: %s" % f)

    # 5. Prüfbild
    if not os.path.exists(a.probe):
        schlecht("Prüfbild fehlt: %s" % a.probe)
        sag("  Ergebnis: %d Befund(e)" % befunde); return 1
    from PIL import Image
    quelle = Image.open(a.probe).convert("RGB")
    gut("Prüfbild: %dx%d" % quelle.size)

    with tempfile.TemporaryDirectory() as temp:
        # 6. Modus »gezielt«
        ziel = os.path.join(temp, "gezielt.png")
        lauf = subprocess.run([binary, "--test", a.probe, "gezielt", "--aus", ziel],
                              capture_output=True, text=True)
        if lauf.returncode != 0 or not os.path.exists(ziel):
            schlecht("Kopflauf »gezielt«: %s" % (lauf.stdout + lauf.stderr).strip()[:120])
        else:
            im = Image.open(ziel).convert("RGB")
            vorher, nachher = maß_dunkel(quelle, TEXTFLAECHE), maß_dunkel(im, TEXTFLAECHE)
            if nachher >= 0.4:
                gut("»gezielt« schwärzt die Textfläche: %.0f %% → %.0f %%" % (vorher * 100, nachher * 100))
            else:
                schlecht("»gezielt« schwärzt nur %.0f %% der Textfläche" % (nachher * 100))
            if unveraendert(quelle, im, HARMLOS):
                gut("»gezielt« läßt das harmlose Feld unberührt")
            else:
                schlecht("»gezielt« hat das harmlose Feld verändert")

        # 7. Modus »alles«
        ziel2 = os.path.join(temp, "alles.png")
        lauf = subprocess.run([binary, "--test", a.probe, "alles", "--aus", ziel2],
                              capture_output=True, text=True)
        if lauf.returncode != 0 or not os.path.exists(ziel2):
            schlecht("Kopflauf »alles«: %s" % (lauf.stdout + lauf.stderr).strip()[:120])
        else:
            im2 = Image.open(ziel2).convert("RGB")
            d2 = maß_dunkel(im2, TEXTFLAECHE)
            if d2 >= 0.4:
                gut("»alles« schwärzt die Textfläche zu %.0f %%" % (d2 * 100))
            else:
                schlecht("»alles« schwärzt nur %.0f %% der Textfläche" % (d2 * 100))
            if unveraendert(quelle, im2, HARMLOS):
                gut("»alles« läßt das harmlose Feld unberührt")
            else:
                schlecht("»alles« hat das harmlose Feld verändert")

        # 8. Nochmal auf das Ergebnis (Standfestigkeit)
        ziel3 = os.path.join(temp, "nochmal.png")
        lauf = subprocess.run([binary, "--test", ziel, "gezielt", "--aus", ziel3],
                              capture_output=True, text=True)
        if lauf.returncode == 0 and os.path.exists(ziel3):
            im3 = Image.open(ziel3).convert("RGB")
            if unveraendert(Image.open(ziel).convert("RGB"), im3, HARMLOS) and \
               abs(maß_dunkel(im3, TEXTFLAECHE) - maß_dunkel(Image.open(ziel).convert("RGB"), TEXTFLAECHE)) < 0.02:
                gut("zweiter Lauf ändert nichts mehr (standfest)")
            else:
                schlecht("zweiter Lauf verändert das Ergebnis")
        else:
            schlecht("zweiter Lauf fehlgeschlagen")

        # 9. Zielpfad --aus wird eingehalten
        if os.path.exists(ziel):
            gut("--aus schreibt genau an den genannten Pfad")
        else:
            schlecht("--aus hat den Pfad nicht eingehalten")

        # 10. Fehlerfall: nicht lesbares Bild
        lauf = subprocess.run([binary, "--test", os.path.join(temp, "gibt-es-nicht.png"),
                               "gezielt", "--aus", os.path.join(temp, "x.png")],
                              capture_output=True, text=True)
        if lauf.returncode != 0:
            gut("nicht lesbares Bild: Rückgabe %d mit Meldung" % lauf.returncode)
        else:
            schlecht("nicht lesbares Bild wurde nicht abgelehnt")

    # 10b. Selbsttest des Programms (4.12.2026): Fassung, Bauarten, Schwärzen — im Programm
    lauf = subprocess.run([binary, "--selbsttest"], capture_output=True, text=True)
    if lauf.returncode == 0 and "alles in Ordnung" in lauf.stdout:
        gut("Selbsttest des Programms: %s" % [z for z in lauf.stdout.splitlines() if z.startswith("ok")][-1].strip())
    else:
        schlecht("Selbsttest des Programms meldet einen Befund: %s"
                 % " | ".join(z for z in lauf.stdout.splitlines() if z.startswith("FEHL"))[:160])

    # 11. Blinde Flecken benennen
    sag("  [Hinweis] Nicht geprüft: PDF-Schwärzung und »nur markierte Wörter« — beide")
    sag("            laufen nur über die Oberfläche, nicht über --test.")
    sag("  Ergebnis: %s" % ("in Ordnung" if not befunde else "%d Befund(e)" % befunde))
    return 0 if not befunde else 1


if __name__ == "__main__":
    sys.exit(main())
