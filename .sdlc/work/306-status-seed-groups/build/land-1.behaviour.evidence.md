# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e69ef6e1-c07a-486b-b27a-f126ec886466
Task: land-review

### Call 1

Command:
    cd .sdlc/work/306-status-seed-groups && ls -R . && cat intent.md decisions.md checks.md spec.md 2>/dev/null; git -C . log --oneline e9ff2b25421308229935e5d2d21f8eeb2372d879..HEAD; git diff --stat e9ff2b25421308229935e5d2d21f8eeb2372d879...HEAD
Exit: 0
Output:
     .../306-status-seed-groups/reviews/round-2/ux.md   |  26 +
     .../306-status-seed-groups/runs/approver.sessions  |   1 +
     .../306-status-seed-groups/runs/arbiter.sessions   |   1 +
     .../306-status-seed-groups/runs/builder.sessions   |   1 +
     .sdlc/work/306-status-seed-groups/runs/costs.jsonl |  14 +
     .../work/306-status-seed-groups/runs/land-step.md  |   6 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-ui.sessions                      |   2 +
     .../runs/reviewer-ux.sessions                      |   2 +
     .sdlc/work/306-status-seed-groups/runs/step.md     |   6 +
     docs/REFERENCE.md                                  |  13 +-
     scripts/board.html                                 |   2 +-
     scripts/sdlc.py                                    |  55 +-
     skills/status/SKILL.md                             |   9 +-
     tests/test_factory_seed.py                         |  20 +
     tests/test_next_up.py                              | 135 +++-
     tests/test_skills.py                               |   3 +-
     44 files changed, 2476 insertions(+), 28 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/306-status-seed-groups && git diff e9ff2b25421308229935e5d2d21f8eeb2372d879...HEAD -- scripts docs skills tests; git status --short
Exit: 0
Output:
    diff --git a/tests/test_skills.py b/tests/test_skills.py
    index 382e5bf8..3cfe1eaf 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -765,7 +765,8 @@ def test_status_reads_next_up_s_two_groups() -> None:
         assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
         assert "the person's call, never yours" in text
         assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
    -    assert "or more ideas the command that takes them all as one change" in text
    +    assert "one an idea or a bug, the command that takes them as one change" in text
    +    assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"


     def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:
     M .sdlc/work/306-status-seed-groups/runs/land-step.md
     M .sdlc/work/306-status-seed-groups/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/306-status-seed-groups/build/land-1.gate.md
    ?? .sdlc/work/306-status-seed-groups/runs/land-times.jsonl

### Call 3

Command:
    cat .sdlc/work/306-status-seed-groups/findings.md .sdlc/work/306-status-seed-groups/reviews/round-2/behaviour.md; grep -n "def factory_enabled" -A45 scripts/sdlc.py | head -70; grep -n '@command("seed"' -A12 plugins/factory/scripts/factory.py; grep -n "def cmd_seed\b\|def _other_folders" -A60 plugins/factory/scripts/factory.py | head -140
Exit: 0
Output:
    8499-            shutil.rmtree(folder)
    8500-        return emit({**out, "discarded": existed})
    8501-    out["refusals"] = _location_refusals(root, main)
    8502-    if out["refusals"]:
    8503-        return emit(out, 1)
    8504-    config, why = _seed_config(main)
    8505-    items, open_ids, why_items, seeds = _seed_items(main) if not why else ([], None, None, {})
    8506-    for problem in (why, why_items):
    8507-        if problem:
    8508-            out["refusals"].append(problem)
    8509-    work = config.get("work") or {}
    8510-    way = SEED_INTENT.format(seed=" ".join(ids))
    8511-    if work.get("ignored"):
    8512-        out["refusals"].append(f".sdlc/work/ is ignored, so new refuses: {way} says how to fix it")
    8513-    texts = {i: entry_text(main, i) for i in ids}
    8514-    kinds = {i: (m.group(1) if (m := ENTRY_TAG_RE.match(texts[i])) else None) for i in ids}
    8515-    nits = [i for i in ids if kinds[i] == "nit"]
    8516-    free_nits, why_nits = _seed_nits(main) if nits and not out["refusals"] else ([], None)
    8517-    if why_nits:
    8518-        out["refusals"].append(why_nits)

### Call 4

