VERDICT: PASS

I found no failures. The spec names no end-to-end command, since this is test work, so I ran the closest paths its own tests exercise. I read the three `checks.md` sections and expect all three to pass.

## Notes

- **Gate:** the gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, `Scope: round`). I didn't rerun the gate.
- **Release rule (R15, R16):** `test_release_publish_and_measuring_never_read_the_register` passes. `unreleased()` now takes its open changes from the new `_open_change_names()`, which reads the change folders and never the register.
- **Other targeted tests:** the `-k` selection over `test_round_gate.py`, `test_nits.py`, `test_retro.py`, `test_prompts.py` and `test_git_template.py` gave 119 passed. That covers the `check.sh` steps, the memo test, the golden helper, the hook test, and the release and register tests. The five files are not run in full.
- **Check `Every drifted file has a disposition`:** I expect it to pass. `notes.md` has a `- \`tests/…\`: <word>.` line for all ten files. The words used are rewritten or kept.
- **Check `The way to look again is written down`:** I expect it to pass. `docs/CONTRIBUTING.md` has `### A test that can fail`, and all six shape leads are present. I grepped each phrase after whitespace normalisation, and each matched.
- **Check `Each rewrite was tried against a mutation`:** I expect it to pass. `notes.md` has 13 `| \`test_…\`` table rows, which covers the 12 named tests. It also has well-formed `Tests before:` (7527 tests, 539.45s) and `Tests after:` (7536 tests, 453.42s) lines.
- **Not run:** the full suite, per the instructions.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_round_gate.py tests/test_nits.py tests/test_retro.py tests/test_prompts.py tests/test_git_template.py -k "check_sh or register or memo or recorded or hook or open_change or unreleased"
$ uv run --group dev pytest -q -n 2 tests/test_nits.py -k "never_read_the_register"
```
