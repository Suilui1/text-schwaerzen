# Text schwärzen Plus 2.10.54

## Die App gehört nach der Installation dir, nicht root

Das macOS-Installationsprogramm läuft als **root**. Wer die App über das **.pkg** installiert,
bekam sie deshalb als `root:wheel` — und konnte sie danach nur mit Paßwort ersetzen. Wer sie
aus der **DMG zieht**, bekam sie als Eigentümer.

**Behoben:** Das Nachbereitungsskript des Pakets gibt der App jetzt den Besitz des
angemeldeten Nutzers. Ab dieser Fassung gehört sie nach einer .pkg-Installation dir, und
Aktualisieren braucht kein Paßwort mehr.