Command:
    grep -n "^def _entry\b\|^def _nit\b\|^def _repo\b\|^def _ideas\b" -A22 tests/test_next_up.py; grep -n "^def _host\b" -B3 -A40 tests/test_factory_seed.py; mktemp -d
Exit: 0
Output:
    96-
    97-def _git_state(root: Path) -> dict:
    98-    return {
    99-        "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
    100-        "branches": _git(root, "branch", "--list"),
    101-        "worktrees": _git(root, "worktree", "list", "--porcelain"),
    102-        "head": _git(root, "rev-parse", "HEAD"),
    103-    }
    104-
    105-
    106-SEEDS = ".sdlc/reports/seeds"
    107-# The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
    108-# keeps everything under `.sdlc/reports/` out of git.
    109-REPORTS_IGNORE = ".sdlc/reports/.gitignore"
    110-
    111-
    112-def _outside(before: dict, after: dict, seed: str) -> dict:
    113-    """The files written, changed or removed outside the seed's folder."""
    114-    inside = f"{SEEDS}/{seed}/"
    <tmp>/tmp.11JJSO5bRk

### Call 5

Command:
    S=<tmp>/tmp.11JJSO5bRk; cat > $S/e2e.sh <<'EOF'
    P="$1"; H="$2"
    mkdir -p "$H/.sdlc/work" "$H/.claude" && cd "$H" || exit 1
    printf '.claude/worktrees/\n' > .gitignore
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
    {
    printf '# Ideas\n\nSeeds, not a backlog.\n\n'
    printf '## [2026-10-01-1] [idea] Share drafts\n\nWhy.\nTheme: drafts\n\n'
    printf '## [2026-10-02-1] [bug] Saving twice\n\nWhy.\nTheme: drafts\nSeverity: high\n\n'
    printf '## [2026-10-03-1] [idea] Sync drafts\n\nWhy.\nTheme: drafts\n\n'
    for d in 04 05; do printf '## [2026-10-%s-1] [nit] A small thing %s\n\nTheme: drafts\nPaths: `a.py`\nCost: S\nValue: low\nRaised by: 004-reopen-drafts (correctness)\n\n' $d $d; done
    } > .sdlc/work/inbox.md
    git init -q -b main && git add -A && git commit -q -m init || exit 1
    st() { uv run --quiet --script "$P/scripts/sdlc.py" status "$@"; }
    fx() { uv run --quiet --script "$P/plugins/factory/scripts/factory.py" seed "$@"; echo "[seed $* -> exit $?]"; }
    echo "=== before any draft"; st --all
    echo "=== draft 10-03 with 10-01"; fx 2026-10-03-1 2026-10-01-1
    echo "=== status"; st
    echo "=== status --all"; st --all
    echo "=== held alone"; fx 2026-10-01-1
    echo "=== lead alone"; fx 2026-10-03-1
    echo "=== lead group again"; fx 2026-10-03-1 2026-10-01-1
    echo "=== remaining theme group"; fx 2026-10-02-1 2026-10-04-1 2026-10-05-1
    EOF
    sh $S/e2e.sh "$PWD" $S/host
Exit: 0
Output:
        "2026-10-02-1"
      ],
      "fixes": [
        "2026-10-02-1"
      ],
      "nits": [
        "2026-10-04-1",
        "2026-10-05-1"
      ],
      "closes": [],
      "origin": "self",
      "intent_template": "<path-to-clone>/.claude/worktrees/306-status-seed-groups/templates/intent.md",
      "outcomes": null,
      "ids_from": "local",
      "base": "main",
      "worktree_setup": null,
      "depends_on": [],
      "warnings": []
    }
    [seed 2026-10-02-1 2026-10-04-1 2026-10-05-1 -> exit 0]

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it tests/test_skills.py::test_status_reads_next_up_s_two_groups
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................................................                         [100%]
    48 passed in 59.30s

## Run 2

Session: f469acb3-3ab7-4e97-850a-dce28aaf2867
Task: land-mend

### Call 1

