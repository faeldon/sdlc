# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e35d55e1-abe2-4ae5-85b1-3460a0d9571b
Task: review

### Call 1

Command:
    ls .sdlc/work/545-seed-notes-at-filing .sdlc/work/545-seed-notes-at-filing/build .sdlc/work/545-seed-notes-at-filing/reviews 2>/dev/null; git status --short | head; git log --oneline -5
Exit: 0
Output:
    .sdlc/work/545-seed-notes-at-filing/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M AGENTS.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/spec-writer.md
     M plugins/factory/prompts/spec.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/seed.md
    eef6f3ad File 2026-12-23-17
    8dade6a3 Close 540-fenced-prompts-arent-a-scaffold
    f714598b A written spec whose fenced example holds prompt lines reads as written
    de565e71 Close 538-train-print-reads-untracked-files
    1c829fc8 A train retries a refused change once a file in its uncommitted folder is fixed

### Call 2

Command:
    ls .sdlc/work/545-seed-notes-at-filing/runs; git diff --stat; git status --short
Exit: 0
Output:
     M scripts/sdlc.py
     M skills/bug/SKILL.md
     M skills/drop/SKILL.md
     M skills/idea/SKILL.md
     M skills/intent/SKILL.md
     M skills/intent/batch.md
     M skills/spec/SKILL.md
     M tests/prompts/spec-notes.txt
     M tests/test_adoption.py
     M tests/test_board.py
     M tests/test_bugs.py
     M tests/test_config_resolution.py
     M tests/test_factory_seed.py
     M tests/test_output_checks.py
     M tests/test_prompts.py
     M tests/test_pull_request.py
     M tests/test_register_lands.py
     M tests/test_skills.py
     M tests/test_stage_lifecycle.py
    ?? .sdlc/work/545-seed-notes-at-filing/

### Call 3

Command:
    git diff scripts/sdlc.py scripts/run_records.py scripts/closing.py
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 4

Command:
    git diff plugins/factory/scripts/factory.py skills/
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 5

Command:
    git diff scripts/sdlc.py scripts/run_records.py scripts/closing.py
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 6

Command:
    grep -nE 'take.notes|take_notes|FILED_NOTES|--notes|notes_removed|work\.notes|"notes"' scripts/sdlc.py scripts/closing.py scripts/run_records.py; grep -n 'def \(init\|make\|repo\)\|def test_take_notes_moves\|def test_inbox_commit_names' -A12 tests/test_bugs.py | head -80
Exit: 0
Output:
    1357-    code, out = _commit_notes(checkout, capsys, TWO, THREE, ids=ids)
    1358-    assert code == 0 and out["commit"] == f"File {TWO}, {THREE}", out
    1359-    assert [(n["id"], n["why"]) for n in out["notes"]] == [(TWO, None), (THREE, None)]
    1360-    for note in out["notes"]:
    1361-        path = Path(note["path"])
    1362-        assert path.is_absolute()
    --
    1502:def test_take_notes_moves_a_changes_filed_notes(
    1503-    tmp_path: Path, capsys, monkeypatch, case: str
    1504-) -> None:
    1505-    """R6: the notes of the seeds on the change's `idea:` and `fixes:` lines, joined, become the
    1506-    change's, and the filed files go; notes already there stay first, a rerun changes nothing, and
    1507-    with none filed nothing is written."""
    1508-    root = _repo(tmp_path, _idea(ONE, "One"), _bug(TWO, "Two"), _idea(THREE, "Three"))
    1509-    group = case in ("group", "stopped")
    1510-    tree, _ = _opened(root, f"[{ONE}, {TWO}]" if group else ONE, f"[{TWO}]" if group else "")
    1511-    one, two = "# One\r\n\nBytes kept.", "# Two\n\nWhy two.\n"
    1512-    other = _notes(root, THREE)
    1513-    if case != "none":
    1514-        _notes(root, ONE).write_bytes(one.encode("utf-8"))

### Call 7

Command:
    sed -n 1300,1356p tests/test_bugs.py; grep -n -B2 -A22 '^def _\(repo\|idea\|bug\|tree\|tree_inbox\|commit_notes\|opened\|notes\)(' tests/test_bugs.py; sed -n 11773,11935p scripts/sdlc.py
