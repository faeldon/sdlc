I wrote `plugins/factory/MACHINE.md`, the newcomer's guide to how changes share the machine, and linked it from the two contract docs. The full gate passed: ruff, formatting, 6381 tests passed with 76 skipped, and both plugins validate. Nothing is committed.

**What I built** (a Tier 1 docs change, no code):
- **`plugins/factory/MACHINE.md`**: the six parts in the intent's order:
  - the model: slots are a booking ledger, not a CPU fence; each kind of step has a weight; agents hold per command;
  - the admission path: slots free, then no memory pressure, then cores fitting (measured fit only), with the fixed weight as the fallback;
  - the queue, and why owed cores count as in use;
  - reading what you see: the board's strip, `status`'s `Machine` line, the four causes, and every `waiting for …` and place message;
  - worked cases, including the `1 of 10 slots in use` / `cores busy` case from 2026-12-17;
  - tuning, and where the evidence is.

  Each part points to the README bullet or REFERENCE.md section that states its rule. It leaves the contract's exact numbers to the contract; only the worked examples use numbers, as illustration. Messages are quoted as the code prints them today: the strip's text is from `scripts/board.html`, which a read-only sub-agent found and quoted for me.
- **`plugins/factory/README.md`**: one link, in the *One machine budget* bullet.
- **`docs/REFERENCE.md`**: one link, in *The machine's share: `SDLC_CPUS`*.
- **No doc list needed it.** No test lists the factory's top-level docs: `tests/test_feature_map.py` only reads its skills, and `docs/FEATURES.md` only names the README.

**Checks:** there are no suite tests, since no code changed. `checks.md` holds two acceptance checks, and both pass:
- `MACHINE.md` exists and both contract docs link to it;
- every `name()` the page cites is a real function in `factory.py` or `sdlc.py`, and `SLOT_WAIT`, `COMMAND_WAIT` and `CAUSE_WORDS` exist.

Neither check is a suite test that could have failed before the fix.

**`plan.md`:** written before the docs; what I built matches it. **`notes.md`:** nothing left.

**One thing to know:** the machine was saturated during this build. Several of my shell calls gave up with exit 75 after waiting about 5 minutes for a slot, so I read most files directly instead. It's the case the new page explains.

- UNTESTABLE: none

## Evidence

```
$ test -f plugins/factory/MACHINE.md && grep -q '](MACHINE.md)' plugins/factory/README.md && grep -q '](../plugins/factory/MACHINE.md)' docs/REFERENCE.md
$ for f in $(grep -o '`[A-Za-z_][A-Za-z0-9_]*()`' plugins/factory/MACHINE.md | tr -d '`()' | sort -u); do grep -q "def $f(" plugins/factory/scripts/factory.py scripts/sdlc.py || { echo "missing: $f()"; exit 1; }; done && for c in SLOT_WAIT COMMAND_WAIT; do grep -q "^$c = " plugins/factory/scripts/factory.py || { echo "missing: $c"; exit 1; }; done && grep -q '^CAUSE_WORDS = ' scripts/sdlc.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 417
```
