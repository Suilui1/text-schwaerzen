"""Prüft das Editor-Fenster „Markieren": paßt es auf den Bildschirm, und ist es im Farbsatz?

Anlaß (29.11.2026): Julius schickte Fotos vom Windows-Rechner. Das Editor-Fenster war oben
und unten ABGESCHNITTEN, und es sah aus wie ein graues Systemfenster statt wie die App.
Die vorhandene Prüfung (`pruefe_rechner_fassung.py`) zählte nur, wie viele Felder je Werkzeug
bedienbar sind — Maße und Farben hatte sie nie angesehen.

Geprüft wird:
  1. Das Fenster ist nicht größer als der Bildschirm (Breite und Höhe mit Rand).
  2. Es steht vollständig auf dem Bildschirm (linke obere Ecke ≥ 0, untere Kante < Höhe).
  3. Fläche und Knöpfe tragen die Farben des Farbsatzes (nicht die Systemfarben).

Aufruf:  python3 tests/pruefe_editor_fenster.py
Für einen kleinen Bildschirm (wie einen 1366x768-Laptop) in der CI:
         xvfb-run -s "-screen 0 1366x768x24" python tests/pruefe_editor_fenster.py
"""
from __future__ import annotations

import sys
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

def pruefe(ok: bool, was: str) -> bool:
    print("  %-5s %s" % ("ok" if ok else "FEHLT", was))
    if not ok:
        befunde.append(was)
    return ok




def sichtbar(fenster) -> bool:
    """Ist das Fenster wirklich auf einem Bildschirm angeordnet?

    Anlaß 1.12.2026: Über SSH läuft Windows in der Dienstsitzung — dort sind Tk-Fenster
    nicht angeordnet, alle Maße sind 0. Die Prüfungen meldeten dann »zusammengedrückt« und
    »Beschriftung bei 0«, obwohl die App in Ordnung war (im angemeldeten Desktop
    nachgemessen: 0 von 10 Elementen gedrückt). Maße werden deshalb nur geprüft, wenn das
    Fenster sichtbar ist.
    """
    try:
        if not fenster.winfo_ismapped():
            return False
        return fenster.winfo_width() > 50 and fenster.winfo_height() > 50
    except Exception:
        return False

def fertig_zeichnen(fenster, runden: int = 8) -> None:
    """Wartet, bis Tk die Anordnung wirklich gerechnet hat.

    Anlaß 1.12.2026 (Windows): Die Prüfungen maßen sofort nach dem Aufbau. Auf Windows war
    das Fenster da noch nicht angeordnet — alle Elemente meldeten Breite 0 und galten als
    »zusammengedrückt«. Mit Warten nachgemessen: 0 von 10 Elementen gedrückt, Beschriftung
    links vom Feld wie gewollt. Es war also ein MEßFEHLER des Tests, kein Fehler der App.
    """
    for _ in range(runden):
        try:
            fenster.update()
            fenster.update_idletasks()
        except Exception:
            return

