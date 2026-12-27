# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b59a8550-a9d9-4945-8155-67f455aba138
Task: review

### Call 1

Command:
    ls .sdlc/work/628-tune-lists-every-risk-weight .sdlc/work/628-tune-lists-every-risk-weight/build; cat .sdlc/work/628-tune-lists-every-risk-weight/intent.md; cat .sdlc/work/628-tune-lists-every-risk-weight/spec.md; cat .sdlc/work/628-tune-lists-every-risk-weight/checks.md; cat .sdlc/work/628-tune-lists-every-risk-weight/build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat HEAD~1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    213d9395 Close 616-factory-tunes-its-settings
    cd5a1037 The factory tunes its own settings from what its runs show
    1ea9d32d File 2026-12-27-14, 2026-12-27-15
     .../runs/reviewer-code.sessions                    |    1 -
     .../runs/reviewer-docs.sessions                    |    1 -
     .../runs/reviewer-test.sessions                    |    1 -
     .../runs/session-start.jsonl                       |    8 -
     .../runs/spec-draft.md                             |  210 --
     .../runs/spec-questions.md                         |   17 -
     .../runs/spec-writer.sessions                      |    1 -
     .../616-factory-tunes-its-settings/runs/step.md    |    6 -
     .sdlc/work/616-factory-tunes-its-settings/spec.md  |  210 --
     .sdlc/work/inbox.md                                |   16 +-
     plugins/factory/README.md                          |    3 +-
     plugins/factory/scripts/autopilot.py               |   21 +-
     plugins/factory/scripts/tuning.py                  |    5 +-
     tests/test_factory_tune.py                         |   30 +-
     50 files changed, 54 insertions(+), 4383 deletions(-)

### Call 2

Command:
    git status --short | head; uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | head -c 600; uv run --quiet --script plugins/factory/scripts/factory.py tune --json 2>&1 | python3 -c "
    import sys,json
    t=sys.stdin.read()
    try:
      d=json.loads(t)
    except Exception as e: print(t[:800]);sys.exit()
    ks=d.get('keys',d)
    r=[k for k in ks if k['key'].startswith('autopilot.risk_weights.')]
    print(len(r),len(set(k['key'] for k in r)));print(r[0]);print([k['key'] for k in r][-4:]);print({k.get('guards_review') for k in r})
    " ; git diff HEAD~1 -- plugins/factory/scripts | head -90
Exit: 0
Stages: 0 0
Output:
    +++ b/plugins/factory/scripts/tuning.py
    @@ -2,7 +2,8 @@

     `factory.py tune` prints every key `.sdlc/factory.toml` takes, once, in a fixed order: the
     top-level keys of `DEFAULTS` and its tables' keys, dotted; `models.<role>` for each role and
    -`effort.<key>` for each effort key; and autopilot's keys with its debt and risk weights. Never a
    +`effort.<key>` for each effort key; and autopilot's keys with its debt weights and every risk
    +weight `autopilot.risk_defaults()` gives, each landing signal kind and factor (628). Never a
     removed key. Each has its `value` as the factory resolves it now, its `default`, `set` (whether the
     main checkout's file sets it, the file `/sdlc-factory:tune` edits), `guards_review` (whether a
     change to it can lighten a review or a landing check: the keys `LIGHTENS_REVIEW` matches, never a
    @@ -147,7 +148,7 @@ def _settings(cfg: dict, auto: dict) -> list[tuple[str, object, object]]:
                 out += [(f"autopilot.{k}", auto[k], v) for k, v in ap.CONFIG.items()]
                 for table, weights in (
                     ("debt_weights", ap.DEBT_WEIGHTS),
    -                ("risk_weights", ap.RISK_WEIGHTS),
    +                ("risk_weights", ap.risk_defaults()),
                 ):
                     out += [(f"autopilot.{table}.{k}", auto[table][k], v) for k, v in weights.items()]
             elif isinstance(default, dict):

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | python3 -c "
    import sys,json
    t=sys.stdin.read()
    i=t.index('{'); d=json.JSONDecoder().raw_decode(t[i:])[0]
    r=[k for k in d['keys'] if k['key'].startswith('autopilot.risk_weights.')]
    print(len(r),len({k['key'] for k in r}));print([(k['key'][23:],k['value'],k['default'],k['set']) for k in r][:3],[k['key'][23:] for k in r][-4:]);print({k['guards_review'] for k in r})
    print([k for k in r if k['key'].endswith(('deploy','stacked','pushed'))][0]['key'])"
    uv run --group dev pytest tests/test_factory_tune.py -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    28 28
    [('sensitive', 3, 3, False), ('irreversible', 1, 1, False), ('issue', 2, 2, False)] ['held', 'unread', 'pushed', 'stacked']
    {True}
    autopilot.risk_weights.deploy
    ...................                                                      [100%]
    19 passed in 9.28s

