DECISION: ESCALATE

**Why:** The build matches the spec. Round 2 is all PASS, and the kept security change is in: the gate checks that the mirror is private before it builds or pushes anything, with a test and docs. D1 is a policy call about `[review] sensitive`, so it can't be settled or confirmed here, and the decision is ESCALATE while it is open. The person's steps (updating the mirror's `gate.yml`, protecting `main`, the live runs) need a real private mirror and can't be a repo test. I judged the rest as if they were done, and none stands in for a test the repo could run.

**Open items**
- None are CHANGE items. The round-2 nits (`GH_HOST` and `--hostname github.com`, pytest exit 5 on an empty shard, `START_WAIT` counted from dispatch, a wording-dependent 404 check) are Low and non-blocking.

**Decisions to confirm**
- `- ESCALATED: D1: Adding `tests/remote_gate.py` to `[review] sensitive` is a review-policy choice, and the diff already touches sensitive paths. Only the person can decide it. The default is yes.`
  - OPTION: yes (default) — it is the only code that pushes with the person's `gh` credential, and its exit is what the round gate reports, so edits to it get the deep review, as `check.sh` and the workflows do. Cost: one more path that triggers the deep review.
  - OPTION: no — the landing's full local `./check.sh` still judges what lands. Cost: changes to the push and credential code get only the ordinary review.
  - WHY: the config lists `check.sh` and `.github/workflows/` as "the gates themselves", and this helper is part of the gate and adds a credentialed push those paths don't have.

**What the person should see at the landing**
- SHOWN: `tests/remote_gate.py:333` — the privacy check and the push could reach different hosts if the person exports `GH_HOST` for an Enterprise host. The fix is `--hostname github.com`. This needs an unusual setup, so it is Low.
- SHOWN: `.sdlc/config.toml` — `land_rest` is unset on purpose (R18), so every landing runs `./check.sh` in full on this machine. The spec says this departs from the intent's wording. The reason is that a lone landing would otherwise stand on a Linux-only round run.
- SHOWN: The gate record for round 2 is a local `./check.sh --round` PASS. The remote path has been exercised only through stand-ins so far.

**A check only the person runs:** none beyond the steps in the prompt.

**For the person at ship**
- Look first at `tests/remote_gate.py`: `attempt()`, the push, the private check and the redaction. Then `check.sh` and `.github/workflows/gate.yml`, which are sensitive paths.
- No published interface needs the person's approval.

- IMPACT: none — this is this repo's own gate tooling; nothing the plugin ships changes for a host.

- UNDONE: pre-existing: [context] docs/CONTRIBUTING.md:~150: "`./check.sh --rest` (484)" is described as "run by hand". I'd call it true but unverified. I left `docs/REFERENCE.md`'s `land_rest` text alone, since it is the host-facing contract and this repo simply sets none. → dropped: the claim is true, since `--rest` is unchanged and still run by hand, and `REFERENCE.md` correctly says nothing about this repo's choice.
