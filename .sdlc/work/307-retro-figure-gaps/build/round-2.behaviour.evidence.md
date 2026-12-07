# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cd913a4c-db2e-47a6-a74e-96e7c0d156e0
Task: review

### Call 1

Command:
    ls .sdlc/work/307-retro-figure-gaps .sdlc/work/307-retro-figure-gaps/build .sdlc/work/307-retro-figure-gaps/reviews/* && git status --short && git log --oneline -8
Exit: 0
Output:
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/spec/SKILL.md
     M tests/test_archive.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/307-retro-figure-gaps/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28

### Call 2

Command:
    ls .sdlc/work/307-retro-figure-gaps/checks.md; cat .sdlc/work/307-retro-figure-gaps/decisions.md; grep -n "_exits" -B2 -A30 scripts/retro.py | head -90; git diff docs/REFERENCE.md scripts/metrics.py
Exit: 0
Output:
    +fields out.
     `revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
     added and removed between the approved `runs/spec-draft.md` and the landed `spec.md`, and
     `drift_reqs` the requirements added, removed or reworded, named in `drift_ids`. `untestable` is the
    diff --git a/scripts/metrics.py b/scripts/metrics.py
    index 68946646..8bf60b76 100644
    --- a/scripts/metrics.py
    +++ b/scripts/metrics.py
    @@ -29,7 +29,10 @@ a Tier 2 spec failed is a line of its own, from git alone:
     drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n> restarts=<n>
     restarts_cited=<n>`, read back as `spec`, from the landed `spec.md` and
     `factory_records.spec_counts()`: `model` is the spec-writer's (`unknown` with none recorded,
    -`hand` for a spec written by hand, which has `requirements` and `model` alone), drift is the
    +`hand` for a spec written by hand: one the factory never built, with no `decision.md`, has
    +`requirements` and `model` alone, but for drift when its intent's `spec_hash:` names the blob
    +`sdlc.py mark-spec` recorded at its yes; one the factory built has the run's own fields and no
    +drift), drift is the
     approved draft against the landed spec, and a decision cites a requirement when its reasons or
     its reconsider section name one of the spec's ids as a whole word. Every field but the first two
     is left out when it can't be known, never 0. Close writes it on a Tier 2 change's `Close` commit,

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py ship --help; uv run --quiet --script scripts/sdlc.py close --help; uv run --quiet --script scripts/sdlc.py retro --help; grep -n "def test_a_change_runs\|def test_" tests/test_adoption.py | head; grep -n "def test_a_hand_spec_with" -B40 -A40 tests/test_archive.py | head -140; grep -n "Milestone\|### M\|- M1\|Groups:" tests/test_retro.py | head -20; cat .sdlc/config.toml
Exit: 0
Output:
    # Reported bugs per release window for the product pass: issues labelled `bug`, not `sdlc`, split
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the four scripts,
    # with the commits since the last retrospective that rewrote some of it and its size, read from
    # the base branch. Then comment health for the Quality pillar, Cost its guardrail: each script's
    # comment density and the files outside 0.10-0.40, docstring coverage of long and hot functions,
    # the share of comments that narrate their line, and comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 4

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.sh" <<'EOF'
    set -e
    W="$1"; S="$2"; R="$S/host"
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
    sd() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    mkdir -p "$R/.sdlc/work"; cd "$R"
    git init -q -b main
    echo '.claude/worktrees/' > .gitignore
    git add -A; git commit -qm init
    bug=$(sd next-entry)
    printf '# Inbox\n\n## [%s] [bug] Drafts vanish\n\nThey do.\n\nSeverity: high\nPaths: a.txt\n' "$bug" > .sdlc/work/inbox.md
    sd inbox-commit >/dev/null
    printf '# Direction\n\n## Milestones\n\n### M1. No lost drafts\n\nGroups: %s\n' "$bug" > .sdlc/DIRECTION.md
    git add -A; git commit -qm direction
    sd new reopen-drafts --tier 2 --worktree >/dev/null
    T="$R/.claude/worktrees/001-reopen-drafts"; F="$T/.sdlc/work/001-reopen-drafts"
    python3 -I - "$F" "$bug" <<'PY'
    import sys, pathlib, re
    f = pathlib.Path(sys.argv[1])
    i = f / "intent.md"
    t = i.read_text().replace("impact:\n", "impact: patch\n", 1).replace("depends_on:\n", f"depends_on:\nfixes: [{sys.argv[2]}]\n", 1)
    i.write_text("\n".join(l for l in t.split("\n") if not l.startswith("<")))
    (f / "spec.md").write_text("# 001 spec\n\n## Requirements\n\n1. **R1.** One holds.\n2. **R2.** Two holds.\n")
    (f / "plan.md").write_text("# 001 plan\n\n## Steps\n\n- [x] done\n")
    (f / "findings.md").write_text("# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n")
    PY
    cd "$T"
    echo "--- mark-spec"; sd mark-spec 001
    git hash-object .sdlc/work/001-reopen-drafts/spec.md
    grep -nE '^(id|spec_hash):' .sdlc/work/001-reopen-drafts/intent.md
    printf '3. **R3.** Three holds.\n' >> .sdlc/work/001-reopen-drafts/spec.md
    echo x > a.txt
    sd ship 001 --add a.txt >/dev/null
    git commit -qm 'ship 001'
    cd "$R"
    sd close 001 >/dev/null
    echo "--- close"; git log -1 --format=%B | grep -E '^Sdlc-(Spec|Fixes)'
    echo "--- retro"; sd retro > "$S/r.json"
    python3 -I -c 'import json,sys; r=json.load(open(sys.argv[1])); print(r["direction"]["milestones"]); print(r["spec"]); print(r["autonomy"]["autopilot_overturned"])' "$S/r.json"
    sd retro --report | grep -nE "Autopilot's calls|every run"
    EOF
    bash "$S/e2e.sh" "$PWD" "$S"
Exit: 1
Output:
    <tmp>/tmp.rwqmpBhyyo
    --- mark-spec
    {
      "change": "001-reopen-drafts",
      "spec_hash": "d13ca98e3a3794eec3467377e2c2278dfed8e3fa",
      "refusals": []
    }
    d13ca98e3a3794eec3467377e2c2278dfed8e3fa
    2:id: 001
    13:spec_hash: d13ca98e3a3794eec3467377e2c2278dfed8e3fa
    ⚠  001-reopen-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "fixed or titled_group or grouped_seed or seed_named_by_id or mark_spec or marks_the_spec or hand_spec or autonomy or autopilot_note or scan or reader_of_it or every_key_has_a_reader or read_on or when_they_are_read"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ............................................                             [100%]
    44 passed in 34.95s

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && python3 -I -c 'import sys; p=open(sys.argv[1]).read().replace("skipped, no command\\n","skipped, no command\\n> Docs review: skipped, scratch\\n"); open(sys.argv[2],"w").write(p)' <tmp>/tmp.rwqmpBhyyo/e2e.sh "$S/e2e.sh" && bash "$S/e2e.sh" "$PWD" "$S"
Exit: 0
Output:
    <tmp>/tmp.Nx9lk3sJtW
    --- mark-spec
    {
      "change": "001-reopen-drafts",
      "spec_hash": "d13ca98e3a3794eec3467377e2c2278dfed8e3fa",
      "refusals": []
    }
    d13ca98e3a3794eec3467377e2c2278dfed8e3fa
    2:id: 001
    13:spec_hash: d13ca98e3a3794eec3467377e2c2278dfed8e3fa
    --- close
    Sdlc-Spec: requirements=3 model=hand drift=1 drift_reqs=1 drift_ids=R3
    Sdlc-Fixes: 2026-12-08-1 severity=high reported=2026-12-08 introduced_by=unknown paths=a.txt
    --- retro
    {'M1': [{'entry': '2026-12-08-1', 'kind': 'seed', 'verdict': 'shipped', 'change': '001-reopen-drafts', 'date': '2026-12-08'}]}
    {'n': 1, 'from_history': 0, 'missing_because': {}, 'where': {'at_yes': 0, 'in_build': 0, 'after_yes': 1, 'n': 1}, 'by_tier': {'2': {'n': 1, 'revised': {'share': None, 'n': 0}, 'drifted': {'share': 1.0, 'n': 1}, 'untestable': {'share': None,
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}
    154:- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.

### Call 7

Command:
    S=$(mktemp -d) && git clone -q "$PWD" "$S/clone" && git -C "$S/clone" checkout -q -B main && printf '[commands]\ncheck = "./check.sh"\n[docs]\npolicy = "AGENTS.md"\n[release]\nversion_files = ["pyproject.toml"]\n' > "$S/clone/.sdlc/config.toml" && W="$PWD" && (cd "$S/clone" && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > "$S/report.md") && grep -nE "Autopilot's calls|every run" "$S/report.md"
Exit: 0
Output:
    190:- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.
    298:The plugin's surface used: 0.65 (skills 0.43, commands 0.31, keys 0.93); keys read on every run 18, only on a branch 24.