def main() -> int:
    import tempfile
    import tkinter as tk

    from PIL import Image

    from textschwaerzen import editor as ed
    from textschwaerzen import gestaltung as g

    g.farbsatz_setzen("abend")
    with tempfile.TemporaryDirectory() as ordner:
        bild = Path(ordner) / "probe.png"
        Image.new("RGB", (600, 400), "white").save(bild)

        echtes_warten = tk.Toplevel.wait_window
        tk.Toplevel.wait_window = lambda self, *a, **k: None
        try:
            probeneditor = ed.Editor(bild, "de")
            fenster = probeneditor.fenster
            fertig_zeichnen(fenster)
            schirm_b = fenster.winfo_screenwidth()
            schirm_h = fenster.winfo_screenheight()
            breite = fenster.winfo_width()
            hoehe = fenster.winfo_height()
            x = fenster.winfo_rootx()
            y = fenster.winfo_rooty()
            print("Bildschirm %dx%d · Fenster %dx%d an (%d,%d)"
                  % (schirm_b, schirm_h, breite, hoehe, x, y))

            pruefe(breite <= schirm_b, "Fenster nicht breiter als der Bildschirm")
            pruefe(hoehe <= schirm_h, "Fenster nicht höher als der Bildschirm")
            pruefe(x >= 0 and y >= 0, "Fenster beginnt auf dem Bildschirm")
            pruefe(x + breite <= schirm_b, "rechte Kante liegt auf dem Bildschirm")
            pruefe(y + hoehe <= schirm_h, "untere Kante liegt auf dem Bildschirm")
            # Kopf- und Fußleiste müssen sichtbar sein: beide Rahmen liegen im Fenster.
            rahmen = [w for w in fenster.winfo_children() if w.winfo_class() == "TFrame"]
            pruefe(len(rahmen) >= 4, "Leisten vorhanden (Werkzeug, Extras, unten): %d" % len(rahmen))
            for nr, leiste in enumerate(rahmen[:4]):
                unten_kante = leiste.winfo_rooty() + leiste.winfo_height()
                pruefe(unten_kante <= y + hoehe, "Leiste %d endet im Fenster" % (nr + 1))

            # 30.11.2026: Die Reihe muß auch IN das Fenster passen, nicht nur das Fenster auf
            # den Bildschirm. Vorher brauchte die Extras-Reihe 1422 px bei 1100 px Fenster;
            # pack schrumpfte das Dicke-Feld, „Anzeige:" und „Einpassen" auf 0×1 px — sie
            # waren unsichtbar, und diese Prüfung sah es nicht (Julius sollte genau diese
            # Felder testen). Jetzt wird jede Leiste gegen die Fensterbreite gemessen, und
            # kein Element darf auf 1 px zusammengedrückt sein.
            for nr, leiste in enumerate(rahmen[:3]):
                braucht = leiste.winfo_reqwidth()
                pruefe(braucht <= breite,
                       "Leiste %d paßt in die Fensterbreite (%d von %d px)"
                       % (nr + 1, braucht, breite))
                if not sichtbar(fenster):
                    print("  übersprungen: Fenster nicht sichtbar — Maße sind 0 (Windows über SSH)")
                    break
                gedrueckt = [k for k in leiste.winfo_children() if k.winfo_width() <= 1]
                pruefe(not gedrueckt,
                       "Leiste %d zeigt jedes Element (%d zusammengedrückt)"
                       % (nr + 1, len(gedrueckt)))

            farbe = fenster.cget("background")
            pruefe(str(farbe).lower() == g.FARBE_HINTERGRUND.lower(),
                   "Fensterfläche hat die Farbsatzfarbe (%s statt %s)" % (farbe, g.FARBE_HINTERGRUND))
            # Die Werkzeugknöpfe sind RUNDE Knöpfe (gestaltung.RunderKnopf) — ein Canvas mit
            # der Kennzeichnung `ist_knopf`. Eckige ttk-Knöpfe wären ein Rückschritt
            # (Julius, 29.11.2026: „wo sind die runden knöpfe").
            runde = [w for w in rahmen[0].winfo_children()
                     if getattr(w, "ist_knopf", False)]
            pruefe(len(runde) >= 10, "runde Werkzeugknöpfe vorhanden (%d)" % len(runde))
            eckige = [w for w in rahmen[0].winfo_children()
                      if w.winfo_class() == "TButton"]
            pruefe(not eckige, "keine eckigen System-Knöpfe in der Werkzeugreihe (%d)"
                   % len(eckige))
            if runde:
                knopf = getattr(runde[0], "knopf_objekt", None)
                pruefe(knopf is not None, "runder Knopf trägt seinen Befehl")

            # Felder sind GEZEICHNETE, abgerundete Flächen (30.11.2026). Vorher maß diese
            # Prüfung nur die Farben des ttk-Themas — ein Stil, der nach dem Umbau gar nicht
            # mehr benutzt wurde. Julius hatte derweil eckige Systemfelder mit hellen
            # Pfeilkästen und weißer Liste vor sich. Jetzt wird am GEZEICHNETEN Feld gemessen.
            def feld_schrift(feld):
                c = getattr(feld, "leinwand", None)
                if c is None:
                    return ""
                for i in c.find_all():
                    if c.type(i) == "text":
                        return str(c.itemcget(i, "fill")).lower()
                return ""

            def feld_hat_flaeche(feld):
                c = getattr(feld, "leinwand", None)
                return bool(c) and any(c.type(i) == "image" for i in c.find_all())

            felder = [f for f in (probeneditor.feld_stil, probeneditor.feld_groesse,
                                  probeneditor.feld_stempel, probeneditor.feld_pfeil,
                                  probeneditor.feld_farbe, probeneditor.feld_dicke) if f]
            pruefe(len(felder) == 6, "alle sechs Auswahlfelder vorhanden (%d)" % len(felder))
            pruefe(all(getattr(f, "ist_auswahl", False) for f in felder),
                   "Auswahlfelder sind gezeichnete, runde Flächen")
            pruefe(all(feld_hat_flaeche(f) for f in felder),
                   "jedes Feld hat eine gezeichnete Fläche")
            fertig_zeichnen(fenster)
            # Werkzeug »pfeil«: Dicke und Pfeil-Stil bedienbar (helle Schrift),
            # Stil fürs Verwischen aus (Leise-Farbe).
            probeneditor.setze_werkzeug("pfeil")
            fertig_zeichnen(fenster)
            pruefe(str(probeneditor.feld_pfeil.cget("state")) == "readonly",
                   "Pfeil-Auswahl ist beim Werkzeug Pfeil bedienbar")
            pruefe(len(probeneditor.feld_pfeil.cget("values")) >= 4,
                   "Pfeil-Auswahl bietet vier Stile")
            pruefe(str(probeneditor.feld_dicke.cget("state")) == "readonly",
                   "Dicke ist beim Pfeil bedienbar")
            pruefe(feld_schrift(probeneditor.feld_dicke) == g.FARBE_SCHRIFT.lower(),
                   "bedienbares Feld trägt die Schriftfarbe des Farbsatzes (%s)"
                   % feld_schrift(probeneditor.feld_dicke))
            pruefe(str(probeneditor.feld_stil.cget("state")) == "disabled",
                   "Verwisch-Stil ist beim Pfeil aus")
            # Ausgeschaltet ist seit 30.11.2026 deutlich grauer: FARBE_LEISE zur Hälfte
            # mit dem Hintergrund gemischt (vorher war der Unterschied kaum zu sehen).
            erwartet_aus = g.mischen(g.FARBE_LEISE, g.FARBE_HINTERGRUND, 0.5).lower()
            pruefe(feld_schrift(probeneditor.feld_stil) == erwartet_aus,
                   "ausgeschaltetes Feld ist deutlich grau (%s statt %s)"
                   % (feld_schrift(probeneditor.feld_stil), erwartet_aus))

            # ROLLBALKEN (30.11.2026): Julius sah „einen hellen Streifen". Der ttk-Balken
            # malte in clam's lightcolor/darkcolor (#eeebe7, #dcdad5), egal was im Style
            # stand. Geprüft: es gibt KEINEN ttk-Balken mehr, und der eigene zeichnet auf
            # dem Hintergrund des Farbsatzes.
            ttk_balken = [k for k in fenster.winfo_children()[3].winfo_children()
                          if k.winfo_class() == "TScrollbar"] if len(fenster.winfo_children()) > 3 else []
            pruefe(not ttk_balken, "kein heller System-Rollbalken (%d)" % len(ttk_balken))
            eigener = getattr(probeneditor, "rollbalken", None)
            pruefe(eigener is not None, "eigener Rollbalken vorhanden")
            if eigener is not None:
                flaeche = str(eigener.leinwand.cget("bg")).lower()
                pruefe(flaeche == g.FARBE_HINTERGRUND.lower(),
                       "Rollbalken steht im Farbsatz (%s)" % flaeche)

            # FOKUS (30.11.2026): Der gewählte Werkzeugknopf zeigte einen ECKIGEN hellen
            # Rahmen — ein `create_line` über die vier Ecken einer runden Fläche. Julius:
            # „kaputte knöpfe". Jetzt zeigt der Fokus nur einen stärkeren Rahmen; die
            # Fläche bleibt rund. Geprüft: bei Fokus liegt KEINE Linie auf der Fläche.
            knopf = getattr(runde[0], "knopf_objekt", None) if runde else None
            if knopf is None:
                pruefe(False, "runder Knopf zum Prüfen des Fokus fehlt")
            else:
                knopf.leinwand.focus_set()
            fertig_zeichnen(fenster)
            if knopf is not None:
                linien = [i for i in knopf.leinwand.find_all()
                          if knopf.leinwand.type(i) == "line"]
                pruefe(not linien, "kein eckiger Fokusrahmen auf dem Knopf (%d Linien)"
                       % len(linien))
                if not sichtbar(fenster):
                    print("  übersprungen: Fokusmaß ohne sichtbares Fenster nicht prüfbar")
                else:
                    pruefe(bool(getattr(knopf, "_fokus", False)),
                           "Fokus wird als stärkerer Rahmen gezeigt")

            # Gegenprobe: Werkzeug »verwischen« — Stil an, Dicke und Pfeil-Stil aus.
            probeneditor.setze_werkzeug("verwischen")
            fertig_zeichnen(fenster)
            pruefe(str(probeneditor.feld_stil.cget("state")) == "readonly",
                   "Verwisch-Stil ist beim Verwischen bedienbar")
            pruefe(str(probeneditor.feld_dicke.cget("state")) == "disabled",
                   "Dicke ist beim Verwischen aus")
            pruefe(str(probeneditor.feld_pfeil.cget("state")) == "disabled",
                   "Pfeil-Stil ist beim Verwischen aus")
            fenster.destroy()
        finally:
            tk.Toplevel.wait_window = echtes_warten

    print()
    if befunde:
        print("%d Befund(e):" % len(befunde))
        for zeile in befunde:
            print("  · " + zeile)
        return 1
    print("Editor-Fenster paßt auf den Bildschirm und ist im Farbsatz")
    return 0


if __name__ == "__main__":
    sys.exit(main())
