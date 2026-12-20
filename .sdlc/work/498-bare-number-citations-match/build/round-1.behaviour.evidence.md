# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: efe3bfb1-e034-408d-b81a-18bd9999e26c
Task: review

### Call 1

Command:
    cd .sdlc/work/498-bare-number-citations-match && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat HEAD~1
Exit: 0
Output:
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    292b1bfd File 2026-12-20-37
    e0c937c7 Close 493-escapes-by-approval
    53a473c8 Split the escape rate and rework links by how each change was approved and by plugin version
     .sdlc/work/inbox.md                 | 18 ++++++++++++++++++
     plugins/factory/scripts/evidence.py | 14 ++++++++------
     tests/test_evidence_record.py       | 19 +++++++++++++++++++
     3 files changed, 45 insertions(+), 6 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/498-bare-number-citations-match && git status --short; git diff HEAD -- plugins tests; git diff HEAD~1 -- plugins tests | head -120
Exit: 0
Output:
    +def test_a_bare_number_citation_of_its_own_folder_matches_its_run(tmp_path) -> None:
    +    """498: a reply is read through `_own_folder()` then `_placeholders()`, as the record was
    +    written, so a citation of the change's own folder by its bare number, `work/NNN`,
    +    `work/NNN/…` or `work/NNN*`, matches the run the record holds by the full name; another
    +    change's bare number, or a command that never ran, is still refused as never ran."""
    +    _change(tmp_path)
    +    number = NAME.split("-", 1)[0]
    +    for ran, cited in ((f"ls .sdlc/work/{NAME}/build", f"ls .sdlc/work/{number}/build"),
    +                       (f"ls .sdlc/work/{NAME}/build", f"ls .sdlc/work/{NAME}/build"),
    +                       (f"ls .sdlc/work/{number}", f"ls .sdlc/work/{number}"),
    +                       (f"ls -d .sdlc/work/{number}*", f"ls -d .sdlc/work/{number}*")):  # fmt: skip
    +        assert _parted(tmp_path, cited, [_call(ran, 0)]) == [], cited
    +    listed = _call(f"ls .sdlc/work/{NAME}/build", 0)
    +    other = "999"
    +    for cited in (f"ls .sdlc/work/{other}/build", f"ls .sdlc/work/{number}/spec"):
    +        found = _parted(tmp_path, cited, [listed])
    +        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], cited
    +
    +
     PYTEST = "uv run --group dev pytest -q tests/test_a.py"

### Call 3

Command:
    grep -n "_placeholders\|_own_folder" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    41:Paths (300). A reply is read through `_own_folder()` then `_placeholders()`, as the record was
    176:records ledger (`vouched()`, `_vouch()`), `_placeholders()` and `_own_folder()` alone, so each stays
    323:    for this run added, through `_own_folder()` and `_placeholders()`: an OSError's why names a
    339:            said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
    340:            lines.append(factory._placeholders(said, root))
    643:# The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
    678:    `_placeholders()` (305): `<path-to-clone>` for the main checkout, `<path-to-clone>/.claude/
    681:    return factory._placeholders(root.as_posix(), root)
    1419:    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    1554:    """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
    1555:    and `_placeholders()`, each credential and each match of the base branch's `[evidence] redact`
    1572:    run = factory._placeholders(factory._own_folder(told, folder.name), root)

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.42s

