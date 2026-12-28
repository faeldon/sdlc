DECISION: READY

**Why:** All five round-1 reviews (code, test, security, behaviour, docs) are `VERDICT: PASS`. Each of R1–R15 has a named test, and the round gate passed. Both `checks.md` sections read as sound. They were read, not run. The `landing.py` edit is small, covering its nit reading and the `write_findings()` condition, and it commits and pushes nothing new. The one open default is settled by the spec.

**Open items:** None. No CHANGE is open. The reviewers left three low nits, all kept in `findings.md`:
- code: `factory.py` `_outside_file()` compares a resolved path with an unresolved folder.
- security: `patch_fixed_nits()` reads the unvouched `findings.md`.
- docs: a short wrapped line in the factory README's shots sentence.

**Decisions to confirm:**
- SETTLED: D1: The spec says a set-aside word "never changes how the list reads a program or a flag" (R10 and *The slot rule*). A placeholder keeps every word in place, so `git <file> log` stays held. Removing the word would shift the subcommand. The code review and security review both confirmed the placeholder, and the R10 test pins it.

**What the person should see at the landing:**
- SHOWN: 560 R4's assertions flip on purpose. A read naming a regular file outside the working folder is now slot-free, in `test_paths_are_judged_from_where_the_command_runs` and `test_any_other_sed_or_ls_holds_its_slot`. The spec names this as the intent's outcome. The test reviewer didn't read those flipped assertions.
- SHOWN: `patch_fixed_nits()` reads the worktree's `findings.md`, which a builder could edit. The worst case is one low-value nit left unfiled. A high-value or `L` nit is still carried to notes. The security review rated it Low.
- SHOWN: `plugins/factory/scripts/landing.py` is a `[review] sensitive` path, with a small diff.
- SHOWN: the approver's `- SHOWN:` note on the fixed nit is left as written, by the spec's design.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py`: `cmd_agent()`, `own_report()`, `slot_free()`, `_outside_file()`, `patch_fixed_nits()` and `shots()`.
- Next, `plugins/factory/scripts/patch_round.py`: `unbuilt_in_report()`.
- Next, the `landing.py` nit reading.
- Then the 560 R4 test flips in `tests/test_machine.py`.
- No published interface is touched that needs approval. The doc edits in `docs/REFERENCE.md`, the factory README and `MACHINE.md` follow R11 of the approved spec.

- PERSON: on a host, run a patch round whose builder writes its own report. `/sdlc:status` should then show no `build answers`, and the landing should list no fixed nit under "Agents' nits to file". The person runs this.

- IMPACT: patch — a builder's own report is no longer lost, reads of outside regular files no longer wait for a slot, and fixed nits are no longer filed. Nothing is renamed or removed.

`notes.md` doesn't exist, so there are no undone items. No irreversible paths were named in the prompt, so no recovery lines are given.
