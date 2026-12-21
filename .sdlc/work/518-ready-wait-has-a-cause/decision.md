DECISION: READY

**Why:** R1–R10 are built, and each has a test that fails without it. All four round-1 reviewers returned PASS with no CHANGE items. The gate record is green, and the behaviour reviewer's targeted run passed: 33 tests. The late causes `depends` and `handed` take time only from `rest`, after `gate` and `slot` are capped. Older fields and the sum therefore can't change. A failed read of the late causes drops only those two and never refuses measuring.

**Open items**
- None. Every round-1 verdict is PASS.
- Nits from the reviewers, none blocking and none in `notes.md`:
  - code: `scripts/closing.py:543` has awkward `# fmt: skip` lines and a walrus.
  - test: `tests/test_archive.py:2660` is a slow R6 loop.
  - docs: the `scripts/metrics.py` docstring says "all of them or none", but `wait_handed` can be absent.
  - security: the `scripts/closing.py:441` docstring could say the split trusts the branch's own rows.

**Decisions to confirm**
- `decisions.md` doesn't exist, so there is no blocking decision and no open default.

**What the person should see at the landing**
- SHOWN: `scripts/closing.py` is `[review] sensitive`, so the landing carries a risk signal and asks a person. The change adds reads only: no git write, no lock and no new step.
- SHOWN: `wait_handed` is absent, not 0, for a change with no handback mark, such as one built by an older factory. Older `Close` commits have neither new field and are read as unsplit.
- SHOWN: a forged handback row can move minutes from `wait_rest` into `wait_handed`. The move is bounded by the window, matches how `checks` rows are already trusted, and nothing decides or holds on the mark (security reviewer).
- SHOWN: round 1's gate was green with `Scope: round`. The builder says the finished build had no full-gate run of its own, so the landing's gate is the first one on it.

**A check only the person runs**
- PERSON: after landing, read `git log -1 --format=%B` on the base branch for the next factory change's `Close` commit. It should carry `wait_depends=` and `wait_handed=` between `wait_slot=` and `wait_rest=`, and the `wait_*` fields should sum to `ready_wait=`.
- PERSON: read the next retrospective's *Ready and waiting by cause*. It should name "a change it depends on" and "handed back, no landing started", each with its own `(of n)`. That reading also shows whose wait the 29% was.

**For the person at ship**
- Look first at `scripts/closing.py`: `_late_spans`, `_ready_split` and its `try`. Then `scripts/metrics.py`: `ready_split()` and `READY_LATE`. Then `factory.py`: `cmd_stage()`'s new row.
- The `Sdlc-*` trailer format is extended with two fields before `wait_rest`. The approved spec's *Contracts touched* names this, and the build follows it.

- IMPACT: minor — a `Close` commit's trailer gains `wait_depends` and `wait_handed`, and the retrospective gains two named causes. Nothing a holder of the previous release must do changes.

No `- [ ]` items exist in `notes.md`, so there are no `UNDONE` lines.
