# Text schwärzen Plus 2.10.49

## Was 2.10.49 ändert — das Bild bleibt beim Drehen

Julius: **„das android tool verliert beim drehen ins querformat bei bestimmten bildern den
focus mit der meldung ›bild konnte nicht geladen werden‹"**.

Gefundene Ursache: Der Editor bekam das Bild **nur über ein statisches Feld**
(`MarkierActivity.uebergebenesBild`) und **keinen Dateipfad**. Beim Drehen baut Android die
Activity neu; das Feld ist dann leer, es gibt nichts zum Nachladen — und der Editor schließt
sich mit jener Meldung. Nach dem Neuladen funktionierte es, weil dann wieder ein Bild
übergeben wurde.

Behoben: Der Aufrufer legt das Bild **zusätzlich als Datei** ab (`editor-quelle.png` im
Zwischenspeicher) und übergibt den Pfad. Das erste Öffnen bleibt schnell (Bild direkt), nach
dem Drehen — und sogar nach einem Prozeßende — lädt der Editor aus der Datei.

**Zwei Gerätetests** (beide grün, mit einem 175 × 154 Punkte kleinen Bild wie seiner Vorlage):

- `drehenBehaeltDasBild` — Querformat und zurück: Editor bleibt offen, keine Meldung.
- `drehenOhneDateiZeigtDenFehler` — Gegenprobe über den **alten** Weg: der Editor ist nach
  dem Drehen geschlossen. Damit ist der gemeldete Fehler nachgestellt.

# Text schwärzen Plus 2.10.48

## Was 2.10.48 ändert — der Update-Hinweis gilt für beide Wege

Julius: **„das gilt auch für pkg install!"** — richtig, der Satz stand nur beim `.dmg`.

In der Anleitung heißt es jetzt ausdrücklich:

