# Text schwärzen Plus 2.10.60

## The build now checks what it ships

Two failures of the last days would not have reached you:

- The Linux program did not start on older machines (“illegal instruction”). The check in the
  build ran on the **same** machine that built the package — where it worked. Now the
  **finished** package also starts in containers of older distributions (Ubuntu 22.04,
  Debian 12) and has to redact for real.
- The macOS package was **never started** in the build. Now it runs there and has to change
  pixels.
- The Homebrew entry once pointed at a deleted release; `brew install` hit a 404. Now the build
  fetches **every** download address of the release and of the casks and fails if one does not
  answer 200.

Nothing changes in the program itself.
