# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3b3eb8e3-8072-45ae-8324-481d8edde554
Task: land-review

### Call 1

Command:
    ls .sdlc/work/642-evidence-informs-never-stops .sdlc/work/642-evidence-informs-never-stops/build; cat .sdlc/work/642-evidence-informs-never-stops/intent.md; git diff 8ab62d49eba706854798888f57bd613eba6a2fb0...HEAD --stat
Exit: 0
Output:
     plugins/factory/agents/reviewer-test.md            |    7 +
     plugins/factory/prompts/mend.md                    |    2 +-
     plugins/factory/scripts/evidence.py                | 1133 ++------------
     plugins/factory/scripts/factory.py                 |   82 +-
     plugins/factory/skills/build/SKILL.md              |    4 +-
     scripts/retro.py                                   |   20 +-
     scripts/run_records.py                             |   27 +-
     tests/fixtures/evidence-327-behaviour.evidence.md  |  672 --------
     tests/fixtures/evidence-327-behaviour.md           |   35 -
     tests/prompts/mend-builder.txt                     |    2 +-
     tests/prompts/patch-mend-builder.txt               |    2 +-
     tests/prompts/reask-builder.txt                    |    2 +-
     tests/test_evidence_record.py                      | 1633 ++------------------
     tests/test_factory_agent.py                        |  239 +--
     tests/test_factory_depth.py                        |    8 +-
     tests/test_modules.py                              |   45 +-
     tests/test_patch_round.py                          |   44 +
     tests/test_retro.py                                |   39 +
     tests/test_skills.py                               |   19 +-
     64 files changed, 2671 insertions(+), 3581 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops/.sdlc/work/642-evidence-informs-never-stops && cat checks.md build/round-1.gate.md build/land-1.gate.md; sed -n 1,109p spec.md
