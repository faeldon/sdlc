VERDICT: PASS

No Critical or Required findings.

## Notes

**Requirements from the intent's Outcome**
- **Fenced prompt lines don't count:** `is_unfilled()` now skips them, so `vet`, `artifact_gaps()`, `ship`, `status` and the board all get the fix through this one function. `test_is_unfilled_skips_a_fenced_example` covers it.
- **Prompts outside a fence still make a scaffold:** `test_is_unfilled_counts_the_prompts_around_a_fence` covers it. It has two prompts outside the fence and two inside, not the one inside the intent described. It tests the same thing.
- **The factory's copy reads a fence the same way:** the pin now checks `FENCE_RE` and compares `_scaffold()` with `is_unfilled()` on fenced texts.
- **`checks.md` exception:** without it, the untouched `templates/checks.md` would read as written, because one of its two prompts sits in the `sh` fence. It has its own test and is already filed as D1. The factory's copy doesn't need it, since each `_scaffold()` caller I found reads a spec.

**Contract**
- The `AGENTS.md` sentence was reworded in place, and the Architecture section is still 400 lines.
- `factory.py` still doesn't import `sdlc.py`.
- A search of `templates/` and `defaults/` for fences found only `checks.md`'s real one and quoted `> ` fences, which `FENCE_RE` doesn't match.

**Optional**
- An unclosed fence now hides the rest of the file from the count. This matches `open_items()`, and the intent's open question proposed it.

**Done well:** the builder found that following the Approach literally would have broken the intent's own template constraint. It recorded that, and reused the factory's existing `FENCE_RE` instead of adding a second one.

**What I ran**
- `uv run --group dev pytest -q -n 2 tests/test_sdlc.py tests/test_factory_agent.py -k 'unfilled or scaffold'`: 11 passed.
- The round gate's record (`build/round-1.gate.md`) is PASS. I didn't run the gate or the whole suite.
