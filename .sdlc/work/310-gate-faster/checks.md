# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## Slow train tests

The six slowest train tests (310 R8), each timed alone: a line timed on one machine belongs at the
landing, not in the suite, where another build's load would fail it.
The line is 30 s, not R8's 15 s: the person raised it at ship, since a shared machine under
other builds' load ran these tests at 16 to 23 s, and 30 s still fails any back at their old 28
to 35 s.

```sh
out=$(uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop) && echo "$out" | awk '$2 == "call" { sub(/s$/, "", $1); if ($1 + 0 >= 30.0) { print; bad = 1 } } END { exit bad }'
```

## Removed tests are accounted for

Every `def test_` the change removes or renames under `tests/` is named in `notes.md`'s
`## Tests removed` (310 R9); only a revert of that section could fail it.

```sh
base=$(git merge-base main HEAD) && removed=$(git diff "$base" -- tests/ | sed -n 's/^-def \(test_[A-Za-z0-9_]*\).*/\1/p' | sort -u) && added=$(git diff "$base" -- tests/ | sed -n 's/^+def \(test_[A-Za-z0-9_]*\).*/\1/p' | sort -u) && section=$(awk '/^## Tests removed/ { f = 1; next } /^## / { f = 0 } f' .sdlc/work/310-gate-faster/notes.md) && for t in $removed; do echo "$added" | grep -qx "$t" && continue; echo "$section" | grep -q "$t" || { echo "not accounted for: $t"; exit 1; }; done
```

## Cited tests still exist

Each `test_…` name the docs cite is still a `def` under `tests/` (310 R10). The five tokens left
out are no test: a placeholder, a host's example, two config keys and a trailer field.

```sh
names=$(cat AGENTS.md .sdlc/REVIEW.md docs/*.md plugins/factory/README.md | grep -oE '\btest_[a-z0-9_]+(\.py)?' | grep -v '\.py$' | grep -vxE 'test_(name|old_flag_reads|paths|times|runs)' | sort -u) && for n in $names; do grep -rqE "def $n\b" tests/ || { echo "cited but gone: $n"; exit 1; }; done
```

## Drifted files reviewed

Each of the ten drifted files has its row in `notes.md`'s `## Drifted tests` (310 R11).

```sh
section=$(awk '/^## Drifted tests/ { f = 1; next } /^## / { f = 0 } f' .sdlc/work/310-gate-faster/notes.md) && for f in test_records_ledger.py test_windows.py test_retro_hosts.py test_metrics.py test_setup_lifecycle.py test_update.py test_archive.py test_readiness.py test_upstream.py test_retro.py; do echo "$section" | grep -q "$f" || { echo "no row: $f"; exit 1; }; done
```

## Nothing newly skipped

No line the change adds under `tests/`, `check.sh` or `pyproject.toml` skips, xfails or deselects
a test (310 R12); a `# fmt: skip` is the formatter's, not pytest's.

```sh
base=$(git merge-base main HEAD) && ! git diff "$base" -- tests/ check.sh pyproject.toml | grep -E '^\+' | grep -v '^+++' | grep -v 'fmt: skip' | grep -E 'pytest\.mark\.(skip|skipif|xfail)|pytest\.(skip|xfail)\(|-m +["'"'"']?not '
```

## Gate time recorded

`notes.md`'s `## Gate time` holds the six figures (310 R13): the suite and a gate round, before
and after, and R2's two git counts.

```sh
section=$(awk '/^## Gate time/ { f = 1; next } /^## / { f = 0 } f' .sdlc/work/310-gate-faster/notes.md) && for k in 'Suite before' 'Suite after' 'Round before' 'Round after' 'Git calls before' 'Git calls after'; do echo "$section" | grep -qE "^$k: [0-9]" || { echo "missing: $k"; exit 1; }; done
```
