I built both fixes and left them uncommitted. The full `check` passed, including validation; it ran remotely, and the remote gate warned that its GitHub Actions budget runs out around 2026-12-28.

## Slices

1. **`_git_call()` no longer reads git's stderr** (2026-12-27-4). In `plugins/factory/scripts/factory.py` it now sends stderr to `subprocess.DEVNULL` and pipes stdout, as `sdlc.py`'s `_git()` has done since 617. `encoding="utf-8"` and `env=git_env()` stay, and the return value, memo keys and callers are unchanged. The docstring says why in one clause.
   - **New test:** `tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8`. It runs `ls-files --error-unmatch -- "caf\udce9.lock"`, whose stderr quotes the raw `0xe9` byte, and asserts a non-zero exit with empty stdout and no exception.
   - **Red, then green:** before the fix it failed with `UnicodeDecodeError` inside `subprocess`.
2. **The build skill's hint names `--without-spike`** (2026-12-26-47). I added `[--without-spike — a seed group built without the spike its notes ask for]` to `argument-hint` in `plugins/factory/skills/build/SKILL.md`. To pay for it I trimmed only wording from the description, no rule:
   - "plans and implements" became "implements"
   - "in parallel rounds" became "in rounds"
   - "a READY or ESCALATE decision" became "READY or ESCALATE"
   - "with sdlc-factory installed, as many times as there are changes to build" became "once per change"

   `SKILL.md` went from 31,478 to 31,464 bytes, under its 31,500 limit, which I didn't change. The skill's eight files total 59,420 bytes, under their 62,500 limit. No test reads the build description's wording.

## Proving the tests can fail

- **First Approach item (stderr):** I put `capture_output=True` back in `_git_call()`, and the new test went red: `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9`. That exception is the fault this change removes, so it is the failure the test is meant to catch. I restored the line with Edit and the test passed again.
- **Second Approach item (hint):** an acceptance check proves it, `checks.md` › *The build skill's hint names --without-spike*, run by hand and passing.

## Docs

`README.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` already name `--without-spike`. No doc repeats the hint's text, so none needed editing.

Nothing went into `notes.md`, and there is no `plan.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes how one subprocess call handles a stream nothing reads, plus frontmatter text of a skill; no flow or output a user sees changes beyond the hint.

## Evidence

```
$ uv run --group dev pytest -q tests/test_git_reads.py tests/test_windows.py
$ uv run --group dev pytest -q tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 620
```
