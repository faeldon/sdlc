VERDICT: PASS

No doc this diff touches says anything false, and the diff adds nothing a reader needs that the docstrings don't already say. The change is internal to how a release reads and hands back tracked paths: `_git_paths()`, `_json_text()` and the `_put_back()` and `_others()` edits, plus two test files.

I grepped the four docs for UTF-8, surrogate, non-UTF and round-trip. The only hit was `docs/REFERENCE.md:150`. It says a host command's output is "read as UTF-8, with any byte that isn't UTF-8 replaced". That concerns host command output, not release paths, so it still holds.

## Notes
- NIT: scripts/sdlc.py:`_json_text`: the new `\udcXX` JSON escape for a non-UTF-8 name is only in the docstring. That is enough for a case this rare. {docs S low}
- Done well: `_git_paths()`, `_json_text()` and the `_emit()` change each say why in their docstring and cite 593. The `_others()` docstring also now names the shared reader.
- Read: `intent.md`, the full script diff, and AGENTS.md, README.md, REFERENCE.md and CONTRIBUTING.md (by grep for the keywords above). I did not read the test diffs and ran no commands beyond git and grep.
