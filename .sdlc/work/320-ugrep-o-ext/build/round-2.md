I fixed the hole the reviewer found: `ugrep --from` is now refused, because it reads the names of the files to search from a file or from stdin, and those names can point outside the checkout. The 93 read-only check tests pass, and lint and the format check pass. I didn't run the whole suite; the gate does.

**The KEPT change**
- `plugins/factory/scripts/landing.py`: `"--from"` is added to `GREP_REFUSED_LONG`. That set applies to `grep` and to `ugrep`, so it also covers ugrep installed under the name `grep`.
- The comment above the set now says `--from` reads file names from a file or stdin, which the path check never sees.
- The refusal message now reads: "makes grep (ugrep) run a program, write a file, or read options or file names from one". The test that pins this exact text for `--config` is updated to match.
- `tests/test_train.py` gets three new refusal cases:
  - the reviewer's `ugrep --from=names.txt keep`;
  - the reviewer's `cat names.txt | ugrep --from=- keep`;
  - `ugrep --from names.txt keep`, the same option with its value as a separate word, which I added.
- Before the fix, all three new cases failed because the check let them through.

`plan.md` is unchanged: this is a Tier 1 change and has no plan. Nothing was left in `notes.md`, and no reviewer default was built.

My first round's default still stands, undecided: only `ugrep` by name is allowed, and `ug` stays refused because it loads a `.ugrep` config file. I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py -k read_only_command
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
