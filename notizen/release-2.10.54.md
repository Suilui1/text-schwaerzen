# Text schwärzen Plus 2.10.54

## Die App gehört nach der Installation DIR, nicht root

Julius: **»warum ist die app in root gelandet«** — berechtigte Frage.

**Ursache:** Das macOS-Installationsprogramm läuft als **root**. Wer die App über das **.pkg**
installiert, bekommt sie deshalb als `root:wheel` — und kann sie danach nur noch mit Paßwort
ersetzen. Wer sie aus der **DMG zieht**, bekommt sie als Eigentümer.

Belegt auf demselben Rechner:

| App | Rechte | Weg |
|---|---|---|
| Text schwärzen Plus | `root:wheel` | über das .pkg |
| JamMan Card Tool | `h.a.j.krause:admin` | aus der DMG gezogen |

**Behoben:** Das Nachbereitungsskript des Pakets gibt der App jetzt den Besitz des
angemeldeten Nutzers (`stat -f%Su /dev/console` und `chown -R`). Ab dieser Fassung gehört die
App nach einer .pkg-Installation dir, und Aktualisieren braucht kein Paßwort mehr.

Derselbe Fehler steckte im JamMan-Paket; dort ist er ebenfalls behoben und wirkt mit dessen
nächster Fassung.
