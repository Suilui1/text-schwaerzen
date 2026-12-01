# Text schwärzen Plus 2.10.45

## The blur now sits where the frame is

Julius (Android 2.10.44): **"I only see the blur selection frame, not the blur as a
preview"** and **"when moving the arrow there is always a green frame"**.

**1. The blur was in the wrong place.** Measured cause: the preview handed the blur
**display coordinates** (the image is shown scaled) while it cropped from the **full
bitmap**. On a 4000 × 3000 photo the effect landed far from the mark — often on blank
paper, hence invisible.

Now the function takes **bitmap coordinates** plus a **target rect**: it crops at the mark
and draws at the display position. Before/after in the screenshot: the grey block now sits
exactly over the text lines.

**2. The green frame only appears for the blur.** It was introduced because with a blur you
cannot see where the shape is. For arrow, text and stamp the shape itself is visible — there
it was in the way.
