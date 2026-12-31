# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 71047ada-e38f-44f3-8547-31ce3aebf59c
Task: build

### Call 1

Command:
    ls .sdlc/work/780-*/ && cat .sdlc/work/780-*/intent.md; cat .sdlc/work/780-*/spec.md 2>/dev/null; cat .sdlc/work/780-*/decisions.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    `land_signals()` names what it finds, saying to remove it before the yes. The train's first step for the change
    refuses the same list. `_amend_patch()` checks it too, before it stages anything, so `land --patched` in a running
    train is covered. Opening a patch round names such a path in what it prints, and refuses nothing.

    **The bug's note.** `land --close` passes `fixes_unknown` on when it proposes a change, and the train's state keeps it
    until the change is finished. `_run_steps()` gathers it from each close and `_run_end()` prints it, as `released` is.
    Step 4 of the land skill says it.

    **The `resolve` task.** Remove it from the task tables, `_land_task()`, `prompts/resolve.md` and the tests that start
    it. What reads a past run's cost row or step keeps the name.

    **The hashes.** Prove the mismatch first with a repo whose `.gitattributes` converts line endings, then compare both
    sides in one form, without changing what a snapshot holds. If that can't be done without changing it, say so in
    `_hashes_at()`'s docstring instead and report it as a finding.
    (eval):1: no matches found: .sdlc/work/780-*/spec.md
    (eval):1: no matches found: .sdlc/work/780-*/decisions.md
    ?? .sdlc/work/
    c35f4507 Close 764-a-landing-runs-only-the-checks-you-were-shown
    a1ee00e5 A landing runs only the acceptance checks you were shown or the approver cleared, and says what it couldn't read
    8fd1869c Close 769-trial-code-review-beside-ours

### Call 2

