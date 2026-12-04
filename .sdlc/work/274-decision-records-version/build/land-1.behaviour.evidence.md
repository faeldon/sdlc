# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 498f4e0a-6b26-44fe-b384-e005779ff575
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/274-decision-records-version; cat .sdlc/work/274-decision-records-version/intent.md | head -60; ls .sdlc/work/274-decision-records-version .sdlc/work/274-decision-records-version/build; git diff --stat bd2ec8f68611aa155e8b0985996fb130b5a6196c...HEAD
Exit: 0
Output:
     .../runs/spec-draft.md                             |  104 ++
     .../runs/spec-questions.md                         |    6 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/274-decision-records-version/runs/step.md |    6 +
     .sdlc/work/274-decision-records-version/spec.md    |  104 ++
     plugins/factory/README.md                          |    7 +-
     plugins/factory/agents/builder.md                  |    5 +-
     plugins/factory/agents/reviewer-code.md            |    5 +
     plugins/factory/prompts/common.md                  |    4 +
     plugins/factory/prompts/decided.md                 |    4 +
     plugins/factory/prompts/review.md                  |    4 +
     plugins/factory/scripts/factory.py                 |   94 +-
     plugins/factory/skills/build/SKILL.md              |    4 +-
     plugins/factory/skills/decide/SKILL.md             |    9 +
     tests/prompts/decided-version.txt                  |    5 +
     tests/prompts/review-versions.txt                  |    1 +
     tests/prompts/rework-versions.txt                  |    6 +
     tests/test_factory_decisions.py                    |  149 +-
     tests/test_prompts.py                              |  110 ++
     47 files changed, 2720 insertions(+), 12 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/274-decision-records-version; cat .sdlc/work/274-decision-records-version/build/land-1.md; cat .sdlc/work/274-decision-records-version/build/round-1.gate.md | head -20; git diff bd2ec8f...HEAD -- plugins/factory/scripts/factory.py; ls .sdlc/work/274-decision-records-version/checks.md
