# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The copied readers are gone

515 R4, R5–R8: the copies are deleted, so only a revert that put one back could fail this.

```sh
test -d plugins/factory/scripts && ! grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|^def (capped_park|shown_items|resolved_files|_terms)\(' plugins/factory/scripts
```

## No doc names a removed reader

515 R10: every doc and docstring that named a deleted or renamed reader was rewritten, so only a
revert of that text could fail this. The `_terms` pattern also takes the backtick-quoted
`` `factory.py`'s `_terms()` `` form `run_records.py`'s docstring used.

```sh
test -d docs && ! grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|parking\.capped_park|landing\.(shown_items|resolved_files)\(|factory\.py`?.s `?_terms\(' AGENTS.md README.md docs plugins scripts
```
