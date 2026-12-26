I resolved all three conflicts and removed every marker. The two factory test files I ran pass (220 tests). I didn't run the full suite.

**`AGENTS.md`, Autopilot paragraph.** The main side (the base the train stacks on) has a shorter, rewritten version of this paragraph. The 581 side still had the older, longer wording. I kept the shorter version, so 592's side is intact. I added back the one thing 581 changed: `NO_PATCH_AUTOPILOT: a person's or an auto train patches in place, halting on a fourth round, a loop or changed terms, 581`. The added line runs past the usual wrap width, and I left it unwrapped.

**`plugins/factory/README.md`, `runs/` file list.**
- I kept the `runs/spike.jsonl` entry from main.
- I kept main's wording for `runs/ejections.jsonl`, including its "or its begin left it out (a refusal)" clause.
- I took 581's change to the cause list, which now reads "gate, review, refusal, stop or patch".

**`plugins/factory/scripts/factory.py`, after the report is written.** Both changes added code at the same spot and don't overlap, so I kept both blocks. Main's `record_panel(root, folder, target)` call for the build task comes first. 581's `patch_round.record_review_build(...)` check follows it.

I changed nothing of 592's own (the hold-and-build offer). Its edits didn't conflict, and it didn't touch these three files in the conflicting hunks.

One thing I left alone: the 581 commit message says the `land` skill is at 32,992 of its 33,000 bytes. I didn't check whether anything in this merge changes that.

## Evidence

```
$ python3 -m py_compile plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q -n 2 tests/test_factory_docs.py tests/test_factory_agent.py
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md plugins/factory/README.md plugins/factory/scripts/factory.py
```
