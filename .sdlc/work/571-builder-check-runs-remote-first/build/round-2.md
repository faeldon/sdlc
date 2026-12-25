I've made both kept doc changes in `docs/CONTRIBUTING.md`. Only docs changed this round, no code, so there were no new tests to break and prove. The tests that read CONTRIBUTING.md, plus the no-local-names check, pass (313).

**Kept changes:**
- **`docs/CONTRIBUTING.md:92`:** the list of gates that get a gate's share in `SDLC_CPUS` now says `factory.py check` gets one only when it runs `check` here, after `round_remote` exits 75. I also reflowed the paragraph's lines that had gone past the wrap width.
- **`docs/CONTRIBUTING.md:140–141`:** the sentence now lists `factory.py check` beside CI, the landing's gate, ship and the hand gate as running plain `./check.sh`. A short clause says it first tries the remote round gate, and the "since 571" aside is gone. I reflowed the paragraph, including a sentence I'd pushed past the wrap width.

**Left alone:** one pre-existing 101-character line in that paragraph, which I didn't write.

**Unchanged from round 1:**
- **`plan.md`:** no changes.
- **`notes.md`:** still the one unticked line about the `Changed:` digest and `land_rest` reuse.

- DECISION: [default: spec] After a remote exit 75, run the full `[commands] check` here, not `round_check`? Going ahead with `check` unless told otherwise.
  - OPTION: full `check` — keeps a builder's local run what it was, as the Outcome and Approach say ("runs here as today"); a fallback costs the whole suite here
  - OPTION: `round_check` — the same as `gate`'s fallback and lighter; a builder's local full run would no longer be the whole suite
  - WHY: the intent's Outcome and Approach both say the fallback runs as today; the open question was left for this call

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_round_gate.py tests/test_remote_gate.py tests/test_registry.py tests/test_modules.py tests/test_nothing_local.py
$ git grep -n "factory.py check" -- docs/CONTRIBUTING.md
```
