VERDICT: PASS

- NIT: plugins/factory/scripts/patch_round.py:762: a sensitive path holding a newline would write a `TERMS:` line `read_patch_ask()` can't read. `patch_state()` would still call the round running while `patch_asks()[k]` raises `KeyError` in `patch_verdicts()`; reject or escape such a path in `open_train_round()` {robustness S low}

## Notes

All three changes kept from round 1 are made.

- **Security C1 (the builder could rewrite review replies): fixed.**
  - **The record.** `record_review_build()` now writes two lines to `<name>.build` and vouches for them: the build the session read, and the reply's hash as `cmd_agent` wrote it.
  - **The check.** `_reply_current()` compares both lines. A reply rewritten after its record now reads as missing, so the reviewer is asked again. This holds even after a flake, when `patch-fix` changes nothing and the build id stays the same.
  - **`verified.md`.** `_train_verdicts()` weighs it only when it was recorded for the current build. One the script never recorded, or one rewritten after its record, sends the round back to `arbitrate`. That also stops an old `verified.md` from an earlier build being reused.
  - **Which sessions record.** `cmd_agent` records for `patch-review`, `patch-arbitrate` and any `patch-mend` but the builder's, so a mended reply still counts.
  - **When.** The build is read when the session starts (`review_build()` before `_claude()`), not after it ends. Reviewers and the arbiter have no Write, so the hash is of the script's own write.
- **Docs C2 (the hook sentence): restored.** `git diff AGENTS.md` no longer touches the factory block. The hook sentence is back as it was on base. The 581 sentence now sits in the Autopilot block beside `NO_PATCH_AUTOPILOT`.
- **Docs C3 (two over-long README lines): rewrapped.** The only changed README lines over 100 columns now are table rows.

**Low, Info: what's left after the fix.**
- **The ledger.** A same-user process can still append its own lines to the records ledger, which sits in the git common dir. A builder with Bash could in principle forge a `.build` record that way. Every vouched record in the factory has this limit, so it is not new here, and the hash binding closes the accidental-edit and casual-rewrite path the round-1 finding described.
- **A deleted reply.** If the builder deletes a reply or its `.build` file, the reviewer is only asked again, so the change fails safe.

**What I checked and ran.**
- I read `_train_verdicts()`, `_reply_current()`, `review_build()` and `record_review_build()` in `patch_round.py`.
- In `factory.py` I read `cmd_agent`'s recording path, plus `vouched()`, `_record_digest()` and `watched_texts()`.
- I read the AGENTS.md and README diffs, and the new tests.
- I ran the two new tests by name, `test_a_reply_rewritten_after_its_record_counts_for_nothing` and `test_agent_records_a_train_round_s_mend_and_verdict`: 2 passed.
- The gate record `build/round-2.gate.md` is green (`Scope: round`, exit 0). I did not run the gate.

**The nit.** `open_train_round()` still writes `TERMS:` lines from sorted paths and doesn't check them for a newline, so last round's nit still holds. The same goes for its `UNTRACKED:` lines, read with `-z`.
