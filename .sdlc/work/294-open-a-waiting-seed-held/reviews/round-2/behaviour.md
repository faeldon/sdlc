VERDICT: PASS

The seed path does what the spec says after the rework, and all five changes kept from round 1 are in the diff. I reran every script on one new scratch host.

**End to end:**
- A seed waiting on an untaken seed, an unknown id and an already-taken seed are each refused with their own reason.
- With the `After:` seed open as 001, `seed` gives `depends_on: ["001"]`, and `start` refuses a draft that leaves it out.
- A Tier 2 with no spec draft is asked `yes, hold until 001 land / draft the spec now / edit the intent / change the tier`.
- `open-seed` then `hold` leave 002 at `stage: plan` with the scaffold `spec.md` and `runs/held.md`. `status` shows it waiting on 001, and its seed reads `building`.

**The rework's cases:**
- **Dropped, then taken again:** with 001 marked dropped and a live 003 naming the same seed, the dependent seed is `ready` with `depends_on: ["003"]`.
- **Group with a nit:** `seed` accepts it, the nit has no record in `next_up.seeds`, and `start` still refuses a Tier 2 with no spec draft.
- **The five kept changes, read in the diff:**
  - The intent skill takes a nit id as before, and a test checks those words.
  - `next_up()` picks the first live change that names a seed, and the two-change test case is there.
  - The build skill handles `hold_only` both when showing the drafts and on `edit the intent`.
  - A test now checks that a group's `depends_on` numbers are merged without repeats and sorted.
  - The factory README limits the spec-writer skip to groups with no nit.

**This repo's register:** `status --json` gives the same 45 `items` from the main checkout's script and the changed one, and the changed one adds 52 `seeds` records.

## Notes

- **checks.md:** the change folder has none, so there are no acceptance checks to predict.
- **Gate:** the round 2 gate record is green. I didn't run the whole suite again, only the three test files the spec's Verification names (616 passed).
- **D1 (open default):** it says a seed held only by a dropped change still reads as `building`. In the scratch host that seed read `ready` and `seed` accepted it. Seeds that come after it do wait, as R2 says. Check D1's wording before it is confirmed at ship. I marked the change dropped by editing the scratch file, not by running `sdlc.py drop`.
- **Hold-only question wording:** it still says "Or open … and run the factory on it", though no listed answer does that directly. `draft the spec now` leads back to it.
- **`hold_only` on a refused `start`:** the output reads `hold_only: true` even when `start` refuses (a missing wait, or a nit in the group). The skill stops on refusals, so nothing acts on it.
- **`rework.sh`:** it assumes `new` makes a worktree, but `new` wrote the folder in the scratch host. Its later steps therefore missed, and its final `start` refusal ("no entry.md") says nothing about the change. `rework2.sh` finishes those cases against the right path.
- **Not run:** the `build` and `intent` skills in a real session and `run-cases` (paid model calls, the person's checks), and releasing the hold after 001 lands.

## Evidence

$ ls -la /tmp/b294r2.MhGwIw /tmp/b294.22ph4p; ls -R .sdlc/work/294-open-a-waiting-seed-held; git status --short; git log --oneline -8

$ bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn

$ bash /tmp/b294.22ph4p/drop.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn

$ bash /tmp/b294r2.MhGwIw/rework.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn

$ bash /tmp/b294r2.MhGwIw/rework2.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn

$ python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n 4

$ git diff -- skills/intent/SKILL.md plugins/factory/skills/build/SKILL.md plugins/factory/README.md scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py
