# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7e724001-497e-4e27-b6da-78275732cd8a
Task: review

### Call 1

Command:
    ls .sdlc/work/344-rework-spend-by-cause .sdlc/work/344-rework-spend-by-cause/build .sdlc/work/344-rework-spend-by-cause/reviews/* && git log --oneline | head -8 && git status --short
Exit: 0
Output:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M scripts/factory_records.py
     M scripts/retro.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/344-rework-spend-by-cause/

### Call 2

Command:
    cat .sdlc/work/344-rework-spend-by-cause/{intent.md,spec.md,decisions.md} .sdlc/work/344-rework-spend-by-cause/build/round-2.gate.md; ls .sdlc/work/344-rework-spend-by-cause/checks.md; cat .sdlc/work/344-rework-spend-by-cause/reviews/round-1/{behaviour,verified}.md
Exit: 0
Output:
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "rework or cost or waste or greys_a_thin_headline or row_counts_in_one_part or largest_remainder"

    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_an_answer_or_direction_run_counts_wholly_under_its_cause tests/test_retro.py::test_a_later_rounds_review_is_shared_by_the_runs_that_sent_it_back

    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py
    - KEPT: code: C1: scripts/retro.py:921: each cause's dollars are rounded to 4 places separately, so a $0.10 three-way split sums to 0.0999 against a part of 0.1 (breaks R7); keep 6 places in the block, round to 4 only in `_rework_text()`, a
    - KEPT: code: C2: scripts/retro.py:924: `rounds` counts `(change, None)` as a round sent back; count only shares with `sent` set, and assert `rounds` 0, `runs` 1 for a rework row with no sender
    - KEPT: test: C3: tests/test_retro.py: add an R3 case with a sender outside the `rework` part (a first-round `decided` run) and a later-round `build` follower; no current test covers either
    - KEPT: test: C4: tests/test_retro.py: every cause's `rounds` and `changes` is 1 in the R7 fixture; add a case that tells them apart (`rounds` 3, `changes` 2)
    - KEPT: test: C5: tests/test_retro.py: the R9 ordering assertion still passes without `rank`; render a block where `other` and `unattributed` have the most dollars and assert they print last
    - KEPT: test: C6: tests/test_retro.py: no R5 case separates largest remainder from first-in-`REWORK_CAUSES`; add one `code` and two `test` KEPT lines on $0.10 and assert 0.033333 and 0.066667
    - KEPT: test: C7: tests/test_retro.py: no fixture has a change left out of `waste` that has a `rework`-part row; add one and assert the block's `causes`, `n` and sums don't move

    ## Notes

    - **What I ran:** I read `intent.md`, `spec.md`, `plan.md`, the gate record, `git status` and the diff of `scripts/` and `tests/`. I ran no tests; all seven claims settle by reading.
    - **Gate:** the build round's `./round-check.sh` passed on attempt 2. Attempt 1 failed on one coverage-line assertion.
    - **C1:** the three shares are 0.033334, 0.033333 and 0.033333, and each rounds to 0.0333. Minutes are already in ten-thousandths, so only dollars are affected.
    - **C2:** the spec's Design can be read as giving a follower with no sender `sent` R−1. The code sets None, and R4 says no run sent that round back, so not counting it as a round is consistent with R7. The fix must still count `002`'s unrec
    - **C6:** with one `code` and two `test` lines, the exact shares are 33333.33 and 66666.67 micro-dollars. The leftover unit goes to `test`, while a first-in-order rule would give it to `code`.

### Call 3

Command:
    git diff; cat .sdlc/work/344-rework-spend-by-cause/build/round-2.md
Exit: 0
Output:
     `by_model` split every run's dollars and minutes; `unknown` counts the rows with no dollars and
     `untagged` the rows with no purpose. A change with no dollars is in no figure, never a $0: `cost`
     and `waste` each carry `coverage` and `missing_because`, under `built by hand`, `no agent runs
    -recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`. `changes`, each
    -change's own figures, is printed only with `--metrics`. The report's *Coverage* lines say how far
    -`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures.
    +recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`.
    +`waste.rework_causes` splits the `rework` part by what sent the build back, from the records alone:
    +a `rework` run is shared among the reviewer roles of its round's `- KEPT:` lines in
    +`reviews/round-<N>/verified.md`, by line count (`- DROPPED:` lines never count, and a role no
    +reviewer has is `other`); a later round's `decided` run is wholly `answer` (a ledger answer, the
    +person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
    +and `arbitrate` runs are shared equally among the `rework`, `decided` and `direct` runs that sent
    +the round before back. What the records can't say is `unattributed`, never dropped. Shares are
    +whole micro-dollars and ten-thousandths of a minute, leftovers to the largest remainders, so they
    +sum to the run. Its `causes` give each cause's `usd` (to six places, so they add up to the
    +`rework` part), `minutes`, `runs`, `rounds` (each change's round sent back that gave it a share;
    +a share no round sent back counts in none) and `changes`, over the same changes as `waste`; its
    ...
    </persisted-output>

### Call 4

Command:
    git diff scripts/ && grep -n "report" .gitignore; sed -n '/\[retro\]/,/^\[/p' .sdlc/config.toml; grep -n "def cmd_retro\b" -A70 scripts/retro.py | grep -nE "report|write|\.sdlc"
Exit: 0
Output:
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    2:5324-    root: Path, metrics: bool = False, report: bool = False, insights: bool = False
    5:5327-    (their medians are always there), or with `report` the report `retro-commit` would write, as
    11:5333-    if report:
    15:5337-        print(retro_report(home, cfg, date.today(), answers, experience), end="")
    53:5375-    the register, the product doc's outcomes, and the report it writes itself, and nothing else,
    55:5377-    rendered into the report's `{{insights}}`, never committed, and removed once the commit is
    68:5390-    report: dict = {

### Call 5

Command:
    git diff tests/; cat /tmp/behav344.nYGrhi/lines.py /tmp/behav344.nYGrhi/sum.py 2>/dev/null
Exit: 0
Output:
    before = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
    out = json.loads(run("retro", "--insights"))
    after = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
    def find(o):
        if isinstance(o, dict):
            if "rework_causes" in o:
                yield o
            for v in o.values():
                yield from find(v)
        elif isinstance(o, list):
            for v in o:
                yield from find(v)

    waste = next(find(out))
    block, part = waste["rework_causes"], waste["parts"]["rework"]
    print(json.dumps(block, indent=2))
    print("rework part", part)
    for key in ("usd", "minutes"):
        print(key, "causes", round(sum(c[key] for c in block["causes"].values()), 4), "part", part[key])
    print("tree unchanged", before == after)

### Call 6

Command:
    python3 /tmp/behav344.nYGrhi/lines.py
Exit: 0
Output:
    - Coverage, rework by cause: 3 of 3 changes.
    Waste share: 0.14 of the dollars ($8.3205 of $60.3103), 0.2 of the minutes, over 6 changes; by part: spec $9.4486 (6 runs), build $41.3828 (44 runs), rework $6.9442 (16 runs), mend $1.3763 (4 runs), land $1.1585 (4 runs).
    Rework by cause: test $4.003 (3 rounds, 16 runs), answer $1.2214 (2 rounds, 9 runs), code $1.2152 (2 rounds, 11 runs), docs $0.5046 (1 rounds, 5 runs); n 3.

### Call 7

Command:
    python3 /tmp/behav344.nYGrhi/sum.py
Exit: 0
Output:
        "answer": {
          "usd": 1.221369,
          "minutes": 8.8384,
          "runs": 9,
          "rounds": 2,
          "changes": 2
        }
      },
      "n": 3,
      "coverage": {
        "measured": 3,
        "of": 3,
        "greyed": false
      },
      "missing_because": {}
    }
    rework part {'usd': 6.9442, 'minutes': 44.7169, 'runs': 16}
    usd causes 6.9442 part 6.9442
    minutes causes 44.7169 part 44.7169
    tree unchanged True

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "rework or cost or waste or greys_a_thin_headline or row_counts_in_one_part or largest_remainder or rounds_answer or unattributed"
Exit: 0
Output:
    ..........................                                               [100%]
    26 passed, 297 deselected in 80.29s (0:01:20)

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 51%]
    ....................................................................     [100%]
    140 passed in 48.62s

