# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf486682-7610-47eb-a28d-2a608d0da585
Task: land-review

### Call 1

Command:
    ls .sdlc/work/437-release-units .sdlc/work/437-release-units/build 2>&1 | head -30; git diff 7c02352d64b10e9d1f16c53e66658e6996f1514a...HEAD --stat | tail -20
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/437-release-units .sdlc/work/437-release-units/build 2>&1 | head -30; git diff 7c02352d64b10e9d1f16c53e66658e6996f1514a...HEAD --stat | tail -20
Exit: 0
Output:
     .../437-release-units/runs/reviewer-code.sessions  |    2 +
     .../437-release-units/runs/reviewer-docs.sessions  |    2 +
     .../437-release-units/runs/reviewer-test.sessions  |    2 +
     .sdlc/work/437-release-units/runs/spec-draft.md    |  191 ++
     .../437-release-units/runs/spec-writer.sessions    |    1 +
     .sdlc/work/437-release-units/runs/step.md          |    6 +
     .sdlc/work/437-release-units/spec.md               |  191 ++
     docs/FEATURES.md                                   |    1 +
     docs/PROCESS.md                                    |    4 +-
     docs/REFERENCE.md                                  |   51 +-
     scripts/retro.py                                   |   35 +-
     scripts/sdlc.py                                    | 1082 ++++++--
     skills/publish/SKILL.md                            |    8 +
     skills/release/SKILL.md                            |   60 +-
     tests/test_config_resolution.py                    |    8 +-
     tests/test_deprecations.py                         |   63 +
     tests/test_nits.py                                 |    6 +-
     tests/test_release_units.py                        |  582 +++++
     tests/test_skills.py                               |    9 +-
     58 files changed, 6412 insertions(+), 285 deletions(-)

### Call 3

Command:
    git diff --numstat 7c02352d64b10e9d1f16c53e66658e6996f1514a...HEAD -- tests/test_release.py tests/test_deprecations.py; sed -n '/^## Step 2/,/^## Step 3/p' skills/release/SKILL.md | grep -c '<unit> <next>'; grep -c 'unit =' docs/REFERENCE.md; grep -c '{name}/v{version}' docs/REFERENCE.md; grep -c '\[\[release.unit\]\]' docs/REFERENCE.md
Exit: 0
Output:
    63	0	tests/test_deprecations.py
    2
    2
    2
    5

### Call 4

Command:
    grep -nF '<unit> <next> (tag <tag>)' skills/release/SKILL.md
Exit: 0
Output:
    110:> `Release <unit> <next> (tag <tag>), <unit> <next> (tag <tag>): set them in <files>, commit "<subject>" with these notes, and tag each? Nothing is pushed. (yes / release one unit alone / no)`

### Call 5

Command:
    cat > /tmp/e2e437.sh <<'EOF'
    set -e
    S=$(mktemp -d); cd "$S"
    git init -q -b main . ; git config user.email a@b.c; git config user.name t
    mkdir -p reader writer .sdlc
    echo 'version = "1.0.0"' > reader/v.toml; echo 'version = "2.3.0"' > writer/v.toml
    cat > .sdlc/config.toml <<'T'
    [release]
    tag = "{name}/v{version}"
    changelog = "CHANGELOG.md"
    [[release.unit]]
    name = "reader"
    paths = ["reader/"]
    version_files = ["reader/v.toml"]
    [[release.unit]]
    name = "writer"
    paths = ["writer/"]
    version_files = ["writer/v.toml"]
    T
    printf '# Changelog\n\n<!-- sdlc:releases -->\n' > CHANGELOG.md
    git add -A; git commit -qm init
    git tag -a reader/v1.0.0 -m r; git tag -a writer/v2.3.0 -m w
    echo "$S"
    EOF
    bash /tmp/e2e437.sh
Exit: 0
Output:
    <tmp>/tmp.larA4oFKee

### Call 6

Command:
    cd <tmp>/tmp.larA4oFKee && uv run --quiet --script <path-to-clone>/.claude/worktrees/437-release-units/scripts/sdlc.py unreleased
Exit: 0
Output:
          "configure": null,
          "problems": [],
          "paths": [
            "writer/"
          ],
          "changes": [],
          "bump": null,
          "next": null,
          "nothing": true,
          "due": null,
          "deprecations": {
            "overdue": [],
            "due": [],
            "unversioned": []
          }
        }
      ],
      "untouched": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/437-release-units

### Call 7

Command:
    cd <tmp>/tmp.larA4oFKee && uv run --quiet --script <path-to-clone>/.claude/worktrees/437-release-units/scripts/sdlc.py release --check --version 1.1.0
Exit: 1
Output:
    {
      "version": null,
      "next": null,
      "tag": null,
      "files": [],
      "changes": [],
      "notes": "",
      "refusals": [
        "--version needs --unit: name the one unit it versions",
        "reader: nothing has landed since reader/v1.0.0: there is nothing to release",
        "writer: --version 1.1.0 isn't greater than 2.3.0"
      ],
      "done": [],
      "skipped": [],
      "undo": null,
      "units": [],
      "held": [],
      "untouched": []
    }

