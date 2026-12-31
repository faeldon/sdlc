# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b5068015-e4ba-47aa-a98a-36b59292a9b2
Task: land-review

### Call 1

Command:
    git diff 7f538e06753f8e4bcd297035d7ec80be3d8ad1ae...HEAD --stat && cat .sdlc/work/795-*/intent.md && ls .sdlc/work/795-*; cat .sdlc/work/795-*/checks.md; cat .sdlc/work/795-*/build/round-*.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    grep -qzE '\*\*`guide[[:space:]]+passage`\*\*:.*Specified:[[:space:]]+`docs/REFERENCE\.md`\.[[:space:]]+Depends[[:space:]]+on:[[:space:]]+`/sdlc:setup`' docs/FEATURES.md
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: a18920ee628e7d6c07b1e228b469c3e87fb2eced
    Changed: 206104c1f995a2c3ef543645ddcdb3852dd0538b6c579b2e6fb58a8c0ebdd29b
    Build: b1232f170ad7c4a9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 374.4s, ended 2026-12-31T05:03:05Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    git diff 7f538e06753f8e4bcd297035d7ec80be3d8ad1ae...HEAD -- scripts/sdlc.py skills AGENTS.md docs/FEATURES.md | head -450; grep -n "^R[0-9]*\|^- \*\*R" .sdlc/work/795-*/spec.md | head -30
