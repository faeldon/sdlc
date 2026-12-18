# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b855e2fc-11f1-4286-964a-9ac61b24e433
Task: land-review

### Call 1

Command:
    cd .sdlc/work/440-redact-autopilot-replies-and-seed-spec-drafts && ls && cat intent.md | head -80 && cat spec.md | head -150; ls build | tail
Exit: 0
Output:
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
    cat: spec.md: No such file or directory
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    git diff --stat 84bbe2e8b215847a857462f3055b1157dbeee32b...HEAD
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  18 +
     .../reviews/round-1/code.md                        |  12 +
     .../reviews/round-1/docs.md                        |  11 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  33 ++
     .../runs/machine-waits.jsonl                       |  14 +
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/README.md                          |   6 +-
     plugins/factory/scripts/factory.py                 |  10 +-
     tests/test_autopilot.py                            |  33 ++
     tests/test_factory_seed.py                         |  28 ++
     27 files changed, 941 insertions(+), 5 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/440-redact-autopilot-replies-and-seed-spec-drafts && git diff 84bbe2e8b215847a857462f3055b1157dbeee32b...HEAD -- plugins tests | head -200
Exit: 0
Output:
    +    root, folder = _seeded(tmp_path, capsys)
    +    if config:
    +        (root / ".sdlc" / "factory.toml").write_text(config, encoding="utf-8", newline="\n")
    +        _git(root, "add", ".sdlc/factory.toml")
    +        _git(root, "commit", "-q", "-m", "redact")
    +    reply = SPEC_REPLY.replace("One table.", "One table, as Widget-42 keeps it.")
    +    monkeypatch.setattr(factory, "_claude", Session(reply))
    +    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    +    assert code == 0, out
    +    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    +    if redact:
    +        assert not re.search(HOST_PATTERN, draft), draft
    +        assert "One table, as <redacted> keeps it." in draft
    +    else:
    +        assert "One table, as Widget-42 keeps it." in draft
    +
    +
     @needs_uv
     def test_seed_spec_scaffold_matches_render_template(tmp_path, capsys, monkeypatch) -> None:
         """R3: the scaffold the spec-writer fills is the spec template as `sdlc.py`'s

### Call 4

Command:
    uv run --group dev pytest tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted -q -p no:xdist 2>&1 | tail -8
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 2.07s

