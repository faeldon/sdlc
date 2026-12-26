# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: da84fdd8-cd7e-4bef-aef0-e655305c5474
Task: rework

### Call 1

Command:
    cat .sdlc/work/569-builder-lays-out-light-review/reviews/round-1/verified.md | head -60; grep -n "def panel_reading\|def _apply_panel\|REFUSED_ABSENT\|def skippable_reviewers\|def base_config" plugins/factory/scripts/factory.py
Exit: 0
Output:
    - KEPT: security: C1: plugins/factory/scripts/factory.py:3192: `panel_reading()` takes `before` and the run's reviewers from the change's own `cfg`, but takes the floor and the skippable set from the base config. A change that sets `[light]

    ## Notes
    I read `panel_reading()`, `_apply_panel()`, `light_reviewers()`, `skippable_reviewers()` and `base_config()`. I ran nothing. The fix and the new test in `tests/test_factory_depth.py` are the ones the change proposes: refuse every skip when
    1469:def skippable_reviewers(cfg: dict, tier: int | None) -> list[str]:
    1485:def base_config(root: Path) -> dict:
    3118:REFUSED_ABSENT = "not in the light panel"
    3121:def panel_reading(root: Path, folder: Path, cfg: dict, first: int, tier: int | None) -> dict:
    3155:            else REFUSED_ABSENT
    3171:def _apply_panel(run: dict, reading: dict | None) -> None:

### Call 2

Command:
    sed -n 1455,1500p plugins/factory/scripts/factory.py; sed -n 3105,3195p plugins/factory/scripts/factory.py
Exit: 0
Output:
            run["panel"] = {"skipped": [], "refused": [], "why": None, "before": None}
            return
        run["panel"] = reading
        gone = {s["role"] for s in reading["skipped"]}
        run["reviewers"] = [r for r in run["reviewers"] if r not in gone]


    def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
        """The rounds, their problems and the run's depth, each round's `complete` judged against the
        reviewers that depth expects, the UI reviewers among them when they join (`ui_review()`) and
        the docs reviewer when it does (`docs_review()`), and
        its `start` whether a restart or the upgrade starts a run there; and the newest restart
        (`restart`, or None) and the upgrade (`upgrade`, or None), whose round starts the run, the
        newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
        (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
        `UNRUN_CHANGED`); and at the light depth the panel its builder laid out (`panel`,
        `panel_reading()`, 569), its skipped reviewers out of `reviewers` before the joining ones
        are added, so every reader of the run's reviewers sees one panel."""
        unrun, forged = unrun_replies(root, folder)

### Call 3

Command:
    grep -n "def _panel_round\|def _skip_record\|def _kept_light\|def _tests_only\|REFUSED_\|def test_.*skip\|def test_.*panel\|def test_.*floor" tests/test_factory_depth.py
Exit: 0
Output:
    970:def _panel_round(root: Path, n: int, *lines: str, record: bool = True) -> None:
    979:def _tests_only(tmp_path: Path, tier: int = 1, stage: str = "build") -> Path:
    986:def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
    1000:def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:
    1017:def test_a_host_s_light_list_is_its_whole_panel(tmp_path, capsys) -> None:
    1031:def test_a_panel_that_can_t_be_read_runs_today_s(tmp_path, capsys, case) -> None:
    1062:def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:
    1073:def _kept_light(root: Path, n: int, *roles: str) -> None:
    1081:def test_a_later_report_s_skips_are_never_read(tmp_path, capsys) -> None:
    1110:def test_a_skipped_panel_judges_beyond_against_the_panel_before_skips(tmp_path, capsys) -> None:
    1124:def _skip_record(root: Path, n: int, text: str) -> None:
    1133:def test_an_answered_round_narrows_from_the_skipped_panel(tmp_path, capsys, monkeypatch):
    1156:def test_a_resolved_conflict_s_landing_runs_the_panel_before_skips(tmp_path, capsys) -> None:
    1170:def test_the_build_question_names_what_the_builder_may_skip(tmp_path, capsys) -> None:
    1187:def test_the_run_digest_holds_what_the_builder_may_skip(tmp_path) -> None:
    1213:def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):

### Call 4

Command:
    sed -n 940,1062p tests/test_factory_depth.py
Exit: 0
Output:
            _panel_round(root, 1, SKIP_BEHAVIOUR, "- SKIP REVIEW: behaviour\n")
            assert record.read_text(encoding="utf-8").startswith("UNREAD: ")
        else:
            _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
            _panel_round(root, 1)
        out = _verdicts(root, capsys)
        # The base's config left in the checkout is in the diff, so `docs` joins by its rule.
        today = ["code", "behaviour", *(["docs"] if case == "nothing skippable" else [])]
        assert (out["depth"], out["missing"]) == ("light", today), case
        assert out["panel"]["skipped"] == [], case
        said = {
            "no record": "no build/round-1.panel.md",
            "unvouched": "isn't vouched",
            "unread": "didn't read",
            "nothing skippable": "nothing in this run's light panel",
        }
        assert said[case] in out["panel"]["why"], out["panel"]["why"]


    def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:

### Call 5

Command:
    grep -n "^LISTED\|^def _change\|^def _on_base" tests/test_factory_depth.py; sed -n "$(grep -n '^def _on_base' tests/test_factory_depth.py | cut -d: -f1),+20p" tests/test_factory_depth.py; sed -n "$(grep -n '^def _change' tests/test_factory_depth.py | cut -d: -f1),+30p" tests/test_factory_depth.py; grep -n "^LISTED" -A4 tests/test_factory_depth.py
Exit: 0
Output:
        config = root / ".sdlc" / "factory.toml"
        _git(root, "checkout", "-q", "main")
        config.write_text(factory_toml, encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "factory.toml")
        _git(root, "checkout", "-q", NAME)
        config.write_text(factory_toml, encoding="utf-8")


    def test_a_tier_2_light_round_includes_the_test_reviewer(tmp_path, capsys) -> None:
        """R1, R2, R3, R7: a Tier 2's light rounds expect the test reviewer; a Tier 1's, or one whose
        tier won't read, don't; `start` names the same list for the run's one question."""
        both = ["code", "behaviour"]
        for tier, want in ((2, ["code", "test", "behaviour"]), (1, both), ("", both)):
            root = _light_round(tmp_path / f"tier-{tier or 'none'}", tier)
            out = _verdicts(root, capsys)
            assert (out["depth"], out["missing"], out["limit"]) == ("light", [*want, "docs"], 2), tier
            _, start = _run(capsys, factory.cmd_start, root, "008", "build")
    sed: 1: ",+30p
    ": invalid command code ,

### Call 6

Command:
    grep -n "def _change\|^LISTED\|LISTED =" tests/test_factory_depth.py tests/*.py | head; 
Exit: 0
Output:
    tests/test_factory_depth.py:746:DOCS_LISTED = LISTED + '\n[docs]\ncontext = ["README.md"]\n'
    tests/factory_helpers.py:104:def _change(
    tests/factory_helpers.py:250:LISTED = '[review]\nsensitive = ["src/secret/"]\n'
    tests/test_board.py:84:def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    tests/test_decision_alternatives.py:28:def _change(tmp_path: Path) -> Path:
    tests/test_evidence_record.py:2538:LISTED = (
    tests/test_factory_depth.py:746:DOCS_LISTED = LISTED + '\n[docs]\ncontext = ["README.md"]\n'
    tests/test_factory_seed.py:857:def _change_of(root: Path, name: str) -> tuple[Path, Path]:
    tests/test_git_reads.py:61:def _change(root: Path, name: str, files: dict[str, str] | None = None) -> Path:
    tests/test_indicators.py:364:def _change(*paths: str) -> list:

### Call 7

Command:
    sed -n 104,150p tests/factory_helpers.py
Exit: 0
Output:
    def _run(capsys, fn, *args) -> tuple[int, dict]:
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
        folder.mkdir(parents=True, exist_ok=True)
        body = "".join(f"- CHANGE: {c}\n" for c in changes)
        tail = EVIDENCE if role == "behaviour" else ""
        text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
        (folder / f"{role}.md").write_text(text, encoding="utf-8")
        if role == "behaviour":
            _recorded(folder / f"{role}.md")


    # What a builder report and a behaviour check end with: each command it cites, on a `$ ` line.
    # The output and `exit:` after it are a reply's old form, never read (evidence.py, 244): the
    # verdict comes from the session's own record, which `_recorded()` writes.

### Call 8

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer
Exit: 1
Output:
        def test_a_change_that_drops_the_base_floor_can_skip_no_reviewer(tmp_path, capsys) -> None:
            """569 R4: the change's own `[light] reviewers = ["behaviour"]` drops the base branch's floor,
            `code`, so its builder's skip of `behaviour` is refused with its fixed why and the run never
            stands with no reviewer."""
            root = _tests_only(tmp_path)
            own = root / ".sdlc" / "factory.toml"
            own.write_text('[light]\nreviewers = ["behaviour"]\n', encoding="utf-8")
            _panel_round(root, 1, SKIP_BEHAVIOUR)
            out = _verdicts(root, capsys)
    >       assert out["depth"] == "light" and "behaviour" in out["reviewers"], out["reviewers"]
    E       AssertionError: ['docs']
    E       assert ('light' == 'light'
    E
    E           light and 'behaviour' in ['docs'])

    tests/test_factory_depth.py:1039: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer
    1 failed in 0.22s

### Call 9

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.24s

### Call 10

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer 2>&1 | grep -E "^E |passed|failed"
Exit: 0
Output:
    E       AssertionError: ['docs']
    E       assert ('light' == 'light'
    E
    E           light and 'behaviour' in ['docs'])
    1 failed in 0.27s

### Call 11

Command:
    git grep -n "not in the light panel\|in \[light\] reviewers\"\|REFUSED_" -- docs README.md plugins/factory/README.md plugins/factory/agents plugins/factory/skills .sdlc/work/569-builder-lays-out-light-review/spec.md .sdlc/work/569-builder-lays-out-light-review/plan.md; cat .sdlc/work/569-builder-lays-out-light-review/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    ## Built

    R15's `by_panel` reads each window change's records through `run_records.pipeline_counts()`, as
    `_pipeline()` already does for the same changes, so a retrospective now reads them twice. Fine for
    a window's few dozen changes; left as it is rather than threading one reading through both.

    - [ ] `scripts/retro.py`: read each closed change's `pipeline_counts()` once per retrospective
      and hand it to both `_pipeline()` and the escape rate's `by_panel`, instead of reading it in
      each.

### Call 12

Command:
    grep -n "Deviations" -A30 .sdlc/work/569-builder-lays-out-light-review/plan.md | grep -n "R4" ; grep -rn "refused\b" plugins/factory/agents/builder.md plugins/factory/README.md | grep -i "skip" | head
Exit: 0
Output:
    6:115-- R4: a skip of a reviewer that is in no list the run expects (`security` at light depth, `test`

### Call 13

Command:
    sed -n 113,122p .sdlc/work/569-builder-lays-out-light-review/plan.md; grep -n "SKIP REVIEW\|skip either\|lays out the panel" plugins/factory/README.md plugins/factory/agents/builder.md
Exit: 0
Output:
      (None without one); the skips that *stood* come from the run's last `runs/step.md` `SKIPPED:`
      lines, since the record holds refused skips too and the retrospective can't rebuild the floor.
    - R4: a skip of a reviewer that is in no list the run expects (`security` at light depth, `test`
      at Tier 1) is refused too, `not in the light panel`, so nothing the builder writes goes unshown.
    - R1: `- SKIP REVIEW: none` (or `n/a`) is read as no line, as `- UNTESTABLE: none` is, never as
      an unreadable list; and a reason with no separator after the reviewer is unreadable too, so a
      word the reviewer's name runs into is never taken as one.
    - R13: the build preview's light line names the skippable reviewers too (`less any of behaviour
      its builder skips`), so the dialog's preview and its details never disagree.
    plugins/factory/README.md:789:  never the depth. **The builder lays out the panel.** With `[light] reviewers` unset, the run's
    plugins/factory/README.md:791:  reviewers added to `code`, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the run's
    plugins/factory/README.md:1405:                                           # builder report may skip either, with a reason; set,
    plugins/factory/agents/builder.md:333:need is one line, `- SKIP REVIEW: <reviewer>: <why>`, the why saying what in the diff makes that
    plugins/factory/agents/builder.md:334:review needless (`- SKIP REVIEW: behaviour: only README prose and a test's fixture changed`). The

