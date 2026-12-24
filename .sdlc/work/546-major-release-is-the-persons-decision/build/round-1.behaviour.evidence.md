# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d95b1d6c-5bfd-4aca-9809-79c4b4043a3a
Task: review

### Call 1

Command:
    cd .sdlc/work/546-major-release-is-the-persons-decision && ls -R . && cat intent.md spec.md checks.md decisions.md build/round-1.gate.md 2>/dev/null; git -C ../../.. log --oneline -5; git diff main...HEAD --stat
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 2

Command:
    ls -R .sdlc/work/546-major-release-is-the-persons-decision
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 3

Command:
    ls .sdlc/work/546-major-release-is-the-persons-decision
Exit: 0
Output:
    build
    checks.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 4

Command:
    git diff main...HEAD --stat; echo "cpus=$SDLC_CPUS scratch=$TMPDIR"; git status --short | head
Exit: 0
Output:
    cpus=1 scratch=<tmp>/
     M .sdlc/setup.json
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M guide/process.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py

### Call 5

Command:
    grep -n "def scratch\|def _close_change\|def close_change\|def landed\|def make_repo\|def repo\b\|def repo(" tests/test_release.py tests/conftest.py | head -30; sed -n 1,90p tests/test_release.py
Exit: 0
Output:
            _git(root, "tag", "-a", f"v{version}", "-m", f"v{version}")
        return root


    def _ship(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
        """The change's own commit: its folder, shipped, and the code it carries."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        line = f"impact: {impact}\n" if impact is not None else ""
        text = INTENT.format(id=nid, slug=slug, impact=line, title=title or slug.replace("-", " "))
        (folder / "intent.md").write_text(text, encoding="utf-8")
        (root / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"ship {name}")


    def _close(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
        """What close leaves: the change's commit, then `Close NNN-slug` removing its folder."""
        _ship(root, name, impact, title)

### Call 6

Command:
    sed -n 90,200p tests/test_release.py; git diff main...HEAD -- scripts skills plugins/factory/scripts plugins/factory/agents guide templates README.md docs/FEATURES.md docs/PROCESS.md
Exit: 0
Output:
        assert u["next"] is None


    def test_an_impact_major_in_history_reads_as_breaking(tmp_path: Path, capsys) -> None:
        """546 R2: a change closed with `impact: major`, landed by a trailer that says it too, is
        `breaking` wherever history is read, and no problem; the commits stay as written."""
        root = _repo(tmp_path, "1.2.3")
        _ship(root, "002-drop-the-old-export", "major", "Drop the old export")
        landed = "Sdlc-Landed: by=person impact=major proposed=major"
        _git(root, "commit", "-q", "--amend", "-m", "ship 002", "-m", landed)
        _git(root, "rm", "-r", "-q", ".sdlc/work/002-drop-the-old-export")
        _git(root, "commit", "-q", "-m", "Close 002-drop-the-old-export")
        [rec] = sdlc.closed_changes(root, "v1.2.3", "main")
        assert (rec["impact"], rec["problems"]) == ("breaking", [])
        assert rec["landed"] == {"by": "person", "impact": "breaking", "proposed": "breaking"}
        assert [c["impact"] for c in _unreleased(root)["changes"]] == ["breaking"]
        code, out = _run(capsys, sdlc.cmd_release, root, True)
        assert code == 0 and out["changes"][0]["impact"] == "breaking", out
        assert "(breaking)" in out["notes"] and "major" not in out["notes"]
        assert landed in _git(root, "log", "-1", "--format=%B", "HEAD~1"), "history is never rewritten"

### Call 7

Command:
    git diff main -- scripts
Exit: 0
Output:
             "skipped": [],
    @@ -13540,6 +13607,8 @@ TEMPLATE_READS: dict[str, dict[str, tuple[str, ...]]] = {
         "issue.md": {"placeholders": ("{{artifacts}}",)},
         # `{{date}}` is left out: a host's changelog may not date its releases.
         "changelog.md": {"placeholders": ("{{version}}", "{{notes}}")},
    +    # `release --check` shows this section beside the version it proposes.
    +    "direction.md": {"headings": ("Next major release",)},
         # The board's plan hint counts the paths this section names.
         "plan.md": {"headings": ("Files to change",)},
         # The report's scorecard, spend and indicators views (`retro.render_report()`); the next
    @@ -15379,7 +15448,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
         a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
         words = severities(home, cfg)
    -    fixing = {f for r in a["open"] for f in r.get("fixes") or []}
    +    # As Next up holds its seed: a fix that has shipped is being built until close retires it.
    +    fixing = {f for r in a["holding"] for f in r.get("fixes") or []}
         bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
         a["bugs"] = bugs_summary(bugs, words, date.fromisoformat(a["today"]))
         a["setup"] = setup_nudge(root)

### Call 8

Command:
    git diff main -- skills plugins/factory/scripts plugins/factory/agents plugins/factory/skills guide templates README.md docs/FEATURES.md docs/PROCESS.md plugins/factory/README.md
Exit: 0
Output:
    -**A release is recommended only when it is due**: `■ Release due` names why (a major change,
    +**A release is recommended only when it is due**: `■ Release due` names why (a breaking change,
     `release.due_after_changes` changes of minor impact or higher, or the oldest unreleased close
     `release.due_after_days` old). Below that, the `Unreleased` line says `not due` and how far off
     it is; `/sdlc:release` still works whenever the person chooses. A release waiting on its pull request
    diff --git a/templates/direction.md b/templates/direction.md
    index 821836ae6..53d782819 100644
    --- a/templates/direction.md
    +++ b/templates/direction.md
    @@ -67,8 +67,9 @@ from one retrospective to the next until a retrospective strikes it: `- ~~I<n>.

     ## Next major release

    -<What the next release that changes what its users do would contain, and why it is major (see the
    -`impact:` table in the process doc). "None planned" is an answer.>
    +<What would make the next major release: the new direction, or the body of capability that changes
    +how the product is used, and the milestones it waits on. A major is a person's decision, never added
    +up from the changes' impacts. "None planned" is an answer.>

     ## Dropped findings

### Call 9

Command:
    mkdir -p "$TMPDIR/b546" && cat > "$TMPDIR/b546/e2e.sh" <<'EOF'
    set -eu
    S="$1/scripts/sdlc.py"
    R=$(mktemp -d "$TMPDIR/b546/repo.XXXXXX")
    cd "$R"
    git init -q -b main
    git config user.name t; git config user.email t@example.invalid
    mkdir -p .sdlc/work
    printf '{\n  "name": "demo",\n  "version": "1.2.3"\n}\n' > pkg.json
    printf '[release]\nversion_files = ["pkg.json"]\n' > .sdlc/config.toml
    printf '# Direction\n\n## Next major release\n\nNone planned\n\n## Dropped findings\n' > .sdlc/DIRECTION.md
    git add -A; git commit -qm init; git tag -a v1.2.3 -m v1.2.3
    close() { # name impact title
      d=.sdlc/work/$1; mkdir -p $d
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nimpact: %s\nstage: shipped\ncreated: 2026-10-01\nupdated: 2026-10-02\nidea:\n---\n\n# %s — %s\n\n## Problem\n\nReal prose.\n' "${1%%-*}" "${1#*-}" "$2" "${1%%-*}" "$3" > $d/intent.md
      echo x > "${1#*-}.txt"; git add -A; git commit -qm "ship $1"; git rm -rq $d; git commit -qm "Close $1"
    }
    close 002-drop-export major "Drop the old export"
    close 003-add-totals minor "Add totals"
    close 004-new-removal breaking "Rename a key"
    echo "== status"; uv run --quiet --script "$S" status | grep -iE 'release|breaking|major' || true
    echo "== check"; uv run --quiet --script "$S" release --check
    echo "== low version"; uv run --quiet --script "$S" release --check --version 1.2.3 | grep -A3 '"refusals"' || true
    echo "== major"; uv run --quiet --script "$S" release --check --version 3.0.0 | grep -E '"(next|bump)"|"refusals"'
    echo "== release"; uv run --quiet --script "$S" release
    echo "== tag"; git tag -l --format='%(contents)' v1.3.0
    echo "== commit"; git log -1 --format=%B
    # ship refusal
    git checkout -q -b 005-x
    d=.sdlc/work/005-x; mkdir -p $d
    printf -- '---\nid: 005\nslug: x\ntier: 1\nimpact: major\nstage: build\ncreated: 2026-10-01\nupdated: 2026-10-02\nidea:\norigin: self\n---\n\n# 005 — X\n\n## Problem\n\nReal.\n\n## Outcome\n\nReal.\n\n## Approach\n\nReal.\n' > $d/intent.md
    git add -A; git commit -qm wip
    cp $d/intent.md ../before.md
    echo "== ship major"; uv run --quiet --script "$S" ship 005 && echo rc=0 || echo rc=$?
    cmp $d/intent.md ../before.md && echo unchanged
    EOF
    bash "$TMPDIR/b546/e2e.sh" "$PWD"
Exit: 0
Output:
    **Other changes**

    - 003 Add totals (minor)

    == commit
    Release 1.3.0

    **Breaking changes**

    - 002 Drop the old export (breaking)
    - 004 Rename a key (breaking)

    **Other changes**

    - 003 Add totals (minor)

    == ship major
    ⚠  005-x/intent.md: `impact: major` is now `impact: breaking`: write that, and re-run. A major version is the person's to name at release (/sdlc:release X.0.0), never a change's. Not stamping.
    rc=1
    unchanged

### Call 10

Command:
    grep -rniw 'major' skills plugins/factory/skills plugins/factory/agents plugins/factory/README.md README.md docs/FEATURES.md docs/PROCESS.md; grep -n -iw 'major\|breaking\|next_major' docs/REFERENCE.md; grep -rn -w 'major' plugins/factory/scripts scripts/board.py scripts/sdlc.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:10870:IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(breaking|major|minor|patch|none)\b")
    scripts/sdlc.py:194:# `run_records.impact_now()` reads the `major` an older change recorded as `breaking`.
    scripts/sdlc.py:315:        # Goals, milestones and the next major release, which /sdlc:retro rewrites each run.
    scripts/sdlc.py:366:    # When `status` says a retrospective is due. A major release always makes one due.
    scripts/sdlc.py:6989:            f"`impact: {run_records.impact_now(impact)}`: write that, and re-run. A major version "
    scripts/sdlc.py:9288:# counts as a `minor`, `none` is listed in a release but never bumps it, and a major version is
    scripts/sdlc.py:9425:    a major version, whatever the impacts: that one is a person's decision (546)."""
    scripts/sdlc.py:9430:    major, minor, patch = _semver(version)
    scripts/sdlc.py:9432:        return part, f"{major}.{minor + 1}.0"
    scripts/sdlc.py:9433:    return part, f"{major}.{minor}.{patch + 1}"
    scripts/sdlc.py:10084:    """The direction doc's *Next major release*, `{path, text}` as written, which release's person
    scripts/sdlc.py:10088:        text = _section(_direction_text(home, cfg), "Next major release")
    scripts/sdlc.py:11738:    one (or since the start, with none yet), or any release in that range that raised the major
    scripts/sdlc.py:11745:    def major(tag: str, unit: str | None) -> int | None:
    scripts/sdlc.py:11746:        # A tag template without {version} names no version: no major rule, only the count.
    scripts/sdlc.py:11759:        # major release.
    scripts/sdlc.py:11762:        before = major(own[i - 1], t["unit"]) if i > 0 else None
    scripts/sdlc.py:11763:        now = major(t["tag"], t["unit"])
    scripts/sdlc.py:11765:            why.append(f"major release {t['tag']}")
    scripts/sdlc.py:13611:    "direction.md": {"headings": ("Next major release",)},

### Call 11

Command:
    git diff main --stat -- tests; git diff main -U0 -- tests | grep -E '^\+def test_' 
Exit: 0
Output:
    +def test_the_bug_count_leaves_out_what_a_shipped_change_fixes(
    +def test_an_impact_major_left_in_flight_lands_as_breaking(tmp_path, capsys) -> None:
    +def test_a_wrapped_line_opening_with_an_id_is_its_items_own_text(wrapped: str) -> None:
    +def test_an_impact_major_in_history_reads_as_breaking(tmp_path: Path, capsys) -> None:
    +def test_the_highest_impact_decides_and_none_makes_a_major(version, impacts, bump, nxt):
    +def test_a_major_version_is_the_one_the_person_names(
    +def test_check_shows_the_next_major_release_the_direction_doc_plans(
    +def test_the_notes_lead_with_the_breaking_changes(impacts, github, notes) -> None:
    +def test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog(
    +def test_one_breaking_change_is_due_alone() -> None:
    +def test_a_late_breaking_change_joins_the_breaking_ones(
    +def test_a_late_change_after_breaking_ones_alone_gets_its_own_heading() -> None:
    +def test_the_next_major_release_is_shown_and_no_part_of_the_yes(
    +def test_a_breaking_change_bumps_a_unit_as_a_minor(tmp_path: Path) -> None:
    +def test_the_next_major_release_is_shown_once_for_the_repo(tmp_path: Path, capsys) -> None:
    +def test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due(tmp_path: Path) -> None:
    +def test_a_breaking_change_is_counted_as_itself(tmp_path: Path, monkeypatch, written) -> None:
    +def test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands(
    +def test_a_shipped_changes_old_major_is_no_problem(tmp_path: Path) -> None:
    +def test_an_override_direction_without_next_major_release_is_breaking(

### Call 12

Command:
    uv run --group dev pytest tests/test_archive.py tests/test_autopilot.py tests/test_bugs.py tests/test_land.py tests/test_metrics.py tests/test_release.py tests/test_release_pull_request.py tests/test_release_units.py tests/test_retro.py tests/test_sdlc.py tests/test_setup_lifecycle.py -q -k "impact_major or change_risk or bug_count or wrapped_line or highest_impact or major_version or next_major or notes_lead or breaking or ship_refuses_major or old_major or next_major_release" 2>&1 | tail -20
Exit: 0
Output:
    ......................................................                   [100%]
    54 passed, 2125 deselected in 74.42s (0:01:14)

### Call 13

Command:
    grep -n 'impact\b.*major\|=major\|=breaking\|--impact' tests/test_train.py | head; grep -n 'def test_' tests/test_train.py | grep -i impact
Exit: 0
Output:
    1140:    """275 R3: `--impact <NNN>=<part>` is stored on that change's train entry; one equal to the
    1150:        impacts=["001=breaking", "2=minor"],
    1178:        (["001=major"], "isn't one of breaking, minor, patch, none"),
    1181:        (["001=breaking", "1=patch"], "two impacts"),
    1206:        impacts=["001=breaking", "001=breaking"],
    1133:def test_factory_impacts_match_sdlcs() -> None:
    1139:def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
    1161:def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    1184:def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(

### Call 14

Command:
    uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_autopilot.py tests/test_feature_map.py -q -k "impact or risk or feature or surface" 2>&1 | tail -5
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed, 841 deselected in 16.26s

### Call 15

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }

### Call 16

Command:
    bash "$TMPDIR/b546/e2e.sh" "$PWD"
Exit: 0
Output:
    **Other changes**

    - 003 Add totals (minor)

    == commit
    Release 1.3.0

    **Breaking changes**

    - 002 Drop the old export (breaking)
    - 004 Rename a key (breaking)

    **Other changes**

    - 003 Add totals (minor)

    == ship major
    ⚠  005-x/intent.md: `impact: major` is now `impact: breaking`: write that, and re-run. A major version is the person's to name at release (/sdlc:release X.0.0), never a change's. Not stamping.
    rc=1
    unchanged

### Call 17

Command:
    uv run --group dev pytest tests/test_archive.py tests/test_autopilot.py tests/test_bugs.py tests/test_land.py tests/test_metrics.py tests/test_release.py tests/test_release_pull_request.py tests/test_release_units.py tests/test_retro.py tests/test_sdlc.py tests/test_setup_lifecycle.py -q -k "impact_major or change_risk or bug_count or wrapped_line or highest_impact or major_version or next_major or notes_lead or breaking or ship_refuses_major or old_major or next_major_release"
Exit: 0
Output:
    ......................................................                   [100%]
    54 passed, 2125 deselected in 15.89s

### Call 18

Command:
    uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_autopilot.py tests/test_feature_map.py -q -k "impact or risk or feature or surface"
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed, 841 deselected in 16.22s

