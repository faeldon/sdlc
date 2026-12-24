# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a7e0e741-f229-42ae-9264-bb272ff64b91
Task: review

### Call 1

Command:
    D=.sdlc/work/545-seed-notes-at-filing; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md
Exit: 0
Output:
    serves: [O2]
    origin: self
    ---

    # 545 — Seed notes written when an idea or bug is filed

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A seed's design notes are written only on the factory's seed path, when `/sdlc-factory:build <id>`
    drafts the intent (`plugins/factory/skills/build/seed.md`, *The design notes*), and then moved by
    `open-seed` into the change's worktree as `.sdlc/reports/notes.md` (`CHANGE_NOTES`), where the
    spec-writer reads them. But the person discusses an idea with the supervisor before filing it,
    not before building it: "I thought the notes are created when I call the idea skill, and that
    should where it belongs, because usually I file the idea after the actual conversation." By build
    time the session that held the discussion may have been summarised or may be another one, so the
    ...
    </persisted-output>

### Call 2

Command:
    D=.sdlc/work/545-seed-notes-at-filing; cat $D/decisions.md $D/build/round-2.gate.md; cat $D/reviews/round-1/behaviour.md; git log --oneline main..HEAD; git status --short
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
    D=.sdlc/work/545-seed-notes-at-filing; cat $D/build/round-2.md $D/build/round-2.files; git diff skills/idea/SKILL.md skills/bug/SKILL.md AGENTS.md
Exit: 0
Output:
    - **C1 (test, R12):** `test_open_seed_removes_the_filed_notes` has a new `group` case. It seeds `[IDEA, FILED]` with notes filed for both, and checks that both files go and `BUG`'s stays. I led with `IDEA`, not `FILED`, because the shared d
    - **C2 (test, R16):** `checks.md` has a new section, *The question names the notes*. For both skills it reads the question with notes, the unchanged question without them, and `Show them whole, beside the entry`. It also reads bug's version
    - **C3 (docs):** the `close_cleanup` sentence in `AGENTS.md` now reads as the reviewer worded it.
    - **C4 (docs):** both lines in `docs/REFERENCE.md` now say the prompt lines count only outside a code fence. `AGENTS.md`'s *Output checks* paragraph made the same claim, so I corrected that too.

    ## Nits
    - **Link at the notes path (security):** `open-seed` now removes whatever is at the target before copying. A new test, `test_open_seed_never_writes_the_notes_through_a_link`, covers it.
    - **Credentials (security):** both filing skills now say notes may never hold a password, token or key. The new `checks.md` section covers this too.
    - **Adding after existing notes (test):** *Build and drop say so* now checks that wording in the build skill.

    ## Broken runs
    - **R12:** I made `open-seed` remove only the lead's notes. The `group` case went red on its assertion while the other cases passed, which is the gap C1 described. I put the code back and it is green.
    - **Link fix:** its test was red before the fix, because the notes were written to the file outside the worktree. It is green now.
    - **R16's wording and the build skill's rule:** `checks.md` proves these, so they needed no broken run.

    ## Results
    - **Named tests:** 914 passed.
    - **Acceptance checks:** all 9 passed.
    ...
    </persisted-output>

### Call 4

Command:
    git diff plugins/factory/scripts/factory.py; git diff docs/REFERENCE.md; grep -n "def test_open_seed\|FILED\b\|FILED, IDEA\|_seeded(tmp_path, capsys, 2" tests/test_factory_seed.py | head -60; ls /tmp/bh545-r1
