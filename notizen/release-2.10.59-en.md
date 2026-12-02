# Text schwärzen Plus 2.10.59

## Two things: Linux on older machines, and a line that was cut off

**The Linux program** (`Text-schwaerzen-Plus-linux.tar.gz`) did not start on machines with
older processors — it aborted at once with “illegal instruction”, measured on a 2012 Intel i5.
Cause: built on a build system whose program library requires newer processor instructions.
The Linux build now runs on an older build system using the distribution's Python. The `.deb`
was never affected.

**The status line in the marking window** was a single line and got cut off on the right:
German lost “änderbar)”, Japanese lost “ます）”. It may now use two lines — checked in eight
languages.

Everything else stays: on-device recognition, redaction in images and PDFs, no network, no
permissions.
