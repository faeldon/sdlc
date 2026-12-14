VERDICT: CHANGES

- CHANGE: tests/test_round_tests.py: R4's "string constant ending in `<parent>/<name>`" has no test that would fail without it. `test_factory_path.py` holds the full path, so the plain path needle picks it anyway. With the `endswith` branch removed, a suffix-only reader isn't read. Add a shared-name reader whose only tie is such a string, for example `ROOT / "plugins" / "factory/README.md"`, and assert it is picked.
- CHANGE: tests/test_round_tests.py: `test_a_helper_parameter_is_read_from_its_callers` doesn't prove that `select()` uses `helper_listers()`. `test_md_helper.py` holds `"ship"`, a folder needle for `skills/ship/SKILL.md`, so it is picked even with `code_names(text) & listers` removed. Use a path whose name and folders the test never says, such as `md(ROOT / "docs")` against `docs/guide.md`.
- CHANGE: tests/test_round_tests.py: R8's `reads_source()` reading of the `--script` marker has no test. Removing `if s == LOST_SCRIPT: return True` only shrinks picks, so `PROSE_CAP` still passes. Assert that `reads_source()` is True for a test whose read path overflows `_joined()`, against a script that none of its strings names.
- CHANGE: tests/test_round_tests.py: `test_a_joined_overflow_still_names_a_script` passes its `_folders()` half without the `**` marker. With the guard returning the sides alone, `_listed()` still finds `skills/ship/SKILL.md`. Assert `"**" in folders`, or use a path that the unjoined sides can't list.
- CHANGE: tests/test_round_tests.py: two of R9's case-building rules have no test. No case has all its touched definitions deleted (it should be dropped and counted on stderr). The only `land-*.gate.md` in the scratch history names no test file, so dropping land records from `RECORD_RE` would pass. Add a land record with a failing test, and a change whose touched definitions are all gone.
- CHANGE: .sdlc/work/373-round-gate-narrows/checks.md: the `shares` token can't fail, because the docstring at HEAD already contains it ("a local that shares its name"). R14's shared-file-name sentence could be removed and the check would stay green. Grep a token only the new sentence has, such as `tracked path shares`; the check already joins lines and squeezes spaces.

## Notes

**Gate:** `build/round-1.gate.md` says `GATE: PASS`. Both attempts ran `./round-check.sh` with `Scope: round` and `Exit: 0`; the latest is attempt 2, build `75fd2e0a29a7696b`. The recorded 80-line tail holds only `claude plugin validate` output, ending `✔ Validation passed`, so it gives no test count.

**What I ran:** no pytest. I ran in-memory probes of `.sdlc/round-tests.py` with `uv run --quiet --group dev python -B -`, removing the code under test to confirm the R4 and R8 gaps. I also grepped the HEAD docstring for the four R14 tokens. The R5 gap and the R8 `reads_source()` gap come from reading the code.

**Well covered:**
- R1 covers an added and an edited docstring, a `#` line inside it, an added import and a live `__doc__` read.
- R6, R7 (each passed shape is also checked through `lists()` directly), R11 and R12 each have a test that would fail without the change.
- R2's pin is backed by the `command_parts` cap, and R10 and R15 are covered.
- The person's fixture rule has its own test, and the run-everything cases for `tests/fixtures/a.py` and `tests/data.txt`.

**`checks.md`, `## The selector states its narrowed rules`:** I expect it to pass on this build and to fail against HEAD, since `module docstring`, `across modules` and `cached` are absent there. It leaves the tree unchanged. Only its `shares` token is unsound, as above.

- NIT: tests/test_round_tests.py: `_shared_name_read()`'s `joinpath` and `Path(...)` forms are untested; only the `/` join is exercised {tests S low}
- NIT: tests/test_round_tests.py: no corpus case reads a change folder under the old `work/`, which R9 names {tests S low}
