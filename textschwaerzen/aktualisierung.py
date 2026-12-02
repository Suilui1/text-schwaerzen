"""Neue Fassung holen und ablegen — ohne die laufende App anzufassen.

Julius' Wahl am 29.11.2026: „4b" — die App lädt das neue Paket herunter und legt es in einen
Ordner; getauscht wird von Hand. Das ist bewußt so:

  · Auf Windows läuft die Datei, die ersetzt werden müßte (Hilfsprogramm nötig).
  · Auf dem Mac zerstört ein Ersetzen die Signatur; macOS blockt die App danach.
  · Ein Selbst-Ersetzen („4c") wäre mehr Risiko als Nutzen.

Die Bausteine hier sind absichtlich ohne Fenster und ohne Netz-Abfrage im Test prüfbar:
`entpacke()`, `passt_zur_plattform()` und `ziel_ordner()`.
"""
from __future__ import annotations

import os
import platform
import shutil
import tarfile
import tempfile
import zipfile
from pathlib import Path

SEITE = "https://github.com/Suilui1/text-schwaerzen-plus/releases"


def plattform() -> str:
    """windows · macos · linux — die Namen, die auch in den Dateinamen vorkommen."""
    system = platform.system().lower()
    if system.startswith("win"):
        return "windows"
    if system == "darwin":
        return "macos"
    return "linux"


def passt_zur_plattform(name: str, hier: str | None = None) -> bool:
    """Gehört diese Datei zu dieser Plattform? (z. B. Text-schwaerzen-windows.zip)"""
    hier = hier or plattform()
    klein = name.lower()
    if "alle-systeme" in klein:
        return False
    if hier == "windows":
        return "windows" in klein and klein.endswith(".zip")
    if hier == "macos":
        return "macos" in klein and klein.endswith(".zip")
    if hier == "linux":
        return "linux" in klein and (klein.endswith(".tar.gz") or klein.endswith(".deb"))
    return False


def ziel_ordner(fassung: str) -> Path:
    """Wohin das entpackte Paket kommt: Downloads, sonst der eigene Benutzerordner."""
    name = "Text-schwaerzen-%s" % fassung
    kandidaten = [Path.home() / "Downloads", Path.home() / "Desktop", Path.home()]
    for kandidat in kandidaten:
        if kandidat.is_dir() and os.access(kandidat, os.W_OK):
            return kandidat / name
    return Path(tempfile.gettempdir()) / name


def entpacke(datei: Path, ziel: Path) -> Path:
    """Entpackt ZIP oder TAR.GZ nach `ziel` und gibt den Ordner zurück.

    Schutz: Einträge mit ".." oder absolute Pfade werden übersprungen — ein Paket darf nicht
    außerhalb des Zielordners schreiben.
    """
    datei = Path(datei)
    ziel = Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    if zipfile.is_zipfile(datei):
        with zipfile.ZipFile(datei) as archiv:
            for eintrag in archiv.infolist():
                name = eintrag.filename
                if name.startswith("/") or ".." in Path(name).parts:
                    continue
                archiv.extract(eintrag, ziel)
    elif tarfile.is_tarfile(datei):
        with tarfile.open(datei) as archiv:
            for eintrag in archiv.getmembers():
                if eintrag.name.startswith("/") or ".." in Path(eintrag.name).parts:
                    continue
                if eintrag.issym() or eintrag.islnk():
                    continue
                archiv.extract(eintrag, ziel, filter="data")
    else:
        raise ValueError("Unbekanntes Paket: %s" % datei.name)
    return ziel


def lade(url: str, ziel: Path, fortschritt=None) -> Path:
    """Lädt eine Datei mit Fortschrittsmeldung (0…1) herunter."""
    import urllib.request

    ziel = Path(ziel)
    ziel.parent.mkdir(parents=True, exist_ok=True)
    anfrage = urllib.request.Request(url, headers={"User-Agent": "text-schwaerzen"})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        gesamt = int(antwort.headers.get("Content-Length") or 0)
        gelesen = 0
        with open(ziel, "wb") as datei:
            while True:
                stueck = antwort.read(65536)
                if not stueck:
                    break
                datei.write(stueck)
                gelesen += len(stueck)
                if fortschritt and gesamt:
                    fortschritt(min(1.0, gelesen / gesamt))
    return ziel


def ordner_zeigen(pfad: Path) -> None:
    """Öffnet den Ordner im Dateimanager des Systems."""
    import subprocess
    import sys

    pfad = Path(pfad)
    if sys.platform.startswith("win"):
        os.startfile(str(pfad))          # type: ignore[attr-defined]
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(pfad)])
    else:
        subprocess.Popen(["xdg-open", str(pfad)])


def finde_installer(assets: list[dict], hier: str | None = None) -> dict | None:
    """Die Datei, mit der sich das Programm AKTUALISIEREN läßt (nicht nur entpacken).

    Anlaß 2.12.2026 (Julius: »autoupdate möglich«): Bisher lud die App ein ZIP und zeigte
    danach den Ordner — der Nutzer mußte selbst ersetzen. Jetzt:
      Windows → der Installer (.exe), der sich still über die alte Fassung legt
      macOS   → die DMG, die im Finder geöffnet wird (Ziehen in »Programme«)
      Linux   → das tar.gz (wird entpackt; ein .deb bräuchte sudo)
    """
    hier = hier or plattform()
    for a in assets:
        name = (a.get("name") or "").lower()
        if "alle-systeme" in name:
            continue
        if hier == "windows" and name.endswith("-setup.exe"):
            return a
        if hier == "macos" and name.endswith(".dmg"):
            return a
        if hier == "linux" and name.endswith(".tar.gz"):
            return a
    return finde_archiv(assets, hier)


def installiere(datei: Path, ziel: Path) -> tuple[bool, str]:
    """Die geladene Datei in Gang bringen — je nach System.

    Rückgabe: (erfolg, meldung). Bei Windows startet der Installer; das Programm sollte sich
    danach beenden, weil seine Dateien ersetzt werden.
    """
    import subprocess
    name = datei.name.lower()
    if name.endswith("-setup.exe"):
        subprocess.Popen([str(datei), "/SILENT", "/SUPPRESSMSGBOXES", "/NORESTART",
                          "/CLOSEAPPLICATIONS"])
        return True, "installer"
    if name.endswith(".dmg"):
        subprocess.Popen(["open", str(datei)])
        return True, "finder"
    if name.endswith(".tar.gz"):
        entpacke(datei, ziel)
        return True, "entpackt"
    return False, "unbekannt"


def finde_archiv(assets: list[dict], hier: str | None = None) -> dict | None:
    """Wählt aus den Dateien einer Veröffentlichung die passende für dieses System."""
    passend = [a for a in assets if passt_zur_plattform(a.get("name", ""), hier)]
    if not passend:
        return None
    # Bei Linux zuerst das tar.gz (das .deb ist ein Quellpaket für Paketverwaltungen).
    if (hier or plattform()) == "linux":
        for a in passend:
            if a["name"].endswith(".tar.gz"):
                return a
    return passend[0]