Exit: 0
Output:
            return []
        held = {e["id"] for e in inbox_entries(home)}
        return [i for i in seeds_named(intent) if i in held]


    def return_notes(home: Path, tree: Path, ids: list[str]) -> str | None:
        """Put a change's notes, whole, back at the filed path of each seed `ids` names, after any
        there, for `drop`: later edits may have mixed a group's parts, so none is taken out. Why it
        couldn't, or None; joining again changes no text, so a rerun finishes one that stopped."""
        text = read_notes(tree / run_records.CHANGE_NOTES)
        try:
            for ident in ids:
                path = filed_notes(home, ident)
                if why := notes_unignored(home, run_records.FILED_NOTES / path.name):
                    return why
                had = read_notes(path)
                joined = run_records.joined_notes([had, text])
                if joined != had:
                    write_notes(path, joined)
        except OSError as e:

### Call 8

Command:
    mkdir /tmp/bh545-r1 && uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py drop --help; uv run --quiet --script scripts/sdlc.py inbox-commit --help; uv run --quiet --script plugins/factory/scripts/factory.py seed --help
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 9

Command:
    mkdir /tmp/bh545-r1 && uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py drop --help; uv run --quiet --script scripts/sdlc.py inbox-commit --help; uv run --quiet --script plugins/factory/scripts/factory.py seed --help
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.8s, so the command didn't run

## Run 2

Session: e35d55e1-abe2-4ae5-85b1-3460a0d9571b
Task: mend
Replaced: 6f4bee33fad3beaf

### Call 1

Command:
    mkdir /tmp/bh545-r1 && uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py drop --help; uv run --quiet --script scripts/sdlc.py inbox-commit --help; uv run --quiet --script plugins/factory/scripts/factory.py seed --help
Exit: 0
Output:
    positional arguments:
      ids                from a change's worktree, the entries to file on the base
                         branch

    options:
      -h, --help         show this help message and exit
      --reason REASON    <id>=<word>, for each entry removed
      --triaged TRIAGED  <N>=<verdict>[:<ref>], for each issue triage closes:
                         resolved|wontfix|not-a-bug|duplicate
      --why WHY          <N>=<one line>, the reason a verdict gives
      --notes ID         an entry this commit files that has design notes: report
                         where to write them
    usage: factory.py seed [-h] [--discard] id [id ...]

    positional arguments:
      id          the register ids, YYYY-MM-DD-N, the first the group's lead

    options:
      -h, --help  show this help message and exit
      --discard   remove the lead's draft folder, and nothing else

### Call 2

Command:
    cat > /tmp/bh545-r1/e2e.sh <<'EOF'
    set -u
    W=$1
    R=/tmp/bh545-r1/repo
    S() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; echo "[exit $?]"; }
    F() { uv run --quiet --script "$W/plugins/factory/scripts/factory.py" "$@"; echo "[exit $?]"; }
    A=2026-12-24-1; B=2026-12-24-2
    mkdir -p $R/.sdlc/work && cd $R && git init -q -b main . && git config user.email t@example.com && git config user.name t
    printf '.claude/worktrees/\n' > .gitignore
    printf '# Inbox\n\n' > .sdlc/work/inbox.md
    git add -A && git commit -qm init
    echo "== config"; S config | grep -n '"notes"'; ls -a .sdlc
    printf '## [%s] [idea] Reopen drafts\n\nReopen a sent draft.\n\n## [%s] [idea] Draft history\n\nList old drafts.\n\n' $A $B >> .sdlc/work/inbox.md
    echo "== inbox-commit --notes"; S inbox-commit --notes $A --notes $B
    printf '# %s Reopen drafts\n\n> From a discussion with the person on 2026-12-24.\n\nShared why.\n' $A > .sdlc/reports/notes/$A.md
    printf '# %s Draft history\n\n> From a discussion with the person on 2026-12-24.\n\nOther why.\n' $B > .sdlc/reports/notes/$B.md
    echo "status:"; git status --porcelain --untracked-files=all
    echo "== seed"; F seed $A $B; cat .sdlc/reports/seeds/$A/notes.md; ls .sdlc/reports/notes
    echo "== discard"; F seed --discard $A $B; ls .sdlc/reports/notes; git status --porcelain --untracked-files=all
    echo "== new"; S new reopen-drafts --tier 1 --worktree
    T=$R/.claude/worktrees/001-reopen-drafts
    I=$T/.sdlc/work/001-reopen-drafts/intent.md
    sed -i '' "s/^idea:.*/idea: [$A, $B]/" $I
    echo "== take-notes"; S take-notes 001; cat $T/.sdlc/reports/notes.md; ls .sdlc/reports/notes; git -C $T status --porcelain --untracked-files=all
    cp $T/.sdlc/reports/notes.md /tmp/bh545-r1/before
    echo "== take-notes rerun"; S take-notes 001; cmp /tmp/bh545-r1/before $T/.sdlc/reports/notes.md && echo same
    echo "== drop --check"; S drop --check 001; ls .sdlc/reports/notes
    echo "== drop"; S drop 001; ls .sdlc/reports/notes; cat .sdlc/reports/notes/$B.md
    echo "== close dropped"; S close 001; ls .sdlc/reports/notes
    echo "== retire"; python3 - <<PY
    import re
    p='.sdlc/work/inbox.md'; s=open(p).read(); a=s.index('## [$A]'); b=s.index('## [$B]'); open(p,'w').write(s[:a]+s[b:])
    PY
    S inbox-commit --reason $A=declined; ls .sdlc/reports/notes; git status --porcelain --untracked-files=all; git log --oneline
    EOF
    bash /tmp/bh545-r1/e2e.sh "$PWD"
