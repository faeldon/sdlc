# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 45b89c0a-5e3b-4741-acea-9c30329508f0
Task: land-review

### Call 1

Command:
    git log --oneline b317af915efe3d75379cf155f73c3f17c46d6beb..HEAD; git diff b317af915efe3d75379cf155f73c3f17c46d6beb...HEAD --stat; ls .sdlc/work/545-seed-notes-at-filing .sdlc/work/545-seed-notes-at-filing/build .sdlc/work/545-seed-notes-at-filing/reviews/*
Exit: 0
Output:
    .sdlc/work/545-seed-notes-at-filing/reviews/patch-1:
    behaviour.md
    code.md
    security.md
    test.md

    .sdlc/work/545-seed-notes-at-filing/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/545-seed-notes-at-filing/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/.sdlc/work/545-seed-notes-at-filing; cat decisions.md decision.md; cat build/land-1.gate.md | head -60; cat build/land-accept.md; cat runs/land-step.md runs/step.md findings.md; git -C ../../.. log -1 --format='%h %ci'
Exit: 0
Output:
    By: test

    ## F10. [important] [context] it says `close_cleanup` "is the one thing close deletes beyond the change's own folder, worktree and branch, only behind the question's yes".

    AGENTS.md:173: it says `close_cleanup` "is the one thing close deletes beyond the change's own folder, worktree and branch, only behind the question's yes". Close now also removes filed design notes in the main checkout (`_step_remove_notes

    Evidence: AGENTS.md:173
    Class: docs review, round 1
    Disposition: fixed
    By: docs

    ## F11. [important] [context] under *Output checks* it says the intent has "no line of the intent template's `<…>` prompts left in it", and line 833 says "no template prompt line" for the spec.

    docs/REFERENCE.md:832: under *Output checks* it says the intent has "no line of the intent template's `<…>` prompts left in it", and line 833 says "no template prompt line" for the spec. `_scaffold_left()` now skips lines inside a code fenc

    Evidence: docs/REFERENCE.md:832
    Class: docs review, round 1
    Disposition: fixed
    By: docs
    6209064b 2026-12-24 19:24:07 +0800

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && git status --porcelain | head; grep -nE '^(## Attempt|Verdict|Command|Build|Exit|Scope|FAILED|GATE)|passed|failed| Error' .sdlc/work/545-seed-notes-at-filing/build/land-1.gate.md
Exit: 0
Output:
     M .sdlc/work/545-seed-notes-at-filing/build/land-accept.md
     M .sdlc/work/545-seed-notes-at-filing/runs/land-step.md
     M .sdlc/work/545-seed-notes-at-filing/runs/land-times.jsonl
     M .sdlc/work/545-seed-notes-at-filing/runs/machine-use.jsonl
     M .sdlc/work/545-seed-notes-at-filing/runs/reviewer-behaviour.sessions
     M .sdlc/work/545-seed-notes-at-filing/runs/session-start.jsonl
    1:GATE: FAIL
    3:## Attempt 1
    5:Verdict: FAIL
    6:Command: ./check.sh
    7:Build: dabbc66938894767
    8:Exit: 1
    95:    1 failed, 9023 passed, 109 skipped in 706.16s (0:11:46)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/.sdlc/work/545-seed-notes-at-filing && ls -lt build | head; cat runs/land-train.md build/patch-1.md; grep -nE '^(GATE|## Attempt|Verdict|Command|Build|Scope)|passed|failed|FAILED' build/land-1.gate.md build/patch-1.gate.md
Exit: 0
Output:
    $ uv run --group dev python /tmp/545-merged-map.py <path-to-clone> <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing
    $ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py tests/test_register_lands.py tests/test_factory_seed.py -k "feature_map or modules or nothing_local or notes"
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ uv run --quiet --script scripts/sdlc.py accept 545
    ```
    build/land-1.gate.md:1:GATE: FAIL
    build/land-1.gate.md:3:## Attempt 1
    build/land-1.gate.md:5:Verdict: FAIL
    build/land-1.gate.md:6:Command: ./check.sh
    build/land-1.gate.md:7:Build: dabbc66938894767
    build/land-1.gate.md:94:    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    build/land-1.gate.md:95:    1 failed, 9023 passed, 109 skipped in 706.16s (0:11:46)
    build/patch-1.gate.md:1:GATE: PASS
    build/patch-1.gate.md:3:## Attempt 1
    build/patch-1.gate.md:5:Verdict: PASS
    build/patch-1.gate.md:6:Command: ./check.sh --round
    build/patch-1.gate.md:7:Scope: round
    build/patch-1.gate.md:10:Build: dcba7795fd249ecb
    build/patch-1.gate.md:56:    ✔ Validation passed
    build/patch-1.gate.md:98:    ✔ Validation passed

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && git diff b317af915efe3d75379cf155f73c3f17c46d6beb...HEAD -- scripts plugins/factory/scripts
Exit: 0
Output:
    +    never committed (486 R7); null otherwise."""
         out, folder = _start_out(root, ident, purpose, fable=model == FABLE)
         released = out.get("released")
         asks = released and not released["starts"] and not only_waiting(released["why"])
    @@ -2569,7 +2569,8 @@ def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) ->
         out["notes"] = None
         if purpose == "build" and not out["refusals"]:
             _reports(root)
    -        out["notes"] = _notes(root / CHANGE_NOTES, str(root.resolve() / CHANGE_NOTES))
    +        rel = run_records.CHANGE_NOTES
    +        out["notes"] = _notes(root / rel, str(root.resolve() / rel))
         return emit(out, 1 if out["refusals"] else 0)


    @@ -9592,7 +9593,8 @@ def _task_prompt(
             return _reask_prompt(root, folder, state, role, head, rel)
         # The design notes in the change's checkout (486 R4): a draft and a revision end with them,
         # never a recheck.
    ...
    </persisted-output>

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && sed -n 1,90p tests/test_adoption.py; grep -nE '^def |^    def ' tests/test_factory_seed.py | head -60
Exit: 0
Output:
    917:    def sdlc_spy(args, cwd):
    929:def test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number(
    951:def test_seed_spend_is_counted_in_the_change(tmp_path, capsys, monkeypatch) -> None:
    978:def test_open_seed_reports_head_and_removes_the_seed_folder_last(
    987:    def sdlc_spy(args, cwd):
    1006:def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
    1012:    def sdlc_spy(args, cwd):
    1016:    def stop(*a, **k):
    1037:def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
    1051:def _line(text: str, key: str) -> str | None:
    1060:    def __init__(self) -> None:
    1063:    def __call__(self, args, cwd, **kw):
    1077:def test_open_seed_writes_a_group_on_idea_fixes_and_closes(
    1096:def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    1120:def test_open_seed_refuses_a_group_member_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    1133:def _setup(marker: Path, tail: str = "") -> str:
    1140:def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    1153:    def stop(*a, **k):
    1175:    def stop_trees(*a, **k):
    1190:def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:

### Call 7

Command:
    git diff b317af915efe3d75379cf155f73c3f17c46d6beb...HEAD -- scripts
Exit: 0
Output:
     def _open_claims(home: Path) -> list[tuple[str, str]]:
    @@ -12235,6 +12430,8 @@ def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
                 reason_lines.append(f"Reason {k}: {given[k]}")
         unused = [k for k in given if k not in actions["Retire"]]
         refusals += [f"--reason {k}: no entry by that id was removed" for k in unused]
    +    refusals += [f"--notes {k}: this commit files no entry by that id"
    +                 for k in state["notes"] if k not in actions["File"]]  # fmt: skip
         if refusals:
             return 1
         parts = [f"{s} {', '.join(i)}" for s, i in actions.items() if i]
    @@ -12274,6 +12471,9 @@ def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
                 _splice_entries(tree_text, tree_head, ids), encoding="utf-8", newline="\n"
             )
             report["done"].append("worktree")
    +    report.update(remove_filed_notes(home, actions["Retire"]))
    +    if state["notes"]:
    +        report["notes"] = notes_paths(home, state["notes"])
         return 0

### Call 8

Command:
    git diff b317af915efe3d75379cf155f73c3f17c46d6beb...HEAD -- skills plugins/factory/skills plugins/factory/agents plugins/factory/prompts
Exit: 0
Output:
    -   options turned down and why, and examples, which the person was shown. They are never
    -   committed, and you read them only when the prompt names them.
    +   When the prompt points to design notes, read them next, as they stand now: the decisions and
    +   why, the options turned down and why, and examples, written by a supervisor and shown to the
    +   person. The line under each heading says whose word that part is: a discussion with the person,
    +   or the supervisor's own reading, a proposal to weigh and never the person's decision. They are
    +   never committed, and you read them only when the prompt names them.
     2. `.sdlc/work/NNN-slug/spec.md`: the scaffold. Its section headings and their `<...>` prompts are
        the shape you return, in this repo's own template.
     3. The repo's policy doc (`docs.policy` in `.sdlc/config.toml`, else `CLAUDE.md`, or `AGENTS.md`
    diff --git a/plugins/factory/prompts/spec.md b/plugins/factory/prompts/spec.md
    index 1b5280da8..cf8e36bf9 100644
    --- a/plugins/factory/prompts/spec.md
    +++ b/plugins/factory/prompts/spec.md
    @@ -35,4 +35,4 @@ This run is autopilot's, while the person is away: no one reads it before it lan

     ## notes

    ...
    </persisted-output>

### Call 9

Command:
    sed -n 1325,1460p tests/test_bugs.py; cat tests/intents.py | head -60; grep -n 'def test_close_removes_the_notes' -A60 tests/test_register_lands.py | head -60; sed -n 1,80p templates/intent.md
Exit: 0
Output:
    - **Downstream:** <who or what reads what this changes. Something with users is a different risk
      from something with none>
    - **Contracts:** <any invariant in the repo's policy doc this comes near, or "none">

    ## Constraints

    <Non-negotiables: what must not break, what must stay true. Only list what actually binds here.>

    ## Open questions

    <Things you don't know yet. It's fine to commit an intent with open questions — that's the point of
    Stage 1. Resolve them in the spec or the plan, then close them here in this form:
    `- ~~The question?~~ Resolved: what you decided`. The strikethrough is what /sdlc:status counts, so
    a question closed in prose alone still reads as open.>

    ## Approach

    <**Tier 1 only** — delete this section for Tier 2, where spec.md and plan.md cover it. A few
    sentences on the shape of the fix and which files change. If this section starts wanting
    subsections, it's a Tier 2.>

### Call 10

Command:
    grep -nE -A8 '^def (_idea|_bug|_repo|_inbox|_tree)\b' tests/test_bugs.py | head -60; grep -nE '_idea|_bug\b|def _repo|def _inbox' tests/test_bugs.py | grep -E 'def|import|=' | head; grep -n 'drop' skills/drop/SKILL.md | head -30
Exit: 0
Output:
    81:def _inbox(root: Path, *entries: str) -> None:
    152:        _bug("2026-10-02-1", "Close leaves the worktree", extra="Paths: scripts/a.py, docs/\n"),
    163:def test_check_reports_each_malformed_bug(tmp_path: Path) -> None:
    166:        _bug("2026-10-02-1", "No severity", severity=None),
    167:        _bug("2026-10-02-2", "Odd severity", severity="urgent"),
    168:        _bug("2026-10-02-3", "Blamed on nothing", extra="Introduced by: 099-gone\n"),
    195:    _inbox(root, _bug("2026-10-02-1", "Drafts", extra="Introduced by: 001-keep-drafts\n"))
    210:        _bug("2026-10-02-1", "Drafts", extra="Paths: src/drafts.py\n"),
    2:name: drop
    4:argument-hint: "[NNN — the change; default: the worktree this session is in] [why it's dropped]"
    10:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drop *)'
    32:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drop <NNN> --check ; \
    39:is in. `drop --check` names the stage the
    44:that never merged, which `drop --check` then names as `pull_request`; and uncommitted work outside the change's folder is the human's to
    45:commit or discard first. `close --check` refuses that the change isn't shipped or dropped until
    53:If the human gave one, use it. Otherwise ask one question: why is it being dropped? Draft the
    77:When `drop --check` gives `pull_request`, put `withdraw <pull_request> if it is still open, ` before
    102:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drop <NNN>
    106:   the register still holds, stamps `stage: dropped` and `dropped_at:`, and commits the folder. Exit
    123:   - Exit 1: a step refused. Report `done` and `skipped` exactly as printed. The drop is already

### Call 11

Command:
    mkdir -p /tmp/bc545r2 && cat > /tmp/bc545r2/e2e.py <<'EOF'
    import json, os, re, subprocess, sys, shutil
    from pathlib import Path
    CLONE = Path(sys.argv[1]).resolve()
    SDLC = CLONE / "scripts" / "sdlc.py"
    sys.path.insert(0, str(CLONE / "tests"))
    import intents
    base = Path(__file__).parent / "run"
    shutil.rmtree(base, ignore_errors=True)
    root = base / "host"
    (root / ".sdlc" / "work").mkdir(parents=True)
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV" and not k.startswith("SDLC_")}
    env |= {f"GIT_{a}_{b}": "t@t" for a in ("AUTHOR", "COMMITTER") for b in ("NAME", "EMAIL")}
    def git(*a, cwd=root):
        return subprocess.run(["git", "-C", str(cwd), *a], capture_output=True, text=True, env=env).stdout.strip()
    def sd(*a, cwd=root):
        p = subprocess.run(["uv", "run", "--quiet", "--script", str(SDLC), *a], cwd=cwd, capture_output=True, text=True, env=env)
        try: out = json.loads(p.stdout)
        except ValueError: out = p.stdout.strip()[-800:]
        print(f"--- sdlc {' '.join(a)} (in {Path(cwd).name}) -> {p.returncode}", p.stderr.strip()[-500:])
        return out
    def show(out, *keys):
        print(json.dumps({k: out[k] for k in keys if k in out} if isinstance(out, dict) else out))
    reg = root / ".sdlc" / "work" / "inbox.md"
    entries = []
    def entry(i, kind, title, extra=""):
        entries.append(f"## [2026-12-01-{i}] [{kind}] {title}\n\nWhat it is for.\n\n{extra}")
    def save(): reg.write_text("# Inbox\n\n" + "".join(entries), encoding="utf-8")
    def status(): print("git status:", repr(git("status", "--porcelain", "--untracked-files=all")))
    (root / ".gitignore").write_text(".claude/worktrees/\n")
    save(); git("init", "-q", "-b", "main"); git("add", "-A"); git("commit", "-qm", "init")
    cfg = sd("config"); print("work.notes:", cfg["work"]["notes"], "exists:", Path(cfg["work"]["notes"]).exists())
    ids = [f"2026-12-01-{i}" for i in (1, 2, 3, 4)]
    entry(1, "idea", "Landed one"); entry(2, "bug", "Landed bug", "Severity: low\n\n"); entry(3, "idea", "Dropped one"); entry(4, "idea", "Retired one"); save()
    out = sd("inbox-commit", *sum((["--notes", i] for i in ids), [])); show(out, "commit", "notes", "refusals")
    for n in out["notes"]:
        Path(n["path"]).write_text(f"# {n['id']}\n\n> From a discussion.\n\nWhy {n['id']}.\n")
    status()
    show(sd("inbox-commit", "--notes", "2026-12-01-9"), "refusals")
    def filed(): print("filed:", sorted(p.name for p in (root / ".sdlc/reports/notes").glob("*")))
    filed()
    def open_change(slug, extra):
        made = sd("new", slug, "--tier", "1", "--worktree")
        tree = next((root / ".claude/worktrees").glob(f"*-{slug}"))
        intent = tree / ".sdlc/work" / tree.name / "intent.md"
        t = intents.written(intent.read_text()).replace("impact:\n", "impact: none\n", 1)
        for key, val in extra.items():
            if re.search(rf"^{key}:.*$", t, re.M): t = re.sub(rf"^{key}:.*$", f"{key}: {val}", t, count=1, flags=re.M)
            else: t = t.replace("---\n", f"---\n{key}: {val}\n", 1)
        intent.write_text(t)
        return tree, intent
    tree, intent = open_change("landed", {"idea": "2026-12-01-1", "fixes": "[2026-12-01-2]"})
    num = tree.name.split("-")[0]
    (tree / ".sdlc/reports").mkdir(parents=True, exist_ok=True)
    (tree / ".sdlc/reports/notes.md").write_text("Already here.\n")
    show(sd("take-notes", num, cwd=tree), "notes", "path", "refusals", "notes_removed")
    body = (tree / ".sdlc/reports/notes.md").read_text(); print(body); filed()
    show(sd("take-notes", num, cwd=tree), "notes", "path", "refusals"); print("rerun unchanged:", body == (tree / ".sdlc/reports/notes.md").read_text())
    print("tree status:", git("status", "--porcelain", "--untracked-files=all", cwd=tree))
    tree2, intent2 = open_change("dropme", {"idea": "2026-12-01-3"})
    num2 = tree2.name.split("-")[0]
    show(sd("take-notes", num2, cwd=tree2), "notes", "refusals"); filed()
    intent2.write_text(intent2.read_text() + "\n## Dropped\n\nNot needed.\n")
    show(sd("drop", num2, "--check", cwd=tree2), "notes", "refusals"); filed()
    show(sd("drop", num2, cwd=tree2), "notes", "refusals"); filed()
    print("returned:", (root / ".sdlc/reports/notes/2026-12-01-3.md").read_text())
    show(sd("close", num2), "done", "notes_removed", "refusals"); filed()
    entries.pop(); save()
    show(sd("inbox-commit", "--reason", "2026-12-01-4=declined"), "commit", "notes_removed", "refusals"); filed()
    # a landed change that never took its notes (autopilot's case)
    (root / ".sdlc/reports/notes/2026-12-01-1.md").write_text("left behind\n")
    (tree / "landed.txt").write_text("x\n")
    show(sd("ship", num, "--add", "landed.txt", cwd=tree), "refusals")
    git("commit", "-qm", "ship", cwd=tree)
    held = tree / ".sdlc/work" / tree.name / "entries.md"
    print("entries.md:", held.exists())
    show(sd("close", num), "done", "notes_removed", "notes_failed", "register", "refusals"); filed(); status()
    print("register now:", reg.read_text())
    EOF
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && uv run --no-project python /tmp/bc545r2/e2e.py "$PWD"
Exit: 0
Output:
    entries.md: False
    --- sdlc close 001 (in host) -> 1
    {"done": [], "register": {"file": [], "retire": ["2026-12-01-1", "2026-12-01-2"], "gone": []}, "refusals": ["main has moved past 001-landed's base, so it can't fast-forward; rebase 001-landed onto main in its worktree and ship again"]}
    filed: ['2026-12-01-1.md', '2026-12-01-3.md']
    git status: ''
    register now: # Inbox

    ## [2026-12-01-1] [idea] Landed one

    What it is for.

    ## [2026-12-01-2] [bug] Landed bug

    What it is for.

    Severity: low

    ## [2026-12-01-3] [idea] Dropped one

    What it is for.

### Call 12

Command:
    sed -i '' 's/^show(sd("close", num), "done", "notes_removed", "notes_failed", "register", "refusals"); filed(); status()$/git("rebase", "-q", "main", cwd=tree)\nshow(sd("close", num), "done", "notes_removed", "notes_failed", "register", "refusals"); filed(); status()/' /tmp/bc545r2/e2e.py && uv run --no-project python /tmp/bc545r2/e2e.py "$PWD"
Exit: 0
Output:
    entries.md: False
    --- sdlc close 001 (in host) -> 1
    {"done": [], "refusals": ["'001' matches no worktree(s)"]}
    filed: ['2026-12-01-1.md', '2026-12-01-3.md']
    git status: ''
    register now: # Inbox

    ## [2026-12-01-1] [idea] Landed one

    What it is for.

    ## [2026-12-01-2] [bug] Landed bug

    What it is for.

    Severity: low

    ## [2026-12-01-3] [idea] Dropped one

    What it is for.

### Call 13

Command:
    cd /tmp/bc545r2/run/host && git worktree list; git -C .claude/worktrees/001-landed status | head -20; git log --oneline --all --graph | head
Exit: 0
Output:
    Changes to be committed:
      (use "git restore --staged <file>..." to unstage)
    	new file:   .sdlc/work/001-landed/intent.md
    	new file:   landed.txt

    Unmerged paths:
      (use "git restore --staged <file>..." to unstage)
      (use "git add <file>..." to mark resolution)
    	both added:      .sdlc/last-id

    * c627d7e ship
    | * 0df84d0 Retire 2026-12-01-4
    | * e54f512 Drop 002-dropme
    |/|
    | * 7bb9ae8 Record why 002-dropme was dropped
    |/
    * c63c0c0 File 2026-12-01-1, 2026-12-01-2, 2026-12-01-3, 2026-12-01-4
    * bad4e24 init
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing

### Call 14

Command:
    cd /tmp/bc545r2/run/host/.claude/worktrees/001-landed && printf '002\n' > .sdlc/last-id && git add .sdlc/last-id && GIT_EDITOR=true git -c user.name=t -c user.email=t@t rebase --continue
Exit: 0
Output:
    [detached HEAD e8e0ae4] ship
     Author: t@t <t@t>
     2 files changed, 52 insertions(+)
     create mode 100644 .sdlc/work/001-landed/intent.md
     create mode 100644 landed.txt
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing

### Call 15

Command:
    cd /tmp/bc545r2/run/host && env -u VIRTUAL_ENV GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t uv run --quiet --script <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/scripts/sdlc.py close 001; ls -A .sdlc/reports/notes; git status --porcelain --untracked-files=all; cat .sdlc/work/inbox.md
Exit: 0
Output:
          "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
          "Sdlc-Lead: lead=0 ready_wait=0 source=git",
          "Sdlc-Runtime: plugin=2.2.0",
          "Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd"
        ]
      },
      "fixes": [
        "Sdlc-Fixes: 2026-12-01-2 severity=low reported=2026-12-01 introduced_by=unknown paths=unknown"
      ],
      "notes_removed": [
        "2026-12-01-1"
      ]
    }
    2026-12-01-3.md
    # Inbox

    ## [2026-12-01-3] [idea] Dropped one

    What it is for.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing

### Call 16

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_seed.py tests/test_feature_map.py tests/test_register_lands.py::test_close_removes_the_notes_of_what_it_retires tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap tests/test_board.py::test_filed_notes_are_no_seed_card tests/test_skills.py::test_every_wait_names_its_preview 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ....                                                                     [100%]
    148 passed in 142.41s (0:02:22)

### Call 17

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_seed.py tests/test_feature_map.py tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap -k "notes or feature_map or agents_md or fenced"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................................                              [100%]
    43 passed in 32.63s

### Call 18

Command:
    cat > /tmp/bc545r2/seed.sh <<'EOF'
    clone="$1"; host=/tmp/bc545r2/run/host
    printf '# 2026-12-01-3\n\n> From a discussion.\n\nSeed three.\n' > "$host/.sdlc/reports/notes/2026-12-01-3.md"
    cd "$host" || exit 1
    f() { env -u VIRTUAL_ENV uv run --quiet --script "$clone/plugins/factory/scripts/factory.py" "$@"; echo " -> exit $?"; }
    f seed 2026-12-01-3
    echo "--- folder"; ls -A .sdlc/reports/seeds/*; cat .sdlc/reports/seeds/*/notes.md
    echo "--- added, then seed again"; echo "Added since." >> .sdlc/reports/seeds/2026-12-01-3/notes.md
    f seed 2026-12-01-3 >/dev/null; cat .sdlc/reports/seeds/2026-12-01-3/notes.md
    f seed 2026-12-01-3 --discard
    echo "--- filed"; ls -A .sdlc/reports/notes; git status --porcelain --untracked-files=all
    EOF
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && bash /tmp/bc545r2/seed.sh "$PWD"
Exit: 0
Output:
    > From a discussion.

    Seed three.
    --- added, then seed again
    # 2026-12-01-3

    > From a discussion.

    Seed three.
    Added since.
    {
      "seed": "2026-12-01-3",
      "folder": ".sdlc/reports/seeds/2026-12-01-3",
      "refusals": [],
      "discarded": true
    }
     -> exit 0
    --- filed
    2026-12-01-3.md

