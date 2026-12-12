# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1b9bd6a5-49e2-4af2-a0d9-d5c06dfc6056
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/350-landing-fix-in-own-folder/.sdlc/work/350-landing-fix-in-own-folder && ls -R . && cat intent.md spec.md checks.md decisions.md
Exit: 1
Output:
    In `cmd_land_fix()`'s `--commit`, add to `fixed` the tracked paths changed under the change's
    folder that are its own documents (`checks.md`, `spec.md`, `plan.md`, `intent.md`), leaving out
    the run records; `_amend_record()` already amends the folder into the commit, and `_say_fixed()`
    then says the fix. Reword `_not_already_made()`'s "changed nothing outside the change's folder" to
    match. Add a test in `tests/test_land.py` (or `tests/test_train.py`, in-process) where the fix
    removes a `checks.md` section and the train reaches its gate, and one where only run records
    change and it still stops.
    cat: spec.md: No such file or directory
    cat: checks.md: No such file or directory
    # Decisions

    - [ ] D1 (builder round 1, default): Which documents count as a fix: the four the Approach names, directly in the folder. Going ahead with the four unless told otherwise.
      - OPTION: the four named (`checks.md`, `spec.md`, `plan.md`, `intent.md`) — exact, and a new run record can't be counted by mistake; any other document added later needs adding to the list
      - OPTION: any tracked file in the folder outside `runs/`, `build/`, `reviews/` and `decisions.md` — covers future documents; a new run-record file would read as a fix
      - WHY: the intent's constraint never to count the landing's own records as the fix
    - [ ] D2 (builder round 1, default): Keep `spec.md` in `FIX_DOCS`, but the builder's session still stops at the `runs/edited.md` stop when it edits `spec.md` (it is `WATCHED`: no agent may edit the approved spec), so a landing fix to the sp
      - OPTION: keep `spec.md` as a protected file — no agent edits an approved spec; a spec fix at landing still needs the person
      - OPTION: let a `land-fix` session edit `spec.md` — the intent's outcome holds for the spec too; it weakens the rule that no agent may edit the approved spec
      - WHY: the "no agent edits an approved spec" rule in AGENTS.md outweighs the intent naming `spec.md`

### Call 2

Command:
    cat .sdlc/work/350-landing-fix-in-own-folder/build/round-1.gate.md; git log --oneline -6; git status --short; git diff main...HEAD --stat
Exit: 0
Output:
          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    e5853e5d File 2026-12-13-2
    45a12c25 Close 348-round-gate-narrower
    41c3fca2 The round gate runs only the tests a change can reach
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    df058679 Close 343-idle-and-rest-causes
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/350-landing-fix-in-own-folder/

### Call 3

Command:
    git diff main; cat .sdlc/work/350-landing-fix-in-own-folder/build/round-1.md; cat .sdlc/work/350-landing-fix-in-own-folder/plan.md
Exit: 0
Output:
    +
     ## [2026-12-12-10] [idea] Isolate test_adoption's narrowed-PATH tests from the machine's git signing config

     Left undone by 341-retro-intent-titles, carried forward when it landed: `test_adoption.py`'s narrowed-PATH tests could run git with `commit.gpgsign=false` (or `GIT_CONFIG_GLOBAL` pointed at an empty file), so a signing setup on the machine
    @@ -444,9 +450,3 @@ Severity: high
     Paths: plugins/factory/scripts/landing.py
     Introduced by: 104-landing-follows-main
     Theme: landing
    -
    -## [2026-12-13-1] [idea] Fewer git calls per train step, if the test-time target is missed
    -
    -Left undone by 349-train-tests-in-process, carried forward when it landed: A train test's remaining time is git: profiled alone, `test_a_green_train_of_three_gates_once` made about 1,150 `git` calls (≈10s of its ≈11s), after this change to
    -See .sdlc/work/349-train-tests-in-process/notes.md in its commit.
    -Raised 2026-12-13.
    diff --git a/docs/CONTRIBUTING.md b/docs/CONTRIBUTING.md
    index a57d624e..a9fc2159 100644
    --- a/docs/CONTRIBUTING.md
    +++ b/docs/CONTRIBUTING.md
    ...
    </persisted-output>

### Call 4

Command:
    git diff HEAD
