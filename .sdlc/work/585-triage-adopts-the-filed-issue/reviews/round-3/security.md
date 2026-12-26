VERDICT: PASS

## Notes

**Round 2's kept change is done.** I checked each of its three parts:
- **The number is recorded while it can still be read.** `cmd_start` (factory.py:2589) and `cmd_agent` (factory.py:11184) now call `record_filed_issue()` next to `record_closes()`. It runs `sdlc.py closes` from the main checkout and writes the change's own number to the records ledger through `record_own_issue()` when the issue is reported as `filed`. It skips a change that takes no seed (`idea:` or `fixes:`), a repo whose register isn't on issues, and a number the ledger already holds. If the ledger can't be appended to, `start` and `agent` refuse.
- **Preflight errs towards the signal.** `_closes_report()` (sdlc.py:13936) now sets `filed_unread` ("#N isn't open in the register…") when `filed_by_someone()` returns None for a change that takes a seed. `land_signals()` (landing.py:1681–1684) treats both `filed` and `filed_unread` as the `issue` signal.
- **Tests cover it.**
  - `test_a_closed_own_issue_is_filed_unread` checks that closing the issue gives `filed_unread`, and that a change with no seed gets neither.
  - `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` runs `cmd_start` on a hand-opened change and checks the ledger records `[10]` once. It then closes the issue and checks that `land_signals` with an empty preflight still carries `issue`.
  - `test_an_agent_run_records_a_filed_own_issue_without_start` covers the `agent` path.

**Docs.** The reworked *Issues people file* text in REFERENCE.md now says what the code does: the entry decides, the body's mark only adds to it, `filed_unread` is reported with its reason, and the ledger timing is described. The factory README's ledger sentence says the same.

**Trust boundaries / STRIDE (round 3's reworked paths).**
- **Tampering by the filer.**
  - Editing the body: covered by the entry, as settled.
  - Closing the issue after `start`: covered by the ledger.
  - Closing the issue before `start`: covered by `filed_unread`, which comes from the intent's `idea:` line.
- **Spoofing and elevation through the new subprocess.** `_sdlc(["closes", …])` runs with no shell and stdin closed, from the main checkout. That means `_own_script()` doesn't hand the call to the branch's `sdlc.py`. It runs at `start`, before any agent has edited anything.
- **Injection.** None is new. The number comes from `int()` of the folder's prefix.

**Medium.**
- **One narrow gap is left.** It needs two things together:
  1. The filer closes their issue in the window between `/sdlc:intent` (or a gh outage at `start`) and the factory's `start`, so the ledger records nothing.
  2. The branch's intent later loses its `idea:` line, for example a builder steered by text in the filer's issue.

  Preflight would then see no seed and set neither `filed` nor `filed_unread`, so the landing could approve itself. In the same window, `no_confirm_why()` gets no `closes` and doesn't bar a `CONFIRM`. Each condition alone is covered.

  **Fix:** in `record_filed_issue()`, also record the number when `closes` reports `filed_unread` with the "isn't open in the register" reason. The intent's `idea:` is read at `start`, before any agent runs, so the record leans towards the signal and no longer depends on an `idea:` line the branch can edit.

**Low (carried from round 2, not a kept change).**
- **The stopped-run fallback is still there.** `view()` (register_github.py:343) still takes a seed id from the body marker (`elif said:`) when no entry has been posted yet. So a run that stops between `filed()`'s label and `post()`'s entry lets a planted `<!-- sdlc:seed:<other> -->` win `setdefault` until the rerun posts. `adoptable()` now refuses an issue that already carries a register mark, but not a body marker. **Fix:** ignore `said` on an issue that has a pending `adopt:<id>:<N>` key in `REGISTER_SENDS`.

**Info.**
- **Repeated network reads.** On a change that takes a member's seed, which is never `filed`, `record_filed_issue()` runs `sdlc.py closes` on every `agent` call, and each one reads from GitHub. This costs time, not safety.
- **D2 (Windows `\r\n`)** is unchanged. It is a fidelity issue and is logged in notes.md.

- NIT: plugins/factory/scripts/factory.py:5832: `record_filed_issue()` throws away the `closes` exit and output, so a `start` that couldn't read the register records nothing and says nothing. A line in `start`'s output, saying `filed_unread` now carries the signal, would make it visible {robustness S low}

**What I checked and ran.**
- **Read:** `decisions.md`, `notes.md`, round 2's security review, and the round-3 gate record (PASS, `Scope: round`, both attempts).
- **Diffs read:** `register_github.py`, `sdlc.py`, `factory.py`, `landing.py`, `autopilot.py`, `skills/intent/SKILL.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`.
- **Tests read:** the new ones in `tests/test_register_github.py`, `tests/test_land.py` and `tests/test_factory_decisions.py`.
- **Code traced:** `_sdlc()`, `intent_closes()`, `no_confirm_why()` and their callers.

I ran no gate or tests.
