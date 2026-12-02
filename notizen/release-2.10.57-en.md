# Text schwärzen Plus 2.10.57

## The Linux build now starts on older machines as well

The bundled Linux program crashed immediately on machines with older processors
(“illegal instruction”). It was measured on a 2012 Intel i5 — the machine where it showed up.
The `.deb`, which uses the system's Python, worked there all along.

**Fixed:** the Linux program is now built with the distribution's Python instead of a build
that requires newer processor instructions. It therefore also runs on machines without AVX2.

Only the **Linux program** was affected (`Text-schwaerzen-Plus-linux.tar.gz`). Windows, macOS
and Android are unchanged.
