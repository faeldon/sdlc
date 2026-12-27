DECISION: ESCALATE

**Why**
The build covers R1–R21 by the reviewers' account. All four round-1 reviews are `VERDICT: PASS`, the gate is green, and the builder broke each requirement once and saw its test fail. Nothing Critical or High is open, and the three nits are filed as minor. It escalates only because D1 is a scope default (heat indicator `TOP` 8 → 7), and I may not settle or confirm one.

**Open items**
- None open as CHANGE. Three nits are filed as minor in `findings.md`: code (F1 and F2) and docs (F3).

**Decisions to confirm**
- ESCALATED: D1: lowering `TOP` in `.sdlc/function-heat.py` changes what the heat indicator shows for every factory file. That is scope, so only the person decides it.
  - OPTION: `TOP = 7` — every factory module stays in the heat indicator, as `test_heat_reads_every_factory_module` requires. 13 files' rows stay under `EVIDENCE_LIMIT`. Each file shows one fewer hot function.
  - OPTION: raise core's `retro.EVIDENCE_LIMIT` — every file keeps 8 rows. It changes a limit every host's retrospective reads, which is a wider and published effect.
  - OPTION: leave `tuning.py` out of `FILES` — the output doesn't change, but the test that keeps every factory module in fails.
  - WHY: 7461f321 lowered `TOP` from 10 to 8 the same way when `train.py` and `patch_round.py` joined. It is the smallest change that keeps the test green and touches nothing a host reads.

**What the person should see at the landing**
- SHOWN: AGENTS.md's sentence "`landing.py` is the one place it commits" now carries an exception: `tune --commit` commits `.sdlc/factory.toml` alone through `sdlc`'s own `setup-commit`. — The spec's *Contracts touched* named this as the person's decision, and the build follows the spec.
- SHOWN: `tune` lists `autopilot.risk_weights.<k>` only for `RISK_WEIGHTS`' keys, as R2 says. A weight set for a landing signal kind, or for `pushed` or `stacked`, has no key in `tune`. — This is the first `notes.md` item.
- SHOWN: Round-1 behaviour evidence ran `tune` on the real history. It read 30 closes (29 factory, 1 by hand), printed 72 key rows, wrote nothing, and exited 0. — This shows the output matches R1.
- SHOWN: The behaviour reviewer did not exercise R13's unparseable-config path or the real `--commit` path. A test pins each. — This shows what the unattended checks cover.

**A check only the person runs**
- PERSON: In a session from the main checkout, run `/sdlc-factory:tune`. It is a model session, so no unattended check can stand in for it, and `tune --commit` refuses in an agent's session by design (R14). Check that:
  - each proposal cites a figure and its `n`, none comes from a `few` row, and one that would lighten a review starts `lightens review:`;
  - the dialog preview is the diff of `.sdlc/factory.toml`;
  - a yes makes one `Refresh the sdlc setup for <version>` commit holding that file alone (`git show --stat HEAD`);
  - with nothing worth changing, it asks nothing and `git status` is clean.

**For the person at ship**
- Look first at `plugins/factory/scripts/tuning.py` (the figure table and `LIGHTENS_REVIEW`), `cmd_tune` in `factory.py` (the refusals and the `setup-commit` argument list), and `plugins/factory/skills/tune/SKILL.md` and `pr.md`.
- The published contract changes the person approved are in `spec.md`, *Contracts touched*: the factory commits through `tune --commit`, and `spend_rows()` gains an additive `effort` field.
- The new `run_records.spend_rows()` field is additive. The retrospective reads none of it.

- IMPACT: minor — a new factory command (`factory.py tune`, `tune --commit`) and a new skill (`/sdlc-factory:tune`). No existing key, template or output is renamed or removed.

**Each undone item's disposition**
- UNDONE: `tune` lists `autopilot.risk_weights.<k>` for `RISK_WEIGHTS`' keys alone, as R2 says, but `autopilot_config()` also takes a weight for every landing signal kind (`RISK_OTHER` by default) and for the `pushed` and `stacked` factors (`RISK_FACTORS`). A host setting one of those sees no key for it in `tune`. Listing them would need R2 widened. → seed: tune lists autopilot's signal-kind and pushed/stacked risk weights
- UNDONE: `tune` could not be run with `--commit --check` in the builder's session: it refuses in an agent's session, by design (R14). The stand-in test pins its argument list; the spec's Verification has the person run it from the main checkout. → dropped: by design, and the stand-in test pins the argument list. The person's step above covers the live run.
