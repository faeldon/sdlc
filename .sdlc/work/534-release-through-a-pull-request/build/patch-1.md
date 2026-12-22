`AGENTS.md`'s Architecture section is now 386 lines. It was 394 before this change and 400 before this round, so the net is −8 against the −7 asked for. This round changed only docs and `plan.md`, and it's uncommitted. The 1,102 tests in the files that read these docs pass, and so does the acceptance check. I didn't run the whole gate.

- BUILT: R2: the Architecture section is 386 lines, a net −8 for this change, with the detail left to the places its pointers lead to and no rule dropped

**Where the detail went.** Nearly all of it was already written in the place the map points to, so I cut the repeats:

| Paragraph | What left the map | Where it is |
|---|---|---|
| *Closing* | when a deploy's record is `deploying`, `stopped` or `waiting`, and who tries its lock read-only | `docs/REFERENCE.md`, *Configuration*, which the paragraph now points to |
| *Closing* | the two environment names behind the lock's handoff | `closing.py`'s docstring |
| *Retrospectives* | which ref a host is read at, and what `sdlc.py harness` writes | `docs/REFERENCE.md`, *Retrospectives*, and `docs/CONTRIBUTING.md`, *How a change is made here*, a new pointer |
| *The board* | how a repo's id is made, where seed cards come from, and what a train card shows with its lock free | `board.py`'s docstring |

- **Release lines:** the ones this change added are reworded a little shorter, with the same rules.
- **`docs/REFERENCE.md`:** it said the deploy's record is written "under the same lock" without naming the lock. It now says the main lock close holds for its `Close` commit.
- **Rewrapped:** one stray short line in *Tiers and stages*, with no words changed.

**Do the others fit?** As their worktrees stand now, 535 adds 4 lines and 537 adds 9, which makes 399. 536 adds 1 more, which makes exactly 400, so any further line in one of them would go over.

There was no new behaviour to test, so I made no broken run. The existing cap test, `test_agents_md_architecture_stays_a_map`, covers the limit. `plan.md` has a line for this round, and `notes.md` is unchanged.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 --dist worksteal tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_host_cases.py tests/test_nothing_local.py tests/test_defaults.py
$ test "$(sed -n '/^## Architecture$/,/^## Invariants the tests enforce$/p' AGENTS.md | sed '$d' | wc -l)" -le 387
$ uv run --quiet --script scripts/sdlc.py accept 534
```
