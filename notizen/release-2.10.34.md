# Text schwärzen Plus 2.10.34

## Behoben: der Selbsttest maß das Falsche

Julius schickte den Selbsttest der App: **„Verwischen: Kontrast 255 → 255 — ZEICHEN NOCH
LESBAR"**. Zwei Fehler, beide gefunden und behoben:

- **Der Selbsttest rechnete in Pixeln, das Zeichnen in 0…1.** Der Bereich lag damit weit
  außerhalb des Bildes — die Messung zeigte nichts (daher „255 → 255").
- **Ein Weichzeichner kann den Kontrast großer Schrift nie auf die alte Schwelle (≤ 40)
  drücken.** Nach der Richtigstellung stand dort „255 → 45": das Verwischen arbeitet, nur
  das Maß war falsch. Der Selbsttest liest das Ergebnis jetzt mit der **eigenen
  Texterkennung**. Gemessen: **„in Ordnung (keine Schrift mehr erkennbar)"**.
- **Das Verwischen wurde verstärkt** (Radius doppelte kurze Seite, acht Durchgänge).