Command:
    cd plugins/factory && wc -l scripts/*.py prompts/*.md skills/land/*.md && grep -n "def _patch_item\|def _counted_dirty\|def land_signals\|def _amend_patch\|def _hashes_at\|fixes_unknown\|def _run_steps\|def _run_end\|released\b" scripts/*.py | head -80
Exit: 0
Stages: 0 0
Output:
    scripts/landing.py:4149:    """Each hold closing change `name` released (303 R8), put on close's report as `released`:
    scripts/landing.py:4153:        closed["released"] = released_by(main, name, problems)
    scripts/landing.py:4155:        closed["released"] = []
    scripts/landing.py:4156:        problems.insert(0, f"couldn't read the holds it released: {e}")
    scripts/landing.py:4309:    (`finished()`), the holds it released reported then and only then (R21). Where the pull
    scripts/landing.py:4356:            _report_released(main, name, closed)
    scripts/landing.py:4498:    released reported); else `--check` read again: with no record nothing landed, so the mark goes
    scripts/landing.py:4506:            _report_released(main, name, closed)
    scripts/landing.py:4611:    """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
    scripts/train.py:4085:def _run_end(
    scripts/train.py:4087:    released: list[dict] | None = None, deploys: list[dict] | None = None,
    scripts/train.py:4094:    made, `released`, each hold its closes released (303 R8), as `land --close` gave them, with
    scripts/train.py:4128:    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
    scripts/train.py:4184:def _run_steps(main: Path) -> int:
    scripts/train.py:4190:    released: dict[str, dict] = {}
    scripts/train.py:4191:    unreleased: list[str] = []
    scripts/train.py:4200:        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
    scripts/train.py:4201:                        reused_gates, ruled, unreleased)  # fmt: skip
    scripts/train.py:4255:                    released |= {r["change"]: r for r in out.get("released") or []}
    scripts/train.py:4257:                        unreleased.append(f"{name}: {out['released_problem']}")

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && git grep -n "fixes_unknown" | head -30; git grep -n "resolve\b" -- plugins/factory/scripts/factory.py | grep -i "task\|TASK\|\"resolve\"" | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/test_register_github.py:886:    assert report["fixes_unknown"] == {
    plugins/factory/scripts/factory.py:303:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    plugins/factory/scripts/factory.py:10092:    "resolve": "resolve", "train-resolve": "resolve", "land-review": "review",
    plugins/factory/scripts/factory.py:10162:    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
    plugins/factory/scripts/factory.py:10170:    "resolve": "builder",
    plugins/factory/scripts/factory.py:10178:    "land-mend": "mend", "resolve": "land", "train-resolve": "land",
    plugins/factory/scripts/factory.py:10190:    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
    plugins/factory/scripts/factory.py:10196:# What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    plugins/factory/scripts/factory.py:10198:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
    plugins/factory/scripts/factory.py:10248:        "resolve": {"main": "files", "gone": "gone inbox"},
    plugins/factory/scripts/factory.py:10280:                         "decided", "resolve", "train-resolve", "land-review",
    plugins/factory/scripts/factory.py:12554:    if task == "resolve":
    plugins/factory/scripts/factory.py:12558:        prompt = prompt_part("resolve", "main", files=", ".join(files))
    plugins/factory/scripts/factory.py:12565:                    "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
    plugins/factory/scripts/factory.py:12572:    if task == "train-resolve":
    plugins/factory/scripts/factory.py:12838:    if task == "train-resolve" and role not in (None, "resolver"):
    plugins/factory/scripts/factory.py:13727:    "resolve"
    plugins/factory/scripts/factory.py:13754:    _, resolved, said = _sdlc(["resolve", name], root)
    plugins/factory/scripts/factory.py:13764:    _, aborted, said = _sdlc(["resolve", name, "--abort"], root)
    plugins/factory/scripts/factory.py:17615:    "resolve",

### Call 4

Command:
    cd plugins/factory/scripts && sed -n 3700,3990p landing.py
Exit: 0
Output:
            return _close_stopped(root, folder, why, _amend_plain(why, folder.name.split("-")[0]))
        return factory.emit({"change": folder.name, "state": "moved", "moves": state["moves"]})


    def cmd_land_close(root: Path, ident: str) -> int:
        """Land change `ident`'s second half: `sdlc.py close` run from the main checkout (from inside
        the change's worktree it would keep the worktree), which merges, archives, removes the folder,
        the worktree and the branch, and pushes as `git.push` says. Its JSON passes through. In a
        train (`train_names()`), only the next change to close: the base's tip is checked against the
        tip the train expects (another tip is a move: counted once for the train, every change not
        landed unstacked to stack on the base anew, `state: moved`, nothing closed), the change's own
        commits are rebased onto the base past the `Close` commits before it (`--onto <base> <on>`),
        and past a move of the register alone (`register_only()`, counted as `register_moves`, nothing
        re-stacked or gated again; in the race after a refused close, `state: moved` with
        `register_only`, and the next reading closes the same change),
        its `runs/land-train.md` and record amended in, and after the close the train records it
        landed and the new tip it expects. Outside a train a base that moved is a stop: the train is
        what brings a change up to date. A change an earlier train committed, taken again by a train
        the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
        answers are kept for this call alone (`factory.memo_call`, 326, 388 R1)."""

### Call 5

Command:
    cd plugins/factory/scripts && sed -n 1870,2100p landing.py
Exit: 1
Output:
    (eval):cd:1: no such file or directory: plugins/factory/scripts

### Call 6

Command:
    pwd; sed -n 1870,2100p landing.py
Exit: 0
Output:
        return out


    def _deploy_for(command: str, change: str) -> str:
        """A base command (its deploy or cleanup) as close runs it for `change`: `{id}` its number."""
        return command.replace("{id}", change.split("-")[0])


    def land_question(
        batch: list[dict],
        base: str,
        moves: int | None = None,
        gated: bool = True,
        deploy: str | None = None,
        cleanup: str | None = None,
        pr: bool = False,
        joins: bool = False,
        direct: dict | None = None,
        pr_gate: dict | None = None,
    ) -> str:

### Call 7

Command:
    grep -n "def land_unreviewed\|def patch_unreviewed\|def put_back\|def _put_back\|put_back\b\|is_put_back\|def untracked_outside\|def _base_ignored" landing.py train.py patch_round.py factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    landing.py:1311:def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:
    landing.py:1338:def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    landing.py:4743:def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:
    landing.py:4758:def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    train.py:28:uncommitted on top or, where it won't apply there, nothing moved (`_put_back()`, 634). Where the
    train.py:414:def _put_back(
    train.py:2807:    undo, why, edits = _put_back(
    train.py:2875:    put_back, problems = [], []
    train.py:2888:        undo, why, edits = _put_back(
    train.py:2906:        put_back.append(entry)
    train.py:2919:    out = {"state": "stopped", "reason": reason, "put_back": put_back, "left_proposed": left,
    patch_round.py:961:    uncommitted (`train._put_back()`, 634). Why it couldn't, or None."""

### Call 8

Command:
    sed -n 1200,1420p landing.py
Exit: 0
Output:
    def base_deploy(root: Path) -> str | None:
        """The base branch's `[commands] land_deploy` (448 R12), its leading `!` dropped, `{id}` left
        in; None when unset or there is no base branch. Run by `sdlc.py close`, never by the factory:
        the landing only names it."""
        base = factory._base(root)
        command = factory._base_command(root, base, "land_deploy") if base else None
        return re.sub(r"^!\s*", "", command) if command else None


    def base_cleanup(root: Path) -> str | None:
        """The base branch's `[commands] close_cleanup` (452 R8), its leading `!` dropped, `{id}` left
        in, only while its `close_cleanup_runs` is TOML `true`, as `sdlc.py` keeps a non-bool as off;
        None otherwise, or with no base branch or a config that won't parse. Run by `sdlc.py close` as
        its last step, never by the factory: the landing only names it, never as a signal."""
        base = factory._base(root)
        if base is None:
            return None
        try:

### Call 9

Command:
    cd .. && grep -n "patch_unreviewed\|land_unreviewed(" scripts/*.py | grep -v "def " ; grep -n "def cmd_land_check\|def _land_check" scripts/*.py
Exit: 0
Output:
    scripts/landing.py:1903:    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    scripts/landing.py:2991:    """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
    scripts/landing.py:2995:    (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
    scripts/landing.py:3000:        return land_unreviewed(root, folder, cfg)
    scripts/landing.py:3001:    return patch_unreviewed(root, folder)
    scripts/landing.py:3589:    counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
    scripts/landing.py:3848:    (`patch_unreviewed()`) take. Or why it can't."""
    scripts/landing.py:2481:def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:

### Call 10

Command:
    sed -n 2975,3010p scripts/landing.py; grep -n "_unreviewed_now\|def _land_unreviewed\b" scripts/*.py | head; 
Exit: 0
Stages: 1 0
Output:
        """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
        file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
        made, no rebase has moved anything either, so a rerun reads what the first attempt read.
        For one already landed, its commit made, only what its patch rounds since changed unreviewed
        (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder)


    def land_message(
        root: Path,
        folder: Path,
        by: str,
        refs: bool,
        nits: list[str] = (),
        unreviewed: list[str] | None = (),

### Call 11

Command:
    sed -n 15,60p scripts/train.py; sed -n 400,520p scripts/train.py
Exit: 0
Output:
            return None
        rel = folder.relative_to(tree).as_posix() + "/"
        counted = factory.landing._counted_dirty(tree, folder, entries)
        return sorted(p for p in counted if not p.startswith(rel))


    def _left_diff(
        tree: Path, head: str, edits: str, left: list[str], tmp: Path
    ) -> tuple[Path | None, str | None]:
        """The left edits' diff (634): stacked commit `head` to the worktree's tree `edits` at the
        paths `left`, binary, written into `tmp`; None for one that changed nothing. Or why not."""
        diff = factory.landing._git_run(
            tree, ["--literal-pathspecs", "diff", "--binary", head, edits, "--", *left], binary=True
        )
        if diff.returncode:
            return None, "git couldn't read the diff of the edits outside its folder"
        if not diff.stdout.strip():
            return None, None
        path = tmp / "left.diff"
        path.write_bytes(diff.stdout)

### Call 12

Command:
    grep -n "^def \|BASE-TREE\|untracked" scripts/patch_round.py | head -120
Exit: 0
Stages: 0 0
Output:
    832:def loop_stop(
    860:def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
    881:def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
    900:def open_train_round(
    907:    (`BASE-TREE:`) and each untracked path outside the folder; one of a pair (614 R3) names the
    910:    nothing at all. Refused for an untracked name the record can't hold
    926:    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    928:    untracked = sorted(p for p in untracked if not p.startswith(work))
    929:    if why := broken_name_refusal(untracked):
    943:    lines.append(f"BASE-TREE: {tree}")
    944:    lines += [f"UNTRACKED: {p}" for p in untracked]
    958:def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
    971:def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    1013:def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
    1023:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    1043:def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    1047:    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    1151:def patch_unamended(root: Path, folder: Path) -> list[int]:
    1166:def _amended_in_head(root: Path, folder: Path, record: Path) -> bool:
    1178:def patch_amended(root: Path, folder: Path) -> list[int]:

### Call 13

Command:
    sed -n 1,75p scripts/patch_round.py; sed -n 405,475p scripts/patch_round.py; sed -n 895,960p scripts/patch_round.py
Exit: 0
Output:
            f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])
        ]
        lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in untracked]
        text = "\n".join(lines) + "\n"
        path = factory.patch_path(folder, k, "ask")
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return None, f"couldn't vouch for the ask record, so wrote nothing: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()
        return {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}, ""


    def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
        """A train round still running on change `folder`, recorded `stop` with `why` before the train
        puts the change back (581 R15): its edits are left where they are, for the put-back to carry

### Call 14

Command:
    grep -n "^def \|^RUN_STEPS\|^TRAIN_STEPS" scripts/train.py | head -150
Exit: 0
Stages: 0 0
Output:
    3406:def _fault_said(state: dict, trees: dict[str, Path], tip_red: dict) -> bool:
    3430:def _no_additions(state: dict) -> str | None:
    3440:def _join_refusal(state: dict, ready: list[dict], lines: list[dict],
    3467:def addition_refusal(main: Path, cfg: dict, state: dict, ready: list[dict], lines: list[dict],
    3500:def _take_adds(main: Path, cfg: dict, state: dict, call: dict, adds: list) -> list[dict]:
    3530:def _join(state: dict, r: dict, call: dict) -> None:
    3541:def _propose_next(state: dict, name: str, why: str) -> None:
    3547:def _unjoin(state: dict, name: str, why: str) -> None:
    3558:def _size_said(state: dict, trees: dict[str, Path], name: str) -> str:
    3588:def _change_said(state: dict, trees: dict[str, Path], name: str, paths: dict[str, set[str]],
    3612:def _candidates_said(root: Path, state: dict, paths: dict[str, set[str]],
    3648:def _calls_said(state: dict, now: dict) -> str:
    3657:def _failures_said(state: dict) -> str:
    3665:def _reds_said(state: dict, trees: dict[str, Path], call: dict) -> str:
    3680:def marshal_prompt(root: Path, folder: Path) -> tuple[str, Path] | str:
    3749:TRAIN_STEPS = (
    3759:RUN_STEPS = {
    3817:def run_lock(root: Path, probe: bool = False) -> Iterator[bool]:
    3837:def train_running(root: Path) -> bool:
    3843:def _train_cancel(main: Path) -> int:

### Call 15

Command:
    sed -n 3745,3820p scripts/train.py; sed -n 851,1000p scripts/train.py
Exit: 0
Output:
        for name in train_live(state):
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            if factory.landing.accept_due(tree, folder, state["changes"][name]["checks"]):
                out["accept"].append(name)
        if problems := _record_left_out(state, left, ways):
            out["problems"] = problems
        return factory.emit(out)


    # How a change whose acceptance checks the yes didn't cover is left out (764), and its way on.
    CHECKS_UNSHOWN = (
        "its acceptance checks differ from what the landing's question showed (checks.md added, "
        "edited or removed since, or never recorded as shown)"
    )
    CHECKS_UNPASSED = (
        "its acceptance checks haven't passed as they now stand, and a batch that approves itself "
        "runs none unseen"
    )
    CHECKS_WAY = "/sdlc-factory:land {id} shows them and asks"

### Call 16

Command:
    grep -n "_amend_patch(\|def cmd_land\b\|def cmd_land(\|_commit_failed(\|def _land_commit\|def _patched" scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
    6:list, every commit and amend (`_land_commit()`, `_amend_record()`, `_amend_patch()`) and the
    2999:    if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
    3024:    patch round done before the first landing is named there as `_amend_patch()` names a later
    3074:    # before the trailers, where `_amend_patch()` puts a later round's.
    3317:    uncommitted = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    3389:        and not factory._commit_failed(root, folder)
    3430:def cmd_land(root: Path, ident: str, by: str) -> int:
    3459:    landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    3519:    elif factory._commit_failed(root, folder):
    3546:        if why := _amend_patch(root, folder):

### Call 17

Command:
    sed -n 3300,3600p scripts/landing.py
Exit: 0
Output:
    def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
        """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
        change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
        snapshot names, which the reviewers and the gate saw, or a done patch round's does but for
        one there before a round opened that no round wrote (`_patch_strays()`, 733). Any other, a
        stray, is why the landing
        refuses, naming each, as a ship by hand does: left in the worktree it would stop the train at
        its next step and at close anyway, and a file a person added by hand is staged first, when it
        counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
        no snapshot, why too. Each why comes with its plain line for the board. A path the base
        branch ignores (`_base_ignored()`) is neither: `--leave` keeps it out and in the worktree,
        since it can never land (405). Read from `git status`, so a rerun after a failed commit finds
        the build's files already staged."""
        entries = _status_entries(root)
        if entries is None:
            return [], "git status failed in the change's worktree", STATUS_FAILED
        every = untracked_outside(entries, root, folder)
        ignored = _base_ignored(root, every)
        found = [p for p in every if p not in ignored]
        leave = [f"--leave={p}" for p in every if p in ignored]

### Call 18

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && git grep -n "SIGNAL_KINDS\|\"unbuilt\"" | head -30; git grep -n "unbuilt" -- '*.md' '*.toml' | head -20
Exit: 0
Stages: 0 0
Output:
    .sdlc/retros/2026-11-22.md:302:| plugins/factory/scripts/factory.py::unbuilt_defaults | commits | 2 | — | — |
    .sdlc/retros/2026-11-22.md:303:| plugins/factory/scripts/factory.py::unbuilt_defaults | lines | 25 | — | — |
    .sdlc/retros/2026-12-20.md:509:| plugins/factory/scripts/autopilot.py::unbuilt_defaults | commits | 1 | — | — |
    .sdlc/retros/2026-12-20.md:510:| plugins/factory/scripts/autopilot.py::unbuilt_defaults | lines | 25 | — | — |
    .sdlc/retros/2026-12-24.md:742:- `scripts/factory_records.py`: 481-ansi-c-split-and-gate-jobs-param, 483-slow-gate-step-done-is-not-unbuilt, 484-landing-reuses-a-green-build-gate, 485-supervisor-keeps-the-person-oriented, 487-put-back-chang
    docs/REFERENCE.md:2089:whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
    plugins/factory/README.md:383:  never clear until a done patch round names them (an `unbuilt` signal). The same holds
    plugins/factory/README.md:1103:waits on code no one has written. Each is **unbuilt**: an answer no builder report says
    plugins/factory/README.md:1112:`Answers not built · build it first`), the landing gives an `unbuilt` signal for each, so a batch
    plugins/factory/README.md:1117:first `unbuilt` signal is `patch round <k> is running: wait for it, or /sdlc-factory:build NNN if
    plugins/factory/README.md:1230:  answer already written stays in the ledger unbuilt, since `agent --task decided` refuses once
    plugins/factory/README.md:1711:                                patch round's direction, and the landing's unbuilt signal
    plugins/factory/README.md:1922:unbuilt = 3                                # what the build doesn't follow yet; fixed and kept
    plugins/factory/README.md:2091:it writes, and the run's own: never written to the register, so a seed the run leaves unbuilt stays
    plugins/factory/README.md:2116:outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    plugins/factory/README.md:2122:as `it sets what a close runs: only the person's yes lands it`; one with an `unbuilt` signal (an
    plugins/factory/skills/build/patch-round.md:13:unbuilt offered as kept lines. `patch` refuses a change a train holds live.
    plugins/factory/skills/decide/SKILL.md:189:  built (`unbuilt`, each by its id, source and question): confirming it chose something the code
    plugins/factory/skills/decide/SKILL.md:191:  settled) is built with it, and never `unbuilt`. Name each `unbuilt` line, and say so.
    plugins/factory/skills/land/SKILL.md:155:the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing

### Call 19

Command:
    ls plugins/factory/tests/ 2>/dev/null | head; ls tests | grep -i "land\|train\|patch\|prompt"; grep -ln "_amend_patch\|land_patched\|--patched" tests/*.py plugins/factory/tests/*.py 2>/dev/null
Exit: 0
Output:
    test_land_checks.py
    test_land_direct_train.py
    test_land_pr.py
    test_land_question.py
    test_land.py
    test_patch_lifecycle.py
    test_patch_round.py
    test_prompt_paths.py
    test_prompts.py
    test_register_lands.py
    test_train_gate.py
    test_train_lifecycle.py
    test_train_loop.py
    test_train_marshal.py
    test_train_patch.py
    test_train_resolve.py
    test_train.py
    train_driver.py
    train_helpers.py
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 20

Command:
    grep -ln "patched\|PATCH_STRAYS\|put_back_from\|untracked outside the change" tests/*.py; grep -n "^def test.*put_back\|^def test.*staged\|^def test.*stray" tests/test_train_patch.py tests/test_patch_round.py tests/test_land.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/test_land_question.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_remote_gate.py
    tests/test_retro.py
    tests/test_short_questions.py
    tests/test_stage_lifecycle.py
    tests/test_train_gate.py
    tests/test_train_lifecycle.py
    tests/test_train_loop.py
    tests/test_train_marshal.py
    tests/test_train_patch.py
    tests/test_train.py
    tests/train_driver.py
    tests/test_train_patch.py:565:def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    tests/test_train_patch.py:619:def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    tests/test_train_patch.py:667:def test_a_put_back_reads_the_record_s_refusal(tmp_path, capsys, monkeypatch, ejecting) -> None:
    tests/test_train_patch.py:787:def test_a_put_back_carries_done_and_left_rounds_together(tmp_path, capsys) -> None:
    tests/test_train_patch.py:889:def test_a_put_back_never_removes_through_a_symlinked_parent(tmp_path) -> None:
    tests/test_land.py:2010:def test_a_stray_there_as_a_patch_round_opened_is_refused(tmp_path, capsys, when) -> None:

### Call 21

Command:
    sed -n 1900,2090p tests/test_land.py
Exit: 0
Output:
        counts as having written nothing the landing can prove: its file is refused by name."""
        root = _repo(tmp_path)
        tree = _ready(root, "unsnapped", "unsnapped's one")
        _round(tree, 1, {"made.txt": "made\n"}, end="stop")
        factory.patch_path(_folder(tree), 1, "snapshot").unlink()
        _round(tree, 2, {"patched.txt": "said more\n"})
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (1, "refused"), out
        said = "untracked outside the change's folder, not in the build's snapshot: made.txt"
        assert out["refusals"][0] == said, out


    @pytest.mark.parametrize("first", ["stop", "train-stop"])
    def test_a_stopped_rounds_snapshot_makes_it_no_done_round(tmp_path, first) -> None:
        """752: a stopped round's snapshot is written and vouched, yet the round reads as stopped,
        in neither `done_patches()` nor `patch_snapshot()`."""
        root = _repo(tmp_path)
        tree = _ready(root, "stopped", "stopped's one")
        folder = _folder(tree)
        _round(tree, 1, {"made.txt": "made\n"}, end=first)

### Call 22

Command:
    grep -n "^def test.*patch\|^def _put_back\|^def _landed\|^def .*put_back\|^def _two_rounds\|^def _patch" tests/test_land.py | head -60; grep -n "^def " tests/land_helpers.py | head -60
Exit: 0
Stages: 0 0
Output:
    91:def _resnap(tree: Path) -> None:
    100:def _held(tree: Path) -> Path:
    111:def _config(root: Path, text: str) -> None:
    119:def _with_cases(monkeypatch, scope: list[str]) -> None:
    142:def _entry(name: str, **parts) -> dict:
    150:def _hook(root: Path, says: str | None) -> None:
    183:def _gated(tmp_path: Path) -> Path:
    193:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    201:def _named(name: str, command: str, why: str = "") -> str:
    206:def _forge(path: Path, head: str, build: str) -> None:
    225:def _nit(folder: Path, role: str, *nits: str) -> None:
    231:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    242:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    280:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    315:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    331:def _replies(
    347:def _move(root: Path, n: int) -> None:
    354:def _pass_behaviour(folder: Path, n: int) -> None:
    361:def _land_step(folder: Path) -> dict | None:
    370:def _sets(tree: Path, text: str) -> None:

### Call 23

Command:
    sed -n 1316,1340p tests/test_land.py; sed -n 1480,1720p tests/test_land.py
Exit: 0
Output:
        (folder / "build" / "round-2.md").write_text("- BUILT: D1: pages at 100\n", encoding="utf-8")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["signals"] == [] and out["clear"] is True, out

        written = set()
        for kind, text in (("ask", "BASE-TREE: " + "b" * 40 + "\n"), ("stop", "STOP\nWHY: red\n")):
            path = factory.patch_path(folder, 1, kind)
            path.write_text(text, encoding="utf-8", newline="\n")
            written.add(path)
        real = factory.vouched
        monkeypatch.setattr(factory, "vouched", lambda r, f, p: p in written or real(r, f, p))
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        said = "patch round 1 stopped: red: /sdlc-factory:build 001 again"
        assert entry["signals"] == [said] and entry["signal_kinds"] == ["unbuilt"], entry
        assert out["clear"] is False, out


    def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
        """311 R6: every other landing stop still ships by hand, worded as before: a red gate as

### Call 24

Command:
    grep -n "def _landing_commit" -A30 tests/test_land.py; sed -n 1,80p tests/test_train_patch.py | head -80
Exit: 0
Stages: 0 0
Output:
    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.mark.portable
    def test_this_files_steps_run_in_process() -> None:
        """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
        loop step and an `sdlc.py` call run in this process, and a script process is refused."""
        assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
        assert factory.train._run_one.__module__ == "in_process"
        assert factory.train._run_group.__module__ == "in_process"
        with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
            subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


    @pytest.fixture(autouse=True)

### Call 25

Command:
    sed -n 560,670p tests/test_train_patch.py; sed -n 780,890p tests/test_train_patch.py
Exit: 0
Output:
        def refusing(tree, args, **kwargs):
            if args[:3] == ["reset", "-q", "--keep"]:
                state = json.loads(_state_file(root).read_text(encoding="utf-8"))
                seen.append(state["changes"][bb.name].get("put_back_from"))
                return subprocess.CompletedProcess(args, 1, "", "refused by the test")
            return real(tree, args, **kwargs)

        monkeypatch.setattr(factory.landing, "_git_run", refusing)
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        undo = seen[-1]
        assert undo and undo["commit"] == head and undo["paths"] == ["bb.txt", "new.txt"], seen
        problem = next(p for p in out["problems"] if bb.name in p)
        assert undo["tree"] in problem and "new.txt" in problem, problem
        after = {p: (bb / p).read_bytes() if (bb / p).exists() else None for p in before}
        assert after == before, "given back byte for byte"
        assert _git(bb, "status", "--porcelain", "--", "bb.txt", "new.txt") == status


    def test_a_put_back_never_removes_through_a_symlinked_parent(tmp_path) -> None:
        """639: a left path the put-back's target lacks, under a parent that is a symlink out of the

### Call 26

Command:
    grep -n "def _patch_strays" -A45 scripts/landing.py | sed -n 1,80p; grep -n "_patch_strays\|def _round_wrote\|aside" scripts/landing.py | head -20
Exit: 0
Stages: 2 0
Output:
    ugrep: warning: scripts/landing.py: No such file or directory
    ugrep: warning: scripts/landing.py: No such file or directory

### Call 27

Command:
    cd plugins/factory && grep -n "def _patch_strays" -A50 scripts/landing.py | sed -n 1,70p
Exit: 0
Stages: 0 0
Output:
    3657-        return False
    3658-    held = factory._git_z(
    3659-        root, "--literal-pathspecs", "ls-tree", "-r", "-z", "--name-only", tree, "--", path
    3660-    )
    3661-    return path in (held or [])
    3662-
    3663-
    3664-def _stage(root: Path, *paths: str) -> str | None:
    3665-    """Stage `paths` in `root`, each a literal pathspec (`--literal-pathspecs`), never a glob or
    3666-    a `:(magic)` git would expand to other paths (456): git's stdout, or None when it refuses."""
    3667-    return factory._git(root, "--literal-pathspecs", "add", "--", *paths)
    3668-
    3669-
    3670-def _git_run(
    3671-    root: Path,
    3672-    args: list[str],
    3673-    *,
    3674-    input: str | None = None,
    3675-    env: dict | None = None,
    3676-    binary: bool = False,

### Call 28

Command:
    grep -n -i "left\|uncommitted\|put back" prompts/patch.md skills/build/patch-round.md | head -20
Exit: 0
Stages: 0 0
Output:
    skills/build/patch-round.md:12:that stopped on a fourth round, a loop or changed terms comes here, with the lines its rounds left
    skills/build/patch-round.md:52:`landing` the record printed, as facts, as Step 4 of `SKILL.md` reports them, the call left to the

### Call 29

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && grep -rn "there before patch round\|PATCH_STRAYS" tests/ plugins/factory/scripts/ | head; grep -n "^PATCH_STRAYS" -A6 plugins/factory/scripts/landing.py
Exit: 0
Output:
    tests/test_modules.py:338:    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
    plugins/factory/scripts/landing.py:105:PATCH_STRAYS = (
    plugins/factory/scripts/landing.py:3547:            plain = PATCH_STRAYS if why.startswith("untracked") else None
    plugins/factory/scripts/landing.py:3575:        plain = PATCH_STRAYS if why.startswith("untracked") else None
    plugins/factory/scripts/landing.py:3917:            return ("untracked outside the change's folder, there before patch round "
    105:PATCH_STRAYS = (
    106-    "untracked files the patch round didn't write: remove each, or stage it with git add, then "
    107-    "rerun the landing"
    108-)
    109-
    110-
    111-# The plain line for each why `_amend_record()` gives, by its opening words: what failed and what

### Call 30

Command:
    cd plugins/factory/scripts && sed -n 100,150p landing.py; grep -n "def _amend_plain" -A15 landing.py
Exit: 0
Output:
    # Git's words when another git process holds a lock it needs, `index.lock` most often (268): no
    # fault of the change's, so a train step that meets it is run again (`_run_retried()`), and a
    141:def _amend_plain(why: str, ident: str) -> str:
    142-    """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
    143-    for start, plain in AMEND_PLAIN.items():
    144-        if why.startswith(start):
    145-            return plain.format(id=ident, rest=why.partition(": ")[2])
    146-    return AMEND_OTHER.format(id=ident)
    147-
    148-
    149-# Git's words when another git process holds a lock it needs, `index.lock` most often (268): no
    150-# fault of the change's, so a train step that meets it is run again (`_run_retried()`), and a
    151-# landing that stops on it says so and is never ejected for it.
    152-GIT_LOCK_RE = re.compile(r"index\.lock|Another git process seems to be running")
    153-
    154-
    155-LOCK_PLAIN = "another git process held git's lock (index.lock): rerun the landing once it is done"
    156-

### Call 31

Command:
    sed -n 251,332p patch_round.py
Exit: 0
Output:
        sensitive = bool(
            base
            and factory.risk_paths(factory._changed_paths(root, base), factory._sensitive(root, base))
        )
        rnd = state["round"] if running else max(factory.patch_rounds(folder), default=0) + 1
        offered = {"answers": [u["id"] for u in answers],
                   "kept": [{"role": line.split(": ")[1]} for line in kept]}  # fmt: skip
        roles = raised_roles(offered, list(ledger.values()))
        panel = factory.load_config(root)[0]["reviewers"]
        out = {
            "round": rnd, "answers": answers, "kept": kept, "carried": carried,
            "words_required": not (answers or kept or carried), "running": running,
            "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"],
                       "roles": roles,
                       "security": bool(roles) and with_security(roles, panel, sensitive) != roles},
        }  # fmt: skip
        return out, None


    def reviewed_by(patch: dict) -> str:

### Call 32

Command:
    grep -n "def _tree_hashes" -A40 factory.py; grep -n "def worktree_tree" -A25 factory.py
Exit: 0
Output:
    9992-    if index is None:
    9993-        return None
    9994-    real = Path(index) if Path(index).is_absolute() else root / index
    9995-    with tempfile.TemporaryDirectory() as tmp:
    9996-        temp = Path(tmp) / "index"
    9997-        steps = [["add", "-A"], ["write-tree"]]
    9998-        if real.is_file():
    9999-            shutil.copyfile(real, temp)
    10000-        else:
    10001-            steps.insert(0, ["read-tree", "HEAD"])
    10002-        done = None
    10003-        for step in steps:
    10004-            _git_forget()
    10005-            try:
    10006-                done = subprocess.run(
    10007-                    ["git", "-C", str(root), *step], capture_output=True, encoding="utf-8",
    10008-                    env=git_env({"GIT_INDEX_FILE": str(temp)}),
    10009-                )  # fmt: skip
    10010-            except OSError:
    10011-                return None

### Call 33

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && grep -rn "patch_unreviewed\|_review_reach\|REVIEWED: yes" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py:8622:        _vouch(repo, folder, f"build/patch-{k}.done.md", "DONE\nREVIEWED: yes\n")
    tests/test_land_base.py:2029:    assert factory.landing.patch_unreviewed(tree, folder) == ["README.md"], "opened on the edit"
    tests/test_land_base.py:2031:    assert factory.landing.patch_unreviewed(tree, folder) == ["README.md"], (
    tests/test_land_base.py:2124:    assert factory.landing.patch_unreviewed(tree, folder) == ["out/kept.txt"]

### Call 34

Command:
    sed -n 1930,2130p tests/test_land_base.py
Exit: 0
Output:
        tree = _ready(root, "patched", "patched's one")
        folder = _folder(tree)
        (tree / "out").mkdir()
        (tree / "out" / "kept.txt").write_text("kept\n", encoding="utf-8")
        _git(tree, "add", "--", "out/kept.txt")
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
        (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "main ignores out/")
        ask, text = factory.patch_path(folder, 1, "ask"), "DIRECTION: R1\nBASE-TREE: "
        text += f"{factory.worktree_tree(tree)}\n"
        factory._vouch(tree, folder, ask, text)
        ask.write_text(text, encoding="utf-8", newline="\n")
        (tree / "out" / "kept.txt").unlink()
        ended = {"round": 1, "next": "done", "review": {"due": False}}
        assert factory.patch_round._record_patch_end(tree, folder, ended) is None
        assert factory.landing.patch_unreviewed(tree, folder) == ["out/kept.txt"]
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "out/kept.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        assert _git(tree, "status", "--porcelain") == ""

### Call 35

Command:
    cd plugins/factory/scripts && grep -n "_land_readiness\|land_signals(" *.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    factory.py:4557:# The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    landing.py:1393:# Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
    landing.py:2440:    signals, excluded = land_signals(
    landing.py:3310:    rule `_land_readiness()` (its `before`), `train --begin` (its `accept`, 632 R5) and `train
    landing.py:3407:    signals, excluded = land_signals(
    landing.py:3452:    ready_ = _land_readiness(root, folder, by)
    patch_round.py:883:    and what changed as `land_signals()` words it, or None: a path, key, case or open ledger line
    train.py:1442:            ready_ = factory.landing._land_readiness(tree, folder, by)

### Call 36

Command:
    sed -n 1415,1475p train.py; sed -n 870,900p patch_round.py
Exit: 0
Output:
    def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
        """Why train round `k` can't end `done` on the terms its landing showed (581 R13), `terms:`
        and what changed as `land_signals()` words it, or None: a path, key, case or open ledger line
        there now that its ask's `TERMS:` lines didn't hold, or a `- DECISION:` line in its report."""
        report = factory.patch_path(folder, k, "report").read_text(encoding="utf-8", errors="replace")
        raised = [m.group(3) for line in factory.run_records.unfenced_lines(report)
                  if (m := factory.run_records.RAISED_RE.match(line))]  # fmt: skip
        now, why = terms_reading(root, folder)
        if now is None:
            return f"terms: {why}"
        said = [
            factory.TERMS_SAID[kind].format(", ".join(sorted(new)))
            for kind in factory.TERMS_SAID
            if (new := now[kind] - ask["terms"].get(kind, set()))
        ]
        said += [f"the builder raised a decision: {q}" for q in raised]
        return f"terms: {'; '.join(said)}" if said else None


    def open_train_round(

### Call 37

Command:
    sed -n 1238,1300p train.py | grep -n "def ejecting" -A14
Exit: 0
Stages: 0 0
Output:
    35:    def ejecting(name: str, why: str, cause: str, **more) -> int:
    36-        """The change at fault, and why (R16): `gate`, the first red prefix's last change;
    37-        `review`, a landing round that stops; `refusal`, a landing command's own; `patch`, a
    38-        change whose patch rounds halt the train for the person (581 R11–R13). A change whose
    39-        pull request is open (`reproposes`, 708 R10) is never put back: the train stops instead."""
    40-        if open_pr := state["changes"][name].get("reproposes"):
    41-            return stopping(_open_pr_stop(name, open_pr, why))
    42-        state["changes"][name].update(fault=why, fault_cause=cause)
    43-        return done("eject", name, reason=why, cause=cause, **more)
    44-
    45-    def asking(why: str, name: str, failure: str | None, red: dict | None = None) -> int:
    46-        """The marshal called on change `name` (596): the step `marshal`, its reply read at the
    47-        next reading."""
    48-        call = _ask_marshal(state, trees, why, name, failure, red)
    49-        reply = factory.run_records.marshal_path(call["k"]).as_posix()

### Call 38

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && sed -n 850,900p scripts/closing.py; sed -n 4080,4290p plugins/factory/scripts/train.py
Exit: 0
Output:
                            return end({
                                "next": nxt, "change": name, "cause": None,
                                "reason": f"another git process held git's lock (index.lock) through "
                                          f"{LOCK_TRIES} tries: {why}",
                                "way_on": f"{RERUN} once the other git process is done",
                            })  # fmt: skip
                        if nxt == "marshal":
                            # No reply is no ruling (596 R12): the next reading falls back.
                            print(f"train: the marshal on {name} gave no reply: {why}",
                                  file=sys.stderr, flush=True)  # fmt: skip
                            continue
                        # A proposed change's stop names close's own way on (555 R14): nothing of it
                        # is put back.
                        return end({
                            "next": nxt, "change": name, "cause": None, "reason": why,
                            "way_on": out.get("way_on") or f"fix what it says in {name}'s worktree, "
                                      f"then {RERUN}; or {PUT_BACK}",
                        })  # fmt: skip
                    if nxt == "wait" and out.get("state") == "waiting":
                        since = waits.setdefault(name, factory._clock())

### Call 39

Command:
    cd plugins/factory/scripts && sed -n 4100,4160p landing.py; sed -n 4295,4520p landing.py
Exit: 0
Output:
        name, num = folder.name, folder.name.split("-")[0]
        mine = state["changes"][name]
        if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
            return factory.emit({**(closed or {}), "change": name}, code)
        why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
        why = why or f"close exited {code}"
        _, shown, _ = _close_check(main, num)
        nothing = shown is not None and not shown.get("refusals") and shown.get("state") is None
        if nothing and folder.is_dir():
            mine.pop("direct", None)
            factory.train.write_train(main, state)
            return _close_stopped(root, folder, f"{why}. Nothing landed: run `git pull --ff-only` in "
                                  "the main checkout, then /sdlc-factory:land again")  # fmt: skip
        return factory.emit({"change": name, "refusals": [why], "way_on": f"/sdlc:close {num}"}, 1)


    def _direct_resume(root: Path, folder: Path, state: dict) -> int | None:

### Call 40

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && git grep -n "fix_trailers(" scripts/ | head; grep -n "def _pr_propose" -A60 plugins/factory/scripts/landing.py | head -90
Exit: 0
Stages: 0 0
Output:
    4275-        return _pr_waiting(root, folder, state, shown)
    4276-    if shown.get("fold"):
    4277-        return stop(f"others pushed to {name}'s branch: /sdlc:close {num} asks to fold them in")
    4278-    flags, why = _approved(state, name, shown)
    4279-    if why:
    4280-        return stop(why)
    4281-    commits = _own_commits(root, state["base"])
    4282-    mine["proposing"] = True
    4283-    factory.train.write_train(main, state)
    4284-    code, closed, said = factory._sdlc(["close", num, *flags], main)
    4285-    if code or (closed or {}).get("state") != "proposed":
    4286-        why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
    4287-        return factory.emit({"change": name, "refusals": [why or f"close exited {code}"],
    4288-                             "way_on": _way_on(num)}, 1)  # fmt: skip
    4289-    mine["proposed"] = {**_proposal(closed), "commits": commits}
    4290-    mine.pop("proposing", None)
    4291-    mine.pop("reproposes", None)
    4292-    factory.train.write_train(main, state)
    4293-    return factory.emit({"change": name, "state": "proposed", "pr": closed.get("pr"),
    4294-                         "next": closed.get("next"), "done": closed.get("done") or []})  # fmt: skip

### Call 41

Command:
    sed -n 550,600p scripts/land_change.py; grep -n "fixes_unknown\|c.report\b" scripts/land_change.py scripts/closing.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/land_change.py:114:        c.report["unfinished"] = True
    scripts/land_change.py:116:        c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
    scripts/land_change.py:159:        c.report["pr_checks"], c.report["pr_gate"] = pr_gate(named, c.answer, c.entry.get("pushed"))
    scripts/land_change.py:160:        c.report["pr_check_links"] = pr_check_links(named, c.answer, c.entry.get("pushed"))
    scripts/land_change.py:482:    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    scripts/land_change.py:483:    sdlc.closing._say_renumbered(c.report, plan["renumbered"], False)
    scripts/land_change.py:562:    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    scripts/land_change.py:563:    sdlc.closing._say_renumbered(c.report, plan["renumbered"], False)
    scripts/land_change.py:573:    fixes = sdlc.closing.fix_trailers(main, branch, intent, c.report)
    scripts/land_change.py:575:        c.report["fixes"] = fixes
    scripts/land_change.py:707:    c.report["folded"] = [
    scripts/land_change.py:711:    c.report["done"].append("fold")
    scripts/land_change.py:790:    main, report = c.main, c.report
    scripts/land_change.py:847:    c.report["done"].append("commit")
    scripts/land_change.py:860:    entry, report = c.entry, c.report
    scripts/land_change.py:893:    if c.report["pr"].get("auto_merge"):
    scripts/land_change.py:894:        c.report["next"] = f"GitHub merges it once the repo's rules pass; then /sdlc:close {number}"
    scripts/land_change.py:896:        c.report["next"] = (f"auto-merge is off: once it is approved and its checks pass, "
    scripts/land_change.py:912:        c.report["pr"].update(auto_merge=answer["auto_merge"], why=answer["why"])
    scripts/land_change.py:918:    return sdlc.closing._emit(c.report, 0)

### Call 42

Command:
    cd plugins/factory/scripts && sed -n 10080,10290p factory.py
Exit: 0
Output:
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),
        "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
        "patch-mend": ("mend", "patch-review"), "patch-arbitrate": ("land-arbitrate",),
        **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                             "decided", "resolve", "train-resolve", "land-review",
                             "land-arbitrate", "land-checks", "marshal")},
        "wave": ("autopilot",), "intent": ("autopilot",),
    }  # fmt: skip
    # Autopilot's own tasks (216): judgments with no change of their own, run only in its run's
    # children (`autopilot_running()`), each reply filed in the run's report folder, its cost too,
    # never a change's, so no change's purposes count it. The planner picks the next wave of seeds;
    # the intent-writer drafts one seed's intent. Both read and reply alone.
    AUTOPILOT_TASKS = {"wave": "autopilot-planner", "intent": "intent-writer"}
    AUTOPILOT_MODEL = "opus"
    # The build's tasks that, under autopilot, are told to say a contract they'd break or relax (R20).

### Call 43

Command:
    grep -n "TASK_PURPOSE\|LAND_TASKS\b\|LAND_TASK_STEP\|RESUMES\b" *.py ../../../scripts/*.py | grep -v "^factory.py:10[01][0-9][0-9]:.*= " | head -30
Exit: 0
Stages: 0 0 0
Output:
    factory.py:6732:    only for a build-loop task (none of `LAND_TASKS` or `PATCH_TASKS`) on a change at `stage:
    factory.py:6736:    if intent.get("stage") != "build" or task in LAND_TASKS or task in PATCH_TASKS:
    factory.py:7803:    if task in LAND_TASKS:
    factory.py:11954:    round (`rnd`) or landing round (`land`); else the task's own (`TASK_PURPOSE`), or, for
    factory.py:11960:        key, value = ("land", land) if task in LAND_TASKS else ("round", rnd)
    factory.py:11967:    return TASK_PURPOSE[task]
    factory.py:12065:    return builder and task not in LAND_TASKS and task not in PATCH_TASKS
    factory.py:12148:    if task in LAND_TASKS:
    factory.py:12516:    if task in LAND_TASKS:
    factory.py:12742:    return _land_fork(root, base) if task in LAND_TASKS else _git(root, "merge-base", "HEAD", base)
    factory.py:12934:    resumed = (role == "builder" and task in RESUMES) or bool(
    factory.py:12963:    if task in LAND_TASKS or task in PATCH_TASKS:
    factory.py:12994:    level = "land" if task in LAND_TASKS else "normal"
    factory.py:13033:            label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"
    factory.py:13101:        if task in LAND_TASK_STEP:
    factory.py:13102:            _record_land(root, folder, LAND_TASK_STEP[task])
    factory.py:13110:        where = {"land": land_round(folder)} if task in LAND_TASKS else {"round": rnd}
    factory.py:13286:        landed = task in LAND_TASKS

### Call 44

Command:
    grep -n '"resolve"' factory.py landing.py train.py run_state.py ../../../scripts/run_records.py | head -30; sed -n 12540,12580p factory.py
Exit: 0
Output:
                ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]
                gone = [*ids, *named_nits(root, folder)]
                if gone:
                    prompt += " " + prompt_part(
                        "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
                    )
            return (
                f"{prompt}\n\n{check_line(folder)}",
                folder / "build" / f"land-{n}.md",
                False,
            )
        if task == "train-resolve":
            files = _conflicted(root)
            if not files:
                return "no conflicted file: run resolve --onto first"
            named = train.train_names(root, folder)
            if named is None:
                return f"no train names {folder.name}: run train --begin first"
            state, _ = named
            listed = []

### Call 45

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && grep -rn "\"resolve\"" tests/*.py | grep -v "\"resolve\", \"[0-9]\|_sdlc\|\[\"resolve\", name\|step\|== \"resolve\"\|cmd_resolve" | head -30; grep -rn "prompts/resolve\|resolve\.md\|task resolve\|--task resolve" --include=*.md --include=*.py . | grep -v "^./.sdlc/work\|^./.sdlc/retros\|train-resolve" | head -20
Exit: 0
Stages: 1 1 0
Output:
    tests/test_factory_agent.py:1610:    assert factory.purpose_of("resolve", "builder", None, 1, 1, [resolve]) == "land"
    tests/test_factory_gate.py:1169:    monkeypatch.setattr(Path, "resolve", resolve)
    tests/test_land_base.py:1409:    assert (out["next"], out["change"], out["files"]) == ("resolve", stale.name, ["README.md"])
    tests/test_land_base.py:1458:                            "resolve": {"state": "refused", "reason": "dirty"}},
    tests/test_land_base.py:1460:                          "resolve": {"state": "conflict", "conflicted": ["README.md"]},
    tests/test_land_question.py:788:        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    tests/test_land.py:600:    assert (out["next"], out["files"]) == ("resolve", ["README.md"]), out
    tests/test_land.py:1242:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "resolve", None, None)
    tests/test_prompts.py:416:    return c.land("resolve", "builder")
    tests/test_prompts.py:729:    "resolve": lambda c: _resolve(c, gone=False),
    tests/test_pull_request.py:491:KEYWORDS = ("close", "closes", "closed", "fix", "fixes", "fixed", "resolve", "resolves", "resolved")
    tests/test_retro.py:5713:        _row("y", 0.1, "rework", task="resolve", round=2),
    tests/test_skills.py:3818:    assert named == {"base", "resolve", "preflight", "accept", "findings"}, named
    tests/test_skills.py:3819:    assert ("conflict.md", "resolve") in found
    tests/test_train_loop.py:669:    assert [g[0][0][0] for g in groups] == ["agent", "resolve"], "a fresh stack resolves afresh"
    tests/test_train_loop.py:679:    assert (reading["next"], reading["change"], reading["retried"]) == ("resolve", tree.name, True)
    tests/test_train_loop.py:682:        [["resolve", tree.name, "--continue"]]
    tests/test_train_resolve.py:299:        "next": "resolve",
    tests/test_train_resolve.py:310:    assert [g[0][0][0] for g in groups] == ["agent", "resolve"]
    (eval):1: no matches found: --include=*.md

### Call 46

Command:
    sed -n 1575,1615p tests/test_factory_agent.py; sed -n 1215,1262p tests/test_land.py; sed -n 400,425p tests/test_prompts.py; sed -n 715,740p tests/test_prompts.py; git grep -n "task resolve\|resolve\.md\|\`resolve\` task\|--task resolve" -- ':!.sdlc/work' ':!.sdlc/retros' | grep -v train-resolve | head
Exit: 0
Stages: 1 1 0
Output:
        "mend-no-decision": lambda c: _mend_unanswered(c, "approver"),
        "mend-no-change": lambda c: _mend_reviewer(c, "no-change"),
        "mend-unrun": lambda c: _mend_reviewer(c, "unrun"),
        "mend-builder": lambda c: _mend(c, "builder"),
        "mend-behaviour": lambda c: _mend(c, "behaviour"),
        "reask-builder": lambda c: _reask(c, "builder"),
        "reask-verdict": lambda c: _reask(c, "code"),
        "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
        "resolve": lambda c: _resolve(c, gone=False),
        "resolve-inbox": lambda c: _resolve(c, gone=True),
        "train-resolve": lambda c: c.land("train-resolve", "resolver"),
        "train-resolve-deleted": _train_resolve_deleted,
        "train-resolve-split": _train_resolve_split,
        "land-review": lambda c: _land_review(c, "clean"),
        "land-review-resolved": lambda c: _land_review(c, "resolved"),
        "land-review-replayed": lambda c: _land_review(c, "replayed"),
        "land-arbitrate": _land_arbitrate,
        "land-checks": _land_checks,
        "marshal-plan": lambda c: _marshal(c, "plan"),
        "marshal-fault": lambda c: _marshal(c, "fault"),

### Call 47

Command:
    cd plugins/factory/scripts && grep -n "unknown task\|in TASKS\|choices=TASKS\|choices=(\*TASKS" factory.py | head; ls ../../../tests/prompts | grep -i resolve
Exit: 0
Stages: 0 0
Output:
    land-review-resolved.txt
    resolve-inbox.txt
    resolve.txt
    train-resolve-deleted.txt
    train-resolve-split.txt
    train-resolve.txt

### Call 48

Command:
    grep -n "TASKS" factory.py | grep -v "LAND_TASKS\|PATCH_TASKS\|AUTOPILOT_TASKS" | head; grep -n '"--task"' factory.py | head
Exit: 0
Stages: 0 0
Output:
    10160:TASKS = (
    10291:CONTRACT_TASKS = ("spec", "build", "approve")
    12922:    if task in CONTRACT_TASKS and autopilot_running(root):
    13313:    arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),

### Call 49

Command:
    sed -n 1238,1275p train.py; sed -n 1300,1330p train.py
Exit: 0
Output:
                        **{k: v for k, v in need.items() if k != "cause"})  # fmt: skip

        # What the last reading named a round for, or set aside, is named again or not at all (581 R4,
        # 614 R8).
        for mine in state["changes"].values():
            mine.pop("patching", None)
            mine.pop("aside", None)

        # 0. A change proposed through its pull request waits on it, before anything else moves (555
        # R10): one pull request at a time, and nothing written in its worktree.
        member_state = factory.run_records.member_state
        for name in [n for n in state["order"] if member_state(state, n) == "proposed"]:
            mine = state["changes"][name]
            if name in trees:
                return done("wait", name, pr=mine["proposed"])
            # Its worktree gone: close finished it before the train heard (R16), or the person did.
            if close := factory.landing.closed_on_base(main, state, name):
                factory.landing.finished(main, state, mine, close)
                continue
            return stopping(

### Call 50

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && sed -n 1,60p tests/test_land_base.py; grep -n "def _ready" -A40 tests/land_helpers.py | head -45
Exit: 0
Stages: 0 0
Output:
    74-        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    75-        hashes = factory._tree_hashes(tree, "main")
    76-        factory.snapshot_path(folder, 1).write_text(
    77-            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    78-        )
    79-        (folder / "reviews" / "round-1").mkdir(parents=True)
    80-        for role in REVIEWED:
    81-            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
    82-                _verdict(role), encoding="utf-8"
    83-            )
    84-            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    85-    return tree
    86-
    87-
    88-CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"
    89-
    90-
    91-def _resnap(tree: Path) -> None:
    92-    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    93-    the ones the landing adds (246)."""

### Call 51

Command:
    grep -n "^def test_a_patch_amends_in_a_tracked_file_the_base_ignores" -A30 tests/test_land_base.py | grep -n "^[0-9]*-$" | head -3; grep -n "^def test_a_patch_amends_in_a_tracked_file_the_base_ignores" tests/test_land_base.py
Exit: 0
Output:
    25:2129-
    26:2130-
    2105:def test_a_patch_amends_in_a_tracked_file_the_base_ignores(tmp_path, capsys) -> None:

### Call 52

Command:
    sed -n 2124,2135p tests/test_land_base.py
Exit: 0
Output:
        assert factory.landing.patch_unreviewed(tree, folder) == ["out/kept.txt"]
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "out/kept.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        assert _git(tree, "status", "--porcelain") == ""


    @needs_uv
    def test_a_hand_edit_after_the_approver_is_a_signal_and_recorded(tmp_path, capsys) -> None:
        """R13, R14: a path that hashes otherwise than in the newest complete build round's snapshot
        was changed after its review. It is a signal, so `auto` is refused. The person's landing says
        so on its commit: `unreviewed=<n>` on `Sdlc-Landed`, and the paths in its body."""

### Call 53

Command:
    cd plugins/factory/scripts && grep -n "^PATCH_WORDS_RE" -A3 factory.py
Exit: 0
Output:
    9979:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    9980-# A red patch gate goes back to the builder this many times; the next red stops the round (R12).
    9981-PATCH_FIXES = 2
    9982-PATCH_DONE, PATCH_STOP = "DONE", "STOP"

### Call 54

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    (tree / "README.md").write_text("opens' one, by hand\\n", encoding="utf-8", newline="\\n")
        code, out = _run(capsys, factory.patch_round.cmd_patch, tree, "001", None)
        assert code == 0 and out["round"] == 1, out
        assert out["unmade"] == ["README.md"], out
        other = _ready(root, "tested", "tested's one")
        (other / "notes.txt").write_text("mine\\n", encoding="utf-8")
        code, out = _run(capsys, factory.patch_round.cmd_patch, other, "002", None)
    '''
    new='''    (tree / "README.md").write_text("opens' one, by hand\\n", encoding="utf-8", newline="\\n")
        words = "# Decisions\\n\\n- [x] R1 (person, patch): say more\\n"
        (_folder(tree) / "decisions.md").write_text(words, encoding="utf-8", newline="\\n")
        code, out = _run(capsys, factory.patch_round.cmd_patch, tree, "001", "R1")
        assert code == 0 and out["round"] == 1, out
        assert out["unmade"] == ["README.md"], out
        other = _ready(root, "tested", "tested's one")
        (_folder(other) / "decisions.md").write_text(words, encoding="utf-8", newline="\\n")
        (other / "notes.txt").write_text("mine\\n", encoding="utf-8")
        code, out = _run(capsys, factory.patch_round.cmd_patch, other, "002", "R1")
    '''
    assert old in s
    open(p,'w').write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "no_patch_round_made or no_round_made" -n 3 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            words = "# Decisions\n\n- [x] R1 (person, patch): say more\n"
            (_folder(tree) / "decisions.md").write_text(words, encoding="utf-8", newline="\n")
            code, out = _run(capsys, factory.patch_round.cmd_patch, tree, "001", "R1")
            assert code == 0 and out["round"] == 1, out
    >       assert out["unmade"] == ["README.md"], out
                   ^^^^^^^^^^^^^
    E       KeyError: 'unmade'

    tests/test_land_base.py:2203: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_put_back_change_names_an_edit_no_patch_round_made[staged]
    FAILED tests/test_land_base.py::test_a_put_back_change_names_an_edit_no_patch_round_made[unstaged]
    FAILED tests/test_land_base.py::test_a_train_s_amend_refuses_an_edit_no_round_made
    FAILED tests/test_land_base.py::test_a_patch_round_opening_names_an_edit_no_round_made
    4 failed in 5.56s

### Call 55

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    p='landing.py'
    s=open(p).read()
    old='''    if unreviewed is None:
            add("unreviewed", UNREVIEWED_UNKNOWN)
        elif unreviewed:
            add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
    '''
    new='''    if unreviewed is None:
            add("unreviewed", UNREVIEWED_UNKNOWN)
        elif unreviewed:
            add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
        # An edit on a put-back change no patch round made (780), which the landing refuses.
        unmade = unmade_edits(worktree, folder)
        if unmade is None:
            add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")
        elif unmade:
            add("unreviewed", f"{UNMADE_SAID}: {', '.join(unmade)}: remove each before the yes")
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        )}  # fmt: skip
        cfg, _ = factory.load_config(root)
        pre, said = _preflight(folder, root)
    '''
    new='''        )}  # fmt: skip
        # Before anything is committed, stacked or gated (780): an amend commits what is staged.
        if why := unmade_refusal(root, folder):
            return {**out, "refusal": why}
        cfg, _ = factory.load_config(root)
        pre, said = _preflight(folder, root)
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in factory.patch_round.patch_unamended(root, folder):
            item, why = _patch_item(root, folder, k, asks.get(k))
            if why:
                return why
            ask, paths = item["ask"], item["paths"]'''
    new='''    if why := unmade_refusal(root, folder):
            return why
        asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in factory.patch_round.patch_unamended(root, folder):
            item, why = _patch_item(root, folder, k, asks.get(k))
            if why:
                return why
            ask, paths = item["ask"], item["paths"]'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "Refused, naming them, while an untracked path outside the folder" landing.py
Exit: 0
Output:
    3951:    paragraph, its trailers, once. Refused, naming them, while an untracked path outside the folder

### Call 56

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    p='landing.py'
    s=open(p).read()
    old='''    paragraph, its trailers, once. Refused, naming them, while an untracked path outside the folder
        that the ask record listed as there before the round is still there, but for one the base
        ignores (`_base_ignored()`), which an earlier amend may have left.'''
    new='''    paragraph, its trailers, once. Refused, naming them, before anything is staged, while an edit
        outside the folder, staged or not, is one no done round made (`unmade_refusal()`, 780), since
        the amend commits whatever is staged; and while an untracked path outside the folder
        that the ask record listed as there before the round is still there, but for one the base
        ignores (`_base_ignored()`), which an earlier amend may have left.'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''PATCH_STRAYS = (
        "untracked files the patch round didn't write: remove each, or stage it with git add, then "
        "rerun the landing"
    )'''
    new='''PATCH_STRAYS = (
        "untracked files the patch round didn't write: remove each, then rerun the landing; one meant "
        "to land goes in through a patch round"
    )'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "PATCH_STRAYS if why.startswith" landing.py
Exit: 0
Output:
    (eval):cd:1: no such file or directory: plugins/factory/scripts
    3556:            plain = PATCH_STRAYS if why.startswith("untracked") else None
    3584:        plain = PATCH_STRAYS if why.startswith("untracked") else None

### Call 57

Command:
    python3 - <<'EOF'
    p='patch_round.py'
    s=open(p).read()
    old='''    out.update(answers=[u["id"] for u in patch["answers"]], kept=patch["kept"],
                   directions=list(dict.fromkeys(directions)))  # fmt: skip
        return factory.emit(out)'''
    new='''    out.update(answers=[u["id"] for u in patch["answers"]], kept=patch["kept"],
                   directions=list(dict.fromkeys(directions)))  # fmt: skip
        if unmade := factory.landing.unmade_edits(root, folder):
            out["unmade"] = unmade
        return factory.emit(out)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    outside the folder (`UNTRACKED:`). Writes nothing else. Refused, writing nothing, in an'''
    new='''    outside the folder (`UNTRACKED:`). Writes nothing else. On a change a train put back, what it
        prints names under `unmade` each edit no done round made (`landing.unmade_edits()`, 780),
        which the landing refuses, and refuses nothing for it. Refused, writing nothing, in an'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()
        return {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}, ""'''
    new='''    factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()
        out = {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}
        if unmade := factory.landing.unmade_edits(root, folder):
            out["unmade"] = unmade
        return out, ""'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    yet amended in: the train takes that round's step, or halts on it, first; a round set aside
        has ended. The round, or None and why."""'''
    new='''    yet amended in: the train takes that round's step, or halts on it, first; a round set aside
        has ended. The round, with `unmade` as `cmd_patch()` gives it (780), or None and why."""'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "open_train_round(" train.py | head -3
Exit: 0
Stages: 0 0
Output:
    1911:    change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
    1929:        out, why = factory.patch_round.open_train_round(tree, folder, state["began"], need)
    1943:        found, why = factory.patch_round.open_train_round(

### Call 58

Command:
    sed -n 1925,1960p train.py
Exit: 0
Output:
        ]
        for where, at, asked in opens:
            found, why = factory.patch_round.open_train_round(
                where, at, state["began"], asked, check_only=True
            )
            if found is None:
                return factory.emit({"refusals": [f"{at.name}: {why}"]}, 1)
        said = []
        for where, at, asked in opens:
            found, why = factory.patch_round.open_train_round(where, at, state["began"], asked)
            if found is None:
                return factory.emit({"refusals": [f"{at.name}: {why}"], "opened": said}, 1)
            said.append(found)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit({**said[0], "with": said[1]})


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step

### Call 59

Command:
    python3 - <<'EOF'
    p='train.py'
    s=open(p).read()
    old='''        if mine.get("pre") is None and factory.patch_round.patch_unamended(tree, folder):
                # A change put back with a done patch round: `land` amends it into the landing commit
                # before `pre` is set, so a later put-back keeps it (456 R18).
                return done("commit", name, before=[], by=mine.get("by") or state["by"])'''
    new='''        if mine.get("pre") is None and (
                factory.patch_round.patch_unamended(tree, folder)
                or factory.landing.unmade_edits(tree, folder) != []
            ):
                # A change put back with a done patch round: `land` amends it into the landing commit
                # before `pre` is set, so a later put-back keeps it (456 R18). With an edit no round
                # made, `land` refuses it by name before anything stacks (780).
                return done("commit", name, before=[], by=mine.get("by") or state["by"])'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && uv run --group dev pytest -q tests/test_land_base.py -k "no_patch_round_made or no_round_made" -n 3 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            (tree / "README.md").write_text("unmade's one, by hand\n", encoding="utf-8", newline="\n")
            if staged:
                _git(tree, "add", "--", "README.md")
            signal, refusal = _unmade("README.md")
            code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
            entry = out["batch"][0]
    >       assert signal in entry["signals"], entry
    E       AssertionError: {'change': '001-unmade', 'worktree': '<tmp>/pytest-of-<user>/pyt...en-gw0/test_a_put_back_change_names_a0/host/.claude/worktrees/001-unmade', 'decision': 'READY',
    E       assert 'uncommitted outside its folder, made by none of its patch rounds: README.md: remove each before the yes' in ['changed since its last review: README.md']

    tests/test_land_base.py:2158: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_put_back_change_names_an_edit_no_patch_round_made[unstaged]
    FAILED tests/test_land_base.py::test_a_put_back_change_names_an_edit_no_patch_round_made[staged]
    2 failed, 2 passed in 11.97s

### Call 60

Command:
    cd plugins/factory/scripts && sed -n "$(grep -n 'def _record_patch_end' patch_round.py | cut -d: -f1),+45p" patch_round.py; grep -n "def _stop_hashes" -A10 patch_round.py
Exit: 0
Output:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        return None


    def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
        """A stopped round's snapshot (`_landing_hashes()`), or None when a file can't be read, so the
        stop is recorded alone and the landing refuses rather than guesses (752). A git call that
        fails names fewer paths, which the landing refuses as unwritten too."""
    1020:def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
    1021-    """A stopped round's snapshot (`_landing_hashes()`), or None when a file can't be read, so the
    1022-    stop is recorded alone and the landing refuses rather than guesses (752). A git call that
    1023-    fails names fewer paths, which the landing refuses as unwritten too."""
    1024-    try:
    1025-        return factory._landing_hashes(root, base)
    1026-    except OSError:
    1027-        return None
    1028-
    1029-
    1030-def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:

### Call 61

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    """780: on a change a train put back, an edit outside its folder made after its done patch
        round, staged or not, is named by `land-check` and its question, so the batch is never clear,
        and `land` refuses it by name before it commits anything; the round's own path is not named.
        Removing the edit lands the change, the round with it."""
        root = _repo(tmp_path)
        tree = _ready(root, "unmade", "unmade's one")
        folder = _folder(tree)
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
        _patch_round(tree, 1, {"patched.txt": "said more\\n"}, reviewed=True)
        (tree / "README.md").write_text("unmade's one, by hand\\n", encoding="utf-8", newline="\\n")
        if staged:
            _git(tree, "add", "--", "README.md")
    '''
    new='''    """780 (2026-12-31-37): on a change a train put back, an edit outside its folder made before
        its next patch round opened, which the round doesn't touch, staged or not, is named by
        `land-check` and its question, so the batch is never clear, and `land` refuses it by name
        before it commits anything; the round's own path is not named. Removing the edit lands the
        change, the round with it."""
        root = _repo(tmp_path)
        tree = _ready(root, "unmade", "unmade's one")
        folder = _folder(tree)
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
        (tree / "README.md").write_text("unmade's one, by hand\\n", encoding="utf-8", newline="\\n")
        if staged:
            _git(tree, "add", "--", "README.md")
        _patch_round(tree, 1, {"patched.txt": "said more\\n"}, reviewed=True)
    '''
    assert old in s
    open(p,'w').write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "no_patch_round_made or no_round_made" -n 3 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 2.79s

### Call 62

Command:
    sed -n 225,320p tests/land_helpers.py
Exit: 0
Output:
        _git(tree, "commit", "-q", "--amend", "-a", "--no-edit")
        landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
        assert "2026-11-17-6" not in landed and "2026-11-17-5" not in landed, landed
        register.write_text(OWN.replace(*edit), encoding="utf-8")
        _git(root, "commit", "-q", "-am", "main edits the register")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert (code, out["state"]) == (0, "committed"), out
        (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
        assert out["state"] == "conflict" and ".sdlc/work/inbox.md" in out["conflicted"], out
        (tree / ".sdlc" / "work" / "inbox.md").write_text(OWN.replace(*edit), encoding="utf-8")
        return root, tree


    def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
        """A ready change whose landing stacked it onto a base branch that moved, through a train of
        one: round `land-1` open, its behaviour check to run (and the gate first, when `config` names
        one)."""
        root = _repo(tmp_path)
        if config:

### Call 63

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "first_step_refuses" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 86 deselected in 1.37s

### Call 64

Command:
    cd plugins/factory/scripts && grep -n "^def finished" -A25 landing.py; grep -n "def _proposal" -A10 landing.py
Exit: 0
Output:
    4653-            state["register_moves"] = state.get("register_moves", 0) + 1
    4654-        state["expected"] = tip
    4655-        state["base_tip"] = mine["stacked"]
    4656-    else:
    4657-        state["moves"] += 1
    4658-        state["base_tip"] = state["expected"] = tip
    4659-        for name in factory.train.train_live(state):
    4660-            state["changes"][name]["stacked"] = None
    4661-    factory.train.write_train(main, state)
    4282:def _proposal(shown: dict) -> dict:
    4283-    """The pull request close reports, as the train records it: its `number` and `url`."""
    4284-    pr = shown.get("pr") or {}
    4285-    return {"number": pr.get("number"), "url": pr.get("url")}
    4286-
    4287-
    4288-def _pr_propose(root: Path, main: Path, folder: Path, named: tuple | None) -> int:
    4289-    """Propose the change through `sdlc.py close` (R6): `close --check` read first, a close that
    4290-    goes the local way followed (R17), a refusal, a fold or another deploy or cleanup than the yes
    4291-    named stopped before anything is proposed (R7), then `close` with `--approved` only as
    4292-    `_approved()` allows, and `proposed` recorded in the train's state alone, with how many

### Call 65

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && grep -n "released_problem\|def test.*released" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_evidence.py:59:def test_no_tags_is_one_unreleased_window():
    tests/test_holding.py:1205:def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    tests/test_holding.py:1508:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    tests/test_holding.py:1519:def test_the_land_skill_reports_released_holds() -> None:
    tests/test_land_base.py:2641:def test_a_close_reports_the_holds_it_released(tmp_path, capsys) -> None:
    tests/test_land_checks.py:2285:def test_land_close_reports_released_whatever_the_supervisor_ledger(
    tests/test_land_checks.py:2289:    can't read, then with a `released_problem` naming it: the change has landed."""
    tests/test_land_checks.py:2299:        assert "released_problem" not in out, out
    tests/test_land_checks.py:2301:        assert factory.run_records.SUPERVISOR_LEDGER in out["released_problem"], out
    tests/test_release_pull_request.py:1235:def test_a_closed_one_with_the_key_at_local_is_released_here(
    tests/test_release_pull_request.py:1824:def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    tests/test_release.py:155:def test_a_dropped_change_is_never_released(tmp_path: Path) -> None:
    tests/test_release.py:920:def test_status_shows_what_is_unreleased(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_release.py:1374:def test_a_tracked_name_that_isn_t_utf_8_is_released(tmp_path, capsys, where) -> None:
    tests/test_release.py:1458:def test_a_file_named_as_a_glob_is_released_alone(tmp_path, capsys) -> None:
    tests/test_retro.py:3804:def test_an_unreleased_change_is_counted_apart_from_time_to_users(tmp_path: Path) -> None:
    tests/test_supervisor.py:833:def test_released_names_the_open_lines_on_the_change(tmp_path, capsys) -> None:
    tests/test_supervisor.py:851:def test_released_survives_a_missing_or_unreadable_ledger(tmp_path, capsys, ledger) -> None:
    tests/test_supervisor.py:853:    can't be read, empty too, and the problem is given back for `released_problem`."""
    tests/test_train_gate.py:2043:def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:

### Call 66

Command:
    sed -n 2030,2110p tests/test_train_gate.py; sed -n 1515,1530p tests/test_holding.py
Exit: 0
Output:
    # cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    # whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    # change that adds a git call to a landing step has room.
    STEP_GIT_BOUND = 171
        assert "ask no question" in skill


    @pytest.mark.portable
    def test_the_land_skill_reports_released_holds() -> None:
        """303 R11: the land skill's Step 4 reports each of the loop's `released`."""
        skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
        step4 = " ".join(skill[skill.index("## Step 4") : skill.index("## Out of scope")].split())
        for name in ("`released`", "`/sdlc-factory:build NNN` asks", "`starts`", "`why`"):
            assert name in step4, name


    @pytest.mark.portable
    def test_the_docs_name_the_approving_hold() -> None:
        """303 R13: the factory README names the approving answer, its record and the wait; the
        reference names the step a released hold shows; both docstrings say what the hold approves."""

### Call 67

Command:
    grep -n "_proposing\|def _pr_train\|monkeypatch.setattr(factory, \"_sdlc\"\|def _proposed" tests/test_land_pr.py | head -20; grep -n "^def test" tests/test_land_pr.py | head -60
Exit: 0
Stages: 0 0
Output:
    1122:def test_a_close_subject_alone_never_finishes_a_proposed_change(tmp_path, capsys) -> None:
    1194:def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote) -> None:
    1211:def test_a_change_naming_its_own_pr_checks_is_gated_in_full(tmp_path, fake, remote, capsys) -> None:
    1224:def test_a_pr_landing_naming_no_checks_runs_check_at_its_tip(
    1239:def test_the_pull_request_gate_runs_the_leak_scan_and_pr_rest_alone(
    1259:def test_with_no_pr_rest_the_leak_scan_alone_decides(tmp_path, fake, remote, capsys) -> None:
    1271:def test_a_leak_reddens_the_pull_request_gate(tmp_path, fake, remote, capsys) -> None:
    1286:def test_a_red_remainder_is_bisected_by_pr_rest(tmp_path, fake, remote, capsys) -> None:
    1309:def test_a_pr_rest_pass_covers_only_while_the_mode_holds() -> None:
    1317:def test_a_base_that_stops_naming_pr_checks_gates_the_tip_with_check(
    1342:def test_the_question_says_the_pull_requests_checks_are_the_gate(
    1368:def test_land_check_refuses_until_github_requires_each_named_check(
    1405:def test_a_merge_past_a_named_check_is_never_finished(tmp_path, fake, remote, capsys, lint) -> None:
    1450:def test_a_red_check_puts_the_change_back_in_line(
    1490:def test_a_train_killed_between_the_red_s_two_writes_keeps_the_red(
    1534:def test_the_landing_keeps_a_link_by_the_github_tracker_s_rule(value) -> None:
    1542:def test_an_unvouched_pr_red_is_a_forged_record(tmp_path, fake, remote, capsys) -> None:
    1563:def test_a_patched_red_is_proposed_again_by_close_itself(tmp_path, fake, remote, capsys) -> None:
    1593:def test_autopilot_s_train_stops_on_a_red_check_and_moves_no_branch(
    1617:def test_a_halted_round_on_an_open_pull_request_stops(

### Call 68

Command:
    sed -n 655,705p tests/test_land_pr.py; sed -n 765,790p tests/test_land_pr.py
Exit: 0
Output:
    def _proposed(root: Path, capsys, *slugs: str) -> list[Path]:
        """A train over `slugs`, begun by the person, its first change proposed."""
        trees = [_ready(root, s) for s in slugs]
        assert _begin(root, capsys)[0] == 0
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        return trees


    def _run_train(root: Path, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.train.cmd_train, root, run=True)


    def _on_remote(bare: Path, branch: str) -> str:
        return _git(bare, "rev-parse", f"refs/heads/{branch}")


    def test_the_loop_waits_then_stops_at_wait(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R10: the loop reads a proposed change's pull request once each `MERGE_EVERY`, through

### Call 69

Command:
    cd plugins/factory/scripts && grep -n "^def _sdlc" -A3 factory.py; cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && sed -n 515,535p tests/test_land_pr.py; grep -n "^def _close\b\|^def _close(" -A10 tests/test_land_pr.py
Exit: 0
Output:
    def _open_prs(fake) -> list[dict]:
        return [p for p in fake()["prs"] if p["state"] == "OPEN"]


    def test_a_train_proposes_one_change_at_a_time(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R6: `land --close` reads `close <NNN> --check` first and proposes through `close <NNN>`,
        `--approved` given its `approves` only when it asks; in a train of two, one pull request after
    511:def _close(reading: dict, capsys) -> tuple[int, dict]:
    512-    """`land <NNN> --close` for the change a reading names, from its worktree."""
    513-    tree, num = Path(reading["worktree"]), reading["change"].split("-")[0]
    514-    return _run(capsys, factory.landing.cmd_land_close, tree, num)
    515-
    516-
    517-def _spy(monkeypatch) -> list[list[str]]:
    518-    """Every `sdlc.py` command the factory runs from here on, as its argv."""
    519-    calls, real = [], factory._sdlc
    520-
    521-    def spied(args, cwd, **more):

### Call 70

Command:
    grep -n "def _step\b\|def _step(" -A8 tests/test_train_gate.py; grep -n "def _stubbed_loop" -A20 tests/test_train_gate.py; grep -n "def _answers" -A15 tests/test_train_gate.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 71

Command:
    grep -rn "def _step\b\|def _step(\|def _stubbed_loop\|def _answers" tests/*.py
Exit: 0
Output:
    tests/factory_helpers.py:355:def _step(root: Path) -> Path:
    tests/in_process.py:271:def _step(factory, sdlc, main: Path, argv: list[str], cwd: Path) -> tuple[int, str, str]:
    tests/test_proposal_lifecycle.py:191:def _step(root: Path, state, capsys, monkeypatch) -> str | None:
    tests/test_factory_tune.py:77:def _step(depth: str | None) -> str:
    tests/test_patch_lifecycle.py:189:def _step(root: Path, folder: Path, run) -> str | None:
    tests/test_holding.py:203:def _answers(question: str) -> list[str]:
    tests/test_record_lifecycle.py:169:def _step(root: Path, kind: str, capsys, monkeypatch, land: str = "pr") -> str | None:
    tests/test_release_lifecycle.py:138:def _step(root: Path, capsys, monkeypatch, land: str = "pr") -> str | None:
    tests/test_short_questions.py:136:def _answers(long: str) -> list[str]:
    tests/train_helpers.py:344:def _stubbed_loop(
    tests/train_helpers.py:365:def _step(nxt: str, **parts) -> dict:
    tests/train_helpers.py:369:def _answers(monkeypatch, results: list[dict]) -> list:

### Call 72

Command:
    sed -n 340,390p tests/train_helpers.py; grep -n "^from train_helpers\|^    _step,\|^    _answers,\|^    _stubbed_loop," tests/test_train_gate.py
Exit: 0
Output:
        def group(main: Path, members: list) -> list[dict]:
            ran.append(members)
            answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
            return [{"argv": argv, **answer} for argv, _ in members]

        monkeypatch.setattr(factory.train, "_run_group", group)
        return ran


    # How long a killed-loop test waits for its loop to reach the point it is killed at, in seconds:
    # a bound on a hang, never a pause, since each poll ends the moment the marker file appears. The
    # loop's startup takes a minute or more on a loaded machine; one bound for every kill test.
    STARTED_WITHIN = 120


    def _to_the_stack(root: Path, capsys, trees: list[Path], by: str = "person") -> None:
    32:from train_helpers import (
    34:    _answers,
    51:    _step,
    52:    _stubbed_loop,

### Call 73

Command:
    uv run --group dev pytest -q tests/test_train_gate.py::test_the_loop_names_each_bug_its_closes_couldn_t_read tests/test_land_pr.py::test_a_bug_close_couldn_t_read_is_named_proposed_and_finished -n 2 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'fixes_unknown'
    E       KeyError: 'fixes_unknown'
    2 failed in 2.44s

### Call 74

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    p='landing.py'
    s=open(p).read()
    old='''    mine["proposed"] = {**_proposal(closed), "commits": commits}
        mine.pop("proposing", None)
        mine.pop("reproposes", None)
        factory.train.write_train(main, state)
        return factory.emit({"change": name, "state": "proposed", "pr": closed.get("pr"),
                             "next": closed.get("next"), "done": closed.get("done") or []})  # fmt: skip'''
    new='''    mine["proposed"] = {**_proposal(closed), "commits": commits}
        mine.pop("proposing", None)
        mine.pop("reproposes", None)
        out = {"change": name, "state": "proposed", "pr": closed.get("pr"),
               "next": closed.get("next"), "done": closed.get("done") or []}  # fmt: skip
        # A fixed bug close couldn't read (780), kept until the run that finishes the change says it.
        if unknown := closed.get("fixes_unknown"):
            mine["fixes_unknown"] = out["fixes_unknown"] = unknown
        factory.train.write_train(main, state)
        return factory.emit(out)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    code, closed, said = factory._sdlc(["close", num, *flags], main)
        if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
        if closed is None:
            return stop(said.strip()[-500:] or f"close exited {code}")
        return factory.emit({**closed, "change": name}, code)'''
    new='''    code, closed, said = factory._sdlc(["close", num, *flags], main)
        if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
                if mine.get("fixes_unknown") and not closed.get("fixes_unknown"):
                    closed["fixes_unknown"] = mine["fixes_unknown"]
        if closed is None:
            return stop(said.strip()[-500:] or f"close exited {code}")
        return factory.emit({**closed, "change": name}, code)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    (`finished()`), the holds it released reported then and only then (R21). Where the pull'''
    new='''    (`finished()`), the holds it released reported then and only then (R21), and the fixed bugs
        its proposal's close recorded as `unknown` (`fixes_unknown`, 780) named again. Where the pull'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    `_approved()` allows, and `proposed` recorded in the train's state alone, with how many
        commits of its own it proposed (R13).'''
    new='''    `_approved()` allows, and `proposed` recorded in the train's state alone, with how many
        commits of its own it proposed (R13), and close's `fixes_unknown` (780), which it prints and
        the state keeps for the run that finishes the change.'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='train.py'
    s=open(p).read()
    old='''    released_problems: list[str] | None = None,
    ) -> int:  # fmt: skip'''
    new='''    released_problems: list[str] | None = None, fixes_unknown: list[dict] | None = None,
    ) -> int:  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    `; `, only when one gave one (764),
        `deploys`,'''
    new='''    `; `, only when one gave one (764), `fixes_unknown`, each change whose close, or its
        proposal's, recorded a fixed bug as `unknown`, with the bug's `ids` and `why` (780),
        `deploys`,'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
               "gates_reused": gates_reused or [], "marshal": marshal or []}  # fmt: skip'''
    new='''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
               "gates_reused": gates_reused or [], "marshal": marshal or [],
               "fixes_unknown": fixes_unknown or []}  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    unreleased: list[str] = []
        deploys: list[dict] = []'''
    new='''    unreleased: list[str] = []
        unknown: dict[str, dict] = {}
        deploys: list[dict] = []'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates, ruled, unreleased)  # fmt: skip'''
    new='''        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates, ruled, unreleased, list(unknown.values()))  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''                    if out.get("released_problem"):
                            unreleased.append(f"{name}: {out['released_problem']}")'''
    new='''                    if out.get("released_problem"):
                            unreleased.append(f"{name}: {out['released_problem']}")
                        if isinstance(said := out.get("fixes_unknown"), dict):
                            unknown[name] = {"change": name, **said}'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && uv run --group dev pytest -q tests/test_train_gate.py::test_the_loop_names_each_bug_its_closes_couldn_t_read tests/test_land_pr.py::test_a_bug_close_couldn_t_read_is_named_proposed_and_finished -n 2 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed in 4.29s

### Call 75

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    p='train.py'
    s=open(p).read()
    old='''                    if isinstance(said := out.get("fixes_unknown"), dict):
                            unknown[name] = {"change": name, **said}'''
    new='''                    if isinstance(noted := out.get("fixes_unknown"), dict):
                            unknown[name] = {"change": name, **noted}'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "Step 4" ../skills/land/SKILL.md; sed -n "$(grep -n '## Step 4' ../skills/land/SKILL.md | cut -d: -f1),\$p" ../skills/land/SKILL.md | head -60
Exit: 0
Output:
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    - Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
      `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
      checks the yes covered or both the list and the approver cleared.
    - Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
      that needs another goes to `/sdlc:ship`.
    - `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
      the train's landing agent, reviewed again.
    - A step the train's reading didn't name, a step the loop is taking, or a second train or
      loop while one is under way.
    - Writing or editing a review, a verification or a decision an agent didn't return.

### Call 76

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && sed -n 1,60p tests/test_train_gate.py | grep -n "import\|ROOT\|PLUGIN"; grep -n "^PLUGIN\|^ROOT" tests/factory_helpers.py tests/test_holding.py
Exit: 0
Output:
    10:from __future__ import annotations
    12:import contextlib
    13:import json
    14:import os
    15:import re
    16:import shlex
    17:import subprocess
    18:import sys
    19:from pathlib import Path
    21:import in_process
    22:import pytest
    23:import train_helpers
    24:from factory_helpers import (
    25:    ROOT,
    31:from train_driver import drive_train, fake_claude, verdict
    32:from train_helpers import (
    tests/factory_helpers.py:18:ROOT = Path(__file__).resolve().parents[1]
    tests/test_holding.py:1493:PLUGIN = Path(__file__).resolve().parents[1]

### Call 77

Command:
    python3 - <<'EOF'
    p='tests/test_train_gate.py'
    s=open(p).read()
    old='''    assert out["fixes_unknown"] == [{"change": "002-bb", **unknown}], out
    '''
    new='''    assert out["fixes_unknown"] == [{"change": "002-bb", **unknown}], out


    @pytest.mark.portable
    def test_the_land_skill_reports_each_bug_close_couldn_t_read() -> None:
        """780: the land skill's Step 4 says each of the loop's `fixes_unknown`, with its change, the
        bug's ids and why."""
        skill = (ROOT / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
        step4 = " ".join(skill[skill.index("## Step 4") : skill.index("## Out of scope")].split())
        for name in ("`fixes_unknown`", "`ids`", "`why`", "`unknown`"):
            assert name in step4, name
    '''
    assert s.count(old)==1
    open(p,'w').write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_train_gate.py::test_the_land_skill_reports_each_bug_close_couldn_t_read 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 4 1 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 17, in <module>
    AssertionError

### Call 78

Command:
    python3 - <<'EOF'
    p='tests/test_train_gate.py'
    s=open(p).read()
    old='''    assert out["fixes_unknown"] == [{"change": "002-bb", **unknown}], out
    '''
    new='''    assert out["fixes_unknown"] == [{"change": "002-bb", **unknown}], out


    @pytest.mark.portable
    def test_the_land_skill_reports_each_bug_close_couldn_t_read() -> None:
        """780: the land skill's Step 4 says each of the loop's `fixes_unknown`, with its change, the
        bug's ids and why."""
        skill = (ROOT / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
        step4 = " ".join(skill[skill.index("## Step 4") : skill.index("## Out of scope")].split())
        for name in ("`fixes_unknown`", "`ids`", "`why`", "`unknown`"):
            assert name in step4, name
    '''
    i=s.rindex(old)
    s=s[:i]+new+s[i+len(old):]
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_gate.py::test_the_land_skill_reports_each_bug_close_couldn_t_read 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: `fixes_unknown`
    E           assert '`fixes_unknown`' in '## Step 4 — Report and stop Say whether the WAIT approved itself or the person did, how many times the tip was gated ...ts `id` and `words` with the released change before saying it may start. A `rel
    1 failed in 0.18s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_train_gate.py::test_the_land_skill_reports_each_bug_close_couldn_t_read tests/test_skills.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 93%]
    .................................................                        [100%]
    769 passed in 1.54s

### Call 80

Command:
    grep -n "released\|finish\|report" plugins/factory/skills/land/pr.md | head -20
Exit: 0
Stages: 0 0
Output:
    20:gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges
    23:once its rules pass, the next proposed only once the one before has merged and been finished, each
    24:finished as it merges (<base> fast-forwarded to the remote's, archived, its worktree and branch
    26:proposing, waiting and finishing each change, its deploy and cleanup included. Where the base
    54:  push is finished by the next run, and `train --stop` leaves it for `/sdlc:close <NNN>` (its
    58:  GitHub has merged it, `sdlc.py close <NNN>` finishes it (the base branch fast-forwarded to the
    61:  (`resume.md` says how to report it). Where the base names `[git] pr_checks`, the step reads
    62:  close's `pr_gate`: a merge is finished only at `passed`, and any other merge stops for
    71:Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it
    72:once it merges. The holds a change releases are reported only by the run that finishes it, never by

### Call 81

Command:
    sed -n 66,73p plugins/factory/skills/land/pr.md
Exit: 0
Output:
      checks, the pull request, `/sdlc:close <NNN>` and `train --stop`.

    ## The loop's exit

    Its JSON also has `proposed`: each change waiting on its pull request, with its `number` and `url`.
    Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it
    once it merges. The holds a change releases are reported only by the run that finishes it, never by
    the one that proposes it.

### Call 82

Command:
    cd plugins/factory/scripts && grep -n "^def main\|^def _parser\|def build_parser" factory.py; grep -rn "factory.main(\[" ../../../tests/*.py | head -3
Exit: 0
Stages: 1 0
Output:
    280:def _parser(description: str, required: bool) -> argparse.ArgumentParser:
    14856:def main_checkout(root: Path) -> Path:
    17675:def main() -> int:

### Call 83

Command:
    sed -n 17675,17700p factory.py; grep -rn "invalid choice" ../../../tests/test_factory*.py | head -3
Exit: 0
Stages: 0 0
Output:
        # the command starts, so a test's stand-in reaches it.
        with git_memo():
            root = repo_root()
            # A command about one change runs in its checkout; `seed`'s ids (a list) name register
            # entries, never a change, so they leave `root` as it is.
            if isinstance(ident := getattr(args, "id", None), str) and ident:
                root = change_root(root, ident)
            try:
                return run_command(root, args)
            except UsageError as e:
                ap.error(str(e))


    def run_command(root: Path, args) -> int:
        """Run the parsed command, as `main()` does once it has the checkout (435): a step in
        `BUSY_STEPS` about a change holds its busy lock for its whole run (`_busy()`), so every real
        process does, the supervisor's, a train's and autopilot's children alike, and a test calling
        a `cmd_*` in-process takes none; and a command in `OWED_WRITERS`, or `verdicts --record`,
        writes the owed record as it ends, refused or failed included (`_record_owed()`), before the
    ../../../tests/test_factory_agent.py:1671:    assert "invalid choice" in err

### Call 84

Command:
    sed -n 1655,1675p ../../../tests/test_factory_agent.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
        assert [(r["task"], r["purpose"]) for r in rows] == [("build", "build"), ("review", "build")]


    @pytest.mark.parametrize(
        "argv", [["--task", "review", "--role", "verifier"], ["--task", "verify"],
                 ["--task", "land-verify"]], ids=["role", "task", "land-task"],
    )  # fmt: skip
    def test_the_verifier_role_and_task_are_gone(tmp_path, argv) -> None:
        """187 R12: the verifier is the arbiter, with no alias: argparse refuses the old names."""
        script = [str(factory.FACTORY_SCRIPT), "agent", "008", *argv]
        env = dict(os.environ)
        code, out, err = in_process.run_main(factory, sdlc, factory.main, script, tmp_path, env)
        assert code == 2, out + err
        assert "invalid choice" in err
        assert "arbiter" in factory.ROLES and "verifier" not in factory.ROLES
        assert {"arbitrate", "land-arbitrate"} <= set(factory.TASKS)
        assert not {"verify", "land-verify"} & set(factory.TASKS)

### Call 85

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && python3 - <<'EOF'
    p='tests/test_factory_agent.py'
    s=open(p).read()
    old='''    assert {"arbitrate", "land-arbitrate"} <= set(factory.TASKS)
        assert not {"verify", "land-verify"} & set(factory.TASKS)
    '''
    new='''    assert {"arbitrate", "land-arbitrate"} <= set(factory.TASKS)
        assert not {"verify", "land-verify"} & set(factory.TASKS)


    def test_the_builder_s_resolve_task_is_gone(tmp_path) -> None:
        """780 (2026-12-31-30): every landing is a train, which resolves through `train-resolve`, so
        `agent --task resolve` is refused as an unknown task and its prompt is gone; `train-resolve`
        and the `resolve` command stay, and a past run's `resolve` row still reads as a landing's."""
        script = [str(factory.FACTORY_SCRIPT), "agent", "008", "--task", "resolve"]
        env = dict(os.environ)
        code, out, err = in_process.run_main(factory, sdlc, factory.main, script, tmp_path, env)
        assert code == 2 and "invalid choice: 'resolve'" in err, out + err
        assert "resolve" not in factory.TASKS and "train-resolve" in factory.TASKS
        assert "resolve" not in factory.PROMPT_PARTS and "resolve" not in factory.RESUMES
        assert not (factory.PROMPTS_DIR / "resolve.md").exists()
        assert "resolve" in factory.COMMANDS
        row = {"task": "resolve", "role": "builder", "land": 1, "purpose": "land"}
        assert factory.purpose_of("train-resolve", "resolver", None, 1, 1, [row]) == "land"
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        ("resolve", "builder", None, 1, "land"), ("train-resolve", "resolver", None, 1, "land"),'''
    new='''        ("train-resolve", "resolver", None, 1, "land"),'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    resolve = {"task": "resolve", "role": "builder", "land": 1}
        assert factory.purpose_of("resolve", "builder", None, 1, 1, [resolve]) == "land"'''
    new='''    resolve = {"task": "train-resolve", "role": "resolver", "land": 1}
        assert factory.purpose_of("train-resolve", "resolver", None, 1, 1, [resolve]) == "land"'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "^COMMANDS\|^PROMPTS_DIR" plugins/factory/scripts/factory.py; sed -n 298,306p plugins/factory/scripts/factory.py
Exit: 0
Output:
    254:COMMANDS: dict[str, Command] = {}
    13610:PROMPTS_DIR = FACTORY_ROOT / "prompts"
    HELP_ORDER = (
        "config", "start", "seed", "open-seed", "spike", "fresh", "verdicts", "decisions", "ask",
        "carry",
        "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
        "urgent", "restart", "upgrade", "move", "rewrite", "precheck",
        "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
        "cases", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer",
        "autopilot", "tune", "trial",
    )  # fmt: skip

### Call 86

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "resolve_task_is_gone or purpose" -n 2 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {
    E           "refusals": [
    E             "run it from change 008's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on '?', and no worktree has that change's NNN-slug branch"
    E           ]
    E         }

### Call 87

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    p='factory.py'
    s=open(p).read()
    reps=[
    ('''    "resolve": "resolve", "train-resolve": "resolve", "land-review": "review",''',
     '''    "train-resolve": "resolve", "land-review": "review",'''),
    ('''TASKS = (
        "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",
        "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",''',
     '''TASKS = (
        "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",
        "train-resolve", "land-review", "land-arbitrate", "land-mend",'''),
    ('''    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
        "resolve": "builder",
        "train-resolve": "resolver",''',
     '''    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
        "train-resolve": "resolver",'''),
    ('''    "land-mend": "mend", "resolve": "land", "train-resolve": "land",''',
     '''    "land-mend": "mend", "train-resolve": "land",'''),
    ('''# The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a
    # train's, the review''',
     '''# The landing's tasks: the resolver resolving a train's conflicts, the review'''),
    ('''LAND_TASKS = (
        "resolve", "train-resolve", "land-review",''',
     '''LAND_TASKS = (
        "train-resolve", "land-review",'''),
    ('''RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")''',
     '''RESUMES = ("fix", "rework", "decided", "direct", "mend", "patch", "patch-fix")'''),
    ('''        "resolve": {"main": "files", "gone": "gone inbox"},
    ''', ''),
    ('''                         "decided", "resolve", "train-resolve", "land-review",''',
     '''                         "decided", "train-resolve", "land-review",'''),
    ('''    if task == "resolve":
            files = _conflicted(root)
            if not files:
                return "no conflicted file: run resolve first"
            prompt = prompt_part("resolve", "main", files=", ".join(files))
            if INBOX.as_posix() in files:
                text = (folder / "intent.md").read_text(encoding="utf-8")
                ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]
                gone = [*ids, *named_nits(root, folder)]
                if gone:
                    prompt += " " + prompt_part(
                        "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
                    )
            return (
                f"{prompt}\\n\\n{check_line(folder)}",
                folder / "build" / f"land-{n}.md",
                False,
            )
    ''', ''),
    ]
    for a,b in reps:
        assert s.count(a)==1, a[:60]
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    git rm -q ../prompts/resolve.md && grep -n "LAND_TASKS = (" -A4 factory.py; grep -n "def _land_task" -A14 factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    10187:LAND_TASKS = (
    10188-    "train-resolve", "land-review", "land-arbitrate", "land-mend",
    10189-    "land-checks", "land-reask", "marshal",
    10190-)  # fmt: skip
    10191-# The step `verdicts` must name for a task to run, so no step is taken out of turn.
    12532:def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    12533-    """The landing's prompts: the builder, resumed, resolving the files a rebase left conflicted,
    12534-    or making the fix the person asked for at landing (`build/land-<n>.ask.md`); the resolver in a
    12535-    fresh session of its own (`train-resolve`), told every change in the train, its spec and its
    12536-    diff, for a conflict while stacking; a reviewer
    12537-    reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
    12538-    arbiter on what they asked for, against that diff. Each reply goes under
    12539-    `reviews/land-<n>/`, the builder's and the resolver's to `build/land-<n>.md`."""
    12540-    if task == "marshal":
    12541-        # A ruling on the train's step (596 R3), its call named before any landing round opens.
    12542-        planned = train.marshal_prompt(root, folder)
    12543-        return planned if isinstance(planned, str) else (*planned, False)
    12544-    n = land_round(folder)
    12545-    if not n:
    12546-        return "no landing round is under way: run land first"

### Call 88

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds && git restore --staged plugins/factory/prompts/resolve.md && git status --short | head; git diff --cached --stat
Exit: 0
Output:
     D plugins/factory/prompts/resolve.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M tests/test_factory_agent.py
     M tests/test_land_base.py
     M tests/test_land_pr.py

### Call 89

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    """The landing's prompts: the builder, resumed, resolving the files a rebase left conflicted,
        or making the fix the person asked for at landing (`build/land-<n>.ask.md`); the resolver in a
        fresh session of its own (`train-resolve`), told every change in the train, its spec and its
        diff, for a conflict while stacking; a reviewer
        reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
        arbiter on what they asked for, against that diff. Each reply goes under
        `reviews/land-<n>/`, the builder's and the resolver's to `build/land-<n>.md`."""'''
    new='''    """The landing's prompts: the resolver in a fresh session of its own (`train-resolve`), told
        every change in the train, its spec and its diff, for a conflict while stacking; a reviewer
        reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
        arbiter on what they asked for, against that diff. Each reply goes under
        `reviews/land-<n>/`, the resolver's to `build/land-<n>.md`."""'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='tests/test_prompts.py'
    s=open(p).read()
    for a,b in [('''def _resolve(c: Case, gone: bool) -> str:
        files = ["src/a.py", factory.INBOX.as_posix()] if gone else ["src/a.py"]
        c.mp.setattr(factory, "_conflicted", lambda root: files)
        return c.land("resolve", "builder")


    ''',''),('''    "resolve": lambda c: _resolve(c, gone=False),
        "resolve-inbox": lambda c: _resolve(c, gone=True),
    ''','')]:
        assert s.count(a)==1
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    rm tests/prompts/resolve.txt tests/prompts/resolve-inbox.txt
    grep -n "resolve" tests/test_prompts.py | head; sed -n 1225,1250p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_resolving_landing_records_the_builder_in_the_rebased_commit(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """133: the builder's resolve is recorded mid-rebase and goes into the rebased commit with its
        costs line, so `--continue` finds nothing unstaged; the gate records itself next."""
        root, tree = _resolving(tmp_path, capsys, ("A nit no change names", "A nit nobody names"))
        folder = _folder(tree)
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        _replies(monkeypatch, "Resolved.\n\n## Evidence\n\n$ true\nexit: 0\n")
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "resolve", None, None)
        assert code == 0, out
        assert _land_step(folder)["step"] == "resolve"
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert _committed_step(tree, folder)["step"] == "resolve", "staged with the resolution"


    @needs_uv

### Call 90

Command:
    grep -rn "staged with\|_land_step(.*\[\"step\"\] == \"resolve\"\|\"step\"\] == \"resolve\"" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:1244:    assert _land_step(folder)["step"] == "resolve"
    tests/test_land.py:1247:    assert _committed_step(tree, folder)["step"] == "resolve", "staged with the resolution"
    tests/test_sdlc.py:1532:    ones is staged with them, so the rebase goes on, and is named in `outside`, `resolved` and
    tests/test_sdlc.py:2764:    assert "  staged with space.txt" in capsys.readouterr().out
    tests/test_train_resolve.py:901:    deletes, by hand or staged with `git rm`, is refused by `--continue`, naming it, with the

### Call 91

Command:
    grep -n "train-resolve" tests/test_train_resolve.py | head -20
Exit: 0
Stages: 0 0
Output:
    315:    """R3 (147), 149 R1-R3, R9, R10: the conflict goes to the resolver as `train-resolve`, a fresh
    327:    prompt, target, append = factory._land_task(trees[1], folder, "train-resolve", "resolver")
    355:    code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", None, None)
    408:    """149 R4: `train-resolve --role builder` is refused before any session starts or any
    420:        code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", role, None)
    735:    prompt, _, _ = factory._land_task(tree, folder, "train-resolve", "resolver")
    837:    prompt, _, _ = factory._land_task(tree, folder, "train-resolve", "resolver")

### Call 92

Command:
    sed -n 312,405p tests/test_train_resolve.py
Exit: 0
Output:
    def test_a_train_conflict_in_a_non_ascii_path_resolves(tmp_path, capsys) -> None:
        """149 R14 (bug 2026-11-18-73): stacking conflicts in a file whose name holds non-ASCII
        characters; the conflict names it as it is, never git's quoted form, and `--continue` stages it
        by that name and continues."""
        name = "docs/café.md"
        root = _repo(tmp_path, "true")
        (root / "docs").mkdir()
        (root / name).write_text("one\ntwo\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a non-ASCII file")
        _ready(root, "first", {name: "first's one\ntwo\n"})
        second = _ready(root, "second", {name: "second's one\ntwo\n"})
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        assert readings[-1]["files"] == [name], readings[-1]
        assert factory._conflicted(second) == [name]
        (second / name).write_text("first's one, and second's\ntwo\n", encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
        assert (code, out["state"], out["resolved"]) == (0, "resolved", [name]), out
        assert _git(second, "show", f"HEAD:{name}").startswith("first's one, and second's")

### Call 93

Command:
    python3 - <<'EOF'
    p='tests/test_train_resolve.py'
    s=open(p).read()
    old='''    assert [(r["role"], r["model"], r["session"]) for r in added] == [
            ("resolver", "sonnet", session)
        ], added
        code, out = _run(capsys, factory.train.cmd_resolve, trees[1], "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
    '''
    new='''    assert [(r["role"], r["model"], r["session"]) for r in added] == [
            ("resolver", "sonnet", session)
        ], added
        step = folder / factory.run_records.LAND_STEP
        read_step = factory.run_records.read_land_step
        assert read_step(step.read_text(encoding="utf-8"))["step"] == "resolve", "133: mid-rebase"
        code, out = _run(capsys, factory.train.cmd_resolve, trees[1], "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        rel = f".sdlc/work/{trees[1].name}/{factory.run_records.LAND_STEP.as_posix()}"
        assert read_step(_git(trees[1], "show", f"HEAD:{rel}"))["step"] == "resolve", (
            "133: staged with the resolution"
        )
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    s=s.replace('''    untouched; a file the commit staged cleanly passes the fence, as the rebase left it; the
        counter still settles itself."""''','''    untouched; its step is recorded mid-rebase and goes into the rebased commit (133); a file the
        commit staged cleanly passes the fence, as the rebase left it; the counter still settles
        itself."""''')
    open(p,'w').write(s)

    p='tests/test_land.py'
    s=open(p).read()
    old=s[s.index('''@needs_uv
    def test_a_resolving_landing_records_the_builder_in_the_rebased_commit('''):s.index('''@needs_uv
    def test_a_stopped_landing_records_why(''')]
    s=s.replace(old,'')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check tests/test_land.py tests/test_prompts.py tests/test_train_resolve.py tests/test_factory_agent.py 2>&1 | tail -5
    uv run --group dev pytest -q tests/test_train_resolve.py::test_a_train_conflict_goes_to_the_resolver_with_every_change tests/test_factory_agent.py tests/test_prompts.py tests/test_prompt_paths.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    56 |     _run,
       |

    Found 1 error.
    [*] 1 fixable with `--fix`.

    tests/test_prompts.py:874: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_no_prompt_prose_in_the_script - AssertionE...
    1 failed, 301 passed in 18.89s

### Call 94

Command:
    uv run --group dev ruff check tests/test_land.py tests/test_prompts.py tests/test_train_resolve.py tests/test_factory_agent.py 2>&1 | head -8; uv run --group dev pytest -q tests/test_prompts.py::test_no_prompt_prose_in_the_script 2>&1 | grep -E "^E " | head
Exit: 0
Stages: 1 0 0
Output:
    F401 [*] `land_helpers._resolving` imported but unused
      --> tests/test_land.py:56:5
       |
    54 |     _repo,
    55 |     _resnap,
    56 |     _resolving,
       |     ^^^^^^^^^^
    57 |     _run,
    E       AssertionError: assert ['keeping wha... sides meant'] == []
    E
    E         Left contains one more item: 'keeping what both sides meant'
    E         Use -v to get more diff

### Call 95

Command:
    sed -n 850,880p tests/test_prompts.py; git show HEAD:plugins/factory/prompts/resolve.md; grep -rn "keeping what both sides meant" plugins/ | head
Exit: 0
Stages: 1 0
Output:
    @needs_files
    def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
        """164 R4: every part of every file is sent by some golden case, and every file and part on
        disk is one the script declares: an agent's (`PROMPT_PARTS`), or one a session reads and the
    # resolve

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    The base branch moved under this change, and rebasing onto it conflicts in: ${files}. Resolve each, keeping what both sides meant; edit only those files, run no git command, then report what you kept from each side, ending with ## Evidence.

    ## gone

    The landing deleted ${gone} from ${inbox}, and they stay deleted: don't keep them.

### Call 96

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    import re
    i=s.index('"keeping what both sides meant"')
    line_start=s.rindex("\n",0,i)+1
    line_end=s.index("\n",i)+1
    print(repr(s[line_start:line_end]))
    s=s[:line_start]+s[line_end:]
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check --fix tests/test_land.py && uv run --group dev pytest -q tests/test_prompts.py tests/test_land.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    '    "keeping what both sides meant",\n'
    Found 1 error (1 fixed, 0 remaining).
    ........................................................................ [ 70%]
    .............................................................            [100%]
    205 passed in 13.60s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 97

Command:
    git grep -n -E "task resolve|prompts/resolve|resolve\.md|\`resolve\` task|--task\", \"resolve\"|\"resolve\": \"builder\"|builder.{0,30}resolv" -- ':!.sdlc/work' ':!.sdlc/retros' ':!CHANGELOG.md' | grep -v train-resolve | head -20
Exit: 0
Stages: 0 0 0
Output:
    AGENTS.md:307:Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    plugins/factory/README.md:1386:Only the builder and the resolver edit, the resolver only the files a conflict names, and the
    plugins/factory/README.md:1613:                                WAS: a builder or resolver session changed a file that is yours
    plugins/factory/scripts/evidence.py:4:The record is written for the reviewers and the person (642). A builder report, a resolver report
    plugins/factory/scripts/evidence.py:65:of a builder's or a resolver's record (642 R3), must hold a call that started and gave an exit,
    plugins/factory/scripts/evidence.py:89:# What a builder report, a resolver report and a behaviour check end with: prose saying what was
    plugins/factory/scripts/evidence.py:107:EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)
    plugins/factory/scripts/evidence.py:112:# (`unrecorded()`); `factory.py` watches it through each builder and resolver session (298 R4, R6).
    plugins/factory/scripts/evidence.py:647:# in its latest run for a behaviour check (563) or in any run for a builder's or a resolver's
    plugins/factory/scripts/factory.py:6319:EDITS_ROLES = ("builder", "resolver")
    plugins/factory/scripts/factory.py:12026:    """The sentence that tells the builder and the resolver how to run the whole suite in a gate
    plugins/factory/scripts/factory.py:12808:    builder's or resolver's session wrote to the target itself is filed in the last reply's place,
    plugins/factory/scripts/factory.py:13588:# This script, as the builder and the resolver are told to run its `check` (`check_line()`), and
    plugins/factory/scripts/factory.py:14462:# The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
    plugins/factory/scripts/factory.py:14468:    Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
    scripts/board.py:1420:    `land-gate`, and its builder and resolver rows (a resolve or a fix) not at all. A row without
    tests/test_board.py:1837:    # 145 R25: a factory landing's builder resolving the conflict a rebase stopped on.
    tests/test_evidence_record.py:610:    """R4: only the builder, the resolver and a role that runs the change get a record."""
    tests/test_evidence_record.py:876:    """642 R10, 563: the builder and the resolver are asked for prose under `## Evidence`, told the
    tests/test_evidence_record.py:881:    for name in ("builder.md", "resolver.md"):

### Call 98

Command:
    git grep -n -E "\bresolve\b" -- plugins/factory/README.md docs/ README.md plugins/factory/agents plugins/factory/skills | grep -v -E "train-resolve|resolve --onto|resolve --continue|resolve --abort|resolve <|factory.py resolve|sdlc.py resolve|\`resolve\` step|resolve NNN" | head -30
Exit: 0
Stages: 1 1 0
Output:
    (Bash completed with no output)

### Call 99

Command:
    git grep -n -E "resolve" -- plugins/factory/README.md | grep -v -E "train-resolve|resolve --onto|resolve --continue|--abort" | head -30; grep -n "resolve" plugins/factory/agents/builder.md | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/README.md:243:  replays it with no resolver when the conflict's two sides are the same; one a review or a
    plugins/factory/README.md:244:  refusal ejected is resolved afresh. A change at least
    plugins/factory/README.md:249:  agent resolves and every reviewer at the run's depth reviews again, as any stack's. One that
    plugins/factory/README.md:250:  `fresh` refuses for another reason is left out of the train, for you to resolve by hand, under
    plugins/factory/README.md:412:  decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
    plugins/factory/README.md:460:like the builder and the approver (*Why these defaults*, below, says why); the resolver runs on
    plugins/factory/README.md:494:  own `base` (and its `resolve` when the base changed what the change's uncommitted work changes),
    plugins/factory/README.md:497:  real conflict is aborted and left for you (`/sdlc:ship` resolves it), and a run that stopped part
    plugins/factory/README.md:540:  register and its own folder (the base moved by the register alone, no conflict resolved, no
    plugins/factory/README.md:1002:  a resolver report and a behaviour check each end with `## Evidence` saying in prose what was run
    plugins/factory/README.md:1020:  resolver's report its session wrote to the target itself, with its `## Evidence`, is filed in
    plugins/factory/README.md:1040:  and a resolved conflict's landing round runs the panel before skips. A light run whose last
    plugins/factory/README.md:1382:| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    plugins/factory/README.md:1386:Only the builder and the resolver edit, the resolver only the files a conflict names, and the
    plugins/factory/README.md:1489:**Effort by rule.** Every session the factory starts (each `agent` task, the train's resolver,
    plugins/factory/README.md:1613:                                WAS: a builder or resolver session changed a file that is yours
    plugins/factory/README.md:1653:  runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
    plugins/factory/README.md:1921:resolved = 2
    plugins/factory/README.md:2225:`resolve`, which first pull the local base from the remote's, 681, as `sdlc`'s `pull-base` does
    plugins/factory/README.md:2346:needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the

### Call 100

Command:
    git grep -n -E "stage it with git add|git add, then|didn't write: remove" -- ':!.sdlc/work' ':!.sdlc/retros' | head; git grep -n -i "put back" -- plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:98:    "untracked files the build didn't write: remove each, or stage it with git add, then rerun "
    plugins/factory/scripts/landing.py:106:    "untracked files the patch round didn't write: remove each, or stage it with git add, then "
    plugins/factory/README.md:231:  (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
    plugins/factory/README.md:280:  ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes
    plugins/factory/README.md:372:  changed a path the lower's changed too is set aside (`train --aside`, its code put back) and
    plugins/factory/README.md:1123:and at `stage: shipped` for a change a train put back. While a landing train still has the change
    plugins/factory/README.md:1142:its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    plugins/factory/README.md:1146:of the change, or, for a change a train put back, amends it into the landing commit. A round
    plugins/factory/README.md:2145:step in flight, its unlanded changes put back at `stage: test` and held naming the budget, and the
    plugins/factory/README.md:2448:  `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
    plugins/factory/README.md:2449:  still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's

### Call 101

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    paragraph, its trailers, once. Refused, naming them, while an untracked path outside the folder
        that the ask record listed as there before the round is still there, but for one the base
        ignores (`_base_ignored()`), which an earlier amend may have left.'''
    new='''    paragraph, its trailers, once. Refused, naming them, before anything is staged, while an edit
        outside the folder, staged or not, is one no done round made (`unmade_refusal()`, 780), since
        the amend commits whatever is staged; and while an untracked path outside the folder
        that the ask record listed as there before the round is still there, but for one the base
        ignores (`_base_ignored()`), which an earlier amend may have left.'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''PATCH_STRAYS = (
        "untracked files the patch round didn't write: remove each, or stage it with git add, then "
        "rerun the landing"
    )'''
    new='''PATCH_STRAYS = (
        "untracked files the patch round didn't write: remove each, then rerun the landing; one meant "
        "to land goes in through a patch round"
    )'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 1120,1150p plugins/factory/README.md
Exit: 0
Output:
    a `[review] sensitive` path or passes `[patch] review_lines`, by the reviewers that raised what it
    builds (each kept line's role, and the role whose line each answer answers), with the security
    reviewer added on a sensitive path while the run's panel holds it, or the run's full panel when
    none did (your words alone, a carried fix, a builder's or an approver's question); a round that
    changes nothing outside the change folders is never reviewed (651). Then
    `patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. A kept line is offered to every round until
    one that names it is done, so the round after one that stopped may find some already built, and
    its report says so. No approver runs either: `decision.md`,
    `spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
    steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    commit takes them in. A reviewed round clears only the paths it changed, and only where it opened
    on content a review had read: a path edited by hand, or by an unreviewed round, before it stays
    in the signal, since its reviewers read only what it changed. The landing then commits the patch with the rest
    of the change, or, for a change a train put back, amends it into the landing commit. A round
    done before its first landing goes into that landing's own commit, with its `Patched
    (patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    the train stacks it next. A round is in the commit only once that commit holds its record, so an
    amend git refused, or one cut short, is made by the next `land`. A file untracked outside the change

### Call 102

Command:
    sed -n 1150,1165p plugins/factory/README.md
Exit: 0
Output:
    amend git refused, or one cut short, is made by the next `land`. A file untracked outside the change
    folders as a round opened, which neither the build nor an earlier round wrote, is refused by name
    at the landing, as it is with no patch round; each reviewer's reply counts only for the build it
    read, so an edit after it asks for that review again.

    <!-- patch steps -->

    | Step | What moves it on | Bound |
    | --- | --- | --- |
    | `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its session
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due, each counted only for the build its session read and as `agent` wrote it (`<role>.build`) | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote it (`verified.build`) | `AGENT_
    | `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, of a builder's report naming no `- BUILT:` line for an answer the round was given, or of a train round's `verified.md` that

### Call 103

Command:
    git grep -n "released_problem\|\"released\"" -- plugins/factory/README.md docs/ | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:110:`released_problem` naming each close that couldn't read the holds), and

### Call 104

Command:
    sed -n 100,116p plugins/factory/README.md
Exit: 0
Output:
    it waited on was dropped, or when a new `depends_on:` wait has appeared (a new overlap is shown
    as the run starts: a new overlap stops nothing); `start` spends the yes before that
    question (`released.voided`), so its answer is the one that counts, and a cause that clears later
    starts nothing. A hold that only still waits on its changes is no such stop: `start` reads it
    without spending its yes, and the run still starts by itself once they land. A change being
    landed still holds its waiters until its `Close` commit is on the base branch: one whose worktree
    is mid-rebase (a train's `stack` or `resolve`), and one the train under way still holds, neither
    landed nor ejected, whatever its worktree shows. `hold until <numbers> land, then ask
    me`, typed, holds without approving, as a hold made before 303 reads. A landing that closes the
    last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`, with
    `released_problem` naming each close that couldn't read the holds), and
    `/sdlc:status` and the board show what the change waits on, and name `/sdlc-factory:build NNN`
    once the last of those has closed: for an approving hold, as starting its approved run with no
    question.

    A seed whose `After:` seeds are each taken by an open change is opened the same way: `seed` gives
    those changes' numbers as `depends_on`, the draft carries them (`start` refuses one that leaves a

### Call 105

Command:
    git grep -n "gates_reused\|\`deploys\`\|its exit JSON\|exit JSON" -- plugins/factory/README.md docs/ | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 106

Command:
    git grep -n "Sdlc-Fixes\|fixes:" -- plugins/factory/README.md | head; git grep -n "fixes_unknown\|as \`unknown\`" -- docs/ README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:63:group on `idea:`, `fixes:` and `closes:`, and the run starts. A no removes the folder
    plugins/factory/README.md:471:  commit's `Sdlc-Fixes`), as text, read-only, and scores which reviewer raised a `CHANGE:` on each
    docs/REFERENCE.md:3151:each and a mend recorded before causes were (no line) as `unknown`, and `by_role`, the same mends

### Call 107

Command:
    sed -n 268,290p plugins/factory/README.md
Exit: 0
Output:
      after the first is proposed only once GitHub has merged the one before and close has finished
      it. `pr-check` runs again before each proposal: a base the remote moved stops the train with
      `git pull --ff-only`, and the next run restacks and gates again, as for any move. A proposed
      change makes the train's next step `wait`. The loop reads its pull request through `close
      --check` every `MERGE_EVERY` (60) seconds for up to `MERGE_WAIT` (3600), writing nothing in its
      worktree, then stops at `wait`, exit 0, for your next `/sdlc-factory:land`. A proposal close
      calls stale is never pushed again here (`/sdlc:close NNN` brings it up to date behind its own
      question). A merge onto a base that moved meanwhile restacks and gates the next change again,
      counted against `[land] moves`. A pull request closed unmerged stops the train with close's two
      ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes
      named, or about a teammate's commits to fold, stops it for `/sdlc:close NNN`. `train --eject`
      refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. Where
      the base branch also names `[git] pr_checks` (708, `landing.pr_gated()`), those checks on each
      pull request are the landing's gate: the tip runs the leak scan and `[commands] pr_rest` in
      `check`'s place (`Scope: pr_rest`, bisected by itself), never `check`, a reuse or `land_remote`;
      pr-check's `required checks` must be `met` first; at `wait`, close's `pr_gate` decides, a merge
      finished only at `passed`; a red check puts the change back `live` with its pull request kept
      (`reproposes`) and a vouched `Scope: pr` FAIL in its gate record, which a person's or a
      self-approving batch's train patches in place and close itself proposes again to the same pull
      request, while autopilot's, or a halted round, stops, never putting back a change whose pull

### Call 108

Command:
    uv run --group dev pytest -q tests/test_land_base.py::test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: one form on both sides
    E       assert {'README.md':...682fa05bdbf3'} == {'README.md':...ca3483bf6cb9'}
    E
    E         Differing items:
    E         {'README.md': '325969c7fea894064320b7bf54b1f834c82360be3b3d3b91e2af682fa05bdbf3'} != {'README.md': '7a665c74cca88f1cb8fe1ca480155a68194448a929d84bd6fad2ca3483bf6cb9'}
    E         Use -v to get more diff

### Call 109

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    """Each of `paths` as tree-ish `rev` holds it, hashed as a snapshot hashes a file
        (`_tree_hashes()`): its content's sha256, or `deleted` where `rev` holds no file there. None
        when git can't read `rev`."""
        if factory._git(root, "cat-file", "-t", rev) is None:
            return None
        found = {}
        for p in paths:
            done = _git_run(root, ["cat-file", "blob", f"{rev}:{p}"], binary=True)'''
    new='''    """Each of `paths` as tree-ish `rev` holds it, hashed as a snapshot hashes a file
        (`_tree_hashes()`): its content's sha256, or `deleted` where `rev` holds no file there. None
        when git can't read `rev`. The content is read as a checkout would write it (`cat-file
        --filters`: the line endings `.gitattributes` converts, and a filter's smudge such as Git
        LFS's), since a snapshot hashes the file on disk, never what git stores (780)."""
        if factory._git(root, "cat-file", "-t", rev) is None:
            return None
        found = {}
        for p in paths:
            done = _git_run(root, ["cat-file", "--filters", f"{rev}:{p}"], binary=True)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py::test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.46s

### Call 110

Command:
    grep -rn "_hashes_at(" plugins/factory/scripts/ scripts/ | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1292:        opened, at_fork = _hashes_at(root, ask["base"], paths), _hashes_at(root, fork, paths)
    plugins/factory/scripts/landing.py:1293:        was = at_fork if held == fork else _hashes_at(root, held, paths)
    plugins/factory/scripts/landing.py:1332:    held = _hashes_at(root, commit, sorted(paths))

### Call 111

Command:
    uv run --group dev pytest -q tests/test_modules.py -n 4 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: only train.py calls these; they should move: ['frontmatter_ids']
    E       assert not ['frontmatter_ids']
    1 failed, 240 passed in 4.95s

### Call 112

Command:
    grep -rn "frontmatter_ids" plugins/factory/scripts/ scripts/ tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:13930:def frontmatter_ids(text: str, key: str) -> list[str]:
    plugins/factory/scripts/train.py:4672:        ids = [*factory.frontmatter_ids(text, "idea"), *factory.frontmatter_ids(text, "fixes")]
    tests/test_land_base.py:843:    assert factory.frontmatter_ids("---\nidea: Reopen drafts\n---\n", "idea") == []
    tests/test_land_base.py:845:    assert factory.frontmatter_ids(text, "fixes") == ["2026-11-17-7"]
    tests/test_land_base.py:846:    assert factory.frontmatter_ids(text, "idea") == ["2026-11-17-6"]

### Call 113

Command:
    sed -n 13922,13950p plugins/factory/scripts/factory.py; sed -n 4660,4680p plugins/factory/scripts/train.py; sed -n 835,848p tests/test_land_base.py; grep -n "frontmatter_ids\|\"train\"" tests/test_modules.py | head
Exit: 0
Stages: 0 0
Output:
        landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
        assert "2026-11-17-5" not in landed and "docs/" not in landed, landed
        assert "## [2026-11-17-8] [nit] A nit no change names\n\nPaths: README.md" in landed


    def test_a_resolution_drops_entries_by_id_alone(tmp_path) -> None:
        """109 R13: an `idea:` naming its seed by title is skipped, never matched; a fenced example of
        an id is never an entry."""
        assert factory.frontmatter_ids("---\nidea: Reopen drafts\n---\n", "idea") == []
        text = "---\nfixes: [2026-11-17-7, Some bug]\nidea: 2026-11-17-6\n---\n"
        assert factory.frontmatter_ids(text, "fixes") == ["2026-11-17-7"]
        assert factory.frontmatter_ids(text, "idea") == ["2026-11-17-6"]
        (tmp_path / ".sdlc" / "work").mkdir(parents=True)
        register = tmp_path / ".sdlc" / "work" / "inbox.md"
    477:    "train": TRAIN_PY,
    490:    "train": TRAIN_NAMES,
    705:        pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
    1096:        pytest.param(TRAIN_PY, "train", TRAIN_NAMES, id="train"),
    1223:        for name in ("train", "patch_round"):
    1672:        pytest.param(TRAIN_PY, "factory", id="train"),

### Call 114

Command:
    grep -rn "ENTRY_ID_RE" plugins/factory/scripts/ tests/*.py | head; grep -n "^TRAIN_NAMES" -A12 tests/test_modules.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:13315:    if ENTRY_ID_RE.match(args.id):
    plugins/factory/scripts/factory.py:13927:ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")
    plugins/factory/scripts/factory.py:13937:    return [v for v in found if ENTRY_ID_RE.match(v)]
    plugins/factory/scripts/factory.py:15156:        elif not ENTRY_ID_RE.match(word):
    plugins/factory/scripts/factory.py:16270:    if not ENTRY_ID_RE.match(seed):
    plugins/factory/scripts/factory.py:16651:    if not ENTRY_ID_RE.match(seed):
    plugins/factory/scripts/factory.py:17680:    about = isinstance(ident, str) and bool(ident) and not ENTRY_ID_RE.match(ident)
    246:TRAIN_NAMES = {
    247-    "cmd_train",
    248-    # 596: the marshal's prompt, which `agent --task marshal` sends.
    249-    "marshal_prompt",
    250-    "_train_fail",
    251-    "_train_took_part",
    252-    "_train_begin",
    253-    "_train_reading",
    254-    "_train_command",
    255-    "_train_waits",
    256-    "train_gating",
    257-    "_train_gate",
    258-    "_train_eject",

### Call 115

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    fn='''def frontmatter_ids(text: str, key: str) -> list[str]:
        """The register ids an intent's `key:` names (`idea: 2026-11-17-6`, `fixes: [a, b]`), read as
        text: a value naming its seed by title is skipped, never matched."""
        value = run_records.frontmatter(text).get(key, "").strip()
        if value.startswith("[") and value.endswith("]"):
            value = value[1:-1]
        found = [v.strip().strip("'\\"") for v in value.split(",")]
        return [v for v in found if ENTRY_ID_RE.match(v)]


    '''
    assert s.count(fn)==1, "fn"
    s=s.replace(fn,'')
    open(p,'w').write(s)

    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''        ids = [*factory.frontmatter_ids(text, "idea"), *factory.frontmatter_ids(text, "fixes")]'''
    new='''        ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]'''
    assert s.count(old)==1
    s=s.replace(old,new)
    anchor='''def drop_entries(root: Path, ids: list[str]) -> list[str]:'''
    assert s.count(anchor)==1
    newfn=fn.replace("run_records.frontmatter","factory.run_records.frontmatter").replace("ENTRY_ID_RE.match","factory.ENTRY_ID_RE.match")
    s=s.replace(anchor,newfn+anchor)
    open(p,'w').write(s)

    p='tests/test_land_base.py'
    s=open(p).read()
    s=s.replace("factory.frontmatter_ids(","factory.train.frontmatter_ids(")
    open(p,'w').write(s)

    p='tests/test_modules.py'
    s=open(p).read()
    old='''TRAIN_NAMES = {
        "cmd_train",
    '''
    new='''TRAIN_NAMES = {
        "cmd_train",
        # 780: what a resolution drops from the register, read once the builder's resolve was gone.
        "frontmatter_ids",
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 105,122p plugins/factory/scripts/train.py; uv run --group dev pytest -q tests/test_modules.py tests/test_land_base.py::test_a_resolution_drops_entries_by_id_alone -n 4 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
    def frontmatter_ids(text: str, key: str) -> list[str]:
        """The register ids an intent's `key:` names (`idea: 2026-11-17-6`, `fixes: [a, b]`), read as
        text: a value naming its seed by title is skipped, never matched."""
        value = factory.run_records.frontmatter(text).get(key, "").strip()
        if value.startswith("[") and value.endswith("]"):
            value = value[1:-1]
        found = [v.strip().strip("'\"") for v in value.split(",")]
        return [v for v in found if factory.ENTRY_ID_RE.match(v)]


    def drop_entries(root: Path, ids: list[str]) -> list[str]:
        """Delete each entry `ids` names, by id alone, from the checkout's register, its heading up to
        the next heading outside a fence, every other line left byte for byte. The ids it deleted, in
        the register's order."""
        register = root / factory.INBOX
        if not register.is_file():
    242 passed in 5.42s

### Call 116

Command:
    echo "cpus=${SDLC_CPUS:-unset}"; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_land*.py tests/test_train*.py tests/test_patch*.py tests/test_direct_landing.py tests/test_register_lands.py tests/test_autopilot.py 2>&1 | tail -12
Exit: 0
Output:
    cpus=1
    Command did not complete within its 900s timeout and was moved to the background (ID: b0wzzzsv8). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-i

### Call 117

Command:
    git grep -n "changed since its last review" -- docs/ README.md plugins/factory/README.md plugins/factory/skills | head; git grep -n "PATCH_STRAYS\|patch round didn't write" -- docs plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 118

Command:
    git grep -n -i "unreviewed. signal\|\`unreviewed\`" -- docs/ plugins/factory/README.md plugins/factory/skills | head; grep -n "patch\b.*prints\|patch.*\`round\`\|factory.py patch" plugins/factory/skills/build/patch-round.md | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:3310:before the line is in `missing_because` as `depth not recorded`, never light. `unreviewed`: over
    plugins/factory/README.md:1145:its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    29:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
    35:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
    48:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record

### Call 119

Command:
    sed -n 20,40p plugins/factory/skills/build/patch-round.md
Exit: 0
Output:
    builds nothing. After a
    yes with words, write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
    first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
    `<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave it out. The
    words never go on the command line, only their id. Then open the round (skip this when
    `patch.running` says one is open):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
    ```

    On a refusal, show it and stop. Then take the round's steps, each named by its reading's `next`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
    ```

    - `build`: `agent <NNN> --task patch`, in the background.
    - `gate`: `gate <NNN> --patch`, in the background.
    - `fix`: `agent <NNN> --task patch-fix`, in the background.

### Call 120

Command:
    for i in $(seq 58); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/b0wzzzsv8.output && break; sleep 10; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/b0wzzzsv8.output
Exit: 0
Output:
    cpus=1

    [killed]

### Call 121

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_land_base.py tests/test_land.py tests/test_land_pr.py tests/test_train_gate.py tests/test_train_resolve.py tests/test_factory_agent.py tests/test_prompts.py tests/test_modules.py tests/test_patch_round.py 2>&1 | tail -15
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bxy6jqy1p. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tas

### Call 122

Command:
    for i in $(seq 58); do grep -qE "[0-9]+ (passed|failed)" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/bxy6jqy1p.output && break; sleep 10; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/bxy6jqy1p.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 123

Command:
    for i in $(seq 58); do grep -qE "[0-9]+ (passed|failed)" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/bxy6jqy1p.output && break; sleep 10; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/bxy6jqy1p.output
Exit: 0
Output:
            if by == "person":
                ask_first(factory, root, capsys, names)
            code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    >       assert code == 0 and out["state"] == "begun", out
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AssertionError: {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}

    tests/train_helpers.py:187: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_landings_record_never_takes_in_a_path_outside_its_folder
    FAILED tests/test_land_base.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    3 failed, 983 passed in 748.04s (0:12:28)

    [exited with code 0]

### Call 124

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-780-a-landing-names-every-edit-it-finds/71047ada-e38f-44f3-8547-31ce3aebf59c/tasks/bxy6jqy1p.output; grep -nE "^E  |^_____|Error" $F | head -40
Exit: 0
Stages: 0 0
Output:
    8:E       AssertionError: {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}
    10:tests/train_helpers.py:187: AssertionError

### Call 125

Command:
    uv run --group dev pytest -q tests/test_land_base.py::test_a_landings_record_never_takes_in_a_path_outside_its_folder tests/test_land_base.py::test_a_put_back_changes_unreviewed_patch_is_a_signal 2>&1 | grep -E "^E |^tests.*Error|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '001-strayed', 'worktree': '<tmp>/pytest-of-<user>/pytest-7052/test_a_landings_record_never_t0/host/.claude/worktr
    E       assert 'commit' == 'stack'
    E
    E         - stack
    E         + commit
    tests/test_land_base.py:602: AssertionError
    E       AssertionError: a round that won't read asks
    E       assert ['no snapshot...s won't read"] == ['no snapshot... last review']
    E
    E         Left contains one more item: "uncommitted outside its folder, made by none of its patch rounds: unread, as git or a patch round's records won't read"
    E         Use -v to get more diff
    tests/test_land_base.py:2097: AssertionError
    2 failed in 7.59s

### Call 126

Command:
    sed -n 570,625p tests/test_land_base.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 1 and "stray.txt" in out["refusals"][0], out
        assert _git(tree, "rev-parse", "HEAD") == head and tree.exists(), "nothing amended or closed"
        assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "eject", "a failure of its own"


    @needs_uv
    def test_a_landing_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:
        """405: the base ignores `gen/` by a line it added after the change branched. A file there,
        untracked in the change's worktree, neither refuses nor is staged by `land`, nor refuses the
        train's `stack`, and stays where it is; a file the base doesn't ignore refuses each as before,
        and a tracked file under `gen/` is still a tracked edit."""
        root = _repo(tmp_path)
        (root / "gen").mkdir()
        (root / "gen" / "kept.txt").write_text("tracked\n", encoding="utf-8")
        _git(root, "add", "gen/kept.txt")
        _git(root, "commit", "-q", "-m", "a tracked file under gen/")
        tree = _ready(root, "ignored", "ignored's one")
        folder = _folder(tree)
        with (root / ".gitignore").open("a", encoding="utf-8", newline="\n") as f:

### Call 127

Command:
    grep -n 'done("stack"' plugins/factory/scripts/train.py | head -3; grep -n 'onto = \|onto=' plugins/factory/scripts/train.py | head -8
Exit: 0
Stages: 0 0
Output:
    1503:                return done("stack", name, onto=onto)
    289:    onto = train_onto(state, name)
    1496:        onto = train_onto(state, name)
    1503:                return done("stack", name, onto=onto)

### Call 128

Command:
    sed -n 267,276p plugins/factory/scripts/train.py
Exit: 0
Output:
            return
        path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n")


    def train_live(state: dict) -> list[str]:
        """The changes still in the train, in its order: neither ejected nor landed."""
        member_state = factory.run_records.member_state
        return [n for n in state["order"] if member_state(state, n) == "live"]

### Call 129

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    """R2: anything uncommitted outside the change's folder is not the landing's record. The
        train's stack and `land --close` each refuse, naming it, and amend nothing."""'''
    new='''    """R2: anything uncommitted outside the change's folder is not the landing's record. The
        train's first step for the change, already committed, is its commit, which `land` refuses
        naming it (780); the stack and `land --close` each refuse it too, and amend nothing."""'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    _train(root, capsys, [tree])
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert reading["next"] == "stack", reading
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
        assert code == 1 and "stray.txt" in out["refusals"][0], out'''
    new='''    _train(root, capsys, [tree])
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert reading["next"] == "commit", reading
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "stray.txt" in out["refusals"][0], out
        onto = factory.train.train_onto(factory.read_train(root), tree.name)
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=onto)
        assert code == 1 and "stray.txt" in out["refusals"][0], out'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 2080,2100p tests/test_land_base.py
Exit: 0
Output:
            factory.patch_path(folder, k, "ask").write_text(ask, encoding="utf-8", newline="\n")
            (tree / "patched.txt").write_text(text, encoding="utf-8", newline="\n")
            (tree / "out").mkdir(exist_ok=True)
            (tree / "out" / "gate.log").write_text(text, encoding="utf-8")
            ended = {"round": k, "next": "done", "review": {"due": reviewed}}
            assert factory.patch_round._record_patch_end(tree, folder, ended) is None

        def unreviewed() -> list[str]:
            entry = _run(capsys, factory.landing.cmd_land_check, root, [])[1]["batch"][0]
            kinds = zip(entry["signals"], entry["signal_kinds"], strict=True)
            return [s for s, kind in kinds if kind == "unreviewed"]

        assert unreviewed() == [], "landed, no patch round"
        patched(1, "said more\n", reviewed=False)
        assert unreviewed() == ["changed since its last review: patched.txt"]
        ask = factory.patch_path(folder, 1, "ask")
        kept = ask.read_text(encoding="utf-8")
        garbled = kept + "not a line it holds\n"
        factory._vouch(tree, folder, ask, garbled)
        ask.write_text(garbled, encoding="utf-8", newline="\n")

### Call 130

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    # An edit on a put-back change no patch round made (780), which the landing refuses.
        unmade = unmade_edits(worktree, folder)
        if unmade is None:
            add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")'''
    new='''    # An edit on a put-back change no patch round made (780), which the landing refuses; one
        # that won't read is said only where `no snapshot` doesn't already ask for the same reason.
        unmade = unmade_edits(worktree, folder)
        if unmade is None and unreviewed is not None:
            add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "def test_a_put_back_change_takes_its_patch_into_its_landing_commit" tests/test_train_gate.py
Exit: 0
Output:
    820:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(

### Call 131

Command:
    sed -n 815,900p tests/test_train_gate.py
Exit: 0
Output:
    @needs_uv
    def test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """480 R3: change bb (002), at `stage: test` with a patch round that ended `done` before any
        landing commit, is landed by one `train --run` that ends `done`: its one `land` takes the round
        in, so the next reading sets its `pre` and stacks it on aa past the base's move, never naming
        `commit` for it twice in a row; the round's edit reaches the base branch."""
        root = _repo(tmp_path, check="true")
        _ready(root, "aa", {"aa.txt": "aa\n"})
        bb = _ready(root, "bb", {"bb.txt": "bb\n"})
        folder, num = _folder(bb), bb.name.split("-")[0]
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, patch): say more\n", encoding="utf-8"
        )
        monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
        with _as_person():
            code, out = _run(capsys, factory.patch_round.cmd_patch, bb, num, "R1")
            assert code == 0, out
        (bb / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")

### Call 132

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_land_base.py::test_a_landings_record_never_takes_in_a_path_outside_its_folder tests/test_land_base.py::test_a_put_back_changes_unreviewed_patch_is_a_signal 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ["001-strayed isn't committed yet: run land first"]}
    E       assert (1 == 1 and 'stray.txt' in "001-strayed isn't committed yet: run land first")
    1 failed, 2 passed in 12.33s

### Call 133

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    train's first step for the change, already committed, is its commit, which `land` refuses
        naming it (780); the stack and `land --close` each refuse it too, and amend nothing."""'''
    new='''    train's first step for the change, already committed, is its commit, which `land` refuses
        naming it before anything stacks (780); `land --close` refuses it too, and amends nothing."""'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    onto = factory.train.train_onto(factory.read_train(root), tree.name)
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=onto)
        assert code == 1 and "stray.txt" in out["refusals"][0], out
    '''
    assert s.count(old)==1
    s=s.replace(old,'')
    open(p,'w').write(s)
    EOF
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_land_base.py::test_a_landings_record_never_takes_in_a_path_outside_its_folder 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: a failure of its own
    E       assert 'commit' == 'eject'
    E
    E         - eject
    E         + commit
    1 failed in 1.06s

### Call 134

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "eject", "a failure of its own"
    '''
    new='''    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "commit", (
            "named again, so the same yes goes on once the file is gone"
        )
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py::test_a_landings_record_never_takes_in_a_path_outside_its_folder tests/test_land_base.py::test_a_put_back_changes_unreviewed_patch_is_a_signal 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed in 6.08s

### Call 135

Command:
    uv run --group dev pytest -q "tests/test_land_base.py::test_a_put_back_change_names_an_edit_no_patch_round_made" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert 'uncommitted outside its folder, made by none of its patch rounds: README.md: remove each before the yes' in []
    tests/test_land_base.py:2183: AssertionError
    E       assert 'uncommitted outside its folder, made by none of its patch rounds: README.md: remove each before the yes' in []
    tests/test_land_base.py:2183: AssertionError
    2 failed in 2.29s

### Call 136

Command:
    uv run --group dev pytest -q "tests/test_land_base.py::test_a_put_back_change_names_an_edit_no_patch_round_made" "tests/test_land_base.py::test_a_train_s_first_step_refuses_an_edit_no_round_made" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert 'M .sdlc/work...? patched.txt' == 'M  README.md...? patched.txt'
    tests/test_land_base.py:2189: AssertionError
    E       assert 'M .sdlc/work...? patched.txt' == 'M README.md\...? patched.txt'
    tests/test_land_base.py:2189: AssertionError
    E       assert (0, []) == (1, ['uncommi...the landing'])
    tests/test_land_base.py:2212: AssertionError
    3 failed in 3.84s

### Call 137

Command:
    uv run --group dev pytest -q "tests/test_land_base.py::test_a_train_s_amend_refuses_an_edit_no_round_made" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert None == 'uncommitted outside its folder, made by none of its patch rounds: README.md: remove each, then rerun the landing'
    tests/test_land_base.py:2233: AssertionError
    1 failed in 0.83s

### Call 138

Command:
    uv run --group dev pytest -q "tests/test_land_base.py::test_a_train_s_first_step_refuses_an_edit_no_round_made" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('close', '001-first') == ('commit', '001-first')
    tests/test_land_base.py:2209: AssertionError
    1 failed in 0.89s

### Call 139

Command:
    uv run --group dev pytest -q "tests/test_land_base.py::test_a_patch_round_opening_names_an_edit_no_round_made" 2>&1 | grep -E "^E  .*|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'unmade'
    tests/test_land_base.py:2251: KeyError
    1 failed in 0.76s

### Call 140

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    assert out["unmade"] == ["README.md"], out'''
    assert s.count(old)==1
    s=s.replace(old,'''    assert out.get("unmade") == ["README.md"], out''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q "tests/test_land_base.py::test_a_patch_round_opening_names_an_edit_no_round_made" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert None == ['README.md']
    tests/test_land_base.py:2251: AssertionError
    1 failed in 0.79s

### Call 141

Command:
    grep -n "if mine.get(\"fixes_unknown\") and not closed.get(\"fixes_unknown\"):" plugins/factory/scripts/landing.py
Exit: 0
Output:
    4422:            if mine.get("fixes_unknown") and not closed.get("fixes_unknown"):

### Call 142

Command:
    uv run --group dev pytest -q tests/test_land_pr.py::test_a_bug_close_couldn_t_read_is_named_proposed_and_finished 2>&1 | grep -E "^E  .*|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'fixes_unknown'
    tests/test_land_pr.py:715: KeyError
    1 failed in 3.23s

### Call 143

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    n=s.count('''    assert out["fixes_unknown"] == unknown, out''')
    assert n==2,n
    s=s.replace('''    assert out["fixes_unknown"] == unknown, out''','''    assert out.get("fixes_unknown") == unknown, out''')
    open(p,'w').write(s)
    p='tests/test_train_gate.py'
    s=open(p).read()
    a='''    assert out["fixes_unknown"] == [{"change": "002-bb", **unknown}], out'''
    assert s.count(a)==2
    s=s.replace(a,'''    assert out.get("fixes_unknown") == [{"change": "002-bb", **unknown}], out''')
    a='''    assert code == 0 and out["fixes_unknown"] == [], out'''
    assert s.count(a)==1
    s=s.replace(a,'''    assert code == 0 and out.get("fixes_unknown") == [], out''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py::test_a_bug_close_couldn_t_read_is_named_proposed_and_finished 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert None == {'ids': ['2026-12-31-9'], 'why': 'GitHub holds no entry for it'}
    tests/test_land_pr.py:715: AssertionError
    1 failed in 3.05s

### Call 144

Command:
    uv run --group dev pytest -q tests/test_land_pr.py::test_a_bug_close_couldn_t_read_is_named_proposed_and_finished 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert None == {'ids': ['2026-12-31-9'], 'why': 'GitHub holds no entry for it'}
    tests/test_land_pr.py:708: AssertionError
    1 failed in 2.38s

### Call 145

Command:
    uv run --group dev pytest -q tests/test_train_gate.py::test_the_loop_names_each_bug_its_closes_couldn_t_read 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == [{'change': '...ntry for it'}]
    tests/test_train_gate.py:2079: AssertionError
    1 failed in 0.25s

### Call 146

Command:
    sed -i.bak 's/^    at = factory.landing._hashes_at(tree, factory.worktree_tree(tree), \["README.md"\])$/    at = None/' /dev/null 2>/dev/null; uv run --group dev pytest -q tests/test_land_base.py::test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings 2>&1 | grep -E "^E  .*|^tests.*Error|passed|failed" | head -4; uv run --group dev python - <<'EOF'
    import sys, subprocess
    print("probe")
    EOF
Exit: 0
Output:
    E       AssertionError: one form on both sides
    E       assert {'README.md':...682fa05bdbf3'} == {'README.md':...ca3483bf6cb9'}
    E
    E         Differing items:
    probe

### Call 147

Command:
    uv run --group dev pytest -q tests/test_land_base.py::test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the reviewed round's own
    E       assert ['README.md'] == []
    E

### Call 148

Command:
    git status --short; ls plugins/factory/scripts/*.bak 2>/dev/null; git diff --stat | tail -3
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     D tests/prompts/resolve-inbox.txt
     D tests/prompts/resolve.txt
     M tests/test_factory_agent.py
     M tests/test_land.py
     M tests/test_land_base.py
     M tests/test_land_pr.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_train_gate.py
     M tests/test_train_resolve.py
    ?? .sdlc/work/
    (eval):1: no matches found: plugins/factory/scripts/*.bak
     tests/test_train_gate.py                    |  34 +++++++
     tests/test_train_resolve.py                 |  12 ++-
     19 files changed, 374 insertions(+), 128 deletions(-)

### Call 149

Command:
    git diff -U0 | grep -nE "^\+.*(False and|and False)" ; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -2; uv run --group dev pytest -q -n 2 tests/test_land_base.py -k "unmade or no_round_made or no_patch_round_made or line_endings or outside_its_folder or unreviewed_patch_is_a_signal or drops_entries" tests/test_land_pr.py::test_a_bug_close_couldn_t_read_is_named_proposed_and_finished tests/test_train_gate.py -k "bug or unmade or no_round_made or no_patch_round_made or line_endings or outside_its_folder or unreviewed_patch or drops_entries" tests/test_factory_agent.py::test_the_builder_s_resolve_task_is_gone 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    4299 |     the state keeps for the run that finishes the change. `proposing` is set before close runs, so a rerun after
         |                                                                                                     ^^^^^^^^^^^^
    4300 |     a kill resumes close's own proposal and never writes in the worktree again (R16): a `stale`
    4301 |     one only when `--check` says `unfinished`, close's own push or text left undone, and any other
         |

    E501 Line too long (102 > 100)
        --> tests/test_train_gate.py:2084:101
         |
    2083 |     ran = _answers(monkeypatch, [{"out": {"state": "proposed", "fixes_unknown": unknown}},
    2084 |                                  {"out": {"state": "merged", "fixes_unknown": unknown}}])  # fmt: skip
         |                                                                                                     ^^
    2085 |     readings = iter([_step("close"), _step("wait"), {"next": "done"}])
    2086 |     monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
         |

    Found 3 errors.

    ..............                                                           [100%]
    14 passed in 9.32s

### Call 150

Command:
    sed -n 10183,10186p plugins/factory/scripts/factory.py; sed -n 4294,4304p plugins/factory/scripts/landing.py
Exit: 0
Output:
    }  # fmt: skip
    # The landing's tasks: the resolver resolving a train's conflicts, the review of the change as it now stands on the base branch, and the mend and the
    # reask of a landing reply `land-verdicts` names, and the marshal ruling on a train's step (596).
    # Never steps of the build's loop, so `verdicts` names none.
        """Propose the change through `sdlc.py close` (R6): `close --check` read first, a close that
        goes the local way followed (R17), a refusal, a fold or another deploy or cleanup than the yes
        named stopped before anything is proposed (R7), then `close` with `--approved` only as
        `_approved()` allows, and `proposed` recorded in the train's state alone, with how many
        commits of its own it proposed (R13), and close's `fixes_unknown` (780), which it prints and
        the state keeps for the run that finishes the change. `proposing` is set before close runs, so a rerun after
        a kill resumes close's own proposal and never writes in the worktree again (R16): a `stale`
        one only when `--check` says `unfinished`, close's own push or text left undone, and any other
        stale stops for `/sdlc:close NNN` (588). A change put back on a red check (`reproposes`, 708
        R9) is proposed again only by close's own refresh of its stale proposal, the same pull
        request: never recorded `proposed` from the stale reading."""

### Call 151

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''# The landing's tasks: the resolver resolving a train's conflicts, the review of the change as it now stands on the base branch, and the mend and the
    # reask of a landing reply `land-verdicts` names, and the marshal ruling on a train's step (596).'''
    new='''# The landing's tasks: the resolver resolving a train's conflicts, the review of the change as it
    # now stands on the base branch, and the mend and the reask of a landing reply `land-verdicts`
    # names, and the marshal ruling on a train's step (596).'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    commits of its own it proposed (R13), and close's `fixes_unknown` (780), which it prints and
        the state keeps for the run that finishes the change. `proposing` is set before close runs, so a rerun after
        a kill resumes close's own proposal and never writes in the worktree again (R16): a `stale`
        one only when'''
    new='''    commits of its own it proposed (R13), and close's `fixes_unknown` (780), which it prints and
        the state keeps for the run that finishes the change. `proposing` is set before close runs, so
        a rerun after a kill resumes close's own proposal and never writes in the worktree again
        (R16): a `stale` one only when'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    p='tests/test_train_gate.py'
    s=open(p).read()
    old='''    ran = _answers(monkeypatch, [{"out": {"state": "proposed", "fixes_unknown": unknown}},
                                     {"out": {"state": "merged", "fixes_unknown": unknown}}])  # fmt: skip'''
    new='''    proposed, merged = ({"out": {"state": s, "fixes_unknown": unknown}} for s in ("proposed", "merged"))
        ran = _answers(monkeypatch, [proposed, merged])'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -3
Exit: 1
Stages: 1
Output:
    4299 |     the state keeps for the run that finishes the change. `proposing` is set before close runs, so
    4300 |     a rerun after a kill resumes close's own proposal and never writes in the worktree again
    4301 |     (R16): a `stale` one only when `--check` says `unfinished`, close's own push or text left undone, and any other
         |                                                                                                     ^^^^^^^^^^^^^^^
    4302 |     stale stops for `/sdlc:close NNN` (588). A change put back on a red check (`reproposes`, 708
    4303 |     R9) is proposed again only by close's own refresh of its stale proposal, the same pull
         |

    E501 Line too long (104 > 100)
        --> tests/test_train_gate.py:2083:101
         |
    2081 |     assert code == 0 and out.get("fixes_unknown") == [], out
    2082 |
    2083 |     proposed, merged = ({"out": {"state": s, "fixes_unknown": unknown}} for s in ("proposed", "merged"))
         |                                                                                                     ^^^^
    2084 |     ran = _answers(monkeypatch, [proposed, merged])
    2085 |     readings = iter([_step("close"), _step("wait"), {"next": "done"}])
         |

    Found 2 errors.

### Call 152

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    (R16): a `stale` one only when `--check` says `unfinished`, close's own push or text left undone, and any other
        stale stops for `/sdlc:close NNN` (588).'''
    new='''    (R16): a `stale` one only when `--check` says `unfinished`, close's own push or text left
        undone, and any other stale stops for `/sdlc:close NNN` (588).'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    p='tests/test_train_gate.py'
    s=open(p).read()
    old='''    proposed, merged = ({"out": {"state": s, "fixes_unknown": unknown}} for s in ("proposed", "merged"))
        ran = _answers(monkeypatch, [proposed, merged])'''
    new='''    ran = _answers(monkeypatch, [{"out": {"state": s, "fixes_unknown": unknown}}
                                     for s in ("proposed", "merged")])  # fmt: skip'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -3
Exit: 1
Stages: 1
Output:
    E501 Line too long (118 > 100)
        --> plugins/factory/scripts/landing.py:4302:101
         |
    4300 |     a rerun after a kill resumes close's own proposal and never writes in the worktree again
    4301 |     (R16): a `stale` one only when `--check` says `unfinished`, close's own push or text left
    4302 |     undone, and any other stale stops for `/sdlc:close NNN` (588). A change put back on a red check (`reproposes`, 708
         |                                                                                                     ^^^^^^^^^^^^^^^^^^
    4303 |     R9) is proposed again only by close's own refresh of its stale proposal, the same pull
    4304 |     request: never recorded `proposed` from the stale reading."""
         |

    Found 1 error.

### Call 153

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    undone, and any other stale stops for `/sdlc:close NNN` (588). A change put back on a red check (`reproposes`, 708
        R9) is proposed again only by close's own refresh of its stale proposal, the same pull
        request: never recorded `proposed` from the stale reading."""'''
    new='''    undone, and any other stale stops for `/sdlc:close NNN` (588). A change put back on a red
        check (`reproposes`, 708 R9) is proposed again only by close's own refresh of its stale
        proposal, the same pull request: never recorded `proposed` from the stale reading."""'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    552 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 154

Command:
    git grep -n -E "train-resolve.{0,40}land-review|land-mend.{0,30}land-checks|resolve.{0,5}train-resolve" -- docs README.md plugins/factory/README.md docs/CONTRIBUTING.md plugins/factory/skills plugins/factory/agents | head; git grep -n "frontmatter_ids" -- docs plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 155

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 780 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 2.766 tests/test_intake.py
    remote-gate-time 31.949 tests/test_land_checks.py
    remote-gate-time 30.532 tests/test_land_question.py
    remote-gate-time 56.669 tests/test_machine.py
    remote-gate-time 0.899 tests/test_nothing_local.py
    remote-gate-time 5.478 tests/test_registry.py
    remote-gate-time 1.063 tests/test_short_questions.py
    remote-gate-time 0.376 tests/test_spawn_git.py
    remote-gate-time 1.202 tests/test_suite_cost.py
    remote-gate-time 12.873 tests/test_train_lifecycle.py
    remote-gate-time 77.228 tests/test_train_patch.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: landing.unmade_edits reads the state: list it
    FAILED tests/test_train_patch.py::test_each_loop_stops_the_train - AssertionError: {'change': '002-bb', 'state': 'refused', 'refusals': ['uncommitted outside its folder, made by none of its patch rounds: bb.txt: remove each, then rerun the
    FAILED tests/test_train_patch.py::test_an_eject_carries_a_stopped_round_s_edits - AssertionError: {'change': '002-bb', 'state': 'refused', 'refusals': ['uncommitted outside its folder, made by none of its patch rounds: bb.txt: remove each,
    FAILED tests/test_train_patch.py::test_an_eject_never_commits_a_renamed_path_s_deletion - AssertionError: {'change': '002-bb', 'state': 'refused', 'refusals': ['uncommitted outside its folder, made by none of its patch rounds: bb.txt, moved
    FAILED tests/test_train_patch.py::test_left_edits_that_cannot_apply_refuse_naming_them - AssertionError: {'change': '002-bb', 'state': 'refused', 'refusals': ['uncommitted outside its folder, made by none of its patch rounds: README.md: rem
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 52886460881
    780-a-landing-names-every-edit-it-finds: the remote gate warns: the gate mirror's Actions budget runs out in about 0.8 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there

### Call 156

Command:
    grep -n "def test_an_eject_carries_a_stopped_round_s_edits" -A60 tests/test_train_patch.py | head -80
Exit: 0
Stages: 0 0
Output:
    761-    bb = trees[1]
    762-    _begin(root, capsys, "person")
    763-    readings = drive_train(
    764-        factory, root, capsys, builder=_renaming_halfway, until=lambda r: r["next"] == "eject"
    765-    )
    766-    assert readings[-1]["change"] == bb.name, readings[-1]
    767-    pre = _pre_of(root, bb.name)
    768-    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    769-    assert (code, out["state"]) == (0, "ejected"), out
    770-    kept = out["undo"].split()[-1]
    771-    assert "bb.txt" in _git(bb, "ls-tree", "--name-only", kept).splitlines(), "never committed"
    772-    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    773-    assert not (bb / "bb.txt").exists(), "the rename's deletion kept in the worktree"
    774-    assert (bb / "moved.txt").read_text(encoding="utf-8") == "bb\n"
    775-    status = sorted(_git(bb, "status", "--porcelain", "--untracked-files=all").splitlines())
    776-    assert [s.strip() for s in status] == ["?? moved.txt", "D bb.txt"], status
    777-    assert out["edits"]["paths"] == ["bb.txt", "moved.txt"], out
    778-
    779-
    780-def _fixing_then_more(tree: Path, folder: Path, k: int, reading: dict) -> str:

### Call 157

Command:
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -B5 -A40 tests/test_stage_lifecycle.py | head -80
Exit: 0
Stages: 0 0
Output:
    954-@pytest.mark.portable
    955-def test_a_function_names_the_stages_its_entry_says() -> None:
    956-    """R17: the stages each function's source names are its entry's, each entry says what it
    957-    makes of every declared stage, and a function that passes the stage on names none. The reading
    958-    is shown on a sample, through a name given the stage and a collection named."""
    959-    sample = (
    960-        "def direct(rec):\n    return rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'\n"
    961-        "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
    962-    )
    963-    shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
    964-    found = {n: _named("board", fn, shared) for n, fn in
    965-             lifecycles.functions("board", sample).items()}  # fmt: skip
    966-    assert found == {"board.direct": ("test", "ship"), "board.through": (
    967-        "plan", "shipped", "dropped")}  # fmt: skip
    968-    functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
    969-    for (says, leaves), group in NAMES.items():
    970-        if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
    971-            wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
    972-        entries = dict.fromkeys(group.split(), tuple(says.split()))
    973-        for name, named in entries.items():

### Call 158

Command:
    grep -n "landing._unreviewed_at_test\|landing.accept_due\|_unreviewed_at_test" tests/test_stage_lifecycle.py | head; grep -n "^NAMES" -A6 tests/test_stage_lifecycle.py
Exit: 0
Output:
    826:        "factory._before_commit factory.cmd_ask landing.accept_due sdlc.cmd_gate "
    830:        "landing._land_step landing._unreviewed_at_test"
    807:NAMES = {
    808-    ("dropped", "plan spike design build test ship shipped"): (
    809-        "land_change._close_pr closing._close_steps land_change._landed_drop closing._machine_line "
    810-        "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "
    811-        "factory._open_names holding.dep_states holding.waits_on landing.released_by "
    812-        "machine_pool.gate_dependents retro._intent_follow sdlc._change_record "
    813-        "sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims sdlc._reached_before "

### Call 159

Command:
    sed -n 807,860p tests/test_stage_lifecycle.py
Exit: 0
Output:
        "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
        "sdlc._by_state": "gives a record with no column yet to `column()`",
        "sdlc._change_lines": "prints it on the change's line in `status`",
        "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
        "sdlc.cmd_preflight": "puts it in the report ship reads",
        "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
        "factory._land_task": "git's index stage in a conflict, never a change's",
        "factory.set_stage": "writes the line, for `cmd_stage()` and `cmd_restart()`, which refuse",
        "holding._change_trees": "gives each open change's to `dep_states()` and `waits_on()`",
        "retro._host_safe": "keeps the stage names of a host's figures that are in the plugin's words",
        "retro.retro": "puts each open change's in the report",
        "run_records.in_train": "gives it to `landing()`",
        "trial._stage_of": "reads the `stage:` line for `records()` to give `_change_record()`",
    }


    def _constants(node: ast.AST) -> set[str]:
        return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant)

### Call 160

Command:
    python3 - <<'EOF'
    p='tests/test_stage_lifecycle.py'
    s=open(p).read()
    old='''        "board.state factory._commit_failed run_records.landed_tip sdlc._shipped"'''
    new='''        "board.state factory._commit_failed landing.unmade_edits run_records.landed_tip "
            "sdlc._shipped"'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    if why := unmade_refusal(root, folder):
            return why
        asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in factory.patch_round.patch_unamended(root, folder):'''
    new='''    rounds = factory.patch_round.patch_unamended(root, folder)
        # A round that ended `stop` amends nothing, and its left edits stay where they are (634).
        if rounds and (why := unmade_refusal(root, folder)):
            return why
        asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in rounds:'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    paragraph, its trailers, once. Refused, naming them, before anything is staged, while an edit
        outside the folder, staged or not, is one no done round made (`unmade_refusal()`, 780), since
        the amend commits whatever is staged; and while'''
    new='''    paragraph, its trailers, once. With a round to amend, refused, naming them, before anything is
        staged, while an edit outside the folder, staged or not, is one no done round made
        (`unmade_refusal()`, 780), since the amend commits whatever is staged; and while'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_stage_lifecycle.py tests/test_train_patch.py::test_each_loop_stops_the_train tests/test_train_patch.py::test_an_eject_carries_a_stopped_round_s_edits tests/test_train_patch.py::test_an_eject_never_commits_a_renamed_path_s_deletion tests/test_train_patch.py::test_left_edits_that_cannot_apply_refuse_naming_them tests/test_land_base.py::test_a_train_s_amend_refuses_an_edit_no_round_made 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (121 > 100)
        --> plugins/factory/scripts/landing.py:3956:101
         |
    3954 |     paragraph, its trailers, once. With a round to amend, refused, naming them, before anything is
    3955 |     staged, while an edit outside the folder, staged or not, is one no done round made
    3956 |     (`unmade_refusal()`, 780), since the amend commits whatever is staged; and while an untracked path outside the folder
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    3957 |     that the ask record listed as there before the round is still there, but for one the base
    3958 |     ignores (`_base_ignored()`), which an earlier amend may have left. `build/patch-<k>.amended`,
         |

    Found 1 error.

    .........................................................                [100%]
    57 passed in 57.64s
    [This command modified 2 files you've previously read: tests/test_stage_lifecycle.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 161

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    (`unmade_refusal()`, 780), since the amend commits whatever is staged; and while an untracked path outside the folder
        that the ask record listed as there before the round is still there, but for one the base
        ignores (`_base_ignored()`), which an earlier amend may have left.'''
    new='''    (`unmade_refusal()`, 780), since the amend commits whatever is staged; and while an untracked
        path outside the folder that the ask record listed as there before the round is still there,
        but for one the base ignores (`_base_ignored()`), which an earlier amend may have left.'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 1
Stages: 1
Output:
    E501 Line too long (118 > 100)
        --> plugins/factory/scripts/landing.py:3958:101
         |
    3956 |     (`unmade_refusal()`, 780), since the amend commits whatever is staged; and while an untracked
    3957 |     path outside the folder that the ask record listed as there before the round is still there,
    3958 |     but for one the base ignores (`_base_ignored()`), which an earlier amend may have left. `build/patch-<k>.amended`,
         |                                                                                                     ^^^^^^^^^^^^^^^^^^
    3959 |     vouched, names the paths, so a rerun amends nothing twice. A round done before the first
    3960 |     landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
         |

    Found 1 error.

### Call 162

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    but for one the base ignores (`_base_ignored()`), which an earlier amend may have left. `build/patch-<k>.amended`,
        vouched, names the paths, so a rerun amends nothing twice. A round done before the first
        landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
        480), each round here read after the one before it is staged. Why not, or None."""'''
    new='''    but for one the base ignores (`_base_ignored()`), which an earlier amend may have left.
        `build/patch-<k>.amended`, vouched, names the paths, so a rerun amends nothing twice. A round
        done before the first landing commit is taken in by that commit itself, from the same reading
        (`_patch_item()`, 480), each round here read after the one before it is staged. Why not, or
        None."""'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    553 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 163

Command:
    git status --short | grep -v "^ M\|^ D"; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 780 2>&1 | grep -vE "^remote-gate-time" | tail -15
Exit: 0
Stages: 0 0 0
Output:
    ?? .sdlc/work/
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it ru

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    780-a-landing-names-every-edit-it-finds: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 164

Command:
    ls .sdlc/work/780-a-landing-names-every-edit-it-finds/build/ 2>/dev/null; ls .sdlc/work/780-a-landing-names-every-edit-it-finds/runs/ | head
Exit: 0
Stages: 0 0
Output:
    builder.sessions
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    session-start.jsonl

