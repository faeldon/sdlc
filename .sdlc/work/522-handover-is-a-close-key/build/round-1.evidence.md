# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf28c960-cda8-4bb8-9875-c170cb879a25
Task: build

### Call 1

Command:
    cd .sdlc/work/522-handover-is-a-close-key && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; cd ../../..; git status --short; git log --oneline -3; git grep -n -i "handover" -- . ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-260
Exit: 75
Output:
    522-handover-is-a-close-key: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 2

Command:
    ls -R .sdlc/work/522-handover-is-a-close-key; git status --short; git log --oneline -3; git grep -n -i "handover" -- . ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-260
Exit: 0
Output:
    tests/test_deploy.py:7:`land_deploy_handover` lists; never retried. Close refuses another change while one is open,
    tests/test_deploy.py:205:    ("command", "handover", "state"),
    tests/test_deploy.py:214:def test_a_handover_exit_is_waiting(tmp_path, monkeypatch, command, handover, state) -> None:
    tests/test_deploy.py:215:    """516 R2: an exit the handover codes list is `waiting`, with the exit, line and tail a stopped
    tests/test_deploy.py:219:    got = sdlc.closing._run_deploy(tmp_path, f"echo said it; {command}", handover)
    tests/test_deploy.py:231:    never = sdlc.closing._run_deploy(tmp_path, command, handover)
    tests/test_deploy.py:236:    return sdlc.closing._stopped(code, stdout, stderr, handover=(77,))
    tests/test_deploy.py:272:    stopped = sdlc.closing._stopped(3, f"{said}\n", "", handover=(77,))
    tests/test_deploy.py:274:    assert sdlc.closing._stopped(0, f"{said}\n", "", handover=(77,)) == {"state": "done"}
    tests/test_deploy.py:317:def _handover(tmp_path: Path) -> tuple[str, Path]:
    tests/test_deploy.py:319:    anything ran it, then exits 77; and the config that names 77 a handover."""
    tests/test_deploy.py:323:    return _script(tmp_path, body) + "land_deploy_handover = [77]\n", made
    tests/test_deploy.py:327:    """516 R4, R6: an exit the base branch lists as a handover leaves the change landed, close
    tests/test_deploy.py:333:    config, made = _handover(tmp_path)
    tests/test_deploy.py:374:def test_a_change_cannot_turn_on_its_own_handover(tmp_path, capsys, monkeypatch) -> None:
    tests/test_deploy.py:375:    """516 R5: the handover codes are the base branch's from before the merge: a change whose own
    tests/test_deploy.py:376:    commit adds `land_deploy_handover = [77]` has its own exit-77 deploy stopped; the next
    tests/test_deploy.py:378:    config, _ = _handover(tmp_path)
    tests/test_deploy.py:379:    root = _repo(tmp_path, config.replace("land_deploy_handover = [77]\n", ""))
    tests/test_deploy.py:784:        # 516 R7: a handover, its person's command when it printed one, else its own line.

### Call 3