Command:
    git diff e9ff2b25421308229935e5d2d21f8eeb2372d879...HEAD --stat; git status --short; ls .sdlc/work/306-status-seed-groups .sdlc/work/306-status-seed-groups/build .sdlc/work/306-status-seed-groups/reviews/*
Exit: 0
Output:
    round-2.gate.md
    round-2.md

    .sdlc/work/306-status-seed-groups/reviews/land-1:
    behaviour.md

    .sdlc/work/306-status-seed-groups/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    ui.md
    ux.md
    verified.md

    .sdlc/work/306-status-seed-groups/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    ui.md
    ux.md

### Call 2

Command:
    git diff e9ff2b25421308229935e5d2d21f8eeb2372d879...HEAD -- scripts docs skills tests
Exit: 0
Output:
    +    assert groups["drafts"] == "/sdlc-factory:build 2026-10-01-1 2026-10-05-1", groups
    +
    +
     # ---------------------------------------------------------------- 294: a seed's standing


    diff --git a/tests/test_skills.py b/tests/test_skills.py
    index 382e5bf8..3cfe1eaf 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -765,7 +765,8 @@ def test_status_reads_next_up_s_two_groups() -> None:
         assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
         assert "the person's call, never yours" in text
         assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
    -    assert "or more ideas the command that takes them all as one change" in text
    +    assert "one an idea or a bug, the command that takes them as one change" in text
    +    assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"


     def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:

### Call 3

Command:
    mktemp -d /tmp/b306.XXXXXX
Exit: 0
Output:
    /tmp/b306.vF8L4F

### Call 4

Command:
    cat > /tmp/b306.vF8L4F/e2e.sh <<'EOF'
    P="$1"; H="$2"
    mkdir -p "$H/.sdlc/work" "$H/.claude" && cd "$H" || exit 1
    printf '.claude/worktrees/\n' > .gitignore
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
    {
    printf '# Ideas\n\nSeeds, not a backlog.\n\n'
    printf '## [2026-10-01-1] [idea] Share drafts\n\nWhy.\nTheme: drafts\n\n'
    printf '## [2026-10-02-1] [bug] Saving twice\n\nWhy.\nTheme: drafts\nSeverity: high\n\n'
    printf '## [2026-10-03-1] [idea] Sync drafts\n\nWhy.\nTheme: drafts\n\n'
    for d in 04 05; do printf '## [2026-10-%s-1] [nit] A small thing %s\n\nTheme: drafts\nPaths: `a.py`\nCost: S\nValue: low\nRaised by: 004-reopen-drafts (correctness)\n\n' $d $d; done
    } > .sdlc/work/inbox.md
    git init -q -b main && git add -A && git commit -q -m init || exit 1
    st() { uv run --quiet --script "$P/scripts/sdlc.py" status "$@"; }
    fx() { uv run --quiet --script "$P/plugins/factory/scripts/factory.py" seed "$@"; echo "[seed $* -> exit $?]"; }
    echo "=== before any draft"; st --all
    echo "=== draft 10-03 with 10-01"; fx 2026-10-03-1 2026-10-01-1
    echo "=== status"; st
    echo "=== status --all"; st --all
    echo "=== held alone"; fx 2026-10-01-1
    echo "=== lead alone"; fx 2026-10-03-1
    echo "=== lead group again"; fx 2026-10-03-1 2026-10-01-1
    echo "=== remaining theme group"; fx 2026-10-02-1 2026-10-04-1 2026-10-05-1
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    sh /tmp/b306.vF8L4F/e2e.sh "$PWD" /tmp/b306.vF8L4F/host
Exit: 0
Output:
        "2026-10-02-1"
      ],
      "fixes": [
        "2026-10-02-1"
      ],
      "nits": [
        "2026-10-04-1",
        "2026-10-05-1"
      ],
      "closes": [],
      "origin": "self",
      "intent_template": "<path-to-clone>/.claude/worktrees/306-status-seed-groups/templates/intent.md",
      "outcomes": null,
      "ids_from": "local",
      "base": "main",
      "worktree_setup": null,
      "depends_on": [],
      "warnings": []
    }
    [seed 2026-10-02-1 2026-10-04-1 2026-10-05-1 -> exit 0]

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it tests/test_skills.py::test_status_reads_next_up_s_two_groups
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................................................                         [100%]
    48 passed in 22.90s

### Call 7

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/306-status-seed-groups/runs/costs.jsonl
     M .sdlc/work/306-status-seed-groups/runs/land-step.md
     M .sdlc/work/306-status-seed-groups/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/306-status-seed-groups/build/land-1.behaviour.evidence.md
    ?? .sdlc/work/306-status-seed-groups/build/land-1.gate.md
    ?? .sdlc/work/306-status-seed-groups/reviews/land-1/
    ?? .sdlc/work/306-status-seed-groups/runs/land-times.jsonl

