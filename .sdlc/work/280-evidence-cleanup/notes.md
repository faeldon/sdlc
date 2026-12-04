# Notes

- [x] `runs/unrecorded` is not vouched: a later agent session could delete a line naming an → seed: 2026-12-05-5
  earlier run's failed write, after which a reply whose earlier record is vouched is judged on
  that record. A record whose first run failed is missing either way and stays a stop. Vouching
  the note (or keeping it in the git common dir) would close the gap.
- [x] `EXIT_RE` now serves only `session_calls()`'s echoed exit and `sdlc.py`'s behaviour-finding → seed: 2026-12-05-6
  reader; once no prompt asks for an echoed exit, both could go.
