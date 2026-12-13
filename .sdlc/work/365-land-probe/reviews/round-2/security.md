VERDICT: PASS

## Notes

All four changes kept from round 1 that fall under this pass were made. The rework adds no new Critical or High finding.

**Kept changes, checked against the code:**
- **C1, the probe's base comes from the main checkout.** Done. `run_probe()` (`plugins/factory/scripts/landing.py:934-939`) now gets `home = factory.main_checkout(worktree)` and `base = factory._base(home)`. It uses that base for both `merge-base` and `rev-parse`, and checks out the tree from `home`. A change's `[git] base` in its own worktree no longer chooses which tree the probe runs in. This now matches how `sdlc.py`'s `_cases_report()` resolves the trunk. `test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe` covers the exploit I described: the worktree's config names `change` as its base, the change's `probe.sh` passes itself, and the main branch's refusal still comes back.
- **Signal-level test for an unread probe.** Done. `test_an_unread_probe_is_a_signal_that_stops_an_auto_landing` runs two cases, a non-zero exit and an unknown last line, through `cmd_land_check`. It asserts that the signal starts with `the host's probe didn't read: `, that its kind is `probe`, that `clear` is false, that the shown text carries the probe's line, and that `_land_readiness(..., "auto")` refuses with it.
- **Telling the tip from the merge base.** Done. `test_the_probe_runs_the_base_branchs_tip_given_the_fork` moves `main` after the fork, asserts that the tip differs from the fork, and checks that the answer comes from the tip's script while `{base}` is still the fork.
- **AGENTS.md wording.** Done, word for word: "…the only host commands a read-only reading (`preflight`, `land-check`) runs, each with no prompt…".

**Trust boundaries checked again:**
- The probe's command comes from `cfg["land"]["probe"]`. `factory._land()` reads it through `_base_factory()`, which runs `git show <base>:.sdlc/factory.toml`, so the probe's text comes from the base branch.
- `land-check` runs from the main checkout, both from the skill and from autopilot (`run_step(main, ["land-check", …], main)` at `autopilot.py:1282`). That makes its `clear`, the reading the yes approves itself on, come from the main checkout's base.
- The probe's output is still quoted and cut to 200 characters (`_their_words`). It still runs with `child_env()`, an empty stdin, its own process group, and a timeout.

**PREEXISTING:**
- PREEXISTING: plugins/factory/scripts/factory.py:884: `_base_factory(root)` gets the base from `_base(root)`, which reads `[git] base` from the `.sdlc/config.toml` on disk in `root`. The train's readiness recheck (`landing.py:3181`, `_land_readiness(tree, …)`) and `land_signals`' `behind` text (`landing.py:1057`) pass the change's own worktree as `root`. A change that names its own branch as `[git] base` therefore has that recheck read its own `factory.toml`: its own `[land]` settings (`probe` and `auto` included), `[review]` and so on. The gate the person or autopilot approves on is `land-check` from the main checkout, which resolves the base properly, so this only weakens a second line of defence. Fix: resolve the base in `_base_factory()` (and `_base()` where it chooses policy) from `main_checkout(root)`.

**Nit raised again (still true):**
- NIT: plugins/factory/scripts/landing.py:938: when `refs/heads/<base>` is missing, the unread text says `no merge base with 'x'`, even when the real cause is that the branch name isn't a local branch. Naming that cause would help a host debug it {robustness S low}

**What I checked and ran:** I read the reworked `run_probe()`, `land_signals()`, `_land_readiness()`, the train's readiness call, and `factory._base`, `_base_factory`, `_land` and `main_checkout`. I read the new and changed tests in `tests/test_land.py` and the AGENTS.md diff. I read the round's gate record, `build/round-2.gate.md`: PASS, `Scope: round`, exit 0. I didn't run the gate or any tests myself.
