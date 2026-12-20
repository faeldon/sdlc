DECISION: READY

**Why:** All six reviewers (code, test, docs, ux, ui, behaviour) returned `VERDICT: PASS` in round 1, with no CHANGE lines. The two docs nits are minor wrapping issues and are already filed as `minor` in `findings.md`. R1–R29 are built and R30 was added by the person's own D2 answer. R30 matches the person's R2 direction: a `### One change or several` section, plus an acceptance check that passes. The build's gate failure (a missing `@memo_call`) was fixed and re-run. The ledger-format change is additive and is named under *Contracts touched* in the approved spec.

**Open items:** None.

**Decisions to confirm:**
- D2 is ticked and was decided by the person. The build follows it: R30 is in `spec.md`, marked `(added by D2)`.
- SETTLED: D1: `spec.md` R5 asks for each refusal to be decided under the lock, "as `--close` already is". `--close` decides only its ledger-state refusal there. The build does the same for `--set`: bad-rank and nothing-to-set refusals come before the lock, and only unknown-id and closed-line refusals are decided under it. A refusal writes nothing either way. `test_set_reranks_and_never_rewrites` checks that each refusal leaves the bytes unchanged, and the code and test reviewers passed it. It is a mechanism detail, not scope, policy or a published interface.

**What the person should see at the landing:**
- SHOWN: the builder added one sentence to the new `### One change or several` section that D2 didn't ask for. It says the supervisor tells the person which way it chose, and why, when it shows the seed or intent. It is worth reading as part of R30's wording.
- SHOWN: `test_a_line_closes_when_its_change_lands` and `test_list_prints_open_lines_and_writes_nothing`, which the spec calls "unchanged", were edited. They now write old-style `until`/`points` rows straight into the ledger, because `--until` and `--points` no longer exist. Their assertions are the same, except that `--list` also returns `rank` and `check`.
- SHOWN: the builder added a board `.instruction-words` CSS class that the spec doesn't name. It also rewrapped one `AGENTS.md` paragraph to stay within 100 columns.
- SHOWN: `--until` and `--points` are removed from `instruct`, and `--set` and `--rank` are new. Old ledger lines still read as before, and no closed line reopens (R7).

**A check only the person runs:**
- PERSON: read `orienting.md` whole, including `### One change or several`, to judge whether the prose says what R2 intends beyond the anchor phrases the checks grep for. The person runs this at landing.
- PERSON: in a live session with the factory enabled, record a ranked multi-line instruction, run `/compact`, and check that the session gets the pointer and the open lines, then gives the three-part update.

**For the person at ship:**
- Look first at `plugins/factory/prompts/orienting.md`, the `### One change or several` section and the section after it, `### Landing now or waiting`.
- Then look at `plugins/factory/scripts/factory.py` (`cmd_instruct`, `cmd_instruct_set`, `cmd_instruct_hook`) and `scripts/factory_records.py`.
- The supervisor ledger's row format changed: `rank`, `check` and `set` rows are new. The person approved this in the spec's *Contracts touched*, and it is kept additive.
- `plugins/factory/hooks/hooks.json` is new. It holds one `SessionStart` hook with the `compact` matcher, pinned by R13.

- IMPACT: minor — someone holding the previous release can now rank instructions with `--rank` and `--set`, record multi-line words and how-to-check text, and get a re-orienting pointer after a `/compact`. The `--until` and `--points` flags are removed from `instruct`, a command only the person runs. Old lines still read.

`notes.md` is not in the change folder, and the builder reports nothing left in it, so there is no `- UNDONE:` line.
