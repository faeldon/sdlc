# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5b42a190-f3d4-455d-b991-16c10baacb00
Task: land-review

### Call 1

Command:
    cat .sdlc/work/263-multiline-evidence/intent.md; ls .sdlc/work/263-multiline-evidence .sdlc/work/263-multiline-evidence/build; git diff 7611bae6651f2260301f600654ca1c41797ec639...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |   14 +
     .../263-multiline-evidence/reviews/round-1/code.md |   18 +
     .../263-multiline-evidence/reviews/round-1/docs.md |    8 +
     .../263-multiline-evidence/runs/approver.sessions  |    1 +
     .../263-multiline-evidence/runs/builder.sessions   |    1 +
     .sdlc/work/263-multiline-evidence/runs/costs.jsonl |    6 +
     .../work/263-multiline-evidence/runs/land-step.md  |    7 +
     .../263-multiline-evidence/runs/land-times.jsonl   |    1 +
     .sdlc/work/263-multiline-evidence/runs/mended      |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/263-multiline-evidence/runs/step.md     |    6 +
     plugins/factory/README.md                          |    6 +-
     plugins/factory/agents/builder.md                  |    4 +-
     plugins/factory/agents/resolver.md                 |    4 +-
     plugins/factory/agents/reviewer-behaviour.md       |    3 +-
     plugins/factory/scripts/factory.py                 |  132 ++-
     tests/test_evidence_record.py                      |   91 +-
     31 files changed, 1902 insertions(+), 30 deletions(-)

### Call 2

Command:
    cat .sdlc/work/263-multiline-evidence/build/round-1.gate.md | head -20; git diff 7611bae6651f2260301f600654ca1c41797ec639...HEAD -- plugins/factory/scripts/factory.py tests/test_evidence_record.py
Exit: 0
Output:
    +    pytest_ = "uv run --group dev pytest -q tests/test_a.py"
    +    piped = f"{pytest_} 2>&1 | tail -3"
    +    assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
    +        f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
    +        "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    +    ]
    +    for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
    +        run = _call(f"{pipefail}{piped}", 0)
    +        assert _parted(tmp_path, pytest_, [run]) == [], pipefail
    +        red = _parted(tmp_path, pytest_, [{**run, "exit": 1}])
    +        assert len(red) == 1 and "unpiped" not in red[0], (pipefail, red)
    +    assert _parted(tmp_path, pytest_, [_call(f"set -o pipefail; {piped}", 1)]) == [
    +        f"build/round-1.md: `{pytest_}`: its last run exited 1"
    +    ], "a red pipe under pipefail is the stage's red"
    +    for unsure in ("a || set -o pipefail; ", "cd wt && set -o pipefail; ", "set +o pipefail; ",
    +                   "set -o pipefail | cat; ", "echo set -o pipefail; "):  # fmt: skip
    +        found = _parted(tmp_path, pytest_, [_call(f"{unsure}{piped}", 0)])
    +        assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure
    +    found = _parted(tmp_path, pytest_, [_call(f"{pytest_} && make", 1)])
    +    assert found[0].endswith("run it on its own, or join it with `&&`"), "no pipe, 259's words"

### Call 3

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q -k "multi_line or latest_run or piped_part or evidence_prompts or cited_part or negated_citation" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 23 deselected in 1.69s

### Call 4

Command:
    cat .sdlc/work/263-multiline-evidence/checks.md 2>&1 | head -5; git diff 7611bae6651f2260301f600654ca1c41797ec639...HEAD -- plugins/factory/agents
Exit: 0
Output:
    +(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    +command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    +script in a file and cite that file's run.

     ```
     ## Evidence
    diff --git a/plugins/factory/agents/reviewer-behaviour.md b/plugins/factory/agents/reviewer-behaviour.md
    index f2b3347..2939db1 100644
    --- a/plugins/factory/agents/reviewer-behaviour.md
    +++ b/plugins/factory/agents/reviewer-behaviour.md
    @@ -95,7 +95,8 @@ Then `## Notes`: each check in `checks.md` and what you expect of it, and anythi
     run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
     written exactly as you ran it, with no `exit:` line and no copied output: the script reads each
     one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    -its last stage's). A cited command that failed is your evidence for a CHANGE, never a stop; one
    +its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    +every line of it, or put the script in a file and cite that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one
     you never ran, or whose last run has no exit, is. A command a hook refused never ran, so it is no
     `$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message. A result
     without its `$` line is a claim, and the skill's script stops the run on a reply without this

