# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9403336d-18f9-4d41-90a0-810a2f2d3c58
Task: build

### Call 1

Command:
    cd .sdlc/work/534-release-through-a-pull-request && ls -la && cat intent.md spec.md; cat plan.md decisions.md notes.md 2>/dev/null; git status --short; git log --oneline | head -5; wc -l ../../../scripts/*.py ../../../scripts/trackers/*.py
Exit: 0
Output:
    - [x] R1 (person, revise): drop R22, R23 and the nits line: 532 takes 2026-12-22-24 and -25
    ?? ./
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
        1649 ../../../scripts/board.py
         142 ../../../scripts/ci_reading.py
        3292 ../../../scripts/closing.py
         780 ../../../scripts/indicators.py
        2344 ../../../scripts/metrics.py
        7302 ../../../scripts/retro.py
        3796 ../../../scripts/run_records.py
       14917 ../../../scripts/sdlc.py
         267 ../../../scripts/updates.py
         500 ../../../scripts/upstream.py
         116 ../../../scripts/trackers/command.py
        1081 ../../../scripts/trackers/github.py
       36186 total

### Call 2

Command:
    cat skills/release/SKILL.md; ls skills/release skills/close; grep -n "release" scripts/sdlc.py | head -200
Exit: 0
Output:
    cat: skills/release/SKILL.md: No such file or directory
    ls: skills/close: No such file or directory
    ls: skills/release: No such file or directory
    ugrep: warning: scripts/sdlc.py: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request && cat skills/release/SKILL.md; ls skills/release skills/close; grep -n "_release\|release_\|def cmd_publish\|def cmd_release\|def unreleased\|def closed_changes" scripts/sdlc.py | head -150
Exit: 0
Output:
    9747:        shared = sum(1 for x in release_units(cfg) if x["changelog"] == rel_path) > 1
    9777:            # Main had no uncommitted tracked changes (`_release_refusals`), so every tracked
    9917:    if (cases := _release_cases(home)) is not None:
    9951:def cli_release(root: Path, home: Path, args) -> int:
    9952:    return cmd_release(root, args.check, args.version, args.metrics, args.unit)
    10055:    tag, problem = _release_tag(unit, version)
    10079:def cmd_publish(root: Path, check_only: bool = False) -> int:
    10098:        "refusals": _release_refusals(root, home, cfg),
    10127:        tag, problem = _release_tag(rel, version)
    10518:def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:
    10521:    matches it (`release_tag_patterns()`), so `v*` never takes another unit's `v-reader-…`."""
    10525:    patterns = release_tag_patterns(cfg)
    11213:    """Whether a retrospective is due, and why: `retro.after_releases` release tags since the last
    11217:    every = _release_tags(home, cfg, None)
    11218:    in_range = _release_tags(home, cfg, since) if since else every
    11219:    regexes = {p["name"]: p["regex"] for p in release_tag_patterns(cfg)}
    11228:    threshold = cfg["retro"]["after_releases"]
    13797:def release_source() -> str | None:
    14272:    n, days = a.get("release_due_after", (0, 0))
    14859:    a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request && grep -n "^def \|^class \|^[A-Z_]* = " scripts/closing.py; sed -n 1,140p scripts/closing.py
Exit: 0
Output:
        common = sdlc.git_common_dir(home)
        return common / "sdlc.lock" if common else sdlc.main_root(home) / ".sdlc" / "lock"


    # How deep each thread holds each lock file: only the outermost hold takes the OS lock, so a
    # hold can nest (`_close_commit()` inside close's) and never waits on itself, while another thread
    # or process still waits. A close handed off (`_handoff()`) tells its child the parent holds it,
    # through `LOCK_HELD_ENV`, naming the lock file; the child takes none for that file until its
    # `Close` commit is made, when, asked by `LOCK_RELEASE_ENV`, it stops counting the hold and says
    # so (`_hand_back()`), and the parent lets its own OS lock go. A hold inherited is kept apart
    # (`_inherited()`), so a process never asks a child to end a hold it didn't take itself.
    _LOCK_DEPTH = threading.local()


    LOCK_HELD_ENV = "SDLC_LOCK_HELD"
    # Set beside `LOCK_HELD_ENV` by a parent that took the lock itself, to a token of its own: the
    # child writes `RELEASE_LINE` and the token, one line on its stderr, once its `Close` commit is
    # made, and the parent lets go when it reads it (451).
    LOCK_RELEASE_ENV = "SDLC_LOCK_RELEASE"
    RELEASE_LINE = "SDLC-LOCK-RELEASED "

### Call 5

Command:
    sed -n 9040,9525p scripts/sdlc.py
Exit: 0
Output:
        out = unreleased(home, cfg)
        out["changes"] = _lean(out["changes"], metrics)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if parsed else 1


    METRICS_HELP = "each change's measured numbers too, from its Close commit's trailers"


    @command(
        "unreleased",
        "the changes landed since the last release tag, as JSON; writes nothing",
        arg("--metrics", action="store_true", help=METRICS_HELP),
    )
    def cli_unreleased(root: Path, home: Path, args) -> int:
        return cmd_unreleased(root, args.metrics)


    def _release_cases(home: Path) -> dict | None:
        """What release's question says of this plugin's own skills' cases: the last full run, the

### Call 6

Command:
    sed -n 9525,10260p scripts/sdlc.py
Exit: 0
Output:
                f"no tag {entry['missing']['tag']} for the current version, so the release has no "
                f"boundary. Tag the commit that released it: {entry['missing']['hint']}"
            )
        refusals += entry["problems"]
        new = entry["next"]
        if version is not None:
            if not SEMVER_RE.match(version):
                refusals.append(f"--version {version!r} isn't X.Y.Z")
            elif entry["version"] and _semver(version) <= _semver(entry["version"]):
                refusals.append(f"--version {version} isn't greater than {entry['version']}")
            elif not entry["changes"]:
                refusals.append(
                    f"nothing has landed since {entry['since']}: there is nothing to release"
                )
            else:
                new = version
        elif entry["nothing"]:
            refusals.append(
    ...
    </persisted-output>

### Call 7

Command:
    sed -n 1240,1385p scripts/closing.py; sed -n 2037,2400p scripts/closing.py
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

### Call 8

Command:
    sed -n 2400,3292p scripts/closing.py
Exit: 0
Output:
        # What is left once the change's own are retired, since one of those ids may be filed again.
        lines = register_plan(register, intent, {**held, "ids": []})["text"].splitlines(keepends=True)
        spans = sdlc._entry_spans(lines)
        renamed: dict[str, str] = {}
        for i in held["ids"]:
            if i not in spans:
                continue
            s, e = spans[i]
            if "".join(lines[s:e]).rstrip("\n") + "\n" == held["chunks"].get(i, ""):
                continue  # this very entry, filed by an earlier run
            day = i.rsplit("-", 1)[0]
            taken = sum(old.rsplit("-", 1)[0] == day for old in renamed)
            renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
        if renamed:
            # One pass, so an id just given is never taken for one to replace.
            olds = re.compile(rf"(?<![\w-])(?:{'|'.join(map(re.escape, renamed))})(?![\w-])")
            chunks = {renamed.get(i, i): olds.sub(lambda m: renamed[m.group()], chunk)
                      for i, chunk in held["chunks"].items()}  # fmt: skip
    ...
    </persisted-output>

### Call 9

Command:
    sed -n 9555,9860p scripts/sdlc.py
Exit: 0
Output:
                if touched:
                    err = err or (
                        f"{what} changed tracked files: {', '.join(touched)}; build into an "
                        "untracked or ignored path"
                    )
                if err:
                    holder.pop("prepared", None)
                    restore()
                return err

            return run

        def note(p: dict, holder: dict):
            def run() -> str | None:
                # The tag exists now, so a failure here can't stop a release that a rerun would
                # refuse: it is said, and publish shows nothing prepared.
                text = holder.get("prepared") or "(no output)"
                err = _git_err(home, "notes", "--ref", PREPARED_REF, "add", "-f", "-m", text, p["tag"])
                if err:
                    holder["note_error"] = err

### Call 10

Command:
    sed -n 9860,10260p scripts/sdlc.py
Exit: 0
Output:
    )
    def cli_publish(root: Path, home: Path, args) -> int:
        return cmd_publish(root, args.check)


    # ---------------------------------------------------------------- retro
    #
    # The outermost loop: /sdlc:retro looks across the changes and releases since the last
    # retrospective and sets direction. What can be counted is counted here, so the skill reads one
    # JSON blob rather than history: the retrospective keeps the rule it audits.

    RETRO_PREFIX = "Retrospective "
    RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
    SEPARATORS = re.compile(r"\s*(?:&&|\|\||;|\|)\s*")


    def _load_metrics():
        """`scripts/metrics.py`, the transcript readers, by path like the trackers: `uv run --script`
        and the tests put different directories on sys.path."""
        spec = importlib.util.spec_from_file_location(

### Call 11

Command:
    sed -n 2436,2850p scripts/closing.py
Exit: 0
Output:
    def _replayed(main: Path, commit: str, base: str, onto: str) -> tuple[str | None, str | None]:
        """(the tree `commit`, made on `base`, gives when it lands on `onto`, why git can't say): its
        own when the two are one, else git's merge of the two, which is what a rebase merge makes."""
        if base == onto:
            return sdlc._git(main, "rev-parse", f"{commit}^{{tree}}"), None
        made = _git_bytes(main, "merge-tree", "--write-tree", f"--merge-base={base}", onto, commit)
        if made.returncode not in (0, 1):
            said = made.stderr.decode("utf-8", "replace").strip().splitlines()[:1]
            return None, f"git merge-tree --write-tree, from git 2.40, failed: {''.join(said)}"
        tree = made.stdout.decode("utf-8", "replace").split("\n", 1)[0].split("\0", 1)[0]
        return (tree if made.returncode == 0 else None), None


    def _merged_shape(c: _Close, trees: bool = True) -> str | None:
        """What is wrong with how the change merged, or None: the base branch's own line must hold the
        change's commits and then its `Close`, each with one parent, the pull request's head must be
        the commit close pushed, and each merged commit's files the ones it proposed. Only then do
        release, the retrospective and the metrics find it. `trees` False leaves the files out, since
        working them out writes to git's object store."""

### Call 12

Command:
    sed -n 2850,3195p scripts/closing.py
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

### Call 13

Command:
    grep -n "PROPOSAL\|proposal\|PROPOSED_REF\|_replace_json\|_preview_cut\|LAND_MODES\|BY_HAND_MERGE\|_config_at\|_checked_now\|_shipped_mid" scripts/sdlc.py scripts/run_records.py scripts/board.py scripts/retro.py scripts/upstream.py | cut -c1-200; grep -n "LIFECYCLE" -r scripts plugins tests/*.py docs *.md .sdlc/*.md | cut -c1-170 | head -90
Exit: 0
Output:
    tests/test_stage_lifecycle.py:477:        table = script.run_records.STAGE_LIFECYCLE
    tests/test_stage_lifecycle.py:487:        assert "STAGE_LIFECYCLE" in ast.unparse(value), name
    tests/test_train_lifecycle.py:1:"""The landing train's lifecycle and each of its changes' (523): `run_records.TRAIN_LIFECYCLE` and
    tests/test_train_lifecycle.py:2:`MEMBER_LIFECYCLE` declare their states, what moves them, when a second train may begin and when a
    tests/test_train_lifecycle.py:37:TRAIN, MEMBER = records.TRAIN_LIFECYCLE, records.MEMBER_LIFECYCLE
    tests/test_proposal_lifecycle.py:1:"""A change landing through a pull request (527): `run_records.PROPOSAL_LIFECYCLE` declares the
    tests/test_proposal_lifecycle.py:20:LIFECYCLE = sdlc.run_records.PROPOSAL_LIFECYCLE
    tests/test_proposal_lifecycle.py:21:STATES = lifecycles.states(LIFECYCLE)
    tests/test_proposal_lifecycle.py:138:    wrong = lifecycles.wrong_moves(LIFECYCLE, run, ways)
    tests/test_proposal_lifecycle.py:171:    assert lifecycles.guards(LIFECYCLE) == {"refreshes": ("stale",), "finishes": ("merged",)}
    tests/test_proposal_lifecycle.py:176:            m.setitem(LIFECYCLE, guard, (*LIFECYCLE[guard], "proposed"))
    tests/test_proposal_lifecycle.py:346:    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    docs/CONTRIBUTING.md:228:| `STAGE_LIFECYCLE` | a change's, on its `stage:` line | the line itself | `tests/test_stage_lifecycle.py` |
    docs/CONTRIBUTING.md:229:| `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
    docs/CONTRIBUTING.md:230:| `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:231:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:232:| `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |
    docs/CONTRIBUTING.md:233:| `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    docs/CONTRIBUTING.md:260:A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file
    AGENTS.md:94:and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a

### Call 14

Command:
    cat tests/test_proposal_lifecycle.py; cat tests/lifecycles.py
Exit: 0
Output:
        lines += [f"{a} --> {b}: {', '.join(by)}" for (a, b), by in arrows.items()]
        return "stateDiagram-v2\n" + "".join(f"    {line}\n" for line in lines)


    # ---------------------------------------------------------------- a repo built once


    def copy_repo(made: Path, where: Path) -> Path:
        """A copy at `where` of the repo at `made`, its linked worktrees inside it, each worktree's two
        pointers (its `.git` file, and its `gitdir` in the git dir) set to the copy: a lifecycle's repo
        is built once for its file, and each case takes a copy."""
        shutil.copytree(made, where, symlinks=True)
        links = [*(where / ".git" / "worktrees").glob("*/gitdir")]
        links += (where / ".claude" / "worktrees").glob("*/.git")
        for link in links:
            text = link.read_text(encoding="utf-8")
            for old in {str(made), str(made.resolve())}:
                text = text.replace(old + "/", f"{where.resolve()}/")
            link.write_text(text, encoding="utf-8", newline="\n")
        return where

### Call 15

Command:
    sed -n 1,420p tests/test_pull_request.py; grep -n "^def \|^class " tests/test_pull_request.py | sed -n 1,400p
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
    sed -n '/def propose/,$p' scripts/trackers/github.py | head -330; grep -n "^def " scripts/trackers/github.py
Exit: 0
Output:
                        "needs_info": NEEDS_INFO in names,
                        "comments": [c.get("body") or "" for c in i.get("comments") or []],
                    }
            return out

        # ------------------------------------------------------------ upstream
        #
        # A bug in the plugin, filed on the plugin's own repo (`sdlc.py upstream`), whatever
        # `archive.target` says. Core renders the title and body and keeps the record; these take
        # every value as an argument and set nothing GitHub drops for someone without push access to
        # the repo: no label, assignee or milestone.

        UPSTREAM_REPO_RE = re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")

        @classmethod
        def repo_of(cls, url: str | None) -> str | None:
    81:def checks_state(rollup: list[dict]) -> str:
    98:def ci_state(runs: list[dict]) -> tuple[str, str | None]:
    110:def _url(made: subprocess.CompletedProcess) -> str:
    1080:def make(home: Path, cfg: dict) -> Tracker:

### Call 17

Command:
    sed -n 420,470p tests/test_pull_request.py; sed -n 536,600p tests/test_pull_request.py; sed -n 640,662p tests/test_pull_request.py; sed -n 705,930p tests/test_pull_request.py; sed -n 1510,1585p tests/test_pull_request.py
