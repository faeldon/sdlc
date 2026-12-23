D2's fix is built: a spec written `1. **R1. Title.** text` reads as `R<n>` items again, as it did before this change. The four test files I ran pass; I did not run the whole suite.

- BUILT: D2: `_plain_section()` no longer takes the plain reading when any `<n>.` line is one `REQ_ITEM_RE` matches, including a bold title left open (`1. **R1. Saving.** …`). An indented wrapped `R1.` line stays plain. `_plain_words()` takes off an unclosed `**R<n>.` and keeps the `**`, so `**R2. The list** reads` becomes `**The list** reads`. A digit after the dot is excluded, so `R2.5` is never read as `R2.`.

**Where the fix sits:** I put it in `REQ_LABEL`, not as a separate check inside `_plain_section()`. That pattern decides both which `<n>.` lines count as `R<n>` items and what an edit takes off the person's words. With both in one place, the words an edit writes still can't stop a plain list being read.

**Tests**
- **Reading test:** I added `1. **R1. Saving.** …`.
- **Edit-words test:** I added `**R2. The list** reads well.`, plus `R2. **R2. The list** reads well.` and `**R2.5 is** the least ratio.`
- **Seen failing first:** the first three failed before the fix. The `**R2.5 is**` case passed already and is there as a guard.

**Broken run:** I removed the bold-title and digit rules from `REQ_LABEL` together.
- The new reading case and both `**R2. The list**` cases went red on their assertions, as did the existing `R2.5 is the least ratio.` case.
- The `**R2.5 is**` case stayed green, because this break also removed the bold form it guards. The digit rule is therefore proved by the unbolded case only.
- I then restored the code.

`plan.md` now describes the rule. The two unticked D2 lines in `notes.md` describe the fault fixed here; I left them as they were. I raised no new decisions.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_factory_loop.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
