VERDICT: PASS

I found no CHANGE lines. Each edit matches the code and the spec's six problems.

- **REFERENCE.md audit name:** The `check` to `vet` swaps are all about the audit. The only `sdlc.py check` mentions left are the rename note at lines 639–641, which are correct. I left `[commands] check` alone, as the intent says.
- **Guard (REFERENCE.md and `guard.py`):** The new "reword it" advice appears in the REFERENCE.md bullet, the `guard.py` module docstring and the deny reason, and `tests/test_guard.py` pins it. The three agree.
- **Factory README:** The risk-signal list now includes a person's step and `[land] behind`. `mode` and the deprecated `gate_jobs` moved above `[light]`, so a host that copies the block no longer sets `light.mode`.
- **`checks.md` note:** `templates/checks.md` and the builder.md copy of the template are identical.
- **Spec-writer bullet:** It now says "test or check".

## Notes
- NIT: plugins/factory/agents/spec-writer.md:41: the reflowed bullet leaves one long line ("draft, and a test fails if a second row appears", not "drafts should work". If you can't write a checkable). A rewrap would tidy it. {docs S low}
- Done well: the template note and the builder.md embedded copy changed together. The guard's wording is the same in the code, its docstring, the reference and the test.
- I read the diff, `intent.md`, and the doc passages around each hunk (the factory README's risk-signal list, REFERENCE.md's gate_jobs mentions). I grepped AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md for leftover `sdlc.py check` or "`check` reports" wording. My first shell call was refused for slot shortage, so the git commands ran in a later call.
- I did not read `spec.md` or `plan.md`. This is a Tier 1 change, so it has only `intent.md`, which I did read.
- Unsure: I did not check whether `gate_jobs`'s removal version, 1.16.0, matches `RETIRED_KEYS`. The diff only moved that text.
