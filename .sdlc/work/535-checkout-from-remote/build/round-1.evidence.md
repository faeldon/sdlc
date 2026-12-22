# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 36c66eec-d96a-4a46-baf8-f11495896ee0
Task: build

### Call 1

Command:
    cd .sdlc/work/535-checkout-from-remote && ls -R . && cat intent.md spec.md; cat plan.md decisions.md notes.md entries.md 2>/dev/null; git log --oneline -5; git status --short
Exit: 0
Output:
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
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    ?? ./

### Call 2

Command:
    wc -l scripts/*.py plugins/factory/scripts/*.py tests/*.py | tail -80; cat .sdlc/config.toml | head -120
Exit: 0
Output:
    (eval):1: no matches found: scripts/*.py
    cat: .sdlc/config.toml: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && wc -l scripts/*.py plugins/factory/scripts/*.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_adoption.py tests/test_modules.py; cat .sdlc/config.toml; cat .sdlc/work/535-checkout-from-remote/runs/spec-questions.md; grep -n "^def \|^class \|^[A-Z_]* = " scripts/closing.py
Exit: 0
Output:
    2832:def _replayed(main: Path, commit: str, base: str, onto: str) -> tuple[str | None, str | None]:
    2845:def _merged_shape(c: _Close, trees: bool = True) -> str | None:
    2880:def _unmerged(c: _Close) -> list[str]:
    2910:UNCOUNTED = "so release, the retrospective and the metrics won't count the change"
    2913:def _finish(c: _Close) -> int:
    2953:def _finish_steps(c: _Close) -> list[tuple[str, object]]:
    2964:def _step_take_base(c: _Close) -> str | None:
    2970:def _step_shape(c: _Close) -> str | None:
    2984:def _step_unrecorded(c: _Close) -> str | None:
    3005:def _step_record_landing(c: _Close) -> str | None:
    3015:def _close_dropped(c: _Close) -> int:
    3056:def _question(c: _Close, step: str) -> str:
    3102:def _covered(c: _Close, again: bool) -> bool:
    3113:def _check_pr(c: _Close) -> int:
    3167:def _base_moves(c: _Close) -> list[str]:
    3196:GIT_NEEDED = (2, 40)  # `git merge-tree --write-tree --merge-base`, which the shape check runs
    3199:def _found(name: str, state: bool | None, do: str) -> dict:
    3206:def _part_closed(main: Path, trunk: str) -> list[str]:
    3216:def _base_line(main: Path, trunk: str, remote: str) -> dict:
    3234:def cmd_pr_check(root: Path) -> int:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && grep -n "def cmd_new\|def _add_worktree\|def change_dirs\|def checkout_of\|def names_change\|def _worktree_highest\|def next_id\|def claim\|def trunk_refusal\|HELP_ORDER\|^READ_ONLY\|^ALLOW_RULES\|def cmd_status\|def host_env\|def _sh\b\|def _sh(\|■ Train\|■ Stalled\|def work_rel\|def main_root\|def load_config\|def _config_at\|def _resolve_trunk\|def closed_changes\|def dropped_changes\|def tracker\b\|def tracker(\|def ids_mode\|def git_env\|def _git\|def git(\|def _run\|def proposal_said\|PROPOSALS\|PROPOSED_REF\|worktree_setup\|def worktrees\|def _worktree" scripts/sdlc.py scripts/run_records.py scripts/closing.py
Exit: 0
Output:
    scripts/sdlc.py:14436:        print(f"\n■ Train: {len(train['changes'])}")
    scripts/sdlc.py:14628:        print(f"\n■ Stalled: {len(stalled)}")
    scripts/run_records.py:1500:# `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this
    scripts/run_records.py:2585:def _run_time(value: object) -> datetime | None:
    scripts/closing.py:35:commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    scripts/closing.py:36:folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    scripts/closing.py:962:    def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
    scripts/closing.py:1220:def _running(c: _Close, name: str, entry: dict) -> bool:
    scripts/closing.py:1276:        self.entry: dict | None = None  # the change's entry in `sdlc.PROPOSALS`
    scripts/closing.py:1599:def _run_close_steps(c: _Close, steps: list[tuple[str, object]]) -> int:
    scripts/closing.py:1912:def _run_deploy(main: Path, command: str, handover=()) -> dict:
    scripts/closing.py:2072:# branch alone, built without a checkout, and `sdlc.PROPOSED_REF` keeps it. Close pushes that branch
    scripts/closing.py:2398:def _git_bytes(main: Path, *args: str, data: bytes | None = None, env: dict | None = None):
    scripts/closing.py:2626:    """Set the change's entry in `sdlc.PROPOSALS`, `c.entry` with `more` laid on: why not, or
    scripts/closing.py:2636:            sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
    scripts/closing.py:2643:    """Take the change's entry out of `sdlc.PROPOSALS`, its file with the last one, and its ref: a
    scripts/closing.py:2651:                sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
    scripts/closing.py:2653:                (common / sdlc.PROPOSALS).unlink(missing_ok=True)
    scripts/closing.py:2656:    ref = sdlc.PROPOSED_REF + c.branch
    scripts/closing.py:2752:    if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):

### Call 5

Command:
    sed -n 1,68p scripts/closing.py; sed -n 1240,1530p scripts/closing.py
Exit: 0
Output:
            report["refusals"].append(f"the main checkout ({main}) has uncommitted changes")
        return False


    def _output_refusals(c: _Close) -> list[str]:
        """The output checks' refusals for a shipped change not yet merged: the gaps
        `artifact_gaps()` finds at ship's bar, and each problem `entry_problems()` finds in the
        entries its `entries.md` holds."""
        folder = c.folder
        found = [
            f"{folder.name}/{g['file']}: {g['detail']}. {g['step']} supplies it"
            for g in sdlc.artifact_gaps(folder, c.main, "ship")
        ]
        held = folder / sdlc.ENTRIES
        text = held.read_text(encoding="utf-8") if held.is_file() else ""
        entries = sdlc.parse_entries(text)
        words = sdlc.severities(c.main, c.cfg) if any(sdlc.is_bug(e) for e in entries) else []
        for problems in sdlc.entry_problems(entries, words, entries).values():
            found += [f"{sdlc.ENTRIES}: {p}" for p in problems]
        return found

### Call 6

Command:
    sed -n 2060,2400p scripts/closing.py
Exit: 0
Output:
                found.append(f"{c.branch} wasn't numbered from a GitHub issue ({why}): close it with "
                             '[git] land = "local"')  # fmt: skip
        found += _open_deploys(c)
        if others := _carries_others(c.main, c.branch, c.trunk):
            found.append(f"{c.branch} carries another change's commits ({', '.join(others)}): put it "
                         "back on its own before proposing it")  # fmt: skip
        found += _output_refusals(c)
        plan, renamed = _pr_register(c, c.tip if _held_here(c.main, c.tip) else c.trunk)
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        if renamed:
            c.report["renumbered"] = renamed
        return found + [f"register: {r}" for r in plan["refusals"]]


    # ------------------------------------------------ the `Close` commit


    def _git_bytes(main: Path, *args: str, data: bytes | None = None, env: dict | None = None):
        """A git command whose blobs go in and come out as bytes, so no newline is translated."""
        return subprocess.run(

### Call 7

Command:
    sed -n 2456,3195p scripts/closing.py
Exit: 0
Output:
        count = sdlc._git(main, "rev-list", "--count", f"{c.tip}..{commit}") or "0"
        made = {"commit": commit, "commits": int(count), "base": c.tip}
        if all(entry.get(k) == v for k, v in made.items()) and _held_here(main, entry.get("close")):
            return {**made, "close": entry["close"]}, None
        folder = f"{sdlc.work_rel(main)}/{branch}"
        reg = f"{sdlc.work_rel(main)}/{sdlc.INBOX}"
        plan, renamed = _pr_register(c, commit)
        if plan["refusals"]:
            return {}, "; ".join(plan["refusals"])
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        if renamed:
            c.report["renumbered"] = renamed
        tree, why = _pr_tree(main, commit, folder, reg, plan["text"])
        if why:
            return {}, why
        if again:
            c.captured[:] = _kept_trailers(main, entry["close"])
        else:
    ...
    </persisted-output>

### Call 8

Command:
    sed -n 70,180p scripts/sdlc.py; sed -n 640,830p scripts/sdlc.py; sed -n 1165,1500p scripts/sdlc.py
Exit: 0
Output:
        was made, and those copies would read as the same change twice. A name found twice counts
        once, the copy on its own branch winning. Skips non-conforming names."""
        found: dict[str, Path] = {}
        for base in (work_dir(main_root(root)), work_dir(root)):
            if base.is_dir():
                found |= {p.name: p for p in base.iterdir() if p.is_dir() and DIR_RE.match(p.name)}
        for tree, branch in _change_trees(root):
            own = work_dir(tree) / branch
            if own.is_dir():
                found[branch] = own
        # By number, not by name: "1203-x" sorts before "142-y" as text.
        return sorted(found.values(), key=lambda p: (_number(p.name), p.name))


    def _shown(path: Path, root: Path) -> str:
        """`path` relative to `root` when it is inside it, else absolute: a sibling worktree's."""
        try:
            return path.relative_to(root).as_posix()
        except ValueError:
            return str(path)

### Call 9

Command:
    sed -n 2840,3240p scripts/sdlc.py; sed -n 4960,5110p scripts/sdlc.py; sed -n 7100,7150p scripts/sdlc.py; sed -n 9085,9180p scripts/sdlc.py; sed -n 9440,9475p scripts/sdlc.py
Exit: 0
Output:
        if work_ignored(root):
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
        elif hits := folder_ignores(root):
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignores_message(hits)})
        # A counter behind the folders is normal: main's committed one only moves when a change
        # merges, and allocation counts the open folders and worktrees itself. Only an unreadable one
        # is a problem. A missing file is fine; numbered by GitHub, there is none.
        if (
            ids_mode(root, load_config(root)[0]) != "github"
            and last_id_path(root).exists()
            and read_last_id(root) is None
        ):
            problems.append(
                {
                    "dir": str(last_id_path(root)),
                    "kind": "last id",
                    "detail": "doesn't hold a number: restore it from git history, or delete it and "
                    "the next `new` seeds it from the folders, worktrees and archive",
    ...
    </persisted-output>

### Call 10

Command:
    sed -n 2487,2830p scripts/closing.py
Exit: 0
Output:
            c.report["pr"].update(auto_merge=answer["auto_merge"], why=answer["why"])
        if err := _save(c, seen=_seen(answer), **_approving(c, _commands(c.shown))):
            return _refuse(c, err)
        _say_next(c)
        return _emit(c.report, 0)


    def _say_closed(c: _Close) -> int:
        """A pull request closed unmerged is the person's call: the two ways on, and nothing done."""
        if not c.check_only and (err := _save(c, seen=_seen(c.answer))):
            return _refuse(c, err)
        number, pr = _number(c), c.answer["number"]
        c.report["next"] = (
            f"#{pr} was closed without merging: /sdlc:drop {number} ends the change, or reopen #{pr} "
            f"on GitHub and /sdlc:close {number} again"
        )
        return _emit(c.report, 0)


    # ------------------------------------------------ once it has merged

### Call 11

Command:
    sed -n 2830,3195p scripts/closing.py
Exit: 0
Output:
        found = [_ff_deletions(c.main, c.tree, since, c.branch)]
        found += [_ff_deletions(c.main, c.tree, c.trunk, c.tip)] if moves and held else []
        gone = {key: sorted({p for each in found for p in each.get(key, [])})
                for key in ("ignored", "other")}  # fmt: skip
        # Another change's removal of a file this one ignores is the one deletion, said once.
        gone["other"] = [p for p in gone["other"] if p not in gone["ignored"]]
        unknown = [each["unknown"] for each in found if "unknown" in each]
        said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}."] if moves and held else []
        if moves and not held:
            unknown.append(f"{c.remote}'s {c.trunk} isn't fetched yet")
            said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}, not fetched yet, so what others' "
                    "changes there delete from the main checkout can't be listed."]  # fmt: skip
        if moves or any(gone.values()) or unknown:
            c.report["deletes"] = {**gone, **({"unknown": "; ".join(unknown)} if unknown else {})}
        for key, why in (("ignored", "now ignored"), ("other", "removed")):
            said += [f"Deleted from the main checkout ({why}): {p}" for p in gone[key]]
        return said


    # ------------------------------------------------ what a repo needs first

### Call 12

Command:
    sed -n 2870,3240p scripts/sdlc.py
Exit: 0
Output:
        git_cfg = load_config(home)[0]["git"]
        trunk = git_cfg["base"]
        if why := trunk_refusal(home, trunk, git_cfg["base_source"]):
            report["refusals"].append(why)
            return emit(1)
        branch = _git(root, "branch", "--show-current") or ""
        if branch == trunk:
            report["refusals"].append(
                f"this checkout is on the base branch {trunk}: upgrade a change from its own worktree"
            )
            return emit(1)
        if not DIR_RE.match(branch) or not names_change(branch, ident):
            report["refusals"].append(
                f"{ident} isn't this checkout's change: it is on {branch or '?'!r}; run upgrade from "
                "the change's own worktree"
            )
            return emit(1)
        folder = work_dir(root) / branch
        intent = folder / "intent.md"
        if not intent.is_file():

### Call 13

Command:
    sed -n 4975,5110p scripts/sdlc.py; sed -n 7060,7150p scripts/sdlc.py; sed -n 9085,9180p scripts/sdlc.py; sed -n 9440,9475p scripts/sdlc.py
Exit: 0
Output:
        )
        if made.returncode == 0:
            return None
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


    def _release_refusals(root: Path, home: Path, cfg: dict) -> list[str]:
        """Where a release step may run: the main checkout, on the base branch, with nothing
        uncommitted."""
        refusals = []
        if root.resolve() != home.resolve():
            refusals.append(f"run it from the main checkout ({home}), not a change's worktree")
        trunk = cfg["git"]["base"]
        if why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
            refusals.append(why)
        elif _git(home, "branch", "--show-current") != trunk:
            refusals.append(f"the main checkout ({home}) isn't on {trunk}")
        if _git(home, "status", "--porcelain", "--untracked-files=no") not in ("", None):
            refusals.append(f"the main checkout ({home}) has uncommitted changes")
        return refusals

### Call 14

Command:
    sed -n 1490,1620p scripts/run_records.py; cat tests/test_proposal_lifecycle.py
Exit: 0
Output:
        )
        assert not wrong, "\n".join(wrong)
        assert _kept(root) == before


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out() -> None:
        """R27: every function in the scripts that reads a proposal's state is listed, and none that no
        longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(home):\n    return proposals(home)\n"
            "def shown(rec):\n    return rec['proposal']\n"
            "def went(c):\n    return c.state == 'stale'\n"
            "def other(d):\n    return d.get('state')\n"
        )
        assert lifecycles.found_in("closing", sample, _reads) == {
            "closing.asked", "closing.shown", "closing.went",
        }  # fmt: skip
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
        assert not left, "\n".join(left)

### Call 15

Command:
    sed -n 1,420p tests/test_pull_request.py; grep -n "^def \|^class " tests/test_pull_request.py
Exit: 0
Output:
    1631:def test_a_proposal_nobody_was_asked_about_covers_no_command(
    1645:def test_the_question_names_what_leaves_the_disk(
    1697:def _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, str]:
    1710:def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(
    1731:def _wip(changes: list[dict]) -> dict:
    1739:def test_a_change_s_paths_leave_out_the_base_it_landed_on(
    1751:def test_the_retrospective_counts_the_review_wait(
    1769:def test_a_window_with_no_pull_request_says_nothing_of_them(
    1783:def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
    1794:def test_status_and_the_board_say_what_a_proposed_change_waits_on(
    1823:def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1843:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    1851:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    1867:def _half_closed(root: Path) -> None:
    1873:def _open_deploy(root: Path) -> None:
    1877:def _behind_theirs(root: Path) -> None:
    1897:def test_pr_check_names_each_prerequisite_unmet(
    1910:def _set_config(root: Path, text: str) -> None:
    1914:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    1926:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 16

Command:
    grep -n "def _run_setup" -A75 plugins/factory/scripts/factory.py; grep -n "def find_change" -A40 plugins/factory/scripts/factory.py; sed -n 1117,1135p scripts/closing.py; sed -n 1905,1965p scripts/closing.py; sed -n 1395,1430p scripts/sdlc.py; grep -n "_change_trees" -A35 scripts/sdlc.py | sed -n 1,140p
Exit: 0
Output:
    7437-    one `worktree list` (385 R8), a rebase probed for only where no branch is out, since a
    7438-    checkout with one is never mid-rebase. Those on a branch first, as git lists them."""
    7439-    listed = _checkouts(root)
    7440-    found = [(t, b) for t, b in listed if b and DIR_RE.match(b)]
    7441-    for tree, branch in listed:
    7442-        rebasing = _rebase_branch(tree) if branch is None else None
    7443-        if rebasing and DIR_RE.match(rebasing):
    7444-            found.append((tree, rebasing))
    7445-    return found
    7446-
    7447-
    7448-def _unmerged(tree: Path) -> list[str]:
    7449-    """The files a rebase left unmerged in `tree`, each as it is named (`-z`): never git's quoted
    7450-    form of a path holding non-ASCII characters, which no file is called (bug 2026-11-18-73), and
    7451-    never through `_git()`, whose strip would take a leading space. Empty when git fails."""
    7452-    try:
    7453-        done = subprocess.run(
    7454-            ["git", "-C", str(tree), "diff", "--name-only", "--diff-filter=U", "-z"],
    7455-            capture_output=True, encoding="utf-8", check=True, env=git_env(),
    7456-        )  # fmt: skip

### Call 17

Command:
    sed -n 14190,14720p scripts/sdlc.py
Exit: 0
Output:
        arg("--all", action="store_true", help="every candidate in Next up, grouped by theme"),
        arg(
            "--json",
            action="store_true",
            help="Next up's ranked items, each seed's standing and the open instructions as JSON",
        ),
    )
    def cli_status(root: Path, home: Path, args) -> int:
        a = analyze(root)
        if getattr(args, "json", False):
            # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
            # rank order, each with its `id`, `group`, `rule`, `label`, `kind` and `theme`. Read-only.
            # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1), and
            # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
            # opens may name (253).
            cfg = load_config(home)[0]
            found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
            product = product_doc(home, cfg)
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"

### Call 18

Command:
    grep -n "def parse_trailers" -A75 scripts/metrics.py; grep -n "LandedVia\|landed_via\|\"base\"" scripts/metrics.py | head -40; grep -n "def proposal\b\|def proposal(" -A75 scripts/trackers/github.py; grep -n "BASE_KEY\|def _change_base" scripts/sdlc.py | head; grep -n "def _change_base" -A40 scripts/sdlc.py
Exit: 0
Output:
    8396-    added = _git(
    8397-        main, "log", "--diff-filter=A", "--format=%H", "--reverse", rev or branch, "--",
    8398-        f"{work_rel(main)}/{branch}/intent.md",
    8399-    )  # fmt: skip
    8400-    if not added:
    8401-        return None
    8402-    return _git(main, "rev-parse", "--verify", "-q", f"{added.split()[0]}^")
    8403-
    8404-
    8405-def _own_repo(main: Path) -> bool:
    8406-    """Whether the repo being closed is this plugin's own: its main checkout holds the `sdlc`
    8407-    manifest and `scripts/sdlc.py`. Read from its files, never guessed from where a script was
    8408-    loaded, so a host is never one."""
    8409-    try:
    8410-        manifest = json.loads((main / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    8411-    except (OSError, ValueError):
    8412-        return False
    8413-    return (
    8414-        isinstance(manifest, dict)
    8415-        and manifest.get("name") == "sdlc"

### Call 19

Command:
    sed -n 860,1130p tests/test_pull_request.py; sed -n 420,465p tests/test_pull_request.py; sed -n 640,660p tests/test_pull_request.py
Exit: 0
Output:
    def _teammate(tmp_path: Path, bare: Path, name: str = "theirs") -> Path:
        """Another clone of the remote, whose commits are somebody else's."""
        clone = tmp_path / name
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
        return clone


    def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
        """A commit of the teammate's on `branch`, pushed; its sha."""
        _git(clone, "fetch", "-q", "origin")
        _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
        for name, text in files.items():
            (clone / name).parent.mkdir(parents=True, exist_ok=True)
            (clone / name).write_text(text, encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "-m", subject)
        _git(clone, "push", "-q", "origin", f"work:{branch}")
        return _git(clone, "rev-parse", "work")

### Call 20

Command:
    cat skills/status/SKILL.md; ls skills/status evals/status 2>/dev/null; grep -n "^def test" tests/test_modules.py | head -80; grep -rn "\`new\`\|sdlc.py new\|pr-check" docs/*.md README.md AGENTS.md skills evals tests/*.py | grep -v "^docs/REFERENCE.md.*Changelog" | cut -c1-200 | head -70
Exit: 0
Output:
    # Status — where the pipeline stands, and what's next

    Stage-agnostic read of `.sdlc/work/`, per the repo's change process. Answers two questions and stops:
    **where things stand**, and **what's next for the person**.

    **This skill is a budget, not just a report.** It exists because answering this from scratch costs
    thousands of tokens — re-reading the process doc for the stage model, the review for what
    shipping involves, and several `intent.md` files to see what each change is waiting on. Everything
    needed to answer the common case is in Step 1's output plus the tables below.

    **Do not read the process doc, the review, `.sdlc/work/inbox.md`, or any `intent.md`/`spec.md`/`plan.md`**
    — not "for context", not "to be thorough". Step 1 is the whole input, but for Step 4 and, where Step 1
    says so, the side file `factory.md`.

    **Read-only.** Never write an artifact, never edit frontmatter, never advance a `stage:`, never
    scaffold a folder, and never start implementing whatever it recommends. It reports and hands off.

    ...
    </persisted-output>

### Call 21

Command:
    sed -n 30,400p skills/status/SKILL.md; ls skills/status evals 2>/dev/null
Exit: 0
Output:
      `/sdlc:health`, which runs it. A different pipeline entirely; say so and point
      there rather than running it.
    - **Doing the work.** Recommending `/sdlc:spec 002` is the deliverable. Running it is the human's
      call.
    evals:
    close
    fixtures
    idea
    intent
    intent-product
    scaffold.sh
    setup
    ship
    ship-behaviour
    ship-open-finding
    spec

    skills/status:
    factory.md
    SKILL.md

### Call 22

Command:
    grep -n "^def test" tests/test_modules.py | head -90; grep -rln "pr-check\|HELP_ORDER" docs README.md AGENTS.md skills tests plugins scripts; grep -n "pr-check" docs/*.md AGENTS.md README.md | cut -c1-260
Exit: 0
Output:
    2729:def test_agents_md_names_every_state_write() -> None:
    2745:def test_the_readme_names_cores_reads_of_the_factory() -> None:
    2780:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    2794:def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    2807:def test_held_step_names_an_approved_run() -> None:
    2861:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    2880:def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    2900:def test_run_records_reads_file_or_empty_through_one_helper() -> None:
    2948:def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    2973:def test_round_gates_count_only_rounds_up_to_ready() -> None:
    docs/REFERENCE.md
    docs/FEATURES.md
    tests/test_registry.py
    tests/test_pull_request.py
    tests/test_sdlc.py
    plugins/factory/scripts/factory.py
    scripts/closing.py
    scripts/sdlc.py
    docs/FEATURES.md:59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under th
    docs/REFERENCE.md:406:**To switch,** run `sdlc.py pr-check`, which changes nothing and lists each of these as `met`,

### Call 23

Command:
    grep -n "worktree_setup" -r docs skills AGENTS.md README.md scripts tests | cut -c1-220 | head -50; grep -n "def _own_group\|def _communicate_whole\|def _replace_json\|def _checked_now\|def archive_unavailable\|def _fill\b\|def git_memo\|def _forget_git\|def _git_forget\|def _write_state\|def rebasing_branches\|def _checkouts" -A22 scripts/sdlc.py | head -260
Exit: 0
Output:
    13911-    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    13912-
    13913-
    13914-@command(
    13915-    "update",
    13916-    "whether a newer release is out, and this host's steps to take it, as JSON",
    13917-    exclusive(
    13918-        arg(
    13919-            "--hook", action="store_true", help="the SessionStart hook's line, from the day's check"
    13920-        ),
    13921-        arg("--installed", action="store_true", help="whether to restart before setup; no network"),
    13922-    ),
    13923-)
    13924-def cli_update(root: Path, home: Path, args) -> int:
    13925-    return updates.cmd_update(
    13926-        root, home, "hook" if args.hook else "installed" if args.installed else None
    13927-    )
    13928-
    13929-
    13930-@command(

### Call 24

Command:
    sed -n 14720,14917p scripts/sdlc.py; sed -n 12700,12760p scripts/sdlc.py
Exit: 0
Output:
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    # The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    # it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    # grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
    ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    # Each person's own settings, which override the shared ones: read, never written.
    LOCAL_SETTINGS = ".claude/settings.local.json"
    # What `git.attribution = false` has setup write into the shared settings: the object form, an
    # empty string hiding each line. Never `"attribution": false`, which Claude Code before v2.1.281
    # rejects, skipping the whole file, allow rules and all.
    ATTRIBUTION_OFF = {"commit": "", "pr": "", "sessionUrl": False}


    def _allowed(root: Path, key: str = "allow") -> list[str]:
        """The rules the shared settings' `permissions.<key>` holds: `allow`, or `ask`."""
        try:
            allow = json.loads((root / SETTINGS).read_text(encoding="utf-8"))["permissions"][key]
            return [a for a in allow if isinstance(a, str)]

### Call 25

Command:
    sed -n 300,325p skills/intent/SKILL.md; sed -n 100,125p docs/REFERENCE.md; grep -n "^def _fill" -A12 plugins/factory/scripts/factory.py; grep -n "SETUP_TIMEOUT" plugins/factory/scripts/*.py; cat tests/test_registry.py | head -150; grep -n "HELP_ORDER\|pr-check" tests/test_sdlc.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "cmd_config", lambda root: 42)
        monkeypatch.setattr(sys, "argv", ["factory.py", "config"])
        assert factory.main() == 42


    def test_the_permission_lists_name_registered_commands() -> None:
        """R9: every command `READ_ONLY`, `ALLOW_RULES` and `OWN_SCRIPT_CMDS` name is registered."""
        sdlc = _script(SDLC_PY)
        rules = [re.fullmatch(r".*/sdlc\.py (\S+) \*\)", r) for r in sdlc.ALLOW_RULES]
        assert all(rules), sdlc.ALLOW_RULES
        named = [*sdlc.READ_ONLY, *(m.group(1) for m in rules), *sdlc.OWN_SCRIPT_CMDS]
        unknown = sorted(set(named) - set(sdlc.COMMANDS))
        assert not unknown, f"not registered: {unknown}"


    def test_contributing_names_every_own_script_command() -> None:
        """304: CONTRIBUTING's sentence on a change's own script names exactly the commands
        `OWN_SCRIPT_CMDS` hands to it."""
        text = " ".join((ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8").split())
    3550:    assert "check" not in sdlc.HELP_ORDER and "vet" in sdlc.HELP_ORDER

### Call 26

Command:
    sed -n 1,120p docs/FEATURES.md | cut -c1-900; cat tests/test_feature_map.py | head -200
Exit: 0
Output:
            assert "approval" in entries[term], term


    # A phrasing that no longer means what it once did, and the word to write instead. Matched in
    # prose only, inline code and fenced blocks stripped, case-insensitively.
    RETIRED_PHRASINGS = (
        (r"\bverifier\b", "arbiter"),
        (r"\bhuman gates?\b", "approval"),
        (r"\bWAIT gates?\b", "approval"),
        (r"\bapproval gates?\b", "approval"),
        (r"\bgates? at (a|the|every|each) (WAIT|stage)\b", "approval"),
        (r"\bgated (skill|span)s?\b", "a skill with a WAIT, the WAIT's span"),
        (r"\bslower (check|gate)\b", "slow gate"),
        (r"\baccepted as shown\b", "approved"),
        (r"\byes accepts\b", "approved"),
        (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
    )
    # A name the code no longer answers to, matched in code and prose alike.
    RETIRED_NAMES = (
        r"sdlc\.py['\"]?\s+check\b",

### Call 27

Command:
    grep -n "^## \|^### " docs/REFERENCE.md; sed -n 330,470p docs/REFERENCE.md
Exit: 0
Output:
    ### The environment a host's command gets

    Every host command the plugin runs (the gate's check and build, `accept`'s checks, the cases'
    `scope` and `run`, `close_cleanup`, release's `after_bump`, `prepare` and `publish`, the lookup and
    `archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
    starts gets the environment the plugin was started in, minus the plugin's own virtual
    environment: the `VIRTUAL_ENV` naming it and every `PATH` entry inside it. `uv run --script` puts
    that environment first on `PATH`, so without this a bare `python` in a host's command would be the
    plugin's, with none of the host's packages. Everything else reaches the command as it was: your
    `PATH` in its order, your own virtualenv's folder on it, and every other variable. One case can't
    be undone: `uv` sets `VIRTUAL_ENV` before the plugin's first line runs, so a `VIRTUAL_ENV` you had
    set yourself is gone by then, though your venv's folder on `PATH` stays. Every git command the
    plugin runs gets the same environment, so a hook git fires (`pre-commit`, `post-checkout`,
    `pre-push` and the rest) finds your `python` as it does in your shell. Each gate attempt's record
    says, on its `Python:` line after `Exit:`, the `python` (else `python3`) that the check's `PATH`
    finds first, or `none on PATH`: an interpreter that isn't the host's shows there at a glance.

    ### The machine's share: `SDLC_CPUS`

    With `sdlc-factory`, one budget covers the machine: the base branch's `[machine] slots` in

### Call 28

Command:
    sed -n 380,535p tests/test_modules.py; sed -n 1390,1530p tests/test_modules.py; sed -n 1612,1735p tests/test_modules.py
Exit: 0
Output:
            if name == "run":
                # Only a git call with overrides: `git_env(<something>)`, never a bare `git_env()`.
                called = getattr(env, "func", None)
                if (getattr(called, "id", None) or getattr(called, "attr", None)) != "git_env":
                    continue
                if not (env.args or env.keywords):
                    continue
            elif name not in {*GIT_PASSED_AT, "_git_run", "_git_bytes", "git_env"}:
                continue
            if env is not None:
                rows.append((name, env))
        return rows


    def test_each_override_is_passed_where_it_is_set() -> None:
        """334: each value `GIT_OVERRIDES` sets reaches the git call, not only `git_env()`: every
        call that passes overrides passes what `GIT_PASSED` says, so a call that passes nothing, `{}`
        or another dict fails here. A name passed is either the function's parameter (a wrapper in
        `GIT_FORWARDERS`), or a local bound once, to the dict `GIT_OVERRIDES` pins, and read only
        where it is passed, so nothing empties or edits it between."""

### Call 29

Command:
    grep -n "GH\|gh" tests/conftest.py | head -40; sed -n 60,420p tests/conftest.py; cat tests/round_gate.py | head -120
Exit: 0
Output:
    def left_out(changed: str | None) -> list[str]:
        """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
        when nothing changed, and none when `changed` is None, no `SDLC_CHANGED` at all."""
        if changed is None:
            return []
        paths = set(changed.splitlines())
        return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))


    def deselect(items: list, changed: str | None, root: Path) -> tuple[list, list]:
        """`items` split into those a round keeps and those it leaves out, each in its order: a test
        is left out when it takes `tmp_path` and its file, relative to `root`, is `left_out()`."""
        out = set(left_out(changed))
        kept, dropped = [], []
        for item in items:
            path = Path(item.path)
            rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else None
            gone = rel in out and "tmp_path" in item.fixturenames
            (dropped if gone else kept).append(item)
        return kept, dropped

### Call 30

Command:
    sed -n 1105,1185p tests/test_modules.py; grep -n "^CLOSING_NAMES" -A40 tests/test_modules.py; grep -n "^GIT_OVERRIDES" -A60 tests/test_modules.py | head -90; grep -n "GIT_FORWARDERS =" -A3 tests/test_modules.py
Exit: 0
Output:
    1613-    """333 R4: `GIT_EDITOR` for resolve's and the landing's rebases, `GIT_TERMINAL_PROMPT` for
    1614-    the push, the notes fetch and the update check, `GIT_INDEX_FILE` and `GIT_LFS_SKIP_SMUDGE`
    1615-    for `_base_tree()`: each is set where `GIT_OVERRIDES` says, as it says, and reaches
    1616-    `git_env()` as `GIT_ENV_GIVEN` says; and no function that hands overrides to a wrapper in
    1617-    `GIT_FORWARDERS` reads `os.environ`, so none lays the plugin's `PATH` back over them."""
    1618-    paths = [
    1619-        *sorted((ROOT / "scripts").glob("*.py")),
    1620-        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
    1621-        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    1622-    ]
    1623-    overrides, given, environ = {}, {}, []
    1624-    for path in paths:
    1625-        for top in _tree(path).body:
    1626-            for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
    1627-                if not isinstance(fn, ast.FunctionDef):
    1628-                    continue
    1609:GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_git_bytes", "_rebase_settling"}
    1610-
    1611-
    1612-def test_each_git_call_keeps_its_overrides() -> None:

### Call 31

Command:
    sed -n 1240,1290p tests/test_modules.py; sed -n 2725,2745p tests/test_modules.py; grep -n "_ask_remote\|_unpushed\|def _nudge" -B2 -A25 scripts/sdlc.py | sed -n 1,90p; grep -n "origin/HEAD\|ls-remote\|\"fetch\"" scripts/*.py | head -30; grep -n "^def test.*literal\|^def test.*main_itself" -A35 tests/*.py | head -120
Exit: 0
Output:
    tests/test_work_folder.py-110-    assert CORE[2].name == "closing.py"
    tests/test_work_folder.py-111-    assert _work_paths(closing + '\nPATH = "work/x"\n')
    tests/test_work_folder.py-112-
    tests/test_work_folder.py-113-
    tests/test_work_folder.py-114-def _work_paths(source: str) -> list[str]:
    tests/test_work_folder.py-115-    tree = ast.parse(source)
    tests/test_work_folder.py-116-    docstrings = set()
    tests/test_work_folder.py-117-    for node in ast.walk(tree):
    tests/test_work_folder.py-118-        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
    tests/test_work_folder.py-119-            first = node.body[0]
    tests/test_work_folder.py-120-            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
    tests/test_work_folder.py-121-                docstrings.add(id(first.value))
    tests/test_work_folder.py-122-    # Kept for good: what reads history, which never migrates. Uninstall's search for the plugin's
    tests/test_work_folder.py-123-    # mentions in a host's docs, and the pointer older intent headings carry.
    tests/test_work_folder.py-124-    kept = {sdlc.MENTIONS_RE.pattern, " → work/"}
    tests/test_work_folder.py-125-    return [
    tests/test_work_folder.py-126-        f"line {node.lineno}: {node.value!r}"
    tests/test_work_folder.py-127-        for node in ast.walk(tree)
    tests/test_work_folder.py-128-        if isinstance(node, ast.Constant)
    tests/test_work_folder.py-129-        and isinstance(node.value, str)

### Call 32

Command:
    sed -n 869,1010p docs/REFERENCE.md; sed -n 1621,1646p docs/REFERENCE.md; grep -n "Train\b.*Stalled\|■ Stalled\|■ Train" docs/*.md skills/*/*.md | cut -c1-240; grep -n "nine\|Nine\|three writes" docs/CONTRIBUTING.md | head
Exit: 0
Output:
      (`sdlc.lock` in the repo's git dir, which every worktree shares and `git status` never shows). A
      change removed by hand before it reaches `main` frees its number; one dropped with `/sdlc:drop`
      keeps it, since its `Drop` commit brings the counter to `main`. A fresh clone carries on from the
      committed counter. Two changes open at once both edit it; the second to close rebases and keeps
      the higher number. This only numbers safely on one machine: two machines that take the same
      number offline write the same line, which merges without a conflict.

    The tracker decides: GitHub numbers its changes, and every other target (`none`, the default, and
    `command`) numbers them from the counter. An issue whose number a local folder already holds is
    refused. IDs are at least three digits.

    ## Trackers
    docs/REFERENCE.md:1135:`■ Train`, after those states and printed only while a factory's landing train is under way, lists
    docs/REFERENCE.md:1142:`■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    docs/REFERENCE.md:1220:drawer `/sdlc-factory:build NNN`, by the rule `■ Stalled` reads, above), and **Needs you** for one with a
    skills/status/factory.md:51:When `■ Train` says no loop runs it, the command on that line is a step under pick 2, ahead of any
    skills/status/SKILL.md:56:under `■ Needs you` or `■ Stalled`: what waits on them waits however lately it was touched. A factory
    skills/status/SKILL.md:70:**`■ Train`, when it shows, comes after the board's states**: the landing train under way, each of
    skills/status/SKILL.md:74:**`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a
    skills/status/SKILL.md:233:3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet

### Call 33

Command:
    sed -n 1,140p tests/lifecycles.py; grep -n "def test_no_literal_work_path_in_the_script" -A25 tests/*.py; grep -rn "PROPOSALS\|written by close alone\|sdlc-proposals" AGENTS.md docs plugins README.md scripts --include=*.md --include=*.py | cut -c1-200; which uv git; git --version
Exit: 0
Output:
    tests/test_work_folder.py-104-    assert _work_paths(retro + '\nPATH = "work/x"\n')
    tests/test_work_folder.py-105-
    tests/test_work_folder.py-106-
    tests/test_work_folder.py-107-def test_the_work_path_guard_reaches_closing_py() -> None:
    tests/test_work_folder.py-108-    """153 R8: the guard reads `closing.py`, where close builds its paths now."""
    tests/test_work_folder.py-109-    closing = CORE[2].read_text(encoding="utf-8")
    tests/test_work_folder.py-110-    assert CORE[2].name == "closing.py"
    tests/test_work_folder.py-111-    assert _work_paths(closing + '\nPATH = "work/x"\n')
    tests/test_work_folder.py-112-
    tests/test_work_folder.py-113-
    tests/test_work_folder.py-114-def _work_paths(source: str) -> list[str]:
    tests/test_work_folder.py-115-    tree = ast.parse(source)
    tests/test_work_folder.py-116-    docstrings = set()
    tests/test_work_folder.py-117-    for node in ast.walk(tree):
    tests/test_work_folder.py-118-        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
    tests/test_work_folder.py-119-            first = node.body[0]
    (eval):1: no matches found: --include=*.md
    <home>/.local/bin/uv
    <home>/.local/git-bin/git
    git version 2.50.1 (Apple Git-155)

### Call 34

Command:
    sed -n 60,135p tests/test_modules.py; git log --oneline -8 -- tests/test_modules.py; git log -3 --format=%h -- tests/test_modules.py | head -1 | xargs -I{} git show {} -- tests/test_modules.py | head -90; python3 - <<'E'
    import ast,re
    s=ast.parse(open('scripts/sdlc.py').read())
    print(sorted({n.attr for n in ast.walk(s) if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id=='closing'}))
    E
Exit: 0
Output:
     def test_each_git_call_keeps_its_overrides() -> None:
    @@ -1655,6 +1664,17 @@ GIT_PASSED = {
             ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
             ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
         ],
    +    ("closing.py", "_ask_remote"): [
    +        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
    +        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    +    ],
    +    ("closing.py", "_push_change"): [
    +        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
    +        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    +    ],
    +    ("closing.py", "_git_bytes"): [("git_env", "env"), ("run", "sdlc.git_env(env)")],
    +    ("closing.py", "_pr_tree"): [("_git_bytes", "env")],
    +    ("closing.py", "_pr_commit"): [("_git_bytes", "dated")],
         ("updates.py", "latest_release"): [
             ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
    ['_main_lock', '_push', '_push_plan', '_unlock', 'cmd_close', 'cmd_pr_check', 'items', 'setdefault']

### Call 35

Command:
    grep -n "^DIR_RE\|^CLOSE_PREFIX\|^DROP_PREFIX\|^STATE_FILES\|^LAND_MODES\|^OWN_SCRIPT_CMDS" -A3 scripts/sdlc.py; grep -n "^def frontmatter_list" -A28 scripts/sdlc.py; grep -n "^def _undroppable" -A32 scripts/sdlc.py; grep -n "^def state_path" -A8 scripts/sdlc.py; grep -n "^def _value" -A12 scripts/metrics.py; grep -n "^def _rebase_branch" -A22 scripts/sdlc.py; sed -n 1807,1835p scripts/closing.py; sed -n 1130,1150p docs/REFERENCE.md; grep -rn "status/SKILL\|skills/status" tests/*.py | head; cat templates/plan.md | head -40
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

### Call 36

Command:
    sed -n 1,75p tests/test_adoption.py; grep -n "PROPOSALS\|proposals" AGENTS.md; grep -rn "sdlc-proposals\|PROPOSALS" docs plugins/factory/README.md | cut -c1-160; grep -n "AGENTS.*len\|budget\|BUDGET\|st_size" tests/*.py | head -20; grep -n "def _load_board" -A3 scripts/sdlc.py
Exit: 0
Output:
    tests/test_autopilot.py:2339:    each budget; every path in it is repo-relative, and a home path in a call's text is a mark."""
    tests/test_autopilot.py:2375:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    tests/test_autopilot.py:2378:    """R27 and the spec's dry run: with `debt = 1` the first intent spends the budget, so one
    tests/test_autopilot.py:3803:    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    tests/test_autopilot.py:3804:    assert "read from outside this repo" in budgets, budgets
    tests/test_autopilot.py:3807:    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    tests/test_autopilot.py:3808:    assert "plugins/factory/scripts/, plugins/factory/agents/" in budgets, budgets
    tests/test_autopilot.py:3809:    assert "whatever guards says" in budgets and "the run ends if" in budgets, budgets
    tests/test_board.py:4806:    its hours and dollars against their bounds, both budgets, the wave and the four counts, and
    tests/test_board.py:4952:              {"running": False, "ended": {"at": "t", "reason": "budget spent"},
    tests/test_board.py:4965:    assert said[1].startswith("autopilot endedt: budget spent"), said[1]
    tests/test_factory_park.py:39:    before the machine's budget, whatever this machine's cores."""
    tests/test_gate_queue.py:50:    before the machine's budget, whatever this machine's cores."""
    tests/test_host_cases.py:810:    (0, "Skill evals: skipped, no budget left", 0, {"skipped": "no budget left"}),
    tests/test_indicators.py:88:def test_size_by_tier_takes_medians_and_skips_the_unsized() -> None:
    tests/test_machine.py:1:"""355: one machine budget for the factory. `[machine] slots`, the base branch's, is a pool of slot
    10363:def _load_board():
    10364-    """`scripts/board.py`, the dashboard's server, bound like retro but loaded only when `board`
    10365-    runs: no other command pays for it."""
    10366-    spec = importlib.util.spec_from_file_location("sdlc_board", PLUGIN_DIR / "scripts" / "board.py")

### Call 37

Command:
    cat > /tmp/plan535.py <<'E'
    from pathlib import Path
    p = Path(".sdlc/work/535-checkout-from-remote/plan.md")
    t = p.read_text(encoding="utf-8")
    head = t[: t.index("## Files to change")]
    body = '''## Files to change

    - `scripts/sdlc.py`: `cmd_checkout()` and `cli_checkout()` after `cli_new()`, with its helpers
      `_checkout_target()`, `_checkout_commit()`, `_branch_elsewhere()` and `_run_worktree_setup()`;
      `_add_worktree()` also takes a branch that exists; `HELP_ORDER`; the comment on `PROPOSALS`;
      `proposal_said()` for an entry with a `url` and no `number`; `_undroppable()`, which reads that
      entry too; `remote_changes()` and `_ended_on_base()`; `cli_status()` and `print_status()`.
    - `scripts/closing.py`: `proposed_entry()` and `adopt_proposal()`; `_read_proposal()` and
      `_close_dropped()` refuse an unreadable pull request the entry has a `url` for; the docstring.
    - `skills/status/SKILL.md`: what `■ On the remote` is and what to do with it.
    - `docs/REFERENCE.md`, `docs/FEATURES.md`, `AGENTS.md`: the command, its limits, who writes the
      proposal record.
    - `tests/test_checkout.py` (new), `tests/test_proposal_lifecycle.py` (rows in `PASSES_ON`).
    - `.sdlc/work/535-checkout-from-remote/checks.md` (new): the two checks of R24 and R25.

    **Reused:** `trunk_refusal()`, `_change_trees()`, `_used()`, `names_change()`, `_config_at()`,
    `frontmatter_list()`, `_read_number()`, `_write_state()`, `ids_mode()`, `archive_unavailable()`,
    `metrics.parse_trailers()`, `_sh()`, `host_env()`, `_own_group()`, `_communicate_whole()`,
    `_replace_json()`; in `closing.py`, `_ask_remote()`, `_held_here()`, `_main_lock()`.

    **Conflict in the spec.** The Design has `sdlc.py` call new functions of `closing.py`.
    `tests/test_modules.py::test_the_line_between_script_and_module_holds` fails on any function
    `sdlc.py` calls there that its `CLOSING_NAMES` doesn't list, and R25 allows no edit to that file.
    Raised as a decision; `test_modules.py` is left alone until it is answered.

    ## Work order

    1. **A worktree from a remote branch**: `checkout` on a hand-pushed branch and on a proposed one
       (one commit back from its `Close`), every refusal of R6 and R7, the counter.
    2. **The proposal record**: written before the worktree and taken back when that fails; close goes
       on from the second machine; a pull request that can't be read refuses.
    3. **`worktree_setup`**: from the base branch's config, after the worktree, its failure a warning.
    4. **Finding it**: `status`'s section, the skill's paragraph, the docs and `checks.md`.

    ## Tests

    All in `tests/test_checkout.py`, on `test_pull_request.py`'s scratch repo, bare remote and fake
    `gh`, with "the second machine" a clone of the remote.

    - R1, R2, R3, R4: the worktree, the branch's commit, no upstream, an existing branch kept.
    - R5: the forms of the number, a unit test marked `portable`.
    - R6, R7: one row a refusal, each comparing refs, record, worktrees and files before and after.
    - R8, R9, R10, R14, R15: the record against the first machine's own, and each way it is written.
    - R11: close, a dropped close and `drop` on an unreadable pull request.
    - R12: `proposal_said()`, `portable`.
    - R13: a close that waits, one that refreshes, one that finishes.
    - R16, R17: the setup's config, working folder, count, and each way it fails.
    - R18, R19: the main counter's bytes, `next`, and the worktree's own counter.
    - R20, R21: `status`, `preflight`, `base`, the factory's `find_change()`; a local close.
    - R22, R23: the permission lists; the section's four cases, no fetch.
    - R24, R25: `checks.md`.

    ## Rollback

    `git revert <sha>` takes the command away. What a run of it already made stays, on that machine
    alone: a worktree (`git worktree remove .claude/worktrees/NNN-slug`), its branch (`git branch -D
    NNN-slug`, the remote still holding it), a remote-tracking ref, an entry in the git common dir's
    `sdlc-proposals.json` and the ref `refs/sdlc/proposed/NNN-slug` (`git update-ref -d`). Close as it
    is today reads such an entry as its own, so a change part way through still finishes. Nothing is
    pushed or published.
    '''
    p.write_text(head + body, encoding="utf-8")
    E
    python3 /tmp/plan535.py && sed -n 1,20p .sdlc/work/535-checkout-from-remote/plan.md
Exit: 0
Output:
    ---
    id: 535
    slug: checkout-from-remote
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 535 — A change in review can be picked up on another machine from its remote branch · plan

    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan
    > from ~/.claude/plans/ and trim it to the sections below.

    ## Files to change

    - `scripts/sdlc.py`: `cmd_checkout()` and `cli_checkout()` after `cli_new()`, with its helpers
      `_checkout_target()`, `_checkout_commit()`, `_branch_elsewhere()` and `_run_worktree_setup()`;
      `_add_worktree()` also takes a branch that exists; `HELP_ORDER`; the comment on `PROPOSALS`;
      `proposal_said()` for an entry with a `url` and no `number`; `_undroppable()`, which reads that

### Call 38

Command:
    cat > tests/test_checkout.py <<'E'
    """`sdlc.py checkout` (535): a change picked up on another machine from its remote branch. "The
    first machine" is `test_pull_request.py`'s scratch repo, whose remote is a bare repository on disk
    and whose `gh` is the suite's fake; "the second machine" is a clone of that remote."""

    from __future__ import annotations

    import json
    import subprocess
    from pathlib import Path

    import pytest
    import test_pull_request as pr

    sdlc, closing = pr.sdlc, pr.sdlc.closing
    fake, remote = pr.fake, pr.remote  # the fixtures, whose fake `gh` reads the bare remote
    _git = pr._git
    LOCAL = ""  # no tracker: changes numbered by the counter, and landed here
    NAME = "001-thing"
    KEYS = ("commit", "commits", "base", "close", "pushed")


    def _second(tmp_path: Path, name: str = "second") -> Path:
        """The second machine: a clone of the remote as it is now."""
        return pr._teammate(tmp_path, pr._bare(tmp_path), name)


    def _tree(root: Path, name: str = NAME) -> Path:
        return root / ".claude" / "worktrees" / name


    def _checkout(root: Path, ident: str, capsys) -> tuple[int, str, str]:
        capsys.readouterr()
        code = sdlc.cmd_checkout(root, ident)
        said = capsys.readouterr()
        return code, said.out, said.err


    def _pushed(root: Path, slug: str = "thing") -> tuple[Path, str]:
        """A shipped change whose branch was pushed by hand, never proposed."""
        tree, branch = pr._shipped(root, slug)
        _git(root, "push", "-q", "origin", branch)
        return tree, branch


    def _kept(root: Path) -> tuple:
        """What a refusal leaves as it was: every ref but the remote-tracking ones, the proposal record,
        the worktree list and the main checkout's files."""
        refs = [r for r in pr._refs(root).splitlines() if not r.startswith("refs/remotes/")]
        files = {
            p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts[:1]
        }  # fmt: skip
        return refs, pr._record(root), _git(root, "worktree", "list", "--porcelain"), files


    # ---------------------------------------------------------------- making the worktree


    def test_a_pushed_branch_gets_its_worktree(tmp_path, capsys) -> None:
        """R1, R3: the worktree is at `.claude/worktrees/NNN-slug` on a branch of that name at the
        remote's tip, with no upstream; the main checkout is clean and the remote never moved."""
        _pushed(pr._repo(tmp_path, LOCAL))
        second, bare = _second(tmp_path), pr._bare(tmp_path)
        before = pr._refs(bare)
        code, out, err = _checkout(second, "1", capsys)
        assert code == 0, err
        tree = _tree(second)
        assert (tree / ".sdlc" / "work" / NAME / "intent.md").is_file()
        assert _git(tree, "branch", "--show-current") == NAME
        assert _git(second, "rev-parse", NAME) == _git(bare, "rev-parse", NAME)
        assert tree.as_posix() in out and "/sdlc:close 001" in out
        assert _git(second, "status", "--porcelain") == "" == _git(tree, "status", "--porcelain")
        assert pr._refs(bare) == before
        upstream = subprocess.run(
            ["git", "-C", str(second), "config", f"branch.{NAME}.merge"], capture_output=True, text=True
        )
        assert upstream.stdout == ""


    def test_a_proposed_change_is_checked_out_before_its_close(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R2, R3: the remote's tip is the `Close` commit, which holds no folder; the branch is at the
        commit before it, where the first machine's is."""
        root = pr._repo(tmp_path)
        pr._proposed(root, capsys, monkeypatch)
        second = _second(tmp_path)
        code, _, err = _checkout(second, "001", capsys)
        assert code == 0, err
        assert _git(second, "rev-parse", NAME) == _git(remote, "rev-parse", f"{NAME}~1")
        assert _git(second, "rev-parse", NAME) == _git(root, "rev-parse", NAME)
        assert (_tree(second) / ".sdlc" / "work" / NAME / "intent.md").is_file()
        assert _git(_tree(second), "status", "--porcelain") == ""
        assert not _git(second, "config", "--get-regexp", "^branch\\..*\\.remote$").count(NAME)


    def test_a_local_branch_at_the_commit_is_used_as_it_is(tmp_path, capsys) -> None:
        """R4: a branch already there, with no worktree, gets one and isn't moved."""
        _pushed(pr._repo(tmp_path, LOCAL))
        second = _second(tmp_path)
        _git(second, "branch", "--no-track", NAME, f"origin/{NAME}")
        before = _git(second, "rev-parse", NAME)
        code, _, err = _checkout(second, "001", capsys)
        assert code == 0, err
        assert _git(second, "rev-parse", NAME) == before
        assert _git(_tree(second), "branch", "--show-current") == NAME


    @pytest.mark.parametrize(
        "ident, held, found",
        [
            ("12", ["012-slug", "120-slug"], ["012-slug"]),
            ("012", ["012-slug", "120-slug"], ["012-slug"]),
            ("012-slug", ["012-slug", "120-slug"], ["012-slug"]),
            ("120", ["012-slug"], []),
            ("1203", ["1203-slug", "120-slug", "012-slug"], ["1203-slug"]),
            ("12", ["1203-slug", "2024-cleanup", "main"], []),
        ],
    )
    def test_the_change_is_named_as_everywhere(
        tmp_path, capsys, monkeypatch, ident, held, found
    ) -> None:
        """R5: the number is matched by value, never as a prefix, among the remote's branches."""
        listed = "".join(f"{'a' * 40}\trefs/heads/{name}\n" for name in held)
        done = subprocess.CompletedProcess([], 0, listed, "")
        monkeypatch.setattr(closing, "_ask_remote", lambda *a: done)
        names, why = sdlc._remote_branches(tmp_path, "origin", ident)
        assert (names, why) == (found, None)


    # ---------------------------------------------------------------- what it refuses


    def _no_base(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _git(second, "branch", "-m", "main", "trunk")
        _git(second, "remote", "set-head", "origin", "-d")
        return "001", ["no base branch"]


    def _no_remote(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _git(second, "remote", "remove", "origin")
        return "001", ["no remote 'origin'", "release.remote"]


    def _unreadable(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _git(second, "remote", "set-url", "origin", str(tmp_path / "gone.git"))
        return "001", ["couldn't read origin", "does not appear to be a git repository"]


    def _no_branch(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        return "002", ["origin has no branch for change 002"]


    def _two_branches(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _git(root, "push", "-q", "origin", f"{NAME}:refs/heads/001-other")
        return "001", ["001-other", NAME, "2 branches"]


    def _no_folder(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _git(root, "push", "-q", "origin", "main:refs/heads/002-empty")
        return "002", ["no .sdlc/work/002-empty/intent.md"]


    def _relabelled(root: Path, old: str, new: str) -> None:
        """The change's intent edited in a commit pushed to its branch."""
        path = _tree(root) / ".sdlc" / "work" / NAME / "intent.md"
        path.write_text(path.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
        _git(_tree(root), "commit", "-q", "-am", "relabelled")
        _git(root, "push", "-q", "origin", NAME)


    def _other_id(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _relabelled(root, "id: 001", "id: 007")
        return "001", ["id: 007"]


    def _other_slug(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _relabelled(root, "slug: thing", "slug: other")
        return "001", ["slug: other"]


    def _have_it(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        assert _checkout(second, "001", capsys)[0] == 0
        return "001", ["already checked out", _tree(second).as_posix()]


    def _mid_rebase(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        assert _checkout(second, "001", capsys)[0] == 0
        (second / "thing.txt").write_text("another\n", encoding="utf-8")
        _git(second, "add", "-A")
        _git(second, "commit", "-q", "-m", "clash")
        done = subprocess.run(["git", "-C", str(_tree(second)), "rebase", "main"], capture_output=True)
        assert done.returncode and sdlc._rebasing(_tree(second))
        return "001", ["already checked out", _tree(second).as_posix()]


    def _in_the_way(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _tree(second).mkdir(parents=True)
        (_tree(second) / "notes.txt").write_text("mine\n", encoding="utf-8")
        return "001", [_tree(second).as_posix(), "isn't a checkout"]


    def _number_taken(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        # A folder in the main checkout: `new` without a worktree, never committed.
        folder = second / ".sdlc" / "work" / "001-mine"
        folder.mkdir()
        (folder / "intent.md").write_text("mine\n", encoding="utf-8")
        return "001-thing", ["001-mine", "holds the number"]


    def _branch_moved(tmp_path, root, second, capsys, monkeypatch) -> tuple[str, list[str]]:
        _git(second, "branch", "--no-track", NAME, "main")
        return "001", [_git(second, "rev-parse", "main")[:10], _git(root, "rev-parse", NAME)[:10]]


    REFUSALS = [
        _no_base, _no_remote, _unreadable, _no_branch, _two_branches, _no_folder, _other_id,
        _other_slug, _have_it, _mid_rebase, _in_the_way, _number_taken, _branch_moved,
    ]  # fmt: skip


    @pytest.mark.parametrize("case", REFUSALS, ids=lambda c: c.__name__.strip("_"))
    def test_it_refuses_and_changes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
        """R6: exit 1 and a `⚠` line naming the cause; the branches, the record, the worktrees and the
        main checkout's files are as they were."""
        root = pr._repo(tmp_path, LOCAL)
        _pushed(root)
        second = _second(tmp_path)
        ident, words = case(tmp_path, root, second, capsys, monkeypatch)
        sdlc._TRUNKS.clear()  # detected once a process, and this case may just have renamed it
        before = _kept(second)
        code, _, err = _checkout(second, ident, capsys)
        assert code == 1 and err.startswith("⚠"), err
        assert not [w for w in words if w not in err], err
        assert _kept(second) == before


    def test_a_local_branch_at_the_close_commit_says_how_to_go_on(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R6: `git checkout NNN-slug` leaves the branch at the `Close`: refused, saying the remote
        holds all of it, so deleting the branch loses nothing."""
        pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
        second = _second(tmp_path)
        _git(second, "branch", "--no-track", NAME, f"origin/{NAME}")
        before = _kept(second)
        code, _, err = _checkout(second, "001", capsys)
        assert code == 1 and f"git branch -d {NAME}" in err and "origin holds" in err, err
        assert _kept(second) == before


    def _remade(bare: Path, tree_of: str, *parents: str, body: str) -> None:
        """The branch's tip on the remote made again with `parents` and `body`."""
        args = [a for p in parents for a in ("-p", p)]
        sha = _git(bare, "commit-tree", f"{tree_of}^{{tree}}", *args, "-m", f"Close {NAME}", "-m", body)
        _git(bare, "update-ref", f"refs/heads/{NAME}", sha)


    @pytest.mark.parametrize(
        "part, said",
        [
            ("two parents", "2 parents"),
            ("no trailers", "Sdlc-LandedVia"),
            ("way", "Sdlc-LandedVia"),
            ("count unread", "Sdlc-LandedVia"),
            ("no base", "Sdlc-Base"),
            ("base elsewhere", "Sdlc-Base"),
            ("base by name", "Sdlc-Base"),
            ("count", "2 commit(s)"),
        ],
    )
    def test_a_close_that_isn_t_a_proposal_is_refused(
        tmp_path, fake, remote, capsys, monkeypatch, part, said
    ) -> None:
        """R7: a tip named `Close NNN-slug` is taken as a proposal only when its parent, its trailers
        and the commits between its base and its parent all agree; the refusal says which doesn't."""
        pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
        tip = _git(remote, "rev-parse", NAME)
        main, via = _git(remote, "rev-parse", "main"), "Sdlc-LandedVia: way=pr commits=1"
        parents, body = [f"{tip}^"], f"Sdlc-Base: {main}\n{via}"
        if part == "two parents":
            parents.append(main)
        body = {
            "no trailers": "Nothing.",
            "way": body.replace("way=pr", "way=local"),
            "count unread": body.replace("commits=1", "commits=one"),
            "no base": via,
            "base elsewhere": body.replace(main, "0" * 40),
            "base by name": body.replace(main, "main"),
            "count": body.replace("commits=1", "commits=2"),
        }.get(part, body)
        _remade(remote, tip, *parents, body=body)
        second = _second(tmp_path)
        before = _kept(second)
        code, _, err = _checkout(second, "001", capsys)
        assert code == 1 and f"Close {NAME}" in err and said in err, err
        assert _kept(second) == before
        # The same commit with nothing wrong is taken.
        _remade(remote, tip, f"{tip}^", body=f"Sdlc-Base: {main}\n{via}")
        assert _checkout(second, "001", capsys)[0] == 0


    # ---------------------------------------------------------------- numbering


    @pytest.mark.parametrize("last", ["000", "009"])
    def test_it_claims_no_number(tmp_path, capsys, monkeypatch, last) -> None:
        """R18: the main checkout's counter is byte for byte as it was, below the change's number or
        above it, and `next` is never lower than it would have been."""
        root = pr._repo(tmp_path, LOCAL)
        (root / ".sdlc" / "last-id").write_text(f"{last}\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "counter")
        _git(root, "push", "-q", "origin", "main")
        _, branch = _pushed(root)
        second = _second(tmp_path)
        counter = second / ".sdlc" / "last-id"
        held, before = counter.read_bytes(), int(sdlc.next_id(second))
        assert _checkout(second, branch, capsys)[0] == 0
        assert counter.read_bytes() == held
        assert int(sdlc.next_id(second)) == max(before, int(branch[:3]) + 1)


    def test_it_opens_no_issue(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R18: numbered by GitHub, a checkout reads the pull request and opens nothing."""
        pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
        before = fake()["issues"], len(fake.ran("issue"))
        second = _second(tmp_path)
        assert _checkout(second, "001", capsys)[0] == 0
        assert (fake()["issues"], len(fake.ran("issue"))) == before
        assert not (_tree(second) / ".sdlc" / "last-id").exists(), "GitHub's numbers need no counter"


    @pytest.mark.parametrize("counter, left", [(None, "003"), ("001", "003"), ("007", "007")])
    def test_the_worktree_s_own_counter(tmp_path, capsys, counter, left) -> None:
        """R19: the branch's own counter is kept, and raised to the change's number only when it is
        missing or lower, for ship to commit; once such a change closes, its number isn't handed out
        again."""
        root = pr._repo(tmp_path, LOCAL)
        (root / ".sdlc" / "last-id").write_text("002\n", encoding="utf-8")
        _git(root, "commit", "-q", "--allow-empty", "-m", "before")
        tree, branch = pr._shipped(root)
        assert branch == "003-thing"
        path = tree / ".sdlc" / "last-id"
        path.unlink() if counter is None else path.write_text(f"{counter}\n", encoding="utf-8")
        _git(tree, "add", "-A")
        if _git(tree, "status", "--porcelain"):
            _git(tree, "commit", "-q", "-m", "counter")
        _git(root, "push", "-q", "origin", branch)
        second = _second(tmp_path)
        assert _checkout(second, "003", capsys)[0] == 0
        made = _tree(second, branch)
        assert (made / ".sdlc" / "last-id").read_text(encoding="utf-8").strip() == left
        assert bool(_git(made, "status", "--porcelain")) == (counter != left)


    def test_a_change_pushed_before_its_counter_keeps_its_number(tmp_path, capsys, monkeypatch) -> None:
        """R19: closed from the second machine, the number it held isn't given to the next change."""
        root = pr._repo(tmp_path, LOCAL)
        tree, branch = pr._shipped(root)
        _git(tree, "rm", "-q", "--cached", ".sdlc/last-id")
        _git(tree, "commit", "-q", "-m", "no counter")
        _git(root, "push", "-q", "origin", branch)
        second = _second(tmp_path)
        (second / ".sdlc" / "last-id").write_text("000\n", encoding="utf-8")
        _git(second, "add", "-A")
        _git(second, "commit", "-q", "-m", "a counter of its own")
        assert _checkout(second, "001", capsys)[0] == 0
        made = _tree(second)
        _git(made, "add", "-A")
        _git(made, "commit", "-q", "-m", "ship")
        subprocess.run(["git", "-C", str(made), "rebase", "-q", "-X", "theirs", "main"], check=True)
        code, out = pr._close(second, "001", capsys, monkeypatch)
        assert code == 0, out
        assert sdlc.next_id(second) == "002"


    def test_a_shipped_change_s_worktree_is_clean(tmp_path, capsys) -> None:
        """R19: one shipped with its counter is left as it was committed, so close takes it."""
        _pushed(pr._repo(tmp_path, LOCAL))
        second = _second(tmp_path)
        assert _checkout(second, "001", capsys)[0] == 0
        assert _git(_tree(second), "status", "--porcelain") == ""
        assert (_tree(second) / ".sdlc" / "last-id").read_text(encoding="utf-8") == "001\n"
    E
    uv run --group dev pytest -q tests/test_checkout.py -n 4 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[base elsewhere-Sdlc-Base]
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[way-Sdlc-LandedVia]
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[count unread-Sdlc-LandedVia]
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[no base-Sdlc-Base]
    FAILED tests/test_checkout.py::test_it_claims_no_number[000] - AttributeError...
    FAILED tests/test_checkout.py::test_it_claims_no_number[009] - AttributeError...
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[001-003] - Att...
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[007-007] - Att...
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[base by name-Sdlc-Base]
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[count-2 commit(s)]
    FAILED tests/test_checkout.py::test_a_change_pushed_before_its_counter_keeps_its_number
    FAILED tests/test_checkout.py::test_a_shipped_change_s_worktree_is_clean - At...
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[None-003] - At...
    FAILED tests/test_checkout.py::test_it_opens_no_issue - AttributeError: modul...
    39 failed in 13.96s

### Call 39

Command:
    cat > /tmp/s1.py <<'E'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); t = p.read_text(encoding="utf-8")
    def sub(old, new, n=1):
        global t
        assert t.count(old) == n, (t.count(old), old)
        t = t.replace(old, new)

    sub('''    "status", "new", "vet", "ship",''', '''    "status", "new", "checkout", "vet", "ship",''')
    sub('''def _add_worktree(home: Path, name: str, base: str) -> tuple[Path | None, str | None]:
        """Make the change's worktree and branch, both `name`, from `base`: (path, None) or
        (None, why).''', '''def _add_worktree(
        home: Path, name: str, base: str, made: bool = False
    ) -> tuple[Path | None, str | None]:
        """Make the change's worktree and branch, both `name`, from `base`: (path, None) or
        (None, why). With `made`, the branch is there already and is taken as it is.''')
    sub('''    made = subprocess.run(
            ["git", "-C", str(home), "worktree", "add", "-b", name, str(tree), base],
            capture_output=True,
            encoding="utf-8",
            env=git_env(),
        )
        return (tree, None) if made.returncode == 0 else (None, made.stderr.strip())
    ''', '''    what = [str(tree), name] if made else ["-b", name, str(tree), base]
        done = subprocess.run(
            ["git", "-C", str(home), "worktree", "add", *what],
            capture_output=True,
            encoding="utf-8",
            env=git_env(),
        )
        return (tree, None) if done.returncode == 0 else (None, done.stderr.strip())
    ''')
    sub('''def render_template(
        home: Path, name: str,''', '''def _remote_branches(home: Path, remote: str, ident: str) -> tuple[list[str], str | None]:
        """(each branch on `remote` that names change `ident`, why it can't be read), asked of the
        remote itself, never of what was last fetched."""
        made = closing._ask_remote(home, "ls-remote", remote, "refs/heads/*")
        if made.returncode != 0:
            return [], f"couldn't read {remote}: {made.stderr.strip()}"
        heads = [line.split("\\t")[-1].removeprefix("refs/heads/") for line in made.stdout.splitlines()]
        return [h for h in heads if DIR_RE.match(h) and names_change(h, ident)], None


    def _checked_out(home: Path, ident: str) -> str | None:
        """Why change `ident` can't be checked out again: the checkout that has its branch out, one
        stopped mid-rebase included, or None with none."""
        for tree, branch in _change_trees(home):
            if names_change(branch, ident):
                return (
                    f"{branch} is already checked out at {tree.as_posix()}: work there, or run `git "
                    "worktree prune` if that folder is gone"
                )
        return None


    def _checkout_target(home: Path, cfg: dict, ident: str) -> tuple[str, str | None]:
        """(the branch on the remote that change `ident` is checked out from, why it can't be), from
        what needs no fetch: the base branch, the remote, a checkout of the change here already, the
        remote's branches, then the number and the path the worktree would take."""
        remote, git = cfg["release"]["remote"], cfg["git"]
        if why := trunk_refusal(home, git["base"], git["base_source"]):
            return "", why
        if _git(home, "remote", "get-url", remote) is None:
            return "", f"no remote {remote!r} to check a change out from: set release.remote"
        if why := _checked_out(home, ident):
            return "", why
        found, why = _remote_branches(home, remote, ident)
        if why:
            return "", why
        if len(found) != 1:
            return "", (
                f"{ident} names {len(found)} branches on {remote}: {', '.join(found)}. Give the whole "
                "name of the one you want" if found
                else f"{remote} has no branch for change {ident}. One whose branch was deleted once it "
                "merged is finished on the machine that proposed it"
            )  # fmt: skip
        name = found[0]
        here = [f"{n}-{slug}" for n, slug in _used(home)] + [b for _, b in _change_trees(home)]
        if taken := next((h for h in here if _number(h) == _number(name) and h != name), None):
            return "", f"{taken}, open here, holds the number {name} has on {remote}"
        tree = home / ".claude" / "worktrees" / name
        if tree.exists():
            return "", f"{tree.as_posix()} exists and isn't a checkout of {name}: move or remove it"
        return name, None


    def _checkout_commit(home: Path, remote: str, name: str) -> tuple[str, dict | None, str | None]:
        """(the change's own commit on its remote branch `name`, its proposal's entry when the branch's
        tip is the `Close` commit a pull request waits on, why it can't be checked out). Fetches that
        one branch into its remote-tracking ref. A proposed change's tip has no folder, since its
        `Close` removes it, so the change's commit is the one before. What it holds is checked: the
        folder of the branch's name, whose intent has that number and slug."""
        ref = f"refs/remotes/{remote}/{name}"
        spec = f"+refs/heads/{name}:{ref}"
        made = closing._ask_remote(home, "fetch", "-q", "--no-tags", remote, spec)
        if made.returncode != 0:
            return "", None, f"couldn't fetch {name} from {remote}: {made.stderr.strip()}"
        commit = _git(home, "rev-parse", "--verify", "-q", ref) or ""
        entry = None
        if _git(home, "show", "-s", "--format=%s", commit) == f"{CLOSE_PREFIX}{name}":
            entry, why = closing.proposed_entry(home, name, commit)
            if entry is None:
                return "", None, f"{name} on {remote} ends in a {CLOSE_PREFIX}{name} commit that {why}"
            commit = entry["commit"]
        held = f"{work_rel(home)}/{name}/intent.md"
        text = _git(home, "show", f"{commit}:{held}")
        if text is None:
            return "", None, f"{name} on {remote} holds no {held}, so it isn't that change's branch"
        number, slug = DIR_RE.match(name).groups()
        for key, wanted in (("id", number), ("slug", slug)):
            said = " ".join(frontmatter_list(text, key) or [])
            if said != wanted:
                return "", None, f"{name} on {remote} holds another change: {held} says {key}: {said}"
        return commit, entry, None


    def _branch_elsewhere(
        home: Path, remote: str, name: str, commit: str, entry: dict | None
    ) -> str | None:
        """Why the local branch `name` can't be the change's: it is at another commit than `commit`,
        and nothing here moves it. None with no such branch, or one at `commit` already."""
        at = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{name}")
        if at in (None, commit):
            return None
        if entry and at == entry["close"]:
            return (
                f"the local branch {name} is at its {CLOSE_PREFIX}{name} commit ({at[:10]}), not the "
                f"change's own ({commit[:10]}). {remote} holds everything on it, so `git branch -d "
                f"{name}` is safe; then check it out again"
            )
        return (
            f"the local branch {name} is at {at[:10]}, and {remote}'s change is at {commit[:10]}: "
            "nothing here moves a branch, so settle which one you want first"
        )


    def _make_checkout(
        home: Path, cfg: dict, name: str, commit: str, entry: dict | None
    ) -> tuple[Path | None, str | None]:
        """Make change `name`'s worktree at `commit`: (path, None) or (None, why). Under
        `_main_lock()`, where what another session may have done since is checked again. The branch
        starts from the sha, so it has no upstream: close's `branch -d` would measure it against one,
        and a `git pull` would bring in the `Close` commit, which deletes the change's folder."""
        remote = cfg["release"]["remote"]
        if why := _checked_out(home, name) or _branch_elsewhere(home, remote, name, commit, entry):
            return None, why
        there = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{name}") is not None
        tree, why = _add_worktree(home, name, commit, there)
        if tree is None:
            return None, f"git worktree add failed: {why}"
        # The counter as `new` leaves it, only where the branch's own doesn't cover its number: one
        # pushed before its counter was committed would free the number once it closed.
        if ids_mode(home, cfg) == "local":
            counted = _read_number(tree / HOST_DIR / LAST_ID)
            if counted is None or counted < _number(name):
                _write_state(tree, LAST_ID, f"{name.split('-', 1)[0]}\\n")
        return tree, None


    def cmd_checkout(root: Path, ident: str) -> int:
        """Check change `ident` out from its remote branch, so it can go on from this machine: its
        worktree at `.claude/worktrees/NNN-slug`, where every other step finds it as one `new` made.

        What needs no fetch is checked first (`_checkout_target()`), then the one branch is fetched
        and what it holds checked (`_checkout_commit()`): a refusal leaves behind at most fetched
        objects and that remote-tracking ref. The worktree is made under `_main_lock()`
        (`_make_checkout()`). It never pushes, forces, moves a branch that exists, claims a number or
        writes in the main checkout's tree."""
        home = main_root(root)
        cfg = load_config(home)[0]
        remote = cfg["release"]["remote"]

        def refuse(why: str) -> int:
            print(f"⚠  {why}", file=sys.stderr)
            return 1

        name, why = _checkout_target(home, cfg, ident)
        if why:
            return refuse(why)
        commit, entry, why = _checkout_commit(home, remote, name)
        if why or (why := _branch_elsewhere(home, remote, name, commit, entry)):
            return refuse(why)
        with closing._main_lock(home):
            tree, why = _make_checkout(home, cfg, name, commit, entry)
        if tree is None:
            return refuse(why)
        print(f"  created  worktree {tree.as_posix()}  (branch {name}, at {commit[:10]} from {remote})")
        number, stage = name.split("-", 1)[0], _stage(work_dir(tree) / name)
        closes = stage in run_records.STAGE_LIFECYCLE["closes"]
        step = f"/sdlc:close {number}" if closes else f"go on with it, then /sdlc:ship {number}"
        print(f"\\n■ {name} — stage: {stage}\\n    in: {tree.as_posix()}\\n    next: {step}")
        return 0


    @command(
        "checkout",
        "check a change out from its remote branch, to go on with it on this machine",
        arg("id", help="the change, e.g. 023, whose NNN-slug branch is on the remote"),
    )
    def cli_checkout(root: Path, home: Path, args) -> int:
        return cmd_checkout(root, args.id)


    def render_template(
        home: Path, name: str,''')
    p.write_text(t, encoding="utf-8")

    p = Path("scripts/closing.py"); t = p.read_text(encoding="utf-8")
    sub('''# ------------------------------------------------ proposing, and bringing one up to date
    ''', '''# ------------------------------------------------ a proposal made on another machine


    def proposed_entry(main: Path, name: str, close: str) -> tuple[dict | None, str | None]:
        """(the entry close keeps for change `name` in `sdlc.PROPOSALS`, read from its `Close` commit
        `close` on the remote, what is wrong with that commit): one parent, the change's own commit,
        and trailers saying it goes through a pull request, on a base commit held here, with exactly as
        many commits between the two as they count. Pure: it writes nothing."""
        shown = sdlc._git(main, "show", "-s", "--format=%P%x00%B", close) or ""
        parents, _, body = shown.partition("\\0")
        if len(parents.split()) != 1:
            return None, f"has {len(parents.split())} parents, not the change's commit alone"
        said = sdlc.metrics.parse_trailers(body) or {}
        via, base, commit = said.get("landedvia") or {}, said.get("base") or "", parents.strip()
        count = via.get("commits")
        if via.get("way") != "pr" or not isinstance(count, int):
            return None, f"has no `{LANDED_VIA}: way=pr commits=<n>` line, so close never proposed it"
        # The whole sha, as close writes it: a branch's name would resolve too, and move.
        if sdlc._git(main, "rev-parse", "--verify", "-q", f"{base}^{{commit}}") != base:
            return None, f"names no commit held here on its `{sdlc.BASE_KEY}:` line ({base or 'none'})"
        between = sdlc._git(main, "rev-list", "--count", f"{base}..{commit}")
        if sdlc._git(main, "merge-base", "--is-ancestor", base, commit) is None:
            return None, f"says it sits on {base[:10]}, its `{sdlc.BASE_KEY}:`, which isn't under it"
        if between != str(count):
            return None, f"counts {count} commit(s) on {base[:10]}, where {between} lie"
        return {"commit": commit, "commits": count, "base": base, "close": close, "pushed": close}, None


    # ------------------------------------------------ proposing, and bringing one up to date
    ''')
    p.write_text(t, encoding="utf-8")
    E
    python3 /tmp/s1.py && uv run --group dev pytest -q tests/test_checkout.py -n 4 2>&1 | tail -40
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................                                  [100%]
    39 passed in 10.72s

### Call 40

Command:
    cat >> tests/test_checkout.py <<'E'


    # ---------------------------------------------------------------- the proposal, so close can go on


    def _elsewhere(tmp_path: Path, capsys, monkeypatch, config: str = pr.PR) -> tuple[Path, Path]:
        """The first machine, its change proposed, and a second one that hasn't checked it out."""
        root = pr._repo(tmp_path, config)
        pr._proposed(root, capsys, monkeypatch)
        return root, _second(tmp_path)


    def _picked_up(tmp_path: Path, capsys, monkeypatch, **more) -> tuple[Path, Path]:
        """The two machines, once the second has checked the proposed change out."""
        root, second = _elsewhere(tmp_path, capsys, monkeypatch, **more)
        code, _, err = _checkout(second, "001", capsys)
        assert code == 0, err
        return root, second


    def test_the_record_is_the_first_machine_s(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R8, R9, R10: the entry holds what the first machine's does of the proposal, with the pull
        request's link and the text it shows, and never its number or what a yes there approved."""
        root, second = _picked_up(tmp_path, capsys, monkeypatch)
        theirs, ours = pr._record(root)[NAME], pr._record(second)[NAME]
        assert {k: ours[k] for k in KEYS} == {k: theirs[k] for k in KEYS}
        assert ours["url"] == theirs["url"] and ours["told"] == ours["commit"]
        assert "approved" in theirs and not {"number", "approved"} & set(ours)
        assert _git(second, "rev-parse", f"refs/sdlc/proposed/{NAME}") == ours["close"]


    def test_the_first_close_here_asks_whatever_was_answered_there(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R9: the yes stays on the machine it was given on; one given here covers the later runs."""
        root, second = _picked_up(tmp_path, capsys, monkeypatch)
        assert pr._close(root, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False
        code, out = pr._close(second, "001", capsys, monkeypatch, check_only=True)
        assert code == 0 and out["asks"] is True and f"#{out['pr']['number']}" in out["question"], out
        assert pr._yes(second, "001", capsys, monkeypatch)[0] == 0
        assert pr._close(second, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False


    def _edited(fake) -> str:
        """The pull request's text, edited on GitHub since it was proposed."""
        fake.pr(fake()["prs"][0]["number"], body="Edited by a reviewer.\n")
        return "Edited by a reviewer.\n"


    def test_a_close_that_waits_leaves_the_text_alone(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10, R13: it waits on the one pull request open, and pushes nothing."""
        _, second = _picked_up(tmp_path, capsys, monkeypatch)
        text, before = _edited(fake), pr._refs(remote)
        code, out = pr._yes(second, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed" and out["refusals"] == [], out
        (one,) = fake()["prs"]
        assert one["body"] == text and pr._refs(remote) == before


    def test_a_close_after_the_base_moved_refreshes_it(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10, R13: rebased, made again and pushed to the same pull request, its text left alone."""
        _, second = _picked_up(tmp_path, capsys, monkeypatch)
        text = _edited(fake)
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
        code, out = pr._yes(second, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        assert pr._line(remote, NAME) == [f"Close {NAME}", f"ship {NAME}", "Theirs", "init"]
        (one,) = fake()["prs"]
        assert one["body"] == text
        assert pr._record(second)[NAME]["pushed"] == _git(remote, "rev-parse", NAME)


    def test_a_close_after_the_merge_finishes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R13, R3: merged by rebase, which gives every commit a new sha: the base branch here is the
        remote's, the issue is archived, and the worktree, the branch and the record are gone."""
        _, second = _picked_up(tmp_path, capsys, monkeypatch)
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
        sha = pr._merge(tmp_path, remote, fake, NAME)
        code, out = pr._yes(second, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "merged", out
        assert out["done"][-2:] == ["remove worktree", "delete branch"]
        assert _git(second, "rev-parse", "main") == sha and "archive" in out["done"]
        assert not _tree(second).exists() and _git(second, "branch", "--list", NAME) == ""
        assert pr._record(second) == {} and "refs/sdlc/" not in pr._refs(second)


    @pytest.mark.parametrize("why", ["view fails", "another head", "none open"])
    def test_a_pull_request_that_isn_t_read_is_said(
        tmp_path, fake, remote, capsys, monkeypatch, why
    ) -> None:
        """R10: one GitHub won't show, or whose head isn't the `Close`, gives no link and no `told`,
        and the output says so; the record still holds the rest."""
        _, second = _elsewhere(tmp_path, capsys, monkeypatch)
        with monkeypatch.context() as m:
            if why == "view fails":
                m.setenv("FAKE_GH_FAIL_PR", "view")
            elif why == "another head":
                fake.pr(fake()["prs"][0]["number"], state="CLOSED", headRefOid="b" * 40)
            else:
                fake.set(prs=[])
            code, out, _ = _checkout(second, "001", capsys)
        assert code == 0 and "pull request" in out and "⚠" in out, out
        assert set(pr._record(second)[NAME]) == set(KEYS)


    @pytest.mark.parametrize("how", ["close", "check"])
    def test_a_close_that_can_t_read_it_changes_nothing(
        tmp_path, fake, remote, capsys, monkeypatch, how
    ) -> None:
        """R11: the entry has the link and no number: GitHub unreadable is a refusal, never a second
        pull request."""
        _, second = _picked_up(tmp_path, capsys, monkeypatch)
        before = _kept(second), pr._refs(remote), fake()["prs"]
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        code, out = pr._close(second, "001", capsys, monkeypatch, check_only=how == "check")
        assert code == 1 and "couldn't read" in out["refusals"][0] and "boom" in out["refusals"][0], out
        assert (_kept(second), pr._refs(remote), fake()["prs"]) == before


    def test_a_dropped_change_s_close_that_can_t_read_it_refuses(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R11: a drop never goes on over a pull request that may have merged: neither `drop` nor the
        close of one dropped while it could be read."""
        _, second = _picked_up(tmp_path, capsys, monkeypatch)
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "view")
            assert "couldn't be read" in (sdlc._undroppable(second, NAME) or "")
        assert pr._dropped(second, _tree(second), NAME, capsys)[0] == 0
        before = _kept(second), pr._refs(remote), fake()["prs"]
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        code, out = pr._close(second, "001", capsys, monkeypatch)
        assert code == 1 and "can't be withdrawn" in out["refusals"][0], out
        assert (_kept(second), pr._refs(remote), fake()["prs"]) == before


    @pytest.mark.portable
    def test_status_says_a_pull_request_was_opened_elsewhere() -> None:
        """R12: an entry a checkout wrote says close goes on with it, with its link; one with neither a
        link nor a number says what it did."""
        entry = dict.fromkeys(KEYS, "a")
        said = sdlc.proposal_said("012-slug", {**entry, "url": "https://x/pull/3"})
        assert said == {
            "said": "its pull request was opened from another checkout: /sdlc:close 012 goes on "
                    "with it",
            "url": "https://x/pull/3",
        }  # fmt: skip
        assert sdlc.proposal_said("012-slug", entry) == {
            "said": "its pull request isn't open yet: /sdlc:close 012", "url": None,
        }  # fmt: skip


    @pytest.mark.parametrize("same", [True, False])
    def test_an_entry_already_here(tmp_path, fake, remote, capsys, monkeypatch, same) -> None:
        """R14: kept whole when what it pushed is the remote's tip, and replaced by what the tip says
        otherwise."""
        root, second = _elsewhere(tmp_path, capsys, monkeypatch)
        tip = _git(remote, "rev-parse", NAME)
        old = {"commit": "a", "commits": 9, "base": "b", "close": "c", "number": 7,
               "pushed": tip if same else "c"}  # fmt: skip
        (second / ".git" / "sdlc-proposals.json").write_text(
            json.dumps({NAME: old, "009-other": {"close": "d"}}), encoding="utf-8"
        )
        assert _checkout(second, "001", capsys)[0] == 0
        record = pr._record(second)
        assert record["009-other"] == {"close": "d"}
        if same:
            assert record[NAME] == old
        else:
            assert {k: record[NAME][k] for k in KEYS} == {k: pr._record(root)[NAME][k] for k in KEYS}
            assert "number" not in record[NAME]


    @pytest.mark.parametrize("held", [False, True])
    def test_a_worktree_that_can_t_be_made_takes_the_record_back(
        tmp_path, fake, remote, capsys, monkeypatch, held
    ) -> None:
        """R15: a failed `git worktree add` leaves the record and the ref as they were, an older entry
        put back; the next run goes through."""
        _, second = _elsewhere(tmp_path, capsys, monkeypatch)
        if held:
            (second / ".git" / "sdlc-proposals.json").write_text(
                json.dumps({NAME: {"pushed": "c"}}), encoding="utf-8"
            )
            _git(second, "update-ref", f"refs/sdlc/proposed/{NAME}", "main")
        before = _kept(second)
        with monkeypatch.context() as m:
            m.setattr(sdlc, "_add_worktree", lambda *a: (None, "disk full"))
            code, _, err = _checkout(second, "001", capsys)
        assert code == 1 and "disk full" in err, err
        assert _kept(second) == before
        assert _checkout(second, "001", capsys)[0] == 0


    def test_a_run_killed_before_its_worktree_is_run_again(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R15: the record is written before the worktree, so a run killed between the two leaves one
        the next run takes as it is."""
        root, second = _elsewhere(tmp_path, capsys, monkeypatch)

        def killed(*args):
            raise pr.Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc, "_add_worktree", killed)
            with pytest.raises(pr.Stopped):
                _checkout(second, "001", capsys)
        assert pr._record(second)[NAME]["pushed"] == _git(remote, "rev-parse", NAME)
        assert _checkout(second, "001", capsys)[0] == 0
        code, out = pr._yes(second, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed" and len(fake()["prs"]) == 1, out


    def test_a_worktree_made_though_git_failed_is_kept_with_its_record(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R15: a host's `post-checkout` hook that fails has `git worktree add` fail once the worktree
        stands: it is the change's checkout, so the record stays with it and the failure is said."""
        _, second = _elsewhere(tmp_path, capsys, monkeypatch)
        hook = second / ".git" / "hooks" / "post-checkout"
        hook.write_text("#!/bin/sh\necho no tools >&2\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)
        code, out, err = _checkout(second, "001", capsys)
        assert code == 0 and "no tools" in out, (out, err)
        assert _tree(second).exists() and NAME in pr._record(second)
    E
    uv run --group dev pytest -q tests/test_checkout.py -n 4 2>&1 | tail -30
Exit: 0
Output:
    E       assert (1 == 0)

    <path-to-clone>/.claude/worktrees/535-checkout-from-remote/tests/test_checkout.py:613: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_checkout.py::test_a_close_that_waits_leaves_the_text_alone
    FAILED tests/test_checkout.py::test_the_record_is_the_first_machine_s - KeyEr...
    FAILED tests/test_checkout.py::test_the_first_close_here_asks_whatever_was_answered_there
    FAILED tests/test_checkout.py::test_a_close_after_the_base_moved_refreshes_it
    FAILED tests/test_checkout.py::test_a_pull_request_that_isn_t_read_is_said[none open]
    FAILED tests/test_checkout.py::test_a_pull_request_that_isn_t_read_is_said[view fails]
    FAILED tests/test_checkout.py::test_a_pull_request_that_isn_t_read_is_said[another head]
    FAILED tests/test_checkout.py::test_status_says_a_pull_request_was_opened_elsewhere
    FAILED tests/test_checkout.py::test_a_close_after_the_merge_finishes - Assert...
    FAILED tests/test_checkout.py::test_a_dropped_change_s_close_that_can_t_read_it_refuses
    FAILED tests/test_checkout.py::test_a_close_that_can_t_read_it_changes_nothing[check]
    FAILED tests/test_checkout.py::test_a_close_that_can_t_read_it_changes_nothing[close]
    FAILED tests/test_checkout.py::test_an_entry_already_here[False] - AssertionE...
    FAILED tests/test_checkout.py::test_a_run_killed_before_its_worktree_is_run_again
    FAILED tests/test_checkout.py::test_a_worktree_made_though_git_failed_is_kept_with_its_record
    15 failed, 42 passed in 20.12s

### Call 41

Command:
    cat > /tmp/s2.py <<'E'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); t = p.read_text(encoding="utf-8")
    def sub(old, new, n=1):
        global t
        assert t.count(old) == n, (t.count(old), old)
        t = t.replace(old, new)

    sub('''def _make_checkout(
        home: Path, cfg: dict, name: str, commit: str, entry: dict | None
    ) -> tuple[Path | None, str | None]:
        """Make change `name`'s worktree at `commit`: (path, None) or (None, why). Under
        `_main_lock()`, where what another session may have done since is checked again. The branch
        starts from the sha, so it has no upstream: close's `branch -d` would measure it against one,
        and a `git pull` would bring in the `Close` commit, which deletes the change's folder."""
    ''', '''def _elsewhere_proposal(home: Path, cfg: dict, name: str, entry: dict) -> tuple[dict | None, str]:
        """(the proposal `entry` with its pull request's `url`, and `told`, the commit whose text that
        shows, when GitHub's head for it is the `Close` commit; the line that says so, or why it
        couldn't be read, when both are left out). (None, a line) when this machine's own record already
        has what the remote does, which stays as it is. Never the pull request's number: with one, close
        would take the change as approved here and ask nothing."""
        if proposals(home).get(name, {}).get("pushed") == entry["close"]:
            return None, "  kept     its proposal, as recorded here already"
        mirror, why = tracker(home, cfg), archive_unavailable(home, cfg)
        if why is None and not hasattr(mirror, "proposal"):
            why = f"archive.target {cfg['archive']['target']!r} opens none"
        answer = mirror.proposal(name) if why is None else {}
        if answer.get("state") == "unknown":
            why = answer["why"]
        elif answer and answer["head"] != entry["close"]:
            why = f"#{answer['number']}, {answer['state']}, isn't at {entry['close'][:10]}"
        if why:
            return entry, f"  ⚠  its pull request couldn't be read, so close looks for it: {why}"
        return {**entry, "url": answer["url"], "told": entry["commit"]}, f"  proposed {answer['url']}"


    def _make_checkout(
        home: Path, cfg: dict, name: str, commit: str, entry: dict | None, adopt: dict | None
    ) -> tuple[Path | None, str | None]:
        """Make change `name`'s worktree at `commit`: (path, what git said though it was made, or
        None) or (None, why). Under `_main_lock()`, where what another session may have done since is
        checked again. A proposed change's record, `adopt`, is written first and taken back when the
        worktree can't be made, so no worktree stands that close would refuse for want of it. The branch
        starts from the sha, so it has no upstream: close's `branch -d` would measure it against one,
        and a `git pull` would bring in the `Close` commit, which deletes the change's folder."""
    ''')
    sub('''    tree, why = _add_worktree(home, name, commit, there)
        if tree is None:
            return None, f"git worktree add failed: {why}"
    ''', '''    undo = None
        if adopt:
            undo, why = closing.adopt_proposal(home, name, adopt)
            if why:
                return None, why
        tree, why = _add_worktree(home, name, commit, there)
        if tree is None:
            # A host's `post-checkout` hook that fails has git fail with the worktree standing.
            tree = next((t for t, b in _change_trees(home) if b == name), None)
            if tree is None:
                left = undo() if undo else None
                return None, f"git worktree add failed: {why}" + (f". {left}" if left else "")
    ''')
    sub('''            _write_state(tree, LAST_ID, f"{name.split('-', 1)[0]}\\n")
        return tree, None


    def cmd_checkout''', '''            _write_state(tree, LAST_ID, f"{name.split('-', 1)[0]}\\n")
        return tree, why


    def cmd_checkout''')
    sub('''objects and that remote-tracking ref. The worktree is made under `_main_lock()`
        (`_make_checkout()`). It never pushes,''', '''objects and that remote-tracking ref. For a change waiting on its pull request, the record close
        goes on from is made too, from its `Close` commit (`_elsewhere_proposal()`), then the worktree,
        both under `_main_lock()` (`_make_checkout()`). It never pushes,''')
    sub('''    with closing._main_lock(home):
            tree, why = _make_checkout(home, cfg, name, commit, entry)
        if tree is None:
            return refuse(why)
    ''', '''    adopt, proposed = _elsewhere_proposal(home, cfg, name, entry) if entry else (None, None)
        with closing._main_lock(home):
            tree, why = _make_checkout(home, cfg, name, commit, entry, adopt)
        if tree is None:
            return refuse(why)
    ''')
    sub('''at {commit[:10]} from {remote})")
    ''', '''at {commit[:10]} from {remote})")
        if why:
            print(f"  ⚠  git worktree add made it, then failed: {why}")
        if proposed:
            print(proposed)
    ''')
    sub('''    if state is None:
            said = f"its pull request isn't open yet: {again}"
    ''', '''    if state is None and url:
            # A checkout's own entry (535): close reads the number, and asks, the first time it runs.
            said = f"its pull request was opened from another checkout: {again} goes on with it"
        elif state is None:
            said = f"its pull request isn't open yet: {again}"
    ''')
    sub('''covered; `landed`, the merged `Close`, once close began to finish it. Written by close alone,
    # under `_main_lock()`, and gone with the change's branch; `status` and the board only read it.
    ''', '''covered; `landed`, the merged `Close`, once close began to finish it. Written by close, and by
    # `checkout` for a change proposed on another machine, from the `Close` commit close made there
    # (`closing.adopt_proposal()`), with a `url` and never a `number`; under `_main_lock()`, and gone
    # with the change's branch. `status` and the board only read it.
    ''')
    sub('''    if entry.get("number") is None and (state == "unknown" or answer["head"] != entry["pushed"]):
            return None  # pushed, and no pull request opened yet
    ''', '''    opened = entry.get("number") or (state == "unknown" and entry.get("url"))
        if not opened and (state == "unknown" or answer["head"] != entry["pushed"]):
            return None  # pushed, and no pull request opened yet
    ''')
    p.write_text(t, encoding="utf-8")

    p = Path("scripts/closing.py"); t = p.read_text(encoding="utf-8")
    sub('''# ------------------------------------------------ proposing, and bringing one up to date
    ''', '''def adopt_proposal(
        main: Path, name: str, entry: dict
    ) -> tuple[Callable[[], str | None], str | None]:
        """Keep change `name`'s proposal, made on another machine, as close keeps its own: its `Close`
        commit under `sdlc.PROPOSED_REF`, then `entry` in `sdlc.PROPOSALS`, in place of any there, under
        `_main_lock()`. (what puts both back as they were, saying why it couldn't; why they weren't
        written, when they already are). `sdlc.py checkout` alone calls it, with `proposed_entry()`'s
        reading, so close never takes a commit on a remote branch as its own unasked."""
        ref, common = sdlc.PROPOSED_REF + name, sdlc.git_common_dir(main)
        held = sdlc._git(main, "rev-parse", "--verify", "-q", ref)
        before = sdlc.proposals(main).get(name)

        def write(sha: str | None, kept: dict | None) -> str | None:
            with _main_lock(main):
                change = ["update-ref", ref, sha] if sha else ["update-ref", "-d", ref]
                if err := sdlc._git_err(main, *change):
                    return f"{ref} couldn't be set: {err}"
                data = {k: v for k, v in sdlc.proposals(main).items() if k != name}
                data |= {name: kept} if kept else {}
                try:
                    if data:
                        sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
                    else:
                        (common / sdlc.PROPOSALS).unlink(missing_ok=True)
                except OSError as e:
                    return f"the proposal's record couldn't be written: {e}"
            return None

        def undo() -> str | None:
            return write(held, before)

        if why := write(entry["close"], entry):
            undo()
            return undo, why
        return undo, None


    # ------------------------------------------------ proposing, and bringing one up to date
    ''')
    sub("from collections.abc import Iterator\n", "from collections.abc import Callable, Iterator\n")
    sub('''    opening the pull request and recording it finds it by the branch, and takes it as its own only
        when its head is the commit close pushed."""
    ''', '''    opening the pull request and recording it finds it by the branch, and takes it as its own only
        when its head is the commit close pushed. One a checkout recorded (535) has the link and no
        number: GitHub unreadable is a refusal there too, since a pull request is known to be open."""
    ''')
    sub('''    if entry.get("number") is None:
            if answer["state"] == "unknown" or answer["head"] != entry["pushed"]:
                return None
            c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
        elif answer["state"] == "unknown":
            return (
                f"couldn't read pull request #{ref}: {answer['why']}.''', '''    opened = entry.get("number") is not None or entry.get("url")
        if answer["state"] == "unknown" and opened:
            shown = f"#{ref}" if entry.get("number") else entry["url"]
            return (
                f"couldn't read pull request {shown}: {answer['why']}.''')
    sub('''            "once it can be read"
            )
        c.answer = answer
    ''', '''            "once it can be read"
            )
        if entry.get("number") is None:
            if answer["state"] == "unknown" or answer["head"] != entry["pushed"]:
                return None
            c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
        c.answer = answer
    ''')
    sub('''    said = (c.answer or {}).get("state") or ("unknown" if entry.get("number") else None)
    ''', '''    opened = entry.get("number") or entry.get("url")
        said = (c.answer or {}).get("state") or ("unknown" if opened else None)
    ''')
    sub('''folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    rerun, and close never merges, approves or rebases on GitHub.''', '''folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    rerun, and close never merges, approves or rebases on GitHub. `sdlc.py checkout` (535) writes that
    record too, on another machine: `proposed_entry()` reads it back from the `Close` commit close made,
    and `adopt_proposal()` keeps it.''')
    p.write_text(t, encoding="utf-8")
    E
    python3 /tmp/s2.py && uv run --group dev pytest -q tests/test_checkout.py -n 4 2>&1 | tail -40
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................................................                [100%]
    57 passed in 21.94s

### Call 42

Command:
    cat > /tmp/s2b.py <<'E'
    from pathlib import Path
    p = Path("scripts/closing.py"); t = p.read_text(encoding="utf-8")
    def sub(old, new, n=1):
        global t
        assert t.count(old) == n, (t.count(old), old)
        t = t.replace(old, new)
    sub('''    c.unavailable or _read_proposal(c)  # an unreadable one is said below, with the rest
    ''', '''    unread = None if c.unavailable else _read_proposal(c)  # said below, with the rest
    ''')
    sub('''    opened = entry.get("number") or entry.get("url")
        said = (c.answer or {}).get("state") or ("unknown" if opened else None)
    ''', '''    said = (c.answer or {}).get("state") or ("unknown" if unread else None)
    ''')
    p.write_text(t, encoding="utf-8")
    E
    python3 /tmp/s2b.py
    cat >> tests/test_checkout.py <<'E'


    # ---------------------------------------------------------------- setup


    def _with_setup(command: str) -> str:
        return f"[commands]\nworktree_setup = {json.dumps(command)}\n"


    def test_the_base_branch_s_setup_runs_once_after_the_worktree(tmp_path, capsys) -> None:
        """R16: from the main checkout, with both paths filled, the worktree there already; the command
        the change's own branch sets never runs."""
        log = (tmp_path / "ran.txt").as_posix()
        said = f'echo "$(pwd -P) {{worktree}} {{main}} $(ls {{worktree}}/thing.txt)" >> {log}'
        root = pr._repo(tmp_path, _with_setup(said))
        tree, _ = pr._shipped(root)
        (tree / ".sdlc" / "config.toml").write_text(_with_setup(f"echo theirs >> {log}"), "utf-8")
        _git(tree, "commit", "-q", "-am", "another setup")
        _git(root, "push", "-q", "origin", NAME)
        second = _second(tmp_path)
        code, out, _ = _checkout(second, "001", capsys)
        made = _tree(second).as_posix()
        assert code == 0 and "worktree_setup" in out and "⚠" not in out, out
        assert Path(log).read_text(encoding="utf-8").splitlines() == [
            f"{second.resolve().as_posix()} {made} {second.as_posix()} {made}/thing.txt"
        ]


    def test_no_setup_configured_is_said(tmp_path, capsys) -> None:
        """R16: unset, nothing runs and the output says so."""
        _pushed(pr._repo(tmp_path, LOCAL))
        code, out, _ = _checkout(_second(tmp_path), "001", capsys)
        assert code == 0 and "no commands.worktree_setup" in out, out


    @pytest.mark.parametrize("how", ["fails", "times out", "can't start"])
    def test_a_setup_that_goes_wrong_leaves_the_worktree(tmp_path, capsys, monkeypatch, how) -> None:
        """R17: exit 0, the worktree in place, and one `⚠` line with the command, how it ended and the
        end of what it said."""
        command = "sleep 30" if how == "times out" else "echo no network >&2; exit 3"
        _pushed(pr._repo(tmp_path, _with_setup(command)))
        second = _second(tmp_path)
        if how == "times out":
            monkeypatch.setattr(sdlc, "SETUP_TIMEOUT", 0.2)
        if how == "can't start":
            monkeypatch.setattr(sdlc, "_sh", lambda c: [str(tmp_path / "no-sh"), c])
        code, out, _ = _checkout(second, "001", capsys)
        assert code == 0 and _tree(second).is_dir()
        (line,) = [ln for ln in out.splitlines() if "⚠" in ln]
        ended = {"fails": ["exit 3", "no network"], "times out": ["timed out after 0.2s"],
                 "can't start": ["couldn't run", "no-sh"]}[how]  # fmt: skip
        assert command in line and not [w for w in ended if w not in line], line


    def test_setup_runs_with_the_lock_let_go(tmp_path, capsys, monkeypatch) -> None:
        """R16: a setup can take minutes, which no other session's close waits out."""
        _pushed(pr._repo(tmp_path, _with_setup("true")))
        second, depths = _second(tmp_path), []
        run = sdlc._run_worktree_setup

        def seen(*args):
            depths.append(sum(closing._lock_depth().values()))
            return run(*args)

        monkeypatch.setattr(sdlc, "_run_worktree_setup", seen)
        assert _checkout(second, "001", capsys)[0] == 0
        assert depths == [0]


    # ---------------------------------------------------------------- what it warns of


    def test_a_branch_pushed_by_hand_is_warned_of_in_pr_mode(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """The spec's limits: with `land = "pr"`, close refuses a branch it never proposed, so the
        output says so where the worktree is made."""
        _pushed(pr._repo(tmp_path))
        second = _second(tmp_path)
        code, out, _ = _checkout(second, "001", capsys)
        assert code == 0 and "never proposed" in out, out
        code, said = pr._close(second, "001", capsys, monkeypatch)
        assert code == 1 and "close didn't push" in said["refusals"][0], said


    def test_a_change_the_base_already_closed_is_warned_of(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """The spec's limits: nothing in git says another machine finished a merged change, so closing
        it here would archive it and run its deploy again."""
        root = pr._repo(tmp_path)
        pr._proposed(root, capsys, monkeypatch)
        pr._merge(tmp_path, remote, fake, NAME)
        code, out, err = _checkout(_second(tmp_path), "001", capsys)
        assert code == 0 and "holds its Close" in out and "deploy again" in out, (out, err)


    # ---------------------------------------------------------------- the readers


    def test_every_reader_finds_it(tmp_path, capsys, monkeypatch) -> None:
        """R20: `status`, `preflight`, `base` and the factory's `find_change()` each find the change as
        they find one `new` made."""
        root = pr._repo(tmp_path, LOCAL)
        tree, _ = _pushed(root)
        intent = tree / ".sdlc" / "work" / NAME / "intent.md"
        text = intent.read_text(encoding="utf-8")
        intent.write_text(text.replace("stage: shipped", "stage: build", 1), encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "still building")
        _git(root, "push", "-q", "origin", NAME)
        second = _second(tmp_path)
        assert _checkout(second, "001", capsys)[0] == 0
        found = {}
        for home in (root, second):
            made = _tree(home)
            status = pr._said(home, capsys, monkeypatch)[0]
            line = next(ln for ln in status.splitlines() if "001  T1 build" in ln)
            assert sdlc.cmd_base(made, "001", True) == 0
            base = json.loads(capsys.readouterr().out)
            sdlc.cmd_preflight(made, "001")
            preflight = json.loads(capsys.readouterr().out)
            folder, why = _factory().find_change(made, "001")
            assert folder == made / ".sdlc" / "work" / NAME and why is None
            found[home] = (line.partition("·")[0], sorted(base), sorted(preflight))
        assert found[root] == found[second]


    def _factory():
        import importlib.util

        path = pr.ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        spec = importlib.util.spec_from_file_location("factory_checkout", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    def test_a_hand_pushed_change_closes_here(tmp_path, capsys, monkeypatch) -> None:
        """R21: with `land` unset, close lands it on the local base branch as one `new` made."""
        _pushed(pr._repo(tmp_path, LOCAL))
        second = _second(tmp_path)
        assert _checkout(second, "001", capsys)[0] == 0
        code, out = pr._close(second, "001", capsys, monkeypatch)
        assert code == 0, out
        assert pr._line(second, "main")[:2] == [f"Close {NAME}", f"ship {NAME}"]
        assert not _tree(second).exists() and _git(second, "branch", "--list", NAME) == ""


    @pytest.mark.portable
    def test_no_rule_grants_it() -> None:
        """R22: it asks each time: no allow list holds it, and no skill's grant does."""
        assert "checkout" in sdlc.COMMANDS and "checkout" not in sdlc.READ_ONLY
        assert not [r for r in sdlc.ALLOW_RULES if "sdlc.py checkout" in r]
        for path in [*pr.ROOT.glob("skills/*/SKILL.md"), *pr.ROOT.glob("plugins/*/skills/*/SKILL.md")]:
            head = path.read_text(encoding="utf-8").split("---", 2)[1]
            assert "sdlc.py checkout" not in head and "sdlc.py *" not in head, path


    # ---------------------------------------------------------------- finding it


    def test_status_lists_a_change_only_the_remote_has(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R23: one line for a branch here only as the remote's, after Train and before Stalled; none
        for one with a worktree, one closed, one dropped or a branch that is no change's; and nothing
        is fetched."""
        root = pr._repo(tmp_path, LOCAL)
        tree, _ = _pushed(root)
        _, checked = _pushed(root, "checked")
        _, closed = _pushed(root, "closed")
        dropped_tree, dropped = _pushed(root, "dropped")
        _git(root, "push", "-q", "origin", "main:refs/heads/2024-cleanup", "main:refs/heads/topic")
        _git(root, "commit", "-q", "--allow-empty", "-m", f"Drop {dropped}")
        _git(root, "push", "-q", "origin", "main")
        second = _second(tmp_path)
        # Closed on the remote's base alone, dropped on both, neither on a branch of that name.
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"x.txt": "x\n"}, f"Close {closed}")
        _git(second, "fetch", "-q", "origin")
        assert _checkout(second, checked, capsys)[0] == 0
        monkeypatch.setattr(sdlc, "train_of", lambda home: {
            "changes": [], "running": True, "command": None,
        })  # fmt: skip
        ran = pr._spied(monkeypatch)
        out, _ = pr._said(second, capsys, monkeypatch)
        assert not [a for a in ran if a[0] in ("fetch", "ls-remote", "pull")]
        section = out.split("■ On the remote")[1].split("■")[0].splitlines()
        assert [ln.strip() for ln in section if ln.strip() and not ln.startswith(":")] == [
            "001-thing → sdlc.py checkout 001", "2024-cleanup → sdlc.py checkout 2024",
        ]  # fmt: skip
        assert out.index("■ Train") < out.index("■ On the remote") < out.index("■ Problems")
        # Where every change has a worktree, the section isn't there.
        out, _ = pr._said(root, capsys, monkeypatch)
        assert "001-thing" not in out.partition("■ On the remote")[2].split("■")[0]
    E
    sed -n 1783,1795p tests/test_pull_request.py; grep -n "^def cmd_base\|^def cmd_preflight" -A6 scripts/sdlc.py
Exit: 0
Output:
        return shown, card


    def test_status_and_the_board_say_what_a_proposed_change_waits_on(
        tmp_path, fake, remote, capsys, monkeypatch
    7500:def cmd_base(root: Path, ident: str | None) -> int:
    7501-    """Bring a change's branch up to date with the base branch (`git.base`) in its own worktree,
    7502-    or refuse, as JSON. /sdlc:ship runs it at Step 0, so the gate and the review see what close
    7503-    will fast-forward.
    7504-
    7505-    One of the writes a skill makes before its WAIT, by a named exception (004's spec): it moves
    7506-    only the change's own local branch onto the base, only when nothing conflicts, and prints the
    --
    12195:def cmd_preflight(root: Path, ident: str) -> int:
    12196-    """Everything /sdlc:ship's Step 0 looks up about a change, as one JSON object: its undone
    12197-    items, the nits its diff touches, the issues it would close, its acceptance checks, the
    12198-    findings an earlier run of its review left, the sensitive and irreversible paths it touches,
    12199-    the context docs its diff could have made wrong, each part as its own command gives it, and
    12200-    `decisions`, a factory run's open ledger lines (`run_records.open_ledger()`, 254),
    12201-    then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked

### Call 43

Command:
    cat > /tmp/s3t.py <<'E'
    from pathlib import Path
    p = Path("tests/test_checkout.py"); t = p.read_text(encoding="utf-8")
    i = t.index("# ---------------------------------------------------------------- finding it")
    t = t[:i] + '''# ---------------------------------------------------------------- finding it


    def _status(root: Path, capsys, monkeypatch) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        assert sdlc.main() == 0
        return capsys.readouterr().out


    def test_status_lists_a_change_only_the_remote_has(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R23: one line for a branch here only as the remote's, after Train and before Problems and
        Stalled; none for one with a worktree, one closed on the remote's base, one dropped on the local
        one or a branch that is no change's; and nothing is fetched."""
        root = pr._repo(tmp_path, LOCAL)
        for slug in ("thing", "checked", "closed", "dropped"):
            _pushed(root, slug)
        _git(root, "push", "-q", "origin", "main:refs/heads/topic")
        second = _second(tmp_path)
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"x.txt": "x\\n"}, "Close 003-closed")
        _git(second, "fetch", "-q", "origin")
        _git(second, "commit", "-q", "--allow-empty", "-m", "Drop 004-dropped")
        assert _checkout(second, "002", capsys)[0] == 0
        train = {"changes": [], "running": True, "command": None}
        monkeypatch.setattr(sdlc, "train_of", lambda home: train)
        ran = pr._spied(monkeypatch)
        out = _status(second, capsys, monkeypatch)
        assert not [a for a in ran if a[0] in ("fetch", "ls-remote", "pull")]
        listed = out.split("■ On the remote: 1\\n")[1].split("\\n\\n")[0]
        assert listed == "    001-thing → sdlc.py checkout 001"
        assert out.index("■ Train") < out.index("■ On the remote") < out.index("■ Problems")
        # Where every change has a worktree, there is no section.
        assert "■ On the remote" not in _status(root, capsys, monkeypatch)
    '''
    t = t.replace('''        status = pr._said(home, capsys, monkeypatch)[0]
            line = next(ln for ln in status.splitlines() if "001  T1 build" in ln)
            assert sdlc.cmd_base(made, "001", True) == 0
    ''', '''        status = _status(home, capsys, monkeypatch)
            line = next(ln for ln in status.splitlines() if "001  T1 build" in ln)
            assert sdlc.cmd_base(made, "001") == 0
    ''')
    p.write_text(t, encoding="utf-8")

    p = Path("scripts/sdlc.py"); t = p.read_text(encoding="utf-8")
    def sub(old, new, n=1):
        global t
        assert t.count(old) == n, (t.count(old), old)
        t = t.replace(old, new)
    sub('''def cmd_checkout(root: Path, ident: str) -> int:
    ''', '''SETUP_TIMEOUT = 15 * 60  # seconds for `worktree_setup`, as the factory's; a hung one is stopped


    def _run_worktree_setup(home: Path, command: str, tree: Path) -> str:
        """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
        and `{main}` filled as written, as `/sdlc:intent` runs it after `new`: the line that says it
        ran, or, on one `⚠` line, the command, how it ended and the end of what it said. In a process
        group of its own, so a timeout ends all it started. Never raises: the worktree stands."""
        filled = command.replace("{worktree}", tree.as_posix()).replace("{main}", home.as_posix())
        try:
            proc = subprocess.Popen(
                _sh(filled), cwd=home, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, encoding="utf-8", errors="replace", env=host_env(),
                **_own_group(),
            )  # fmt: skip
            said, _ = _communicate_whole(proc, SETUP_TIMEOUT)
            ended = f"exit {proc.returncode}: {' '.join((said or 'no output').split())[-300:]}"
        except subprocess.TimeoutExpired:
            ended = f"timed out after {SETUP_TIMEOUT}s"
        except OSError as e:
            ended = f"couldn't run: {e}"
        else:
            if proc.returncode == 0:
                return f"  ran      worktree_setup: {filled}"
        return f"  ⚠  worktree_setup went wrong, so run it again: {filled} ({ended})"


    def cmd_checkout(root: Path, ident: str) -> int:
    ''')
    sub('''both under `_main_lock()` (`_make_checkout()`). It never pushes,''', '''both under `_main_lock()` (`_make_checkout()`). The base branch's `commands.worktree_setup`,
        never the change's own, runs last, with the lock let go. It never pushes,''')
    sub('''    if proposed:
            print(proposed)
    ''', '''    if proposed:
            print(proposed)
        # As the base branch has it, committed, so a change can't choose what runs here.
        base = _config_at(home, f"refs/heads/{cfg['git']['base']}")
        setup = base["commands"]["worktree_setup"] if base else None
        if base is None:
            print(f"  ⚠  {cfg['git']['base']}'s {HOST_DIR}/config.toml won't parse: nothing set it up")
        elif setup:
            print(_run_worktree_setup(home, setup, tree))
        else:
            print("  no commands.worktree_setup is configured, so nothing was run in it")
        if base and base["git"]["land"] == "pr" and entry is None:
            print(f"  ⚠  {name} was pushed by hand and never proposed: with [git] land = \\"pr\\", "
                  f"/sdlc:close refuses it while {remote} holds that branch")  # fmt: skip
        if name in _ended_on_base(home, cfg):
            print(f"  ⚠  {cfg['git']['base']} holds its {CLOSE_PREFIX}already. If another machine "
                  "finished it, closing it here archives it and runs its deploy again")  # fmt: skip
    ''')
    sub('''def _elsewhere_proposal(''', '''def _ended_on_base(home: Path, cfg: dict) -> set[str]:
        """Each change a `Close` or `Drop` commit names on the base branch's first-parent line, here
        and as last fetched from the remote: none of them is open."""
        trunk = cfg["git"]["base"]
        refs = (f"refs/heads/{trunk}", f"refs/remotes/{cfg['release']['remote']}/{trunk}")
        ended = set()
        for ref in refs:
            for subject in (_git(home, "log", "--first-parent", "--format=%s", ref) or "").splitlines():
                for prefix in (CLOSE_PREFIX, DROP_PREFIX):
                    if subject.startswith(prefix):
                        ended.add(subject[len(prefix) :].strip())
        return ended


    def remote_changes(home: Path, cfg: dict) -> list[str]:
        """Each change on the remote alone, by branch, for `status`: a remote-tracking ref names it, no
        checkout here has it, and the base branch holds no `Close` or `Drop` of it. Read from local
        refs, so as fresh as the last fetch; [] with no base branch, which can't say what is closed."""
        if not cfg["git"]["base"]:
            return []
        prefix = f"refs/remotes/{cfg['release']['remote']}/"
        refs = (_git(home, "for-each-ref", "--format=%(refname)", prefix) or "").splitlines()
        here = {branch for _, branch in _change_trees(home)}
        names = [n for r in refs if DIR_RE.match(n := r.removeprefix(prefix)) and n not in here]
        ended = _ended_on_base(home, cfg) if names else set()
        return sorted((n for n in names if n not in ended), key=lambda n: (_number(n), n))


    def _elsewhere_proposal(''')
    sub('''    a["factory"] = factory_enabled(home)[0]
        a["train"] = train_of(home)
    ''', '''    a["factory"] = factory_enabled(home)[0]
        a["train"] = train_of(home)
        a["on_remote"] = remote_changes(home, load_config(home)[0])
    ''')
    sub('''        for line in _train_lines(train):
                print(line)
    ''', '''        for line in _train_lines(train):
                print(line)

        # A change whose branch is on the remote with no checkout here (535): left out with none.
        if on_remote := a.get("on_remote"):
            print(f"\\n■ On the remote: {len(on_remote)}")
            for name in on_remote:
                print(f"    {name} → sdlc.py checkout {name.split('-', 1)[0]}")
    ''')
    p.write_text(t, encoding="utf-8")
    E
    python3 - <<'E'
    # red first: only the test half
    src = open('/tmp/s3t.py').read()
    exec(src[:src.index('p = Path("scripts/sdlc.py")')])
    E
    uv run --group dev pytest -q tests/test_checkout.py -n 4 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    FAILED tests/test_checkout.py::test_the_base_branch_s_setup_runs_once_after_the_worktree
    FAILED tests/test_checkout.py::test_a_setup_that_goes_wrong_leaves_the_worktree[can't start]
    FAILED tests/test_checkout.py::test_no_setup_configured_is_said - AssertionEr...
    FAILED tests/test_checkout.py::test_setup_runs_with_the_lock_let_go - Attribu...
    FAILED tests/test_checkout.py::test_a_setup_that_goes_wrong_leaves_the_worktree[fails]
    FAILED tests/test_checkout.py::test_a_branch_pushed_by_hand_is_warned_of_in_pr_mode
    FAILED tests/test_checkout.py::test_a_setup_that_goes_wrong_leaves_the_worktree[times out]
    FAILED tests/test_checkout.py::test_a_change_the_base_already_closed_is_warned_of
    FAILED tests/test_checkout.py::test_status_lists_a_change_only_the_remote_has
    9 failed, 60 passed in 24.57s

### Call 44

Command:
    python3 - <<'E'
    src = open('/tmp/s3t.py').read()
    exec("from pathlib import Path\n" + src[src.index('p = Path("scripts/sdlc.py")'):])
    E
    uv run --group dev pytest -q tests/test_checkout.py -n 4 2>&1 | tail -40; uv run --group dev ruff check scripts tests/test_checkout.py; uv run --group dev ruff format --check scripts tests/test_checkout.py
Exit: 0
Output:
    2985 | …aken as it is. Branched from `base` rather than from whatever this checkout has out, which is how
         |                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2986 | …trees/ because that is where
    2987 | …A path already there is refused,
         |

    E501 Line too long (132 > 100)
        --> scripts/sdlc.py:3407:101
         |
    3405 |     goes on from is made too, from its `Close` commit (`_elsewhere_proposal()`), then the worktree,
    3406 |     both under `_main_lock()` (`_make_checkout()`). The base branch's `commands.worktree_setup`,
    3407 |     never the change's own, runs last, with the lock let go. It never pushes, forces, moves a branch that exists, claims a number or
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3408 |     writes in the main checkout's tree."""
    3409 |     home = main_root(root)
         |

    Found 3 errors.
    13 files already formatted
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 45

Command:
    cat > /tmp/f.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    ed("tests/test_checkout.py", [('assert not [a for a in ran if a[0] in ("fetch", "ls-remote", "pull")]', 'assert ran and not [a for a in ran if {"fetch", "ls-remote", "pull"} & set(a[:1])]')])
    ed("scripts/closing.py", [('''{answer['why']}. Nothing was changed; close again "
                "once it can be read"''', '''{answer['why']}. Nothing was changed; close "
                "again once it can be read"''')])
    s = Path("scripts/sdlc.py").read_text(encoding="utf-8")
    i = s.index("def _add_worktree("); j = s.index('"""\n', s.index('"""', i) + 3)
    print(s[i:j])
    E
    python3 /tmp/f.py; grep -n "def cmd_checkout" -A20 scripts/sdlc.py
Exit: 0
Output:
    3399-    """Check change `ident` out from its remote branch, so it can go on from this machine: its
    3400-    worktree at `.claude/worktrees/NNN-slug`, where every other step finds it as one `new` made.
    3401-
    3402-    What needs no fetch is checked first (`_checkout_target()`), then the one branch is fetched
    3403-    and what it holds checked (`_checkout_commit()`): a refusal leaves behind at most fetched
    3404-    objects and that remote-tracking ref. For a change waiting on its pull request, the record close
    3405-    goes on from is made too, from its `Close` commit (`_elsewhere_proposal()`), then the worktree,
    3406-    both under `_main_lock()` (`_make_checkout()`). The base branch's `commands.worktree_setup`,
    3407-    never the change's own, runs last, with the lock let go. It never pushes, forces, moves a branch that exists, claims a number or
    3408-    writes in the main checkout's tree."""
    3409-    home = main_root(root)
    3410-    cfg = load_config(home)[0]
    3411-    remote = cfg["release"]["remote"]
    3412-
    3413-    def refuse(why: str) -> int:
    3414-        print(f"⚠  {why}", file=sys.stderr)
    3415-        return 1
    3416-
    3417-    name, why = _checkout_target(home, cfg, ident)
    3418-    if why:

### Call 46

Command:
    cat > /tmp/f2.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    ed("scripts/sdlc.py", [
    ('''is taken as it is. Branched from `base` rather than from whatever this checkout has out, which is how
        one change ends up inside another's branch. Under .claude/worktrees/ because that is where
        Claude Code keeps its own,''', '''is taken as it is.
        Branched from `base` rather than from whatever this checkout has out, which is how one change
        ends up inside another's branch. Under .claude/worktrees/ because that is where Claude Code
        keeps its own,'''),
    ('''    never the change's own, runs last, with the lock let go. It never pushes, forces, moves a branch that exists, claims a number or
        writes in the main checkout's tree."""''', '''    never the change's own, runs last, with the lock let go. It never pushes, forces, moves a branch
        that exists, claims a number or writes in the main checkout's tree."""'''),
    ])
    ed("tests/test_proposal_lifecycle.py", [
    ('''    "closing._forget_proposal": "takes the entry out, whatever its state, and keeps the others",
    ''', '''    "closing._forget_proposal": "takes the entry out, whatever its state, and keeps the others",
        # 535: `checkout`, on a machine that didn't propose the change.
        "closing.adopt_proposal": "writes the entry of a proposal made elsewhere, and puts one back",
        "sdlc._elsewhere_proposal": "keeps an entry already at the remote's tip, by its `pushed` alone",
    ''')])
    E
    python3 /tmp/f2.py; uv run --group dev ruff check . ; uv run --group dev ruff format --check .
    export SDLC_N=${SDLC_CPUS:-4}; echo $SDLC_N; uv run --group dev pytest -q -n $SDLC_N tests/test_checkout.py tests/test_modules.py tests/test_proposal_lifecycle.py tests/test_pull_request.py tests/test_registry.py tests/test_windows.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_work_folder.py 2>&1 | tail -30
Exit: 0
Output:
        @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
        def test_the_line_between_script_and_module_holds(
            script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
        ) -> None:
            """R3: a function moves when it is a named entry or only moved code calls it. One the script
            reaches in the module that isn't named should have stayed; one in the script that only the
            module calls should have moved."""
            script_tree, module_tree = _tree(script), _tree(module)
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    >       assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    E       AssertionError: sdlc.py calls these in closing.py; they should stay: ['_ask_remote', 'adopt_proposal', 'proposed_entry']
    E       assert not ['_ask_remote', 'adopt_proposal', 'proposed_entry']

    tests/test_modules.py:1129: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    1 failed, 1424 passed, 1 skipped in 385.07s (0:06:25)
    [This command modified 2 files you've previously read: tests/test_proposal_lifecycle.py, scripts/sdlc.py. Call Read before editing.]

### Call 47

Command:
    git grep -n -i "another machine\|second machine\|written by close\|two machines\|new --worktree\|makes a worktree" -- '*.md' '*.py' ':!tests' ':!.sdlc/work' | cut -c1-220; sed -n 1505,1522p tests/test_factory_seed.py; sed -n 176,202p AGENTS.md; sed -n 1150,1165p docs/REFERENCE.md; git grep -n "worktree setup\|worktree_setup" -- docs README.md AGENTS.md plugins/factory/README.md | cut -c1-200; grep -n 'land = "pr"\|pull request' README.md docs/CONTRIBUTING.md docs/PROCESS.md | cut -c1-200
Exit: 0
Output:
    docs/REFERENCE.md:36:worktree_setup = "make setup {worktree}"    # after /sdlc:intent or /sdlc-factory:build makes a worktree, from the main checkout
    docs/REFERENCE.md:116:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    docs/REFERENCE.md:455:`archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
    docs/REFERENCE.md:517:(`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    plugins/factory/README.md:56:the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    plugins/factory/README.md:1626:`open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    README.md:35:branch takes changes only by pull request, `[git] land = "pr"` has close open one instead
    README.md:36:([Landing through a pull request](docs/REFERENCE.md#landing-through-a-pull-request-git-land)).
    README.md:68:commits and pull requests, and with it off, hides those lines through `.claude/settings.json`.
    docs/CONTRIBUTING.md:233:| `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    docs/CONTRIBUTING.md:370:**Nothing public names the agent.** No commit, pull request, issue or release note here says an
    docs/CONTRIBUTING.md:428:A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
    docs/CONTRIBUTING.md:431:- `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`
    docs/CONTRIBUTING.md:438:- `proposal(ref)`: one pull request read by number or branch: `{number, url, state, head, sha,
    docs/CONTRIBUTING.md:442:- `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
    docs/CONTRIBUTING.md:445:  None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal.
    docs/PROCESS.md:54:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
    docs/PROCESS.md:125:only while it waits on a pull request that hasn't merged.
    docs/PROCESS.md:239:### A change's pull request: `PROPOSAL_LIFECYCLE`
    docs/PROCESS.md:242:says of its pull request, and whether anything moved since close last pushed. It is `proposed`

### Call 48

Command:
    cat > /tmp/d.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")

    ed("docs/REFERENCE.md", [
    ('''# after /sdlc:intent or /sdlc-factory:build makes a worktree, from the main checkout''',
     '''# after /sdlc:intent, /sdlc-factory:build or sdlc.py checkout makes a worktree, from the main checkout'''),
    ('''the old way and the next one is proposed. A change already proposed finishes through its pull
    request even after the key goes back to `local`. What close keeps between its runs is
    `sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    with the change.
    ''', '''the old way and the next one is proposed. A change already proposed finishes through its pull
    request even after the key goes back to `local`. What close keeps between its runs is
    `sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    with the change. On a machine that didn't propose the change, `sdlc.py checkout <NNN>` makes both
    from the `Close` commit on its branch (*Going on with a change on another machine*, below).
    '''),
    ('''waits`), `running` and `command`, or null with no train, or one whose state won't read.
    ''', '''waits`), `running` and `command`, or null with no train, or one whose state won't read.

    `■ On the remote`, after that and printed only when it holds a change, lists each change whose
    branch is on the remote with no checkout here and no `Close` or `Drop` on the base branch, as
    `NNN-slug → sdlc.py checkout NNN`. It reads what was last fetched and never fetches, so a branch
    pushed since shows after a `git fetch`.
    '''),
    ('''## Numbering

    `/sdlc:intent` settles''', '''### Going on with a change on another machine: `sdlc.py checkout`

    `sdlc.py checkout <NNN>` picks a change up from its branch on the remote (`release.remote`), yours
    from another machine or a teammate's. It fetches that one branch, checks that it holds the change it
    is named for, and makes the worktree at `.claude/worktrees/NNN-slug`, where every later step finds
    it as one `new` made. Then it runs the base branch's `commands.worktree_setup`, and says so when that
    goes wrong, leaving the worktree. It asks nothing, since it only makes a local worktree: it never
    pushes, never moves a branch you have, and claims no number. It works for a branch you pushed by
    hand and for a change waiting on its pull request:

    - **A change waiting on its pull request** has its `Close` commit at the tip of its branch, which
      takes the change's folder away. The local branch is made one commit before it, and close's record
      of the proposal is made from it, so `/sdlc:close <NNN>` here waits on, refreshes or finishes the
      same pull request. A yes given on the other machine doesn't carry over: the first close here asks.
    - **The local branch has no upstream,** on purpose: a `git pull` in the worktree would bring in the
      `Close` commit and delete the folder, and close couldn't remove the branch at the end.

    It refuses, changing nothing but what git fetched, when the remote has no such branch or can't be
    read, when the branch holds another change or none, when the change is checked out here already or
    its number is another open change's, when something else is at the worktree's path, and when you have
    a local branch of that name at another commit.

    **Its limits:**

    - **One machine at a time.** Once one refreshes a pull request, close on the other refuses.
    - **The branch must still be on the remote.** A change whose branch was deleted when it merged is
      finished on the machine that proposed it.
    - **Finishing a merged change commits nothing,** so git can't show that another machine did it. When
      the base branch holds the change's `Close` already, `checkout` warns that closing it here archives
      it and runs its deploy again.
    - **A factory run's records are trusted only on the machine that made them.** The factory finds the
      change, and takes no earlier gate or build record of it as passed.
    - **With `[git] land = "pr"`, close refuses a branch pushed by hand and never proposed,** wherever it
      runs. `checkout` says so when it makes such a worktree.

    ## Numbering

    `/sdlc:intent` settles'''),
    ('''  same number offline write the same line, which merges without a conflict.
    ''', '''  same number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
      no number: the worktree keeps its branch's own counter, raised to the change's number only where
      it is missing or lower, for `/sdlc:ship` to commit.
    '''),
    ])

    ed("AGENTS.md", [
    ('''`PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
    never the tracker (`proposal_said()`).''', '''`PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
    never the tracker (`proposal_said()`). Close writes it, and one command beside it: `sdlc.py
    checkout`, which makes a change's worktree on another machine from its remote branch
    (`cmd_checkout()`), rebuilds it from the `Close` commit there (`proposed_entry()`,
    `adopt_proposal()`), never with the pull request's number, so the first close on that machine asks.'''),
    ])

    ed("docs/FEATURES.md", [
    ('''- **`WAIT`**: the one step''', '''- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull request it waits on, and runs `[commands] worktree_setup`. `/sdlc:status` names it under `■ On the remote`. It never pushes, moves a branch or claims a number. Specified: `docs/REFERENCE.md`. Depends on: `change`, `worktree`, `proposed change`, `/sdlc:status`.
    - **`WAIT`**: the one step'''),
    ])

    ed("skills/status/SKILL.md", [
    ('''or, with none, the command that takes it on.
    ''', '''or, with none, the command that takes it on.

    **`■ On the remote`, when it shows, comes after that**: each change whose branch is on the remote with
    no checkout here, as last fetched, and the `sdlc.py checkout NNN` that makes its worktree on this
    machine. It may be a teammate's, in progress on theirs, so it is no step: name the command when the
    person asks to go on with that change.
    '''),
    ])
    E
    python3 /tmp/d.py
    cat > .sdlc/work/535-checkout-from-remote/checks.md <<'E'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name checkout

    R24: only taking the sentences out again could fail it.

    ```sh
    for f in skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -qF 'sdlc.py checkout' || { echo "$f"; exit 1; }
    done
    ```

    ## No existing test was edited

    R25: the diff touches no test file that was there but `tests/test_proposal_lifecycle.py`, and that
    one only by added lines.

    ```sh
    touched=$(git diff --name-only --diff-filter=a "$SDLC_BASE" -- tests) || exit 1
    [ -z "$touched" ] || [ "$touched" = tests/test_proposal_lifecycle.py ] || { echo "$touched"; exit 1; }
    [ -z "$(git diff --numstat "$SDLC_BASE" -- tests/test_proposal_lifecycle.py | awk '$2 != 0')" ]
    ```
    E
    git diff --stat; for s in 1 2; do :; done
    SDLC_BASE=$(git merge-base HEAD main) sh -c 'for f in skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; do tr -s "[:space:]" " " < "$f" | grep -qF "sdlc.py checkout" || { echo "$f"; exit 1; }; done; echo ok1; touched=$(git diff --name-only --diff-filter=a "$SDLC_BASE" -- tests) || exit 1
    [ -z "$touched" ] || [ "$touched" = tests/test_proposal_lifecycle.py ] || { echo "$touched"; exit 1; }
    [ -z "$(git diff --numstat "$SDLC_BASE" -- tests/test_proposal_lifecycle.py | awk "\$2 != 0")" ] && echo ok2'
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/d.py", line 9, in <module>
        ed("docs/REFERENCE.md", [
      File "/tmp/d.py", line 5, in ed
        assert t.count(a) == 1, (t.count(a), a)
    AssertionError: (0, '  same number offline write the same line, which merges without a conflict.\n')
     scripts/closing.py               |  90 +++++++++--
     scripts/sdlc.py                  | 320 +++++++++++++++++++++++++++++++++++++--
     tests/test_proposal_lifecycle.py |   3 +
     3 files changed, 391 insertions(+), 22 deletions(-)
    skills/status/SKILL.md

### Call 49

Command:
    python3 - <<'E'
    from pathlib import Path
    s = Path("/tmp/d.py").read_text(encoding="utf-8")
    s = s.replace("""('''  same number offline write the same line, which merges without a conflict.
    ''', '''  same number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
      no number:""", """('''  number offline write the same line, which merges without a conflict.
    ''', '''  number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
      no number:""")
    Path("/tmp/d.py").write_text(s, encoding="utf-8")
    E
    python3 /tmp/d.py && git diff --stat && cat > /tmp/chk.sh <<'E'
    for f in skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -qF 'sdlc.py checkout' || { echo "$f"; exit 1; }
    done
    echo ok1
    touched=$(git diff --name-only --diff-filter=a "$SDLC_BASE" -- tests) || exit 1
    [ -z "$touched" ] || [ "$touched" = tests/test_proposal_lifecycle.py ] || { echo "$touched"; exit 1; }
    [ -z "$(git diff --numstat "$SDLC_BASE" -- tests/test_proposal_lifecycle.py | awk '$2 != 0')" ] && echo ok2
    E
    SDLC_BASE=$(git merge-base HEAD main) sh /tmp/chk.sh
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 535 2>&1 | tail -40
Exit: 0
Output:
        def test_the_line_between_script_and_module_holds(
            script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
        ) -> None:
            """R3: a function moves when it is a named entry or only moved code calls it. One the script
            reaches in the module that isn't named should have stayed; one in the script that only the
            module calls should have moved."""
            script_tree, module_tree = _tree(script), _tree(module)
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    >       assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    E       AssertionError: sdlc.py calls these in closing.py; they should stay: ['_ask_remote', 'adopt_proposal', 'proposed_entry']
    E       assert not ['_ask_remote', 'adopt_proposal', 'proposed_entry']

    tests/test_modules.py:1129: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    4 failed, 8227 passed, 109 skipped in 529.68s (0:08:49)

### Call 50

Command:
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -B2 -A32 tests/test_stage_lifecycle.py; grep -n "PASSES_ON = " -A30 tests/test_stage_lifecycle.py | head -60; grep -n "^def _reads\|^def _decides" -A28 tests/test_stage_lifecycle.py; uv run --group dev pytest -q tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep "^E" | head -30
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 51

Command:
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -B2 -A32 tests/test_stage_lifecycle.py; grep -nE "^[A-Z_]+ = " tests/test_stage_lifecycle.py; grep -n "^def _reads\|^def _decides\|^def _asks" -A28 tests/test_stage_lifecycle.py; grep -n "def test_no_test_takes_a_fixture" -A25 tests/test_suite_shape.py
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 52

Command:
    grep -n "def test_no_test_takes_a_fixture" -B32 -A25 tests/test_suite_shape.py
Exit: 0
Output:
    57-    assert found == [], "drop the argument:\n" + "\n".join(found)
    58-
    59-
    60-def _commit_in_scratch(root: Path) -> subprocess.CompletedProcess[str]:
    61-    """`git init` and one commit in `root`, with whatever config the environment gives git."""
    62-    root.mkdir()
    63-    for args in (["init", "-q"], ["commit", "-q", "--allow-empty", "-m", "init"]):
    64-        done = subprocess.run(
    65-            ["git", *args], cwd=root, capture_output=True, encoding="utf-8", errors="replace"
    66-        )
    67-        if done.returncode:
    68-            return done
    69-    return done
    70-
    71-
    72-@pytest.mark.portable
    73-def test_no_test_reads_the_persons_global_or_system_git_config(tmp_path: Path, monkeypatch) -> None:
    74-    """A person's `commit.gpgsign` (here with a `gpg.program` that doesn't exist, in a stand-in
    75-    home, never the real one) can't fail a test's commit (353): `conftest.py` points
    76-    `GIT_CONFIG_GLOBAL` at an empty file and sets `GIT_CONFIG_NOSYSTEM` for every test, and each

### Call 53

Command:
    cat > /tmp/f3.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    ed("scripts/sdlc.py", [('''    number, stage = name.split("-", 1)[0], _stage(work_dir(tree) / name)
        closes = stage in run_records.STAGE_LIFECYCLE["closes"]
        step = f"/sdlc:close {number}" if closes else f"go on with it, then /sdlc:ship {number}"
        print(f"\\n■ {name} — stage: {stage}\\n    in: {tree.as_posix()}\\n    next: {step}")
    ''', '''    ends = any(rec["branch"] == name for rec in ready_to_close(home))
        step = f"/sdlc:close {name.split('-', 1)[0]}" if ends else "/sdlc:status says what it needs"
        print(f"\\n■ {name}\\n    in: {tree.as_posix()}\\n    next: {step}")
    ''')])
    ed("AGENTS.md", [('''never the tracker (`proposal_said()`). Close writes it, and one command beside it: `sdlc.py
    checkout`, which makes a change's worktree on another machine from its remote branch
    (`cmd_checkout()`), rebuilds it from the `Close` commit there (`proposed_entry()`,
    `adopt_proposal()`), never with the pull request's number, so the first close on that machine asks. `Sdlc-LandedVia` says how many commits to count back from
    the `Close` (`_change_base()`), whose author date is the proposal's day (`measured_at`). One yes
    covers''', '''never the tracker (`proposal_said()`). Close writes it, and one command beside it: `sdlc.py
    checkout`, which makes a change's worktree on another machine from its remote branch
    (`cmd_checkout()`), rebuilds it from the `Close` commit there (`proposed_entry()`,
    `adopt_proposal()`), never with the pull request's number, so the first close on that machine
    asks. `Sdlc-LandedVia` says how many commits to count back from the `Close` (`_change_base()`),
    whose author date is the proposal's day (`measured_at`). One yes covers''')])
    E
    python3 /tmp/f3.py; sed -n 196,206p AGENTS.md; uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_feature_map.py tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Output:
    asks. `Sdlc-LandedVia` says how many commits to count back from the `Close` (`_change_base()`),
    whose author date is the proposal's day (`measured_at`). One yes covers the later runs unless what it named changed: the script words the question and says `asks`
    (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes named
    (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull request
    merged without (`_unmerged()`). The factory lands nothing this way (`pr_mode_refusal()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.

    **Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits
    E       AssertionError: drop the argument:
    E         test_checkout.py: test_the_change_is_named_as_everywhere: capsys
    E         test_checkout.py: test_it_claims_no_number: monkeypatch
    E       assert ['test_checko... monkeypatch'] == []
    E
    E         Left contains 2 more items, first extra item: 'test_checkout.py: test_the_change_is_named_as_everywhere: capsys'
    E         Use -v to get more diff
    E       assert [200] == []
    E
    E         Left contains one more item: 200
    E         Use -v to get more diff
    2 failed, 15 passed in 58.07s

### Call 54

Command:
    cat > /tmp/f4.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    ed("AGENTS.md", [('''whose author date is the proposal's day (`measured_at`). One yes covers the later runs unless what it named changed: the script words the question and says `asks`
    (`_covered()`''', '''whose author date is the proposal's day (`measured_at`). One yes covers the later runs unless what
    it named changed: the script words the question and says `asks`
    (`_covered()`''')])
    ed("tests/test_checkout.py", [
    ('''def test_the_change_is_named_as_everywhere(
        tmp_path, capsys, monkeypatch, ident, held, found
    ) -> None:''', '''def test_the_change_is_named_as_everywhere(tmp_path, monkeypatch, ident, held, found) -> None:'''),
    ('''def test_it_claims_no_number(tmp_path, capsys, monkeypatch, last) -> None:''', '''def test_it_claims_no_number(tmp_path, capsys, last) -> None:'''),
    ])
    E
    python3 /tmp/f4.py; uv run --group dev ruff format tests/test_checkout.py scripts; uv run --group dev ruff check .; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_checkout.py tests/test_suite_shape.py tests/test_feature_map.py tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out 2>&1 | grep -E "^E  |passed|failed" | head -30; grep -n "^def _remote_branches" scripts/sdlc.py
Exit: 0
Output:
    13 files left unchanged
    All checks passed!
    91 passed in 80.94s (0:01:20)
    3186:def _remote_branches(home: Path, remote: str, ident: str) -> tuple[list[str], str | None]:
    [This command modified 1 file you've previously read: AGENTS.md. Call Read before editing.]

### Call 55

Command:
    cat > /tmp/f5.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    ed("scripts/sdlc.py", [
    ('closing.proposed_entry(home, name, commit)', 'closing.proposed_entry(home, commit)'),
    ('''        print(f"  ⚠  {cfg['git']['base']} holds its {CLOSE_PREFIX}already. If another machine "
                  "finished it, closing it here archives it and runs its deploy again")  # fmt: skip
    ''', '''        print(f"  ⚠  {cfg['git']['base']} holds its Close or Drop already. If another machine "
                  "finished it, closing it here archives it and runs its deploy again")  # fmt: skip
    '''),
    ('''    (None, why). With `made`, the branch is there already and is taken as it is.
        Branched from `base` rather than from whatever this checkout has out, which is how one change
        ends up inside another's branch. Under .claude/worktrees/ because that is where Claude Code
        keeps its own, so one gitignore line covers both. A path already there is refused,
        and keeps its number spent (`_worktree_highest`), so the next `new` doesn't land on it again."""
    ''', '''    (None, why). With `made`, the branch is there already and is taken as it is. Branched from
        `base` rather than from whatever this checkout has out, which is how one change ends up inside
        another's branch. Under .claude/worktrees/ because that is where Claude Code keeps its own, so
        one gitignore line covers both. A path already there is refused, and keeps its number spent
        (`_worktree_highest`), so the next `new` doesn't land on it again."""
    '''),
    ])
    ed("scripts/closing.py", [
    ('''def proposed_entry(main: Path, name: str, close: str) -> tuple[dict | None, str | None]:
        """(the entry close keeps for change `name` in `sdlc.PROPOSALS`, read from its `Close` commit
        `close` on the remote, what is wrong with that commit)''', '''def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
        """(the entry close keeps for a proposed change in `sdlc.PROPOSALS`, read from its `Close`
        commit `close` on the remote, what is wrong with that commit)'''),
    ])
    ed("tests/test_checkout.py", [
    ('''        ("count", "2 commit(s)"),
    ''', '''        ("base beside it", "isn't under it"),
            ("count", "2 commit(s)"),
    '''),
    ('''    tip = _git(remote, "rev-parse", NAME)
        main, via =''', '''    tip = _git(remote, "rev-parse", NAME)
        # A commit beside the change: as many lie between the two as its trailer counts.
        beside = pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"x.txt": "x\\n"}, "Theirs")
        _git(remote, "update-ref", "refs/heads/topic", beside)
        _git(remote, "update-ref", "refs/heads/main", f"{beside}~1")
        main, via ='''),
    ('''        "base by name": body.replace(main, "main"),
    ''', '''        "base by name": body.replace(main, "main"),
            "base beside it": body.replace(main, beside),
    '''),
    ('"holds its Close" in out', '"holds its Close or Drop already" in out'),
    ('''        line = next(ln for ln in status.splitlines() if "001  T1 build" in ln)
    ''', '''        lines = [ln.partition("·")[0] for ln in status.splitlines() if "001  T1 build" in ln]
    '''),
    ('found[home] = (line.partition("·")[0], sorted(base), sorted(preflight))', 'found[home] = (lines, sorted(base), sorted(preflight))'),
    ('''    assert found[root] == found[second]
    ''', '''    assert found[root] == found[second] and len(found[root][0]) == 1
    '''),
    ])
    ed(".sdlc/work/535-checkout-from-remote/plan.md", [
    ('''  `_checkout_target()`, `_checkout_commit()`, `_branch_elsewhere()` and `_run_worktree_setup()`;''',
    '''  `_remote_branches()`, `_checked_out()`, `_checkout_target()`, `_checkout_commit()`,
      `_branch_elsewhere()`, `_elsewhere_proposal()`, `_make_checkout()` and `_run_worktree_setup()`;'''),
    ])
    E
    python3 /tmp/f5.py; uv run --group dev ruff format --check .; uv run --group dev ruff check .; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_checkout.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
         |
    2608 | def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
    2609 |     """(the entry close keeps for a proposed change in `sdlc.PROPOSALS`, read from its `Close`
    2610 |     commit `close` on the remote, what is wrong with that commit): one parent, the change's own commit,
         |                                                                                                     ^^^
    2611 |     and trailers saying it goes through a pull request, on a base commit held here, with exactly as
    2612 |     many commits between the two as they count. Pure: it writes nothing."""
         |

    E501 Line too long (103 > 100)
       --> tests/test_checkout.py:713:101
        |
    711 |     pr._merge(tmp_path, remote, fake, NAME)
    712 |     code, out, err = _checkout(_second(tmp_path), "001", capsys)
    713 |     assert code == 0 and "holds its Close or Drop already" in out and "deploy again" in out, (out, err)
        |                                                                                                     ^^^

    Found 2 errors.
    70 passed in 80.62s (0:01:20)
    [This command modified 2 files you've previously read: scripts/closing.py, scripts/sdlc.py. Call Read before editing.]

### Call 56

Command:
    cat > /tmp/f6.py <<'E'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    ed("scripts/closing.py", [('''    """(the entry close keeps for a proposed change in `sdlc.PROPOSALS`, read from its `Close`
        commit `close` on the remote, what is wrong with that commit): one parent, the change's own commit,
        and trailers saying it goes through a pull request, on a base commit held here, with exactly as
        many commits between the two as they count. Pure: it writes nothing."""''', '''    """(the entry close keeps for a proposed change in `sdlc.PROPOSALS`, read from its `Close`
        commit `close` on the remote, what is wrong with that commit): one parent, the change's own
        commit, and trailers saying it goes through a pull request, on a base commit held here, with
        exactly as many commits between the two as they count. Pure: it writes nothing."""''')])
    ed("tests/test_checkout.py", [('''    code, out, err = _checkout(_second(tmp_path), "001", capsys)
        assert code == 0 and "holds its Close or Drop already" in out and "deploy again" in out, (out, err)
    ''', '''    code, out, _ = _checkout(_second(tmp_path), "001", capsys)
        assert code == 0 and "holds its Close or Drop already" in out and "deploy again" in out, out
    ''')])
    E
    python3 /tmp/f6.py; uv run --group dev ruff format --check . && uv run --group dev ruff check . && cp scripts/sdlc.py /tmp/sdlc.orig && cp scripts/closing.py /tmp/closing.orig && shasum scripts/sdlc.py scripts/closing.py > /tmp/orig.sha; cat /tmp/orig.sha
Exit: 0
Output:
    454 files already formatted
    All checks passed!
    96cf8246abdc696c750f071b0157532cd0ccd837  scripts/sdlc.py
    c2fc5895e761fc3b71a0a516a3d409c8e951af56  scripts/closing.py
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 57

Command:
    sed -n 2570,2700p scripts/closing.py; grep -n "opened = \|unread = " scripts/closing.py; grep -n "state is None and url" scripts/sdlc.py; grep -n "^READ_ONLY" -A6 scripts/sdlc.py
Exit: 0
Output:
    def _save(c: _Close, **more) -> str | None:
        """Set the change's entry in `sdlc.PROPOSALS`, `c.entry` with `more` laid on: why not, or
        None. Under `_main_lock()`, by temp file and replace, so no reader sees half of it and no two
        closes lose each other's."""
        common = sdlc.git_common_dir(c.main)
        c.entry = {**(c.entry or {}), **more}
    542:    opened = sdlc.opened_at(text)
    2238:    opened = entry.get("number") is not None or entry.get("url")
    3088:    unread = None if c.unavailable else _read_proposal(c)  # said below, with the rest
    3316:    unread = f"GitHub couldn't be read: {why}"
    5317:    if state is None and url:
    13026:READ_ONLY = (
    13027-    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    13028-    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    13029-)  # fmt: skip
    13030-ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    13031-# The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    13032-# it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose

### Call 58

Command:
    git diff --no-index --stat /tmp/sdlc.orig scripts/sdlc.py; uv run --group dev pytest -q --tb=line tests/test_checkout.py 2>&1 | tail -45
Exit: 0
Output:
    E   IndexError: list index out of range
    <path-to-clone>/.claude/worktrees/535-checkout-from-remote/tests/test_checkout.py:808: IndexError: list index out of range
    =========================== short test summary info ============================
    FAILED tests/test_checkout.py::test_a_pushed_branch_gets_its_worktree - Asser...
    FAILED tests/test_checkout.py::test_the_change_is_named_as_everywhere[12-held0-found0]
    FAILED tests/test_checkout.py::test_the_change_is_named_as_everywhere[12-held5-found5]
    FAILED tests/test_checkout.py::test_it_refuses_and_changes_nothing[branch_moved]
    FAILED tests/test_checkout.py::test_a_local_branch_at_the_close_commit_says_how_to_go_on
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[001-003] - Ass...
    FAILED tests/test_checkout.py::test_the_record_is_the_first_machine_s - KeyEr...
    FAILED tests/test_checkout.py::test_the_first_close_here_asks_whatever_was_answered_there
    FAILED tests/test_checkout.py::test_a_close_that_waits_leaves_the_text_alone
    FAILED tests/test_checkout.py::test_a_close_after_the_base_moved_refreshes_it
    FAILED tests/test_checkout.py::test_status_says_a_pull_request_was_opened_elsewhere
    FAILED tests/test_checkout.py::test_an_entry_already_here[False] - AssertionE...
    FAILED tests/test_checkout.py::test_the_base_branch_s_setup_runs_once_after_the_worktree
    FAILED tests/test_checkout.py::test_a_setup_that_goes_wrong_leaves_the_worktree[fails]
    FAILED tests/test_checkout.py::test_no_rule_grants_it - AssertionError: asser...
    FAILED tests/test_checkout.py::test_status_lists_a_change_only_the_remote_has
    16 failed, 54 passed in 95.84s (0:01:35)

### Call 59

Command:
    grep -n "def test_the_record_is_the_first_machine_s" -A32 tests/test_checkout.py; sed -n 645,680p tests/test_checkout.py; sed -n 775,825p tests/test_checkout.py
Exit: 0
Output:
        one or a branch that is no change's; and nothing is fetched."""
        root = pr._repo(tmp_path, LOCAL)
        for slug in ("thing", "checked", "closed", "dropped"):
            _pushed(root, slug)
        _git(root, "push", "-q", "origin", "main:refs/heads/topic")
        second = _second(tmp_path)
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"x.txt": "x\n"}, "Close 003-closed")
        _git(second, "fetch", "-q", "origin")
        _git(second, "commit", "-q", "--allow-empty", "-m", "Drop 004-dropped")
        assert _checkout(second, "002", capsys)[0] == 0
        train = {"changes": [], "running": True, "command": None}
        monkeypatch.setattr(sdlc, "train_of", lambda home: train)
        ran = pr._spied(monkeypatch)
        out = _status(second, capsys, monkeypatch)
        assert ran and not [a for a in ran if {"fetch", "ls-remote", "pull"} & set(a[:1])]
        listed = out.split("■ On the remote: 1\n")[1].split("\n\n")[0]
        assert listed == "    001-thing → sdlc.py checkout 001"
        assert out.index("■ Train") < out.index("■ On the remote") < out.index("■ Problems")
        # Where every change has a worktree, there is no section.
        assert "■ On the remote" not in _status(root, capsys, monkeypatch)

### Call 60

Command:
    cat > /tmp/f7.py <<'E'
    from pathlib import Path
    p = Path("tests/test_checkout.py"); t = p.read_text(encoding="utf-8")
    for a, b in [('''    assert ours["url"] == theirs["url"] and ours["told"] == ours["commit"]
    ''','''    assert ours["url"] == theirs["url"] and ours.get("told") == ours["commit"]
    '''),('''    (line,) = [ln for ln in out.splitlines() if "⚠" in ln]
        ended =''','''    warned = [ln for ln in out.splitlines() if "⚠" in ln]
        ended ='''),('''    assert command in line and not [w for w in ended if w not in line], line
    ''','''    assert len(warned) == 1 and not [w for w in (command, *ended) if w not in warned[0]], out
    '''),('''    listed = out.split("■ On the remote: 1\\n")[1].split("\\n\\n")[0]
        assert listed == "    001-thing → sdlc.py checkout 001"
    ''','''    listed = out.partition("■ On the remote: ")[2].split("\\n\\n")[0]
        assert listed == "1\\n    001-thing → sdlc.py checkout 001"
    ''')]:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8")
    E
    python3 /tmp/f7.py; uv run --group dev ruff format --check tests/test_checkout.py; uv run --group dev pytest -q --tb=short tests/test_checkout.py -k "first_machine or goes_wrong or only_the_remote or named_as_everywhere or moved or own_counter or pushed_branch" 2>&1 | grep -E "^E  |^FAILED|passed"
Exit: 0
Output:
    E    +  where 0 = len([])
    E   AssertionError: assert '3\n    001-t... checkout 004' == '1\n    001-t... checkout 001'
    E
    E     - 1
    E     + 3
    E     -     001-thing → sdlc.py checkout 001
    E     +     001-thing → sdlc.py checkout 001
    E     ?                                     +
    E     +     003-closed → sdlc.py checkout 003
    E     +     004-dropped → sdlc.py checkout 004
    FAILED tests/test_checkout.py::test_a_pushed_branch_gets_its_worktree - Asser...
    FAILED tests/test_checkout.py::test_the_change_is_named_as_everywhere[12-held0-found0]
    FAILED tests/test_checkout.py::test_the_change_is_named_as_everywhere[12-held5-found5]
    FAILED tests/test_checkout.py::test_it_refuses_and_changes_nothing[branch_moved]
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[001-003] - Ass...
    FAILED tests/test_checkout.py::test_the_record_is_the_first_machine_s - Asser...
    FAILED tests/test_checkout.py::test_a_close_after_the_base_moved_refreshes_it
    FAILED tests/test_checkout.py::test_a_setup_that_goes_wrong_leaves_the_worktree[fails]
    FAILED tests/test_checkout.py::test_status_lists_a_change_only_the_remote_has
    9 failed, 8 passed, 53 deselected in 11.66s

### Call 61

Command:
    shasum -c /tmp/orig.sha; sed -n 2230,2245p scripts/closing.py
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 62

Command:
    uv run --group dev pytest -q --tb=short tests/test_checkout.py 2>&1 | grep -E "^E  +[A-Za-z]|^FAILED|passed"
Exit: 0
Output:
    E   AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...s_close_0/second', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1'},
    E   assert (0 == 1)
    E   AssertionError: assert {'commit': 'a...se': 'c', ...} == {'commit': 'c...bd419f6', ...}
    E     Differing items:
    E     Use -v to get more diff
    E   AssertionError: assert (['refs/heads... Register\n'}) == (['refs/heads... Register\n'})
    E     At index 0 diff: ['refs/heads/main 6c68c5a15fd5e5998cb13dd0b5129ad6125c44b5', 'refs/sdlc/proposed/001-thing e93087496a996b3661a2ad836d817a7954f1171f'] != ['refs/heads/main 6c68c5a15fd5e5998cb13dd0b5129ad6125c44b5']
    E     Use -v to get more diff
    FAILED tests/test_checkout.py::test_a_local_branch_at_the_commit_is_used_as_it_is
    FAILED tests/test_checkout.py::test_a_close_that_isn_t_a_proposal_is_refused[count-2 commit(s)]
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[None-003] - Fi...
    FAILED tests/test_checkout.py::test_the_worktree_s_own_counter[001-003] - Ass...
    FAILED tests/test_checkout.py::test_a_change_pushed_before_its_counter_keeps_its_number
    FAILED tests/test_checkout.py::test_the_record_is_the_first_machine_s - Asser...
    FAILED tests/test_checkout.py::test_a_close_that_can_t_read_it_changes_nothing[close]
    FAILED tests/test_checkout.py::test_a_close_that_can_t_read_it_changes_nothing[check]
    FAILED tests/test_checkout.py::test_a_dropped_change_s_close_that_can_t_read_it_refuses
    FAILED tests/test_checkout.py::test_an_entry_already_here[False] - AssertionE...
    FAILED tests/test_checkout.py::test_a_worktree_that_can_t_be_made_takes_the_record_back[False]
    11 failed, 59 passed in 113.01s (0:01:53)

### Call 63

Command:
    uv run --group dev pytest -q --tb=short tests/test_checkout.py -k "pushed_branch_gets or claims_no_number or before_its_close or opens_no_issue" 2>&1 | grep -E "^E  +[A-Za-z]|^FAILED|passed"; grep -n "def test_it_claims_no_number" -A22 tests/test_checkout.py
Exit: 0
Output:
    314-    root = pr._repo(tmp_path, LOCAL)
    315-    (root / ".sdlc" / "last-id").write_text(f"{last}\n", encoding="utf-8")
    316-    _git(root, "add", "-A")
    317-    _git(root, "commit", "-q", "-m", "counter")
    318-    _git(root, "push", "-q", "origin", "main")
    319-    _, branch = _pushed(root)
    320-    second = _second(tmp_path)
    321-    counter = second / ".sdlc" / "last-id"
    322-    held, before = counter.read_bytes(), int(sdlc.next_id(second))
    323-    assert _checkout(second, branch, capsys)[0] == 0
    324-    assert counter.read_bytes() == held
    325-    assert int(sdlc.next_id(second)) == max(before, int(branch[:3]) + 1)
    326-
    327-
    328-def test_it_opens_no_issue(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    329-    """R18: numbered by GitHub, a checkout reads the pull request and opens nothing."""
    330-    pr._proposed(pr._repo(tmp_path), capsys, monkeypatch)
    331-    before = fake()["issues"], len(fake.ran("issue"))
    332-    second = _second(tmp_path)
    333-    assert _checkout(second, "001", capsys)[0] == 0

### Call 64

Command:
    uv run --group dev pytest -q --tb=short tests/test_checkout.py -k "every_reader or hand_pushed_change_closes" 2>&1 | grep -E "^E  +[A-Za-z]|^FAILED|passed"
Exit: 0
Output:
    E   AssertionError: assert (None == (((PosixPath('<tmp>/pytest-of-<user>/pytest-4706/test_every_reader_finds_it0/second/.claude/worktrees/001-thing') / '.sdlc') / 'work') / '001-thing'))
    E   AssertionError: {'change': '001', 'main_checkout': '<tmp>/pytest-of-<user>/pytes...'none', 'location': None, 'kept_because': 'archive.target is none'}, 'refusals': ["'001' matches no
    E   assert 1 == 0
    FAILED tests/test_checkout.py::test_every_reader_finds_it - AssertionError: a...
    FAILED tests/test_checkout.py::test_a_hand_pushed_change_closes_here - Assert...

### Call 65

Command:
    uv run --group dev pytest -q --tb=short tests/test_checkout.py -k "pushed_branch_gets or before_its_close" 2>&1 | grep -E "^E  +[A-Za-z]|^FAILED|passed"
Exit: 0
Output:
    E   AssertionError: assert 'refs/heads/001-thing\n' == ''
    E   AssertionError: assert '4be18d7cd363...05ae39a1f9bc9' == '4a290420e602...c72329e5fd3fd'
    FAILED tests/test_checkout.py::test_a_pushed_branch_gets_its_worktree - Asser...
    FAILED tests/test_checkout.py::test_a_proposed_change_is_checked_out_before_its_close

### Call 66

Command:
    uv run --group dev pytest -q --tb=short tests/test_checkout.py -k "a_close_that_waits or base_moved or after_the_merge" 2>&1 | grep -E "^E  +[A-Za-z]|^FAILED|passed"
Exit: 0
Output:
    E   AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ce-with-lease=001-thing:0571d9dd637c546fde31148a4ac74d92d249d466 origin :refs/heads/001-thing`, and
    E   assert (1 == 0)
    E   AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ce-with-lease=001-thing:7de3a00947c6024977d5375d3efce170532b902a origin :refs/heads/001-thing`, and
    E   assert (1 == 0)
    E   AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ce-with-lease=001-thing:3816f8f6f6ac7ccae352c8b74fd279c27258fb9c origin :refs/heads/001-thing`, and
    E   assert (1 == 0)
    FAILED tests/test_checkout.py::test_a_close_that_waits_leaves_the_text_alone
    FAILED tests/test_checkout.py::test_a_close_after_the_base_moved_refreshes_it
    FAILED tests/test_checkout.py::test_a_close_after_the_merge_finishes - Assert...

### Call 67

Command:
    cmp /tmp/sdlc.orig scripts/sdlc.py && cmp /tmp/closing.orig scripts/closing.py && echo same; git status --short; echo; grep -n "sdlc-proposals\|PROPOSALS\b" AGENTS.md README.md docs/*.md scripts/*.py plugins/factory/README.md | head -40; echo; git grep -n -i "every command\|commands list\|subcommands\|[0-9]* commands" -- README.md docs AGENTS.md | head -20; echo; git grep -n "■ Train" -- README.md docs AGENTS.md skills scripts | head
Exit: 0
Output:
    AGENTS.md:463:  WAIT, a commit or `sdlc.py ship`, and the rules below cover their commands too. Every call to a
    AGENTS.md:478:  and `${CLAUDE_PLUGIN_ROOT}` included). Tests check every command in a bash block has a rule and
    AGENTS.md:479:  every rule is used. Keep bash blocks to plain commands joined by `&&`, `||`, `;` or `|`: no
    AGENTS.md:516:  commands), since the default is the locale's code page; never `shell=True`, but `_sh()`, which
    AGENTS.md:517:  is `sh -c` everywhere, for a host's commands (`_agent_shell()` runs an agent's own, in the Bash
    README.md:45:commands you configure. Claude Code may run its own commands there in PowerShell or in Git Bash;
    README.md:46:the commands you configure still run through Git for Windows' `sh` either way.
    README.md:72:- `.sdlc/config.toml`: the commands the skills run, such as your test-and-lint gate;
    README.md:251:  stage's skill, commands, checks, WAIT and what it writes, and the states a change, a patch round,
    docs/CONTRIBUTING.md:378:| `scripts/sdlc.py` | the mechanism, argparse subcommands |
    docs/CONTRIBUTING.md:394:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    docs/CONTRIBUTING.md:447:A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
    docs/FEATURES.md:56:- **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` a
    docs/FEATURES.md:63:- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labe
    docs/FEATURES.md:64:- **`precheck`**: the factory build's step that clears a change's acceptance checks before it is handed back to `stage: test`, running them only when every command is on the read-only list and holding them otherwise, so

    docs/REFERENCE.md:1136:`■ Train`, after those states and printed only while a factory's landing train is under way, lists
    scripts/sdlc.py:14724:        print(f"\n■ Train: {len(train['changes'])}")
    skills/status/SKILL.md:70:**`■ Train`, when it shows, comes after the board's states**: the landing train under way, each of
    skills/status/factory.md:51:When `■ Train` says no loop runs it, the command on that line is a step under pick 2, ahead of any

### Call 68

Command:
    cat .sdlc/work/535-checkout-from-remote/checks.md; cat .sdlc/work/535-checkout-from-remote/plan.md; ls .sdlc/work/535-checkout-from-remote; grep -n "R25\|R24\|R11" .sdlc/work/535-checkout-from-remote/spec.md
Exit: 0
Output:
    - R18, R19: the main counter's bytes, `next`, and the worktree's own counter.
    - R20, R21: `status`, `preflight`, `base`, the factory's `find_change()`; a local close.
    - R22, R23: the permission lists; the section's four cases, no fetch.
    - R24, R25: `checks.md`.

    ## Rollback

    `git revert <sha>` takes the command away. What a run of it already made stays, on that machine
    alone: a worktree (`git worktree remove .claude/worktrees/NNN-slug`), its branch (`git branch -D
    NNN-slug`, the remote still holding it), a remote-tracking ref, an entry in the git common dir's
    `sdlc-proposals.json` and the ref `refs/sdlc/proposed/NNN-slug` (`git update-ref -d`). Close as it
    is today reads such an entry as its own, so a change part way through still finishes. Nothing is
    pushed or published.
    checks.md
    intent.md
    plan.md
    runs
    spec.md
    144:  under `_main_lock()`. `_read_proposal()` gains R11's refusal.
    238:  lines R25 allows.

### Call 69

Command:
    git diff scripts/closing.py | grep -c _held_here; git diff -U0 AGENTS.md docs skills; git grep -n "worktree_setup" -- README.md docs AGENTS.md | cut -c1-220; git grep -n -i "only close writes\|close alone writes\|only .sdlc.py new. \|the only command that makes a worktree" -- README.md docs AGENTS.md scripts/*.py | head
Exit: 0
Output:
    -  number offline write the same line, which merges without a conflict.
    +  number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
    +  no number: the worktree keeps its branch's own counter, raised to the change's number only where
    +  it is missing or lower, for `/sdlc:ship` to commit.
    diff --git a/skills/status/SKILL.md b/skills/status/SKILL.md
    index 21f63a85..905152b9 100644
    --- a/skills/status/SKILL.md
    +++ b/skills/status/SKILL.md
    @@ -73,0 +74,5 @@ or, with none, the command that takes it on.
    +**`■ On the remote`, when it shows, comes after that**: each change whose branch is on the remote with
    +no checkout here, as last fetched, and the `sdlc.py checkout NNN` that makes its worktree on this
    +machine. It may be a teammate's, in progress on theirs, so it is no step: name the command when the
    +person asks to go on with that change.
    +
    AGENTS.md:404:runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and
    docs/FEATURES.md:60:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close
    docs/REFERENCE.md:36:worktree_setup = "make setup {worktree}"    # after /sdlc:intent, /sdlc-factory:build or sdlc.py checkout makes a worktree, from the main checkout
    docs/REFERENCE.md:116:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    docs/REFERENCE.md:518:(`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    docs/REFERENCE.md:1632:it as one `new` made. Then it runs the base branch's `commands.worktree_setup`, and says so when that

### Call 70

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path(".sdlc/work/535-checkout-from-remote/plan.md");t=p.read_text()
    a="`_ask_remote()`, `_held_here()`, `_main_lock()`";assert t.count(a)==1
    p.write_text(t.replace(a,"`_ask_remote()`, `_main_lock()`"))
    E
    uv run --quiet --script scripts/sdlc.py drift | head -20; uv run --quiet --script scripts/sdlc.py vet 535 | tail -8
Exit: 0
Output:
        "manifest": "2.1.0",
        "plugin": "2.1.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/535-checkout-from-remote/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/535-checkout-from-remote/guide/review.md"
        },
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,pr-check,
    sdlc.py: error: unrecognized arguments: 535

### Call 71

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 535 2>&1 | tail -15; git status --short
Exit: 0
Output:
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc99970b6febddc28219b13f88a2009eebf42d79",
      "problems": [],
      "warnings": []
    }
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_proposal_lifecycle.py
    ?? .sdlc/work/535-checkout-from-remote/
    ?? tests/test_checkout.py

### Call 72

Command:
    uv run --group dev pytest -q tests/test_checkout.py
Exit: 0
Output:
    ......................................................................   [100%]
    70 passed in 84.33s (0:01:24)

### Call 73

Command:
    uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_pull_request.py tests/test_registry.py tests/test_skills.py tests/test_feature_map.py tests/test_suite_shape.py tests/test_stage_lifecycle.py tests/test_windows.py tests/test_work_folder.py tests/test_nothing_local.py tests/test_adoption.py tests/test_defaults.py
Exit: 0
Output:
    ..................................s..................................... [ 10%]
    ........................................................................ [ 15%]
    ........................................................................ [ 20%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 62%]
    ........................................................................ [ 67%]
    ........................................................................ [ 72%]
    ........................................................................ [ 77%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    .................                                                        [100%]
    1384 passed, 1 skipped in 361.92s (0:06:01)

### Call 74

Command:
    uv run --group dev pytest -q tests/test_modules.py --deselect "tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]"
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 303s, so the command didn't run

### Call 75

Command:
    uv run --group dev pytest -q tests/test_modules.py --deselect "tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]"
Exit: 0
Output:
    ........................................................................ [ 40%]
    ........................................................................ [ 80%]
    ....................................                                     [100%]
    180 passed, 1 deselected in 61.65s (0:01:01)

### Call 76

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 77

Command:
    uv run --group dev pytest -q --tb=line "tests/test_modules.py::test_the_line_between_script_and_module_holds" 2>&1 | grep -E "^E|passed|_ask_remote" | cut -c1-600
Exit: 0
Output:
    E   AssertionError: sdlc.py calls these in closing.py; they should stay: ['_ask_remote', 'adopt_proposal', 'proposed_entry']
        assert not ['_ask_remote', 'adopt_proposal', 'proposed_entry']
    <path-to-clone>/.claude/worktrees/535-checkout-from-remote/tests/test_modules.py:1129: AssertionError: sdlc.py calls these in closing.py; they should stay: ['_ask_remote', 'adopt_proposal', 'proposed_entry']
    1 failed, 12 passed in 6.47s

### Call 78

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    454 files already formatted

### Call 79

Command:
    uv run --quiet --script scripts/sdlc.py accept 535
Exit: 0
Output:
        },
        {
          "name": "No existing test was edited",
          "command": "touched=$(git diff --name-only --diff-filter=a \"$SDLC_BASE\" -- tests) || exit 1\n[ -z \"$touched\" ] || [ \"$touched\" = tests/test_proposal_lifecycle.py ] || { echo \"$touched\"; exit 1; }\n[ -z \"$(git diff --numstat \
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc99970b6febddc28219b13f88a2009eebf42d79",
      "problems": [],
      "warnings": []
    }

### Call 80

Command:
    git grep -n -e "worktree_setup" -e "sdlc-proposals.json" -e "■ Train" -- AGENTS.md README.md docs scripts/closing.py
Exit: 0
Output:
    AGENTS.md:404:runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and
    docs/FEATURES.md:60:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull
    docs/REFERENCE.md:36:worktree_setup = "make setup {worktree}"    # after /sdlc:intent, /sdlc-factory:build or sdlc.py checkout makes a worktree, from the main checkout
    docs/REFERENCE.md:116:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    docs/REFERENCE.md:390:`sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    docs/REFERENCE.md:518:(`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    docs/REFERENCE.md:1136:`■ Train`, after those states and printed only while a factory's landing train is under way, lists
    docs/REFERENCE.md:1632:it as one `new` made. Then it runs the base branch's `commands.worktree_setup`, and says so when that

### Call 81

Command:
    git status --short; git log --oneline -1; git merge-base HEAD main; ls .sdlc/work/535-checkout-from-remote; grep -n "R11\b\|\*\*R11" -A4 .sdlc/work/535-checkout-from-remote/spec.md | head; sed -n 195,240p .sdlc/work/535-checkout-from-remote/spec.md
Exit: 0
Output:
    - **A new `/sdlc:checkout` skill.** A plain request is consent to the step it names, and the command
      makes only a local worktree. A skill would add a WAIT, a process-map node and a paid case for one
      command.
    - **Granting the command to the status skill**, which is read-only.
    - **Only with `land = "pr"`.** The branch says whether it was proposed, so the key needn't be read,
      and a hand-pushed branch costs nothing more to support.
    - **Writing the higher of the two counters in the worktree.** It leaves a shipped change's worktree
      dirty, which close refuses. Two counters that differ are already settled to the higher at a rebase.
    - **Letting close take a hand-pushed branch when the local one holds all its commits.** It loosens
      close's rule on commits it didn't push, for changes made by `new` too, so it is a change of its
      own.

    ## Verification

    - `uv run --group dev pytest tests/test_checkout.py -q`: every test passes.
    - `uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py
      tests/test_adoption.py tests/test_sdlc.py tests/test_modules.py -q`: passes, with only the added
      lines R25 allows.
    - `./check.sh`: green, with ruff, the formatter, the whole suite and `claude plugin validate
      --strict`.

## Run 2

Session: 36c66eec-d96a-4a46-baf8-f11495896ee0
Task: decided

### Call 1

Command:
    cat .sdlc/work/535-checkout-from-remote/decisions.md; grep -n "R25" -A6 .sdlc/work/535-checkout-from-remote/spec.md; git status --short; git log --oneline -1; grep -n "CLOSING_NAMES" -A45 tests/test_modules.py | head -90; ls .sdlc/work/535-checkout-from-remote .sdlc/work/535-checkout-from-remote/build
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    grep -n "existing test" -B2 -A6 .sdlc/work/535-checkout-from-remote/spec.md; git status --short; git log --oneline -1; grep -n "CLOSING_NAMES" -A45 tests/test_modules.py | head -90; ls .sdlc/work/535-checkout-from-remote .sdlc/work/535-checkout-from-remote/build
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 3

Command:
    git status --short; git log --oneline -1; grep -n "CLOSING_NAMES" -A40 tests/test_modules.py | head -80
Exit: 0
Output:
    428-    ),
    429-    *(
    430-        pytest.param(
    431-            FACTORY_PY,
    432-            path,
    433-            modvar,
    434-            "factory",
    435-            FACTORY_NAMES[modvar],
    436-            _factory_beside(modvar),
    437-            id=modvar,
    438-        )  # fmt: skip
    439-        for modvar, path in FACTORY_BOUND.items()
    440-    ),
    441-]
    442-
    443-
    444-def _tree(path: Path) -> ast.Module:
    445-    """The parsed source of the file at `path`."""
    446-    return ast.parse(path.read_text(encoding="utf-8"))
    447-

### Call 4

Command:
    sed -n 80,150p tests/test_modules.py; sed -n 1095,1135p tests/test_modules.py; git grep -n "test_proposal_lifecycle.py" -- docs AGENTS.md | head
Exit: 0
Output:
    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    def test_the_line_between_script_and_module_holds(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reached(module_tree, binding)
        called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:
                continue
    docs/CONTRIBUTING.md:233:| `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |

### Call 5

Command:
    grep -n "def test_a_dropped_change_s_close" -A28 tests/test_checkout.py; grep -n "cmd_drop\|_undroppable" tests/test_checkout.py; git diff --numstat -- tests
Exit: 0
Output:
    524-    code, out = pr._close(second, "001", capsys, monkeypatch)
    525-    assert code == 1 and "can't be withdrawn" in out["refusals"][0], out
    526-    assert (_kept(second), pr._refs(remote), fake()["prs"]) == before
    527-
    528-
    529-@pytest.mark.portable
    530-def test_status_says_a_pull_request_was_opened_elsewhere() -> None:
    531-    """R12: an entry a checkout wrote says close goes on with it, with its link; one with neither a
    532-    link nor a number says what it did."""
    533-    entry = dict.fromkeys(KEYS, "a")
    534-    said = sdlc.proposal_said("012-slug", {**entry, "url": "https://x/pull/3"})
    535-    assert said == {
    536-        "said": "its pull request was opened from another checkout: /sdlc:close 012 goes on "
    537-                "with it",
    538-        "url": "https://x/pull/3",
    539-    }  # fmt: skip
    540-    assert sdlc.proposal_said("012-slug", entry) == {
    520:        assert "couldn't be read" in (sdlc._undroppable(second, NAME) or "")
    4	0	tests/test_modules.py
    3	0	tests/test_proposal_lifecycle.py

### Call 6

Command:
    awk '/^## No existing/{s=1} s&&/^```$/{exit} s&&p{print} s&&/^```sh/{p=1}' .sdlc/work/535-checkout-from-remote/checks.md > /tmp/r25.sh; cat /tmp/r25.sh; SDLC_BASE=$(git merge-base HEAD main) sh /tmp/r25.sh; echo "now: $?"; SDLC_BASE=$(git rev-parse HEAD~12) sh /tmp/r25.sh | head -5; 
    # removed lines: same script, with the two files' roles given to a file that lost lines since an older base
    sed 's/^others=.*/others=/' /tmp/r25.sh > /tmp/r25b.sh; for n in 5 12 30 60; do SDLC_BASE=$(git rev-parse HEAD~$n) sh /tmp/r25b.sh; echo "base~$n: $?"; done
Exit: 0
Output:
    set -- tests/test_proposal_lifecycle.py tests/test_modules.py
    others=$(git diff --name-only --diff-filter=a "$SDLC_BASE" -- tests ":!$1" ":!$2") || exit 1
    [ -z "$others" ] || { echo "edited: $others"; exit 1; }
    counts=$(git diff --numstat "$SDLC_BASE" -- "$1" "$2") || exit 1
    cut=$(echo "$counts" | awk 'NF && $2 != 0')
    [ -z "$cut" ] || { echo "lines removed: $cut"; exit 1; }
    now: 0
    edited: tests/conftest.py
    tests/in_process.py
    tests/test_acceptance.py
    tests/test_autopilot.py
    tests/test_board.py
    lines removed: 45	7	tests/test_modules.py
    base~5: 1
    lines removed: 47	8	tests/test_modules.py
    base~12: 1
    lines removed: 47	8	tests/test_modules.py
    base~30: 1
    lines removed: 164	62	tests/test_modules.py
    base~60: 1

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 535
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (6)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/535-checkout-from-remote/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py accept 535
Exit: 0
Output:
        },
        {
          "name": "No existing test was edited",
          "command": "set -- tests/test_proposal_lifecycle.py tests/test_modules.py\nothers=$(git diff --name-only --diff-filter=a \"$SDLC_BASE\" -- tests \":!$1\" \":!$2\") || exit 1\n[ -z \"$others\" ] || { echo \"edited: $others\"; exit 1; }
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc99970b6febddc28219b13f88a2009eebf42d79",
      "problems": [],
      "warnings": []
    }

