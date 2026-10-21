# Splitting a long document

Use when the user opted to split.

- Break at H2 boundaries, never mid-section.
- Name each part with a numeric prefix: `01-introduction.md`, `02-setup.md`.
- Put the master ToC in `00-index.md` (or `README.md`), linking each part by filename.
- Give each part a "Part X of N" line and a Previous / Next / Index line, both at the top and the bottom.
- Keep one shared References section. Default to centralizing it in the index, with each part linking back to `00-index.md#references`. Duplicate it per part only when the user prefers.
