# Notes

- [x] `train._put_back()` ignores `landing._amend_record()`'s refusal. A change whose train round → seed: 2026-12-27-18
  left code edits outside its folder (a round stopped on its third red gate, or ejected while
  running) keeps `runs/land-step.md` dirty, and `git reset --keep` refuses: `--eject` exits
  "couldn't put <change> back", and `--stop` reports it as a problem (581's own running-round case
  asserts only its exit). This predates 614; 614's R11 test ejects before the builders run, so it
  never meets it. Worth a change of its own: refuse naming the round's edits, or carry them.
