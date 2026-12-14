VERDICT: PASS

`land-check` on a scratch repo now shows what a wrapped `- UNDONE:` item proposes, not the seed fallback. All four items I wrote came out as the approver wrote them:

| Item | Result |
|---|---|
| Wrapped `dropped`, with the item text and reason split across lines | dropped, "the flag went away in round 2"; it matched its note, which also wraps |
| Wrapped `seed` | seed, "Paging the drafts list" |
| Wrapped `bug`, with a blank line inside its paths | med, `README.md` and `docs/a.md`, "The second line is never read" |
| One-line `seed` following them | unchanged |

Direct reads of `read_proposals()` also handled tab and CRLF continuations, a backticked first line, an indented item and end of file.

## Notes

- **`checks.md`, "The approver's doc says an undone item may wrap":** I expect it to pass; I didn't run it. `plugins/factory/agents/approver.md` now has the sentence "A long line may wrap onto lines indented under it", broken across two lines, which the check's whitespace squeeze joins. The check only reads the file, so it leaves the tree unchanged.
- **A one-line item with a deeper-indented line under it:** the extra line is now joined into the disposition, so `→ seed: T` followed by `  extra words` reads as the title "T extra words". This follows the intent's Approach (every deeper line is a continuation), so I haven't raised it as a change.
- **Suite:** I didn't rerun it. `.sdlc/work/368-undone-wrapped-lines/build/round-1.gate.md` records a PASS for this round, with `Scope: round`.
- **First scratch attempt:** my first run of the scratch script used a Python without `tomllib` and failed on import. I reran it with the repo's dev environment, and nothing rests on the failed run.
- **The end-to-end script:** it builds its own temporary host repo with the test helpers in `tests/test_land.py`, then runs `factory.py land-check` there as a subprocess.

## Evidence

$ uv run --group dev python "${TMPDIR:-/tmp}/beh368/e2e.py" "$PWD"
$ uv run --group dev python "${TMPDIR:-/tmp}/beh368/edge.py" "$PWD"
$ uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or preexisting_item_as_a_bug or recover"
