# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 07e32743-f873-4e68-98ac-2a8c5a7f4a2b
Task: rework

### Call 1

Command:
    cat .sdlc/work/789-a-patch-round-owns-only-its-own-edits/reviews/round-1/verified.md; sed -n 20,45p plugins/factory/skills/build/patch-round.md
Exit: 0
Output:
    `patch.running` says one is open):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
    ```

    On a refusal, show it and stop. With `unmade`, name each path: an edit outside the change's folder
    that no patch round made, on a change a train put back, which the landing refuses until it is
    removed; the round opens all the same. Then take the round's steps, each named by its reading's
    `next`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
    ```

    - `build`: `agent <NNN> --task patch`, in the background.
    - `gate`: `gate <NNN> --patch`, in the background.
    - `fix`: `agent <NNN> --task patch-fix`, in the background.
    - `review`: each role in `missing`, all together in the background,
      `agent <NNN> --task patch-review --role <role>`. No arbiter runs: a `CHANGES` stops the round, and

### Call 2

Command:
    grep -n "patch_unreviewed(\|_unreviewed_at_test(\|land_signals(" plugins/factory/scripts/*.py | grep -v "def " ; sed -n '/^def _unreviewed_at_test/,/^def land_message/p' plugins/factory/scripts/landing.py | head -16; sed -n '/^def land_signals/,/def add/p' plugins/factory/scripts/landing.py
Exit: 0
Output:
        the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
        (`unbuilt_signals()`, 456 R7). The exclusions
        are an irreversible path the approver proposed no way back for, a bug it proposed that
        `bad_bugs()` refuses, and an open default the build doesn't follow yet
        (`factory.unfollowed_defaults()`, 693 R7), which no yes may confirm.
        A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is
        `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
        `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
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

### Call 3

Command:
    sed -n 2490,2515p plugins/factory/scripts/landing.py; sed -n 3462,3500p plugins/factory/scripts/landing.py
Exit: 0
Output:
        pre, said = _preflight(folder, root)
        if pre is None:
            return {**out, "refusal": f"preflight couldn't be read: {said.strip()[-300:]}"}
        out["pre"] = pre
        out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg)
        # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
        signals, excluded = land_signals(
            folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto"
        )
        if excluded:
            return {**out, "refusal": f"ship it by hand: {'; '.join(excluded)}"}
        if by == "auto" and signals:
            return {**out, "refusal": f"the gate is the person's: {'; '.join(signals)}"}
        at_test = meta.get("stage") == "test"
        if at_test and impact is None:
            return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
        # Cases run after the yes, a result it never showed included, never land on it (632 R7).
        if at_test and (why := cases_unseen(root, folder, read_shown(root)[0], pre)):
            way = CASES_WAY.format(id=folder.name.split("-")[0])
            return {**out, "refusal": f"{why}: {way}"}

### Call 4

Command:
    git grep -n '"unmade"\|`unmade`\|unmade_said' -- plugins scripts tests docs README.md | grep -v "^plugins/factory/scripts/landing.py" | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/patch_round.py:416:    prints names under `unmade` each edit no done round made (`landing.unmade_edits()`, 780),
    plugins/factory/scripts/patch_round.py:473:        out["unmade"] = unmade
    plugins/factory/scripts/patch_round.py:917:    has ended. The round, with `unmade` as `cmd_patch()` gives it (780), or None and why."""
    plugins/factory/scripts/patch_round.py:961:        out["unmade"] = unmade
    plugins/factory/skills/build/patch-round.md:32:On a refusal, show it and stop. With `unmade`, name each path: an edit outside the change's folder
    tests/test_land_base.py:2173:    tree = _ready(root, "unmade", "unmade's one")
    tests/test_land_base.py:2303:    assert out.get("unmade") == ["README.md"], out
    tests/test_land_base.py:2308:    assert code == 0 and "unmade" not in out, out
    tests/test_land_base.py:2604:    path = "kept.txt" if case == "unmade" else "patched.txt"
    tests/test_land_base.py:2609:@pytest.mark.parametrize("case", ["unmade", "after", "taken"])

### Call 5

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "earlier_round_added or cut_short or owners_once or changed_after_it_ended" 2>&1 | grep -E "^E   .*(assert|Error)|^(FAILED|ERROR)|passed|failed" | cut -c1-220 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'unmade_said'
    E       KeyError: 'unmade_said'
    E       KeyError: 'unmade_said'
    E       KeyError: 'unmade_said'
    E       AssertionError: {'change': '001-added', 'state': 'refused', 'refusals': ["untracked outside the change's folder, there before patch round 2 opened: added.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E       AssertionError: assert ['kept.txt'] == []
    E       AssertionError: ['001-once', '001-once', '001-once']
    E       assert ['001-once', ...', '001-once'] == ['001-once']
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[edit]
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[staged]
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[rm]
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[mv]
    FAILED tests/test_land_base.py::test_a_file_an_earlier_round_added_lands_with_the_later_round_that_changed_it
    FAILED tests/test_land_base.py::test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun
    FAILED tests/test_land_base.py::test_land_check_reads_a_changes_round_owners_once
    7 failed in 7.37s

### Call 6

Command:
    sed -n '/^def round_owners/,/^def unmade_said/p' plugins/factory/scripts/landing.py
Exit: 0
Output:
        each before the yes (`unmade_said()`). [] for a build still uncommitted (`stage: test`, or a
        commit that failed), whose edits are all its own, or a HEAD that isn't the landing's commit.
        None when git, or a round's records, can't be read."""
        meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        if meta.get("stage") != "shipped" or factory._commit_failed(root, folder):
            return []
        message = factory._git(root, "log", "-1", "--format=%B") or ""
        if f"\n{factory.run_records.LANDED}: " not in "\n" + message:
            return []
        entries = _status_entries(root, olds=True)
        owners = owners or round_owners(root, folder)
        if entries is None or owners is None:
            return None
        made = set().union(*owners["owned"].values())
        rel = folder.relative_to(root).as_posix() + "/"
        counted = _counted_dirty(root, folder, entries)
        return sorted({p for p in counted if not p.startswith(rel) and p not in made})


    def unmade_said(

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:80]
        s = s.replace(old, new)

    rep('''    vouched records, never from the worktree as it stands: `{owned, after, taken}`. A round with
        an end tree (`DONE-TREE:`) owns the paths it changed from its opening tree (`BASE-TREE:`) to
        its end tree, and those it takes in (R6): the paths a stopped round before it, but after every
        round already amended in, changed from its opening tree to its `STOP-TREE:` where the
        stopped round's end and this round's opening agree. It owns none of them that differ between''',
    '''    vouched records, never from the worktree as it stands: `{owned, after}`. A round with an end
        tree (`DONE-TREE:`) owns the paths it changed from its opening tree (`BASE-TREE:`) to its end
        tree, and those it takes in (R6): the paths a stopped round before it changed from its opening
        tree to its `STOP-TREE:`, where the stopped round's end and this round's opening agree, and
        that are still uncommitted, differing between the change's commit (`HEAD`, or the commit a
        stopped rebase replays) and now, so an edit an earlier amend took in is never taken twice,
        and an amend cut short reads the same owners on its rerun. It owns none of them that differ
        between''')
    rep('''    less a later deletion (`_gone_unmade()`). `owned` is round → its paths, and `taken` the paths
        owned by a take-in. None when git can't read a tree, or a round's records can't be read."""''',
    '''    less a later deletion (`_gone_unmade()`). `owned` is round → its paths. None when git can't
        read a tree, or a round's records can't be read."""''')
    rep('''        return {"owned": {}, "after": {}, "taken": set()}
        now = factory.worktree_tree(root)
        if now is None:
            return None
        asks = factory.patch_asks(root, folder)
        floor = max(factory.done_patches(root, folder) - set(rounds), default=0)
        stops: dict[int, tuple[set[str], str]] = {}
        for j in factory.patch_rounds(folder):
            if j > floor and j in asks and (tree := _stop_tree(root, folder, j)):''',
    '''        return {"owned": {}, "after": {}}
        now = factory.worktree_tree(root)
        if now is None:
            return None
        commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
        if (uncommitted := _tree_paths(root, commit, now)) is None:
            return None
        asks = factory.patch_asks(root, folder)
        stops: dict[int, tuple[set[str], str]] = {}
        for j in factory.patch_rounds(folder):
            if j < rounds[-1] and j in asks and (tree := _stop_tree(root, folder, j)):''')
    rep('''            stops[j] = (changed, tree)''', '''            stops[j] = (changed & uncommitted, tree)''')
    rep('''    took_by: dict[int, set[str]] = {}
    ''', '')
    rep('''        ends[k], owned[k], took_by[k] = end, mine - since, took''',
        '''        ends[k], owned[k] = end, mine - since''')
    rep('''    return {
            "owned": owned,
            "after": {p: said for p, said in after.items() if p not in made},
            "taken": {p for k in ends for p in took_by[k] & owned[k]},
        }''', '''    return {"owned": owned, "after": {p: said for p, said in after.items() if p not in made}}''')

    # the put-back test, shared
    rep('''def unmade_edits(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:''',
    '''def _put_back(root: Path, folder: Path) -> bool:
        """Whether change `folder` is shipped with its landing commit at worktree `root`'s HEAD, as a
        train that put it back leaves it (780), its commit not one that failed."""
        meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        if meta.get("stage") != "shipped" or factory._commit_failed(root, folder):
            return False
        message = factory._git(root, "log", "-1", "--format=%B") or ""
        return f"\\n{factory.run_records.LANDED}: " in "\\n" + message


    def put_back_owners(root: Path, folder: Path) -> dict | None:
        """`round_owners()` for a change put back (`_put_back()`), read once by a caller that hands
        it to each of its readers (`unmade_edits()`, `unmade_said()`, `patch_unreviewed()`); None for
        any other change, whose readers read none, or read it themselves."""
        return round_owners(root, folder) if _put_back(root, folder) else None


    def unmade_edits(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:''')
    rep('''    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        if meta.get("stage") != "shipped" or factory._commit_failed(root, folder):
            return []
        message = factory._git(root, "log", "-1", "--format=%B") or ""
        if f"\\n{factory.run_records.LANDED}: " not in "\\n" + message:
            return []
        entries = _status_entries(root, olds=True)
        owners = owners or round_owners(root, folder)''',
    '''    if not _put_back(root, folder):
            return []
        entries = _status_entries(root, olds=True)
        owners = owners or round_owners(root, folder)''')

    # amend's strays
    rep('''        # A stopped round's untracked file a done round took in is that round's (789 R6).
            there = [p for p in there if p not in owners["taken"]]''',
    '''        # A file a round owns is that round's, though untracked as this one opened (789 R5, R6).
            there = [p for p in there if p not in made]''')
    rep('''    if why := unmade_refusal(root, folder, owners):
            return why
        asks = factory.patch_asks(root, folder)''',
    '''    if why := unmade_refusal(root, folder, owners):
            return why
        made = set().union(*owners["owned"].values())
        asks = factory.patch_asks(root, folder)''')
    rep('''    left, and one a done round took in from a stopped round (789 R6).''',
        '''    left, and one a round owns (789 R5, R6), added by an earlier round or a stopped one.''')

    # patch_unreviewed
    rep('''def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:''',
        '''def patch_unreviewed(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:''')
    rep('''    owners = round_owners(root, folder) if rounds else None
        for k in rounds:
            item, why = _patch_item(root, folder, k, asks.get(k), owners)
            if why:
                return None''',
    '''    owners = owners or (round_owners(root, folder) if rounds else None)
        for k in rounds:
            item, why = _patch_item(root, folder, k, asks.get(k), owners)
            if why:
                return None''')
    rep('''    the commit or where it left the base, so the landing asks."""''',
        '''    the commit or where it left the base, so the landing asks. `owners` is the caller's
        `round_owners()` reading, when it has one (`put_back_owners()`)."""''')

    # _unreviewed_at_test
    rep('''def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:''',
        '''def _unreviewed_at_test(
        root: Path, folder: Path, cfg: dict, owners: dict | None = None
    ) -> list[str] | None:''')
    rep('''    (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""''',
        '''    (`patch_unreviewed()`, 519, given the caller's `owners`), never the snapshot, which a rebase
        may have left behind."""''')
    rep('''        return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder)''',
        '''        return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder, owners)''')

    # land_signals
    rep('''    named: list[dict] | None = None,
    ) -> tuple[list, list]:''', '''    named: list[dict] | None = None,
        owners: dict | None = None,
    ) -> tuple[list, list]:''')
    rep('''    one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds."""''',
        '''    one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds.
        `owners` is the caller's `put_back_owners()`, read once for every reader here (789)."""''')
    rep('''    unmade = unmade_edits(worktree, folder)
        if unmade is None''', '''    unmade = unmade_edits(worktree, folder, owners)
        if unmade is None''')
    rep('''        add("unreviewed", *unmade_said(worktree, folder, unmade, " before the yes"))''',
        '''        add("unreviewed", *unmade_said(worktree, folder, unmade, " before the yes", owners))''')

    # change_entry
    rep('''    pre, said = _preflight(folder, worktree)
        unreviewed = _unreviewed_at_test(worktree, folder, cfg)
        base = factory._base(worktree)''', '''    pre, said = _preflight(folder, worktree)
        owners = put_back_owners(worktree, folder)
        unreviewed = _unreviewed_at_test(worktree, folder, cfg, owners)
        base = factory._base(worktree)''')
    p.write_text(s)
    EOF
    sed -n '/^def change_entry/,/^    return/p' plugins/factory/scripts/landing.py | grep -n "land_signals(" -A12
Exit: 0
Stages: 0 0
Output:
    15:    signals, excluded = land_signals(
    16-        folder,
    17-        worktree,
    18-        r["decision"],
    19-        cfg,
    20-        pre or {},
    21-        unreviewed=unreviewed,
    22-        kinds=kinds,
    23-        behind=_behind_base(worktree, base) if base else None,
    24-        probe=probe,
    25-        named=named,
    26-    )
    27-    if pre is None:

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:80]
        s = s.replace(old, new)
    rep('''        probe=probe,
            named=named,
        )''', '''        probe=probe,
            named=named,
            owners=owners,
        )''')
    rep('''    # Before anything is committed, stacked or gated (780): an amend commits what is staged.
        if why := unmade_refusal(root, folder):
            return {**out, "refusal": why}''', '''    # Before anything is committed, stacked or gated (780): an amend commits what is staged. One
        # reading of the rounds' owners serves each reader below (789).
        owners = put_back_owners(root, folder)
        if why := unmade_refusal(root, folder, owners):
            return {**out, "refusal": why}''')
    rep('''    out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg)
        # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
        signals, excluded = land_signals(
            folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto"
        )''', '''    out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg, owners)
        # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
        signals, excluded = land_signals(
            folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto", owners=owners
        )''')
    p.write_text(s)

    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old_cmd = '''    if unmade := factory.landing.unmade_edits(root, folder):
            out["unmade"] = unmade
        return factory.emit(out)'''
    new_cmd = '''    out.update(_unmade_named(root, folder))
        return factory.emit(out)'''
    rep(old_cmd, new_cmd)
    rep('''    if unmade := factory.landing.unmade_edits(root, folder):
            out["unmade"] = unmade
        return out, ""''', '''    out.update(_unmade_named(root, folder))
        return out, ""''')
    rep('''def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:''', '''def _unmade_named(root: Path, folder: Path) -> dict:
        """What a round's opening names of the edits no done round owns, on a change a train put back
        (780, 789 R4): `unmade`, each path (`landing.unmade_edits()`), and `unmade_said`, the
        landing's words for them (`landing.unmade_said()`), a path a round changed that changed after
        it ended named with that round and its end tree, to be put back, never removed; both from one
        reading of the rounds' owners. Empty with none."""
        owners = factory.landing.put_back_owners(root, folder)
        if not (unmade := factory.landing.unmade_edits(root, folder, owners)):
            return {}
        said = factory.landing.unmade_said(root, folder, unmade, " before the landing", owners)
        return {"unmade": unmade, "unmade_said": said}


    def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:''')
    rep('''    prints names under `unmade` each edit no done round made (`landing.unmade_edits()`, 780),
        which the landing refuses, and refuses nothing for it.''', '''    prints names under `unmade` each edit no done round owns, and under `unmade_said` the words
        the landing refuses them in (`_unmade_named()`, 780, 789 R4), and refuses nothing for it.''')
    rep('''    has ended. The round, with `unmade` as `cmd_patch()` gives it (780), or None and why."""''',
        '''    has ended. The round, with `unmade` and `unmade_said` as `cmd_patch()` gives them (780, 789),
        or None and why."""''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts && uv run --group dev ruff format --check plugins/factory/scripts tests | tail -1
Exit: 1
Stages: 1
Output:
    4191 |     untracked path outside the folder that the ask record listed as there before the round is
    4192 |     still there, but for one the base ignores (`_base_ignored()`), which an earlier amend may have
    4193 |     left, and one a round owns (789 R5, R6), added by an earlier round or a stopped one. `build/patch-<k>.amended`,
         |                                                                                                     ^^^^^^^^^^^^^^^
    4194 |     vouched, names the paths, so a rerun amends nothing twice. A round done before the first
    4195 |     landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
         |

    E501 Line too long (125 > 100)
       --> plugins/factory/scripts/patch_round.py:417:101
        |
    415 |     outside the folder (`UNTRACKED:`). Writes nothing else. On a change a train put back, what it
    416 |     prints names under `unmade` each edit no done round owns, and under `unmade_said` the words
    417 |     the landing refuses them in (`_unmade_named()`, 780, 789 R4), and refuses nothing for it. Refused, writing nothing, in an
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
    418 |     agent's session, for an untracked name the record can't hold (`broken_name_refusal()`,
    419 |     764), under autopilot, while a round runs, and wherever `start` offers none."""
        |

    Found 2 errors.

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests | tail -1 && sed -n '/^def _amend_patch/,/^def _close_stopped/p' plugins/factory/scripts/landing.py | sed -n 18,40p
Exit: 1
Stages: 1
Output:
    4192 |     still there, but for one the base ignores (`_base_ignored()`), which an earlier amend may have
    4193 |     left, and one a round owns (789 R5, R6), added by an earlier round or a stopped one.
    4194 |     `build/patch-<k>.amended`, vouched, names the paths, so a rerun amends nothing twice. A round done before the first
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    4195 |     landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
    4196 |     480); here every round's paths come from one `round_owners()` reading made before anything
         |

    E501 Line too long (122 > 100)
       --> plugins/factory/scripts/patch_round.py:418:101
        |
    416 |     prints names under `unmade` each edit no done round owns, and under `unmade_said` the words
    417 |     the landing refuses them in (`_unmade_named()`, 780, 789 R4), and refuses nothing for it.
    418 |     Refused, writing nothing, in an agent's session, for an untracked name the record can't hold (`broken_name_refusal()`,
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    419 |     764), under autopilot, while a round runs, and wherever `start` offers none."""
    420 |     if os.environ.get(factory.AGENT_SESSION_ENV):
        |

    Found 2 errors.

### Call 10

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py tests/test_modules.py -k "earlier_round_added or cut_short or owners_once or changed_after_it_ended or line_between or lives_in or opening_names" 2>&1 | grep -E "^E   .*(assert|Error)|^(FAILED|ERROR)|passed|failed" | cut -c1-220 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    All checks passed!
    256 files already formatted
    62 passed in 10.44s

### Call 11

Command:
    git grep -n "named again as a round opens" plugins/factory/README.md; uv run --group dev pytest -q -p no:randomly -n 1 tests/test_skills.py tests/test_output_checks.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1161:landing's question, so the batch never passes itself, named again as a round opens, and refused by
    831 passed in 4.82s

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = "landing's question, so the batch never passes itself, named again as a round opens, and refused by"
    new = "landing's question, so the batch never passes itself, named again in the landing's words as a\nround opens, and refused by"
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 1156,1170p plugins/factory/README.md
Exit: 0
Output:
    folders as a round opened, which neither the build nor an earlier round wrote, is refused by name
    at the landing, as it is with no patch round; each reviewer's reply counts only for the build it
    read, so an edit after it asks for that review again. On a change a train put back, an edit
    outside its folder, staged or not, that none of its done rounds made (one there before the round
    opened, one made after it ended, or with no round at all) is named by `land-check` and the
    landing's question, so the batch never passes itself, named again in the landing's words as a
    round opens, and refused by
    name by `land`, the train's first step for the change and `land --patched`, before anything is
    committed, stacked or gated, since an amend commits whatever is staged. Remove it and the same yes
    lands the change; an edit meant to land goes in through a patch round. What a round made is read
    from its own records, never from the worktree as it stands later: the paths that differ between
    the tree it opened on and its end tree, the tree its done record names. A path it changed that
    changed after it ended is named with the round and its end tree, to be put back as that round
    left it, never removed, which would throw the round's own edit away too; a path two rounds both
    changed lands with the later. A round that stopped leaves its edits where they are, and the next

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = """landing's question, so the batch never passes itself, named again in the landing's words as a
    round opens, and refused by
    name by `land`, the train's first step for the change and `land --patched`, before anything is
    committed, stacked or gated, since an amend commits whatever is staged. Remove it and the same yes
    lands the change; an edit meant to land goes in through a patch round. What a round made is read"""
    new = """landing's question, so the batch never passes itself, named again in the landing's words as a
    round opens, and refused by name by `land`, the train's first step for the change and `land
    --patched`, before anything is committed, stacked or gated, since an amend commits whatever is
    staged. Remove it and the same yes lands the change; an edit meant to land goes in through a patch
    round. What a round made is read"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """round that opens on them unchanged and ends done takes in the edits, whether it changed those
    files or not;"""
    new = """round that opens on them unchanged and ends done takes in the edits still uncommitted, whether
    it changed those files or not, so an amend cut short takes in the same edits when it runs again;"""
    assert s.count(old) == 1, "take-in line"
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n '/^```sh$/,/^```$/p' .sdlc/work/789-a-patch-round-owns-only-its-own-edits/checks.md | sed '1d;$d' | sh -e; echo "check exit $?"
Exit: 0
Output:
    check exit 0

### Call 14

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "taken_in_once" 2>&1 | grep -E "^E   .*(assert|Error)|passed|failed" | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 1.94s

### Call 15

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "taken_in_once" 2>&1 | grep -E "^E   .*(assert|Error)|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'kept.txt\npatched.txt\n' == 'patched.txt\n'
    1 failed in 1.74s

### Call 16

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "cut_short" 2>&1 | grep -E "^E   .*(assert|Error)|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['kept.txt'] == []
    1 failed in 1.22s

### Call 17

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "earlier_round_added or takes_in_a_stopped" 2>&1 | grep -E "^E   .*(assert|Error)|^FAILED|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-added', 'state': 'refused', 'refusals': ["untracked outside the change's folder, there before patch round 2 opened: added.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E       AssertionError: {'change': '001-taken', 'state': 'refused', 'refusals': ["untracked outside the change's folder, there before patch round 2 opened: stray.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E       AssertionError: {'change': '001-taken', 'state': 'refused', 'refusals': ["untracked outside the change's folder, there before patch round 2 opened: stray.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    FAILED tests/test_land_base.py::test_a_file_an_earlier_round_added_lands_with_the_later_round_that_changed_it
    FAILED tests/test_land_base.py::test_a_later_round_takes_in_a_stopped_rounds_edits[untouched-untracked]
    FAILED tests/test_land_base.py::test_a_later_round_takes_in_a_stopped_rounds_edits[changed-untracked]
    3 failed, 4 passed in 10.67s

### Call 18

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "changed_after_it_ended or owners_once" 2>&1 | grep -E "^E   .*(assert|Error)|^FAILED|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-again', 'round': 2, 'to': '.sdlc/work/001-again/build/patch-2.ask.md', 'answers': [], ...}
    E       assert 'changed outside its folder after patch round 1 ended: kept.txt: put each back as that round left it, in tree 50516185a7ddc3a361655228afcd9a6c045d72f1 before the landing' in ['kept.txt:
    E       AssertionError: {'change': '001-again', 'round': 2, 'to': '.sdlc/work/001-again/build/patch-2.ask.md', 'answers': [], ...}
    E       assert 'changed outside its folder after patch round 1 ended: kept.txt: put each back as that round left it, in tree 2bea5999516818425a710494d236bfe077b84434 before the landing' in ['kept.txt:
    E       AssertionError: {'change': '001-again', 'round': 2, 'to': '.sdlc/work/001-again/build/patch-2.ask.md', 'answers': [], ...}
    E       assert 'changed outside its folder after patch round 1 ended: kept.txt: put each back as that round left it, in tree 60db3581c0d3c127a90c47a2e49aa904c4f1bccb before the landing' in ['kept.txt:
    E       AssertionError: {'change': '001-again', 'round': 2, 'to': '.sdlc/work/001-again/build/patch-2.ask.md', 'answers': [], ...}
    E       assert 'changed outside its folder after patch round 1 ended: kept.txt: put each back as that round left it, in tree 5a48660bab7493e2e1d4f38af70744ee5588023b before the landing' in ['kept.txt:
    E       AssertionError: ['001-once', '001-once', '001-once']
    E       assert ['001-once', ...', '001-once'] == ['001-once']
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[edit]
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[staged]
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[rm]
    FAILED tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[mv]
    FAILED tests/test_land_base.py::test_land_check_reads_a_changes_round_owners_once
    5 failed in 5.14s

### Call 19

Command:
    git diff -- plugins/ | grep -nE "^\+.*(or True|owners=None,$|remove it\"|stops\[j\] = \(changed, tree\)|floor)"; uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    314 files already formatted

### Call 20

Command:
    timeout 880 uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py tests/test_patch_round.py tests/test_train_patch.py tests/test_patch_lifecycle.py tests/test_modules.py 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    1 failed, 467 passed in 300.34s (0:05:00)

### Call 21

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "defined_twice_across_the_split" 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: train.py defines these again: ['_put_back']
    E           assert not {'_put_back'}

### Call 22

Command:
    grep -n "_put_back\b\|_put_back(" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3958:def _put_back(root: Path, folder: Path) -> bool:
    3969:    """`round_owners()` for a change put back (`_put_back()`), read once by a caller that hands
    3972:    return round_owners(root, folder) if _put_back(root, folder) else None
    3985:    if not _put_back(root, folder):

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    for old, new in [("def _put_back(root: Path, folder: Path) -> bool:", "def _landed_put_back(root: Path, folder: Path) -> bool:"),
                     ("for a change put back (`_put_back()`)", "for a change put back (`_landed_put_back()`)"),
                     ("if _put_back(root, folder) else None", "if _landed_put_back(root, folder) else None"),
                     ("    if not _put_back(root, folder):", "    if not _landed_put_back(root, folder):")]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins && uv run --group dev ruff format --check plugins | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_modules.py 2>&1 | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "owners_once or cut_short or changed_after_it_ended" 2>&1 | tail -1
Exit: 1
Stages: 1
Output:
    E501 Line too long (102 > 100)
        --> plugins/factory/scripts/landing.py:3969:101
         |
    3968 | def put_back_owners(root: Path, folder: Path) -> dict | None:
    3969 |     """`round_owners()` for a change put back (`_landed_put_back()`), read once by a caller that hands
         |                                                                                                     ^^
    3970 |     it to each of its readers (`unmade_edits()`, `unmade_said()`, `patch_unreviewed()`); None for
    3971 |     any other change, whose readers read none, or read it themselves."""
         |

    Found 1 error.

### Call 24

Command:
    uv run --group dev ruff check plugins && uv run --group dev ruff format --check plugins | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_modules.py 2>&1 | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_land_base.py -k "owners_once or cut_short or changed_after_it_ended" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    70 files already formatted
    244 passed in 10.58s
    6 passed in 7.90s

### Call 25

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 789 2>&1 | grep -vE "^remote-gate-time" | grep -E "passed|failed|FAILED|Remote gate|Validation|red|nothing ran" | tail -10
Exit: 0
Stages: 1 0 0 0
Output:
    5 failed, 3413 passed, 89 skipped in 221.16s (0:03:41)
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - TypeError: test_every_signal_has_a_kind.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: landing._landed_put_back reads the state: list it
    FAILED tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says - AssertionError: landing.unmade_edits names (), its entry ('shipped',)
    FAILED tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none[unvouched] - TypeError: _checked_alone.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    FAILED tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change - TypeError: _checked_alone.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    FAILED tests/test_land.py::test_a_running_patch_round_is_a_wait_at_the_landing - TypeError: _checked_alone.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself - TypeError: _checked_alone.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory - TypeError: _checked_alone.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    Remote gate red (red at gate (2): pytest, gate (3): pytest): run 52907368979

### Call 26

Command:
    git grep -n "unmade_edits" -- tests/test_stage_lifecycle.py scripts/run_records.py plugins/factory/scripts/run_records.py 2>/dev/null; git grep -n "_unreviewed_at_test" -- tests | head
Exit: 0
Stages: 0 0
Output:
    tests/test_stage_lifecycle.py:822:        "board.state factory._commit_failed landing.unmade_edits run_records.landed_tip "
    tests/test_autopilot.py:345:    monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
    tests/test_land.py:1518:    monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
    tests/test_land_base.py:2862:    assert factory.landing._unreviewed_at_test(tree, folder, cfg) == [], "landed: nothing read"
    tests/test_stage_lifecycle.py:831:        "landing._land_step landing._unreviewed_at_test"

### Call 27

Command:
    sed -n 800,850p tests/test_stage_lifecycle.py
Exit: 0
Output:
            "landing._land_step landing._unreviewed_at_test"
        ),
        ("build", "plan spike design test ship shipped dropped"): (
            "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals factory.landing_facts factory.person_stop run_state.loop_state"
        ),
        ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
        ("plan", "spike design build test ship shipped dropped"): "factory.cmd_write_spec",
    }
    # The functions that hand the stage on, or take the word for something else, each why.
    PASSES_ON = {
        "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
        "sdlc._by_state": "gives a record with no column yet to `column()`",
        "sdlc._change_lines": "prints it on the change's line in `status`",
        "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
        "sdlc.cmd_preflight": "puts it in the report ship reads",
        "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
        "factory._land_task": "git's index stage in a conflict, never a change's",

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_stage_lifecycle.py")
    s = p.read_text()
    old = '"board.state factory._commit_failed landing.unmade_edits run_records.landed_tip "'
    new = '"board.state factory._commit_failed landing._landed_put_back run_records.landed_tip "'
    assert s.count(old) == 1; s = s.replace(old, new); p.write_text(s)
    for name in ("tests/test_autopilot.py", "tests/test_land.py"):
        p = Path(name); s = p.read_text()
        old = 'monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])'
        new = 'monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg, owners=None: [])'
        assert s.count(old) == 1, name; s = s.replace(old, new); p.write_text(s)
    EOF
    uv run --group dev ruff check tests && uv run --group dev ruff format --check tests | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_stage_lifecycle.py tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_land.py -k "kind or stage or carried_fix or kept_change or running_patch or unbuilt_answer or only_a_kept or lifecycle or function" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    244 files already formatted
    61 passed in 24.77s
    [This command modified 1 file you've previously read: tests/test_stage_lifecycle.py. Call Read before editing.]

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 789 2>&1 | grep -vE "^remote-gate-time" | grep -E "passed|failed|FAILED|Remote gate|Validation|nothing ran|exit code" | tail -10
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 785 deselected in 10.70s
    Remote gate run 52908297601 dispatched
    Remote gate passed: run 52908297601
    ✔ Validation passed
    ✔ Validation passed

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 789 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    789-a-patch-round-owns-only-its-own-edits: this code already passed an earlier check (2026-12-31T05:31:10Z), which the round's snapshot takes as its gate; nothing ran

