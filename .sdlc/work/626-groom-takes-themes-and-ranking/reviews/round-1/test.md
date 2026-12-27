VERDICT: PASS

Every requirement is covered by a test or check that fails without it, and the gate is green. I didn't run any test myself. Everything below comes from the gate's record and my reading of the diff.

## Notes

**Requirement coverage**
- **R1:** `test_a_groom_sets_a_bugs_theme_and_rank_alone` has three cases. A `Set` on a nit is refused, naming it a nit. An `Update` of a bug that adds a theme and changes a word is refused, naming it a bug. A `Set` of a bug's Theme and Priority commits, and the bug's text is unchanged. The refused cases also assert that HEAD didn't move.
- **R2:** `test_groom_lists_every_themeless_seed` expects `[GA, GB, GC, GF]`. That list covers a moved idea, an unmoved idea and a bug. It leaves out a themed idea, a nit (GD), a claimed seed (GE) and a `[building]` one. It also asserts that `themes` counts the nit's theme.
- **R3:** `test_groom_lists_the_unranked_as_status_does` compares the listed ids to the `decide`-group items of `next_up()` with no priority. It covers `med`, `low` and `high`, a bug, a first (ready) seed, a waiting seed and a claimed seed. It also checks `milestones`, `age_days` and `open_milestones`.
- **R4:** `test_groom_writes_nothing` now asserts `themeless` and `unranked` are non-empty on both backends, so the new parts are really exercised.
- **R7:** `test_a_groom_takes_set_and_update_lines_together` checks the commit subject and the `Sdlc-Groomed` trailer. It also checks each written line.
- **R8:** `GROOM_QUESTIONS` holds both new question texts, and the preview words gain `the unranked seeds`.
- **R10:** `test_status_counts_the_themeless_under_themes` asserts `"themeless" not in _next(root)`, the `(no theme)  5 (1 bug, 4 ideas)` line, and that no line names `--themes`. The `next_up()` empty-dict expectation drops `themeless`.
- **R12:** `test_a_groom_on_issues_sets_a_theme` uses the fake `gh`. The refused nit writes nothing on GitHub and no record. The accepted bug gets a `theme:drafts` label and a groom record.

**Checks in `checks.md`**
- **`## The groom proposes themes`** greps `groom.md` and `SKILL.md` for the `themeless` sentence, the theme column and the `Set` lines. It squeezes whitespace first, so it isn't fragile to a rewrap. It would fail if that prose were reverted.
- **`## The groom never proposes a priority`** greps `groom.md` for `unranked`, the table columns and the sentence that a priority is written only where the person gave it. I expect it to pass, and it would fail without the change.
- **`## The themes pass is gone`** greps for `--themes` and `THEMELESS`, and for the refusal sentence in `SKILL.md`. It leaves the tree unchanged.
- **`## The docs name the groom for themes`** greps five files for the groom's theme sentence. It would fail on a revert.
- None of these changes the tree or can't fail. I didn't run any of them.

**Gate:** `./check.sh --round --remote`. Attempt 1 (531.2s) and attempt 2 (462.6s) both passed.

- NIT: tests/test_groom.py:~420: R12's `Set <bug> Theme:` check asserts the issue label and the entry field. It doesn't assert the groom's commit trailer on the issues backend. This is covered elsewhere, so it adds nothing here. {tests S low}
