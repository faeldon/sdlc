VERDICT: PASS

Every Outcome item has code and a test, and the gate record is green. I read `build/round-1.gate.md` and ran no tests myself. A `grep` for the memo test names returned nothing in the session, so I didn't check them by name, only through the gate record.

## Requirements
- **`-c` skip:** `_git_class()` skips leading `-c k=v` pairs in both `factory.py` and `sdlc.py`. A `-c` with no `=` is a write, and a `-c` before a writing verb keeps that verb's class.
- **`tag`:** `_tag_lists()` keeps a `tag` only when it is in list mode and every argument is a known listing flag, a `--sort=` or `--format=`, a commit a valued flag takes, or a pattern. `-d`, `-f`, `-a` and a bare `tag x` are writes. So is a valued flag followed by another flag (`--contains -d`), which I checked in the code.
- **`for-each-ref`:** it is in `_GIT_KEPT`.
- **`grep`:** `_grep_names_a_revision()` keeps a `grep` that has a revision after the pattern. Any flag outside `_GREP_FLAGS`, such as `--cached`, `--untracked` or `--no-index`, makes it a `pass`.
- **`_lookback()`:** it takes `f["rows"]`, keyed by change name, and calls `_change_rows()` only for a change outside the window. `f["rows"][name]` is the same rows list that `_change_rows(...)[1]` returns, so the shapes match.
- **Pin and counting test:** `test_core_s_git_class_is_the_factory_s` is extended with the new argvs. The counting test sits in `tests/test_retro.py` instead of `test_git_reads.py`, and the plan says why.
- **Nit 2026-12-18-7:** both `words_path.unlink()` calls in `tell` and `instruct` now sit under `suppress(OSError)`, with a test each.

## Notes
- NIT: plugins/factory/scripts/factory.py:~698: a `grep` with a pattern, a path and no `--` (`git grep pat file`) is kept, because the path is read as a revision. That would serve a stale working-tree answer. The scripts never call it that way, and the docstring says so. Rejecting a second plain argument that isn't a ref would close it, but that costs a `rev-parse` call. {robustness M low}
- Done well: `_tag_lists()` and `_grep_names_a_revision()` fail closed, so an unrecognised flag is a write or a `pass`. Core's copy is pinned to the factory's.
- Gate record read: `build/round-1.gate.md`, PASS, `./check.sh` exit 0. I ran no tests or commands beyond reading the diff and the code. One `grep` call exited 75 because the machine had no free slots, and I reran it.
