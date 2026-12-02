# Text schwärzen Plus 2.10.62

## The Linux program now runs from Ubuntu 22.04 and Debian 12

The smoke test in the build found it before it reached you:

```
Failed to load Python shared library 'libpython3.12.so.1.0':
libm.so.6: version `GLIBC_2.38' not found
```

The package had been built on a very new build system and therefore required **glibc 2.38**
(Ubuntu 24.04). On Ubuntu 22.04 and Debian 12 it did not start.

**Fixed:** the Linux build runs on Ubuntu 22.04 with the distribution's Python. Checked in
containers of both distributions: 153 561 pixels redacted, identical in both.

## The build now checks what it ships

- The **finished** Linux package starts in containers of older distributions and has to redact.
- The **macOS app** is started in the build (previously never).
- **Every download address** of the release and of the Homebrew entries is fetched; if one does
  not answer 200, the build fails. (On the first run the check itself was faulty — it asked for
  a field that does not exist. Fixed.)

Nothing changes in the program itself.
