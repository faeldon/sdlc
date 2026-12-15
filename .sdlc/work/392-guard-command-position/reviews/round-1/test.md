VERDICT: PASS

Every requirement has a test that would fail without it. I found no test that can't fail. I made one process mistake, which I describe first.

- **Process slip:** I ran the `checks.md` block's `sh` command myself, which I should not have done. It only greps and `tr`s the two docs, so it wrote nothing and changed nothing in the tree. It exited 0. The landing's `accept` still has to run it.

## Notes

**R1.** `test_a_mention_passes` has 11 cases:
- The #391 heredoc, `tee`, `gh` with `--body-file -`, an unquoted heredoc and a commit message.
- A `gh` body, `grep`, `echo >>`, a `$'…'` string and a comment.
- A commit whose message is a quoted heredoc inside `$(…)`.

It checks `run_steps == []` and that the decision is `None`. It monkeypatches both `_metrics` and `guarded` to raise, so a mention that read either would fail.

**R2.** `test_a_run_is_denied_wherever_it_runs` has about 35 cases: every separator, subshell and group, `$(…)`, backticks, `<(…)` and `$(…)` inside quotes. It also covers heredocs and here-strings fed to shells, `sh -c`, `bash -lc`, `zsh -c`, `eval`, the wrappers, backslash-newline and a quoted step word. Each case is checked denied outside its skill and `None` inside `sdlc:intent`.

**R3 to R5.**
- R3: `test_every_skill_command_is_still_found` asserts that more than 50 skill commands contain a step. That guards against the check passing with no commands.
- R4: both required fallback cases are tested. A run followed by an unterminated quote is denied, and an unterminated mention passes.
- R5: PowerShell is covered for a plain run, a here-string mention and a `pwsh` argument inside Bash. All three are denied.

**R7 and R8.**
- R7: `run_steps` is patched to raise, and both `git status` and the all-read-only chain print nothing.
- R8: `_decide` now asserts that no decision is `allow`. The never-raises test covers the unbalanced `$(`, trailing backslash, bare `<<`, unterminated heredoc, 50-deep nesting and a heredoc of about 240 KB. It also covers stray operators and `sh -c` with no string. A separate test checks that a run past `DEPTH` is still found.

**R6.** The existing `guarded()` test is unchanged and passes.

**The run.** The gate record `build/round-1.gate.md` shows `GATE: PASS` on a round-scope check. I ran `uv run --group dev pytest tests/test_guard.py -q -n 2` with `SDLC_CPUS=2`, and 114 tests passed.

**`checks.md`.** It has one section, `## The docs say where a step is matched`, for R9. It joins and squeezes whitespace before each `grep -F`, so a rewrap can't break it. Each phrase matches the new text in `docs/REFERENCE.md`, `scripts/guard.py` or both. It only reads files, so it can't alter the tree. I expect it to pass, and it would fail if that prose were reverted.

- NIT: tests/test_guard.py:395: no case puts a mention inside a `pwsh`-named heredoc or checks `exec` and `timeout` as wrappers, which the spec's design lists but R2 doesn't name {tests S low}
