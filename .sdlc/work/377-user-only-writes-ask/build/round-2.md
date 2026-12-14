I fixed the two guard bugs the reviewers found. A skill the person really typed is now recognised, so its own write steps pass again. A reply that starts with a path no longer ends the skill. `tests/test_guard.py` now has 58 tests, all passing. The tests run with the other changed files (1,091 in all) pass, and lint and formatting are clean. I didn't rerun the full suite this round.

The lint command had to be run again for the record. The first two tries never started, because the machine had no free slots for 300 seconds. The third ran and passed.

**The kept changes**
- **Typed skills weren't recognised** (code `guard.py:96`, test R5/R6, behaviour): Claude Code records a typed command starting with a `<command-message>…</command-message>` tag, which the guard didn't expect. So every skill's own steps were denied. `active_skill()` now strips that leading tag before matching, only at the very start of the entry, so the same tag quoted inside a reply still counts for nothing.
  - The new test helper `typed()` builds the real three-tag shape. Pass cases: `typed-as-recorded`, `a-harness-command-after-it`. Deny cases: `typed-shape-another-plugin` (`/sdlc-factory:land`), `typed-shape-other`, `typed-shape-compact`, `typed-shape-another-skill`, `a-quoted-tag-in-prose`.
  - With the real shape the pass cases failed before the fix and pass after it.
  - I first wrote `a-quoted-tag-in-prose` after `/sdlc:intent` expecting a deny. That was my own test's mistake: a plain reply keeps intent active. It now follows `/sdlc:status`.
- **A reply starting with a path ended the skill** (code `guard.py:54`): the text form of a command now needs the colon, `/<plugin>:<skill>`. The new pass case `a-reply-starting-with-a-path` (`/tmp is where drafts live`) failed before and passes now. Typed built-ins like `/compact` still end the skill, through `COMMAND_RE`.
- **The harness tests couldn't fail** (test R6): the task-notification and compaction entries now begin with the command tag itself. I added two more: a harness entry in the text form, and one in the real typed shape. I also added the pass case `a-harness-command-after-it`, where a harness entry starting `/other:thing` follows `/sdlc:intent` and doesn't end it.
  - To check, I ran these tests once with the harness check stubbed out: all 6 harness cases failed, so they now prove it.
  - That was a throwaway runner in `/tmp`, deleted afterwards and not cited below.

**Nits**
- The new `test_unreadable_skills_ask` makes reading the skills fail and checks the guard asks rather than denies.
- `test_no_agent_or_factory_skill_runs_sdlc_by_hand` now asserts that each of its three folders actually holds files.

**`plan.md`:** the R5 line in Tests now lists the recorded typed shape and the new cases.

**`notes.md`:** unchanged.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_guard.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 4 tests/test_guard.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_round_tests.py
