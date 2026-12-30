VERDICT: PASS

## Notes

The spec's end-to-end path is a scratch repo whose base holds `land = "pr"` and then a commit that breaks the TOML. The change's own tests build that repo and run the real commands against it, so I ran those tests and read the diff. The change has no `checks.md`, so I had no checks to read or predict.

- **Close:** `_through_pr()` calls the new `sdlc._land_unread()` and returns True with a refusal when the base's committed config won't parse. This happens before any write. It is skipped when the branch is already merged into the base, which is correct, since that merge was made on a config that parsed. A change already proposed still takes the earlier `PROPOSALS` path first.
- **Missing config:** it still reads as the defaults. `_land_unread()` returns None when there is no config or no ref, and `test_a_base_with_no_config_still_lands_locally` pins it.
- **Release, `retro-commit`, `setup-commit`, register move, drop:** each calls `_base_land_refusal()` before choosing its route. The call is skipped when a proposal is already in flight, so an in-flight change can still finish.
- **Publish:** it refuses on an unparsable base config when the repo is versioned.
- **Factory:** `landing._base_land()` and `pr_refusals()` refuse in the same way. `through_pr()` itself returns False, which is documented, and the refusal comes from `pr_refusals()`.
- **Gate:** `build/round-1.gate.md` is PASS (`check.sh --round --remote`).

## Evidence

I read the diff against HEAD: `closing.py`, `sdlc.py`, `retro.py`, `landing.py`, the README and the tests.

I ran only the tests the findings rest on. The command was `pytest -n 2 -k "parse or unread or broken"` over `test_pull_request`, `test_release_pull_request`, `test_record_pull_request`, `test_register_move`, `test_land_pr` and `test_land`. The result was 26 passed, exit 0.

The new tests cover:
- a refused close;
- a refused drop;
- a base with no config still landing locally;
- the record commands refusing;
- a refused register move;
- a refused release;
- a refused publish.

I did not run the whole suite.
