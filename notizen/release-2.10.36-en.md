# Text schwärzen Plus 2.10.36

## Fixed: "Ja"/"Nein" instead of "Yes"/"No"

Julius sent a screenshot of the update prompt: a German interface showed **"No"** and
**"Yes"**. Cause: `messagebox` labels its buttons in the **system** language, not the app's —
the same class of fault as the close dialog.

All yes/no prompts now use their own buttons from the language catalogue: Ja/Nein, Yes/No,
Oui/Non, Sí/No, Sì/No, Sim/Não, はい/いいえ, 是/否. Three call sites were affected: update
check (two paths) and deleting a result file (two paths).

**Guard:** `tests/pruefe_systemsprache.py` scans every source file for
`messagebox.askyesno/askokcancel/askretrycancel/askquestion` and fails — with a
counter-check so the test itself is not blind. Measured: 0 findings; with a deliberate sin
1 finding, then 0 again.
