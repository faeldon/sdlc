VERDICT: PASS

The seed path does what the spec says when run end to end in a scratch host.

- **Refusals:** a seed waiting on an untaken `After:` seed, an unknown id and an already-taken seed are each refused with their own reason.
- **Taken `After:` seed:** once it is open as 001, `seed` gives `depends_on: ["001"]`.
- **Dropped wait:** `start` refuses a draft that leaves 001 out of `depends_on:`.
- **Hold-only question:** with 001 on the draft, a Tier 2 with no spec draft is asked `yes, hold until 001 land / draft the spec now / edit the intent / change the tier`.
- **Opening and holding:** `open-seed` then `hold` leave 002 at `stage: plan` with the scaffold `spec.md` and `runs/held.md`. `status` shows it waiting on 001, and its seed is `building`, not waiting.
- **This repo's register:** `status --json` gives the same 41 `items` from main's script and the changed one, and adds 52 `seeds` records.

## Notes

- **checks.md:** the change folder has none, so there are no acceptance checks to predict.
- **Gate:** the round 1 gate record is green on its second attempt. I didn't run the suite again, only the three test files the spec's Verification names (616 passed).
- **D1 (open default) describes something real runs don't do:** it says a seed held only by a dropped change still reads as `building`. In the scratch host, after marking 001 `stage: dropped`, its seed read `ready` and `seed` accepted it. `status` passes `next_up()` only changes that are neither shipped nor dropped. Seeds that come after it do wait with no number, as R2 says. Check D1's wording before it is confirmed at ship. I marked the stage by editing the scratch file, not by running `sdlc.py drop`.
- **Hold-only question wording:** after the hold clause it still says "Or open … and run the factory on it: the builder plans and builds it …". No listed answer does that directly, since there is no plain `yes`; `draft the spec now` leads back to it. The spec's design only drops the `write this spec` clause, so this is not a CHANGE.
- **Not run:**
  - The `build` and `intent` skill prose, and `run-cases`, because they are paid model calls and the person's checks.
  - Releasing the hold after 001 lands, which is 291's existing path.

## Evidence

$ bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294.22ph4p/run2

$ bash /tmp/b294.22ph4p/drop.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294.22ph4p/run2

$ python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n 4
