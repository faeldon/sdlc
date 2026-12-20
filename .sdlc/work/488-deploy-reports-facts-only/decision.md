DECISION: ESCALATE

**Why:** Every requirement R1–R17 has a named test or a `checks.md` section, and the round gate is green. Security round 1 raised a Medium, though. Two reruns of the same change could both run the deploy in a narrow window, which is the double deploy this change exists to prevent. That Medium is not in `findings.md` and the builder did not answer it, so a person must decide it. Two ledger lines, D2 and D3, are also the person's.

**Open items**
- Medium (security): `scripts/closing.py`, `_let_deploy_go()` and `_step_deploy()`. The lock is unlocked before the file is unlinked, so two reruns can both think they hold it. The suggested fix is to re-read the entry under `_main_lock()` before writing `started`.
- Low (security): the deploy now runs in its own session, so a SIGHUP or SIGKILL to close leaves it running with no timeout. If the person then runs `deployed`, the next close could start its deploy beside the leftover one.
- Nit (security, F1): `status` prints the host's deploy output with control characters unescaped.
- Nit (docs, F2): `docs/REFERENCE.md:179` and `:1112` need rewrapping.
- Nit (docs, F3): the old-record sentence at `docs/REFERENCE.md:179` could point to the `older-deploy-record` shim.
- Nit (code): `_running()` in `scripts/closing.py:1137` is a one-line helper used once.

**Decisions to confirm**
- D3 is an unticked ledger line from the ux finding: no screenshot shows a deploy card or drawer, so nobody has seen them rendered. I did not treat it as answered, so it stays open.
- SETTLED: D1: R6 and the spec's Design edge case already say a close that died after `started` "never ran" is shown as "its close ended before recording how the deploy ended". The builder's wording follows the spec's own rule that the record says only what happened, and it affects one wording only.
- ESCALATED: D2: the shim's `remove_in` (3.1.0 or 3.0.0) is a release-policy call, and the ledger itself marks it `REASON: policy`.

**Other reasons I escalate**
- ESCALATED: look: `scripts/closing.py: _let_deploy_go() / _step_deploy()` — the deploy-lock unlock-then-unlink gap (the Medium above) can let two simultaneous reruns each run the deploy. The person decides whether to accept it as built, file it, or send it back for the re-read fix.
  - RISK: medium: a deploy runs twice, in a rare race.
- ESCALATED: look: `scripts/closing.py: _run_deploy()` — the deploy runs in its own session, so a killed close leaves it running with no timeout. The person decides whether to accept it, document it in REFERENCE.md, or record the process group id in `started`.
  - RISK: low: after a hangup, a later change's deploy can overlap the leftover one.

**What the person should see at the landing**
- SHOWN: the deploy card and drawer were never rendered in a screenshot (ux and ui round 1) — the board's states were judged from `scripts/board.html` alone, so the person's board check is the first look.
- SHOWN: `docs/REFERENCE.md:179` and `:1112` run past the wrapped width — a cosmetic point.

**A check only the person runs**
- PERSON: the maintainer watches the board on a host that sets `land_deploy` while a deploy runs, then kills a close mid-deploy and reruns it (the spec's Verification). `tests/test_deploy.py` already covers the rerun rule and `test_board.py` the card and drawer, so this is a visual check, not a stand-in for a test.

**For the person at ship**
- Look first at the lock handling in `scripts/closing.py` (`_hold_deploy`, `_let_deploy_go`, `_step_deploy`).
- No published interface is touched beyond what the spec's *Contracts touched* names, which the person approved.
- This retires the host-facing `SDLC-OWED:` contract, so it ships as major.
- Two sensitive files, `plugins/factory/scripts/landing.py` and `plugins/factory/scripts/autopilot.py`, change only in the "any state but done" stop rule and in wording.

- IMPACT: major — hosts that printed `SDLC-OWED:` lines no longer get them read, and the record's states change to `deploying` and `stopped`.

- UNDONE: The board's deploy drawer, once its entry is gone, says `No open deploy for <change> now: sdlc.py deployed cleared it.` An entry also goes when a rerun's deploy exits 0, so the sentence can name the wrong cause. `test_the_deploy_drawer_is_built_by_h` pins the wording, which this change kept; a neutral `No open deploy for <change> now.` would need that pin moved. → nit: scripts/board.html, tests/test_board.py: make the drawer's "no open deploy" sentence neutral {ux S low}
