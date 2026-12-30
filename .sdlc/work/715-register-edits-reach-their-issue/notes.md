# Notes

- [x] `_post_once()` keeps the same fault this change fixes for entries: a seed's design notes → seed: 2026-12-30-48
  (`notes:<id>:<digest>`) or a triage verdict (`verdict:<number>:<digest>`) set back to text an
  earlier run posted is skipped as `done`, so the newest on GitHub stays the replaced one. The same
  rule (`_supersede()` on its `done`) would fix it; left out as outside this change's entries.
- [x] Without this change, an entry crossing back into a holder an earlier run opened and that → dropped: this change already fixes it with `_forget_holder()`, and no repo is known to have hit it.
  has since closed (a nit's theme issue emptied, a seed's own issue closed by a retag into
  `[nit]`) was posted on the closed issue, and dropped out of the register with the run exiting 0.
  `_forget_holder()` fixes it; no repo is known to have hit it.
