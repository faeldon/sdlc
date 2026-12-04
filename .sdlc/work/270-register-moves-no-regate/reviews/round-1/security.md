VERDICT: PASS

## Notes

**Trust boundaries and what an attacker could do.** The only new outside input is the base branch moving under a running train. Someone who can push to the base, or run `inbox-commit` in another session, decides what that move contains. The change trusts such a move without a new gate or review only when it is register-only. Taking each kind of threat in turn:

- **Tampering by mixing code into a "register" move.** `register_only()` compares the tree the train expected with the new tip, not the commits' subjects or paths. Any path other than `.sdlc/work/inbox.md` sends the move to `_train_moved()`, which re-stacks, re-gates and re-reviews as before. A commit that changes code and then reverts it leaves the tree the same, so nothing the gate could test is skipped.
- **Tampering by rewriting history.** If the base is force-pushed, `_is_ancestor(old, new)` returns False and the train re-gates.
- **Moves that add up.** `expected` moves forward only after a register-only move passes. Each later move is diffed from the last tip the train accepted. So a register-only move followed by a code move can't slip the code through, because the code move is still diffed against that accepted tip.
- **A live change that carries the register.** The `on..stacked` check sends it to the old path, where `resolve --onto`/`drop_entries()` handles a conflict. The rebase past the move therefore never writes the register onto a branch.
- **Git failures.** `_z_listing` returns None when git fails, and that is read as False, so the train re-gates. Errors fall back to the safe path.
- **Injection.** Every git argument is a SHA from the train state or a fixed path. No `shell=True` is used, and `--name-only` runs no textconv or external diff driver.
- **Records and ledger.** No gate, build or review record is copied or written for a commit nobody gated, and the records ledger is untouched. The gated tree and the landed tree differ only under `.sdlc/work/` (change folders plus the register). That is already true for every change after a train's first.
- **The yes.** `land_question()` and the skill's quoted fullest form both carry the new clause, so the person's yes covers what now happens (R7).
- **Outside a train.** A moved base still stops `land --close` (R8), so the path a person runs by hand is not loosened.

**Residual risk (Info, accepted in the spec).** A host whose `[commands] check` reads the register would see a landed tree its gate never saw. The register commit was already on the base unchecked through `inbox-commit`, and the next gate anywhere sees it, so this adds nothing exploitable.

**What I checked and ran.**
- Read the intent, the spec, the diff of `landing.py` and of `SKILL.md`, and `_z_listing`, `INBOX` and the uses of `base_tip`.
- The gate record `build/round-1.gate.md` shows `./check.sh` PASS, exit 0.
- Ran in the foreground: `test_a_register_only_move_is_told_from_any_other`, `test_a_register_only_move_racing_close_closes_next` and `test_a_register_only_move_outside_a_train_still_stops`. All 3 passed.

**Done well.** The decision is made from the tree diff, not from commit subjects. It fails closed on every git error. It keeps the "live change carries the register" case on the path that already resolves conflicts. And it widens the rule to the register alone, not all of `.sdlc/work/`.
