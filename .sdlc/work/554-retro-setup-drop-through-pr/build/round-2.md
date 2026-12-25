I've fixed all four review items from round 1: C1, C2, C3 and the security nit. The full gate passed (9320 passed, 89 skipped, ruff clean, plugin validation passed). Both acceptance checks passed. The proof runs for R1–R24 are still not done (below).

I reran the two commands the script couldn't accept, this time without a pipe: `tests/test_modules.py` gave 191 passed and `tests/test_feature_map.py` 15 passed.

## The kept changes

- **C1 (security), a `Sdlc-Counted` line folded onto a second line broke every window reader.** Fixed in both readers: `retrospectives()` in `scripts/sdlc.py` and `last_retrospective()` in `.sdlc/function-heat.py`.
  - Each log record now starts with an RS byte (`%x1e`), and the log is split on that, not on newlines.
  - A row without the right number of fields is skipped.
  - A `Sdlc-Counted` value counts as a commit only when it is one token. A folded or two-word value names no commit, so the window starts at the retrospective itself.
  - New tests: `test_a_counted_line_that_runs_on_breaks_no_window` covers two cases: the folded line on an ordinary commit, and on the retrospective's own. `test_a_counted_line_that_runs_on_breaks_nothing` covers function-heat.
- **C2 (docs), AGENTS.md *Retrospectives*.** It now says `cmd_retro_commit` "writes (or proposes, where `land` is `"pr"`: `closing._record_pr()`; its `Sdlc-Counted` commit starts the next window)". The paragraph also points to REFERENCE.md, *A retrospective's window*.
  - To stay within the 400-line Architecture limit, I tightened two phrases in that paragraph and rewrapped *Mechanism vs. policy* (whitespace only). Architecture is still exactly 400 lines.
- **C3 (docs), REFERENCE.md *Retrospectives*.** Both places now point to *A retrospective's window*:
  - "everything since the last `Retrospective YYYY-MM-DD` commit, or since the commit its `Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*)";
  - "`retro-commit` … as the next retrospective's boundary (where `land` is `"pr"`, it proposes them: …)".
- **The same stale wording in a skill.** The docs search found `skills/retro/pull-request.md` saying "The merged commit is the boundary". It now says the merged retrospective starts the next window at its `Sdlc-Counted` commit.
- **Nit (security), file modes in `_tree_with()`.** A path the tree already holds keeps its mode, read with `ls-files --stage` from the temporary index. An executable stays `100755` and a link stays `120000`; a new file is `100644`.
  - New test: `test_a_file_written_into_a_record_s_tree_keeps_its_mode`.
  - The extra git call needed a matching entry in `GIT_PASSED` in `tests/test_modules.py`, which pins every git call that passes an env.

## Proof that each new test can fail

- **C1 in `sdlc.py`:** I changed the parse back to `log.replace("\x1e", "").splitlines()`. Both cases of the new test failed with `ValueError: not enough values to unpack (expected 5, got 1)`. Restored, green.
- **C1 in function-heat:** the same break failed with `(expected 4, got 1)`. Restored, green.
- **The nit:** I set the mode back to a fixed `"100644"`. The test failed on its assertion, `('100644', '100644', '100644') == ('100755', '120000', '100644')`. Restored, green.

`plan.md` now records the record-by-record log read and the mode kept in `_tree_with()`.

## Still open

- **Proof runs for R1–R24.** These broken runs were never done in round 1 and are still owed. Round 1 has them only for R25 (setup's `proposal` wording and drop's "word for word").
- FINDING: the change folder `.sdlc/work/554-retro-setup-drop-through-pr/` is untracked on the branch (HEAD is `c94c4dee`, Close 550). The landing needs it staged with the change.
- PERSON: the maintainer runs a retrospective, a setup refresh and a drop once against a scratch GitHub repo with `land = "pr"`, and checks each pull request and the closed issue.
- PERSON: the maintainer runs `run-cases` for the retro, setup, close and drop skills. It is a paid run.

I raised no decisions this round.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 554 > /tmp/sdlc554/check.log 2>&1
$ uv run --group dev pytest -q -p no:randomly tests/test_record_pull_request.py -k "counted_line_that_runs_on or keeps_its_mode"
$ uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py
$ uv run --group dev pytest -q -p no:randomly tests/test_modules.py
$ uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py
$ uv run --group dev ruff format --check tests/test_modules.py
$ git grep -n "since the last \`Retrospective\|last retrospective's commit\|retrospective's boundary" -- README.md docs AGENTS.md skills plugins/factory/README.md
```
