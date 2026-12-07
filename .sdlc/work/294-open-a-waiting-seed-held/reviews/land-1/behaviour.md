VERDICT: PASS

The rebased change does what the spec says. I ran the seed path end to end on new scratch hosts, and nothing failed.

**The main path:**
- **Refusals:** `seed` gives a separate reason for a seed that waits on an untaken seed, an unknown id, an already-taken seed and a `[building]` tag. With two `After:` seeds, it names each and says which change has taken it.
- **The wait:** with the `After:` seed open as 001, `seed` gives `depends_on: ["001"]`, and `start` refuses a draft that leaves it out.
- **The question:** a Tier 2 with no spec draft is offered `yes, hold until 001 land / draft the spec now / edit the intent / change the tier`.
- **Open and hold:** `open-seed` then `hold` leave 002 at `stage: plan` with the scaffold `spec.md`, `depends_on: [001]` and `runs/held.md`.
- **After the hold:** `start 002 --for build` still offers the hold. `status` shows 002 waiting on 001, and its seed reads `building`.

**The other cases:**
- A group with a nit and no spec draft is still refused.
- `open-seed` refuses a spec draft that appeared after `start` showed none. Running `start` again then asks the ordinary question, with the hold.
- An `After:` seed tagged `[building]` with no change to name gives a warning and no number.

**This repo's register:** the main checkout's script and the changed one give the same 42 `items`. The changed one adds 50 `seeds` records.

## Notes

- **`checks.md`:** the change folder has none, so there are no acceptance checks to predict.
- **Gate:** the landing round's record, `build/land-1.gate.md`, is green. I ran only the three test files the spec's Verification names (616 passed).
- **D1:** already settled in `decisions.md`, so I haven't raised it again.
- **Not run:**
  - The `build` and `intent` skills in a real session, and `run-cases`. Both are paid model calls and are the person's checks.
  - Releasing the hold after 001 lands.
- **Scratch fixtures:** my first `extra.sh` run wrote the `[building]` tag and the spec draft's path wrongly. `extra2.sh` corrects both, and only that run is cited.

## Evidence

$ bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294land.WRyzP9

$ sed -e 's/\[idea\] \[building\] Old tagged work/[building] Old tagged work/' -e 's#H=\$2/host2#H=$2/host3#' -e 's#mkdir -p \$H/.sdlc/work; cd \$H#mkdir -p $H/.sdlc/work; cd $H#' -e 's#> .sdlc/reports/seeds/2026-12-01-2/spec.md#> .sdlc/reports/seeds/2026-12-01-2/runs/spec-draft.md#' -e 's#^printf .\# spec#mkdir -p .sdlc/reports/seeds/2026-12-01-2/runs; &#' /tmp/b294land.WRyzP9/extra.sh > /tmp/b294land.WRyzP9/extra2.sh && bash /tmp/b294land.WRyzP9/extra2.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294land.WRyzP9; git status --short

$ python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n 4
