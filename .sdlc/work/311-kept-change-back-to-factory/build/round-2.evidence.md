# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9cc6ec4f-ff7c-413a-a557-04c93662a796
Task: decided

### Call 1

Command:
    cat .sdlc/work/311-kept-change-back-to-factory/decisions.md; ls .sdlc/work/311-kept-change-back-to-factory/reviews/round-1/; cat .sdlc/work/311-kept-change-back-to-factory/reviews/round-1/verified.md 2>/dev/null
Exit: 1
Output:
    - [ ] D1 (builder round 1, default): Leave `land --close`'s refusal of a fix under `Sdlc-Landed: by=auto` as it is, even for a kept change whose rerun the person approved? Going ahead with leaving it unless told otherwise.
      - OPTION: leave close as is — 181 R9 and the spec's "never change `Sdlc-Landed:`" both hold; a kept change whose first landing approved itself still stops at close after its fix, for `/sdlc:close <NNN>` by hand (a close, not a ship)
      - OPTION: close reads the current train's `by=person` over the commit's old `by=auto` — the rerun lands with no stop; loosens 181 R9 (`test_a_fix_already_made_is_still_a_signal` would change), and the commit still says `by=auto`
      - OPTION: the rerun rewrites `Sdlc-Landed:` to `by=person` when the train is the person's — the record tells the truth and close passes; changes a trailer the spec rules out
      - WHY: the other two each break a rule the spec or an existing test fixes, so that is the person's call; leaving it costs one hand close in the auto case and nothing to undo
    - [x] D2 (behaviour round 1, blocking): A kept change whose first landing approved itself (`by=auto`) does not land after its fix: `land --close` refuses with "landed by=auto, and a fix was made while landing: the gate is the person's", alt
      - OPTION: the rerun records `Sdlc-Landed: by=person` when its train is the person's — the record says who approved and the change lands; needs the spec's "never change `Sdlc-Landed:`" relaxed to allow this one value
      - OPTION: close reads the current train's `by=person` over the commit's `by=auto` — the change lands with the commit message untouched; the history and the retrospective still count it as auto-landed
      - OPTION: leave it, as D1 assumes — no code change and 181 R9 holds as written; a self-approved kept change costs a fix round and then a stop at close for the person to finish by hand
      - WHY: the intent says a kept change costs one fix round, and a landing that approved itself reaches the review that can keep a change, so leaving it misses that outcome there
    - [ ] D3 (code round 1, default): Should a fix still count as tried when a restack opens a newer landing round after it? Assuming R2 as written, which the code follows.
      - OPTION: keep R2 as written — matches the spec and its test; if a restack after `land-fix` opens `land-<k+1>` (an earlier change ejected, or the base moved), a keep there has no ask of its own, so it reads as untried and the fix is offer
      - OPTION: count any ask in a round after an earlier kept one, up to the kept round — matches the design's "any fix after a kept round counts as the one try"; changes R2's wording, and a change whose fix was thrown away by an ejection woul
      - WHY: every further fix still needs the person's `yes, with a change`, so the worst case is one extra offer, not an unattended loop
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/311-kept-change-back-to-factory/.sdlc/work/311-kept-change-back-to-factory/reviews/round-1 && grep -H -E "^VERDICT|CHANGE:|DECISION|NIT" *.md
Exit: 0
Output:
    behaviour.md:VERDICT: PASS
    behaviour.md:- DECISION: [blocking] A kept change whose first landing approved itself (`by=auto`) does not land after its fix: `land --close` refuses with "landed by=auto, and a fix was made while landing: the gate is the person's", althoug
    test.md:VERDICT: PASS
    test.md:- NIT: tests/test_land.py:5043: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer
    test.md:- NIT: tests/test_land.py:5068: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass {tests S low}
    test.md:- NIT: plugins/factory/scripts/landing.py:2199: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no tes
    code.md:VERDICT: PASS
    code.md:- DECISION: [default] Should a fix still count as tried when a restack opens a newer landing round after it? Assuming R2 as written, which the code follows.
    code.md:- NIT: [correctness] plugins/factory/scripts/landing.py:2199: if `_say_fixed()` fails, or the process dies after `_amend_record()`, a rerun of `land-fix --commit` finds nothing changed and never reaches `_say_fixed()`. It then refus
    code.md:- NIT: [correctness] tests/test_land.py:5262: R6's "second conflict" case greps one source line of `cmd_resolve()` rather than driving the stop, so rewrapping that string breaks the test, and an unreachable message would still pass
    docs.md:VERDICT: PASS
    docs.md:- NIT: plugins/factory/README.md:197: the list of risk signals names "a fix made while landing" but not the new `kept` signal (changes the last landing review kept). The paragraph just above says such a landing "is never clear", so
    docs.md:- NIT: plugins/factory/README.md:187: `Fixed while landing (land-<n>): <the words>` is described only for a kept change's fix. `land-fix --commit` adds it for every landing fix that amends something, so the sentence belongs with the
    docs.md:- NIT: plugins/factory/README.md:184: a kept change whose first landing approved itself (`by=auto`) still stops at `land --close` after its fix, and needs `/sdlc:close <NNN>` by hand. The paragraph could say so. This is the build's
    security.md:VERDICT: PASS

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/311-kept-change-back-to-factory && sed -n 2366,2380p plugins/factory/scripts/landing.py | head -5; grep -n "def train_names" -A8 plugins/factory/scripts/landing.py; grep -n "def cmd_land_close" plugins/factory/scripts/landing.py
Exit: 0
Output:
    def write_train(root: Path, state: dict | None) -> None:
        """Write the train's state, or remove it (None): the train is over, and its end is logged
        (`_log_train()`) with the `began` of the state it removes."""
        path = train_path(root)
        if path is None:
    2408:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    2409-    """The train under way and change `folder`'s entry in it, while it is live; else None."""
    2410-    state = factory.read_train(root)
    2411-    if state is None or folder.name not in train_live(state):
    2412-        return None
    2413-    return state, state["changes"][folder.name]
    2414-
    2415-
    2416-def persons_impact(root: Path, folder: Path) -> str | None:
    1976:def cmd_land_close(root: Path, ident: str) -> int:

