# 490-never-ran-stops-split-and-cut — entries

## [2026-12-20-34] [idea] Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record

Left undone by 490-never-ran-stops-split-and-cut, carried forward when it landed: The judge reads a reply through `_placeholders()` alone, while the evidence record is written through `_own_folder()` then `_placeholders()`. A citation of the change's own folder by its bare number (`ls .sdlc/work/NNN/build`) is read as `work/<NNN>/…` (`_defused()`), while the record holds the same call as `work/NNN-slug/…`, so a citation of exactly what ran is refused as never ran. Reading the reply through `_own_folder()` first, as the record is written, would cut it; it changes what the judge matches, so it is left out of this change (found building R3's test).
See .sdlc/work/490-never-ran-stops-split-and-cut/notes.md in its commit.
Raised 2026-12-20.
