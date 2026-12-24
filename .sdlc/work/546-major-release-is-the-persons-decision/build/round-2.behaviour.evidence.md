# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c7521bfd-11cd-42c6-a544-2b0f31e8f3d4
Task: review

### Call 1

Command:
    cd .sdlc/work/546-major-release-is-the-persons-decision; ls . reviews reviews/*; git -C ../../.. log --oneline -8
Exit: 0
Output:
    spec.md

    reviews:
    round-1

    reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    48da4588 File 2026-12-23-24
    9a90a321 Release 2.2.0
    6efa9fa6 Close 542-github-remote-through-ssh-alias
    6aa3d9ad A GitHub remote reached through an SSH host alias is known as GitHub's
    58d6cc6f File 2026-12-23-23
    b27aa67d File 2026-12-23-21
    6bd7d02b Close 541-shipped-change-holds-its-seed
    f4fbf8ef A seed whose change is shipped but not closed still reads as being built

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/.sdlc/work/546-major-release-is-the-persons-decision; cat intent.md spec.md checks.md; ls build runs; cat build/round-2.gate.md reviews/round-1/behaviour.md; cat decisions.md
Exit: 1
Output:
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (18)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon foun

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision; cat .sdlc/work/546-major-release-is-the-persons-decision/reviews/round-1/behaviour.md
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision; cat .sdlc/work/546-major-release-is-the-persons-decision/build/round-2.md; cat .sdlc/work/546-major-release-is-the-persons-decision/build/round-2.files; grep -n -B25 -A15 'R18' tests/test_metrics.py | head -150; grep -n -B3 -A20 'def test_release_one_unit' tests/test_release_units.py
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision; cat .sdlc/work/546-major-release-is-the-persons-decision/reviews/round-1/behaviour.md
Exit: 0
Output:
    - `--version 3.0.0` was accepted and `--version 1.2.3` was refused.
    - `release` put both headings in the tag message and the commit message.
    - `ship` refused `impact: major`, named `breaking`, exited 1 and left `intent.md` byte for byte.

    **Tests and gate.** The new and changed impact tests I selected passed. `drift` reported nothing breaking, to refresh or to report. The gate record for round 1 is a PASS with `Scope: round`, so it is not the whole suite.

    **checks.md** (read, not run):
    - **The docs name breaking:** I expect exit 0. The guide and REFERENCE.md both have the `breaking` table row and no `major` row. Each says `impact: major` once, in the sentence about history, and names `/sdlc:release X.0.0`. The guide has "
    - **No skill offers major:** I expect exit 0. My own word search of the listed files found `major` only in wording about major versions or releases, none offering it as an impact. The release skill names `next_major` and holds the required

    **Not run.** My first two shell calls (reading the change folder) exited 75 because the machine's slots stayed short. I read those files with the Read tool instead, and later calls ran normally. The skill cases are paid runs and the person'

    ## Evidence

    ```
    $ bash "$TMPDIR/b546/e2e.sh" "$PWD"
    $ uv run --group dev pytest tests/test_archive.py tests/test_autopilot.py tests/test_bugs.py tests/test_land.py tests/test_metrics.py tests/test_release.py tests/test_release_pull_request.py tests/test_release_units.py tests/test_retro.py t
    $ uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_autopilot.py tests/test_feature_map.py -q -k "impact or risk or feature or surface"
    $ uv run --quiet --script scripts/sdlc.py drift
    ```

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision; cat .sdlc/work/546-major-release-is-the-persons-decision/build/round-2.md; cat .sdlc/work/546-major-release-is-the-persons-decision/build/round-2.files; grep -n 'R18' tests/test_metrics.py; grep -n -B3 -A20 'def test_release_one_unit' tests/test_release_units.py
Exit: 0
Output:
    449-    root = _repo(tmp_path)
    450-    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    451-    _close(root, "003-writer-patch", ["writer/a.txt"], "patch")
    452-    code, out = _run(capsys, sdlc.cmd_release, root, unit="writer", version="3.0.0")
    453-    assert code == 0, out["refusals"]
    454-    assert _git(root, "log", "-1", "--format=%s") == "Release writer 3.0.0"
    455-    assert _git(root, "tag", "--points-at", "HEAD") == "writer/v3.0.0"
    456-    after = _unreleased(root)
    457-    assert _unit(after, "writer")["changes"] == [] and _unit(after, "reader")["next"] == "1.1.0"
    458-
    459-
    460-@pytest.mark.portable
    461-@pytest.mark.parametrize(
    462-    ("units", "kw", "why"),
    463-    [
    464-        (True, {"version": "9.0.0"}, "--version needs --unit"),
    465-        (True, {"unit": "printer"}, "no release unit printer"),
    466-        (False, {"unit": "reader"}, "--unit needs [[release.unit]]"),
    467-    ],
    468-)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision; sed -n 420,446p tests/test_release_units.py; sed -n 2355,2440p tests/test_metrics.py; cat .sdlc/work/546-major-release-is-the-persons-decision/reviews/round-1/verified.md
Exit: 0
Output:
        unknown = metrics.spec_line(spec, {**HOST_CASE, "draft": None, "models": [],
                                           "revisions": None}, 2)  # fmt: skip
        assert "model=unknown " in unknown and "drift" not in unknown and "revisions" not in unknown


    def test_the_spec_line_holds_no_text() -> None:
        """240 R6: numbers and names only, whatever the draft, the reasons and the model say."""
    - KEPT: test: C1: tests/test_release_units.py:431: the new test went in under the `@pytest.mark.portable` that belonged to `test_release_one_unit`, which now has no mark and drops out of the Windows CI run; give each test its own mark
    - KEPT: test: C2: tests/test_metrics.py:2384: mark the new R18 test `@pytest.mark.portable`, as the spec asks of new tests of pure functions. Only the mark is needed, not the added real-spec case

    ## Notes

    - **What I ran:** `git status`, `git diff` on the files involved and `git show` of the 048 spec at `598fcc26f`, plus `grep` and `sed` reads. I ran no tests. My first call didn't run because the machine's slots stayed short, so I retried it
    - **C1:** confirmed from the diff and the file. The mark above line 432 is the old one, and `test_release_one_unit` has none.
    - **C2, the mark:** confirmed. `tests/test_metrics.py` has no module-level `pytestmark`, the R18 test carries only `parametrize`, and the spec's Constraints ask for `portable`.
    - **C2, the real-spec case (not kept):**
      - R18 asks for a three-item plain spec with the line in item 2, in three shapes. The existing test does that and would fail without the new rule.
      - By reading `requirements()`, the 048 `   R7) stay` line is excluded: it is indented, has no list marker and comes after the first `1.` item. So it shows no defect.
      - `.sdlc/REVIEW.md`'s rule asking for real-shaped cases is scoped to readers in `plugins/factory/scripts/`, not `scripts/metrics.py`.
    - **Gate:** the record is `build/round-1.gate.md`, `Scope: round`. I didn't run the gate.

### Call 8

Command:
    uv run --group dev pytest -q -m portable tests/test_release_units.py::test_release_one_unit tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 58.14s

