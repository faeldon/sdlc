# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `run_probe()` takes the base branch's name from `factory._base(worktree)`, which reads `[git] base` from the change's own `.sdlc/config.toml`.

plugins/factory/scripts/landing.py:930: `run_probe()` takes the base branch's name from `factory._base(worktree)`, which reads `[git] base` from the change's own `.sdlc/config.toml`. A change that points it at another local branch would pick the tree its probe runs from. The design and `sdlc.py`'s `[cases] scope` both use the main checkout for this, so find `home = factory.main_checkout(worktree)` first and use `factory._base(home)` for the name, merge base and commit.

Evidence: plugins/factory/scripts/landing.py:930
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [important] [contract] `run_probe()` picks the branch it checks out by calling `factory._base(worktree)`.

plugins/factory/scripts/landing.py:524: `run_probe()` picks the branch it checks out by calling `factory._base(worktree)`. That function reads `[git] base` from the `.sdlc/config.toml` on disk in the change's own worktree, not from the base branch. So a change can choose which tree its probe runs in, which breaks R3 and the intent's rule that a change can't edit its own probe. Exploit: the change sets `[git] base = "<a local branch>"` in its worktree's config. `fork` and `commit` then both come from `refs/heads/<that branch>`, and `_base_tree()` checks out that branch's code. A change that was ejected from a train keeps its own committed code on its branch, which is exactly the re-landing case in #361. If it names its own branch, the probe runs the change's own edited version of the script, which prints `SDLC-PROBE: pass`. The probe signal disappears, `clear` turns true, the landing's yes approves itself, and autopilot lands the change without anyone seeing it. The same trick also runs that branch's code from `land-check`, which runs with no prompt. `sdlc.py` doesn't have this hole: `_cases_report()` takes `trunk` from `load_config(home)`, where `home` is the main checkout. Fix: get the base from the main checkout (`factory._base(factory.main_checkout(worktree))`, or the trunk `cmd_land_check` already resolved from `root`), and use it for both `merge-base` and `rev-parse`. Add a test where the worktree's `.sdlc/config.toml` names the change's own branch as `[git] base` and the change edits the probe's script, and assert the base branch's answer still comes back.

Evidence: plugins/factory/scripts/landing.py:524
Class: security review, round 1
Disposition: fixed
By: security

## F3. [pre-existing] [contract] `_base_factory(root)` finds the base by calling `_base(root)`, which reads `[git] base` from the on-disk `.sdlc/config.toml` of whatever checkout `root` is.

plugins/factory/scripts/factory.py:884: `_base_factory(root)` finds the base by calling `_base(root)`, which reads `[git] base` from the on-disk `.sdlc/config.toml` of whatever checkout `root` is. `_land_readiness()` passes the change's worktree as `root` (landing.py:1906). So during `land`, `[land]` is read from whichever branch the change names, not always from the base branch: `auto` and `batch` today, and now `probe` too, for `land --by auto`. The fix is the same: resolve the base from the main checkout.

Evidence: plugins/factory/scripts/factory.py:884
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [contract] when `refs/heads/<base>` is missing, the unread text says `no merge base with 'x'`, even when the real cause is that the branch name isn't a local branch.

plugins/factory/scripts/landing.py:527: when `refs/heads/<base>` is missing, the unread text says `no merge base with 'x'`, even when the real cause is that the branch name isn't a local branch. Naming that cause would help a host debug it

Evidence: plugins/factory/scripts/landing.py:527
Class: security review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: security

## F5. [important] [correctness] R6 (and R7's "or can't read") has no test at the signal level.

tests/test_land.py: R6 (and R7's "or can't read") has no test at the signal level. Every unread case stops at `run_probe()` or `probe_answer()`, and no test names `the host's probe didn't read:`. If `land_signals()` added a signal only for `refused`, an unread probe would pass silently and `land --by auto` would go ahead, with every test still green. Add a parametrised test that runs `land_signals()` or `land-check` on unread answers (at least a non-zero exit and an unknown last line). It should assert a `probe` signal starting `the host's probe didn't read: ` and `clear` false, and that `_land_readiness(..., "auto")` refuses with it.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R3 and R4 can't tell the base branch's tip from the merge base.

tests/test_land.py: R3 and R4 can't tell the base branch's tip from the merge base. In `test_the_probe_runs_the_base_branchs_script` and `test_the_probe_gets_the_merge_base` the base never moves after the worktree is made, so the two are the same commit. Running the probe from the merge base's tree, or passing the tip as `{base}`, would pass both. After `_probed()`, commit a changed `probe.sh` on `main`, then assert the answer comes from the new script while `{base}` is still the old fork commit (and not `main`'s tip).

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] `test_the_probe_gets_no_loop_marker` says it checks for an empty stdin, but pytest's capture already makes fd 0 the null device, so `cat` returns even without `stdin=DEVNULL`; put a pipe or file holding text on fd 0 and assert none of it reaches the probe

tests/test_land.py: `test_the_probe_gets_no_loop_marker` says it checks for an empty stdin, but pytest's capture already makes fd 0 the null device, so `cat` returns even without `stdin=DEVNULL`; put a pipe or file holding text on fd 0 and assert none of it reaches the probe

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [nit] [correctness] nothing runs a probe that prints non-UTF-8 bytes, so dropping `errors="replace"` (R11) would crash `land-check` with every test green

tests/test_land.py: nothing runs a probe that prints non-UTF-8 bytes, so dropping `errors="replace"` (R11) would crash `land-check` with every test green

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F9. [nit] [correctness] R7 says `--by autopilot` starts no probe either, but only `person` is tested; `probe=by != "person"` would pass

