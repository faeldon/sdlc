VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:150: the lead-in says "a key a close reads for what it runs", but the list now includes `land_deploy_handover`, which decides how an exit is read and not what runs. The parenthetical says so, so nothing is false. "a key a close reads for what it runs, or how it reads its deploy" would be tidier {docs S low}

**Done well:** the new key is named in all three places that list the close keys: the land skill's Step 1, `plugins/factory/README.md` and `docs/REFERENCE.md`. Each edit matches `CLOSE_KEYS` in `landing.py`. README and REFERENCE also say what the key does, and the comment above `CLOSE_KEYS` was widened to match.

**Checked and still true:**
- The autopilot skill has no list of close keys to update.
- The generic "sets what a close runs" wording in the factory README is also the signal's own text, which the intent keeps unchanged.
- REFERENCE's statement that a change setting `land_deploy_handover` takes effect from the next close still holds.
- AGENTS.md lists no close keys.

**Read:** `intent.md`, the diff, and the gate record (`build/round-1.gate.md`: PASS, `./check.sh --round`). There is no `spec.md` or `plan.md`, as this is a Tier 1 change. I searched AGENTS.md, README.md, `docs/` and the factory's README and skills for the handover key, the close keys and the `commands` signal. I read the matching passages in REFERENCE, not every doc from end to end.

**Commands run:** `git status --short`, `git diff`, `git diff --stat`, `ls`, `cat`, `sed -n` and `grep`. I did not run the gate or any tests.
