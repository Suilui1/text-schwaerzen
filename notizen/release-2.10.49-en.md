# Text schwärzen Plus 2.10.49

## The image survives rotation

Julius: **"the Android tool loses the image when rotating to landscape, with the message
'image could not be loaded'"**.

Found cause: the editor received the bitmap **only through a static field**
(`MarkierActivity.uebergebenesBild`) and **no file path**. On rotation Android recreates the
activity; the field is empty, there is nothing to reload — and the editor closes with that
message. Reloading worked because a bitmap was handed over again.

Fixed: the caller now also writes the image to a **file** (`editor-quelle.png` in the cache)
and passes the path. Opening stays fast (bitmap directly); after rotation — and even after
process death — the editor loads from the file.

**Two device tests** (both green, with a small 175 × 154 image like his):

- `drehenBehaeltDasBild` — landscape and back: the editor stays open, no message.
- `drehenOhneDateiZeigtDenFehler` — counter-check on the **old** route: the editor is closed
  after rotation. The reported bug is reproduced.