Exit: 0
Output:
    No invariant needs to move.

    ## Alternatives rejected

    - **Keep the stop and teach it more shapes.** 582, 607 and 611 did this. The audit of 62 stops found none that caught a false claim of success, and 17 that were the check misreading the record. More rules would mean more prose to the model
    - **Turn the judge's refusals into advisory findings.** This keeps all the matching code, and at the audit's rate (one claim in 62 false, and that one false in the safe direction) the reviewers and the person would mostly read noise. A revi
    - **Remove the record too** (the subtraction under the addition). It costs nothing to write and is the only thing a reviewer can check a claim against. The intent keeps it.
    - **Remove the pipe stage capture now.** Its first reason, the judge, is gone. But the record's `Stages:` line is what shows a reviewer a red `pytest` behind a green `tail`, and the intent keeps the record as it is. It is a candidate for a
    - **Drop the `## Evidence` heading from the builder's and resolver's reports.** `holds()` picks which of a session's replies is the report by that heading. Without it the picker would need a guess, and a background notice answered after the
    - **"Latest run" for the builder's ran-nothing check, as the behaviour check has.** It would newly stop a resumed builder whose report rests on its earlier session's runs, a stop the intent never asked for.
    - **Tell reviewers to read the record only on a deep diff or a sensitive path.** That would be a conditional rule in the prompt. The pointer is one line either way, and the reviewer already decides which claims its review rests on.
    - **Count nothing in place of the citation causes.** No figure would then show a rise in false claims after the guard leaves, which is exactly what the product's Bet says would put a removal back. (Still the person's call; see the questions

    ## Verification

    - `./check.sh`: ruff and the format check clean, pytest green with no test deselected, `claude plugin validate --strict` passing. The summary line shows the suite ran a non-zero count.
    - `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_patch_round.py tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py`: all pass. R1's eight cases and R3's and R4's stops are among them.
    - `uv run --quiet --script plugins/factory/scripts/factory.py accept <NNN>` (the landing's run of `checks.md`): each section named in R10 to R13 exits 0.
    - `wc -l plugins/factory/scripts/evidence.py`: 1,200 or fewer.
    - **The person's:** the next factory builds after this lands. Their `runs/mend-causes` hold no `never-run`, `red-run`, `no-exit`, `part-run`, `read-cited`, `refused` or `hook-refused`, and no `runs/never-ran.jsonl` appears. The next `/sdlc:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops && wc -l plugins/factory/scripts/evidence.py && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_patch_round.py tests/test_retro.py tests/test_modules.py 2>&1 | tail -5; git grep -n -E 'cited_commands|never_ran_findings|replaced_digest|CITED_|READ_NOT_RUN|EVIDENCE_NO_SECTION' -- plugins scripts | head; grep -c 'Evidence' plugins/factory/agents/builder.md; grep -n 'record' plugins/factory/agents/reviewer-code.md | head
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:13118:CITED_EXTS = frozenset({
    scripts/sdlc.py:13123:CITED_TOKEN_RE = <redacted>
    scripts/sdlc.py:13124:CITED_NAME_RE = re.compile(r"`([A-Za-z_][\w.]*)\([^`]*\)`")
    scripts/sdlc.py:13126:CITED_LINE_RE = re.compile(r":\d+(?:-\d+)?$")
    scripts/sdlc.py:13137:    `CITED_EXTS` extension, a trailing `:<line>` dropped; and `names`, each backticked identifier
    scripts/sdlc.py:13143:            paths.append(CITED_LINE_RE.sub("", p))
    scripts/sdlc.py:13147:        names += [m.group(1).rsplit(".", 1)[-1] for m in CITED_NAME_RE.finditer(line)]
    scripts/sdlc.py:13148:        for m in CITED_TOKEN_RE.finditer(line):
    scripts/sdlc.py:13153:            if "/" in token or ext in CITED_EXTS:
    scripts/sdlc.py:13154:                paths.append(CITED_LINE_RE.sub("", token))
    3
    35:report goes too) is its session's evidence record, `build/<kind>-<n>.evidence.md`, written by the
    37:recorded, and its output's last lines. The report's `## Evidence` says in prose what was run; a
    38:claim in the report the record contradicts is a finding weighed like any other, named with the
    39:record's path, and never a refusal of how the report is worded.
    46:record is the bisect's, which lands nothing). `factory.py`
    47:ran it on this build before any reviewer, and its record is
    52:The gate's record is the suite's result for this round (with `Scope: round`, the tests the round
    176:and no arbiter reads them: they are recorded in the change's `findings.md`), what is done well
    187:nit) is carried to the change's notes. A nit without weights is only recorded. Say when you're

### Call 4

Command:
    git grep -n -E '^(def )?(cited_commands|citations_digest|never_ran_findings|_never_ran_shape|_expected_run|_found|_wrong|_inside_run|_unread_run|CITED_[A-Z_]+|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING|SHAPE_[A-Z]+|replaced_digest|never_ran_line)\b' -- plugins/factory/scripts scripts; echo exit $?; git log -1 --format=%H -- scripts/sdlc.py; git diff 8ab62d49...HEAD -- scripts/sdlc.py | head -3
Exit: 0
Stages: 0 0
Output:
    exit 1
    060a0f020f40e8929a838bae9d6feb0f91caac83

### Call 5

Command:
    git grep -n -E '^(def )?CITED_[A-Z_]+' -- scripts | head -3; echo ---; git grep -n -E '^(def )?CITED_[A-Z_]+\b' -- scripts | head -3; echo ---; git grep -n -P '^(def )?CITED_[A-Z_]+\b' -- scripts | head -3
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:13118:CITED_EXTS = frozenset({
    scripts/sdlc.py:13123:CITED_TOKEN_RE = <redacted>
    scripts/sdlc.py:13124:CITED_NAME_RE = re.compile(r"`([A-Za-z_][\w.]*)\([^`]*\)`")
    ---
    ---
    scripts/sdlc.py:13118:CITED_EXTS = frozenset({
    scripts/sdlc.py:13123:CITED_TOKEN_RE = <redacted>
    scripts/sdlc.py:13124:CITED_NAME_RE = re.compile(r"`([A-Za-z_][\w.]*)\([^`]*\)`")

