VERDICT: PASS

The change does what the intent says. I read it as a Tier 1 intent with no spec, so the Approach and Outcome were my reference.

- **`vet`:** it reports no `serves:` problem for `serves: []`, and none for a bare `serves:`. The two problems it does print, `missing created:` and `missing updated:`, come from my scratch fixture, which has no such lines. They aren't this change's.
- **New tests:** the seven new `empty_serves` cases pass. They cover `[]` and a bare line, with and without a product doc, `needs_of()` for a building change, `artifact_gaps()`, and `retro`'s `unlinked`.
- **Gate:** I did not run it. `build/round-1.gate.md` records `GATE: PASS` for `./check.sh`, with exit 0.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- I didn't run `status` or the board against the scratch repo. The `needs_of()` case rests on its unit test.
- I didn't check the ship, sync and close gap wording (`serves: missing, and the repo has a product doc`) by hand. `test_an_empty_serves_line_is_the_missing_lines_gap` covers it and passes.
- I didn't check that `serving_clause()` in the factory still words `[]` as `serving no outcome`. `tests/test_factory_seed.py` has a one-line change, and the gate was green.

## Evidence
```
$ S="$PWD/scripts/sdlc.py"; T=$(mktemp -d); cd "$T" && git init -q && git -c user.email=a@b -c user.name=a commit -q --allow-empty -m i && mkdir -p .sdlc/work/001-x docs && printf -- '---\nid: 001\nslug: x\ntier: 1\nstage: build\nserves: []\norigin: host\n---\n\n# 001 — x\n\n## Problem\n\nreal problem.\n\n## Outcome\n\nreal outcome.\n\n## Approach\n\nreal approach.\n' > .sdlc/work/001-x/intent.md && echo "$T"
$ cd <tmp>/tmp.nglvNtHqSq && uv run --quiet --script <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line/scripts/sdlc.py vet
$ cd <tmp>/tmp.nglvNtHqSq && sed -i '' 's/serves: \[\]/serves:/' .sdlc/work/001-x/intent.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line/scripts/sdlc.py vet
$ uv run --group dev pytest -q -n 2 tests/test_output_checks.py tests/test_retro.py tests/test_sdlc.py -k "empty_serves"
```
