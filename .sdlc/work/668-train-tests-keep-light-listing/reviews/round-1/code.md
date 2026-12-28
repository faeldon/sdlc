VERDICT: PASS

I found nothing that needs changing. The only requirement worth a tracing pass was the intent's Outcome, since this Tier 1 change has no `spec.md`. I didn't run any tests myself.

## Notes
- **What is covered:** Every site in `tests/test_train.py` that wrote `.sdlc/config.toml` whole now builds its text through the new `_config(body, light=True)`. The sites are 3101, 3702, 4711, 5306, 5438, 5494, 5522, 5661, 5755, 5791, 5826, 5851, 5884, 5886 and 6995. `_repo()` uses the same helper, so the listing still goes first and a key appended after it still lands under `[commands]`. The two changes' own configs (`own`, at 5791 and 5886) keep the listing too.
- **Full depth is named:** Two places need the full depth, and each says why. `_build_repo` passes `light=sensitive is None`, with a comment. The marshal-prompt test uses `light=False` with a comment, because it asserts `bb.txt` is a sensitive path.
- **New test:** `test_a_config_written_whole_keeps_the_light_listing` would fail without the helper. It parses the result with `sdlc.load_config`. It checks the listing is present and that an appended key lands under `[commands]`. It also checks that `light=False` returns the body unchanged.
- **Scope:** The diff touches `tests/test_train.py` only.
- **Gate:** The gate record `build/round-1.gate.md` says PASS.
- **Not checked:** I didn't open the sites that only edit an existing config (904, 4725, 7131, 7275, 8887, 9766), since they don't write one whole. I also didn't check that nit 2026-12-28-35 is retired in `entries.md`.
