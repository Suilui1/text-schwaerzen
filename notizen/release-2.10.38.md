# Text schwärzen Plus 2.10.38

## Behoben: Autor und Lizenz standen nirgends

Julius schickte den Installationsdialog von Ubuntu: **„Unbekannter Autor"**, **„Lizenz:
Unbekannt"**. Zwei Lücken, beide geschlossen: die **MIT-Lizenz** liegt jetzt im Repository
und im Paket (der Bau übersprang sie vorher still mit `|| true`), und die
**AppStream-Angaben** (`tools/appstream/de.juliusk.textschwaerzen.metainfo.xml`) werden
nach `/usr/share/metainfo/` gepackt und mit `appstreamcli validate` geprüft.

„Voller Zugriff" bleibt: ein `.deb` installiert nach `/usr`, das ist systemweit. Ohne diese
Berechtigung wäre es ein Flatpak — ein eigener Schritt, kein Fehler.
