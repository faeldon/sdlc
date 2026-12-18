DECISION: ESCALATE

**Why:** Every requirement R1–R18 has a test or a `checks.md` check that would fail without it, and every reviewer's verdict is PASS. The gate was green. Two items still need the person: D5, a security finding that is unticked in `decisions.md`, and D4, a scope default I may not settle. I read the files and ran nothing myself.

**Open items**
- security: `read_instructions()` doesn't type-check `names`, `points` or `words`. A malformed row would crash `start`, `status` and the board page. Only a forged row can cause it. {robustness S med}
- security: `--names` uses `str.isdigit()` where the spec names `DEP_ID_RE`. {robustness S low}
- security: `instruction_line()` prints `words` raw to the terminal. {robustness S low}
- code: `words_path.unlink()` runs after the row is written, so a failure there leaves a duplicate on resend. {robustness S med}
- code: `released_by()` and `_start_out()` each read the ledger, which costs a second `closes()` walk. {refactor S low}
- test: `tests/test_supervisor.py:378` calls `append_instruction` directly, so the concurrent test doesn't cover the words-file removal. {tests M low}
- docs: the "say why" → "see" rewording in `docs/REFERENCE.md` is unrelated churn. It is R17 as the spec asks, so no action.

**Decisions to confirm**
- D5 is unticked, and the person must answer it. A builder or resolver session running under `bypassPermissions` can append a forged `by: person` row to the ledger. Nothing detects it, and the skills tell the supervisor to "act on what they say". Security rated it Medium, not High. The ledger never acts, every write still passes a WAIT, and AGENTS.md already accepts a same-user process writing the git common dir. The person should decide whether to accept it or add a ledger digest check in `agent`.
- SETTLED: D1: R8's order can't hold, because `status` prints the gate queue before Next up. The section goes after Next up, as the code does, and the code and test reviewers agreed.
- SETTLED: D2: R11 says "as an unreadable hold already gets", which points at the unreadable case. A missing ledger is the normal state, and `test_released_survives_a_missing_or_unreadable_ledger` covers it.
- SETTLED: D3: R10 says "the seed's id", and the seed-start test covers that form.
- ESCALATED: D4: whether the board shows an unreadable ledger is a scope call. The UX review raised it, and only the person can say whether a board-only watcher needs it now or as a follow-up.

**Every other reason you escalate for**
- ESCALATED: look: `plugins/factory/scripts/factory.py: cmd_instruct()` and the ledger's `by: person` field — security's Medium finding. Nothing vouches for the field against a forged row from an agent session (D5). The change touches `landing.py`, a sensitive path, and closes issue 433.

**For the person at ship**
- Look first at `cmd_instruct()` and `append_instruction()` in `factory.py`, at `read_instructions()` and `instruction_state()` in `scripts/factory_records.py`, and at `released_by()` and `_start_out()` in `landing.py`.
- No published interface needs a separate approval.
- The spec's *Verification* steps are the person's alone, in a real session:
  - run `/sdlc-factory:build` and say "hold 431 until we've read 430's design";
  - check it is recorded as a hold plus `S1` pointing at it;
  - check `/sdlc:status` and the board's band;
  - check that `released` names `S1` after 430 lands;
  - check that the supervisor recalls the line after a context summary.
- None of these stands in for a test the repo could run. Tests cover each requirement.

- IMPACT: minor — a person can now record queue instructions with `instruct`. They show in `status`, the board, `start` and a landing's `released`.

**Each undone item's disposition:** `notes.md` doesn't exist, so there are no unticked items.

**How to recover:** the prompt names no irreversible paths.
