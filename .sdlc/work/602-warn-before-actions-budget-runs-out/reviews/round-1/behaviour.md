VERDICT: PASS

## Notes
- `## The budget warning is documented` (the only check in `checks.md`): I expect it to pass. I read it without running it. `SDLC-REMOTE-WARN:` appears in `docs/REFERENCE.md` (1), `plugins/factory/README.md` (2) and `docs/CONTRIBUTING.md` (1). CONTRIBUTING.md also holds `admin:org` and `budget --fresh`, and the README holds `REMOTE_WARNING`.
- I did not run the whole suite or `./check.sh`. I rely on the gate record `build/round-1.gate.md`, which is PASS for attempts 1 and 2, the second with the remote `round_remote`.
- The real billing read and a real round gate are the person's steps in Verification. I didn't run them.
- Decisions D1 and D2 are the builder's defaults and still open. I raise nothing against them. D3 and D4 are findings the builder recorded. D4 says the forecast already warns on this clone.
- The sandbox ran only the fake `gh`. The `status` output wasn't shown directly (see Evidence).

## Evidence
- **Targeted tests.** I ran the tests whose names match forecast, billing, billed, budget, spike or warning in `tests/test_remote_gate.py` and `tests/test_factory_spike.py`. All 91 passed. Five tests in `tests/test_factory_gate.py` matching "warning" or "remote_warn" also passed.
- **`status` tests.** The `remote_warning` filter on `tests/test_sdlc.py` matched nothing (368 deselected), so the status tests are named differently. I didn't hunt for them. The gate record covers them.
- **End-to-end path.** I ran `remote_gate.py budget --fresh` in a scratch git repo with `gate.mirror` set to `acme-org/secretmirror`. A fake `gh` on `PATH` returned an Actions budget of 30 and usage items netting 25.
  - Its first reply used the sku `actions_linux`, which the reader doesn't accept. The command exited 75 and printed the "No budget figures… needs `gh auth refresh -s admin:org`" message. That is the spec'd failure path. R8 only names the sku `Actions`, in any case, so this isn't a fault.
  - With the sku `Actions`, it printed `left: $5.00`, `rate a day: $10.00`, `runs out: 2026-12-27`, `resets: 2027-01-01` and `warn: yes`. It then printed the fixed-form `SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $50 would carry it there`, and exited 0. The figures match R2's arithmetic.
  - Plain `budget`, run through the cache, printed no owner (0 matches for "acme").
  - The fake `gh`'s log showed only `api organizations/acme-org/settings/billing/budgets --hostname github.com` and `api organizations/acme-org/settings/billing/usage?year=2026&month=12 --hostname github.com`. Those are two GETs with no write flags (R5, R6).
