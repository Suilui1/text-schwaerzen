# Text schwärzen Plus 2.10.42

## Blur really works now, and the Info text is complete

Two reports from Julius, both measured:

**1. "blurring of multi-page PDFs is still not visible" (Android).** Two causes:
- The preview used a **third** of the short side and two passes, the result used **twice**
  the short side, seven passes and blocking. Whoever drew saw almost nothing — and took
  the tool for useless.
- Now there is **one** function (`Formen.verwischenZeichnen`) shared by preview and result.
  Measured on a PDF page 2000 pixels wide: **contrast 255 → 0** — the text is gone.
  New device test: `verwischenAufPdfSeite`.

**2. "there is more" — the Info dialog was cut off.** The text field was fixed at 18 lines
with **no scrollbar**; everything below was unreachable. It is now as tall as the text (at
most 28 lines) and has a scrollbar.

On the desktop the blur strength was fixed at 12 pixels — strong in the scaled preview, weak
in the saved PDF. It now follows the size of the area (half the short side). Measured:
**contrast 255 → 13**.
