# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e8731876-aa1d-49ee-8c17-55c6f4a3c971
Task: review

### Call 1

Command:
    cd .sdlc/work/437-release-units && ls; cat intent.md spec.md | head -200; ls build reviews 2>/dev/null
Exit: 1
Output:
        - `retro._tag_times()`.

        Check: `test_retro_reads_unit_tags`, which fails if a units repo counts zero releases, or if `reader/v1.0.0` after `writer/v2.3.0` reads as a major release.
    14. **R14. The release and publish skills cover units.**
        - Release's argument hint becomes `[<unit>] [X.Y.Z]`, and its one WAIT question names each unit, its next version and its tag.
        - With several units, release's middle answer becomes `release one unit alone`.
        - Publish's one WAIT names each tag and each command.
        - `READS_CONFIG` gains `release.unit` for `sdlc:release` and `sdlc:publish`.

        Check: `tests/test_skills.py` (READS_CONFIG, one WAIT, dialog and preview), `test_every_key_has_a_reader` in `tests/test_surface.py`, and the `checks.md` section *The release question names each unit*, which greps release's Step 2 for `
    15. **R15. The docs say how units work.**
        - `docs/REFERENCE.md`'s *Releases* gains a *Units* paragraph: the keys, inheritance, membership from the diff, the refusals, the shared changelog, and the shims' `unit`.
        - Its config example shows a `[[release.unit]]`.
        - `docs/FEATURES.md` and `docs/PROCESS.md` map the new key.

    build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cd .sdlc/work/437-release-units && cat checks.md; cat build/round-1.gate.md | head -20; git log --oneline -3
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh
    Build: a2bb0fc4756292c6
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 441.2
    Waited: 10.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    016f6b2c File 2026-12-18-9
    14103100 Close 434-a-ledger-for-the-persons-queue-instructions
    baa1ac14 A durable home for the person's instructions about the factory's queue

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/437-release-units && git status --short | head; git diff --stat main -- tests/test_release.py tests/test_deprecations.py skills docs | tail -12; git diff main -- tests/test_release.py tests/test_deprecations.py | grep -cE '^-[^-]'; grep -n '<unit> <next> (tag <tag>)' skills/release/SKILL.md; grep -cF '[[release.unit]]' docs/REFERENCE.md; grep -cF '{name}/v{version}' docs/REFERENCE.md; grep -cF 'unit =' docs/REFERENCE.md; sed -n '/^## Step 2/,/^## Step 3/p' skills/release/SKILL.md | head -40
Exit: 0
Output:
    <prepare> to build what publish will upload, commit "Release <next>"…`. With `push.on`, end
    with `…and tag it <tag>, then push <git.base> and <tag> to <remote>?` in place of `Nothing is
    pushed.`, with units `…and tag each, then push <git.base> and each tag to <remote>?`: a pushed
    release reaches whoever installs from the remote. With `cases`, say where the
    skills' cases stand before the options: `…with the skills' cases last run in full <date>, <passed
    or the cases that failed>` or `…with the skills' cases never run in full`.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the notes exactly as
    they will read, the files it changes and the tag (with units, each unit's notes, files and tag) as
    the `preview` of each yes option. A preview past 40 lines keeps its approving part and ends "… <k>
    more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
    chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
    refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
    right after what the preview holds, and stop.

    **Do nothing more until the human says yes.** Approval is for this release only. Another version
    is a new plan: run Step 1 again with `--version` and ask again.

    ## Step 3 — Make it

### Call 4

Command:
    grep -n 'release.unit\|\[\[release' docs/REFERENCE.md | head; grep -n 'def cmd_release' scripts/sdlc.py; uv run --quiet --script scripts/sdlc.py release --help 2>&1 | head -20
Exit: 0
Output:
    68:[[release.unit]]                            # optional, in place of version_files: a part of the repo released on its own version
    1482:**Units: `[[release.unit]]`.** A repo holding several things released apart (libraries, skills)
    1491:[[release.unit]]
    1496:[[release.unit]]
    1521:Without `[[release.unit]]`, the repo is one unit read from the keys above, as it always was.
    8761:def cmd_release(
    usage: sdlc.py release [-h] [--check] [--version VERSION] [--unit UNIT]
                           [--metrics]

    options:
      -h, --help         show this help message and exit
      --check            the plan only, write nothing
      --version VERSION  release as X.Y.Z instead of the computed version
      --unit UNIT        release this one release unit alone, in a repo with
                         [[release.unit]]
      --metrics          each change's measured numbers too, from its Close
                         commit's trailers

### Call 5

Command:
    sed -n 1482,1525p docs/REFERENCE.md; grep -n 'def test_release_makes_every_unit' -A60 tests/test_release*.py | head -90
Exit: 0
Output:
    tests/test_release_units.py-412-    assert _git(root, "tag", "--points-at", "HEAD") == "writer/v3.0.0"
    tests/test_release_units.py-413-    after = _unreleased(root)
    tests/test_release_units.py-414-    assert _unit(after, "writer")["changes"] == [] and _unit(after, "reader")["next"] == "1.1.0"
    tests/test_release_units.py-415-
    tests/test_release_units.py-416-
    tests/test_release_units.py-417-@pytest.mark.parametrize(
    tests/test_release_units.py-418-    ("units", "kw", "why"),
    tests/test_release_units.py-419-    [
    tests/test_release_units.py-420-        (True, {"version": "9.0.0"}, "--version needs --unit"),
    tests/test_release_units.py-421-        (True, {"unit": "printer"}, "no release unit printer"),
    tests/test_release_units.py-422-        (False, {"unit": "reader"}, "--unit needs [[release.unit]]"),
    tests/test_release_units.py-423-    ],
    tests/test_release_units.py-424-)
    tests/test_release_units.py-425-def test_unit_flags_are_refused(tmp_path: Path, capsys, units: bool, kw: dict, why: str) -> None:
    tests/test_release_units.py-426-    config = UNITS if units else '[release]\nversion_files = ["reader/pkg.json"]\n'
    tests/test_release_units.py-427-    root = _repo(tmp_path, config=config)
    tests/test_release_units.py-428-    if not units:
    tests/test_release_units.py-429-        _git(root, "tag", "-a", "v1.0.0", "-m", "x")
    tests/test_release_units.py-430-    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    tests/test_release_units.py-431-    before = _git(root, "rev-parse", "HEAD")

### Call 6

Command:
    uv run --group dev pytest tests/test_release_units.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............................                                             [100%]
    28 passed in 40.38s

### Call 7

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main && mkdir -p reader writer .sdlc && echo '{"version":"1.0.0"}' > reader/p.json && echo '{"version":"2.0.0"}' > writer/p.json && printf '[git]\nbase="main"\n[release]\ntag="{name}/v{version}"\n[[release.unit]]\nname="reader"\npaths=["reader/"]\nversion_files=["reader/p.json"]\n[[release.unit]]\nname="writer"\npaths=["writer/"]\nversion_files=["writer/p.json"]\n' > .sdlc/config.toml && git add -A && git commit -qm init && git tag -a reader/v1.0.0 -m x && git tag -a writer/v2.0.0 -m x && uv run --quiet --script <path-to-clone>/.claude/worktrees/437-release-units/scripts/sdlc.py release --check 2>&1 | head -30
Exit: 0
Output:
      "version": null,
      "next": null,
      "tag": null,
      "files": [],
      "changes": [],
      "notes": "",
      "refusals": [
        "nothing to release: reader: reader/p.json: 0 version lines, expected exactly one / writer: writer/p.json: 0 version lines, expected exactly one"
      ],
      "done": [],
      "skipped": [],
      "undo": null,
      "units": [],
      "held": [
        "reader: reader/p.json: 0 version lines, expected exactly one",
        "writer: writer/p.json: 0 version lines, expected exactly one"
      ],
      "untouched": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/437-release-units

