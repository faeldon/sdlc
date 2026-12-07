# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0a26096e-755c-4e07-8fd7-2381e8320eb8
Task: build

### Call 1

Command:
    ls -R .sdlc/work/307-retro-figure-gaps && cat .sdlc/work/307-retro-figure-gaps/decision-1.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - UNDONE: A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory has a `decision.md`, so `factory_records.spec_counts()` gives a dict (with `draft: None`), never None, and R8's fallback to `hand_spec_counts()` doesn't
    - UNDONE: `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who re-ticks such a line with autopilot's same answer
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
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
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening

### Call 2

Command:
    W=.sdlc/work/307-retro-figure-gaps; cat $W/build/round-3.restart.md $W/decisions.md; cat $W/plan.md; grep -n "R8\|R9\|R10" $W/spec.md
Exit: 0
Output:
    - R8 `test_a_hand_spec_with_a_recorded_hash_gets_drift`; R9
      `test_a_hand_spec_without_its_approved_text_has_no_drift`; R10
      `test_spec_view_reads_a_hand_specs_drift_from_history`.
    - R11 `test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line`; R12
      `test_retro_autonomy_counts_autopilot_overturns`; R13 `test_retro_says_what_autonomy_cannot_count`
      unchanged; R14 `test_autonomy_text_names_autopilot_overturns`; R15
      `test_autopilot_note_line_copy_matches`.
    - R16 `test_the_scan_tells_every_run_reads_from_branch_reads`; R17 the three existing scan tests;
      R18 `test_surface_keys_say_when_they_are_read`.

    ## Rollback

    `git revert` undoes all of it. What it doesn't: a `spec_hash:` line `mark-spec` wrote into an
    open change's `intent.md` stays there (harmless: nothing else reads the key; delete the line by
    hand), and the blobs `hash-object -w` wrote stay unreferenced until `git gc` prunes them. A
    `Close` commit's `Sdlc-Spec` drift fields already written stay in history, as every trailer does.
    42:8. **R8.** For a Tier 2 change with no spec-writer draft (`factory_records.spec_counts()` returns None) and a `spec_hash:` line, close's `Sdlc-Spec` line is built as follows (`sdlc.hand_spec_counts()`):
    48:9. **R9.** A hand spec whose ids differ and whose blob no longer exists leaves the drift fields out, never writes 0, and never fails the close. A hand spec with no `spec_hash:` writes exactly today's line: `requirements=` and `model=hand
    49:10. **R10.** When a closed Tier 2 change's `Close` commit has no `Sdlc-Spec`, the retrospective's history path in `spec_view()` uses the same `hand_spec_counts()` at the change's own commit. That gives `source: history` rows the same dri
    116:- **Writes before a WAIT.** No new exception: the edit to `intent.md` comes after the yes. The object written by `hash-object -w` is an unreferenced blob, as ship's deep-diff rounds already write. It dirties no checkout and `git gc` may

### Call 3

Command:
    git diff scripts/closing.py scripts/metrics.py scripts/factory_records.py && grep -n "hand_spec_counts\|def spec_counts" -r scripts tests | head -40
