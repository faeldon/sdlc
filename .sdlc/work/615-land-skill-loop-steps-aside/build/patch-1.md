Nothing in this change caused the landing gate's failure, so I changed nothing. The gate is red on one test, and it is a timing race in the test itself.

**The failure.** `tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash]` expected a stage line of `<key> 0 1` and got `<key> 141 1`.

**Why it isn't this change.**
- **What the test runs:** a pipeline, `set -e; echo a | false`, and it checks the exit code of each stage. When `false` exits before `echo` writes, `echo` is killed by a broken pipe (exit 141) instead of exiting 0. Which one happens depends on timing on the machine.
- **What it covers:** the stage-capture code from 611 (`command-run` and `factory.evidence`). This change doesn't touch it: its diff is `plugins/factory/skills/land/SKILL.md`, a new `steps.md`, two tests that read skill prose, and the change's own folder.
- **The rest of the gate passed:** 3,284 tests passed and only this one failed. Both versions of the test also pass here, unchanged: 2 passed.

No `- FIXED:` line, since I fixed nothing.

- FINDING: `test_every_captured_run_leaves_one_stage_line` is flaky. Its `echo a | false` stage can exit 141 when `false` closes the pipe before `echo` writes, so the result depends on timing. It turned this train's landing gate red with nothing wrong. A fix would accept `141 1` as well, or use a first stage that writes nothing, such as `true | false`; that belongs to a change on the 611 test, not this one.

## Evidence

```
$ uv run --group dev pytest -q "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line"
```