Exit: 0
Stages: 0 0
Output:
    +  by path and line number.

     ## Step 1 — Show it

    20:R1. `guide_passage(root)` in `scripts/sdlc.py` returns `{present, target, declined, text}`, and reads files alone: `tests/test_readiness.py::test_the_passage_check_reads_files_alone` patches `sdlc.subprocess.run` to raise, as `test_an_un
    22:R2. `present` is the path of the first guide file with a line naming `/sdlc:intent`, else null. The guide files are `docs.policy`, `CLAUDE.md`, `.claude/CLAUDE.md` and `AGENTS.md`, plus, for a file whose non-blank lines are all `@path` i
    29:R3. `target` is the one file a proposal goes in, never also a `CLAUDE.md` that only imports it. It is the first match of:
    37:R4. `text` is the constant `GUIDE_PASSAGE` with `{process}` filled from `docs.process`. `test_the_passage_names_the_configured_process_doc` fails if any of these breaks:
    42:R5. `[docs] guide_passage` is a boolean key with a default of `true`, in `CONFIG_KEYS` and `BOOL_KEYS`, and shown in `config`'s `docs` JSON. With `false`, `declined` is true. A value that isn't a boolean gets `docs.guide_passage must be
    44:R6. The policy-doc rule (`AGENTS.md` when there is no `CLAUDE.md` and the host named no policy) is split out of `_resolve_docs()` into one helper, which `_resolve_docs()` and `guide_passage()` both call. `tests/test_config_resolution.py`
    46:R7. `readiness` has a `passage` item and a top-level `passage` object (`guide_passage()`'s dict):
    52:R8. `setup_nudge()` treats the passage as it treats `land_unchosen()`: with a record older than the plugin and nothing else to draft, a missing passage keeps today's line (`set up with <v>, the plugin is <v>  /sdlc:setup`), with no new w
    54:R9. Uninstall's `mentions` lists each non-blank line of the passage, the way setup renders it, found in a policy or context doc, besides the `MENTIONS_RE` lines it lists today. `test_uninstall_lists_the_passage_s_lines` fails if the pass
    56:R10. `setup_writable()` includes `guide_passage()`'s `target`, so `setup-commit` can commit the passage in an imported guide outside `docs.context`. `test_setup_may_commit_the_passage_s_target` fails if `setup-commit --check docs/GUIDE.m
    58:R11. The `set-up` case's fixture (`evals/fixtures/set-up/change/AGENTS.md`) holds the passage. Any test fixture that asserts `complete` gains the passage or the key, so `tests/test_evals.py::test_the_set_up_fixture_is_complete` and `test
    60:R12. `skills/setup/drafts.md` changes in two places, and the `checks.md` section *Setup drafts and asks about the passage* exits non-zero until both are there:
    66:R13. `docs/REFERENCE.md` says what the passage is, where it goes, what counts as having it, the `passage` readiness item, the `docs.guide_passage` key and its `false`, and uninstall's listing: in its `[docs]` example and in *The docs*, b
    68:R14. This repo's own `AGENTS.md` holds the passage as setup renders it, with `.sdlc/SDLC.md`, outside *Architecture*. The `checks.md` section *This repo has the passage* runs `sdlc.py readiness` here and fails unless the `passage` item i
    70:R15. `docs/FEATURES.md` has a `guide passage` entry (`Specified: docs/REFERENCE.md`, `Depends on: /sdlc:setup`). The `checks.md` section *The feature map names the passage* fails without it, and `test_the_feature_map_points_at_real_thing
    131:- **Reading "leave one out" at the WAIT as the no.** Today that answer means "not this run" (a `direct` line left out is offered again). Making it permanent for one edit would change what the answer means.

### Call 3

Command:
    S=$PWD/scripts/sdlc.py; t=$(mktemp -d); cd $t && git init -q && git commit -q --allow-empty -m i && mkdir -p .sdlc && echo "# x" > AGENTS.md && echo "@AGENTS.md" > CLAUDE.md
    rd(){ uv run --quiet --script $S readiness 2>&1 | python3 -c "import sys,json;d=json.load(sys.stdin);print([i for i in d['items'] if i['name']=='passage'] if 'items' in d else d.keys());print(d.get('passage'))"; }
    rd
    printf '[docs]\nguide_passage = false\n' > .sdlc/config.toml; rd
    printf '[docs]\nguide_passage = "no"\n' > .sdlc/config.toml; uv run --quiet --script $S config 2>&1 | head -5
    rm .sdlc/config.toml; printf '\nWe use /sdlc:intent for changes.\n' >> AGENTS.md; rd
    cd $(mktemp -d) && git init -q && uv run --quiet --script $S readiness | python3 -c "import sys,json;d=json.load(sys.stdin);print(d['passage'])"
Exit: 0
Output:
    [{'name': 'passage', 'status': 'missing', 'detail': 'no guide file says changes start with /sdlc:intent: setup offers the passage for AGENTS.md', 'required': False}]
    {'present': None, 'target': 'AGENTS.md', 'declined': False, 'text': "## Changes go through sdlc\n\nA change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and\nopens it as a change. Only a Tier 0 change (a
    [{'name': 'passage', 'status': 'ok', 'detail': 'left out: `docs.guide_passage = false`', 'required': False}]
    {'present': None, 'target': 'AGENTS.md', 'declined': True, 'text': "## Changes go through sdlc\n\nA change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and\nopens it as a change. Only a Tier 0 change (a
    {
      "config_file": ".sdlc/config.toml",
      "work": {
        "dir": "<tmp>/tmp.opNrlHz1Ox/.sdlc/work",
        "rel": ".sdlc/work",
    [{'name': 'passage', 'status': 'ok', 'detail': 'AGENTS.md', 'required': False}]
    {'present': 'AGENTS.md', 'target': 'AGENTS.md', 'declined': False, 'text': "## Changes go through sdlc\n\nA change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and\nopens it as a change. Only a Tier 0 ch
    {'present': None, 'target': 'AGENTS.md', 'declined': False, 'text': "## Changes go through sdlc\n\nA change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and\nopens it as a change. Only a Tier 0 change (a
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/795-guide-file-names-the-process

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py readiness | python3 -c "import sys,json;d=json.load(sys.stdin);print([i for i in d['items'] if i['name']=='passage'])"; uv run --group dev pytest -q -n 2 tests/test_readiness.py -k "passage" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    [{'name': 'passage', 'status': 'ok', 'detail': 'AGENTS.md', 'required': False}]
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 0.54s

### Call 5

Command:
    for p in 'guide_passage[[:space:]]+=[[:space:]]+true[[:space:]]+#' '\*\*The[[:space:]]+guide[[:space:]]+passage\.\*\*' '`passage`[[:space:]]+item' 'the[[:space:]]+passage.s[[:space:]]+lines' 'only[[:space:]]+imports'; do grep -qzE "$p" docs/REFERENCE.md && echo ok || echo MISS "$p"; done
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok

