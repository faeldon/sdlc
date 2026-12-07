# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2cd61ff6-d2ac-4662-ae1a-1444f843909d
Task: review

### Call 1

Command:
    ls .sdlc/work/306-status-seed-groups .sdlc/work/306-status-seed-groups/build .sdlc/work/306-status-seed-groups/reviews/* && git log --oneline -5 && git status --short
Exit: 0
Output:
    .sdlc/work/306-status-seed-groups/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    ui.md
    ux.md
    verified.md
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
     M tests/test_skills.py
    ?? .sdlc/work/306-status-seed-groups/

### Call 2

Command:
    git diff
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
    grep -n -A45 "^def _host\b\|^def _status_commands\|^def _host(" tests/test_factory_seed.py; grep -n -B3 -A30 "^def factory_enabled" scripts/sdlc.py; grep -n -A30 "^def _nit_claims" scripts/sdlc.py; sed -n 8085,8135p scripts/sdlc.py; grep -n '"seed"' -A8 plugins/factory/scripts/factory.py | head -60; grep -n "^def _nit\b\|^def _entry\b" -A15 tests/test_next_up.py
Exit: 0
Output:
    87-    return f"### {mid}. {title}\n\nWhat's true when it's done.\n\nGroups: {groups}\n\n"
    88-
    89-
    --
    393:def _entry(day: str, title: str, tag: str = "idea", *lines: str) -> str:
    394-    body = "".join(f"{line}\n" for line in lines)
    395-    return f"## [{day}-1] [{tag}] {title}\n\nWhy it's worth doing.\n{body}\n"
    396-
    397-
    398-@pytest.mark.portable
    399-def test_priority_reads_high_med_low_and_reports_a_bad_word(tmp_path: Path) -> None:
    400-    root = _repo(tmp_path)
    401-    _ideas(
    402-        root,
    403-        _entry("2026-10-01", "Reopen drafts", "idea", "Priority: High"),
    404-        _entry("2026-10-02", "Share drafts", "idea", "Priority: urgent"),
    405-        _entry("2026-10-03", "Sync drafts", "idea", "Priority: med"),
    406-        _nit("004-1", "style", "2026-10-04").replace("low\n", "low\nPriority: high\n"),
    407-    )
    408-    got = {e["title"]: sdlc.entry_priority(e) for e in sdlc.inbox_entries(root)}

### Call 4

Command:
    S=$(mktemp -d) && echo $S && cat > $S/e2e.sh <<'EOF'
    set -u
    P=$1; R=$2
    mkdir -p $R/.sdlc/work $R/.claude
    cd $R
    printf '.claude/worktrees/\n' > .gitignore
    printf '{"enabledPlugins":{"sdlc-factory@sdlc":true}}\n' > .claude/settings.json
    {
    for e in "01 idea Share drafts" "02 bug Saving twice" "03 idea Sync drafts"; do
      set -- $e; d=$1; k=$2; shift 2
      printf '## [2026-10-%s-1] [%s] %s\n\nWhy.\nTheme: drafts\n\n' $d $k "$*"
    done
    for d in 04 05; do
      printf '## [2026-10-%s-1] [nit] A small thing %s\n\nTheme: drafts\nPaths: `a.py`\nCost: S\nValue: low\nRaised by: 004-x (correctness)\n\n' $d $d
    done
    } > .sdlc/work/inbox.md
    git init -q -b main && git add -A && git commit -qm init
    st() { uv run --quiet --script $P/scripts/sdlc.py status "$@" | sed -n '/Ready to build\|Needs a decision\|Next up/,/Themes:/p'; }
    seed() { echo "--- seed $*"; uv run --quiet --script $P/plugins/factory/scripts/factory.py seed "$@" | grep -A4 '"refusals"'; }
    echo "=== before"; st --all
    seed 2026-10-03-1 2026-10-01-1
    echo "=== after draft, default"; st
    echo "=== after draft, all"; st --all
    seed 2026-10-01-1
    seed 2026-10-03-1
    seed 2026-10-03-1 2026-10-01-1
    seed 2026-10-02-1 2026-10-04-1 2026-10-05-1
    uv run --quiet --script $P/plugins/factory/scripts/factory.py seed 2026-10-02-1 --discard >/dev/null
    mkdir -p .sdlc/work/009-tidy
    printf -- '---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\nupdated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\nNits taken in: 2026-10-05-1.\n' > .sdlc/work/009-tidy/intent.md
    echo "=== open change takes nit 05"; st --all
    EOF
    sh $S/e2e.sh "$PWD" $S/run
Exit: 0
Output:
      ]
    }
    --- seed 2026-10-03-1
      "refusals": [
        "2026-10-03-1's folder holds another group (2026-10-03-1, 2026-10-01-1): run seed 2026-10-03-1 --discard first"
      ]
    }
    --- seed 2026-10-03-1 2026-10-01-1
      "refusals": [],
      "ids": [
        "2026-10-03-1",
        "2026-10-01-1"
      ],
    --- seed 2026-10-02-1 2026-10-04-1 2026-10-05-1
      "refusals": [],
      "ids": [
        "2026-10-02-1",
        "2026-10-04-1",
        "2026-10-05-1"
    === open change takes nit 05

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py::test_status_reads_next_up_s_two_groups tests/test_next_up.py::test_a_nit_on_a_dropped_changes_line_stays_in_its_group tests/test_next_up.py::test_a_themes_group_leaves_out_what_is_taken tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 28.43s

### Call 6

Command:
    S=<tmp>/tmp.7oi0izz4Ui; sed -i '' 's/^st() .*/st() { uv run --quiet --script $P\/scripts\/sdlc.py status "$@"; }/' $S/e2e.sh && sh $S/e2e.sh "$PWD" $S/run2
Exit: 0
Output:
    ■ Ready: 0

    ■ Landing: 0

    ■ Bugs: 1 open (unset 1), oldest 67d  → /sdlc:bug

    ■ Next up: 4
        drafts
          bug ?  Saving twice  (67d)  → /sdlc-factory:build 2026-10-02-1
          idea  Share drafts  (68d)  → held by seed 2026-10-03-1's draft
          idea  Sync drafts  (66d)  → /sdlc-factory:build 2026-10-03-1 2026-10-01-1
          nit S  A small thing 04  (65d)  → /sdlc:intent pay down the [drafts] nits
          nit S  A small thing 05  (64d)  → /sdlc:intent pay down the [drafts] nits
          → /sdlc-factory:build 2026-10-02-1 2026-10-04-1  (the theme as one change)

    ■ Problems: 1
        ⚠  .sdlc/work/inbox.md: 2026-10-02-1 has no `Severity:` line

    ■ Needs you: 0
        nothing

