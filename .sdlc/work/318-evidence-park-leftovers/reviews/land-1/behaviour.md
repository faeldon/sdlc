VERDICT: PASS

## Notes

The rebased change does what the intent's Approach describes. There is no spec, so I ran its three behaviours.

**Linked citations.** I used a scratch repo with a worktree, a `.venv` linked out of the checkout, and two ways in through a symlink: the checkout's parent, and a link straight into the worktree. I ran the same script against this build and against the base commit `27fe2a72`.
- **Base commit:** "ran direct, cited linked" and "ran linked, cited direct" were refused with "the session never ran it", in all three layouts.
- **This build:** all four ran/cited combinations are accepted in all three layouts.
- **Still refused:** a citation of a command the session never ran is refused.
- **Unmarked paths:** paths that don't reach the checkout stay unmarked.
- **Two copies:** `factory.py` and `factory_records.py` gave the same result for every path shape I tried.

**Park notes.** Both readers now drop the control characters, which the base commit kept. A plain note reads unchanged.

**Tampered two-line note.** The new test passes on this build. In a scratch copy with `bool(old) and not lines` loosened to `bool(old)`, it fails with "a tampered note is never vouched again". That failure is the expected result.

**Named tests.** The three new or extended tests and the two older tests beside them pass.

**checks.md.** The change has none, so there is no acceptance check to predict. There is no `decisions.md` either.

**Suite.** I did not run it again. `build/land-1.gate.md` records `./check.sh` as PASS, exit 0, with the tree unchanged.

**Scratch files.** The script and the base copy are in a `mktemp` directory outside the worktree. `git status` afterwards showed only files in the change's own folder.

## Evidence

$ uv run --quiet --group dev python <tmp>/tmp.llZ3f5ulQu/e2e.py "$PWD"
$ uv run --quiet --group dev python <tmp>/tmp.llZ3f5ulQu/e2e.py <tmp>/tmp.llZ3f5ulQu/base
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run
$ M=$(mktemp -d) && cp -R plugins scripts tests pyproject.toml uv.lock .claude-plugin "$M"/ && python3 -I -c "
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'plugins/factory/scripts/evidence.py'
t = p.read_text()
assert '(bool(old) and not lines)' in t
p.write_text(t.replace('(bool(old) and not lines)', 'bool(old)'))
" "$M" && uv run --quiet --project "$M" --group dev pytest -q -p no:cacheprovider --rootdir "$M" "$M/tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched"
$ git status --short
