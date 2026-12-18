# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fa07661d-f2b3-4e75-9544-166e7f368ad2
Task: review

### Call 1

Command:
    cd .sdlc/work/452-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null
Exit: 0
Output:
    D2: `release.remote`, where a close pushes, is a close key, and the land skill, the factory's
    README and REFERENCE.md list it beside `git.push`; only an edit taking it out could fail it.

    ```sh
    has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; }
    has plugins/factory/skills/land/SKILL.md "\`archive.command\`, \`git.push\` or \`release.remote\`, each named"
    has plugins/factory/README.md "\`git.push\` or \`release.remote\` (where a close pushes) carries a \`commands\` signal"
    has docs/REFERENCE.md "\`git.push\` and \`release.remote\`, where it pushes) carries a \`commands\` signal"
    ```

    ## needs-you-names-open-deploys

    R13: REFERENCE.md's *Needs you* paragraph says open deploys come first; only an edit taking the
    sentence out could fail it.

    ```sh
    awk 'index($0, "`status` ends with ") == 1 { p = 1 } p && /^$/ { exit } p' docs/REFERENCE.md \
      | tr -s ' \n' ' ' \
      | grep -qF "Each open deploy comes first, a line of its own and not a change, in close's words for it (\`land_deploy\`, in *Configuration*), and counts in the section's total."
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/452-train-questions-name-the-host-commands-a-batch-sets && sed -n 80,200p .sdlc/work/452-*/spec.md; tail -20 .sdlc/work/452-*/build/round-2.gate.md; cat .sdlc/work/452-*/reviews/round-1/behaviour.md | head -40
Exit: 0
Output:
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    VERDICT: PASS

    I ran the change's tests, which cover its end-to-end behaviour. The landing question, its shown text and autopilot's preview now name the cleanup. A change whose own diff sets a close key gets a `commands` signal. Autopilot holds a change w

    ## Notes
    - The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round`, exit 0). I did not rerun the gate or the whole suite.
    - `checks.md` has two sections. I read each and tested its phrases against the files with a grep I wrote myself, not the check blocks.
      - **`docs-name-what-a-close-runs`:** I expect it to pass. All 9 phrases it looks for are present once each, after whitespace is collapsed, in the land SKILL, the autopilot SKILL, the factory README and `docs/REFERENCE.md`.
      - **`needs-you-names-open-deploys`:** I expect it to pass. The sentence it requires is in REFERENCE.md. I did not confirm the sentence sits inside the paragraph that starts with `` `status` ends with ``, so that part is unchecked.
    - Nothing was left unrun. One earlier command exited 75 because the machine's slots were short, and the retry ran.

    ## Evidence
    ```
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_autopilot.py tests/test_deploy.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or every_signal_has_
    ```

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or no_pending or release_remote or remote"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 6.72s

### Call 4

Command:
    grep -n "release.remote\|CLOSE_KEYS" plugins/factory/scripts/landing.py | head -20; for p in 'archive.command`, `git.push` or `release.remote`, each named' ; do tr -s ' \n' ' ' < plugins/factory/skills/land/SKILL.md | grep -cF -- "$p"; done; tr -s ' \n' ' ' < plugins/factory/README.md | grep -cF '`git.push` or `release.remote` (where a close pushes) carries a `commands` signal'; tr -s ' \n' ' ' < docs/REFERENCE.md | grep -cF '`git.push` and `release.remote`, where it pushes) carries a `commands` signal'
Exit: 0
Output:
    945:# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), so an
    948:CLOSE_KEYS = (
    999:    for section, key in CLOSE_KEYS:
    1
    1
    1

### Call 5

Command:
    sed -n 940,962p plugins/factory/scripts/landing.py; grep -n "release.*remote\|\"remote\"" scripts/sdlc.py | head -5
Exit: 0
Output:
    CLOSE_KEYS = (
        ("commands", "land_deploy"), ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
        ("archive", "target"), ("archive", "command"), ("git", "push"), ("release", "remote"),
    )  # fmt: skip
    CLOSE_UNSET = "unset"
    CLOSE_SAID = "sets what a close runs: "


    def _close_value(data: dict, section: str, key: str) -> str:
        """A close key's raw value in a parsed config, rendered as JSON, or `unset` when absent: never
        resolved through `sdlc.py`'s defaults, so only what a file says is compared."""
        table = data.get(section)
        if not isinstance(table, dict) or key not in table:
            return CLOSE_UNSET
        return json.dumps(table[key], ensure_ascii=False, default=str)
    323:        "remote": "origin",  # where publish, close and release (`git.push`) push main and the tag
    381:        # The steps that push the base branch to `release.remote`, each behind the question it
    9318:            if err := closing._push(home, report["push"]["remote"], ref):
    9382:    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    9389:    found: dict = {"remote": remote, "branch": trunk, "ahead": [], "changes": 0, "closes": []}

