DECISION: READY

**Why:** The reviewers found no open Critical, High or Required finding. Code, test, security, behaviour and docs all gave `VERDICT: PASS` in round 1. R1–R14 each have a named test, and R15 and R16 are covered by the two `checks.md` sections. The round-1 gate is a PASS on `./check.sh --round --remote` with the tree unchanged. Both person-run steps are real mirror runs. R2, R4 and R9 are already tested with stand-in commands that read the live holds, so neither step stands in for a test the repo could run.

**Open items:** none. The remaining notes are nits from code, security and docs, none of them blocking.

**Decisions to confirm:**
- D1 and D2 are builder `finding` lines. They ask nothing of the build, so neither is a look or a reason to escalate. The landing shows them.
- SETTLED: D3: The window affects only this change's own round gates, and only if the mirror can't run. This worktree's new `check.sh` hands back 75 while the base branch's config still has no `round_remote`. The round-1 gate record shows the gate passed, with Exit 0. `gate --land` and `check` never read `round_remote` (R10), so the landing gate is unaffected. The window closes when this lands, because `.sdlc/config.toml` then sets `round_remote` (R15). D1 and D2 tell the person that a red gate on exit 75 means the mirror couldn't run, not that the code is wrong.

**What the person should see at the landing:**
- SHOWN: D1 and D2 (builder findings) — a red gate with `Exit: 75` on this change means the mirror couldn't run, not that the code is wrong.
- SHOWN: A worktree branched before this lands still has the old `check.sh`, whose `--remote` falls back inline. Once the base names `round_remote`, its local suite runs inside one agent slot with `SDLC_CPUS=1`, which is slow and could hit `GATE_TIMEOUT`. `fresh` or the landing's rebase clears it (security review, spec edge case).
- SHOWN: When the fallback's gate wait passes `SLOT_WAIT`, the park's retry runs the remote again and spends mirror minutes again. The spec says so (R8), but the park message doesn't (code review nit).

**Person's checks:**
- PERSON: With `gate.mirror` set, start a factory round. While its gate waits on the mirror, `sdlc.py status` or the board should show that change holding one agent slot. A second change's gate should start beside it without `waiting for cores`. The maintainer runs this.
- PERSON: With `gate.mirror` unset and then set again, a round gate's record should show the helper's couldn't-run line followed by the local `--round` run's output, with `Command: ./check.sh --round`. While it runs, the board's band should show a gate's share. The maintainer runs this.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py: _gate_step()` and `_held_run()`. That is the two-reservation remote-then-fallback flow, with hashes taken around each run.
- Then `check.sh` and `tests/remote_gate.py`, both sensitive. `check.sh` now exits 75 where it used to fall back, and the helper's `gh` calls all go to `github.com` (R14).
- Then `train.py: reusable_gate()`, which also accepts a pass whose `Command:` is the current `round_remote` (R11).
- No published interface needs the person's earlier approval. The new `[commands] round_remote` key is additive, and `.sdlc/setup.json` records it.

- IMPACT: minor — a host can now set `[commands] round_remote` so a round gate runs off this machine on one agent slot, with the local `round_check` run on a gate's share only when the remote answers 75. A host that sets nothing sees no change.

There is no `notes.md`, so no `- UNDONE:` lines. The diff touches no path that needs a `- RECOVER:` line, because the prompt names none.
