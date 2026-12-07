VERDICT: PASS

## Notes

**What I ran.** The spec's end-to-end path is its Verification section. `./check.sh` is covered by this round's gate record, `build/round-1.gate.md` (PASS, exit 0, tree unchanged), so I didn't run it again.

- **Named test files:** `test_modules.py`, `test_evidence_record.py` and `test_windows.py` gave 239 passed.
- **The spec's `git grep`:** it printed nothing, as the spec expects.
- **Script loading:** `factory.py --help` loads and lists its commands when run through `uv run --script`.
- **Base against new:** I fed the same synthetic session stream to the base branch's `factory.py` and to this build, in scratch git repos, for the builder and behaviour roles. The calls included green, red, piped, echoed-exit, redacted, refused and background runs. The cases were no record, no `## Evidence` section, an edited record and a failed record write. The records, refusal wordings and mend causes were identical (`diff` printed nothing).
- **Moved code:** all 52 names are in `evidence.py` and none is still defined in `factory.py`. Ignoring the `factory.` and `evidence.` prefixes and multi-line strings such as docstrings, only three definitions differ from the base:
  - `_note_unrecorded` has the rewrap that introduces a local.
  - `finding_section` and `on_paths` have the local renames the spec asks for.
- **Stale references:** no script or test still reaches a moved name through `factory.<name>`, and no factory script uses one bare.

**checks.md.** This change has none, so there is nothing to predict.

**Not run.**
- `pytest -q -m portable` names no test and is a slice of the suite the gate already ran.
- The spec's person check, a real factory build after landing, is a paid model call and is left to a person.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_evidence_record.py tests/test_windows.py
$ git grep -nE '^(def |class )?(session_calls|evidence_problems|cited_commands|command_parts|write_evidence_record)\b' -- plugins/factory/scripts/factory.py
$ uv run --quiet --script plugins/factory/scripts/factory.py --help
$ uv run --quiet --no-project python -I /tmp/b292.gskgzD/ast_cmp.py /tmp/b292.gskgzD/base/plugins/factory/scripts/factory.py plugins/factory/scripts/factory.py plugins/factory/scripts/evidence.py
$ diff /tmp/b292.gskgzD/base.out /tmp/b292.gskgzD/new.out
$ uv run --quiet --no-project python -I /tmp/b292.gskgzD/refs.py
