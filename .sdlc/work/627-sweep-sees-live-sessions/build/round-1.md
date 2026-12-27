I built 627 and left it uncommitted. `factory.py sweep` now gives each change a `session` field and a `disagree` line, and the full gate passed.

**What the builds does**

- **A new reader, `live_sessions()`**, runs `claude agents --json` once per sweep with a 15-second timeout. It returns each `sessionId` with its `status`, or null with a `why` when the call can't run or its output isn't a JSON array of rows that each have a string `sessionId`. It reads nothing else from a row, so no `cwd` or `name` is passed on.
- **`change_session()`** takes the newest id of each `runs/<agent>.sessions` and gives back the first one that is listed, as `{role, session_id, status}`. With no match it gives `none`. It matches by id only.
- **`disagreement()`** writes a line when a busy lock is held but no session is listed, or when a session is busy but no lock is held. It shows the conflict and never changes `stalled`.
- **Tests never list this machine's sessions.** A conftest fixture stands in for the reader unless a test is marked `real_sessions` (new marker in `pyproject.toml`). The sweep test that compares the whole record now expects the three new fields.
- **Docs:** the build skill tells the person each `disagree` line and takes no step. The factory README, `docs/FEATURES.md` and AGENTS.md now name the new read, and I rewrapped the AGENTS.md paragraph to fit 100 columns.
- **To keep the build skill under its 31,500-byte budget**, I shortened the existing sweep paragraph. It is now at the limit.

**Tests added** (in `tests/test_factory_sweep.py`):
- The listed session is named, a busy session with no lock disagrees, and an idle one doesn't.
- A session from another id in the same worktree, or only an older id, is `none`; with a lock held, that disagrees. No `cwd` appears in the output.
- Five kinds of bad output (`{}`, text that isn't JSON, a non-zero exit, a row with no `sessionId`, `[1]`) give null with a `why`, and every other field matches a readable sweep.
- With no `claude` on the path, the session is null with a `why`.
- A sweep over two changes calls `claude agents --json` exactly once.

**Each check can fail.** I broke the code once per behaviour, saw the test fail on its assertion, and put the code back:
- Matching the oldest id instead of the newest failed the id-matching test. A first attempt failed on a `KeyError` rather than an assertion, so I broke it more cleanly.
- Removing the not-an-array refusal failed the `{}` case.
- Flipping the condition for a busy session with no lock failed the listed-session test. That test first hit a `TypeError` instead of an assertion, so I rewrote it to assert.
- Turning off the "lock held, no session listed" branch failed the id-matching test.
- Calling the reader once per change failed the once-per-sweep test.
- Treating a missing `claude` as an empty listing failed the no-`claude` test.

**Ran:** `tests/test_factory_sweep.py`, `tests/test_git_reads.py` and `tests/test_stalled.py`, 92 passed. The first full check failed only `test_every_child_process_empties_the_memo`, because the new reader starts a process. I added it to that test's list of processes that can't move a git ref, beside `_claude_version`, and the second full check passed. No plan.md.

**Left in `notes.md`:**
- AGENTS.md and the factory README still say `agent` is the one place the factory runs a `claude` session, but `seed-spec` runs `claude -p` too. That was already wrong before this change, and I didn't fix it here.
- The build skill has no room left under its budget.

- FINDING: In the real output (claude 2.1.352), background sessions have a `state` field instead of `status`. Under the intent's rule that any other row shape counts as unreadable, the sweep would read as unreadable whenever one is running.
- DECISION: [default: spec] Read a row with a string `sessionId` but no string `status` as listed with status `null`, and call the output unreadable only when it isn't an array or a row has no `sessionId`. Going ahead with this unless told otherwise.
  - OPTION: status null — the factory's own sessions are still matched while background sessions run; a status-less row never sets `disagree`
  - OPTION: whole output unreadable — the constraint read literally; `session` is null whenever any background session is running
  - WHY: the real listing mixes both row shapes, and the intent's "never `none`" applies to the id, which is still checked strictly
- DECISION: [default: spec] Put an unreadable listing's reason in a per-change `why` key beside a null `session`, and add `disagree` to every change, null when the two agree. Going ahead with these unless told otherwise.
  - OPTION: per-change `why` beside `session` — reads as the intent's "null with a `why`"; repeated on each change
  - OPTION: one top-level `sessions_why` — said once; a reader looks in two places
  - WHY: the intent's Outcome words it per change
- UNTESTABLE: none
- SKIP REVIEW: behaviour: none (left out on purpose: the diff changes what sweep outputs, so behaviour review stays)

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_factory_sweep.py tests/test_git_reads.py tests/test_stalled.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 627
$ git grep -n "factory.py sweep\|(\`sweep\`" -- README.md docs plugins/factory/README.md
```
