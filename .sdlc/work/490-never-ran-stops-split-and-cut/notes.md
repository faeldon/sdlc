# Notes

- [x] The judge reads a reply through `_placeholders()` alone, while the evidence record is → seed: 2026-12-20-34
  written through `_own_folder()` then `_placeholders()`. A citation of the change's own folder by
  its bare number (`ls .sdlc/work/NNN/build`) is read as `work/<NNN>/…` (`_defused()`), while the
  record holds the same call as `work/NNN-slug/…`, so a citation of exactly what ran is refused
  as never ran. Reading the reply through `_own_folder()` first, as the record is written, would
  cut it; it changes what the judge matches, so it is left out of this change (found building
  R3's test).
