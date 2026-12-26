The tracker sends each body to `gh` as exact UTF-8 bytes now. That fix is in place and nothing is committed, but it is only proven on macOS so far: CI's Windows job is what shows it works on Windows.

**Built** (Tier 1, two files, so no `plan.md`):
- `scripts/trackers/github.py`: `_gh()` no longer runs `gh` in text mode. It sends `stdin.encode("utf-8")` (or `None`) and reads the output back through a new `_text()` helper. That helper decodes UTF-8 strictly, as before, and turns `\r\n` and lone `\r` into `\n`, as text mode does. `_gh()` still returns a `CompletedProcess` with the real `args`, `returncode` and `str` output, so no caller changed. I checked that no handler of the timeout error reads its output, which is now bytes.
- `tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte`, marked `portable` by that file's module-level mark. It swaps `gh` for a Python stand-in inside the real `subprocess.run`, so the body goes through a real pipe and no shebang script is needed, which Windows can't run. The stand-in prints the bytes it received as hex, then output holding `\r\n` and a lone `\r`, and exits 3. The test sends a body with both `\n` and `\r\n` plus non-ASCII text, and checks the exact bytes, the translated `str` stdout and stderr, the return code and the args.

**Red step:** before the fix the test passed on macOS. Text mode only adds `\r` on Windows, so the original bug can only show red on CI's Windows job.

**Proof it can fail** (the Approach's two outcomes):
- **Input sent byte for byte:** I made `_gh` send `stdin.replace("\n", "\r\n")`, which is what Windows text mode does. The test failed on the bytes check (`b'\r' != b'\n'` at index 18). After putting the line back it passed.
- **Output unchanged for callers:** I took the newline translation out of `_text()`. The test failed on `'next\rlast' == 'next\nlast'`. After putting it back it passed.

**Tests run:**
- The new test alone: 1 passed.
- With the encoding scan (`test_every_text_subprocess_names_its_encoding`), selected with `-k`: 158 passed.
- The six test files that touch the tracker (`test_archive`, `test_pull_request`, `test_register_github`, `test_base_ci`, `test_modules`, `test_windows`), on 1 worker: 1362 passed, 1 skipped.
- `ruff check` and `ruff format --check` on both files are clean.

I did not run the full check, so the gate's run will be the first whole-suite run. No count or list in the docs changed, so there was nothing to bring in line. Nothing was left in `notes.md`.

**Decisions:** none.

I wrote no `SKIP REVIEW` line: the diff touches `scripts/trackers/`, which is a `[review] sensitive` path, so every reviewer runs.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte
$ uv run --group dev pytest -q tests/test_windows.py -k "github_tracker or names_its_encoding"
$ uv run --group dev ruff check scripts/trackers/github.py tests/test_windows.py
$ uv run --group dev ruff format --check scripts/trackers/github.py tests/test_windows.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_archive.py tests/test_pull_request.py tests/test_register_github.py tests/test_base_ci.py tests/test_modules.py tests/test_windows.py
```
