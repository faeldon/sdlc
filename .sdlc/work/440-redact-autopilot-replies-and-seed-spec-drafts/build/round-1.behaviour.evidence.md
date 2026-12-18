# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9395a4dc-df25-4445-8007-d1f4df6210c4
Task: review

### Call 1

Command:
    cd .sdlc/work/440-redact-autopilot-replies-and-seed-spec-drafts && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
    Adds nothing new: the two filings call the `_host_redacted()` the change replies already go
    through. Removing a step would not do instead; the only alternative is leaving the host's patterns
    unredacted in the one draft that is committed.

    ## Approach

    In `plugins/factory/scripts/factory.py`, wrap both filings as `cmd_agent()` wraps a change's
    reply: `_host_redacted(_placeholders(reply, main), main)` in `cmd_autopilot_agent()` and in
    `cmd_seed_spec()`, the patterns read from the base branch by `evidence_redact(main)` as now. Then
    add the two tests above, beside `test_a_reply_is_filed_redacted_as_its_record` in
    `tests/test_evidence_record.py` (or the autopilot and seed tests' own files, where their fixtures
    already live), using its `base_redacts()` helper and `HOST_PATTERN`. Update
    `_host_redacted()`'s docstring to name the two new callers, and the README's or REFERENCE.md's
    line on `[evidence] redact` if it says which replies are redacted.

    ## Open questions

    - None the build can't settle: whether a reply filed before the pattern was set is re-redacted is
      out of scope here, as it is for change replies (`defuse` handles a change's folder only).

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/440-redact-autopilot-replies-and-seed-spec-drafts && cat .sdlc/work/440-*/build/round-1.gate.md | head -20; git diff main --stat 2>/dev/null | tail -8; git diff $(git merge-base HEAD main) -- plugins | head -150
Exit: 0
Output:
         return text
    @@ -10405,7 +10408,7 @@ def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
         if problem:
             return emit({**out, "problem": problem}, 1)
         reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    -    reply = _placeholders(reply, main)
    +    reply = _host_redacted(_placeholders(reply, main), main)
         target.parent.mkdir(parents=True, exist_ok=True)
         target.write_text(reply if reply.endswith("\n") else reply + "\n", encoding="utf-8",
                           newline="\n")  # fmt: skip
    @@ -11979,7 +11982,8 @@ def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> i
         if problem:
             return emit({**out, "problem": problem}, 1)
         reply = next((r for r in reversed(replies) if holds(role, r)), replies[-1])
    -    return emit({**out, **_file_draft(main, folder, _placeholders(reply, main))})
    +    reply = _host_redacted(_placeholders(reply, main), main)
    +    return emit({**out, **_file_draft(main, folder, reply)})


     OUTCOME_ID_RE = re.compile(r"\bO\d+\b")

### Call 3

Command:
    git diff $(git merge-base HEAD main) --stat -- tests | tail -3; git diff $(git merge-base HEAD main) -- tests | grep '^+def test'
Exit: 0
Output:
     tests/test_autopilot.py    | 33 +++++++++++++++++++++++++++++++++
     tests/test_factory_seed.py | 28 ++++++++++++++++++++++++++++
     2 files changed, 61 insertions(+)
    +def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
    +def test_a_seed_spec_draft_is_filed_redacted(tmp_path, capsys, monkeypatch, redact) -> None:

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 2.10s

