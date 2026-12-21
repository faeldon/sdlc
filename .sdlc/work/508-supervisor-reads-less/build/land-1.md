Both conflicts are resolved with no markers left. `tests/test_modules.py` passes (183 tests). No test selects on "instruct and hook", so the hook change has no test run of its own.

**`plugins/factory/scripts/factory.py`**
- The conflict was only in `cmd_instruct_hook`'s docstring. The function body had merged cleanly: it prints `orienting.md` whole, then the open lines, with name-led lines as in 504.
- I kept 508's docstring text: R13 (the hook prints `orienting.md` whole) and R14 (an unreadable file gives the "read it again" line plus the problem).
- I added the HEAD side's 504 wording, "each led by its name with its words indented beneath, or by its words with no name", so the docstring matches the body.

**`AGENTS.md`**
- HEAD had rewritten the factory section into a short form, while 508's side still carried the old long text with one line changed. That line was the hook description, which now says it prints `orienting.md` whole instead of pointing back to it.
- I took HEAD's short section and dropped 508's long copy, since the long section is the one HEAD removed.
- I carried 508's change into the short form with one added clause: the hook "prints the supervisor's `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`)".
- That added sentence leaves one line in `AGENTS.md` longer than the rest. I left it.

I didn't run the full suite.

## Evidence

```
$ uv run --group dev pytest -q tests/test_modules.py -n 2
```
