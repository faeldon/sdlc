VERDICT: PASS

## Notes

The rebased change does what the intent's Approach says. The one known gap was already carried forward.

**The end-to-end path.** The intent names no command, and `factory.py agent` would start a paid model session. I used a scratch script instead, on a scratch repo with a real worktree and a symlink. It calls the evidence record writer and `evidence_problems()` through the tests' helpers, and runs `sdlc.py findings` from the command line.

- **A `cd` into the session's own worktree:** accepted when written as `<path-to-clone>`, as the spelled-out worktree, as the raw path or through the link.
- **A `cd` anywhere else:** a `cd` into another directory or another change's worktree is still refused. So is a `cd` home after the session had moved to the main checkout.
- **A failing run cited with a `cd` home:** accepted for a behaviour reply, because a behaviour reply may cite a failed run. The builder's version of this case is still refused, and the named test for it passes.
- **A symlinked checkout:** a citation using `<path-to-clone>` matches a run made through the link, including one with a glob.
- **`sdlc.py findings`:** a command with no `exit:` line reports no problem, and an older `exit:` line is ignored. `Behaviour check: ran` with no command is still reported.

**Not raised again.**
- The round 3 finding still holds in the code as read: `_through_links()` follows symlinks inside the checkout. It is recorded as F15 and carried to seed 2026-12-08-4, so I did not rerun it.
- The out-of-date wording at `skills/ship/factory.md:20` is already filed as bug 2026-12-08-5.
- `EXIT_RE` stays, as decision D1 settled.

**Checks and the suite.** The change has no `checks.md`, so there is nothing to predict. The whole suite's result is the gate record for this landing round, `build/land-1.gate.md`, which passed. I did not run it again.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "${TMPDIR%/}"/b305-land/e2e.py "$PWD"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_cd_into_the_session_s_own_checkout_is_satisfied tests/test_evidence_record.py::test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied tests/test_evidence_record.py::test_a_cd_elsewhere_still_has_to_have_run tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_findings.py::test_behaviour_evidence_is_read_not_counted tests/test_findings.py::test_an_older_exit_line_is_only_output tests/test_modules.py::test_the_evidence_clone_mark_is_the_factorys
