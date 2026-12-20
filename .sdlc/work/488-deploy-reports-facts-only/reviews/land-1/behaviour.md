VERDICT: PASS

The end-to-end path does what the spec says. I found no CHANGE or DECISION.

## Notes

- **`status --json`:** with no deploy in flight, `deploys` is `[]`. That matches the spec: there is no record, so nothing shows.
- **Deploy tests:** `tests/test_deploy.py` ran 48 tests and all passed. They cover the deploying and stopped states, the lock, the process-group kill on timeout, a rerun never deploying twice, and an older record reading as deploying or stopped. I ran only this file. The whole-suite result is the landing gate's record, `build/land-1.gate.md`, which is PASS.
- **Marker retired:** `SDLC-OWED` now appears only in `docs/REFERENCE.md`, in one line saying it is "no longer read". It is gone from `scripts`, `plugins` and `skills`. `deploy_outcome`, `deploy_steps`, `DEPLOY_OWED_RE`, `OWED_HINT` and `DEPLOY_WORDS` have no match in `scripts`, `plugins/factory/scripts`, `skills` or `plugins/factory/skills`.
- **Shim:** `.sdlc/deprecations.toml` has one `[[shim]]`, `older-deploy-record`, with `where = "scripts/sdlc.py older_deploy"`. Its test, `test_a_deploy_record_from_before_reads_as_deploying_or_stopped`, exists in `tests/test_deploy.py`.
- **`checks.md`, "The marker's reader is gone":** I expect it to pass. The identifier grep over `scripts`, `plugins/factory/scripts`, `skills` and `plugins/factory/skills` finds nothing. There is one shim. The shim's `where` and `test` lines match the check's pattern.
- **`checks.md`, "The docs say two states":**
  - I expect it to pass. `SDLC-OWED` appears exactly once in `REFERENCE.md`, with "no longer read", and not in the other docs the check names. I did not list the other docs, so I did not confirm that.
  - `deploying`, `stopped` and `sdlc.py deployed` appear in each of `REFERENCE.md`, `skills/close/SKILL.md` and the land skill.
  - No line in those three files pairs "deploy" with `owed` or `pending`.
- **Not run:** I did not run `checks.md`. I did not run the gate or the whole suite.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; print(json.load(sys.stdin)['deploys'])"
$ grep -rlE 'SDLC-OWED' scripts plugins skills docs AGENTS.md README.md; grep -c '^\[\[shim\]\]' .sdlc/deprecations.toml; grep -n 'older_deploy' .sdlc/deprecations.toml
$ grep -n 'SDLC-OWED' docs/REFERENCE.md; sed -n 1,25p .sdlc/deprecations.toml; grep -n 'test_a_deploy_record_from_before' tests/test_deploy.py
$ grep -nE "deploy[^.]*\b(owed|pending)\b|\b(owed|pending)\b[^.]*deploy" docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -c deploying docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -c 'sdlc.py deployed' docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -rnE 'DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills
$ uv run --group dev pytest tests/test_deploy.py -q -n 2
$ grep -c stopped docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md
```
