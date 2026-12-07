I've addressed both kept changes and the nit; all 964 tests in the files I ran pass, and ruff is clean on the changed files.

**The kept changes:**
- **KEPT C1 (code):** A spelled-out worktree path no longer matches a green run in the main checkout or in another change's worktree. `_cloned(key, name)` no longer rewrites both sides. It now gives the keys a citation can match:
  - the citation itself, exactly as written;
  - only when the citation has a bare `<path-to-clone>` (`BARE_CLONE_RE`), the same command with that placeholder replaced by this change's own worktree, `<path-to-clone>/.claude/worktrees/<folder.name>`.

  `_command_key()` is back to its old form, so recorded commands are never rewritten. `_expected_run()` takes the change's folder name, and `evidence_problems()` passes it; every key is matched both as a whole command and as a part of one. The new `test_a_worktree_citation_borrows_no_other_checkouts_run` covers:
  - a red worktree run followed by a green main-checkout run, cited by the worktree path (as the placeholder or raw), still reads "exited 1";
  - a red-then-green `cd <worktree> && ./check.sh` reads red the same way;
  - another worktree's run reads "never ran", whether cited by our worktree's path or by a bare `<path-to-clone>`;
  - a main-checkout run reads "never ran" for a citation that spells out the worktree;
  - a citation of another worktree's path, written as it ran, still matches.

  It was red before the fix: the red-then-green case passed with no problem.
- **KEPT C2 (behaviour):** fixed by the same change and covered by the same test.
- **Nit:** a negated citation whose exit doesn't tell now gets "run it on its own" with no `&&` advice. `test_a_negated_pipefail_red_tells_only_the_last_stage` now checks that wording, and was red before the fix.

As the arbiter noted, a citation with a bare `<path-to-clone>` can still match either the main checkout or this worktree, and is judged on whichever ran later. So a red worktree run followed by a green main-checkout run still passes when cited that way, which the intent's first outcome allows.

**Other updates:** the module docstring's "Paths (300)" rule now describes the one-way match. In `tests/test_modules.py`, `EVIDENCE_NAMES` now lists `BARE_CLONE_RE` in place of `WORKTREE_RE`. I updated `plan.md` with the one-way rule and the new test. There is nothing in `notes.md`.

- DECISION: [default] Treat "cite a variable as it ran" in the brief as the fix for what 288 and 293 actually hit, and leave variable expansion unmatched by the check. Going ahead with that unless told otherwise.
  - OPTION: brief only — the reviewer cites what it ran; the check stays exact and can't be fooled by a guessed value
  - OPTION: also expand simple `VAR=value;` assignments in the record before matching — catches 288's shape, but a new parser for shell variables, and a citation could match a value the shell never used
  - WHY: the intent asks that a citation never borrow another command's run, and expanding variables is guesswork about what the shell did
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py tests/test_nothing_local.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
