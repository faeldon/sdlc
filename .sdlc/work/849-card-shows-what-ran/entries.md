# 849-card-shows-what-ran — entries

## [2027-01-02-12] [nit] Indent a round row's wrapped cells under the label

Left undone by 849-card-shows-what-ran, filed as a nit when it landed: A round row's cells that wrap start under its `B1`/`L1` label, not after it (`.round-row` is one flex row that wraps). Indenting the wrapped cells, a grid with the label in its own column, would read better at the narrowest column; 849 R13 asks only that nothing spills, which holds.
See .sdlc/work/849-card-shows-what-ran/notes.md in its commit.

Theme: ui
Paths: scripts/board.html
Cost: S
Value: low
Raised by: 849-card-shows-what-ran
