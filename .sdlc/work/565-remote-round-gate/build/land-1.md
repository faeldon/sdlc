All five files are resolved, and `tests/test_round_gate.py` passes (52 tests). I didn't run the full suite.

**What I kept from each side**
- **`check.sh`:**
  - **565 (this change):** `--round --remote` and the `remote_gate.py` block, with its exits of 0, 75 and anything else. `local_tests` wraps the lint, format check and pytest.
  - **564 (the change before it):** `--failed` and its `failed_gate.py` block. It sits before the remote block and keeps its early `exec`.
  - **Header and usage line:** merged. The case pattern is now `"$#:${1-}:${2-}"`. `--rest` stays as a flag run by hand, since 565 drops `land_rest`.
- **`.sdlc/config.toml`:**
  - **565:** `round_check = "./check.sh --round --remote"` and its comments. `land_rest` is dropped, as 565 specifies.
  - **564:** `bisect_check = "./check.sh --failed"` stays.
  - **`[review] sensitive` comment:** merged. It names 565's remote-gate helper and keeps the "register's own code (which close files through)" wording from the other side.
- **`.sdlc/SDLC.md` and `docs/CONTRIBUTING.md`:** I took 565's paragraph, which drops the "reuse the round's gate / `land_rest`" text. I then appended 564's bisect-prefix `--failed` paragraph, reworded only to fit the surrounding text.
- **`tests/test_round_gate.py`:**
  - **565:** the parametrized refusal test, which uses `_scratch_run` and checks that no step ran.
  - **564:** its two refusal cases (`--failed --round`, `--failed tests`) are added to that list, and the docstring now names `--failed`.
  - **Scratch run:** the env-var list now includes `STUB_EXIT` plus `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT`.

I dropped one 564 assertion: the old test also checked that the usage line names `--failed`. The new usage line does name it, but nothing asserts that now.

**Things I noticed and left alone**
- 564's wording in `AGENTS.md` and `docs/REFERENCE.md` may still describe `land_rest` reuse. I couldn't edit those files.

## Evidence

```
$ uv run --quiet --group dev pytest -q tests/test_round_gate.py -n 2
! git grep -n "^<<<<<<<" -- check.sh .sdlc/SDLC.md .sdlc/config.toml docs/CONTRIBUTING.md tests/test_round_gate.py
```
