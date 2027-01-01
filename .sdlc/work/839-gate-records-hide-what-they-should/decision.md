DECISION: READY

**Why:** Every round 2 reviewer (code, test, docs, behaviour and security) returned PASS. The four kept round 1 findings (F1–F4) and the test nit (F7) are fixed and marked `fixed` in `findings.md`. The builder's report shows a break-and-restore run for each test, and the remote gate passed. The build follows the intent's approach. The only open default is D1, which leaves the old `runs/parked.md` out of the older-record scan.

**Open items:**
- None. The remaining findings (F5, F6, F8, F9 and F10) are minor nits below the filing bar, and no CHANGE is open.

**Decisions to confirm:**
- CONFIRM: D1: The build leaves `runs/parked.md` out of the older-record scan, as the intent names only the gate, acceptance-check and hand-gate records. A park written from now on is already cleaned, and the next non-busy gate attempt removes an old one. This is a scope call, so the person's yes at the landing is enough.

**What the person should see at the landing:**
- SHOWN: `assert password != 'abc'` still shows its value, because the `==` fix has no `!=` partner (F6, F9) — a known gap the reviewers judged below the filing bar.
- SHOWN: The shape for output that starts inside a key now matches only base64 body lines up to the end line, and the writers clean their tails with the same function the checker uses — this is why the builder kept it in `redacted()` rather than moving it to `cleaned_record()` as round 1 suggested.

**For the person at ship:**
- Look first at `scripts/run_records.py` (`redacted()`, `cleaned_block()`, `output_text()`) and at the writers that call them: `factory.py`'s `_gate_step()` and `_accept_attempt()`, `sdlc.py`'s `cmd_gate()` and `cmd_accept()`, and `landing.py`'s `_pr_red_attempt()`.
- No published interface is touched beyond what the intent approved. It adds no setting, command or record.

- IMPACT: patch — Records a factory run commits now hide credentials and the repo's listed patterns. No setting, command or record is added or changed.

**Each undone item's disposition:**
- UNDONE: `_accept_attempt()` reads the base branch's `factory.toml` once more (`evidence_redact()`, one `git show`) for each acceptance run. `_gate_step()` takes the patterns from the `cfg` it already holds, which keeps the train's git bound. An accept caller that holds `cfg` could pass it in the same way. → nit: plugins/factory/scripts/factory.py: pass the held `cfg` to `_accept_attempt()` so it skips one `git show` per run {factory-records S low}
