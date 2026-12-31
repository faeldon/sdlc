# Notes

- [x] A landing's own `resolve` task (outside a train) still tells the resolver nothing about a split file: only `train-resolve` and `train.py`'s `--continue` fence read `split_sides()`, as only they read `deleted_sides()`. → seed: 2026-12-31-30
- [x] On a change a train put back, `patch_unreviewed()` still reads only the paths its unamended patch rounds changed: a hand edit to another path after the landing commit is no signal there, as before this change. → seed: 2026-12-31-31
