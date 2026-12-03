# Text schwärzen Plus 2.10.63

## The build now checks what it really uploaded

New in this version is only the checking itself — nothing changes in the program.

- The **finished** Linux package starts in containers of Ubuntu 22.04 and Debian 12 and has to
  redact for real.
- The **macOS app** is started in the build (previously never).
- **Every file of the release** is fetched after the upload (HTTP 200, plausible size), and the
  same for the three Homebrew entries. If one does not answer, the build fails.

These three checks found two real defects while being built: a Linux package that only ran
from Ubuntu 24.04, and a check that ran before the upload and therefore saw only one file.