### Call 4

Command:
    uv run --group dev pytest -q tests/test_train.py -k "lands_through_a_fix" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
            The first train passed itself: the person's rerun records two's landing as theirs,
    E               AssertionError: {'refusals': ["landed by=auto, and a fix was made while landing: the gate is the person's"]}
    1 failed, 226 deselected in 59.02s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_train.py -k "lands_through_a_fix" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E   AttributeError: 'NoneType' object has no attribute 'LANDED'

### Call 6

Command:
    uv run --group dev pytest -q tests/test_train.py -k "lands_through_a_fix" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    1 passed, 226 deselected in 69.94s (0:01:09)

### Call 7

Command:
    sed -n 178,200p plugins/factory/README.md
Exit: 0
Output:
      and every reviewer at its depth reads it before it lands; a builder that finds it already made
      edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
      and that review all the same. Your words for it go into the change's
      `decisions.md` as a ticked `(person, fix)` line, never on a command line. A change ejected
      because its landing review kept changes isn't shipped by hand: its next landing shows the kept
      lines, offered as the fix, and is never clear; `yes, with a change` sends them, as written or as
      you edit them, to its builder, and its commit says `Fixed while landing (land-<n>): <the
      words>`. A change kept again after that fix is shipped by hand. Answer
      `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
      ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
      commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
      approver's `impact: major` is still a signal, whatever you give. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, acceptance checks not already
      passed on the build as it stands, skills' cases in
      scope (and any that failed, hit the sandbox or were skipped), undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),

### Call 8

Command:
    grep -n "kept again after" plugins/factory/README.md tests/test_skills.py
Exit: 0
Output:
    plugins/factory/README.md:190:  passed itself, since your yes passed the fix. A change kept again after that fix is shipped by
    tests/test_skills.py:1935:    assert "kept again after that fix is shipped by hand" in readme

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 10

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_skills.py tests/test_modules.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ....................................                                     [100%]
    900 passed in 307.26s (0:05:07)

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or reviewed_afresh or unreadable or close"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ......................                                                   [100%]
    22 passed in 198.74s (0:03:18)