Exit: 0
Output:
    1574:    _run(capsys, factory.cmd_seed, root, FILED, True)
    1610:def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    1707:    code, out = _run(capsys, factory.cmd_seed, root, FILED)
    1709:    folder = root / SEEDS / FILED
    1717:    code, out = _run(capsys, factory.cmd_seed_start, root, FILED, "build")
    1902:    root, folder = _offer_seeded(tmp_path, capsys, 2)
    1952:def test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start(
    2219:def test_open_seed_refuses_notes_changed_since_shown(tmp_path, capsys, case) -> None:
    2254:def test_open_seed_moves_the_notes_to_the_worktree(tmp_path, capsys, monkeypatch) -> None:
    2329:    ids = {"one": [IDEA], "none": [IDEA]}.get(case, [FILED, IDEA])
    2334:        _file_notes(root, FILED, filed)
    2368:def test_open_seed_removes_the_filed_notes(tmp_path, capsys, monkeypatch, case) -> None:
    2375:    second = _file_notes(root, FILED, "# Show\n")
    a1
    before
    e2e.sh
    e2e2.sh
    e2e3.sh
    e2e4.sh
    repo

### Call 5

Command:
    cat /tmp/bh545-r1/e2e.sh /tmp/bh545-r1/e2e2.sh /tmp/bh545-r1/e2e4.sh
Exit: 0
Output:
    ls .sdlc/reports/notes
    echo "== close"; S close 002; ls .sdlc/reports/notes; git status --porcelain --untracked-files=all; git log --oneline; git log --all --name-only --format= | grep -c reports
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

### Call 6

Command:
    sed -n 2325,2440p tests/test_factory_seed.py; grep -n "through_a_link" -A30 tests/test_factory_seed.py; grep -n "close_cleanup" -B2 -A3 AGENTS.md; grep -n "outside a code fence\|outside a fence" docs/REFERENCE.md AGENTS.md
Exit: 0
Output:
    2433-    tree, _ = _change_of(root, out["change"])
    2434-    assert outside.read_text(encoding="utf-8") == "not notes\n"
    2435-    assert not (tree / CHANGE_NOTES).is_symlink()
    2436-    assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES
    2437-
    2438-
    2439-NOTES_RE = re.compile(
    2440-    r"CHANGE_NOTES|SEED_NOTES|FILED_NOTES|reports/notes|notes_part|notes_refusal|filed_notes"
    2441-    r"|joined_notes|(?i:design notes)"
    2442-)
    2443-# The code that may name the notes, by script and top-level name: the seed and spec code (486 R12),
    169-(reentrant within a thread; a handoff inherits it until the child's `Close` commit, `_hand_back()`),
    170-so no `File` commit comes between the two, and refuses a branch carrying another change's commits
    171:(`_carries_others()`), which a stopped train leaves. The host's `close_cleanup` is read from the
    172-base branch's config as it was before the merge (`_config_at()`), so a change can't turn on its own,
    173-and, with the filed design notes of the entries the change retired (`_step_remove_notes()`, 545), it
    174-is all close deletes beyond the change's own folder, worktree and branch; the cleanup runs only
    docs/REFERENCE.md:832:  line of the intent template's `<…>` prompts left in it outside a code fence. A Tier 2's
    docs/REFERENCE.md:834:  prompt line outside a fence, and at least one numbered requirement under `## Requirements`; its
    AGENTS.md:351:Approach, no template prompt line outside a fence) or whose Tier 2 spec or plan is unwritten, and

### Call 7

Command:
    git diff skills/idea/SKILL.md skills/bug/SKILL.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    +register and commits it there, refusing if the main checkout has anything uncommitted or isn't on
    +`git.base`, then puts the entry back as it was in the worktree, which gets it from `git.base` when
    +it next comes up to date. On a refusal, say what it printed and stop. It never pushes.
    +
    +**Then the notes, once it is committed.** `Write` them as approved to the `path` that `notes` in
    +its report gives for the id, in the main checkout from anywhere. A null `path` means git wouldn't
    +ignore them there: write none, and give its `why`. For a retirement, `notes_removed` names the entry
    +whose notes went with it, and `notes_failed` any the script couldn't remove.

     ## Step 6 — Report and stop

    -Give the commit, the entry's id, and the next action: the command `status` names for it when the human
    -wants it built now, which starts the change that builds it (`/sdlc-factory:build` with the factory
    -enabled, `/sdlc:intent` otherwise), or nothing, and `/sdlc:status` puts it forward.
    +Give the commit, the entry's id, where its notes are when it has any, and the next action: the
    +command `status` names for it when the human wants it built now, which starts the change that builds
    +it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
    +`/sdlc:status` puts it forward.

     ## Out of scope

### Call 8

Command:
    mkdir -p /tmp/bh545-r2 && for f in e2e e2e2 e2e4; do sed 's#/tmp/bh545-r1#/tmp/bh545-r2#g' /tmp/bh545-r1/$f.sh > /tmp/bh545-r2/$f.sh; done; ls /tmp/bh545-r2
Exit: 0
Output:
    e2e.sh
    e2e2.sh
    e2e4.sh

### Call 9

Command:
    bash /tmp/bh545-r2/e2e.sh "$PWD"
Exit: 0
Output:
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/bh545-r2/repo/.claude/worktrees/001-reopen-drafts",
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
    c53d8f5 File 2026-12-24-1, 2026-12-24-2
    5995907 init

### Call 10

Command:
    bash /tmp/bh545-r2/e2e2.sh "$PWD"
Exit: 1
Output:
        "location": null,
        "kept_because": "archive.target is none"
      },
      "refusals": [
        "002-draft-history isn't shipped: /private/tmp/bh545-r2/repo/.claude/worktrees/002-draft-history/.sdlc/work/002-draft-history/intent.md with stage: shipped is missing. Run /sdlc:ship first, or /sdlc:drop to drop it."
      ],
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/bh545-r2/repo/.claude/worktrees/002-draft-history",
      "branch": "002-draft-history",
      "kind": "plan"
    }
    [exit 1]
    2026-12-24-2.md
    7dda9fe Retire 2026-12-24-1
    afcaf2a Drop 001-reopen-drafts
    2f7eecb Record why 001-reopen-drafts was dropped
    c53d8f5 File 2026-12-24-1, 2026-12-24-2
    5995907 init
    0

