# Text schwärzen Plus 2.10.44

## The blur is now visible in the preview

Julius: **"here again the blur selection is not visible"** (Android, a photo taken in a car).
Measured cause: the blur ran at **full image resolution** — on a 4000 × 3000 photo with the
radius of twice the short side, seven times. That took **seconds**; meanwhile the window
only showed the green selection outline, without any effect.

It now works on at most **640 pixels** of working width and is scaled back up — same effect,
affordable time. **Measured on a 4000 × 3000 photo: contrast 255 → 0 in 135 ms** (new device
test `VerwischZeit`).

Already in 2.10.42: preview and result share **one** function. Measured on page 2 and 3 of
Julius' scanned manual: contrast **255 → 0**.