Exit: 1
Output:
    +                    f"{m['id']}: approved @ {m['approved']}, "
    +                    + (f"round {m['round']}'s report names {m['named']}" if m["named"]
    +                       else "the builder's reports name none")
    +                    for m in mismatches
    +                ]  # fmt: skip
    +                prompt += " " + prompt_part("review", "versions", mismatches="; ".join(said))
             return prompt, reviews_dir / f"{role}.md", False
         if task == "arbitrate":
             current = next(r for r in state["rounds"] if r["round"] == rnd)
    @@ -6657,6 +6734,9 @@ def _task_prompt(
             if entry is None or not entry["decided"]:
                 return f"{decided} isn't a decided line in decisions.md"
             prompt = prompt_part("decided", "main", decided=decided, answer=entry["answer"])
    +        if entry.get("version"):
    +            prompt += " " + prompt_part("decided", "version", decided=decided,
    +                                        version=entry["version"])  # fmt: skip
             if not entry["source"].startswith("builder"):
                 prompt += " " + prompt_part("decided", "reviews", round=reviewed, rel=rel)
             target = folder / "build" / f"round-{reviewed + 1}.md"
    ls: .sdlc/work/274-decision-records-version/checks.md: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/274-decision-records-version; sed -n 1,104p .sdlc/work/274-decision-records-version/spec.md
Exit: 0
Output:
    - **`decide` answers nothing itself.** It asks for the version and records the person's words. It never fills one in.

    No invariant needs to change.

    ## Alternatives rejected

    - **A separate ledger line for the version** (an indented `- VERSION:` under the decided line, like `- OPTION:`). `decide` and `build` edit "that line alone", and `sub_lines()` stops at the first line that isn't an option or a why. One edit
    - **Stripping the version out of `answer`.** The board, ship's ledger view and `decide`'s list all show `answer`, and would stop showing which version was approved, which is the gap the intent is about.
    - **Offering the version from the artifact's own record.** The plugin knows nothing about a host's design tool or document store. Reading one would mean a host command or a tracker-like adapter per tool, and the intent keeps what a version
    - **The script stopping the run on a mismatch** (a `verdicts` problem, a mend, or an escalation). A mismatch is a build that went to the wrong input, which the builder can fix. The review, arbiter and rework loop is the path for that, and a
    - **The behaviour reviewer or the approver comparing.** The behaviour check runs the change and has nothing that tells it which artifact version the code follows. The approver runs once, after the rounds, when only escalation is left, thoug
    - **Telling every reviewer.** That gives up to seven identical CHANGEs for the arbiter to merge, and noise in every reply.
    - **Parsing the version in `factory_records.py` too.** No core reader needs it. Adding it would mean a new pinned copy for nothing.

    ## Verification

    - `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_skills.py -n auto`: all pass, including the tests R1–R9 name.
    - `./check.sh`: ruff, format check, the full suite and `claude plugin validate --strict` all green.
    - For the person: `sdlc.py run-cases` for the `decide` and `build` cases (paid). They pass, and a `decide` case approving an artifact records `→ decided: … @ <version>`.
    - For the person: one factory run on a scratch change where `decide` records `approved @ v2` and the builder's report says `- VERSION: D1: v1`. The code reviewer's `reviews/round-<n>/code.md` holds a `- CHANGE:` naming the mismatch, the arb

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/274-decision-records-version; uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_skills.py -n auto 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ......................................................................   [100%]
    718 passed in 30.36s

## Run 2

Session: cc483e40-4cc6-45fb-add1-70b98ced3eb3
Task: land-mend

### Call 1

Command:
    git diff bd2ec8f68611aa155e8b0985996fb130b5a6196c...HEAD --stat
Exit: 0
Output:
     .../runs/spec-draft.md                             |  104 ++
     .../runs/spec-questions.md                         |    6 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/274-decision-records-version/runs/step.md |    6 +
     .sdlc/work/274-decision-records-version/spec.md    |  104 ++
     plugins/factory/README.md                          |    7 +-
     plugins/factory/agents/builder.md                  |    5 +-
     plugins/factory/agents/reviewer-code.md            |    5 +
     plugins/factory/prompts/common.md                  |    4 +
     plugins/factory/prompts/decided.md                 |    4 +
     plugins/factory/prompts/review.md                  |    4 +
     plugins/factory/scripts/factory.py                 |   94 +-
     plugins/factory/skills/build/SKILL.md              |    4 +-
     plugins/factory/skills/decide/SKILL.md             |    9 +
     tests/prompts/decided-version.txt                  |    5 +
     tests/prompts/review-versions.txt                  |    1 +
     tests/prompts/rework-versions.txt                  |    6 +
     tests/test_factory_decisions.py                    |  149 +-
     tests/test_prompts.py                              |  110 ++
     47 files changed, 2720 insertions(+), 12 deletions(-)

### Call 2

Command:
    cat .sdlc/work/274-decision-records-version/build/round-1.gate.md; ls .sdlc/work/274-decision-records-version/ .sdlc/work/274-decision-records-version/build
Exit: 0
Output:
    .sdlc/work/274-decision-records-version/:
    build
    decision.md
    entries.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/274-decision-records-version/build:
    land-1.behaviour.evidence.md
    land-1.evidence.md
    land-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    cat .sdlc/work/274-decision-records-version/spec.md .sdlc/work/274-decision-records-version/build/land-1.md
Exit: 0
Output:
    - For the person: one factory run on a scratch change where `decide` records `approved @ v2` and the builder's report says `- VERSION: D1: v1`. The code reviewer's `reviews/round-<n>/code.md` holds a `- CHANGE:` naming the mismatch, the arb

    Both conflicts are resolved by keeping both sides, and the two test files pass.

    **`tests/test_prompts.py`**
    - The `PROSE` tuple conflicted because each side added entries at the end.
    - I kept the earlier changes' `"This is the docs-only round"` (from 271 in the stack).
    - I kept 274's three entries: `"approved these versions in decisions.md"`, `"build from that version, and name it"` and `"don't name the version the person approved"`.

    **`tests/test_factory_decisions.py`**
    - Both sides appended at the end of the file.
    - I kept 262's reconsider-note tests (`RECONSIDER_NOTE`, the three tests and the `reconsider_look` parametrized test) unchanged.
    - After them I kept all of 274's version tests (`_write_ledger`, `VERSIONED`, the R1/R2/R3/R6/R9 tests). I added two blank lines between the two blocks.

    I changed no other file and noticed nothing else to flag.

    ## Evidence

    $ grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_factory_decisions.py tests/test_prompts.py; sed -n 1790,1800p tests/test_factory_decisions.py; uv run --group dev ruff format --check tests/test_factory_decisions.py tests/test_prompts.py
    $ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py

### Call 4

Command:
    git diff bd2ec8f68611aa155e8b0985996fb130b5a6196c...HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    +                said = [
    +                    f"{m['id']}: approved @ {m['approved']}, "
    +                    + (f"round {m['round']}'s report names {m['named']}" if m["named"]
    +                       else "the builder's reports name none")
    +                    for m in mismatches
    +                ]  # fmt: skip
    +                prompt += " " + prompt_part("review", "versions", mismatches="; ".join(said))
             return prompt, reviews_dir / f"{role}.md", False
         if task == "arbitrate":
             current = next(r for r in state["rounds"] if r["round"] == rnd)
    @@ -6657,6 +6734,9 @@ def _task_prompt(
             if entry is None or not entry["decided"]:
                 return f"{decided} isn't a decided line in decisions.md"
             prompt = prompt_part("decided", "main", decided=decided, answer=entry["answer"])
    +        if entry.get("version"):
    +            prompt += " " + prompt_part("decided", "version", decided=decided,
    +                                        version=entry["version"])  # fmt: skip
             if not entry["source"].startswith("builder"):
                 prompt += " " + prompt_part("decided", "reviews", round=reviewed, rel=rel)
             target = folder / "build" / f"round-{reviewed + 1}.md"

### Call 5

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_skills.py -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ......................................................................   [100%]
    718 passed in 19.69s

### Call 6

Command:
    ls .sdlc/work/274-decision-records-version/checks.md; git status --short | head
Exit: 0
Output:
    ls: .sdlc/work/274-decision-records-version/checks.md: No such file or directory
     M .sdlc/work/274-decision-records-version/runs/costs.jsonl
     M .sdlc/work/274-decision-records-version/runs/land-step.md
     M .sdlc/work/274-decision-records-version/runs/land-times.jsonl
     M .sdlc/work/274-decision-records-version/runs/reviewer-behaviour.sessions
     M .sdlc/work/274-decision-records-version/runs/reviewer-code.sessions
     M .sdlc/work/274-decision-records-version/runs/reviewer-docs.sessions
     M .sdlc/work/274-decision-records-version/runs/reviewer-test.sessions
    ?? .sdlc/work/274-decision-records-version/build/land-1.behaviour.evidence.md
    ?? .sdlc/work/274-decision-records-version/reviews/land-1/

