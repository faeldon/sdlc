# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5dd28408-fb48-4619-8902-9f45f3f10ce1
Task: land-review

### Call 1

Command:
    ls .sdlc/work/742-a-reply-after-a-slash-command-counts/ .sdlc/work/742-a-reply-after-a-slash-command-counts/build 2>/dev/null; cat .sdlc/work/742-a-reply-after-a-slash-command-counts/intent.md; cat .sdlc/work/742-a-reply-after-a-slash-command-counts/spec.md 2>/dev/null; cat .sdlc/work/742-a-reply-after-a-slash-command-counts/checks.md 2>/dev/null; git diff 75dc1e74a32ac43f5eb2de160f8d9bd706de29bb...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  19 +
     .../reviews/round-1/code.md                        |  15 +
     .../reviews/round-1/docs.md                        |  10 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  33 +
     .../runs/machine-waits.jsonl                       |   5 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |  12 +-
     scripts/metrics.py                                 |  32 +-
     tests/test_metrics.py                              |  89 +++
     28 files changed, 1255 insertions(+), 13 deletions(-)

### Call 2

Command:
    cat .sdlc/work/742-a-reply-after-a-slash-command-counts/build/round-1.gate.md; git diff 75dc1e74a32ac43f5eb2de160f8d9bd706de29bb...HEAD -- scripts/metrics.py docs/REFERENCE.md; ls .sdlc/work/742-a-reply-after-a-slash-command-counts/reviews/round-1; grep -n "command\|local-command" tests/test_metrics.py | head -60
Exit: 0
Stages: 0 0
Output:
    572:    assert (back["totals"]["harness"], back["totals"]["command"]) == (1, 1)
    593:        "harness=0 command=0",
    595:        "harness=0 command=0",
    672:        [asst(0, "m1", [tool("Bash", "b1", command="ls")]), result(1, "b1")],
    684:def test_the_supervisor_gives_each_change_only_its_own_command_and_dialogs(tmp_path) -> None:
    687:    change's command never closes it and its gate never lands in it."""
    788:    command to the turn's end record as a 2-minute turn, and the 40 are the person's."""
    823:    assert not [e for e in events if e["kind"] == "human" and not e["command"]]
    839:        asst(1, "m1", [tool("Bash", "c1", command="./check.sh 2>&1 | tail -3")]),
    841:        asst(3, "m2", [tool("Bash", "c2", command="./check.sh")]),
    843:        asst(5, "m3", [tool("Bash", "c3", command="git status")]),
    855:    command itself, failed on an error; with no `commands.check` set too. Nothing else is."""
    861:        asst(1, "m1", [tool("Bash", "g1", command=gate)]),
    863:        asst(3, "m2", [tool("Bash", "g2", command=f"FOO=1 {gate} 2>&1 | tail -3")]),
    865:        asst(5, "m3", [tool("Bash", "g3", command=status)]),
    867:        asst(7, "m4", [tool("Bash", "g4", command=quoted)]),
    884:        asst(1, "m1", [tool("Bash", "b1", command="git push -q origin main")]),
    886:        asst(3, "m2", [tool("Bash", "b2", command=script)]),
    892:        asst(9, "m5", [tool("Bash", "b3", command="git status")]),
    910:    ("command", "name"),

### Call 3

Command:
    uv run --group dev pytest tests/test_metrics.py -q -n 2 2>&1 | tail -5; cat .sdlc/work/742-a-reply-after-a-slash-command-counts/reviews/round-1/behaviour.md | head -30
Exit: 0
Stages: 0 0
Output:
    308 passed in 3.77s
    VERDICT: PASS

    ## Notes
    - `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
    - The spec names no command a person would run. The closest end-to-end path is `read_events()` into `summarize()` on made-up transcripts. The new tests in `tests/test_metrics.py` run exactly that, with and without the command, so I ran them
    - Docs: the `scripts/metrics.py` docstring and `docs/REFERENCE.md` are updated. I read the docstring diff and not the REFERENCE.md edit.
    - Not run: the full suite, which the gate record covers. `build/round-1.gate.md` shows `GATE: PASS` (`./check.sh --round --remote`, exit 0).

    ## Evidence
    - **Tests:** I ran `pytest -n 1 tests/test_metrics.py -k "command or approval or wait_split or output"`. All 65 passed.
    - **Outcome against the new tests:** each Outcome bullet has a test that compares a session with the command against the same one without it.
      - **Approval after a command:** `test_an_approval_typed_after_a_command_is_the_gate` shows the `yes` after `/reload-plugins` and its output gives the same stops, gate, extras, kinds, response and away as the `yes` alone.
      - **Split wait:** `test_a_wait_split_by_a_command_adds_up` shows a 60-minute reply with a command two minutes in gives 2 minutes of response and 58 away. The parts sum to the same total as with no command.
      - **Command output:** `test_a_commands_output_is_never_the_person` shows `<local-command-stdout>` and `<local-command-stderr>` make no event. They add no stop, no words and no `harness=`.
      - **Counts in `command=`:** `test_two_commands_in_a_row_are_both_counted` and `test_a_command_before_any_turn_is_counted` cover a second command in a row and one before any turn.
      - **Command that starts a turn:** `test_a_command_that_starts_a_turn_leaves_no_wait` shows an interrupt after a custom command's agent output is no stop.
      - **Untouched tests:** `test_another_slash_command_is_not_a_stop` still passes, as does the 410 R9 message-first test.
    - **Code diff:** `read_events()` skips entries that match `COMMAND_OUTPUT_RE`. It marks a command `started` when agent output follows it. In `summarize()`, a command that isn't a plugin's skill is counted in `command` whether or not a turn
    - **No new trailer fields:** the `started?` key is only an internal event field, and the docstring says so.