Exit: 0
Output:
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
    scripts/closing.py:423:    hand gets its drift from `sdlc.hand_spec_counts()` (307)."""
    scripts/closing.py:431:            counts = sdlc.hand_spec_counts(main, branch, folder)
    scripts/retro.py:1148:    own commit by close's own `spec_counts()`, else `sdlc.hand_spec_counts()` for a spec written
    scripts/retro.py:1168:                    counts = sdlc.hand_spec_counts(home, rec["sha"], folder)
    scripts/sdlc.py:2492:# `hand_spec_counts()` reads back at close and in the retrospective.
    scripts/sdlc.py:2498:def hand_spec_counts(home: Path, ref: str, folder: str) -> dict | None:
    scripts/factory_records.py:1027:def spec_counts(show, listing) -> dict | None:
    tests/test_retro.py:3519:    `spec_hash:` blob gives (`hand_spec_counts()`), 0 when it is the landed spec; one with no

### Call 4

Command:
    sed -n 1020,1110p scripts/factory_records.py; sed -n 2485,2550p scripts/sdlc.py; sed -n 1140,1185p scripts/retro.py; grep -n "def spec_line" -A50 scripts/metrics.py | head -70
Exit: 0
Output:
    1863-        escalating = [d for d in decisions if d.get("escalate")]
    1864-        cited = {
    1865-            d.get("rel") for d in escalating if ids & set(REQ_WORD_RE.findall(d.get("said") or ""))
    1866-        }
    1867-        restarts = counts.get("restarts") or []
    1868-        fields["escalations"] = len(escalating)
    1869-        fields["escalations_cited"] = len(cited)
    1870-        fields["restarts"] = len(restarts)
    1871-        fields["restarts_cited"] = sum(1 for archive in restarts if archive in cited)
    1872-    return f"Sdlc-Spec: {_pairs(fields)}"
    1873-
    1874-
    1875-def landed_unreviewed(summary: dict, tip: dict | None) -> None:
    1876-    """`unreviewed=` from the branch tip's `Sdlc-Landed` set on `summary`'s totals, as a count or
    1877-    `unknown`: only for a change a landing made, whose tip has the field. Anything else is left
    1878-    out, never guessed: measuring never refuses."""
    1879-    landed = (tip or {}).get("landed")
    1880-    if not isinstance(landed, dict) or landed.get("by") not in ("auto", "person", "autopilot"):
    1881-        return
    1882-    value = landed.get("unreviewed")

### Call 5

Command:
    grep -n "hand_spec\|spec_hash\|mark.spec" tests/test_archive.py tests/test_modules.py tests/test_retro.py | head -30; grep -n "hand\b\|hand_spec\|spec_hash\|mark-spec" docs/REFERENCE.md | head -30
Exit: 0
Output:
    770:being written, by hand or in the factory's rounds), **Ready** (built and checked, nothing committed:
    772:hand whose review is written or whose gate is green), **Landing** (being shipped by hand, or
    782:`/sdlc-factory:decide`, each gate reason by a current green hand gate) moves to Ready, badged
    789:hand moves on from its `stage:` line by what it has touched: to Building once its branch or worktree
    791:its gate run by hand is green on the build as it stands (below), never while that record is current
    850:on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    901:**The gate, run by hand.** `sdlc.py gate NNN` runs the base branch's `[commands] check` (never the
    920:git common dir, outside every worktree, and the factory reads a green hand gate only while a line
    921:there vouches for it, so a `build/gate.md` written by hand clears nothing; `sdlc.py gate` refuses
    928:the hand gate shares the factory's gate slots (`gate_jobs`, read from the base branch's
    929:`.sdlc/factory.toml`, 1 by default), so a hand gate and the factory's gates never run more checks
    930:at once than that. A hand gate that finds every slot taken prints `NNN-slug: waiting for a gate
    1047:  change removed by hand before it reaches `main` frees its number; one dropped with `/sdlc:drop`
    1277:in hand. A bad entry is reported, and blocks a release, rather than raised. Without the file nothing
    1331:folder; so a change the factory built and the person shipped by hand is `factory`. Each of
    1339:`missing_because`: a hand-built change has no dollars and is counted `built by hand`, never $0.
    1341:*Speed* section holds a *By way of building* table of these, columns *Factory*, *By hand* and
    1411:from a list kept by hand, with the factory's skills and `factory.py` commands (`plugin:
    1526:window, however long ago it landed. `factory` and `by_hand` say how many of each closed; a change
    1527:built by hand (no `decision.md`) is in no other figure, never a zero. Every figure carries `n`, the

### Call 6

Command:
    git diff docs/REFERENCE.md; sed -n 2840,2975p tests/test_archive.py
Exit: 0
Output:
        assert code == 0, out
        assert _spec_line(root) == "Sdlc-Spec: requirements=2 model=hand"
        assert "spec=failed" not in _git(root, "log", "-1", "--format=%B", "main")


    def test_a_spec_line_that_fails_never_stops_close(tmp_path, gh, capsys, monkeypatch) -> None:
        """240 R5: a raise costs the line alone, and the coverage says `spec=failed`."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        root = _repo(tmp_path)
        name = _tier2_shipped(root, FACTORY_FILES)

        def broken(*_):
            raise RuntimeError("a record shape nobody planned for")

        monkeypatch.setattr(sdlc.factory_records, "spec_counts", broken)
        code, out = _close(root, capsys, "001")
        assert code == 0 and not _on_main(root, name), out
        body = _git(root, "log", "-1", "--format=%B", "main")
        assert "Sdlc-Spec" not in body and "Sdlc-Runtime:" in body
        assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" spec=failed")

### Call 7

Command:
    grep -n "^FACTORY_FILES" -A12 tests/test_archive.py; sed -n 3510,3570p tests/test_retro.py
Exit: 0
Output:
        "drift_ids": "R2", "untestable": 1, "escalations": 2, "escalations_cited": 1, "restarts": 1,
        "restarts_cited": 1,
    }  # fmt: skip
    REVISED_ONLY = {
        **FAILED_EVERYWHERE, "requirements": 3, "revisions": 1, "drift": 0, "drift_reqs": 0,
        "untestable": 0, "escalations": 0, "escalations_cited": 0, "restarts": 0, "restarts_cited": 0,
    }  # fmt: skip
    REVISED_ONLY.pop("drift_ids")


    def _spec_window(root: Path) -> None:
        _close(root, "001-keep-one-draft", tier=2, trailers=(_spec_trailer(**REVISED_ONLY),))
        _close(root, "002-draft-titles", tier=2, trailers=(_spec_trailer(**FAILED_EVERYWHERE),))
        _close(root, "003-draft-dates", tier=2,
               trailers=(_spec_trailer(requirements=4, model="hand"),))  # fmt: skip
        _close(root, "004-draft-tags", tier=1)
        _close(root, "005-draft-notes", tier=2)


    def test_spec_figures_by_group(tmp_path: Path) -> None:

