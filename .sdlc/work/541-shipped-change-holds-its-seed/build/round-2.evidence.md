# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6c842f29-8fb8-49d7-9613-78c700045699
Task: rework

### Call 1

Command:
    cat .sdlc/work/541-shipped-change-holds-its-seed/reviews/round-1/verified.md; ls .sdlc/work/541-shipped-change-holds-its-seed; grep -n "D1" -A6 .sdlc/work/541-shipped-change-holds-its-seed/decisions.md; git grep -nE "no open change (builds|takes)|open change (builds|takes)" -- docs README.md guide plugins/factory/README.md scripts/board.py scripts/board.html scripts/sdlc.py skills
Exit: 0
Output:
    reviews
    runs
    3:- [ ] D1 (builder round 1, default): Should a seed that comes after a shipped change's seed read `ready` with a wait on that change, as behind an open change? Going ahead with that unless told otherwise.
    4-  - OPTION: `ready`, with the shipped change in `depends_on` — the same rule for open and shipped, and the new change can be held until the first one closes; the seed is listed before that close
    5-  - OPTION: `waiting` until the `Close` commit — follows the Outcome's words; needs a separate rule for shipped changes, and the seed would go from `ready` back to `waiting` when the first change ships
    6-  - WHY: the Outcome's first line says a shipped change holds seeds "exactly as an open change does"
    7-  - REASON: spec
    8-- [ ] D2 (builder round 1, finding): The Outcome says a seed that comes after a shipped change's seed "stays `waiting` … as it would for an open change", but behind an open change such a seed reads `ready`, with that change's number in `d
    9-- [ ] D3 (builder round 1, finding): The Approach says `next_up()`'s `live` set frees a dropped change's seed even if one is passed by mistake. It does so only for `After:` seeds and nits: the seed itself would read `building`. No caller
    docs/REFERENCE.md:1017:never one an open change takes in (by id on its `Nits taken in:` line, or on a `Retire` line of its
    docs/REFERENCE.md:1018:`entries.md`), which its change retires at ship. An entry an open change builds or fixes (its
    docs/REFERENCE.md:1148:nits, leaving out any a draft holds and a nit an open change takes in. One change that takes them
    docs/REFERENCE.md:1454:open nit, that no open change builds: `status --json`'s `next_up.startable`, while the themes
    scripts/sdlc.py:11433:    # and a nit an open change takes in (306).
    scripts/sdlc.py:11603:    then its nits, less the `taken` ids (a draft's, or a nit an open change takes in), offered
    scripts/sdlc.py:11761:    `Reason <id>:` body line; an entry being built, or a nit an open change takes in
    scripts/sdlc.py:11815:    """(reference, change) for each entry an open change builds or fixes, from its `idea:` and
    scripts/sdlc.py:11878:    """Each of the nits `ids` an open change takes in, to the first such change's folder name: by
    skills/idea/SKILL.md:79:  `declined`, said with a line on why. An idea an open change builds (its `idea:` line names it,
    skills/idea/SKILL.md:84:  said with a line on why. A nit an open change takes in (by id on its `Nits taken in:` line, or

### Call 2

Command:
    ! git grep -n "that no open change builds" -- docs README.md guide plugins/factory/README.md scripts/board.py scripts/sdlc.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed in 3.51s

