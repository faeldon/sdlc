VERDICT: PASS

The seed path works as the spec describes. The tests build a scratch repo and run `seed`, the spec-writer agent (a stand-in), `start` and `open-seed` through it. They cover every requirement I read. I did not run `factory.py seed` or `open-seed` against a real host repo or a real `claude` session.

## Notes
- The spec names no path run by hand, so I ran the closest one: `tests/test_factory_seed.py`, 30 passed. That file holds the scratch-repo path with `gh` faked. Its tests cover:
  - `test_nothing_public_before_the_yes`: nothing public or committed before the yes.
  - `test_open_seed_writes_the_approved_intent` and `test_open_seed_refuses_a_draft_changed_since_shown`: the intent is written byte for byte, and a changed draft is refused.
  - `test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number`: the spec differs from the shown draft only in frontmatter and number.
  - `test_open_seed_rerun_never_runs_new_twice`: a rerun never runs `new` twice.
  - `test_start_by_number_has_no_seed_clause`: building by number is unchanged.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (exit 0). I did not run the gate again.
- `skills/build/SKILL.md` has the seed rules, the `seed *` and `open-seed *` rules in `allowed-tools`, and the one `WAIT`. I checked this by grep and by the passing skill tests.
- There is no `checks.md` for this change, so there are no acceptance checks to read.
- `decisions.md` holds D1 (an extra "run the factory" clause in the seed question) and D2 (`seed` writes `.sdlc/reports/.gitignore` on a host's first use). Both are builder defaults, unanswered. Neither fails a requirement, and I raise neither as blocking.

## Evidence
$ cat .sdlc/work/261-build-from-a-seed/build/round-1.gate.md
$ uv run --group dev pytest tests/test_factory_seed.py -q -n 4
$ uv run --group dev pytest tests/test_factory_seed.py -q -k "nothing_public or open_seed or differs_from_the_shown or start_by_number"
