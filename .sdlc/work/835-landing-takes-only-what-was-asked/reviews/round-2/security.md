VERDICT: PASS

## Notes

**Scope of this round.** Round 2 changed only docs: `docs/REFERENCE.md` and `plugins/factory/README.md`. No code moved, so the trust boundaries from round 1 are the same. Those are the landing question's record, kept in the git common dir, and the change idents a person gives to `train --begin`. This round adds no new surface. The new text only describes what the code already enforces, and it describes it accurately.

**The two changes kept last round (both from the docs pass) were made:**
- **`docs/REFERENCE.md:645-647`:** the new sentence follows the agent's-session clause. It says that `train --begin --by person` refuses each change the last recorded landing question didn't ask about, or every change when no record reads, and cites (835). It also says the refusal moves nothing and that part of the batch still begins, as `leave one out` leaves. This matches what I checked in round 1:
  - `asked_refusal()` runs before `_begin_pull()` and before any state write.
  - It fails closed when `read_shown()` returns `None`.
- **`plugins/factory/README.md:49-52`:** the new sentence now comes after "the yes approves them whole.", so "The difference" refers back to the agent's-session sentence again. The lines wrap at the file's width.

**The other edit, at `REFERENCE.md:3949-3950`:** it now says a relanded change's `signals=` is rewritten from your train's question, even when an earlier train of yours committed it. That matches `_relanded_by_person()` now accepting an existing `by=person`. The trailer still comes only from the fixed vocabulary in `landed_signals_field()`, and the doc says so: never a path or a decision's text.

**Low:** the docs don't say that the check doesn't look at how old the recorded question is. This is the same point as round 1's Info note and is outside this intent's scope.

- NIT: docs/REFERENCE.md:647: the line `batch still begins, as \`leave one out\` leaves. It never falls back to proposing: …` now runs past the file's wrap width. Reflow the paragraph. {style S low}

**What I checked.** I read the round-2 diff of both reworked files and my round-1 security review. I also read `build/round-2.gate.md`: GATE: PASS, `./check.sh --round --remote`, `Scope: round`, exit 0. I didn't run the gate or any tests.
