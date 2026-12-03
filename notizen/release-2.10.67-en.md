# Text schwärzen Plus 2.10.67

## The device tests in the build were invisible — now they count

For at least four releases an Android test **failed** in the build without anybody noticing:
the step was allowed to fail so that a non-starting emulator would not turn the build red. That
also hid a real failure.

**Found and fixed:**

- The test **“preview hits the mark”** had been failing since at least 2.10.50. The cause was
  the **test itself**: it passed the rectangle of the whole image instead of the mark's. The app
  computes it correctly; the test now does the same.
- The toolbar test expected “Colour” in the toolbar. Since the colour choice lives in the
  marking dialog, it belongs there — the test now checks both: the six toolbar tools and the
  colour row in the dialog.
- The build now evaluates the test report: **no report** (emulator did not start) = warning
  only, **report with failures** = build error.

Nothing changes in the program itself.

## How this release was checked

- **18 unit tests** check the rules and helpers of the program.
- **Android:** 11 device tests on a real emulator, 78 dialog checks, 761 interface texts in eight languages.
- **Linux:** the finished package starts in Ubuntu 22.04 and Debian 12 and has to work for real.
- **macOS and Windows:** the finished package is started and has to change pixels.
- **Every download file** is fetched after the upload; if one does not answer, the release is not published.
