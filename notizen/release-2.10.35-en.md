# Text schwärzen Plus 2.10.35

## Fixed: multi-page PDFs

Julius, on macOS **and** Windows: **"with a multi-page PDF only one page can be edited,
the following pages cannot"**.

Cause, measured on a real system: when paging, the **selection** from the previous page was
kept. `zeichne()` then indexed into the new page's empty list of marks and raised an
`IndexError` — drawing aborted, and on page 2 no tool reacted any more. The tools were not
broken; the page switch was.

Fixed: paging resets selection, handle and drag start; `zeichne()` additionally checks the
selection. Verified: a mark on page 1, 2 and 3 → `[1, 1, 1]`. The new check in
`tests/pruefe_pdf_editor.py` draws on every page, so a regression shows up at once.
