# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1ff07f10-0810-437f-8444-0a5f9d382686
Task: build

### Call 1

Command:
    cd .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets && ls -R && cat decision-1.md && cat intent.md && cat spec.md 2>/dev/null; cat plan.md; cat decisions.md; cat notes.md 2>/dev/null; cat checks.md 2>/dev/null
Exit: 0
Output:
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    DECISION: ESCALATE

    **Why:** All 14 requirements have code, and the round 1 reviewers (code, test, security, behaviour, docs) all say PASS. The gate is green, and R1–R14 have tests or `checks.md` sections that would fail without the change. D2 is still open. I

    **Open items**
    - None are CHANGE items. Round 1 is all PASS.
    - The security reviewer's Medium finding is not fixed. `_close_value()` leaves U+202E and U+2028 raw in the landing's question text. It is carried as a nit below.

    **Decisions to confirm**
    - SETTLED: D1: The spec's R6 and Design say `commands: []` and write the clause's condition as `any(c.get("commands"))`. The build follows that, the `commands` signal still shows for an unparsable config (R3), and the batch is never clear.
    - ESCALATED: D2: Close's push goes to `release.remote`, read from the main checkout as close starts. A change could therefore move where later closes push, and no question would name it. Adding the key departs from the spec's six-key list a
    ...
    </persisted-output>

### Call 2

Command:
    cat decision-1.md decisions.md build/round-2.restart.md
