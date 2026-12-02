# Text schwärzen Plus 2.10.56

## What is new

The toolbar now shows **tools only**: Redact · Mark · Arrow · Text · Stamp.

The **Colour** button is gone from the toolbar. It did not draw anything, so it raised the
question of what it was for — a setting sitting in a row of tools.

The colour now lives **where it takes effect**: in the **Mark** window, together with the
style, in one place. The status line names both:

```
Tool: Highlight · colour #FF0000 (changeable in this window)
```

Also, after feedback:

- The colour is applied only after **OK**. Before, it took effect as soon as a swatch was
  tapped, and *Cancel* did not revert it.
- Tapping the colour button lost the active tool — drawing did nothing afterwards. Fixed.
- **Redaction always stays black**, whatever colour is chosen. That is intentional.
