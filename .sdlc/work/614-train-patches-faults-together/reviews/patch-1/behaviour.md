VERDICT: PASS

## Notes

- **`checks.md`, "The build skill reports the landing facts" (R17):** I expect it to pass. It greps `build/SKILL.md` and `build/patch-round.md` for fixed phrases. The round touched neither file, only `train.py` and `tests/test_train.py`.
- **`checks.md`, "The docs name the paired rounds" (R18):** I expect it to pass for the same reason. It greps the README, `land/steps.md`, `AGENTS.md`, `marshal.md` and `prompts/marshal.md`, and the round changed none of them. I did not run either check.
- **The memo's reading of the `LITERAL` calls:** `LITERAL` now leads each git argv, so `_git_class()` doesn't recognise the verb and treats the call as a `write`. That empties the git memo before the call and never serves a stale read, so it is safe. The cost is a few lost cache hits inside `_set_aside`.
- **Spec path:** the round has no separate spec path. D2 asks that `--aside` read every path literally, and the paired-round test drives that path.

## Evidence

- I read the diff of `train.py` and `test_train.py` against the base. Four git calls in `_set_aside()` now pass `--literal-pathspecs` (`LITERAL`): `ls-tree`, `checkout`, and both `rm --cached`. It is a global git option, so it correctly comes before the subcommand. That matches D2's "each path as itself".
- I ran `pytest tests/test_train.py::test_setting_aside_reads_each_path_literally`. It passes (1 passed, 5.27s, `SDLC_CPUS=2`). The test sets aside a round that edited `app/[id]/page.tsx` and added `app/*.tsx`. It asserts the edit is put back, only the added file is removed, `app/d/page.tsx` is untouched, and `git status` shows nothing in `app/`. The builder reports the test goes red when `LITERAL` is taken off the `rm --cached` call for added paths.
- I did not rerun the gate. `build/patch-1.gate.md` records `GATE: PASS` (Scope: round, `./check.sh --round --remote`, exit 0, tree unchanged), including the plugin validation of both manifests.
