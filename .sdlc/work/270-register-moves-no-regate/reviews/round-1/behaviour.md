VERDICT: PASS

The register-only move behaves as the spec describes. `register_only()` classifies a move, `_train_followed()` follows it without a re-stack or a new gate, and `register_moves` is counted apart from `moves`. A change whose own commits touch the register still re-stacks, as the spec's R6 requires. The land question and the skill's Step 2 carry the same new clause. I did not run the full train end to end, only the three register-move tests.

## Notes
- The gate record is `GATE: PASS`, `./check.sh` exit 0, tree unchanged, so I did not run the gate again.
- The diff to `plugins/factory/scripts/landing.py` holds these pieces:
  - `register_only()` is new.
  - `_train_followed()` is new.
  - `cmd_land_close` follows a register-only move in both places it reads the tip. One is the pre-close check. The other is the race after a refused close, which emits `state: moved` with `register_only: true`.
  - `register_moves` is initialised at `--begin` and reported in the reading and the run's end JSON.
- The three tests for the register-only paths passed:
  - `test_a_register_only_move_is_told_from_any_other` covers the classifier.
  - `test_a_register_only_move_lands_with_no_new_gate` shows two register-only moves leave `moves` at 0 and `register_moves` at 2.
  - `test_a_change_carrying_the_register_re_stacks_on_a_register_move` shows that case still re-stacks.
- **checks.md** has one check, "The land skill quotes the register-move clause in its question". I did not run it. The `rg -F` string is present verbatim at `plugins/factory/skills/land/SKILL.md:137`, and `grep -n -F` finds it there, so I expect it to pass.
- `git status` shows only the intended files modified, plus this change's folder.

## Evidence
$ cat .sdlc/work/270-register-moves-no-regate/build/round-1.gate.md
$ git diff $(git merge-base HEAD main) -- plugins/factory/scripts/landing.py
$ git status --short
$ uv run --group dev pytest tests/test_train.py -q -k "register_only or register_move or carrying_the_register"
$ grep -n -F "a move that touches only the register" plugins/factory/skills/land/SKILL.md