Exit: 0
Output:
    - IMPACT: minor — a landing's question and autopilot's preview now name each cleanup and what a change sets for a close. Autopilot also newly holds such a change for the person.

    **Each undone item's disposition**
    - `notes.md` has no unticked items, so none are listed.
    - Two nits were raised in the reviews. Neither is in `notes.md`.
      - The security reviewer's nit on `landing.py:956`. It is a bounded fix on a named path, so it is filed as a nit rather than a seed. The mend has it on `_close_value()`: escaping categories `Cf`, `Zl` and `Zp` would stop a rendered value f
      - The docs reviewer's nit on the *Needs you* sentence. That sentence is R13, which the spec asks for, so no action is needed.
    # Decisions

    - [x] D1 (builder round 1, default): Should an entry whose config won't parse carry `commands: []`, with no question clause? Going ahead with that unless told otherwise. → settled by the approver: The spec's R6 and Design say `commands: []`
      - OPTION: `commands: []` with no clause — follows R6 and the spec's `any(c.get("commands"))` word for word; the signal still shows and the batch is never clear, but the question doesn't say the yes covers the change taking effect
      - OPTION: add the clause for an unparsable config too — the yes names it plainly, but it departs from the spec's design text
      - WHY: the spec writes the clause's condition out, and the signal already stops the batch passing itself
      - REASON: spec
    - [x] D2 (security round 1, default): Should `release.remote` count as a close key? Close's push goes to `cfg["release"]["remote"]`, read from the main checkout as close starts (`scripts/closing.py:1715`, `_push_plan()`), the same way it re
      - OPTION: add `release.remote` to `CLOSE_KEYS` — one tuple, and it is named like `git.push`; the cost is that the signal list in the spec and README grows by one key
      - OPTION: leave the six keys as the spec lists them — no spec drift; a change can still move where a later close pushes without anyone being shown it, though only to a remote git already has (config can't add one)
      - WHY: it is the same kind of gap as `git.push` (where close's one git push goes), the fix is one line, and the pin already exists
      - REASON: spec
    RESTART: decision-1.md

### Call 3

Command:
    cat spec.md plan.md; cat build/round-1.md | head -80; cd <path-to-clone>/.claude/worktrees/452-train-questions-name-the-host-commands-a-batch-sets && git status --short && grep -rn "CLOSE_KEYS\|close_cleanup_runs\|land_deploy\b" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/4[0-4]" | head -60
Exit: 0
Output:
    Nits taken in: 2026-12-18-22, 2026-12-18-23

    The six keys below are called **the close keys**, in this order: `commands.land_deploy`,
    `commands.close_cleanup`, `commands.close_cleanup_runs`, `archive.target`, `archive.command`,
    `git.push`. A value is rendered as `json.dumps(value, ensure_ascii=False, default=str)`. A key that
    is absent is rendered as `unset`.

    1. **R1. A change that sets a close key carries a `commands` signal.** `land_signals()` adds one
       signal of the new kind `commands` for a change whose own `.sdlc/config.toml` sets, changes or
       removes a close key. A key is named when its value in the change's checkout (the file on disk,
       so an uncommitted edit at `stage: test` counts) differs from its value at the fork (`git
       merge-base <base> HEAD`) and also from its value at the base branch's tip. The signal reads
       `sets what a close runs: ` followed by each named key as `<section>.<key>: <value at the base's
       tip> → <value once it lands>`, joined by `; `, in the close keys' order. Check:
       `tests/test_land.py::test_a_change_that_sets_a_close_key_carries_a_signal`. It builds a scratch
       repo where one change sets `land_deploy` and `git.push`, and runs `land-check`. It fails unless
       the signal text is exactly that, its kind is `commands`, and `clear` is false.
    2. **R2. Only the change's own edit counts.** No `commands` signal is raised in any of these cases:
    ...
    </persisted-output>

### Call 4

Command:
    git status --short; grep -rn "CLOSE_KEYS\|close_cleanup_runs\|git\.push\b" plugins/factory/scripts/landing.py plugins/factory/README.md plugins/factory/skills docs/REFERENCE.md tests/test_modules.py tests/test_land.py .sdlc/work/452-*/checks.md | head -50; grep -n "\"remote\"\|'remote'\|release.remote\|\[\"release\"\]" scripts/sdlc.py scripts/closing.py | head
Exit: 0
Output:
    tests/test_land.py:1050:        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
    tests/test_land.py:1087:        "git.push says? (yes / yes, with a change / leave one out / no)"
    tests/test_land.py:7125:    'git.push: unset → ["close"]'
    tests/test_land.py:7139:    """452 R1, R6: a change whose own config sets `land_deploy` and `git.push` carries one
    tests/test_land.py:7154:        {"key": "git.push", "base": "unset", "lands": '["close"]'},
    tests/test_land.py:7161:        '  - git.push: unset → ["close"]'
    tests/test_land.py:7233:    question only while its `close_cleanup_runs` is true, and is never a signal; unset, or off,
    tests/test_land.py:7247:        head + "close_cleanup_runs = true\n",
    tests/test_land.py:7248:        head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = false\n',
    tests/test_land.py:7257:    out = check(head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = true\n')
    scripts/sdlc.py:323:        "remote": "origin",  # where publish, close and release (`git.push`) push main and the tag
    scripts/sdlc.py:381:        # The steps that push the base branch to `release.remote`, each behind the question it
    scripts/sdlc.py:494:    rel = cfg["release"]
    scripts/sdlc.py:511:    return cfg["release"].get("units") or _resolve_units(cfg)
    scripts/sdlc.py:558:    if cfg["release"]["version_files"]:
    scripts/sdlc.py:709:    cfg["release"]["units"] = _resolve_units(cfg)
    scripts/sdlc.py:939:        "release": cfg["release"],
    scripts/sdlc.py:8347:    for rel in cfg["release"]["version_files"] if files is None else files:
    scripts/sdlc.py:8387:    rel = cfg["release"]["deprecations"]
    scripts/sdlc.py:8688:    rel = cfg["release"]

### Call 5

Command:
    sed -n 940,1010p plugins/factory/scripts/landing.py; sed -n 192,206p plugins/factory/README.md; sed -n 150,162p plugins/factory/skills/land/SKILL.md; sed -n 125,155p docs/REFERENCE.md; sed -n 875,900p tests/test_modules.py; cat .sdlc/work/452-*/checks.md
Exit: 0
Output:
    has "$land" "or a config that won't parse; which autopilot never lands)"
    has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's
    has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause"
    readme=plugins/factory/README.md
    has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)"
    has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands"
    has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)"
    has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"
    ```

    ## needs-you-names-open-deploys

    R13: REFERENCE.md's *Needs you* paragraph says open deploys come first; only an edit taking the
    sentence out could fail it.

    ```sh
    awk 'index($0, "`status` ends with ") == 1 { p = 1 } p && /^$/ { exit } p' docs/REFERENCE.md \
      | tr -s ' \n' ' ' \
      | grep -qF "Each open deploy comes first, a line of its own and not a change, in close's words for it (\`land_deploy\`, in *Configuration*), and counts in the section's total."
    ```

### Call 6

Command:
    sed -n 7060,7235p tests/test_land.py; python3 - <<'EOF'
    import re
    s=open('scripts/sdlc.py').read()
    i=s.find('CONFIG_KEYS')
    print(s[i:i+300])
    EOF
Exit: 0
Output:
        signal, since the gate is the person's."""
        root = _repo(tmp_path)
        tree = _ready(root, "sets", "sets'")
        _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
        got = factory.landing._land_readiness(tree, _folder(tree), "auto")
        said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
        assert got["refusal"] == f"the gate is the person's: {said}", got["refusal"]


    @needs_uv
    def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
        """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the
        question only while its `close_cleanup_runs` is true, and is never a signal; unset, or off,
        all three read as with no cleanup. `land-check` runs neither the deploy nor the cleanup."""
        root = _repo(tmp_path)
    CONFIG_KEYS: dict[str, dict[str, object]] = {
        "commands": {
            "check": None,  # the gate /sdlc:ship runs on this diff, pass or fail
            # The factory's build-round gate in place of `check`: told the round's changed paths and
            # its fork (`SDLC_CHANGED`, `SDLC_FORK`); the landing

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal tests/test_modules.py::test_close_keys_are_config_keys 2>&1 | tail -8
Exit: 0
Output:
    E       assert (6 == 7)
    E        +  where 6 = len((('commands', 'land_deploy'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ('git', 'push')))

    tests/test_modules.py:885: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal
    FAILED tests/test_modules.py::test_close_keys_are_config_keys - AssertionErro...
    2 failed in 1.77s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal tests/test_modules.py::test_close_keys_are_config_keys
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.81s

### Call 9

Command:
    sed -n 198,208p plugins/factory/README.md; sed -n 153,160p plugins/factory/skills/land/SKILL.md; sed -n 143,153p docs/REFERENCE.md
Exit: 0
Output:
      question then says your yes covers what its changes set taking effect, so such a batch never
      passes itself, and autopilot holds the change for you. A
    each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
    (`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    `close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
    `release.remote`, each
    named with its value on the base and once it lands, or a config that won't parse; which autopilot
    never lands), undone notes, nits to file (and how many fell past the cap of 5), or
    `land.auto` off. A
    it was before the merge, so a change that turns the switch on, or edits the command, takes effect
    from the next close. A cleanup that fails or times out is reported as `cleanup_failed` and handed to
    the human; the close has landed all the same, and won't run it again. The factory's landing
    question names the cleanup too, beside the deploy, for each change it closes, as autopilot's
    question does for each change it lands; it is never a signal. A change whose own config sets,
    changes or removes a key a close reads for what it runs (these two, `land_deploy`,
    `archive.target`, `archive.command`, `git.push` and `release.remote`, where it pushes) carries a
    `commands` signal at the factory's
    landing instead, naming each key with its value on the base and once it lands, since a later
    close runs it.

### Call 10

Command:
    mkdir -p /tmp/b452 && cat > /tmp/b452/run_checks.py <<'EOF'
    import re, subprocess, sys
    text = open(sys.argv[1], encoding="utf-8").read()
    bad = 0
    for name, body in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", text, re.S | re.M):
        r = subprocess.run(["sh", "-c", body])
        print(name, r.returncode)
        bad |= r.returncode
    sys.exit(bad)
    EOF
    echo written
Exit: 0
Output:
    written

### Call 11

Command:
    python3 /tmp/b452/run_checks.py .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/checks.md
Exit: 0
Output:
    docs-name-what-a-close-runs 0
    docs-name-the-push-remote-as-a-close-key 0
    needs-you-names-open-deploys 0

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or push_remote or landing_question"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 39.63s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview" tests/test_modules.py -k "close_keys or every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 278 deselected in 0.77s

### Call 14

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................................................ [ 36%]
    ........................................................................ [ 48%]
    ........................................................................ [ 60%]
    ........................................................................ [ 72%]
    ........................................................................ [ 84%]
    ........................................................................ [ 97%]
    .................                                                        [100%]
    593 passed in 1.83s

