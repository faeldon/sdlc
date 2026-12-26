I made no edits. Both `plugins/factory/README.md` and `plugins/factory/scripts/factory.py` already had no conflict markers when I opened them, and both sides' changes were already merged. I read the merged result and tested it. I did not re-read each spec.

**`plugins/factory/scripts/factory.py`**, in `cmd_agent`:
- **From the earlier change:** the `record_panel(root, folder, target)` call for `task == "build"`. It records the run's first report as the light panel (569 R2).
- **From 581:** the check after it, `patch_round.record_review_build(...)`. It returns a problem when the review reply doesn't match the build its session read (581 R6).
- **Combined:** the two blocks sit one after the other, and neither touches the other's code.

**`plugins/factory/README.md`**, in the `runs/` file list:
- **From the earlier change:** the new `runs/spike.jsonl` entry, and the `ejections.jsonl` text saying a row is also written when a train's begin leaves a change out (a refusal).
- **From 581:** the ejection causes now read "gate, review, refusal, stop or patch", so a patch-round ejection is counted too.
- **Combined:** the one `ejections.jsonl` entry carries both changes' wording.

I didn't find anything to flag.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_patch_round.py tests/test_land.py
$ ! grep -nE '^(<{7}|={7}|>{7})' plugins/factory/README.md plugins/factory/scripts/factory.py
```
