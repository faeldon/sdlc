DECISION: READY

**Why:** Every outcome bullet in the intent has code and a test that fails without it, by the reviewers' account. They cover close and `close --check`, drop, release, publish, the retro, setup and register-move commits, the base with no config, and the factory's copy. All five reviewers returned PASS, and round 1's gate is green. No Critical or High finding is open. The one Medium-value item, F3, is recorded in `findings.md`.

**Open items**
- None. Every nit is dispositioned `minor` or `recorded` in `findings.md`, and `notes.md` doesn't exist, so nothing is undone.

**Decisions to confirm**
- SETTLED: D1: The spec settles it. The intent asks for a refusal before any write. Its Constraints require the factory's copy (`landing.through_pr()`) to be checked and kept in step. The change's own broken config stays a warning, so only the base-tip half of 452 R3 changes. The code and tests show this: `pr_refusals()` refuses before the question and `test_land_pr.py` has an `_unparsable` case.

**What the person should see at the landing**
- SHOWN: `land-check` now refuses when the base tip's config won't parse, where 452 R3 showed a `commands` warning on the batch. — This is a visible change to the landing question's behaviour. `test_land.py::test_an_unparsable_config_is_a_commands_signal` was updated to match.
- SHOWN: F3 (`scripts/closing.py:2239`) is recorded and not fixed. `_config_at(main, trunk)` reads the bare branch name, while the new check reads `refs/heads/{trunk}`. A local tag named like the base branch could split the two reads. — The unqualified read predates this change. Only someone who can already merge could exploit it.
- SHOWN: `_base_land()` still returns `local` for an unparsable config, and only each caller's `_base_land_refusal()` call stops it. — A future caller could forget the call. The docstring says so.
- SHOWN: No test pins the factory's refusal wording to `sdlc._land_unread()`'s wording. Each side's test asserts the "won't parse" phrase.

**For the person at ship**
- Look first at `closing._through_pr()` in `scripts/closing.py`: the new refusal, and the order of its checks. A change already proposed or already merged is checked before the refusal, so it still finishes.
- Also look at `sdlc._land_unread()` and `_base_land_refusal()` in `scripts/sdlc.py`, and `landing._base_land()` and `pr_refusals()` in `plugins/factory/scripts/landing.py`.
- The diff adds no published interface. It adds no key, flag or command.

- IMPACT: patch — nothing new is offered and no key, flag or command changed. A host on a broken committed base config now gets a refusal where it used to land locally.