Exit: 0
Output:
        assert again["asks"] is True and again["question"].startswith(f"Propose {branch} again: ")
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0
        assert check()["asks"] is False
        _merge(tmp_path, remote, fake, branch)
        merged = check()
        assert (merged["state"], merged["asks"]) == ("merged", False)
        assert "deploy (--check)" in merged["skipped"] and "cleanup (--check)" in merged["skipped"]
        asked = check(unrecorded=True)
        assert asked["asks"] is True and "without its record" in asked["question"]


    CHANGED = [
        (DEPLOY, DEPLOY.replace(">> deployed", ">> elsewhere")),
        (DEPLOY + CLEAN, DEPLOY + CLEAN.replace(">> cleaned", ">> elsewhere")),
    ]


    @pytest.mark.parametrize("old, new", CHANGED, ids=["deploy", "cleanup"])
    @pytest.mark.parametrize("fetched", [False, True])
    def test_a_changed_command_is_asked_again(

### Call 18

Command:
    sed -n 1290,1560p scripts/run_records.py; sed -n 735,775p scripts/sdlc.py; sed -n 4735,4760p scripts/sdlc.py; sed -n 4985,5075p scripts/sdlc.py; sed -n 12080,12100p scripts/sdlc.py
Exit: 0
Output:
    # The most lines a WAIT's dialog preview shows before it is cut (210). Copied into `factory.py`,
    # which never imports this script, and pinned to it by a test.
    PREVIEW_LINES = 40


    def _preview_cut(text: str, path: str | None) -> str:
        """A WAIT's preview cut to `PREVIEW_LINES`: past it, the first lines and a closing line saying
        how many more there are, in `path`, or `shown above` when no file holds them yet. `sdlc.py`
        and `factory.py` each hold this text, since neither imports the other, pinned by a test."""
        lines = text.splitlines()
        more = len(lines) - PREVIEW_LINES
        if more <= 0:
            return text
        where = f" in {path}" if path else ", shown above"
        closing = f"… {more} more line{'s' if more > 1 else ''}{where}"
        return "\n".join([*lines[:PREVIEW_LINES], closing])


    def ship_question(

### Call 19

Command:
    cat tests/test_modules.py | head -700; cat tests/test_lifecycles.py | sed -n 125,260p
Exit: 0
Output:
    PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"

    # R1's named entries: the lock family, close and its own helpers, and the push.
    CLOSING_NAMES = {
        "_msvcrt_lock",
        "_msvcrt_unlock",
        "_flock_lock",
        "_flock_unlock",
        "_lock",
        "_unlock",
        "_lock_path",
        "_LOCK_DEPTH",
        "LOCK_HELD_ENV",
        "LOCK_RELEASE_ENV",
        "RELEASE_LINE",
        "_inherited",
        "_hand_back",
        "_lock_depth",
    ...
    </persisted-output>

### Call 20

Command:
    grep -n "push" tests/test_skills.py | head -80; grep -n "release" tests/test_skills.py | head -80; grep -n "Release\|release" docs/PROCESS.md docs/CONTRIBUTING.md docs/FEATURES.md README.md | cut -c1-220 | head -80
Exit: 0
Output:
    docs/FEATURES.md:110:- **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Dep
    docs/FEATURES.md:111:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, ch
    docs/FEATURES.md:140:- **`impact: major`**: someone holding the previous release has to change what they do. Specified: `guide/process.md`. Depends on: `impact`.
    docs/FEATURES.md:192:- **`direction doc`**: the goals, milestones and next major release the retro keeps. Specified: `templates/direction.md`. Depends on: `direction`.
    docs/FEATURES.md:234:- **`growth`**: the surface's size at each release, in the plugin's own repo. Specified: `docs/REFERENCE.md`. Depends on: `surface`.
    README.md:25:| `/sdlc:release` | when `/sdlc:status` says Release due: the version they add up to, committed and tagged |
    README.md:26:| `/sdlc:publish` | after release, or when status says Unpushed: push `main` (and the tag), then run your publish command |
    README.md:27:| `/sdlc:retro` | after a few releases: look back across them and set the direction |
    README.md:29:| `/sdlc:update` | when a session says a release is out: this repo's update steps, run behind one yes |
    README.md:32:first. Nothing is pushed without one of those yeses: in a GitHub repo, close's and release's
    README.md:111:   truth), shows the findings, settles what the change means for a release, and on your yes makes
    README.md:155:- **Releases.** Each change records at ship whether it is a `major`, `minor`, `patch` or no change
    README.md:156:  for your users. `/sdlc:release` proposes the version the closed changes add up to, bumps your
    README.md:158:  publish command, and pushes whatever release didn't.
    README.md:159:- **Retrospectives.** After a couple of releases, `/sdlc:status` says **Retro due**.
    README.md:207:release bumps that version. When one is out, a new session says so once, in one line, and
    README.md:237:(`git mv work .sdlc/work`, Move work to .sdlc/work), when no change is open and, if you release,
    README.md:238:after `/sdlc:release`.
    README.md:247:  trackers, releases, retrospectives and metrics.
    README.md:250:- [`docs/PROCESS.md`](docs/PROCESS.md): the change, release and retro loops as maps, with each

### Call 21

Command:
    grep -n "pull request\|pull-request" docs/REFERENCE.md docs/PROCESS.md docs/CONTRIBUTING.md docs/FEATURES.md README.md skills/*/SKILL.md AGENTS.md .sdlc/*.md guide/*.md | cut -c1-260; cat skills/close/pull-request.md
Exit: 0
Output:
    - Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
      change hasn't landed.
    - Exit 0 with `state` `closed`: somebody closed it unmerged. `next` gives the two ways on, and which
      is the human's to say.
    - Exit 0 with `remove worktree` in `done`: merged, checked and finished.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there and opens no second
      pull request. A rebase that conflicts leaves the branch, the remote and the pull request as they
      were: `/sdlc:ship NNN` resolves it, then close again.

    ## Step 4

    For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed. With
    `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    never squash or a merge commit. With `renumbered`, name each register entry filed under another id,
    the old and the new. Say that the worktree and branch stay until it has merged.

    For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
    base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the
    ref that still holds its folder. With `proposal_left`, say its record is still there and why.

### Call 22

Command:
    grep -n '"release"\|unreleased\|next release\|release_line\|"missing"' scripts/sdlc.py scripts/board.py scripts/retro.py | sed -n 1,80p; sed -n 14390,14420p scripts/sdlc.py; sed -n 14795,14917p scripts/sdlc.py
Exit: 0
Output:
        # Before parsing: the change's own script may take a flag this copy doesn't know.
        if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
            code = _run_own(own, sys.argv[1:])
            if code is not None:
                return code
        args = ap.parse_args()
        root = repo_root()
        # State, the lock and the worktree list belong to the main checkout; change folders are found
        # from here in every checkout (`change_dirs`). `config` reads this checkout's .sdlc/, which a
        # change's branch may be editing.
        home = main_root(root)
        run = COMMANDS[args.cmd].run if args.cmd else cli_status
        try:
            return run(root, home, args)
        except UsageError as e:
            ap.error(str(e))


    if __name__ == "__main__":
        raise SystemExit(main())

### Call 23

Command:
    sed -n 1,330p tests/test_modules.py | tail -n +38
Exit: 0
Output:
        "_park", "busy_of", "busy_line", "park_fields", "park_text",
        "park_now", "_gate_busy", "cmd_park",
        # 468: an agent step's park, and its removal as the step's session starts.
        "_agent_busy", "drop_agent_park",
        # 475: a gate's park, removed at an attempt that isn't busy, never an agent's.
        "drop_gate_park",
        "cmd_ready", "ready",
    }  # fmt: skip

    # 338 R1: what a change waits on, the overlap measure, the hold's record and question, and its
    # release and command.
    HOLDING_NAMES = {
        "waits_on", "dep_states", "_change_trees", "change_texts",
        "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
        "_hunks", "overlap_of", "_names_span", "_tracked",
        "held_record", "held_question", "wait_text", "_measure_text",
        "wait_lines", "held_lines",
        "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
        "set_depends", "_id_key",
    }  # fmt: skip

### Call 24

Command:
    sed -n 330,700p tests/test_modules.py
Exit: 0
Output:
        """The names `tree` reads as `factory.<via>.<name>`."""
        return {
            node.attr
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Attribute)
            and node.value.attr == via
            and isinstance(node.value.value, ast.Name)
            and node.value.value.id == "factory"
        }


    @pytest.mark.parametrize(
        "module, modvar, names",
        [
            pytest.param(TRAIN_PY, "train", TRAIN_NAMES, id="train"),
            pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
        ],
    )
    def test_the_line_between_landing_and_its_modules_holds(

### Call 25

Command:
    sed -n 120,260p tests/test_lifecycles.py; sed -n 180,300p docs/PROCESS.md; sed -n 205,275p docs/CONTRIBUTING.md
Exit: 0
Output:
      it only hands the reading on; a scan of the scripts fails on one in neither. For a stage, a
      function that only asks whether it is one of a few goes in `NAMES`, under the stages its source
      names and those it doesn't.

    A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file
    calls, and `tests/test_lifecycles.py` shows each of them failing on a sample.

    ## The skills' cases

    The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
    question by hand. `evals/` holds a `claude plugin eval` suite for that: each case builds a fixture
    repo and checks, from the run's trace, that its skill wrote nothing before asking and ended at its
    own question. Every run is a paid model call, so nothing runs it unasked:

    ```bash
    uv run --quiet --script scripts/sdlc.py cases               # the cases and the last runs
    uv run --quiet --script scripts/sdlc.py run-cases 053       # the cases a change's diff calls for (≤ $5)
    uv run --quiet --script scripts/sdlc.py run-cases --full    # every case, three runs each (≤ $20)
    uv run --quiet --script scripts/sdlc.py cases compare .sdlc/reports/cases-<date>-<n>
    ```

### Call 26

Command:
    sed -n 14235,14300p scripts/sdlc.py; sed -n 14480,14560p scripts/sdlc.py; sed -n 680,840p tests/test_skills.py; sed -n 290,340p tests/test_skills.py
Exit: 0
Output:
        "sdlc:spec": ["`## Requirements`"],
        "sdlc:close": ["the commit", "`deletes`", "`push.unpushed.ahead`", "`cleanup`"],
        "sdlc:drop": ["`## Dropped`", "paths"],
        "sdlc:setup": ["path", "diff"],
        "sdlc:release": ["notes", "files", "tag"],
        "sdlc:publish": ["`unpushed.ahead`", "tag", "command"],
        "sdlc:retro": ["status changes", "seed's heading line"],
        "sdlc:uninstall": ["`remove`", "`edit`"],
        "sdlc:update": ["`claude plugin`", "numbered", "`cwd`"],
        "sdlc:ship": [
            "the commit message exactly as it will be committed",
            "`preflight <NNN> --preview`",
        ],
        "sdlc-factory:build": ["`agent`'s `preview`", "`start`'s `preview`"],
        "sdlc-factory:eval": ["bugs", "reviewers"],
        "sdlc-factory:review": ["paths", "`why`"],
        "sdlc-factory:land": ["`land-check --asking`'s `preview`"],
        "sdlc-factory:decide": ["each answer"],
        "sdlc-factory:autopilot": ["`autopilot --preview`'s `shown`"],
    }

### Call 27

Command:
    sed -n 340,430p docs/REFERENCE.md; grep -n "^#\+ .*[Rr]elease\|^#\+ .*[Pp]ublish\|^\*\*.*[Rr]elease" docs/REFERENCE.md
Exit: 0
Output:
    - **Commits only the local base branch has stop it.** `/sdlc:idea`, `/sdlc:bug`, `/sdlc:triage`,
      setup, a retrospective, a release and a `Drop` still commit there, and no pull request carries
      them. Close lists them: `/sdlc:publish` pushes them where the remote takes a push; where it
      doesn't, set them aside with `git branch <name> <base>`, then `git reset --keep <remote>/<base>`.
      Register entries set aside this way are out of the register until you bring them back.
    - **A release still pushes the base branch,** which a protected one refuses.
    - **The factory doesn't land this way.** `/sdlc-factory:land` and autopilot refuse, and a change the
      factory built is shipped and closed by hand.
    - **A teammate's commits on the change's branch** aren't taken up: close stops on them.
    - **The `Close` commit isn't signed,** so a base branch that requires signed commits won't take it.
    398:**What GitHub must keep.** A release, the retrospective and the metrics all count a change by its
    716:**Taking a release** is five steps, which `sdlc.py update` prints for this repo and
    731:**How a release is noticed.** The plugin ships one hook, in `hooks/hooks.json`: the update
    1781:## Releases
    1794:**When one is due.** `sdlc.py status` shows **Release due** once the unreleased batch holds a
    1833:**The changelog.** By default each release's section goes at the top of `release.changelog`,
    1846:**Publishing.** The tag's message holds the release's notes, so
    1860:**Units: `[[release.unit]]`.** A repo holding several things released apart (libraries, skills)
    1901:**Shims: `release.deprecations`.** A shim is code kept working for something older: an old key

### Call 28

Command:
    sed -n 1,130p tests/test_release.py; grep -n "^def \|^@pytest" tests/test_release.py tests/test_release_units.py tests/test_push.py | cut -c1-190; sed -n 1,80p tests/test_release_units.py; cat .sdlc/config.toml | head -80
Exit: 0
Output:
    after_bump = "uv lock"

    [retro]
    # Reported bugs per release window for the product pass: issues labelled `bug`, not `sdlc`, split
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its

### Call 29

Command:
    sed -n 700,1250p tests/test_modules.py
Exit: 0
Output:
            pytest.param(PARKING_PY, "factory", id="parking"),
            pytest.param(HOLDING_PY, "factory", id="holding"),
            pytest.param(MACHINE_PY, "factory", id="machine_pool"),
            pytest.param(TRAIN_PY, "factory", id="train"),
            pytest.param(PATCH_PY, "factory", id="patch_round"),
        ],
    )
    def test_the_modules_read_nothing_while_loading(module: Path, binding: str) -> None:
        """R5: the binding is unset while the module loads, and the module has no path of its own:
        no `__file__`, no script block, no `__main__`, and nothing evaluated at load reads the
        script's names."""
        source = module.read_text(encoding="utf-8")
        tree = ast.parse(source)
        assert "# /// script" not in source
        assert "__file__" not in _named(tree)
        assert "__name__" not in _named(tree)
        early = sorted(
            f"line {node.lineno}: {binding}.{node.attr}"
            for node in _at_load(tree)
            if isinstance(node, ast.Attribute)

### Call 30

Command:
    sed -n 1775,1925p docs/REFERENCE.md; sed -n 55,80p docs/PROCESS.md; sed -n 455,480p AGENTS.md; sed -n 186,225p AGENTS.md; grep -n "O2" .sdlc/PRODUCT.md
Exit: 0
Output:
    never sees a dropped change; `dropped_changes()` gives them to `retro`.

    **Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each
    `Close` commit on `main`'s first-parent line. `cmd_release` takes every tracked file it changed
    into the release commit, which is safe only because `_release_refusals()` refuses a main checkout
    with uncommitted tracked changes: loosen that and the release commit sweeps up unrelated work. A
    shim in `sdlc.py`, a `RETIRED_KEYS` entry included, gets an entry in `.sdlc/deprecations.toml`; a
    path kept for good (whatever reads what history holds) is not a shim. REFERENCE.md, *Releases*.

    **Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    `Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes, holding the direction
    doc, the register, the product doc and the report, nothing else. It reads the day's insights
    draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`, the
    person's rating), which the skill writes after its yes, into the report's `## Insights` and
    `## Experience`, and removes each once the commit is made, never committing it; the report is from
    history but for those answers, each from an `sdlc:insight` agent the skill spawns on one pillar's
    figures (`retro --insights`, which empties every host command list, so none runs). It runs the
    host's `retro.evidence`, `retro.indicators` and `retro.test_times` (`_evidence()`, the only place
    they run), and its report runs `retro.indicators` alone, read back by the next one, so `retro` is
    25:- O2. **Nothing lost.** No host loses a change's work or gets one number twice. Measured by: issues

### Call 31

Command:
    grep -n "FAKE_GH\|def gh\|graphql\|headRefOid\|settings" tests/conftest.py | head -60; grep -rn "closing.py\|sdlc-proposals\|PROPOSALS\|\"git\", \"-C\"" tests/*.py | grep -v "test_modules\|test_pull_request\|test_proposal" | cut -c1-200 | head -50; grep -rn "sdlc-proposals\|PROPOSED_REF\|refs/sdlc" scripts plugins docs skills guide AGENTS.md | cut -c1-180 | head -40; git --version
Exit: 0
Output:
    tests/test_inbox.py:104:        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    scripts/closing.py:35:commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    scripts/closing.py:2072:# branch alone, built without a checkout, and `sdlc.PROPOSED_REF` keeps it. Close pushes that branch
    scripts/closing.py:2656:    ref = sdlc.PROPOSED_REF + c.branch
    scripts/closing.py:2752:    if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
    scripts/board.py:1308:    # under `refs/sdlc/end/<branch>` (`sdlc.RESOLVE_REFS`).
    scripts/board.py:1320:            f"the resolved work under refs/sdlc/end/{entry['change']}"
    scripts/sdlc.py:5000:PROPOSALS = "sdlc-proposals.json"
    scripts/sdlc.py:5003:PROPOSED_REF = "refs/sdlc/proposed/"
    scripts/sdlc.py:7399:    return f"refs/sdlc/{kind}/{branch}"
    scripts/sdlc.py:7557:    the uncommitted work as one temporary commit (`refs/sdlc/aside/<branch>`), rebases the branch
    scripts/sdlc.py:7565:    `refs/sdlc/end/<branch>` (`RESOLVE_REFS`). Ship's side file for it is
    scripts/sdlc.py:8909:BASE_REF = "refs/sdlc/base/"
    docs/REFERENCE.md:390:`sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    docs/REFERENCE.md:889:`refs/sdlc/aside/<branch>`, the branch rebases, the agent merges each conflicted file so both
    docs/REFERENCE.md:1291:`refs/sdlc/end/<branch>`; a factory landing whose agent is resolving the conflict says so, its
    docs/REFERENCE.md:3000:merged it, which close keeps in `refs/sdlc/base/<branch>` between its runs and removes with the
    skills/ship/conflict.md:16:It sets the uncommitted work aside as a temporary commit under `refs/sdlc/aside/<branch>`, rebases
    AGENTS.md:193:`PROPOSED_REF`, never on the local branch, whose folder every reader needs. The record,
    git version 2.50.1 (Apple Git-155)

### Call 32

Command:
    sed -n 1384,1535p scripts/closing.py; grep -n "def tracker\b\|def tracker(" -A45 scripts/sdlc.py | head -90; grep -n "_unavailable\|unavailable()" scripts/sdlc.py | head; sed -n 6990,7065p scripts/sdlc.py
Exit: 0
Output:
        tree = Path(_git(path, "rev-parse", "--show-toplevel") or path)
        name, rel = path.name, f"{work_rel(root)}/{path.name}"
        report.update(change=name, worktree=str(tree))
        text = (path / "intent.md").read_text(encoding="utf-8")
        stage = (frontmatter_list(text, "stage") or [""])[0]
        reached = (frontmatter_list(text, "dropped_at") or [""])[0]
        if stage != "dropped":
            reached = stage if stage in REACHED else "unknown"
        elif reached not in REACHED:
            reached = _reached_before(tree, f"{rel}/intent.md")
        report["reached"] = reached

        if stage == "shipped" and (why := _undroppable(main_root(root), name)):
            report["refusals"].append(why)
        elif stage == "shipped" and (url := proposals(main_root(root))[name].get("url")):
            report["pull_request"] = url
        if _git(tree, "branch", "--show-current") != name:
            report["refusals"].append(f"{tree} isn't on {name}'s branch: drop it from its worktree")
        if not dropped_reason(text):
            report["refusals"].append(

### Call 33

Command:
    sed -n 1250,1500p tests/test_modules.py; grep -rn "closing\b.*_git\|_push_change\|commit-tree\|_pr_commit" tests/*.py | grep -v "test_pull_request.py" | cut -c1-200 | head -30
Exit: 0
Output:
    def _given_git_env(call: ast.Call) -> bool:
    tests/test_modules.py:1577:    ("closing.py", "_push_change"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    tests/test_modules.py:1579:    ("closing.py", "_pr_commit"): ["{'GIT_AUTHOR_DATE': proposed}"],
    tests/test_modules.py:1600:    ("closing.py", "_push_change"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    tests/test_modules.py:1601:    ("closing.py", "_git_bytes"): ["sdlc.git_env(env)"],
    tests/test_modules.py:1671:    ("closing.py", "_push_change"): [
    tests/test_modules.py:1675:    ("closing.py", "_git_bytes"): [("git_env", "env"), ("run", "sdlc.git_env(env)")],
    tests/test_modules.py:1676:    ("closing.py", "_pr_tree"): [("_git_bytes", "env")],
    tests/test_modules.py:1677:    ("closing.py", "_pr_commit"): [("_git_bytes", "dated")],
    tests/test_skills.py:724:    `_push_change()`'s, forced only by a lease that names a commit; or another caller of that."""
    tests/test_skills.py:727:    leased = _function(_defining(sources, "_push_change"), "_push_change")
    tests/test_skills.py:730:        faults.append(f"pushes in the core, in _push() and in _push_change(): {found}")
    tests/test_skills.py:735:        faults.append("_push_change() forces without its lease")
    tests/test_skills.py:736:    if callers := _callers_of(sources, "_push_change") - {"_propose"}:
    tests/test_skills.py:737:        faults.append(f"_push_change() is called by {sorted(callers)}")
    tests/test_skills.py:762:                          "\ndef _wait(c: _Close) -> int:\n    _push_change()\n")),
    tests/test_skills.py:779:    `git.push` names them, behind the question each already asks. `_push_change()` (527), leased,
    tests/test_skills.py:792:    assert _callers_of(sources, "_push_change") == {"_propose"}

### Call 34

Command:
    sed -n 340,430p tests/conftest.py; sed -n 495,556p tests/conftest.py; grep -n "def proposal" -A62 scripts/trackers/github.py; grep -n "def next_version" -B4 -A22 scripts/sdlc.py; grep -n "def retro_due" -A12 scripts/sdlc.py; grep -n "PREPARED_REF =\|AFTER_BUMP_TIMEOUT =\|IMPACTS =" scripts/sdlc.py; grep -n "def trunk_refusal" -A16 scripts/sdlc.py
Exit: 0
Output:
    193:IMPACTS = ("major", "minor", "patch", "none")
    8848:AFTER_BUMP_TIMEOUT = 600
    8851:PREPARED_REF = "sdlc-prepared"
    803:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    804-    """Why a command that moves or reads the base branch can't run here, or None. Every command
    805-    that writes asks this before anything else, so nothing is half made on a branch that isn't
    806-    there."""
    807-    if not trunk:
    808-        return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
    809-    if _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
    810-        return f"base branch {trunk!r} doesn't exist here (git.base, {source}); set {TRUNK_KEY}"
    811-    return None
    812-
    813-
    814-def template_path(root: Path, name: str) -> tuple[Path, str]:
    815-    """The template `new` scaffolds `name` from: the host's, else the plugin's."""
    816-    host = root / HOST_DIR / "templates" / name
    817-    return (host, "host") if host.is_file() else (TEMPLATE_DIR / name, "plugin")
    818-
    819-

### Call 35

Command:
    grep -n "Unreleased\|Release due\|/sdlc:release" skills/*/SKILL.md skills/*/*.md | cut -c1-240; grep -n "land = \"pr\"\|sdlc-proposals\|git.land" -r docs skills README.md guide defaults plugins/factory/README.md | cut -c1-160; sed -n 50,64p docs/FEATURES.md; sed -n 100,108p docs/FEATURES.md; sed -n 90,102p docs/REFERENCE.md; ls evals 2>/dev/null | head -30; sed -n 1,60p scripts/closing.py >/dev/null; grep -n "six\|Six" docs/CONTRIBUTING.md docs/PROCESS.md | head
Exit: 0
Output:
    base = "master"                             # optional: the branch changes start from and land on; unset = detected
    attribution = false                         # unset until setup asks: false hides the agent's lines, true keeps them
    land = "local"                              # the default: close lands on the local base branch; "pr" = through a pull request
    push = ["close", "release"]                 # optional: the steps that push main, inside their own approval; unset = both with archive.target github, else []
    nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remote; 0 = off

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
    docs/CONTRIBUTING.md:103:On macOS, `conftest.py` also starts the git a test process runs by `posix_spawn`, not fork and
    docs/CONTRIBUTING.md:190:less than it says. It comes in six shapes:
    docs/CONTRIBUTING.md:223:Six tables in `scripts/run_records.py` declare what the plugin's records go through, each once,

### Call 36

Command:
    sed -n 1500,1800p tests/test_modules.py
Exit: 0
Output:
    # 163: the factory's records, read in core through one pure module.
    RECORDS_PY = ROOT / "scripts" / "run_records.py"
    BOARD_PY = ROOT / "scripts" / "board.py"
    RETRO_PY = ROOT / "scripts" / "retro.py"

    # R3: every copy of the factory's record parsing, in the module.
    RECORD_NAMES = {
        # regexes
        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
        "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
        "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
        "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",
        # constants and paths
        "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
        "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
        "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
        "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",

### Call 37

Command:
    cat tests/round_gate.py | sed -n 1,80p; grep -n "test_pull_request\|test_release" -r tests/round_gate.py check.sh pyproject.toml; sed -n 130,145p skills/status/SKILL.md; sed -n 236,250p skills/status/SKILL.md; sed -n 14,60p skills/publish/SKILL.md; sed -n 380,430p docs/CONTRIBUTING.md; grep -n "cmd_release" -r tests scripts docs AGENTS.md evals | grep -v "tests/test_release\|tests/test_push" | cut -c1-200
Exit: 0
Output:
      completed), `green` (all completed, none red) or `unknown` (no runs, or it couldn't read them,
      always with a `why`); never `red` for what it couldn't read. Each run is `{name, status,
      conclusion, url}`. `base_ci()` calls it, for `status`, ship's `preflight` and its question, and
      caches the reading in `sdlc-ci.json` in the git common dir (`CI_CACHE`). A tracker without it
      reads no CI, and nothing new is shown.

    A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
    first two, and close refuses a tracker without them by name:

    tests/test_deprecations.py:100:    code = sdlc.cmd_release(root, **kw)
    tests/test_skills.py:799:    assert callers == {"cmd_publish", "_step_push", "cmd_release"}, callers
    tests/test_skills.py:801:    for name in ("_close_preview", "cmd_release"):
    tests/test_nits.py:296:    assert sdlc.cmd_release(root, check_only=True) == 0
    tests/test_modules.py:1407:    "cmd_lookup", "cmd_accept", "cmd_gate", "_host_scope", "_run_host_cases", "cmd_release",
    scripts/closing.py:32:`cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    scripts/sdlc.py:9626:def cmd_release(
    scripts/sdlc.py:9952:    return cmd_release(root, args.check, args.version, args.metrics, args.unit)
    scripts/retro.py:4799:# A release's commit, as `cmd_release` words it.
    AGENTS.md:210:`Close` commit on `main`'s first-parent line. `cmd_release` takes every tracked file it changed
    AGENTS.md:466:  `_push()`, never forced, is called only by `cmd_publish`, and by `cmd_close` and `cmd_release`

### Call 38

Command:
    cat > .sdlc/work/534-release-through-a-pull-request/plan.md <<'EOF'
    ---
    id: 534
    slug: release-through-a-pull-request
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 534 — Release lands through a pull request when the repo lands changes that way · plan

    ## Files to change

    **Code**

    - `scripts/run_records.py`: `RELEASE_LIFECYCLE` and `release_state()`, which asks
      `proposal_state()`. Guards: `begins` (no release in flight), `refreshes`, `finishes`.
    - `scripts/sdlc.py`:
      - beside `PROPOSALS`: `RELEASE_RECORD`, `RELEASE_BRANCH`, the reader `release_proposal()` and
        `release_said()`, `status`'s words.
      - `_base_land()`: `[git] land` from the base branch's commit (`_config_at()`), for release and
        publish.
      - `cmd_release()` split: `_release_plan()` works out the plan and its report into a `_Release`;
        `_release_edits()` lists the steps that edit files (`_run_release_command()` is the one place
        they run a host command); `_restore_release()` puts the checkout back. Both endings call these.
      - `cmd_publish()` and `_publish_unit()`: one shared test of a base past an unpushed tag.
      - `print_status()`, `_print_units()`: the release in flight in place of the next-release line.
    - `scripts/closing.py`: the pull request's ending, from `_release_pr()` down, on a `_ReleasePr` that
      has the attributes close's readers use. Reused as they are: `_read_base()`, `_remote_tip()`,
      `_local_ahead()`, `_move_base()`, `_held_here()`, `_replayed()`, `_git_bytes()`, `_seen()`,
      `_commands_key()`, `_push_plan()`, `_push()`, `_main_lock()`. `_push_change()` accepts
      `sdlc-release` too, and an empty commit deletes the branch.

    **Skills**

    - `skills/release/SKILL.md`, `skills/release/pull-request.md` (new), `skills/status/SKILL.md`,
      `skills/publish/SKILL.md` (one clause: a base past the tag).

    **Tests**

    - `tests/test_release_pull_request.py` (new), `tests/test_release_lifecycle.py` (new).
    - `tests/test_skills.py`: the push guards and R18. `tests/test_modules.py`: registrations.
      `tests/test_proposal_lifecycle.py`: `release_state()` in `PASSES_ON`.

    **Docs**

    - `docs/REFERENCE.md`, `docs/PROCESS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `README.md`,
      `AGENTS.md`, and the docstring of `closing.py`.
    - `checks.md` (new): R22.

    ## Work order

    1. **The split.** `cmd_release()` into the plan, the edits and the local ending, no behaviour
       change. The three existing release test files stay green, unedited.
    2. **Propose and wait.** The lifecycle table, the record, the way chosen, the refusals, the push's
       new name, the commit off an index of its own, the checkout put back, the pull request, the wait.
       R2 to R8.
    3. **Remake.** The base moved, another plan, `--approved`, kept flags, closed and proposed afresh.
       R9, R15.
    4. **Finish.** The shape, late changes, tags, notes, the tag's push, the branch's removal, stops at
       each step, units. R7, R10 to R14, R16.
    5. **What is said.** `--check` and its questions, `status`, the lifecycle tests. R17, R19, R20.
    6. **Publish.** R21.
    7. **Skill, policy and docs.** R18, R22, the push guards, the diagrams and the restated lists.

    ## Tests

    In `tests/test_release_pull_request.py` unless named. Each requirement gets a broken run.

    - R1: `git` and `gh` spied on over a local `--check` and run; the three existing files.
    - R2: `land` committed and not, an unknown value, a release finished after the key goes back.
    - R3, R4: compared with a local release of a copy of the repo; the checkout before and after.
    - R5: one parametrized refusal test. R6: the push called with each name and lease.
    - R7: stopped before and after each write, on the way to proposing and to finishing.
    - R8, R9, R15: the open, moved, changed, closed and reopened states.
    - R10 to R14, R16: merged by `_merge()` in each shape, with a base that moves around it.
    - R17, R19: `--check` compared before and after in each state; `status` by state with `gh` counted.
    - R18: `tests/test_skills.py`. R20: `tests/test_release_lifecycle.py`, `tests/test_lifecycles.py`,
      `tests/test_proposal_lifecycle.py`. R21: publish with units and without. R22: `checks.md`.

    ## Decisions taken while planning

    - **What the record keeps of a push that never went.** A remake that stops before its push leaves
      GitHub holding the earlier commit, which can still merge. The record keeps that commit's own plan
      (`was`) until the push goes, so the finish tags what merged and not what was about to replace it.
    - **`moved` holds the plan too.** `stale` is a moved base, an unfinished push, or a plan other than
      the approved one, so one state answers for `--version` and `--unit` naming another release.
    - **Host commands aren't run again for a commit already made** for the same base and plan: a rerun
      after a stop pushes that commit.

    ## Rollback

    `git revert` covers the code. It doesn't cover a release in flight in a host with `land = "pr"`:
    its pull request and `sdlc-release` stay on GitHub, and `sdlc-release.json` and
    `refs/sdlc/proposed/sdlc-release` in the git common dir. Close the pull request, then `git push
    <remote> :sdlc-release`, `rm "$(git rev-parse --git-common-dir)/sdlc-release.json"` and `git
    update-ref -d refs/sdlc/proposed/sdlc-release`. One already merged keeps its commit on the base
    branch: tag it with `git tag -a <tag> <commit>`. A tag already pushed stays pushed.
    EOF
    sed -n 4790,4830p scripts/retro.py; sed -n 8895,8912p scripts/sdlc.py
Exit: 0
Output:
    # A dropped change's record on main: a merge that keeps main's tree (`_drop_record`).
    DROP_PREFIX = "Drop "
    # The commits setup and uninstall make on the base branch: setup's by `setup-commit` behind its
    # yes (436), uninstall's by hand, as its skill words it. A
    # subject ending in a space is a prefix (refresh names the plugin's version after it). The
    # retrospective reads them as the plugin's own commits, never a workaround (`_workarounds()`).
    SETUP_SUBJECTS = (
        "Set the repo up for the sdlc plugin",
        "Refresh the sdlc setup for ",
        "Remove the sdlc plugin's setup",
    )
    # Where a change starts, as close keeps it: the base branch's tip before the merge, in a ref of
    # its own between close's runs (so a rerun after the fast-forward still knows it), then as a
    # trailer on the `Close` commit, the ref going with the branch.
    BASE_REF = "refs/sdlc/base/"
    BASE_KEY = "Sdlc-Base"
    # An intent's H1 is `# NNN — Title`; the notes carry the id once, in their own column.
    TITLE_ID_RE = re.compile(r"^\d{3,}\s*[—–-]\s*")

### Call 39

Command:
    mkdir -p "$TMPDIR/b534" && cat > "$TMPDIR/b534/split.py" <<'PYEOF'
    import re, sys
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text(encoding="utf-8")
    start = s.index("def cmd_release(\n")
    end = s.index('@command(\n    "release",\n')
    new = '''class _Release:
        """What a release's two endings share: the units it makes (`picks`, each with its version, tag,
        notes and commands) and the report every step writes into. `holders` is where each pick's
        `prepared` and `note_error` go: the report itself for the implicit unit, as before units, else
        the unit's own entry under `units`."""

        def __init__(
            self, home: Path, cfg: dict, picks: list[dict], report: dict, holders: list[dict]
        ) -> None:
            self.home, self.cfg, self.picks, self.report = home, cfg, picks, report
            self.holders = holders
            self.created: list[str] = []  # files its edits wrote that weren't there

        @property
        def subject(self) -> str:
            """The release commit's: `Release X.Y.Z`, or `Release <name> <v>, …` with units."""
            named = [f"{p['name']} {p['next']}" if p["name"] else p["next"] for p in self.picks]
            return "Release " + ", ".join(named)


    def _release_plan(
        home: Path, cfg: dict, refused: list[str], version: str | None, unit: str | None, metrics: bool
    ) -> _Release:
        """What a release would make, its report's `refusals` holding why it can't, `refused` first:
        read-only. The plan is shown with a refusal found only once it was made (its tag exists, a
        command's brace), and not with one found before."""
        named = named_units(cfg)
        u = unreleased(home, cfg)
        github = ids_mode(home, cfg) == "github"
        refusals = list(refused)
        held: list[str] = []
        early = list(refusals)
        if named:
            picks, said, held = _pick_units(home, cfg, u, unit, version, github)
            refusals += said
        else:
            if unit is not None:
                refusals.append("--unit needs [[release.unit]] in .sdlc/config.toml")
            implicit = release_units(cfg)[0]
            pick, said = _plan_unit(
                home, implicit, u, version, deprecations(home, cfg)["shims"], github
            )
            refusals += said
            picks = [pick] if pick else []
            early += [r for r in said if pick is None]
        # Every picked unit's version files, then the changelogs, each once; the implicit unit's
        # even when refused, as before units.
        shown = picks if named else [{"unit": release_units(cfg)[0]}]
        files = list(dict.fromkeys(f for p in shown for f in p["unit"]["version_files"]))
        files += list(dict.fromkeys(p["unit"]["changelog"] for p in shown if p["unit"]["changelog"]))
        changes: list[dict] = []
        for p in picks:
            changes += [c for c in p["changes"] if c not in changes]
        report: dict = {
            "version": u["version"],
            "next": None,
            "tag": None,
            "files": files,
            "changes": _lean(changes if named else u["changes"], metrics),
            "notes": "",
            "refusals": refusals,
            "done": [],
            "skipped": [],
            "undo": None,
        }
        holders = [report] * len(picks)
        if named:
            report["units"] = holders = [_unit_entry(p) for p in picks]
            report["held"] = held
            report["untouched"] = [c["name"] for c in u["untouched"]]
        if picks and not (refusals if named else early):
            tags = [p["tag"] for p in picks]
            report["undo"] = f"git tag -d {' '.join(tags)} && git reset --keep HEAD~1"
            if named:
                report["notes"] = "\\n\\n".join(f"{p['name']} {p['next']}:\\n{p['notes']}" for p in picks)
            else:
                (p,) = picks
                report.update(next=p["next"], tag=p["tag"], notes=p["notes"])
                report.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
            if any("after_bump" in p for p in picks):
                report["untracked"] = []
            report["push"] = closing._push_plan(home, cfg, "release")
        return _Release(home, cfg, picks, report, holders)


    def _unit_entry(p: dict) -> dict:
        """One picked unit as the report's `units` shows it."""
        entry = {k: p[k] for k in ("name", "version", "next", "bump", "tag")}
        log = p["unit"]["changelog"]
        entry["files"] = [*p["unit"]["version_files"], *([log] if log else [])]
        entry["changes"] = [c["name"] for c in p["changes"]]
        entry["notes"] = p["notes"]
        entry.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
        return entry


    # ------------------------------------------------ the steps that edit files, for either ending


    def _step_label(p: dict, step: str) -> str:
        return f"{p['name']}: {step}" if p["name"] else step


    def _release_edits(rel: _Release) -> list[tuple[str, object]]:
        """The steps that leave the release's files as its commit holds them, each its name and a call
        that returns why it failed, or None: the version files, the changelogs, `after_bump`, then
        `prepare`. The two that run a host's command put everything back when they fail."""
        logs: dict[str, list[dict]] = {}
        for p in rel.picks:
            if p["unit"]["changelog"]:
                logs.setdefault(p["unit"]["changelog"], []).append(p)
        pairs = list(zip(rel.picks, rel.holders, strict=True))
        return [
            *((_step_label(p, "version files"), partial(_bump_files, rel, p)) for p in rel.picks),
            *(("changelog", partial(_add_section, rel, f, mine)) for f, mine in logs.items()),
            *((_step_label(p, "after bump"), partial(_after_bump, rel, p))
              for p in rel.picks if "after_bump" in p),
            *((_step_label(p, "prepare"), partial(_prepare, rel, p, h))
              for p, h in pairs if "prepare" in p),
        ]  # fmt: skip


    def _bump_files(rel: _Release, p: dict) -> None:
        for rel_path in p["unit"]["version_files"]:
            path = rel.home / rel_path
            text = path.read_bytes().decode("utf-8")
            path.write_bytes(write_version(text, p["next"]).encode("utf-8"))


    def _add_section(rel: _Release, rel_path: str, mine: list[dict]) -> None:
        """Add this release's section to one changelog. Several units naming one file each get their
        own, named `<name> <version>`, in config order from the top: each goes right after the
        marker, so the last is first."""
        shared = sum(1 for x in release_units(rel.cfg) if x["changelog"] == rel_path) > 1
        path = rel.home / rel_path
        if not path.is_file():
            rel.created.append(rel_path)
        text = path.read_bytes().decode("utf-8") if path.is_file() else "# Changelog\\n"
        today = date.today().isoformat()
        for p in reversed(mine):
            heading = f"{p['name']} {p['next']}" if shared and p["name"] else p["next"]
            text = with_changelog(text, changelog_section(rel.home, heading, p["notes"], today))
        path.write_bytes(text.encode())


    def _restore_release(rel: _Release, built: bool = False) -> None:
        """Put the release's files back as HEAD has them, so a rerun finds the base branch clean and
        the same release to make. A new file `after_bump` staged is left untracked and listed,
        whichever step failed: only the release's own files are, never what `prepare` built. Once a
        commit off the checkout holds them (`built`), each file HEAD lacks goes from the disk instead,
        where it would stop the fast-forward that brings that commit in."""
        home, report = rel.home, rel.report
        _put_back(home, report["files"])
        gone = list(rel.created)
        if built and report["files"]:
            out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *report["files"])
            known = set((out or "").split("\\0"))
            gone += [f for f in report["files"] if f not in known]
        for rel_path in gone:
            (home / rel_path).unlink(missing_ok=True)
        if "untracked" in report:
            now = _untracked(home)
            left = {p for p in report["files"] if p in now}
            report["untracked"] = sorted(set(report["untracked"]) | left)


    def _run_release_command(home: Path, command: str, what: str) -> tuple[str, str | None]:
        """(what a host's `after_bump` or `prepare` printed, why it failed, or None)."""
        try:
            ran = subprocess.run(
                _sh(command), cwd=home, capture_output=True, encoding="utf-8", errors="replace",
                timeout=AFTER_BUMP_TIMEOUT, stdin=subprocess.DEVNULL, env=host_env(),
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return "", f"{what} timed out after {AFTER_BUMP_TIMEOUT}s"
        except OSError as e:
            return "", f"{what} didn't run: {e}"
        if ran.returncode != 0:
            why = ran.stderr.strip()[:500] or "no output"
            return "", f"{what} exited {ran.returncode}: {why}"
        return ran.stdout, None


    def _release_key(p: dict, key: str) -> str:
        return f"release.unit {p['name']}: {key}" if p["name"] else f"release.{key}"


    def _tracked_changes(home: Path) -> list[str]:
        """Each tracked file changed now, against HEAD, so one a command staged is seen as well as one
        it only changed."""
        out = _git(home, "diff", "--name-only", "-z", "HEAD") or ""
        return [p for p in out.split("\\0") if p]


    def _after_bump(rel: _Release, p: dict) -> str | None:
        """Run the unit's `after_bump`. The checkout had no uncommitted tracked changes
        (`_release_refusals`), so every tracked file changed now beyond the release's own is the
        command's. New untracked files are listed, never committed: they may be anything the command
        leaves behind."""
        home, report = rel.home, rel.report
        before = _untracked(home)
        _, err = _run_release_command(home, p["after_bump"], _release_key(p, "after_bump"))
        report["files"] += [f for f in _tracked_changes(home) if f not in report["files"]]
        if err:
            _restore_release(rel)
        # After restoring, which leaves a new file the command staged untracked.
        report["untracked"] = sorted(set(report["untracked"]) | (_untracked(home) - before))
        return err


    def _prepare(rel: _Release, p: dict, holder: dict) -> str | None:
        """Run the unit's `prepare`: a build, never part of the release commit, so every tracked file
        it changes is put back and refused, and the commit still holds only what the release meant."""
        home, report = rel.home, rel.report
        before = set(_tracked_changes(home))
        # The release's own files are changed already, so a further edit shows only in their text.
        held = {f: _read_bytes(home / f) for f in report["files"]}
        what = _release_key(p, "prepare")
        said, err = _run_release_command(home, p["prepare"], what)
        others = set(_tracked_changes(home)) - before - set(report["files"])
        touched = sorted(others | {f for f, b in held.items() if _read_bytes(home / f) != b})
        if others:
            _put_back(home, sorted(others))
        if touched:
            err = err or (
                f"{what} changed tracked files: {', '.join(touched)}; build into an "
                "untracked or ignored path"
            )
        if err:
            _restore_release(rel)
            return err
        holder["prepared"] = _tail(said)
        return None


    def _note_prepared(home: Path, tag: str, holder: dict) -> None:
        """Keep what `prepare` printed on the tag, for publish to show. The tag exists by now, so a
        failure can't stop a release that a rerun would refuse: it is said, and publish shows nothing
        prepared."""
        text = holder.get("prepared") or "(no output)"
        if err := _git_err(home, "notes", "--ref", PREPARED_REF, "add", "-f", "-m", text, tag):
            holder["note_error"] = err


    def _tag_all(home: Path, tags: list[tuple[str, str]], at: str) -> str | None:
        """Make each `(tag, notes)` on the commit `at`: why not, or None. None is left half made: one
        that fails takes the ones made before it with it."""
        made: list[str] = []
        for name, notes in tags:
            if err := _git_err(home, "tag", "-a", name, "-m", name, "-m", notes, at):
                for t in made:
                    _git_err(home, "tag", "-d", t)
                return err
            made.append(name)
        return None


    # ------------------------------------------------ the release


    def cmd_release(
        root: Path,
        check_only: bool = False,
        version: str | None = None,
        metrics: bool = False,
        unit: str | None = None,
    ) -> int:
        """Bump the version files, add the changelog section, commit `Release X.Y.Z` and tag it. All
        local: undone with `git tag -d` and `git reset --keep HEAD~1` until publish pushes it. Every
        refusal is found before anything is written. In a repo with units, every unit with something
        to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
        each with its own tag."""
        home = main_root(root)
        cfg, _, parsed = load_config(home)
        refused = _release_refusals(root, home, cfg)
        if not parsed:
            refused.append(f"{HOST_DIR}/config.toml won't parse")
        rel = _release_plan(home, cfg, refused, version, unit, metrics)
        report, refusals = rel.report, rel.report["refusals"]

        def emit(code: int) -> int:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return code

        if refusals or not rel.picks:
            return emit(1)

        def commit() -> str | None:
            err = _git_err(home, "add", "--", *report["files"]) or _git_err(
                home, "commit", "-q", "-m", rel.subject, "-m", report["notes"]
            )
            if err:
                _restore_release(rel)
            return err

        def tag() -> str | None:
            return _tag_all(home, [(p["tag"], p["notes"]) for p in rel.picks], "HEAD")

        prepared = [(p, h) for p, h in zip(rel.picks, rel.holders, strict=True) if "prepare" in p]
        steps = [
            *_release_edits(rel),
            ("commit", commit),
            *TAGSTEPS,
            *((_step_label(p, "note"), partial(_note_prepared, home, p["tag"], h))
              for p, h in prepared),
        ]  # fmt: skip
        # In this plugin's repo, what release's question says of the skills' cases: advice, never a
        # refusal.
        if (cases := _release_cases(home)) is not None:
            report["cases"] = cases
        if check_only:
            report["skipped"] = [f"{name} (--check)" for name, _ in steps]
            return emit(0)
        for i, (name, step) in enumerate(steps):
            if err := step():
                report["skipped"] = [n for n, _ in steps[i:]]
                refusals.append(f"{name} failed: {err}")
                return emit(1)
            report["done"].append(name)
        if report["push"]["on"]:
            # The release is made either way: a push that fails is said, and publish finishes it.
            trunk = cfg["git"]["base"]
            for ref in (f"refs/heads/{trunk}", *(f"refs/tags/{p['tag']}" for p in rel.picks)):
                if err := closing._push(home, report["push"]["remote"], ref):
                    report["push_failed"] = f"{err}; /sdlc:publish pushes it"
                    break
            else:
                report["done"].append("push")
        # With the new tag counted: a release is the usual moment a retrospective falls due.
        report["retro_due"] = retro_due(home, cfg)
        return emit(0)


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    echo ok; grep -n "^from functools\|^import\|^from" scripts/sdlc.py | head -40; grep -n "_after_bump\b\|def _prepare\b\|_release_key\|_step_label\|_bump_files\|class _Release" scripts/*.py | head; grep -n '"tag"' tests/test_release.py tests/test_release_units.py | head -20; grep -n '"done"\]' tests/test_release*.py
Exit: 0
Output:
    tests/test_release_units.py:524:        assert "push" in out["done"] and "push_failed" not in out
    tests/test_release_units.py:530:        assert "push" not in out["done"]
    tests/test_release.py:345:    assert _state(root) == before and out["done"] == []
    tests/test_release.py:370:    assert out["done"] == ["version files", "commit", "tag"]
    tests/test_release.py:531:    assert out["done"] == ["version files", "after bump", "commit", "tag"]
    tests/test_release.py:552:    assert out["done"] == ["version files"]
    tests/test_release.py:594:    assert out["done"] == ["push main", "push tag", "publish command", "push notes"]
    tests/test_release.py:599:    assert code == 0 and out["done"] == [], "a rerun after success does nothing"
    tests/test_release.py:620:    assert code == 1 and out["done"] == ["push main", "push tag"]
    tests/test_release.py:624:    assert code == 0 and out["done"] == ["publish command", "push notes"]
    tests/test_release.py:659:    assert code == 0 and out["done"] == ["push main", "push tag", "publish command", "push notes"]
    tests/test_release.py:662:    assert code == 0 and out["done"] == [] and "push notes (already done)" in out["skipped"]
    tests/test_release.py:676:    assert out["done"] == ["push main", "push tag", "publish command"]
    tests/test_release.py:694:    assert "publish command (already done)" in out["skipped"] and out["done"] == []
    tests/test_release.py:709:    assert out["done"] == ["push notes"], "the merged notes go back to the remote"
    tests/test_release.py:718:    assert code == 0 and out["done"] == ["push main", "push tag"]
    tests/test_release.py:838:    assert out["done"] == ["version files", "prepare", "commit", "tag", "note"]
    tests/test_release.py:858:    assert out["done"] == ["version files", "after bump", "prepare", "commit", "tag", "note"]
    tests/test_release.py:916:    assert out["done"] == ["version files", "commit", "tag"]
    tests/test_release.py:936:    assert out["prepared"] == "pkg-0.4.3.tgz" and out["done"][-2:] == [

### Call 40

Command:
    cd "$(git rev-parse --show-toplevel)" && python3 - <<'EOF'
    import os
    from pathlib import Path
    f = Path(os.environ["TMPDIR"])/"b534/split.py"
    t = f.read_text()
    a = t.index("def _tag_all("); b = t.index("# ------------------------------------------------ the release\n")
    t = t[:a] + '''def _make_tag(home: Path, made: list[str], name: str, notes: str, at: str = "HEAD") -> str | None:
        """Tag the commit `at` with a unit's notes: why not, or None. No release is left half tagged:
        one that fails takes the ones this run `made` before it with it."""
        if err := _git_err(home, "tag", "-a", name, "-m", name, "-m", notes, at):
            for tag in made:
                _git_err(home, "tag", "-d", tag)
            made.clear()
            return err
        made.append(name)
        return None


    ''' + t[b:]
    t = t.replace('''    def tag() -> str | None:
            return _tag_all(home, [(p["tag"], p["notes"]) for p in rel.picks], "HEAD")

    ''', '''    made: list[str] = []
    ''')
    t = t.replace('''        *TAGSTEPS,
    ''', '''        *((_step_label(p, "tag"), partial(_make_tag, home, made, p["tag"], p["notes"]))
              for p in rel.picks),
    ''')
    f.write_text(t)
    EOF
    python3 "$TMPDIR/b534/split.py" && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text(encoding="utf-8")
    s = s.replace("from contextlib import contextmanager, nullcontext, suppress\nfrom datetime import UTC, date, datetime, timedelta\n", "from contextlib import contextmanager, nullcontext, suppress\nfrom datetime import UTC, date, datetime, timedelta\nfrom functools import partial\n", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    p = Path("tests/test_modules.py"); s = p.read_text(encoding="utf-8")
    old = '''"_run_host_cases", "cmd_release",
        "cmd_publish",'''
    assert old in s
    s = s.replace(old, '''"_run_host_cases",
        "_run_release_command", "cmd_publish",''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format scripts/sdlc.py tests/test_modules.py && uv run --group dev ruff check scripts tests && uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_modules.py tests/test_deprecations.py tests/test_nits.py 2>&1 | tail -8
Exit: 0
Output:
    Traceback (most recent call last):
      File "<tmp>//b534/split.py", line 340, in <module>
        p.write_text(s, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'
    Using CPython 3.14.11
    Creating virtual environment at: .venv
    Installed 12 packages in 17ms
    2 files left unchanged
    All checks passed!

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    363 passed in 22.74s

### Call 41

Command:
    uv run --group dev python "$TMPDIR/b534/split.py" && uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text(encoding="utf-8")
    if "from functools import partial" not in s:
        s = s.replace("from datetime import UTC, date, datetime, timedelta\n", "from datetime import UTC, date, datetime, timedelta\nfrom functools import partial\n", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    p = Path("tests/test_modules.py"); s = p.read_text(encoding="utf-8")
    old = '''"_run_host_cases", "cmd_release",
        "cmd_publish",'''
    assert old in s
    s = s.replace(old, '''"_run_host_cases",
        "_run_release_command", "cmd_publish",''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format scripts/sdlc.py tests/test_modules.py && uv run --group dev ruff check scripts tests && uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_modules.py tests/test_deprecations.py tests/test_nits.py 2>&1 | tail -20; git status --short
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    363 passed in 21.40s
     M scripts/sdlc.py
     M tests/test_modules.py
    ?? .sdlc/work/534-release-through-a-pull-request/
    [This command modified 2 files you've previously read: scripts/sdlc.py, tests/test_modules.py. Call Read before editing.]

### Call 42

Command:
    cat > tests/test_release_pull_request.py <<'EOF'
    """A release landing through a pull request (534): `[git] land = "pr"`. The remote, the fake `gh` and
    the merges GitHub makes are `test_pull_request.py`'s; a landed change is built as `test_release.py`
    builds one."""

    from __future__ import annotations

    import json
    import shlex
    import shutil
    import subprocess
    from pathlib import Path

    import pytest
    import test_pull_request as pr
    import test_release as rel

    sdlc, closing = pr.sdlc, pr.sdlc.closing
    fake, remote = pr.fake, pr.remote
    _git, _merge, _refs = pr._git, pr._merge, pr._refs
    BRANCH = "sdlc-release"
    REF = f"refs/sdlc/proposed/{BRANCH}"
    VERSIONS = '[release]\nversion_files = ["pkg.json"]\n'
    UNITS = """\
    [release]
    tag = "{name}/v{version}"

    [[release.unit]]
    name = "reader"
    paths = ["reader/"]
    version_files = ["reader/pkg.json"]

    [[release.unit]]
    name = "writer"
    paths = ["writer/"]
    version_files = ["writer/pkg.json"]
    """


    def _config(land: str | None = "pr", more: str = VERSIONS) -> str:
        return pr.GITHUB + (f'[git]\nland = "{land}"\n' if land else "") + more


    def _repo(tmp_path: Path, config: str | None = None, files=("pkg.json",), tags=("v0.4.2",)) -> Path:
        """A repo at 0.4.2, tagged, with one minor change landed since, its remote holding it all."""
        root = pr._repo(tmp_path, config or _config())
        for name in files:
            (root / name).parent.mkdir(exist_ok=True)
            (root / name).write_text(rel.PKG.replace("{v}", "0.4.2"), encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a version")
        for tag in tags:
            _git(root, "tag", "-a", tag, "-m", tag)
        if files == ("pkg.json",):
            rel._close(root, "001-thing", "minor", "A thing")
        _git(root, "push", "-q", "origin", "main", "--tags")
        return root


    def _units(tmp_path: Path) -> Path:
        """Two units, each with a change of its own landed since its tag."""
        files = ("reader/pkg.json", "writer/pkg.json")
        root = _repo(tmp_path, _config(more=UNITS), files, ("reader/v0.4.2", "writer/v0.4.2"))
        _touching(root, "001-read", "reader/read.txt", "minor")
        _touching(root, "002-write", "writer/write.txt", "patch")
        _git(root, "push", "-q", "origin", "main")
        return root


    def _touching(root: Path, name: str, path: str, impact: str) -> None:
        """A landed change whose diff is `path`."""
        rel._ship(root, name, impact)
        (root / path).write_text("the change\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "--amend", "--no-edit")
        _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
        _git(root, "commit", "-q", "-m", f"Close {name}")


    def _release(root: Path, capsys, **flags) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.cmd_release(root, **flags)
        return code, json.loads(capsys.readouterr().out)


    def _check(root: Path, capsys, **flags) -> dict:
        code, out = _release(root, capsys, check_only=True, **flags)
        assert code == 0, out
        return out


    def _yes(root: Path, capsys, **flags) -> dict:
        """A release as the skill runs it: `--check`, then the run with what its question named."""
        shown = _check(root, capsys, **flags)
        assert shown["asks"] is True, shown
        code, out = _release(root, capsys, approved=shown["approves"], **flags)
        assert code == 0, out
        return out


    def _refused(root: Path, capsys, *said: str, **flags) -> dict:
        code, out = _release(root, capsys, **flags)
        told = " ".join(out["refusals"])
        assert code == 1 and all(s in told for s in said), out
        return out


    def _record(root: Path) -> dict | None:
        path = root / ".git" / "sdlc-release.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


    def _tags(repo: Path) -> dict[str, str]:
        """Each tag and the commit it names."""
        names = _git(repo, "tag").splitlines()
        return {t: _git(repo, "rev-parse", f"{t}^{{commit}}") for t in names}


    def _land(root: Path, name: str, impact: str = "patch", title: str = "") -> None:
        """Another change landed on the base branch, here and on the remote."""
        rel._close(root, name, impact, title)
        _git(root, "push", "-q", "origin", "main")


    def _theirs(tmp_path: Path, remote: Path, *names: str) -> None:
        """Changes a teammate landed on the remote's base branch, not fetched here."""
        clone = pr._teammate(tmp_path, remote, f"clone-{len(list(tmp_path.iterdir()))}")
        for name in names:
            impact, _, name = name.rpartition(":")
            rel._close(clone, name, impact or "patch")
        _git(clone, "push", "-q", "origin", "main")


    def _register(root: Path) -> None:
        """A commit on the base branch that is no landed change."""
        _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")
        _git(root, "push", "-q", "origin", "main")


    def _open(fake) -> list[dict]:
        return [p for p in fake()["prs"] if p["state"] == "OPEN"]


    # ---------------------------------------------------------------- which way a release goes

    NEW_KEYS = {"land", "state", "pr", "asks", "question", "preview", "approves"}


    @pytest.mark.parametrize("land", [None, "local"])
    def test_a_local_release_is_as_it_was(tmp_path, fake, remote, capsys, monkeypatch, land) -> None:
        """R1: with the key unset or `local` and nothing in flight, no fetch, no reading of the remote
        or of a pull request, no record, and nothing new in the report."""
        root = _repo(tmp_path, _config(land))
        ran = pr._spied(monkeypatch)
        for flags in ({"check_only": True}, {}):
            code, out = _release(root, capsys, **flags)
            assert code == 0 and not NEW_KEYS & set(out), out
        assert out["done"] == ["version files", "commit", "tag", "push"]
        assert not [a for a in ran if a[0] in ("fetch", "ls-remote", "commit-tree")]
        assert not fake.ran("pr") and not fake.ran("api", "graphql") and _record(root) is None
        assert _tags(remote)["v0.5.0"] == _git(remote, "rev-parse", "main")


    def test_land_is_read_from_the_base_branch_s_commit(tmp_path, fake, remote, capsys) -> None:
        """R2: the committed key decides: a value nobody knows is refused by name with nothing
        written."""
        root = _repo(tmp_path, _config("squash"))
        before = rel._state(root), _refs(remote)
        for flags in ({"check_only": True}, {}):
            _refused(root, capsys, "'squash'", "local and pr", **flags)
        assert (rel._state(root), _refs(remote)) == before and _record(root) is None
        assert not fake()["prs"]
        # Untracked by git's word for it, so the checkout is clean and the commit still says squash.
        (root / ".sdlc" / "config.toml").write_text(_config("pr"), encoding="utf-8")
        _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")
        _refused(root, capsys, "'squash'")


    def test_a_proposed_release_finishes_after_the_key_goes_back(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R2: the record decides, not the key."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH)
        pr._push_theirs(pr._teammate(tmp_path, remote), "main",
                        {".sdlc/config.toml": _config("local")}, "Back to local")  # fmt: skip
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        assert sdlc._base_land(root, sdlc.load_config(root)[0]) == "local"
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "merged", out
        assert _tags(root)["v0.5.0"] == sha and _record(root) is None


    # ---------------------------------------------------------------- proposing

    LOG = VERSIONS + 'changelog = "CHANGELOG.md"\n'
    BUMPED = LOG + (
        "after_bump = \"echo {version} > lock.txt && git add lock.txt && echo x > left.txt\"\n"
        "prepare = \"mkdir -p dist && echo built {version} > dist/out && echo pkg-{version}\"\n"
    )


    def _twin(root: Path, capsys, monkeypatch) -> Path:
        """A copy of the repo released locally from the same commit."""
        twin = root.parent / "twin"
        shutil.copytree(root, twin)
        with monkeypatch.context() as m:
            m.setattr(sdlc, "_base_land", lambda *_: "local")
            m.setattr(closing, "_push", lambda *_: None)
            assert _release(twin, capsys)[0] == 0
        return twin


    @pytest.mark.parametrize("config", [VERSIONS, BUMPED], ids=["plain", "commands"])
    def test_the_first_run_proposes_the_release(
        tmp_path, fake, remote, capsys, monkeypatch, config
    ) -> None:
        """R3: one commit on the base's tip, the message and files a local release makes, pushed alone
        as `sdlc-release`, one pull request with auto-merge by rebase, no base branch moved, no tag
        made, and that said."""
        root = _repo(tmp_path, _config(more=config))
        twin = _twin(root, capsys, monkeypatch)
        base, tags = _git(root, "rev-parse", "main"), _tags(root)
        out = _yes(root, capsys)
        assert out["land"] == "pr" and out["state"] == "proposed", out
        made = _git(remote, "rev-parse", BRANCH)
        assert _refs(remote).splitlines()[:2] == [f"refs/heads/main {base}",
                                                  f"refs/heads/{BRANCH} {made}"]  # fmt: skip
        assert _git(root, "rev-parse", "main") == base == _git(remote, "rev-parse", f"{made}^")
        for what in ("--format=%B", "--format=%T"):
            assert _git(remote, "show", "-s", what, made) == _git(twin, "show", "-s", what, "HEAD")
        assert _tags(root) == tags == _tags(remote)
        (one,) = fake()["prs"]
        assert (one["headRefName"], one["baseRefName"]) == (BRANCH, "main")
        assert one["title"] == "Release 0.5.0" and "- 001 A thing (minor) #1" in one["body"]
        assert one["autoMergeRequest"] == {"mergeMethod": "REBASE"}
        assert out["pr"]["url"] == one["url"] and "No tag was made yet" in out["then"]
        assert "undo" not in out or out["undo"] is None
        assert _git(root, "rev-parse", REF) == made == _record(root)["commit"]


    def test_the_checkout_is_as_it_was_after_a_proposal(tmp_path, fake, remote, capsys) -> None:
        """R4: the same commit out, nothing tracked changed, and each file the commit adds gone from
        the disk, so the fast-forward that brings it back goes through; what the commands left
        untracked is listed."""
        root = _repo(tmp_path, _config(more=BUMPED))
        head = _git(root, "rev-parse", "HEAD")
        out = _yes(root, capsys)
        assert _git(root, "rev-parse", "HEAD") == head and _git(root, "branch") == "* main"
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
        added = _git(remote, "show", "--diff-filter=A", "--name-only", "--format=", BRANCH)
        assert added.splitlines() == ["CHANGELOG.md", "lock.txt"]
        assert not (root / "CHANGELOG.md").exists() and not (root / "lock.txt").exists()
        assert out["untracked"] == ["left.txt"] and (root / "dist" / "out").exists()
        _merge(tmp_path, remote, fake, BRANCH)
        code, out = _release(root, capsys)
        assert code == 0 and (root / "lock.txt").read_text(encoding="utf-8") == "0.5.0\n", out


    @pytest.mark.parametrize("fails", ["after_bump", "prepare", "commit", "moved"])
    def test_a_failed_proposal_puts_everything_back(
        tmp_path, fake, remote, capsys, monkeypatch, fails
    ) -> None:
        """R4: a host command or the commit that fails, or a base branch that moved here while they
        ran, leaves the version files as they were, and nothing pushed or recorded."""
        more = {"after_bump": 'after_bump = "exit 3"\n', "prepare": 'prepare = "exit 3"\n',
                "moved": 'after_bump = "git commit -q --allow-empty -m Theirs"\n'}  # fmt: skip
        root = _repo(tmp_path, _config(more=LOG + more.get(fails, "")))
        before = _refs(remote), (root / "pkg.json").read_text(encoding="utf-8")
        run = closing._git_bytes
        if fails == "commit":

            def failing(main, *args, **kw):
                return run(main, "no-such-command") if args[0] == "commit-tree" else run(main, *args, **kw)

            monkeypatch.setattr(closing, "_git_bytes", failing)
        said = {"moved": "main moved", "commit": "commit failed"}.get(fails, "exited 3")
        out = _refused(root, capsys, said)
        assert "push branch" not in out["done"]
        assert (_refs(remote), (root / "pkg.json").read_text(encoding="utf-8")) == before
        assert _git(root, "status", "--porcelain") == "" and not (root / "CHANGELOG.md").exists()
        assert _record(root) is None and fake()["prs"] == []


    def _no_tracker(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        pr._set_config(root, _config(more='command = "true"\n' + VERSIONS).replace(
            'target = "github"\n', 'target = "command"\ncommand = "true"\n').replace(
            'land = "pr"\ncommand = "true"\n', 'land = "pr"\n'))  # fmt: skip
        _git(root, "push", "-q", "origin", "main")


    def _signed_out(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        monkeypatch.setattr(sdlc, "archive_unavailable", lambda *_: "gh isn't here")


    def _no_rebase(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        fake.set(allows={"rebaseMergeAllowed": False})


    def _unread(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")


    def _ahead(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")


    def _behind(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        pr._push_theirs(pr._teammate(tmp_path, pr._bare(tmp_path)), "main", {"a.txt": "x"}, "Theirs")


    def _taken(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        clone = pr._teammate(tmp_path, pr._bare(tmp_path))
        _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{BRANCH}")
        pr._push_theirs(clone, BRANCH, {"a.txt": "x"}, "Their own work")


    UNREADY = {
        "tracker": (_no_tracker, ["'command'", "opens pull requests"]),
        "here": (_signed_out, ["gh isn't here"]),
        "rebase": (_no_rebase, ["Allow rebase merging"]),
        "unread": (_unread, ["couldn't read how origin merges"]),
        "ahead": (_ahead, ["File 2026-12-01-1", "/sdlc:publish"]),
        "behind": (_behind, ["git pull --ff-only origin main"]),
        "taken": (_taken, ["Their own work", "never overwrites", "git push --force-with-lease"]),
    }


    @pytest.mark.parametrize("case", UNREADY)
    def test_a_release_that_can_t_be_proposed_is_refused_first(
        tmp_path, fake, remote, capsys, monkeypatch, case
    ) -> None:
        """R5: each refusal says its way on, before a file is written, a command run or anything
        pushed, and `--check` says it too."""
        root = _repo(tmp_path, _config(more=VERSIONS + 'after_bump = "touch ran"\n'))
        spoil, said = UNREADY[case]
        spoil(root, tmp_path, fake, monkeypatch)
        before = rel._state(root), _refs(remote)
        for flags in ({"check_only": True}, {}):
            out = _refused(root, capsys, *(s for s in said if flags == {} or s != "Their own work"),
                           **flags)  # fmt: skip
            assert out["done"] == [] and "question" not in out
        assert (rel._state(root), _refs(remote)) == before
        assert not (root / "ran").exists() and _record(root) is None and fake()["prs"] == []


    def test_the_leased_push_reaches_the_release_branch_and_no_other(tmp_path) -> None:
        """R6: `sdlc-release` beside a change's own branch, never the base's or another name's, and
        never over a commit the lease doesn't name."""
        root = pr._repo(tmp_path)
        bare = pr._bare(tmp_path)
        head = _git(root, "rev-parse", "main")
        push = closing._push_change
        _git(root, "commit", "-q", "--allow-empty", "-m", "next")
        new = _git(root, "rev-parse", "main")
        for name in ("main", "release", "sdlc-release-2", "x/sdlc-release", "HEAD"):
            assert push(root, "origin", name, new, None, "main") is not None
        assert push(root, "origin", BRANCH, new, None, BRANCH) is not None
        assert _refs(bare) == f"refs/heads/main {head}"
        assert push(root, "origin", BRANCH, head, None, "main") is None
        assert push(root, "origin", BRANCH, new, None, "main") is not None
        assert push(root, "origin", BRANCH, new, new, "main") is not None
        assert push(root, "origin", BRANCH, "", new, "main") is not None
        assert _git(bare, "rev-parse", BRANCH) == head
        assert push(root, "origin", BRANCH, new, head, "main") is None
        assert push(root, "origin", BRANCH, "", new, "main") is None
        assert _refs(bare) == f"refs/heads/main {head}"


    class Stopped(Exception):
        """A release killed part way."""


    def _killed(monkeypatch, where, name: str, before: bool, when=lambda *a, **k: True):
        """Patch `where.name` to end the run at its first call `when` allows, before or after it."""
        whole = getattr(where, name)

        def killed(*args, **more):
            if not when(*args, **more):
                return whole(*args, **more)
            if not before:
                whole(*args, **more)
            raise Stopped

        monkeypatch.setattr(where, name, killed)


    SAVES = {"record": "commit", "pushed": "pushed", "number": "number"}


    @pytest.mark.parametrize("before", [True, False])
    @pytest.mark.parametrize("stop", ["record", "push", "pushed", "pull request", "number"])
    def test_a_proposal_stopped_anywhere_is_proposed_once(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R7: killed before or after the record, the push or the pull request, a rerun leaves one pull
        request, one release commit and no tag; and a commit already recorded is the one that goes,
        its host commands never run again."""
        root = _repo(tmp_path, _config(more=VERSIONS + 'after_bump = "echo x >> ran"\n'))
        with monkeypatch.context() as m:
            if stop in SAVES:
                key = SAVES[stop]
                _killed(m, closing, "_save_release", before,
                        lambda r, **more: more.get(key) is not None)  # fmt: skip
            else:
                name = {"push": "_push_change", "pull request": "_tell_release"}[stop]
                _killed(m, closing, name, before)
            with pytest.raises(Stopped):
                _release(root, capsys)
        made = (_record(root) or {}).get("commit")
        ran = (root / "ran").read_text(encoding="utf-8")
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "proposed", out
        assert len(fake()["prs"]) == 1 and "v0.5.0" not in _tags(root)
        entry = _record(root)
        assert entry["number"] == fake()["prs"][0]["number"]
        assert entry["commit"] == entry["pushed"] == _git(remote, "rev-parse", BRANCH)
        assert pr._line(remote, BRANCH).count("Release 0.5.0") == 1
        if made:
            assert entry["commit"] == made
            assert (root / "ran").read_text(encoding="utf-8") == ran


    @pytest.mark.parametrize("what", ["push", "list", "create"])
    def test_a_push_or_a_call_that_fails_loses_nothing(
        tmp_path, fake, remote, capsys, monkeypatch, what
    ) -> None:
        """R7: exit 1 with why, and a rerun once it works finishes the proposal."""
        root = _repo(tmp_path)
        hook = remote / "hooks" / "pre-receive"
        with monkeypatch.context() as m:
            if what == "push":
                hook.write_text("#!/bin/sh\necho no thanks >&2\nexit 1\n", encoding="utf-8")
                hook.chmod(0o755)
            else:
                m.setenv("FAKE_GH_FAIL_PR", what)
            _refused(root, capsys, "Nothing is lost", "no thanks" if what == "push" else "boom")
        hook.unlink(missing_ok=True)
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "proposed" and len(fake()["prs"]) == 1, out


    # ---------------------------------------------------------------- waiting


    def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys) -> None:
        """R8: exit 0, with how it stands said, and no commit, tag or push."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        (one,) = fake()["prs"]
        fake.pr(one["number"], latestReviews=[{"state": "APPROVED"}],
                statusCheckRollup=[{"state": "FAILURE"}])  # fmt: skip
        before = _refs(root), _refs(remote)
        for flags in ({"check_only": True}, {}):
            code, out = _release(root, capsys, **flags)
            assert code == 0 and out["state"] == "proposed" and not out["refusals"], out
            said = out["pr"]
            assert (said["url"], said["approvals"], said["checks"], said["auto_merge"]) == (
                one["url"], 1, "failing", True,
            )  # fmt: skip
            assert (_refs(root), _refs(remote)) == before and out["done"] == []
        assert _record(root)["seen"]["checks"] == "failing"


    def test_a_pull_request_that_can_t_be_read_changes_nothing(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R8: never taken for merged or closed."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        before = _refs(root), _refs(remote), _record(root)
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        for flags in ({"check_only": True}, {}):
            _refused(root, capsys, "couldn't read pull request", "boom", **flags)
        assert (_refs(root), _refs(remote), _record(root)) == before


    def test_a_commit_pushed_over_the_release_is_never_overwritten(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R5, R8: a teammate's commit on the release branch stops a waiting release and a remade one,
        and is listed."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
        _refused(root, capsys, "A fixup", "never overwrites")
        _register(root)
        _refused(root, capsys, "A fixup", "never overwrites")
        assert _git(remote, "rev-parse", BRANCH) == theirs


    # ---------------------------------------------------------------- the base branch moved, or the plan


    def test_a_moved_base_with_the_same_plan_is_remade_unasked(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R9: the commit made again on the new base, pushed with its lease, the same pull request, and
        no question."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        first = _record(root)
        _register(root)
        assert _check(root, capsys)["asks"] is False
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "proposed" and "push branch" in out["done"], out
        entry = _record(root)
        assert entry["number"] == first["number"] and len(fake()["prs"]) == 1
        assert entry["commit"] != first["commit"]
        assert _git(remote, "rev-parse", f"{BRANCH}^") == _git(root, "rev-parse", "main")
        assert pr._line(remote, BRANCH).count("Release 0.5.0") == 1


    def test_another_plan_is_asked_again(tmp_path, fake, remote, capsys) -> None:
        """R9: a change landed since, or another version named: `--check` asks, and a run without that
        question's key, or with an older one's, is refused with nothing pushed."""
        root = _repo(tmp_path)
        old = _check(root, capsys)["approves"]
        _yes(root, capsys)
        _land(root, "002-more", "patch", "More")
        for flags in ({}, {"version": "1.0.0"}):
            shown = _check(root, capsys, **flags)
            assert shown["state"] == "stale" and shown["asks"] is True, shown
            before = _refs(root), _refs(remote), _record(root)["commit"]
            for given in ({}, {"approved": old}):
                _refused(root, capsys, "/sdlc:release", **flags, **given)
            assert (_refs(root), _refs(remote), _record(root)["commit"]) == before
            code, out = _release(root, capsys, approved=shown["approves"], **flags)
            assert code == 0 and out["state"] == "proposed", out
            assert len(fake()["prs"]) == 1
            assert fake()["prs"][0]["title"] == f"Release {out['next']}"
            assert "002 More" in fake()["prs"][0]["body"]
        assert out["next"] == "1.0.0"


    def test_a_bare_run_keeps_the_flags_it_was_proposed_with(tmp_path, fake, remote, capsys) -> None:
        """R9: `--version` stays the release's own until another is named."""
        root = _repo(tmp_path)
        _yes(root, capsys, version="1.0.0")
        shown = _check(root, capsys)
        assert (shown["state"], shown["asks"], shown["next"]) == ("proposed", False, "1.0.0")
        _register(root)
        code, out = _release(root, capsys)
        assert code == 0 and out["next"] == "1.0.0" and out["state"] == "proposed", out
        assert pr._line(remote, BRANCH)[0] == "Release 1.0.0"


    def test_a_bare_run_keeps_the_unit_it_was_proposed_with(tmp_path, fake, remote, capsys) -> None:
        """R9: `--unit` too."""
        root = _units(tmp_path)
        _yes(root, capsys, unit="writer")
        assert _check(root, capsys)["asks"] is False
        _register(root)
        assert _release(root, capsys)[0] == 0
        assert pr._line(remote, BRANCH)[0] == "Release writer 0.4.3"


    # ---------------------------------------------------------------- finishing


    def _finished(root: Path, remote: Path, sha: str, out: dict, tag: str = "v0.5.0") -> None:
        """R10: the tag on `sha`, here and on the remote, on the remote base's own line, the base here at
        the remote's, and nothing of the release left."""
        assert _tags(root)[tag] == sha == _tags(remote)[tag], out
        assert sha in _git(remote, "rev-list", "--first-parent", "main").splitlines()
        assert _git(root, "rev-parse", "main") == _git(remote, "rev-parse", "main")
        assert BRANCH not in _git(remote, "branch") and _record(root) is None
        assert REF not in _refs(root) and _git(root, "status", "--porcelain") == ""


    @pytest.mark.parametrize("moved", ["unmoved", "after", "fast-forward"])
    def test_a_merged_release_is_tagged(tmp_path, fake, remote, capsys, moved) -> None:
        """R10: the merged commit gets the tag with the approved notes, wherever the base went after."""
        root = _repo(tmp_path)
        notes = _yes(root, capsys)["notes"]
        if moved == "fast-forward":
            sha = _record(root)["commit"]
            _git(remote, "update-ref", "refs/heads/main", sha)
            fake.pr(fake()["prs"][0]["number"], state="MERGED", headRefOid=sha,
                    mergeCommit={"oid": sha})  # fmt: skip
        else:
            sha = _merge(tmp_path, remote, fake, BRANCH)
        if moved == "after":
            _theirs(tmp_path, remote, "002-later")
        assert _check(root, capsys)["asks"] is False
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "merged" and not out["refusals"], out
        _finished(root, remote, sha, out)
        assert _git(root, "tag", "-l", "--format=%(contents)", "v0.5.0") == f"v0.5.0\n\n{notes}"
        left = [c["name"] for c in rel._unreleased(root)["changes"]] if False else [
            c["name"] for c in sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"]
        ]  # fmt: skip
        assert left == (["002-later"] if moved == "after" else [])


    def test_a_tag_push_git_push_doesn_t_name_stays_here(tmp_path, fake, remote, capsys) -> None:
        """R10: the tag is pushed only when `git.push` names release."""
        root = _repo(tmp_path, _config().replace("[git]\n", '[git]\npush = ["close"]\n'))
        assert "/sdlc:publish" in _check(root, capsys)["question"]
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH)
        code, out = _release(root, capsys)
        assert code == 0 and _tags(root)["v0.5.0"] == sha and "v0.5.0" not in _tags(remote), out
        assert _record(root) is None and BRANCH not in _git(remote, "branch")


    def _other_head(tmp_path: Path, remote: Path) -> None:
        clone = pr._teammate(tmp_path, remote, "other")
        _git(clone, "checkout", "-q", "-B", "work", f"origin/{BRANCH}")
        (clone / "a.txt").write_text("theirs\n", encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "--amend", "--no-edit")
        _git(clone, "push", "-q", "--force", "origin", f"work:{BRANCH}")


    @pytest.mark.parametrize(
        "how, said",
        [("squash", "squashed"), ("merge", "merge commit"), ("head", "isn't the commit release pushed")],
    )
    def test_a_merge_in_another_shape_is_refused(tmp_path, fake, remote, capsys, how, said) -> None:
        """R11: which one it was, nothing tagged, no branch moved here, and the exact command that tags
        the merged commit with the release's notes."""
        root = _repo(tmp_path)
        notes = _yes(root, capsys)["notes"]
        if how == "head":
            _other_head(tmp_path, remote)
        sha = _merge(tmp_path, remote, fake, BRANCH, "rebase" if how == "head" else how)
        heads, tags = _git(root, "for-each-ref", "refs/heads"), _tags(root)
        out = _refused(root, capsys, said, "Nothing was tagged")
        command = shlex.join(["git", "tag", "-a", "v0.5.0", "-m", "v0.5.0", "-m", notes, sha])
        assert command in " ".join(out["refusals"])
        assert (_git(root, "for-each-ref", "refs/heads"), _tags(root)) == (heads, tags)
        _refused(root, capsys, said, check_only=True)
        assert _record(root) is not None


    def test_a_squash_the_person_tagged_is_finished(tmp_path, fake, remote, capsys) -> None:
        """R11: once every tag of the release names the merged commit, the next run does the rest; a
        tag on another commit is refused."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH, "squash")
        said = " ".join(_refused(root, capsys, "squashed")["refusals"])
        _git(root, "tag", "-a", "v0.5.0", "-m", "mine", "main")
        _refused(root, capsys, "v0.5.0", "another commit")
        _git(root, "tag", "-d", "v0.5.0")
        command = said[said.index("git tag -a") : said.index(sha) + len(sha)]
        subprocess.run(["sh", "-c", command], cwd=root, check=True)
        code, out = _release(root, capsys)
        assert code == 0, out
        _finished(root, remote, sha, out)


    def test_a_change_that_landed_late_is_never_lost(tmp_path, fake, remote, capsys) -> None:
        """R12: landed after the proposal and before the merge: the finishing run tags nothing, the next
        `--check` names it with its impact, says what the changelog lacks and that the impact is
        higher than the bump, and after a yes the tag lists it."""
        root = _repo(tmp_path)
        _git(root, "tag", "-f", "-a", "v0.4.2", "-m", "v0.4.2", "main")
        _land(root, "002-small", "patch", "Small")
        assert _yes(root, capsys)["next"] == "0.4.3"
        _theirs(tmp_path, remote, "minor:003-late", "none:004-tests")
        sha = _merge(tmp_path, remote, fake, BRANCH)
        main = _git(root, "rev-parse", "main")
        _refused(root, capsys, "003-late (minor)", "004-tests (none)", "Nothing was tagged")
        assert "v0.4.3" not in _tags(root) and _git(root, "rev-parse", "main") == main
        shown = _check(root, capsys)
        assert shown["asks"] is True and shown["state"] == "merged"
        for said in ("003-late (minor)", "004-tests (none)", "changelog", "higher than"):
            assert said in shown["question"], shown["question"]
        _refused(root, capsys, "003-late", approved="0123456789abcdef")
        code, out = _release(root, capsys, approved=shown["approves"])
        assert code == 0, out
        _finished(root, remote, sha, out, "v0.4.3")
        told = _git(root, "tag", "-l", "--format=%(contents)", "v0.4.3")
        assert [line[:5] for line in told.splitlines()[2:]] == ["- 002", "- 003", "- 004"]
        assert sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"] == []


    def test_a_late_change_no_higher_than_the_bump_says_nothing_of_it(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R12: below 1.0 a `major` is released as `minor`, so neither is over a minor's bump."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        _theirs(tmp_path, remote, "major:002-late")
        _merge(tmp_path, remote, fake, BRANCH)
        _refused(root, capsys, "002-late (major)")
        assert "higher than" not in _check(root, capsys)["question"]


    def test_a_late_change_to_another_unit_asks_nothing(tmp_path, fake, remote, capsys) -> None:
        """R12: a release of one unit leaves out a change that touches only another's paths."""
        root = _units(tmp_path)
        _yes(root, capsys, unit="writer")
        clone = pr._teammate(tmp_path, remote)
        _touching(clone, "003-read", "reader/more.txt", "minor")
        _git(clone, "push", "-q", "origin", "main")
        sha = _merge(tmp_path, remote, fake, BRANCH)
        assert _check(root, capsys)["asks"] is False
        code, out = _release(root, capsys)
        assert code == 0, out
        _finished(root, remote, sha, out, "writer/v0.4.3")
        assert "003" not in _git(root, "tag", "-l", "--format=%(contents)", "writer/v0.4.3")


    PREPARES = VERSIONS + 'after_bump = "echo x >> ran"\nprepare = "echo y >> ran; echo pkg-{version}"\n'


    @pytest.mark.parametrize("moved", [False, True])
    def test_the_finishing_run_runs_no_host_command(
        tmp_path, fake, remote, capsys, monkeypatch, moved
    ) -> None:
        """R13: `prepare`'s output from the proposal is noted on the tag only when the merged commit
        holds the files it was built from; otherwise the report says so and publish shows none."""
        root = _repo(tmp_path, _config(more=PREPARES))
        _yes(root, capsys)
        ran = (root / "ran").read_text(encoding="utf-8")
        if moved:
            pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"a.txt": "x"}, "Theirs")
        _merge(tmp_path, remote, fake, BRANCH)
        code, out = _release(root, capsys)
        assert code == 0 and (root / "ran").read_text(encoding="utf-8") == ran, out
        assert ("prepared_stale" in out) is moved
        capsys.readouterr()
        assert sdlc.cmd_publish(root, True) == 0
        prepared = json.loads(capsys.readouterr().out)["prepared"]
        assert prepared == (None if moved else "pkg-0.5.0")


    def test_a_refused_tag_push_never_fails_the_release(tmp_path, fake, remote, capsys) -> None:
        """R14: `push_failed`, with the tag here and the record gone, for publish to push."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH)
        hook = remote / "hooks" / "update"
        hook.write_text('#!/bin/sh\ncase "$1" in refs/tags/*) exit 1;; esac\n', encoding="utf-8")
        hook.chmod(0o755)
        code, out = _release(root, capsys)
        assert code == 0 and "/sdlc:publish" in out["push_failed"], out
        assert _tags(root)["v0.5.0"] == sha and "v0.5.0" not in _tags(remote)
        assert _record(root) is None and BRANCH not in _git(remote, "branch")


    @pytest.mark.parametrize("why", ["refused", "theirs", "gone"])
    def test_a_branch_that_can_t_be_deleted_is_left(tmp_path, fake, remote, capsys, why) -> None:
        """R14: a refused deletion, or a commit release didn't push, is `branch_left` and nothing more;
        a branch GitHub deleted already is no news."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH)
        if why == "refused":
            _git(remote, "config", "receive.denyDeletes", "true")
        elif why == "theirs":
            pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "Late fixup")
        else:
            _git(remote, "branch", "-D", BRANCH)
        code, out = _release(root, capsys)
        assert code == 0 and _tags(remote)["v0.5.0"] == sha and _record(root) is None, out
        assert ("branch_left" in out) is (why != "gone")
        assert (BRANCH in _git(remote, "branch")) is (why != "gone")


    STOPS = {
        "approved": (closing, "_move_base"),
        "tag": (sdlc, "_make_tag"),
        "tag push": (closing, "_push"),
        "branch": (closing, "_push_change"),
        "forget": (closing, "_forget_release"),
    }


    @pytest.mark.parametrize("before", [True, False])
    @pytest.mark.parametrize("stop", STOPS)
    def test_a_finish_stopped_anywhere_is_finished_once(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R7: killed before or after each write of the finish, a rerun leaves one release commit on the
        base and each unit's tag on it."""
        root = _units(tmp_path)
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH)
        with monkeypatch.context() as m:
            _killed(m, *STOPS[stop], before)
            with pytest.raises(Stopped):
                _release(root, capsys)
        code, out = _release(root, capsys)
        if stop == "forget" and not before:
            assert code == 1 and _record(root) is None, "nothing is left to release"
        else:
            assert code == 0, out
        for tag in ("reader/v0.5.0", "writer/v0.4.3"):
            _finished(root, remote, sha, out, tag)
        assert len([t for t in _tags(root) if not t.endswith("0.4.2")]) == 2
        line = pr._line(remote, "main")
        assert line.count("Release reader 0.5.0, writer 0.4.3") == 1


    def test_a_remake_that_never_went_still_finishes_what_merged(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R7, R12: GitHub merged the first commit while its replacement waited to be pushed: the tag is
        the merged one's, with the change its replacement was made for told as late."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        _land(root, "002-more", "minor", "More")
        shown = _check(root, capsys, version="1.0.0")
        with monkeypatch.context() as m:
            _killed(m, closing, "_push_change", True)
            with pytest.raises(Stopped):
                _release(root, capsys, version="1.0.0", approved=shown["approves"])
        sha = _merge(tmp_path, remote, fake, BRANCH)
        _refused(root, capsys, "002-more (minor)", "Release 0.5.0")
        out = _yes(root, capsys)
        _finished(root, remote, sha, out)
        assert "v1.0.0" not in _tags(root)


    # ---------------------------------------------------------------- closed unmerged


    def _shut(fake) -> int:
        n = fake()["prs"][-1]["number"]
        fake.pr(n, state="CLOSED")
        return n


    @pytest.mark.parametrize("moved", [False, True])
    def test_a_closed_pull_request_is_proposed_afresh_on_a_yes(
        tmp_path, fake, remote, capsys, moved
    ) -> None:
        """R15: `--check` says it was closed and asks, and a yes opens a new pull request."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        n = _shut(fake)
        if moved:
            _register(root)
        shown = _check(root, capsys)
        assert shown["state"] == "closed" and shown["asks"] is True
        assert shown["question"].startswith(f"#{n} was closed without merging. Release 0.5.0 afresh")
        out = _yes(root, capsys)
        (one,) = _open(fake)
        assert out["pr"]["number"] == one["number"] != n and _record(root)["number"] == one["number"]
        sha = _merge(tmp_path, remote, fake, BRANCH)
        _finished(root, remote, sha, _release(root, capsys)[1])


    def test_a_closed_pull_request_reopened_is_waited_on_again(tmp_path, fake, remote, capsys) -> None:
        """R15: reopened before anything else, the release is in flight as it was."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        n = _shut(fake)
        assert _check(root, capsys)["state"] == "closed"
        fake.pr(n, state="OPEN")
        for flags in ({"check_only": True}, {}):
            code, out = _release(root, capsys, **flags)
            assert code == 0 and out["state"] == "proposed" and out["pr"]["number"] == n, out


    def test_a_closed_one_with_the_key_at_local_is_released_here(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R15: the next release is a local one, and the record goes once it is made, never before."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        _shut(fake)
        pr._set_config(root, _config("local"))
        _git(root, "push", "-q", "origin", "main")
        code, out = _release(root, capsys, check_only=True)
        assert code == 0 and not NEW_KEYS & set(out) and _record(root) is not None, out
        code, out = _release(root, capsys)
        assert code == 0 and "commit" in out["done"], out
        assert _tags(root)["v0.5.0"] == _git(root, "rev-parse", "main")
        assert _record(root) is None and REF not in _refs(root)


    # ---------------------------------------------------------------- units


    @pytest.mark.parametrize("unit, tags", [
        (None, {"reader/v0.5.0", "writer/v0.4.3"}), ("writer", {"writer/v0.4.3"}),
    ])  # fmt: skip
    def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
        """R16: each released unit's tag is on the one merged commit."""
        root = _units(tmp_path)
        old = set(_tags(root))
        _yes(root, capsys, unit=unit)
        assert len(fake()["prs"]) == 1
        sha = _merge(tmp_path, remote, fake, BRANCH)
        code, out = _release(root, capsys)
        assert code == 0 and set(_tags(root)) - old == tags, out
        for tag in tags:
            _finished(root, remote, sha, out, tag)


    def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R16: all of them or none."""
        root = _units(tmp_path)
        _yes(root, capsys)
        _merge(tmp_path, remote, fake, BRANCH)
        old, run = _tags(root), sdlc._git_err

        def failing(where, *args):
            if args[0] == "tag" and "writer/v0.4.3" in args and "-a" in args:
                return "no tag today"
            return run(where, *args)

        with monkeypatch.context() as m:
            m.setattr(sdlc, "_git_err", failing)
            _refused(root, capsys, "no tag today")
        assert _tags(root) == old and _record(root) is not None
        assert _release(root, capsys)[0] == 0 and len(_tags(root)) == len(old) + 2


    # ---------------------------------------------------------------- what is said


    def _all(root: Path) -> tuple:
        """Everything a release could write here."""
        fetched = root / ".git" / "FETCH_HEAD"
        files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                       if ".git" not in p.relative_to(root).parts)  # fmt: skip
        return (_refs(root), _git(root, "count-objects", "-v"), _record(root), files,
                fetched.exists() and fetched.stat().st_mtime_ns,
                _git(root, "status", "--porcelain"))  # fmt: skip


    def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
        """R17: in every state `--check` leaves the repo, the remote and GitHub as they were, and gives
        the way, the state and the question, which names everything a later run does unasked."""
        root = _repo(tmp_path, _config(more=BUMPED))

        def check(**flags) -> dict:
            before = _all(root), _refs(remote), fake()["prs"]
            out = _check(root, capsys, **flags)
            assert (_all(root), _refs(remote), fake()["prs"]) == before
            assert {"land", "state", "asks", "question", "preview", "approves"} <= set(out), out
            assert (out["question"] is None) is (out["approves"] is None) is (not out["asks"])
            assert "push main" not in (out["question"] or "")
            return out

        first = check()
        assert (first["land"], first["state"], first["asks"]) == ("pr", None, True)
        after, prepare = first["after_bump"], first["prepare"]
        assert first["question"] == (
            f'Release 0.5.0: set it in pkg.json and CHANGELOG.md, run {after}, run {prepare}, commit '
            '"Release 0.5.0" with these notes on a branch of its own, push it to origin as '
            "sdlc-release and open a pull request into main, which GitHub merges by rebase once its "
            "rules pass? No tag is made yet. A later /sdlc:release does the rest without asking: "
            "while it waits, if main moved, it makes that commit again, those commands run again, and "
            "pushes it to sdlc-release with a lease; once merged, it fast-forwards main to origin's, "
            "tags the merged commit v0.5.0, pushes that tag to origin and deletes sdlc-release there. "
            "(yes / release as another version / no)"
        )
        assert "- 001 A thing (minor) #1" in first["preview"] and "v0.5.0" in first["preview"]
        assert "CHANGELOG.md" in first["preview"]
        _yes(root, capsys)
        waiting = check()
        assert (waiting["state"], waiting["asks"]) == ("proposed", False)
        _register(root)
        moved = check()
        assert (moved["state"], moved["asks"]) == ("stale", False)
        _land(root, "002-more", "minor", "More")
        again = check()
        n = fake()["prs"][0]["number"]
        assert again["asks"] and again["question"].startswith(
            f"Release 0.5.0 again, in place of the Release 0.5.0 #{n} proposes: set it in"
        )
        assert "with a lease and update" in again["question"]
        _yes(root, capsys)
        _theirs(tmp_path, remote, "patch:003-late")
        _merge(tmp_path, remote, fake, BRANCH)
        assert check()["asks"] is False, "what landed isn't fetched, so the run finds it"
        _release(root, capsys)
        late = check()
        assert late["question"] == (
            f"Finish Release 0.5.0, merged as #{n}, with 003-late (patch), which landed after it was "
            "proposed, so its changelog lacks it: fast-forward main to origin's, tag the merged commit "
            "v0.5.0 with notes that list it too, push that tag to origin and delete sdlc-release "
            "there? (yes / no)"
        )
        assert "- 003" in late["preview"]


    def _status(root: Path, capsys, monkeypatch) -> str:
        return rel._status.__wrapped__(root, capsys, monkeypatch) if False else _said(
            root, capsys, monkeypatch)  # fmt: skip


    def _said(root: Path, capsys, monkeypatch) -> str:
        """What `status` prints under Unreleased."""
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        assert sdlc.main() == 0
        out = capsys.readouterr().out
        return out.partition("■ Unreleased")[2].partition("\n■")[0]


    @pytest.mark.parametrize("units", [False, True])
    def test_status_shows_the_release_in_flight(
        tmp_path, fake, remote, capsys, monkeypatch, units
    ) -> None:
        """R19: in each state, the release, its link and the next command in place of the next-release
        line, from the record alone: no call of `gh`, and no hand tag for a merged one."""
        root = _units(tmp_path) if units else _repo(tmp_path)
        name = "Release reader 0.5.0, writer 0.4.3" if units else "Release 0.5.0"

        def said(*words: str) -> None:
            calls = len(fake()["calls"])
            out = _said(root, capsys, monkeypatch)
            assert not [c for c in fake()["calls"][calls:] if c[0] in ("pr", "api")]
            lines = [line for line in out.splitlines() if name in line]
            assert len(lines) == 1 and all(w in lines[0] for w in ("/sdlc:release", *words)), out
            assert "git tag" not in out and "since v" not in out and "no tag" not in out, out

        with monkeypatch.context() as m:
            _killed(m, closing, "_push_change", True)
            with pytest.raises(Stopped):
                _release(root, capsys)
        said("isn't open yet")
        assert _release(root, capsys)[0] == 0
        url = fake()["prs"][0]["url"]
        said("waiting on review", url)
        _register(root)
        said("main has moved", url)
        assert _release(root, capsys)[0] == 0
        n = _shut(fake)
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "create")
        fake.set(allows={"rebaseMergeAllowed": False})
        _refused(root, capsys, "Allow rebase merging")
        said("closed", "afresh", url)
        fake.set(allows={})
        fake.pr(n, state="OPEN")
        assert _release(root, capsys)[0] == 0
        _merge(tmp_path, remote, fake, BRANCH, "squash")
        _refused(root, capsys, "squashed")
        said("merged", url)
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        said("merged", url)


    # ---------------------------------------------------------------- publish


    def _tagged_here(root: Path, units: bool) -> None:
        """A release whose tags stayed local, and the base branch gone on past it on both sides."""
        subject = "Release reader 0.5.0" if units else "Release 0.5.0"
        path, tag = ("reader/pkg.json", "reader/v0.5.0") if units else ("pkg.json", "v0.5.0")
        (root / path).write_text(rel.PKG.replace("{v}", "0.5.0"), encoding="utf-8")
        _git(root, "commit", "-q", "-am", subject)
        _git(root, "tag", "-a", tag, "-m", tag)
        _git(root, "push", "-q", "origin", "main")
        _land(root, "005-later")


    @pytest.mark.parametrize("units", [False, True])
    @pytest.mark.parametrize("land", ["pr", "local"])
    def test_publish_pushes_a_tag_the_base_moved_past(
        tmp_path, fake, remote, capsys, land, units
    ) -> None:
        """R21: where changes land through a pull request the base moves without this checkout, so a tag
        kept here still goes, but only once the remote's base is where this one is; a local repo
        refuses it as before."""
        root = _units(tmp_path) if units else _repo(tmp_path, _config(land))
        if units and land == "local":
            pr._set_config(root, _config("local", UNITS))
            _git(root, "push", "-q", "origin", "main")
        _tagged_here(root, units)
        tag = "reader/v0.5.0" if units else "v0.5.0"
        capsys.readouterr()
        code = sdlc.cmd_publish(root)
        out = json.loads(capsys.readouterr().out)
        if land == "local":
            assert code == 1 and "has moved past" in " ".join(out["refusals"])
            assert tag not in _tags(remote)
            return
        assert code == 0 and _tags(remote)[tag] == _tags(root)[tag], out
        _git(remote, "tag", "-d", tag)
        _git(root, "commit", "-q", "--allow-empty", "-m", "Only here")
        capsys.readouterr()
        assert sdlc.cmd_publish(root) == 1
        assert "has moved past" in capsys.readouterr().out and tag not in _tags(remote)
    EOF
    sed -n 726,733p tests/test_release.py; sed -n 1905,1915p tests/test_pull_request.py
Exit: 0
Output:
    def _status(root: Path, capsys, monkeypatch) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        sdlc.main()
        return capsys.readouterr().out


    def test_status_shows_what_is_unreleased(tmp_path: Path, capsys, monkeypatch) -> None:
        assert do in by_name[name]["do"], by_name[name]
        # What stands on the broken one is unknown, never met on nothing.
        assert not [p for p in out["prerequisites"] if p["state"] != "met" and not p["do"]]


    def _set_config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


    def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
        """R29: what only helps is said and changes no exit; a deploy the repo names may be right, so

### Call 43

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_release_pull_request.py"); s = p.read_text(encoding="utf-8")
    def sub(a, b, n=1):
        global s
        assert s.count(a) >= 1, a
        s = s.replace(a, b)
    sub('''    left = [c["name"] for c in rel._unreleased(root)["changes"]] if False else [
            c["name"] for c in sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"]
        ]  # fmt: skip
    ''', '''    left = [c["name"] for c in sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"]]
    ''')
    sub('''def _status(root: Path, capsys, monkeypatch) -> str:
        return rel._status.__wrapped__(root, capsys, monkeypatch) if False else _said(
            root, capsys, monkeypatch)  # fmt: skip


    ''', '')
    sub('''    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        assert sdlc.main() == 0
        out = capsys.readouterr().out
        return out.''', '''    capsys.readouterr()
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        assert sdlc.main() == 0
        return capsys.readouterr().out.''')
    sub('''def _no_tracker(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        pr._set_config(root, _config(more='command = "true"\\n' + VERSIONS).replace(
            'target = "github"\\n', 'target = "command"\\ncommand = "true"\\n').replace(
            'land = "pr"\\ncommand = "true"\\n', 'land = "pr"\\n'))  # fmt: skip
        _git(root, "push", "-q", "origin", "main")
    ''', '''def _set_config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Another setting")
        _git(root, "push", "-q", "origin", "main")


    def _no_tracker(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
        _set_config(root, _config().replace('"github"', '"command"\\ncommand = "true"'))
    ''')
    sub('''    pr._set_config(root, _config("local"))
        _git(root, "push", "-q", "origin", "main")
    ''', '''    _set_config(root, _config("local"))
    ''')
    sub('''        pr._set_config(root, _config("local", UNITS))
            _git(root, "push", "-q", "origin", "main")
    ''', '''        _set_config(root, _config("local", UNITS))
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format tests/test_release_pull_request.py; uv run --group dev ruff check tests/test_release_pull_request.py; uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py 2>&1 | grep -v "^$" | tail -75 | cut -c1-180
Exit: 0
Output:
    FAILED tests/test_release_pull_request.py::test_a_bare_run_keeps_the_flags_it_was_proposed_with
    FAILED tests/test_release_pull_request.py::test_a_release_that_can_t_be_proposed_is_refused_first[ahead]
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[approved-True]
    FAILED tests/test_release_pull_request.py::test_one_pull_request_carries_every_unit[writer-tags1]
    FAILED tests/test_release_pull_request.py::test_a_release_that_can_t_be_proposed_is_refused_first[behind]
    FAILED tests/test_release_pull_request.py::test_a_bare_run_keeps_the_unit_it_was_proposed_with
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[approved-False]
    FAILED tests/test_release_pull_request.py::test_no_unit_is_tagged_when_one_can_t_be
    FAILED tests/test_release_pull_request.py::test_a_merged_release_is_tagged[unmoved]
    FAILED tests/test_release_pull_request.py::test_a_release_that_can_t_be_proposed_is_refused_first[taken]
    FAILED tests/test_release_pull_request.py::test_check_writes_nothing_and_words_each_question
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[tag-True]
    FAILED tests/test_release_pull_request.py::test_the_leased_push_reaches_the_release_branch_and_no_other
    FAILED tests/test_release_pull_request.py::test_publish_pushes_a_tag_the_base_moved_past[pr-False]
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_anywhere_is_proposed_once[record-True]
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[False]
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[tag-False]
    FAILED tests/test_release_pull_request.py::test_publish_pushes_a_tag_the_base_moved_past[pr-True]
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[True]
    75 failed, 6 passed in 11.25s

### Call 44

Command:
    sed -n 530,560p scripts/sdlc.py; cat > "$TMPDIR/b534/two.py" <<'PYEOF'
    from pathlib import Path


    def edit(path, pairs):
        p = Path(path)
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:80])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")


    edit("scripts/run_records.py", [('''    return "stale" if moved else "proposed"


    ''', '''    return "stale" if moved else "proposed"


    # A release landing through a pull request (534), in the same shape. Its record is `sdlc.py`'s
    # `RELEASE_RECORD`, one release at a time; `stale` is a base that moved, an unfinished push, or
    # another plan than the approved one. `None` is no pull request yet. `begins` holds the states with
    # no release in flight, where one is proposed afresh, or made here when the key says so; `refreshes`
    # the ones whose commit is made again, `finishes` the ones that are tagged.
    # `tests/test_release_lifecycle.py`.
    RELEASE_LIFECYCLE = {
        "states": ("proposed", "stale", "merged", "closed"),
        "transitions": (
            (None, "proposed", "release"),
            ("proposed", "stale", "by hand"),  # the base branch moved
            ("proposed", "stale", "release"),  # another version or unit, its commit not pushed yet
            ("stale", "proposed", "release"),
            ("proposed", "merged", "by hand"),  # on GitHub, as each of these five
            ("stale", "merged", "by hand"),
            ("proposed", "closed", "by hand"),
            ("stale", "closed", "by hand"),
            ("closed", "proposed", "by hand"),
            ("merged", None, "release"),
            ("closed", None, "release"),  # begun again, through a new pull request or here
        ),
        "begins": (None, "closed"),
        "refreshes": ("stale",),
        "finishes": ("merged",),
    }


    def release_state(entry: dict | None, answer: str | None, moved: bool) -> str | None:
        """A proposed release's state, one of `RELEASE_LIFECYCLE`'s, read as `proposal_state()` reads a
        change's: an answer that couldn't be read never makes it merged or closed."""
        return proposal_state(entry, answer, moved)


    ''')])

    edit("scripts/sdlc.py", [('''def deploy_ended(entry: dict) -> str:
    ''', '''# The release landing through a pull request (534), one at a time, in the git common dir: `number`
    # and `url`, the pull request; `base` and `commit`, the release commit and the base branch's it
    # sits on; `pushed`, the sha last pushed to `RELEASE_BRANCH`; `told`, the plan whose text the pull
    # request shows; `subject` and `plan`, each unit's part with what `prepare` printed; `approved`, the
    # key of the plan a yes covered, and `late`, the changes it named that landed after the proposal;
    # `asked`, the `version` and `unit` it was proposed with; `was`, what the commit still pushed holds
    # while its replacement isn't; `seen`, the tracker's last answer and when. Written by release alone,
    # under `_main_lock()`, and gone with the release; `status` only reads it.
    RELEASE_RECORD = "sdlc-release.json"
    # The one branch a release is pushed as, whatever its version: a version that changes while it waits
    # keeps its pull request. Never a local branch: `PROPOSED_REF` keeps its commit.
    RELEASE_BRANCH = "sdlc-release"


    def release_proposal(home: Path) -> dict | None:
        """The release in flight's record, or None when there is none or the file won't read."""
        where = git_common_dir(home)
        try:
            data = json.loads((where / RELEASE_RECORD).read_text(encoding="utf-8")) if where else None
        except (OSError, ValueError):
            return None
        return data if isinstance(data, dict) and data else None


    def release_unfinished(entry: dict) -> bool:
        """Whether a proposal's last run stopped before its commit was pushed or its text sent."""
        return (entry.get("pushed"), entry.get("told")) != (entry.get("commit"), entry.get("approved"))


    def release_said(home: Path, trunk: str | None) -> dict | None:
        """What a release in flight waits on, for `status`, from its record and the base branch here:
        `{subject, tags, said, url}`, or None with none. What release last saw, never what GitHub says
        now, so every wait names release, which asks."""
        entry = release_proposal(home)
        if entry is None:
            return None
        seen, again = entry.get("seen") or {}, "/sdlc:release"
        tip = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
        moved = tip != entry.get("base") or release_unfinished(entry)
        said = {
            None: f"its pull request isn't open yet: {again} opens it",
            "proposed": f"waiting on review: {again} once it has merged",
            "stale": f"waiting on review, and {trunk} has moved or its last push didn't finish: "
            f"{again} brings it up to date, or tags it once merged",
            "merged": f"merged: {again} finishes it",
            "closed": f"its pull request was closed: {again} starts it afresh",
        }[state := run_records.release_state(entry, None, moved)]
        if state == "proposed" and seen.get("auto_merge") is False:
            said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
        elif state == "merged" and seen.get("problem") == "shape":
            said = f"merged in a way release can't tag by itself: {again} gives the way on"
        tags = [p["tag"] for p in entry.get("plan") or []]
        return {"subject": entry.get("subject") or "A release", "tags": tags, "said": said,
                "url": entry.get("url")}  # fmt: skip


    def deploy_ended(entry: dict) -> str:
    '''), ('''def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
    ''', '''def _base_land(home: Path, cfg: dict) -> str:
        """`[git] land` as the base branch's commit holds it, for release and publish, so no edit that
        isn't committed there decides where they push."""
        trunk = cfg["git"]["base"]
        at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
        return at["git"]["land"] if at else LAND_MODES[0]


    def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
    '''), ('''    metrics: bool = False,
        unit: str | None = None,
    ) -> int:
        """Bump the version files, add the changelog section, commit `Release X.Y.Z` and tag it. All
        local: undone with `git tag -d` and `git reset --keep HEAD~1` until publish pushes it. Every
        refusal is found before anything is written. In a repo with units, every unit with something
        to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
        each with its own tag."""
    ''', '''    metrics: bool = False,
        unit: str | None = None,
        approved: str | None = None,
    ) -> int:
        """Bump the version files, add the changelog section, commit `Release X.Y.Z` and tag it. All
        local: undone with `git tag -d` and `git reset --keep HEAD~1` until publish pushes it. Every
        refusal is found before anything is written. In a repo with units, every unit with something
        to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
        each with its own tag.

        With `[git] land = "pr"` on the base branch, or a release already proposed, the commit goes
        through a pull request instead (`closing._release_pr()`), and a later run tags what GitHub
        merged; `approved` is that way's flag."""
    '''), ('''        refused.append(f"{HOST_DIR}/config.toml won't parse")
        rel = _release_plan(home, cfg, refused, version, unit, metrics)
    ''', '''        refused.append(f"{HOST_DIR}/config.toml won't parse")
        land, in_flight = _base_land(home, cfg), release_proposal(home) is not None
        if land != LAND_MODES[0] or in_flight:
            plan = partial(_release_plan, home, cfg, metrics=metrics)
            r = closing._ReleasePr(home, cfg, land, check_only, approved)
            code = closing._release_pr(r, refused, plan, (version, unit))
            if code is not None:
                return code
        rel = _release_plan(home, cfg, version, unit, metrics)
    '''), ('''        report["done"].append(name)
        if report["push"]["on"]:
            # The release is made''', '''        report["done"].append(name)
        if in_flight:
            # One whose pull request was closed, with the key back at `local`: this release is it.
            closing._forget_release(home, report)
        if report["push"]["on"]:
            # The release is made'''), ('''    arg("--metrics", action="store_true", help=METRICS_HELP),
    )
    def cli_release(root: Path, home: Path, args) -> int:
        return cmd_release(root, args.check, args.version, args.metrics, args.unit)
    ''', '''    arg("--metrics", action="store_true", help=METRICS_HELP),
        arg("--approved", help="the key `--check` gave with its question, through a pull request"),
    )
    def cli_release(root: Path, home: Path, args) -> int:
        return cmd_release(
            root, args.check, args.version, args.metrics, args.unit, approved=args.approved
        )
    ''')])
    PYEOF
    echo; grep -n "refused" scripts/sdlc.py | sed -n 1,60p | grep -n "_release_plan\|refused:" ; sed -n 9690,9720p scripts/sdlc.py
Exit: 0
Output:
                report["notes"] = "\n\n".join(f"{p['name']} {p['next']}:\n{p['notes']}" for p in picks)
            else:
                (p,) = picks
                report.update(next=p["next"], tag=p["tag"], notes=p["notes"])
                report.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
            if any("after_bump" in p for p in picks):
                report["untracked"] = []
            report["push"] = closing._push_plan(home, cfg, "release")
        return _Release(home, cfg, picks, report, holders)


    def _unit_entry(p: dict) -> dict:
        """One picked unit as the report's `units` shows it."""
        entry = {k: p[k] for k in ("name", "version", "next", "bump", "tag")}
        log = p["unit"]["changelog"]
        entry["files"] = [*p["unit"]["version_files"], *([log] if log else [])]
        entry["changes"] = [c["name"] for c in p["changes"]]
        entry["notes"] = p["notes"]
        entry.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
        return entry

### Call 45

Command:
    uv run --group dev python - <<'EOF'
    import os
    from pathlib import Path
    f = Path(os.environ["TMPDIR"])/"b534/two.py"
    t = f.read_text()
    t = t.replace('''    rel = _release_plan(home, cfg, version, unit, metrics)
    '''+"'''", '''    rel = _release_plan(home, cfg, refused, version, unit, metrics)
    '''+"'''")
    t = t.replace('''        plan = partial(_release_plan, home, cfg, metrics=metrics)
    ''', '''
            def plan(version: str | None, unit: str | None) -> _Release:
                return _release_plan(home, cfg, [], version, unit, metrics)

    ''')
    f.write_text(t)
    EOF
    uv run --group dev python "$TMPDIR/b534/two.py"
    cat > "$TMPDIR/b534/rel_pr.py" <<'PYEOF'
    # ---------------------------------------------------------------- a release through a pull request
    #
    # `[git] land = "pr"` (534). The release commit is made off the checkout, on the base branch's tip,
    # and pushed as `sdlc.RELEASE_BRANCH` alone; there is no local branch, and `sdlc.PROPOSED_REF` keeps
    # it. No tag is made before GitHub has merged it, and none on a commit the remote's base branch
    # doesn't hold. The finishing run runs no host command: what `prepare` printed is in the record.


    class _ReleasePr:
        """What the steps of a release through a pull request share. It has the names of `_Close` that
        the readers of a checkout, its base branch and its remote ask for, so those serve both."""

        def __init__(
            self, main: Path, cfg: dict, land: str, check_only: bool, asked: str | None
        ) -> None:
            self.main, self.cfg, self.land, self.check_only = main, cfg, land, check_only
            self.asked = asked  # `--approved`: the plan its question named, a key
            self.trunk = cfg["git"]["base"] or ""
            self.remote = cfg["release"]["remote"]
            self.entry: dict | None = sdlc.release_proposal(main)
            self.answer: dict | None = None  # the tracker's reading of the pull request
            self.stands: str | None = None  # `run_records.release_state()`'s
            self.tip: str | None = None  # the base branch's commit on the remote
            self.remote_branch: str | None = None  # the release's branch on the remote
            self.plan = None  # `sdlc._Release`, what this run would make
            self.key = ""  # what a yes to this run covers, `_release_covers()`'s
            self.late: list[dict] = []  # what landed after the proposal and before its merge
            self.due: list[dict] = []  # the merged release's units whose tag isn't made
            self.report: dict = {
                "version": None, "next": None, "tag": None, "files": [], "changes": [], "notes": "",
                "refusals": [], "done": [], "skipped": [], "undo": None, "land": "pr",
            }  # fmt: skip

        @property
        def fresh(self) -> bool:
            """Whether no release in flight counts for this run: none was proposed, or its pull request
            was closed unmerged. A first run that stopped before opening one still counts."""
            begins = sdlc.run_records.RELEASE_LIFECYCLE["begins"]
            return self.entry is None or (
                self.stands in begins and self.entry.get("number") is not None
            )


    def _release_pr(r: _ReleasePr, refused: list[str], plan, flags: tuple) -> int | None:
        """Take the release one step further through its pull request, or with `--check` say what that
        step is and ask its question, writing nothing, not even a fetch. None when it is a local
        release after all: the key says `local`, and nothing is in flight.

        One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
        base branch, and act on `run_records.release_state()`. `plan(version, unit)` is
        `sdlc._release_plan()`'s, asked only while the release isn't merged, when the version files
        here say what it holds; a bare run asks for the `flags` it was proposed with."""
        table = sdlc.run_records.RELEASE_LIFECYCLE
        unknown = (
            f"[git] land is {r.land!r} on {r.trunk}, and release knows only "
            f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and release again"
        )
        if r.entry is None and r.land not in sdlc.LAND_MODES:
            refused = [*refused, unknown]
        if refused := refused or _release_tracker(r):
            return _refuse(r, *refused)
        if why := _read_release(r):
            return _refuse(r, why)
        said = (r.answer or {}).get("state")
        r.stands = sdlc.run_records.release_state(r.entry, said, False)
        if r.stands in table["begins"] and r.land != "pr":
            return None if r.land == sdlc.LAND_MODES[0] else _refuse(r, unknown)
        if why := _read_base(r):
            return _refuse(r, why)
        if r.stands in table["finishes"]:
            r.report["state"] = r.stands
            return _finish_release(r)
        asked = (r.entry or {}).get("asked") or {}
        if not r.fresh and flags == (None, None):
            flags = (asked.get("version"), asked.get("unit"))
        r.plan = plan(*flags)
        r.plan.asked = {"version": flags[0], "unit": flags[1]}
        r.plan.report.update({k: r.report[k] for k in ("land", "pr") if k in r.report}, undo=None)
        r.report = r.plan.report
        r.key = _release_covers(r, _release_units(r.plan))
        entry = r.entry or {}
        moved = (r.tip, r.key) != (entry.get("base"), entry.get("approved"))
        moved = moved or sdlc.release_unfinished(entry)
        r.stands = sdlc.run_records.release_state(r.entry, said, moved)
        r.report["state"] = r.stands
        if "push" in r.report:
            # The base branch goes through the pull request: only the tag is ever pushed.
            r.report["push"] = {k: v for k, v in r.report["push"].items()
                                if k not in ("branch", "unpushed")}  # fmt: skip
        if r.stands in table["begins"] or r.stands in table["refreshes"]:
            return _propose_release(r)
        return _wait_release(r)


    # ------------------------------------------------ what a release reads


    def _release_tracker(r: _ReleasePr) -> list[str]:
        """What this repo lacks for a release's pull request: a tracker with both methods that can run
        here, and a remote."""
        target = r.cfg["archive"]["target"]
        found = sdlc.tracker(r.main, r.cfg)
        if not (hasattr(found, "propose") and hasattr(found, "proposal")):
            why = "is proposed already" if r.entry else 'goes through one, by [git] land = "pr"'
            return [f"this release {why}, which needs a tracker that opens pull requests, and "
                    f"archive.target {target!r} doesn't: set that to github"]  # fmt: skip
        if why := sdlc.archive_unavailable(r.main, r.cfg):
            return [f"no pull request can be opened or read from here: {why}"]
        if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
            return [f"no remote {r.remote!r} to push {sdlc.RELEASE_BRANCH} to: set release.remote"]
        return []


    def _read_release(r: _ReleasePr) -> str | None:
        """Read the release's pull request into `r.answer`, and what it said into the record: why it
        can't be read, or None. A first run that stopped between opening it and recording it finds it
        by the branch, and takes it as its own only when its head is the commit release made. One that
        merged with the commit a remake was about to replace is that commit's release (`was`)."""
        entry = r.entry or {}
        ref = entry.get("number") or (sdlc.RELEASE_BRANCH if entry else None)
        if ref is None:
            return None
        answer = sdlc.tracker(r.main, r.cfg).proposal(ref)
        if entry.get("number") is None:
            ours = answer["state"] in ("open", "merged") and answer["head"] == entry.get("commit")
            if not ours:
                return None
            r.entry = {**entry, "number": answer["number"], "url": answer["url"]}
        elif answer["state"] == "unknown":
            return (
                f"couldn't read pull request #{ref}: {answer['why']}. Nothing was changed; release "
                "again once it can be read"
            )
        was = entry.get("was") or {}
        if answer["state"] == "merged" and answer["head"] == was.get("commit"):
            r.entry = {**r.entry, **was, "was": None}
        if not answer["auto_merge"]:
            # GitHub gives its reason only as auto-merge is asked for.
            answer = {**answer, "why": answer["why"] or (entry.get("seen") or {}).get("why")}
        r.answer = answer
        r.report["pr"] = {k: v for k, v in answer.items() if k not in ("state", "head", "sha")}
        return None if r.check_only else _save_release(r, seen=_seen(answer))


    def _release_units(rel) -> list[dict]:
        """Each unit `rel` releases as the record keeps it."""
        units = []
        for p in rel.picks:
            unit = p["unit"]
            log = [unit["changelog"]] if unit["changelog"] else []
            units.append({
                **{k: p[k] for k in ("name", "version", "next", "tag", "notes")},
                "files": [*unit["version_files"], *log], "paths": unit["paths"],
                "after_bump": p.get("after_bump"), "prepare": p.get("prepare"),
            })  # fmt: skip
        return units


    # What of a unit a yes names: its paths and what `prepare` printed are kept beside it.
    COVERED = ("name", "version", "next", "tag", "notes", "files", "after_bump", "prepare")


    def _release_covers(r: _ReleasePr, units: list[dict]) -> str:
        """The key of what a yes to this run covers: the plan, where its tag goes, and each change that
        landed too late for it. "" with nothing planned, which no yes gives."""
        if not units:
            return ""
        push = _push_plan(r.main, r.cfg, "release")
        named = {"units": [{k: u[k] for k in COVERED} for u in units], "remote": r.remote,
                 "push": push["on"]}  # fmt: skip
        return _commands_key({**named, **({"late": r.late} if r.late else {})})


    def _release_agreed(r: _ReleasePr) -> bool:
        """Whether a yes covers this run: the one just given, by its key, or the one the record keeps. A
        release with none in flight goes ahead without a key, as a local one does, and never on
        another plan's."""
        if r.asked == r.key:
            return True
        return r.asked is None if r.fresh else r.entry.get("approved") == r.key


    # ------------------------------------------------ what a release refuses


    def _release_foreign(r: _ReleasePr) -> list[str]:
        """The refusal for a commit on `sdlc-release` that release didn't push, listed; it also sets
        `r.remote_branch`, the one commit the push's lease names."""
        entry, branch = r.entry or {}, sdlc.RELEASE_BRANCH
        r.remote_branch, why = _remote_tip(r, branch)
        if why:
            return [why]
        sha = r.remote_branch
        if sha in (None, entry.get("commit"), entry.get("pushed")):
            return []
        said, back = _others_commits(r, branch, sha, entry.get("pushed"))
        return [
            f"{branch} on {r.remote} holds commits release didn't push, which it never overwrites: "
            f"{said}. Keep what you want of them on a branch of its own, then take them off "
            f"{r.remote} yourself with `{back}`, and release again"
        ]


    def _release_unready(r: _ReleasePr) -> list[str]:
        """Everything that stops the release from being proposed or made again, read before a file is
        written: the plan the person saw must be the plan of what the remote holds."""
        ahead = _local_ahead(r)
        found = ahead + _release_foreign(r)
        if not ahead and sdlc._git(r.main, "rev-parse", f"refs/heads/{r.trunk}") != r.tip:
            found.append(
                f"{r.trunk} is behind {r.remote}'s: `git pull --ff-only {r.remote} {r.trunk}`, and "
                "release again"
            )
        if why := _no_rebase_merge(r):
            found.append(why)
        return found


    # ------------------------------------------------ proposing a release, or making it again


    def _propose_release(r: _ReleasePr) -> int:
        """Make the release commit on the base branch's tip and open its pull request, or bring the
        open one up to date. The record is written before the push and after each step past it, so a
        rerun goes on from any stop, and a commit already made for this base and this plan is the one
        that goes."""
        entry = r.entry or {}
        r.report["refusals"] += _release_unready(r)
        made = (entry.get("base"), entry.get("approved")) == (r.tip, r.key)
        made = made and _held_here(r.main, entry.get("commit"))
        edits = [] if made else sdlc._release_edits(r.plan)
        if r.check_only or r.report["refusals"]:
            names = [*(name for name, _ in edits), *([] if made else ["commit"])]
            return _ask_release(r, [*names, "push branch", "pull request"])
        if not _release_agreed(r):
            return _refuse(r, "this isn't the release the last yes named: run /sdlc:release again, "
                              "which shows what changed and asks")  # fmt: skip
        begun = {"number": None, "url": None, "told": None, "seen": {}} if r.fresh else {}
        if made:
            why = _save_release(r, **begun) if begun else None
        else:
            why = _make_release(r, edits, begun)
        if why:
            return _refuse(r, why)
        commit, branch = r.entry["commit"], sdlc.RELEASE_BRANCH
        if r.remote_branch != commit:
            if err := _push_change(r.main, r.remote, branch, commit, r.remote_branch, r.trunk):
                return _refuse(r, f"pushing {branch} failed: {err}. Nothing is lost: release again "
                                  "once the cause is fixed", *_release_foreign(r))  # fmt: skip
            r.report["done"].append("push branch")
        if err := _save_release(r, pushed=commit, was=None):
            return _refuse(r, err)
        return _tell_release(r)


    def _make_release(r: _ReleasePr, edits: list, begun: dict) -> str | None:
        """Edit the files in the main checkout, as a local release does, make the commit from them, put
        the checkout back, and record it: why not, or None."""
        report, entry = r.report, r.entry or {}
        for i, (name, step) in enumerate(edits):
            if err := step():
                report["skipped"] = [n for n, _ in edits[i:]]
                return f"{name} failed: {err}"
            report["done"].append(name)
        commit, why = _release_commit(r)
        ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
        why = why or sdlc._git_err(r.main, "update-ref", ref, commit)
        sdlc._restore_release(r.plan, built=not why)
        if why:
            return why
        report["done"].append("commit")
        # GitHub may still merge the commit this one replaces, until the push.
        kept = ("commit", "base", "subject", "plan", "approved")
        was = entry.get("was")
        if not begun and entry.get("pushed") and entry["pushed"] == entry["commit"]:
            was = {k: entry[k] for k in kept}
        units = _release_units(r.plan)
        for unit, holder in zip(units, r.plan.holders, strict=True):
            unit["prepared"] = holder.get("prepared")
        return _save_release(
            r, **begun, base=r.tip, commit=commit, pushed=r.remote_branch, subject=r.plan.subject,
            plan=units, approved=r.key, asked=r.plan.asked, was=was,
        )  # fmt: skip


    def _release_commit(r: _ReleasePr) -> tuple[str, str | None]:
        """(the release commit on the base branch's tip, why not): the files as the edits left them, in
        an index of its own, so the base branch here never moves and no hook of its commits runs."""
        report = r.report
        if sdlc._git(r.main, "rev-parse", "HEAD") != r.tip:
            return "", (f"{r.trunk} moved while the release's commands ran, so its files were put "
                        "back: release again")  # fmt: skip
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as tmp:
            env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
            # Forced: a file `after_bump` staged goes in as a local release takes it, ignored or not.
            for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
                made = _git_bytes(r.main, *args, env=env)
                if made.returncode:
                    break
        if not made.returncode:
            tree = made.stdout.decode("utf-8").strip()
            said = ("-m", r.plan.subject, "-m", report["notes"])
            made = _git_bytes(r.main, "commit-tree", tree, "-p", r.tip, *said)
        if made.returncode:
            return "", f"commit failed: {made.stderr.decode('utf-8', 'replace').strip()}"
        return made.stdout.decode("utf-8").strip(), None


    def _tell_release(r: _ReleasePr) -> int:
        """Open or update the pull request for the commit just pushed, and record it."""
        entry, report = r.entry, r.report
        body = (
            f"Merge it with *Rebase and merge*. The next `/sdlc:release` then tags the merged commit "
            f"{_tags_of(entry['plan'])}: a squash or a merge commit leaves the tag to be made by hand."
            f"\n\n{report['notes']}\n"
        )
        fresh = entry.get("told") != r.key
        said = sdlc.tracker(r.main, r.cfg).propose({
            "branch": sdlc.RELEASE_BRANCH, "base": r.trunk, "sha": entry["commit"],
            "title": entry["subject"] if fresh else None,
            "body": body[: sdlc.ISSUE_LIMIT] if fresh else None,
        })  # fmt: skip
        if said["error"]:
            return _refuse(r, f"{sdlc.RELEASE_BRANCH} is pushed, but its pull request isn't up to "
                              f"date: {said['error']}. Nothing is lost: release again")  # fmt: skip
        pr = {k: said[k] for k in ("number", "url", "auto_merge", "why")}
        seen = {"state": "open", "head": entry["commit"], "sha": None, **pr}
        err = _save_release(r, number=pr["number"], url=pr["url"], told=r.key, seen=_seen(seen))
        if err:
            return _refuse(r, err)
        report["done"].append("pull request")
        r.stands = sdlc.run_records.release_state(r.entry, "open", False)
        report.update(state=r.stands, pr={**report.get("pr", {}), **pr})
        return _said_waiting(r)


    def _said_waiting(r: _ReleasePr) -> int:
        """Report a release that waits: what moves it on, GitHub by itself or a person, and that it has
        no tag yet."""
        tags = _tags_of(r.entry["plan"])
        if r.report["pr"].get("auto_merge"):
            how = "GitHub merges it once the repo's rules pass"
        else:
            how = f"auto-merge is off: once it is approved and its checks pass, {sdlc.BY_HAND_MERGE}"
        r.report["then"] = f"No tag was made yet. {how}; then /sdlc:release tags its commit {tags}"
        return _emit(r.report, 0)


    def _wait_release(r: _ReleasePr) -> int:
        """Say how the pull request stands: nothing here waits on release, so nothing is made."""
        if why := _release_foreign(r):
            return _refuse(r, *why)
        if r.check_only:
            r.report.update(asks=False, question=None, preview=None, approves=None)
        return _said_waiting(r)


    # ------------------------------------------------ once a release has merged


    def _merged_wrong(r: _ReleasePr) -> str | None:
        """How the release merged, when it isn't as it was proposed, or None: one commit with one
        parent and the release's own subject, which a squash of one commit adds `(#N)` to, from the
        commit release pushed and holding the files it proposed. `--check` leaves the files out, since
        working them out writes to git's object store."""
        main, entry, sha = r.main, r.entry, r.answer["sha"]
        pr = f"#{entry['number']}"
        parents = (sdlc._git(main, "rev-list", "--parents", "-n", "1", sha) or "").split()[1:]
        subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
        if len(parents) != 1:
            return f"{pr} was merged with a merge commit ({sha[:10]} {subject!r})"
        if r.answer["head"] != entry["commit"]:
            return (f"{pr} merged with {str(r.answer['head'])[:10]} as its head, which isn't the "
                    "commit release pushed")  # fmt: skip
        if subject != entry["subject"]:
            return f"{pr} was squashed into another commit ({sha[:10]} {subject!r})"
        if r.check_only:
            return None
        tree, why = _replayed(main, entry["commit"], entry["base"], parents[0])
        if why:
            return why
        if tree != sdlc._git(main, "rev-parse", f"{sha}^{{tree}}"):
            return f"{sha[:10]} on {r.trunk} doesn't hold the files {pr} proposed"
        return None


    def _landed_late(r: _ReleasePr) -> list[dict]:
        """Each change that landed after the release was proposed and before it merged, so its changelog
        and notes lack it: its name, impact and note, and the tags of the units it touches. One that
        touches no released unit is another release's."""
        github = sdlc.ids_mode(r.main, r.cfg) == "github"
        found = []
        for rec in sdlc.closed_changes(r.main, r.entry["base"], f"{r.answer['sha']}^"):
            paths = sdlc.change_paths(r.main, rec) if any(u["name"] for u in r.entry["plan"]) else []
            tags = [u["tag"] for u in r.entry["plan"]
                    if not u["name"] or sdlc.risk_paths(paths, u["paths"])]  # fmt: skip
            if tags:
                found.append({"name": rec["name"], "impact": rec["impact"] or "no impact", "tags": tags,
                              "note": sdlc.release_notes([rec], github)})  # fmt: skip
        return found


    def _notes_of(r: _ReleasePr, unit: dict) -> str:
        """A unit's notes for its tag: the approved ones, then each late change's."""
        return "\n".join([unit["notes"], *(c["note"] for c in r.late if unit["tag"] in c["tags"])])


    def _said_late(r: _ReleasePr) -> str:
        """The late changes, each with its impact, and any unit whose bump they are over."""
        said = ", ".join(f"{c['name']} ({c['impact']})" for c in r.late)
        said += ", which landed after it was proposed, so its changelog lacks "
        said += "them" if len(r.late) > 1 else "it"
        for unit in r.entry["plan"]:
            impacts = [c["impact"] for c in r.late if unit["tag"] in c["tags"]]
            needs = sdlc.next_version(unit["version"], impacts)[1]
            if needs and sdlc._semver(needs) > sdlc._semver(unit["next"]):
                said += f" (their impact is higher than {unit['tag']}'s bump, which would be {needs})"
        return said


    def _release_landed(r: _ReleasePr) -> list[str]:
        """What stops a merged release from being tagged, and with none, `r.due`, `r.late` and the key
        of what a yes must cover. `--check` never fetches, so of a merge this repo doesn't hold yet it
        finds nothing, and the run does."""
        main, entry, sha = r.main, r.entry, r.answer["sha"]
        r.due, r.late = entry["plan"], []
        r.key = _release_covers(r, entry["plan"])
        if ahead := _local_ahead(r):
            return ahead
        if not _held_here(main, sha):
            return [] if r.check_only else [
                f"GitHub says #{entry['number']} merged as {sha}, which {r.remote}'s {r.trunk} "
                "doesn't hold"
            ]  # fmt: skip
        if _held_here(main, r.tip) and sha not in (
            sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{r.tip}") or ""
        ):
            return [f"{sha[:10]} isn't on {r.trunk}'s own line, so no tag may name it"]
        at = {u["tag"]: sdlc._git(main, "rev-parse", "-q", "--verify", f"refs/tags/{u['tag']}^{{commit}}")
              for u in entry["plan"]}  # fmt: skip
        if others := [t for t, commit in at.items() if commit not in (None, sha)]:
            return [f"{' and '.join(others)} names another commit than {sha[:10]}, which #"
                    f"{entry['number']} merged as: `git tag -d` it if it is wrong, and release again"
                    ]  # fmt: skip
        r.due = [u for u in entry["plan"] if at[u["tag"]] is None]
        # With every tag made, nothing is left to list: what a yes named, if one did, stands.
        r.late = _landed_late(r) if r.due else entry.get("late") or []
        r.key = _release_covers(r, entry["plan"])
        if not r.due or not (why := _merged_wrong(r)):
            return []
        if not r.check_only:
            _save_release(r, seen=_seen(r.answer, problem="shape"))
        tag = " && ".join(
            shlex.join(["git", "tag", "-a", u["tag"], "-m", u["tag"], "-m", _notes_of(r, u), sha])
            for u in r.due
        )
        late = f" It came with {_said_late(r)}: the command's notes list it." if r.late else ""
        return [f"{why}. Nothing was tagged and no branch moved.{late} If that commit is the release, "
                f"tag it yourself, and /sdlc:release does the rest: {tag}"]  # fmt: skip


    def _finish_release(r: _ReleasePr) -> int:
        """Tag the release GitHub has merged: bring the base branch here to the remote's, tag the merged
        commit, never another, with the approved notes, push the tag when `git.push` names release, and
        remove the branch and the record. It runs no host command, and a rerun picks up where a stop
        left it, a tag that names the merged commit taken as made."""
        entry, report, main = r.entry, r.report, r.main
        units, sha = entry["plan"], r.answer["sha"]
        report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
        report["push"] = {k: v for k, v in _push_plan(main, r.cfg, "release").items()
                          if k not in ("branch", "unpushed")}  # fmt: skip
        refusals = _release_landed(r)
        notes = [_notes_of(r, u) for u in units]
        if units[0]["name"]:
            report["units"] = [{**{k: u[k] for k in ("name", "version", "next", "tag")}, "notes": n}
                               for u, n in zip(units, notes, strict=True)]  # fmt: skip
            report["notes"] = "\n\n".join(f"{u['name']} {u['next']}:\n{n}"
                                          for u, n in zip(units, notes, strict=True))  # fmt: skip
        else:
            report.update({k: units[0][k] for k in ("version", "next", "tag")}, notes=notes[0])
        if refusals:
            return _refuse(r, *refusals)
        made: list[str] = []
        steps = [("fast-forward", partial(_move_base, r))]
        steps += [(sdlc._step_label(u, "tag"),
                   partial(sdlc._make_tag, main, made, u["tag"], _notes_of(r, u), sha))
                  for u in r.due]  # fmt: skip
        if r.check_only:
            pushes = ["push"] if report["push"]["on"] else []
            return _ask_release(r, [*(name for name, _ in steps), *pushes, "delete branch"])
        if not _release_agreed(r):
            why = f"{entry['subject']} merged with {_said_late(r)}" if r.late else (
                "where its tag goes isn't what the last yes named")  # fmt: skip
            return _refuse(r, f"{why}. Nothing was tagged: run /sdlc:release again, and it asks")
        if err := _save_release(r, approved=r.key, late=r.late):
            return _refuse(r, err)
        for i, (name, step) in enumerate(steps):
            if err := step():
                report["skipped"] = [n for n, _ in steps[i:]]
                return _refuse(r, f"{name} failed: {err}")
            report["done"].append(name)
        _note_release(r)
        _push_tags(r)
        _drop_release_branch(r)
        _forget_release(main, report)
        report["retro_due"] = sdlc.retro_due(main, r.cfg)
        return _emit(report, 0)


    def _note_release(r: _ReleasePr) -> None:
        """Keep what `prepare` built for the proposal on each tag, only when the merged commit holds the
        very files it was built from: anything else on the base branch by then isn't in that build."""
        units = [u for u in r.entry["plan"] if u["prepare"]]
        if not units:
            return
        trees = [sdlc._git(r.main, "rev-parse", f"{c}^{{tree}}")
                 for c in (r.entry["commit"], r.answer["sha"])]  # fmt: skip
        if trees[0] != trees[1]:
            r.report["prepared_stale"] = (
                f"{r.trunk} moved between the proposal and the merge, so what release.prepare built is "
                "of other files than the tag's: publish shows nothing prepared"
            )
            return
        for unit in units:
            holder = {"prepared": unit.get("prepared")}
            sdlc._note_prepared(r.main, unit["tag"], holder)
            if "note_error" in holder:
                r.report["note_error"] = holder["note_error"]


    def _push_tags(r: _ReleasePr) -> None:
        """Push the release's tags, and never the base branch, when `git.push` names release. One the
        remote refuses is said, and publish pushes it."""
        plan = _push_plan(r.main, r.cfg, "release")
        if not plan["on"]:
            return
        for unit in r.entry["plan"]:
            if err := _push(r.main, r.remote, f"refs/tags/{unit['tag']}"):
                r.report["push_failed"] = f"{err}; /sdlc:publish pushes it"
                return
        r.report["done"].append("push")


    def _drop_release_branch(r: _ReleasePr) -> None:
        """Delete the release's branch on the remote, unless GitHub did: with a lease naming the merged
        commit's own proposal, so a commit anyone pushed there since is left and said."""
        if why := _release_foreign(r):
            r.report["branch_left"] = why[0]
        elif r.remote_branch:
            branch = sdlc.RELEASE_BRANCH
            if err := _push_change(r.main, r.remote, branch, "", r.remote_branch, r.trunk):
                r.report["branch_left"] = f"{branch} couldn't be deleted from {r.remote}: {err}"
            else:
                r.report["done"].append("delete branch")


    def _save_release(r: _ReleasePr, **more) -> str | None:
        """Set the release's record, `r.entry` with `more` laid on: why not, or None. Under
        `_main_lock()`, by temp file and replace, so no reader sees half of it."""
        common = sdlc.git_common_dir(r.main)
        r.entry = {**(r.entry or {}), **more}
        if common is None:
            return "no git common dir to keep the release in"
        try:
            with _main_lock(r.main):
                sdlc._replace_json(common, common / sdlc.RELEASE_RECORD, r.entry)
        except OSError as e:
            return f"the release couldn't be recorded: {e}"
        return None


    def _forget_release(main: Path, report: dict) -> None:
        """Remove the release's record and its ref: a failure is said, never refused, since the release
        is over."""
        common = sdlc.git_common_dir(main)
        try:
            with _main_lock(main):
                if common:
                    (common / sdlc.RELEASE_RECORD).unlink(missing_ok=True)
        except OSError as e:
            report["proposal_left"] = f"its record couldn't be removed: {e}"
        ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
        if sdlc._git(main, "rev-parse", "--verify", "-q", ref):
            sdlc._git(main, "update-ref", "-d", ref)


    # ------------------------------------------------ a release's question


    def _tags_of(units: list[dict]) -> str:
        return ", ".join(u["tag"] for u in units)


    def _release_question(r: _ReleasePr) -> str:
        """The question release's WAIT asks for this run, word for word: everything the run does, and
        everything a later run does without asking again."""
        entry, base, remote, branch = r.entry or {}, r.trunk, r.remote, sdlc.RELEASE_BRANCH
        pr = f"#{entry.get('number')}"
        pushes = _push_plan(r.main, r.cfg, "release")["on"]
        if r.plan is None:
            late = f", with {_said_late(r)}" if r.late else ""
            noted = " with notes that list " + ("them" if len(r.late) > 1 else "it") + " too"
            tag = f"tag the merged commit {_tags_of(entry['plan'])}{noted if late else ''}"
            tag += (f", push that tag to {remote} and delete {branch} there" if pushes else
                    f", which stays here for /sdlc:publish to push, and delete {branch} from {remote}"
                    )  # fmt: skip
            return (f"Finish {entry['subject']}, merged as {pr}{late}: fast-forward {base} to "
                    f"{remote}'s, {tag}? (yes / no)")  # fmt: skip
        units, subject = _release_units(r.plan), r.plan.subject
        files = list(dict.fromkeys(f for u in units for f in u["files"]))
        ran = [u[k] for k in ("after_bump", "prepare") for u in units if u[k]]
        asked, how = f"{subject}: ", f"and open a pull request into {base}"
        if r.fresh and entry:
            asked = f"{pr} was closed without merging. {subject} afresh: "
        elif entry.get("number"):
            asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
            how = f"with a lease and update {pr}, into {base}"
        asked += f"set it in {' and '.join(files)}, " if len(units) == 1 else (
            f"set them in {' and '.join(files)}, ")  # fmt: skip
        asked += "".join(f"run {command}, " for command in ran)
        tags = _tags_of(units)
        last = (f"tags the merged commit {tags}, pushes that tag to {remote} and deletes {branch} there"
                if pushes else f"tags the merged commit {tags}, which stays here for /sdlc:publish to "
                f"push, and deletes {branch} from {remote}")  # fmt: skip
        other = "release one unit alone" if len(units) > 1 else "release as another version"
        return (
            f'{asked}commit "{subject}" with these notes on a branch of its own, push it to {remote} '
            f"as {branch} {how}, which GitHub merges by rebase once its rules pass? No tag is made "
            f"yet. A later /sdlc:release does the rest without asking: while it waits, if {base} "
            f"moved, it makes that commit again{', running those commands again,' if ran else ''} and "
            f"pushes it to {branch} with a lease; once merged, it fast-forwards {base} to {remote}'s, "
            f"{last}. (yes / {other} / no)"
        )


    def _ask_release(r: _ReleasePr, names: list[str]) -> int:
        """`--check`'s end: the steps the run would take, `names`, and its question, whether it needs
        asking (`asks`) and what its yes is shown (`preview`)."""
        report = r.report
        report["skipped"] = [f"{name} (--check)" for name in names]
        if report["refusals"]:
            return _emit(report, 1)
        report["asks"] = r.fresh or r.entry.get("approved") != r.key
        asked = dict.fromkeys(("question", "preview", "approves"))
        if report["asks"]:
            units = r.entry["plan"] if r.plan is None else _release_units(r.plan)
            # First, so long notes never cut them off.
            lines = [f"Tag, once merged: {_tags_of(units)}", f"Files: {', '.join(report['files'])}"]
            lines += ["", *report["notes"].splitlines()]
            asked = {"question": _release_question(r), "approves": r.key,
                     "preview": sdlc._preview_cut("\n".join(lines), None)}  # fmt: skip
        report.update(asked)
        return _emit(report, 0)


    PYEOF
    uv run --group dev python - <<'EOF'
    import os
    from pathlib import Path
    p = Path("scripts/closing.py"); s = p.read_text(encoding="utf-8")
    new = (Path(os.environ["TMPDIR"])/"b534/rel_pr.py").read_text(encoding="utf-8")
    def sub(old, new_):
        global s
        assert s.count(old) == 1, (s.count(old), old[:90])
        s = s.replace(old, new_)
    mark = "# ------------------------------------------------ what a repo needs first\n"
    if mark not in s:
        import re
        print([l for l in s.splitlines() if "what a repo needs first" in l]); raise SystemExit(1)
    i = s.index(mark)
    sub(mark, new + mark)
    sub("import secrets\nimport subprocess\n", "import secrets\nimport shlex\nimport subprocess\n")
    sub("from datetime import time as dtime\n", "from datetime import time as dtime\nfrom functools import partial\n")
    # the shared readers
    sub('''    sha = c.remote_branch
        if sha is None or sha in (entry.get("close"), entry.get("pushed")):
            return []
        if not c.check_only and not _held_here(c.main, sha):
            _ask_remote(c.main, "fetch", "-q", c.remote, f"refs/heads/{c.branch}")
        listed = ""
        if _held_here(c.main, sha):
            known = [s for s in (entry.get("pushed"), c.tip) if _held_here(c.main, s)]
            listed = sdlc._git(c.main, "log", "--format=%h %an: %s", sha, "--not", *known) or ""
        said = "; ".join(listed.splitlines()) or sha
        back = (f"git push --force-with-lease={c.branch}:{sha} {c.remote} "
                f"{entry['pushed']}:refs/heads/{c.branch}" if entry.get("pushed")
                else f"git push --force-with-lease={c.branch}:{sha} {c.remote} "
                f":refs/heads/{c.branch}")  # fmt: skip
        return [''', '''    sha = c.remote_branch
        if sha is None or sha in (entry.get("close"), entry.get("pushed")):
            return []
        said, back = _others_commits(c, c.branch, sha, entry.get("pushed"))
        return [''')
    sub('''def _foreign_commits(c: _Close) -> list[str]:
    ''', '''def _others_commits(c, branch: str, sha: str, pushed: str | None) -> tuple[str, str]:
        """(the commits somebody else put on the remote's `branch`, now at `sha`, listed; the command
        that puts it back to what was `pushed` here, or takes it off the remote). `--check` never
        fetches them, so it may name the tip alone."""
        if not c.check_only and not _held_here(c.main, sha):
            _ask_remote(c.main, "fetch", "-q", c.remote, f"refs/heads/{branch}")
        listed = ""
        if _held_here(c.main, sha):
            known = [s for s in (pushed, c.tip) if _held_here(c.main, s)]
            listed = sdlc._git(c.main, "log", "--format=%h %an: %s", sha, "--not", *known) or ""
        back = (f"git push --force-with-lease={branch}:{sha} {c.remote} "
                f"{pushed or ''}:refs/heads/{branch}")  # fmt: skip
        return "; ".join(listed.splitlines()) or sha, back


    def _no_rebase_merge(c) -> str | None:
        """Why the repo can't merge a pull request by rebase, or None."""
        allows = sdlc.tracker(c.main, c.cfg).proposal(None)
        if allows["rebase"] is None:
            return f"couldn't read how {c.remote} merges a pull request: {allows['why']}"
        if not allows["rebase"]:
            return (
                "the repo doesn't allow rebase merging, the one way that lands what is proposed as it "
                'was committed: turn on "Allow rebase merging" in its settings on GitHub'
            )
        return None


    def _foreign_commits(c: _Close) -> list[str]:
    ''')
    sub('''    allows = mirror.proposal(None)
        if allows["rebase"] is None:
            found.append(f"couldn't read how {c.remote} merges a pull request: {allows['why']}")
        elif not allows["rebase"]:
            found.append(
                "the repo doesn't allow rebase merging, the one way that keeps the change's commit and "
                'its `Close` apart: turn on "Allow rebase merging" in its settings on GitHub'
            )
    ''', '''    if why := _no_rebase_merge(c):
            found.append(why)
    ''')
    sub('''    """Push the change's own commit `sha` to its own branch on the remote; why not, or None. The
        plugin's only forced push, and only this far: with a lease naming the exact commit expected
        there (`expected`, None for no branch yet), so a commit anyone else pushed since is refused and
        never lost, and never the base branch or a branch that isn't a change's. It never asks for a
        password either."""
        if branch == trunk or not sdlc.DIR_RE.match(branch):
            return f"{branch} isn't a change's own branch: close pushes nothing else this way"
    ''', '''    """Push the commit `sha` to a change's own branch on the remote, or to the release's
        (`sdlc.RELEASE_BRANCH`), or with an empty `sha` delete that branch; why not, or None. The
        plugin's only forced push, and only this far: with a lease naming the exact commit expected
        there (`expected`, None for no branch yet), so a commit anyone else pushed since is refused and
        never lost, and never the base branch or a branch of another name. It never asks for a
        password either."""
        ours = sdlc.DIR_RE.match(branch) or branch == sdlc.RELEASE_BRANCH
        if branch == trunk or not ours:
            return f"{branch} isn't a change's own branch or {sdlc.RELEASE_BRANCH}: nothing else is " \\
                   "pushed this way"
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format scripts/*.py && uv run --group dev ruff check scripts
Exit: 1
Output:
         -     else:
         -         why = _make_release(r, edits, begun)
    3451 +     why = (_save_release(r, **begun) if begun else None) if made else _make_release(r, edits, begun)
    3452 |     if why:
         |
    note: This is an unsafe fix and may change runtime behavior

    E501 Line too long (102 > 100)
        --> scripts/closing.py:3651:101
         |
    3649 |     ):
    3650 |         return [f"{sha[:10]} isn't on {r.trunk}'s own line, so no tag may name it"]
    3651 |     at = {u["tag"]: sdlc._git(main, "rev-parse", "-q", "--verify", f"refs/tags/{u['tag']}^{{commit}}")
         |                                                                                                     ^^
    3652 |           for u in entry["plan"]}  # fmt: skip
    3653 |     if others := [t for t, commit in at.items() if commit not in (None, sha)]:
         |

    Found 2 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 46

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); s = p.read_text(encoding="utf-8")
    def sub(old, new_):
        global s
        assert s.count(old) == 1, (s.count(old), old[:90])
        s = s.replace(old, new_)
    sub('''    if made:
            why = _save_release(r, **begun) if begun else None
        else:
            why = _make_release(r, edits, begun)
        if why:
            return _refuse(r, why)
    ''', '''    if why := _save_release(r, **begun) if made else _make_release(r, edits, begun):
            return _refuse(r, why)
    ''')
    sub('''    at = {u["tag"]: sdlc._git(main, "rev-parse", "-q", "--verify", f"refs/tags/{u['tag']}^{{commit}}")
              for u in entry["plan"]}  # fmt: skip
    ''', '''    tags = [u["tag"] for u in entry["plan"]]
        at = {t: sdlc._git(main, "rev-parse", "-q", "--verify", f"refs/tags/{t}^{{commit}}")
              for t in tags}  # fmt: skip
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format scripts/*.py; uv run --group dev ruff check scripts; git diff --stat; uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py 2>&1 | tail -60
Exit: 0
Output:
            tag = "reader/v0.5.0" if units else "v0.5.0"
            capsys.readouterr()
            code = sdlc.cmd_publish(root)
            out = json.loads(capsys.readouterr().out)
            if land == "local":
                assert code == 1 and "has moved past" in " ".join(out["refusals"])
                assert tag not in _tags(remote)
                return
    >       assert code == 0 and _tags(remote)[tag] == _tags(root)[tag], out
    E       AssertionError: {'version': None, 'tag': None, 'remote': 'origin', 'command': None, ...}
    E       assert (1 == 0)

    tests/test_release_pull_request.py:1077: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_release_pull_request.py::test_check_writes_nothing_and_words_each_question
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[False]
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[True]
    FAILED tests/test_release_pull_request.py::test_publish_pushes_a_tag_the_base_moved_past[pr-False]
    FAILED tests/test_release_pull_request.py::test_publish_pushes_a_tag_the_base_moved_past[pr-True]
    5 failed, 76 passed in 36.75s

### Call 47

Command:
    git diff scripts/run_records.py; git diff scripts/sdlc.py | grep -n '^[+-]' | sed -n '1,60p' | cut -c1-150; grep -n "_release_pr\|_ReleasePr\|_forget_release\|release_said\|release_proposal\|release_unfinished\|_base_land\|approved" scripts/sdlc.py | head -60
Exit: 0
Output:
    6835:        help="the findings a yes approved fixing, `F2,F4`: each must read fixed",
    8297:    None for a change not held. With `held_approves` (303 R9), a hold whose yes approved the run:
    8298:    `waits on <ids> to land, then builds on its approved run`, then `/sdlc-factory:build NNN
    8299:    starts its approved run, with no question`. `status` and the board both name it."""
    8306:            return f"waits on {', '.join(waits)} to land, then builds on its approved run"
    8307:        return f"{build} starts its approved run, with no question"
    9956:    approved: str | None = None,
    9965:    through a pull request instead (`closing._release_pr()`), and a later run tags what GitHub
    9966:    merged; `approved` is that way's flag."""
    9972:    land, in_flight = _base_land(home, cfg), release_proposal(home) is not None
    9978:        r = closing._ReleasePr(home, cfg, land, check_only, approved)
    9979:        code = closing._release_pr(r, refused, plan, (version, unit))
    10025:        closing._forget_release(home, report)
    10047:    arg("--approved", help="the key `--check` gave with its question, through a pull request"),
    10051:        root, args.check, args.version, args.metrics, args.unit, approved=args.approved
    10485:        "--approved",
    10492:    return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved)
    11721:# text with ids, numbers and names filled in, and a person's reason or questions as approved.
    12725:    """Ask issue `number`'s author for what triage needs: the approved questions under a fixed
    12756:    arg("--questions-file", required=True, help="the approved questions"),

### Call 48

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py -k "words_each_question" 2>&1 | grep -E "^E" | head; grep -n "def test_check_writes_nothing_and_words" -A75 tests/test_release_pull_request.py; grep -n "def test_status_shows" -B3 -A50 tests/test_release_pull_request.py
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 49

Command:
    grep -n "def cmd_publish\|def _publish_unit\|def print_status\|def _print_units\|def cli_status\|def _publish" scripts/sdlc.py; sed -n '/^def cmd_publish/,/^def cli_publish/p' scripts/sdlc.py; sed -n '/^def _print_units/,/^def /p' scripts/sdlc.py; grep -n "git tag\|next release\|_print_units\|proposal_said" scripts/sdlc.py
Exit: 0
Output:
                due = u.get("due") or {}
                line = f"{head}since {u['since']} → {u['next']} ({u['bump']})"
                tail = f"/sdlc:release {u['name']}" if due.get("due") else _not_due(due, a)
                print(f"{line}  {tail}")


    def _not_due(due: dict, a: dict) -> str:
    190:# What a change does to the people who receive the next release, judged against the previous one,
    340:        "tag": "v{version}",  # the release tag, and the next release's boundary
    578:    """Each release unit's tags: its `name`, its `glob` for `git tag --list` and its anchored
    1144:    """Whether `git tag <rest>` only lists: a copy of `factory.py`'s `_tag_lists()` (438)."""
    5032:def proposal_said(change: str, entry: dict | None, behind: int | None = None) -> dict | None:
    9085:    below `current`, and those the next release, `nxt`, would carry."""
    9323:        out["missing"] = {"tag": tag, "hint": f'git tag -a {tag} -m "{tag}" {at}'}
    9763:        report["undo"] = f"git tag -d {' '.join(tags)} && git reset --keep HEAD~1"
    9959:    local: undone with `git tag -d` and `git reset --keep HEAD~1` until publish pushes it. Every
    14344:def _print_units(rel: dict, a: dict) -> None:
    14493:    on a pull request says so instead, with its link (`proposal_said()`, 527)."""
    14593:            _print_units(rel, a)
    14922:        rec["proposal"] = proposal_said(rec["branch"], entry, rec.get("behind"))

### Call 50

Command:
    sed -n '/^def _publish_unit/,/^def cmd_publish/p' scripts/sdlc.py; sed -n 14555,14640p scripts/sdlc.py; sed -n '/^def cli_status/,/^def /p' scripts/sdlc.py; sed -n 9300,9330p scripts/sdlc.py; grep -n "^def _pushed" -A14 scripts/sdlc.py
Exit: 0
Output:
    def _unit_plan(out: dict, changes: list[dict], rel: dict, shims: list[dict]) -> None:
        """Fill a unit's `bump`, `next`, `nothing`, `due` and `deprecations` from its changes and its
        shims: `next` only when nothing stands in the way of a release."""
        if out["version"] and not out["missing"] and not out["problems"]:
    10086:def _pushed(home: Path, remote: str, ref: str) -> bool:
    10087-    """Whether the remote holds `ref` as this repo does: a rerun's push is skipped, not repeated."""
    10088-    return _remote_sha(home, remote, ref) == _git(home, "rev-parse", ref)
    10089-
    10090-
    10091-def _unpushed(home: Path, cfg: dict) -> dict | None:
    10092-    """What the base branch holds that its remote-tracking ref doesn't: each commit, the
    10093-    closed and dropped changes among them, the oldest one's age, and the issues their closing
    10094-    lines would close, read by the tracker's `closed_by()` when it has one. Read locally, never
    10095-    over the network, so a tracking ref older than the remote under-counts and never errs; None
    10096-    with no tracking ref to compare against."""
    10097-    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    10098-    if not trunk:
    10099-        return None
    10100-    ref = f"refs/remotes/{remote}/{trunk}"

### Call 51

Command:
    grep -n "def test_check_writes_nothing_and_words" -A75 tests/test_release_pull_request.py; grep -n "def test_status_shows" -B3 -A50 tests/test_release_pull_request.py; grep -n "def _tagged_here" -A22 tests/test_release_pull_request.py; sed -n '/^def test_publish_pushes/,$p' tests/test_release_pull_request.py
Exit: 0
Output:
        kept here still goes, but only once the remote's base is where this one is; a local repo
        refuses it as before."""
        root = _units(tmp_path) if units else _repo(tmp_path, _config(land))
        if units and land == "local":
            _set_config(root, _config("local", UNITS))
        _tagged_here(root, units)
        tag = "reader/v0.5.0" if units else "v0.5.0"
        capsys.readouterr()
        code = sdlc.cmd_publish(root)
        out = json.loads(capsys.readouterr().out)
        if land == "local":
            assert code == 1 and "has moved past" in " ".join(out["refusals"])
            assert tag not in _tags(remote)
            return
        assert code == 0 and _tags(remote)[tag] == _tags(root)[tag], out
        _git(remote, "tag", "-d", tag)
        _git(root, "commit", "-q", "--allow-empty", "-m", "Only here")
        capsys.readouterr()
        assert sdlc.cmd_publish(root) == 1
        assert "has moved past" in capsys.readouterr().out and tag not in _tags(remote)

### Call 52

Command:
    D=.sdlc/work/534-release-through-a-pull-request; sed -n '/R14/,/^## Out/p' $D/spec.md | head -220; grep -n "a\[\"next_up\"\]\|No release\|_not_due\|\"missing\"" scripts/board.py | head; grep -n "def _all\b" -A14 tests/test_release_pull_request.py
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 53

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text(encoding="utf-8")
    def sub(old, new_, n=1):
        global s
        assert s.count(old) == n, (s.count(old), old[:90])
        s = s.replace(old, new_)
    # publish
    sub('''def _publish_unit(
        home: Path, cfg: dict, unit: dict, trunk: str | None, remote: str, refusals: list[str]
    ) -> dict | None:
    ''', '''def _tag_may_trail(home: Path, cfg: dict) -> bool:
        """Whether a tag the remote lacks may go although the base branch has moved past it: where
        changes land through a pull request the base moves without this checkout, so it may once the
        remote's base branch is where the one here is, as nothing but the tag is left to push (534)."""
        trunk = cfg["git"]["base"]
        through_pr = bool(trunk) and _base_land(home, cfg) == "pr"
        return through_pr and _pushed(home, cfg["release"]["remote"], f"refs/heads/{trunk}")


    def _publish_unit(
        home: Path, cfg: dict, unit: dict, trunk: str | None, remote: str, refusals: list[str],
        may_trail: bool = False,
    ) -> dict | None:  # fmt: skip
    ''')
    sub('''    will run, adding to `refusals` what stands in the way. A unit tag the remote lacks may have
        `Release …` commits after it, another unit's release (R11), and nothing else."""
    ''', '''    will run, adding to `refusals` what stands in the way. A unit tag the remote lacks may have
        `Release …` commits after it, another unit's release (R11), and nothing else, unless
        `may_trail` (`_tag_may_trail()`)."""
    ''')
    sub('''        after = _git(home, "log", "--format=%s", f"{tagged}..{trunk}") or ""
            if any(not line.startswith("Release ") for line in after.splitlines()):
    ''', '''        after = _git(home, "log", "--format=%s", f"{tagged}..{trunk}") or ""
            others = any(not line.startswith("Release ") for line in after.splitlines())
            if others and not (may_trail and _holds(home, trunk, tagged)):
    ''')
    sub('''    release couldn't make. While the tag isn't, a base branch past it is refused. With no
    ''', '''    release couldn't make. While the tag isn't, a base branch past it is refused, unless changes
        land through a pull request and the remote's is there too (`_tag_may_trail()`). With no
    ''')
    sub('''    versioned = bool(rel["version_files"]) or bool(named)
        tag = tag_ref = None
    ''', '''    versioned = bool(rel["version_files"]) or bool(named)
        may_trail = versioned and _tag_may_trail(home, cfg)
        tag = tag_ref = None
    ''')
    sub('''_publish_unit(home, cfg, unit, trunk, remote, refusals)
    ''','''_publish_unit(home, cfg, unit, trunk, remote, refusals, may_trail)
    ''')
    sub('''        elif (trunk and tagged != _git(home, "rev-parse", trunk)
                  and not _pushed(home, remote, tag_ref)):  # fmt: skip
    ''', '''        elif (trunk and tagged != _git(home, "rev-parse", trunk)
                  and not (may_trail and _holds(home, trunk, tagged))
                  and not _pushed(home, remote, tag_ref)):  # fmt: skip
    ''')
    sub('''def _unpushed(home: Path, cfg: dict) -> dict | None:
    ''', '''def _holds(home: Path, branch: str, sha: str) -> bool:
        """Whether `branch` here holds the commit `sha`."""
        return _git_err(home, "merge-base", "--is-ancestor", sha, branch) is None


    def _unpushed(home: Path, cfg: dict) -> dict | None:
    ''')
    # status
    sub('''    `{subject, tags, said, url}`, or None with none.''', '''    `{subject, units, said, url}`, or None with none.''')
    sub('''        a["release"] = unreleased(''' if False else '''    rel_cfg = cfg["release"]
        a["release_due_after"]''', '''    a["release_said"] = release_said(home, a["trunk"])
        rel_cfg = cfg["release"]
        a["release_due_after"]''')
    sub('''    if rel and (rel["changes"] or not rel["configure"] or any(shims.values())):
            print(f"\\n■ Unreleased: {len(rel['changes'])}")
            if "units" in rel:
                _print_units(rel, a)
    ''', '''    said = a.get("release_said")
        if rel and (rel["changes"] or not rel["configure"] or any(shims.values()) or said):
            # A release merged and not finished has no tag yet, so what is counted and listed since
            # the last one would be every change that ever landed.
            untagged = said and any(
                u["missing"] for u in rel.get("units", [rel]) if u.get("name") in said["units"]
            )
            changes = [] if untagged else rel["changes"]
            print("\\n■ Unreleased" + ("" if untagged else f": {len(changes)}"))
            if said:
                # In place of the next release's line, and of the hint that would tag it by hand (534).
                print(f"    {said['subject']}  → {said['said']}  {said['url'] or ''}".rstrip())
            if "units" in rel:
                _print_units(rel, a, said["units"] if said else [])
            elif said:
                pass
    ''')
    sub('''        for c in [c for c in rel["changes"] if c not in untouched]:
    ''', '''        for c in [c for c in changes if c not in untouched]:
    ''')
    sub('''        untouched = rel.get("untouched") or []
            for c''', '''        untouched = [] if untagged else rel.get("untouched") or []
            for c''')
    sub('''def _print_units(rel: dict, a: dict) -> None:
        """Status's Unreleased line for each release unit: its plan, or what stands in its way."""
    ''', '''def _print_units(rel: dict, a: dict, in_flight: list) -> None:
        """Status's Unreleased line for each release unit: its plan, or what stands in its way. None
        for one the release `in_flight` holds, which has its own line."""
    ''')
    sub('''    width = max(len(u["name"]) for u in rel["units"])
        for u in rel["units"]:
            head =''', '''    width = max(len(u["name"]) for u in rel["units"])
        for u in [u for u in rel["units"] if u["name"] not in in_flight]:
            head =''')
    p.write_text(s, encoding="utf-8", newline="\n")

    c = Path("scripts/closing.py"); s = c.read_text(encoding="utf-8")
    sub("""it makes that commit again{', running those commands again,' if ran else ''} and \"""", """it makes that commit again{' (running those commands again)' if ran else ''} and \"""")
    c.write_text(s, encoding="utf-8", newline="\n")
    t = Path("tests/test_release_pull_request.py"); s = t.read_text(encoding="utf-8")
    sub('''"while it waits, if main moved, it makes that commit again, those commands run again, and "
            "pushes it to sdlc-release with a lease;''', '''"while it waits, if main moved, it makes that commit again (running those commands again) "
            "and pushes it to sdlc-release with a lease;''')
    t.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n '"tags"' scripts/sdlc.py | head; sed -n '/^def release_said/,/^def /p' scripts/sdlc.py | tail -12; uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 54

Command:
    uptime; ps -Ao pid,etime,pcpu,command | grep -E "pytest|factory.py|check.sh" | grep -v grep | cut -c1-190 | head -30
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 55

Command:
    uv run --quiet --script <path-to-clone>/scripts/sdlc.py status 2>/dev/null | grep -A8 "■ Machine\|■ Gate"
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 56

Command:
    uv run --group dev python "$TMPDIR/b534/three.py" && sed -n '/^def release_said/,/^def deploy_ended/p' scripts/sdlc.py | tail -14
Exit: 0
Output:
            f"{again} brings it up to date, or tags it once merged",
            "merged": f"merged: {again} finishes it",
            "closed": f"its pull request was closed: {again} starts it afresh",
        }[state := run_records.release_state(entry, None, moved)]
        if state == "proposed" and seen.get("auto_merge") is False:
            said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
        elif state == "merged" and seen.get("problem") == "shape":
            said = f"merged in a way release can't tag by itself: {again} gives the way on"
        tags = [p["tag"] for p in entry.get("plan") or []]
        return {"subject": entry.get("subject") or "A release", "tags": tags, "said": said,
                "url": entry.get("url")}  # fmt: skip


    def deploy_ended(entry: dict) -> str:

### Call 57

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text(encoding="utf-8")
    def sub(old, new_):
        global s
        assert s.count(old) == 1, (s.count(old), old[:90])
        s = s.replace(old, new_)
    sub('''    tags = [p["tag"] for p in entry.get("plan") or []]
        return {"subject": entry.get("subject") or "A release", "tags": tags, "said": said,
    ''', '''    units = [p["name"] for p in entry.get("plan") or []]
        return {"subject": entry.get("subject") or "A release", "units": units, "said": said,
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests; uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py 2>&1 | grep -E "^E |FAILED|passed|failed"
Exit: 0
Output:
    564 | def _finished(root: Path, remote: Path, sha: str, out: dict, tag: str = "v0.5.0") -> None:
    565 |     """R10: the tag on `sha`, here and on the remote, on the remote base's own line, the base here at
        |                                                                                                     ^
    566 |     the remote's, and nothing of the release left."""
    567 |     assert _tags(root)[tag] == sha == _tags(remote)[tag], out
        |

    E501 Line too long (109 > 100)
       --> tests/test_release_pull_request.py:957:101
        |
    955 |         "rules pass? No tag is made yet. A later /sdlc:release does the rest without asking: "
    956 |         "while it waits, if main moved, it makes that commit again (running those commands "
    957 |         "again) and pushes it to sdlc-release with a lease; once merged, it fast-forwards main to origin's, "
        |                                                                                                     ^^^^^^^^^
    958 |         "tags the merged commit v0.5.0, pushes that tag to origin and deletes sdlc-release there. "
    959 |         "(yes / release as another version / no)"
        |

    Found 4 errors.
    81 passed in 38.10s

### Call 58

Command:
    cat tests/lifecycles.py; sed -n '/PROPOSAL_LIFECYCLE/,/^### /p' docs/PROCESS.md | head -80; grep -n "Release\|release" docs/PROCESS.md | head -60; cat tests/test_lifecycles.py | head -150
Exit: 0
Output:
            "    [*] --> lit: press\n"
            "    lit --> under_way: press, turn\n"
            "    any_1 --> broken: drop\n"
            "    broken --> [*]: bin\n"
        )


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_well_formed(name) -> None:
        """R2: every table in `run_records.py`, found by its `_LIFECYCLE` suffix, names only states it
        declares, and only commands `sdlc.py` or `factory.py` registers with the flags it names."""
        scripts = [lifecycles.registered(sdlc), lifecycles.registered(factory)]
        assert lifecycles.malformed(TABLES[name], scripts) == []


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_drawn_in_the_process_doc(name) -> None:
        """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
        that says what puts it in each state. To change one, paste the diagram this prints."""
        text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")

### Call 59

Command:
    grep -n "_push_change\|_push_faults\|_push_plan\|\"_push\"\|cmd_release" tests/test_skills.py; sed -n '/^def _push_faults/,/^def test_only_the_named/p' tests/test_skills.py; sed -n '/^def test_only_the_named_steps_push/,/^def /p' tests/test_skills.py; grep -n "GIT_OVERRIDES\|GIT_PASSED\|CLOSING_NAMES" -A40 tests/test_modules.py | sed -n 1,170p
Exit: 0
Output:
    566-    """312 R11: `updates.py`'s docstring is the update check's contract."""
    567-    doc = _module_doc(UPDATES_PY)
    --
    1568:GIT_OVERRIDES = {
    1569-    ("sdlc.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    1570-    ("sdlc.py", "_base_tree"): [
    1571-        "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    1572-    ],
    1573-    ("sdlc.py", "_fetch_notes"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1574-    ("closing.py", "_push"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1575-    # 527: a pull request's own reads and its one push, and its `Close` commit made off any index.
    1576-    ("closing.py", "_ask_remote"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1577-    ("closing.py", "_push_change"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1578-    ("closing.py", "_pr_tree"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    1579-    ("closing.py", "_pr_commit"): ["{'GIT_AUTHOR_DATE': proposed}"],
    1580-    ("updates.py", "latest_release"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1581-    # 439: the person's `hosts --fetch`, one host's base branch into its tracking ref.
    1582-    ("retro.py", "fetch_host"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1583-    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
    1584-    ("train.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],

### Call 60

Command:
    sed -n 1,235p tests/test_release_pull_request.py; grep -n "^def _shut" -A12 tests/test_release_pull_request.py; sed -n '/drawn_in_the_process_doc/,$p' tests/test_lifecycles.py; uv run --group dev python - <<'EOF'
    import sys, ast
    sys.path.insert(0,"tests")
    import lifecycles
    ASK={"release_proposal","release_state","release_said"}
    def reads(m, fn):
        return bool(lifecycles.called(fn)&ASK or fn.name in ASK or (m=="closing" and any(isinstance(n,ast.Attribute) and n.attr in("stands","fresh") and isinstance(n.ctx,ast.Load) for n in ast.walk(fn))))
    print(sorted(lifecycles.found_in_scripts(reads)))
    for k,fn in lifecycles.functions("closing",open("scripts/closing.py").read()).items():
        n=fn.end_lineno-fn.lineno+1
        if n>70: print(k,n)
    import types
    ns={}
    EOF
Exit: 0
Output:
    841-    _yes(root, capsys)
    def test_every_table_is_drawn_in_the_process_doc(name) -> None:
        """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
        that says what puts it in each state. To change one, paste the diagram this prints."""
        text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
        section = text.partition("\n## Lifecycles\n")[2].split("\n## ")[0]
        parts = [part for part in section.split("\n### ")[1:] if f"`{name}`" in part.splitlines()[0]]
        wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
        assert len(parts) == 1, f"give {name} one heading under ## Lifecycles, then:\n\n{wanted}"
        said, _, drawn = parts[0].partition("```mermaid\n")
        unsaid = [state for state in TABLES[name]["states"] if f"`{state}`" not in said]
        assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"
        assert "```mermaid\n" + drawn.partition("```\n")[0] + "```\n" == wanted, (
            f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
        )
    ['closing._ask_release', 'closing._propose_release', 'closing._release_agreed', 'closing._release_pr', 'closing._release_question', 'closing._tell_release', 'factory._start_out', 'holding.hold_release', 'holding.release_state', 'landing.rel
    closing.measure_change 100
    closing._close_commit 95
    closing._handoff 75
    closing.cmd_close 72

### Call 61

Command:
    sed -n 1585,1660p tests/test_modules.py; sed -n 80,110p tests/test_modules.py; grep -n "Six tables\|PROPOSAL_LIFECYCLE\|six \|propose(" -r docs AGENTS.md README.md scripts/*.py plugins/factory/README.md .sdlc/*.md | cut -c1-200; sed -n 1,75p scripts/closing.py
Exit: 0
Output:
    import subprocess
    import sys
    import tempfile
    import threading
    from collections.abc import Iterator
    from contextlib import ExitStack, contextmanager, suppress
    from datetime import UTC, date, datetime, timedelta
    from datetime import time as dtime
    from functools import partial
    from pathlib import Path

    import frontmatter

    sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


    def _msvcrt_lock(fd: int) -> None:
        """Wait for byte 0 of the lock file, on Windows. `LK_LOCK` gives up after ten tries, so it
        can't be the wait: retry the non-blocking form until the holder lets go. Only a held lock
        (EACCES, or EDEADLOCK, 36, the C runtime's) is retried; any other failure raises, as a

### Call 62

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("tests/test_release_lifecycle.py",
     ('"""A release landing through a pull request (534): `run_records.RELEASE_LIFECYCLE` declares its states,\nwhat moves it from one to the next and which of them release proposes, brings up to date or\nfinishes, and these hold the code to it',
      '"""A release landing through a pull request (534): `run_records.RELEASE_LIFECYCLE` declares its\nstates, what moves it from one to the next and which of them release proposes, brings up to date\nor finishes, and these hold the code to it'),
     ('''        # What `_release_pr()` would have printed.
            with monkeypatch.context():
                capsys.readouterr()
                sdlc.cmd_release(root)
    ''', '''        sdlc.cmd_release(root)
    '''))
    edit("tests/test_release_pull_request.py",
     ('"""A release landing through a pull request (534): `[git] land = "pr"`. The remote, the fake `gh` and\nthe merges GitHub makes are', '"""A release landing through a pull request (534): `[git] land = "pr"`. The remote, the fake `gh`\nand the merges GitHub makes are'),
     ("# ---------------------------------------------------------------- the base branch moved, or the plan\n", "# ---------------------------------------------------------------- the base moved, or the plan\n"),
     ('''    """R10: the tag on `sha`, here and on the remote, on the remote base's own line, the base here at
        the remote's, and''', '''    """R10: the tag on `sha`, here and on the remote, on the remote base's own line, the base here
        at the remote's, and'''),
     ('''        "again) and pushes it to sdlc-release with a lease; once merged, it fast-forwards main to origin's, "
    ''', '''        "again) and pushes it to sdlc-release with a lease; once merged, it fast-forwards main to "
            "origin's, "
    '''))
    edit("tests/test_proposal_lifecycle.py",
     ('''    "closing._forget_proposal": "takes''', '''    "run_records.release_state": "a release's (534), held by `test_release_lifecycle.py`",
        "closing._forget_proposal": "takes'''))
    edit("tests/test_modules.py",
     ('''    "_run_close_steps",
    }
    ''', '''    "_run_close_steps",
        # 534: a release's own ending through a pull request.
        "_ReleasePr",
        "_release_pr",
        "_forget_release",
    }
    '''),
     ('''    ("closing.py", "_pr_commit"): ["{'GIT_AUTHOR_DATE': proposed}"],
    ''', '''    ("closing.py", "_pr_commit"): ["{'GIT_AUTHOR_DATE': proposed}"],
        # 534: a release's commit, made off any index as that one is.
        ("closing.py", "_release_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    '''))
    edit("tests/test_skills.py",
     ('''    if callers := _callers_of(sources, "_push_change") - {"_propose"}:
    ''', '''    if callers := _callers_of(sources, "_push_change") - LEASED_CALLERS:
    '''),
     ('''def _push_faults(sources''', '''# Who may call `_push_change()`: close's proposal, of a change's own branch, and release's (534), of
    # `sdlc-release`, which its finish deletes.
    LEASED_CALLERS = {"_propose", "_propose_release", "_drop_release_branch"}


    def _push_faults(sources'''),
     ('''    `git.push` names them, behind the question each already asks. `_push_change()` (527), leased,
        of the change's own branch, is called by close alone, when the change lands through a pull
        request. Ship never pushes."""
    ''', '''    `git.push` names them, behind the question each already asks. `_push_change()` (527), leased,
        is called by close, of the change's own branch, and by release (534), of `sdlc-release`, when
        the repo lands through a pull request. Ship never pushes."""
    '''),
     ('''    assert _callers_of(sources, "_push_change") == {"_propose"}
    ''', '''    assert _callers_of(sources, "_push_change") == LEASED_CALLERS
    '''),
     ('''    assert _callers_of(sources, "_close_pr") == {"cmd_close"}
    ''', '''    assert _callers_of(sources, "_close_pr") == {"cmd_close"}
        assert _callers_of(sources, "_propose_release") == {"_release_pr"}
        assert _callers_of(sources, "_release_pr") == {"cmd_release"}
    '''),
     ('''    # `_close_preview()` has read `git.push` through `_push_plan()`.
    ''', '''    # `_close_preview()` has read `git.push` through `_push_plan()`. Release pushes the tags of one
        # its pull request landed in `_push_tags()`, which only the finish calls.
    '''),
     ('''    assert callers == {"cmd_publish", "_step_push", "cmd_release"}, callers
    ''', '''    assert callers == {"cmd_publish", "_step_push", "cmd_release", "_push_tags"}, callers
        assert _callers_of(sources, "_push_tags") == {"_finish_release"}
    '''),
     ('''    for name in ("_close_preview", "cmd_release"):
    ''', '''    for name in ("_close_preview", "_release_plan", "_push_tags"):
    '''),
    )
    EOF
    grep -n '"_pr_tree"\|"_pr_commit"' tests/test_modules.py; grep -n "_push_plan\|_release_plan(\|\"push\"\]" scripts/sdlc.py
    uv run --group dev ruff format tests scripts; uv run --group dev ruff check tests scripts
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_lifecycle.py tests/test_proposal_lifecycle.py tests/test_modules.py tests/test_skills.py 2>&1 | grep -E "^E  |FAILED|passed|failed"
Exit: 0
Output:
            where it is passed, so nothing empties or edits it between."""
            passed, loose = {}, []
                    key, rows = (path.name, fn.name), _passed(fn)
                    passed[key] = sorted((name, ast.unparse(env)) for name, env in rows)
    >       assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
    E       AssertionError: {('closing.py', '_push'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"), ('run', "sdlc.git_env({'GIT_TERMINAL_PROMPT': ..._bytes'): [('git_env', 'env'), ('run', 'sdlc.git_env(env)')], ('closing.py', '_pr_tree'): [('_g
    E       assert {('closing.py... 'env')], ...} == {('sdlc.py', ... 'env')], ...}
    E
    E         Omitting 21 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {('closing.py', '_release_commit'): [('_git_bytes', 'env')]}
    E         Use -v to get more diff
    E       AssertionError: closing._release_question in closed says '#1000 was closed without', its cell '#1 was closed without'
    E       assert not ["closing._release_question in closed says '#1000 was closed without', its cell '#1 was closed without'"]
    FAILED tests/test_modules.py::test_no_record_reader_is_defined_twice - Assert...
    FAILED tests/test_modules.py::test_every_git_call_gets_git_env - AssertionErr...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    FAILED tests/test_release_lifecycle.py::test_every_reader_says_what_its_cell_does[closed]
    4 failed, 788 passed in 39.04s
    [This command modified 4 files you've previously read: tests/test_skills.py, tests/test_release_lifecycle.py, tests/test_proposal_lifecycle.py, tests/test_modules.py. Call Read before editing.]

### Call 63

Command:
    grep -n "KEPT_APART" -B4 -A22 tests/test_modules.py | sed -n 1,90p; grep -n "def release_state" -A12 plugins/factory/scripts/holding.py; sed -n 3655,3672p scripts/closing.py
Exit: 0
Output:
    615-    why = []
    616-    if not factory.vouched(root, folder, folder / factory.run_records.HELD):
        # With every tag made, nothing is left to list: what a yes named, if one did, stands.
        r.late = _landed_late(r) if r.due else entry.get("late") or []
        r.key = _release_covers(r, entry["plan"])
        if not r.due or not (why := _merged_wrong(r)):
            return []
        if not r.check_only:
            _save_release(r, seen=_seen(r.answer, problem="shape"))
        tag = " && ".join(
            shlex.join(["git", "tag", "-a", u["tag"], "-m", u["tag"], "-m", _notes_of(r, u), sha])
            for u in r.due
        )
        late = f" It came with {_said_late(r)}: the command's notes list it." if r.late else ""
        return [f"{why}. Nothing was tagged and no branch moved.{late} If that commit is the release, "
                f"tag it yourself, and /sdlc:release does the rest: {tag}"]  # fmt: skip


    def _finish_release(r: _ReleasePr) -> int:
        """Tag the release GitHub has merged: bring the base branch here to the remote's, tag the merged

### Call 64

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("scripts/closing.py", ('''        shlex.join(["git", "tag", "-a", u["tag"], "-m", u["tag"], "-m", _notes_of(r, u), sha])
            for u in r.due
    ''', '''        "git tag -a " + shlex.join([u["tag"], "-m", u["tag"], "-m", _notes_of(r, u), sha])
            for u in r.due
    '''))
    edit("tests/test_modules.py", ('''    ("closing.py", "_pr_commit"): [("_git_bytes", "dated")],
    ''', '''    ("closing.py", "_pr_commit"): [("_git_bytes", "dated")],
        ("closing.py", "_release_commit"): [("_git_bytes", "env")],
    '''), ('''    "reviewer's reply, for the board's note",
    }
    ''', '''    "reviewer's reply, for the board's note",
        ("holding.py", "release_state"): "holding's is whether an approving hold starts its run now; "
        "the module's where a release's pull request stands (534)",
    }
    '''))
    edit("tests/test_release_pull_request.py", ('''The remote, the fake `gh`
    and the merges GitHub makes are `test_pull_request.py`'s; a landed change is built as `test_release.py`
    builds one."""''', '''The remote, the fake `gh`
    and the merges GitHub makes are `test_pull_request.py`'s; a landed change is built as
    `test_release.py` builds one."""'''))
    edit("tests/test_release_lifecycle.py", ('''    return " ".join(question.split()[:4])
    ''', '''    return re.sub(r"#\\d+", "#N", " ".join(question.split()[:4]))
    '''), ('"closed": "#1 was closed without"', '"closed": "#N was closed without"'), ("import ast\n", "import ast\nimport re\n"))
    EOF
    uv run --group dev ruff format tests scripts; uv run --group dev ruff check tests scripts
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_lifecycle.py tests/test_proposal_lifecycle.py tests/test_modules.py tests/test_skills.py tests/test_release_pull_request.py tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py tests/test_lifecycles.py tests/test_windows.py tests/test_nothing_local.py 2>&1 | grep -E "^E  |FAILED|passed|failed"
Exit: 0
Output:
    E             stale
    E             merged
    E             closed
    E             [*] --> proposed: release
    E             stale --> proposed: release
    E             proposed --> stale: by hand, release
    E             proposed --> merged: by hand
    E             stale --> merged: by hand
    E             proposed --> closed: by hand
    E             stale --> closed: by hand
    E             closed --> proposed: by hand
    E             merged --> [*]: release
    E             closed --> [*]: release
    E         ```
    E
    E       assert 0 == 1
    E        +  where 0 = len([])
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[RELEASE_LIFECYCLE]
    1 failed, 1499 passed, 1 skipped in 144.25s (0:02:24)
    [This command modified 2 files you've previously read: tests/test_release_lifecycle.py, tests/test_modules.py. Call Read before editing.]

### Call 65

Command:
    grep -n "pull request\|pull_request\|\[git\] land\|land = \|git.land" docs/REFERENCE.md docs/FEATURES.md README.md docs/CONTRIBUTING.md AGENTS.md docs/PROCESS.md skills/close/*.md | cut -c1-210; grep -n "^#.*[Rr]elease\|^#.*Landing through" docs/*.md README.md
Exit: 0
Output:
    docs/PROCESS.md:125:only while it waits on a pull request that hasn't merged.
    docs/PROCESS.md:239:### A change's pull request: `PROPOSAL_LIFECYCLE`
    docs/PROCESS.md:241:Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
    docs/PROCESS.md:242:says of its pull request, and whether anything moved since close last pushed. It is `proposed`
    skills/close/pull-request.md:1:# Close — through a pull request
    skills/close/pull-request.md:11:branch moved, or the change was shipped again), `merged` or `closed`. `pr` is the pull request:
    skills/close/pull-request.md:21:- **Commits only the local base branch has.** No pull request carries them, so close stops until
    skills/close/pull-request.md:26:- **Work the pull request merged without.** The change was shipped again, and GitHub merged the
    skills/close/pull-request.md:41:Show the state, the pull request's `url` when it has one, its approvals and checks, and what
    skills/close/pull-request.md:42:`skipped` lists: the steps this run would take. When the run sends the pull request's text, show its
    skills/close/pull-request.md:68:- Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
    skills/close/pull-request.md:74:  pull request. A rebase that conflicts leaves the branch, the remote and the pull request as they
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (
    skills/close/SKILL.md:43:**A repo can land through pull requests instead.** With `[git] land = "pr"` on the base branch,
    skills/close/SKILL.md:45:pull request, and a later run, once GitHub has merged it, does the rest. The JSON says so with
    skills/close/SKILL.md:238:  pull request.
    skills/close/SKILL.md:239:- Merging, approving or reviewing a pull request, or changing a setting on GitHub: a person's.
    docs/PROCESS.md:61:## The release loop
    docs/REFERENCE.md:350:### Landing through a pull request: `[git] land`
    docs/REFERENCE.md:1781:## Releases

### Call 66

Command:
    sed -n 90,102p docs/REFERENCE.md; sed -n 350,430p docs/REFERENCE.md; sed -n 1781,1990p docs/REFERENCE.md
Exit: 0
Output:
    Important findings with their class, beside `important_unknown`, the changes with no
    `findings.md`, or one that no longer parses, whose review's `problems` say which sections, each
    with its `by`. `review_sources` compares the two ways of building from the one record: for each
    source (`ship`, `fresh`, then each factory role) the findings by rank, those answered `wrong`, and
    the changes it reviewed, counted from every `findings.md` in the window; a change with none read
    is in `review_unknown`, never a review that found nothing. The report gives one line per source.
    `landing_catches` says how often a factory change's landing caught what its build rounds passed:
    `reviewed`, the window's changes with any finding a factory role raised, and `caught`, those of
    them with an Important finding a landing round raised, fixed or recorded, each change once. The
    report gives it as `Landing catches: <caught> of <reviewed> factory-reviewed changes`.

    `process.lead` is lead time from each change's `Sdlc-Lead` (see *Metrics*): per tier and way of
    building, the changes, the median and the 85th percentile (nearest rank); each part's `share`,
    its sum over the changes that recorded it against their leads' sum, with how many `changes` that
    is; and `measured` and `unmeasured`, the changes with and without the line, which move no figure.
    `ways` gives the count, median and 85th percentile for each way alone, over every tier. It sits
    beside `process.cycle`'s `elapsed`, which is unchanged, and the report shows it under the *Cycle
    time* table. Each week of `process.throughput` counts its changes by tier, by way (`ways`) and by
    work class (`classes`, `unclassed` for a change no rule classed), every key given with its 0, and
    the report's throughput table shows the last two beside *Tiers*.

### Call 67

Command:
    sed -n 45,80p docs/PROCESS.md; sed -n 155,170p docs/PROCESS.md; sed -n 218,262p docs/CONTRIBUTING.md; sed -n 424,450p docs/CONTRIBUTING.md; grep -n "release\b\|Release" docs/FEATURES.md | cut -c1-420; grep -n -i "release" README.md docs/CONTRIBUTING.md | cut -c1-200; cat skills/close/pull-request.md; sed -n 40,60p skills/close/SKILL.md; sed -n '/^\*\*Releasing/,/^\*\*Retro/p' AGENTS.md; sed -n 90,106p AGENTS.md; sed -n 455,475p AGENTS.md
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 303s, so the command didn't run

### Call 68

Command:
    grep -n "pull-request\|word for word\|asks\b\|\"question\"" tests/test_skills.py | head -40; grep -n "def test_every_wait_asks_in_a_dialog" -A60 tests/test_skills.py; grep -n "def test_every_wait_names_its_preview" -A40 tests/test_skills.py; grep -rn "skills/release\|\"release\"" tests/*.py | grep -v "cfg\[" | cut -c1-160 | head -40
Exit: 0
Output:
    tests/test_push.py:246:    root = _released_repo(tmp_path, '[git]\npush = ["release"]\n')
    tests/test_push.py:259:    root = _released_repo(tmp_path, 'publish = "true"\n[git]\npush = ["release"]\n')
    tests/test_nits.py:285:    for skill in ("release", "publish"):
    tests/test_release.py:119:@pytest.mark.parametrize("cmd", ["unreleased", "release"])
    tests/test_release.py:130:        "release": lambda **kw: sdlc.cmd_release(root, check_only=True, **kw),
    tests/test_risk.py:69:    (root / "release").mkdir()
    tests/test_release_units.py:516:    config = UNITS + ('\n[git]\npush = ["release"]\n' if push else "")
    tests/test_readiness.py:183:    assert {"new", "ship", "close", "release", "publish", "retro-commit", "accept"} <= others
    tests/test_release_lifecycle.py:102:        ("proposed", "release"): (None, "version"),
    tests/test_release_lifecycle.py:103:        ("merged", "release"): ("rebase", "squash"),
    tests/test_release_lifecycle.py:104:        ("closed", "release"): ("again", "local"),
    tests/test_release_lifecycle.py:114:        assert command == "release"
    tests/test_release_pull_request.py:361:    for name in ("main", "release", "sdlc-release-2", "x/sdlc-release", "HEAD"):
    tests/test_retro.py:1753:        "closed": [{"change": "001-a", "release": None, "moves": ["setups up"]}], "open": [],
    tests/test_retro.py:1909:    assert _retro(root)["changes"][0]["release"] is None
    tests/test_retro.py:1913:    assert [c["release"] for c in _retro(root)["changes"]] == ["v1.0.0", "v1.1.0"]
    tests/test_skills.py:95:            "release",
    tests/test_skills.py:234:    names = {"intent", "spec", "ship", "close", "status", "health", "setup", "release"}
    tests/test_skills.py:826:    text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_skills.py:1009:    release = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")

### Call 69

Command:
    sed -n 40,60p skills/close/SKILL.md; grep -n "land.*is .pr., ask\|asks. is .false" -B2 -A6 skills/close/SKILL.md; sed -n 45,80p docs/PROCESS.md; sed -n 155,170p docs/PROCESS.md; sed -n 218,262p docs/CONTRIBUTING.md; sed -n 424,450p docs/CONTRIBUTING.md
Exit: 0
Output:
    - `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`
      with `title` and `body`, or bring the one already open from that branch up to date, then have the
      host merge it by rebase once its own rules pass, and only at `change["sha"]`, the commit close
      pushed: `{number, url, auto_merge, why, error}`. `why` is
      the host's reason when it won't merge by itself, never a failure; `error` why there is no pull
      request. A None `title` leaves an open one's text alone. With `withdraw`, a reason, it closes the
      open one with that comment, `number` None when none was open. It never merges, approves or reviews, and never opens a second;
    - `proposal(ref)`: one pull request read by number or branch: `{number, url, state, head, sha,
      approvals, checks, mergeable, auto_merge, why}`, `state` being `open`, `merged`, `closed` or
      `unknown`, which is what an unreadable one is, always with a `why`. With `ref` None, what the repo
      allows: `{rebase, squash, merge, auto_merge, signed_in, why}`, each None when it couldn't be read;
    - `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
      since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
      None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal.

    A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
    go through `_intake_tracker()`, which refuses a tracker without it: `intake` (`intake()`,
    `dangling()`), `closes` and ship's `preflight` (`titles()`), `needs-info` (`needs_info()`), and
    `mark-triaged` and `sync` (`mark()`, `open_marks()`, `open_numbers()`, `unmark()`, and

### Call 70

Command:
    grep -n "release\b\|Release" docs/FEATURES.md | cut -c1-420; grep -n -i "release" README.md docs/CONTRIBUTING.md | cut -c1-200; sed -n '/^\*\*Releasing/,/^\*\*Retro/p' AGENTS.md; sed -n 90,106p AGENTS.md; sed -n 455,475p AGENTS.md; sed -n 820,850p tests/test_skills.py; sed -n 1000,1030p tests/test_skills.py; grep -n "wait_section\|def _callers\|def _block_commands\|side file" tests/test_skills.py | head -30
Exit: 0
Output:
    287:    found = PREVIEW_CLAUSE_RE.search(" ".join(_wait_section(name).split()))
    299:    wait = _wait_section(name)
    415:    assert RETIRE_QUESTION in " ".join(_wait_section(name).split()), name
    441:    assert RETAG_QUESTION in " ".join(_wait_section("sdlc:bug").split())
    448:    flat = " ".join(_wait_section("sdlc:retro").split())
    456:    wait = _wait_section(name)
    470:    found = GATE_QUESTION_RE.findall(_wait_section("sdlc:publish"))
    496:    # A key read only in a step a side file holds is read all the same.
    746:def _callers_of(sources: list[str], callee: str) -> set[str]:
    1274:    flat = " ".join(_wait_section("sdlc:update").split())
    1440:        # Untracked too: a new side file is named in its change before ship commits it.
    1454:    never read, and one it names must exist. A side file only adds to a step: the skill's gate,
    1463:    # A bare pointer left naming a side file that was renamed names nothing the repo holds
    1502:    supervisor runs them many times a session, so what only some runs need goes in a side file
    2207:    # 508: the patch round is a side file of its own, `patch-round.md`.
    2561:    wait = " ".join(_wait_section("sdlc:intent").split())
    2787:    """189 R9: the side file cuts the figures with `retro --insights`, spawns `sdlc:insight` once
    2878:    """216 R6: no skill but autopilot's, side files included, holds `by autopilot`, `--by
    2943:    the side file is named."""
    2973:# A call to one of ship's script steps in its skill or a side file: the command and its change.

### Call 71

Command:
    grep -n '"unreleased",' -B3 -A28 scripts/sdlc.py | head -70; grep -n "closing._\|proposals\b" scripts/retro.py scripts/board.py | head; grep -n "LAND\b\|_covers\|approves" tests/test_release_pull_request.py | head -5; grep -n "FEATURES\|surface" tests/test_feature_map.py | head -20; grep -n "/sdlc:release" tests/test_feature_map.py | head
Exit: 0
Output:
    9607-    if entry["configure"]:
    9608-        refusals.append(
    9609-            "set release.version_files in .sdlc/config.toml: the files that hold the version"
    --
    12856-# checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    12857-# its paid `run` runs only in `run-cases`, which keeps asking.
    12858-READ_ONLY = (
    12859:    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    scripts/board.py:528:        lambda: sdlc.proposal_said(name, sdlc.proposals(home).get(name), entry["behind"])
    95:    code, out = _release(root, capsys, approved=shown["approves"], **flags)
    145:NEW_KEYS = {"land", "state", "pr", "asks", "question", "preview", "approves"}
    521:    old = _check(root, capsys)["approves"]
    531:        code, out = _release(root, capsys, approved=shown["approves"], **flags)
    677:    code, out = _release(root, capsys, approved=shown["approves"])
    1:"""The two maps (179): `docs/FEATURES.md`, every feature a host gets with its definition, where it
    18:FEATURES = ROOT / "docs" / "FEATURES.md"
    50:    for line in _text(FEATURES).splitlines():
    103:    text = _text(FEATURES)
    114:    text = _text(FEATURES)
    150:@pytest.mark.parametrize("path", [FEATURES, PROCESS], ids=lambda p: p.name)

### Call 72

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("tests/test_release_pull_request.py", ('''# ---------------------------------------------------------------- publish

    ''', '''def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
        """R19: the release skill reads `unreleased` first, where a merged release with no tag yet
        reads as `missing`, a tag to make by hand: `in_flight` says it is release's to finish, and a
        repo with none in flight has no such key."""

        def unreleased() -> dict:
            capsys.readouterr()
            assert sdlc.cmd_unreleased(root) == 0
            return json.loads(capsys.readouterr().out)

        root = _repo(tmp_path)
        assert "in_flight" not in unreleased()
        _yes(root, capsys)
        _merge(tmp_path, remote, fake, BRANCH, "squash")
        _refused(root, capsys, "squashed")
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        out = unreleased()
        assert out["missing"] and out["in_flight"]["subject"] == "Release 0.5.0"
        assert out["in_flight"]["url"] == fake()["prs"][0]["url"]


    # ---------------------------------------------------------------- publish

    '''))
    edit("tests/test_skills.py", ('''def _function(source: str, name: str) -> str:
    ''', '''def test_a_release_s_pull_request_question_is_the_script_s() -> None:
        """534 R18: under release's one WAIT heading, a release that lands through a pull request asks
        what `release --check` worded, whole, is skipped only on the script's `asks: false`, and after
        a yes runs with the key that question gave; the skill words none of it. A local release's
        question is as it was."""
        text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
        side = (ROOT / "skills" / "release" / "pull-request.md").read_text(encoding="utf-8")
        assert len(re.findall(r"^#+ .*WAIT", text + side, re.M)) == 1
        wait = " ".join(_wait_section("sdlc:release").split())
        assert "When the JSON's `land` is `pr`, ask its `question` instead, word for word" in wait
        assert "its `preview` as the `preview`" in wait
        assert "Only when its `asks` is `false` is there nothing to ask" in wait
        assert "`Release <next>: set it in <files>, commit" in wait, "a local release's own"
        assert "release --approved <approves>" in side and "`pull-request.md`" in text
        # Worded once, by the script: every kind it asks, none of them in the skill.
        body = _function(
            (ROOT / "scripts" / "closing.py").read_text(encoding="utf-8"), "_release_question"
        )
        for words in ("afresh: ", "again, in place of the", "Finish {", "on a branch of its own",
                      "does the rest without asking", "merged as"):  # fmt: skip
            assert words in body, words
            assert words not in " ".join((text + side).split()), words
        # A merged release has no tag yet, which `unreleased` alone reads as one to make by hand.
        step0 = " ".join(text.split("## Step 0")[1].split("## Step 1")[0].split())
        assert step0.index("`in_flight`") < step0.index("Three answers mean")


    def _function(source: str, name: str) -> str:
    '''))
    EOF
    grep -n "^def cmd_unreleased" -A22 scripts/sdlc.py
    uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_skills.py -k "in_flight or release_s_pull_request_question" 2>&1 | grep -E "^E  |FAILED|passed|failed"
Exit: 0
Output:
    9574-    return 0 if parsed else 1
    9575-
    9576-
    9577-METRICS_HELP = "each change's measured numbers too, from its Close commit's trailers"
    9578-
    9579-
    9580-@command(
    9581-    "unreleased",
    9582-    "the changes landed since the last release tag, as JSON; writes nothing",
    9583-    arg("--metrics", action="store_true", help=METRICS_HELP),
    9584-)
    9585-def cli_unreleased(root: Path, home: Path, args) -> int:
    9586-    return cmd_unreleased(root, args.metrics)
    9587-
    9588-
    E       KeyError: 'in_flight'
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/skills/release/pull-request.md'
    FAILED tests/test_release_pull_request.py::test_unreleased_says_a_release_is_in_flight
    FAILED tests/test_skills.py::test_a_release_s_pull_request_question_is_the_script_s
    2 failed, 2 passed, 643 deselected in 11.20s

### Call 73

Command:
    uv run --group dev python - <<'EOF'
    import sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("scripts/sdlc.py", ('''    """The changes since the last release, as JSON, each one's measured numbers only with
        `metrics`. Writes nothing."""
    ''', '''    """The changes since the last release, as JSON, each one's measured numbers only with
        `metrics`, and with a release waiting on its pull request, `in_flight`, what `status` says of
        it: once merged and not finished, its version has no tag, which `missing` alone would have a
        person make by hand (534). Writes nothing."""
    '''), ('''    out["changes"] = _lean(out["changes"], metrics)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if parsed else 1
    ''', '''    out["changes"] = _lean(out["changes"], metrics)
        if said := release_said(home, cfg["git"]["base"]):
            out["in_flight"] = said
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if parsed else 1
    '''))
    edit("tests/test_release_lifecycle.py", ('''    "closing._tell_release": "reads''', '''    "sdlc.cmd_unreleased": "puts `release_said()` in its JSON, for the release skill",
        "closing._tell_release": "reads'''))
    edit("skills/release/SKILL.md",
    ('''`/sdlc:publish` pushes behind its own approval. Publish still runs the host's publish command.
    ''', '''`/sdlc:publish` pushes behind its own approval. Publish still runs the host's publish command.

    **A repo can land through pull requests instead.** With `[git] land = "pr"` on the base branch,
    `main` moves only on GitHub: release pushes its commit to `sdlc-release` and opens a pull request,
    and a later run, once GitHub has merged it, makes the tag. The JSON says so with `land: "pr"`, and
    `pull-request.md`, beside this file, says what each step does then. The plugin never merges or
    approves one.
    '''),
    ('''Three answers mean there is nothing to approve yet. Say which and stop:
    ''', '''When `in_flight` is set, a release is waiting on its pull request: read `pull-request.md` and go on
    to Step 1. Otherwise, with `config`'s `git.land` at `pr`, read it before Step 1 all the same.

    Three answers mean there is nothing to approve yet. Say which and stop:
    '''),
    ('''Ask it with `AskUserQuestion`: the text before its parentheses''', '''When the JSON's `land` is `pr`, ask its `question` instead, word for word, with its `preview` as the
    `preview` of each yes option: the script words it from what that run and the ones after it do. Only
    when its `asks` is `false` is there nothing to ask, since an earlier yes covers the run: say so, and
    go on to Step 3.

    Ask it with `AskUserQuestion`: the text before its parentheses'''))
    edit("skills/publish/SKILL.md", ('''remote doesn't have yet (changes were closed after the release; release again so they are in it),
    or no such remote.''', '''remote doesn't have yet (changes were closed after the release; release again so they are in it;
    with `git.land` at `pr`, only while the remote's `main` isn't where this one is), or no such remote.'''))
    edit("skills/status/SKILL.md", ('''it is; `/sdlc:release` still works whenever the person chooses.
    ''', '''it is; `/sdlc:release` still works whenever the person chooses. A release waiting on its pull request
    has a line there instead, `Release X.Y.Z  → …`, with what it waits on and its URL.
    '''), ('''   `not due` is a batch still filling: mention it only when the person asks.
    ''', '''   `not due` is a batch still filling: mention it only when the person asks. A release's own `→` line
       there gives this step too, `/sdlc:release`, whether or not one is due, but one only `waiting on
       review` goes after every other pick's step.
    '''))
    import lifecycles, importlib.util
    from factory_helpers import factory
    d = lifecycles.diagram(factory.run_records.RELEASE_LIFECYCLE)
    edit("docs/PROCESS.md", ('''    any_1 --> [*]: close
    ```
    ''', f'''    any_1 --> [*]: close
    ```

    ### A release's pull request: `RELEASE_LIFECYCLE`

    Where the base branch's `[git] land` is `"pr"`, release's own record, what GitHub says of its pull
    request, and whether anything moved since release last pushed. It is `proposed` while it waits on
    GitHub, and `stale` once the base branch moved, another version or unit was asked for, or a run
    stopped part way: release then makes its commit again. `merged` and `closed` are GitHub's word.
    Release tags a merged one and is done with it. A closed one counts as none in flight, so the next
    release starts afresh, and reopened it is proposed again.

    ```mermaid
    {d}```
    ''') if Path("docs/PROCESS.md").read_text().count("    any_1 --> [*]: close\n```\n") == 1 else ("X", "X"),
    ('''  wrelease --> tagged["writes: the version files, the changelog, a Release commit and its tag"]
    ''', '''  wrelease --> tagged["writes: the version files, the changelog, a Release commit and its tag"]
      wrelease -.->|git.land is pr| prrelease["a pull request, waiting on review<br/>GitHub merges it by rebase; a later release tags the merged commit"]
      prrelease --> tagged
    '''))
    EOF
    sed -n '/^## Lifecycles/,/^### /p' docs/PROCESS.md; git diff docs/PROCESS.md | head -70
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_skills.py tests/test_lifecycles.py tests/test_release_lifecycle.py tests/test_feature_map.py tests/test_proposal_lifecycle.py 2>&1 | grep -E "^E  |FAILED|passed|failed"
Exit: 0
Output:
    +release starts afresh, and reopened it is proposed again.
    +
    +```mermaid
    +stateDiagram-v2
    +    proposed
    +    stale
    +    merged
    +    closed
    +    [*] --> proposed: release
    +    stale --> proposed: release
    +    proposed --> stale: by hand, release
    +    proposed --> merged: by hand
    +    stale --> merged: by hand
    +    proposed --> closed: by hand
    +    stale --> closed: by hand
    +    closed --> proposed: by hand
    +    merged --> [*]: release
    +    closed --> [*]: release
    +```
    738 passed in 59.10s

### Call 74

Command:
    sed -n 59p docs/FEATURES.md; sed -n 104,106p docs/FEATURES.md; grep -n "git.land\|\`land\`" docs/FEATURES.md | cut -c1-300; sed -n 24,40p README.md; sed -n 153,160p README.md; sed -n 2865,2878p tests/test_skills.py; grep -n "release.*push\|push.*release" docs/REFERENCE.md | cut -c1-220
Exit: 0
Output:
        for skill in ("idea", "bug"):
            step = _steps(skill)["3"]
            assert "Origin: host" in step, skill
            assert "Origin: self" not in _skill_text(ROOT / "skills" / skill / "SKILL.md"), skill
            assert (
                "Origin: <host, only when the person's account says it was found in another repo>"
            ) in step, skill
            assert re.search(r"found here gets no line", step), skill
            values = ORIGIN_VALUE_RE.findall(step)
            assert values and set(values) == {"host"}, (skill, values)


    67:remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
    100:push = ["close", "release"]                 # optional: the steps that push main, inside their own approval; unset = both with archive.target github, else []
    156:`archive.command`, `git.push` and `release.remote`, where it pushes, and `git.land`, whether it
    308:with it, close fast-forwards it, release tags it, close, release or publish pushes it, and
    426:- **A release still pushes the base branch,** which a protected one refuses.
    1814:approval of its own, pushes `main` and the tag release didn't, never forced, and runs
    1848:`release.prepare` can also show what a push will upload without building anything:
    1853:skips the upload. After that mark, publish pushes the notes ref to `release.remote`, never forced,

### Call 75

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("docs/REFERENCE.md",
    ('land = "local"                              # the default: close lands on the local base branch; "pr" = through a pull request\n',
     'land = "local"                              # the default: close and release land on the local base branch; "pr" = through a pull request\n'),
    ('''  setup, a retrospective, a release and a `Drop` still commit there, and no pull request carries
      them. Close lists them:''', '''  setup, a retrospective and a `Drop` still commit there, and no pull request carries them. Close
      and release list them:'''),
    ('''- **A release still pushes the base branch,** which a protected one refuses.
    ''', ''),
    ('''**To switch,** run `sdlc.py pr-check`''', '''**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
    request*.

    **To switch,** run `sdlc.py pr-check`'''),
    ('''which never migrates) is not a shim and has no entry.
    ''', '''which never migrates) is not a shim and has no entry.

    **Through a pull request: `[git] land = "pr"`.** Where changes land that way, so does a release, and
    no run of it pushes the base branch:

    1. **The first run proposes it.** It sets the files and runs `after_bump` and `prepare` in the main
       checkout as above, makes the `Release X.Y.Z` commit on the remote's tip without moving a branch,
       and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
       with the notes, that GitHub merges by rebase once its rules pass. No tag is made yet. The local
       base branch must be where the remote's is: behind, release names the `git pull --ff-only`; with
       commits of its own, it lists them.
    2. **While it waits,** a run says how the pull request stands. With the base branch moved and the
       plan the same, it makes the commit again, running those commands again, and updates the same
       pull request, asking nothing. With another version, unit or landed change, `release --check`
       asks again. A bare run keeps the `--version` and `--unit` the release was proposed with.
    3. **Once GitHub has merged it,** the next run brings the local base branch to the remote's, tags
       the merged commit with the approved notes, pushes the tag when `git.push` names `release`,
       deletes `sdlc-release` from the remote, and runs none of the host's commands.

    One question covers all three. `release --check` words it, writing and fetching nothing, and prints
    `approves`, a key to the plan it named, which the run after a yes takes as `--approved <key>`.

    - **A change that lands after the proposal and before the merge** isn't in the changelog. Release
      finds it, tags nothing, and asks once more, naming it with its impact; after that yes the tag's
      notes list it too.
    - **Merged by squash, with a merge commit or with another commit as its head,** nothing is tagged.
      The refusal gives the `git tag -a` command for the merged commit, and once that tag is made,
      release does the rest.
    - **Closed unmerged,** it counts as no release: the next run asks to propose it afresh, or makes a
      local one if the key is back at `local`.
    - **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    - **What `prepare` built** is noted on the tag only when the merged commit holds the files it was
      built from. Otherwise `prepared_stale` says so, and publish shows nothing prepared.

    There is no `undo`. `/sdlc:status` shows the release in place of the next one's line, from what
    release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    release already proposed finishes this way even after the key goes back to `local`. As the base
    branch moves without you here, publish pushes a tag the remote lacks although landed work follows
    it, once the remote's base branch is where yours is.
    '''))
    edit("docs/CONTRIBUTING.md",
    ("Six tables in `scripts/run_records.py`", "Seven tables in `scripts/run_records.py`"),
    ('''| `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    ''', '''| `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    | `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |
    '''),
    ('''first two, and close refuses a tracker without them by name:
    ''', '''first two, and close and release refuse a tracker without them by name:
    '''),
    ('''and only at `change["sha"]`, the commit close
      pushed:''', '''and only at `change["sha"]`, the commit close
      or release pushed:'''))
    edit("AGENTS.md",
    ('''`MEMBER_LIFECYCLE` for each change in it), a deploy (`DEPLOY_LIFECYCLE`) and a change's pull request
    (`PROPOSAL_LIFECYCLE`) are where their states, moves and guards are declared. A guard a table names
    is read from it,''', '''`MEMBER_LIFECYCLE` for each change in it), a deploy (`DEPLOY_LIFECYCLE`), a change's pull request
    (`PROPOSAL_LIFECYCLE`) and a release's (`RELEASE_LIFECYCLE`) are where their states, moves and
    guards are declared. A guard a table names is read from it,'''),
    ('''path kept for good (whatever reads what history holds) is not a shim. REFERENCE.md, *Releases*.
    ''', '''path kept for good (whatever reads what history holds) is not a shim. REFERENCE.md, *Releases*.
    Where the base branch's `[git] land` is `"pr"`, or a release is already proposed, `cmd_release()`
    hands the release to `closing._release_pr()` (534): the same plan and file steps, then a commit made
    off any index and pushed as `sdlc-release` alone, and by `run_records.release_state()` a later run
    waits, makes it again or tags what GitHub merged. It never tags a commit the remote's base branch
    doesn't hold, or one GitHub didn't merge as it was proposed, and its finish runs no host command.
    Its record, `RELEASE_RECORD` in the git common dir, holds the plan a yes covered (`approved`), and a
    run on another plan, or with a change that landed too late for the changelog, asks first
    (`_release_agreed()`). `status` and `unreleased` read the record alone (`release_said()`).
    '''),
    ('''  `_push()`, never forced, is called only by `cmd_publish`, and by `cmd_close` and `cmd_release`
      through `_push_plan()`, so each pushes only when `git.push` names it, behind the question it
      already asks. `_push_change()`, the one forced push, is called only by close's `_propose()`, for
      a change that lands through a pull request: its own branch alone, with a lease naming the exact
      commit expected there. Ship never pushes.
    ''', '''  `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
      `cmd_close`, `cmd_release` and, for the tags of a release its pull request landed, release's
      `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
      asks. `_push_change()`, the one forced push, is called only where the repo lands through a pull
      request: by close's `_propose()`, for the change's own branch alone, and by release's
      `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the second
      deletes. Each names in its lease the exact commit expected there, and the base branch is always
      refused. Ship never pushes.
    '''))
    edit("scripts/closing.py",
    ('''`cmd_pr_check()` says what a repo needs first. This repo lists''', '''`cmd_pr_check()` says what a repo needs first. A release through one (534) is here for the same
    reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it
    proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
    (`_finish_release()`), or gives the release back to be made locally. This repo lists'''),
    ('''What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    `cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    lease naming the exact commit expected there.''', '''What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    `cmd_publish`, and by `cmd_close`, `cmd_release` and `_push_tags()` through `_push_plan()`.
    `_push_change()` is the one forced push, called by `_propose()` for a change's own branch, and by
    `_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`: never the base's, with
    a lease naming the exact commit expected there.'''))
    EOF
    git diff --stat; sed -n 3460,3500p scripts/closing.py
Exit: 0
Output:
        if why:
            return why
        report["done"].append("commit")
        # GitHub may still merge the commit this one replaces, until the push.
        kept = ("commit", "base", "subject", "plan", "approved")
        was = entry.get("was")
        if not begun and entry.get("pushed") and entry["pushed"] == entry["commit"]:
            was = {k: entry[k] for k in kept}
        units = _release_units(r.plan)
        for unit, holder in zip(units, r.plan.holders, strict=True):
            unit["prepared"] = holder.get("prepared")
        return _save_release(
            r, **begun, base=r.tip, commit=commit, pushed=r.remote_branch, subject=r.plan.subject,
            plan=units, approved=r.key, asked=r.plan.asked, was=was,
        )  # fmt: skip


    def _release_commit(r: _ReleasePr) -> tuple[str, str | None]:
        """(the release commit on the base branch's tip, why not): the files as the edits left them, in
        an index of its own, so the base branch here never moves and no hook of its commits runs."""

### Call 76

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("README.md", ('''branch takes changes only by pull request, `[git] land = "pr"` has close open one instead
    ''', '''branch takes changes only by pull request, `[git] land = "pr"` has close and release open one instead
    '''))
    edit("docs/FEATURES.md", ('''Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:release`, `landed`.
    ''', '''Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:release`, `landed`.
    - **`proposed release`**: a release waiting on its pull request, where `[git] land = "pr"`: `/sdlc:release` pushed its commit as `sdlc-release` and opened the pull request, GitHub merges it by rebase, and a later release tags the merged commit. It has no tag until then. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:release`, `proposed change`.
    '''))
    Path(".sdlc/work/534-release-through-a-pull-request/checks.md").write_text('''# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say release lands this way

    R22: each is a line of prose or a table's row, which nothing but an edit of the doc takes away.

    ```sh
    set -e
    flat() { tr -s '[:space:]' ' '; }
    part() { awk -v h="$2" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' "$1" | flat; }
    ! flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'
    part docs/REFERENCE.md '## Releases' | grep -qF 'sdlc-release'
    part docs/REFERENCE.md '### Landing through a pull request' | grep -qF 'A release goes the same way'
    rule=$(flat < AGENTS.md | sed 's/.*\\*\\*Only the named steps push\\*\\*//; s/Ship never pushes\\..*//')
    for name in _push _push_change _push_tags _propose_release _drop_release_branch; do
      printf '%s' "$rule" | grep -qF "\\`$name()\\`"
    done
    grep -qE '^\\| `RELEASE_LIFECYCLE` \\|' docs/CONTRIBUTING.md
    ```
    ''', encoding="utf-8", newline="\n")
    EOF
    awk 'length > 100' README.md AGENTS.md | head; git grep -n "still push\|land = \"pr\"\|close opens a pull\|close open" -- . ':!docs/REFERENCE.md' ':!tests' ':!.sdlc/work' | cut -c1-170
    grep -n '"accept"' scripts/sdlc.py | head -3; uv run --quiet --script scripts/sdlc.py accept 534 2>&1 | tail -20
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say release lands this way",
          "command": "set -e\nflat() { tr -s '[:space:]' ' '; }\npart() { awk -v h=\"$2\" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' \"$1\" | flat; }\n! flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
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

### Call 77

Command:
    sed -n '/^def _release_pr/,/^def _release_tracker/p' scripts/closing.py | head -90; grep -n "def test_" tests/test_release_pull_request.py; git grep -n -i "six tables\|six lifecycle\|only by .*_propose()\|called only by\|the nine\|two pushes" -- AGENTS.md README.md docs scripts skills | cut -c1-170
Exit: 0
Output:
    685:def test_a_late_change_no_higher_than_the_bump_says_nothing_of_it(
    697:def test_a_late_change_to_another_unit_asks_nothing(tmp_path, fake, remote, capsys) -> None:
    718:def test_the_finishing_run_runs_no_host_command(
    738:def test_a_refused_tag_push_never_fails_the_release(tmp_path, fake, remote, capsys) -> None:
    753:def test_a_branch_that_can_t_be_deleted_is_left(tmp_path, fake, remote, capsys, why) -> None:
    782:def test_a_finish_stopped_anywhere_is_finished_once(
    806:def test_a_remake_that_never_went_still_finishes_what_merged(
    836:def test_a_closed_pull_request_is_proposed_afresh_on_a_yes(
    855:def test_a_closed_pull_request_reopened_is_waited_on_again(tmp_path, fake, remote, capsys) -> None:
    867:def test_a_closed_one_with_the_key_at_local_is_released_here(
    889:def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
    902:def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    934:def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
    1002:def test_status_shows_the_release_in_flight(
    1044:def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    1081:def test_publish_pushes_a_tag_the_base_moved_past(
    AGENTS.md:335:`review_rounds_of()`), are the three writes made with no WAIT outside the nine above, since each is
    AGENTS.md:474:  `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
    scripts/closing.py:34:What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    scripts/sdlc.py:10071:    """Fold the remote's publish notes into this repo's; why not, or None. Called only by

### Call 78

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit(".sdlc/work/534-release-through-a-pull-request/checks.md", ("! flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'\n", "if flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'; then exit 1; fi\n"))
    edit("README.md", ('''`/sdlc:publish`), and `/sdlc:status` says when landed work isn't on the remote yet. Where the base
    branch takes changes only by pull request, `[git] land = "pr"` has close and release open one instead
    ([Landing''', '''`/sdlc:publish`), and `/sdlc:status` says when landed work isn't on the remote yet. Where the base
    branch takes changes only by pull request, `[git] land = "pr"` has close and release open one
    instead ([Landing'''))
    EOF
    sed -n 30,38p README.md
    uv run --quiet --script scripts/sdlc.py accept 534 | grep -E '"exit"|"passed"'
    # each half of the check can fail
    cp docs/REFERENCE.md "$TMPDIR/b534/ref.md"; mkdir -p "$TMPDIR/b534/chk/docs"; cp docs/CONTRIBUTING.md docs/REFERENCE.md "$TMPDIR/b534/chk/docs/"; cp AGENTS.md "$TMPDIR/b534/chk/"
    git show HEAD:docs/REFERENCE.md > "$TMPDIR/b534/chk/docs/REFERENCE.md"
    awk '/^```sh/{on=1;next} /^```/{on=0} on' .sdlc/work/534-release-through-a-pull-request/checks.md > "$TMPDIR/b534/check.sh"
    (cd "$TMPDIR/b534/chk" && sh ../check.sh; echo "old reference: $?"; cp ../ref.md docs/REFERENCE.md; sh ../check.sh; echo "all new: $?"; git -C "$OLDPWD" show HEAD:AGENTS.md > AGENTS.md; sh ../check.sh; echo "old agents: $?")
Exit: 0
Output:
    Every skill that writes shows you exactly what it will write and asks a literal yes/no question
    first. Nothing is pushed without one of those yeses: in a GitHub repo, close's and release's
    include pushing `main` (`[git] push` in `.sdlc/config.toml`, `[]` to leave it to
    `/sdlc:publish`), and `/sdlc:status` says when landed work isn't on the remote yet. Where the base
    branch takes changes only by pull request, `[git] land = "pr"` has close and release open one
    instead ([Landing through a pull request](docs/REFERENCE.md#landing-through-a-pull-request-git-land)).

    ## Install
          "exit": 0,
          "passed": true,
      "passed": true,
    old reference: 1
    all new: 0
    old agents: 1

### Call 79

Command:
    grep -n "def _push_change" -A32 scripts/closing.py; grep -n "def _tag_may_trail" scripts/sdlc.py; grep -n "def cmd_release" -A85 scripts/sdlc.py; grep -n "def _restore_release" -A25 scripts/sdlc.py
Exit: 0
Output:
    9846-    home, report = rel.home, rel.report
    9847-    _put_back(home, report["files"])
    9848-    gone = list(rel.created)
    9849-    if built and report["files"]:
    9850-        out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *report["files"])
    9851-        known = set((out or "").split("\0"))
    9852-        gone += [f for f in report["files"] if f not in known]
    9853-    for rel_path in gone:
    9854-        (home / rel_path).unlink(missing_ok=True)
    9855-    if "untracked" in report:
    9856-        now = _untracked(home)
    9857-        left = {p for p in report["files"] if p in now}
    9858-        report["untracked"] = sorted(set(report["untracked"]) | left)
    9859-
    9860-
    9861-def _run_release_command(home: Path, command: str, what: str) -> tuple[str, str | None]:
    9862-    """(what a host's `after_bump` or `prepare` printed, why it failed, or None)."""
    9863-    try:
    9864-        ran = subprocess.run(
    9865-            _sh(command), cwd=home, capture_output=True, encoding="utf-8", errors="replace",

### Call 80

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_release_pull_request.py"); s = p.read_text(encoding="utf-8")
    old = '''def _said(root: Path, capsys, monkeypatch) -> str:
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''def test_the_plugin_s_own_cases_are_said_here_too(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R17: `cases`, which release's skill puts beside its question in this plugin's repo, comes
        with a plan's `--check` this way as it does with a local one."""
        root, cases = _repo(tmp_path), {"last_full": None, "claude": "1", "full_history": []}
        assert "cases" not in _check(root, capsys)
        monkeypatch.setattr(sdlc, "_release_cases", lambda home: cases)
        assert _check(root, capsys)["cases"] == cases


    ''' + old)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_release_pull_request.py -k own_cases 2>&1 | grep -E "^E  |passed|failed"; grep -n "^def _make_tag" -A22 scripts/sdlc.py
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 81

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py 2>&1 | grep -E "^E  |FAILED|passed|failed"; grep -n "def _base_land" -A8 scripts/sdlc.py; grep -n "elif said:" -A2 scripts/sdlc.py; grep -n "return through_pr" scripts/sdlc.py; ls evals; git status --short
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 82

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_release_pull_request.py"); s = p.read_text(encoding="utf-8")
    old = '''def _said(root: Path, capsys, monkeypatch) -> str:
    '''
    assert s.count(old) == 1 and "own_cases" not in s
    s = s.replace(old, '''def test_the_plugin_s_own_cases_are_said_here_too(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R17: `cases`, which release's skill puts beside its question in this plugin's repo, comes
        with a plan's `--check` this way as it does with a local one."""
        root, cases = _repo(tmp_path), {"last_full": None, "claude": "1", "full_history": []}
        assert "cases" not in _check(root, capsys)
        monkeypatch.setattr(sdlc, "_release_cases", lambda home: cases)
        assert _check(root, capsys)["cases"] == cases


    ''' + old)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py 2>&1 | grep -E "^E  |FAILED|passed|failed"; grep -n "^def _make_tag" -A22 scripts/sdlc.py; grep -n "def _base_land" -A8 scripts/sdlc.py; grep -n "elif said:" -A2 scripts/sdlc.py; grep -n "return through_pr" scripts/sdlc.py; git status --short
Exit: 0
Output:
    10157:    return through_pr and _pushed(home, cfg["release"]["remote"], f"refs/heads/{trunk}")
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/publish/SKILL.md
     M skills/release/SKILL.md
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/534-release-through-a-pull-request/
    ?? skills/release/pull-request.md
    ?? tests/test_release_lifecycle.py
    ?? tests/test_release_pull_request.py

### Call 83

Command:
    shasum scripts/closing.py scripts/sdlc.py scripts/run_records.py skills/release/SKILL.md | tee "$TMPDIR/b534/good.sha"
Exit: 0
Output:
    85169db10116d8a8557be7ea1d4bae8545f2a116  scripts/closing.py
    b6138331474af175192ae29f3d9fa8a72341b6f1  scripts/sdlc.py
    eb9088e7e35db62af3d77ddcc115833f5231834c  scripts/run_records.py
    756db58a26880577dc56c8866df0b510edc97fc1  skills/release/SKILL.md

### Call 84

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py -k "land_is_read_from or first_run_proposes or checkout_is_as_it_was or can_t_be_proposed_is_refused or leased_push or finish_stopped_anywhere or can_t_be_read or another_plan_is_asked" 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-260
Exit: 0
Output:
    tests/test_release_pull_request.py:798: in test_a_finish_stopped_anywhere_is_finished_once
    E   AssertionError: {'version': None, 'next': None, 'tag': None, 'files': ['reader/pkg.json', 'writer/pkg.json'], ...}
    E   assert 1 == 0
    tests/test_release_pull_request.py:798: in test_a_finish_stopped_anywhere_is_finished_once
    E   AssertionError: {'version': None, 'next': None, 'tag': None, 'files': ['reader/pkg.json', 'writer/pkg.json'], ...}
    E   assert 1 == 0
    FAILED tests/test_release_pull_request.py::test_land_is_read_from_the_base_branch_s_commit
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[tag push-True]
    FAILED tests/test_release_pull_request.py::test_the_first_run_proposes_the_release[plain]
    FAILED tests/test_release_pull_request.py::test_another_plan_is_asked_again
    FAILED tests/test_release_pull_request.py::test_a_release_that_can_t_be_proposed_is_refused_first[behind]
    FAILED tests/test_release_pull_request.py::test_the_first_run_proposes_the_release[commands]
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[tag push-False]
    FAILED tests/test_release_pull_request.py::test_the_leased_push_reaches_the_release_branch_and_no_other
    FAILED tests/test_release_pull_request.py::test_the_checkout_is_as_it_was_after_a_proposal
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[branch-True]
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[forget-True]
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[branch-False]
    FAILED tests/test_release_pull_request.py::test_a_finish_stopped_anywhere_is_finished_once[tag-False]
    13 failed, 11 passed in 14.14s

### Call 85

Command:
    shasum -c "$TMPDIR/b534/good.sha"; grep -n 'r.entry = {\*\*entry, "number"' -A2 scripts/closing.py
Exit: 0
Output:
    scripts/closing.py: OK
    scripts/sdlc.py: OK
    scripts/run_records.py: OK
    skills/release/SKILL.md: OK
    3344:        r.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    3345-    elif answer["state"] == "unknown":
    3346-        return (

### Call 86

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py -k "can_t_be_read or merged_release_is_tagged or merge_in_another_shape or landed_late_is_never_lost or finishing_run_runs_no_host or branch_that_can_t_be_deleted or proposed_afresh_on_a_yes or no_unit_is_tagged or check_writes_nothing" 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-230
Exit: 0
Output:
    E   assert (0 == 1)
    tests/test_release_pull_request.py:767: in test_a_branch_that_can_t_be_deleted_is_left
    E   AssertionError: assert ('branch_left' in {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}) is ('theirs' != 'gone')
    tests/test_release_pull_request.py:965: in test_check_writes_nothing_and_words_each_question
    tests/test_release_pull_request.py:942: in check
    E   AssertionError: assert (('refs/heads...'OPEN', ...}]) == (('refs/heads...'OPEN', ...}])
    E
    E     At index 0 diff: ('refs/heads/main 9db6f8b75bb1af707b2d4f1fe666a6e6e90b8106\nrefs/remotes/origin/main 9db6f8b75bb1af707b2d4f1fe666a6e6e90b8106\nrefs/remotes/origin/sdlc-release cc1bcf9022237e3df549df08d6d99c7779cc3bc1\nrefs/
    E
    E     ...Full output truncated (2 lines hidden), use '-vv' to show
    FAILED tests/test_release_pull_request.py::test_a_merge_in_another_shape_is_refused[squash-squashed]
    FAILED tests/test_release_pull_request.py::test_a_closed_pull_request_is_proposed_afresh_on_a_yes[False]
    FAILED tests/test_release_pull_request.py::test_the_finishing_run_runs_no_host_command[True]
    FAILED tests/test_release_pull_request.py::test_a_closed_pull_request_is_proposed_afresh_on_a_yes[True]
    FAILED tests/test_release_pull_request.py::test_a_merged_release_is_tagged[after]
    FAILED tests/test_release_pull_request.py::test_no_unit_is_tagged_when_one_can_t_be
    FAILED tests/test_release_pull_request.py::test_a_change_that_landed_late_is_never_lost
    FAILED tests/test_release_pull_request.py::test_a_branch_that_can_t_be_deleted_is_left[theirs]
    FAILED tests/test_release_pull_request.py::test_check_writes_nothing_and_words_each_question
    9 failed, 8 passed in 16.26s

### Call 87

Command:
    shasum -c "$TMPDIR/b534/good.sha"
Exit: 0
Output:
    scripts/closing.py: OK
    scripts/sdlc.py: OK
    scripts/run_records.py: OK
    skills/release/SKILL.md: OK

### Call 88

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py tests/test_release_lifecycle.py -k "can_t_be_read or status_shows_the_release or table_s_guards or publish_pushes_a_tag" 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-230
Exit: 0
Output:
    E   assert ('git tag' not in ': 1\n    Re...     minor\n'
    E
    E     'git tag' is contained here:
    E            minor and 'since v' not in ': 1\n    Re...     minor\n'
    E
    E     'since v' is contained here:
    E       ns it
    E           since v0.4.2 → 0.5.0 (minor)  not due: 1 of 5 minor changes, oldest 0d of 14
    E     ?     +++++++
    E           001  thing                        minor)
    tests/test_release_pull_request.py:1114: in test_publish_pushes_a_tag_the_base_moved_past
    E   AssertionError: assert 0 == 1
    E    +  where 0 = <function cmd_publish at 0x10956e8d0>(PosixPath('<tmp>/pytest-of-<user>/pytest-4789/popen-gw1/test_publish_pushes_a_tag_the_0/repo'))
    E    +    where <function cmd_publish at 0x10956e8d0> = sdlc.cmd_publish
    FAILED tests/test_release_pull_request.py::test_publish_pushes_a_tag_the_base_moved_past[pr-True]
    FAILED tests/test_release_pull_request.py::test_a_pull_request_that_can_t_be_read_changes_nothing
    FAILED tests/test_release_lifecycle.py::test_release_goes_on_by_the_table_s_guards
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[False]
    FAILED tests/test_release_pull_request.py::test_publish_pushes_a_tag_the_base_moved_past[pr-False]
    5 failed, 3 passed in 6.33s

### Call 89

Command:
    shasum -c "$TMPDIR/b534/good.sha"
Exit: 0
Output:
    scripts/closing.py: OK
    scripts/sdlc.py: OK
    scripts/run_records.py: OK
    skills/release/SKILL.md: OK

### Call 90

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py tests/test_skills.py -k "local_release_is_as_it_was or release_s_pull_request_question" 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-230
Exit: 0
Output:
    tests/test_skills.py:709: in test_a_release_s_pull_request_question_is_the_script_s
    E   assert 'Only when its `asks` is `false` is there nothing to ask' in 'Ask literally: > `Release <next>: set it in <files>, commit "Release <next>" with these notes, and tag it <tag>? Noth....** Approval is for this release only
    tests/test_release_pull_request.py:156: in test_a_local_release_is_as_it_was
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (0 == 0 and not ({'approves', 'asks', 'land', 'pr', 'preview', 'question', ...} & {'approves', 'asks', 'changes', 'done', 'files', 'land', ...}))
    E    +  where {'approves', 'asks', 'changes', 'done', 'files', 'land', ...} = set({'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...})
    tests/test_release_pull_request.py:156: in test_a_local_release_is_as_it_was
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (0 == 0 and not ({'approves', 'asks', 'land', 'pr', 'preview', 'question', ...} & {'approves', 'asks', 'changes', 'done', 'files', 'land', ...}))
    E    +  where {'approves', 'asks', 'changes', 'done', 'files', 'land', ...} = set({'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...})
    FAILED tests/test_skills.py::test_a_release_s_pull_request_question_is_the_script_s
    FAILED tests/test_release_pull_request.py::test_a_local_release_is_as_it_was[None]
    FAILED tests/test_release_pull_request.py::test_a_local_release_is_as_it_was[local]
    3 failed in 1.41s

### Call 91

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k own_cases 2>&1 | grep -E "^E  |passed|failed"; ls .sdlc/work/534-release-through-a-pull-request; cat .sdlc/work/534-release-through-a-pull-request/notes.md .sdlc/work/534-release-through-a-pull-request/entries.md 2>/dev/null | head -40; git log -1 --format=%h; cat .sdlc/work/534-release-through-a-pull-request/decisions.md | head -20
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 92

Command:
    shasum -c "$TMPDIR/b534/good.sha"; uv run --group dev python - <<'EOF'
    from pathlib import Path
    d = Path(".sdlc/work/534-release-through-a-pull-request")
    p = d / "plan.md"; s = p.read_text(encoding="utf-8")
    def sub(old, new):
        global s
        assert s.count(old) == 1, (s.count(old), old[:80])
        s = s.replace(old, new)
    sub('''  - `cmd_publish()` and `_publish_unit()`: one shared test of a base past an unpushed tag.
      - `print_status()`, `_print_units()`: the release in flight in place of the next-release line.
    ''', '''  - `cmd_publish()` and `_publish_unit()`: one shared test of a base past an unpushed tag,
        `_tag_may_trail()`.
      - `print_status()`, `_print_units()`: the release in flight in place of the next-release line.
      - `cmd_unreleased()`: `in_flight`, only while a release waits. Found while writing the skill: a
        merged release reads there as `missing`, which the skill answers with a tag to make by hand.
    ''')
    sub('''  `sdlc-release` too, and an empty commit deletes the branch.
    ''', '''  `sdlc-release` too, and an empty commit deletes the branch. Two pieces of close's refusals come out
      as `_others_commits()` and `_no_rebase_merge()`, which both callers use.
    ''')
    sub('''- `tests/test_skills.py`: the push guards and R18. `tests/test_modules.py`: registrations.
    ''', '''- `tests/test_skills.py`: the push guards and R18. `tests/test_modules.py`: registrations, one of
      them in `KEPT_APART`: `holding.py` has a `release_state()` of its own, of another meaning.
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    n = d / "notes.md"
    line = ("- [ ] A release whose pull request was closed, then made locally with the key back at `local`, "
            "leaves `sdlc-release` on the remote. A later release through a pull request refuses it and "
            "names the command that removes it; release could delete it itself, with the lease.\n")
    old = n.read_text(encoding="utf-8") if n.exists() else "# Notes\n\n"
    if "leaves `sdlc-release` on the remote" not in old:
        n.write_text(old.rstrip("\n") + "\n" + ("" if n.exists() else "\n") + line, encoding="utf-8", newline="\n")
    print(n.read_text())
    EOF
    git grep -n -i "Six tables\|six lifecycle" ; git grep -n "_propose()" -- AGENTS.md README.md docs scripts/closing.py | cut -c1-140; git grep -n "four modes\|side files\b" -- docs/FEATURES.md | head -3; awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md docs/PROCESS.md docs/CONTRIBUTING.md skills/release/pull-request.md skills/publish/SKILL.md | head -20
Exit: 0
Output:
    AGENTS.md: 12
    AGENTS.md: 100
    AGENTS.md: 399
    docs/PROCESS.md: 20
    docs/PROCESS.md: 22
    docs/PROCESS.md: 24
    docs/PROCESS.md: 35
    docs/PROCESS.md: 40
    docs/PROCESS.md: 42
    docs/PROCESS.md: 45
    docs/PROCESS.md: 47
    docs/PROCESS.md: 50
    docs/PROCESS.md: 54
    docs/PROCESS.md: 56
    docs/PROCESS.md: 71
    docs/PROCESS.md: 74
    docs/PROCESS.md: 78
    docs/PROCESS.md: 88
    docs/PROCESS.md: 89
    docs/PROCESS.md: 90

### Call 93

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k own_cases 2>&1 | grep -E "^E  |passed|failed"; sed -n 96,102p AGENTS.md; git diff -U0 AGENTS.md | grep '^+' | awk 'length > 101'; ls .sdlc/work/534-release-through-a-pull-request
Exit: 0
Output:
    E   KeyError: 'cases'
    1 failed, 82 deselected in 1.55s
    `PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires. It
    and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    `MEMBER_LIFECYCLE` for each change in it), a deploy (`DEPLOY_LIFECYCLE`), a change's pull request
    (`PROPOSAL_LIFECYCLE`) and a release's (`RELEASE_LIFECYCLE`) are where their states, moves and
    guards are declared. A guard a table names is read from it, never listed again inline; a command with none there (`mark-spec`, `write-spec`,
    `tell`) still compares the stage itself: CONTRIBUTING.md, *The lifecycle tables*. A file with two or
    more lines starting with `<` is an unfilled scaffold.
    +guards are declared. A guard a table names is read from it, never listed again inline; a command with none there (`mark-spec`, `write-spec`,
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

### Call 94

Command:
    shasum -c "$TMPDIR/b534/good.sha"; uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text(encoding="utf-8")
    old = '''guards are declared. A guard a table names is read from it, never listed again inline; a command with none there (`mark-spec`, `write-spec`,
    `tell`) still compares the stage itself: CONTRIBUTING.md, *The lifecycle tables*. A file with two or
    more lines starting with `<` is an unfilled scaffold.
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''guards are declared. A guard a table names is read from it, never listed again inline; a command
    with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself: CONTRIBUTING.md,
    *The lifecycle tables*. A file with two or more lines starting with `<` is an unfilled scaffold.
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    sed -n 94,104p AGENTS.md
Exit: 0
Output:
    scripts/closing.py: OK
    scripts/sdlc.py: OK
    scripts/run_records.py: OK
    skills/release/SKILL.md: OK
    and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
    change between them and each step's guard, and `STAGES`, `SPEC_REQUIRED_FROM` and
    `PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires. It
    and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    `MEMBER_LIFECYCLE` for each change in it), a deploy (`DEPLOY_LIFECYCLE`), a change's pull request
    (`PROPOSAL_LIFECYCLE`) and a release's (`RELEASE_LIFECYCLE`) are where their states, moves and
    guards are declared. A guard a table names is read from it, never listed again inline; a command
    with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself: CONTRIBUTING.md,
    *The lifecycle tables*. A file with two or more lines starting with `<` is an unfilled scaffold.
    Frontmatter values (`id`, `depends_on:`, issue fields) are read as text (`frontmatter_list()`),
    never through YAML, which reads `012` as octal 10 and `1.10` as 1.1.

### Call 95

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 534
Exit: 1
Output:
    14 | reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it
    15 | proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
    16 | (`_finish_release()`), or gives the release back to be made locally. This repo lists the file in `[review] sensitive`,
       |                                                                                                     ^^^^^^^^^^^^^^^^^^
    17 | read from the base branch, so a change touching it is reviewed at full depth with the security
    18 | reviewer, while a change elsewhere in `sdlc.py` can stay light.
       |

    E501 Line too long (101 > 100)
      --> scripts/closing.py:38:101
       |
    36 | `_push_change()` is the one forced push, called by `_propose()` for a change's own branch, and by
    37 | `_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`: never the base's, with
    38 | a lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
       |                                                                                                     ^
    39 | commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    40 | folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
       |

    Found 2 errors.

### Call 96

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); s = p.read_text(encoding="utf-8")
    def sub(old, new):
        global s
        assert s.count(old) == 1, (s.count(old), old[:80])
        s = s.replace(old, new)
    sub('''(`_finish_release()`), or gives the release back to be made locally. This repo lists the file in `[review] sensitive`,
    read from the base branch, so a change touching it is reviewed at full depth with the security
    reviewer, while a change elsewhere in `sdlc.py` can stay light.
    ''', '''(`_finish_release()`), or gives the release back to be made locally. This repo lists the file in
    `[review] sensitive`, read from the base branch, so a change touching it is reviewed at full depth
    with the security reviewer, while a change elsewhere in `sdlc.py` can stay light.
    ''')
    sub('''a lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
    commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    folder every reader still needs;''', '''a lease naming the exact commit expected there. While a change waits on its pull request, its
    `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local
    branch, whose folder every reader still needs;''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (111 > 100)
      --> scripts/closing.py:40:101
       |
    38 | a lease naming the exact commit expected there. While a change waits on its pull request, its
    39 | `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local
    40 | branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
       |                                                                                                     ^^^^^^^^^^^
    41 | rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()` from its
    42 | merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
       |

    Found 1 error.

### Call 97

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 534
Exit: 1
Output:
    E501 Line too long (111 > 100)
      --> scripts/closing.py:40:101
       |
    38 | a lease naming the exact commit expected there. While a change waits on its pull request, its
    39 | `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local
    40 | branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
       |                                                                                                     ^^^^^^^^^^^
    41 | rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()` from its
    42 | merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
       |

    Found 1 error.

### Call 98

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 534
Exit: 1
Output:
    E501 Line too long (108 > 100)
      --> scripts/closing.py:41:101
       |
    39 | `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local
    40 | branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop
    41 | is safe to rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()` from its
       |                                                                                                     ^^^^^^^^
    42 | merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    43 | `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
       |

    Found 1 error.

### Call 99

Command:
    uv run --group dev ruff check . && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 534
Exit: 1
Output:
    E501 Line too long (107 > 100)
      --> scripts/closing.py:42:101
       |
    40 | branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop
    41 | is safe to rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()`
    42 | from its merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
       |                                                                                                     ^^^^^^^
    43 | `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
    44 | and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
       |

    Found 1 error.

### Call 100

Command:
    uv run --group dev ruff check . && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 534
Exit: 1
Output:
                    block.append(line)
                elif block:
                    blocks.append(block)
                    block = []
            longest = max(blocks, key=len)
            assert len(longest) <= MAP_BLOCK_LINES, (
                f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
                " where its pointer leads"
            )
    >       assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    E       AssertionError: Architecture runs to 402 lines, past 400
    E       assert 402 <= 400
    E        +  where 402 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when

    tests/test_feature_map.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    3 failed, 8271 passed, 109 skipped in 555.72s (0:09:15)

### Call 101

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    import re
    p = Path("AGENTS.md"); s = p.read_text(encoding="utf-8")
    def sub(old, new):
        global s
        assert s.count(old) == 1, (s.count(old), old[:80])
        s = s.replace(old, new)
    sub('''with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself: CONTRIBUTING.md,
    *The lifecycle tables*. A file with two or more lines starting with `<` is an unfilled scaffold.
    ''', '''with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
    CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an
    unfilled scaffold.
    ''')
    sub('''hands the release to `closing._release_pr()` (534): the same plan and file steps, then a commit made
    off any index and pushed as `sdlc-release` alone, and by `run_records.release_state()` a later run
    waits, makes it again or tags what GitHub merged. It never tags a commit the remote's base branch
    doesn't hold, or one GitHub didn't merge as it was proposed, and its finish runs no host command.
    Its record, `RELEASE_RECORD` in the git common dir, holds the plan a yes covered (`approved`), and a
    run on another plan, or with a change that landed too late for the changelog, asks first
    (`_release_agreed()`). `status` and `unreleased` read the record alone (`release_said()`).
    ''', '''hands it to `closing._release_pr()` (534): the commit goes as `sdlc-release` alone, and a later run
    waits, makes it again or tags what GitHub merged, by `run_records.release_state()`. It tags only a
    commit the remote's base branch holds, merged as it was proposed, and a run on another plan than the
    one its record (`RELEASE_RECORD`) says a yes covered asks first (`_release_agreed()`).
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    t = Path("tests/test_release_pull_request.py"); s = t.read_text(encoding="utf-8")
    m = re.search(r"def test_the_finishing_run_runs_no_host_command\((.*?)\) -> None:", s, re.S)
    print(m.group(0))
    new = re.sub(r",?\s*monkeypatch", "", m.group(0))
    s = s.replace(m.group(0), new)
    t.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format tests/test_release_pull_request.py; uv run --group dev ruff check .; uv run --group dev pytest -q -n 4 --dist worksteal tests/test_suite_shape.py tests/test_feature_map.py 2>&1 | tail -5; git grep -n "Six tables"; git status --short | head -30
Exit: 0
Output:
    21 passed in 48.13s
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/publish/SKILL.md
     M skills/release/SKILL.md
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/534-release-through-a-pull-request/
    ?? skills/release/pull-request.md
    ?? tests/test_release_lifecycle.py
    ?? tests/test_release_pull_request.py

### Call 102

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 42%]
    ........................................................................ [ 48%]
    ........................................................................ [ 54%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 72%]
    ........................................................................ [ 78%]
    ........................................................................ [ 84%]
    ........................................................................ [ 90%]
    ....................................................................s... [ 96%]
    ..........................................                               [100%]
    1193 passed, 1 skipped in 138.49s (0:02:18)

### Call 103

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    458 files already formatted

### Call 104

Command:
    uv run --quiet --script scripts/sdlc.py accept 534
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say release lands this way",
          "command": "set -e\nflat() { tr -s '[:space:]' ' '; }\npart() { awk -v h=\"$2\" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' \"$1\" | flat; }\nif flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branc
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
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

### Call 105

Command:
    ! git grep -n -e "Six tables" -e "still pushes the base branch" -e "called only by close's" -e "called only by .cmd_publish., and by" -- AGENTS.md README.md docs scripts skills
Exit: 0
Output:
    (Bash completed with no output)

### Call 106

Command:
    git diff --quiet HEAD -- tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py .sdlc/work/inbox.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 107

Command:
    git log -1 --format='%h %s'; git status --short | grep -v '^ M'
Exit: 0
Output:
    dc99970b Close 527-land-through-a-pull-request
    ?? .sdlc/work/534-release-through-a-pull-request/
    ?? skills/release/pull-request.md
    ?? tests/test_release_lifecycle.py
    ?? tests/test_release_pull_request.py

