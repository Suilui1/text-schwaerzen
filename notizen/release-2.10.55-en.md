# Text schwärzen Plus 2.10.55

## What changes

Nothing in the program itself — only in the macOS installer package.

**Anyone using the `.pkg` will notice one difference:** after installation the app belongs to
the logged-in user instead of `root`. Later versions can therefore be replaced and updated
without a password.

The cause was a bug in the package's post-install script: it was supposed to hand over
ownership, but the command was evaluated while **building** instead of while installing — and
failed there.

Users of the **DMG** were never affected: dragging the app makes it yours anyway.
