# Text schwärzen Plus 2.10.58

## The Linux program runs on older machines again

The bundled Linux program (`Text-schwaerzen-Plus-linux.tar.gz`) did not start on machines with
older processors: it aborted at once with “illegal instruction”. This was measured on a 2012
Intel i5 — the machine where it showed up. The `.deb` with the Python sources worked there all
along.

**Cause:** the program was built on a build system with a newer Python, and its program library
requires processor instructions that only newer machines provide.

**Fixed:** the Linux build now runs on an older build system using the distribution's Python.
The program therefore starts on machines without those instructions.

Only the **Linux program** was affected. Windows, macOS and Android are unchanged.
