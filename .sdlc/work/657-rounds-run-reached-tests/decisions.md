# Decisions

- [x] D1 (builder round 1, default): Weigh a narrowed file in `split()` as today's weight times the share of its map-held tests' seconds the map keeps, rather than the map's raw kept seconds? Going ahead with the share unless told otherwise. → settled by the approver: R11's "kept tests' seconds" was weighed as today's weight times the kept share. The split balances only in one unit, and the map's seconds are local while the kept times are the runner's, or bytes. It changes only how files are balanced across shards, never which tests run. `test_split_weighs_the_kept_tests_and_keeps_the_browser_pin` covers it, and the reviewers found no gap.
  - OPTION: share × today's weight — the map's seconds are this machine's while the kept times are the runner's, and with no times kept the weight is bytes, so raw map seconds would mix units and skew the split; cut entirely still weighs nothing and an unmapped file still keeps its weight
  - OPTION: the map's kept seconds, as R11 words it — literal; mixes local seconds with runner seconds or bytes
  - WHY: the split balances only when every file is weighed in one unit
  - REASON: spec
- [x] D2 (builder round 1, default): Credit a test that listed a directory with the files directly in it, beyond R9's `whole` flag? Going ahead with crediting unless told otherwise. → settled by the approver: crediting a test that listed a directory with the files directly in it only keeps more tests, never fewer. That is the safe side of R9, which already flags `whole`. The spec's own reasoning, that a deletion changes a listing and a deleted path is one the map knows, answers it.
  - OPTION: credit them — deleting a file reaches a test that only listed its folder (a count or a "has every file" test); costs a little narrowing
  - OPTION: listings only flag `whole` — narrows more; a deletion can skip a test whose listing it changes
  - WHY: content edits can't change a listing, but deletions can, and a deleted path is one the map knows
  - REASON: spec
- [x] D3 (builder round 1, default): Ignore the import system's own directory listings in the hook? Going ahead with ignoring them unless told otherwise. → settled by the approver: R9's `test_lazy` goes `whole` without the filter on the import system's listings, as the builder showed in its R9 break run. Ignoring only `<frozen importlib…>` listings is what R9 needs for the flag to mean something. A test's own listings still count.
  - OPTION: ignore listings made from `<frozen importlib…>` — imports list every `sys.path` folder, the root included under `python -m`, which would flag tests `whole` and credit all of `scripts/` to every test that starts a child
  - OPTION: record every listing — simpler; much of the saving is lost
  - WHY: R9's `test_lazy` goes `whole` without the filter
  - REASON: spec
- [x] R1 (person, patch): Fix F2 in findings.md, the security reviewer's round 1 finding. In `tests/remote_gate.py`, on every path where `carry_impact()` carries no impact file (no usable map, or any step failing), remove `tests/remote_gate_impact.json` from the temp index, so that a file at that path in the worktree never reaches the runner. Add that path to `.gitignore`. Add a test that a planted untracked `tests/remote_gate_impact.json` is not in the scratch commit, both when no map is usable and when the carry fails.
  - CLARIFIED FROM: fix F2 first with a patch round
