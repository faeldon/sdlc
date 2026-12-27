# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7ed6a44a-a378-4685-8a7e-2bb73c8543a8
Task: land-review

### Call 1

Command:
    ls .sdlc/work/618-no-base-read-as-an-option .sdlc/work/618-no-base-read-as-an-option/build; cat .sdlc/work/618-no-base-read-as-an-option/intent.md; cat .sdlc/work/618-no-base-read-as-an-option/spec.md 2>/dev/null; git diff 8eb7d42632f9b29a105ba56fc94acf160c61e4a4...HEAD --stat
Exit: 0
Output:
     .../618-no-base-read-as-an-option/runs/mend-causes |    1 +
     .../work/618-no-base-read-as-an-option/runs/mended |    1 +
     .../618-no-base-read-as-an-option/runs/owed.md     |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../618-no-base-read-as-an-option/runs/step.md     |    6 +
     docs/REFERENCE.md                                  |    9 +-
     plugins/factory/scripts/factory.py                 |    8 +-
     scripts/closing.py                                 |    2 +-
     scripts/retro.py                                   |    9 +-
     scripts/sdlc.py                                    |   44 +-
     tests/in_process.py                                |    1 +
     tests/test_config_resolution.py                    |   56 +
     tests/test_factory_spike.py                        |   58 ++
     42 files changed, 1899 insertions(+), 15 deletions(-)

### Call 2

Command:
    cat .sdlc/work/618-no-base-read-as-an-option/build/land-1.gate.md; git diff 8eb7d42632f9b29a105ba56fc94acf160c61e4a4...HEAD -- scripts plugins tests/test_config_resolution.py | head -300; ls .sdlc/work/618-no-base-read-as-an-option/checks.md
Exit: 1
Output:
    +    calls = []
    +    real = sdlc._git
    +
    +    def counted(where, *args):
    +        calls.append(args)
    +        return real(where, *args)
    +
    +    monkeypatch.setattr(sdlc, "_git", counted)
    +    monkeypatch.setattr(sdlc, "_BASE_NAMES", {})
    +    for _ in range(3):
    +        assert sdlc._resolve_trunk(root, "trunk") == ("trunk", "config")
    +    assert [a for a in calls if a[0] == "check-ref-format"] == [
    +        ("check-ref-format", "--branch", "trunk")
    +    ]
    +
    +
     def test_a_base_that_isnt_a_string_is_a_warning(tmp_path: Path, capsys):
         root = _repo_on(tmp_path, "main")
         (root / ".sdlc").mkdir(exist_ok=True)
    ls: .sdlc/work/618-no-base-read-as-an-option/checks.md: No such file or directory

### Call 3

Command:
    S=$(mktemp -d) && cd $S && git init -q -b main r && cd r && git -c user.email=a@b -c user.name=n commit -q --allow-empty -m i && mkdir .sdlc && printf '[git]\nbase = "--output=%s/pwn"\n' $S > .sdlc/config.toml && P=<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option; uv run --quiet --script $P/scripts/sdlc.py status 2>&1 | head -15; uv run --quiet --script $P/scripts/sdlc.py config 2>&1 | grep -i -A2 'base' | head; ls $S; printf '[git]\nbase = "main"\n' > .sdlc/config.toml; uv run --quiet --script $P/scripts/sdlc.py config | grep -i '"base' ; cd $P && SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_config_resolution.py -k "base" tests/test_factory_spike.py -k "base or 618 or state" 2>&1 | tail -5
Exit: 0
Output:
    ■ Problems: 1
          "guide": "<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/guide/process.md"
        },
        "review": {
          "path": "<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/guide/review.md",
          "exists": true,
          "source": "plugin",
    --
          "guide": "<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/guide/insights.md"
        },
        "read_before_design": [],
    r
        "base": "main",
        "base_source": "config"
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 2.40s

### Call 4

Command:
    cd /tmp && S=$(ls -dt /var/folders/77/*/T/tmp.* 2>/dev/null | head -1); cd $S/r && printf '[git]\nbase = "--output=%s/pwn"\n' $S > .sdlc/config.toml; P=<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option; uv run --quiet --script $P/scripts/sdlc.py status 2>&1 | grep -A3 Problems; uv run --quiet --script $P/scripts/sdlc.py config | grep -i -B1 -A1 'git.base'; ls $S; cd $P; uv run --group dev pytest -q tests/test_factory_spike.py 2>&1 | tail -3
Exit: 0
Output:
    ■ Problems: 1
        ⚠  git.base: git.base '--output=<tmp>/tmp.TlL98RoHmN/pwn' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name

    ■ Needs you: 0
        "docs.policy: CLAUDE.md doesn't exist",
        "git.base '--output=<tmp>/tmp.TlL98RoHmN/pwn' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name"
      ]
    r
    .............................................                            [100%]
    45 passed in 19.46s

