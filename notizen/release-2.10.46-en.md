# Text schwärzen Plus 2.10.46

## The .pkg would not install

Julius sent the failure: **"An error occurred during installation. Installation failed."**
(macOS, `.pkg`).

Cause: the package's postinstall script renamed the app (ASCII name → "Text schwärzen
Plus.app") and **aborted with `exit 1`** when something already sat at the destination or the
rename did not go through. Such an abort fails the whole package — macOS then only shows
"Installation failed", without a reason.

Fixed:
- The script **always exits 0**. A failed rename must not fail an installation; in the worst
  case the app sits under its ASCII name.
- Anything at the destination is removed first, and if `mv` fails it copies instead.
- It uses the **target volume** (`$2`) instead of a hard-coded `/Applications`.
- Both cases verified: normal → renamed; blocked destination → still renamed, exit 0.
