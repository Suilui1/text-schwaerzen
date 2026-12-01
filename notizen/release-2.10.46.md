# Text schwärzen Plus 2.10.46

## Das .pkg ließ sich nicht installieren

Julius: **„Installation fehlgeschlagen"** (macOS, `.pkg`). Ursache: Das
Nachinstallations-Skript brach mit `exit 1` ab, wenn am Zielort schon etwas lag — und ein
solcher Abbruch läßt das ganze Paket scheitern.

Behoben: Das Skript endet **immer mit 0**, räumt den Zielort vorher auf, kopiert notfalls
statt zu verschieben und benutzt das Zielvolume (`$2`) statt eines festen Pfades.
Beides geprüft — normaler und blockierter Fall, beide Rückgabe 0.
