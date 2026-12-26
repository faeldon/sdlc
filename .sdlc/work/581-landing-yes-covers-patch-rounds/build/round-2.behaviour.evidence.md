# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 082aea98-e362-444d-9cb7-707210d1d58d
Task: review

### Call 1

Command:
    ls .sdlc/work/581-landing-yes-covers-patch-rounds .sdlc/work/581-landing-yes-covers-patch-rounds/build; cat .sdlc/work/581-landing-yes-covers-patch-rounds/build/round-2.gate.md | head -30; cat .sdlc/work/581-landing-yes-covers-patch-rounds/checks.md; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
      printf '%s' "$text" | grep -qF 'fourth' || { echo "$f: doesn't say a fourth round stops it"; exit 1; }
      printf '%s' "$text" | grep -qF 'terms' || { echo "$f: doesn't say changed terms stop it"; exit 1; }
      if printf '%s' "$text" | grep -qiF 'landing never edits code'; then echo "$f: still says the landing never edits code"; exit 1; fi
    done
    ```
     scripts/run_records.py                      |  31 +-
     tests/in_process.py                         |   1 +
     tests/test_board.py                         |   6 +-
     tests/test_land.py                          |  30 +-
     tests/test_modules.py                       |   7 +
     tests/test_patch_lifecycle.py               |  78 +++-
     tests/test_patch_round.py                   | 300 ++++++++++++-
     tests/test_prompts.py                       |  33 +-
     tests/test_retro.py                         |  11 +-
     tests/test_short_questions.py               |  10 +
     tests/test_skills.py                        |   4 +-
     tests/test_train.py                         | 672 +++++++++++++++++++++++++++-
     tests/test_train_lifecycle.py               |   8 +
     tests/train_driver.py                       |  94 +++-
     30 files changed, 2284 insertions(+), 156 deletions(-)

### Call 2

Command:
    grep -n "instruct --hook\|orienting" AGENTS.md | head; awk 'length>110{print FILENAME":"FNR": "length}' plugins/factory/README.md | head; grep -n "sha256\|def _reply_current\|def record_review_build\|verified" plugins/factory/scripts/patch_round.py | head -50; for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do text=$(tr -s '[:space:]' ' ' < "$f"); printf '%s' "$text" | grep -qiF 'in place' || echo "$f no inplace"; printf '%s' "$text" | grep -qF 'fourth' || echo "$f nofourth"; printf '%s' "$text" | grep -qF 'terms' || echo "$f noterms"; printf '%s' "$text" | grep -qiF 'landing never edits code' && echo "$f still"; done; echo done
Exit: 0
Output:
    423:`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the
    plugins/factory/README.md:95: 113
    plugins/factory/README.md:135: 159
    plugins/factory/README.md:244: 111
    plugins/factory/README.md:246: 120
    plugins/factory/README.md:315: 129
    plugins/factory/README.md:399: 113
    plugins/factory/README.md:425: 135
    plugins/factory/README.md:472: 127
    plugins/factory/README.md:488: 194
    plugins/factory/README.md:490: 174
    84:    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
    519:        verified, wrong = factory.read_verified(
    522:        if verified is None:
    526:        kept = verified["kept"]
    535:def _reply_current(root: Path, folder: Path, where: Path, name: str, built: str) -> bool:
    536:    """Whether a train round's reply `<name>.md` (a reviewer's, or the arbiter's `verified`) is
    564:def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
    566:    `verified.md`), just written by `cmd_agent`: the build its session read as it started
    done

### Call 3

Command:
    sed -n 500,620p plugins/factory/scripts/patch_round.py; git diff $(git merge-base HEAD main) -- plugins/factory/README.md | grep -n "^[-+].*in place" | head
Exit: 0
Output:
            roles.add("code")
        if due:
            roles |= set(full)
        return [r for r in factory.run_records.REVIEWERS if r in roles]


    def train_rounds(root: Path, folder: Path, began: str | None) -> dict[int, dict]:
        """The patch rounds the landing train begun at `began` opened on change `folder` (581 R11),
        their ask records by round, oldest first: counted across the train's moves of the base."""
        if not began:
            return {}
        asks = factory.patch_asks(root, folder)
        return {k: asks[k] for k in sorted(asks) if asks[k]["opened"] == began}


    def done_record(root: Path, folder: Path, k: int) -> dict | None:
        """A done round's record (581 R8, R12): `{kept, tree}`, its `KEPT:` lines as `<role>:
    12:+  tip is bisected by prefix, and the train patches the change at fault in place (below); in
    25:+  step itself and starts the landing's agents, patches in place a change the gate found at fault
    38:+  patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,

### Call 4

Command:
    sed -n 236,248p plugins/factory/README.md; git diff $(git merge-base HEAD main) -U0 -- plugins/factory/README.md | grep '^+' | awk 'length>104' | cut -c1-80
Exit: 0
Output:
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, patches in place a change the gate found at fault
      or whose landing review kept changes, as your yes approved, runs each change's acceptance checks
      again as stacked while its `checks.md` is the
      one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base
      branch's `[commands] build` once at the tip when a change
      calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), reusing an earlier landing's green build instead when the tip differs from it
      only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
      base commit with the same changes in the same order (its build record says `build: reused from
      land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
      build, acceptance checks that ran out of time as stacked, checks changed since your yes that the
      script's read-only list and the approver haven't both cleared, a refused push, a deploy that
    +| `check` | a train's round alone: `gate --patch` and each of its reviewers by
    +| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verifie
    +| `done` | nothing: `patch-verdicts --record` wrote its done record and snapsho
    +| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a rev

### Call 5

Command:
    SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_patch_round.py -q -n 2 -k "reply or verified or rewrote or vouch" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 0.91s

### Call 6

Command:
    grep -n "def test.*\(builder\|rewr\|forg\|hash\|digest\|current\)" tests/test_patch_round.py tests/test_train.py | head -20
Exit: 0
Output:
    tests/test_patch_round.py:809:def test_a_reply_rewritten_after_its_record_counts_for_nothing(

### Call 7

Command:
    SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_patch_round.py -q -n 2 -k "rewritten" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.99s

