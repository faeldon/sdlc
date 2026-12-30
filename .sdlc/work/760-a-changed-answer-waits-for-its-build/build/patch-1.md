I fixed the one failure the landing gate showed. The test pinned the rule this change replaces, and a test edit was all it needed: no code changed.

- FIXED: tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself

**What was wrong.** The test sets D1 as a code reviewer's default that the person answered the other way (`→ decided: 100`). It then expects a later round's `- BUILT: D1` line on its own to clear the `unbuilt` signal. Since 760, a default answered the other way clears only when the record shows a builder had the answer, so the signal correctly stayed on.

**What I changed.** In that test only, D1 is now answered with `KEPT_ANSWER`, a kept default from another role. A kept default still clears on a later round's `BUILT` line, so the test still covers what it is for: the signal fires, a later builder report clears it, and a stopped patch round raises it again. The docstring now says why a kept default is used. Its other ledger write, further down, is unchanged.

**Proof it can fail.** I changed the later-round test in `unbuilt_answers()` (`factory.py`) to `> 99`, and the test went red on its assertion that the batch is clear (`['answers the... builds them'] == []`). After I restored the line with Edit, it passed again.

`decision.md`, `spec.md` and `decisions.md` are untouched. I ran no git command.

## Evidence

- `uv run --group dev pytest -q tests/test_land.py -k test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`: 1 passed after the edit, 1 failed with the code broken as above, 1 passed once it was restored.
- `uv run --group dev ruff format --check tests/test_land.py`: already formatted.
- `factory.py check 760`: "Remote gate passed: run 52866829582", then `claude plugin validate --strict`'s "✔ Validation passed" for both manifests.
