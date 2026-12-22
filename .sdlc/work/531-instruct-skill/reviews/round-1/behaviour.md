VERDICT: PASS

The end-to-end path needs a person in an interactive session (spec, *Verification*, "By the person"), so I didn't run it. The closest paths behave as the spec says:

- **Step 0:** the skill's own `config && instruct --list` ran against this worktree's script. It listed the open line (S2, with its rank, name, words, names and how-to-check words) and no problems.
- **Named tests:** the instruct skill tests, the budget test, the empty-file ledger test and the two board panel tests passed (28 passed). The feature map and surface tests passed too (51 passed).
- **Gate:** the record in `build/round-1.gate.md` (scope: round) is green, including `claude plugin validate --strict` on both plugins.
- **Read through:** the new `SKILL.md`, the `words.md` pointer, the board's two retitled strings and the docs match R1–R14. I found nothing to change.

## Notes

**checks.md, *The docs name the skill and the panel*:** I read it and didn't run it. I expect it to exit 0:

- `AGENTS.md`'s list of the factory's writing skills now ends in "`decide` and `instruct`", which the pattern matches.
- `plugins/factory/README.md` and `docs/REFERENCE.md` both name `/sdlc-factory:instruct`.
- `orienting.md`'s *How to check* names the skill and no longer names *Words about the queue*.
- A search of `AGENTS.md`, `docs`, `plugins` and `scripts` found no `Focus priorities`. That search is line by line, so it could miss a wrapped phrase, but the diff shows the wrapped one in `docs/REFERENCE.md` rewritten.

**Not run:** the spec's four by-person steps (preview then `no` or `yes`, the bare listing, plain words to a supervisor, and the board on screen). They need a `claude --plugin-dir` session with someone answering the dialog. I also didn't run the writing forms of `instruct`: the script refuses them in an agent's session, and the ledger test covers them.

For the person to try, in a session loaded from the worktree's plugins: `/sdlc-factory:instruct land 527 alone first`, answer `no`, then `/sdlc-factory:instruct` to confirm nothing was added.

## Evidence

```
$ cd <path-to-clone> && uv run --group dev pytest -q -rs tests/test_skills.py -k "instruct or stay_under_their_budgets or skills_were_found" tests/test_supervisor.py::test_an_empty_file_sets_nothing_and_refuses_nothing tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place
$ uv run --quiet --script plugins/factory/scripts/factory.py config >/dev/null && uv run --quiet --script plugins/factory/scripts/factory.py instruct --list
$ uv run --group dev pytest -q -rs tests/test_feature_map.py tests/test_surface.py
```
