DECISION: ESCALATE

**Why:** The build covers R1–R13, and the tests and the round-1 gate PASS back it. Two things still need the person: the security reviewer's unticked D4 finding, and the unticked D2 finding with D5, the test reviewer's note on it. D4 is a Medium finding in a public repo, so it can't land unseen. The guarantee wording changes (spec *Contracts touched*), but the spec the person approved already names that edit.

**Open items**
- Security: D4. Reused and `land_rest` landings no longer run `tests/test_nothing_local.py` over the change's own folder after the last round gate.
- Security, Medium: a forged ledger line plus a forged round record could now land with no check run.
- Code, NIT: `reusable_gate()` calls `build_due()` for every live change on each `_train_gate()` iteration.
- Test, NIT: the `Untracked:` line the refusal rests on isn't listed in R1.

**Decisions to confirm**
- D2, D4 and D5 are open (see the looks below).
- SETTLED: D1: The spec's *Contracts touched* guarantee ("nothing lands unless `check`, or `round_check` plus `land_rest`, passed on its tree as it lands") and R5's unchanged train-of-one tests need the refusal. `test_reusable_gate_refuses` covers the untracked case, and the code and security reviews found it sound.
- SETTLED: D3: It is the code reviewer's agreement with the same refusal. The refusal only narrows when a reuse fires, and the spec's guarantee and the passing untracked-path test answer it.

**Other reasons I escalate**
- ESCALATED: look: `landing.py: reusable_gate()` and `tests/test_nothing_local.py` (D4) — a reused or `land_rest` landing no longer scans text the person wrote after the last round gate (`tell`, reviews, landing records) for home paths and `terms.local` terms before close pushes. The person decides whether to accept this, file it, or send it back for a fix, such as a cheap scan of the change folder at the landing.
  - RISK: medium: a home path or private term written by the person after the last round gate could reach the public repo unscanned.
- ESCALATED: look: `landing.py: _reuse_gate()` and the records ledger (D2, D5, and the security Medium) — a matching forged ledger line plus a round record could land with no check run, and a check that reads git's index can judge a tree differently from the commit. D1's refusal covers the untracked case. The person decides whether to accept the trust model as built, or harden it.
  - RISK: medium: a builder session that writes to the git common dir could land unchecked code.

**What the person should see at the landing**
- SHOWN: the reuse fires less often than the intent's figures assume — D1's refusal means a change that adds a new file gets no reuse.
- SHOWN: `alone` undercounts a train begun with two whose mate was ejected (`1 of 2`). The spec documents this.
- SHOWN: Low findings — `gate_kind()` reads the landing's gate file without `vouched()`, which can skew `gate=`, and `_round_sources()` sorts patch rounds before build rounds.

**For the person at ship**
- Read first: `landing.py`'s `reusable_gate()`, `_reuse_gate()` and `_landed_gate()`, then `check.sh --rest` and `tests/conftest.py`.
- Already approved in the spec: the guarantee wording in `docs/REFERENCE.md` and `.sdlc/config.toml`; the `gate=` field on `Sdlc-Landed`; the new `land_rest` config key.
- Not run: no reviewer ran the suite. The gate record is a `--round` PASS.

- IMPACT: minor — a host can newly set `[commands] land_rest`, and a landing alone on the base can reuse its round gate.

- UNDONE: `STEP_GIT_BOUND` (`tests/test_train.py`) says it was measured at 142 plus 10%. The base commit already measures 156, exactly at the bound, so any later change that adds one git call to `land`, `gate --land` or `land --close` fails it. Measure again and restate the bound and its comment. → nit: tests/test_train.py: remeasure STEP_GIT_BOUND and restate its comment {tests S med}
- UNDONE: `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked paths outside a change, each with its own exemptions. Folding them into one would keep their rules in step. → seed: Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.