Exit: 0
Output:
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/bh545-r1/repo/.claude/worktrees/001-reopen-drafts",
      "branch": "001-reopen-drafts",
      "kind": "plan"
    }
    [exit 1]
    == retire
    {
      "commit": null,
      "entries": [],
      "refusals": [
        "2026-12-24-1 is being built by 001-reopen-drafts: its change removes it at ship, or /sdlc:drop says why not"
      ],
      "done": []
    }
    [exit 1]
     M .sdlc/work/inbox.md
    a9e823c File 2026-12-24-1, 2026-12-24-2
    42568f2 init

### Call 3

Command:
    cat > /tmp/bh545-r1/e2e2.sh <<'EOF'
    set -u
    W=$1
    R=/tmp/bh545-r1/repo
    S() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; echo "[exit $?]"; }
    F() { uv run --quiet --script "$W/plugins/factory/scripts/factory.py" "$@"; echo "[exit $?]"; }
    A=2026-12-24-1; B=2026-12-24-2
    cd $R
    T=$R/.claude/worktrees/001-reopen-drafts
    I=$T/.sdlc/work/001-reopen-drafts/intent.md
    git checkout -q .sdlc/work/inbox.md
    echo "== discard keeps filed"; F seed --discard $A; ls -a .sdlc/reports/seeds
    printf '\n## Dropped\n\nNot wanted now.\n' >> $I
    echo "== drop"; S drop 001; for f in .sdlc/reports/notes/*.md; do echo "-- $f"; cat $f; done
    echo "== drop rerun"; cp .sdlc/reports/notes/$A.md /tmp/bh545-r1/a1; S drop 001; cmp /tmp/bh545-r1/a1 .sdlc/reports/notes/$A.md && echo same
    echo "== close dropped"; S close 001; ls .sdlc/reports/notes
    echo "== retire"; python3 - <<PY
    p='.sdlc/work/inbox.md'; s=open(p).read(); a=s.index('## [$A]'); b=s.index('## [$B]'); open(p,'w').write(s[:a]+s[b:])
    PY
    S inbox-commit --reason $A=declined; ls .sdlc/reports/notes; git status --porcelain --untracked-files=all
    echo "== land a change that takes B, notes left filed"
    S new draft-history --tier 1 --worktree
    T=$R/.claude/worktrees/002-draft-history
    D=$T/.sdlc/work/002-draft-history
    python3 - $D/intent.md $B <<'PY'
    import re,sys
    p,b=sys.argv[1:]
    s=open(p).read()
    s=re.sub(r'(?m)^idea:.*', f'idea: {b}', s)
    s=re.sub(r'(?m)^origin:.*', 'origin: self', s)
    head=s[:s.index('\n## ')]
    open(p,'w').write(head+'\n## Problem\n\nOld drafts are hidden.\n\n## Outcome\n\nThey are listed.\n\n## Approach\n\nAdd a list.\n')
    PY
    echo x > $T/history.txt
    git -C $T add -A && git -C $T commit -qm work
    echo "== ship"; S ship 002
    git -C $T add -A; git -C $T commit -qm ship; git -C $T status --porcelain
    ls .sdlc/reports/notes
    echo "== close"; S close 002; ls .sdlc/reports/notes; git status --porcelain --untracked-files=all; git log --oneline; git log --all --name-only --format= | grep -c reports
    EOF
    bash /tmp/bh545-r1/e2e2.sh "$PWD"
Exit: 1
Output:
        "location": null,
        "kept_because": "archive.target is none"
      },
      "refusals": [
        "002-draft-history isn't shipped: /private/tmp/bh545-r1/repo/.claude/worktrees/002-draft-history/.sdlc/work/002-draft-history/intent.md with stage: shipped is missing. Run /sdlc:ship first, or /sdlc:drop to drop it."
      ],
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/bh545-r1/repo/.claude/worktrees/002-draft-history",
      "branch": "002-draft-history",
      "kind": "plan"
    }
    [exit 1]
    2026-12-24-2.md
    b3fec6a Retire 2026-12-24-1
    465cc5e Drop 001-reopen-drafts
    fb03482 Record why 001-reopen-drafts was dropped
    a9e823c File 2026-12-24-1, 2026-12-24-2
    42568f2 init
    0

### Call 4

Command:
    cat > /tmp/bh545-r1/e2e3.sh <<'EOF'
    set -u
    W=$1
    R=/tmp/bh545-r1/repo
    S() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; echo "[exit $?]"; }
    B=2026-12-24-2
    cd $R
    T=$R/.claude/worktrees/002-draft-history
    python3 - $T/.sdlc/work/002-draft-history/intent.md <<'PY'
    import sys
    p=sys.argv[1]; s=open(p).read()
    s=s.replace('\n---\n','\norigin: self\n---\n',1)
    open(p,'w').write(s)
    PY
    git -C $T commit -qam origin
    echo "== ship"; S ship 002
    git -C $T add -A; git -C $T commit -qm ship
    ls .sdlc/reports/notes
    echo "== close"; S close 002; ls -a .sdlc/reports/notes; git status --porcelain --untracked-files=all; git log --oneline | head -4; grep -c "$B" .sdlc/work/inbox.md; git log --all --name-only --format= | grep -c reports
    EOF
    bash /tmp/bh545-r1/e2e3.sh "$PWD"
Exit: 1
Output:
      },
      "refusals": [
        "002-draft-history isn't shipped: /private/tmp/bh545-r1/repo/.claude/worktrees/002-draft-history/.sdlc/work/002-draft-history/intent.md with stage: shipped is missing. Run /sdlc:ship first, or /sdlc:drop to drop it."
      ],
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/bh545-r1/repo/.claude/worktrees/002-draft-history",
      "branch": "002-draft-history",
      "kind": "plan"
    }
    [exit 1]
    .
    ..
    2026-12-24-2.md
    b3fec6a Retire 2026-12-24-1
    465cc5e Drop 001-reopen-drafts
    fb03482 Record why 001-reopen-drafts was dropped
    a9e823c File 2026-12-24-1, 2026-12-24-2
    1
    0

### Call 5

Command:
    git diff plugins/factory/scripts/factory.py scripts/closing.py; grep -n 'def cmd_open_seed' -A3 plugins/factory/scripts/factory.py; grep -n 'def test_open_seed_removes_the_filed_notes' -B5 -A40 tests/test_factory_seed.py
Exit: 0
Output:
    2389-        with monkeypatch.context() as m:
    2390-            m.setattr(factory, "remove_filed_notes", stop)
    2391-            with pytest.raises(KeyboardInterrupt):
    2392-                factory.cmd_open_seed(root, IDEA)
    2393-        assert filed.is_file()
    2394-    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    2395-    assert code == 0 and out["refusals"] == [], out
    2396-    tree, _ = _change_of(root, out["change"])
    2397-    if case == "no-notes":
    2398-        assert filed.is_file() and not (tree / CHANGE_NOTES).exists()
    2399-    else:
    2400-        assert not filed.exists()
    2401-        assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES + "\nSaid since.\n"
    2402-    assert other.is_file() and not folder.exists()
    2403-
    2404-
    2405-NOTES_RE = re.compile(
    2406-    r"CHANGE_NOTES|SEED_NOTES|FILED_NOTES|reports/notes|notes_part|notes_refusal|filed_notes"
    2407-    r"|joined_notes|(?i:design notes)"
    2408-)

### Call 6

Command:
    cat > /tmp/bh545-r1/e2e4.sh <<'EOF'
    set -u
    W=$1
    R=/tmp/bh545-r1/repo
    S() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; echo "[exit $?]"; }
    B=2026-12-24-2
    cd $R
    T=$R/.claude/worktrees/002-draft-history
    python3 - $T/.sdlc/work/002-draft-history/intent.md <<'PY'
    import sys,re
    p=sys.argv[1]; s=open(p).read()
    s=re.sub(r'(?m)^impact:.*','impact: patch',s) if re.search(r'(?m)^impact:',s) else s.replace('\n---\n','\nimpact: patch\n---\n',1)
    open(p,'w').write(s)
    PY
    git -C $T commit -qam impact
    echo "== ship"; S ship 002
    git -C $T add -A; git -C $T commit -qm ship
    ls .sdlc/reports/notes
    echo "== close"; S close 002; ls -a .sdlc/reports/notes; git status --porcelain --untracked-files=all; git log --oneline | head -4; grep -c "$B" .sdlc/work/inbox.md; git log --all --name-only --format= | grep -c reports
    EOF
    bash /tmp/bh545-r1/e2e4.sh "$PWD"
Exit: 1
Output:
          "Sdlc-Rework: final=1",
          "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
          "Sdlc-Lead: lead=1 ready_wait=0 source=git",
          "Sdlc-Runtime: plugin=2.1.0",
          "Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd"
        ]
      },
      "notes_removed": [
        "2026-12-24-2"
      ]
    }
    [exit 0]
    .
    ..
    16c11aa Close 002-draft-history
    557f094 ship
    4268dd3 impact
    7be85fc origin
    0
    0

### Call 7

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes" "tests/test_factory_seed.py::test_seed_starts_from_the_filed_notes" "tests/test_factory_seed.py::test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones" "tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap"
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed in 15.06s

### Call 8

Command:
    git diff skills/ docs/ AGENTS.md plugins/factory/README.md
Exit: 0
Output:
     enters the host's issue records (`upstream_send()`). And `/sdlc:review-pr`'s workspace in the git
     common dir (`REVIEW_DIR`): the pull request as read and the review drafted of it, which sends
     nothing and dirties no checkout. And the factory's seed path,
    -`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, the supervisor's
    -design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
    -them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
    -spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    +`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, its design notes
    +(`notes.md`, never committed: `seed` starts it from the ones kept when the seeds were filed, 545,
    +and `open-seed` moves it to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec
    +(the spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
     which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
     command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
     that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's
    @@ -276,8 +276,11 @@ branch in the main checkout, so an entry never rides on a change's branch, where
     it and every landing would conflict on it. What ship and the factory's landing file or retire is
     held in the change's `entries.md` (`held_entries()`, the factory's copies pinned), and close commits
     it into the register only inside the `Close` commit, under the same `_main_lock()`; `ship` refuses
    ...
    </persisted-output>

### Call 9

Command:
    git diff plugins/factory/skills plugins/factory/agents plugins/factory/prompts; grep -nE '^## Step|in full|template body' skills/intent/SKILL.md skills/spec/SKILL.md; grep -n "supervisor's design notes" AGENTS.md plugins/factory/README.md
Exit: 0
Output:
    +folder. It gives
     `change`, its `worktree`, `head`, the `issue` it opened and `setup` (its `command`, `exit` and
     `output`'s tail, or `skipped` on a rerun after it ran) with `setup_ok`: show the setup's result, and
     a failed one with its exit and output, then carry on, as intent does; a failed `sync` is reported,
    skills/intent/SKILL.md:38:## Step 0 — Orient (mechanical, no confirmation needed)
    skills/intent/SKILL.md:108:## Step 1 — Interview
    skills/intent/SKILL.md:177:## Step 2 — Assign a tier
    skills/intent/SKILL.md:210:## Step 3 — Draft and show it
    skills/intent/SKILL.md:236:## Step 4 — WAIT for explicit approval
    skills/intent/SKILL.md:300:## Step 5 — Create it
    skills/intent/SKILL.md:332:replace the template body with the approved draft. Keep the frontmatter the tool stamped, and add
    skills/intent/SKILL.md:377:## Step 6 — Report and stop
    skills/spec/SKILL.md:35:## Step 0 — Load the change (mechanical, no confirmation needed)
    skills/spec/SKILL.md:47:Read `.sdlc/work/NNN-slug/intent.md` in full. Then confirm it's actually Tier 2 — if `tier: 1`, stop and
    skills/spec/SKILL.md:59:## Step 1 — Read what constrains it
    skills/spec/SKILL.md:89:## Step 2 — Resolve the intent's open questions
    skills/spec/SKILL.md:98:## Step 3 — Draft and show it
    skills/spec/SKILL.md:129:## Step 4 — WAIT for explicit approval
    skills/spec/SKILL.md:150:## Step 5 — Write it
    skills/spec/SKILL.md:179:## Step 6 — Report and hand over to plan mode

