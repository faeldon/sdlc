VERDICT: PASS

Both changes kept last round were made. The gate record for round 2 reads `GATE: PASS` (`./check.sh`, exit 0).

- **Taken-seed test:** `tests/test_factory_seed.py:578` is `test_open_seed_refuses_a_seed_taken_since_shown`. It runs `_opened()`, then `_refusal_case(root, "taken")`, which makes an open change take the seed. It spies on `_sdlc`, then asserts:
  - `cmd_open_seed` exits 1 with "no longer an open seed".
  - The only `_sdlc` call is `status`, so `new` never ran.
  - No `opened` file was written.
  - The seed folder and its `intent.md` are still there.

  Removing the re-read of `next_up` would let `new` run, so the test would fail.
- **Docs:** `docs/FEATURES.md:95` now says build also accepts a seed's register id. It drafts the intent, and a Tier 2's spec, privately, and opens the change only after the one yes.

I ran no tests myself and rely on the gate's record.

## Notes
- Both of my round-1 nits are still true.
- NIT: tests/test_factory_seed.py:179: the `ignored` case sets up `.gitignore` and the index by hand, so it passes only if `check-ignore` reads the index. The docstring says so; fine, but a second case with an untracked register would pin the other path {tests S low}
- NIT: tests/test_factory_seed.py:645: R10's order assertion (`new`, `sync`, `rm`) spies on `shutil.rmtree`, so it breaks if the implementation switches to another removal call {tests S low}
- There are no `checks.md` sections to review in this round.
