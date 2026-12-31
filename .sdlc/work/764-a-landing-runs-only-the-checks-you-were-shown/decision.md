DECISION: READY

**Why.** All five reviewers' round-1 verdicts are `VERDICT: PASS`, and none of them leaves a CHANGE open. The builder's report and the gate record show each of the five bugs fixed, each with a test that failed on the old code, and `factory.py check 764` green. The remaining findings F1–F5 are nits. F1 was recorded and F2–F5 were weighed minor. None blocks a landing, and nothing in the reviews suggests the intent was wrong.

**Open items.** None.

**Decisions to confirm.** D1 is an agent's `finding` line, not a blocking decision or a default. It needs no ledger line from me, and its yes at the landing records it as seen. The ledger has no other open lines.

- SHOWN: `factory._git_z()` reads a `\r` in a path as `\n`, which is D1. The new refusal still catches such a name but shows `\n`. Other callers of `_git_z()` get the wrong path. — worth seeing, since it's filed as a nit below.
- SHOWN: `tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit` fails when run inside an agent's session. It passes with `SDLC_FACTORY_AGENT_SESSION` unset, and the failure predates 764. — a person running the gate in a plain shell won't see it.
- SHOWN: Older train tests now ask the landing question first (`ask_first()`, `_asked()`). A person's `train --begin` is stricter: it needs a recorded question, or the change is left out. — this follows from the intent's rule that a person's begin always follows a recorded question.
- SHOWN: Nits F2–F5 are minor and unfiled. F2 is a read-twice race on the approver's record. F3 is a missing `edited` test case. F4 and F5 are README wording gaps. — information only.
- PERSON: Run `/sdlc-factory:land` once on a real batch that has acceptance checks. Confirm a change whose `checks.md` was edited after the question is left out with `/sdlc-factory:land <NNN>` as its way on, and that an unedited one lands as before. — the end-to-end path the unit tests stub.

**For the person at ship.**
- Start with `plugins/factory/scripts/train.py`: `checks_unshown()` and `_train_begin()`, plus the final-JSON `released_problem`.
- Then `landing.py`: `read_only_command()` with its joined grep `-f` handling, `checks_clearance()`, and `write_shown()`.
- Then `factory.py`: `unread_ask()` and the `land-checks` filing through `_vouch()`.
- Then `patch_round.py`: the refusal of file names containing a line break.
- No published interface needs the person's approval. The intent says it adds no setting, command or question, and it adds one field to the landing's own `sdlc-factory-land-shown.json` record.

- IMPACT: patch — it stops a landing running unshown checks and fixes a stuck patch round and a dropped error, with no new setting, command or question for anyone holding the previous release.

**Each undone item's disposition.**
- UNDONE: `factory._git_z()` reads git's `-z` output through a text-mode call, so universal newlines turn a `\r` in a path into `\n`: its docstring says "read as git printed them", which isn't so for such a name. 764's patch-round refusal still catches it (as `\n`), but shows the wrong character, and every other `_git_z()` reader gets the wrong path. Reading with `newline=""` (or bytes) in `_git_call()`'s `z` mode would fix it for all. → nit: plugins/factory/scripts/factory.py: read `_git_z()` output with `newline=""` so a `\r` in a path survives {robustness S med}
- UNDONE: `tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit` fails when run inside an agent's session: its `monkeypatch.undo()` also undoes the `as_the_person` fixture's removal of `SDLC_FACTORY_AGENT_SESSION`, so its `--by person` begin is refused. With that variable unset it passes, as it did before 764. → nit: tests/test_train_gate.py: stop `monkeypatch.undo()` restoring `SDLC_FACTORY_AGENT_SESSION` in the put-back patch test {robustness S med}
