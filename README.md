# Text schwärzen Plus

Schwärzt **Text** in Bildern, PDFs und Textdateien — auf Windows, Linux, macOS und Android.
Alles geschieht auf dem Gerät: kein Netz, kein Konto, nichts wird verschickt.

Der Name sagt, was es tut: geschwärzt wird der Text im Bild, nicht das Bild.

![Text schwärzen Plus](notizen/bilder/social-preview-1280x640.png)

**Vorab-Fassung:** [Text schwärzen Plus 2.10.26 — beta1](https://github.com/Suilui1/text-schwaerzen-plus/releases/tag/v2.10.26-beta1)

| System | Datei |
|---|---|
| Windows | `Text-schwaerzen-Plus-windows-setup.exe` (Installer: Startmenü, Verknüpfung, Deinstallation) oder `.zip` ohne Installation |
| macOS | `.pkg` (installiert „Text schwärzen Plus.app"), `.dmg` oder `.zip` |
| Linux | `.deb`, `.tar.gz` oder `-linux-installer.tar.gz` (nutzt das Python des Systems) |
| Android | `.apk` — nicht im Play Store; das Gerät fragt einmal nach der Erlaubnis |

## Was es kann

- **Automatisch gezielt:** Adressen, Telefonnummern, IBANs, Schlüssel, Kopfzeilen,
  Grußzeilen, Namen, Codes und Kundennummern
- **Alles:** jede erkannte Textzeile
- **Wortauswahl:** die erkannten Wörter als Liste mit Kästchen, angekreuzte Wörter werden
  geschwärzt — im Bild an genau ihrer Stelle, im PDF auf allen Seiten
- **Markieren von Hand:** Kasten, Markieren, Unterstreichen, Durchstreichen, Linie, Pfeil,
  Ellipse, Text, Stempel, Verwischen — Farbe und Dicke wählbar, Objekte verschieben und
  am Griff drehen
- **Suchen im PDF:** findet ein Wort auf **allen** Seiten und schwärzt jeden Treffer
- **Textdateien ansehen und durchsuchen:** eigenes Fenster, Treffer markiert und gezählt
- **Acht Sprachen** in der Oberfläche (de, en, fr, es, it, pt, ja, zh)

![Ablauf: Kästchen, Pfeil, Stempel](notizen/bilder/beta1-ablauf.gif)

So sieht das Ergebnis aus:

![Geschwärzte Datei](notizen/bilder/beta1-ergebnis.png)

## Warum das bei PDF sicher ist

Kästen über den Text zu malen sieht gut aus, aber der Text steht weiter darunter und läßt
sich markieren und kopieren. Diese App schreibt jede Seite als Bild neu. Das Ergebnis ist
nicht mehr durchsuchbar — das ist der Preis für Sicherheit, und es ist Absicht.

## Aufbau

| Datei | Zweck |
|---|---|
| `textschwaerzen/erkennung.py` | Texterkennung mit Tesseract, Wort für Wort mit Lage |
| `textschwaerzen/regeln.py` | was geschwärzt wird (Adressen, Namen, Codes …) |
| `textschwaerzen/masken.py` | die Kästen füllen |
| `textschwaerzen/pdf.py` | PDF-Seiten rastern und neu schreiben |
| `textschwaerzen/gui.py` | Fenster: Auswahl, Wortliste, Rahmen, Fortschritt, Textansicht |
| `textschwaerzen/editor.py` | Markier-Editor: Werkzeuge, Zoom, Drehen, Suchen |
| `textschwaerzen/markieren.py` | die Marken und wie sie ins Bild kommen |
| `textschwaerzen/gestaltung.py` | eigene Knöpfe, Felder, Rollbalken |
| `textschwaerzen/textdatei.py` | Textdateien zeilenweise schwärzen |
| `textschwaerzen/__main__.py` | Start und Befehlszeile |
| `android/` | Android-Fassung (Kotlin) |
| `.github/workflows/bauen.yml` | der eine Bauweg für alle vier Systeme |

## Abhängigkeiten

```
pip install pillow pymupdf pytesseract
```

Dazu **Tesseract** mit deutscher Sprachdatei:

- macOS: `brew install tesseract` und `deu.traineddata` nach `$(brew --prefix)/share/tessdata/`
- Windows: Tesseract-Installation (UB Mannheim), `deu.traineddata` ins `tessdata`-Verzeichnis
- Linux: `apt install tesseract-ocr tesseract-ocr-deu`

Die Windows- und Linux-Pakete bringen Tesseract mit; dort ist nichts zu installieren.

## Befehlszeile (zum Prüfen)

```
python -m textschwaerzen --bild foto.png --modus gezielt
python -m textschwaerzen --bild foto.png --modus worte --worte "Krause,921525957"
python -m textschwaerzen --pdf vertrag.pdf --modus worte --worte "Krause"
python -m textschwaerzen --bild foto.png --modus bereich --behalten 100,100,800,500
```

Ergebnis: `<name>-geschwaerzt.png` bzw. `<name>-geschwaerzt.pdf` neben dem Original,
oder im gewählten Ablageordner.

## Stand

2.10.26 als Vorab-Fassung (beta1) für Windows, Linux, macOS und Android, gebaut am
30.11.2026. Signiert und notarisiert ist die Mac-Fassung nicht — beim ersten Start
„Öffnen" im Dialog noch einmal bestätigen. Grenzen, offen benannt: die Android-Fassung hat
noch nicht alle Werkzeuge der Rechner-Fassung, und ein Blick auf das Ergebnis bleibt nötig —
Namen ohne Adresse oder Nummer erkennt die Automatik nicht sicher.
