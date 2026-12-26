VERDICT: PASS

I mapped R1–R22 to tests and checks. I found nothing that blocks the change.

## Notes

**Gate.** `build/round-1.gate.md` records `GATE: PASS`. The attempt ran `./check.sh --round --remote` with `Scope: round`. It exited 0 in 494.6s and left the tree unchanged. I did not rerun the gate.

**Requirement coverage.** Each requirement has a named test or check that would fail without it:
- R1–R14 map to the tests in `tests/test_groom.py`, one named test for each requirement. R6 and R7 are also covered by `tests/test_readiness.py` and `tests/test_evals.py`, as the spec says.
- R15 is covered by `test_a_groom_commit_is_the_plugins` in `tests/test_retro.py`. It checks that a bare `Groom register` subject counts as the plugin's. It also checks that a hand commit or a mixed subject (`Fix a typo; Groom register`) does not. `test_groom_due_rule` asserts that a groom commit adds nothing to the count.
- R16 relies on the existing feature-map tests.
- R17 and R18 are covered by `test_idea_takes_groom` and `test_idea_groom_asks_one_question` in `tests/test_skills.py`. The pinned allowed-tools list and the `Ready to build` pick (now 10) are updated.
- R22 is covered by adding `idea-groom` to `STOP_CASES`.

**Edge cases.** `test_groom_due_rule` covers every case the spec names:
- below the threshold
- at the threshold with no seed moved
- at the threshold with one moved
- a seed moved but claimed
- a new host
- a dropped change
- `0`
- a groom resetting the count

`test_groom_due_costs_the_same_for_any_register` counts `_git` calls on a 2-seed/20-change register against a 30-seed/40-change one. `test_groom_reports_what_moved` includes a cited path with a non-ASCII name (`LEGACY`) and checks `moved`, `gone`, `names_touched`, `named_by` and `taken_by`.

**Test run.** I ran `tests/test_groom.py` and `tests/test_retro.py::test_a_groom_commit_is_the_plugins` with `SDLC_CPUS=2`, in the foreground, as named tests. All 15 passed.

**Reader of agent-written text.** The change adds no reader of agent replies. `cited_code()` reads register entries, which `test_cited_code_reads_every_shape` covers in several shapes. The change's refusals are covered by `test_a_groom_never_changes_what_it_must_leave`.

**Acceptance checks in `checks.md`.** I did not run any of them. I read them and compared them with the files they grep.
- **R19, `The groom pass says its steps`:** Every one of its 13 phrases appears in `skills/idea/groom.md` once whitespace is squeezed. That includes `Only the seeds whose \`moved\` is true`, `sent in one message`, `**retire**, with its kind`, `as an \`After: <id>\` line` and the `taken_by` phrase. Each phrase is a short token or a squeezed phrase, so a rewrap won't break it. I expect it to pass, and it fails if a step is dropped.
- **R20, `Status picks Groom due after Retro due`:** It greps `skills/status/SKILL.md` for the pick count and the new pick. It is a revert-only check, and I expect it to pass.
- **R21, `The docs name the groom`:** It greps `REFERENCE.md`, `PROCESS.md` and `README.md` for the new lines. It is a revert-only check, and I expect it to pass.

None of the three modifies the tree.

- NIT: tests/test_groom.py:477: `test_groom_due_rule` runs its seven cases and the groom-reset sequence in one function, so the first failing case hides the rest. `pytest.mark.parametrize` would report each case on its own {tests S low}