Command:
    git grep -n "CLOSE_KEYS\|close_keys_set\|_close_value" ; git grep -n "close_cleanup" -- docs README.md AGENTS.md plugins skills templates guide scripts .sdlc/*.md| cut -c1-330; cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 4

Command:
    grep -n "CLOSE_KEYS" -B14 -A75 plugins/factory/scripts/landing.py | sed -n 1,260p
Exit: 0
Output:
    1345-    by a test. False when it stays."""
    1346-    try:
    1347-        os.chmod(ws, 0o700)
    1348-        for top, dirs, _ in os.walk(ws):
    1349-            for d in dirs:
    1350-                if not os.path.islink(os.path.join(top, d)):
    1351-                    os.chmod(os.path.join(top, d), 0o700)
    1352-        shutil.rmtree(ws)
    1353-    except OSError:
    1354-        return False
    1355-    return not ws.exists()
    1356-
    1357-
    1358-@contextmanager
    1359-def _base_tree(home: Path, commit: str) -> Iterator[Path | None]:
    1360-    """A fresh checkout of `commit`'s tracked files under the system temp dir, from a throwaway
    1361-    index, LFS unfetched, removed when the block ends: nothing written into a checkout, an index
    1362-    or the worktree list. A copy of `sdlc.py`'s, pinned by a test. None when git couldn't."""
    1363-    tmp = Path(tempfile.mkdtemp(prefix="sdlc-cases-"))
    1364-    try:

### Call 5

Command:
    sed -n 1245,1285p tests/test_modules.py; grep -n "452\|unset" tests/test_land.py | head -60; sed -n 222,262p plugins/factory/README.md; sed -n 150,175p plugins/factory/skills/land/SKILL.md; sed -n 122,190p docs/REFERENCE.md; git grep -n -i "sets what a close\|close keys\|close key\|release\.remote\|archive\.command" -- docs plugins README.md AGENTS.md guide .sdlc/*.md skills | cut -c1-250; sed -n 1535,1560p plugins/factory/scripts/landing.py
Exit: 0
Output:
        the same order (216 R25). `behind` is how far the change's branch is behind the base branch
        and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
        commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
        before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
        `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
        answer it couldn't read, is a signal, never an exclusion (R8). The close keys the change's own
        config sets (`close_keys_set()`, 452 R1) are one `commands` signal, a config that won't parse
        one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds."""
        signals, excluded = [], []
        kinds = [] if kinds is None else kinds

        def add(kind: str, *texts: str) -> None:
            signals.extend(texts)
            kinds.extend([kind] * len(texts))

        if pre is None:
            pre, out = _preflight(folder, worktree)
            if pre is None:
                add("unread", f"preflight couldn't be read: {out.strip()[-300:]}")
                return signals, []

### Call 6

Command:
    grep -n "commands\b.*signal\|set.* a close\|what a close" plugins/factory/skills/autopilot/SKILL.md plugins/factory/scripts/autopilot.py plugins/factory/README.md docs/*.md
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1484:    a signal from the host's probe, 365 R10, a config of its own that sets what a close runs,
    plugins/factory/scripts/autopilot.py:1485:    a `commands` signal, 452 R10, or what the build doesn't follow yet, an `unbuilt` signal,
    plugins/factory/scripts/autopilot.py:1526:            held[entry["change"]] = ("it sets what a close runs: only the person's yes lands "
    plugins/factory/README.md:240:  a close pushes) carries a `commands` signal naming each key with its value on the base and once
    plugins/factory/README.md:278:  config of its own that sets what a close runs, undone notes, nits to file, a
    plugins/factory/README.md:1526:read, which only you weigh; one whose own diff sets what a close runs (a `commands` signal), held
    plugins/factory/README.md:1527:as `it sets what a close runs: only the person's yes lands it`; one with an `unbuilt` signal (an
    docs/REFERENCE.md:37:close_list = "ls /tmp/cache-{suffix}"       # read-only: what a closed change left outside git
    docs/REFERENCE.md:152:`commands` signal at the factory's landing instead, naming each key with its value on the base

### Call 7

Command:
    sed -n 7229,7385p tests/test_land.py; git grep -n "seven\b" -- plugins/factory docs scripts | grep -i "key\|close"
Exit: 0
Output:
        got = factory.landing._land_readiness(tree, _folder(tree), "auto")
        said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
        assert got["refusal"] == f"the gate is the person's: {said}", got["refusal"]


    @needs_uv
    def test_a_change_that_moves_the_push_remote_carries_a_signal(tmp_path, capsys) -> None:
        """452 D2: `release.remote`, where every later close pushes the base branch, is a close key,
        named after `git.push`, so a change moving it to another remote is shown before the yes."""
        root = _repo(tmp_path)
        tree = _ready(root, "remote", "remote's")
        _sets(tree, '[git]\npush = ["close"]\n\n[release]\nremote = "upstream"\n')
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = out["batch"]
        assert entry["signal_kinds"] == ["commands"] and out["clear"] is False, entry
        assert entry["commands"] == [
            {"key": "git.push", "base": "unset", "lands": '["close"]'},
            {"key": "release.remote", "base": "unset", "lands": '"upstream"'},
        ]
        assert '  - release.remote: unset → "upstream"' in out["shown"], out["shown"]

### Call 8

Command:
    cat > .sdlc/work/522-handover-is-a-close-key/plan.md <<'EOF'
    ---
    id: 522
    slug: handover-is-a-close-key
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 522 — A change that sets `land_deploy_handover` is a `commands` signal at its landing · plan

    > Tier 1: the intent's Approach is the spec. This plan exists because it touches several files.

    ## Files to change

    - `plugins/factory/scripts/landing.py`: the key in `CLOSE_KEYS`, after `land_deploy`, and the
      comment above it. `close_keys_set()` and `_close_value()` are reused as they are.
    - `tests/test_land.py`: the signal's test, beside 452's, on its `_sets()` and `_config()` helpers.
    - `tests/test_modules.py`: `test_close_keys_are_config_keys` counts eight keys.
    - `plugins/factory/skills/land/SKILL.md` (Step 1), `plugins/factory/README.md` and
      `docs/REFERENCE.md`: the key in each list. The autopilot skill lists no close keys: unchanged.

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
    EOF
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p,encoding='utf-8').read()
    anchor='''    assert '  - release.remote: unset → "upstream"' in out["shown"], out["shown"]
    '''
    assert s.count(anchor)==1
    new=anchor+'''

    @needs_uv
    @pytest.mark.parametrize(
        ("base", "mine", "was", "lands"),
        [
            ("", "land_deploy_handover = [77]\\n", "unset", "[77]"),
            ("land_deploy_handover = []\\n", "land_deploy_handover = [77]\\n", "[]", "[77]"),
            ("land_deploy_handover = [77]\\n", "", "[77]", "unset"),
            ("land_deploy_handover = [77]\\n", "land_deploy_handover = [77]\\n", None, None),
        ],
        ids=["sets", "changes", "removes", "as forked"],
    )
    def test_a_change_that_sets_the_handover_codes_carries_a_signal(
        tmp_path, capsys, base, mine, was, lands
    ) -> None:
        """522: `land_deploy_handover` decides how a later close reads its deploy's exit, so a change
        that sets, changes or removes it carries a `commands` signal naming it with its base and
        landed values; one that edits another key and leaves it as it forked carries none."""
        root = _repo(tmp_path)
        _config(root, f"[commands]\\n{base}")
        tree = _ready(root, "handover", "handover's")
        _sets(tree, f"[commands]\\n{mine}\\n[review]\\nsensitive = ['x/']\\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = out["batch"]
        if was is None:
            assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
            return
        key = "commands.land_deploy_handover"
        assert entry["signal_kinds"] == ["commands"] and out["clear"] is False, entry
        assert entry["signals"] == [f"sets what a close runs: {key}: {was} → {lands}"]
        assert entry["commands"] == [{"key": key, "base": was, "lands": lands}]
        assert f"  - {key}: {was} → {lands}" in out["shown"], out["shown"]
    '''
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(anchor,new))
    p='tests/test_modules.py'
    s=open(p,encoding='utf-8').read()
    a='assert len(keys) == 7 and len(set(keys)) == 7, keys'
    assert a in s
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,'assert len(keys) == 8 and len(set(keys)) == 8, keys'))
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal tests/test_modules.py::test_close_keys_are_config_keys 2>&1 | grep -E "^E  |FAILED|passed|failed"
Exit: 0
Output:
    E         Right contains one more item: 'commands'
    E         Use -v to get more diff)
    E       AssertionError: {'change': '001-handover', 'worktree': '<tmp>/pytest-of-<user>/p...4061/test_a_change_that_sets_the_ha1/host/.claude/worktrees/001-handover', 'decision': 'READY',
    E       assert ([] == ['commands']
    E
    E         Right contains one more item: 'commands'
    E         Use -v to get more diff)
    E       AssertionError: {'change': '001-handover', 'worktree': '<tmp>/pytest-of-<user>/p...4061/test_a_change_that_sets_the_ha2/host/.claude/worktrees/001-handover', 'decision': 'READY',
    E       assert ([] == ['commands']
    E
    E         Right contains one more item: 'commands'
    E         Use -v to get more diff)
    E       AssertionError: (('commands', 'land_deploy'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ('git', 'push'), ...)
    E       assert (7 == 8)
    E        +  where 7 = len((('commands', 'land_deploy'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ('git', 'push'), ...))
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[sets]
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[changes]
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[removes]
    FAILED tests/test_modules.py::test_close_keys_are_config_keys - AssertionErro...
    4 failed, 1 passed in 3.81s

### Call 9

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    L='plugins/factory/scripts/landing.py'
    sub(L,'''# The close keys (452): what decides the host commands `sdlc.py close` runs for a landed change,
    # its deploy and cleanup (read from the base branch before its merge) and its archive, push and
    # the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), so an
    # earlier change in a batch sets them for a later close. Copies''','''# The close keys (452): what decides the host commands `sdlc.py close` runs for a landed change,
    # its deploy and cleanup (read from the base branch before its merge) and its archive, push and
    # the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), or how
    # its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), so an earlier
    # change in a batch sets them for a later close. Copies''')
    sub(L,'''    ("commands", "land_deploy"), ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    ''','''    ("commands", "land_deploy"), ("commands", "land_deploy_handover"),
        ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    ''')
    sub('plugins/factory/skills/land/SKILL.md','''(`commands`: `land_deploy`,
    `close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
    `release.remote`, each''','''(`commands`: `land_deploy`,
    `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    `archive.target`, `archive.command`, `git.push` or `release.remote`, each''')
    sub('plugins/factory/README.md','''changes or removes `land_deploy`, `close_cleanup`,
      `close_cleanup_runs`, `archive.target`,''','''changes or removes `land_deploy`,
      `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`, `archive.target`,''')
    sub('docs/REFERENCE.md','''a key a close reads for what it runs (these two, `land_deploy`,
    `archive.target`, `archive.command`, `git.push` and `release.remote`, where it pushes) carries a
    `commands` signal at the factory's landing instead, naming each key with its value on the base
    and once it lands, since a later close runs it.''','''a key a close reads for what it runs (these two, `land_deploy`,
    `land_deploy_handover`, which decides how the deploy's exit is read, `archive.target`,
    `archive.command`, `git.push` and `release.remote`, where it pushes) carries a `commands` signal
    at the factory's landing instead, naming each key with its value on the base and once it lands,
    since a later close reads it.''')
    EOF
    sed -n 236,246p plugins/factory/README.md
    sed -n 158,168p plugins/factory/skills/land/SKILL.md
    git grep -n -i "seven close\|7 close\|close_cleanup_runs" -- docs README.md plugins skills AGENTS.md
    uv run --group dev pytest -q tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal tests/test_modules.py::test_close_keys_are_config_keys
Exit: 0
Output:
    5), or `land.auto` off. A
    change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    docs/REFERENCE.md:39:close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    docs/REFERENCE.md:131:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    docs/REFERENCE.md:141:With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    plugins/factory/README.md:235:  branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
    plugins/factory/README.md:239:  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or `release.remote` (where
    plugins/factory/scripts/landing.py:1198:    in, only while its `close_cleanup_runs` is TOML `true`, as `sdlc.py` keeps a non-bool as off;
    plugins/factory/scripts/landing.py:1213:    if commands.get("close_cleanup_runs") is not True or not isinstance(command, str):
    plugins/factory/scripts/landing.py:1226:    ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    plugins/factory/skills/autopilot/SKILL.md:146:branch's `[commands] close_cleanup_runs` is true and it names `close_cleanup`, the question adds
    plugins/factory/skills/land/SKILL.md:133:its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
    plugins/factory/skills/land/SKILL.md:161:`land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),
    skills/close/SKILL.md:21:of it behind one approval, the cleanup last and only when `commands.close_cleanup_runs` says close
    .....                                                                    [100%]
    5 passed in 2.51s

### Call 10

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('plugins/factory/README.md','''`close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or `release.remote` (where
      a close pushes) carries''','''`close_cleanup`, `close_cleanup_runs`,
      `archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries''')
    sub('plugins/factory/README.md','''carries a `commands` signal naming each key with its value on the base and once
      it lands (`What''','''carries
      a `commands` signal naming each key with its value on the base and once it lands (`What''')
    sub('plugins/factory/skills/land/SKILL.md','''each named with its value on the base and once it lands, or a config that won't
    parse; which''','''each named with its value on
    the base and once it lands, or a config that won't parse; which''')
    EOF
    git diff plugins/factory/README.md plugins/factory/skills docs plugins/factory/scripts
Exit: 0
Output:
         ("archive", "target"), ("archive", "command"), ("git", "push"), ("release", "remote"),
     )  # fmt: skip
     CLOSE_UNSET = "unset"
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index eeaf23e7..5c7ff4d6 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -158,9 +158,9 @@ refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `l
     each change from a fresh checkout of the base branch, its reason in the host's words, shown under
     the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
     (`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    -`close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
    -`release.remote`, each named with its value on the base and once it lands, or a config that won't
    -parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
    +`land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    +`archive.target`, `archive.command`, `git.push` or `release.remote`, each named with its value on
    +the base and once it lands, or a config that won't parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
     5), or `land.auto` off. A
     change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
     unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth

### Call 11

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('plugins/factory/README.md','''once it lands (`What a close runs, as it sets it:` under the change), measured against where the
      change forked, so''','''once it lands
      (`What a close runs, as it sets it:` under the change), measured against where the change forked, so''')
    sub('plugins/factory/skills/land/SKILL.md','''which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
    5), or''','''which autopilot never
    lands), undone notes, nits to file (and how many fell past the cap of 5), or''')
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal 2>&1 | grep -E "^E  +(assert|Assertion.*signal)|FAILED|passed|failed"
Exit: 0
Output:
    E       assert ([] == ['commands']
    E       assert ([] == ['commands']
    E       assert ([] == ['commands']
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[sets]
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[changes]
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[removes]
    3 failed, 1 passed in 6.46s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal 2>&1 | grep -E "^E  +assert|FAILED|passed|failed"
Exit: 0
Output:
    E           assert ('commands' not in ['commands'])
    FAILED tests/test_land.py::test_a_change_that_sets_the_handover_codes_carries_a_signal[as forked]
    1 failed, 3 passed in 4.58s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_land.py -k "close_key or close_value or handover_codes or only_the_base_changed or unparsable_config or push_remote"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 301 deselected in 12.35s

### Call 14

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py tests/test_autopilot.py
Exit: 1
Output:
    ...........................................................              [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    [gw0] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key/.venv/bin/python

        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33041 bytes, past its 33000
    E           assert 33041 <= 33000

    tests/test_skills.py:1429: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 922 passed in 87.65s (0:01:27)

### Call 15

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py
Exit: 75
Output:
    522-handover-is-a-close-key: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 16

Command:
    git grep -n "archive.command" -- README.md docs plugins/factory AGENTS.md
Exit: 0
Output:
    README.md:140:  `.sdlc/` numbers changes, safe on one machine; your own archive command, or none, can stand in
    docs/REFERENCE.md:109:- `archive.command`: `{dir}` is the shipped folder's path, `{id}` and `{slug}` the change's, and
    docs/REFERENCE.md:131:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    docs/REFERENCE.md:152:`archive.command`, `git.push` and `release.remote`, where it pushes) carries a `commands` signal
    docs/REFERENCE.md:363:`archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
    docs/REFERENCE.md:1547:- **`command`**: the repo's own command (`archive.command`) archives the folder at close. It has no
    plugins/factory/README.md:240:  `archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries
    plugins/factory/skills/land/SKILL.md:162:`archive.target`, `archive.command`, `git.push` or `release.remote`, each named with its value on

### Call 17

Command:
    git status --short; git diff plugins/factory/scripts/landing.py plugins/factory/README.md plugins/factory/skills | grep '^[+-]'
Exit: 0
Output:
    --- a/plugins/factory/scripts/landing.py
    +++ b/plugins/factory/scripts/landing.py
    -# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), so an
    -# earlier change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
    +# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), or how
    +# its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), so an earlier
    +# change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
    -    ("commands", "land_deploy"), ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    +    ("commands", "land_deploy"), ("commands", "land_deploy_handover"),
    +    ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    -`close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
    -`release.remote`, each named with its value on the base and once it lands, or a config that won't
    -parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
    -5), or `land.auto` off. A
    +`land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    +`archive.target`, `archive.command`, `git.push` or `release.remote`, each named with its value on
    +the base and once it lands, or a config that won't parse; which autopilot never
    +lands), undone notes, nits to file (and how many fell past the cap of 5), or `land.auto` off. A

### Call 18

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('plugins/factory/skills/land/SKILL.md','''`land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    `archive.target`, `archive.command`, `git.push` or `release.remote`, each named with its value on
    the base and once it lands, or a config that won't parse; which autopilot never
    lands), undone''','''`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    `archive.command`, `git.push` or `release.remote`, each with its base and landed values, or a
    config that won't parse; which autopilot never lands), undone''')
    sub('plugins/factory/README.md','''measured against where the change forked, so a key only the base moved is never its; a config that won't parse is the same
      signal, never an exclusion. The
    ''','''measured against where the
      change forked, so a key only the base moved is never its; a config that won't parse is the same
      signal, never an exclusion. The
    ''')
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; git diff plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
       signal, never an exclusion. The
       question then says your yes covers what its changes set taking effect, so such a batch never
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index eeaf23e7..e6f6a152 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -158,10 +158,9 @@ refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `l
     each change from a fresh checkout of the base branch, its reason in the host's words, shown under
     the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
     (`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    -`close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
    -`release.remote`, each named with its value on the base and once it lands, or a config that won't
    -parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
    -5), or `land.auto` off. A
    +`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    +`archive.command`, `git.push` or `release.remote`, each with its base and landed values, or a
    +config that won't parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of 5), or `land.auto` off. A
     change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
     unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
     passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest

### Call 19

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p,encoding='utf-8').read()
    a='''nits to file (and how many fell past the cap of 5), or `land.auto` off. A
    change landed'''
    assert s.count(a)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,'''nits to file (and
    how many fell past the cap of 5), or `land.auto` off. A change landed'''))
    EOF
    sed -n 158,168p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
    (`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    `land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    `archive.command`, `git.push` or `release.remote`, each with its base and landed values, or a
    config that won't parse; which autopilot never lands), undone notes, nits to file (and
    how many fell past the cap of 5), or `land.auto` off. A change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    report them as it words them.

### Call 20

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p,encoding='utf-8').read()
    a='''A change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed'''
    assert s.count(a)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,'''A change landed with
    paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed'''))
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                    |  7 ++++---
     plugins/factory/README.md            |  9 +++++----
     plugins/factory/scripts/landing.py   |  8 +++++---
     plugins/factory/skills/land/SKILL.md | 10 +++++-----
     tests/test_land.py                   | 33 +++++++++++++++++++++++++++++++++
     tests/test_modules.py                |  2 +-
     6 files changed, 53 insertions(+), 16 deletions(-)

### Call 21

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py::test_close_keys_are_config_keys
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 50%]
    ........................................................................ [ 63%]
    ........................................................................ [ 76%]
    ........................................................................ [ 89%]
    ..............................................................           [100%]
    566 passed in 3.57s

### Call 22

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 23

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "commands or close or land"
Exit: 0
Output:
    ............................                                             [100%]
    28 passed, 150 deselected in 26.43s

### Call 24

Command:
    sed -n 262,320p tests/test_autopilot.py; git log --oneline -1; git status --short
Exit: 0
Output:
            pre,
            unreviewed=None,
            kinds=kinds,
            behind=(25, ["src/a.py"]),
        )
        assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
        assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
        assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
        assert kinds[signals.index("impact: major")] == "impact"
    59484b03 File 2026-12-22-7
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/522-handover-is-a-close-key/

### Call 25

Command:
    git grep -n "it sets what a close runs\|\"commands\"\]" -- tests/test_autopilot*.py tests/test_autopilot_run.py tests/ | head
Exit: 0
Output:
    tests/test_adoption.py:180:    commands = dict(out["commands"])
    tests/test_autopilot.py:4148:        {"change": sets, "signal_kinds": ["commands"], "signals": [said],
    tests/test_autopilot.py:4162:    why = f"it sets what a close runs: only the person's yes lands it: {said}"
    tests/test_cleanup.py:222:    assert cfg["commands"]["close_cleanup_runs"] is False
    tests/test_config_resolution.py:41:    assert set(out["commands"]) == set(sdlc.CONFIG_KEYS["commands"])
    tests/test_config_resolution.py:42:    commands = dict(out["commands"])
    tests/test_config_resolution.py:125:    assert out["commands"]["check"] == "make check"
    tests/test_config_resolution.py:126:    assert out["commands"]["build_when"] == "^src/"
    tests/test_config_resolution.py:127:    assert out["commands"]["scan"] is None
    tests/test_config_resolution.py:209:    assert out["commands"]["land_deploy"] is None

### Call 26

Command:
    uv run --group dev pytest -q tests/test_land.py -k "close_key or close_value or handover_codes or only_the_base_changed or unparsable_config or push_remote"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 301 deselected in 8.62s

### Call 27

Command:
    sed -n 4125,4147p tests/test_autopilot.py | grep "def test"; uv run --group dev pytest -q tests/test_autopilot.py -k "commands or close or land" --collect-only | grep -i "sets\|close"
Exit: 0
Output:
    def test_land_batch_holds_a_change_that_sets_a_close_key(tmp_path, monkeypatch) -> None:
    tests/test_autopilot.py::test_autopilot_begin_refusals[a closed milestone-M2 isn't an open goal or milestone in the direction doc]
    tests/test_autopilot.py::test_a_seed_with_an_issue_is_opened_with_closes
    tests/test_autopilot.py::test_an_agent_run_reads_the_closes_once
    tests/test_autopilot.py::test_land_batch_holds_a_change_that_sets_a_close_key

