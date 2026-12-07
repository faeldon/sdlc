VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:4383: `_through_links()` resolves the whole path, so it also follows symlinks inside the checkout. When the checkout is reached through a symlink and the file is itself a link out of it (as `.venv/bin/python` usually is), the path is left unmarked. Citing `<path-to-clone>/venv-python -V` after running `<link>/repo/venv-python -V` is refused with "the session never ran it", while the same citation after the direct run is accepted. Outcome 2 says the checkout is marked whether it is reached directly or through a symlink. Mark only the leading part of the path that resolves to the main checkout and keep the rest as written, in this and the copy in `scripts/factory_records.py:1410`, and test a linked path to an in-checkout symlink that points outside.

## Notes

The change kept from round 2 is made, so I don't raise it again. A linked run followed by a glob, or by a trailing `/`, is now accepted against the `<path-to-clone>` citation.

The new finding is narrow. It needs a symlinked checkout path, a symlink inside the checkout, and a citation spelled differently from the run. It fails safe, as a refusal rather than a false pass. From reading the code, an in-checkout link that points elsewhere inside the checkout would also be recorded under its target's name; I did not run that case.

The rest of the end-to-end path behaved as the Approach says:
- A `cd` into the session's own worktree is accepted, whether spelled with `<path-to-clone>` or through the link.
- A `cd` into another directory is still refused.
- A red run is still reported as red.

The intent names no command to run, and `factory.py agent` would start a paid model session. My scratch script therefore called the record writer and `evidence_problems()` through the tests' `_in_tree` helper, on a scratch repo with a real worktree and symlink. The named symlink test passes.

The change has no `checks.md`, so there is nothing to predict. The whole suite's result is this round's gate record, `build/round-3.gate.md`, which passed. I did not run it again. Decision D1 (keep `EXIT_RE`) is already on the ledger as a default, and I don't raise it again.

My earlier reply cited the symlink test with a leading `cd` into the worktree. The line below is the command as this session ran it, without the `cd`.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "${TMPDIR%/}"/tmp.cnofIMlJgt/e2e.py "$PWD" "$(mktemp -d)"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
