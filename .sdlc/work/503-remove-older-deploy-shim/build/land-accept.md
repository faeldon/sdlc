ACCEPT: PASS

## Attempt 1

Held: The shim is gone: `! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .sdlc/deprecations.toml` isn't read-only: `!` isn't a read-only program the list names
Build: 41a481ce2b6c363a
By: precheck

- held: The shim is gone: `! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .sdlc/deprecations.toml` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 41a481ce2b6c363a

- The shim is gone: exit 0, passed
    (no output)
- REFERENCE.md says what an old entry does: exit 0, passed
    (no output)
