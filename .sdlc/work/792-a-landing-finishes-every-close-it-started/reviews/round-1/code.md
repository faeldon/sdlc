VERDICT: CHANGES

- CHANGE: tests/test_train.py:1393: the new helper `_landed_unfinished` and the three tests after it were put under the existing `# a fix a train stored before 456 (R21)` heading, between `@needs_uv` and the test it marked. So `@needs_uv` now decorates the helper, where a mark does nothing, and `test_a_train_holding_an_unmade_fix_stops_and_carries_it` has lost its skip-without-uv guard (compare `git show HEAD:tests/test_train.py`, lines 1391–1393). The fix: put `@needs_uv` back directly above that test's `@pytest.mark.parametrize("how", ...)`, take it off `_landed_unfinished`, and move the 792 helper and tests out of the 456 section, under a heading of their own. They run `sdlc.py close` through the landing, so mark each new test that does with `@needs_uv` as its neighbours are.

## Notes

- NIT: tests/test_register_github.py:1756: `intent.write_text(intent.read_text().replace(...))` gives no `encoding="utf-8"` or `newline="\n"`, unlike the rest of the new tests {style S low}
- NIT: plugins/factory/scripts/landing.py:4155: the new `landed` branch repeats `factory.worktrees(root)[0][0] if factory.worktrees(root) else root`, which reads the worktrees twice, a line that already appears further down the same function. Working out `main` once at the top would cover both {refactor S low}
- NIT: scripts/sdlc.py:6307: `train_of()` now calls `load_config(home)` on every call to get the base branch, though `status` already holds `cfg`. A `trunk` parameter would save the second read {cost S low}
- NIT: scripts/trackers/github.py:1548: `_labels_held` compares against `_wanted(change) - {ARCHIVE_LABEL}`, a step R9's wording leaves out. It is right, because `_managed()` never holds `sdlc`, but the docstring doesn't say why it subtracts. I'm also unsure what happens when a change's `impact` value isn't in `vocabulary`: then `_wanted` would hold a label `_managed` never matches, and every rerun would take the edit path. A test of an impact value outside the vocabulary would settle it {robustness S med}

**Done well**
- The finish reuses close's own rerun rather than copying its steps.
- `_landed_stop()` gives the local, direct and pull-request paths one wording for a stop past the push, and the tests pin that wording.
- `close_on_trunk()` is pulled out of `put_back()` cleanly, with `"" / None` keeping "no Close" apart from "git couldn't read it".
- The R2 tests count the pushes on the remote's base branch as well as through the `_push` spy. The R5 test also checks that the worktree's HEAD and status don't change across a finish that fails again.

**Checked by reading**
- `_train_waits()` returns early for a landed member, so `done("finish", …)` writes nothing in its worktree (R4).
- Every new `_landed_stop` call in `_pr_waiting`, `_direct_closed` and `_close_here` is only reached once `closed_on_base` or `mine["landed"]` has recorded the landing.
- `metrics.parse_trailers()` gives `fixes` as `{id: {reported: …}}`, the shape `unknown_fixes()` reads.
- `_save()` lays new values over `c.entry`, so `_keep_unknown()` carries `fixes_unknown` into later saves.
- `held_by_rebase()` records carry `kind`, so `close_unfinished()` can't raise a `KeyError` on them.
- The `checks.md` section's grep lines map onto R15. I read it and didn't run it.

**Run:** none. I relied on the gate's record (`build/round-1.gate.md`: PASS, `Scope: round`) and on reading the code and tests. The `@needs_uv` finding comes from comparing the file with HEAD.