### Call 11

Command:
    bash /tmp/bh545-r2/e2e4.sh "$PWD"
Exit: 1
Output:
      },
      "refusals": [
        "002-draft-history isn't shipped: /private/tmp/bh545-r2/repo/.claude/worktrees/002-draft-history/.sdlc/work/002-draft-history/intent.md with stage: shipped is missing. Run /sdlc:ship first, or /sdlc:drop to drop it."
      ],
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/bh545-r2/repo/.claude/worktrees/002-draft-history",
      "branch": "002-draft-history",
      "kind": "plan"
    }
    [exit 1]
    .
    ..
    2026-12-24-2.md
    7dda9fe Retire 2026-12-24-1
    afcaf2a Drop 001-reopen-drafts
    2f7eecb Record why 001-reopen-drafts was dropped
    c53d8f5 File 2026-12-24-1, 2026-12-24-2
    1
    0

### Call 12

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes" "tests/test_factory_seed.py::test_open_seed_never_writes_the_notes_through_a_link" "tests/test_factory_seed.py::test_open_seed_moves_the_notes_to_the_worktree" "tests/test_factory_seed.py::test_open_seed_refuses_notes_changed_since_shown" "tests/test_factory_seed.py::test_seed_starts_from_the_filed_notes"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed in 21.22s

### Call 13

Command:
    cat /tmp/bh545-r1/e2e3.sh; ls /tmp/bh545-r2/repo/.claude/worktrees/002-draft-history/.sdlc/work/002-draft-history/; cat /tmp/bh545-r2/repo/.claude/worktrees/002-draft-history/.sdlc/work/002-draft-history/intent.md
Exit: 0
Output:
    idea: 2026-12-24-2
    depends_on:
    ---

    # 002 — draft history

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Old drafts are hidden.

    ## Outcome

    They are listed.

    ## Approach

    Add a list.

### Call 14

Command:
    sed 's#/tmp/bh545-r1#/tmp/bh545-r2#g' /tmp/bh545-r1/e2e3.sh > /tmp/bh545-r2/e2e3.sh && echo ok
Exit: 0
Output:
    ok

### Call 15

Command:
    bash /tmp/bh545-r2/e2e3.sh "$PWD"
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
    6275616 Close 002-draft-history
    2f9550f ship
    2cdd5a1 origin
    4319a2b impact
    0
    0

