VERDICT: PASS

## Notes

**What happened, end to end.** There is no spec, so I ran the Approach's three behaviours. I used a scratch repo with a worktree, the checkout also reached through a symlink, and `.venv` linked out of it. I ran it against this build and against `main`'s `plugins/` and `scripts/`.

- **Linked citations:**
  - On `main`, "ran direct, cited linked" and "ran linked, cited direct" were refused with "the session never ran it", in both the main checkout and the worktree.
  - On this build all four combinations are accepted in both places.
  - `factory.py` and `factory_records.py` mark the linked path the same way, as `<path-to-clone>/…/.venv/bin/python`.
- **Still refused or unmarked:**
  - A linked citation of a command the session never ran is still refused.
  - Three paths that don't reach the checkout, including one leaving it through `..`, stay unmarked, as on `main`.
- **Park notes:** both readers now drop the control characters, which `main` kept. A plain note reads unchanged.
- **Tampered two-line note:** the new test passes on this build. In a scratch copy with `bool(old) and not lines` loosened to `bool(old)`, it fails with "a tampered note is never vouched again".
- **Named tests:** the three new or extended tests and the two older 305 and 298 tests beside them pass.

**checks.md:** the change has none, so there is no acceptance check to predict. There is no `decisions.md` either.

**Suite:** I did not run it again. `build/round-1.gate.md` records `./check.sh` as PASS, exit 0, with the tree unchanged.

My scratch directories were made with `mktemp` and `tempfile`, outside the worktree. `git status` afterwards showed only the build's own changes and the change folder.

## Evidence

$ uv run --quiet --group dev python <tmp>/tmp.VRWkzJ3qMG/e2e.py "$PWD"
$ uv run --quiet --group dev python <tmp>/tmp.VRWkzJ3qMG/e2e.py <tmp>/tmp.VRWkzJ3qMG/base
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run
$ M=$(mktemp -d) && cp -R plugins scripts tests pyproject.toml uv.lock .claude-plugin "$M"/ && python3 -I -c "
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'plugins/factory/scripts/evidence.py'
t = p.read_text()
assert '(bool(old) and not lines)' in t
p.write_text(t.replace('(bool(old) and not lines)', 'bool(old)'))
" "$M" && uv run --quiet --project "$M" --group dev pytest -q -p no:cacheprovider --rootdir "$M" "$M/tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched"
$ git status --short
