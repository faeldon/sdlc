# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The old name is gone

R1: `scripts/factory_records.py` became `scripts/run_records.py`, and nothing a person reads now
names the old module; only a revert of the rename could bring the name back.

```sh
! git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md
```

## The copy pins are gone

R7: the six tests that pinned a copy to its original were removed, since R5's test does their
job; only a revert could put one back.

```sh
! git grep -n -E "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned" -- tests
```

## The docstrings name the one reader

R9: the module's docstring says how `factory.py` finds it, `factory.py`'s names it, and no factory
script says the module keeps a copy; only an edit undoing those docstrings could fail it.

```sh
grep -q sdlc_path scripts/run_records.py && grep -q run_records plugins/factory/scripts/factory.py && ! git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts
```

## The map names the one reader

R10: AGENTS.md, the reference and the factory's README name `scripts/run_records.py`, and
AGENTS.md says every factory command needs its own `sdlc` through `sdlc_path()`, one mention more
than the base's one; only a revert of the docs could fail it.

```sh
test "$(grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md | wc -l | tr -d ' ')" -eq 3 && test "$(grep -c sdlc_path AGENTS.md)" -ge 2
```
