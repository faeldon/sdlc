# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47980343-3da7-4618-970e-2f9dc233fa13
Task: build

### Call 1

Command:
    git status --short && git log --oneline -3 && ls -R .sdlc/work/553-register-behind-one-interface && cat .sdlc/work/553-register-behind-one-interface/*.md
Exit: 0
Output:
    ## Verification

    Run unattended:

    ```sh
    uv run --group dev pytest -q tests/test_register_edits.py tests/test_register_lands.py \
      tests/test_bugs.py tests/test_output_checks.py tests/test_retro.py tests/test_pull_request.py
    uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
    uv run --group dev pytest -q -m portable
    ./check.sh
    ```

    Healthy output is every test passing, `./check.sh` exiting 0, and each `checks.md` section (R20 to R23) exiting 0. `tests/test_adoption.py`, inside the gate, still takes a bare repo from `new` to `close`.

    For the person, not a requirement's check:

    - `sdlc.py run-cases` for the idea skill, a paid run. Its graders should still see the question asked and nothing written before the yes.
    - One idea filed from a change's worktree, in a session started with `claude --plugin-dir` on the change's checkout. The commit should be `File <id>` on the base branch, with both checkouts clean and no permission prompt beyond the ones fil
    - The four skills' token counts in the next retrospective, against the last one's (O7).

### Call 2

Command:
    wc -l scripts/*.py plugins/factory/scripts/*.py && git grep -n -i "inbox" -- scripts plugins/factory/scripts | cut -c1-190
Exit: 0
Output:
    scripts/sdlc.py:11937:INBOX_SUBJECTS = ("File", "Retire", "Update")
    scripts/sdlc.py:11938:# The part of a register commit's subject naming the issues triage closed (`_inbox_commit()`).
    scripts/sdlc.py:11987:# checkout, which the filing skill writes once `inbox-commit --notes` named its path. This script
    scripts/sdlc.py:12130:    held = {e["id"] for e in inbox_entries(home)}
    scripts/sdlc.py:12153:def cmd_inbox_commit(
    scripts/sdlc.py:12195:        refusals.append("from a change's worktree, name the entries to file: inbox-commit <id>…")
    scripts/sdlc.py:12204:        return emit(_inbox_commit(root, home, state, report))
    scripts/sdlc.py:12208:    "inbox-commit",
    scripts/sdlc.py:12209:    "commit the inbox alone, as File, Retire or Update <id>",
    scripts/sdlc.py:12222:def cli_inbox_commit(root: Path, home: Path, args) -> int:
    scripts/sdlc.py:12223:    return cmd_inbox_commit(root, args.ids, args.reason, args.triaged, args.why, args.notes)
    scripts/sdlc.py:12244:# `_nit_section()`), read by `inbox-commit` before it retires a nit; `tests/test_land.py` pins them.
    scripts/sdlc.py:12318:def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
    scripts/sdlc.py:12319:    """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
    scripts/sdlc.py:12381:    actions: dict[str, list[str]] = {s: [] for s in INBOX_SUBJECTS}
    scripts/sdlc.py:12483:# one record: an inbox entry's `Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:`
    scripts/sdlc.py:13101:        cfg["archive"]["target"], context, nits, closing, split, f"{rel}/inbox.md", bugs,
    scripts/sdlc.py:14079:    the change folders are `inbox-commit`'s and close's."""
    scripts/trackers/github.py:34:# An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
    scripts/upstream.py:164:    for e in sdlc.inbox_entries(home):

### Call 3

Command:
    sed -n 205,275p scripts/sdlc.py; echo -------; sed -n 780,850p scripts/sdlc.py; echo; echo -----; sed -n 2300,2800p scripts/sdlc.py
Exit: 0
Output:
    # A conflict marker as git writes it, a whole line: never a run of the signs quoted mid-line,
    # as a check like this one, or a register naming it, holds.
    CONFLICT_MARKER_RE = re.compile(r"^(?:<{7} |={7}$|>{7} )", re.M)
    UNFILLED_THRESHOLD = 2
    # .sdlc/work/inbox.md, the register of change requests: "## [2026-10-25-3] [idea] Some title",
    # its id (the date it came in and a count) then its tag. Every entry is a seed, and its tag is its
    # kind: `[idea]`, `[bug]` or `[nit]`, with `[building]` the tag older versions wrote on an idea a
    # change was building (an open change's `idea:` line marks it now). Any other tag reads as an idea,
    # `[seed]` (what ideas were tagged before) for good.
    ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[([^\]]+)\]\s*(.+)$")
    # A heading from before ids, `[2026-10-17]` with no count, read for good where history is: an
    # older intent's `idea:` may hold a whole heading (`_seed_title`). Never an entry.
    OLD_HEADING_RE = re.compile(r"^##\s*\[\d{4}-\d{2}-\d{2}(?:-\d+)?\]\s*\[[^\]]+\]\s*(.+)$")
    # The facts an entry holds as body lines, `Key: value`, read as text, the first of each kept. A
    # seed that waits on others has `After: "Some title", "Another"`, the titles quoted as a
    # milestone's `Groups:` line has them, and status holds it back while one is still open; `Issue:`
    # names the tracker issues it was filed from, `#12, #15`, the first the others' parent; `Theme:`
    # groups any entry with others and `Priority:` ranks an idea or a bug; the rest are a bug's or a
    ...
    </persisted-output>

### Call 4

Command:
    sed -n 11925,12480p scripts/sdlc.py
Exit: 0
Output:
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                if in_tree:
                    _git(home, "reset", "-q", "--", rel)
                    register.write_text(main_text, encoding="utf-8", newline="\n")
                return 1
        report["done"].append("commit")
        report["sha"] = _git(home, "rev-parse", "--short", "HEAD")
        if in_tree:
            tree_register.write_text(
                _splice_entries(tree_text, tree_head, ids), encoding="utf-8", newline="\n"
            )
            report["done"].append("worktree")
        report.update(remove_filed_notes(home, actions["Retire"]))
        if state["notes"]:
            report["notes"] = notes_paths(home, state["notes"])
        return 0


    # ---------------------------------------------------------------- intake

### Call 5

Command:
    git grep -n -E "register_plan|_splice_entries|_without_entry|_entry_spans|register_path|held_entries|_reports_dir|retro_commit|register_left|register_drift|entry_problems|_close_commit|SETTABLE|_register_|\bregister\b.*=|def _unplanned" -- scripts | grep -v '^scripts/retro.py.*#' | cut -c1-170
Exit: 0
Output:
    scripts/sdlc.py:7314:def _splice_entries(target: str, source: str, ids: list[str]) -> str:
    scripts/sdlc.py:7320:    src_spans = _entry_spans(src)
    scripts/sdlc.py:7326:        spans = _entry_spans(lines)
    scripts/sdlc.py:7344:# in the `Close` commit (`register_plan()`): `Retire <id>: <reason>` lines, then entries as the
    scripts/sdlc.py:7350:def held_entries(text: str) -> dict:
    scripts/sdlc.py:7380:    spans = _entry_spans(lines)
    scripts/sdlc.py:7560:        held = held_entries((path / ENTRIES).read_text(encoding="utf-8", errors="replace"))
    scripts/sdlc.py:11127:def cli_retro_commit(root: Path, home: Path, args) -> int:
    scripts/sdlc.py:11128:    return retro.cmd_retro_commit(root)
    scripts/sdlc.py:12026:    them. None when it does. `.sdlc/reports/` is made to ignore itself first (`_reports_dir()`)."""
    scripts/sdlc.py:12027:    _reports_dir(checkout)
    scripts/sdlc.py:12183:    register = register_path(work_dir(home))
    scripts/sdlc.py:12292:    `entries.md` (`held_entries()`). A dropped change claims nothing."""
    scripts/sdlc.py:12299:        retiring = [i for i, _ in held_entries(text)["retire"] if i in ids]
    scripts/sdlc.py:12357:    tree_register = register_path(work_dir(root))
    scripts/sdlc.py:12377:        new_text = _splice_entries(main_text, tree_text, ids)
    scripts/sdlc.py:12393:    for found in entry_problems(touched, words, everyone).values():
    scripts/sdlc.py:12471:            _splice_entries(tree_text, tree_head, ids), encoding="utf-8", newline="\n"
    scripts/sdlc.py:12533:    register = f"{work_rel(home)}/{register_path(work_dir(home)).name}"
    scripts/sdlc.py:12540:            for path in [register_path(work), *sorted(work.glob(f"*/{ENTRIES}"))]:

### Call 6

Command:
    sed -n 800,850p scripts/sdlc.py; echo -----; sed -n 940,1090p scripts/sdlc.py
Exit: 0
Output:
    def _main_thread() -> bool:
        """Whether this is the process's main thread, the only one the memo serves: the board's
        server runs on threads that would otherwise share one dict."""
        return threading.current_thread() is threading.main_thread()


    @contextmanager
    def git_memo():
        """A memo of git's answers for one call's span (429 R11), as `factory.py`'s `git_memo()` is:
        opened on the main thread when none is open, the same memo when opened again inside itself,
        and emptied on the way out, an exception included, so nothing outlives the call. Nothing is
        written to disk."""
        global _GIT_MEMO
        if _GIT_MEMO is not None or not _main_thread():
            yield
            return
        _GIT_MEMO = {}
        try:

### Call 7

Command:
    sed -n 2300,2480p scripts/sdlc.py; echo -----; sed -n 2600,2830p scripts/sdlc.py
Exit: 0
Output:
            if n > 1:
                problems.append(
                    {"dir": register, "kind": "entry id", "detail": f"{entry_id} is used {n} times"}
                )
        # The explicit link: /sdlc:intent writes the seed's id into `idea:`, older intents its title or
        # the whole heading, with the status tag it had at promotion (`[seed]`) while the register moved
        # on to `[building]`, so a title is matched alone. A dropped change is building nothing and
        # can't vouch for a seed.
        linked = [i for rec in changes if rec["stage"] != "dropped" for i in ideas_of(rec)]
        for idea in ideas:
            # Substring either way, deliberately loose: a folder slug is usually a shortening of the
            # idea's title, never a copy of it. It errs toward staying quiet rather than nagging about
            # an idea that *is* being worked on under a shorter name.
            title_slug = slugify(idea["title"])
            by_slug = any(s in title_slug or title_slug in s for s in slugs)
            by_frontmatter = any(idea["title"] in ref or ref_matches(ref, idea) for ref in linked)
            if not (by_slug or by_frontmatter):
                problems.append(
                    {
                        "dir": register,

### Call 8

Command:
    sed -n 2960,3060p scripts/sdlc.py; echo -----; sed -n 6625,6665p scripts/sdlc.py;  echo -----; sed -n 7095,7125p scripts/sdlc.py; echo ----; sed -n 7205,7420p scripts/sdlc.py
Exit: 0
Output:
        entries = [
            (xy, p) for xy, p in _status_entries(tree)
            if p not in leave and (xy != "??" or p in own)
        ]  # fmt: skip
        staging = [p for xy, p in entries if xy[1] != " "]
        paths = [p for _, p in entries]
        return paths, (_git_err(tree, "add", "--", *staging) if staging else None)


    def _own_untracked(tree: Path, path: Path) -> tuple[list[str], list[str]]:
        """The untracked paths in checkout `tree`, as `git status --porcelain -z` names them and in its
        order, split in two: the change's own, under its folder `path` or a `STATE_FILES` path its
        `new` wrote, and the rest, unclaimed, which nothing in the change says it wrote (246)."""
        folder = path.resolve().relative_to(tree.resolve()).as_posix() + "/"
        state = {f"{HOST_DIR}/{name}" for name in STATE_FILES}
        own, unclaimed = [], []
        for xy, p in _status_entries(tree):
            if xy == "??":
                (own if p.startswith(folder) or p in state else unclaimed).append(p)
        return own, unclaimed

### Call 9

Command:
    sed -n 1,60p scripts/closing.py; echo ...; sed -n 130,330p scripts/closing.py; echo -----; sed -n 900,1075p scripts/closing.py
Exit: 0
Output:
        second one finds what this one did and carries on. If it prints no report (it didn't start),
        say so in `report` and stop: never carry on with the code this process loaded.

        Holding `_main_lock()` (after the merge, `_run_close_steps()`), it tells the child so in
        `LOCK_HELD_ENV`, and the child takes none of its own, or the two would deadlock on the one
        file. With `release` given (what lets this hold go), and the hold this thread's own OS lock at
        depth 1, never one it inherited or nests in, it asks the child to say when its `Close` commit
        is made (`LOCK_RELEASE_ENV`, a fresh token), reads the child's stderr as it comes, and calls
        `release` once on the first line that is exactly `RELEASE_LINE` and that token: <redacted> then the
        lock is free while the child finishes. A child that never says so holds it until it exits, as
        before. Any exception while it waits, an interrupt included, kills the child and waits for
        it before going on, so no child runs on under a hold no process holds."""
        script = main / "scripts" / "sdlc.py"
        lock = str(_lock_path(main))
        depth = _lock_depth().get(lock, 0)
        passed = {LOCK_HELD_ENV: lock} if depth else {}
        token = <redacted>
        if release is not None and depth == 1 and lock not in _inherited():
            token = <redacted>
            passed[LOCK_RELEASE_ENV] = token

### Call 10

Command:
    sed -n 1470,1560p scripts/closing.py; echo -----; sed -n 1725,1760p scripts/closing.py; echo; sed -n 1810,1840p scripts/closing.py; echo -----; sed -n 2560,2790p scripts/closing.py
Exit: 0
Output:
    def _an_agent(name: str, email: str) -> bool:
        """Whether a commit's author is an agent, by address or mark: a person may share its name."""
        return email.lower() in AGENT_EMAILS or AGENT_MARK in f"{name} {email}".lower()


    def _credited(message: str, own: str, authors: list[tuple[str, str]]) -> str:
        """The change's `message` with a `Co-authored-by:` line for each of `authors`, `(name, email)`,
        in its trailer block when it ends in one, else in a new last paragraph. Each address is credited
        once, whatever its case, and never an agent, `own` (the change's author) or one the message
        credits already; with nobody to add, the message as it is. Pure."""
        held = {own.lower(), *(m.group(1).lower() for m in CREDIT_RE.finditer(message))}
        lines = []
        for name, email in authors:
            if email.lower() not in held and not _an_agent(name, email):
                held.add(email.lower())
                lines.append(f"Co-authored-by: {name} <{email}>")
        if not lines:
            return message

### Call 11

Command:
    sed -n 7060,7304p scripts/retro.py; sed -n 435,460p scripts/retro.py; sed -n 11110,11135p scripts/sdlc.py
Exit: 0
Output:
        ),
    )
    def cli_harness(root: Path, home: Path, args) -> int:
        return retro.cmd_harness(root, args.probe)


    @command(
        "retro-commit",
        "commit the direction doc, the inbox and the report as `Retrospective <date>`, the insights "
        "draft rendered into the report",
    )
    def cli_retro_commit(root: Path, home: Path, args) -> int:
        return retro.cmd_retro_commit(root)


    @command(
        "board",
        "serve the dashboard of every open change on 127.0.0.1; writes nothing",
        arg("--port", type=int, default=5170),
    )

### Call 12

Command:
    wc -c skills/{idea,bug,triage,retro}/*.md; cat skills/idea/SKILL.md skills/bug/SKILL.md
Exit: 0
Output:
    argument-hint: "[the idea, an entry's id to edit or retire, --retire <id> <reason> [why], or --themes]"
    allowed-tools:
      - AskUserQuestion
      - Read
      - Write
      - Edit
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
    disable-model-invocation: true
    ---

    # Idea — file what's worth doing later

    An idea is something nobody has built yet: a change worth making, said before anyone opens it. It
    goes in `.sdlc/work/inbox.md` as a seed, tagged `[idea]`, so `/sdlc:status` can put it forward with
    the command `status` names, which opens the change that builds it. This skill files one, edits one, or retires
    ...
    </persisted-output>

### Call 13

Command:
    cat skills/triage/SKILL.md; ls skills/bug skills/idea skills/retro skills/triage skills/intent
Exit: 0
Output:
    - Fixing anything, or opening the change that builds it: that's the command `status` names.
    - Closing an issue an entry or a change records: it closes when its change lands, after ship asks.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
    skills/bug:
    SKILL.md

    skills/idea:
    SKILL.md

    skills/intent:
    batch.md
    SKILL.md

    skills/retro:
    insights.md
    SKILL.md

    skills/triage:
    SKILL.md

### Call 14

Command:
    cat skills/retro/SKILL.md
Exit: 0
Output:
      - AskUserQuestion
      - Read
      - Write
      - Edit
      - Agent
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
    disable-model-invocation: true
    ---

    # Retro — look across the loops and set direction

    The process has three loops. The **change loop** (intent → spec → plan → build → ship → close)
    runs once per change. The **release loop** (release, then publish) runs over a batch of closed
    changes. This is the third: it runs over the releases and history since the last retrospective and
    asks the slower questions: is the process spending effort where a script would do, is the
    ...
    </persisted-output>

### Call 15

Command:
    git grep -n -i -E "register|inbox" -- skills plugins/factory/skills guide defaults templates | grep -v -E "^skills/(idea|bug|triage|retro)/SKILL" | cut -c1-260
Exit: 0
Output:
    skills/ship/SKILL.md:311:**Ids.** Take an id for every entry this ship would file in `.sdlc/work/inbox.md`, the new nits, the
    skills/ship/SKILL.md:327:`.sdlc/work/inbox.md`: `/sdlc:close` deletes those entries in its `Close` commit, and records
    skills/ship/SKILL.md:358:> `Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, without the fresh review (<why>), with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, with how to recover it shown,
    skills/ship/SKILL.md:407:**The change's branch never edits the register** (`config`'s `work.register`,
    skills/ship/SKILL.md:408:`.sdlc/work/inbox.md`), and `sdlc.py ship` refuses an uncommitted edit to it. Every entry this ship
    skills/ship/SKILL.md:411:<reason>` line per retired nit, then each `## [<id>] [<tag>] <title>` entry as the register will
    skills/ship/SKILL.md:425:If the change came from a `.sdlc/work/inbox.md` seed and the built thing deviated from the sketch, say
    skills/ship/closes.md:20:and its `Split from <NNN-slug>:` line. `/sdlc:close` files the seed in the register in its `Close`
    skills/ship/conflict.md:30:other's dropped. In `.sdlc/work/inbox.md`, which only a branch shipped before entries were held
    skills/ship/undone.md:10:- **carry it forward:** a new seed, filed in `.sdlc/work/inbox.md` when the change closes, with a
    skills/ship/undone.md:30:  `## [<id>] [idea] <its title>`, with the id Step 4 took for it; close files it in the register.
    skills/status/SKILL.md:25:**Do not read the process doc, the review, `.sdlc/work/inbox.md`, or any `intent.md`/`spec.md`/`plan.md`**
    skills/status/SKILL.md:92:**`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
    skills/status/SKILL.md:93:register or the direction doc to answer "what's next". The script collects candidates from them
    skills/status/SKILL.md:222:   register's. Each item is a nested bullet: what it is, and where it is or what it waits on, a
    skills/uninstall/SKILL.md:21:**What stays**: `.sdlc/work/` (the repo's record of its changes, and `.sdlc/work/inbox.md`), `AGENTS.md` and
    templates/direction.md:5:> `.sdlc/work/inbox.md`.
    templates/direction.md:57:`Groups:` line naming the changes (NNN) and inbox entries (by id, or "their title" for one from
    templates/inbox.md:1:# Inbox
    templates/notes.md:5:> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`

### Call 16

Command:
    grep -n -i -E "register|inbox|\bEdit\b|\bWrite\b|next-entry|WAIT" skills/retro/SKILL.md skills/retro/insights.md
Exit: 0
Output:
    skills/retro/SKILL.md:492:> `Write <docs.direction> with these <K> status changes (done, dropped, revised), append these <N> seeds to .sdlc/work/inbox.md, then commit both as "Retrospective <today>"? (yes / revise / no)`
    skills/retro/SKILL.md:494:When the product doc's outcome lines change too, name it: `Write <docs.direction> and the
    skills/retro/SKILL.md:496:re-rank changes any line, add it after the seeds: `…append these <N> seeds to .sdlc/work/inbox.md,
    skills/retro/SKILL.md:497:set these <M> priority and theme lines in .sdlc/work/inbox.md, then commit…`; with none, leave it
    skills/retro/SKILL.md:520:**Write nothing until the human says yes.** Approval is for this draft only: after a revision, show
    skills/retro/SKILL.md:523:## Step 6 — Write and record it
    skills/retro/SKILL.md:525:`Write` the direction doc at the `docs.direction` path, `Edit` the product doc's outcome lines as
    skills/retro/SKILL.md:526:approved, and `Edit` the register: set each approved `Priority:` and `Theme:` line in place in
    skills/retro/SKILL.md:529:exist, `Write` it at that path first from `templates["inbox.md"]` in `config`, as it is, then
    skills/retro/SKILL.md:530:append. **The register is the file `config`'s `work.register` names:** `.sdlc/work/inbox.md`.
    skills/retro/SKILL.md:531:Write entries there, never into a second file beside it, which would hide every entry the first
    skills/retro/SKILL.md:532:one holds. Then `Write` the approved insights to `.sdlc/retros/<today>.insights.md`, one block
    skills/retro/SKILL.md:544:When the rating question got an answer, `Write` it to `.sdlc/retros/<today>.experience.md` as
    skills/retro/SKILL.md:546:With no answer, write no file. Then:
    skills/retro/SKILL.md:553:exactly those files as `Retrospective <today>`: never write or edit the report by hand. The draft
    skills/retro/SKILL.md:560:known Disposition, or names a seed the register lacks, or when the experience draft has no
    skills/retro/SKILL.md:562:or breaks the id format, or when a register entry was removed or changed beyond its `Priority:`
    skills/retro/SKILL.md:587:- Quoting evidence output into the direction doc, the product doc or `.sdlc/work/inbox.md`: findings
    skills/retro/SKILL.md:589:  approves that line at the WAIT. Evidence can hold what a host's users did. The same holds for
    skills/retro/insights.md:41:- **`seed`** becomes a seed in Step 4's `next-entry` count. When a pass's finding and an insight

### Call 17

Command:
    sed -n 240,275p skills/retro/SKILL.md; echo ...; sed -n 420,600p skills/retro/SKILL.md
Exit: 0
Output:
    so no product pass: run /sdlc:setup product to add one.` When `tests.times.state` isn't `ok`, end
    with: `No test times, so the pruning pass rests on history alone: set retro.test_times to run it
    on run times too.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not
    in your host list: run sdlc.py hosts in a terminal to see them and add or exclude each.` When
    `hosts.read.at.local` is above 0, end with: `<n> host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote's.` When
    `harness.state` is `unmeasured`, end with: `No Claude Code snapshot: run sdlc.py harness in a
    terminal (free), or sdlc.py harness --probe (one paid call) to record its built-ins too.` Then
    stop.

    ## Out of scope

    - Editing code, skills, the process doc, the policy doc, the review doc or `.sdlc/config.toml`:
      that's a change, through `/sdlc:intent`.
    - Editing the product doc's users, problem, measures, bets or Horizon: only its outcome lines.
    - Quoting evidence output into the direction doc, the product doc or `.sdlc/work/inbox.md`: findings
      are written in this skill's own words, and a line of evidence goes in only when the human
      approves that line at the WAIT. Evidence can hold what a host's users did. The same holds for
      `hosts`: its figures are cited in this skill's words, never a host named.
    - Editing or deleting a test: the pruning pass is a seed, and pruning is a later change.
    - Opening intents, cutting releases, pushing anything.

### Call 18

Command:
    git grep -n -E "inbox-commit|inbox_commit|_splice_entries|_without_entry|_entry_spans|register_path|register_plan|retro-commit|cmd_retro_commit" -- tests evals docs AGENTS.md .sdlc/*.md .sdlc/*.toml guide plugins README.md | cut -c1-200
Exit: 0
Output:
    tests/test_retro.py:8036:            code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    tests/test_retro.py:8044:    """429 R12, as narrowed by 502 R17: retro-commit writes, so the memo is never open across its
    tests/test_sdlc.py:2555:    return sdlc.closing.register_plan(ideas, intent, sdlc.held_entries(held))
    tests/test_skills.py:1074:    after the WAIT goes through `retro-commit`."""
    tests/test_skills.py:1081:    assert "sdlc.py retro-commit" not in before and "sdlc.py retro-commit" in after
    tests/test_skills.py:1091:    direction doc, the register and the product doc, which retro-commit's refusal of a review or
    tests/test_skills.py:1108:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)',
    tests/test_skills.py:1217:    """A bug's id comes from `next-entry`, its commit from `inbox-commit`, and its `Introduced by:`
    tests/test_skills.py:1221:    assert "sdlc.py next-entry" in text and "sdlc.py inbox-commit" in text
    tests/test_skills.py:1260:    """An idea's id comes from `next-entry` and its commit from `inbox-commit`, which takes the
    tests/test_skills.py:1265:    assert "sdlc.py next-entry" in text and "sdlc.py inbox-commit <id>" in text
    tests/test_skills.py:2747:    for write in ("inbox-commit", "mark-triaged", "needs-info", "sync"):
    tests/test_skills.py:2751:    first = steps["5"].index("/scripts/sdlc.py inbox-commit")
    tests/test_train.py:181:            results["file"] = sdlc.cmd_inbox_commit(root)
    tests/test_train.py:2669:    """Another session files an idea on the base branch: `inbox-commit`, a `File` commit."""
    tests/test_train.py:2674:    code, out = _run(capsys, sdlc.cmd_inbox_commit, root)
    tests/test_train.py:2680:    """R10, 270 R4: an `inbox-commit` and a commit touching a code path, between `Close A` and B,
    tests/test_train.py:5149:    """484 R2: a train of one whose base moved only by an `inbox-commit` stands on its round gate;
    tests/test_train.py:5173:    """484 R3, R6: a train of one whose base moved by an `inbox-commit` alone, its round gate
    tests/test_train.py:5240:    """484 R4, R6: a train of one past an `inbox-commit`, its round gate a round check whose

### Call 19

Command:
    cat tests/test_modules.py | head -330; cat .sdlc/config.toml
Exit: 0
Output:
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
    # times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 20

Command:
    git grep -n -E "READS_CONFIG|work\.register|work\.notes|allowed-tools|\"Edit\"" -- tests/test_skills.py | head -60; grep -n "^def test" tests/test_register_lands.py tests/test_bugs.py tests/test_output_checks.py | cut -c1-170; grep -n -i "register\|inbox" docs/REFERENCE.md docs/CONTRIBUTING.md docs/PROCESS.md docs/FEATURES.md | cut -c1-220
Exit: 0
Output:
    docs/CONTRIBUTING.md:21:in it, so the factory's skills load here too once the marketplace is registered.
    docs/CONTRIBUTING.md:138:that reuses the round's gate, the change alone on a base moved by the register alone (484), runs
    docs/CONTRIBUTING.md:212:reading of the register was, through `unreleased()` and `analyze()` (502). A substring is no call,
    docs/CONTRIBUTING.md:391:| `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `
    docs/PROCESS.md:25:  seeds["inbox.md: seeds"] --> intent
    docs/PROCESS.md:96:  idea["/sdlc:idea<br/>calls: config, status, next-entry, inbox-commit"] --> widea["WAIT: /sdlc:idea"]
    docs/PROCESS.md:97:  bug["/sdlc:bug<br/>calls: config, bugs, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
    docs/PROCESS.md:98:  triage["/sdlc:triage<br/>calls: config, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
    docs/PROCESS.md:104:  written --> seeds["inbox.md: seeds"]
    docs/FEATURES.md:55:- **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
    docs/FEATURES.md:71:- **`nit`**: a finding approved unfixed, kept in the register with its cost and value, so later changes pay it down. Specified: `guide/process.md`. Depends on: `finding`, `seed`.
    docs/FEATURES.md:101:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is
    docs/FEATURES.md:102:- **`/sdlc:bug`**: files, retags or retires a bug in the register (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away), with its severity and the change that introduced it, and kee
    docs/FEATURES.md:111:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    docs/FEATURES.md:116:- **`output checks`**: what `sync`, `ship`, `close` and `inbox-commit` refuse before writing, wherever the change or entry was written: an intent without its `origin:`, its `serves:` (with a product
    docs/FEATURES.md:118:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builde
    docs/FEATURES.md:122:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own)
    docs/FEATURES.md:194:- **`inbox.md`**: the register: every seed, ranked, committed alone on the base branch. Specified: `templates/inbox.md`. Depends on: `seed`.
    docs/FEATURES.md:230:- **`Sdlc-Retired`**: a bug retired from the register without a fix, with its severity and the reason. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:bug`.
    docs/FEATURES.md:231:- **`Sdlc-Triaged`**: an issue's triage verdict, on the register commit that recorded it. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:triage`.

### Call 21

Command:
    sed -n 330,900p tests/test_modules.py
Exit: 0
Output:
                    found.append(f"{getattr(fn, 'name', 'lambda')} (line {fn.lineno}): {name}")
        assert not found, f"these bind a local that hides a module: {sorted(set(found))}"


    def test_the_train_docstring_holds_the_rules() -> None:
        """500 R14: `train.py`'s docstring is the train's contract: its state, its steps, the tip's
        gate and its reuse, the bisection and ejection, the run lock and its steps, the branch moves
        that print their undo, and the commit it leaves to `landing.py`."""
        doc = _module_doc(TRAIN_PY)
        rules = ("TRAIN_STATE", "git common dir", "TRAIN_STEPS", "reusable_gate()", "build_due()",
                 "--eject", "reset --keep", "TRAIN_RUN_LOCK", "RUN_STEPS", "resolve --onto",
                 "land --close", "--stop", "undo", "factory.FACTORY_SCRIPT", "_amend_record()",
                 "landing.py")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"train.py's docstring lacks {missing}"


    def test_the_patch_round_docstring_holds_the_rules() -> None:
        """500 R14: `patch_round.py`'s docstring is the patch round's contract."""
        doc = _module_doc(PATCH_PY)

### Call 22

Command:
    sed -n 1,60p tests/test_register_lands.py; sed -n 60,250p tests/test_register_lands.py; sed -n 325,447p tests/test_register_lands.py
Exit: 0
Output:
        _another_session_writes(monkeypatch, write)
        real = subprocess.run

        def run(cmd, *a, **k):
            if list(cmd[:2]) == ["git", "-C"] and len(cmd) > 3 and cmd[3] == "commit":
                return subprocess.CompletedProcess(cmd, 1, "", "a stand-in refusal")
            return real(cmd, *a, **k)

        monkeypatch.setattr(sdlc.closing.subprocess, "run", run)
        monkeypatch.chdir(root)
        code, out = _close(root, "001", capsys)
        monkeypatch.setattr(sdlc.closing.subprocess, "run", real)
        assert code == 1 and "a stand-in refusal" in " ".join(out["refusals"]), out
        assert (root / INBOX).read_bytes() == seen["text"]
        assert _git(root, "diff", "--cached", "--name-only") == ""
        assert (root / ".sdlc" / "work" / folder.name / "intent.md").is_file()
        assert _git(root, "status", "--porcelain") == f"M {INBOX}"


    @pytest.mark.parametrize("case", ["landed", "none", "stuck", "dropped"])

### Call 23

Command:
    sed -n 1,117p tests/test_bugs.py; sed -n 270,622p tests/test_bugs.py; sed -n 1320,1482p tests/test_bugs.py; sed -n 400,500p tests/test_output_checks.py
Exit: 0
Output:
        )
        return out.stdout.strip()


    def _bug(entry_id: str, title: str, severity: str | None = "high", extra: str = "") -> str:
        line = f"Severity: {severity}\n" if severity else ""
        return f"## [{entry_id}] [bug] {title}\n\nWhat happens.\n\n{line}{extra}\n"


    def _repo(tmp_path: Path, *entries: str) -> Path:
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        (root / ".sdlc" / "work" / "inbox.md").write_text(
            "# Inbox\n\n" + "".join(entries), encoding="utf-8", newline="\n"
        )
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
    ...
    </persisted-output>

### Call 24

Command:
    sed -n 110,215p tests/test_skills.py; sed -n 495,560p tests/test_skills.py; sed -n 1060,1330p tests/test_skills.py; sed -n 1510,1600p tests/test_skills.py
Exit: 0
Output:
        named = bare & {p.name for p in skill.parent.iterdir()}
        pointed = set(re.findall(rf"skills/{skill.parent.name}/([a-z-]+\.md)", text))
        assert side <= named, f"{_id(skill)} never names {sorted(side - named)}"
        assert pointed <= side, f"{_id(skill)} points at missing {sorted(pointed - side)}"
        # A bare pointer left naming a side file that was renamed names nothing the repo holds
        # (nit 2026-11-13-2); every other `x.md` a skill cites is a file somewhere, or one it writes.
        stale = bare - _MD_NAMES - WRITTEN_ELSEWHERE
        assert not stale, f"{_id(skill)} names {sorted(stale)}, which no file is"
        for path in _side_files(skill):
            body = path.read_text(encoding="utf-8")
            assert not body.startswith("---"), f"{path.name} has frontmatter"
            assert not re.search(r"^#+ .*WAIT", body, re.M), f"{path.name} holds a gate"
            for cmd in _block_commands(body):
                assert not cmd.startswith("git commit") and "sdlc.py ship" not in cmd, path.name


    def test_ship_branches_are_the_files_beside_ship() -> None:
        """`preflight` names each of ship's branch files from the script's table: a file the table
        lacks is never read, and an entry with no file is a read that fails."""
        ship = BY_ID["sdlc:ship"]

### Call 25

Command:
    grep -n "_entry\b\|loaded by path\|_load_beside\|spec_from_file\|\.sdlc = \|_Live\|_bind" scripts/sdlc.py | head -40; sed -n 846,930p tests/test_retro.py; sed -n 1185,1210p tests/test_retro.py;  sed -n 1340,1400p tests/test_retro.py; sed -n 7025,7080p tests/test_retro.py; sed -n 8005,8075p tests/test_retro.py; sed -n 180,195p tests/test_retro.py
Exit: 0
Output:
        without = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
        assert with_memo[0]["bugs"]["escapes"][0]["named"] == 1, "the fixture reaches the escapes"
        assert with_memo[0] == without[0]
        assert with_memo[1] == without[1]

    # What `scripts/retro.py` holds and `scripts/sdlc.py` no longer does (068).
    MOVED = [
        "prose_metrics", "_release_of", "_evidence", "_product", "COMPARED", "_stop_target",
        "metrics_summary", "_prompt_report", "_extra_report", "_no_findings", "_add_findings",
        "_in_change_summary", "DROPPED_COST", "dropped_cost", "CLOCKS", "process_views", "RETROS",
        "report_rel", "_hm", "_table", "render_report", "retro_report", "rankable_entries", "_rework",
        "retro", "_change_rows", "_kind", "_line_counts", "_architecture", "bugs_retro", "_bug_paths",
        "_on_paths", "_review_at", "cmd_retro", "RERANK_KEYS", "register_drift", "cmd_retro_commit",
        "RATE_MIN_CHANGES", "ARCH_LOOKBACK", "EVIDENCE_TIMEOUT", "EVIDENCE_LIMIT", "UNMEASURED",
        "_load_indicators", "indicators",
    ]  # fmt: skip


    def _defined(path: Path) -> set[str]:
        import ast

### Call 26

Command:
    F=<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-553-register-behind-one-interface/47980343-3da7-4618-970e-2f9dc233fa13/tool-results/bz7jjtmbh.txt; sed -n 65,330p $F
Exit: 0
Output:
    def test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change(
        tmp_path: Path, capsys
    ) -> None:
        """062 R6: a change that takes a theme's seeds holds every one, not just the first."""
        root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _idea("2026-10-02-1", "Two"))
        folder = root / ".sdlc" / "work" / "001-keep-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(
            FIXING.format(fixes="").replace("idea:\n", "idea: [2026-10-01-1, 2026-10-02-1]\n"),
            encoding="utf-8",
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "open 001")
        _inbox(root, _idea("2026-10-01-1", "One"))
        code, out = _commit(root, capsys, "2026-10-02-1=declined")
        assert code == 1 and out["refusals"] == [
            "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
            "or /sdlc:drop says why not",
        ]

### Call 27

Command:
    F=<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-553-register-behind-one-interface/47980343-3da7-4618-970e-2f9dc233fa13/tool-results/bz7jjtmbh.txt; sed -n 330,760p $F
Exit: 0
Output:
    def test_a_good_bug_files(tmp_path, capsys) -> None:
        root = _register(tmp_path)
        _write_register(root, GOOD_BUG)
        assert _inbox_commit(root, capsys)[0] == 0


    # ---------------------------------------------------------------- R8: what the factory writes


    def _scaffold(tier: int) -> str:
        """The plugin's intent template as `new` stamps it."""
        text = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
        for old, new in (
            ("id: NNN", "id: 042"),
            ("slug: SLUG", "slug: keep-drafts"),
            ("tier: 1", f"tier: {tier}"),
            ("# NNN — TITLE", "# 042 — Keep drafts"),
        ):
            text = text.replace(old, new, 1)  # fmt: skip
        return text

### Call 28

Command:
    sed -n 140,205p scripts/sdlc.py; sed -n 10895,11060p scripts/sdlc.py; sed -n 900,1240p tests/test_modules.py
Exit: 0
Output:
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        } | {
            (node.module or "").split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
        }
        assert modvar not in imported, f"{script.name} imports {modvar}"
        path_reads = [
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr == "path"
            and isinstance(node.value, ast.Name)
            and node.value.id == "sys"
        ]
        assert not path_reads, f"{script.name} touches sys.path at {path_reads}"
        loads = [
            node
            for node in ast.walk(tree)

### Call 29

Command:
    sed -n 985,1110p docs/REFERENCE.md; sed -n 845,870p docs/REFERENCE.md; grep -n "work.notes\|work\.register\|\`work\`" docs/*.md | cut -c1-250; sed -n 370,430p docs/CONTRIBUTING.md; sed -n 80,125p docs/PROCESS.md; sed -n 770,790p docs/REFERENCE.md
Exit: 0
Output:
    too, since the fence is the check itself.

    The intent's `## Adds or removes` asks what a change adds or patches, and whether removing or
    changing something underneath would do it instead (`guide/process.md`, *What a change could remove
    instead*). It is optional: nothing reads it, so an intent written before it, or an override
    without it, reads as before. The spec's *Alternatives rejected* prompt weighs the same subtraction
    whenever the intent names an addition.

    `inbox.md` here replaces what `.sdlc/work/inbox.md` starts as, when `/sdlc:retro` or `/sdlc:ship`
    first adds a seed to a repo with none, and `notes.md` what a change's `notes.md` starts as, when a
    skill or the factory first writes one. None has prompts: its note carries the rules. `checks.md`
    is what a change's acceptance checks start as; its one example section's prompts make an untouched
    copy a scaffold, which `sdlc.py vet` reports rather than runs. `findings.md` is the shape of the
    file `/sdlc:ship` writes its review's findings into; an override keeps its `## F<n>. [rank]
    [pass] title` headings and `Evidence:`, `Class:`, `Disposition:` and `Reason:` lines, which
    `sdlc.py` counts.

    `changelog.md` here replaces the section `/sdlc:release` adds to `release.changelog`. Its
    placeholders are `{{version}}`, `{{date}}` and `{{notes}}`, filled as plain text, so a brace in a
    note is kept as written. An override must keep `{{version}}` and `{{notes}}`. Like `issue.md`, its

### Call 30

Command:
    for r in 450,480 1640,1665 4005,4035 4195,4216 6945,6990 11385,11425 12525,12600 13090,13110; do echo "=== $r"; sed -n ${r}p scripts/sdlc.py; done; for r in 820,840; do echo "== closing $r"; sed -n ${r}p scripts/closing.py; done; for r in 485,495 608,625 4725,4735 4805,4820 4850,4862 5268,5276 5370,5378 5912,5922; do echo "== retro $r"; sed -n ${r}p scripts/retro.py; done; git grep -n -i "inbox\|register" -- scripts/board.py scripts/pr_reading.py scripts/pull_review.py scripts/upstream.py scripts/run_records.py scripts/indicators.py scripts/metrics.py scripts/trackers | cut -c1-160
Exit: 0
Output:
        fixed bug's text at its fixing change's own commit, before close retired it (429 R8)."""
        raw = sdlc._git(home, "show", f"{sha}:{sdlc.work_rel(home)}/{sdlc.INBOX}")
        return {
            e["id"]: "\n".join([e["title"], *e["text"]]) for e in sdlc.parse_entries(raw or "")
        }  # fmt: skip

    scripts/board.py:38:`register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    scripts/board.py:39:ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    scripts/board.py:202:        "register": register(root, home, cfg),
    scripts/board.py:298:def register(root: Path, home: Path, cfg: dict) -> dict:
    scripts/board.py:299:    """The register as `status` ranks it (287): one `next_up()` call on the changes `status`
    scripts/board.py:303:    drawer still lists every open entry, and `next` its first item, or None. A register that won't
    scripts/board.py:309:        return {"problem": f"the register couldn't be read: {e}"}
    scripts/run_records.py:135:# register (held in `entries.md` at the landing, R7), or sent back for a fix a patch round builds
    scripts/run_records.py:3642:# reads as a draft, and never in the register: they move with the change that takes the seed and
    scripts/run_records.py:3768:# `/sdlc-factory:build <register id>` drafts a seed group in `.sdlc/reports/seeds/<lead>/` in the
    scripts/run_records.py:3776:# A register entry's heading, `## [<id>] [<tag>] <title>`, by its id; a heading at level one or
    scripts/trackers/github.py:34:# An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
    scripts/upstream.py:142:    folder name, the change folders' names, slugs and titles, the register's ids and titles, the
    scripts/upstream.py:164:    for e in sdlc.inbox_entries(home):

### Call 31

Command:
    git grep -n -E "_entry_spans|_splice_entries|FENCE_RE|BODY_RE|test_release_publish_and_measuring|test_nothing_else_names_the_notes|_seed_lines|held_entries" -- scripts plugins tests | cut -c1-180; grep -n "ALLOW_RULES\b\|READ_ONLY\b" scripts/sdlc.py | head; sed -n 455,480p tests/test_test 2>/dev/null; grep -n "def test_release_publish" -A45 tests/*.py | head -80
Exit: 0
Output:
    tests/test_nits.py-303-    assert reads, "the control: analyze() reads the register, and the stand-ins catch it"
    tests/test_nits.py-304-
    tests/test_nits.py-305-
    tests/test_nits.py-306-def test_release_reads_the_open_changes_as_analyze_does(tmp_path: Path) -> None:
    tests/test_nits.py-307-    """502 R16: given no `open_ids`, release takes the open changes from the change folders alone,
    tests/test_nits.py-308-    by `analyze()`'s rule: a shipped or dropped folder is not open, and one whose stage can't be
    tests/test_nits.py-309-    read is."""
    tests/test_nits.py-310-    root = _repo(tmp_path, GOOD)
    tests/test_nits.py-311-    work = root / ".sdlc" / "work"
    tests/test_nits.py-312-    stages = {
    tests/test_nits.py-313-        "001-reopen-drafts": INTENT,
    tests/test_nits.py-314-        "002-trim-output": SHIPPED,
    tests/test_nits.py-315-        "003-old-idea": INTENT.replace("stage: plan", "stage: dropped"),
    tests/test_nits.py-316-        "004-no-stage": INTENT.replace("stage: plan\n", ""),
    tests/test_nits.py-317-        "005-not-yaml": "---\nid: [005\nstage: shipped\n---\n# 005\n",
    tests/test_nits.py-318-        "006-no-intent": None,
    tests/test_nits.py-319-    }
    tests/test_nits.py-320-    for name, text in stages.items():
    tests/test_nits.py-321-        (work / name).mkdir()
    tests/test_nits.py-322-        if text is not None:

### Call 32

Command:
    cat tests/test_feature_map.py | head -260; sed -n 2440,2475p tests/test_factory_seed.py; cat evals/idea/graders/*.md evals/idea/*.md evals/idea/*.sh 2>/dev/null | head -150; ls -R evals/idea; sed -n 30,80p tests/test_evals.py; cat templates/inbox.md
Exit: 0
Output:
    @SCAFFOLDS[0]
    # Inbox

    > Where change requests arrive, before anyone decides to act on them. Every entry is a **seed**,
    > something a change may grow from, and its tag is its kind: `[idea]` a change someone proposes,
    > `[bug]` something already shipped that is broken, `[nit]` a finding `/sdlc:ship` (or the
    > factory's landing) approved unfixed. Each is a `## [YYYY-MM-DD-n] [idea] <title>` heading, its id the day it came in and a
    > count from `sdlc.py next-entry`, then a few lines on why and where it came from. A `[bug]` has
    > `Severity:` (a word from the process doc), `Paths:` and, once confirmed, `Introduced by:
    > NNN-slug` lines; a `[nit]` has `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug
    > (pass)` lines. An idea or a bug may carry a `Theme:` line, which groups it with others in
    > status, and a `Priority: high` or `Priority: low` line, which puts it before or after everything
    > else. A seed that must wait for others carries an `After: <id>, <id>` line. An entry is
    > named by its id, written bare, or by its title, quoted. `/sdlc:status` reads the tags and those
    > lines to put forward what's next. `/sdlc:intent` promotes a seed into a change, whose type
    > (`feature`, `fix`, `refactor`, `docs`, `chore`…, listed in the process doc) its kind suggests;
    > the open change's `idea:` line marks the seed taken, with no edit here, and that change's commit
    > deletes the entry, and history keeps it. An idea tagged `[building]`, which older versions
    > wrote, reads as taken too. A `[seed]` tag, from before ideas had their own, reads as `[idea]`.

### Call 33

Command:
    git grep -n -E "pull_review\.py|pr_reading\.py|PULL_REVIEW_PY" -- . ':!scripts' ':!.sdlc/retros' | cut -c1-200; echo; sed -n 215,276p tests/test_nits.py; echo; cat tests/round_gate.py | head -150; sed -n 175,200p tests/test_inbox.py; sed -n 60,90p tests/test_inbox.py
Exit: 0
Output:
    def test_a_heading_without_an_id_is_not_an_entry(tmp_path: Path) -> None:
        text = "# Inbox\n\n## [2026-10-03] [seed] From before ids\n\nx\n"
        assert sdlc.inbox_entries(_work(tmp_path, "inbox.md", text)) == []


    def test_no_register_is_no_entries(tmp_path: Path) -> None:
        assert sdlc.inbox_entries(tmp_path) == []
        assert (
            sdlc.register_path(tmp_path / ".sdlc" / "work") == tmp_path / ".sdlc" / "work" / "inbox.md"
        )


    def test_a_fenced_example_is_never_an_entry(tmp_path: Path) -> None:
        text = "# Inbox\n\n```\n## [2026-10-01-1] [seed] An example\n```\n"
        assert sdlc.inbox_entries(_work(tmp_path, "inbox.md", text)) == []


    def test_a_hosts_template_under_the_old_name_is_not_the_inbox_template(tmp_path: Path) -> None:

### Call 34

Command:
    grep -n "400\|30 lines\|Architecture" tests/test_feature_map.py tests/test_defaults.py tests/test_skills.py | head -20; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; sed -n 95,135p AGENTS.md; sed -n 268,292p AGENTS.md; cat tests/conftest.py 2>/dev/null | head -80; sed -n 1250,1330p tests/test_modules.py
Exit: 0
Output:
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
            and isinstance(node.value, ast.Name)
            and node.value.id == binding
        )
        assert not early, f"{module.name} reads {binding} while loading: {early}"


    def test_close_keys_are_config_keys() -> None:
        """452 R5: each close key `landing.py` compares is a key `sdlc.py` reads, under the same

### Call 35

Command:
    cat .sdlc/work/553-register-behind-one-interface/runs/spec-questions.md; sed -n 215,275p scripts/sdlc.py; sed -n 13595,13625p scripts/sdlc.py; sed -n 860,920p tests/test_pull_request.py; grep -n "inbox\|register" tests/test_pull_request.py | cut -c1-150 | head -60
Exit: 0
Output:
    817:             "register:", "origin")  # fmt: skip
    861:    _push_theirs(clone, "main", {".sdlc/work/inbox.md": f"# Register\n\n{theirs}"}, "File")
    864:    register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
    865:    heads = [ln for ln in register.splitlines() if ln.startswith("## ")]
    872:    assert "Follows 2026-12-01-4, not 2026-12-01-10." in register
    876:    plan = sdlc.closing.register_plan(f"# Register\n\n{theirs}", "", held)
    887:    _push_theirs(clone, "main", {".sdlc/work/inbox.md": f"# Register\n\n{theirs}"}, "File")
    1048:    register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
    1049:    assert register.count("[2026-12-01-1]") == 1
    1221:    register = _git(remote, "show", f"{two}:.sdlc/work/inbox.md")
    1222:    assert "One" in register and "Two" in register
    1375:    register here still holding the bug, and go once a close finishes it."""
    1378:    (root / ".sdlc" / "work" / "inbox.md").write_text(f"# Register\n\n{bug}", encoding="utf-8")
    2243:    # The folder and the register are the change's own commit's, never the `Close`'s.
    2432:    assert "Held" not in _git(remote, "show", f"{branch}^:.sdlc/work/inbox.md")
    2568:        ".sdlc/work/inbox.md",
    2572:        ".sdlc/Work/inbox.md",
    2581:    """533 R6: the change's folder, the register and another change's folder never ride on a
    2592:    register = path == ".sdlc/work/inbox.md"
    2593:    was = _git(remote, "show", f"{branch}:{path}") + "\n" if register else None

### Call 36

Command:
    git grep -n "never edits the register" -- scripts; sed -n 7018,7050p scripts/sdlc.py; grep -n "def priority_problems" -A22 scripts/sdlc.py; grep -n "REPORTS\b" scripts/*.py | head -30; sed -n 755,800p tests/test_next_up.py; grep -n "closing.py\|pull_review" .sdlc/*.py .sdlc/*.md check.sh .github/workflows/*.yml pyproject.toml | head; git grep -n "register_path\|work/inbox.md\|INBOX" -- tests/test_work_folder.py tests/test_defaults.py tests/test_readiness.py | head -20; sed -n 160,200p tests/test_readiness.py
Exit: 0
Output:
        assert allowed == readers, allowed ^ readers
        others = set(sdlc.COMMANDS) - readers
        assert {"new", "ship", "close", "release", "publish", "retro-commit", "accept"} <= others
        for writer in others:
            assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES), writer
        # `retro` writes nothing, but it runs the host's `retro.evidence`: outside the skill, it asks.
        assert not any("sdlc.py retro" in r for r in sdlc.ALLOW_RULES)


    def test_the_defaults_setup_copies_from_exist(tmp_path: Path, capsys) -> None:
        out = _readiness(_repo(tmp_path), capsys)
        assert Path(out["defaults"]["process"]).is_file() and Path(out["defaults"]["review"]).is_file()


    def test_the_project_doc_is_off_until_it_exists_and_warned_when_it_wont_read(
        tmp_path: Path, capsys
    ) -> None:
        root = _repo(tmp_path)
        item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
        assert item["status"] == "ok" and item["detail"].startswith("off:")

### Call 37

Command:
    sed -n 660,684p tests/test_bugs.py; sed -n 1236,1282p tests/test_bugs.py; sed -n 2535,2575p tests/test_sdlc.py; sed -n 2690,2745p tests/test_sdlc.py; sed -n 2085,2110p tests/test_sdlc.py; grep -n "_ideas\b\|register_plan" tests/test_sdlc.py | head -30; sed -n 360,400p tests/test_feature_map.py; sed -n 40,110p skills/intent/SKILL.md; sed -n 325,350p skills/intent/SKILL.md; sed -n 1,45p skills/intent/SKILL.md | cut -c1-200; wc -c skills/intent/SKILL.md; sed -n 1,35p skills/intent/batch.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groups "<group>" "<group>"
    ```

    One quoted argument a group, its `as` and `tier` filled in and its words removed. It writes
    nothing. Each group comes back with its ids' kind (`idea`, `bug` or `nit`), title and `Issue:`
    numbers, `created` (an open change already holding its slug: an earlier run of this batch made it,
    so `new` is skipped for it), `drafted` (false while that change's intent is still the scaffold
    `new` wrote: the earlier run stopped before writing it), and `order`, the order to create them in.
    **With `refusals`, show each and stop:** an id the register doesn't hold or an open change already
    takes, a group with no id, a tier that isn't 1 or 2, a slug two groups share, an `after` naming no
    group, a cycle. A change no register entry describes isn't a batch's: it goes through a run of its
    own, with its interview.

    ## Step 1

    No interview: each group's entries, their design notes and its words are its answers, as a brief's
    are. Read the notes of every id in every group, as Step 0 reads one change's. Draft each
    Problem from its entries' own prose and its words, quoted rather than rephrased. A question only

### Call 38

Command:
    sed -n 7060,7160p scripts/sdlc.py; sed -n 20,60p .sdlc/function-heat.py; sed -n 25,40p tests/test_windows.py; sed -n 540,575p tests/test_windows.py; sed -n 30,50p tests/test_sdlc.py; sed -n 80,100p tests/test_work_folder.py; sed -n 120,140p scripts/sdlc.py; echo $SDLC_CPUS
Exit: 0
Output:
        """The script's parser, one subparser a registered command, in `HELP_ORDER` then the rest: the
        one place a parser is built."""
        ap = argparse.ArgumentParser(description=description)
        sub = ap.add_subparsers(dest="cmd", required=required)
        for name in [*HELP_ORDER, *(n for n in COMMANDS if n not in HELP_ORDER)]:
            entry = COMMANDS[name]
            p = sub.add_parser(name, help=entry.about)
            for spec in entry.specs:
                if spec[0] == "group":
                    group = p.add_mutually_exclusive_group(required=spec[1])
                    for _, names, kwargs in spec[2]:
                        group.add_argument(*names, **kwargs)
                else:
                    p.add_argument(*spec[1], **spec[2])
        return ap


    HELP_ORDER = (
        "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    1

### Call 39

Command:
    cat > tests/test_register_edits.py <<'EOF'
    """553: the register filed, edited and retired through one interface. An edit file goes in through
    `inbox-commit --from` and `retro-commit --from`, `entries` prints what is there, and each caller,
    close included, reaches the register only through the backend `register_of()` names."""

    from __future__ import annotations

    import importlib.util
    import json
    import subprocess
    from datetime import date
    from pathlib import Path

    import intents
    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load():
        spec = importlib.util.spec_from_file_location(
            "sdlc_register_edits", ROOT / "scripts" / "sdlc.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()

    INBOX = ".sdlc/work/inbox.md"
    EDITS = ".sdlc/reports/register"
    ONE, TWO, THREE, NEW = "2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-05-1"
    # Three shapes an entry has: key lines with prose after them, prose alone and a bug whose key
    # lines come last, the gaps between them uneven on purpose.
    HEAD = "# Inbox\n\n> The register.\n\n"
    E1 = f"## [{ONE}] [idea] Keep drafts\n\nThe first.\nAfter: {TWO}\nRaised then.\n"
    E2 = f"## [{TWO}] [idea] Share drafts\n\nThe second,\non two lines.\n"
    E3 = f"## [{THREE}] [bug] Drafts vanish\n\nThey do.\n\nSeverity: high\nPriority: low\n"
    REGISTER = f"{HEAD}{E1}\n\n{E2}\n{E3}"
    FILED = f"## [{NEW}] [idea] Sync drafts\n\nA new one.\nTheme: drafts\n"


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
        )
        return out.stdout.strip()


    def _repo(tmp_path: Path, register: str | None = REGISTER, name: str = "repo") -> Path:
        root = tmp_path / name
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        if register is not None:
            (root / INBOX).write_text(register, encoding="utf-8", newline="\n")
        _git(root, "init", "-q", "-b", "main")
        for key, value in (("name", "t"), ("email", "t@t"), ("useConfigOnly", "true")):
            _git(root, "config", f"user.{key}", value)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _tree(root: Path, name: str = "001-x") -> Path:
        tree = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree))
        return tree


    def _edit(root: Path, text: str, name: str = "edit.md") -> Path:
        """An edit file where the skills write it, its folder made as their `Write` makes it."""
        path = root / EDITS / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    def _from(root: Path, capsys, text: str, at: Path | None = None, **more) -> tuple[int, dict]:
        """`inbox-commit --from` on `text`, run from `at` (the main checkout when not given)."""
        path = _edit(root, text)
        capsys.readouterr()
        code = sdlc.cmd_inbox_commit(at or root, source=path, **more)
        return code, json.loads(capsys.readouterr().out)


    def _register(root: Path) -> str:
        return (root / INBOX).read_bytes().decode("utf-8")


    def _state(root: Path) -> tuple[str, str, bytes | None]:
        """What a refusal must leave as it was: `HEAD`, the index and the register's bytes."""
        path = root / INBOX
        return (
            _git(root, "rev-parse", "HEAD"),
            _git(root, "ls-files", "--stage"),
            path.read_bytes() if path.is_file() else None,
        )


    # ---------------------------------------------------------------- R1: each operation

    LATER = E1.replace("Keep drafts", "Keep drafts longer").replace("The first.", "Sharper.")
    RETAGGED = f"## [{THREE}] [idea] Drafts vanish\n\nThey should.\n"

    OPERATIONS = {
        "file": (FILED, f"{REGISTER}\n{FILED}", f"File {NEW}"),
        "update": (
            f"Update {ONE}\n\n{LATER}", REGISTER.replace(E1, LATER), f"Update {ONE}",
        ),
        "update the last": (
            f"Update {THREE}\n\n{E3.replace('They do.', 'All of them.')}\n\n",
            REGISTER.replace("They do.", "All of them."), f"Update {THREE}",
        ),
        "retag": (f"Update {THREE}\n\n{RETAGGED}", REGISTER.replace(E3, RETAGGED), f"Update {THREE}"),
        "retire": (f"Retire {TWO}: declined\n", REGISTER.replace(f"{E2}\n", ""), f"Retire {TWO}"),
        "retire the last": (
            f"Retire {THREE}: duplicate\n", REGISTER.replace(f"\n{E3}", ""), f"Retire {THREE}",
        ),
        "set after the last key line": (
            f"Set {ONE} Theme: drafts\n",
            REGISTER.replace(f"After: {TWO}\n", f"After: {TWO}\nTheme: drafts\n"), f"Update {ONE}",
        ),
        "set after the prose": (
            f"Set {TWO} Priority: high\n",
            REGISTER.replace("on two lines.\n", "on two lines.\nPriority: high\n"), f"Update {TWO}",
        ),
        "set in place": (
            f"Set {THREE} Priority: high\n",
            REGISTER.replace("Priority: low", "Priority: high"), f"Update {THREE}",
        ),
        "set an issue": (
            f"Set {THREE} Issue: #12, #15\n", f"{REGISTER}Issue: #12, #15\n", f"Update {THREE}",
        ),
        "remove a line": (
            f"Set {THREE} Priority:\n", REGISTER.replace("Priority: low\n", ""), f"Update {THREE}",
        ),
        "two lines of one entry": (
            f"Set {THREE} Priority:\nSet {THREE} Theme: drafts\n",
            REGISTER.replace("Priority: low\n", "Theme: drafts\n"), f"Update {THREE}",
        ),
    }  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("name", OPERATIONS)
    def test_each_operation_writes_its_text_and_nothing_else(tmp_path: Path, capsys, name) -> None:
        """R1: each operation gives the register's expected text, byte for byte, as one commit of the
        register alone on the base branch."""
        edit, expected, subject = OPERATIONS[name]
        assert expected != REGISTER, "the case changes something"
        root = _repo(tmp_path)
        head = _git(root, "rev-parse", "HEAD")
        code, out = _from(root, capsys, edit)
        assert code == 0, out
        assert _register(root) == expected
        assert _git(root, "log", "-1", "--format=%s") == subject == out["commit"]
        assert _git(root, "rev-parse", "HEAD~1") == head
        assert _git(root, "show", "--name-only", "--format=", "HEAD") == INBOX
        assert _git(root, "status", "--porcelain") == ""


    @pytest.mark.portable
    def test_set_reads_a_key_line_as_the_register_does(tmp_path: Path, capsys) -> None:
        """R1: a `Theme:` in a fenced example is no key line, nor is one past a line that ends the
        entry: `Set` leaves both and writes where `parse_entries()` reads."""
        entry = f"## [{ONE}] [idea] One\n\nProse.\n\n```\nTheme: an example\n```\n\n# Aside\n\nTheme: x\n"
        root = _repo(tmp_path, HEAD + entry)
        code, out = _from(root, capsys, f"Set {ONE} Theme: drafts\n")
        assert code == 0, out
        assert _register(root) == HEAD + entry.replace("```\n\n# Aside", "```\nTheme: drafts\n\n# Aside")
        assert sdlc.inbox_entries(root)[0]["fields"] == {"Theme": "drafts"}


    @pytest.mark.portable
    def test_a_registers_own_line_endings_are_kept(tmp_path: Path, capsys) -> None:
        """R1: a register committed with CRLF keeps every line it had, and what is added ends its
        lines the same way."""
        root = _repo(tmp_path)
        _git(root, "config", "core.autocrlf", "false")
        (root / INBOX).write_bytes(REGISTER.replace("\n", "\r\n").encode("utf-8"))
        _git(root, "commit", "-qam", "CRLF")
        code, out = _from(root, capsys, f"Set {TWO} Theme: drafts\n\n{FILED}")
        assert code == 0, out
        themed = REGISTER.replace("on two lines.\n", "on two lines.\nTheme: drafts\n")
        assert _register(root) == f"{themed}\n{FILED}".replace("\n", "\r\n")


    # ---------------------------------------------------------------- R2: the commit a hand edit gives

    BY_HAND = {
        "File": (FILED, f"{REGISTER}\n{FILED}", {}),
        "Update": (f"Update {ONE}\n\n{LATER}", REGISTER.replace(E1, LATER), {}),
        "Retire a bug": (
            f"Retire {THREE}: wontfix\n", REGISTER.replace(f"\n{E3}", ""),
            {"reasons": [f"{THREE}=wontfix"]},
        ),
        "Retire an idea": (
            f"Retire {TWO}: superseded\n", REGISTER.replace(f"{E2}\n", ""),
            {"reasons": [f"{TWO}=superseded"]},
        ),
        "File and retire": (
            f"Retire {THREE}: duplicate\nRetire {ONE}: declined\n\n{FILED}",
            f"{HEAD}{E2}\n{FILED}", {"reasons": [f"{ONE}=declined", f"{THREE}=duplicate"]},
        ),
        "Triage": (FILED, f"{REGISTER}\n{FILED}", {}),
    }  # fmt: skip
    VERDICTS = {"triaged": ["60=wontfix", "61=resolved:014-save-drafts"], "whys": ["60=Out of scope"]}


    @pytest.mark.portable
    @pytest.mark.parametrize("name", BY_HAND)
    def test_a_commit_is_the_one_a_hand_edit_gives(tmp_path: Path, capsys, name) -> None:
        """R2: the same edit through `--from` and by hand gives the same tree and the same message,
        subject, `Reason` lines and trailers."""
        edit, text, hand = BY_HAND[name]
        said = VERDICTS if name == "Triage" else {}
        made = {}
        for form in ("from", "hand"):
            root = _repo(tmp_path, name=form)
            if form == "from":
                code, out = _from(root, capsys, edit, **said)
            else:
                (root / INBOX).write_text(text, encoding="utf-8", newline="\n")
                capsys.readouterr()
                code = sdlc.cmd_inbox_commit(root, **hand, **said)
                out = json.loads(capsys.readouterr().out)
            assert code == 0, out
            made[form] = (_git(root, "rev-parse", "HEAD^{tree}"), _git(root, "log", "-1", "--format=%B"))
        assert made["from"] == made["hand"]
        message = made["from"][1]
        if name == "Retire a bug":
            assert f"Sdlc-Retired: {THREE} severity=high reported=2026-10-03 reason=wontfix" in message
        if name == "Retire an idea":
            assert f"Reason {TWO}: superseded" in message
        if name == "Triage":
            assert message.startswith(f"File {NEW}; Triage #60, #61")
            assert "Sdlc-Triaged: #61 verdict=resolved ref=014-save-drafts" in message


    # ---------------------------------------------------------------- R3: a mix, one commit


    @pytest.mark.portable
    def test_a_mix_of_operations_is_one_commit(tmp_path: Path, capsys) -> None:
        """R3: three themes and a new entry in one file are one commit, its subject naming each."""
        root = _repo(tmp_path)
        head = _git(root, "rev-parse", "HEAD")
        sets = "".join(f"Set {i} Theme: drafts\n" for i in (THREE, ONE, TWO))
        code, out = _from(root, capsys, f"# 2026-10-05\n\n> Themes.\n\n{sets}\n{FILED}")
        assert code == 0, out
        assert _git(root, "log", "--format=%s", f"{head}..HEAD") == (
            f"File {NEW}; Update {ONE}, {TWO}, {THREE}"
        )
        assert [e["fields"].get("Theme") for e in sdlc.inbox_entries(root)] == ["drafts"] * 4


    # ---------------------------------------------------------------- R4, R5: what is refused

    REFUSED = {
        "files an id already there": (FILED.replace(NEW, TWO), f"{TWO} is already in the register"),
        "updates an id that isn't": (f"Update {NEW}\n\n{FILED}", f"{NEW} isn't in the register"),
        "sets an id that isn't": (f"Set {NEW} Theme: x\n", f"{NEW} isn't in the register"),
        "retires an id that isn't": (f"Retire {NEW}: declined\n", f"{NEW} isn't in the register"),
        "an update that changes nothing": (f"Update {TWO}\n\n{E2}", f"{TWO}: the update changes noth"),
        "a set that changes nothing": (f"Set {THREE} Priority: low\n", f"{THREE}: `Set` changes noth"),
        "removes a line it lacks": (f"Set {TWO} Theme:\n", f"{TWO}: `Set` changes nothing"),
        "one id retired and set": (
            f"Retire {TWO}: declined\nSet {TWO} Theme: x\n", f"{TWO} is named by two operations",
        ),
        "one id updated and set": (
            f"Update {TWO}\nSet {TWO} Theme: x\n\n{E2}z\n", f"{TWO} is named by two operations",
        ),
        "one id retired and filed": (
            f"Retire {TWO}: declined\n\n{E2}", f"{TWO} is named by two operations",
        ),
        "one id retired twice": (
            f"Retire {TWO}: declined\nRetire {TWO}: duplicate\n", f"{TWO} is named by two operations",
        ),
        "one line set twice": (
            f"Set {TWO} Theme: x\nSet {TWO} Theme: y\n", f"line 2: {TWO}'s Theme: is set twice",
        ),
        "an id held twice": (f"{FILED}\n{FILED}", f"{NEW} is held twice"),
        "a retirement with no reason": (f"Retire {TWO}:\n", f"{TWO} is removed with no reason"),
        "an update with no entry": (f"Update {TWO}\n", f"line 1: `Update {TWO}` has no entry below"),
        "a line that can't be set": (f"Set {TWO} Severity: low\n", "line 1: Set takes Priority, Theme"),
        "an issue line removed": (f"Set {TWO} Issue:\n", "line 1: Issue: needs a value"),
        "a stray line": (f"File this one.\n\n{FILED}", "line 1: "),
        "nothing to do": ("# Only a title\n", "names nothing to file, change or retire"),
        # R5: text that wouldn't read back whole.
        "a heading in the body": (f"{FILED}\n# Why\n\nMore.\n", f"line 6: {NEW}: a line starting with `#`"),
        "a heading with no space": (f"{FILED}##[{TWO}] [idea] Hidden\n", f"line 5: {NEW}: a line start"),
        "a key line given twice": (f"{FILED}Theme: other\n", f"line 5: {NEW}: a second `Theme:` line"),
        "a fence left open": (f"{FILED}\n```\ncode\n", f"line 6: {NEW}: the fence opened here is never"),
    }  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("name", REFUSED)
    def test_what_doesnt_fit_is_refused_and_nothing_written(tmp_path: Path, capsys, name) -> None:
        """R4, R5: an operation that doesn't fit the register, and text that wouldn't read back whole,
        are refused by name, with `HEAD`, the index and the register's bytes as they were."""
        edit, said = REFUSED[name]
        root = _repo(tmp_path)
        before = _state(root)
        code, out = _from(root, capsys, edit)
        assert code == 1, out
        assert any(said in r for r in out["refusals"]), out["refusals"]
        assert _state(root) == before and out["done"] == []


    @pytest.mark.portable
    def test_a_fenced_heading_is_the_entrys_own_text(tmp_path: Path, capsys) -> None:
        """R5: an entry whose fenced example holds a `## ` line files whole, and every other entry
        reads as it did."""
        root = _repo(tmp_path)
        was = sdlc.inbox_entries(root)
        entry = (
            f"## [{NEW}] [idea] Show an example\n\nBefore.\n\n```\n## [2026-10-09-1] [idea] No entry\n"
            "Theme: none\n# nor this\n```\n\nAfter it.\nTheme: docs\n"
        )
        code, out = _from(root, capsys, entry)
        assert code == 0, out
        now = sdlc.inbox_entries(root)
        assert now[:-1] == was and _register(root) == f"{REGISTER}\n{entry}"
        assert now[-1]["id"] == NEW and now[-1]["text"] == ["Before.", "After it."]
        assert now[-1]["fields"] == {"Theme": "docs"}
        code, out = _from(root, capsys, f"Retire {NEW}: declined\n")
        assert code == 0 and _register(root) == REGISTER, "it leaves whole too"


    @pytest.mark.portable
    def test_a_fence_open_in_the_register_never_swallows_an_entry(tmp_path: Path, capsys) -> None:
        """R5: with a fence an older entry left open, what is appended would be read as its code, so
        it is refused rather than filed unseen."""
        root = _repo(tmp_path, f"{REGISTER}\n```\nnever closed\n")
        before = _state(root)
        code, out = _from(root, capsys, FILED)
        assert code == 1 and any(f"{NEW} wouldn't read back" in r for r in out["refusals"]), out
        assert _state(root) == before


    # ---------------------------------------------------------------- R7, R8: whose register it is


    @pytest.mark.portable
    def test_someone_elses_uncommitted_entry_is_never_taken(tmp_path: Path, capsys) -> None:
        """R7: a register another session is still editing is refused, and left as it was."""
        root = _repo(tmp_path)
        (root / INBOX).write_text(f"{REGISTER}\n{E1.replace(ONE, '2026-10-04-1')}", "utf-8", newline="\n")
        before = _state(root)
        code, out = _from(root, capsys, FILED)
        assert code == 1 and any(f"uncommitted changes: {INBOX}" in r for r in out["refusals"]), out
        assert _state(root) == before


    @pytest.mark.portable
    def test_a_worktree_files_into_the_main_checkouts_register(tmp_path: Path, capsys) -> None:
        """R8: from a worktree whose copy is older, the edit lands on what the base branch holds now,
        and the worktree's copy is never touched."""
        root = _repo(tmp_path)
        tree = _tree(root)
        code, out = _from(root, capsys, f"Update {ONE}\n\n{LATER}")
        assert code == 0, out
        old = (tree / INBOX).read_bytes()
        code, out = _from(root, capsys, f"Set {TWO} Theme: drafts\n\n{FILED}", at=tree)
        assert code == 0, out
        themed = REGISTER.replace(E1, LATER).replace("two lines.\n", "two lines.\nTheme: drafts\n")
        assert _register(root) == f"{themed}\n{FILED}"
        assert _git(root, "log", "-1", "--format=%s", "main") == f"File {NEW}; Update {TWO}"
        assert (tree / INBOX).read_bytes() == old
        assert _git(tree, "status", "--porcelain") == _git(root, "status", "--porcelain") == ""


    # ---------------------------------------------------------------- R9, R10: the file's own life


    def test_a_commit_git_refuses_leaves_everything_for_a_rerun(tmp_path: Path, capsys) -> None:
        """R9: a failing `pre-commit` leaves the register, the index and the edit file; the rerun
        commits and removes the file, and a file kept elsewhere is never removed."""
        root = _repo(tmp_path)
        hook = root / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
        hook.chmod(0o755)
        before = _state(root)
        code, out = _from(root, capsys, FILED)
        assert code == 1 and "git commit failed" in out["refusals"][0], out
        assert _state(root) == before and (root / EDITS / "edit.md").is_file()
        hook.unlink()
        assert sdlc.cmd_inbox_commit(root, source=root / EDITS / "edit.md") == 0
        assert not (root / EDITS / "edit.md").exists()
        mine = tmp_path / "mine.md"
        mine.write_text(f"Retire {NEW}: declined\n", encoding="utf-8", newline="\n")
        assert sdlc.cmd_inbox_commit(root, source=mine) == 0 and mine.is_file()


    def test_the_first_register_is_undone_whole(tmp_path: Path, capsys) -> None:
        """R9: with no register before, a commit git refuses leaves none, on disk or in the index."""
        root = _repo(tmp_path, register=None)
        hook = root / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
        hook.chmod(0o755)
        before = _state(root)
        code, out = _from(root, capsys, FILED)
        assert code == 1 and _state(root) == before, out


    @pytest.mark.portable
    @pytest.mark.parametrize("whose", ["host", "plugin"])
    def test_the_first_entry_starts_the_register_from_its_template(tmp_path, capsys, whose) -> None:
        """R10: with no register, it starts from the resolved `inbox.md` template, a host's first."""
        root = _repo(tmp_path, register=None)
        template = (ROOT / "templates" / "inbox.md").read_text(encoding="utf-8")
        if whose == "host":
            template = "# Our inbox\n\n> The host's own words.\n"
            (root / ".sdlc" / "templates").mkdir()
            (root / ".sdlc" / "templates" / "inbox.md").write_text(template, "utf-8", newline="\n")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", "our template")
        code, out = _from(root, capsys, FILED)
        assert code == 0, out
        assert _register(root) == f"{template}\n{FILED}"


    @pytest.mark.portable
    def test_a_file_that_isnt_there_is_refused(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path)
        before = _state(root)
        assert sdlc.cmd_inbox_commit(root, source=root / EDITS / "none.md") == 1
        out = json.loads(capsys.readouterr().out)
        assert any("none.md can't be read" in r for r in out["refusals"]), out
        assert _state(root) == before
    EOF
    uv run --quiet --group dev pytest -q tests/test_register_edits.py 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_register_edits.py::test_the_first_register_is_undone_whole
    FAILED tests/test_register_edits.py::test_the_first_entry_starts_the_register_from_its_template[host]
    FAILED tests/test_register_edits.py::test_the_first_entry_starts_the_register_from_its_template[plugin]
    FAILED tests/test_register_edits.py::test_a_file_that_isnt_there_is_refused
    53 failed in 4.02s

### Call 40

Command:
    cat > scripts/register_file.py <<'EOF'
    """register_file — the register kept as a file, `.sdlc/work/inbox.md`: the one code that reads or
    writes that file, and today's one backend.

    Every caller reaches it through `sdlc.register_of()`, which chooses the backend: the readers
    (`inbox_entries()` and what lists entries), `entries`, `inbox-commit`, `retro-commit` and close,
    which the factory's landing goes through. A second backend is a sibling of this file with the same
    four calls, and no edit to a caller:

    - `read(root, at=None)`: the entries as written, in the shape `sdlc.parse_entries()` reads, as they
      are now or at a commit; None when there is no register there. It raises `OSError` or
      `UnicodeDecodeError` for one it can't read.
    - `plan(home, edits, at=None, landing=False)`: what `edits` (`sdlc.register_edits()`) make of the
      register `read()` gives, writing nothing. A caller reads only the ids it `file`s, `update`s and
      `retire`s, those `gone` and `skipped` and in a `clash`, its `refusals`, and the entries `before`
      and `after` as `parse_entries()` gives them; the rest is this module's own. An edit that doesn't
      fit is refused. With `landing`, as close asks, a rerun is read as one: an entry already gone is
      `gone`, one filed already word for word is `skipped`, and one filed with other text is a `clash`.
    - `write(home, plan)`: make the plan the current register: `(undo, None)`, `undo` putting back what
      was there, or `(None, why)` when it changed since the plan read it.
    - `files(plan)`: what the caller's commit must hold, text by path.

    What is true of any backend stays with its callers: the lock, what an entry must hold
    (`entry_problems()`), the reasons, what an open change claims, and the commit. An edit touches its
    own entry's lines and leaves every other byte, a line's ending included.

    `sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
    after, as it does `closing.py`, so a test's stand-in reaches it; `tests/test_modules.py` holds the
    line between the two. This repo lists the file in `[review] sensitive`: close files through it.
    """

    from __future__ import annotations

    import subprocess
    from collections.abc import Callable
    from pathlib import Path

    # Bound by `sdlc.py` right after it loads this file.
    sdlc = None


    def read(root: Path, at: str | None = None) -> str | None:
        """The register's text in checkout `root`, or at the commit `at`, no line ending translated;
        None when there is none."""
        if at is None:
            path = sdlc.register_path(sdlc.work_dir(root))
            return path.read_bytes().decode("utf-8") if path.is_file() else None
        shown = subprocess.run(
            ["git", "-C", str(root), "show", f"{at}:{_rel(root)}"],
            capture_output=True, env=sdlc.git_env(),
        )  # fmt: skip
        return shown.stdout.decode("utf-8") if shown.returncode == 0 else None


    def files(plan: dict) -> dict[str, str]:
        """The register's path and its text as planned; {} when there was none and still isn't."""
        absent = plan["was"] is None and not plan["text"]
        return {} if absent else {plan["path"]: plan["text"]}


    def write(home: Path, plan: dict) -> tuple[Callable[[], None] | None, str | None]:
        """Write the planned text to the working copy, unless it changed since `plan()` read it."""
        path, was, text = sdlc.register_path(sdlc.work_dir(home)), plan["was"], plan["text"]
        if read(home) != was:
            return None, "it changed while it was being read"
        if text == (was or ""):
            return (lambda: None), None

        def undo() -> None:
            if was is None:
                path.unlink(missing_ok=True)
            else:
                path.write_text(was, encoding="utf-8", newline="\n")

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return undo, None


    def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
        """What `edits` make of the register, now or at the commit `at`, as this module's docstring
        says. Retirements go first, then changes in place, then new entries at the end, in the order
        given; the first entry of all starts the file from its template, but in a landing."""
        was = read(home, at)
        text = was or ""
        if was is None and edits["file"] and not landing:
            text = sdlc.template_path(home, sdlc.INBOX)[0].read_text(encoding="utf-8")
        out: dict = {"file": [], "update": [], "retire": [], "gone": [], "skipped": [], "clash": [],
                     "refusals": [], "before": sdlc.parse_entries(text),
                     "path": _rel(home), "was": was}  # fmt: skip
        eol = "\r\n" if "\r\n" in text else "\n"
        lines = text.splitlines(keepends=True)
        there = _spans(lines)
        for i in edits["retire"]:
            if i in there:
                lines = _remove(lines, *_spans(lines)[i])
                out["retire"].append(i)
            else:
                out["gone"].append(i)
        for i in edits["update"]:
            if i in there:
                made = _replace(lines, *_spans(lines)[i], edits["chunks"][i].replace("\n", eol))
                _changed(out, i, lines != made, f"{i}: the update changes nothing")
                lines = made
            else:
                out["gone"].append(i)
        for i, key, value in edits["set"]:
            if i in there:
                made = _set(lines, *_spans(lines)[i], key, value, eol)
                _changed(out, i, lines != made, f"{i}: `Set` changes nothing: {key}: is that already")
                lines = made
            else:
                out["gone"].append(i)
        left = _spans(lines)
        for i in edits["file"]:
            chunk = edits["chunks"].get(i, "")
            if i not in left:
                lines = _append(lines, chunk.replace("\n", eol), eol)
                out["file"].append(i)
            elif landing and _plain("".join(lines[slice(*left[i])])) == chunk:
                out["skipped"].append(i)
            else:
                out["clash"].append(i)
        out["text"] = "".join(lines)
        out["after"] = sdlc.parse_entries(out["text"])
        out["refusals"] += _refusals(out, edits, landing)
        return out


    def _refusals(out: dict, edits: dict, landing: bool) -> list[str]:
        """Why a plan can't stand: an id taken or missing, and, but in a landing, an entry that
        wouldn't read back as its edit gives it, under a fence the register left open, say."""
        if landing:
            return [
                f"{sdlc.ENTRIES} holds {i}, which the register holds with other text: give the held "
                "entry a new id from `next-entry`"
                for i in out["clash"]
            ]
        found = [f"{i} isn't in the register" for i in dict.fromkeys(out["gone"])]
        found += [f"{i} is already in the register: take a new id from `next-entry`"
                  for i in out["clash"]]  # fmt: skip
        if found or out["refusals"]:
            return found
        now = {e["id"]: sdlc._as_written(e) for e in out["after"]}
        lost = [i for i in out["retire"] if i in now]
        for i in (*edits["file"], *edits["update"]):
            given = sdlc.parse_entries(edits["chunks"][i])
            if not given or now.get(i) != sdlc._as_written(given[0]):
                lost.append(i)
        lost += [i for i, key, value in edits["set"]
                 if i not in now or now[i]["fields"].get(key, "") != value]  # fmt: skip
        return [
            f"{i} wouldn't read back as given: the register uses its id twice, or leaves a fence "
            "open above it"
            for i in dict.fromkeys(lost)
        ]


    def _changed(out: dict, ident: str, moved: bool, why: str) -> None:
        """Record that an edit changed entry `ident`, or refuse one that changed nothing."""
        if not moved:
            out["refusals"].append(why)
        elif ident not in out["update"]:
            out["update"].append(ident)


    def _rel(root: Path) -> str:
        """The register's path in the repo, as git names it."""
        return f"{sdlc.work_rel(root)}/{sdlc.INBOX}"


    def _spans(lines: list[str]) -> dict[str, tuple[int, int]]:
        """Each entry's lines by its id, the last of an id used twice."""
        return {i: (start, end) for i, start, end in sdlc._entry_spans(lines)}


    def _plain(text: str) -> str:
        """An entry's text as an edit gives it: `\\n` line endings, and no blank line after it."""
        return text.replace("\r\n", "\n").rstrip("\n") + "\n"


    def _append(lines: list[str], chunk: str, eol: str) -> list[str]:
        """`lines` with an entry after the last one, one blank line between."""
        text = "".join(lines).rstrip("\r\n")
        return f"{text}{eol * 2 if text else ''}{chunk}".splitlines(keepends=True)


    def _replace(lines: list[str], start: int, end: int, chunk: str) -> list[str]:
        """`lines` with an entry's text replaced where it stands, the gap after it as it was."""
        old = "".join(lines[start:end])
        gap = old[len(old.rstrip("\r\n")) :]
        return lines[:start] + (chunk.rstrip("\r\n") + gap).splitlines(keepends=True) + lines[end:]


    def _remove(lines: list[str], start: int, end: int) -> list[str]:
        """`lines` without an entry: no blank line left trailing the one before it when it was last."""
        before, after = lines[:start], lines[end:]
        while not after and before and not before[-1].strip():
            before.pop()
        return before + after


    def _set(lines: list[str], start: int, end: int, key: str, value: str, eol: str) -> list[str]:
        """`lines` with an entry's `key:` line replaced where it is, or added after its last key line,
        or after its prose when it has none; with no `value`, without one. A key line is one
        `parse_entries()` reads: outside a fence, and before a `#` line, which ends an entry."""
        keys: list[tuple[int, str]] = []
        last, fenced = start, False
        for n in range(start + 1, end):
            if sdlc.FENCE_RE.match(lines[n]):
                fenced = not fenced
            elif not fenced and lines[n].startswith("#"):
                break
            elif not fenced and (m := sdlc.BODY_RE.match(lines[n].strip())):
                keys.append((n, m.group(1)))
            if lines[n].strip():
                last = n
        mine = [n for n, k in keys if k == key]
        if not value:
            return [line for n, line in enumerate(lines) if n not in mine]
        at = mine[0] if mine else (keys[-1][0] if keys else last) + 1
        head, rest = lines[:at], lines[at + 1 :] if mine else lines[at:]
        head[-1] = head[-1].rstrip("\r\n") + eol
        return [*head, f"{key}: {value}{eol}", *rest]
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    cat > /tmp/s1_553.py <<'EOF'
    import re
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    def sub(old,new,n=1):
        global s
        assert s.count(old)==n,(s.count(old),old[:80])
        s=s.replace(old,new)

    # spans -> list
    a=s.index("def _entry_spans("); b=s.index("# What a change files and retires in the register, held")
    s=s[:a]+'''def _entry_spans(lines: list[str]) -> list[tuple[str, int, int]]:
        """Each entry in a register's or an edit file's lines, in order: its id, and its lines from its
        heading through the line before the next `## ` outside a fence, or the end."""
        spans: list[tuple[str, int, int]] = []
        current: tuple[str, int] | None = None
        fenced = False
        for n, line in enumerate(lines):
            if FENCE_RE.match(line):
                fenced = not fenced
            if fenced or not line.startswith("## "):
                continue
            if current:
                spans.append((*current, n))
            heading = _heading_entry(line.rstrip("\\n"))
            current = (heading["id"], n) if heading else None
        if current:
            spans.append((*current, len(lines)))
        return spans


    '''+s[b:]

    sub('''def held_entries(text: str) -> dict:
        """A change's `entries.md` as close reads it: each `Retire` line before the first entry, as
        (id, reason); each entry's id in order, and its lines (`chunks`) as close appends them; and
        `problems`, what makes the file unreadable (a stray line before the first entry, a `## ` line
        that isn't an entry's heading, an id held twice), each naming its line."""
    ''','''def held_entries(text: str, verb: Callable[[int, str], bool] | None = None) -> dict:
        """A change's `entries.md` as close reads it: each `Retire` line before the first entry, as
        (id, reason); each entry's id in order, and its lines (`chunks`) as close appends them; and
        `problems`, what makes the file unreadable (a stray line before the first entry, a `## ` line
        that isn't an entry's heading, an id held twice), each naming its line. `verb` takes a line
        before the first entry that is no `Retire`, and says whether it is one of its own
        (`edit_file()`); a change's file has none."""
    ''')
    sub('''                out["retire"].append((m.group(1), m.group(2).strip()))
                else:
    ''','''                out["retire"].append((m.group(1), m.group(2).strip()))
                elif verb is None or not verb(n, line.strip()):
    ''')
    sub('''    spans = _entry_spans(lines)
        for i in out["ids"]:
            if i in spans:
                s, e = spans[i]
                out["chunks"][i] = "".join(lines[s:e]).rstrip("\\n") + "\\n"
        return out
    ''','''    for i, start, end in _entry_spans(lines):
            out["chunks"][i] = "".join(lines[start:end]).rstrip("\\n") + "\\n"
        return out


    # An edit file's own lines, beside `Retire`: the entry below that replaces the one of its id, and
    # one line of an entry set, or removed when nothing follows the colon.
    UPDATE_LINE_RE = re.compile(r"^Update (\\d{4}-\\d{2}-\\d{2}-\\d+)$")
    SET_LINE_RE = re.compile(r"^Set (\\d{4}-\\d{2}-\\d{2}-\\d+) ([A-Z][A-Za-z ]*):\\s*(.*)$")
    SETTABLE = ("Priority", "Theme", "Issue")


    def register_edits(
        retire: Iterable[str] = (),
        update: Iterable[str] = (),
        sets: Iterable[tuple[str, str, str]] = (),
        file: Iterable[str] = (),
        chunks: dict[str, str] | None = None,
    ) -> dict:
        """What a backend's `plan()` takes: the ids to retire, update and file, each `(id, key, value)`
        to set, and by id the text of each entry updated or filed. None at all is no edit."""
        return {"retire": list(retire), "update": list(update), "set": list(sets),
                "file": list(file), "chunks": chunks or {}}  # fmt: skip


    def edit_file(text: str) -> dict:
        """An edit file, as `inbox-commit --from` and `retro-commit --from` read it: `edits`
        (`register_edits()`), each retirement's `reasons`, and `problems`, each naming its line or its
        entry. It is a change's `entries.md` (`held_entries()`) with two more lines before the first
        entry: `Update <id>`, whose entry below replaces the one there, and `Set <id> <key>: <value>`,
        a SETTABLE line. Refused here is what no register could take: one id under two operations, and
        text that wouldn't read back whole (`_lost_lines()`)."""
        update: dict[str, int] = {}
        sets: list[tuple[str, str, str]] = []
        problems: list[str] = []

        def verb(n: int, line: str) -> bool:
            if m := UPDATE_LINE_RE.match(line):
                if m.group(1) in update:
                    problems.append(f"line {n}: `{line}` is there twice")
                update[m.group(1)] = n
            elif m := SET_LINE_RE.match(line):
                ident, key, value = m.group(1), m.group(2), m.group(3).strip()
                if key not in SETTABLE:
                    problems.append(f"line {n}: Set takes {', '.join(SETTABLE)}, got {key}:")
                elif key == "Issue" and not value:
                    problems.append(f"line {n}: Issue: needs a value: an entry keeps its issues")
                elif any((i, k) == (ident, key) for i, k, _ in sets):
                    problems.append(f"line {n}: {ident}'s {key}: is set twice")
                else:
                    sets.append((ident, key, value))
            else:
                return False
            return True

        held = held_entries(text, verb)
        problems = held["problems"] + problems + _lost_lines(text)
        problems += [f"line {n}: `Update {i}` has no entry below" for i, n in update.items()
                     if i not in held["chunks"]]  # fmt: skip
        edits = register_edits(
            [i for i, _ in held["retire"]],
            [i for i in update if i in held["chunks"]],
            sets,
            [i for i in held["ids"] if i not in update and i in held["chunks"]],
            held["chunks"],
        )
        named = Counter([*edits["retire"], *update, *edits["file"], *{i for i, _, _ in sets}])
        problems += [f"{i} is named by two operations" for i, n in named.items() if n > 1]
        if not named and not problems:
            problems.append("it names nothing to file, change or retire")
        return {"edits": edits, "reasons": {i: r for i, r in held["retire"] if r}, "problems": problems}


    def _lost_lines(text: str) -> list[str]:
        """What in an edit file's entries `parse_entries()` would drop or misread once they are in the
        register: a line starting with `#`, which ends an entry, a key line given twice, whose second
        is never read, and a fence left open, which takes in every entry after it."""
        found: list[str] = []
        ident, keys, fenced, opened = "", set(), False, 0
        for n, line in enumerate(text.splitlines(), 1):
            if FENCE_RE.match(line):
                fenced, opened = not fenced, n
            elif fenced:
                continue
            elif line.startswith("## "):  # one that isn't an entry's is `held_entries()`' to refuse
                ident, keys = (_heading_entry(line) or {}).get("id", ""), set()
            elif ident and line.startswith("#"):
                found.append(f"line {n}: {ident}: a line starting with `#` ends the entry: fence it")
            elif ident and (m := BODY_RE.match(line.strip())):
                if m.group(1) in keys:
                    found.append(f"line {n}: {ident}: a second `{m.group(1)}:` line is never read")
                keys.add(m.group(1))
        if ident and fenced:
            found.append(f"line {opened}: {ident}: the fence opened here is never closed")
        return found
    ''')

    # inbox-commit
    a=s.index("def cmd_inbox_commit("); b=s.index("def _open_claims(")
    s=s[:a]+'''# Where a filing skill writes its edit file, in the main checkout: one a run, named by its first id,
    # under the reports folder, which ignores itself, and removed once its commit is made.
    REGISTER_EDITS = f"{REPORTS}/register"


    def read_edits(home: Path, source: Path) -> tuple[dict | None, list[str]]:
        """The edit file at `source` (`edit_file()`), and why it can't be used, each naming the file.
        `.sdlc/reports/` is made to ignore itself first (`_reports_dir()`), so the file never counts
        as a stray change."""
        _reports_dir(home)
        try:
            read = edit_file(source.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as e:
            return None, [f"{source} can't be read: {e}"]
        return read, [f"{source.name}: {p}" for p in read["problems"]]


    def drop_edit_file(home: Path, source: Path) -> None:
        """Remove an edit file whose commit is made, when it is under REGISTER_EDITS: a file kept
        anywhere else is the person's. One that won't go is ignored by git and harms nothing."""
        if source.resolve().is_relative_to((home / REGISTER_EDITS).resolve()):
            with suppress(OSError):
                source.unlink()


    def cmd_inbox_commit(
        root: Path,
        reasons: list[str] | None = None,
        triaged: list[str] | None = None,
        whys: list[str] | None = None,
        notes: list[str] | None = None,
        source: Path | None = None,
    ) -> int:
        """File, change and retire entries: one commit of the register alone, on the base branch in the
        main checkout, its subject `File <id>`, `Retire <id>` or `Update <id>` for each entry added,
        removed or changed. Every refusal is found before anything is written, and the whole run holds
        the lock `claim()` takes, so two sessions filing at once keep both entries.

        With `source`, an edit file (`edit_file()`), it makes the edits itself, through the register's
        backend (`register_of()`), on what the main checkout holds, which must have nothing uncommitted;
        so it gives the same commit from a change's worktree, whose own copy it never touches. When git
        refuses the commit, the register and the index are put back and the file is kept; once it is
        made, the file is removed (`drop_edit_file()`). Without `source` it records an edit made to the
        register by hand, from the main checkout alone, or the verdicts by themselves.

        A removed entry needs a reason, one of its kind's RETIRE_REASONS, on the file's `Retire` line
        or as `--reason <id>=<word>`: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
        `Reason <id>:` body line; an entry being built, or a nit an open change takes in
        (`_nit_claims()`), is never removed here. Each `--triaged` verdict adds an `Sdlc-Triaged:`
        trailer, and `Triage #N` to the subject; with nothing else to record, the commit is empty.

        `notes` names the entries this commit files that have design notes (545): once it is made,
        the report's `notes` gives where each goes (`notes_paths()`), for the skill to write, and an id
        it doesn't file is refused. A retired entry's notes are removed after its commit
        (`remove_filed_notes()`). The commit never holds one."""
        home = main_root(root)
        cfg, _, _ = load_config(home)
        report: dict = {"commit": None, "entries": [], "refusals": [], "done": []}
        refusals = report["refusals"]
        in_tree = root.resolve() != home.resolve()
        if in_tree and source is None:
            refusals.append("from a change's worktree, give the edits: inbox-commit --from <file>")
        if in_tree and triaged:
            refusals.append(f"triage's verdicts are recorded from the main checkout ({home})")
        if source is not None and reasons:
            refusals.append("with --from, a reason is on the file's `Retire <id>: <reason>` line")
        state = {"cfg": cfg, "reasons": reasons, "triaged": triaged, "whys": whys,
                 "notes": list(dict.fromkeys(notes or [])), "source": source}  # fmt: skip
        with closing._main_lock(home):
            code = _inbox_commit(home, state, report)
        if source is not None and code == 0:
            drop_edit_file(home, source)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code


    @command(
        "inbox-commit",
        "commit the inbox alone, as File, Retire or Update <id>",
        arg("--from", dest="source", type=Path, metavar="FILE",
            help="the edits to make: entries to file, and Update, Set and Retire lines"),
        arg("--reason", action="append", default=[], help="<id>=<word>, for each entry removed by hand"),
        arg(
            "--triaged",
            action="append",
            default=[],
            help="<N>=<verdict>[:<ref>], for each issue triage closes: " + "|".join(TRIAGE_VERDICTS),
        ),
        arg("--why", action="append", default=[], help="<N>=<one line>, the reason a verdict gives"),
        arg("--notes", action="append", default=[], metavar="ID",
            help="an entry this commit files that has design notes: report where to write them"),
    )  # fmt: skip
    def cli_inbox_commit(root: Path, home: Path, args) -> int:
        return cmd_inbox_commit(root, args.reason, args.triaged, args.why, args.notes, args.source)


    '''+s[b:]

    a=s.index("def _inbox_commit("); b=s.index("# ---------------------------------------------------------------- intake")
    body=s[a:b]
    m1=body.index("    claims: list[tuple[str, str]] | None = None")
    m2=body.index("    if refusals:\n        return 1\n    parts =")
    middle=body[m1:m2]
    new='''def _inbox_commit(home: Path, state: dict, report: dict) -> int:
        """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
        `state` is what the command resolved before taking the lock."""
        cfg, source = state["cfg"], state["source"]
        reasons, triaged, whys = state["reasons"], state["triaged"], state["whys"]
        refusals = report["refusals"]
        register, edits, given = register_of(home), register_edits(), {}
        if source is not None:
            read, why = read_edits(home, source)
            refusals += why
            edits, given = (read["edits"], read["reasons"]) if read else (edits, given)
        for r in reasons or []:
            ident, _, word = r.partition("=")
            given[ident.strip()] = word.strip()
        trunk = cfg["git"]["base"]
        if why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
            refusals.append(why)
        elif _git(home, "branch", "--show-current") != trunk:
            refusals.append(f"the main checkout ({home}) isn't on {trunk}")
        try:
            if source is None and register.read(home) is None:
                raise FileNotFoundError("there is none")
            plan = register.plan(home, edits)
        except (OSError, UnicodeDecodeError) as e:
            refusals.append(f"the register can't be read: {e}")
            return 1
        own = register.files(plan)
        changed = uncommitted(home)
        stray = [p for p in changed if p not in own]
        if source is not None and changed:
            refusals.append(
                f"the main checkout ({home}) has uncommitted changes: " + ", ".join(changed)
            )
        elif stray:
            refusals.append(f"only {_and(own)} may be uncommitted; also changed: " + ", ".join(stray))
        elif source is None and not changed and not triaged:
            refusals.append(f"nothing to record: {_and(own)} is unchanged")
        refusals += plan["refusals"]
        verdicts, why_lines, numbers = _triage_verdicts(triaged or [], whys or [], refusals)

        before = {e["id"]: e for e in parse_entries(register.read(home, "HEAD") or "")}
        after = {e["id"]: e for e in plan["after"]}
        actions: dict[str, list[str]] = {s: [] for s in INBOX_SUBJECTS}
        trailers: list[str] = []
        reason_lines: list[str] = []
        for k in after:
            if k not in before:
                actions["File"].append(k)
            # An edit to a fenced line alone changes nothing `parse_entries()` reads, so the plan says.
            elif _as_written(after[k]) != _as_written(before[k]) or k in plan["update"]:
                actions["Update"].append(k)
        # Each entry filed or changed holds what its skill writes (428); an older one is left alone.
        touched = [after[k] for k in (*actions["File"], *actions["Update"])]
        words = severities(home, cfg) if any(is_bug(e) for e in touched) else []
        for found in entry_problems(touched, words, plan["after"]).values():
            refusals.extend(found)
    '''+middle+'''    if refusals:
            return 1
        parts = [f"{s} {', '.join(i)}" for s, i in actions.items() if i]
        if numbers:
            parts.append(f"{TRIAGE_SUBJECT} " + ", ".join(f"#{n}" for n in numbers))
        subject = "; ".join(parts)
        if not subject:
            refusals.append(f"nothing to record: {_and(own)} changed, but no entry did")
            return 1
        report["commit"] = subject
        report["entries"] = [{"action": s, "id": i} for s, found in actions.items() for i in found]
        report["triaged"] = numbers
        trailers += verdicts
        body = why_lines + reason_lines
        message = ["-m", subject] + (["-m", "\\n".join(body)] if body else [])
        message += ["-m", "\\n".join(trailers)] if trailers else []
        steps = [["add", "--", *own], ["commit", "-q", *message, "--", *own]]
        if source is None and not changed:
            steps = [["commit", "-q", "--allow-empty", *message]]
        undo, why = register.write(home, plan)
        if why:
            refusals.append(f"the register wasn't written: {why}")
            return 1
        for args in steps:
            made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8", env=git_env()
            )
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                if source is not None:
                    undo()
                    _git(home, "reset", "-q", "--", *own)
                return 1
        report["done"].append("commit")
        report["sha"] = _git(home, "rev-parse", "--short", "HEAD")
        report.update(remove_filed_notes(home, actions["Retire"]))
        if state["notes"]:
            report["notes"] = notes_paths(home, state["notes"])
        return 0


    def uncommitted(home: Path) -> list[str]:
        """Every path in `home` that git shows as changed or untracked, ignored ones left out, sorted:
        by name, since porcelain's columns don't survive `_git()`'s strip."""
        names = ("-c", "core.quotePath=false")
        tracked = _git(home, *names, "diff", "--name-only", "HEAD") or ""
        untracked = _git(home, *names, "ls-files", "--others", "--exclude-standard") or ""
        return sorted({p for p in (*tracked.splitlines(), *untracked.splitlines()) if p})


    '''
    s=s[:a]+new+s[b:]
    sub('''        elif k not in given:
                refusals.append(f"{k} is removed with no reason: give --reason {k}=<word>")
            elif given[k] not in allowed:
                refusals.append(
                    f"--reason {k}={given[k]}: a{'n' if kind == 'idea' else ''} {kind}'s reason is "
                    f"one of {'|'.join(allowed)}"
                )
    ''','''        elif k not in given:
                ask = f"--reason {k}=<word>" if source is None else f"`Retire {k}: <reason>`"
                refusals.append(f"{k} is removed with no reason: give {ask}")
            elif given[k] not in allowed:
                said = f"--reason {k}={given[k]}" if source is None else f"Retire {k}: {given[k]}"
                refusals.append(
                    f"{said}: a{'n' if kind == 'idea' else ''} {kind}'s reason is one of "
                    f"{'|'.join(allowed)}"
                )
    ''')
    sub('''    unused = [k for k in given if k not in actions["Retire"]]
    ''','''    unused = [k for k in given if k not in actions["Retire"]] if source is None else []
    ''')

    # loading
    sub('''closing = _load_closing()
    ''','''closing = _load_closing()


    def _load_register_file():
        """`scripts/register_file.py`, the register kept as a file, bound like closing: the one code
        that reads or writes it, apart so `[review] sensitive` can name it."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_register_file", PLUGIN_DIR / "scripts" / "register_file.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
        return mod


    register_file = _load_register_file()


    def register_of(root: Path):
        """The backend that holds the register of the repo `root` is in, with the four calls
        `scripts/register_file.py`'s docstring gives: the one place one is chosen."""
        return register_file
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/s1_553.py && sed -n 1,60p scripts/sdlc.py | grep -n import; grep -n "^from\|^import" scripts/sdlc.py; grep -n "def _and" -A8 scripts/sdlc.py
Exit: 0
Output:
    64:import time
    65:import tomllib
    66:import unicodedata
    67:from collections import Counter
    68:from collections.abc import Callable, Iterator
    69:from contextlib import contextmanager, nullcontext, suppress
    70:from datetime import UTC, date, datetime, timedelta
    71:from functools import partial
    72:from pathlib import Path, PurePosixPath, PureWindowsPath
    74:import frontmatter
    75:import yaml
    12988:def _and(names: list[str]) -> str:
    12989-    """`A`, `A and B`, `A, B and C`."""
    12990-    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"
    12991-
    12992-
    12993-def _issues(numbers: list[int]) -> str:
    12994-    """`#1`, `#1 and #2`, `#1, #2 and #3`, each number once."""
    12995-    return _and([f"#{n}" for n in sorted(set(numbers))])
    12996-

### Call 42

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    s=s.replace("from collections.abc import Callable, Iterator\n","from collections.abc import Callable, Iterable, Iterator\n",1)
    assert s.count("    own = register.files(plan)\n")==1
    s=s.replace("    own = register.files(plan)\n","    own = list(register.files(plan))\n")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev ruff format scripts tests/test_register_edits.py; uv run --quiet --group dev ruff check scripts tests/test_register_edits.py; uv run --quiet --group dev pytest -q tests/test_register_edits.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -60
Exit: 0
Output:
        |

    E501 Line too long (101 > 100)
       --> tests/test_register_edits.py:300:101
        |
    298 |     "a heading with no space": (f"{FILED}##[{TWO}] [idea] Hidden\n", f"line 5: {NEW}: a line start"),
    299 |     "a key line given twice": (f"{FILED}Theme: other\n", f"line 5: {NEW}: a second `Theme:` line"),
    300 |     "a fence left open": (f"{FILED}\n```\ncode\n", f"line 6: {NEW}: the fence opened here is never"),
        |                                                                                                     ^
    301 | }  # fmt: skip
        |

    Found 6 errors.
    [*] 2 fixable with `--fix`.
    E               KeyError: '2026-10-02-1'
    E               KeyError: '2026-10-02-1'
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[one id retired and set]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[one id retired twice]
    2 failed, 51 passed in 8.20s
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 43

Command:
    python3 - <<'EOF'
    p="scripts/register_file.py"; s=open(p,encoding="utf-8").read()
    s=s.replace("    there = _spans(lines)\n","",1)
    assert s.count("        if i in there:\n")==3
    s=s.replace("        if i in there:\n","        if span := _spans(lines).get(i):\n")
    s=s.replace("*_spans(lines)[i]","*span")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('help="<id>=<word>, for each entry removed by hand"','help="<id>=<word>, for one removed by hand"')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    p="tests/test_register_edits.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('''(f"{FILED}\\n# Why\\n\\nMore.\\n", f"line 6: {NEW}: a line starting with `#`")''','''(f"{FILED}\\n# Why\\n\\nMore.\\n", f"line 6: {NEW}: a line starting")''')
    s=s.replace("Hidden\\n\", f\"line 5: {NEW}: a line start\")","Hidden\\n\", f\"line 5: {NEW}: a line\")")
    s=s.replace("the fence opened here is never\")","the fence opened here\")")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev ruff check --select E501 scripts tests/test_register_edits.py; uv run --quiet --group dev pytest -q tests/test_register_edits.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Output:
    All checks passed!
    53 passed in 7.37s

### Call 44

Command:
    python3 - <<'EOF'
    p="tests/test_register_edits.py"; s=open(p,encoding="utf-8").read()
    s+='''

    # ---------------------------------------------------------------- R11: `entries`


    def _entries(at: Path, capsys, *ids: str) -> tuple[int, str]:
        capsys.readouterr()
        code = sdlc.cmd_entries(at, list(ids))
        return code, capsys.readouterr().out


    @pytest.mark.portable
    def test_entries_prints_the_main_checkouts_entries_as_written(tmp_path: Path, capsys) -> None:
        """R11: all of them or those named, byte for byte and in the register's order, from any
        checkout; an unknown id prints nothing and exits 1; nothing is written."""
        fenced = f"## [{NEW}] [idea] Example\\n\\nSay.\\n\\n```\\n## [2026-10-09-1] [idea] No\\n```\\n"
        root = _repo(tmp_path, f"{REGISTER}\\n{fenced}")
        tree = _tree(root)
        code, out = _from(root, capsys, f"Update {ONE}\\n\\n{LATER}")
        assert code == 0, out
        before = _state(root)
        for at in (root, tree):
            assert _entries(at, capsys) == (0, f"{LATER}\\n\\n{E2}\\n{E3}\\n{fenced}")
            assert _entries(at, capsys, NEW, ONE) == (0, f"{LATER}\\n\\n{fenced}")
            assert _entries(at, capsys, ONE, "2026-10-09-1") == (1, "")
        assert _state(root) == before
        assert _entries(_repo(tmp_path, register=None, name="bare"), capsys) == (0, "")


    @pytest.mark.portable
    def test_config_names_where_an_edit_file_goes(tmp_path: Path, capsys) -> None:
        """R11, R8: `work.edits` is the main checkout's folder from every checkout, and `config` makes
        nothing."""
        root = _repo(tmp_path)
        for at in (root, _tree(root)):
            sdlc.cmd_config(at)
            said = Path(json.loads(capsys.readouterr().out)["work"]["edits"])
            assert said.is_absolute() and said == sdlc.main_root(root) / EDITS
        assert not (root / ".sdlc" / "reports").exists()
    '''
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_register_edits.py -k "entries_prints or config_names" 2>&1 | grep -E "^E  |passed|failed" | head -5
    python3 - <<'EOF'
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    def sub(old,new,n=1):
        global s
        assert s.count(old)==n,(s.count(old),old[:90])
        s=s.replace(old,new)
    sub('''            "notes": str(home / run_records.FILED_NOTES),
            },
    ''','''            "notes": str(home / run_records.FILED_NOTES),
                # Where a filing skill writes its edit file, for `--from`: the main checkout's too.
                "edits": str(home / REGISTER_EDITS),
            },
    ''')
    sub('''        # The file entries go in, `.sdlc/work/inbox.md`, named so a skill never starts a second
            # register beside the one being read.
    ''','''        # `register` is where the entries are, `.sdlc/work/inbox.md`, to name in a question or a
            # refusal: a skill reads them with `entries` and files them with `inbox-commit --from`.
    ''')
    sub('''def _open_claims(home: Path) -> list[tuple[str, str]]:
    ''','''def cmd_entries(root: Path, ids: list[str]) -> int:
        """The main checkout's register entries exactly as written, all or those `ids` names, in the
        register's order, from any checkout, so a skill drafts an edit on what the base branch holds.
        An id it doesn't hold prints nothing and exits 1. Writes nothing."""
        home = main_root(root)
        lines = (register_of(home).read(home) or "").splitlines(keepends=True)
        spans = _entry_spans(lines)
        if missing := [i for i in ids if i not in {ident for ident, _, _ in spans}]:
            print(f"⚠  the register has no entry {_and(missing)}", file=sys.stderr)
            return 1
        for ident, start, end in spans:
            if not ids or ident in ids:
                sys.stdout.write("".join(lines[start:end]))
        return 0


    @command(
        "entries",
        "the main checkout's inbox entries exactly as written; writes nothing",
        arg("ids", nargs="*", help="these entries alone, e.g. 2026-10-01-2"),
    )
    def cli_entries(root: Path, home: Path, args) -> int:
        return cmd_entries(root, args.ids)


    def _open_claims(home: Path) -> list[tuple[str, str]]:
    ''')
    sub('''"undone", "bugs", "inbox-commit", "intake",
    ''','''"undone", "bugs", "entries", "inbox-commit", "intake",
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_register_edits.py -k "entries_prints or config_names" 2>&1 | grep -E "^E  |passed|failed" | head -5; grep -n '"undone", "bugs"' -A2 scripts/sdlc.py
Exit: 0
Output:
    E       AttributeError: module 'sdlc_register_edits' has no attribute 'cmd_entries'. Did you mean: 'bug_entries'?
    E           KeyError: 'edits'
    2 failed, 53 deselected in 0.51s
    2 passed, 53 deselected in 0.67s
    140:    "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit", "intake",
    141-    "closes", "preflight", "mark-triaged", "needs-info", "next-entry", "nits", "groups", "checks",
    142-    "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base", "resolve",

### Call 45

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    def sub(old,new,n=1):
        global s
        assert s.count(old)==n,(s.count(old),old[:90])
        s=s.replace(old,new)
    sub('''"bugs", "entries", "inbox-commit", "intake",
        "closes", "preflight",''','''"bugs", "entries", "inbox-commit",
        "intake", "closes", "preflight",''')
    sub('''    Fenced lines are skipped, so a template's example is never an entry. A file that can't be read
        holds none: `nit_entries()` says why."""
        path = register_path(work_dir(root))
        try:
            text = path.read_text(encoding="utf-8") if path.is_file() else ""
        except (OSError, UnicodeDecodeError):
            return []
        return parse_entries(text)
    ''','''    Fenced lines are skipped, so a template's example is never an entry. A register that can't be
        read holds none: `nit_entries()` says why."""
        try:
            return parse_entries(register_of(root).read(root) or "")
        except (OSError, UnicodeDecodeError):
            return []
    ''')
    sub('''    """Every entry in the register (`register_path()`): its id''','''    """Every entry in the register (`register_of()`): its id''')
    sub('''    path = register_path(work_dir(root))
        try:
            if path.is_file():
                path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
    ''','''    try:
            register_of(root).read(root)
        except (OSError, UnicodeDecodeError) as e:
    ''')
    sub('''        # The register, and what each change there holds to file at close (`ENTRIES`).
            for path in [work_dir(checkout) / INBOX, *work_dir(checkout).glob(f"*/{ENTRIES}")]:
                try:
                    texts.append(path.read_text(encoding="utf-8"))
                except (OSError, UnicodeDecodeError):
                    continue
    ''','''        texts += _register_texts(checkout)
    ''')
    sub('''def next_entry_ids(home: Path, day: str, count: int = 1) -> list[str]:
    ''','''def _register_texts(checkout: Path) -> list[str]:
        """What `checkout` holds of the register, uncommitted edits included: its own, and each
        change's `entries.md` there, which close files. One that can't be read is left out."""
        held = sorted(work_dir(checkout).glob(f"*/{ENTRIES}"))
        readers = [lambda: register_of(checkout).read(checkout) or ""]
        readers += [partial(path.read_text, encoding="utf-8") for path in held]
        texts = []
        for read in readers:
            with suppress(OSError, UnicodeDecodeError):
                texts.append(read())
        return texts


    def next_entry_ids(home: Path, day: str, count: int = 1) -> list[str]:
    ''')
    sub('''    register = f"{work_rel(home)}/{register_path(work_dir(home)).name}"
        texts = [_git(home, "show", f"{trunk}:{register}") or ""] if trunk else []
        if not committed_only:
            for checkout in dict.fromkeys([home, *(p for p, _ in worktrees(home))]):
                # The register, and each change's held entries: a seed split off at ship is its
                # issue's record from then, filed at close.
                work = work_dir(checkout)
                for path in [register_path(work), *sorted(work.glob(f"*/{ENTRIES}"))]:
                    try:
                        texts.append(path.read_text(encoding="utf-8"))
                    except (OSError, UnicodeDecodeError):
                        continue
    ''','''    register = f"{work_rel(home)}/{register_path(work_dir(home)).name}"
        texts = [register_of(home).read(home, trunk) or ""] if trunk else []
        if not committed_only:
            for checkout in dict.fromkeys([home, *(p for p, _ in worktrees(home))]):
                # Held entries too: a seed split off at ship is its issue's record from then.
                texts += _register_texts(checkout)
    ''')
    # ship
    sub('''    ideas = register_path(path.parent)
        seeds: dict[str, list[int]] = {idea: _seed_lines(ideas, idea) for idea in named}
    ''','''    ideas = register_path(path.parent)
        entries = register_of(root).read(checkout_of(path)) or ""
        seeds: dict[str, list[int]] = {idea: _seed_lines(entries, idea) for idea in named}
    ''')
    sub("_seed_lines(ideas, fixed)","_seed_lines(entries, fixed)")
    sub('''def _seed_lines(ideas: Path, idea: str) -> list[int]:
        """The line numbers (from 0) of the register's headings the `idea:` names, by id or title; []
        with no `idea:` or no file."""
        if not idea.strip() or not ideas.is_file():
            return []
        lines = ideas.read_text(encoding="utf-8").splitlines()
        return [
            n
            for n, line in enumerate(lines)
    ''','''def _seed_lines(entries: str, idea: str) -> list[int]:
        """The line numbers (from 0) of the headings the `idea:` names in the register's text, by id or
        title; [] with no `idea:`."""
        if not idea.strip():
            return []
        return [
            n
            for n, line in enumerate(entries.splitlines())
    ''')
    sub('''f"{rel}/inbox.md", bugs,''','''f"{rel}/{INBOX}", bugs,''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    grep -n "def checkout_of" -A22 scripts/sdlc.py; grep -n "entries = \|entries\b" scripts/sdlc.py | sed -n '/^70[0-9][0-9]\|^71\|^72/p' | head -20; git grep -n "_seed_lines\|entries_print" tests | head
Exit: 0
Output:
    1460-        return parent.parent.parent
    1461-    return parent.parent
    1462-
    1463-
    1464-def _number(name: str) -> int:
    1465-    m = DIR_RE.match(name)
    1466-    return int(m.group(1)) if m else -1
    1467-
    1468-
    1469-def names_change(name: str, ident: str) -> bool:
    1470-    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
    1471-    `042`, `042-slug` and `042-slug` all name `042-slug`."""
    1472-    if ident.isdigit():
    1473-        return _number(name) == int(ident)
    1474-    return name == ident or name.startswith(f"{ident}-")
    1475-
    1476-
    1477-# The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
    tests/test_inbox.py:191:    assert sdlc._seed_lines(register, "2026-10-01-2") == [6]
    tests/test_inbox.py:192:    assert sdlc._seed_lines(register, "Keep drafts") == [2]

### Call 46

Command:
    python3 - <<'EOF'
    p="scripts/closing.py"; s=open(p,encoding="utf-8").read()
    def sub(old,new,n=1):
        global s
        assert s.count(old)==n,(s.count(old),old[:90])
        s=s.replace(old,new)
    a=s.index("def _without_entry("); b=s.index("def _close_times(")
    s=s[:a]+'''def register_plan(main: Path, intent: str, held: dict, at: str | None = None) -> dict:
        """What close makes of `main`'s register, now or at the commit `at`, for a change whose intent
        is `intent`, holding `held` (`held_entries()`): the backend's `plan()` as a landing, so a rerun
        is read as one, with every seed its `idea:` names (by id or title, as ship matches them), every
        bug its `fixes:` names and every nit a `Retire` line names, retired, and each held entry filed.
        `retire` and `gone` name each as the change does, and `refusals` adds a held file that can't be
        read and a title naming two entries."""
        refusals = [f"{sdlc.ENTRIES}: {p}" for p in held["problems"]]
        entries = sdlc.parse_entries(sdlc.register_of(main).read(main, at) or "")
        named: list[tuple[str, str | None]] = []
        for idea in sdlc.intent_ideas(intent):
            found = [e["id"] for e in entries if sdlc.ref_matches(idea, e)]
            if len(found) > 1:
                refusals.append(
                    f"the register has {len(found)} entries named {sdlc.entry_ref(idea)[1]!r}: retitle "
                    "one, or name the seed by its id"
                )
            else:
                named.append((idea, found[0] if found else None))
        by_id = [f for f in sdlc.frontmatter_list(intent, "fixes") or [] if sdlc.ENTRY_ID_RE.match(f)]
        by_id += [i for i, _ in held["retire"]]
        named += [(i, i) for i in dict.fromkeys(by_id)]
        edits = sdlc.register_edits(
            retire=dict.fromkeys(i for _, i in named if i), file=held["ids"], chunks=held["chunks"]
        )
        plan = sdlc.register_of(main).plan(main, edits, at, landing=True)
        gone = [ref for ref, i in named if i is None or i in plan["gone"]]
        return {**plan, "retire": [ref for ref, _ in named if ref not in gone], "gone": gone,
                "refusals": refusals + plan["refusals"]}  # fmt: skip


    '''+s[b:]
    sub('''def _branch_register_plan(main: Path, branch: str, register: str) -> dict:
        """`register_plan()` for the shipped change on `branch`, against the register text
        `register`: its intent and its `entries.md` as the change's own commit holds them, so what
        lands is what was shipped, never a worktree's later edit."""
    ''','''def _branch_register_plan(main: Path, branch: str, at: str | None = None) -> dict:
        """`register_plan()` for the shipped change on `branch`, on the register as it is now or at the
        commit `at`: its intent and its `entries.md` as the change's own commit holds them, so what
        lands is what was shipped, never a worktree's later edit."""
    ''')
    sub('''    return register_plan(register, intent, sdlc.held_entries(held or ""))
    ''','''    return register_plan(main, intent, sdlc.held_entries(held or ""), at)
    ''')
    sub('''    edits (`_branch_register_plan()`): why not, or None. Under `_main_lock()`, which
        `inbox-commit` takes, the register committed is the plan run on `HEAD`'s committed copy,
        staged as a blob, never `git add` of the file, so an edit another session made to the working
        copy and hasn't committed yet never rides in a `Close` commit (243). The working copy gets
        close's edits beside that one, for the other session's `inbox-commit` to file alone; when the
        plan refuses on it, or it changed while close read it, it is left as it was, and `left` (the
        report) says why under `register_left`.''','''    edits (`_branch_register_plan()`): why not, or None. Under `_main_lock()`, which
        `inbox-commit` takes, the register committed is the plan run on `HEAD`'s committed copy, its
        `files()` staged as blobs, never `git add` of one, so an edit another session made to the
        working copy and hasn't committed yet never rides in a `Close` commit (243). The working copy
        gets close's edits beside that one, the plan run on it, for the other session's `inbox-commit`
        to file alone; when the plan refuses on it, or it changed while close read it, it is left as it
        was, and `left` (the report) says why under `register_left`.''')
    a=s.index('''    register = sdlc.register_path(sdlc.work_dir(main))
        reg = f"{sdlc.work_rel(main)}/{register.name}"

        def git('''); b=s.index("        steps += [\n            [\"rm\", \"-r\"")
    s=s[:a]+'''    register = sdlc.register_of(main)

        def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
            # Bytes in and out where a blob is written, so no newline is translated.
            return subprocess.run(["git", "-C", str(main), *args], input=data, capture_output=True,
                                  env=sdlc.git_env())  # fmt: skip

        with _main_lock(main):
            plan = _branch_register_plan(main, branch, "HEAD")
            if plan["refusals"]:
                return "; ".join(plan["refusals"])
            # Staged whenever there is a register, even unchanged, so the index holds close's text
            # and nothing another session may have staged meanwhile.
            staged = register.files(plan)
            beside = _branch_register_plan(main, branch)
            put_back, why = None, "; ".join(beside["refusals"])
            if not why:
                put_back, why = register.write(main, beside)
            if why and left is not None:
                left["register_left"] = (
                    f"the register has uncommitted edits close left as they were ({why}); its `Close` "
                    "commit holds close's edits on the committed one"
                )

            def undo(step: str, err: bytes | str) -> str:
                # Put the folder, the index and the working register back as close found them, or
                # the rerun that finishes this would find main dirty, and the other session's edit
                # would be lost.
                sdlc._git(main, "reset", "-q", "HEAD", "--", folder, *staged)
                sdlc._git(main, "checkout", "-q", "--", folder)
                if put_back is not None:
                    put_back()
                why = err.decode("utf-8", "replace") if isinstance(err, bytes) else err
                return f"git {step} failed: {why.strip()}"

            steps: list[list[str]] = []
            for path, text in staged.items():
                made = git("hash-object", "-w", "--stdin", "--path", path, data=text.encode("utf-8"))
                blob = made.stdout.decode("utf-8").strip()
                if made.returncode or not blob:
                    return undo("hash-object", made.stderr or made.stdout)
                steps.append(["update-index", "--add", "--cacheinfo", f"100644,{blob},{path}"])
    '''+s[b:]
    sub('''        reg = f"{sdlc.work_rel(main)}/{sdlc.register_path(sdlc.work_dir(main)).name}"
            planned = _branch_register_plan(
                main, branch, sdlc._git(main, "show", f"{trunk}:{reg}") or ""
            )
    ''','''        planned = _branch_register_plan(main, branch, trunk)
    ''')
    sub('''    register = sdlc._git(c.main, "show", f"HEAD:{rel}/{sdlc.INBOX}") if named else None
    ''','''    register = sdlc.register_of(c.main).read(c.main, "HEAD") if named else None
    ''')
    a=s.index('''    main, rel = c.main, sdlc.work_rel(c.main)
        shown = _git_bytes(main, "show", f"{at}'''); b=s.index("    if renamed:\n        # One pass, so an id")
    s=s[:a]+'''    main, rel = c.main, sdlc.work_rel(c.main)
        intent = sdlc._git(main, "show", f"{c.branch}:{rel}/{c.branch}/intent.md") or ""
        text = sdlc._git(main, "show", f"{c.branch}:{rel}/{c.branch}/{sdlc.ENTRIES}") or ""
        held = sdlc.held_entries(text)
        renamed: dict[str, str] = {}
        for i in register_plan(main, intent, held, at)["clash"]:
            day = i.rsplit("-", 1)[0]
            taken = sum(old.rsplit("-", 1)[0] == day for old in renamed)
            renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
    '''+s[b:]
    sub('''    return register_plan(register, intent, held), renamed
    ''','''    return register_plan(main, intent, held, at), renamed
    ''')
    sub('''def _pr_tree(main: Path, commit: str, folder: str, reg: str, text: str) -> tuple[str, str | None]:
        """(the tree of `commit` without `folder` and with the register `reg` reading `text`, why not):
        built in an index of its own, so no checkout and no other session's index is touched."""
    ''','''def _pr_tree(
        main: Path, commit: str, folder: str, files: dict[str, str]
    ) -> tuple[str, str | None]:
        """(the tree of `commit` without `folder` and with each of `files`, a path's text, why not):
        built in an index of its own, so no checkout and no other session's index is touched."""
    ''')
    sub('''        blob = _git_bytes(main, "hash-object", "-w", "--stdin", data=text.encode("utf-8"))
            sha = blob.stdout.decode("utf-8").strip()
    ''','')
    sub('''        if text:
                steps.append((["update-index", "--add", "--cacheinfo", f"100644,{sha},{reg}"], None))
            steps.append((["write-tree"], None))
            made = blob
    ''','''        made = listed
            for path, text in files.items():
                if not made.returncode:
                    made = _git_bytes(main, "hash-object", "-w", "--stdin", data=text.encode("utf-8"))
                blob = f"100644,{made.stdout.decode('utf-8', 'replace').strip()},{path}"
                steps.append((["update-index", "--add", "--cacheinfo", blob], None))
            steps.append((["write-tree"], None))
    ''')
    sub('''        if made.returncode or listed.returncode:
                said = (listed if listed.returncode else made).stderr.decode("utf-8", "replace")
    ''','''        if made.returncode:
                said = made.stderr.decode("utf-8", "replace")
    ''')
    sub('''    reg = f"{sdlc.work_rel(main)}/{sdlc.INBOX}"
        plan, renamed = _pr_register(c, commit)
    ''','''    plan, renamed = _pr_register(c, commit)
    ''')
    sub('''_pr_tree(main, commit, folder, reg, plan["text"])''','''_pr_tree(main, commit, folder, sdlc.register_of(main).files(plan))''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    git diff scripts/closing.py | head -330 | tail -120; git grep -n "_pr_register\b\|_pr_tree\|register_left" -- tests scripts docs skills | cut -c1-140
Exit: 0
Output:
         if renamed:
             c.report["renumbered"] = renamed
    -    tree, why = _pr_tree(main, commit, folder, reg, plan["text"])
    +    tree, why = _pr_tree(main, commit, folder, sdlc.register_of(main).files(plan))
         if why:
             return {}, why
         if again:
    docs/REFERENCE.md:1001:edits can't be made beside it, left as it was, which close's report says under `register_left`).
    scripts/closing.py:926:    was, and `left` (the report) says why under `register_left`. A folder `main` no longer tracks was removed by an
    scripts/closing.py:953:            left["register_left"] = (
    scripts/closing.py:2533:    plan, renamed = _pr_register(c, c.tip if _held_here(c.main, c.tip) else c.trunk)
    scripts/closing.py:2556:def _pr_register(c: _Close, at: str) -> tuple[dict, dict[str, str]]:
    scripts/closing.py:2579:def _pr_tree(
    scripts/closing.py:2626:    plan, renamed = _pr_register(c, commit)
    scripts/closing.py:2632:    tree, why = _pr_tree(main, commit, folder, sdlc.register_of(main).files(plan))
    tests/test_modules.py:1660:    ("closing.py", "_pr_tree"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    tests/test_modules.py:1776:    ("closing.py", "_pr_tree"): [("_git_bytes", "env")],
    tests/test_register_lands.py:365:    assert code == 0 and "register_left" not in out, out
    tests/test_register_lands.py:387:    commit still made, and `register_left` says why."""
    tests/test_register_lands.py:408:    assert code == 0 and out["register_left"], out

### Call 47

Command:
    python3 - <<'EOF'
    p="scripts/closing.py"; s=open(p,encoding="utf-8").read()
    i=s.index("    was, and `left` (the report) says why under"); print(s[i-200:i+500])
    EOF
    uv run --quiet --group dev ruff format scripts tests; uv run --quiet --group dev ruff check scripts; grep -n "_without_entry\|_splice_entries\|_entry_spans" -r scripts tests plugins docs AGENTS.md
Exit: 0
Output:
    927 |     earlier run, register and all, which is done, so a rerun writes no second set of trailers or
    928 |     entries. `trailers` end the message, where git reads them as trailers; `closes`, the
        |

    E501 Line too long (108 > 100)
       --> scripts/sdlc.py:141:101
        |
    139 | HELP_ORDER = (
    140 |     "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit",
    141 |     "intake", "closes", "preflight", "mark-triaged", "needs-info", "next-entry", "nits", "groups", "checks",
        |                                                                                                     ^^^^^^^^
    142 |     "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base", "resolve",
    143 |     "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift", "record",
        |

    Found 2 errors.
    scripts/register_file.py:172:    return {i: (start, end) for i, start, end in sdlc._entry_spans(lines)}
    scripts/sdlc.py:7300:def _entry_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    scripts/sdlc.py:7359:    for i, start, end in _entry_spans(lines):
    scripts/sdlc.py:12344:    spans = _entry_spans(lines)

### Call 48

Command:
    grep -n "register_plan(\|cmd_inbox_commit(\|_inbox_commit(\|_seed_lines(\|register_drift(" -r tests | grep -v "tests/test_register_edits"; git status --short
Exit: 0
Output:
    tests/test_bugs.py:586:            target=lambda: (sdlc.cmd_inbox_commit(tree, ["2026-10-05-1"]), done.set())
    tests/test_bugs.py:678:    plan = sdlc.closing.register_plan(
    tests/test_bugs.py:815:    assert sdlc.cmd_inbox_commit(root, triaged=triaged, whys=whys) == 0
    tests/test_bugs.py:1252:    plan = sdlc.closing.register_plan(register, intent, sdlc.held_entries(""))
    tests/test_bugs.py:1278:    plan = sdlc.closing.register_plan(register, text, sdlc.held_entries(""))
    tests/test_bugs.py:1350:    code = sdlc.cmd_inbox_commit(root, list(ids), list(reasons), notes=list(notes))
    tests/test_sdlc.py:2555:    return sdlc.closing.register_plan(ideas, intent, sdlc.held_entries(held))
    tests/test_register_lands.py:210:    plan = sdlc.closing.register_plan(_register(root), "", sdlc.held_entries(f"# t\n\n{entry}"))
    tests/test_register_lands.py:246:    assert sdlc.cmd_inbox_commit(root) == 0, capsys.readouterr().out
    tests/test_register_lands.py:311:    assert sdlc.cmd_inbox_commit(root) == 0
    tests/test_register_lands.py:339:    planned = sdlc.closing._branch_register_plan(root, folder.name, REGISTER)["text"]
    tests/test_register_lands.py:376:    assert sdlc.cmd_inbox_commit(root) == 0
    tests/test_pull_request.py:876:    plan = sdlc.closing.register_plan(f"# Register\n\n{theirs}", "", held)
    tests/test_land.py:5596:        assert sdlc.cmd_inbox_commit(root) == 0
    tests/test_land.py:6311:            assert sdlc.cmd_inbox_commit(root) == 0
     M scripts/closing.py
     M scripts/sdlc.py
    ?? .sdlc/work/553-register-behind-one-interface/
    ?? scripts/register_file.py
    ?? tests/test_register_edits.py

### Call 49

Command:
    python3 - <<'EOF'
    p="scripts/closing.py"; s=open(p,encoding="utf-8").read()
    a=s.index("    was, and `left` (the report) says why under"); b=s.index("    folder = f\"{sdlc.work_rel(main)}/{branch}\"",a)
    s=s[:a]+'''    was, and `left` (the report) says why under `register_left`. A folder `main` no longer tracks
        was removed by an earlier run, register and all, which is done, so a rerun writes no second set
        of trailers or entries. `trailers` end the message, where git reads them as trailers; `closes`,
        the tracker's line for closing its issue on the push, ends the paragraph before."""
    '''+s[b:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('''"next-entry", "nits", "groups", "checks",
        "findings",''','''"next-entry", "nits", "groups",
        "checks", "findings",''',1)
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev ruff check scripts; sed -n 425,470p tests/test_bugs.py; sed -n 490,720p tests/test_bugs.py
Exit: 0
Output:
            "Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=000-start "
            "paths=src/drafts.py,src/list/",
            "Sdlc-Fixes: 2026-10-02-1 severity=low reported=2026-10-02 introduced_by=unknown "
            "paths=unknown",
            "Sdlc-Fixes: 2026-10-03-9 severity=unknown reported=unknown introduced_by=unknown "
            "paths=unknown",
        ]
        assert sdlc.closing.fix_trailers(root, "no-such-branch") == []
        parsed = sdlc.metrics.parse_trailers(
            "Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=000-start "
            "paths=src/drafts.py,src/list/"
        )
        assert parsed["fixes"]["2026-10-01-1"]["paths"] == "src/drafts.py,src/list/"


    # What retro counts.


    def test_retro_counts_bugs_reported_fixed_retired_open_and_escaped(
        tmp_path: Path, monkeypatch

### Call 50

Command:
    sed -n 1235,1420p tests/test_bugs.py; sed -n 2535,2640p tests/test_sdlc.py; sed -n 195,225p tests/test_register_lands.py; sed -n 325,420p tests/test_register_lands.py; sed -n 860,890p tests/test_pull_request.py; sed -n 180,195p tests/test_inbox.py; cat tests/test_nits.py | grep -n "_register_guarded" 
Exit: 0
Output:
        assert out["renumbered"] == {"2026-12-01-1": "2026-12-01-3", "2026-12-01-2": "2026-12-01-4"}

    def test_check_reports_an_id_used_twice(tmp_path: Path) -> None:
        text = "# Inbox\n\n" + _entry("2026-10-01-1", "One") + _entry("2026-10-01-1", "Two")
        problems = sdlc.analyze(_work(tmp_path, "inbox.md", text))["problems"]
        assert [p["detail"] for p in problems if p["kind"] == "entry id"] == [
            "2026-10-01-1 is used 2 times"
        ]


    def test_ship_finds_the_seed_by_id_or_by_title(tmp_path: Path) -> None:
        text = "# Inbox\n\n" + _entry("2026-10-01-1", "Keep drafts") + _entry("2026-10-01-2", "Other")
        register = _work(tmp_path, "inbox.md", text) / ".sdlc" / "work" / "inbox.md"
        assert sdlc._seed_lines(register, "2026-10-01-2") == [6]
        assert sdlc._seed_lines(register, "Keep drafts") == [2]


    def _next(root: Path, open_changes: list[dict] | None = None) -> dict:
    244:def _register_guarded(monkeypatch, root: Path) -> list[str]:
    294:    reads = _register_guarded(monkeypatch, root)

### Call 51

Command:
    cat .sdlc/work/553-register-behind-one-interface/spec.md
Exit: 0
Output:
    ## Verification

    Run unattended:

    ```sh
    uv run --group dev pytest -q tests/test_register_edits.py tests/test_register_lands.py \
      tests/test_bugs.py tests/test_output_checks.py tests/test_retro.py tests/test_pull_request.py
    uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
    uv run --group dev pytest -q -m portable
    ./check.sh
    ```

    Healthy output is every test passing, `./check.sh` exiting 0, and each `checks.md` section (R20 to R23) exiting 0. `tests/test_adoption.py`, inside the gate, still takes a bare repo from `new` to `close`.

    For the person, not a requirement's check:

    - `sdlc.py run-cases` for the idea skill, a paid run. Its graders should still see the question asked and nothing written before the yes.
    - One idea filed from a change's worktree, in a session started with `claude --plugin-dir` on the change's checkout. The commit should be `File <id>` on the base branch, with both checkouts clean and no permission prompt beyond the ones fil
    - The four skills' token counts in the next retrospective, against the last one's (O7).

### Call 52

Command:
    cat scripts/register_file.py; grep -n "^def test\|^@pytest" tests/test_register_edits.py; sed -n 1,110p tests/test_register_edits.py
Exit: 0
Output:
        """What a refusal must leave as it was: `HEAD`, the index and the register's bytes."""
        path = root / INBOX
        return (
            _git(root, "rev-parse", "HEAD"),
            _git(root, "ls-files", "--stage"),
            path.read_bytes() if path.is_file() else None,
        )


    # ---------------------------------------------------------------- R1: each operation

    LATER = E1.replace("Keep drafts", "Keep drafts longer").replace("The first.", "Sharper.")
    RETAGGED = f"## [{THREE}] [idea] Drafts vanish\n\nThey should.\n"

    OPERATIONS = {
        "file": (FILED, f"{REGISTER}\n{FILED}", f"File {NEW}"),
        "update": (
            f"Update {ONE}\n\n{LATER}", REGISTER.replace(E1, LATER), f"Update {ONE}",
        ),
        "update the last": (

### Call 53

Command:
    sed -n 1,130p tests/test_bugs.py | cut -c1-140; echo -------; sed -n 225,425p tests/test_bugs.py; sed -n 460,492p tests/test_bugs.py; sed -n 780,840p tests/test_bugs.py; sed -n 1418,1500p tests/test_bugs.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_notes_join_whole_texts_once() -> None:
        """545, the join: in order, a blank line between, one text byte for byte, and a text already
        held whole skipped, by whole lines, so a short one inside a longer line is never lost."""
        join = sdlc.run_records.joined_notes
        a, b = "# A\n\nKeep it.\n", "# B\n\nDrop it.\n"
        assert join([]) == "" and join(["x\r\n\n\n"]) == "x\r\n\n\n"
        assert join([a, b]) == "# A\n\nKeep it.\n\n# B\n\nDrop it.\n"
        assert join([join([a, b]), a, b]) == join([a, b]) == join([join([a, b])] * 2)
        assert join([a, ""]) == a == join(["", a])
        assert join(["Keep it all.\n", "Keep it"]) == "Keep it all.\n\nKeep it"


    def _opened(root: Path, idea: str = "", fixes: str = "", stage: str = "build") -> tuple[Path, Path]:
        """Change 001-x, open in its worktree, its intent naming `idea` and `fixes`."""
        tree = _tree(root)
        folder = tree / ".sdlc" / "work" / "001-x"
        folder.mkdir()
        text = INTENT.format(id="001", slug="x").replace("stage: shipped", f"stage: {stage}")

### Call 54

Command:
    sed -n 380,500p tests/test_output_checks.py; grep -n "def cmd_inbox_commit" -A150 scripts/sdlc.py
Exit: 0
Output:
    12398-            found.append(line)
    12399-        else:
    12400-            inside = False
    12401-    return "\n".join(found)
    12402-
    12403-
    12404-def _nit_section(text: str, heading: str) -> str:
    12405-    """The lines under `heading` in `text`, up to the next `## ` heading; empty when it has none."""
    12406-    found, inside = [], False
    12407-    for line in text.splitlines():
    12408-        if line.startswith("## "):
    12409-            inside = line.rstrip() == heading
    12410-        elif inside:
    12411-            found.append(line)
    12412-    return "\n".join(found)
    12413-
    12414-
    12415-def nits_taken_in(folder: Path, ids: list[str]) -> list[str]:
    12416-    """Those of `ids` the change in `folder` takes in, by id on a `Nits taken in:` line
    12417-    (`taken_lines()`) in `NIT_SECTIONS`, in `ids`' order, each matched whole, so `2026-11-17-1` is

### Call 55

Command:
    sed -n 12125,12266p scripts/sdlc.py; grep -n "^def register_edits" -A120 scripts/sdlc.py; sed -n 1120,1160p tests/test_bugs.py | head -5; sed -n 1500,1700p tests/test_bugs.py | grep -n "_file(\|_tree_inbox\|_commit_notes" 
Exit: 0
Output:
    7479-    `new` wrote, and the rest, unclaimed, which nothing in the change says it wrote (246)."""
    7480-    folder = path.resolve().relative_to(tree.resolve()).as_posix() + "/"
    7481-    state = {f"{HOST_DIR}/{name}" for name in STATE_FILES}
    7482-    own, unclaimed = [], []
    7483-    for xy, p in _status_entries(tree):
    7484-        if xy == "??":
    7485-            (own if p.startswith(folder) or p in state else unclaimed).append(p)
    7486-    return own, unclaimed
    7487-
    7488-
    7489-# A dropped change says why under this heading of its intent, and its frontmatter's `dropped_at:`
    7490-# says how far it got: one of these. `shipped` only of one whose pull request never merged (527).
    7491-DROPPED = "Dropped"
        assert "| Rate by report date | Previous rate by report date |" in text
        assert (
            "By the window the introducing change closed in: 0.2 this window (1 escape over 5 "
            "changes), 0.2 the window before (1 over 5)."
        ) in text
    42:        assert not (tree / ".sdlc" / "reports").exists() and other.is_file()
    91:    assert code == 0 and out["notes"] == [ONE] and (root / "stray.md").is_file(), out

### Call 56

Command:
    grep -n "^def _inbox_commit" -A215 scripts/sdlc.py; grep -n "_reports_dir" scripts/sdlc.py | head; grep -n "^def _reports_dir" -A22 scripts/sdlc.py
Exit: 0
Output:
    6643-    reports = home / REPORTS
    6644-    reports.mkdir(parents=True, exist_ok=True)
    6645-    ignore = reports / ".gitignore"
    6646-    if not ignore.is_file():
    6647-        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    6648-    return reports
    6649-
    6650-
    6651-def _case_run_dir(home: Path) -> Path:
    6652-    """A fresh `cases-<date>-<n>` under `.sdlc/reports/`, which ignores itself, as `factory.py`'s
    6653-    `cmd_report_dir` makes its own (`test_the_report_folder_matches_the_factorys`)."""
    6654-    reports = _reports_dir(home)
    6655-    stamp = f"{CASES_RUN}-{date.today().isoformat()}"
    6656-    n = 1 + sum(1 for p in reports.glob(f"{stamp}-*") if p.is_dir())
    6657-    run = reports / f"{stamp}-{n}"
    6658-    run.mkdir()
    6659-    return run
    6660-
    6661-
    6662-def cases_argv(

### Call 57

Command:
    cat > tests/register_forms.py <<'EOF'
    """553 R6: one register edit recorded in both forms `inbox-commit` takes, so a refusal is checked
    in each. A test writes the register as it should become and asks for a form: `hand` records the
    edit as it stands, and `from` puts the register back and gives the same edit as a file."""

    from __future__ import annotations

    import json
    import subprocess
    from pathlib import Path

    import pytest

    INBOX = ".sdlc/work/inbox.md"
    both_forms = pytest.mark.parametrize("form", ["hand", "from"])


    def _git(root: Path, *args: str) -> str:
        done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True)
        return done.stdout.decode("utf-8")


    def _chunks(sdlc, text: str) -> dict[str, str]:
        lines = text.splitlines(keepends=True)
        return {i: "".join(lines[start:end]) for i, start, end in sdlc._entry_spans(lines)}


    def edit_text(sdlc, before: str, after: str, reasons: tuple[str, ...]) -> str:
        """The edit file that makes `after` of `before`, retiring for `reasons` (`<id>=<word>`)."""
        old, new = _chunks(sdlc, before), _chunks(sdlc, after)
        words = dict(r.split("=", 1) for r in reasons)
        gone = [*(i for i in old if i not in new), *(i for i in words if i not in old)]
        moved = [i for i in new if new[i].rstrip("\n") != old.get(i, "").rstrip("\n")]
        head = [f"Retire {i}: {words.get(i, '')}".rstrip() for i in gone]
        head += [f"Update {i}" for i in moved if i in old]
        return "\n".join(head) + "\n\n" + "\n".join(new[i].rstrip("\n") + "\n" for i in moved)


    def record(sdlc, form: str, root: Path, capsys, *reasons: str, **more) -> tuple[int, dict]:
        """The register as its working copy has it, recorded in `form`: the exit code and the report."""
        if form == "from":
            path = root / INBOX
            text = edit_text(sdlc, _git(root, "show", f"HEAD:{INBOX}"), path.read_text("utf-8"), reasons)
            _git(root, "checkout", "-q", "HEAD", "--", INBOX)
            more["source"] = root / ".sdlc" / "reports" / "register" / "edit.md"
            more["source"].parent.mkdir(parents=True, exist_ok=True)
            more["source"].write_text(text, encoding="utf-8", newline="\n")
        else:
            more["reasons"] = list(reasons)
        capsys.readouterr()
        code = sdlc.cmd_inbox_commit(root, **more)
        return code, json.loads(capsys.readouterr().out)


    def said(form: str, refusal: str) -> str:
        """`refusal`, worded as `form` says it: a file's reason is on its `Retire` line."""
        if form == "hand" or not refusal.startswith("--reason "):
            return refusal
        ident, word = refusal.removeprefix("--reason ").split(":", 1)[0].split("=")
        return refusal.replace(f"--reason {ident}={word}", f"Retire {ident}: {word}", 1)
    EOF
    python3 - <<'EOF'
    import re
    p="tests/test_bugs.py"; s=open(p,encoding="utf-8").read()
    def sub(old,new,n=1):
        global s
        assert s.count(old)==n,(s.count(old),old[:100]); s=s.replace(old,new)
    def fn(name):
        a=s.index(f"def {name}("); 
        m=re.search(r"\n\n\n(?=\S)",s[a:]); return a,a+m.start()+1
    def edit(name,*pairs,both=False):
        global s
        a,b=fn(name); body=s[a:b]
        for o,n in pairs:
            assert o in body,(name,o); body=body.replace(o,n)
        if both:
            body="@both_forms\n"+body.replace("(tmp_path: Path, capsys)","(tmp_path: Path, capsys, form)").replace("tmp_path: Path, capsys\n","tmp_path: Path, capsys, form\n",1)
            assert "form)" in body or "form\n" in body
        s=s[:a]+body+s[b:]
    sub('''and `inbox-commit` records what /sdlc:bug or /sdlc:idea wrote, on main, from the main checkout or
    for the entries a change's worktree names."""''','''and `inbox-commit` records what /sdlc:bug or /sdlc:idea wrote, on main: an edit made there by hand,
    or one it is given as a file (553), from any checkout."""''')
    sub("import intents\nimport pytest\n","import intents\nimport pytest\nfrom register_forms import both_forms, record, said\n")
    R=("_commit(root, capsys","record(sdlc, form, root, capsys")
    edit("test_inbox_commit_files_a_new_bug",R,both=True)
    edit("test_inbox_commit_updates_a_retagged_entry",R,both=True)
    edit("test_inbox_commit_retires_an_entry_another_waits_on",R,both=True)
    edit("test_inbox_commit_never_retires_a_nit_an_open_change_takes_in",R,both=True)
    edit("test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change",R,both=True)
    edit("test_inbox_commit_retires_with_a_reason_and_a_trailer",
     ('''    code, out = _commit(root, capsys)
        assert code == 1 and out["refusals"] == [
            "2026-10-02-1 is removed with no reason: give --reason 2026-10-02-1=<word>"
        ]
        code, out = _commit(root, capsys, "2026-10-02-1=duplicate")''',
     '''    code, out = record(sdlc, form, root, capsys)
        assert code == 1 and out["refusals"] == [
            "2026-10-02-1 is removed with no reason: give --reason 2026-10-02-1=<word>"
            if form == "hand"
            else "edit.md: line 1 names no nit and reason: write `Retire <id>: <reason>`: "
            "Retire 2026-10-02-1:"
        ]
        _inbox(root, _bug("2026-10-01-1", "One"))
        code, out = record(sdlc, form, root, capsys, "2026-10-02-1=duplicate")'''),both=True)
    edit("test_inbox_commit_retires_by_the_entry_s_kind",
     ("code, out = _commit(\n        root, capsys,","code, out = record(\n        sdlc, form, root, capsys,"),R,
     ('''    assert code == 1 and out["refusals"] == [
            "--reason 2026-10-02-1=wontfix: an idea's reason is one of duplicate|superseded|declined",
            "--reason 2026-10-03-1=declined: a nit's reason is one of duplicate|stale|wontfix",
            "2026-10-04-1 is being built: its change removes it at ship, or /sdlc:drop says why not",
        ]''','''    refused = [
            "--reason 2026-10-02-1=wontfix: an idea's reason is one of duplicate|superseded|declined",
            "--reason 2026-10-03-1=declined: a nit's reason is one of duplicate|stale|wontfix",
            "2026-10-04-1 is being built: its change removes it at ship, or /sdlc:drop says why not",
        ]
        assert code == 1 and out["refusals"] == [said(form, r) for r in refused]'''),
     ('''        "--reason 2026-10-01-1=superseded: a bug's reason is one of "
            "duplicate|not-a-bug|wontfix|cant-reproduce"
    ''','''        said(
                form,
                "--reason 2026-10-01-1=superseded: a bug's reason is one of "
                "duplicate|not-a-bug|wontfix|cant-reproduce",
            )
    '''),both=True)
    edit("test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes",R,
     ('''Ids given from the
        main checkout are refused, since it records the whole register."""''','''"""'''),
     ('''    code = sdlc.cmd_inbox_commit(root, ["2026-10-01-1"], ["2026-10-01-1=declined"])
        out = json.loads(capsys.readouterr().out)
        assert code == 1
        assert out["refusals"][0] == (
            "from the main checkout it records the whole register: name no entries"
        )
    ''',''),both=True)
    # worktree tests
    a=s.index("def _file(tree: Path"); b=s.index("@pytest.mark.portable\ndef test_inbox_commit_waits_for_the_lock")
    s=s[:a]+'''def _edit_file(root: Path, text: str) -> Path:
        path = root / ".sdlc" / "reports" / "register" / "edit.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return path


    def _file(tree: Path, capsys, text: str) -> tuple[int, dict]:
        """`inbox-commit --from` on `text`, run from `tree`, the file where the skills write it."""
        code = sdlc.cmd_inbox_commit(tree, source=_edit_file(sdlc.main_root(tree), text))
        return code, json.loads(capsys.readouterr().out)


    def test_a_worktree_files_its_edits_on_main(tmp_path: Path, capsys) -> None:
        """An edit given from a change's worktree lands on main alone; the worktree's own copy of the
        register, edited or not, is never read or written."""
        root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _bug("2026-10-02-1", "Two"))
        tree = _tree(root)
        _tree_inbox(tree, _idea("2026-10-01-1", "One", "building"), _bug("2026-10-02-1", "Two"))
        own = (tree / ".sdlc" / "work" / "inbox.md").read_bytes()
        code, out = _file(tree, capsys, _idea("2026-10-05-1", "Five"))
        assert code == 0, out
        assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-05-1"
        assert _git(root, "show", "--name-only", "--format=", "HEAD") == ".sdlc/work/inbox.md"
        assert _git(root, "status", "--short") == ""
        on_main = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
        filed = _idea("2026-10-05-1", "Five").rstrip("\\n") + "\\n"
        assert on_main.endswith(_bug("2026-10-02-1", "Two") + filed) and "[building]" not in on_main
        code, out = _file(tree, capsys, "Retire 2026-10-02-1: not-a-bug\\n")
        assert code == 0, out
        assert _git(root, "log", "-1", "--format=%s") == "Retire 2026-10-02-1"
        assert "2026-10-02-1" not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
        assert (tree / ".sdlc" / "work" / "inbox.md").read_bytes() == own


    def test_a_worktree_files_nothing_without_a_file(tmp_path: Path, capsys, monkeypatch) -> None:
        """553 R16: the form that named a worktree's own entries is gone. Without `--from` it says to
        pass one, whatever the worktree's register holds, and an id is no argument."""
        root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
        tree = _tree(root)
        _tree_inbox(tree, _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five"))
        code = sdlc.cmd_inbox_commit(tree)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and out["refusals"][0] == (
            "from a change's worktree, give the edits: inbox-commit --from <file>"
        )
        monkeypatch.chdir(tree)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "inbox-commit", "2026-10-05-1"])
        with pytest.raises(SystemExit) as raised:
            sdlc.main()
        assert raised.value.code == 2
        assert _git(root, "log", "--format=%s", "main") == "init"
        assert "Five" in (tree / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")


    @both_forms
    def test_inbox_commit_refuses_a_stray_path_and_another_branch(
        tmp_path: Path, capsys, form
    ) -> None:
        """553 R6: neither form commits beside someone else's uncommitted file, or off the base."""
        root = _repo(tmp_path, _idea("2026-10-01-1", "One"))
        head = _git(root, "rev-parse", "HEAD")
        entries = _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five")
        _inbox(root, *entries)
        (root / "README.md").write_text("someone's draft\\n", encoding="utf-8")
        code, out = record(sdlc, form, root, capsys)
        assert code == 1 and out["refusals"] == [
            "only .sdlc/work/inbox.md may be uncommitted; also changed: README.md"
            if form == "hand"
            else f"the main checkout ({root.resolve()}) has uncommitted changes: README.md"
        ]
        (root / "README.md").unlink()
        _git(root, "checkout", "-q", "-b", "elsewhere")
        _inbox(root, *entries)
        code, out = record(sdlc, form, root, capsys)
        assert code == 1 and out["refusals"] == [f"the main checkout ({root.resolve()}) isn't on main"]
        assert _git(root, "rev-parse", "HEAD") == head


    @both_forms
    def test_inbox_commit_refuses_a_malformed_verdict(tmp_path: Path, capsys, form) -> None:
        """553 R6: a `--triaged` or `--why` that can't be read stops either form."""
        root = _repo(tmp_path)
        _inbox(root, _idea("2026-10-05-1", "Five"))
        more = {"triaged": ["12=maybe"], "whys": ["what"]}
        code, out = record(sdlc, form, root, capsys, **more)
        assert code == 1 and len(out["refusals"]) >= 2, out
        assert any("12=maybe" in r for r in out["refusals"]), out
        assert _git(root, "log", "--format=%s") == "init"


    '''+s[b:]
    sub('''    _tree_inbox(tree, _idea("2026-10-01-1", "One"), _idea("2026-10-05-1", "Five"))
        done = threading.Event()''','''    edits = _edit_file(root, _idea("2026-10-05-1", "Five"))
        done = threading.Event()''')
    sub('''target=lambda: (sdlc.cmd_inbox_commit(tree, ["2026-10-05-1"]), done.set())''','''target=lambda: (sdlc.cmd_inbox_commit(tree, source=edits), done.set())''')
    sub('''    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
        plan = sdlc.closing.register_plan(
            register, (folder''','''    plan = sdlc.closing.register_plan(
            root, (folder''')
    sub("register_plan(register, intent,","register_plan(root, intent,")
    sub('''    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
        plan = sdlc.closing.register_plan(register, text,''','''    plan = sdlc.closing.register_plan(root, text,''')
    # notes
    sub('''def _commit_notes(root: Path, capsys, *notes: str, ids=(), reasons=()) -> tuple[int, dict]:
        code = sdlc.cmd_inbox_commit(root, list(ids), list(reasons), notes=list(notes))
        return code, json.loads(capsys.readouterr().out)''','''def _commit_notes(root: Path, capsys, *notes: str, source=None) -> tuple[int, dict]:
        code = sdlc.cmd_inbox_commit(root, notes=list(notes), source=source)
        return code, json.loads(capsys.readouterr().out)''')
    sub('''    _tree_inbox(checkout, _idea(ONE, "One"), _idea(TWO, "Two"), _idea(THREE, "Three"))
        ids = () if where == "main" else (TWO, THREE)
        code, out = _commit_notes(checkout, capsys, TWO, THREE, ids=ids)''','''    edits = _edit_file(root, _idea(TWO, "Two") + _idea(THREE, "Three"))
        code, out = _commit_notes(checkout, capsys, TWO, THREE, source=edits)''')
    edit("test_inbox_commit_refuses_notes_for_what_it_doesnt_file",
     ('''    _inbox(root, _idea(ONE, "One, sharper"), _idea(THREE, "Three"))
    ''',''),
     ('''        code, out = _commit_notes(root, capsys, ident, reasons=[f"{TWO}=declined"])
    ''','''        _inbox(root, _idea(ONE, "One, sharper"), _idea(THREE, "Three"))
            code, out = record(sdlc, form, root, capsys, f"{TWO}=declined", notes=[ident])
    '''),
     ('''HEAD") == head and not (root / ".sdlc" / "reports").exists()''','''HEAD") == head and not (root / FILED).exists()'''),both=True)
    open(p,"w",encoding="utf-8",newline="\n").write(s)

    p="tests/test_output_checks.py"; s=open(p,encoding="utf-8").read()
    a=s.index("def _inbox_commit(root"); b=s.index("def test_inbox_commit_refuses_a_bug_without_severity")
    s=s[:a]+s[b:]
    for n in ["test_inbox_commit_refuses_a_bug_without_severity","test_inbox_commit_refuses_a_nit_without_raised_by","test_inbox_commit_refuses_an_entry_with_no_description","test_an_older_broken_entry_never_blocks_filing_a_good_one","test_a_good_bug_files"]:
        sub(f"def {n}(tmp_path, capsys)",f"@both_forms\ndef {n}(tmp_path, capsys, form)")
    s=s.replace("_inbox_commit(root, capsys)","record(sdlc, form, root, capsys)")
    open(p,"w",encoding="utf-8",newline="\n").write(s)

    p="tests/test_register_lands.py"; s=open(p,encoding="utf-8").read()
    sub("register_plan(_register(root), \"\"","register_plan(root, \"\"")
    sub("_branch_register_plan(root, folder.name, REGISTER)","_branch_register_plan(root, folder.name, \"main\")")
    sub('''        def racing(main, branch, register):
                if LATE in register:  # close's plan on the working copy: a third edit lands
                    reg = main / INBOX
                    reg.write_bytes(reg.read_bytes() + b"\\nThe other session, still typing.\\n")
                return real(main, branch, register)
    ''','''        def racing(main, branch, at=None):
                plan = real(main, branch, at)
                if at is None:  # close's plan on the working copy: a third edit lands after its read
                    reg = main / INBOX
                    reg.write_bytes(reg.read_bytes() + b"\\nThe other session, still typing.\\n")
                return plan
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)

    p="tests/test_inbox.py"; s=open(p,encoding="utf-8").read()
    sub('''    register = _work(tmp_path, "inbox.md", text) / ".sdlc" / "work" / "inbox.md"
        assert sdlc._seed_lines(register, "2026-10-01-2") == [6]
        assert sdlc._seed_lines(register, "Keep drafts") == [2]''','''    assert sdlc._seed_lines(text, "2026-10-01-2") == [6]
        assert sdlc._seed_lines(text, "Keep drafts") == [2]''')
    sub("def test_ship_finds_the_seed_by_id_or_by_title(tmp_path: Path)","def test_ship_finds_the_seed_by_id_or_by_title()")
    open(p,"w",encoding="utf-8",newline="\n").write(s)

    p="tests/test_sdlc.py"; s=open(p,encoding="utf-8").read()
    sub('''    return sdlc.closing.register_plan(ideas, intent, sdlc.held_entries(held))
    ''','''    with tempfile.TemporaryDirectory() as tmp:
            register = Path(tmp) / ".sdlc" / "work" / "inbox.md"
            register.parent.mkdir(parents=True)
            register.write_text(ideas, encoding="utf-8", newline="\\n")
            return sdlc.closing.register_plan(Path(tmp), intent, sdlc.held_entries(held))
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    grep -n "^import\|^from" tests/test_sdlc.py tests/test_output_checks.py; sed -n 840,858p tests/test_pull_request.py; sed -n 240,300p tests/test_nits.py; grep -n "no nit and reason\|names no" scripts/sdlc.py | head
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 58

Command:
    ls tests/register_forms.py; git status --short; grep -c both_forms tests/test_bugs.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 59

Command:
    echo hi
Exit: 0
Output:
    hi

### Call 60

Command:
    grep -rn "slots stayed short" plugins/factory/scripts | head; env | grep -i sdlc
Exit: 0
Output:
    CLAUDE_CODE_AGENT=sdlc-factory:builder
    CLAUDE_CODE_CHILD_NOTES_DIR=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-553-register-behind-one-interface/47980343-3da7-4618-970e-2f9dc233fa13/started
    PWD=<path-to-clone>/.claude/worktrees/553-register-behind-one-interface
    SDLC_CPUS=1
    SDLC_MACHINE_HELD=1
    SDLC_FACTORY_AGENT_SESSION=1
    OLDPWD=<path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 61

Command:
    ls tests/register_forms.py; git status --short; grep -c both_forms tests/test_bugs.py; grep -rn "stayed short" plugins scripts | head -5
Exit: 0
Output:
    ls: tests/register_forms.py: No such file or directory
     M scripts/closing.py
     M scripts/sdlc.py
    ?? .sdlc/work/553-register-behind-one-interface/
    ?? scripts/register_file.py
    ?? tests/test_register_edits.py
    0
    plugins/factory/MACHINE.md:189:machine's slots stayed short for 301.4s, so the command didn't run`.
    plugins/factory/agents/reviewer-behaviour.md:93:A command that exits 75 with a line saying the machine's slots or memory stayed short never
    plugins/factory/agents/reviewer-ui.md:72:A command that exits 75 with a line saying the machine's slots or memory stayed short never
    plugins/factory/agents/reviewer-security.md:93:A command that exits 75 with a line saying the machine's slots or memory stayed short never
    plugins/factory/agents/reviewer-ux.md:70:A command that exits 75 with a line saying the machine's slots or memory stayed short never

### Call 62

Command:
    python3 /tmp/s3_553.py && grep -n "^import\|^from" tests/test_sdlc.py tests/test_output_checks.py; sed -n 838,858p tests/test_pull_request.py; sed -n 240,300p tests/test_nits.py
Exit: 0
Output:
        change's cost is its own, whatever the inbox holds. Run, not read (502 R15): on a repo whose
        register holds entries and whose history holds a change to release, `unreleased`, a release
        and a publish checked, and a change measured, each runs under readers of the register that
        raise; `analyze()`, which does read it, is the control that shows the stand-ins bite."""
        for skill in ("release", "publish"):
            text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            # From a word's start: release `units` are no nits (437).
            assert not re.search(r"\b(nits|inbox)", text), skill
        root = _releasable(tmp_path)
        cfg = sdlc.load_config(root)[0]
        listed = sdlc.unreleased(root, cfg)
        assert [c["id"] for c in listed["changes"]] == ["002"], "something to release"
        assert listed["open"] == ["001-reopen-drafts"], listed["open"]
        reads = _register_guarded(monkeypatch, root)
        assert sdlc.cmd_unreleased(root) == 0
        assert sdlc.cmd_release(root, check_only=True) == 0
        sdlc.cmd_publish(root, check_only=True)
        sdlc.closing.measure_change(root, "001-reopen-drafts", cfg)
        capsys.readouterr()
        assert reads == [], reads

### Call 63

Command:
    cat > /tmp/a.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:80]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("tests/test_pull_request.py",('''    plan = sdlc.closing.register_plan(f"# Register\\n\\n{theirs}", "", held)
    ''','''    base = tmp_path / "base"
        (base / ".sdlc" / "work").mkdir(parents=True)
        (base / ".sdlc" / "work" / "inbox.md").write_text(f"# Register\\n\\n{theirs}", "utf-8")
        plan = sdlc.closing.register_plan(base, "", held)
    '''))
    ed("tests/test_nits.py",('''    """Stand-ins that raise for the register's three readers, and a guard''','''    """Stand-ins that raise for the register's readers and its backend's `read()`, and a guard'''),
    ('''    real_open, real_read = builtins.open, Path.read_text
    ''','''    monkeypatch.setattr(sdlc.register_file, "read", lambda *a, **k: refuse("register_file.read"))
        real_open, real_read, real_bytes = builtins.open, Path.read_text, Path.read_bytes
    '''),('''    monkeypatch.setattr(builtins, "open", guarded_open)
        monkeypatch.setattr(Path, "read_text", guarded_read)
    ''','''    def guarded_bytes(self):
            if self.resolve() == register:
                refuse(f"read_bytes {self}")
            return real_bytes(self)

        monkeypatch.setattr(builtins, "open", guarded_open)
        monkeypatch.setattr(Path, "read_text", guarded_read)
        monkeypatch.setattr(Path, "read_bytes", guarded_bytes)
    '''))
    ed("tests/test_sdlc.py",("import sys\nimport threading\n","import sys\nimport tempfile\nimport threading\n"))
    ed("tests/test_output_checks.py",("import pytest\n","import pytest\nfrom register_forms import both_forms, record\n"))
    EOF
    python3 /tmp/a.py; uv run --quiet --group dev ruff format scripts tests; uv run --quiet --group dev ruff check --output-format concise scripts tests
Exit: 1
Output:
    1 file reformatted, 209 files left unchanged
    scripts/sdlc.py:142:101: E501 Line too long (103 > 100)
    tests/test_nits.py:245:101: E501 Line too long (113 > 100)
    tests/test_output_checks.py:8:8: F401 [*] `json` imported but unused
    tests/test_register_edits.py:10:22: F401 [*] `datetime.date` imported but unused
    tests/test_register_edits.py:13:8: F401 [*] `intents` imported but unused
    Found 5 errors.
    [*] 3 fixable with `--fix`.

### Call 64

Command:
    uv run --quiet --group dev pytest -q -x --maxfail=60 tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_inbox.py tests/test_nits.py 2>&1 | tail -80
Exit: 0
Output:
    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 79%]
    .......................................................                  [100%]
    271 passed in 56.20s

### Call 65

Command:
    cat > /tmp/a.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:80]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("scripts/sdlc.py",('''    "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base", "resolve",
        "close",''','''    "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
        "resolve", "close",'''))
    ed("tests/test_output_checks.py",("import json\n",""))
    s=open("tests/test_nits.py").read(); i=s.index('    """Stand-ins that raise for the register'); j=s.index('"""',i+8)+3
    s=s[:i]+'''    """Stand-ins that raise for the register's three readers and its backend's `read()`, and a
        guard that raises on any open of the register's file; each read also noted in the list
        returned, so a caller that swallows the error is still caught."""'''+s[j:]
    open("tests/test_nits.py","w",newline="\n").write(s)
    EOF
    python3 /tmp/a.py; sed -n 138,148p scripts/sdlc.py; uv run --quiet --group dev ruff check --output-format concise scripts tests; uv run --quiet --group dev pytest -q tests/test_sdlc.py tests/test_pull_request.py tests/test_archive.py tests/test_next_up.py 2>&1 | tail -40
Exit: 0
Output:
    HELP_ORDER = (
        "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit",
        "intake", "closes", "preflight", "mark-triaged", "needs-info", "next-entry", "nits", "groups",
        "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
        "resolve", "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift", "record",
        "setup-commit", "reset", "update",
        "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    )  # fmt: skip


    scripts/sdlc.py:143:101: E501 Line too long (107 > 100)
    tests/test_register_edits.py:10:22: F401 [*] `datetime.date` imported but unused
    tests/test_register_edits.py:13:8: F401 [*] `intents` imported but unused
    Found 3 errors.
    [*] 2 fixable with `--fix`.
    Command did not complete within its 420s timeout and was moved to the background (ID: b06v8j8yk). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-553-register-behind-one-interfac

### Call 66

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    i=s.index('    "checks", "findings", "accept", "gate"'); j=s.index(")  # fmt: skip",i)
    s=s[:i]+'''    "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
        "resolve", "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift",
        "record", "setup-commit", "reset", "update",
        "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    '''+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    grep -n "def cmd_retro_commit" scripts/retro.py; grep -n "def register_drift\|_draft_answers\|register_drift(\|cmd_retro_commit\|INBOX\|register_path\|inbox\.md" scripts/retro.py
Exit: 0
Output:
    7183:def cmd_retro_commit(root: Path, today: date | None = None) -> int:
    445:        rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    490:    skip = {f"{sdlc.work_rel(home)}/{sdlc.INBOX}"}
    613:    rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    4731:    written = {f"{sdlc.work_rel(home)}/{sdlc.INBOX}", sdlc.MANIFEST}
    4814:    words = tuple(f"{w} " for w in (*sdlc.INBOX_SUBJECTS, sdlc.TRIAGE_SUBJECT))
    4857:    paths = [f"{w}{name}" for w in sdlc.CHANGE_FOLDERS for name in (sdlc.INBOX, sdlc.OLD_INBOX)]
    5273:    register = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    5374:    register = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    5918:    raw = sdlc._git(home, "show", f"{sha}:{sdlc.work_rel(home)}/{sdlc.INBOX}")
    7087:def _draft_answers(home: Path, cfg: dict, day: date) -> tuple[list[dict] | None, list[str]]:
    7094:    register = sdlc.register_path(sdlc.work_dir(home))
    7145:        answers, _ = _draft_answers(home, cfg, date.today())
    7161:def register_drift(old: str, new: str) -> list[str]:
    7183:def cmd_retro_commit(root: Path, today: date | None = None) -> int:
    7196:        f"{sdlc.work_rel(home)}/{sdlc.register_path(sdlc.work_dir(home)).name}",
    7266:    register = f"{sdlc.work_rel(home)}/{sdlc.register_path(sdlc.work_dir(home)).name}"
    7270:        refusals += register_drift(
    7273:    answers, problems = _draft_answers(home, cfg, day)

### Call 67

Command:
    a=$(grep -n "def register_drift" scripts/retro.py | cut -d: -f1); sed -n "$((a-5)),$((a+45))p" scripts/retro.py; b=$(grep -n "def _draft_answers" scripts/retro.py | cut -d: -f1); sed -n "$((b-3)),$((b+50))p" scripts/retro.py; c=$(grep -n "def cmd_retro_commit" scripts/retro.py | cut -d: -f1); sed -n "$((c-5)),$((c+170))p" scripts/retro.py
Exit: 0
Output:
        report["paths"] = changed
        for args in (["add", "--", *changed], ["commit", "-q", "-m", report["commit"], "--", *changed]):
            made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8",
                env=sdlc.git_env(),
            )  # fmt: skip
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink(missing_ok=True)
                return emit(1)
        report["done"].append("commit")
        report["sha"] = sdlc._git(home, "rev-parse", "--short", "HEAD")
        # Only once the commit holds the report: a failed git step above leaves it for a rerun.
        if answers is not None:
            (home / draft_at).unlink(missing_ok=True)
            report["done"].append("draft removed")
        if experience is not None:
            (home / felt_at).unlink(missing_ok=True)
            report["done"].append("experience draft removed")
        return emit(0)

### Call 68

Command:
    grep -n "cmd_retro_commit\|retro-commit\|def test.*commit\|register_drift" tests/test_retro.py tests/*.py | sort -u | cut -c1-150; sed -n 860,1130p tests/test_retro.py
Exit: 0
Output:
    tests/test_acceptance.py:276:def test_accept_leaves_work_already_uncommitted_alone(repo: Path, capsys) -> None:
    tests/test_adoption.py:412:    recorded = _run(root, "retro-commit")
    tests/test_archive.py:1271:def test_a_change_dropped_at_intent_is_committed_and_recorded_too(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1295:def test_drop_refuses_without_a_reason_or_with_other_work_uncommitted(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:2022:def test_intake_never_says_nothing_waits_when_it_can_t_read_the_unpushed_commits(
    tests/test_archive.py:2043:def test_mark_triaged_marks_what_main_has_committed_once(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:2149:def test_a_full_pass_leaves_an_issue_an_unpushed_commit_closes(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:2179:def test_intake_says_a_dangling_issue_an_unpushed_commit_closes_waits_on_the_push(
    tests/test_archive.py:2240:def test_a_crash_before_the_register_s_commit_says_it_needs_committing(
    tests/test_archive.py:2261:def test_a_verdict_is_committed_then_closes_its_issue_once(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:2441:def test_a_first_commit_without_the_folder_reaches_and_counts(
    tests/test_board.py:3210:def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:
    tests/test_board.py:3859:def test_a_factory_landing_is_landing_before_and_after_its_commit(repo) -> None:
    tests/test_board.py:4050:def test_a_recheck_after_the_commit_sits_after_the_gate(repo) -> None:
    tests/test_bugs.py:113:def test_inbox_commit_s_locked_half_takes_its_state_whole() -> None:
    tests/test_bugs.py:1402:def test_inbox_commit_names_where_the_notes_go(tmp_path: Path, capsys, where) -> None:
    tests/test_bugs.py:1421:def test_inbox_commit_refuses_notes_for_what_it_doesnt_file(tmp_path: Path, capsys, form) -> None:
    tests/test_bugs.py:1436:def test_inbox_commit_gives_no_path_git_doesnt_ignore(tmp_path: Path, capsys) -> None:
    ...
    </persisted-output>

### Call 69

Command:
    grep -n "cmd_retro_commit\|retro-commit\"\|register_drift" tests/*.py | cut -c1-150; sed -n 700,925p tests/test_retro.py
Exit: 0
Output:
            assert got == []
        else:
            assert len(got) == 1 and problem in got[0]


    def test_retro_commit_refuses_a_register_entry_it_removed(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path)
        _direction(root)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "seed")
        (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nNew goals.\n", encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Ideas\n", encoding="utf-8")
        assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
        refusals = json.loads(capsys.readouterr().out)["refusals"]
        assert refusals == ["2026-10-24-1 was removed: retire it with /sdlc:idea, not a retro"]


    def test_it_commits_the_direction_doc_and_the_seeds_and_nothing_else(tmp_path, capsys) -> None:
        root = _repo(tmp_path)
        _direction(root)

### Call 70

Command:
    grep -n "_memoised\|def _git\b\|_MEMO\|memo" scripts/retro.py | head -40; grep -n "def cli_retro_commit" -B12 -A6 scripts/sdlc.py scripts/retro.py; grep -n "def priority_problems" -A20 scripts/sdlc.py; grep -n "def entry_problems" -A12 scripts/sdlc.py; cat /private/tmp/claude-501/*553*/*/tasks/b06v8j8yk.output | tail -30
Exit: 0
Output:
    2649-    for e in entries:
    2650-        kind = entry_kind(e)
    2651-        found = _nit_problems(e) if kind == "nit" else []
    2652-        found += _bug_problems(e, words) if kind == "bug" else []

    HELP_ORDER = (
        "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit",
        "intake", "closes", "preflight", "mark-triaged", "needs-info", "next-entry", "nits", "groups",
        "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
        "resolve", "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift", "record",
        "setup-commit", "reset", "update",
        "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    )  # fmt: skip


    scripts/sdlc.py:143:101: E501 Line too long (107 > 100)
    tests/test_register_edits.py:10:22: F401 [*] `datetime.date` imported but unused
    tests/test_register_edits.py:13:8: F401 [*] `intents` imported but unused
    Found 3 errors.
    [*] 2 fixable with `--fix`.

### Call 71

Command:
    cat > /tmp/a.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:80]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("tests/test_retro.py",
    ("    got = sdlc.retro.register_drift(REGISTER, edit(REGISTER))\n",
     "    before, after = sdlc.parse_entries(REGISTER), sdlc.parse_entries(edit(REGISTER))\n    got = sdlc.retro.register_drift(before, after)\n"),
    ('''def test_it_commits_the_direction_doc_and_the_seeds_and_nothing_else(tmp_path, capsys) -> None:
    ''','''# 553 R15: a retrospective's seeds and re-rank, given as an edit file.

    RETRO_DAY = date(2026, 10, 24)
    SEED = "## [2026-10-24-1] [idea] Name drafts\\n\\nThe retrospective found it.\\n"


    def _retro_from(root: Path, capsys, text: str) -> tuple[int, dict]:
        path = root / ".sdlc" / "reports" / "register" / "2026-10-24.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        capsys.readouterr()
        code = sdlc.retro.cmd_retro_commit(root, RETRO_DAY, path)
        return code, json.loads(capsys.readouterr().out)


    def _ranked(tmp_path: Path, goals: bool = True) -> Path:
        """A repo with REGISTER committed, and, with `goals`, a direction doc the day's retrospective
        has edited."""
        root = _repo(tmp_path)
        _direction(root)
        (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8", newline="\\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "seed")
        if goals:
            (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\\n\\nNew.\\n", encoding="utf-8")
        return root


    def test_retro_commit_makes_a_files_edits_in_its_own_commit(tmp_path: Path, capsys) -> None:
        """553 R15: the seeds and the re-rank land in the one `Retrospective` commit, with the other
        files, the report counts them as it would a hand edit, and the file is gone after."""
        root = _ranked(tmp_path)
        edits = f"Set 2026-10-01-1 Priority: high\\nSet 2026-10-05-1 Priority:\\n\\n{SEED}"
        code, out = _retro_from(root, capsys, edits)
        assert code == 0, out
        want = REGISTER.replace("Theme: drafts\\n", "Theme: drafts\\nPriority: high\\n")
        want = want.replace("Priority: low\\n", "").rstrip("\\n") + f"\\n\\n{SEED}"
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == want
        assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
        assert _git(root, "log", "--format=%s").count("\\n") == 2, "one commit over the two there"
        assert _git(root, "show", "--name-only", "--format=", "HEAD").split() == out["paths"] == [
            ".sdlc/DIRECTION.md", ".sdlc/retros/2026-10-24.md", ".sdlc/work/inbox.md",
        ]  # fmt: skip
        assert _git(root, "status", "--short") == ""
        assert not (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").exists()


    def test_retro_commit_records_a_rerank_alone(tmp_path: Path, capsys) -> None:
        """553 R15: a file is something to record, with no other file changed."""
        root = _ranked(tmp_path, goals=False)
        code, out = _retro_from(root, capsys, "Set 2026-10-02-1 Theme: drafts\\n")
        assert code == 0 and ".sdlc/work/inbox.md" in out["paths"], out


    @pytest.mark.parametrize(
        "edits, why",
        [
            ("Update 2026-10-01-1\\n\\n## [2026-10-01-1] [idea] Else\\n\\nNo.\\n", "Update 2026-10-01-1"),
            ("Retire 2026-10-01-1: declined\\n", "Retire 2026-10-01-1"),
            ("Set 2026-10-01-1 Issue: 12\\n", "2026-10-01-1 changed beyond"),
            ("Set 2026-10-01-1 Priority: huge\\n", "Priority must be one of"),
            ("Set 2026-10-09-1 Priority: high\\n", "2026-10-09-1 isn't in the register"),
            ("## [2026-10-24-1] [bug] No severity\\n\\nIt breaks.\\n", "no `Severity:` line"),
            ("Set 2026-10-01-1 Colour: red\\n", "2026-10-24.md: line 1"),
        ],
    )
    def test_retro_commit_refuses_an_edit_that_isnt_its_own(
        tmp_path: Path, capsys, edits, why
    ) -> None:
        """553 R15: a retrospective files seeds and re-ranks; an entry is changed or retired through
        /sdlc:idea or /sdlc:bug, and a refusal leaves the register, `HEAD` and the file."""
        root = _ranked(tmp_path)
        head = _git(root, "rev-parse", "HEAD")
        code, out = _retro_from(root, capsys, edits)
        assert code == 1 and any(why in r for r in out["refusals"]), out
        assert _git(root, "rev-parse", "HEAD") == head
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == REGISTER
        assert not (root / ".sdlc" / "retros" / "2026-10-24.md").exists()
        assert (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").is_file()


    def test_retro_commit_never_takes_a_hand_edit_beside_a_file(tmp_path: Path, capsys) -> None:
        """553 R15: with a file, a register someone else is editing is refused and left alone."""
        root = _ranked(tmp_path)
        register = root / ".sdlc" / "work" / "inbox.md"
        theirs = REGISTER + "\\n## [2026-10-23-1] [idea] Theirs\\n\\nHalf wri"
        register.write_text(theirs, encoding="utf-8", newline="\\n")
        code, out = _retro_from(root, capsys, SEED)
        assert code == 1 and any(".sdlc/work/inbox.md" in r for r in out["refusals"]), out
        assert register.read_text(encoding="utf-8") == theirs


    def test_a_failed_retro_commit_puts_the_register_back(tmp_path: Path, capsys) -> None:
        """553 R15: git refusing the commit leaves the register and its place in the index as they
        were and no report, so the same file goes through on a rerun."""
        root = _ranked(tmp_path)
        hook = root / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\\nexit 1\\n", encoding="utf-8", newline="\\n")
        hook.chmod(0o755)
        code, out = _retro_from(root, capsys, SEED)
        assert code == 1 and "git commit failed" in out["refusals"][0], out
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == REGISTER
        assert _git(root, "status", "--porcelain").strip().split() == ["M", ".sdlc/DIRECTION.md"]
        source = root / ".sdlc" / "reports" / "register" / "2026-10-24.md"
        assert source.is_file()
        hook.unlink()
        assert sdlc.retro.cmd_retro_commit(root, RETRO_DAY, source) == 0, capsys.readouterr().out


    def test_retro_commit_holds_the_lock_from_its_reading_to_its_commit(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """553 R15: another session's filing waits for the whole of it, so neither loses an entry."""
        root = _ranked(tmp_path)
        held: list[str] = []
        real, lock = sdlc.retro.retro_report, sdlc.closing._main_lock

        @contextlib.contextmanager
        def watched(home):
            with lock(home):
                held.append("in")
                yield
                held.append(_git(root, "log", "-1", "--format=%s"))

        def report(*a, **k):
            held.append("report")
            return real(*a, **k)

        monkeypatch.setattr(sdlc.closing, "_main_lock", watched)
        monkeypatch.setattr(sdlc.retro, "retro_report", report)
        real_read = sdlc.register_file.read
        monkeypatch.setattr(
            sdlc.register_file, "read", lambda *a: (held.append("read"), real_read(*a))[1]
        )
        code, out = _retro_from(root, capsys, SEED)
        assert code == 0, out
        assert held[0] == "in" and held[-1] == "Retrospective 2026-10-24", held
        assert "read" in held and "report" in held


    def test_it_commits_the_direction_doc_and_the_seeds_and_nothing_else(tmp_path, capsys) -> None:
    '''))
    EOF
    python3 /tmp/a.py; sed -n 1,40p tests/test_retro.py | grep import; grep -n "Status: seed\|seed_id\|names a seed\|ids:" scripts/retro.py | head; grep -n "def insight_answers" -A45 scripts/retro.py; sed -n 7230,7340p tests/test_retro.py; tail -5 /private/tmp/claude-501/*553*/*/tasks/b06v8j8yk.output
Exit: 0
Output:
        return f"| {sdlc.retro.EXPERIENCE_FIGURE} | {rating} | {last} | {trend} |"


    def test_retro_commit_renders_the_rating_and_removes_its_draft(tmp_path, capsys) -> None:
        """190 R5: the rating and the line go into `## Experience`, the commit holds the report and
        never the draft, and the draft is gone once the commit is made."""
        root = _repo(tmp_path)
        _direction(root)
        path = _experience(root, DAY, "Answer: 2 the reviews dragged\n")
        assert sdlc.retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
        out = json.loads(capsys.readouterr().out)
        draft = sdlc.retro.experience_rel(DAY)
        assert draft not in out["paths"] and not path.exists()
        assert "experience draft removed" in out["done"]
        assert draft not in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
    scripts/sdlc.py:143:101: E501 Line too long (107 > 100)
    tests/test_register_edits.py:10:22: F401 [*] `datetime.date` imported but unused
    tests/test_register_edits.py:13:8: F401 [*] `intents` imported but unused
    Found 3 errors.
    [*] 2 fixable with `--fix`.

### Call 72

Command:
    sed -n 7040,7110p tests/test_retro.py; grep -n "^def _draft" -A22 tests/test_retro.py; grep -n "Disposition" tests/test_retro.py | head -20; ls -la /private/tmp/claude-501/*553*/*/tasks/ | tail -4
Exit: 0
Output:
    7176-    _direction(root)
    7177-    _draft(root, DAY, Speed={"Recommendation": None}, Cost={"Headline": ""})
    7178-    before = _state(root)
    7179-    assert sdlc.retro.cmd_retro_commit(root, DAY) == 1
    7180-    refusals = json.loads(capsys.readouterr().out)["refusals"]
    7181-    assert any("'Speed'" in r and "Recommendation" in r for r in refusals), refusals
    7182-    assert any("'Cost'" in r and "Headline" in r for r in refusals), refusals
    2967:        f"Disposition: {disposition}\n{reason}" + (f"By: {by}\n" if by else "")
    2976:        f"Class: {by or 'ship'} review, {where}\nDisposition: {disposition}\n{reason}"
    7154:        "Disposition": "none: nothing to act on this window",
    7189:        ({"Disposition": "seed 2026-10-30-9"}, "2026-10-30-9, which the register doesn't hold"),
    7190:        ({"Disposition": "maybe later"}, "is none of"),
    7194:    """189 R6: a `seed` names an entry in the register as it stands, and a Disposition is one of
    7214:                                    "Disposition": "seed 2026-10-24-1"})  # fmt: skip
    7223:    assert "- Disposition: seed 2026-10-24-1" in insights
    8028:Disposition: fixed
    drwxr-xr-x@ 4 <term>  wheel   128 Dec 24 21:52 .
    drwx------@ 4 <term>  wheel   128 Dec 24 21:19 ..
    -rw-r--r--@ 1 <term>  wheel   826 Dec 24 21:44 b06v8j8yk.output
    -rw-r--r--@ 1 <term>  wheel  5338 Dec 24 21:52 bda6khg04.output

### Call 73

Command:
    cat > /tmp/b.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:80]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("tests/test_retro.py",("from __future__ import annotations\n\nimport importlib.util\n","from __future__ import annotations\n\nimport contextlib\nimport importlib.util\n"),
    ('''def test_a_failed_retro_commit_puts_the_register_back(''','''def test_an_insight_may_name_a_seed_the_same_file_files(tmp_path: Path, capsys) -> None:
        """553 R15: insights are checked on the register as it will be, so a Disposition may name a
        seed the file files, and one naming a seed nothing holds is still refused."""
        root = _ranked(tmp_path)
        _draft(root, RETRO_DAY, Speed={"Disposition": "seed 2026-10-24-1"})
        code, out = _retro_from(root, capsys, SEED.replace("2026-10-24-1", "2026-10-24-2"))
        assert code == 1 and "2026-10-24-1, which the register doesn't hold" in str(out["refusals"])
        code, out = _retro_from(root, capsys, SEED)
        assert code == 0, out


    def test_a_failed_retro_commit_puts_the_register_back('''))
    p="scripts/retro.py"; s=open(p,encoding="utf-8").read()
    def sub(o,n):
        global s
        assert s.count(o)==1,(s.count(o),o[:80]); s=s.replace(o,n)
    sub('''def _draft_answers(home: Path, cfg: dict, day: date) -> tuple[list[dict] | None, list[str]]:
        """The answers in `day`'s insights draft, against this retrospective's questions and the
        register as it stands; None, with no problem, when there is no draft."""''','''def _draft_answers(
        home: Path, cfg: dict, day: date, entries: list[dict]
    ) -> tuple[list[dict] | None, list[str]]:
        """The answers in `day`'s insights draft, against this retrospective's questions and the
        register's `entries`; None, with no problem, when there is no draft."""''')
    sub('''    register = sdlc.register_path(sdlc.work_dir(home))
        text = register.read_text(encoding="utf-8") if register.is_file() else ""
        ids = {e["id"] for e in sdlc.parse_entries(text) if e["id"]}
    ''','''    ids = {e["id"] for e in entries if e["id"]}
    ''')
    sub("        answers, _ = _draft_answers(home, cfg, date.today())\n","        answers, _ = _draft_answers(home, cfg, date.today(), sdlc.inbox_entries(home))\n")
    sub('''def register_drift(old: str, new: str) -> list[str]:
        """What a retrospective did to the register beyond re-ranking: each entry the committed text
        held that''','''def register_drift(old: list[dict], new: list[dict]) -> list[str]:
        """What a retrospective did to the register beyond re-ranking: each entry the committed one
        held that''')
    sub('''for e in sdlc.parse_entries(new) if e["id"]}

        def kept''','''for e in new if e["id"]}

        def kept''')
    sub('''    for e in sdlc.parse_entries(old):
            if not e["id"]:
                continue
            if e["id"] not in after:''','''    for e in old:
            if not e["id"]:
                continue
            if e["id"] not in after:''')
    a=s.index("def cmd_retro_commit("); b=s.index("    if root.resolve() != home.resolve():",a)
    s=s[:a]+'''def _register_plan(home: Path, cfg: dict, source: Path | None) -> tuple[dict, list[str]]:
        """The register as a retrospective leaves it: its backend's plan, of the edit file `source`
        (`sdlc.edit_file()`) when given, else of nothing, for an edit made by hand; and why it can't be
        committed. Entries it had are only re-ranked (`register_drift()`), and one a file adds holds
        what its kind's skill writes (`sdlc.entry_problems()`)."""
        register, edits, refusals = sdlc.register_of(home), sdlc.register_edits(), []
        if source is not None:
            read, refusals = sdlc.read_edits(home, source)
            edits = read["edits"] if read else edits
            named = [f"Update {i}" for i in edits["update"]] + [f"Retire {i}" for i in edits["retire"]]
            refusals += [f"{line}: a retrospective files seeds and sets their rank; /sdlc:idea or "
                         "/sdlc:bug does the rest" for line in named]  # fmt: skip
        plan = register.plan(home, edits)
        refusals += plan["refusals"]
        if not refusals:
            before = sdlc.parse_entries(register.read(home, "HEAD") or "")
            refusals += register_drift(before, plan["after"])
        if source is not None:
            ranked = {i for i, _, _ in edits["set"]}
            refusals += sdlc.priority_problems([e for e in plan["after"] if e["id"] in ranked])
            seeds = [e for e in plan["after"] if e["id"] in plan["file"]]
            words = sdlc.severities(home, cfg)
            for found in sdlc.entry_problems(seeds, words, plan["after"]).values():
                refusals += found
        return plan, refusals


    def cmd_retro_commit(root: Path, today: date | None = None, source: Path | None = None) -> int:
        """Record a retrospective: one commit, `Retrospective YYYY-MM-DD`, holding the direction doc,
        the register, the product doc's outcomes, and the report it writes itself, and nothing else,
        so main is never left dirty. `source` is an edit file with its seeds and re-rank, which this
        makes itself through the register's backend (553); without one, the register is committed as
        it was edited by hand. The day's insights draft (`insights_rel()`), when there is one, is
        rendered into the report's `{{insights}}`, never committed, and removed once the commit is
        made (189 R6); the day's experience draft (`experience_rel()`) the same way, into
        `{{experience}}` (190 R5).
        Every refusal is found before anything is written, the draft's problems included. It holds
        `closing._main_lock()` from its reading to its commit, so no other session's filing comes
        between them."""
        home = sdlc.main_root(root)
        with sdlc.closing._main_lock(home):
            return _retro_commit(root, home, today or date.today(), source)


    def _retro_commit(root: Path, home: Path, day: date, source: Path | None) -> int:
        """`cmd_retro_commit()`'s work, under its lock."""
        cfg, _, _ = sdlc.load_config(home)
        stamp = day.isoformat()
        report: dict = {
            "commit": f"{sdlc.RETRO_PREFIX}{stamp}",
            "paths": [],
            "refusals": [],
            "done": [],
        }
        refusals = report["refusals"]

        def emit(code: int) -> int:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return code

        # First: it makes sure git ignores an edit file, before what git shows is read.
        register = sdlc.register_of(home)
        plan, problems = _register_plan(home, cfg, source)
        held = list(register.files(plan))
        allowed = {cfg["docs"]["direction"], *held}
        if cfg["docs"]["product"]:
            allowed.add(cfg["docs"]["product"])
    '''+s[b:]
    a=s.index("    # Staged, unstaged and untracked, by name: porcelain's",b); 
    c=s.index("    # The report is the script's to write",a)
    s=s[:a]+'''    changed = sdlc.uncommitted(home)
    '''+s[c:]
    sub('''    day = today or date.today()
        report_at = report_rel(day)
    ''','''    report_at = report_rel(day)
    ''')
    sub('''    elif not changed:
            refusals.append(f"nothing to record''','''    elif source is not None and (theirs := [p for p in held if p in changed]):
            refusals.append(
                f"{' and '.join(theirs)} has uncommitted edits: commit them with `inbox-commit` or "
                "undo them first, since --from makes its own"
            )
        elif not changed and source is None:
            refusals.append(f"nothing to record''')
    a=s.index("    # The register: a retrospective appends seeds and re-ranks"); b=s.index("    experience, problems = _draft_experience(home, day)",a)
    s=s[:a]+'''    # The register: a retrospective appends seeds and re-ranks, and nothing else; an entry leaves
        # through ship, /sdlc:idea or /sdlc:bug, never through a retro.
        refusals += problems
        answers, problems = _draft_answers(home, cfg, day, plan["after"])
        refusals += problems
    '''+s[b:]
    a=s.index("    path = home / report_at\n",b); b=s.index('''    report["done"].append("commit")
        report["sha"] = sdlc._git(home, "rev-parse"''',a)
    s=s[:a]+'''    # The register is written before the report, which counts the entries it holds.
        undo, why = register.write(home, plan) if source is not None else (lambda: None, None)
        if why:
            refusals.append(f"the register wasn't written: {why}")
            return emit(1)
        own = held if source is not None else []
        path = home / report_at
        try:
            text = retro_report(home, cfg, day, answers, experience)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\\n")
        except BaseException:
            undo()
            raise
        changed = sorted({*changed, *own, report_at})
        report["paths"] = changed
        for args in (["add", "--", *changed], ["commit", "-q", "-m", report["commit"], "--", *changed]):
            made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8",
                env=sdlc.git_env(),
            )  # fmt: skip
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink(missing_ok=True)
                undo()
                sdlc._git(home, "reset", "-q", "--", *own, report_at)
                return emit(1)
    '''+s[b:]
    sub('''        report["done"].append("experience draft removed")
        return emit(0)''','''        report["done"].append("experience draft removed")
        if source is not None:
            sdlc.drop_edit_file(home, source)
        return emit(0)''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("scripts/sdlc.py",('''    "draft rendered into the report",
    )
    def cli_retro_commit(root: Path, home: Path, args) -> int:
        return retro.cmd_retro_commit(root)
    ''','''    "draft rendered into the report",
        arg("--from", dest="source", type=Path, metavar="FILE",
            help="its seeds to file, and Set lines for the re-rank"),
    )  # fmt: skip
    def cli_retro_commit(root: Path, home: Path, args) -> int:
        return retro.cmd_retro_commit(root, source=args.source)
    '''))
    EOF
    uv run --quiet --group dev pytest -q tests/test_retro.py -k "retro_commit or register or insight" 2>&1 | tail -30; python3 /tmp/b.py; uv run --quiet --group dev ruff format scripts tests; uv run --quiet --group dev ruff check --output-format concise scripts tests
Exit: 1
Output:
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[Update 2026-10-01-1\n\n## [2026-10-01-1] [idea] Else\n\nNo.\n-Update 2026-10-01-1]
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[Retire 2026-10-01-1: declined\n-Retire 2026-10-01-1]
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[Set 2026-10-01-1 Issue: 12\n-2026-10-01-1 changed beyond]
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[Set 2026-10-01-1 Priority: huge\n-Priority must be one of]
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[Set 2026-10-09-1 Priority: high\n-2026-10-09-1 isn't in the register]
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[## [2026-10-24-1] [bug] No severity\n\nIt breaks.\n-no `Severity:` line]
    FAILED tests/test_retro.py::test_retro_commit_refuses_an_edit_that_isnt_its_own[Set 2026-10-01-1 Colour: red\n-2026-10-24.md: line 1]
    FAILED tests/test_retro.py::test_retro_commit_never_takes_a_hand_edit_beside_a_file
    FAILED tests/test_retro.py::test_a_failed_retro_commit_puts_the_register_back
    FAILED tests/test_retro.py::test_retro_commit_holds_the_lock_from_its_reading_to_its_commit
    20 failed, 31 passed, 375 deselected in 71.47s (0:01:11)
    Traceback (most recent call last):
      File "/tmp/b.py", line 145, in <module>
        a=s.index("    path = home / report_at\n",b); b=s.index('''    report["done"].append("commit")
    ValueError: substring not found
    1 file reformatted, 209 files left unchanged
    tests/test_register_edits.py:10:22: F401 [*] `datetime.date` imported but unused
    tests/test_register_edits.py:13:8: F401 [*] `intents` imported but unused
    Found 2 errors.
    [*] 2 fixable with `--fix`.

### Call 74

Command:
    tail -12 /private/tmp/claude-501/*553*/*/tasks/b06v8j8yk.output
    python3 - <<'EOF'
    s=open("/tmp/b.py").read()
    i=s.index('ed("tests/test_retro.py"'); j=s.index('p="scripts/retro.py"'); s=s[:i]+s[j:]
    s=s.replace('a=s.index("    path = home / report_at\\n",b)','a=s.index("    path = home / report_at\\n    path.parent")').replace('open(p).read()','open(p).read()')
    open("/tmp/b.py","w").write(s)
    EOF
    git diff --quiet scripts/retro.py && python3 /tmp/b.py; uv run --quiet --group dev ruff format scripts tests; uv run --quiet --group dev ruff check --output-format concise scripts tests;  uv run --quiet --group dev pytest -q tests/test_retro.py -k "retro_commit or register or insight or memo or commits" 2>&1 | tail -30
Exit: 0
Output:
    ........................................................................ [ 45%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ............................s........................................... [ 68%]
    ........................................................................ [ 75%]
    ........................................................................ [ 83%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    ................                                                         [100%]
    951 passed, 1 skipped in 577.76s (0:09:37)

    [exited with code 0]
    210 files left unchanged
    tests/test_register_edits.py:10:22: F401 [*] `datetime.date` imported but unused
    tests/test_register_edits.py:13:8: F401 [*] `intents` imported but unused
    Found 2 errors.
    [*] 2 fixable with `--fix`.
    ............................................................             [100%]
    60 passed, 367 deselected in 19.16s

### Call 75

Command:
    grep -n "pull_review\|PULL_REVIEW\|upstream\b\|UPSTREAM_PY\|SDLC_BOUND\|PAIRS" tests/test_modules.py | head -90; sed -n 1,130p tests/test_modules.py; grep -n "pull_review" tests/test_windows.py tests/test_sdlc.py tests/test_work_folder.py tests/round_gate.py tests/test_nothing_local.py tests/*.py | sort -u | grep -v "test_pull_review\|test_modules\|test_review_pr" | cut -c1-170 | head -30
Exit: 0
Output:
    PR_READING_NAMES = {
        "reader", "asked", "load", "newest", "due", "refresh", "shown", "for_status", "_at", "_ask",
        "_unknown", "PR_CACHE", "PR_EVERY", "PR_TIMEOUT", "PR_LIMIT", "PR_STATES", "LISTING",
        "WHY_MAX", "UNREAD",
    }  # fmt: skip

    # 312 R3: upstream bugs; `cli_upstream` stays in `sdlc.py`.
    UPSTREAM_NAMES = {
        "upstream_tracker", "_upstream_path", "upstream_info", "parse_upstream_input",
        "host_specifics", "_layout", "_cut_path", "_cut_host", "_tool_version", "upstream_diagnostics",
        "_fence", "upstream_body", "_upstream_record", "_write_upstream_record", "upstream_render",
        "upstream_send",
    tests/test_pull_request.py:484:    assert called == {("pull_review.py", "review_post")}, called
    tests/test_sdlc.py:2097:    for name in ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py"):
    tests/test_sdlc.py:43:    REPO / "scripts" / "pull_review.py",
    tests/test_skills.py:494:    verdicts = [answer for _, answer in sdlc.pull_review.VERDICTS.values()]
    tests/test_skills.py:497:    asked = sdlc.pull_review._review_question(got, {})
    tests/test_windows.py:32:    REPO / "scripts" / "pull_review.py",
    tests/test_windows.py:553:    modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py")
    tests/test_work_folder.py:91:    ROOT / "scripts" / "pull_review.py",

### Call 76

Command:
    sed -n 136,170p tests/test_modules.py; sed -n 425,480p tests/test_modules.py; sed -n 540,585p tests/test_modules.py; sed -n 638,700p tests/test_modules.py; sed -n 1185,1310p tests/test_modules.py; sed -n 2090,2105p tests/test_sdlc.py; sed -n 545,560p tests/test_windows.py; grep -n "UNTRIGGERED" -A12 tests/round_gate.py | head -40
Exit: 0
Output:
        missing = [name for name in modules if REPO / "scripts" / name not in SCRIPTS]
        assert not missing, f"SCRIPTS lacks {missing}"


    def test_every_factory_script_is_checked_for_windows() -> None:
        """491 R7: every script in `plugins/factory/scripts/`, each module split out of `factory.py`
        included, is in `SCRIPTS`, so the encoding and top-level-import checks never skip one."""
    33:UNTRIGGERED: dict[str, str] = {
    34-    "scripts/sdlc.py": "loaded by nearly every test file",
    35-    "plugins/factory/scripts/factory.py": "loaded by every factory test file",
    36-    "tests/factory_helpers.py": "the factory tests' shared helpers",
    37-    "tests/intents.py": "intent text shared by the factory tests",
    38-    "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
    39-    "scripts/closing.py": "close's own, tested by the close and push tests",
    40-    "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
    41-    "scripts/metrics.py": "tested by test_metrics.py",
    42-    "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
    43-    "plugins/factory/scripts/evidence.py": "tested by test_evidence.py",
    44-    "plugins/factory/scripts/holding.py": "tested by test_holding.py",
    45-    "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",

### Call 77

Command:
    python3 - <<'EOF'
    import ast,re,pathlib
    for p in sorted(pathlib.Path("scripts").rglob("*.py")):
        if p.name=="register_file.py": continue
        src=p.read_text(); lines=src.splitlines()
        for n in ast.parse(src).body:
            first=min([n.lineno]+[d.lineno for d in getattr(n,"decorator_list",[])])
            seg="\n".join(lines[first-1:n.end_lineno])
            hits=re.findall(r"\bINBOX\b|\bregister_path\b|inbox\.md",seg)
            if hits: print(p, getattr(n,"name",None) or ast.unparse(n)[:50].replace("\n"," "), len(hits), sorted(set(hits)))
    EOF
Exit: 1
Output:
    scripts/closing.py fix_trailers 1 ['INBOX']
    scripts/retro.py _register_at 1 ['INBOX']
    scripts/retro.py _is_process 1 ['INBOX']
    scripts/retro.py _seed_follow 1 ['INBOX']
    scripts/retro.py _rework 1 ['INBOX']
    scripts/retro.py _restored 1 ['INBOX']
    scripts/retro.py _spend 1 ['INBOX']
    scripts/retro.py _skip 1 ['INBOX']
    scripts/retro.py _bug_texts_at 1 ['INBOX']
    Traceback (most recent call last):
      File "<stdin>", line 5, in <module>
      File "/opt/homebrew/anaconda3/lib/python3.9/ast.py", line 50, in parse
        return compile(source, filename, mode, flags,
      File "<unknown>", line 5526
        }[state := run_records.release_state(entry, None, moved)]
                ^
    SyntaxError: invalid syntax

### Call 78

Command:
    cat > /tmp/scan.py <<'EOF'
    import ast,pathlib
    for p in sorted(pathlib.Path("scripts").rglob("*.py")):
        if p.name=="register_file.py": continue
        for n in ast.parse(p.read_text()).body:
            docs={id(c) for d in ast.walk(n) if isinstance(d,(ast.FunctionDef,ast.ClassDef)) and d.body and isinstance(d.body[0],ast.Expr) for c in ast.walk(d.body[0])}
            for c in ast.walk(n):
                if id(c) in docs: continue
                t=c.id if isinstance(c,ast.Name) else c.attr if isinstance(c,ast.Attribute) else c.value if isinstance(c,ast.Constant) and isinstance(c.value,str) else ""
                if t in("INBOX","register_path") or "inbox.md" in t:
                    print(p.name,getattr(n,"name",None) or ast.unparse(n)[:60],c.lineno,repr(t)[:90])
    EOF
    uv run --quiet python /tmp/scan.py
Exit: 0
Output:
    retro.py _seed_follow 613 'INBOX'
    retro.py _rework 4731 'INBOX'
    retro.py _restored 4857 'INBOX'
    retro.py _spend 5273 'INBOX'
    retro.py _skip 5374 'INBOX'
    retro.py _bug_texts_at 5918 'INBOX'
    sdlc.py INBOX = 'inbox.md' 263 'INBOX'
    sdlc.py INBOX = 'inbox.md' 263 'inbox.md'
    sdlc.py DOC_TEMPLATES = ('direction.md', 'issue.md', INBOX, 'notes.m 462 'INBOX'
    sdlc.py register_path 832 'INBOX'
    sdlc.py cmd_config 996 'register_path'
    sdlc.py load_change 1657 'register_path'
    sdlc.py analyze 2807 'register_path'
    sdlc.py next_entry_ids 3000 'INBOX'
    sdlc.py _nits_report 4038 'register_path'
    sdlc.py cmd_bugs 4213 'register_path'
    sdlc.py cmd_ship 7114 'register_path'
    sdlc.py retired_entries 11482 'INBOX'
    sdlc.py recorded_issues 12658 'register_path'
    sdlc.py cmd_ship_question 13220 'INBOX'

### Call 79

Command:
    for l in 832 996 1657 2807 3000 4038 4213 7114 12658 13220; do sed -n "$((l-2)),$((l+3))p" scripts/sdlc.py; echo ---; done; for l in 445 490 613 4731 4857 5273 5374 5918; do sed -n "$((l-2)),$((l+2))p" scripts/retro.py; echo ---; done; git diff scripts/sdlc.py | grep -n "^-.*retired_entries\|^+.*_seed_lines" ; grep -n "INBOX\|inbox" scripts/board.py scripts/upstream.py scripts/pull_review.py | head
Exit: 0
Output:
        register = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"

        def code(path: str) -> bool:
    ---
    def _skip(home: Path):
        """The paths the architecture and pruning passes leave out: change folders and the register."""
        register = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
        return lambda path: path.startswith(sdlc.CHANGE_FOLDERS) or path == register

    ---
        """Each register entry's title and prose, by id, as the commit `sha` held the register: a
        fixed bug's text at its fixing change's own commit, before close retired it (429 R8)."""
        raw = sdlc._git(home, "show", f"{sha}:{sdlc.work_rel(home)}/{sdlc.INBOX}")
        return {
            e["id"]: "\n".join([e["title"], *e["text"]]) for e in sdlc.parse_entries(raw or "")
    ---
    125:+    seeds: dict[str, list[int]] = {idea: _seed_lines(entries, idea) for idea in named}
    134:+        if ENTRY_ID_RE.match(fixed) and _seed_lines(entries, fixed):
    146:+def _seed_lines(entries: str, idea: str) -> list[int]:
    scripts/upstream.py:164:    for e in sdlc.inbox_entries(home):

### Call 80

Command:
    cat > /tmp/c.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:80]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("tests/test_modules.py",
    ('PULL_REVIEW_PY = ROOT / "scripts" / "pull_review.py"\n','PULL_REVIEW_PY = ROOT / "scripts" / "pull_review.py"\nREGISTER_FILE_PY = ROOT / "scripts" / "register_file.py"\n'),
    ('''# The modules bound to `sdlc.py`, each of whose''','''# 553: the register kept as a file, one backend of `sdlc.register_of()`: its four calls.
    REGISTER_FILE_NAMES = {"read", "plan", "write", "files"}

    # The modules bound to `sdlc.py`, each of whose'''),
    ('''    "pull_review": PULL_REVIEW_PY,
    }
    ''','''    "pull_review": PULL_REVIEW_PY,
        "register_file": REGISTER_FILE_PY,
    }
    '''),
    ('''        id="pull_review",
        ),
        *(''','''        id="pull_review",
        ),
        pytest.param(
            SDLC_PY,
            REGISTER_FILE_PY,
            "register_file",
            "sdlc",
            REGISTER_FILE_NAMES,
            _beside("register_file"),
            id="register_file",
        ),
        *('''),
    ('''        pytest.param(SDLC_PY, PULL_REVIEW_PY, PULL_REVIEW_NAMES, id="pull_review"),
    ''','''        pytest.param(SDLC_PY, PULL_REVIEW_PY, PULL_REVIEW_NAMES, id="pull_review"),
            pytest.param(SDLC_PY, REGISTER_FILE_PY, REGISTER_FILE_NAMES, id="register_file"),
    '''),
    ('''def test_the_docs_point_to_the_new_modules() -> None:
    ''','''def test_the_register_file_docstring_holds_the_rules() -> None:
        """553: `register_file.py`'s docstring is the contract a second backend keeps."""
        doc = _module_doc(REGISTER_FILE_PY)
        rules = ("register_of()", "`read(root, at=None)`", "`plan(home, edits, at=None, landing=False)`",
                 "`write(home, plan)`", "`files(plan)`", "sibling")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"register_file.py's docstring lacks {missing}"


    # 553 R12: what else in `scripts/` names the register's file, and why it may. None opens it.
    HISTORY = "reads what a commit held, which stays a file whatever the backend"
    NAMES_IT = "names the path in a message or a report"
    LEAVES_OUT = "leaves the path out of what it counts"
    NAMES_THE_REGISTER = {
        ("sdlc.py", "INBOX"): "the file's name itself",
        ("sdlc.py", "DOC_TEMPLATES"): "the name of the template a new register starts from",
        ("sdlc.py", "register_path"): "the path itself, which the backend and the messages read",
        ("sdlc.py", "cmd_config"): "`config`'s `work.register` key",
        ("sdlc.py", "load_change"): NAMES_IT,
        ("sdlc.py", "analyze"): NAMES_IT,
        ("sdlc.py", "_nits_report"): NAMES_IT,
        ("sdlc.py", "cmd_bugs"): NAMES_IT,
        ("sdlc.py", "cmd_ship"): NAMES_IT,
        ("sdlc.py", "recorded_issues"): NAMES_IT,
        ("sdlc.py", "cmd_ship_question"): NAMES_IT,
        ("sdlc.py", "next_entry_ids"): HISTORY,
        ("sdlc.py", "retired_entries"): HISTORY,
        ("closing.py", "fix_trailers"): HISTORY,
        ("retro.py", "_register_at"): HISTORY,
        ("retro.py", "_seed_follow"): HISTORY,
        ("retro.py", "_restored"): HISTORY,
        ("retro.py", "_bug_texts_at"): HISTORY,
        ("retro.py", "_is_process"): LEAVES_OUT,
        ("retro.py", "_rework"): LEAVES_OUT,
        ("retro.py", "_spend"): LEAVES_OUT,
        ("retro.py", "_skip"): LEAVES_OUT,
    }


    def _names_the_register(source: str) -> set[str]:
        """Each top-level function, class or assignment in `source` whose code, docstrings aside,
        holds `INBOX`, `register_path` or a string with `inbox.md` in it."""
        found = set()
        for top in ast.parse(source).body:
            prose = {
                id(node.body[0].value)
                for node in ast.walk(top)
                if isinstance(node, ast.FunctionDef | ast.ClassDef)
                and isinstance(node.body[0], ast.Expr)
            }
            for node in ast.walk(top):
                said = getattr(node, "id", None) or getattr(node, "attr", None)
                if isinstance(node, ast.Constant) and id(node) not in prose:
                    said = "INBOX" if "inbox.md" in str(node.value) else None
                if said in ("INBOX", "register_path"):
                    found.add(getattr(top, "name", None) or ast.unparse(top.targets[0]))
        return found


    def test_only_the_backend_opens_the_register_s_file() -> None:
        """553 R12: `register_file.py` alone reads or writes the current register's file; everything
        else in `scripts/` that names it is listed with its reason."""
        found = {
            (path.name, name)
            for path in sorted((ROOT / "scripts").rglob("*.py"))
            if path != REGISTER_FILE_PY and path.name != "__init__.py"
            for name in _names_the_register(path.read_text(encoding="utf-8").partition("\\0")[0])
        }
        assert not found - set(NAMES_THE_REGISTER), (
            f"read and write the register through `register_of()`: {found - set(NAMES_THE_REGISTER)}"
        )
        assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
        planted = \'def peek(root):\\n    return (root / ".sdlc/work/inbox.md").read_text()\\n\'
        assert _names_the_register(planted) == {"peek"}, "the control"


    def test_the_docs_point_to_the_new_modules() -> None:
    '''),
    ('''                         ("pull_review", PULL_REVIEW_PY)):  # fmt: skip
            assert path''','''                         ("pull_review", PULL_REVIEW_PY),
                             ("register_file", REGISTER_FILE_PY)):  # fmt: skip
            assert path'''),
    ('''    assert sdlc.pull_review.sdlc.__dict__ is vars(sdlc)
    ''','''    assert sdlc.pull_review.sdlc.__dict__ is vars(sdlc)
        assert sdlc.register_file.sdlc.__dict__ is vars(sdlc)
    '''),
    ('''        pytest.param(PULL_REVIEW_PY, "sdlc", id="pull_review"),
    ''','''        pytest.param(PULL_REVIEW_PY, "sdlc", id="pull_review"),
            pytest.param(REGISTER_FILE_PY, "sdlc", id="register_file"),
    '''))
    s=open("tests/test_modules.py").read().replace('.partition("\\0")[0]','').replace(' and path.name != "__init__.py"','')
    open("tests/test_modules.py","w",newline="\n").write(s)
    ed("tests/test_windows.py",('    REPO / "scripts" / "pull_review.py",\n','    REPO / "scripts" / "pull_review.py",\n    REPO / "scripts" / "register_file.py",\n'),
    ('''    modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py")
    ''','''    modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py",
                   "register_file.py")  # fmt: skip
    '''))
    ed("tests/test_sdlc.py",('    REPO / "scripts" / "pull_review.py",\n','    REPO / "scripts" / "pull_review.py",\n    REPO / "scripts" / "register_file.py",\n'),
    ('''    for name in ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py"):
    ''','''    for name in ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py",
                     "register_file.py"):  # fmt: skip
    '''))
    ed("tests/test_work_folder.py",('    ROOT / "scripts" / "pull_review.py",\n','    ROOT / "scripts" / "pull_review.py",\n    ROOT / "scripts" / "register_file.py",\n'))
    EOF
    python3 /tmp/c.py; uv run --quiet --group dev ruff format tests; uv run --quiet --group dev ruff check --output-format concise tests; uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_windows.py tests/test_work_folder.py 2>&1 | tail -30;  uv run --quiet --group dev pytest -q tests/test_sdlc.py -k "guard or main_itself or names_main or gh" 2>&1 | tail -30
Exit: 0
Output:
            para = agents[agents.index("**Modules loaded by path.**") :]
            para = para[: para.index("\n\n")]
            script = _tree(SDLC_PY)
            layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
            for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                                 ("pr_reading", PR_READING_PY), ("upstream", UPSTREAM_PY),
                                 ("pull_review", PULL_REVIEW_PY),
                                 ("register_file", REGISTER_FILE_PY)):  # fmt: skip
    >           assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
    E           AssertionError: *Modules loaded by path* doesn't name register_file.py
    E           assert 'register_file.py' in "**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,\n`upstream.py`, `pul...ing's or the train's,\nor only code there calls it (`tests/test_modules.py`).
    E            +  where 'register_file.py' = PosixPath('<path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/register_file.py').name

    tests/test_modules.py:762: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_docs_point_to_the_new_modules - Assert...
    1 failed, 643 passed in 46.35s
    .......................                                                  [100%]
    23 passed, 344 deselected in 1.89s
    [This command modified 2 files you've previously read: tests/test_sdlc.py, tests/test_windows.py. Call Read before editing.]

### Call 81

Command:
    sed -n 1,165p tests/test_register_lands.py
Exit: 0
Output:
        code, out = _close(root, "001", capsys)
        assert code == 0, out
        assert _git(root, "rev-parse", "main~1") == tip, "the Close commit's parent is the change"
        assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {folder.name}"
        names = _git(root, "show", "--name-only", "--format=", "main").splitlines()
        assert INBOX in names
        assert _git(root, "status", "--porcelain") == ""
        text = _register(root)
        assert "2026-10-01-2" not in text and "2026-10-01-5" not in text and "2026-10-01-4" not in text
        assert text.endswith("The one B takes.\n\n" + _entry("2026-10-02-1", "Page the drafts"))
        assert "Sdlc-Fixes: 2026-10-01-5 severity=low" in _git(root, "log", "-1", "--format=%B")


    def test_close_refuses_a_held_id_the_base_holds_otherwise_before_merging(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R6: refused with the other preconditions, so the merge never runs."""
        root = _repo(tmp_path)
        tree, folder = _open(root, "reopen")
        _held(folder, _entry("2026-10-01-1", "Someone else's"))

### Call 82

Command:
    cat >> tests/test_register_lands.py <<'EOF'


    # ---------------------------------------------------------------- 553 R13: another backend

    KEPT = ".sdlc/work/register.json"


    class _Kept:
        """A stand-in backend of `register_of()`'s four calls: the entries as JSON, each one's text by
        its id, in a path of its own. `calls` notes who reached it."""

        def __init__(self) -> None:
            self.calls: list[str] = []

        def _held(self, root: Path, at: str | None) -> dict[str, str] | None:
            if at is None:
                path = root / KEPT
                return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
            text = sdlc._git(root, "show", f"{at}:{KEPT}")
            return json.loads(text) if text else None

        def read(self, root: Path, at: str | None = None) -> str | None:
            self.calls.append("read")
            held = self._held(root, at)
            return None if held is None else "\n".join(held.values())

        def plan(self, home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
            self.calls.append("plan")
            was = self._held(home, at) or {}
            now, chunks = dict(was), edits["chunks"]
            gone = [i for i in edits["retire"] if i not in now]
            retired = [i for i in edits["retire"] if now.pop(i, None) is not None]
            for i, key, value in edits["set"]:
                kept = [ln for ln in now[i].splitlines() if not ln.startswith(f"{key}:")]
                now[i] = "\n".join([*kept, *([f"{key}: {value}"] if value else [])]) + "\n"
            now.update({i: chunks[i] for i in edits["update"]})
            skipped = [i for i in edits["file"] if now.get(i) == chunks[i]]
            clash = [i for i in edits["file"] if i in now and i not in skipped]
            filed = [i for i in edits["file"] if i not in now]
            now.update({i: chunks[i] for i in filed})
            entries = [sdlc.parse_entries("\n".join(held.values())) for held in (was, now)]
            updated = [*edits["update"], *(i for i, _, _ in edits["set"])]
            return {"file": filed, "update": updated, "retire": retired, "gone": gone,
                    "skipped": skipped, "clash": clash, "refusals": [f"{i} is taken" for i in clash],
                    "before": entries[0], "after": entries[1], "held": now}  # fmt: skip

        def write(self, home: Path, plan: dict):
            self.calls.append("write")
            path = home / KEPT
            was = path.read_bytes()
            path.write_text(self.files(plan)[KEPT], encoding="utf-8", newline="\n")
            return (lambda: path.write_bytes(was)), None

        def files(self, plan: dict) -> dict[str, str]:
            self.calls.append("files")
            return {KEPT: json.dumps(plan["held"], indent=1) + "\n"}


    def _keeping(root: Path) -> dict[str, str]:
        return json.loads((root / KEPT).read_text(encoding="utf-8"))


    def test_a_second_backend_needs_no_edit_to_a_caller(tmp_path, capsys, monkeypatch) -> None:
        """553 R13: with another backend behind `register_of()`, `entries`, `inbox-commit --from`,
        `retro-commit --from` and a whole close each reach it, and nothing opens or makes
        `inbox.md`."""
        root = _repo(tmp_path)
        first = {f"2026-10-01-{n}": _entry(f"2026-10-01-{n}", f"Draft {n}") for n in (1, 2, 3)}
        _git(root, "rm", "-q", INBOX)
        (root / ".sdlc" / "work").mkdir(exist_ok=True)
        (root / KEPT).write_text(json.dumps(first, indent=1) + "\n", encoding="utf-8", newline="\n")
        (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n", encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "another backend")
        kept, opened = _Kept(), []
        monkeypatch.setattr(sdlc, "register_of", lambda where: kept)
        for name in ("read", "plan", "write", "files"):
            monkeypatch.setattr(sdlc.register_file, name, lambda *a, _n=name, **k: opened.append(_n))
        for name in ("read_text", "read_bytes", "write_text", "write_bytes", "open"):
            real = getattr(Path, name)

            def noted(self, *a, _real=real, **k):
                if self.name == "inbox.md" and ".sdlc" in self.parts:
                    opened.append(str(self))
                return _real(self, *a, **k)

            monkeypatch.setattr(Path, name, noted)
        monkeypatch.chdir(root)

        def edits(name: str, text: str) -> Path:
            path = root / sdlc.REGISTER_EDITS / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
            return path

        def reached() -> set[str]:
            calls, kept.calls = set(kept.calls), []
            return calls

        capsys.readouterr()
        assert sdlc.cmd_entries(root, ["2026-10-01-2"]) == 0
        assert capsys.readouterr().out.rstrip("\n") == first["2026-10-01-2"].rstrip("\n")
        assert reached() == {"read"}

        seed = _entry("2026-10-02-1", "Page the drafts")
        asked = edits("a.md", f"Retire 2026-10-01-3: declined\nSet 2026-10-01-1 Theme: drafts\n\n{seed}")
        assert sdlc.cmd_inbox_commit(root, source=asked) == 0, capsys.readouterr().out
        assert _git(root, "log", "-1", "--format=%s") == (
            "File 2026-10-02-1; Retire 2026-10-01-3; Update 2026-10-01-1"
        )
        assert _git(root, "show", "--name-only", "--format=", "HEAD") == KEPT
        assert list(_keeping(root)) == ["2026-10-01-1", "2026-10-01-2", "2026-10-02-1"]
        assert {"plan", "write", "files"} <= reached()

        day = sdlc.date(2026, 10, 24)
        seed = _entry("2026-10-24-1", "Name drafts")
        asked = edits("b.md", f"Set 2026-10-01-1 Priority: high\n\n{seed}")
        assert sdlc.retro.cmd_retro_commit(root, day, asked) == 0, capsys.readouterr().out
        assert KEPT in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert "Priority: high" in _keeping(root)["2026-10-01-1"] and "2026-10-24-1" in _keeping(root)
        assert {"plan", "write", "files"} <= reached()

        tree, folder = _open(root, "reopen", "2026-10-01-2")
        _held(folder, _entry("2026-10-25-1", "Held to close"))
        _ship(root, tree, folder)
        reached()
        code, out = _close(root, "001", capsys)
        assert code == 0 and "register_left" not in out, out
        assert _git(root, "log", "-1", "--format=%s") == f"Close {folder.name}"
        assert KEPT in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert "2026-10-01-2" not in _keeping(root) and "2026-10-25-1" in _keeping(root)
        assert _git(root, "status", "--porcelain") == ""
        assert {"plan", "write", "files"} <= reached()

        assert opened == [] and not (root / INBOX).exists(), opened
        assert INBOX not in _git(root, "ls-files").splitlines()
    EOF
    python3 - <<'EOF'
    p="tests/test_register_edits.py"; s=open(p,encoding="utf-8").read()
    s=s.replace("from datetime import date\n","").replace("import intents\nimport pytest","import pytest")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    p="tests/test_modules.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('''"`read(root, at=None)`", "`plan(home, edits, at=None, landing=False)`",
                 ''','''"`read(root, at=None)`",
                 "`plan(home, edits, at=None, landing=False)`", ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev ruff format tests; uv run --quiet --group dev ruff check --output-format concise tests;uv run --quiet --group dev pytest -q tests/test_register_lands.py 2>&1 | tail -50
Exit: 0
Output:
    tests/test_register_lands.py:557:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = PosixPath('<tmp>/pytest-of-<user>/pytest-5347/test_a_second_backend_needs_no0/repo/.sdlc/work')
    mode = 511, parents = False, exist_ok = True

        def mkdir(self, mode=0o777, parents=False, exist_ok=False):
            """
            Create a new directory at this given path.
            """
            try:
    >           os.mkdir(self, mode)
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-5347/test_a_second_backend_needs_no0/repo/.sdlc/work'

    ../../../../../.local/share/uv/python/cpython-3.14.11-macos-aarch64-none/lib/python3.14/pathlib/__init__.py:1011: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_register_lands.py::test_a_second_backend_needs_no_edit_to_a_caller
    1 failed, 19 passed in 10.44s
    [This command modified 1 file you've previously read: tests/test_register_lands.py. Call Read before editing.]

### Call 83

Command:
    python3 - <<'EOF'
    p="tests/test_register_lands.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('(root / ".sdlc" / "work").mkdir(exist_ok=True)','(root / ".sdlc" / "work").mkdir(parents=True)')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    p="tests/test_modules.py"; s=open(p,encoding="utf-8").read()
    i=s.index('    rules = ("register_of()"'); j=s.index("    missing",i)
    s=s[:i]+'''    rules = ("register_of()", "`read(root, at=None)`", "`write(home, plan)`", "`files(plan)`",
                 "`plan(home, edits, at=None, landing=False)`", "sibling")  # fmt: skip
    '''+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev ruff check --output-format concise tests;uv run --quiet --group dev pytest -q tests/test_register_lands.py tests/test_modules.py -k "second_backend or register_file" 2>&1 | tail -50
Exit: 0
Output:
    All checks passed!
    ......                                                                   [100%]
    6 passed, 211 deselected in 2.17s

### Call 84

Command:
    cat skills/idea/SKILL.md
Exit: 0
Output:
    it next comes up to date. On a refusal, say what it printed and stop. It never pushes.

    **Then the notes, once it is committed.** `Write` them as approved to the `path` that `notes` in
    its report gives for the id, in the main checkout from anywhere. A null `path` means git wouldn't
    ignore them there: write none, and give its `why`. For a retirement, `notes_removed` names the entry
    whose notes went with it, and `notes_failed` any the script couldn't remove.

    ## Step 6 — Report and stop

    Give the commit, the entry's id, where its notes are when it has any, and the next action: the
    command `status` names for it when the human wants it built now, which starts the change that builds
    it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
    `/sdlc:status` puts it forward.

    ## Out of scope

    - Building the idea, or opening the change that builds it: that's the command `status` names.
    - Bugs: `/sdlc:bug` files them. Nits: ship and the factory's landing file those; this skill
      only retires one.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.

### Call 85

Command:
    cat skills/bug/SKILL.md; ls skills/idea skills/bug skills/triage skills/retro skills/intent
Exit: 0
Output:
    - Fixing the bug, or opening the change that builds it: that's the command `status` names.
    - Ideas: `/sdlc:idea` files them. Nits: ship writes those.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
    skills/bug:
    SKILL.md

    skills/idea:
    SKILL.md

    skills/intent:
    batch.md
    SKILL.md

    skills/retro:
    insights.md
    SKILL.md

    skills/triage:
    SKILL.md

### Call 86

Command:
    cat skills/triage/SKILL.md; grep -n "inbox\|register" skills/triage/*.md | grep -v "SKILL.md" | head
Exit: 0
Output:
    close will do, and, with `dangling_unread`, that no dangling issue was offered, and why. Then the
    next action: the command `status` names for an entry the human wants built now, which starts
    the change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent`
    otherwise), or nothing, and `/sdlc:status` puts the new entries forward with the rest.

    ## Out of scope

    - Fixing anything, or opening the change that builds it: that's the command `status` names.
    - Closing an issue an entry or a change records: it closes when its change lands, after ship asks.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
    3:description: Triage the GitHub issues people filed — reads the open issues no change claims, checks each against the code and the closed changes, proposes a verdict with its evidence (file it as an idea or a bug, add it to an open change'
    16:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
    29:an inbox entry, a place on an open change's `closes:` line, or a verdict that closes it now. Every
    32:**One record per issue, written before the issue is told.** The register's commit, or the change's
    52:  also flagged `uncommitted` stopped before its commit: its entry is in the register but not
    53:  committed, so Step 5's `inbox-commit` comes first, and `mark-triaged` after it. One flagged
    101:- **Related to an open entry**: the same request or report as an entry already in the register. The
    156:Propose a new entry's `Theme:` as `/sdlc:idea` and `/sdlc:bug` do, from the words the register's
    168:> `File these entries in .sdlc/work/inbox.md and commit them, with each verdict that closes an issue, as "<subject>"; add the covered issues to their changes' closes: lines; ask the needs-info issues' authors; then label, comment on and
    187:**The register is the file `config`'s `work.register` names.** Write entries there, never into a

### Call 87

Command:
    grep -n -i "register\|inbox\|Edit\b\|allowed-tools\|^## \|work\.\|commit" skills/retro/SKILL.md; grep -n -i "register\|inbox" skills/retro/insights.md; grep -n -i "register\|inbox\|sdlc.py ship" skills/intent/SKILL.md; ls skills/*/ | head -60; git grep -n "work\.register\|inbox-commit\|inbox\.md" -- skills plugins/*/skills plugins/factory/agents plugins/factory/prompts evals guide defaults | grep -v "skills/\(idea\|bug\|triage\|retro\)/SKILL" | cut -c1-200
Exit: 0
Output:
    plugins/factory/agents/autopilot-planner.md:26:The rank is where you start, not the plan. Read each candidate's entry in `.sdlc/work/inbox.md` and
    plugins/factory/agents/builder.md:18:run. Nor do you ever edit the register, `.sdlc/work/inbox.md`, even to make a check green: an
    plugins/factory/skills/review/SKILL.md:23:that ignores itself; the bugs in it reach `.sdlc/work/inbox.md` only through `/sdlc:bug`, which
    plugins/factory/skills/review/SKILL.md:102:- Writing `.sdlc/work/inbox.md` or committing: `/sdlc:bug` files bugs.
    skills/intent/SKILL.md:3:description: Open a new change to this repo by capturing why it's worth making — interviews the human, drafts .sdlc/work/NNN-slug/intent.md (Stage 1 of the repo's process doc)
    skills/intent/SKILL.md:51:the register, the file `config`'s `work.register` names, if there is one, for a seed that matches what the human is describing; an
    skills/intent/SKILL.md:336:If the change came from a `.sdlc/work/inbox.md` seed: set `idea:` in the frontmatter to that entry's
    skills/ship/SKILL.md:228:it Important. One that costs a design call (L) is an idea for `.sdlc/work/inbox.md`, not a nit. One that
    skills/ship/SKILL.md:230:proposed as `[nit]` entries in `.sdlc/work/inbox.md`.
    skills/ship/SKILL.md:311:**Ids.** Take an id for every entry this ship would file in `.sdlc/work/inbox.md`, the new nits, the
    skills/ship/SKILL.md:327:`.sdlc/work/inbox.md`: `/sdlc:close` deletes those entries in its `Close` commit, and records
    skills/ship/SKILL.md:358:> `Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, without the fresh review (<why>), with assumed decisions D2 and D3 confirmed as shown and D4 changed
    skills/ship/SKILL.md:407:**The change's branch never edits the register** (`config`'s `work.register`,
    skills/ship/SKILL.md:408:`.sdlc/work/inbox.md`), and `sdlc.py ship` refuses an uncommitted edit to it. Every entry this ship
    skills/ship/SKILL.md:425:If the change came from a `.sdlc/work/inbox.md` seed and the built thing deviated from the sketch, say
    skills/ship/conflict.md:30:other's dropped. In `.sdlc/work/inbox.md`, which only a branch shipped before entries were held
    skills/ship/undone.md:10:- **carry it forward:** a new seed, filed in `.sdlc/work/inbox.md` when the change closes, with a
    skills/status/SKILL.md:25:**Do not read the process doc, the review, `.sdlc/work/inbox.md`, or any `intent.md`/`spec.md`/`plan.md`**
    skills/status/SKILL.md:92:**`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
    skills/uninstall/SKILL.md:21:**What stays**: `.sdlc/work/` (the repo's record of its changes, and `.sdlc/work/inbox.md`), `AGENTS.md` and

### Call 88

Command:
    grep -n "work\.register\|inbox-commit\|inbox\.md\|READS_CONFIG\|\"Edit\"\|- Edit" tests/test_skills.py | cut -c1-170; grep -n "^READS_CONFIG" -A75 tests/test_skills.py; sed -n 1060,1110p tests/test_skills.py; sed -n 460,582p skills/retro/SKILL.md
Exit: 0
Output:
    and `Theme:` lines. A refusal naming an id means the draft lost it: put it back, carried or
    struck with its status (or the entry as it was), show the change and ask again. That commit is the
    next retrospective's boundary.

    ## Step 7 — Report and stop

    Give the commit, the direction doc's path, the report's path, the status changes, the seeds added, the priority and
    theme lines set, whether a rating was recorded (and the rating, or that none was given), and the
    proposed intent titles, each with its id and `run /sdlc:intent I<n> to open it`. Name each
    retire candidate with `/sdlc:idea <id>`, for the person to retire, or not, one at a time. With no product doc, end with: `No product doc,
    so no product pass: run /sdlc:setup product to add one.` When `tests.times.state` isn't `ok`, end
    with: `No test times, so the pruning pass rests on history alone: set retro.test_times to run it
    on run times too.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not
    in your host list: run sdlc.py hosts in a terminal to see them and add or exclude each.` When
    `hosts.read.at.local` is above 0, end with: `<n> host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote's.` When
    `harness.state` is `unmeasured`, end with: `No Claude Code snapshot: run sdlc.py harness in a
    terminal (free), or sdlc.py harness --probe (one paid call) to record its built-ins too.` Then
    stop.

    ## Out of scope

### Call 89

Command:
    sed -n 1,60p skills/retro/SKILL.md; sed -n 110,122p skills/retro/SKILL.md; sed -n 236,258p skills/retro/SKILL.md; sed -n 420,460p skills/retro/SKILL.md; sed -n 1,70p skills/intent/SKILL.md; sed -n 330,352p skills/intent/SKILL.md; grep -n "register\|Read" skills/intent/batch.md skills/retro/insights.md | head -20
Exit: 0
Output:
    entry by it. That line is all that marks a seed taken: `status`, `bugs`, `nits` and `groups` read
    it from the open change. Leave the register itself alone, the entry's tag and prose included: an
    edit to it on the change's branch would conflict with every inbox commit on the base branch.

    If the change fixes a `[bug]` entry, the one its argument named or any the human says it fixes:
    add `fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the
    entry's own description and repro. Leave the entry as it is, tag and all: `status` leaves out a
    bug an open change fixes, `sdlc.py ship` deletes it with the fix, and `/sdlc:close` records it on
    the `Close` commit as an `Sdlc-Fixes:` trailer, which is how `/sdlc:retro` counts it fixed.

    If a seed or bug it takes has an `Issue:` line, add the `closes:` line Step 3 showed under
    `depends_on:`, every number of each, so the issues they were filed from close with the change. `/sdlc:ship`
    asks about each one before it does, and the `sync` below makes each a sub-issue of the change's
    issue and comments on it that the change took it on, so its filer follows the change from now.
    skills/intent/batch.md:10:Split the argument on `;` into groups, in order. Each group is one or more register ids, then
    skills/intent/batch.md:15:where the person can change them. Then read the batch against the register and the open changes:
    skills/intent/batch.md:26:**With `refusals`, show each and stop:** an id the register doesn't hold or an open change already
    skills/intent/batch.md:28:group, a cycle. A change no register entry describes isn't a batch's: it goes through a run of its
    skills/intent/batch.md:34:are. Read the notes of every id in every group, as Step 0 reads one change's. Draft each
    skills/intent/batch.md:70:   as a single run answered `yes, for the factory` writes them. The register is never edited.

### Call 90

Command:
    wc -c .sdlc/work/inbox.md; sed -n 540,565p tests/test_skills.py; sed -n 1005,1030p tests/test_skills.py; sed -n 1212,1290p tests/test_skills.py; sed -n 1330,1340p tests/test_skills.py; grep -n "def _steps" -A14 tests/test_skills.py; sed -n 1925,1950p tests/test_skills.py; sed -n 2735,2760p tests/test_skills.py
Exit: 0
Output:
        steps = _steps("triage")
        assert "WAIT" in steps["4"] and "Write nothing until the human says yes" in steps["4"]
        assert "its verdict and its evidence or reason" in steps["3"]
        decide = "Propose; never decide. The kind, the severity and every verdict are the human's"
        assert decide in steps["2"]
        before = " ".join(steps[n] for n in ("0", "1", "2", "3", "4"))
        for write in ("inbox-commit", "mark-triaged", "needs-info", "sync"):
            run = f"/scripts/sdlc.py {write}"
            assert run not in before, f"{write} runs only after the WAIT"
            assert run in steps["5"]
        first = steps["5"].index("/scripts/sdlc.py inbox-commit")
        then = steps["5"].index("/scripts/sdlc.py mark-triaged")
        assert first < then, "the record is committed before any issue is told"


    def test_ship_asks_about_each_issue_it_would_close_and_splits_off_the_rest() -> None:
        steps, closes = _steps("ship"), _steps("ship", "closes.md")
        assert "sdlc.py preflight <NNN>" in steps["0"] and "**`closes`**" in steps["0"]
        assert "**issues it closes** (`closes.md`)" in steps["4"]
        assert "ask, issue by issue, whether this change resolved it" in closes["4"]

### Call 91

Command:
    cat > /tmp/d.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:80]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    s=open("tests/test_skills.py",encoding="utf-8").read()
    i=s.index("READS_CONFIG = {"); j=s.index("\n}\n",i)
    b=s[i:j]
    a,c=b.split('    "sdlc:health"',1)
    c=c.replace('"work.register"','"work.edits"')
    a=a.replace('''        "git.base",
            "work.register",
            "factory.enabled",''','''        "git.base",
            "factory.enabled",''')
    s=s[:i]+a+'    "sdlc:health"'+c+s[j:]
    open("tests/test_skills.py","w",encoding="utf-8",newline="\n").write(s)
    ed("tests/test_skills.py",
    ('''    """An idea's id comes from `next-entry` and its commit from `inbox-commit`, which takes the
        entry's id from a change's worktree; it retires''','''    """An idea's id comes from `next-entry` and its commit from `inbox-commit`, which takes the
        approved edit as a file from any checkout (553); it retires'''),
    ('"sdlc.py inbox-commit <id>" in text','"sdlc.py inbox-commit --from <file>" in text'),
    ('''    question, and writes each line in place."""''','''    question, and gives each line to the script, which sets it in place."""'''),
    ('''    assert "set each approved `Priority:` and `Theme:` line in place" in steps["6"]
    ''','''    assert "a `Set <id> Priority:` or `Set <id> Theme:` line for each approved one" in steps["6"]
        assert "sdlc.py retro-commit --from <file>" in steps["6"]
    '''),
    ('''        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)',
    ''','''        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)',
            'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)',
    '''),
    ('''def test_idea_retires_a_nit() -> None:
    ''','''# 553: the skills that change the register give the script the approved text as a file, and read
    # the register from the script too.
    FILES_THROUGH_THE_SCRIPT = ("idea", "bug", "triage", "retro")
    HANDLES_RE = re.compile(r"\\b(?:edit|write|read)\\b", re.IGNORECASE)
    THE_REGISTER_RE = re.compile(r"\\bregister\\b|inbox\\.md|work\\.register")


    def _handles_the_register(text: str) -> list[str]:
        """The sentences of a skill's `text` that pair editing, writing or reading with the register,
        a WAIT's quoted question aside: a sentence ends at its stop, a blank line or a list item."""
        prose = re.sub(r"```.*?```", "", text, flags=re.S)
        prose = re.sub(r"^> .*$", "", prose, flags=re.M)
        parts = re.split(r"(?<=[.:;?!])\\s+|\\n\\s*\\n|\\n\\s*(?:[-*]|\\d+\\.)\\s", prose)
        flat = (" ".join(p.split()) for p in parts)
        return [p for p in flat if HANDLES_RE.search(p) and THE_REGISTER_RE.search(p)]


    @pytest.mark.parametrize("name", FILES_THROUGH_THE_SCRIPT)
    def test_no_filing_skill_handles_the_register_itself(name: str) -> None:
        """553 R17: no sentence of the four, side files included, has the model edit, write or read
        the register: the script prints it and changes it."""
        assert _handles_the_register(_skill_text(ROOT / "skills" / name / "SKILL.md")) == []


    @pytest.mark.parametrize(
        "said",
        [
            "Read the register, the file `config`'s `work.register` names. If an entry covers it, stop.",
            "Then:\\n\\n`Edit` the register as approved: append it.",
            "1. `Edit` the register: append each.\\n2. Commit.",
            "If it isn't there, `Write` `.sdlc/work/inbox.md` first.",
        ],
    )
    def test_the_register_scan_finds_the_old_wording(said: str) -> None:
        """553 R17, the control: the sentences the skills had each fail the scan."""
        assert len(_handles_the_register(said)) == 1


    @pytest.mark.parametrize("name", ["idea", "bug"])
    def test_filing_an_entry_needs_no_edit_tool(name: str) -> None:
        """553 R17: `/sdlc:idea` and `/sdlc:bug` change no file in place, so neither is given `Edit`."""
        tools = frontmatter.load(ROOT / "skills" / name / "SKILL.md")["allowed-tools"]
        assert "Edit" not in tools and "Write" in tools


    @pytest.mark.parametrize("name", [*FILES_THROUGH_THE_SCRIPT, "intent"])
    def test_the_register_is_read_through_the_script(name: str) -> None:
        """553 R18: each reads the main checkout's entries with `sdlc.py entries`, before its WAIT."""
        skill = ROOT / "skills" / name / "SKILL.md"
        run = f'{RUN} "${{CLAUDE_PLUGIN_ROOT}}"/scripts/sdlc.py entries'
        assert f"Bash({run} *)" in _bash_rules(skill)
        before = re.split(r"^## Step \\d+ — WAIT.*$", frontmatter.load(skill).content, flags=re.M)[0]
        assert any(c.startswith(run) for c in _block_commands(before)), name


    @pytest.mark.parametrize("name", FILES_THROUGH_THE_SCRIPT)
    def test_the_edit_file_is_written_only_after_the_yes(name: str) -> None:
        """553 R19: the edit file, and the command that takes it, are named in no step before the WAIT
        ends, so nothing is written before the yes."""
        text = frontmatter.load(ROOT / "skills" / name / "SKILL.md").content
        steps = re.split(r"^(?=## Step )", text, flags=re.M)
        wait = next(n for n, step in enumerate(steps) if "WAIT" in step.splitlines()[0])
        before, after = "".join(steps[: wait + 1]), "".join(steps[wait + 1 :])
        assert "`work.edits`" in after and "--from <file>" in after
        assert "work.edits" not in before and "--from" not in before


    def test_idea_retires_a_nit() -> None:
    '''))
    EOF
    python3 /tmp/d.py; grep -n "^RUN\b\|^RUN =\|def _bash_rules\|def _block_commands\|def _skill_text" -A8 tests/test_skills.py | head -50
Exit: 0
Output:
    45:def _skill_text(skill: Path) -> str:
    46-    """A skill as it runs: its `SKILL.md` and every file beside it, whose commands, rules and
    47-    script calls are the skill's own."""
    48-    return "\n".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
    49-
    50-
    51-def _splice(text: str, at: str, piece: str) -> str:
    52-    """`piece` put in `text` right before `at`, which `text` holds once."""
    53-    assert text.count(at) == 1, at
    --
    1599:def _bash_rules(skill: Path) -> list[str]:
    1600-    return [t for t in frontmatter.load(skill)["allowed-tools"] if t.startswith("Bash")]
    1601-
    1602-
    1603-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1604-def test_no_skill_grants_all_of_bash(skill: Path) -> None:
    1605-    assert "Bash" not in frontmatter.load(skill)["allowed-tools"]
    1606-    assert all(r.startswith("Bash(") and r.endswith(")") for r in _bash_rules(skill))
    1607-

### Call 92

Command:
    python3 - <<'EOF'
    p="tests/test_skills.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('''    run = f'{RUN} "${{CLAUDE_PLUGIN_ROOT}}"/scripts/sdlc.py entries\'''','''    run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries\'''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --quiet --group dev ruff format tests; uv run --quiet --group dev ruff check --output-format concise tests; uv run --quiet --group dev pytest -q tests/test_skills.py -k "handles or needs_no_edit or through_the_script or only_after_the_yes or old_wording or by_the_script or from_config or retro" 2>&1 | grep -v "^  \|^E  *assert\b" | tail -60
Exit: 0
Output:
    FAILED tests/test_skills.py::test_retro_reranks_the_register_behind_its_one_approval
    FAILED tests/test_skills.py::test_retro_proposes_review_changes_as_seeds_and_never_writes_them
    FAILED tests/test_skills.py::test_idea_files_by_the_script_from_any_checkout
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[idea]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[bug]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[triage]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[retro]
    FAILED tests/test_skills.py::test_filing_an_entry_needs_no_edit_tool[idea] - ...
    FAILED tests/test_skills.py::test_filing_an_entry_needs_no_edit_tool[bug] - a...
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[idea]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[bug]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[triage]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[retro]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[intent]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[idea]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[bug]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[triage]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[retro]
    22 failed, 62 passed, 550 deselected in 1.57s
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 93

Command:
    cat > /tmp/e.py <<'EOF'
    import re
    RULE="  - 'Bash(uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py %s *)'\n"
    CALL='uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py %s'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:90]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    def cut(p,a,b,new):
        s=open(p,encoding="utf-8").read()
        assert s.count(a)==1,(p,a); i=s.index(a); j=s.index(b,i)
        s=s[:i]+new+s[j:]
        open(p,"w",encoding="utf-8",newline="\n").write(s)

    I="skills/idea/SKILL.md"
    ed(I,("`--themes`, from the main checkout, proposes a Theme line","`--themes` proposes a Theme line"),
    ("  - Write\n  - Edit\n","  - Write\n"),
    (RULE%"status", RULE%"status"+RULE%"entries"),
    ('''```bash
    '''+CALL%"config"+'''
    ```
    ''','''```bash
    '''+CALL%"config"+''' && \\
    '''+CALL%"entries"+'''
    ```
    '''),
    ('''Run it from any checkout: ideas come up in the middle of other work. The commit in Step 5 always
    lands on `git.base` from `config`, in the main checkout. When `config`'s `work.dir` is inside
    `.claude/worktrees/`, the session is in a change's worktree: note it, since Step 5 then names the
    entry it files.
    ''','''Run it from any checkout: ideas come up in the middle of other work. The commit in Step 5 always
    lands on `git.base` from `config`, in the main checkout.
    '''),
    ('''Read the register, the file `config`'s `work.register` names. If an entry already covers the idea,
    say which and ask whether to sharpen that one instead: one idea, one entry.
    ''','''`entries` prints every open entry as the main checkout holds it. If one already covers the idea, say
    which and ask whether to sharpen that one instead: one idea, one entry.
    '''),
    ('''no theme`). Only from the main checkout: when `work.dir` is inside `.claude/worktrees/`, say that
    a worktree's copy of each entry may be older than the main checkout's, which filing from here
    would put back, and stop. Otherwise, see what is being built:
    ''','''no theme`). See what is being built:
    '''),
    ('''line each. From the register you read in Step 0, take every''','''line each. From Step 0's `entries`, take every'''))
    cut(I,"**The register is the file `config`'s `work.register` names:**","**Then the notes, once it is committed.**",'''`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (`--themes`: the
    first id's):

    - **a new idea:** the entry, as shown;
    - **an edit:** an `Update <id>` line, a blank line, then the entry as it becomes;
    - **a retirement:** a `Retire <id>: <reason>` line;
    - **`--themes`:** a `Set <id> Theme: <theme>` line for each approved row.

    Then:

    ```bash
    '''+CALL%"inbox-commit --from <file> --notes <id>"+'''
    ```

    `--notes` only for a new entry whose design notes were approved. From any checkout, the script makes
    the edit in the main checkout, commits the inbox alone and removes the file. It refuses, writing
    nothing, an edit that doesn't fit what is there, and a main checkout with anything uncommitted or
    not on `git.base`. On a refusal, say what it printed and stop. It never pushes.

    ''')

    B="skills/bug/SKILL.md"
    ed(B,("  - Write\n  - Edit\n","  - Write\n"),(RULE%"bugs",RULE%"bugs"+RULE%"entries"),
    (CALL%"bugs"+" && \\\n",CALL%"bugs"+" && \\\n"+CALL%"entries"+" && \\\n"),
    ('''on `git.base` from `config`, in the main checkout. When `config`'s `work.dir` is inside
    `.claude/worktrees/`, the session is in a change's worktree: note it, since Step 5 then names the
    entry it files.
    ''','''on `git.base` from `config`, in the main checkout.
    '''),
    ('''one entry. `upstream` says''','''one entry. `entries` prints every open entry as the main checkout holds it. `upstream` says'''),
    ('''- **Its theme**: a word the register's entries already use in their `Theme:` lines (`Read` the
      file `config`'s `work.register` names), the one closest to the bug, or a new one when none
      fits.''','''- **Its theme**: a word the open entries already use in their `Theme:` lines, the one closest to
      the bug, or a new one when none fits.'''),
    ('''  `/sdlc:ship` removes it with the fix.''','''  `/sdlc:close` removes it in the change's `Close` commit.'''))
    cut(B,"**The register is the file `config`'s `work.register` names:**","**Then the notes, once it is committed.**",'''`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (several bugs: the
    first id's):

    - **a new bug:** the entry, as shown; from a report, every one, a blank line between;
    - **a retirement:** a `Retire <id>: <reason>` line;
    - **a retag:** an `Update <id>` line, a blank line, then the whole entry as it becomes.

    Then:

    ```bash
    '''+CALL%"inbox-commit --from <file> --notes <id>"+'''
    ```

    `--notes` only for a new entry whose design notes were approved, once for each. The report stays
    where it was: it is ignored, and the person may delete it. From any checkout, the script makes the
    edit in the main checkout, commits the inbox alone and removes the file. It refuses, writing
    nothing, an edit that doesn't fit what is there, and a main checkout with anything uncommitted or
    not on `git.base`. On a refusal, say what it printed and stop. It never pushes.

    ''')

    T="skills/triage/SKILL.md"
    ed(T,(RULE%"bugs",RULE%"bugs"+RULE%"entries"),
    (CALL%"config"+" && \\\n",CALL%"config"+" && \\\n"+CALL%"entries"+" && \\\n"),
    ('''there is nothing to read.

    `intake` prints:''','''there is nothing to read.

    `entries` prints every open entry as the main checkout holds it. `intake` prints:'''),
    ('''**The register is the file `config`'s `work.register` names.** Write entries there, never into a
    second file beside it.

    1. `Edit` the register: append each new entry after the last one, and add each related issue to its
       entry's `Issue:` line, after the numbers there. If the register doesn't exist, `Write` it at that
       path first from `templates["inbox.md"]` in `config`, as it is.
    2. Commit the register and the verdicts, one `--triaged` per closing verdict, and a `--why` for
       each but `resolved`:
    ''','''1. `Write` the approved entries to `<first id>.md` in the folder `config`'s `work.edits` names: first
       a `Set <id> Issue: <every number>` line for each related issue's entry, the ones there and the
       new, then a blank line and each new entry, as shown. With verdicts alone, write no file.
    2. Commit them and the verdicts, one `--triaged` per closing verdict, and a `--why` for each but
       `resolved`, `--from` only with a file:
    '''),
    (CALL%"inbox-commit --triaged",CALL%"inbox-commit --from <file> --triaged"),
    ('''   With only verdicts and no entries, the commit is empty, `Triage #N`. It refuses before writing
       anything if anything else in the main checkout is uncommitted: say what it printed and stop.
    ''','''   With only verdicts, the commit is empty, `Triage #N`. It refuses before writing anything if
       anything in the main checkout is uncommitted: say what it printed and stop.
    '''))

    R="skills/retro/SKILL.md"
    ed(R,(RULE%"retro-commit",RULE%"retro-commit"+RULE%"entries"),
    ('''- **`.sdlc/work/inbox.md`**: the seeds, so a finding that is already a seed is dropped as a duplicate.
    ''','''- **The open entries**, printed by `sdlc.py entries` below, so a finding already a seed is dropped
      as a duplicate.
    '''),
    ('''  `skills/` folder.

    ## Step 2''','''  `skills/` folder.

    ```bash
    '''+CALL%"entries"+'''
    ```

    ## Step 2'''),
    ('''`Write` the direction doc at the `docs.direction` path, `Edit` the product doc's outcome lines as
    approved, and `Edit` the register: set each approved `Priority:` and `Theme:` line in place in
    its entry's body (added, replaced or removed, nothing else of the entry touched), then append the
    seeds after its last entry. If it doesn't
    exist, `Write` it at that path first from `templates["inbox.md"]` in `config`, as it is, then
    append. **The register is the file `config`'s `work.register` names:** `.sdlc/work/inbox.md`.
    Write entries there, never into a second file beside it, which would hide every entry the first
    one holds. Then `Write` the approved insights''','''`Write` the direction doc at the `docs.direction` path, and `Edit` the product doc's outcome lines
    as approved. `Write` the re-rank and the seeds to `<today>.md` in the folder `config`'s `work.edits`
    names: a `Set <id> Priority:` or `Set <id> Theme:` line for each approved one, with its new value
    or none to remove it, then a blank line and each seed, as shown. With neither, write no file. Then
    `Write` the approved insights'''),
    (CALL%"retro-commit"+"\n",CALL%"retro-commit --from <file>"+"\n"),
    ('''It writes the report at `report` itself, from''','''`--from` only with that file, whose edits the script makes itself and which it then removes. It
    writes the report at `report` itself, from'''))

    N="skills/intent/SKILL.md"
    ed(N,(RULE%"nits",RULE%"nits"+RULE%"entries"),
    (CALL%"config"+"\n```\n",CALL%"config"+" && \\\n"+CALL%"entries"+"\n```\n"),
    ('''Skim
    the register, the file `config`'s `work.register` names, if there is one, for a seed that matches what the human is describing; an
    argument''','''Skim
    what `entries` printed, every open entry of the register, for a seed that matches what the human is
    describing; an argument'''),
    ('''`sdlc.py ship` deletes each
    entry by it.''','''`/sdlc:close` deletes each
    entry by it in the `Close` commit.'''),
    ('''bug an open change fixes, `sdlc.py ship` deletes it with the fix, and `/sdlc:close` records it on
    the `Close` commit as an''','''bug an open change fixes, and `/sdlc:close` deletes it in the `Close` commit, which records it as an'''))
    EOF
    python3 /tmp/e.py && git diff --stat -- skills; for f in idea bug triage retro; do echo $f $(git show HEAD:skills/$f/SKILL.md | wc -c) $(wc -c < skills/$f/SKILL.md); done; uv run --quiet --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py 2>&1 | tail -30
Exit: 0
Output:
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:triage]
    FAILED tests/test_skills.py::test_retro_reranks_the_register_behind_its_one_approval
    FAILED tests/test_skills.py::test_retro_proposes_review_changes_as_seeds_and_never_writes_them
    FAILED tests/test_skills.py::test_idea_files_by_the_script_from_any_checkout
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[idea]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[bug]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[triage]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[retro]
    FAILED tests/test_skills.py::test_filing_an_entry_needs_no_edit_tool[idea] - ...
    FAILED tests/test_skills.py::test_filing_an_entry_needs_no_edit_tool[bug] - a...
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[idea]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[bug]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[triage]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[retro]
    FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[intent]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[idea]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[bug]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[triage]
    FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[retro]
    22 failed, 756 passed in 18.41s

### Call 94

Command:
    python3 - <<'EOF'
    s=open("/tmp/e.py").read()
    s=s.replace("""('''line each. From the register you read in Step 0, take every''','''line each. From Step 0's `entries`, take every''')""","""('''each. From the register you read in Step 0, take every''','''each. From Step 0's `entries`, take every''')""")
    open("/tmp/e.py","w").write(s)
    EOF
    python3 /tmp/e.py && git diff --stat -- skills; for f in idea bug triage retro; do echo $f $(git show HEAD:skills/$f/SKILL.md | wc -c) $(wc -c < skills/$f/SKILL.md); done; uv run --quiet --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py 2>&1 | tail -30
Exit: 0
Output:
    ____________ test_no_filing_skill_handles_the_register_itself[bug] _____________

    name = 'bug'

        @pytest.mark.parametrize("name", FILES_THROUGH_THE_SCRIPT)
        def test_no_filing_skill_handles_the_register_itself(name: str) -> None:
            """553 R17: no sentence of the four, side files included, has the model edit, write or read
            the register: the script prints it and changes it."""
    >       assert _handles_the_register(_skill_text(ROOT / "skills" / name / "SKILL.md")) == []
    E       assert ['(yes / edit...tes/<id>.md?'] == []
    E
    E         Left contains one more item: '(yes / edit them / no)`, or, when any has design notes, `Append these <n> bugs to .sdlc/work/inbox.md as <ids>, commit them as "File <ids>" and keep the notes of <ids with notes>, uncommitted, in .sdl
    E         Use -v to get more diff

    tests/test_skills.py:1295: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_intent_takes_a_theme_s_seeds_as_one_change
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[idea]
    FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[bug]
    3 failed, 775 passed in 21.28s

### Call 95

Command:
    cat > /tmp/f.py <<'EOF'
    exec(open("/tmp/e.py").read().split('I="skills/idea')[0])
    T="skills/triage/SKILL.md"
    s=open(T).read(); i=s.index("One\n  also flagged `uncommitted`"); print(s[i-200:i+300])
    ed(T,('''One
      also flagged `uncommitted` stopped before its commit: its entry is in the register but not
      committed, so Step 5's `inbox-commit` comes first, and `mark-triaged` after it. One flagged''','''One
      also flagged `uncommitted` isn't committed yet: Step 5's `inbox-commit`, without `--from`, comes
      first. One flagged'''),
    ('''1. `Write` the approved entries to `<first id>.md` in the folder `config`'s `work.edits` names: first
       a `Set <id> Issue: <every number>` line for each related issue's entry, the ones there and the
       new, then a blank line and each new entry, as shown. With verdicts alone, write no file.
    2. Commit them and the verdicts, one `--triaged` per closing verdict, and a `--why` for each but
       `resolved`, `--from` only with a file:
    ''','''1. `Write` the approved entries to `<first id>.md` in the folder `config`'s `work.edits` names: a
       `Set <id> Issue: <old and new numbers>` line for each related issue's entry, a blank line, then
       each new entry, as shown. With verdicts alone, write no file, and leave `--from` out below.
    2. Commit them, one `--triaged` per closing verdict, and a `--why` for each but `resolved`:
    '''),
    ('''`entries` prints every open entry as the main checkout holds it. `intake` prints:''','''`entries` prints every open entry. `intake` prints:'''))
    R="skills/retro/SKILL.md"
    ed(R,('''or none to remove it, then a blank line and each seed, as shown. With neither, write no file. Then
    `Write` the approved insights''','''or none to remove it, then a blank line and each seed, as shown. With neither, write no file and
    leave `--from` out below. Then `Write` the approved insights'''),
    ('''`--from` only with that file, whose edits the script makes itself and which it then removes. It
    writes the report at `report` itself, from''','''It writes the report at `report` itself, from'''),
    ('''- **The open entries**, printed by `sdlc.py entries` below, so a finding already a seed is dropped
      as a duplicate.
    ''','''- **The open entries**, printed below, so a finding already a seed is dropped as a duplicate.
    '''))
    EOF
    python3 /tmp/f.py; for f in idea bug triage retro; do echo $f $(git show HEAD:skills/$f/SKILL.md | wc -c) $(wc -c < skills/$f/SKILL.md); done; grep -n "def test_intent_takes_a_theme_s" -A22 tests/test_skills.py
Exit: 0
Output:
    949-    text = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
    950-    assert "several ids name several, a theme's seeds taken as one change" in text
    951-    assert "`idea: [2026-10-24-4, 2026-11-12-2]`" in text
    952-    assert "`sdlc.py ship` deletes each entry by it" in text
    953-
    954-
    955-def test_intent_never_edits_the_register() -> None:
    956-    """100 R1: an open change's `idea:` line alone marks its seed taken, so intent never edits the
    957-    register on the change's branch, where every inbox commit on the base branch would conflict
    958-    with it at rebase."""
    959-    for name in ("SKILL.md", "batch.md"):
    960-        text = " ".join((ROOT / "skills" / "intent" / name).read_text(encoding="utf-8").split())
    961-        for said in ("becomes `[building]`", "Building in .sdlc/work/", "Edit` each entry",
    962-                     "`[building]` tags"):  # fmt: skip
    963-            assert said not in text, f"{name} still says {said!r}"
    964-
    965-
    966-def test_no_skill_ships_an_entry_into_the_register() -> None:
    967-    """134 R14: ship and the factory's landing hold what they file and retire in the change's
    968-    `entries.md`, which close files in its `Close` commit; neither tells anyone to append to or

### Call 96

Command:
    cat > /tmp/f.py <<'EOF'
    exec(open("/tmp/e.py").read().split('I="skills/idea')[0])
    ed("skills/triage/SKILL.md",('''It refuses before writing anything if
       anything in the main checkout is uncommitted: say what it printed and stop.
    ''','''A refusal writes nothing, as when
       anything there is uncommitted: say what it printed and stop.
    '''))
    ed("tests/test_skills.py",("the `idea:` line lists them all, so ship deletes\n    every one.","the `idea:` line lists them all, so close deletes\n    every one."),
    ('"`sdlc.py ship` deletes each entry by it" in text','"`/sdlc:close` deletes each entry by it in the `Close` commit" in text'),
    ('''HANDLES_RE = re.compile(r"\\b(?:edit|write|read)\\b", re.IGNORECASE)
    ''','''HANDLES_RE = re.compile(r"\\b(?:Edit|Write|Read)\\b|\\b(?:edit|write|read) (?:to |from )?the register")
    '''),
    ('''        "Read the register, the file `config`'s `work.register` names. If an entry covers it, stop.",
    ''','''        "Read the register, the file `config`'s `work.register` names. If one covers it, stop.",
    '''),
    ('''        "If it isn't there, `Write` `.sdlc/work/inbox.md` first.",
    ''','''        "If it isn't there, `Write` `.sdlc/work/inbox.md` first.",
            "Before you draft, read the register once.",
    '''))
    s=open("tests/test_skills.py").read(); i=s.index("    \"\"\"An idea's id comes from `next-entry` and its commit"); j=s.index('"""',i+8)+3
    s=s[:i]+'''    """An idea's id comes from `next-entry` and its commit from `inbox-commit`, given the approved
        edit as a file from any checkout (553); it retires only with an idea's reasons, and names no
        host."""'''+s[j:]
    open("tests/test_skills.py","w",newline="\n").write(s)
    EOF
    python3 /tmp/f.py; uv run --quiet --group dev ruff format tests; uv run --quiet --group dev ruff check --output-format concise tests;for f in idea bug triage retro; do echo $f $(git show HEAD:skills/$f/SKILL.md | wc -c) $(wc -c < skills/$f/SKILL.md); done; uv run --quiet --group dev pytest -q tests/test_skills.py tests/test_feature_map.py 2>&1 | tail -30; git diff skills | grep "^[+]" | cut -c1-220
Exit: 0
Output:
    +`Write` the direction doc at the `docs.direction` path, and `Edit` the product doc's outcome lines
    +as approved. `Write` the re-rank and the seeds to `<today>.md` in the folder `config`'s `work.edits`
    +names: a `Set <id> Priority:` or `Set <id> Theme:` line for each approved one, with its new value
    +or none to remove it, then a blank line and each seed, as shown. With neither, write no file and
    +leave `--from` out below. Then `Write` the approved insights to `.sdlc/retros/<today>.insights.md`, one block
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit --from <file>
    +++ b/skills/triage/SKILL.md
    +  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)'
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries && \
    +`entries` prints every open entry. `intake` prints:
    +  also flagged `uncommitted` isn't committed yet: Step 5's `inbox-commit`, without `--from`, comes
    +  first. One flagged
    +1. `Write` the approved entries to `<first id>.md` in the folder `config`'s `work.edits` names: a
    +   `Set <id> Issue: <old and new numbers>` line for each related issue's entry, a blank line, then
    +   each new entry, as shown. With verdicts alone, write no file, and leave `--from` out below.
    +2. Commit them, one `--triaged` per closing verdict, and a `--why` for each but `resolved`:
    +   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --triaged <N>=<verdict>[:<ref>] --why <N>=<reason>
    +   With only verdicts, the commit is empty, `Triage #N`. A refusal writes nothing, as when
    +   anything there is uncommitted: say what it printed and stop.
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 97

Command:
    cat > /tmp/f.py <<'EOF'
    exec(open("/tmp/e.py").read().split('I="skills/idea')[0])
    import textwrap
    ed("skills/triage/SKILL.md",("Step 5's `inbox-commit`, without `--from`, comes\n  first.","Step 5's `inbox-commit`, with no file, comes\n  first."))
    def rewrap(p,start,indent=""):
        s=open(p).read(); assert s.count(start)==1,(p,start); i=s.index(start); i=s.rfind("\n",0,i)+1
        lines=s[i:].split("\n"); n=1
        while lines[n].strip() and not lines[n].lstrip().startswith(("- ","```","1.","2.")): n+=1
        para=" ".join(l.strip() for l in lines[:n])
        out=textwrap.fill(para,100,subsequent_indent=indent,break_long_words=False,break_on_hyphens=False)
        s=s[:i]+out+"\n"+"\n".join(lines[n:]); open(p,"w",newline="\n").write(s)
    rewrap("skills/bug/SKILL.md","one entry. `entries` prints every")
    rewrap("skills/bug/SKILL.md","- **Its theme**: a word the open entries","  ")
    rewrap("skills/bug/SKILL.md","- **Retire** a bug that needs no fix","  ")
    rewrap("skills/idea/SKILL.md","Under *Next up*, its")
    rewrap("skills/intent/SKILL.md","`config` names the repo's process doc (`docs.process`) and its policy doc")
    rewrap("skills/intent/SKILL.md","If the change came from a `.sdlc/work/inbox.md` seed: set `idea:`")
    rewrap("skills/intent/SKILL.md","If the change fixes a `[bug]` entry, the one")
    rewrap("skills/retro/SKILL.md","`Write` the direction doc at the `docs.direction` path, and")
    EOF
    python3 /tmp/f.py; git diff skills | grep "^[+-]" | grep -v "Bash(" | cut -c1-160 | head -150; for f in idea bug triage retro; do echo $f $(git show HEAD:skills/$f/SKILL.md | wc -c) $(wc -c < skills/$f/SKILL.md); done;uv run --quiet --group dev pytest -q tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    -the register, the file `config`'s `work.register` names, if there is one, for a seed that matches what the human is describing; an
    -argument that is an entry's id (`2026-10-01-2`, as `/sdlc:status` prints it) names that entry, and
    -several ids name several, a theme's seeds taken as one change (`status --all` prints the command
    -for each theme): draft one Problem covering them all. For an argument of register ids, also read
    -each one's standing:
    +one), then the repo's doc, whose blocks stand in for the guide's of the same heading or lead and add
    +to the rest. If neither exists, use the tiers in Step 2 as they stand and say so. Skim what
    +`entries` printed, every open entry of the register, for a seed that matches what the human is
    +describing; an argument that is an entry's id (`2026-10-01-2`, as `/sdlc:status` prints it) names
    +that entry, and several ids name several, a theme's seeds taken as one change (`status --all` prints
    +the command for each theme): draft one Problem covering them all. For an argument of register ids,
    idea 14013 13151
    bug 18466 17995
    triage 13506 13484
    retro 45143 45112
    ........................................................................ [ 68%]
    ........................................................................ [ 79%]
    ........................................................................ [ 90%]
    ...........................................................              [100%]
    635 passed in 15.19s

### Call 98

Command:
    sed -n 772,785p docs/REFERENCE.md; sed -n 845,865p docs/REFERENCE.md; sed -n 985,1110p docs/REFERENCE.md; grep -n "retro-commit" docs/*.md; sed -n 2636,2656p docs/REFERENCE.md; git grep -n "inbox-commit\|work\.register\|work\.notes\|register_plan\|sdlc.py ship. deletes\|names the entry\|from a worktree" -- docs README.md AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md plugins/factory/README.md templates guide| cut -c1-190; sed -n 85,102p docs/PROCESS.md; grep -n "pull_review.py" docs/CONTRIBUTING.md
Exit: 0
Output:
    guide/process.md:42:`sdlc.py ship` deletes the entry its `idea:` names and stages it with the rest of the change, so
    What the change and release loops leave in history comes back as seeds. The retrospective is due
    after two releases or one major; the skills that file seeds run whenever something is found.

    ```mermaid
    flowchart TD
      history["history since the last Retrospective commit: Close and Drop commits, releases, trailers"] --> retro
      retro["/sdlc:retro<br/>calls: config, retro, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
      retro --> insights["retro --insights<br/>one sdlc:insight agent per synthesis question, all at once"]
      insights --> wretro["WAIT: /sdlc:retro"]
      wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
      health["/sdlc:health<br/>calls: config, vet<br/>tiers each finding"] --> idea
      idea["/sdlc:idea<br/>calls: config, status, next-entry, inbox-commit"] --> widea["WAIT: /sdlc:idea"]
      bug["/sdlc:bug<br/>calls: config, bugs, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
      triage["/sdlc:triage<br/>calls: config, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
      pull["a teammate's pull request, where changes land through them"] --> reviewpr
      reviewpr["/sdlc:review-pr<br/>calls: config, review-pr<br/>ship's reviewers on its diff"] --> wreviewpr["WAIT: /sdlc:review-pr"]
      wreviewpr --> posted["posts: one review, as the person"]
      feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
    386:| `scripts/pull_review.py` | a teammate's pull request read into the git common dir, its drafted review rendered, and posted once, for `/sdlc:review-pr`; loaded by `sdlc.py` like `closing.py`; its docstring is the contract |

### Call 99

Command:
    cat > /tmp/g.py <<'EOF'
    exec(open("/tmp/e.py").read().split('I="skills/idea')[0])
    import textwrap
    def para(t): return textwrap.fill(" ".join(t.split()),100,break_long_words=False,break_on_hyphens=False)+"\n"
    D="docs/REFERENCE.md"
    def repara(p,a,b,f):
        """Rewrap from the line holding `a` through the line ending at `b`, after f."""
        s=open(p,encoding="utf-8").read(); assert s.count(a)==1,(a,s.count(a)); i=s.rfind("\n\n",0,s.index(a))+2
        j=s.index("\n\n",i)+1; t=f(" ".join(s[i:j].split())); s=s[:i]+para(t)+s[j:]
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    def r(*prs):
        def f(t):
            for o,n in prs:
                assert t.count(o)==1,(t.count(o),o); t=t.replace(o,n)
            return t
        return f
    repara(D,"`inbox.md` here replaces what",None,r(("when `/sdlc:retro` or `/sdlc:ship` first adds a seed to a repo with none","when the first entry is filed in a repo with none")))
    ed(D,('''`sdlc.py config`'s `work.register` names
    the inbox, and every skill that writes an entry writes there, never a second file. The findings''','''`sdlc.py config`'s `work.register` names
    the inbox. No skill opens it: `sdlc.py entries` prints it, and `sdlc.py inbox-commit --from` files,
    changes and retires what it holds (below). The findings'''))
    s=open(D,encoding="utf-8").read()
    i=s.index("**Bugs** are entries there too:"); j=s.index("`sdlc.py bugs` lists them (`--touching",i)
    t=" ".join(s[i:j].split())
    t=r(("behind one approval, and `sdlc.py inbox-commit` commits the inbox alone, on the base branch in the main checkout, as `File <id>`, `Retire <id>` or `Update <id>`, a retired bug's `Sdlc-Retired:` trailer saying why.",
         "behind one approval. A retired bug's `Sdlc-Retired:` trailer says why."),
        ("Both run from any checkout: from a change's worktree, `inbox-commit <id>` files the entry it names into the main checkout's register, which must be clean and on the base branch, so it never waits on the change's branch, and the worktree gets it when it next comes up to date. ","")
        )(t)
    s=s[:i]+para(t)+s[j:]
    s=s.replace('''it out while the change is open, `sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes
    an `Sdlc-Fixes:` trailer for it on the `Close` commit.
    ''','''it out while the change is open, and `/sdlc:close` deletes it in the `Close` commit, with an
    `Sdlc-Fixes:` trailer for it.
    ''')
    k=s.index("**Design notes, kept when an entry is filed.**")
    new=para('''**Filing, changing and retiring an entry.** `sdlc.py entries [<id>…]` prints the main checkout's
    entries exactly as written, all or those named, from any checkout, and exits 1 for an id that isn't
    there. `sdlc.py inbox-commit --from <file>` makes the edits in one file and commits the inbox alone,
    on the base branch in the main checkout, as one commit: `File <id>`, `Update <id>`, `Retire <id>`,
    or a mix. It gives the same commit from a change's worktree, whose own copy of the inbox it never
    touches and which gets the entry when it next comes up to date. An edit file holds, in this
    order:''')+'''
    ```
    Retire 2026-10-02-1: duplicate
    Set 2026-10-03-1 Priority: high
    Set 2026-10-03-2 Theme:
    Update 2026-10-04-1

    ## [2026-10-04-1] [idea] The entry as it becomes

    Its whole text.

    ## [2026-10-05-1] [idea] A new entry

    Its whole text.
    ```

    | Line or block | What it does |
    |---|---|
    | `Retire <id>: <reason>` | deletes the entry, for one of its kind's reasons |
    | `Set <id> <key>: <value>` | puts one `Priority:`, `Theme:` or `Issue:` line in place of the entry's own, or adds it; with no value it removes a `Priority:` or `Theme:` line |
    | `Update <id>`, with an entry of that id below | replaces the whole entry where it stands: an edit or a retag |
    | an entry block with no `Update` line | files it, after the last one there |

    '''+para('''An entry is copied as it stands, so what a skill's question showed is what is committed. The
    first entry in a repo with no inbox starts it from the `inbox.md` template. Every refusal comes
    before anything is written: an id filed twice, or one changed or retired that isn't there; an edit
    that changes nothing; two operations on one id; a body line starting with `#`, a key line given
    twice or a fence left open, outside which the entry wouldn't read back whole; what *Output checks*
    refuses; and a main checkout with anything uncommitted, the inbox included. When git refuses the
    commit, the inbox is put back and the file stays for a rerun.''')+"\n"+para('''The filing skills write their file, after the yes, in the folder `sdlc.py config`'s
    `work.edits` names: `.sdlc/reports/register/` in the main checkout, which git ignores, and where the
    file is removed once its commit is made. Without `--from`, `inbox-commit` records an edit you made
    to the inbox by hand, in the main checkout alone, an entry you deleted needing `--reason
    <id>=<reason>`; from a change's worktree it refuses. The code reaches the inbox through one
    interface, `register_of()` in `sdlc.py`, whose one backend today is `scripts/register_file.py`.''')+"\n"
    s=s[:k]+new+s[k:]
    s=s.replace('''names the seeds it judges no longer wanted for you to retire with `/sdlc:idea`. `sdlc.py
    retro-commit` commits those files and nothing else, as the next retrospective's boundary, and
    refuses a register entry removed or changed beyond those two lines.''','''names the seeds it judges no longer wanted for you to retire with `/sdlc:idea`. `sdlc.py
    retro-commit --from <file>` makes the seeds' and the re-rank's edits from an edit file (above, *The
    filing*) and commits those files and nothing else, as the next retrospective's boundary. It
    refuses a register entry removed or changed beyond those two lines, by the file or by hand.''')
    s=s.replace("(above, *The\nfiling*)","(*Filing,\nchanging and retiring an entry*, above)")
    open(D,"w",encoding="utf-8",newline="\n").write(s)
    ed("docs/PROCESS.md",("calls: config, retro, next-entry, retro-commit","calls: config, retro, entries, next-entry, retro-commit"),
    ("calls: config, status, next-entry, inbox-commit","calls: config, entries, status, next-entry, inbox-commit"),
    ("calls: config, bugs, next-entry, inbox-commit","calls: config, bugs, entries, next-entry, inbox-commit"),
    ("calls: config, intake, bugs, next-entry","calls: config, entries, intake, bugs, next-entry"))
    C="docs/CONTRIBUTING.md"
    s=open(C).read(); i=s.index("| `scripts/pull_review.py` |"); j=s.index("\n",i)+1
    s=s[:j]+"| `scripts/register_file.py` | the register kept as a file, `.sdlc/work/inbox.md`: the one code that reads or writes it, and today's one backend of `sdlc.py`'s `register_of()`; loaded by `sdlc.py` like `closing.py`; its docstring is the contract a second backend keeps |\n"+s[j:]
    open(C,"w",newline="\n").write(s)
    EOF
    python3 /tmp/g.py; git diff docs | cut -c1-170; grep -n "calls:.*sync" docs/PROCESS.md | head; grep -n "next-entry\|inbox-commit" docs/FEATURES.md docs/CONTRIBUTING.md
Exit: 0
Output:
     **Design notes, kept when an entry is filed.** An entry is short and committed; the discussion
     behind it is neither. When there is more than the entry says, `/sdlc:idea` and `/sdlc:bug` draft
     design notes with it: what was decided and turned down, and why, or the supervisor's own reading
    @@ -2646,8 +2686,9 @@ is one, and appends the seeds. It also re-ranks the register for the new directi
     approval sets `Priority: high` or `low`, removes a `Priority:` that no longer holds, and gives an
     unthemed entry a `Theme:`, on open ideas and bugs only (never a nit, or an entry being built), and
     names the seeds it judges no longer wanted for you to retire with `/sdlc:idea`. `sdlc.py
    -retro-commit` commits those files and nothing else, as the next retrospective's boundary, and
    -refuses a register entry removed or changed beyond those two lines. With them it commits a report
    +retro-commit --from <file>` makes the seeds' and the re-rank's edits from an edit file (*Filing,
    +changing and retiring an entry*, above) and commits those files and nothing else, as the next retrospective's boundary. It
    +refuses a register entry removed or changed beyond those two lines, by the file or by hand. With them it commits a report
     it writes itself, `.sdlc/retros/<date>.md`, rendered from `templates/retro.md`: its figures from
     history, and its *Insights* from the answers approved at the retrospective's question.
     After the window's sentence it opens with the scorecard (`## Scorecard`): the Value band (work mix,
    26:  intent["/sdlc:intent<br/>calls: config, status, next, lookup, groups, nits, new, take-notes, sync"]
    29:  plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, mark-spec, vet, lookup, nits, status, sync"]
    44:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
    98:  triage["/sdlc:triage<br/>calls: config, entries, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
    docs/FEATURES.md:116:- **`output checks`**: what `sync`, `ship`, `close` and `inbox-commit` refuse before writing, wherever the change or entry was written: an intent without its `origin:`, its `serves:` (with a product doc), a filled Probl

### Call 100

Command:
    cat > /tmp/h.py <<'EOF'
    src=open("/tmp/g.py").read(); exec(src.split('repara(D,"`inbox.md` here')[0])
    s=open(D,encoding="utf-8").read()
    def sub(o,n):
        global s
        assert s.count(o)==1,(s.count(o),o); s=s.replace(o,n)
    sub('''changes nothing; two operations on one id; a body line starting with `#`, a key line given twice or
    a fence left open, outside which the entry wouldn't read back whole; what *Output checks* refuses;
    and a''','''changes nothing; two operations on one id; an entry that wouldn't read back whole (a line starting
    with `#` or a key line given twice, outside a fence, or a fence left open); what *Output checks*
    refuses; and a''')
    open(D,"w",encoding="utf-8",newline="\n").write(s)
    for a in ("An entry is copied as it stands, so what","`/sdlc:retro` makes five passes over that","the inbox. No skill opens it:"):
        repara(D,a,None,r())
    ed("docs/PROCESS.md",("calls: config, status, next, lookup,","calls: config, status, entries, next, lookup,"))
    EOF
    python3 /tmp/h.py; git diff --stat docs; awk '/^\*\*Modules loaded by path/,/^$/' AGENTS.md; awk '/^\*\*Closing: /,/^$/' AGENTS.md | head -12; awk '/^\*\*The register: /,/^$/' AGENTS.md; grep -n "sensitive" -B2 -A25 .sdlc/config.toml | head -60; grep -n "400" tests/test_feature_map.py; git grep -n "register_plan\|_without_entry\|_splice_entries" -- ':!.sdlc/work' | grep -v "^tests"
Exit: 0
Output:
    .sdlc/retros/2026-11-22.md:262:| scripts/closing.py::register_plan | commits | 0 | 1 | −1 |
    .sdlc/retros/2026-11-22.md:263:| scripts/closing.py::register_plan | lines | 56 | 56 | 0 |
    .sdlc/retros/2026-12-07.md:286:| scripts/closing.py::register_plan | commits | 0 | 0 | 0 |
    .sdlc/retros/2026-12-07.md:287:| scripts/closing.py::register_plan | lines | 56 | 56 | 0 |
    AGENTS.md:174:and retires the change's register entries (`_close_commit()`, `register_plan()`), so its first
    scripts/closing.py:239:def register_plan(main: Path, intent: str, held: dict, at: str | None = None) -> dict:
    scripts/closing.py:887:def _branch_register_plan(main: Path, branch: str, at: str | None = None) -> dict:
    scripts/closing.py:888:    """`register_plan()` for the shipped change on `branch`, on the register as it is now or at the
    scripts/closing.py:894:    return register_plan(main, intent, sdlc.held_entries(held or ""), at)
    scripts/closing.py:920:    edits (`_branch_register_plan()`): why not, or None. Under `_main_lock()`, which
    scripts/closing.py:942:        plan = _branch_register_plan(main, branch, "HEAD")
    scripts/closing.py:948:        beside = _branch_register_plan(main, branch)
    scripts/closing.py:1437:        planned = _branch_register_plan(main, branch, trunk)
    scripts/closing.py:2557:    """`register_plan()` for the change on the register commit `at` holds, and the held entries it
    scripts/closing.py:2566:    for i in register_plan(main, intent, held, at)["clash"]:
    scripts/closing.py:2576:    return register_plan(main, intent, held, at), renamed
    scripts/retro.py:7183:def _register_plan(home: Path, cfg: dict, source: Path | None) -> tuple[dict, list[str]]:
    scripts/retro.py:7245:    plan, problems = _register_plan(home, cfg, source)
    scripts/sdlc.py:6960:    what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
    scripts/sdlc.py:7321:# in the `Close` commit (`register_plan()`): `Retire <id>: <reason>` lines, then entries as the

### Call 101

Command:
    cat > /tmp/i.py <<'EOF'
    import subprocess
    D="docs/REFERENCE.md"
    old=subprocess.run(["git","show","HEAD:"+D],capture_output=True,text=True).stdout
    s=open(D,encoding="utf-8").read()
    def par(t,a):
        assert t.count(a)==1,(a,t.count(a)); i=t.rfind("\n\n",0,t.index(a))+2; return i,t.index("\n\n",i)+1
    def redo(oldkey,newkey,*prs):
        global s
        i,j=par(old,oldkey); p=old[i:j]
        for o,n in prs:
            assert p.count(o)==1,(p.count(o),o); p=p.replace(o,n)
        i,j=par(s,newkey); s=s[:i]+p+s[j:]
    redo("`inbox.md` here replaces what","`inbox.md` here replaces what",('''starts as, when `/sdlc:retro` or `/sdlc:ship`
    first adds a seed to a repo with none, and `notes.md`''','''starts as, when the first entry is
    filed in a repo with none, and `notes.md`'''))
    redo("names\nthe inbox, and every skill","No skill opens it:",('''names
    the inbox, and every skill that writes an entry writes there, never a second file. The findings
    `/sdlc:ship`, or the factory's landing, approved unfixed are entries there too,
    tagged''','''names
    the inbox. No skill opens it: `sdlc.py entries` prints it, and `sdlc.py inbox-commit --from` files,
    changes and retires what it holds (below). The findings `/sdlc:ship`, or the factory's landing,
    approved unfixed are entries there too, tagged'''))
    redo("`/sdlc:retro` makes five passes over that","`/sdlc:retro` makes five passes over that",('''`sdlc.py
    retro-commit` commits those files and nothing else, as the next retrospective's boundary, and
    refuses a register entry removed or changed beyond those two lines. With them it commits a report
    it writes itself, `.sdlc/retros/<date>.md`,''','''`sdlc.py
    retro-commit --from <file>` makes the seeds' and the re-rank's edits from an edit file (*Filing,
    changing and retiring an entry*, above) and commits those files and nothing else, as the next
    retrospective's boundary. It refuses a register entry removed or changed beyond those two lines, by
    the file or by hand. With them it commits a report it writes itself, `.sdlc/retros/<date>.md`,'''))
    open(D,"w",encoding="utf-8",newline="\n").write(s)

    p="AGENTS.md"; s=open(p,encoding="utf-8").read(); n=s.count("\n")
    def sub(o,n):
        global s
        assert s.count(o)==1,(s.count(o),o); s=s.replace(o,n)
    sub('''**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    `upstream.py`, `pull_review.py`, `pr_reading.py`, `metrics.py`, `indicators.py`, `run_records.py`
    and the trackers are loaded by path, never imported: `uv run --script` and the tests put different
    directories on `sys.path`.
    `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    branch's CI), `pr_reading.py` (a proposed change's pull request as GitHub has it), `upstream.py` (a
    bug filed on the plugin's repo) and `pull_review.py` (a teammate's pull request, reviewed) are bound
    to a live view of `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's
    stand-in reaches them;
    `board.py` loads only when `board` runs. The''','''**Modules loaded by path.** The trackers and every other module in `scripts/` are loaded by path,
    never imported: `uv run --script` and the tests put different directories on `sys.path`.
    `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    branch's CI), `pr_reading.py` (a proposed change's pull request as GitHub has it), `upstream.py` (a
    bug filed on the plugin's repo), `pull_review.py` (a teammate's pull request, reviewed) and
    `register_file.py` (the register as a file) are bound to a live view of `sdlc.py`'s globals and call
    what they share as `sdlc.<name>`, so a test's stand-in reaches them; `board.py` loads only when
    `board` runs. The''')
    sub('''files
    and retires the change's register entries (`_close_commit()`, `register_plan()`), so its first
    parent''','''files
    and retires the change's register entries, through the register's backend like every caller
    (`_close_commit()`, `register_plan()`), so its first parent''')
    s=s.replace('''so its first parent is still the change's commit. Close holds''','''so its first parent is still the change's commit. Close holds''')
    sub('''titles are read for good, but never match an entry by title alone. `inbox-commit`
    (`cmd_inbox_commit()`) is''','''titles are read for good, but never match an entry by title alone. Everything that reads or changes
    the current register goes through the backend `register_of()` names, today `register_file.py` alone
    (`test_only_the_backend_opens_the_register_s_file`): a skill hands `inbox-commit --from` the
    approved text (`edit_file()`) and reads with `entries`, never the file. `inbox-commit`
    (`cmd_inbox_commit()`) is''')
    sub('''`test_nothing_else_names_the_notes`). `sdlc.py` only reads nits, and the skills write them. Release,''','''`test_nothing_else_names_the_notes`). Release,''')
    open(p,"w",encoding="utf-8",newline="\n").write(s); print(n,s.count("\n"))
    EOF
    python3 /tmp/i.py; git diff --numstat; uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_modules.py 2>&1 | tail -30; git diff AGENTS.md
Exit: 0
Output:
     (`_carries_others()`), which a stopped train leaves. The host's `close_cleanup` is read from the
    @@ -279,14 +277,17 @@ Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).
     Every entry is a seed, and its tag is its kind (`[idea]`, `[bug]` or `[nit]`), so say "seed" for any
     entry and "idea" for the kind. Ids come from `next_entry_ids()`, a space of their own, never a
     change number. A reference is an id, bare, or a title, quoted (`ref_matches()`, `same_ref()`);
    -titles are read for good, but never match an entry by title alone. `inbox-commit`
    +titles are read for good, but never match an entry by title alone. Everything that reads or changes
    +the current register goes through the backend `register_of()` names, today `register_file.py` alone
    +(`test_only_the_backend_opens_the_register_s_file`): a skill hands `inbox-commit --from` the
    +approved text (`edit_file()`) and reads with `entries`, never the file. `inbox-commit`
     (`cmd_inbox_commit()`) is the only code that commits the register on its own, always on the base
     branch in the main checkout, so an entry never rides on a change's branch, where a drop would lose
     it and every landing would conflict on it. What ship and the factory's landing file or retire is
     held in the change's `entries.md` (`held_entries()`, the factory's copies pinned), and close commits
     it into the register only inside the `Close` commit, under the same `_main_lock()`; `ship` refuses
     an uncommitted register edit, and `drop` a held entry. Design notes are never in it (`FILED_NOTES`,
    -`test_nothing_else_names_the_notes`). `sdlc.py` only reads nits, and the skills write them. Release,
    +`test_nothing_else_names_the_notes`). Release,
     publish and measuring never read it (`test_release_publish_and_measuring_never_read_the_register`).
     Entries, bugs, nits and their ranking: REFERENCE.md, *`.sdlc/work/` and worktrees*.

### Call 102

Command:
    cat > /tmp/j.py <<'EOF'
    import textwrap
    p="AGENTS.md"; s=open(p,encoding="utf-8").read()
    def sub(o,n):
        global s
        assert s.count(o)==1,(s.count(o),o); s=s.replace(o,n)
    sub('''and retires the change's register entries, through the register's backend like every caller
    (`_close_commit()`, `register_plan()`), so its first parent is still the change's commit. Close holds `_main_lock()` from its merge to that commit
    ''','''and retires the change's register entries (`_close_commit()`, `register_plan()`), so its first
    parent is still the change's commit. Close holds `_main_lock()` from its merge to that commit
    ''')
    sub('''Everything that reads or changes
    the current register goes through the backend `register_of()` names, today `register_file.py` alone
    (`test_only_the_backend_opens_the_register_s_file`): a skill hands `inbox-commit --from` the
    approved text (`edit_file()`) and reads with `entries`, never the file.''','''The current
    register is read and changed through one interface, the backend `register_of()` names, today
    `register_file.py` alone (`test_only_the_backend_opens_the_register_s_file`): a skill reads with
    `entries` and hands `inbox-commit --from` the approved text, never opening the file.''')
    for head in ("**Modules loaded by path.**","**The register: `inbox_entries()`.**"):
        i=s.index(head); j=s.index("\n\n",i)
        s=s[:i]+textwrap.fill(" ".join(s[i:j].split()),100,break_long_words=False,break_on_hyphens=False)+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    p=".sdlc/config.toml"; s=open(p,encoding="utf-8").read()
    sub('''  "scripts/closing.py",
    ''','''  "scripts/closing.py",
      "scripts/register_file.py",
    ''')
    sub('''# are the gates themselves, local and CI. Close, the push, the main lock and the factory's landing
    # are where a mistake costs a host's work or history.
    ''','''# are the gates themselves, local and CI. Close, the push, the main lock, the register's own code
    # (which close files through) and the factory's landing are where a mistake costs a host's work or
    # history.
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/j.py; sed -n 28,40p .sdlc/config.toml; uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_defaults.py 2>&1 | tail -4; git diff --numstat AGENTS.md; grep -rn "sensitive" tests/*.py | grep -n "closing.py" | head; ls .sdlc/work/553-register-behind-one-interface/; cat templates/notes.md
Exit: 0
Output:
    sensitive = [
      ".claude-plugin/",
      ".claude/settings.json",
    tests/test_feature_map.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 340 passed in 39.94s
    26	25	AGENTS.md
    16:tests/test_autopilot.py:1244:        '[review]\nsensitive = ["scripts/closing.py"]\nirreversible = ["db/*.sql"]\n',
    36:tests/test_factory_depth.py:93:    """153 R10: this repo's own `[review] sensitive` names `closing.py`, `landing.py`,
    intent.md
    plan.md
    runs
    spec.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 103

Command:
    cat > /tmp/k.py <<'EOF'
    import textwrap
    p="AGENTS.md"; s=open(p,encoding="utf-8").read()
    i=s.index("**The register: `inbox_entries()`.**"); j=s.index("\n\n",i); t=" ".join(s[i:j].split())
    o=" (`test_only_the_backend_opens_the_register_s_file`)"; assert o in t; t=t.replace(o,"")
    s=s[:i]+textwrap.fill(t,100,break_long_words=False,break_on_hyphens=False)+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/k.py
    F=.sdlc/work/553-register-behind-one-interface
    cat > $F/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The four skills shrank

    R20. The skills lost their layout rules in this change; a later change may grow them for its own
    reasons, so only this one's diff is held to it.

    ```sh
    for name in idea bug triage retro; do
      now=$(wc -c < "skills/$name/SKILL.md")
      was=$(git show "$SDLC_BASE:skills/$name/SKILL.md" | wc -c)
      test "$was" -gt 0 && test "$now" -lt "$was" || { echo "$name: $was -> $now"; exit 1; }
    done
    ```

    ## The docs name the interface

    R21. Prose that only a rewrite of these pages would lose.

    ```sh
    flat() { tr -s '[:space:]' ' ' < "$1"; }
    flat docs/REFERENCE.md | grep -qF 'inbox-commit --from <file>' &&
    flat docs/REFERENCE.md | grep -qF 'sdlc.py entries [<id>' &&
    flat docs/REFERENCE.md | grep -qF 'retro-commit --from <file>' &&
    flat docs/REFERENCE.md | grep -qF '`work.edits`' &&
    test "$(grep -c '^Set 2026-10-03-1 Priority: high$' docs/REFERENCE.md)" -eq 1 &&
    ! flat docs/REFERENCE.md | grep -qF 'inbox-commit <id>' &&
    flat AGENTS.md | grep -qF 'one interface, the backend `register_of()` names' &&
    grep -qF '| `scripts/register_file.py` |' docs/CONTRIBUTING.md &&
    for skill in idea bug triage retro intent; do
      grep -F "/sdlc:$skill<br/>calls:" docs/PROCESS.md | grep -qE 'calls: [^<]*\bentries\b' || exit 1
    done
    ```

    ## The register module gets the deep review

    R22. A line of this repo's own config, which only an edit to it could remove.

    ```sh
    uv run --quiet --script scripts/sdlc.py config | python3 -c '
    import json, sys
    sys.exit("scripts/register_file.py" not in json.load(sys.stdin)["review"]["sensitive"])'
    ```

    ## Close deletes a fixed bug's entry

    R23. The old wording said `sdlc.py ship` or `/sdlc:ship` deletes it, in three files.

    ```sh
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in
        *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
      esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
    done
    ```
    EOF
    cat > $F/notes.md <<'EOF'
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    - [ ] Three more places say ship takes a seed's or a bug's entry out of the register, when close
      does, in its `Close` commit: `guide/process.md` (*Seeds*, "`sdlc.py ship` deletes the entry its
      `idea:` names"), `templates/inbox.md` ("that change's commit deletes the entry") and
      `skills/idea/SKILL.md` with the refusals `inbox-commit` prints ("its change removes it at ship").
      R23 names three files and none of these; the guide needs `sdlc.py record`, and `templates/` is
      `[review] irreversible`.
    EOF
    grep -n "ship\` deletes\|deletes the entry" guide/process.md templates/inbox.md; uv run --quiet --script scripts/sdlc.py accept 553; uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_factory_depth.py 2>&1 | tail -4; git status --short
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 104

Command:
    python3 /tmp/k.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 105

Command:
    grep -n "ship\` deletes\|deletes the entry" guide/process.md templates/inbox.md; uv run --quiet --script scripts/sdlc.py accept 553; uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_factory_depth.py 2>&1 | tail -4; git status --short
Exit: 0
Output:
     M skills/idea/SKILL.md
     M skills/intent/SKILL.md
     M skills/retro/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_bugs.py
     M tests/test_inbox.py
     M tests/test_modules.py
     M tests/test_nits.py
     M tests/test_output_checks.py
     M tests/test_pull_request.py
     M tests/test_register_lands.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/553-register-behind-one-interface/
    ?? scripts/register_file.py
    ?? tests/register_forms.py
    ?? tests/test_register_edits.py

### Call 106

Command:
    python3 /tmp/k.py; uv run --quiet --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -4; awk '/^## Architecture/{a=NR} /^## Invariants the tests enforce/{print NR-a}' AGENTS.md; git diff AGENTS.md | tail -45
Exit: 0
Output:
    -titles are read for good, but never match an entry by title alone. `inbox-commit`
    +titles are read for good, but never match an entry by title alone. The current register is read and
    +changed through one interface, the backend `register_of()` names, today `register_file.py` alone
    +(`test_only_the_backend_opens_the_register_s_file`): a skill reads with `entries` and hands
    +`inbox-commit --from` the approved text, never opening the file. `inbox-commit`
     (`cmd_inbox_commit()`) is the only code that commits the register on its own, always on the base
     branch in the main checkout, so an entry never rides on a change's branch, where a drop would lose
     it and every landing would conflict on it. What ship and the factory's landing file or retire is
     held in the change's `entries.md` (`held_entries()`, the factory's copies pinned), and close commits
     it into the register only inside the `Close` commit, under the same `_main_lock()`; `ship` refuses
     an uncommitted register edit, and `drop` a held entry. Design notes are never in it (`FILED_NOTES`,
    -`test_nothing_else_names_the_notes`). `sdlc.py` only reads nits, and the skills write them. Release,
    -publish and measuring never read it (`test_release_publish_and_measuring_never_read_the_register`).
    -Entries, bugs, nits and their ranking: REFERENCE.md, *`.sdlc/work/` and worktrees*.
    +`test_nothing_else_names_the_notes`). Release, publish and measuring never read it
    +(`test_release_publish_and_measuring_never_read_the_register`). Entries, bugs, nits and their
    +ranking: REFERENCE.md, *`.sdlc/work/` and worktrees*.

     **Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
     `Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:` trailer), and `recorded_issues()`

### Call 107

Command:
    cat > /tmp/k.py <<'EOF'
    import textwrap
    p="AGENTS.md"; s=open(p,encoding="utf-8").read()
    for head,o,n in (("**The register: `inbox_entries()`.**"," (`test_only_the_backend_opens_the_register_s_file`)",""),):
        i=s.index(head); j=s.index("\n\n",i); t=" ".join(s[i:j].split())
        assert o in t; t=t.replace(o,n)
        s=s[:i]+textwrap.fill(t,100,break_long_words=False,break_on_hyphens=False)+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/k.py; uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py 2>&1 | tail -4; uv run --quiet --group dev ruff format --check . ; uv run --quiet --group dev ruff check .
Exit: 0
Output:
    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    ........                                                                 [100%]
    152 passed in 3.73s
    467 files already formatted
    All checks passed!

### Call 108

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 553 > /tmp/check553.log 2>&1; echo "exit $?"; tail -40 /tmp/check553.log
Exit: 0
Output:
                    if p not in triggers and p not in round_gate.UNTRIGGERED
                )
                for path, triggers in round_gate.TRIGGERS.items()
            }
    >       assert unnamed == {path: [] for path in round_gate.TRIGGERS}
    E       AssertionError: assert {'tests/test_...ter_file.py']} == {'tests/test_...retro.py': []}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'tests/test_retro.py': ['scripts/register_file.py']} != {'tests/test_retro.py': []}
    E         Use -v to get more diff

    tests/test_round_gate.py:405: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[master]
    FAILED tests/test_retro.py::test_reference_names_the_rating_and_its_draft - A...
    FAILED tests/test_config_resolution.py::test_a_review_in_work_is_read_in_the_checkout_it_runs_in
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
    5 failed, 9215 passed, 109 skipped in 706.71s (0:11:46)

### Call 109

Command:
    grep -n "^E  " /tmp/check553.log | head -60; sed -n 270,310p tests/test_config_resolution.py; sed -n 45,75p tests/round_gate.py; grep -n "test_reference_names_the_rating" -A18 tests/test_retro.py; grep -n "inbox-commit\|inbox" tests/test_adoption.py
Exit: 0
Output:
    7520-        assert needed in retros, needed
    7521-    process = (ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
    7522-    assert "the experience draft" in process.split('written["writes:')[1].split("\n")[0]
    7523-
    7524-
    7525-def test_reference_and_step_0_name_the_aim_keys() -> None:
    7526-    """190 R14 (nit 2026-11-19-18): the aim keys 168 added are named where a reader looks."""
    7527-    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    7528-    retros = text.split("## Retrospectives")[1].split("\n## ")[0]
    7529-    skill = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")
    7530-    step0 = skill.split("## Step 0")[1].split("\n## Step 1")[0]
    148:    (root / "work" / "inbox.md").write_text("# Inbox\n", encoding="utf-8")
    191:        "register": str(root / ".sdlc" / "work" / "inbox.md"),
    227:    # Ship's one lookup, and its question, in a repo with no tracker and no inbox.
    315:    (root / ".sdlc" / "work" / "inbox.md").write_text(
    320:    filed = _run(root, "inbox-commit")
    342:    assert ".sdlc/work/inbox.md" not in _git(tree, "diff", "--cached", "--name-only").splitlines()
    350:    assert bug_id not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    351:    assert ".sdlc/work/inbox.md" in _git(root, "show", "--name-only", "--format=").splitlines()
    411:    (root / ".sdlc" / "work" / "inbox.md").write_text("# Ideas\n", encoding="utf-8")

### Call 110

Command:
    cat > /tmp/l.py <<'EOF'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for o,n in prs:
            assert s.count(o)==1,(p,s.count(o),o[:90]); s=s.replace(o,n)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("docs/REFERENCE.md",('''`sdlc.py
    retro-commit --from <file>` makes the seeds' and the re-rank's edits from an edit file (*Filing,
    changing and retiring an entry*, above) and commits those files and nothing else, as the next
    retrospective's boundary. It refuses a register entry removed or changed beyond those two lines, by
    the file or by hand.''','''`sdlc.py
    retro-commit` commits those files and nothing else, as the next retrospective's boundary.
    `retro-commit --from <file>` makes the seeds' and the re-rank's edits itself, from an edit file
    (*Filing, changing and retiring an entry*, above), and removes the file. Either way it refuses a
    register entry removed or changed beyond those two lines.'''))
    ed("tests/test_config_resolution.py",('''        "notes": str(root / ".sdlc" / "reports" / "notes"),
    ''','''        "notes": str(root / ".sdlc" / "reports" / "notes"),
            "edits": str(root / ".sdlc" / "reports" / "register"),
    '''))
    EOF
    python3 /tmp/l.py; sed -n 183,200p tests/test_adoption.py; sed -n 1,32p tests/round_gate.py; grep -n "TRIGGERS" tests/test_round_gate.py | head -20; sed -n 300,325p tests/test_adoption.py; sed -n 400,420p tests/test_adoption.py
Exit: 0
Output:
        assert _run(root, "new", "fix-report", "--tier", "1", "--worktree").returncode == 0
        assert _git(remote, "rev-parse", "v0.2.0^{commit}") == _git(root, "rev-parse", trunk)
        assert _git(root, "status", "--porcelain") == ""

        # The retro loop over both: it counts what closed and released, then records one commit,
        # which the next retrospective starts after.
        looked = json.loads(_run(root, "retro").stdout)
        assert looked["since"] is None
        assert [c["id"] for c in looked["changes"]] == ["001"]
        assert [r["tag"] for r in looked["releases"]] == ["v0.1.0", "v0.2.0"]
        (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n", encoding="utf-8")
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Ideas\n", encoding="utf-8")
        recorded = _run(root, "retro-commit")
        assert recorded.returncode == 0, recorded.stdout + recorded.stderr
        assert _git(root, "log", "-1", "--format=%s").startswith("Retrospective ")
        again = json.loads(_run(root, "retro").stdout)
        assert again["since"]["sha"] == _git(root, "rev-parse", "--short", "HEAD")
        assert again["changes"] == [] and again["releases"] == []
        assert _git(root, "status", "--porcelain") == ""

### Call 111

Command:
    cat > /tmp/m.py <<'EOF'
    exec(open("/tmp/l.py").read().split('ed("docs')[0])
    ed("tests/round_gate.py",('''"tests/test_retro.py": ("tests/test_retro.py", "scripts/retro.py"),''','''"tests/test_retro.py": (
            "tests/test_retro.py", "scripts/retro.py", "scripts/register_file.py",
        ),  # fmt: skip'''))
    ed("tests/test_adoption.py",('''        "notes": str(root / ".sdlc" / "reports" / "notes"),
    ''','''        "notes": str(root / ".sdlc" / "reports" / "notes"),
            "edits": str(root / ".sdlc" / "reports" / "register"),
    '''),('''    (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(
            f"# Inbox\\n\\n## [{bug_id}] [bug] The report loses its last row\\n\\nIt does.\\n\\n"
            "Severity: high\\nPaths: report.txt\\n",
            encoding="utf-8",
        )
        filed = _run(root, "inbox-commit")
        assert filed.returncode == 0, filed.stdout + filed.stderr
    ''','''    edits = Path(json.loads(_run(root, "config").stdout)["work"]["edits"]) / f"{bug_id}.md"
        edits.parent.mkdir(parents=True)
        edits.write_text(
            f"## [{bug_id}] [bug] The report loses its last row\\n\\nIt does.\\n\\n"
            "Severity: high\\nPaths: report.txt\\n",
            encoding="utf-8",
            newline="\\n",
        )
        filed = _run(root, "inbox-commit", "--from", str(edits))
        assert filed.returncode == 0, filed.stdout + filed.stderr
        assert not edits.exists() and _git(root, "status", "--porcelain") == ""
        assert bug_id in _run(root, "entries", bug_id).stdout
    '''))
    EOF
    python3 /tmp/m.py; uv run --quiet --group dev ruff format .; uv run --quiet --group dev ruff check .; uv run --quiet --group dev pytest -q tests/test_adoption.py tests/test_config_resolution.py tests/test_round_gate.py tests/test_retro.py::test_reference_names_the_rating_and_its_draft tests/test_feature_map.py 2>&1 | tail -15; git grep -n "test_retro.py" -- docs AGENTS.md .sdlc/*.md check.sh | head
Exit: 0
Output:
    1 file reformatted, 467 files left unchanged
    All checks passed!
    ........................................................................ [ 62%]
    ............................................                             [100%]
    116 passed in 122.12s (0:02:02)
    .sdlc/REVIEW.md:54:  `test_a_non_ascii_hotspot_on_the_base_branch_is_not_gone` (`tests/test_retro.py`).
    docs/CONTRIBUTING.md:131:`tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They

### Call 112

Command:
    sed -n 126,140p docs/CONTRIBUTING.md; cat > /tmp/prove.py <<'EOF'
    """Break one line at a time, run the named tests, put the exact bytes back, run them again."""
    import subprocess,sys
    from pathlib import Path
    RF,SD,CL,RE="scripts/register_file.py","scripts/sdlc.py","scripts/closing.py","scripts/retro.py"
    E,B,L,R,M,S,O="tests/test_register_edits.py","tests/test_bugs.py","tests/test_register_lands.py","tests/test_retro.py","tests/test_modules.py","tests/test_skills.py","tests/test_output_checks.py"
    CASES=[
    ("R1 append",RF,'{eol * 2 if text else \'\'}','{eol if text else \'\'}',E,"each_operation"),
    ("R1 replace",RF,'(chunk.rstrip("\\r\\n") + gap)','(chunk.rstrip("\\r\\n") + eol_)'.replace("eol_",'"\\n"'),E,"each_operation"),
    ("R1 remove",RF,"    while not after and before and not before[-1].strip():\n        before.pop()\n","",E,"each_operation"),
    ("R1 set",RF,"    if not value:\n        return [line for n, line in enumerate(lines) if n not in mine]\n","    if not value:\n        return lines[:-1]\n",E,"each_operation"),
    ("R2",SD,'reason_lines.append(f"Reason {k}: {given[k]}")','reason_lines.append(f"Reason {k}: {given[k]}" + (" " if source else ""))'.replace('" "','"."'),E,"hand_edit_gives"),
    ("R3",SD,'subject = "; ".join(parts)','subject = parts[0]',E,"mix_of_operations"),
    ("R4",RF,"    if found or out[\"refusals\"]:\n        return found\n","    if found or out[\"refusals\"]:\n        return []\n",E,"doesnt_fit"),
    ("R5 lines",SD,"    if ident and fenced:\n        found.append","    found.clear()\n    if False:\n        found.append",E,"doesnt_fit"),
    ("R5 fence",SD,"    lines = text.splitlines(keepends=True)" ,None,E,""),
    ("R6",SD,"elif given[k] not in allowed:","elif False:",B,"entry_s_kind"),
    ("R6 problems",SD,"    for found in entry_problems(touched, words, plan[\"after\"]).values():\n        refusals.extend(found)\n    claims","    claims",O,"inbox_commit_refuses"),
    ("R7",SD,"    if source is not None and changed:","    if source is not None and stray:",E,"someone_elses"),
    ("R8",SD,'''refuses the commit, the register and the index are put back''',None,E,""),
    ("R9 undo",SD,"                undo()\n                _git(home","                _git(home",E,"git_refuses"),
    ("R9 file",SD,"    if source is not None and code == 0:\n        drop_edit_file(home, source)\n","",E,"refuses_leaves or each_operation or register_from"),
    ("R10",RF,"text = sdlc.template_path(home, sdlc.INBOX)[0].read_text(encoding=\"utf-8\")",'text = "# Inbox\\n"',E,"starts_the_register"),
    ("R11",SD,"    home = main_root(root)\n    lines = (register_of(home)","    home = root\n    lines = (register_of(home)",E,"entries_prints"),
    ("R12",SD,"        text = register_of(root).read(root)",None,M,""),
    ("R13",CL,"    register = sdlc.register_of(main)\n","    register = sdlc.register_file\n",L,"second_backend"),
    ("R14 rerun",RF,"        elif landing and _plain","        elif False and _plain",L,"rerun or skipped or files_each or once"),
    ("R15 undo",RE,"            path.unlink(missing_ok=True)\n            undo()\n","            path.unlink(missing_ok=True)\n",R,"failed_retro_commit"),
    ("R15 edits",RE,'''for line in named]''','''for line in named[:0]]''',R,"isnt_its_own"),
    ("R15 insight",RE,'_draft_answers(home, cfg, day, plan["after"])','_draft_answers(home, cfg, day, plan["before"])',R,"insight_may_name"),
    ("R16",SD,"    if in_tree and source is None:\n","    if False:\n",B,"files_nothing_without"),
    ("R17","skills/idea/SKILL.md","`entries` prints every open entry as the main checkout holds it.","`Read` the register first.",S,"handles_the_register_itself"),
    ("R17 tool","skills/bug/SKILL.md","  - Write\n","  - Write\n  - Edit\n",S,"needs_no_edit"),
    ("R18","skills/intent/SKILL.md"," && \\\nuv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py entries\n","\n",S,"read_through_the_script or every_rule"),
    ("R19","skills/triage/SKILL.md","## Step 4 — WAIT","`Write` the entries in `work.edits` now.\n\n## Step 4 — WAIT",S,"only_after_the_yes"),
    ]
    only=sys.argv[1:]
    def run(t,k):
        p=subprocess.run(["uv","run","--quiet","--group","dev","pytest","-q",t,"-k",k,"--tb=line"],capture_output=True,text=True)
        out=p.stdout.splitlines(); return p.returncode,out
    for name,f,o,n,t,k in CASES:
        if n is None or (only and name.split()[0] not in only): continue
        p=Path(f); was=p.read_bytes(); s=was.decode()
        if s.count(o)!=1: print("SKIP",name,s.count(o)); continue
        try:
            p.write_text(s.replace(o,n),encoding="utf-8",newline="\n"); code,out=run(t,k)
        finally: p.write_bytes(was)
        fails=[x for x in out if x.startswith("FAILED")]; errs=[x for x in out if "Error" in x and not x.startswith("FAILED")]
        ok,o2=run(t,k)
        print(f"{name}: broken exit {code}, {len(fails)} failed; restored exit {ok} {o2[-1]}"); [print("    ",x[:200]) for x in fails[:3]+errs[:2]]
        sys.stdout.flush()
    EOF
    python3 /tmp/prove.py; git diff --stat | tail -1
Exit: 0
Output:
    module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts
    fails.

    A factory build round in this repo gates on `./check.sh --round`, its `[commands] round_check`
    (445): the same steps, with pytest told `--round`, under which `tests/conftest.py` leaves out the
    `tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, `factory.py check`) leaves
    nothing out, so a fault only those tests find is found at the landing, never missed. A landing
    that reuses the round's gate, the change alone on a base moved by the register alone (484), runs
    `./check.sh --rest`, this repo's `[commands] land_rest`, in its place: pytest alone, told `--rest`,
    which keeps exactly what `--round` left out for the same `SDLC_CHANGED` (an empty set exits 0),
    Traceback (most recent call last):
      File "/tmp/prove.py", line 45, in <module>
        p.write_text(s.replace(o,n),encoding="utf-8",newline="\n"); code,out=run(t,k)
    TypeError: write_text() got an unexpected keyword argument 'newline'
     28 files changed, 1341 insertions(+), 694 deletions(-)

### Call 113

Command:
    python3 - <<'EOF'
    s=open("/tmp/prove.py").read()
    s=s.replace('p.write_text(s.replace(o,n),encoding="utf-8",newline="\\n")','p.write_bytes(s.replace(o,n).encode())')
    open("/tmp/prove.py","w").write(s)
    EOF
    git diff > /tmp/before.diff; python3 /tmp/prove.py; git diff | cmp - /tmp/before.diff && echo same
Exit: 0
Output:
    R16: broken exit 1, 1 failed; restored exit 0 1 passed, 113 deselected in 0.32s
         FAILED tests/test_bugs.py::test_a_worktree_files_nothing_without_a_file - Ass...
         E   AssertionError: assert (1 == 1 and 'nothing to r... is unchanged' == 'from a chang...--from <file>'
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_bugs.py:565: AssertionError: assert (1 == 1 and 'nothing to r... is unchanged' == 'from a chang..
    R17: broken exit 1, 1 failed; restored exit 0 4 passed, 631 deselected in 0.12s
         FAILED tests/test_skills.py::test_no_filing_skill_handles_the_register_itself[idea]
         E   AssertionError: assert ['`Read` the register first.'] == []
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_skills.py:1295: AssertionError: assert ['`Read` the register first.'] == []
    R17 tool: broken exit 1, 1 failed; restored exit 0 2 passed, 633 deselected in 0.11s
         FAILED tests/test_skills.py::test_filing_an_entry_needs_no_edit_tool[bug] - a...
    R18: broken exit 1, 2 failed; restored exit 0 30 passed, 605 deselected in 0.19s
         FAILED tests/test_skills.py::test_the_register_is_read_through_the_script[intent]
         FAILED tests/test_skills.py::test_every_rule_is_for_a_command_the_skill_runs[sdlc:intent]
         E   AssertionError: intent
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_skills.py:1327: AssertionError: intent
    R19: broken exit 1, 1 failed; restored exit 0 4 passed, 631 deselected in 0.11s
         FAILED tests/test_skills.py::test_the_edit_file_is_written_only_after_the_yes[triage]
         E   AssertionError: assert ('work.edits' not in '# Triage — ...s\nonly.\n\n'
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_skills.py:1339: AssertionError: assert ('work.edits' not in '# Triage — ...s\nonly.\n\n'
    same

### Call 114

Command:
    sed -n 98,142p tests/test_register_edits.py; python3 - <<'EOF'
    p="tests/test_register_lands.py"; s=open(p,encoding="utf-8").read()
    o='''    for name in ("read", "plan", "write", "files"):
            monkeypatch.setattr(sdlc.register_file, name, lambda *a, _n=name, **k: opened.append(_n))
    '''
    assert s.count(o)==1
    s=s.replace(o,'''    for name in ("read", "plan", "write", "files"):

            def refused(*a, _name=name, **k):
                raise AssertionError(f"register_file.{_name}() was called")

            monkeypatch.setattr(sdlc.register_file, name, refused)
    ''')
    open(p,"wb").write(s.encode())
    s=open("/tmp/prove.py").read()
    i=s.index("CASES=["); j=s.index("\n]\n",i)
    s=s[:i]+'''CASES=[
    ("R1 unset",RF,"if n not in mine]","if n not in mine[1:]]",E,"each_operation"),
    ("R1 at",RF,"(keys[-1][0] if keys else last) + 1","last + 1",E,"each_operation or key_line"),
    ("R5 fence",SD,"            ident, keys = (_heading_entry(line) or {})",None,E,""),
    ("R5 fenced",SD,"        elif fenced:\\n            continue\\n        elif line.startswith(\\"## \\"):  # one","        elif line.startswith(\\"## \\"):  # one",E,"fenced_heading"),
    ("R8",SD,"    home = main_root(root)\\n    cfg, _, _ = load_config(home)\\n    report: dict = {\\"commit\\": None, \\"entries\\"","    home = root\\n    cfg, _, _ = load_config(home)\\n    report: dict = {\\"commit\\": None, \\"entries\\"",E,"worktree_files_into"),
    ("R12",SD,"    return Path(","", M,"opens_the_register"),
    ("R13",CL,"    register = sdlc.register_of(main)\\n","    register = sdlc.register_file\\n",L,"second_backend"),
    ("R14 stage",CL,"        staged = register.files(plan)\\n","        staged = {}\\n",L,"close_files_and_retires or its_own_register"),
    ("R14 pr",CL,"sdlc.register_of(main).files(plan))","{})","tests/test_pull_request.py","base_gives_away"),
    ("R15 lock",RE,"    with sdlc.closing._main_lock(home):\\n        return _retro","    if True:\\n        return _retro",R,"holds_the_lock"),'''+s[j:]
    open("/tmp/prove.py","w").write(s)
    EOF
    grep -n "^def inbox_entries" -A14 scripts/sdlc.py
Exit: 0
Output:
        ),
    }  # fmt: skip


    @pytest.mark.portable
    2324:def inbox_entries(root: Path) -> list[dict]:
    2325-    """Every entry in the register (`register_of()`): its id, its tag as
    2326-    written (`status`), its title, the titles its `After:` line names, its body lines by key, and
    2327-    its other lines as `text`. A closed entry is deleted once its change ships; history keeps it.
    2328-    Fenced lines are skipped, so a template's example is never an entry. A register that can't be
    2329-    read holds none: `nit_entries()` says why."""
    2330-    try:
    2331-        return parse_entries(register_of(root).read(root) or "")
    2332-    except (OSError, UnicodeDecodeError):
    2333-        return []
    2334-
    2335-
    2336-def parse_entries(text: str) -> list[dict]:
    2337-    """The entries a register's text holds, as `inbox_entries()` returns them."""
    2338-    out: list[dict] = []

### Call 115

Command:
    python3 - <<'EOF'
    p="tests/test_register_edits.py"; s=open(p,encoding="utf-8").read()
    a='''@pytest.mark.portable
    def test_a_registers_own_line_endings_are_kept('''
    assert s.count(a)==1
    s=s.replace(a,'''@pytest.mark.portable
    @pytest.mark.parametrize("line", ["Theme: drafts\\n", "Priority: high\\n"])
    def test_a_line_removed_from_between_others_leaves_them(tmp_path: Path, capsys, line) -> None:
        """R1: a removed line goes wherever it stands, and every line round it stays."""
        entry = f"## [{ONE}] [idea] Keep\\n\\nWhy.\\nTheme: drafts\\nPriority: high\\nIssue: #12\\nRaised.\\n"
        root = _repo(tmp_path, f"{HEAD}{entry}\\n{E2}")
        code, out = _from(root, capsys, f"Set {ONE} {line.partition(' ')[0]}\\n")
        assert code == 0, out
        assert _register(root) == f"{HEAD}{entry.replace(line, '')}\\n{E2}"


    '''+a)
    open(p,"wb").write(s.encode())
    s=open("/tmp/prove.py").read()
    i=s.index("CASES=["); 
    s=s.replace('''("R12",SD,"    return Path(","", M,"opens_the_register"),''','''("R12",SD,'return parse_entries(register_of(root).read(root) or "")','return parse_entries(register_path(work_dir(root)).read_text() or "")',M,"backend_opens"),''')
    s=s.replace('E,"each_operation"),\n("R1 at"','E,"each_operation or between_others"),\n("R1 at"')
    open("/tmp/prove.py","w").write(s)
    EOF
    uv run --quiet --group dev ruff format .; uv run --quiet --group dev ruff check .; git diff > /tmp/before.diff; python3 /tmp/prove.py; git diff | cmp - /tmp/before.diff && echo same
Exit: 0
Output:
         E   AssertionError: read and write the register through `register_of()`: {('sdlc.py', 'inbox_entries')}
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_modules.py:741: AssertionError: read and write the register through `register_of()`: {('sdlc.py',
    R13: broken exit 1, 1 failed; restored exit 0 1 passed, 19 deselected in 1.07s
         FAILED tests/test_register_lands.py::test_a_second_backend_needs_no_edit_to_a_caller
         E   AssertionError: register_file.files() was called
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_register_lands.py:567: AssertionError: register_file.files() was called
    R14 stage: broken exit 1, 2 failed; restored exit 0 2 passed, 18 deselected in 1.67s
         FAILED tests/test_register_lands.py::test_close_files_and_retires_in_the_close_commit
         FAILED tests/test_register_lands.py::test_close_commits_only_its_own_register_edits
         E   AssertionError: assert '.sdlc/work/inbox.md' in ['.sdlc/work/001-reopen/entries.md', '.sdlc/work/001-reopen/intent.md']
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_register_lands.py:151: AssertionError: assert '.sdlc/work/inbox.md' in ['.sdlc/work/001-reopen/en
    R14 pr: broken exit 1, 1 failed; restored exit 0 1 passed, 337 deselected in 1.67s
         FAILED tests/test_pull_request.py::test_a_held_id_the_base_gives_away_is_filed_under_the_next
         E   AssertionError: assert ['## [2026-12...[nit] Theirs'] == ['## [2026-12...it] After it']
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_pull_request.py:866: AssertionError: assert ['## [2026-12...[nit] Theirs'] == ['## [2026-12...it]
    R15 lock: broken exit 1, 1 failed; restored exit 0 1 passed, 426 deselected in 0.41s
         FAILED tests/test_retro.py::test_retro_commit_holds_the_lock_from_its_reading_to_its_commit
         E   AssertionError: ['read', 'read', 'read', 'report', 'read']
         <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_retro.py:1071: AssertionError: ['read', 'read', 'read', 'report', 'read']
    same

### Call 116

Command:
    git grep -n "inbox-commit <id>\|name no entries\|name the entries to file\|_without_entry\|_splice_entries\|deletes it with the fix\|removes it with the fix" -- docs README.md AGENTS.md skills scripts plugins templates guide defaults tests; echo ---; git grep -n -i "pull_review.py" -- docs README.md AGENTS.md plugins scripts .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md | grep -v "^docs/CONTRIBUTING.md:386\|^scripts/pull_review" | cut -c1-170; echo ---; git grep -n "SETTABLE\|closing.py.*landing.py" -- docs AGENTS.md scripts/sdlc.py .sdlc/REVIEW.md plugins/factory/README.md| cut -c1-160; git diff scripts/sdlc.py | sed -n 1,140p; cat .sdlc/work/553-register-behind-one-interface/plan.md
Exit: 0
Output:
    - **R1, R3 to R5, R7 to R11:** `tests/test_register_edits.py`, the operations marked `portable`.
    - **R2:** the same edits by hand and through `--from` in two copies of a repo; trees and messages
      compared.
    - **R6:** `test_bugs.py`'s and `test_output_checks.py`'s refusal cases, parametrized over both forms.
    - **R12:** `test_modules.py`, the list of functions that name the register's file, with reasons.
    - **R13:** `test_register_edits.py`, a stand-in that keeps entries as JSON in another path, so a
      caller that reads the plan's own content breaks.
    - **R14:** `test_register_lands.py` and `test_pull_request.py`; only how a test calls
      `register_plan()` changes, never an expected text.
    - **R15:** `test_retro.py`. **R16:** `test_bugs.py`.
    - **R17 to R19:** `test_skills.py`.
    - **R20 to R23:** `checks.md`, each true only until someone reverts it.

    ## Rollback

    `git revert <sha>` covers all of it. Nothing is migrated: the register's file, its commits and
    `entries.md` keep their shape, so entries filed through `--from` read the same under the old code.
    Left behind and ignored by git: any edit file under `.sdlc/reports/register/` whose commit was
    refused; delete the folder.

### Call 117

Command:
    cat > /tmp/n.py <<'EOF'
    exec(open("/tmp/l.py").read().split('ed("docs')[0])
    ed("scripts/sdlc.py",('''    """Every entry in the register (`register_of()`): its id, its tag as
        written (`status`), its title, the titles its `After:` line names, its body lines by key, and
        its other lines as `text`.''','''    """Every entry in the register (`register_of()`): its id, its tag as written (`status`), its
        title, the titles its `After:` line names, its body lines by key, and its other lines as `text`.'''),
    ("    # ship removes it with the fix.","    # close removes it in the `Close` commit."))
    P=".sdlc/work/553-register-behind-one-interface/plan.md"
    ed(P,('''  - `held_entries(text, edits=False)`: with `edits`, it also reads `Update` and `Set` lines and
        finds what wouldn't read back whole (R5). Without, a change's `entries.md` reads as it did.''','''  - `edit_file()` reads an edit file: `held_entries(text, verb)`, given a reader for its `Update`
        and `Set` lines, and `_lost_lines()`, what wouldn't read back whole (R5). Without `verb`, a
        change's `entries.md` reads as it did. `read_edits()` and `drop_edit_file()` open and remove it.'''),
    ('''1. **The backend and the edit file.** `held_entries(edits=True)`, `register_file.py`,''','''1. **The backend and the edit file.** `edit_file()`, `register_file.py`,'''),
    ('''**Tests:** `tests/test_register_edits.py` (new);''','''**Tests:** `tests/test_register_edits.py` and `tests/register_forms.py` (new: one edit recorded by
    hand or through `--from`); `test_adoption.py`, `test_config_resolution.py`, `round_gate.py`;'''),
    ('''- **R13:** `test_register_edits.py`, a stand-in''','''- **R13:** `test_register_lands.py`, whose setup runs a whole close: a stand-in'''))
    EOF
    python3 /tmp/n.py; sed -n 1640,1650p scripts/sdlc.py; uv run --quiet --group dev ruff format .; uv run --quiet --group dev ruff check .; for i in 1; do uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 553 > /tmp/check553.log 2>&1; echo "exit $?"; tail -12 /tmp/check553.log; done
Exit: 0
Output:
    2326 | …, and its other lines as `text`. A closed entry is deleted once its change ships; history keeps it.
         |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2327 | …try. A register that can't be
    2328 | …
         |

    Found 1 error.
    exit 1
    E501 Line too long (167 > 100)
        --> scripts/sdlc.py:2326:101
         |
    2324 | …
    2325 | …g as written (`status`), its
    2326 | …, and its other lines as `text`. A closed entry is deleted once its change ships; history keeps it.
         |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2327 | …try. A register that can't be
    2328 | …
         |

    Found 1 error.

### Call 118

Command:
    cat > /tmp/n.py <<'EOF'
    import textwrap
    p="scripts/sdlc.py"; s=open(p,encoding="utf-8").read()
    i=s.index('    """Every entry in the register (`register_of()`)'); j=s.index('"""',i+8)+3
    s=s[:i]+textwrap.fill(" ".join(s[i:j].split()),100,initial_indent="    ",subsequent_indent="    ",break_long_words=False,break_on_hyphens=False)+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/n.py; sed -n 2322,2333p scripts/sdlc.py; uv run --quiet --group dev ruff format . && uv run --quiet --group dev ruff check .
Exit: 0
Output:
    def inbox_entries(root: Path) -> list[dict]:
        """Every entry in the register (`register_of()`): its id, its tag as written (`status`), its
        title, the titles its `After:` line names, its body lines by key, and its other lines as `text`.
        A closed entry is deleted once its change ships; history keeps it. Fenced lines are skipped, so
        a template's example is never an entry. A register that can't be read holds none:
        `nit_entries()` says why."""
        try:
            return parse_entries(register_of(root).read(root) or "")
        except (OSError, UnicodeDecodeError):
            return []
    468 files left unchanged
    All checks passed!

### Call 119

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 553
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 120

Command:
    uv run --quiet --script scripts/sdlc.py accept 553
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 121

Command:
    uv run --quiet --group dev pytest -q tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 19%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 39%]
    ........................................................................ [ 46%]
    ........................................................................ [ 52%]
    ........................................................................ [ 59%]
    ........................................................................ [ 66%]
    ........................................................................ [ 72%]
    ........................................................................ [ 79%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    ........                                                                 [100%]
    1088 passed in 158.81s (0:02:38)

### Call 122

Command:
    uv run --quiet --group dev pytest -q tests/test_retro.py -k "retro_commit or register or insight"
Exit: 0
Output:
    ....................................................                     [100%]
    52 passed, 375 deselected in 58.94s

### Call 123

Command:
    uv run --quiet --group dev pytest -q tests/test_pull_request.py
Exit: 0
Output:
    ........................................................................ [ 21%]
    ........................................................................ [ 42%]
    ........................................................................ [ 63%]
    .......................s................................................ [ 85%]
    ..................................................                       [100%]
    337 passed, 1 skipped in 381.83s (0:06:21)

### Call 124

Command:
    ! git grep -n "inbox-commit <id>" -- docs README.md AGENTS.md skills scripts plugins
Exit: 0
Output:
    (Bash completed with no output)

### Call 125

Command:
    git grep -n "pull_review.py" -- docs README.md AGENTS.md
Exit: 0
Output:
    AGENTS.md:78:the plugin's repo), `pull_review.py` (a teammate's pull request, reviewed) and `register_file.py`
    AGENTS.md:196:teammate's, with the verdict its yes named (`pull_review.py`). Plain commits a teammate pushed on
    docs/CONTRIBUTING.md:386:| `scripts/pull_review.py` | a teammate's pull request read into the git common dir, its drafted review rendered, and posted once, for `/sdlc:review-pr`; loaded by `sdlc.py` like `closing.py`; its docstring is the c

### Call 126

Command:
    git grep -n "calls: config" -- docs
Exit: 0
Output:
    docs/PROCESS.md:26:  intent["/sdlc:intent<br/>calls: config, status, entries, next, lookup, groups, nits, new, take-notes, sync"]
    docs/PROCESS.md:29:  plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, mark-spec, vet, lookup, nits, status, sync"]
    docs/PROCESS.md:35:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, instruct, move, amend, rewrite<br/>builder, reviewers, arbiter
    docs/PROCESS.md:37:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
    docs/PROCESS.md:42:  test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
    docs/PROCESS.md:44:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
    docs/PROCESS.md:47:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>ships and closes each change in a train, the gate at its tip"]
    docs/PROCESS.md:49:  shipped --> close["/sdlc:close<br/>calls: config, close<br/>writes: the Close commit and its Sdlc trailers; mirrors to the tracker"]
    docs/PROCESS.md:52:  intent -.->|away| autopilot["/sdlc-factory:autopilot<br/>calls: config, autopilot<br/>opens seeds, builds and lands them unattended, its calls its own"]
    docs/PROCESS.md:58:  plan -.->|won't ship| drop["/sdlc:drop<br/>calls: config, drop, close<br/>writes: stage: dropped, the Drop commit"]
    docs/PROCESS.md:73:  release["/sdlc:release<br/>calls: config, unreleased, release<br/>proposes the version from the highest impact"]
    docs/PROCESS.md:78:  tagged --> publish["/sdlc:publish<br/>calls: config, publish"]
    docs/PROCESS.md:91:  retro["/sdlc:retro<br/>calls: config, retro, entries, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
    docs/PROCESS.md:95:  health["/sdlc:health<br/>calls: config, vet<br/>tiers each finding"] --> idea
    docs/PROCESS.md:96:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit"] --> widea["WAIT: /sdlc:idea"]
    docs/PROCESS.md:97:  bug["/sdlc:bug<br/>calls: config, bugs, entries, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
    docs/PROCESS.md:98:  triage["/sdlc:triage<br/>calls: config, entries, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
    docs/PROCESS.md:100:  reviewpr["/sdlc:review-pr<br/>calls: config, review-pr<br/>ship's reviewers on its diff"] --> wreviewpr["WAIT: /sdlc:review-pr"]
    docs/PROCESS.md:102:  feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
    docs/PROCESS.md:103:  freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:review"]

### Call 127

Command:
    git log -1 --format='%h %s'; git status --short; git diff --stat .sdlc/work/inbox.md; rm -f /tmp/[a-n].py /tmp/s1_553.py /tmp/s3_553.py /tmp/scan.py /tmp/prove.py /tmp/before.diff
Exit: 0
Output:
     M skills/triage/SKILL.md
     M tests/round_gate.py
     M tests/test_adoption.py
     M tests/test_bugs.py
     M tests/test_config_resolution.py
     M tests/test_inbox.py
     M tests/test_modules.py
     M tests/test_nits.py
     M tests/test_output_checks.py
     M tests/test_pull_request.py
     M tests/test_register_lands.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/553-register-behind-one-interface/
    ?? scripts/register_file.py
    ?? tests/register_forms.py
    ?? tests/test_register_edits.py

### Call 128

Command:
    uv run --quiet --script scripts/sdlc.py accept 553
Exit: 0
Output:
        },
        {
          "name": "Close deletes a fixed bug's entry",
          "command": "for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do\n  text=$(tr -s '[:space:]' ' ' < \"$file\")\n  case \"$text\" in\n    *'ship` deletes'* | *'ship` removes it with the fix'*) echo \"$file: old w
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
      "base": "6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9",
      "problems": [],
      "warnings": []
    }

