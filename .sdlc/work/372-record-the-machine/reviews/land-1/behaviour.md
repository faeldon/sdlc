VERDICT: PASS

The change works end to end after the rebase. In a scratch repo I took two hand-built changes from `new` to `close`:

- **Close line:** the second `Close` commit has `Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd`, which matches this machine's own readings. It comes after the other measuring lines, with only close's `Sdlc-Base` following, as D2 settled.
- **Retrospective:** `pipeline.classes` lists that one class with 2 changes, and `unknown` is 0.
- **Checkout:** the scratch repo's main checkout was left clean.

With no factory change there, the scratch run doesn't reach the split by class or the mix note. The named tests cover those, and all 52 selected tests passed.

## Notes

**`checks.md`, read but not run**
- `## The machine line is documented`: I expect exit 0. `scripts/metrics.py`'s docstring and `docs/REFERENCE.md`'s *Metrics* name `Sdlc-Machine`. *Retrospectives* names `Sdlc-Machine`, `by_class`, `gates.mix`, `core_seconds` and `cpu_per_run`.

**For the person at the landing**
- **The spec's "own look" command fails as written.** `spec.md`'s Verification says `sdlc.py retro --json`, but `retro` has no `--json` flag and exits with "unrecognized arguments". Run `sdlc.py retro` without it, which prints JSON. This is a slip in the spec's text, not in the code.
- **Your two directions are not in the class hash.** It covers cores, memory and architecture only, with no CPU model or OS name. This follows the answered D1 in `decisions.md`, which I treat as settled.

**Not run**
- **The whole suite:** `build/land-1.gate.md` records this landing's gate (`./check.sh`, build `e3a8241d`) as PASS.
- **`retro` on this repo:** I used the scratch repo instead.
- **First scratch run:** it stopped at the `--json` flag above, after both closes had succeeded. I removed the flag from my script and ran it again in a new directory.

## Evidence

$ S=<tmp>/tmp.oHBOrHtshk; perl -pi -e 's/retro --json \|/retro |/' "$S/e2e.sh"; mkdir "$S/b"; sh "$S/e2e.sh" "$PWD" "$S/b"
$ uv run --group dev pytest -q -n 1 tests/test_retro.py tests/test_metrics.py tests/test_archive.py tests/test_sdlc.py -k "machine or class or mix or per_core or times_a_factory_change or close_output"
$ grep -n '^## \|Sdlc-Machine\|by_class\|gates.mix\|core_seconds\|cpu_per_run' docs/REFERENCE.md
