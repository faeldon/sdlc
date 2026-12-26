DECISION: READY

**Why:** Round 1 is all `VERDICT: PASS`. The gate is green, and the remote check ran too. Every requirement, R1 to R10, has a test that fails without it, or the `checks.md` check for R9. Nothing in the reviews suggests the spec was wrong. The four open nits are minor, and `findings.md` marks each one `minor`. I found no `notes.md`, so no `- [ ]` items are owed. The only `decisions.md`-style note is the builder's "No decisions raised". I found no `decisions.md` either.

**Open items:** none. The nits are listed below under SHOWN.

**Decisions to confirm:** none. There are no blocking decisions or open defaults.

- SHOWN: A far-behind change whose conflict git can't settle now stays in the train instead of being left out. The landing agent resolves it at its first stack, and every reviewer at the run's depth reviews it again before `close`. — The person's yes at the landing now covers the resolver on that change. `BEHIND_SAID` words this in the question, and `behind` stays a risk signal, so the landing never approves itself (`--by auto`).
- SHOWN: `closed_on_base()` is stricter. It needs a one-parent `Close` commit with `Sdlc-LandedVia: way=pr commits=<n>`, and the count must match the train's record. Otherwise the train stops for `/sdlc:close` by hand. — This closes nit 2026-12-25-25.
- SHOWN: Four nits are open, all low value. They are an extra `git show` per candidate in `closed_on_base()`, and `Sdlc-LandedVia:` being accepted anywhere in the commit body. The others are shared stand-in `Close` names in a test, and a README sentence where "So is" has lost its antecedent. — None is a reason to hold the change.
- SHOWN: The skill budget was tight. The land `SKILL.md` is 32,973 of 33,000 bytes. — The next edit to it will need trimming or a deliberate budget change.

- PERSON: With a real far-behind conflict at a first stack, run the paid `agent --task train-resolve` and the remote mirror. The spec's Verification leaves both to the person, and no reviewer ran them.

**For the person at ship:** Look first at `plugins/factory/scripts/train.py`, where `_bring_up_behind()` returns the new `kept` group and `_train_begin()` reports `to_resolve`. Then look at `fresh_branch()` in `factory.py`, whose `conflict` result must still leave a failed `resolve --abort` as `refused`. Then look at `closed_on_base()` in `landing.py`. I found no published interface that needed prior approval. `fresh`'s output is unchanged byte for byte, and the begin output gains a `to_resolve` key.

- IMPACT: minor — a far-behind change with a conflict git can't settle is now resolved by the landing agent and reviewed again, where it used to be left out for hand resolution. Nothing someone on the previous release must change.
