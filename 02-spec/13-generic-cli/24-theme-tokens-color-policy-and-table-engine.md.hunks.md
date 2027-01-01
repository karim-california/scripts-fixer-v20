# AI Merge Hunk Packet: `24-theme-tokens-color-policy-and-table-engine.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ - **WCAG Contrast Rule (Terminal Palette):** Muted running text MUST use `TokyoFGMuted` (`#787C99`, clearing 4.5:1 against `TokyoBase` `#1A1B26`), never `TokyoMuted` (`#565F89`, ~2.9:1, reserved strictly for borders). Cursor highlight uses `TokyoCursorBG` (`#1F2335`) + `TokyoCursorFG` (`#73DACA`, 5.2:1).
+ - **Alternating Row Stripes (`RowStripe`):** When `RowStripe == true && colorAllowed() && rowIdx % 2 != 0`, apply `StripeColor` (default terminal surface `\033[48;2;36;40;59m`) behind row cells.
```
