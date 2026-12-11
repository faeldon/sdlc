# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The six run under the line

R1: each slow test the change cut runs in at most 10 s alone and serially, read from pytest's own
JUnit report; `test_the_step_memos_change_no_step`, over it, is under `notes.md`'s `## Over the
line` and left out. Only driving the tests over more changes again could fail it, and no suite
test times itself (the spec's *Alternatives rejected*).

```sh
out=$(mktemp -d) && uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --junitxml="$out/six.xml" tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call >/dev/null; uv run --quiet --group dev python -c '
import sys, xml.etree.ElementTree as ET
cases = {c.get("name"): c for c in ET.parse(sys.argv[1]).iter("testcase")}
bad = []
for name in sys.argv[2:]:
    c = cases.get(name)
    if c is None or any(c.find(t) is not None for t in ("skipped", "failure", "error")):
        bad.append(name + ": missing, skipped or failed")
    elif float(c.get("time")) > 10:
        bad.append(name + ": " + c.get("time") + " s")
print("\n".join(bad))
sys.exit(1 if bad else 0)
' "$out/six.xml" test_the_architecture_block_stays_small_however_large_the_repo test_a_register_only_move_lands_with_no_new_gate test_train_run_cancels_between_steps test_unchanged_checks_run_as_stacked_without_a_stop test_each_landing_step_opens_one_memo_for_its_call
```

## What the six prove

R2: each cut test keeps the requirement its docstring cites, and the architecture test still
reads `ARCH_LOOKBACK`. Only a rewrite dropping a citation could fail it.

```sh
for id in "326 R5" "147 R7" "185 R2" "270 R2" "326 R3"; do grep -q "$id" tests/test_train.py || { echo "no $id"; exit 1; }; done && sed -n '/^def test_the_architecture_block_stays_small_however_large_the_repo/,/^def /p' tests/test_retro.py | grep -q ARCH_LOOKBACK
```

## The ten are touched

R3: this change touches each drifted file, so the next `retro` no longer lists it. Nine: the
person's direction leaves `tests/test_factory.py` to 338, followed over R3 (decisions.md D1). Only a revert of a file's
edit could fail it.

```sh
changed=$(git diff --name-only "$(git merge-base HEAD main)") && for f in tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_board_browser.py tests/factory_helpers.py tests/test_archive.py tests/test_records_ledger.py tests/test_base_ci.py tests/test_work_folder.py; do printf '%s\n' "$changed" | grep -qx "$f" || { echo "untouched: $f"; exit 1; }; done
```

## Each file is accounted for

R4: `notes.md` has a `### tests/<file>` heading under `## Pruned` for each of the ten. Only
deleting the notes' reading could fail it.

```sh
for f in test_findings test_factory_seed test_factory_depth test_board_browser factory_helpers test_archive test_records_ledger test_factory test_base_ci test_work_folder; do grep -qx "### tests/$f.py" .sdlc/work/339-tests-pruned-1-14/notes.md || { echo "no heading: $f"; exit 1; }; done
```

## Every removed test is covered

R5: every `def test_` line the diff removes from the ten files, `test_train.py` and
`test_retro.py` is named in `notes.md`'s `## Pruned`, and every test id cited there collects.

```sh
base=$(git merge-base HEAD main) && pruned=$(sed -n '/^## Pruned/,/^## For later/p' .sdlc/work/339-tests-pruned-1-14/notes.md) && for n in $(git diff -U0 "$base" -- tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_board_browser.py tests/factory_helpers.py tests/test_archive.py tests/test_records_ledger.py tests/test_factory.py tests/test_base_ci.py tests/test_work_folder.py tests/test_train.py tests/test_retro.py | grep -oE '^-[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/.*def //'); do printf '%s\n' "$pruned" | grep -q "$n" || { echo "unaccounted: $n"; exit 1; }; done && ids=$(printf '%s\n' "$pruned" | grep -oE 'tests/[A-Za-z0-9_]+\.py::[A-Za-z0-9_]+' | sort -u) && { test -z "$ids" || uv run --quiet --group dev pytest -q -p no:cacheprovider --collect-only $ids >/dev/null; }
```

## No portable mark is lost

R6: the `portable` marks under `tests/` number no fewer than at the base, less the removed portable
tests `notes.md` covers, marked `(portable)` there.

```sh
base=$(git merge-base HEAD main) && before=$(git grep -h -c 'mark.portable' "$base" -- tests | awk '{s+=$1} END {print s}') && after=$(grep -rh -c 'mark.portable' tests --include='*.py' | awk '{s+=$1} END {print s}') && covered=$(grep -c '(portable)' .sdlc/work/339-tests-pruned-1-14/notes.md || true) && test "$after" -ge $((before - covered))
```

## Cited tests still exist

R7: no file under `tests/` is renamed or deleted, and every test name the docs or the code cite,
from the files this change touches, is still defined. Only a revert of a rename could fail it.

```sh
base=$(git merge-base HEAD main) && test -z "$(git diff --name-only --diff-filter=DR "$base" -- tests)" && for f in tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_board_browser.py tests/factory_helpers.py tests/test_archive.py tests/test_records_ledger.py tests/test_holding.py tests/test_base_ci.py tests/test_work_folder.py tests/test_train.py tests/test_retro.py; do test -f "$f" || { echo "gone: $f"; exit 1; }; done && for n in $(git show "$base":tests/test_findings.py "$base":tests/test_factory_seed.py "$base":tests/test_factory_depth.py "$base":tests/test_board_browser.py "$base":tests/test_archive.py "$base":tests/test_records_ledger.py "$base":tests/test_base_ci.py "$base":tests/test_work_folder.py "$base":tests/test_train.py "$base":tests/test_retro.py | grep -oE '^[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/.*def //' | sort -u); do if git grep -qw "$n" -- AGENTS.md .sdlc/REVIEW.md .sdlc/SDLC.md 'docs/*.md' README.md plugins/factory/README.md scripts plugins; then grep -rqw "def $n" tests || { echo "cited, gone: $n"; exit 1; }; fi; done
```

## Tests only

R8: nothing outside `tests/` and the change's own folder changes. Only a code edit riding on the
change could fail it.

```sh
test -z "$(git diff --name-only "$(git merge-base HEAD main)" | grep -v -e '^tests/' -e '^\.sdlc/work/339-tests-pruned-1-14/')"
```
