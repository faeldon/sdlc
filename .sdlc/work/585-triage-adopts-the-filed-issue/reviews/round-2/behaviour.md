VERDICT: PASS

The change kept from round 1 was that R11's `issue` signal depended on issue-body text the filer can edit. The rework fixes it. I found nothing else to change.

## Notes

- **The kept security change.** It named two ways for the filer to clear `filed`. Both are now covered:
  - **Entry decides.** `filed_by_someone()` returns true when the seed's entry comment, which the filer can't edit, says the seed was filed from that issue (`filed_from_itself()`). That holds even if the filer deletes `<!-- sdlc:filed -->` or plants a seed marker in the body.
  - **Ledger record.** `open-seed` and autopilot's `open_seed` now call `record_own_issue()`, which appends the change's own issue number to the records ledger. `intent_closes()` takes the union of the ledger and the working copy, so `land_signals()` still adds `issue` if a branch or the filer edits the number away. `landing.py` also adds `issue` when `filed_unread` is set, so a register it can't read counts as a signal.
- **D4.** A change opened by hand with `/sdlc:intent` and then built by the factory gets no ledger record. Its `filed` rests on the entry, which the filer can't edit. This is logged in `decisions.md` and is the trust the landing already gives a branch's `preflight`. I did not raise it again.
- **`intent-leaves-its-own-issue-off-closes`.** I expect it to pass. Round 1 matched the sentence in `skills/intent/SKILL.md`, and the rework didn't touch that file.
- **`triage-says-it-adopts`.** I expect it to pass. Round 1 counted 3 of each phrase in `skills/triage/SKILL.md`, and the rework didn't touch that file.
- **`reference-names-the-filed-issue`.** I expect it to pass. I re-grepped `docs/REFERENCE.md` after the rework. "held on that issue itself" and "no second issue" each appear 3 times (the check needs 2). "body is never read" and "kept below `<!-- sdlc:filed -->`" each appear once.
- **`contributing-names-the-tracker-calls`.** I expect it to pass. Round 1 matched all three strings in `docs/CONTRIBUTING.md`, and the rework didn't touch that file.
- I ran none of the checks themselves.
- The spec's manual steps need a real GitHub repo and a second account, so I couldn't run them.

## Evidence

- **Gate.** `build/round-2.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`, exit 0). I did not run the gate again.
- **Code read.** I read the rework's diff in `factory.py`, `autopilot.py` and `landing.py`, and `register_github.py`'s `filed_from_itself()` and `filed_by_someone()`.
- **Tests.** I ran the tests the rework could affect, selected by name with `-k "own_issue or filed or edited or planted or adopt or closes"`, from `tests/test_register_github.py`, `tests/test_factory_seed.py` and `tests/test_autopilot.py`. They cover:
  - adoption;
  - `closes:` leaving the change's own issue off;
  - autopilot recording the own issue in the ledger;
  - the `filed` signal.

  Result: 45 passed in 70.8s. `test_land.py::test_a_filed_own_issue_is_an_issue_signal` exists but wasn't in that run.
- **Where it holds.** `intent_closes()` includes the ledger's recorded closes, so the `issue` signal fires even with the issue body edited and `closes:` empty.
