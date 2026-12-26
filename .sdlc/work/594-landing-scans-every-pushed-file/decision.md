DECISION: ESCALATE

**Why:** All five round-2 reviewers pass, and the gate is green by their account. The build narrows the scan outside change folders to the `.sdlc/terms.local` terms only. The intent's Outcome and Approach say terms and shapes (`DEFUSE`). That narrowing is a scope call about what the landing gate covers, so I won't settle it. It also sits on `train.py`, a sensitive path, so it can't be carried with CONFIRM.

**Open items**
- None. Every round-2 verdict is PASS. The remaining findings (F2, F3, F5, F7, F8, F10, F11) are minor or recorded nits.

**Decisions to confirm**
- ESCALATED: D1: The Outcome asks for the same shapes and terms outside change folders, and the build scans terms only. That is a scope and policy call about what the landing gate covers, so only the person can decide it.
  - OPTION: terms only (the default) — closes the bug, because the remote runner lacks the terms file but already runs the shape scan. It leaves `tests/test_nothing_local.py` alone, which plants home paths on purpose. It adds no new rule for a host's code.
  - OPTION: terms and shapes, as the Outcome says — also catches shapes in code. It blocks any landing that edits `tests/test_nothing_local.py`, and a host's legitimate home-path text in a touched file. It would need a skip list or config key, which is new scope. It is a one-line change in `pushed_leaks()`.
  - WHY: the bug is the terms file missing on the runner, and the shapes already run there.
- ESCALATED: D2: This is the same question as D1, raised again in code round 1. The intent's open question recommends shapes, so the narrowing needs the person's yes. One answer settles both.
  - OPTION: terms only (the default) — closes the bug, and the shapes already run on the remote runner.
  - OPTION: terms and shapes, as the intent says — needs a skip list or config key.
  - WHY: the intent leans toward shapes, so the person should confirm the narrowing.

**Every other reason you escalate for**
- ESCALATED: look: `plugins/factory/scripts/train.py: pushed_leaks()` — the build departs from the intent's Outcome (terms only, no `DEFUSE` shapes outside change folders), and the plan only partly explains it. The person picks terms only or terms and shapes.
  - RISK: medium: with terms only, a leak-shaped string such as a home path or change number in code or docs passes the landing gate. The remote gate may not catch it either if its own scan differs.

**What the person should see at the landing**
- SHOWN: D3 is the behaviour reviewer's note on this same narrowing — it asks nothing of the build, and the answer to D1 resolves it.
- SHOWN: F3, `pushed_leaks()` returns no hits when `merge-base` or `diff` fails, so the scan fails open — it is filed as a minor nit, and the person may want to know before relying on this gate.
- SHOWN: F4, reading the working tree rather than the committed blob, so symlinks and a dirty tree can hide a hit — it is recorded as a robustness nit (cost M, value med).

**For the person at ship**
- Look first at `plugins/factory/scripts/train.py`: `pushed_leaks()`, `leak_scan()` and `_leak_output()`.
- Then the matching test in `tests/test_train.py` (around line 5458) and the README and `docs/REFERENCE.md` landing-gate text.
- No published interface beyond the intent's own *Contracts* is touched.

- IMPACT: patch — the landing gate now also catches private terms in pushed code and docs, which only makes the gate stricter. Nothing anyone receives changes.

There is no `notes.md`, so there are no undone items. I have no `- RECOVER:` lines, since the prompt names no irreversible paths.
