Both conflicts are resolved. I combined the two sides' wording and dropped nothing from either. I didn't run `factory.py check` or the full suite.

**`docs/CONTRIBUTING.md`** (the paragraph on `./check.sh` run plainly)
- From the earlier side (574, plus whatever else is already in the train): `factory.py check` "first tries the remote round gate".
- From 572: the landing's gate runs `./check.sh --remote`, the host's `[commands] land_remote`, off this machine. Plain `./check.sh` runs on this machine only when the remote couldn't run. That is why the landing's gate is now listed as running plain `./check.sh` only "when its remote couldn't run".
- I dropped the earlier side's sentence that every landing runs `./check.sh` in full on this machine. 572 replaces it, so keeping it would contradict 572's spec.

**`docs/REFERENCE.md`** (the list of commands run with an agent's share of the machine)
- The list now holds `round_remote`, `factory.py check`'s remote, 572's `land_remote` and `bisect_remote`. On exit 75, `round_check`, `factory.py check`'s `check` or `bisect_check` runs here on a gate's share.
- I rewrapped the sentence so it reads as one.

I left nothing alone that I'd flag.

## Evidence

```
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/CONTRIBUTING.md docs/REFERENCE.md
$ uv run --quiet --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
137 passed in 1.77s
```

The grep and the pytest run were one Bash call, which exited 0. The grep is negated, so its exit 0 means no conflict markers remain in either file.