> Das gilt für **beide** Wege — für das `.pkg` genauso wie für das `.dmg`: Ist das Programm
> schon installiert, genügt Doppelklick und Paßwort. Die Freigabe (Systemeinstellungen →
> „Dennoch öffnen") braucht es nur bei der **ersten** Installation.

# Text schwärzen Plus 2.10.47

## Was 2.10.47 ändert — der Name auf Android und zwei Sätze zur Installation

**1. Der Name war auf Android noch der alte.** Julius (App-Info): **„Text schwärzen"**. Die
Zeichenkette in `strings.xml` war längst „Text schwärzen Plus", aber das **Manifest** trug
den Namen fest: `android:label="Text schwärzen"`. Es zeigt jetzt auf `@string/app_name` —
geprüft an der gebauten APK: `application-label:'Text schwärzen Plus'`.

**2. Die Installationsanleitung war zu streng.** Julius: **„das gilt nur für
erstinstallation, als update über bestehende installation reicht passwort"**. Richtig — die
Freigabe (Systemeinstellungen → „Dennoch öffnen") braucht es nur beim **ersten** Mal. Neu
steht das als eigener Absatz in der DMG:

> Ist das Programm schon installiert, genügt Doppelklick und Paßwort — die Freigabe gilt nur
> für die ERSTE Installation. macOS fragt nur dann wieder, wenn das Programm zwischenzeitlich
> entfernt oder neu geladen wurde.

# Text schwärzen Plus 2.10.46

## Was 2.10.46 ändert — das .pkg ließ sich nicht installieren

Julius schickte den Fehler: **„Bei der Installation ist ein Fehler aufgetreten.
Installation fehlgeschlagen."** (macOS, `.pkg`).

Ursache: Das Nachinstallations-Skript des Pakets hat die App umbenannt (ASCII-Name →
„Text schwärzen Plus.app") und **mit `exit 1` abgebrochen**, wenn am Zielort schon etwas
lag oder das Umbenennen nicht durchging. Ein solcher Abbruch läßt das ganze Paket
scheitern — macOS meldet dann nur „Installation fehlgeschlagen", ohne Grund.

Behoben:
- Das Skript endet **immer mit 0**. Ein mißlungenes Umbenennen darf eine Installation
  nicht scheitern lassen; schlimmstenfalls steht die App unter ihrem ASCII-Namen.
- Vorhandenes am Zielort wird vorher entfernt, und wenn `mv` nicht geht, wird kopiert.
- Es benutzt jetzt das **Zielvolume** (`$2`), nicht fest `/Applications` — auf einem
  anderen Laufwerk griff es vorher ins Leere.
- Beides geprüft: normaler Fall → umbenannt; blockierter Zielort → trotzdem umbenannt,
  Rückgabe 0.

# Text schwärzen Plus 2.10.45

## Was 2.10.45 ändert — das Verwischen sitzt jetzt, wo der Rahmen ist

Julius (Android 2.10.44): **„ich sehe nur den verwischen auswahlrahmen aber nicht die
verwischung als vorschau"** und **„beim pfeil bewegen hat es immer einen grünen rahmen"**.

**1. Das Verwischen lag woanders.** Gemessene Ursache: Die Vorschau übergab dem
Weichzeichner **Anzeige-Koordinaten** (das Bild steht verkleinert im Fenster), geschnitten
wurde aber aus dem **vollen Bild**. Bei einem 4000 × 3000-Foto lag die Wirkung dadurch weit
neben der Marke — oft auf leerem Papier, also unsichtbar.

Jetzt bekommt die Funktion **Bildkoordinaten** und ein **Ziel-Rechteck**; geschnitten wird
am markierten Fleck, gezeichnet an der Anzeige-Stelle. Vorher/nachher im Bild zu sehen:
Der graue Block liegt jetzt genau über den Textzeilen.

**2. Der grüne Rahmen erscheint nur noch beim Verwischen.** Er war eingeführt worden, weil
man beim Verwischen nicht sieht, wo die Form liegt. Bei Pfeil, Text und Stempel ist die Form
selbst sichtbar — dort störte er.

# Text schwärzen Plus 2.10.44

## Was 2.10.44 ändert — das Verwischen ist in der Vorschau sichtbar

Julius: **„auch hier verwischen auswahl nicht sichtbar"** (Android, Foto aus einem Auto).
Gemessene Ursache: Der Weichzeichner rechnete in **voller Bildauflösung** — bei einem Foto
mit 4000 × 3000 Punkten mit dem Radius der doppelten kurzen Seite, siebenmal. Das dauerte
**Sekunden**; solange stand im Fenster nur der grüne Umriß der Auswahl, ohne Wirkung.

Jetzt rechnet er auf höchstens **640 Punkten** Arbeitsbreite und wird danach wieder
großgezeichnet — gleiche Wirkung, bezahlbare Zeit. **Gemessen auf einem 4000 × 3000-Foto:
Kontrast 255 → 0 in 135 ms** (neuer Gerätetest `VerwischZeit`).

Dazu, schon in 2.10.42: Vorschau und Ergebnis benutzen **eine** Funktion. Auf Seite 2 und 3
von Julius' gescannter Anleitung gemessen: Kontrast **255 → 0**.

# Text schwärzen Plus 2.10.43

## Was 2.10.43 ändert — die Installation ist jetzt Schritt für Schritt beschrieben

Julius: **„das install prozedere ist nicht sauber beschrieben"** (DMG-Anleitung). Die alte
Fassung sagte nur „Rechtsklick → Öffnen → noch einmal Öffnen" — das gilt seit macOS 15
nicht mehr.

Neu steht in der DMG, in zwei getrennten Wegen:

**A) Das .pkg (einfacher Weg)**
1. Doppelklick auf das `.pkg`.
2. macOS meldet „… kann nicht geöffnet werden" — Knöpfe **„In den Papierkorb"** und
   **„Fertig"** → **Fertig** wählen.
3. **Systemeinstellungen → Datenschutz & Sicherheit** → Abschnitt „Sicherheit" →
   **„Dennoch öffnen"** (der Knopf steht dort etwa **eine Stunde** lang).
4. Ein **zweiter** Dialog erscheint, diesmal vom Installationsprogramm → auch dort
   **„Dennoch öffnen"**.
5. Paßwort/Touch ID → die Installation läuft.
6. Programm liegt in „Programme", startet per Doppelklick.

**B) Das .dmg (zum Ziehen)** — ziehen, dann dieselbe Freigabe ab Schritt 2.

Dazu ein Abschnitt „Warum das so ist" (kein Entwicklerkonto) und „Wenn etwas nicht
klappt".

# Text schwärzen Plus 2.10.42

## Was 2.10.42 ändert — Verwischen wirkt jetzt wirklich, und der Info-Text ist ganz da

Zwei Meldungen von Julius, beide gemessen:

**1. „verwischen von mehrseitigen pdf ist immer noch nicht sichtbar" (Android).**
Zwei Ursachen:
- Die Vorschau rechnete mit einem **Drittel** der kurzen Seite und zwei Durchgängen, das
  Ergebnis mit der **doppelten** kurzen Seite, sieben Durchgängen und Verblocken. Wer
  zeichnete, sah fast nichts — und hielt das Werkzeug für wirkungslos.
- Jetzt gibt es **eine** Funktion (`Formen.verwischenZeichnen`), die Vorschau und Ergebnis
  gemeinsam benutzen. Gemessen auf einer PDF-Seite mit 2000 Pixeln Breite:
  **Kontrast 255 → 0** — die Schrift ist vollständig verschwunden.
  Neuer Gerätetest: `verwischenAufPdfSeite`.

**2. „es kommt noch mehr" — der Info-Dialog war abgeschnitten.**
Das Textfeld war fest 18 Zeilen hoch und hatte **keinen Rollbalken**; alles darunter war
nicht erreichbar. Jetzt ist es so hoch wie der Text (höchstens 28 Zeilen) und hat einen
Rollbalken.

Dazu auf dem Rechner: Die Verwisch-Stärke war fest 12 Pixel. In der Vorschau (verkleinert)
wirkte das kräftig, im gespeicherten PDF (volle Auflösung) kaum. Sie richtet sich jetzt
nach der Größe des Bereichs — halbe kurze Seite. Gemessen: **Kontrast 255 → 13**.

# Text schwärzen Plus 2.10.41

## Was 2.10.41 ändert — Anleitung für macOS 26 und 27

Julius: **„die beschreibung ist für mac os 27 ungenau"**. Die Anleitung in der DMG sagte,
beim ersten Start helfe ein Rechtsklick → „Öffnen" → noch einmal „Öffnen". Diesen zweiten
Knopf gibt es **seit macOS 15** nicht mehr.

Neu steht dort der Weg, der ab macOS 15 gilt (also auch 26 und 27):

1. Doppelklick — macOS meldet, es könne nicht prüfen, ob Schadsoftware enthalten ist.
2. **Apfelmenü → Systemeinstellungen → Datenschutz & Sicherheit → „Sicherheit"**
3. Dort steht die Meldung zum Programm mit dem Knopf **„Dennoch öffnen"**
4. Mit Touch ID oder Paßwort bestätigen, dann noch einmal starten.

Der Rechtsklick steht als Hinweis für ältere Fassungen daneben — beide Wege sind
dieselbe einmalige Freigabe.

# Text schwärzen Plus 2.10.40

## Was 2.10.40 ändert — Linux aktualisiert sich mit apt

Julius: **„ich habe probleme mit der linux installation vor allem dem updaten"**. Bisher
mußte man das `.deb` bei jeder Fassung von Hand herunterladen und mit `sudo dpkg -i`
einspielen. Jetzt gibt es eine **Paketquelle**:

```
echo "deb [trusted=yes] https://suilui1.github.io/text-schwaerzen-plus/ ./" \
  | sudo tee /etc/apt/sources.list.d/text-schwaerzen-plus.list
sudo apt update
sudo apt install text-schwaerzen-plus
```

Ab dann genügt für jede neue Fassung:

```
sudo apt update && sudo apt upgrade
```

Die Quelle wird bei jedem Kennzeichen (Tag) neu gebaut: `tools/baue_apt_quelle.py` liest
das Steuerfeld direkt aus dem `.deb` (kein dpkg-dev nötig) und schreibt `Packages`,
`Packages.gz` und `Release` mit Größen und Prüfsummen; der Bau schiebt sie in den Zweig
`apt`, den GitHub Pages ausliefert.

**Geprüft, wie apt prüft:** Die Prüfsummen in `Release` stimmen mit den Listen überein, und
das ausgelieferte `.deb` hat genau die Größe und SHA256, die in `Packages` stehen.

Dazu: Das `.deb` wird jetzt mit **gzip** gepackt (`dpkg-deb -Zgzip`). Ohne Angabe nimmt
dpkg-deb seit Ubuntu 22.04 zstd, das ältere Werkzeuge nicht lesen können.

# Text schwärzen Plus 2.10.39

## Was 2.10.39 ändert — die Wortliste füllt den Dialog

Beim Bauen der Beispielbilder für die Website fiel es auf: Die Liste der erkannten Wörter
stand als schmaler Streifen am linken Rand, obwohl daneben Platz war. Ursache: Das Fenster
im Canvas behielt seine Wunschbreite. Jetzt folgt die Liste der Breite der Leinwand —
Kästchen und Wort sind auf einen Blick zu lesen.

Dazu die neuen Beispielbilder der Website (aus der laufenden App aufgenommen):
Suchen im PDF mit Treffern auf mehreren Seiten und die Wortauswahl mit Kästchen.

# Text schwärzen Plus 2.10.38

## Was 2.10.38 ändert — Autor und Lizenz standen nirgends

Julius schickte den Installationsdialog von Ubuntu (Debian-Paket):

```
Unbekannter Autor          Lizenz: Unbekannt
```

Zwei Lücken, beide geschlossen:

- **Es gab keine LICENSE-Datei.** Die MIT-Lizenz steht jetzt im Repository und wandert ins
  Paket. Der Bau hatte sie bisher mit `|| true` **still übersprungen** — dieser Fehler ist
  entfernt, ein fehlendes LICENSE bricht den Bau jetzt ab.
- **Es gab keine AppStream-Angaben.** Name, Kurzbeschreibung, Entwickler und Lizenz liest
  Ubuntu nicht aus dem `.deb`, sondern aus `de.juliusk.textschwaerzen.metainfo.xml`. Die
  Datei liegt jetzt in `tools/appstream/` und wird nach `/usr/share/metainfo/` gepackt;
  der Bau prüft sie mit `appstreamcli validate`.

Die Zeile „Voller Zugriff" bleibt: Ein `.deb` installiert nach `/usr`, das ist systemweit.
Eine Fassung ohne diese Berechtigung wäre ein Flatpak — ein eigener Schritt, kein Fehler.
# Text schwärzen Plus 2.10.37

## Was 2.10.37 ändert — ein Name für alles

Julius sah auf seiner GitHub-Seite: die App heißt **Text schwärzen Plus**, das Repository
hieß noch `text-schwaerzen`. Jetzt heißt beides gleich:

```
github.com/Suilui1/text-schwaerzen-plus
```

Alle 27 Fundstellen im Quelltext zeigen auf den neuen Namen: Update-Prüfung, Info-Texte in
allen acht Sprachen, README. Die alten Adressen leiten weiter (GitHub: 301 auf die
Repository-Nummer), geprüft:
`api.github.com/repos/Suilui1/text-schwaerzen/releases` → nach Weiterleitung **200**.

Gemessen mit der Adresse, die die App selbst benutzt:
`api.github.com/repos/Suilui1/text-schwaerzen-plus/releases` → **2 Veröffentlichungen,
neueste v2.10.36**.

# Text schwärzen Plus 2.10.36

## Was 2.10.36 ändert — „Ja" und „Nein", nicht „Yes" und „No"

Julius schickte das Bildschirmfoto der Update-Rückfrage: in einer deutschen Oberfläche
standen dort **„No"** und **„Yes"**. Ursache: `messagebox` beschriftet seine Knöpfe in der
Sprache des **Systems**, nicht der App — dieselbe Fehlerklasse wie beim Schließen-Dialog.

Jetzt haben **alle** Rückfragen eigene Knöpfe aus dem Sprachkatalog: Ja/Nein (deutsch),
Yes/No (englisch), Oui/Non, Sí/No, Sì/No, Sim/Não, はい/いいえ, 是/否. Betroffen waren drei
Stellen: Update-Prüfung (zwei Wege) und Löschen einer Ergebnisdatei (zwei Wege).

**Riegel:** `tests/pruefe_systemsprache.py` durchsucht alle Quelldateien nach
`messagebox.askyesno/askokcancel/askretrycancel/askquestion` und schlägt an — mit
Gegenprobe, damit die Prüfung nicht selbst blind ist. Gemessen: 0 Funde, und mit einer
absichtlich eingebauten Sünde 1 Fund (`editor.py:815`), danach wieder 0.

# Text schwärzen Plus 2.10.35

## Was 2.10.35 ändert — mehrseitige PDFs

Julius, auf macOS **und** Windows: **„bei mehrseitigem pdf lässt sich nur eine seite
bearbeiten, folgeseiten nicht"**.

Ursache, gemessen auf einem echten System: Beim Blättern blieb die **Auswahl** der vorigen
Seite stehen. `zeichne()` griff damit in die leere Formenliste der neuen Seite und warf
einen `IndexError` — der Zeichenvorgang brach ab, und auf Seite 2 reagierte kein Werkzeug
mehr. **Nicht** die Werkzeuge waren defekt, sondern der Seitenwechsel.

Behoben: Beim Blättern werden Auswahl, Griff und Zugbeginn zurückgesetzt; `zeichne()` prüft
die Auswahl zusätzlich. Geprüft: Marke auf Seite 1, 2 und 3 → `[1, 1, 1]`. Die neue
Prüfung `tests/pruefe_pdf_editor.py` zeichnet jetzt auf jeder Seite — damit fällt ein
Rückfall sofort auf.

# Text schwärzen Plus 2.10.34

## Was 2.10.34 ändert — der Selbsttest maß das Falsche

Julius schickte den Selbsttest der App: **„Verwischen: Kontrast 255 → 255 —
ZEICHEN NOCH LESBAR"**. Zwei Fehler, beide gefunden und behoben:

- **Der Selbsttest rechnete in Pixeln, das Zeichnen in 0…1.** Damit lag der zu
  verwischende Bereich weit außerhalb des Bildes und wurde auf den Rand geschoben — die
  Messung zeigte gar nichts. Julius sah deshalb „255 → 255".
- **Ein Weichzeichner kann den Kontrast großer Schrift nie auf die alte Schwelle (≤ 40)
  drücken.** Nach der Richtigstellung stand dort „255 → 45". Das Verwischen arbeitet also,
  nur das Maß war falsch. Der Selbsttest liest das Ergebnis jetzt mit der **eigenen
  Texterkennung**: findet sie keine Wörter mehr, ist es unleserlich.
  Gemessen auf dem Emulator: **„Kontrast 255 → 45 — in Ordnung (keine Schrift mehr
  erkennbar)"**.
- **Das Verwischen wurde verstärkt**: Radius = doppelte kurze Seite, acht Durchgänge
  (vorher ein Drittel, drei). Am Gerät geprüft.

# Text schwärzen Plus 2.10.33

## Was 2.10.33 ändert — ein Name für das Ergebnis

Julius sah in Androids »Letzte Dateien« Namen wie **»android-probe-geschwaerzt (2)«**.
Die Rechner-Fassungen hängen **»-bearbeitet«** an — auf allen drei Systemen nachgemessen:

```
macOS   → /tmp/suffix-bearbeitet.txt
Ubuntu  → ~/dsh-test/suffix-bearbeitet.txt
Windows → C:\Users\julius\dsh-test\suffix-bearbeitet.txt
```

Android schrieb `$quellName-geschwaerzt.txt` (TextVerarbeitung.kt). Jetzt ebenfalls
»-bearbeitet«; am Gerät bestätigt: neue Datei **`probe33-bearbeitet.txt`**. Die Vorgabe
»Speichern unter…« heißt entsprechend `bearbeitet.txt`. Alte Namen mit »-geschwaerzt«
gelten in der Rechner-Fassung weiter als bearbeitet (Rückwärtsgang).

## Android-Prüfweg

Jede Phase und jede der acht Sprachen startet die App neu. Damit ist der Ausgangspunkt
derselbe. **Offen und ungeprüft** bleiben Stempel, Verwischen, Rückgängig, Verschieben,
Drehen und die Anzeige der acht Sprachen — der bildschirmgesteuerte Ablauf verliert dort
den Zustand. Der richtige Weg ist ein Instrumententest (UIAutomator), nicht das Raten
von Bildpunkten.

# Text schwärzen Plus 2.10.32

## Was 2.10.32 ändert — Umlaute in Android

Julius schickte zwei Bildschirmfotos: **„Text geschwaerzt"**, **„5 Zeilen, 4 geschwaerzt"**,
**„Woerter erkannt"** und **„Gespeichert: content://media/external/downloads/1000000041"**.

- **Die Meldungen standen fest im Code**, nicht in der Sprachtabelle — deshalb fand sie
  keine Übersetzungsprüfung. Jetzt mit echten Umlauten: „geschwärzt", „Wörter",
  „größeres Bild".
- **Der Speicherort wird lesbar angezeigt** („Downloads/a4-bearbeitet.pdf") statt einer
  rohen Inhaltsadresse — die sagt niemandem etwas.
- **Neue Prüfung `RechtschreibungTest`**: sie sucht in der deutschen Tafel und in den
  Quelltexten der Android-Fenster nach Ersatzschreibweisen („schwaerz", „Woerter",
  „groesser"). Bezeichner wie der Werkzeugschlüssel `schwaerzen` bleiben erlaubt — ein
  Text ohne Leerzeichen ist kein Satz. Läuft bei jedem Android-Bau mit.

# Text schwärzen Plus 2.10.31

## Was 2.10.31 ändert

- **Windows: leeres Fenster „tk" und schwarze Zeichenfläche.** Julius' Bildschirmfoto vom
  Windows-Rechner zeigte beides. Ursache: Der Editor erzeugte sein Fenster mit
  `tk.Toplevel()` **ohne Elternfenster**. Tk legt dann ein stilles Wurzelfenster an — auf
  Windows sichtbar als leeres Fenster „tk", und die Zeichenfläche in diesem Fenster blieb
  schwarz. Auf macOS war der Fehler unsichtbar. Jetzt bekommt der Editor ein eigenes,
  unsichtbares Wurzelfenster als Meister; beim Schließen wird es mit entfernt.

# Text schwärzen Plus 2.10.30

## Was 2.10.30 ändert

- **Android: „ÖFFNEN" im Erfolgs-Dialog ging nach außen.** Nach dem Schwärzen öffnete der
  Knopf PDFs in Google Drive und Bilder in der Galerie. Das war der **dritte** Weg neben
  „Letzte Dateien" und „Ergebnisse" — alle drei öffnen jetzt im Programm.
  Im Emulator gemessen: vorher `cmp=com.google.android.apps.photos`/Drive, jetzt
  `cmp=de.juliusk.textschwaerzen/.MarkierActivity`.
- **Android: Titel „Text schwärzen Plus"** (der Kopf zeigte noch den alten Namen).

## In dieser Nacht auf echten Systemen geprüft

- **Ubuntu 26.04 (Laptop)**: alle elf Prüfreihen grün — mit Xvfb ohne sudo aus dem
  Paket entpackt. Dazu Bildweg und Textdatei, Ergebnisse **pixel- bzw. byte-gleich** mit macOS.
- **Windows 10 (Laptop)**: Paket aus dem ZIP gestartet, Bild/Text/PDF geschwärzt,
  Ergebnisse **pixelgleich** mit macOS und Linux.
- **Android (Emulator)**: Editor, neun Farben gemessen, PDF geschwärzt (1 Seite,
  11 Wörter, 4 geschwärzt), Ergebnis im Editor geöffnet.
- **macOS**: Bündel geprüft — und dabei den schwersten Fehler gefunden (2.10.29).

# Text schwärzen Plus 2.10.29

## Der schwerste Fehler dieser Nacht — gefunden, weil ich es auf dem Mac WIRKLICH laufen ließ

**Die Automatik schwärzte auf dem Mac NICHTS.** Das gebaute Bündel 2.10.28 meldete
„nichts Sensibles gefunden" und schrieb ein unverändertes Bild — gemessen: **0 veränderte
Bildpunkte**.

Ursache: Das Bündel setzte `TESSDATA_PREFIX` auf seinen mitgelieferten `tessdata`-Ordner,
in dem nur `deu.traineddata` liegt. Damit fand das **System-Tesseract** seine übrigen
Dateien (eng, Konfigurationen) nicht mehr und brach ab — und die Erkennung gab bei einem
Fehler **still eine leere Liste** zurück. Im Fenster ohne Konsole war davon nichts zu sehen.

Behoben:
- `TESSDATA_PREFIX` wird nur noch gesetzt, wenn ein **mitgeliefertes** Tesseract benutzt wird.
- Scheitert Tesseract, wird der Grund **gemeldet** statt still nichts zu tun.
- Neu: `tools/pruefe_schwaerzung.py` vergleicht Bildpunkte von Quelle und Ergebnis und
  bricht ab, wenn nichts verändert wurde. Am kaputten Bündel gegengeprüft: 0 Punkte →
  Fehler; mit der Behebung: 153.561 Punkte → grün.
- Der Bau prüft das jetzt auf **allen drei** Systemen; Windows wird im Bau **überhaupt
  erst gestartet** (bisher galt es als „gebaut", ohne je gelaufen zu sein).

## Nebenbefund

Der Windows-Prüflauf startete zuerst `dist\*.exe` — dort liegt der mitgelieferte
`tesseract`-Ordner nicht daneben. Jetzt läuft die Prüfung **aus dem Paket**, so wie beim
Nutzer.

# Text schwärzen Plus 2.10.28

## Was 2.10.28 ändert

- **Android: die Liste „Ergebnisse" öffnete fremde Apps.** Sie hatte einen EIGENEN Aufruf,
  den die Korrektur in 2.10.27 nicht erfaßte — im Emulator gemessen: „Öffnen" startete
  Google Photos statt den eigenen Editor. Jetzt öffnet sie im Programm.
- **Android: Titel heißt „Text schwärzen Plus"** in allen acht Sprachen (der Kopf zeigte
  noch den alten Namen).
- **Android: Fehler werden protokolliert** (`adb logcat -s Textschwaerzen`) statt nur
  gemeldet — sonst ist im Fenster ohne Konsole nichts zu sehen.

## Im Emulator gemessen (nicht vermutet)

Neun Farben, je eine Markierung gezogen, Pixel geprüft (Weiß als Untergrund):
rot (255,135,135) · blau (135,135,255) · grün (135,255,135) · olive (255,255,135) ·
braun (255,201,135) · lila (195,135,195) · schwarz (135,135,135).
Hellgrau, grau und weiß sind auf weißem Grund **unsichtbar** — das ist die Eigenart einer
durchscheinenden Markierung, kein Fehler. Der Knopf „Schwärzen" zeichnet absichtlich
immer Schwarz.

# Text schwärzen Plus 2.10.27

## Was 2.10.27 ändert — nach deinen Tests

- **„Ansehen und suchen" öffnete nichts.** Grund: der Aufruf gab nur den Dateinamen
  weiter, nicht den Pfad; die Ansicht suchte ihn im Arbeitsordner, fand nichts und kehrte
  still zurück. Jetzt mit Pfad — und wenn eine Datei fehlt, sagt es die App. Die Prüfung
  deckt jetzt genau diesen Weg ab (Rückruf des Knopfes, nicht nur die Methode).
- **Schließen-Dialog war englisch.** `messagebox` beschriftet seine Knöpfe in der Sprache
  des Systems. Jetzt eigene Knöpfe: „Schließen ohne Speichern" / „Weiterarbeiten".
- **Android: Stilnamen waren halb deutsch** (normal, fett, kursiv …) — jetzt aus der
  Sprachtabelle, acht Sprachen.
- **Android: Griffe sind sichtbar.** Julius: „Verschieben = Finger in die Form, Drehen =
  am runden Griff ziehen, ist nicht sichtbar". Griffe größer (24 statt 16 Punkte) und mit
  hellem Rand, dazu ein grüner Umriß um die gewählte Form — damit auch beim Verwischen
  sichtbar ist, was gewählt ist.
- **Android: „Ergebnisse öffnen" kam als Programmauswahl.** Der Aufruf hatte keine
  Leseerlaubnis für die Datei-Adresse; der Editor scheiterte, der Rückfall öffnete die
  Auswahl. Jetzt mit `FLAG_GRANT_READ_URI_PERMISSION` — und wenn es doch scheitert, sagt
  ein Hinweis, warum.
- **Neue Prüfung für den PDF-Editor** (`tests/pruefe_pdf_editor.py`): drei Seiten,
  Blättern bis zur letzten Seite, Suchen setzt Kästen auf Seite 1 und 3, ein Scan ohne
  Textschicht bleibt leer. Läuft in der Bauprüfung mit — damit ist „suchen findet nichts"
  künftig meßbar statt Vermutung.

# Text schwärzen Plus 2.10.26

## Was 2.10.26 ändert

- **Neuer Name: „Text schwärzen Plus".** Julius vor der Veröffentlichung: »die app sollte
  "Text schwärzen Plus" heissen«. Geändert an allen Stellen: Fenstertitel, Info-Fenster,
  Mac-Bündel (ZIP/DMG/PKG), Windows-EXE und Installer, Linux-Menü und `.deb`, Android-Label.
- **Ablauf-Animation für die Vorschau**: `notizen/bilder/beta1-ablauf.gif` (10 Bilder,
  39 KB), erzeugt aus `zeichne_formen` — demselben Weg, mit dem die App schreibt.

# Text schwärzen 2.10.25

## Was 2.10.25 ändert

- **Der Mac-Name im ZIP ist jetzt richtig kodiert.** Das macOS-`zip` schrieb „Text schwärzen.app"
  als UTF-8-Bytes ohne UTF-8-Kennzeichen; gemessen stand im Paket „Text schw├ñrzen.app".
  Jetzt packt `tools/zip_utf8.py` (dieselbe Lehre wie beim Windows-ZIP).

# Text schwärzen 2.10.24

## Was 2.10.24 ändert

- **Textdateien lassen sich ansehen und durchsuchen.** Julius: „win10 txt weiterhin nur was
  schwärzen, kein betrachten und suchen im text möglich". Im Fenster „Was schwärzen?" steht
  jetzt **„Ansehen und suchen"**: ein eigenes Fenster zeigt die Datei (nur lesbar) mit
  Suchfeld, markiert **jeden** Treffer und zählt ihn. Bearbeitet wird der Text weiterhin
  nicht — die App malt darüber, sie schreibt keinen Text um.
  Geprüft: Inhalt gleich, Feld schreibgeschützt, „muster" → 3 Treffer, „GMBH" → 1
  (Groß-/Kleinschreibung egal), unbekanntes Wort → 0.
- **Knopf „Schließen" im Markier-Editor.** Julius: „ein fenster schliessen knopf ist
  sinnvoll" — bisher schloß nur das Fensterkreuz.
- **Die Mac-App heißt jetzt überall „Text schwärzen.app".** Julius: „mac noch ohne umlaut".
  ZIP und DMG trugen den ASCII-Namen; nur das PKG benannte beim Installieren um. Jetzt wird
  das Bündel nach dem Bau umbenannt, bevor signiert und gepackt wird.

## Android

- **Farbe im Markieren-Fenster.** Julius: „markieren keine farbwahl möglich und farbwahl
  knopf unlogische position". Stil und Farbe stehen jetzt **in einem** Fenster; der
  Farbknopf der Werkzeugleiste ist nach **vorn** gewandert (er gilt für alle Markierungen).

# Text schwärzen 2.10.23

## Was 2.10.23 ändert

- **„Suchen" arbeitet über das ganze Dokument.** Julius: „welchen sinn hat suchen wenn ich
  txt nicht vollständig bearbeiten kann". Das Feld schwärzt jeden Treffer — bisher aber nur
  auf der **angezeigten Seite**; bei einer 38-Seiten-Anleitung war das fast nichts. Jetzt
  wird jede Seite durchsucht, auf jeder Trefferseite ein Kasten gesetzt, und die Meldung
  nennt die Treffer je Seite („12 Treffer geschwärzt (S. 3: 4, S. 17: 8)").
- **Der Bauumfang läßt sich wählen.** Beim Start: `alle | android | windows | macos | linux`.
  Ein neuer Auftrag „Bauumfang festlegen" übersetzt die Auswahl in die Matrix — dieselbe
  Bauart, kein zweiter Weg. Vorgabe bleibt `alle`; mit einem Kennzeichen (Tag) wird immer
  alles gebaut.

# Text schwärzen 2.10.22

## Was 2.10.22 ändert (Android)

- **Die Farbwahl wirkt jetzt.** Zwei Ursachen, beide gemessen: Die Vorschau zeichnete feste
  Farben (gelb/schwarz) und ignorierte die Wahl; und im Ergebnis fehlte der Zweig für
  „kasten" ganz, so daß ein Kasten immer schwarz blieb. Beides behoben.
- **Verwischen ist in der Vorschau sichtbar.** Julius: „verwischen kein effekt bei auswahl
  aber im ergebnis". Die Vorschau kannte das Werkzeug gar nicht. Jetzt wird derselbe
  Weichzeichner wie im Ergebnis auf dem Ausschnitt angewandt.
- **Ergebnisse öffnen im Programm.** „Öffnen" schickte bearbeitete PDFs und Bilder an eine
  fremde App. Jetzt öffnet der eigene Markier-Editor; Textdateien gehen den eigenen Weg.

## Bau

Ein fehlender macOS-Runner macht einen ausdrücklichen Start nicht mehr rot
(`continue-on-error` nur bei `workflow_dispatch`, bei einem Kennzeichen bleibt es streng).

# Text schwärzen 2.10.21

## Was 2.10.21 ändert

- **Sprachvermischung behoben.** Meine Einfügung in `Texte.kt` hatte die Hinweiszeilen
  vertauscht: `de` bekam Italienisch, `it` Deutsch. Julius sah genau das (deutsche Knöpfe,
  italienischer Hinweis). Alle acht Sprachen sind jetzt stimmig.
- **Verwischen auf mehrseitigen PDFs.** Der Bereich wurde stillschweigend übergangen,
  sobald er auch nur ein Pixel über den Seitenrand ragte (Rundung). Jetzt wird er auf die
  Seite zugeschnitten und dann verwischt — kein stiller Ausfall mehr.
- **Farbe für Markierungen wählbar (Android).** Neues Werkzeug „Farbe…": Kasten, Markieren,
  Unter-/Durchstreichen, Linie, Ellipse und Text tragen die gewählte Farbe. Vorher war sie
  je Werkzeug fest (Markieren immer gelb).
- **„(gelb)" und „(schwarz)" sind aus den Namen.** Julius: „knopf markieren gelb ist
  sinnlos, da ich markierungsfarben auswählen kann" — auf dem Rechner wie auf Android.
  Die Farbe kommt aus dem Feld „Farbe".

# Text schwärzen 2.10.20

## Was 2.10.20 ändert (Android)

- **Die Sprachwahl wirkt jetzt im Editor.** Die Beschriftungen der Werkzeugleiste und alle
  Dialoge („Markieren", „Pfeil", „Text", „Stempel") standen fest auf deutsch im Code —
  nach der Wahl von Englisch blieb der Editor deutsch. Jetzt kommen sie aus `Texte`
  (34 neue Schlüssel in allen acht Sprachen), samt der Hinweiszeile unter der Leiste.
- **„Anfassen" ist entfallen.** Julius: „welchen sinn hat anfassen, ich kann doch schon
  elemente anfassen" — richtig. Verschieben (Finger in die Form) und Drehen (Griff am
  Ende) gehen in jedem Werkzeug; das Werkzeug hat nur den Anfang einer Form verzogen.

# Text schwärzen 2.10.19

## Was 2.10.19 ändert

- **Windows: es gibt jetzt einen Installer.** `Text-schwaerzen-windows-setup.exe` (Inno
  Setup): Startmenü-Eintrag, Verknüpfung auf dem Schreibtisch (anwählbar), Deinstallation
  und das Blütenbild. Das war der Punkt „der installer von 2.10.15 hat komfortabel mit
  desktop symbol installiert" — einen Installer gab es nie, nur das ZIP.
- **Markierungen bleiben im Bild.** Unter Windows ließ sich ein Pfeil „weit ausserhalb des
  gewählten Bildes" ziehen; er lag dann im Nichts. Koordinaten werden jetzt auf das Bild
  begrenzt.
- **Linux-Menü zeigt ein Symbol.** Die `.deb`-Menüdatei hatte kein `Icon=`, und es lag kein
  Bild im Paket; beides ist jetzt drin (`/usr/share/pixmaps/text-schwaerzen.png`).
- **PDF-Editor: Suchen/Finden in eigener Reihe.** Julius' Linux-Bild: das Suchfeld war
  eckig und der Knopf „Finden" am Fensterrand abgeschnitten. Jetzt eigenes rundes Feld
  (`RundesFeld`) und eine eigene Zeile.
- **Das Info-Fenster zeigt immer „Text schwärzen".** Die Überschrift kam aus dem
  Textkatalog und hieß auf Spanisch „Ocultar texto" — Fenster, Ordner und Info heißen jetzt
  gleich, in jeder Sprache.

# Text schwärzen 2.10.18

## Was 2.10.18 ändert — drei Punkte aus Julius' Windows-Prüfung

- **„In der App öffnen" öffnete bei Textdateien den Systemeditor (Notepad).** Für `.txt`,
  `.csv`, `.log`, `.md` stand dort `oeffne_extern`. Jetzt läuft der eigene Weg: Textdatei
  schwärzen, Ergebnis daneben ablegen (`textdatei_schwaerzen`).
- **Kein App-Symbol im Fenster und in der Taskleiste.** Unter Windows trug nur die EXE das
  Blütenbild; das Fenster zeigte das Tk-Standardsymbol. Jetzt setzt das Fenster
  `iconphoto` aus dem mitgelieferten `icon.png` — auf allen drei Systemen.
- **Der Name ist jetzt auch unter Windows mit Umlaut:** `Text schwärzen.exe`. Der
  Selbsttest findet die Programmdatei über `Text*.exe`, ist also mit beiden Namen
  zufrieden. Die Ankündigung im ZIP bleibt einzeilig lesbar.

**Geprüft** (neu: `tests/pruefe_oeffnen.py`): Textdatei geht an den eigenen Weg (1×) und
NICHT an den Systemeditor (0×), Bild geht an den Editor, Fenster trägt ein Symbolbild.

# Text schwärzen 2.10.17

## Was 2.10.17 ändert

- **Der helle Rollbalken im Editor ist weg — die App zeichnet ihn selbst.** Gemessen am
  Fensterbild standen dort `#eeebe7`, `#dcdad5` und `#cfcdc8`: das sind die Farben, mit
  denen das ttk-Thema »clam« seine Rollbalken von Haus aus malt (`lightcolor`,
  `darkcolor`). `background` und `troughcolor` im Farbsatz zu setzen half nur halb — die
  Pfeilfelder blieben hell. Jetzt gibt es `gestaltung.Rolllbalken`: dünne Bahn und
  abgerundeter Griff in den Farben des Farbsatzes, ohne Theme.
- Geprüft: im Bild stehen im rechten Streifen **0 helle Punkte**; die Prüfung
  `tests/pruefe_editor_fenster.py` achtet darauf, daß kein System-Balken mehr im Fenster
  liegt und der eigene auf dem Hintergrund des Farbsatzes sitzt.

# Text schwärzen 2.10.16

## Was 2.10.16 ändert — sechs Punkte aus Julius' Prüfung

- **„Text schwärzen" mit Umlaut, und der Name wechselt nicht mehr mit der Sprache.** Das
  Fenster hieß je nach Sprache „Redact text", „Ocultar texto" …; im Ordner stand
  „Text-schwaerzen.app". Jetzt: Fenstertitel und Ordnername **immer „Text schwärzen.app"**
  (das Paket legt ASCII ab und benennt im `postinstall` um). Es gibt nur **eine** App —
  die native Swift-Fassung wird nicht mehr angeboten.
- **„Beim Aussehen fehlt die Automatik":** „Automatisch" ist jetzt der erste Eintrag und
  folgt der Uhrzeit (die Einstellung dafür gab es längst, nur nicht in der Liste).
- **„Der Pfeil ruckelt beim Drehen":** gemessen kostete ein Neuzeichnen 36–50 ms. Jetzt
  wird das verkleinerte Bild zwischengespeichert (25 %: 4,6 ms, 8 %: 0,7 ms) und
  Mausbewegungen werden gebündelt gezeichnet (`after_idle`).
- **„Das Objekt springt in der Größe":** Die Griffe ALLER Formen lagen unter dem Zeiger —
  wer ein Objekt anfassen wollte, traf den Endpunkt eines anderen. Jetzt: erst auswählen,
  dann an den sichtbaren Griffen ziehen (8 Bildschirmpunkte); Verschieben ändert die
  Größe nicht mehr. Die Auswahl bleibt nach dem Loslassen stehen.
- **„Die Werkzeugauswahl ist unübersichtlich":** Der gewählte Werkzeugknopf ist jetzt
  hervorgehoben (hellere Fläche, kräftigerer Rand); ausgeschaltete Felder sind deutlich
  grau (Farbe zur Hälfte mit dem Hintergrund gemischt).
- **„Das zuletzt bearbeitet Fenster bewegt sich mit":** Listenfenster waren `transient` —
  auf macOS folgen sie dem Hauptfenster. Listen hängen jetzt nicht mehr daran.

# Text schwärzen 2.10.15

## Was 2.10.15 ändert

- **Der Sprachwechsel stürzte im Paket ab — jetzt wechselt das Fenster ohne Neustart.**
  Julius: „Neustart gescheitert: [Errno 2] No such file or directory:
  /private/var/folders/…/_MEI…". Ursache: Die Sprachwahl startete das Programm per
  `subprocess.Popen(sys.executable)` neu. Im PyInstaller-Paket (eine Datei) zeigt
  `sys.executable` in den entpackten **temporären Ordner** `_MEI…`, nicht auf die
  Programmdatei. Jetzt wird das Fenster abgeräumt und mit der neuen Sprache neu gebaut:
  kein zweiter Prozeß, kein Pfad-Problem — und die Wahl bleibt gespeichert.
- Die Prüfung `tests/pruefe_sprache.py` schaltet jetzt wirklich um (Französisch → Deutsch)
  und mißt: Titel, Feldinhalt, Beschriftung, gespeicherte Wahl. Angesehen im Fenster:
  Titel „Redact text", „Language English", „Appearance Night", Knopf „Quit".

# Text schwärzen 2.10.14

## Was 2.10.14 ändert

- **Der Pfeil läßt sich wieder drehen — bei jeder Anzeige.** Julius: „pfeil ist nicht mehr
  drehbar." GEMESSEN: Die Trefferfläche der Endpunkte stand fest auf **14 Bildpixel**. Bei
  100 % Anzeige sind das 14 Punkte auf dem Schirm, bei **7 %** nur **0,98**. Der Pfeil ließ
  sich deshalb bei 100 % drehen, bei 25 %, 8 % und 7 % nicht — reiner Zufall der Rundung,
  und Julius arbeitet bei großen Fotos mit 7–8 %. Jetzt gilt die Trefferfläche auf dem
  Schirm (10 Punkte), umgerechnet in Bildpixel (nach oben begrenzt). Dasselbe für das
  Anfassen ganzer Markierungen.
- **Es gibt eine Sprachwahl.** Im **JamMan-Werkzeug** steht sie seit jeher oben rechts im
  Fenster (acht Sprachen, Auswahl gemerkt); im **Textwerkzeug** fehlte sie — auf Android
  kam sie am 29.11. dazu, am Rechner erst jetzt. Die Oberfläche folgte dort nur der
  Systemsprache. Jetzt steht neben „Aussehen" ein Feld **Sprache** mit den acht
  übersetzten Sprachen; die Wahl wird gespeichert und das Programm startet damit neu
  (wie `recreate()` auf Android). Die acht Sprachtnfeln waren längst da — es fehlte nur
  der Weg, sie zu wählen.
- **Zwei neue Prüfungen**, die genau diese Fälle halten: `tests/pruefe_drehen.py` (Drehen
  und Verschieben bei 100 %, 25 %, 8 %, 7 %, Maus absichtlich 3 Punkte neben dem Griff;
  mit dem alten Stand 4 Befunde) und `tests/pruefe_sprache.py` (acht Tafeln gleich
  aufgebaut, gespeicherte Wahl hat Vorrang, Fenster wirklich französisch, Beschriftung
  links vom Feld). Beide laufen in der Bauprüfung mit.

# Text schwärzen 2.10.13

## Was 2.10.13 ändert

- **Die Auswahlfelder sind jetzt gerundet und im Farbsatz.** Bis 2.10.12 standen dort
  Systemfelder (ttk.Combobox): eckig, mit hellem Pfeilkasten und einer WEISSEN Auswahlliste.
  Julius: „keine abgerundeten felder". Jetzt zeichnet `gestaltung.RundeAuswahl` Fläche,
  Wert und Pfeil in den Farben des Farbsatzes — die Liste öffnet sich ebenfalls dunkel.
  Das Feld weiß seinen Zustand: bedienbar = helle Schrift, aus = grau.
- **Kein eckiger Rahmen mehr um den gewählten Knopf.** Im `RunderKnopf` lag für den Fokus
  ein `create_line` über die vier Ecken der Fläche — um einen RUNDEN Knopf. Bei Retina sah
  das aus wie ein kaputter Knopf (Julius' Bild: „Pfeil" mit hellem Kasten). Jetzt zeigt der
  Fokus nur einen kräftigeren Rahmen; die runde Form bleibt.
- **Zwei Prüfungen mitgezogen**, damit sie nicht stillschweigend nichts mehr messen:
  `tests/pruefe_editor_fenster.py` mißt die GEZEICHNETEN Felder (Fläche vorhanden, Schrift
  in Farbsatz bzw. Grau, Umschalten je Werkzeug) und daß bei Fokus keine Linie auf dem
  Knopf liegt; `werkzeuge/pruefe_rechner_fassung.py` findet gezeichnete Felder statt nur
  ttk.Combobox. Gegenprobe mit dem alten Stand: 6 Befunde, darunter „1 Linien" im Fokus.

# Text schwärzen 2.10.12

## Was 2.10.12 ändert

- **Das Blütenbild ist jetzt auch auf Mac und Windows im Programm.** Bis 2.10.11 trugen
  beide Pakete PyInstallers Standardbild (das gelbe „P") — keine eigene Bilddatei, nie eine.
  Julius: „das symbol war in allen alpha versionen vorhanden" — auf **Android** und in der
  **nativen Mac-App** stimmt das seit jeher; die Windows- und die Rechner-Fassung hatten
  es nie. Nachgesehen am 30.11.2026 auf dem Stick: das Symbol in der Tk-App ist in
  `alpha20` **byte-gleich** dem von 2.10.11 — also derselbe Standard, nicht verloren.
- **Jetzt eine Quelle für alle drei Systeme:** `vorlage/icon.icns` (macOS),
  `vorlage/icon.ico` (Windows), `vorlage/icon.png` (Linux), alle aus dem 1024er Bild der
  nativen App erzeugt. PyInstaller bekommt `--icon`; damit steckt das Bild im Bündel
  (Finder/Dock) und in der Windows-EXE.
- Die Bündelkennung der Tk-Fassung bleibt `de.julius-k.text-schwaerzen-rechner` (aus 2.10.11):
  Darum kann der Installer sie nicht mehr an die Stelle der nativen App legen.

# Text schwärzen 2.10.11

## Was 2.10.11 ändert

- **Der Installer hat die native Mac-App ersetzt.** Beide Apps trugen dieselbe
  Bündelkennung `de.julius-k.text-schwaerzen`. Der Installer sieht daran „das ist dieselbe
  App" und installiert an die STELLE der schon vorhandenen — also in
  `/Applications/Text schwärzen.app` (der Name der nativen App) statt in
  `Text-schwaerzen.app`. Ergebnis bei Julius: die native App war weg, und an ihrem Platz
  lag die Tk-Fassung; ihr Symbol war deshalb verschwunden. Gemessen am 30.11.2026:
  in `Text schwärzen.app` stand Fassung 2.10.10 mit der Programmdatei `Text-schwaerzen`.
- **Jetzt eine eigene Kennung:** `de.julius-k.text-schwaerzen-rechner` — im Bündel und im
  PKG. Damit sind es für den Installer zwei verschiedene Apps, und der Name bleibt der Name.
- **Riegel im Paket:** Das `postinstall` löscht am Zielort nur noch, wenn dort dieselbe
  Kennung liegt. Gehört der Ordner einer anderen App, bricht die Installation mit einer
  Meldung ab, statt zu löschen. (Der alte Weg hat bei 2.10.7 schon einmal eine App gelöscht.)

# Text schwärzen 2.10.10

## Was 2.10.10 ändert

- **Im Editor fehlten drei Bedienelemente — sie waren nicht zu sehen, nicht nur blaß.**
  Die zweite Knopfreihe brauchte **1422 Pixel**, das Fenster ist aber **1100 Pixel** breit.
  Was nicht mehr hineinpaßte, drückte das Fenster auf 0 × 1 Pixel zusammen: das
  **Dicke-Feld** (2 · 4 · 8 · 12 · 20), die Beschriftung **„Anzeige"**, der Zoomwert und der
  Knopf **„Einpassen"**. Gefunden am 30.11.2026 beim Vorbereiten von Julius' Test
  („2.10.9 · Editor, Felder") — gemessen, nicht vermutet.
- **Jetzt zwei getrennte Reihen:** Verwisch-Stil, Schriftgröße, Stempel stehen oben;
  Pfeil-Stil, Farbe, Dicke, Anzeige und „Einpassen" darunter. Keine Beschriftung kann mehr
  verschwinden, auch nicht auf einem 1366-Pixel-Laptop.
- **Die Prüfung sieht es künftig.** `tests/pruefe_editor_fenster.py` maß bisher nur das
  Fenster gegen den Bildschirm — deshalb meldete sie 19 × „ok", während die Felder fehlten.
  Sie mißt jetzt jede Knopfreihe gegen die Fensterbreite und meldet jedes Element, das auf
  1 Pixel zusammengedrückt wurde. Gegenprobe gemacht: mit dem alten Stand meldet sie
  »Leiste 2 paßt in die Fensterbreite (1422 von 1100 px)« und »4 zusammengedrückt«.

## Was 2.10.9 ändert

- **Das PKG faßt die native Mac-App nicht mehr an.** 2.10.7/2.10.8 installierten die
  Tk-Fassung als „Text schwärzen.app" — also unter dem Namen der nativen Swift-App, die
  dabei gelöscht wurde. Jetzt heißt die Tk-App im Paket und danach **„Text-schwaerzen.app"**;
  umbenannt oder gelöscht wird nichts mehr.

## Was 2.10.8 ändert

- **Auswahlfelder im Editor waren unsichtbar.** Im Zustand »readonly« zeichnete das
  System-Thema einen HELLEN Hintergrund (#dcdad5), während die Schrift hell blieb —
  Pfeil-Stil, Farbe, Dicke und Anzeige wirkten abgeschaltet. Gemeldet von Julius:
  „optionen für pfeil nicht aktiv". Jetzt tragen die Felder in jedem Zustand die
  Farben des Farbsatzes. Die Prüfung mißt es (Feldfläche und Feldschrift je Zustand).

## Zum Paket

- **`Text-schwaerzen-macos.dmg`** — öffnen, App in den Programme-Ordner ziehen, fertig.
- **`Text-schwaerzen-macos.pkg`** — Doppelklick, installiert nach „Programme".
- **Ad-hoc-Signatur** der App (`codesign --sign -`), damit Gatekeeper nicht in jedem Fall
  blockt. Eine **echte** Signatur und die Notarisierung bei Apple brauchen das
  Entwicklerkonto (99 € im Jahr). Ohne sie kann macOS beim ersten Start „unbekannter
  Entwickler" melden; dann hilft Rechtsklick → „Öffnen" oder Systemeinstellungen →
  Datenschutz & Sicherheit → „Dennoch öffnen".
