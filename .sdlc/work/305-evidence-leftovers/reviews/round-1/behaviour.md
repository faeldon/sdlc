VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:4364: `_placeholders()` still doesn't write a main checkout path reached through a symlink as `<path-to-clone>` in a real run. `factory.py` takes its root from git, which resolves the link, so `_linked_main()` returns the resolved main checkout; from a linked cwd, `<link>/repo/x` came out as `<tmp>/…/link/repo/x`. Outcome 2 says it is marked whether reached directly or through a symlink, and the Approach says to resolve symlinks before comparing. Resolve the paths found in the text, in this and the `factory_records.py` copy, and test with the resolved root that `repo_root()` gives, since the current test passes a linked root that no run has.

## Notes

- **`checks.md`:** the change has none, so there is nothing to predict.
- **Gate:** `build/round-1.gate.md` records a PASS on attempt 2. I didn't rerun the suite.
- **`cd` home rule (outcome 1), works as described:**
  - Accepted: the worktree as a raw path, as `<path-to-clone>/.claude/worktrees/009-x`, as a bare `<path-to-clone>`, and quoted with a trailing `/`.
  - Still refused: another directory, another change's worktree, a red command, and a session that had moved away with `cd`.
- **A `cd` through a symlink to the session's own worktree** is also refused as never run. This has the same cause as the CHANGE above.
- **A raw main checkout path** (`cd <main> && git status`) is accepted from a worktree session that only ran `git status` in the worktree. Both read as a bare `<path-to-clone>`, which 300's rule lets stand for either, and the intent says to keep that rule. It is worth knowing, but I'm not asking for a change.
- **Ship's findings reader (outcome 3):**
  - `sdlc.py findings` accepts a `$ ` line with no `exit:` line (exit 0).
  - It still reports `Behaviour check: ran` with no command (exit 1).
  - My search found no remaining `EVIDENCE_EXIT_RE` or old `exit:` wording in the scripts, agents, skills, templates or docs.
- **`EXIT_RE`** is kept because `session_calls()` still reads it. The intent allows this, and it is logged as D1 in `decisions.md`.
- **The six named tests pass,** including the symlink test, for the reason given in the CHANGE.
- My first run of the scratch script failed on a mistake in the script itself (a wrong module attribute). I fixed it and reran it.

## Evidence

$ uv run --quiet --group dev python /tmp/behaviour-305-r1/e2e.py "$PWD"
$ uv run --group dev pytest -q tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_evidence_record.py::test_a_cd_into_the_session_s_own_checkout_is_satisfied tests/test_evidence_record.py::test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied tests/test_evidence_record.py::test_a_cd_elsewhere_still_has_to_have_run tests/test_findings.py::test_behaviour_evidence_is_read_not_counted tests/test_findings.py::test_an_older_exit_line_is_only_output
$ grep -rnE "EVIDENCE_EXIT_RE|then .exit: <n>|without its .exit" scripts plugins/factory/scripts plugins/factory/agents skills templates docs agents
