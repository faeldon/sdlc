DECISION: READY

## Why
Every requirement, R1 to R9, has code and a test that fails without it, by the code, test and docs reviewers' account. All four reviewers passed in round 1, and the gate record shows `GATE: PASS` from `./check.sh`. The comparison and the one-reviewer routing are pinned by tests that run with no person present. The two paid steps (the `decide` and `build` cases, and the scratch factory run) cover what the model writes, which no repo test can run, so neither stands in for a test the repo could run. I treat both as done at the landing. I read the review files, not the diff, and ran nothing myself.

## Open items
- None. There are no unresolved CHANGEs, and no Critical or High findings. `findings.md` holds four nits, F1 to F4, three of them already marked minor.

## Decisions to confirm
- None. This change has no `decisions.md`, so there are no open defaults or blocking lines.

## For the person at ship
- Look first at `plugins/factory/scripts/factory.py`: `answer_version()`, `read_ledger()`'s `version` key and `cmd_ask()`'s kept-default comparison. Next, check `version_mismatches()`, and the review branch of `_task_prompt()` that picks the one reviewer to tell. The reviewers flagged `(state.get("answered") or state)["reviewers"]` there (F1, F3).
- At the landing, do the two paid steps the builder named:
  - Run `sdlc.py run-cases` for `decide` and `build`. Check that a `decide` case approving an artifact records `→ decided: … @ <version>`.
  - Run one factory run on a scratch change. `decide` records `approved @ v2`, and the builder reports `- VERSION: D1: v1`. The code reviewer raises the CHANGE and the arbiter keeps it. The rework reports `- VERSION: D1: v2`.
- No published interface is touched that the person hasn't approved. The spec's *Contracts touched* names the ledger line shape, which stays unchanged. `scripts/factory_records.py` is untouched.

- IMPACT: minor — someone holding the previous release can newly record the version approved on a decided line, hand it to the builder, and have a mismatch flagged in review. An unversioned ledger behaves exactly as before.

## Each undone item's disposition
- None. There is no `notes.md`, so no unticked `- [ ]` items.
