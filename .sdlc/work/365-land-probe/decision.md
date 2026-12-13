DECISION: READY

**Why**

All five round 2 reviews pass. The five changes kept from round 1, including the hole where a change could choose which tree its own probe ran from, are fixed and tested, and I read `run_probe()` to confirm that one. The reviewers found code and tests for R1–R13; R14 rests on the round gate (`./round-check.sh`, PASS), with the full `./check.sh` still to run at landing.

**Open items**

None. No CHANGE is unresolved; what remains are minor nits and the pre-existing items below.

**Decisions to confirm**

None. The change folder has no `decisions.md`.

**For the person at ship**

- **Look first:** `run_probe()` in `plugins/factory/scripts/landing.py`. It takes the base branch from the main checkout, which departs from the spec's Design step 1; `plan.md` records why, and R3 requires it.
- **Host command with no prompt:** `land-check` now runs the base branch's `[land] probe` unprompted. You approved this in the spec's *Contracts touched* (⚠, "Where the factory runs a host's command").
- **A probe that runs files under `{checkout}`:** it runs the change's own code with no prompt. That is the host's contract, but the docs don't spell it out, as the security reviewer noted in round 1.
- **Other published interfaces, as approved in the spec:**
  - `[land] probe`, read from the base branch only (*Contracts touched*; R1).
  - The `SDLC-PROBE:` lines, `{checkout}`/`{base}` and the 60 s limit (R4–R6).
  - The new question clause and `Host's probe:` line (*Contracts touched*, the land skill's WAIT).
  - The autopilot hold and the `probe` signal kind (*Contracts touched*; R8, R10).
  - `land-check`'s `probe` key, added only on a flagged change. `plan.md` explains this departure from the Design, which keeps R2's unchanged output.
- **Not run by anyone:** the `/sdlc-factory:land` dialog, the spec's manual landing with no probe set, and the autopilot hold end to end (a named test covers the hold).

- IMPACT: minor — a host can newly set `[land] probe` to have the landing's question flag a change before any commit or gate; with the key unset nothing changes.

**Undone items**

Three of the four describe the same base-branch fault, so I propose filing it once.

- UNDONE: pre-existing: plugins/factory/scripts/factory.py:884: `_base_factory(root)` finds the base by calling `_base(root)`, which reads `[git] base` from the on-disk `.sdlc/config.toml` of whatever checkout `root` is. `_land_readiness()` passes the change's worktree as `root` (landing.py:1906). So during `land`, `[land]` is read from whichever branch the change names, not always from the base branch: `auto` and `batch` today, and now `probe` too, for `land --by auto`. The fix is the same: resolve the base from the main checkout. → bug: med: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py: A change's own [git] base can pick the factory.toml its landing recheck reads
- UNDONE: pre-existing: [context] plugins/factory/README.md:209: the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages). → bug: low: plugins/factory/README.md: The factory README's risk-signal list leaves out behind and a person's step
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:1276: `_base()` reads `[git] base` from the `.sdlc/config.toml` on disk in whatever checkout it's given, and `_base_factory()` reads `factory.toml` from that branch. `cmd_land` passes the change's own worktree (`_land_readiness()`, then `load_config(root)`), so a change that names its own branch as base can choose the `[land]` settings its `land --by auto` recheck reads, `probe`'s command string included. `run_probe()`'s tree now comes from the main checkout, and `land-check` run from the main checkout is unaffected. Fix: have `_base()`, or `_base_factory()`, take the base branch's name from `main_checkout(root)`. I found this by reading the code and didn't run it. → dropped: the same fault as the factory.py:884 item, filed as one bug
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:884: `_base_factory(root)` gets the base from `_base(root)`, which reads `[git] base` from the `.sdlc/config.toml` on disk in `root`. The train's readiness recheck (`landing.py:3181`, `_land_readiness(tree, …)`) and `land_signals`' `behind` text (`landing.py:1057`) pass the change's own worktree as `root`. A change that names its own branch as `[git] base` therefore has that recheck read its own `factory.toml`: its own `[land]` settings (`probe` and `auto` included), `[review]` and so on. The gate the person or autopilot approves on is `land-check` from the main checkout, which resolves the base properly, so this only weakens a second line of defence. Fix: resolve the base in `_base_factory()` (and `_base()` where it chooses policy) from `main_checkout(root)`. → dropped: the same fault as the factory.py:884 item, filed as one bug
