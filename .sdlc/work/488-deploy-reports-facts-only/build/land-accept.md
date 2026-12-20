ACCEPT: PASS

## Attempt 1

Held: The marker's reader is gone: `! grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills && test "$(grep -c '^\[\[shim\]\]' .sdlc/deprecations.toml)" -ge 1 && tr -s '[:space:]' ' ' < .sdlc/deprecations.toml | grep -qF 'where = "scripts/sdlc.py older_deploy" test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"'` isn't read-only: `$` outside single quotes
Build: 9cd640f0cb436e68
By: precheck

- held: The marker's reader is gone: `! grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills && test "$(grep -c '^\[\[shim\]\]' .sdlc/deprecations.toml)" -ge 1 && tr -s '[:space:]' ' ' < .sdlc/deprecations.toml | grep -qF 'where = "scripts/sdlc.py older_deploy" test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: d62c6aefd691f385

- The marker's reader is gone: exit 0, passed
    (no output)
- The docs say two states: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: f258dbd8d4869bb4
By: train

- The marker's reader is gone: exit 0, passed
    (no output)
- The docs say two states: exit 0, passed
    (no output)
