VERDICT: PASS

The landed diff does what the intent's Approach describes, and I found no change to make. A heredoc that writes a script and the line that runs it now split into two parts, and citing the run line reads it as run with exit 0.

## Notes

- **End-to-end path:** there is no spec, so I used the Approach's shape, a heredoc that writes a script followed by the line that runs it. I ran each shape in bash and through `command_parts()`.
  - A heredoc inside an `&&` chain, a chain on its opening line, and `<<-` with a quoted delimiter split correctly.
  - An unclosed heredoc, a body line ending in `\` in an unquoted heredoc, and a `<<<` here-string stay whole.
  - The heredoc part itself gets no exit when a later line follows it, as the builder's exit rule requires.
- **Comparison with bash:** of 2500 generated commands, the script split 527. All 172 single-line `echo` parts it read as exit 0 did run in bash.
- **checks.md:** the change folder has none, so there is no acceptance check to read. It has no `spec.md` either.
- **Decisions:** D1 and D2 are about the backslash case. It is fixed here: that call now stays one whole part.
- **Pre-existing:** the `#` comment fault is already filed in `entries.md` as 2026-12-13-10, so I haven't raised it again.
- **Suite:** I didn't rerun it. The only gate record I found is `build/round-3.gate.md`, which is PASS with `Scope: round` (`./round-check.sh`). I saw no gate record for the rebased build. I ran only the three named tests and `tests/test_modules.py`, and all 146 passed.
- **Worktree:** my scratch files are in `/tmp/sdlc352-behaviour-land1/`. `git status` shows changes only under the change folder's `runs/`.

## Evidence

$ cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/e2e.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py
$ cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/fuzz.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py 1
$ cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts && PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts && git status --short