### Call 19

Command:
    git diff b317af915efe3d75379cf155f73c3f17c46d6beb...HEAD -- docs AGENTS.md plugins/factory/README.md
Exit: 0
Output:
     landing, needs the `sdlc` of its own version beside it and runs no command without it; and no
     other core file names a record (`tests/test_modules.py`). Of the factory's, `sdlc` reads only
    -these, and writes only the three files the hand gate writes for the factory to read:
    +these, and writes only the three files the hand gate writes for the factory to read, and the design
    +notes both keep:

     - **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
       `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
    @@ -1808,6 +1811,11 @@ these, and writes only the three files the hand gate writes for the factory to r
       `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`).
     - **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards
       (`seed_drafts()`).
    +- **The design notes**, at `run_records.py`'s two paths. The ones kept when a seed is filed,
    +  `.sdlc/reports/notes/<id>.md` in the main checkout, are core's: the factory's `seed` reads them
    +  and its `open-seed` removes them. A change's, `.sdlc/reports/notes.md` in its worktree, are
    +  written by `open-seed` or by core's `take-notes`, read by the spec-writer, and put back by core's
    +  `drop` for each seed the register still holds.
     - **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
       ship's UI review (`_ui_at()`, `_current_shots()`).
     - **Its skill folders' names and `factory.py`'s `@command` names**, as text, for the

### Call 20

Command:
    cd /tmp/bc545r2 && python3 - <<'EOF'
    p = "e2e.py"
    s = open(p).read()
    s = s.replace('git("rebase", "-q", "main", cwd=tree)\n', 'git("rebase", "-q", "main", cwd=tree)\n(tree / ".sdlc/last-id").write_text("002\\n"); git("add", ".sdlc/last-id", cwd=tree)\nenv["GIT_EDITOR"] = "true"; git("rebase", "--continue", cwd=tree)\n')
    open(p, "w").write(s)
    EOF
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing

### Call 21

Command:
    uv run --no-project python /tmp/bc545r2/e2e.py "$PWD"
Exit: 0
Output:
    Why 2026-12-01-3.

    --- sdlc close 002 (in host) -> 0
    {"done": ["verify", "measure", "record", "remove worktree", "delete branch"], "refusals": []}
    filed: ['2026-12-01-3.md', '2026-12-01-4.md']
    --- sdlc inbox-commit --reason 2026-12-01-4=declined (in host) -> 0
    {"commit": "Retire 2026-12-01-4", "notes_removed": ["2026-12-01-4"], "refusals": []}
    filed: ['2026-12-01-3.md']
    --- sdlc ship 001 --add landed.txt (in 001-landed) -> 0
    "\u25a0 shipped 001-landed  (stage: shipped, 2026-12-24): commit .sdlc/work/001-landed/ with the change\n  close retires seed '2026-12-01-1' from .sdlc/work/inbox.md\n  close retires bug 2026-12-01-2 from .sdlc/work/inbox.md\n  staged .sdlc
    entries.md: False
    --- sdlc close 001 (in host) -> 0
    {"done": ["merge", "verify", "measure", "remove folder", "remove worktree", "delete branch"], "notes_removed": ["2026-12-01-1"], "register": {"file": [], "retire": ["2026-12-01-1", "2026-12-01-2"], "gone": []}, "refusals": []}
    filed: ['2026-12-01-3.md']
    git status: ''
    register now: # Inbox

    ## [2026-12-01-3] [idea] Dropped one

    What it is for.

### Call 22

Command:
    bash /tmp/bc545r2/seed.sh "$PWD"
Exit: 0
Output:
    > From a discussion.

    Seed three.
    --- added, then seed again
    # 2026-12-01-3

    > From a discussion.

    Seed three.
    Added since.
    {
      "seed": "2026-12-01-3",
      "folder": ".sdlc/reports/seeds/2026-12-01-3",
      "refusals": [],
      "discarded": true
    }
     -> exit 0
    --- filed
    2026-12-01-3.md

