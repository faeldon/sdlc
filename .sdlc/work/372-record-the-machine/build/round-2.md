I've dealt with all nine kept changes and both nits. The one code fix is in the machine-mix note. Everything else tightens tests or corrects the docs. Nothing is committed and nothing is left in `notes.md`. I didn't run the full suite this round, or the Windows-only `portable` set; the round's gate will run the full suite.

**The fix: the mix note no longer guesses.** When no class has a move in both windows, `_mix_notes()` now sets `mix` to None instead of True. This is what the first retrospective after landing would hit, since every older `Close` commit is "unknown". `_mix_text()` then says "no class ran in both windows, so whether the machine mix made it can't be told", and keeps each window's shares.

**What I did about each kept change:**
- **code, `retro.py:1502` (mix guessed when no class compares):** fixed as above. New case (e) in `test_a_trend_from_the_machine_mix_is_named` uses an all-unknown last window. It asserts `mix is None`, the new wording and the kept shares. It failed before the fix (`True is None`) and passes now.
- **code, `retro.py:2813` (wait and use sub-lines untested):** `test_the_speed_text_names_classes_and_the_mix` now adds wait and use rows on two classes. It asserts the wait sub-lines, the use sub-lines and the "CPU s per run" text. It passed straight away, because the sub-lines already existed; it now guards them.
- **test, `test_sdlc.py:3655` (no real values for cores and memory):** the test now stubs `cpu_count` to 12 and `sysconf` to 4096 × 4194304 on `linux`, and asserts cores 12 and 16 GB. On Windows it asserts the real reading gives `mem_gb >= 1`.
- **test, `test_sdlc.py:3653` (subprocess check couldn't fail):** the `run` and `Popen` stubs now record each call in a list, and the test asserts the list is empty.
- **test, `test_metrics.py:2790` (hash only compared with itself):** asserts `machine_class(8, 15, "arm64")` equals the first 8 hex digits of `sha256(b"cores=8 mem=16 arch=arm64")`.
- **test, `test_retro.py:7178` (one-group guard untested):** two new cases. (f) is one class in both windows, 40% slower, and gives no note. (g) is a mixed last window and a one-class window now, and gives one note. These guard existing code, so I didn't see them fail.
- **test, `test_retro.py:7197` (no wait or use rows in the text test):** covered by the second item above.
- **docs, `REFERENCE.md:2257` (`Sdlc-Runtime` "after it"):** I moved the machine paragraph to just before `Sdlc-Base`, and the `Sdlc-Runtime` paragraph now says it goes on "the line after `Sdlc-Lead`".
- **docs, `REFERENCE.md:1795` (hand-built changes "in no other figure"):** it now reads "no other figure but `classes` and `unknown`, which count every change". The `_pipeline()` docstring has the same exception.

**Nits:**
- The R7 test now asserts that the `Sdlc-Coverage` trailer line itself ends in ` machine=partial`.
- Case (b) now renders the other wording, each class's own move: "60% slower than the last window: class aaaa1111 60% slower, class bbbb2222 flat."

**Tests run (all pass):**
- Retrospective machine and pipeline tests: 23.
- Metrics machine tests: 7.
- `test_machine_facts_never_raises`: 1.
- Close's machine and pinned-output tests: 9.
- The feature-map, Windows, local-names and module guards: 417.
- The `checks.md` acceptance check passes, and `ruff check` and `ruff format --check` are clean.

## Evidence

$ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core or pipeline"
$ uv run --group dev pytest -q tests/test_metrics.py -k machine
$ uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
$ uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_windows.py tests/test_nothing_local.py tests/test_modules.py
$ sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/372-record-the-machine/checks.md)"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