### Call 14

Command:
    sed -n 786,800p plugins/factory/README.md
Exit: 0
Output:
      either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
      reads the tests against the spec's numbered requirements, each only when the full depth runs it:
      a Tier 1's light rounds run the code and behaviour reviewers. The tier picks the reviewers,
      never the depth. **The builder lays out the panel.** With `[light] reviewers` unset, the run's
      first builder report (a restart's or an upgrade's first round, for its run) may leave out the
      reviewers added to `code`, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the run's
      light rounds then run without them. The script writes the lines into a vouched
      `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
      a later report's lines, a run at the full depth, and a skip of `code`, of any reviewer a set
      `[light] reviewers` lists, or of `docs`, `ui` and `ux`, which join by their own rules, change
      nothing, and a list that won't read leaves the whole panel. The build question names what can be
      skipped, the board's review step and the landing's question name each skip with its reason,
      and a resolved conflict's landing round runs the panel before skips. A light run whose last
      light round keeps changes only to docs (files the docs
      reviewer reads, from the base branch's `[docs]`) gets one docs-only round, when

### Call 15

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or answered_round or resolved_conflict or full_run_never"
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 75 deselected in 2.52s

### Call 16

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 17

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    495 files already formatted

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py accept 569
Exit: 0
Output:
        },
        {
          "name": "The build skill quotes the question's skip clause",
          "command": "f=plugins/factory/skills/build/SKILL.md && grep -qF 'less any of <skippable> its' \"$f\" && grep -qF \"builder's first report skips with a reason, plus one docs-only round\" \"$f\"",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe",
      "problems": [],
      "warnings": []
    }

### Call 19

Command:
    git grep -n "joins by its own rule\|leaves out a reviewer the base" -- docs README.md plugins/factory/README.md plugins/factory/agents
Exit: 0
Output:
    plugins/factory/README.md:796:  nothing, nor does any skip while the change's own `factory.toml` leaves out a reviewer the base

### Call 20

Command:
    sed -n 328,342p plugins/factory/agents/builder.md
Exit: 0
Output:
      - WHY: it is judged by eye, and the repo has no screenshot check
    ```

    **The light review your diff needs.** When the prompt for a run's first round (round 1, or a
    restart's or an upgrade's) names reviewers you may leave out, each one this diff's review doesn't
    need is one line, `- SKIP REVIEW: <reviewer>: <why>`, the why saying what in the diff makes that
    review needless (`- SKIP REVIEW: behaviour: only README prose and a test's fixture changed`). The
    script reads these lines from the run's first report alone, and only at the light depth: a later
    round's lines are never read, a diff that touches a sensitive path runs every reviewer, and a skip
    of a floor reviewer (`code`, or any the host's `[light] reviewers` lists) or of one that joins by
    its own rule (`docs`, `ui`, `ux`) is refused. A line with no reason, or naming no reviewer, leaves
    the whole panel. Leaving a reviewer in costs a review; leaving one out wrongly costs an escape, so
    when unsure write no line. Each skip is shown to the person, with its reason.

    **End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/569-builder-lays-out-light-review/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

