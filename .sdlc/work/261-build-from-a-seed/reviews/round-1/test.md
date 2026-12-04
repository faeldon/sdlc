VERDICT: CHANGES

- CHANGE: tests/test_factory_seed.py: the Design's edge case "another session takes the seed between `start` and the yes" has no test. `cmd_open_seed` re-reads `next_up` before `new` and refuses with "is no longer an open seed", but nothing would fail if that check were removed. Add a test that runs `_opened()`, then makes an open change take the seed (a worktree whose `intent.md` has `idea: <seed>`, as the `taken` case in `_refusal_case` does). It should then assert that `cmd_open_seed` exits 1, runs no `new` (spy on `_sdlc`), writes no `opened`, and leaves the seed folder in place.

## Notes

- Gate record: `build/round-1.gate.md` says `GATE: PASS`, `./check.sh`, exit 0. It records no pytest count in the portion I read. I ran only `uv run --group dev pytest tests/test_factory_seed.py -q -n 0`: 30 passed.
- Coverage by requirement:
  - R1, R2 and R12 are covered. R2 has one parametrized case per refusal, and each asserts that git state and the tree are unchanged.
  - R3 is covered by the stand-in `_claude()` session, the scaffold compared with `render_template`, and the refusals, `--revise` and `--recheck`.
  - R4 and R5 are covered, with the tier 1/2 question cases, the two-to-four answers check, and `shown` as the only written file.
  - R6 uses the fake `gh`: it asserts no `gh` calls before the yes, one issue after, and no branch, worktree, commit or `last-id`.
  - R7 to R11 have tests. The "byte for byte" check compares the body after the frontmatter. The `id: 012` case is in the pure `seeded_intent` test. R9 checks the cost count (runs == 2). R11 interrupts after `new` and reruns, and asserts `new` ran once.
  - R13, R14 and R16 are covered. R14 compares the positions of `seed` and `open-seed` against the WAIT heading. R15 is covered by the intent skill being untouched.
  - The pinned-copies test (`test_seed_copies_are_autopilots`) is good.
- The tests can fail. I found no vacuous globs, no mocks of the code under test, and no always-true skips. Mocks sit only at the `_claude()` boundary and as call spies.
- `checks.md`: none exists, and none is needed. Every requirement has a suite test.
- NIT: tests/test_factory_seed.py:179: the `ignored` case sets up `.gitignore` and the index by hand, so it passes only if `check-ignore` reads the index. The docstring says so; fine, but a second case with an untracked register would pin the other path {tests S low}
- NIT: tests/test_factory_seed.py:645: R10's order assertion (`new`, `sync`, `rm`) spies on `shutil.rmtree`, so it breaks if the implementation switches to another removal call {tests S low}
