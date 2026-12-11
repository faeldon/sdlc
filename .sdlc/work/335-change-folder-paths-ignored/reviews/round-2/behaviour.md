VERDICT: PASS

## Notes

**Kept changes:** both are made in `tests/test_folder_ignores.py`.
- **R9:** `test_ship_refuses_an_ignored_plugin_file_no_probe_names` ignores only `round-2.md`, a name no probe holds. It asserts exit 1, the path and rule, `Not stamping.` and nothing staged.
- **R10:** `test_ship_ignores_a_hidden_ignored_file` now also ignores and writes a top-level `Thumbs.db`. It asserts that ship exits 0 and doesn't stage it.

I didn't repeat the builder's mutation checks (forcing `_ours` each way), since that means editing the code.

**Tests run:** the new test file and the factory landing's named test passed (16 tests).

**End to end, in a scratch repo whose `.gitignore` holds `runs/`:**
- `new` exited 1 and named `.gitignore:1`, `runs/` and the probe path.
- `config` listed three hits in `work.ignores` and carried the same sentence in `warnings`.
- `vet --strict` exited 1 with the one `ignored` problem.

I didn't repeat round 1's `ship`, `status` and `readiness` runs by hand, because the rework changed no code.

**Gate:** `build/round-2.gate.md` records a pass, with round scope.

**checks.md:** the change has none, so there were no acceptance checks to read.

**D1** (ship skips the check outside a git checkout) is already an open default in `decisions.md`, so I haven't raised it again.

**Not run:** the person's check on the Windows host in the spec's Verification.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
$ mktemp -d /tmp/beh335r2.XXXXXX
$ git init -q -b main /tmp/beh335r2.egU65z/repo && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335r2.egU65z/repo/.gitignore && git -C /tmp/beh335r2.egU65z/repo add -A && git -C /tmp/beh335r2.egU65z/repo -c user.name=t -c user.email=t@t commit -qm init
$ cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
$ cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py config
$ cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py vet --strict