tests/test_land.py: R7 says `--by autopilot` starts no probe either, but only `person` is tested; `probe=by != "person"` would pass

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F10. [nit] [correctness] nothing interrupts `communicate()`, so the `BaseException` arm that kills the probe's group on Ctrl-C could be removed unnoticed

tests/test_land.py: nothing interrupts `communicate()`, so the `BaseException` arm that kills the probe's group on Ctrl-C could be removed unnoticed

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [important] [correctness] `run_probe()` takes the base branch from the change's own `.sdlc/config.toml` (`factory._base(worktree)`).

plugins/factory/scripts/landing.py:931: `run_probe()` takes the base branch from the change's own `.sdlc/config.toml` (`factory._base(worktree)`). A change that sets `[git] base` to its own branch therefore has its probe run from its own tree, so its edited `probe.sh` answers instead of `main`'s. In my scratch host, `land-check` went from `refuses it: "answered by the script on main"` to `refuses it: "answered by the change's own script"`, and a `pass` there removes the signal altogether. The spec's R3 and the intent's constraint say a change can't switch off or edit its own probe. Resolve the base from the main checkout (`factory._base(factory.main_checkout(worktree))`) for both the merge base and the tip, and add a test where the change also edits `[git] base`. The spec's Design step 1 names `factory._base(worktree)`, but R3 is the requirement it has to meet.

Evidence: plugins/factory/scripts/landing.py:931
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F12. [important] [context] the rewritten `[cases] scope` sentence says scope and `[land] probe` are "the host commands a command granted with no prompt runs".

AGENTS.md:295-299: the rewritten `[cases] scope` sentence says scope and `[land] probe` are "the host commands a command granted with no prompt runs". That is false. The factory's skills also grant `factory.py gate *` and `precheck *` (build) and `train *` (land) with no prompt, and these run the host's check, acceptance checks and build. The old sentence was limited to a `READ_ONLY` command, and the rewrite dropped that limit. Edit it to read: "…the change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which `land-check` runs the same way (365), the only host commands a read-only reading (`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; …)".

Evidence: AGENTS.md:295-299
Class: docs review, round 1
Disposition: fixed
By: docs

## F13. [pre-existing] [context] the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages).

plugins/factory/README.md:209: the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages).

Evidence: plugins/factory/README.md:209
Class: docs review, round 1
Disposition: recorded
By: docs

## F14. [nit] [context] the parenthetical listing what counts as a risk signal doesn't name the `[land] probe` refusing or not reading.

plugins/factory/README.md:209: the parenthetical listing what counts as a risk signal doesn't name the `[land] probe` refusing or not reading. Lines 159-168 do say it, so add it here too.

Evidence: plugins/factory/README.md:209
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F15. [nit] [context] autopilot's "What it holds" list doesn't include a change the host's probe flagged, which is now held (line 168 says so).

plugins/factory/README.md:968: autopilot's "What it holds" list doesn't include a change the host's probe flagged, which is now held (line 168 says so). Add it beside the skills' cases clause.

Evidence: plugins/factory/README.md:968
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F16. [nit] [context] the lists of host commands here and at line 314 ("the factory's other host commands") don't name the landing probe.

docs/REFERENCE.md:282: the lists of host commands here and at line 314 ("the factory's other host commands") don't name the landing probe. The probe does get the same environment and no `SDLC_CPUS`.

Evidence: docs/REFERENCE.md:282
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F17. [pre-existing] [correctness] `_base()` reads `[git] base` from the `.sdlc/config.toml` on disk in whatever checkout it's given, and `_base_factory()` reads `factory.toml` from that branch.

plugins/factory/scripts/factory.py:1276: `_base()` reads `[git] base` from the `.sdlc/config.toml` on disk in whatever checkout it's given, and `_base_factory()` reads `factory.toml` from that branch. `cmd_land` passes the change's own worktree (`_land_readiness()`, then `load_config(root)`), so a change that names its own branch as base can choose the `[land]` settings its `land --by auto` recheck reads, `probe`'s command string included. `run_probe()`'s tree now comes from the main checkout, and `land-check` run from the main checkout is unaffected. Fix: have `_base()`, or `_base_factory()`, take the base branch's name from `main_checkout(root)`. I found this by reading the code and didn't run it.

Evidence: plugins/factory/scripts/factory.py:1276
Class: code review, round 2
Disposition: recorded
By: code

## F18. [pre-existing] [contract] `_base_factory(root)` gets the base from `_base(root)`, which reads `[git] base` from the `.sdlc/config.toml` on disk in `root`.

plugins/factory/scripts/factory.py:884: `_base_factory(root)` gets the base from `_base(root)`, which reads `[git] base` from the `.sdlc/config.toml` on disk in `root`. The train's readiness recheck (`landing.py:3181`, `_land_readiness(tree, …)`) and `land_signals`' `behind` text (`landing.py:1057`) pass the change's own worktree as `root`. A change that names its own branch as `[git] base` therefore has that recheck read its own `factory.toml`: its own `[land]` settings (`probe` and `auto` included), `[review]` and so on. The gate the person or autopilot approves on is `land-check` from the main checkout, which resolves the base properly, so this only weakens a second line of defence. Fix: resolve the base in `_base_factory()` (and `_base()` where it chooses policy) from `main_checkout(root)`.

Evidence: plugins/factory/scripts/factory.py:884
Class: security review, round 2
Disposition: recorded
By: security

## F19. [nit] [contract] when `refs/heads/<base>` is missing, the unread text says `no merge base with 'x'`, even when the real cause is that the branch name isn't a local branch.

plugins/factory/scripts/landing.py:938: when `refs/heads/<base>` is missing, the unread text says `no merge base with 'x'`, even when the real cause is that the branch name isn't a local branch. Naming that cause would help a host debug it

Evidence: plugins/factory/scripts/landing.py:938
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security
