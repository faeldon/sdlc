VERDICT: PASS

I read the diff and the build record, and I didn't run anything. The gate record shows the round check passing. Both Outcome items are met.

- **Correctness, `_git_call()`:** It now pipes stdout and sends stderr to `DEVNULL`. `encoding="utf-8"` and `env=git_env()` stay, and the return value, memo and callers are untouched. The new test runs `ls-files --error-unmatch -- "caf\udce9.lock"`, which makes git quote a raw non-UTF-8 byte on stderr. It asserts a non-zero exit with empty stdout. The builder reports it went red with `UnicodeDecodeError` when `capture_output=True` was put back. The test's last line also checks that a plain `_git()` read still works.
- **Correctness, build skill hint:** `argument-hint` now names `--without-spike` with the wording the check expects. `checks.md` holds a grep that a revert would fail, so no suite test is needed. I didn't run it. The landing runs it.
- **Contract:**
  - The `FACTORY_BUDGETS` figure is unchanged. The builder reports `SKILL.md` went from 31,478 to 31,464 bytes against 31,500, and the eight files total 59,420 against 62,500.
  - The Windows rule holds: `encoding="utf-8"` stays on the text-mode call.
  - The `_git_forget()` call sites in `tests/test_git_reads.py` are unchanged.
- **Readability:** The docstring clause says why stderr is skipped and points to 617 and 620. That follows the intent and the existing numbering style. I found no new comments to remove.
- **Cost:** The change removes the decode of a stream nothing reads. The description cut only trims wording and drops no rule.

## Notes
- NIT: plugins/factory/skills/build/SKILL.md:3: the trimmed description no longer says the builder plans, only that it implements. That is a small loss of what the skill says it does. It matches the intent's allowance, but "plans and implements" could return if bytes allow. {docs S low}
- What is done well: the fix mirrors 617 in `sdlc.py`. The test targets the exact failure mode, and the builder showed it going red before the fix.
- Tests and commands run: none. I read the gate record `build/round-1.gate.md` (`Verdict: PASS`, `Scope: round`).
