# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 21757e1c-9816-48e6-890f-68ff0429e9ca
Task: review

### Call 1

Command:
    cd .sdlc/work/402-evidence-reads-escapes-and-hook-refusals && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 2

Command:
    git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15; ls .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/build 2>/dev/null
Exit: 0
Output:
     plugins/factory/agents/builder.md            |  12 ++--
     plugins/factory/agents/resolver.md           |  11 ++-
     plugins/factory/agents/reviewer-behaviour.md |  11 ++-
     plugins/factory/scripts/evidence.py          |  66 +++++++++++++++++-
     plugins/factory/scripts/factory.py           |   3 +-
     scripts/factory_records.py                   |   2 +-
     tests/test_evidence_record.py                | 100 ++++++++++++++++++++++++++-
     tests/test_factory_agent.py                  |   5 ++
     tests/test_skills.py                         |   5 +-
     9 files changed, 197 insertions(+), 18 deletions(-)
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts tests/test_evidence_record.py scripts
Exit: 0
Output:
    +    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    +    # One level only: `\\\\` cited for a run of `\` doesn't match it.
    +    found = _hooked(tmp_path, FIND.replace("\\", "\\\\\\\\"))
    +    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    +    rel = "build/round-1.md"
    +    # One way only: a run of `\\` is never matched by a citation of `\`.
    +    ran = [_call("printf 'a\\\\b'", 0)]
    +    found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\b'\n", ran)
    +    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    +    # A citation that matches as written is judged as written, its red run red.
    +    both = [_call("printf 'a\\\\b'", 1), _call("printf 'a\\b'", 0)]
    +    found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\\\b'\n", both)
    +    assert len(found) == 1 and "its last run exited 1" in found[0], found
    +    # A doubled citation of a call the harness refused before it ran says so, as written would.
    +    refused = [_call("printf 'a\\b'", None, why=DENIED)]
    +    found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\\\b'\n", refused)
    +    assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
    +
    +
     # ---------------------------------------------------------------- 322: a `cd` home after a trip

### Call 4

Command:
    ls tests/fixtures/stream-hook-refusal.jsonl && uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "hook or doubled or prompts_ask or mend_markers" 2>&1 | tail -8
Exit: 0
Output:
    tests/fixtures/stream-hook-refusal.jsonl
    ........                                                                 [100%]
    8 passed, 66 deselected in 4.37s

## Run 2

Session: 08d59aac-1164-4e93-bd8e-05facfbce791
Task: mend
Replaced: 99c32ee29eccf863

### Call 1

Command:
    cd .sdlc/work/402-evidence-reads-escapes-and-hook-refusals && ls -R . | head -50 && cat intent.md && cat decisions.md 2>/dev/null | head -40
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 2

Command:
    git status --short | head -20; git log --oneline -5
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 3

Command:
    ls tests/fixtures/stream-hook-refusal.jsonl && uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "hook or doubled or prompts_ask or mend_markers"
Exit: 0
Output:
    tests/fixtures/stream-hook-refusal.jsonl
    ........                                                                 [100%]
    8 passed, 66 deselected in 0.94s

### Call 4

Command:
    grep -n -i "fenced" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/agents/resolver.md
Exit: 0
Output:
    plugins/factory/agents/builder.md:275:and cite that file's run. Put the `$ ` lines in a fenced block, each command as you typed it:
    plugins/factory/agents/reviewer-behaviour.md:130:that file's run. Put the `$ ` lines in a fenced block, each command as you typed it: outside a
    plugins/factory/agents/resolver.md:75:it, or put the script in a file and cite that file's run. Put the `$ ` lines in a fenced block,

