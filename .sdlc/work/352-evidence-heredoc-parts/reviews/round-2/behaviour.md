VERDICT: CHANGES

The end-to-end path works, and the four changes kept from round 1 (two defects) are fixed for the shapes I probed. One new shape still counts a command as run when it never ran.

- CHANGE: plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc. `_heredoc_end()` closes there anyway. For `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE`, bash prints `echo BODY-LINE` as text, but `command_parts()` makes it a part and `_part_run()` reports it as run with exit 0. This breaks "Never count a citation as run that no call ran"; before this change the call stayed whole. The shape is rare. Fix: for an unquoted delimiter, keep the call whole (return `None`) when a body line ends in an odd number of backslashes, and add this case to the test's stays-whole list.

## Notes

- **End-to-end path:** there is no spec, so I used the Approach's 344/348 shape, a heredoc that writes a script followed by the line that runs it. It splits into the heredoc command and `python3 x.py`. The named test that judges it through `evidence_problems()` is among the three that passed.
- **Round 1's kept changes:**
  - `&&`, `;` and `|` on the opening line now split, both before and after the heredoc.
  - `<<EOF+` and `<<END+1` now stay whole.
- **Valid bash that still stays whole:** none of these counts anything falsely, so I haven't raised them.
  - A comment on the opening line (`cat <<EOF # note`).
  - An opening line that ends in `&&` or `;`.

  In each, the commands on other lines, such as a leading `cd .`, can't be cited on their own. The intent's list of calls that stay whole doesn't name these shapes.
- **checks.md:** the change folder has none, and no `spec.md` or `decisions.md`.
- **Suite:** I didn't rerun it. `build/round-2.gate.md` is PASS with `Scope: round`.
- **Scratch files:** they are in `/tmp/sdlc352-behaviour-r2/`. The worktree status shows only the build's three modified files and the change folder.

## Evidence

$ bash /tmp/sdlc352-behaviour-r2/cont.sh
$ mkdir -p /tmp/sdlc352-behaviour-r2/run && cd /tmp/sdlc352-behaviour-r2/run && python3 /tmp/sdlc352-behaviour-r2/probe.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
$ python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py"); ev=importlib.util.module_from_spec(s); s.loader.exec_module(ev); c=open("/tmp/sdlc352-behaviour-r2/cont.sh").read(); print(ev.command_parts(c)); print(ev._part_run([{"command":c,"exit":0,"run":1}], "echo BODY-LINE"))'
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
$ git status --short
