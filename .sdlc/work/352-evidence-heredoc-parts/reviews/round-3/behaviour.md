VERDICT: PASS

The heredoc shapes from the intent split as described, and the change kept last round (the trailing backslash) is made. An unquoted heredoc with a body line ending in `\` now stays one whole call, so `echo BODY-LINE` is no longer a part.

## Notes

- **End-to-end path:** there is no spec, so I used the Approach's 344/348 shape: a heredoc that writes a script, followed by the line that runs it.
  - `command_parts()` splits it into the heredoc command and `python3 x.py`.
  - Cited as two commands, both are read back whole, and `python3 x.py` gets exit 0.
  - The heredoc part gets no exit of its own, as the builder's exit rule requires.
- **Other shapes:**
  - A heredoc inside an `&&` chain, a chain on the opening line and `<<-` with a quoted delimiter all split correctly.
  - An unclosed heredoc, the backslash case and a `<<<` here-string stay whole.
- **Comparison with bash:** I ran 6000 generated commands. The script split 1358 of them, and none of the 1093 `echo` parts it read as exit 0 had failed to run in bash.
- **Still whole though valid bash:** a comment on the opening line (`cat <<EOF # note`), or an opening line ending in `&&` or `;`. These count nothing falsely, so I haven't raised them.
- **checks.md:** the change folder has none, and no `spec.md`. Both entries in `decisions.md` are about the backslash case, which is now fixed.
- **Suite:** I didn't rerun it. `build/round-3.gate.md` is PASS with `Scope: round`. I ran only the three named tests and `tests/test_modules.py`.
- **Scratch files:** they are in `/tmp/sdlc352-behaviour-r3/`. The worktree status shows only the build's three modified files and the change folder.

## Evidence

$ cd /tmp/sdlc352-behaviour-r3/run && python3 /tmp/sdlc352-behaviour-r3/e2e.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
$ cd /tmp/sdlc352-behaviour-r3/run && python3 /tmp/sdlc352-behaviour-r3/fuzz.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
$ cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts && PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts && git status --short
