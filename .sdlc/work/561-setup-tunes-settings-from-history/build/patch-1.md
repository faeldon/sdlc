AGENTS.md's Architecture section should now fit when this change is stacked on main. I rebuilt this change's Setup paragraph in 19 lines, one fewer than main's 20.

**Why it hit 404.** Since this branch began, main reworded its Setup paragraph (pull-request landing, literal pathspec, the `status` nudge rule) and stayed at exactly 400 lines. The landing combined main's 20-line paragraph with this change's `tune` sentences, which added 4 lines.

**What I built.** The new paragraph starts from main's current text and keeps its new facts. It adds the `/sdlc:setup tune` sentence: `sdlc.py tune` (`retro.tune()`) reads each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds through `inbox-commit` before the config. To fit, I cut wording the paragraph itself didn't need:
- "a wrong true skips a host's setup without a word": it only explained "errs towards false", which stays.
- "a commit git refuses is unstaged again": `cmd_setup_commit()`'s docstring already says it.
- "(the register stays `inbox-commit`'s and close's)": the register paragraph says it.
- "so it is no write before a WAIT", and the `cmd_record()` pointer, which `sdlc.py record` in the first line already stands for.

**Checks.**
- This branch's section is 399 lines.
- Put into a copy of main's AGENTS.md, the paragraph gives 399 lines by the test's own rule. The longest block is 30 lines, at its limit; that block is main's, since this one is 19. No line runs past 100 columns.
- The feature map tests pass (15), and the acceptance checks still pass, including R19's check that AGENTS.md names `/sdlc:setup tune`.

I edited only AGENTS.md, ran no git command, and left the spec and decisions untouched.

- BUILT: R1: AGENTS.md's Setup paragraph, reworded from main's current text plus this change's `/sdlc:setup tune` sentence in 19 lines, so the stacked Architecture section is 399 lines, within its 400.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_feature_map.py
$ uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
```
