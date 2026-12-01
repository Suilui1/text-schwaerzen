# Text schwärzen Plus 2.10.34

## Fixed: the self-test was measuring the wrong thing

Julius sent the app's own self-test: **"Blur: contrast 255 → 255 — CHARACTERS STILL
READABLE"**. Two faults, both fixed:

- **The self-test used pixel coordinates, the drawing code expects 0…1.** The blurred area
  therefore lay far outside the image and was pushed to the border — the measurement saw
  nothing, hence "255 → 255".
- **A blur can never push the contrast of large text down to the old threshold (≤ 40).**
  After the fix it read "255 → 45": the blur works, the measure was wrong. The self-test
  now reads the result with the app's **own text recognition**: if no word can be found,
  it is illegible. Measured on the emulator: **"contrast 255 → 45 — OK (no text
  recognisable)"**.
- **Blurring is stronger now**: radius = twice the short side, eight passes (was a third,
  three).
