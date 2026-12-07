- KEPT: code: C1: plugins/factory/scripts/factory.py:2017: `git diff -U0` follows the user's config, so `diff.external` or `color.ui=always` leaves no `@@` line, `touched` is empty and a same-code overlap doesn't hold. Pass `--no-ext-diff --no-textconv --no-color` and test it.
- KEPT: code: C2: plugins/factory/scripts/factory.py:1894: R2's italics are lost when wrapped over a line or when they begin with a code span, and mangled when a code span sits inside. Keep the code's text, allow a single newline, collapse the whitespace, and test both cases.
- KEPT: code: C3: tests/test_factory.py: no test through `_wait()` covers an insertion hunk inside a named function, a deleted shared path or an `unread` path (same gaps as C6, C7 and C8).
- KEPT: test: C4: tests/test_factory.py: no test commits the open change's edit on its branch, so diffing against `HEAD` instead of the fork would still pass.
- KEPT: test: C5: tests/test_factory.py: no edit shifts line numbers, so reading spans from the worktree instead of the fork would still pass. Test a shift with an edit in `named_fn`, and one with an edit in `other_fn` only.
- KEPT: test: C6: tests/test_factory.py: R4's insertion rule (`-a,0` lies at old line `a`) is untested.
- KEPT: test: C7: tests/test_factory.py: a shared path the open change deleted is untested, so removing the `else: out["touched"] = named` branch would fail nothing.
- KEPT: test: C8: plugins/factory/scripts/factory.py:2018 and tests/test_factory.py: `unread` setting its hold is untested. Also, with `fork` None the unguarded `numstat` call passes None to git and raises `TypeError` instead of returning `unread`. Guard it and test both.
- KEPT: test: C9: tests/test_factory.py: R3's heading match (case, backticks, whole word) and `function` or `export function` spans are untested, and no non-layout edit to a named `.md` section asserts `hold` true.

## Notes

- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh`. I did not rerun it, and I ran no tests or `checks.md` commands.
- **C1:** on this worktree's README diff, plain `git diff -U0` gave one `@@` line. With `-c color.ui=always` or `-c diff.external=true` it gave none.
- **C2:** I ran the two regexes on the three examples. The results were `[]`, `[]` and `['The   record']`.
- **C8:** the `TypeError` comes from reading the code, not from a run. `subprocess.run` rejects a None argument, and the `except` there catches only `UnicodeDecodeError`.
- **C4 to C9:** I checked these by reading the 302 tests. `_wait()` and the mixed-wait test only write uncommitted, line-preserving replacements.
- **Overlap:** C3 asks for the same tests as C6, C7 and C8, so one set of tests answers all four.
