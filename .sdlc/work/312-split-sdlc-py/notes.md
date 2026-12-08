# Notes

## Size (R13)

- `scripts/sdlc.py`: 12,631 lines at the base (b7b6a5cc), 11,889 after: `git diff --numstat`
  shows 807 deleted and 65 added, a net 742 lines smaller.
- The new modules: `scripts/updates.py` 267 lines, `scripts/ci_reading.py` 142,
  `scripts/upstream.py` 500, each with its docstring.

## Where the line fell (R6)

- `_checked_now()` stays in `sdlc.py`: both `updates.py` and `ci_reading.py` call it, so it is
  shared, by the rule `test_the_line_between_script_and_module_holds` holds. It isn't among R1's
  or R2's names, so nothing named moved or stayed against the spec.
- The install readers stay under a comment of their own, "the plugin's installs", in `sdlc.py`.

## The spec's Verification on macOS

- The R7 pipeline's `sed -E 's/…\b/…/'` and R8's `\s` and `\w` are GNU `sed` forms; macOS's BSD
  `sed` doesn't read them, so the R7 pipeline printed every line. Run with the same patterns
  written for either `sed` (`sdlc\.(updates|ci_reading|upstream)([.,])` → `sdlc\2`, the `,` for
  the monkeypatch target the spec allows, and `[[:space:]]`, `[[:alnum:]_]`), each printed nothing.
  R8's tip is the working tree here, since the change is uncommitted.

- [x] The spec's Verification pipelines could be written for BSD `sed` too. → dropped: it concerns only this change's one-off verification commands, which were run in a form that works on macOS (recorded in `notes.md`), and no later change reruns them.