### Call 8

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history 2>&1 | tail -15
Exit: 0
Output:
                {"name": "003-unmarked", "source": "history", "requirements": 2, "model": "hand"},
                {"name": "004-built", "source": "history", "requirements": 2, "model": "hand",
                 "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "untestable": 0, "escalations": 0,
                 "escalations_cited": 0, "restarts": 0, "restarts_cited": 0},
            ]  # fmt: skip
    E       AssertionError: assert [{'name': '00... 'hand', ...}] == [{'name': '00... 'hand', ...}]
    E
    E         At index 3 diff: {'name': '004-built', 'source': 'history', 'requirements': 2, 'model': 'hand', 'untestable': 0, 'escalations': 0, 'escalations_cited': 0, 'restarts': 0, 'restarts_cited': 0} != {'name': '004-built', 'source': 'his
    E         Use -v to get more diff

    tests/test_retro.py:3542: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift
    FAILED tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history
    2 failed in 4.49s

### Call 9

Command:
    grep -n "drift\` is the lines added" -A2 docs/REFERENCE.md; grep -n "hand_spec_counts" tests/test_modules.py scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:2492:# `hand_spec_counts()` reads back at close and in the retrospective.
    scripts/sdlc.py:2498:def hand_spec_counts(home: Path, ref: str, folder: str) -> dict | None:
    scripts/sdlc.py:2524:    `hand_spec_counts()` draft is merged in, so a spec written with `/sdlc:spec` that the factory
    scripts/sdlc.py:2529:    hand = hand_spec_counts(home, ref, folder)

### Call 10

Command:
    grep -n "is the lines added" -B1 -A2 docs/REFERENCE.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    grep -n "spec-draft.md\` and the landed" -B2 -A2 docs/REFERENCE.md
Exit: 0
Output:
    1960-fields out.
    1961-`revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
    1962:added and removed between the approved `runs/spec-draft.md` and the landed `spec.md`, and
    1963-`drift_reqs` the requirements added, removed or reworded, named in `drift_ids`. `untestable` is the
    1964-distinct requirements the builder reports marked `UNTESTABLE`; `escalations` the run's

### Call 12

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_archive.py::test_close_writes_the_spec_line tests/test_archive.py::test_a_spec_line_that_fails_never_stops_close tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed in 21.46s

### Call 13

Command:
    cat .sdlc/work/307-retro-figure-gaps/notes.md
Exit: 0
Output:
    # Notes

    - [ ] A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory has a
      `decision.md`, so `factory_records.spec_counts()` gives a dict (with `draft: None`), never None,
      and R8's fallback to `hand_spec_counts()` doesn't run: its `Sdlc-Spec` keeps `model=hand` with
      no drift even when `mark-spec` recorded a `spec_hash:`. The spec scopes the fallback to
      `spec_counts()` returning None; extending it to `draft is None and not writer` would cover this
      case too.
    - [ ] `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer
      holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who
      re-ticks such a line with autopilot's same answer reads as `overturned`. Rare, and stated in
      the spec's design; a fix would compare after the same placeholder pass, which core can't run.

### Call 14

Command:
    python3 - <<'EOF'
    p='.sdlc/work/307-retro-figure-gaps/notes.md'
    s=open(p).read()
    old=s[s.index('- [ ] A Tier 2 spec'):s.index('- [ ] `autopilot.py`')]
    new=('- [x] A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory now gets\n'
         '  its drift too (round 3, D1: `sdlc.with_hand_spec()` falls back whenever `spec_counts()` has\n'
         '  no writer, keeping the run\'s own fields).\n')
    open(p,'w',newline='\n').write(s.replace(old,new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    148 files already formatted

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 307 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 307 > /tmp/307-check.log 2>&1; echo exit=$?; grep -E "passed|failed" /tmp/307-check.log | tail -3
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b235j58v3). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/0a26096e-7

### Call 18

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_archive.py::test_close_writes_the_spec_line tests/test_archive.py::test_a_spec_line_that_fails_never_stops_close tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 68%]
    .................................                                        [100%]
    105 passed in 106.69s (0:01:46)

### Call 19

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/0a26096e-755c-4e07-8fd7-2381e8320eb8/tasks/b235j58v3.output; for i in $(seq 110); do grep -q "^exit=" $f 2>/dev/null && break; sleep 5; done; cat $f
Exit: 0
Output:
    exit=0
    4950 passed, 30 skipped in 484.66s (0:08:04)
    ✔ Validation passed
    ✔ Validation passed

    [exited with code 0]

