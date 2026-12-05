# Text schwärzen Plus 2.10.73

## Undo and Clear work reliably again

After removing one marking, the remaining markings disappeared **from the screen** while
staying in the document — saving then produced a different result than what was visible.
Screen and file now agree again.

## A missing file is reported clearly

Running the command line with a file that does not exist used to end with an internal error
report (Linux) or with a dialog waiting for a click (Windows). It now prints one line:

    Fehler: Datei nicht gefunden: /path/to/file

and exits with code 2, so it can be used from scripts without anyone dismissing a dialog.

## Unchanged

Text recognition (Apple Vision on macOS, Tesseract on Windows and Linux), the »Schwärzen«
tool with fixed black fill, the self-test (button and `--selbsttest`), and the signed Ubuntu
package source (`apt update && apt upgrade`).

## Not verified

- Android: emulator only, not on a physical device.
- The Intel MacBook will be updated once it is online.
