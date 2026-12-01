# Text schwärzen Plus 2.10.35

## Behoben: mehrseitige PDFs

Julius, auf macOS **und** Windows: **„bei mehrseitigem pdf lässt sich nur eine seite
bearbeiten, folgeseiten nicht"**.

Ursache, auf einem echten System gemessen: Beim Blättern blieb die **Auswahl** der vorigen
Seite stehen. `zeichne()` griff damit in die leere Formenliste der neuen Seite und warf
einen `IndexError` — der Zeichenvorgang brach ab, auf Seite 2 reagierte kein Werkzeug mehr.
Nicht die Werkzeuge waren defekt, sondern der Seitenwechsel.

Behoben: Beim Blättern werden Auswahl, Griff und Zugbeginn zurückgesetzt; `zeichne()` prüft
die Auswahl zusätzlich. Geprüft: Marke auf Seite 1, 2 und 3 → `[1, 1, 1]`. Die Prüfung
`tests/pruefe_pdf_editor.py` zeichnet jetzt auf jeder Seite.
