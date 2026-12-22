# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 27ea47cf-380e-456d-ac3e-aae00e4decbf
Task: land-review

### Call 1

Command:
    ls .sdlc/work/522-handover-is-a-close-key .sdlc/work/522-handover-is-a-close-key/build .sdlc/work/522-handover-is-a-close-key/reviews/* && git log --oneline 438ee483b8506c4262a693b5a2135713df0ef70c..HEAD && git diff --stat 438ee483b8506c4262a693b5a2135713df0ef70c...HEAD
Exit: 0
Output:
     .../runs/land-times.jsonl                          |   5 +
     .../522-handover-is-a-close-key/runs/land-train.md |   5 +
     .../runs/machine-use.jsonl                         |  78 +++
     .../runs/machine-waits.jsonl                       |  48 ++
     .../work/522-handover-is-a-close-key/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../work/522-handover-is-a-close-key/runs/step.md  |   6 +
     docs/REFERENCE.md                                  |   7 +-
     plugins/factory/README.md                          |   9 +-
     plugins/factory/scripts/landing.py                 |   8 +-
     plugins/factory/skills/land/SKILL.md               |  25 +-
     tests/test_land.py                                 |  33 +
     tests/test_modules.py                              |   2 +-
     47 files changed, 2117 insertions(+), 24 deletions(-)

### Call 2

Command:
    git diff 438ee483b8506c4262a693b5a2135713df0ef70c...HEAD -- docs plugins tests; cd .sdlc/work/522-handover-is-a-close-key; cat intent.md plan.md decisions.md build/land-2.gate.md reviews/round-1/behaviour.md; ls checks.md spec.md
Exit: 1
Output:
      |---|---|---|
      | sets it | `commands.land_deploy_handover: unset → [77]` | no |
      | changes it | `[] → [77]` | no |
      | removes it | `[77] → unset` | no |
      | leaves it as forked | none | yes |

      The first three also show it under "What a close runs, as it sets it:". `unset → [77]` is what the Approach says. The Outcome's `[] → [77]` appears when the base sets `[]` explicitly.
    - **Autopilot:** I didn't run an autopilot landing. It holds any change with a `commands` signal, and the named tests I ran pass.
    - **Docs:** the land skill's Step 1, the factory README and `docs/REFERENCE.md` name the key in their close-key lists. The diff doesn't touch the autopilot skill.
    - **Suite:** the round's gate record, `build/round-1.gate.md`, is a PASS with `Scope: round`. I didn't run the gate or the whole suite.
    - **Checks:** the change folder has no `checks.md`, so there was nothing to predict.

    ## Evidence

    ```
    $ uv run --group dev python /tmp/b522.5o3hgV/e2e.py "$PWD" /tmp/b522.5o3hgV/run3
    $ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_modules.py tests/test_autopilot.py -k "handover_codes or sets_a_close_key or close_keys_are_config_keys or holds_a_change_that_sets_a_close_key"
    ```
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 3

Command:
    git diff 438ee483b8506c4262a693b5a2135713df0ef70c...HEAD -- plugins/factory/skills tests
Exit: 0
Output:
    +    assert entry["commands"] == [{"key": key, "base": was, "lands": lands}]
    +    assert f"  - {key}: {was} → {lands}" in out["shown"], out["shown"]
    +
    +
     @needs_uv
     def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
         """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index 4f047939..9afe814d 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -1258,7 +1258,7 @@ def test_close_keys_are_config_keys() -> None:
         sdlc = _load("sdlc_close_keys", SDLC_PY)
         factory = _load("factory_close_keys", FACTORY_PY)
         keys = factory.landing.CLOSE_KEYS
    -    assert len(keys) == 7 and len(set(keys)) == 7, keys
    +    assert len(keys) == 8 and len(set(keys)) == 8, keys
         assert keys[-1] == ("release", "remote"), keys
         missing = [f"{s}.{k}" for s, k in keys if k not in sdlc.CONFIG_KEYS.get(s, {})]
         assert not missing, missing

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key/.sdlc/work/522-handover-is-a-close-key && cat intent.md plan.md decisions.md
Exit: 0
Output:
    ## Work order

    1. The tests, red; the key and its comment; green; the key taken out again to see them fail.
    2. The three docs' lists, then a search for any other that restates them.

    ## Tests

    - Setting, changing and removing the key each give one `commands` signal naming it with its base
      and landed values, and the batch isn't clear; a change that edits another key and leaves this
      one as it forked gets none: `test_a_change_that_sets_the_handover_codes_carries_a_signal`.
    - The key is one `sdlc.py` reads: `test_close_keys_are_config_keys`.
    - Autopilot holds any change with a `commands` signal: already proved in `tests/test_autopilot.py`.

    ## Rollback

    `git revert` undoes all of it: nothing is written outside the repo.
    # Decisions

    - [x] R1 (person, patch): the landing gate failed because, combined with 519 on main, plugins/factory/skills/land/SKILL.md is 33003 bytes, past test_skills.py's 33000 budget. Main's copy (git show main:plugins/factory/skills/land/SKILL.md)

### Call 5

Command:
    ls /tmp/b522.5o3hgV; cat /tmp/b522.5o3hgV/e2e.py; grep -n "def _repo\b\|def _ready\b\|def _sets\b\|def _config\b\|def _run\b" -A30 <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key/tests/test_land.py | head -150; mktemp -d /tmp/b522r2.XXXXXX
Exit: 0
Output:
    7436-    got = factory.landing._close_value(
    7437-        {"commands": {"land_deploy": hidden}}, "commands", "land_deploy"
    7438-    )
    7439-    assert got == '"make \\u202edeploy\\u200b {id}\\u2028make other \\U000e0001"', got
    7440-    assert not any(c in got for c in "\u202e\u200b\u2028\U000e0001")
    7441-    para = factory.landing._close_value({"git": {"push": ["a\u2029b"]}}, "git", "push")
    7442-    assert para == '["a\\u2029b"]', para
    7443-    plain = {"release": {"remote": "ürsprung — 起源"}}
    7444-    assert factory.landing._close_value(plain, "release", "remote") == '"ürsprung — 起源"'
    7445-    assert factory.landing._close_value(plain, "git", "push") == factory.landing.CLOSE_UNSET
    7446-
    7447-
    7448-def test_a_close_key_shows_its_control_characters_escaped() -> None:
    7449-    """456 R25: a control character `json.dumps` lets through, DEL (`\\x7f`) or a C1 control
    7450-    (`\\x85`), is shown as its escape too; those it escapes itself render as it writes them."""
    7451-    got = factory.landing._close_value(
    7452-        {"commands": {"land_deploy": "make\x7fdeploy\x85 {id}\tthen"}}, "commands", "land_deploy"
    7453-    )
    7454-    assert got == '"make\\u007fdeploy\\u0085 {id}\\tthen"', got
    /tmp/b522r2.KJ4tE7

### Call 6

Command:
    cp /tmp/b522.5o3hgV/e2e.py /tmp/b522r2.KJ4tE7/e2e.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key && uv run --group dev python /tmp/b522r2.KJ4tE7/e2e.py "$PWD" /tmp/b522r2.KJ4tE7/run
Exit: 0
Output:
      - commands.land_deploy_handover: unset → [77]
    == changes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [] → [77]']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[]', 'lands': '[77]'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [] → [77]
    == removes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [77] → unset']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[77]', 'lands': 'unset'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [77] → unset
    == asforked exit 0
     clear: True excluded: []
     kinds: []
     signals: []
     commands: None

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_modules.py tests/test_autopilot.py tests/test_skills.py -k "handover_codes or sets_a_close_key or close_keys_are_config_keys or holds_a_change_that_sets_a_close_key or budget or size or bytes"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 4.67s

### Call 9

Command:
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "33000\|33_000" tests/test_skills.py; grep -rn "close_cleanup_runs" plugins/*/skills docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
       32806 plugins/factory/skills/land/SKILL.md
    1419:FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    plugins/factory/skills/land/SKILL.md:132:its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
    plugins/factory/skills/land/SKILL.md:160:`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    plugins/factory/skills/autopilot/SKILL.md:149:branch's `[commands] close_cleanup_runs` is true and it names `close_cleanup`, the question adds
    plugins/factory/README.md:235:  branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
    plugins/factory/README.md:239:  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    docs/REFERENCE.md:39:close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    docs/REFERENCE.md:131:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    docs/REFERENCE.md:141:With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a