Exit: 0
Output:
    +            "approver": {"reply": "CHECKS: HARMLESS\n\nA check removed; the rest only tests.\n"},
    +        },
    +    )
    +    code, out, err = _loop(root, capsys)
    +    assert (code, out.get("done")) == (0, True), (out, err)
    +    assert len(out["landed"]) == 2 and out["ejected"] == [], out
    +    steps = [ln.removeprefix("train: ") for ln in err.splitlines() if ln.startswith("train: ")]
    +    rest = [step.split()[0] for step in steps[steps.index(f"fix {one}") + 1 :]]
    +    assert "stopped" not in rest and "gate" in rest, steps
    +    assert rest.index("gate") < rest.index("checks") < rest.index("review"), steps
    +    assert [c["change"] for c in calls() if c["agent"] == "approver"] == [one], calls()
    +    own = _closes(root)[one]
    +    assert _git(root, "show", f"{own}:.sdlc/work/{one}/checks.md") == shorter.strip()
    +    said = "Fixed while landing (land-1): remove the Says it check"
    +    assert said in _git(root, "log", "-1", "--format=%B", own), "said in the change's commit"
    +
    +
     @needs_uv
     def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
         """185 R6: `agent --task land-checks` refuses a change no live train names, and one whose

### Call 5

Command:
    cat .sdlc/work/350-landing-fix-in-own-folder/build/round-1.md; grep -n "FIX_DOCS\|def cmd_land_fix\|def _amend_record\|def _say_fixed\|def _not_already_made\|WATCHED\|def session_edits" plugins/factory/scripts/*.py
Exit: 0
Output:
    ## Evidence

    $ uv run --group dev pytest -q tests/test_land.py -k "fix" -n 4
    $ uv run --group dev pytest -q tests/test_train.py -k "fix or checks" -n 4
    $ uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py -n 4
    $ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py
    plugins/factory/scripts/factory.py:4206:WATCHED = ("decisions.md", "spec.md", EDITED.as_posix(), "runs/unrecorded")
    plugins/factory/scripts/factory.py:4210:    """Each of `WATCHED` as it stands in change `folder`, its bytes, or None when it isn't there."""
    plugins/factory/scripts/factory.py:4212:    for rel in WATCHED:
    plugins/factory/scripts/factory.py:4220:def session_edits(
    plugins/factory/scripts/factory.py:4223:    """The stop an agent's session is when it changed a `WATCHED` file from `before`, its texts as
    plugins/factory/scripts/factory.py:4232:    changed = [rel for rel in WATCHED if now[rel] != before.get(rel)]
    plugins/factory/scripts/factory.py:7215:    `WATCHED` file is a `problem` naming it, its reply filed, with the vouched `runs/edited.md`
    plugins/factory/scripts/landing.py:2022:def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:
    plugins/factory/scripts/landing.py:2271:FIX_DOCS = ("checks.md", "spec.md", "plan.md", "intent.md")
    plugins/factory/scripts/landing.py:2274:def cmd_land_fix(root: Path, ident: str, ask: str | None, commit: bool) -> int:
    plugins/factory/scripts/landing.py:2282:    gated again before its review: each of the change's own `FIX_DOCS` it changed or added, never
    plugins/factory/scripts/landing.py:2307:        fixed += [p for _, p in entries if p in {rel + doc for doc in FIX_DOCS}]
    plugins/factory/scripts/landing.py:2396:def _say_fixed(root: Path, folder: Path, k: int, words: str) -> str | None:
    plugins/factory/scripts/landing.py:2433:def _not_already_made(root: Path, folder: Path, n: int) -> list[str]:

### Call 6

Command:
    grep -n "land-fix\|land_fix\|change's folder\|change folder\|checks\.md" plugins/factory/agents/builder.md plugins/factory/scripts/factory.py | head -60; sed -n 2274,2470p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _fix_of(state: dict, name: str) -> dict | None:
        """The fix a train stores for change `name`: on its own entry (289 R8), or, in a state written
        before each change kept its own, the one top-level `fix` when it names `name` (R10)."""
        mine = state["changes"].get(name) or {}
        if mine.get("fix"):
            return mine["fix"]
        old = state.get("fix")
        return old if old and old.get("change") == name else None


    def _train_fix(root: Path, folder: Path, opened: int | None = None, done: bool = False) -> None:
        """The fix a train stores for change `folder` (R9), marked as `land-fix` takes it: the round
        `--ask` opened, then done once `--commit` amended it in, so the train's `fix` step is taken
        once, and a loop killed between the two resumes past the `--ask`. On whichever form the state
        holds it (`_fix_of()`)."""
        named = train_names(root, folder)
        fix = _fix_of(named[0], folder.name) if named else None
        if not fix:

### Call 7

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 52.19s

