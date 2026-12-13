VERDICT: CHANGES

The path the Approach describes works: a heredoc write followed by a run line splits into two parts, and the three named tests pass. Two other cases don't match the intent.

- CHANGE: plugins/factory/scripts/evidence.py:535: a delimiter that goes on past `HEREDOC_RE`'s word (`<<EOF+`) is read as `EOF`, so a body line `EOF` closes the heredoc early. Bash prints `echo BODY-LINE` as text, but `command_parts()` makes it a part of its own. A behaviour reply citing it would count it as run, against the constraint "Never count a citation as run that no call ran". Before this change the call stayed whole. Fix: keep the call whole unless the matched delimiter is followed by whitespace, a shell metacharacter or the end of the command, and add a test.
- CHANGE: plugins/factory/scripts/evidence.py:683: a `&&`, `|`, `||` or `;` on the line that opens a heredoc keeps the whole call as one part. This covers `cat > x.py <<'EOF' && python3 x.py` and `python3 - <<'EOF' 2>&1 | tail -5`. Commands on other lines (`cd wt` before, `git status` after) then can't be cited. The intent's Outcome says the commands before and after a heredoc are parts of their own, and its list of calls that stay whole doesn't include this one. Fix: keep the opening line's chain and the body together as needed, but still split off the commands on earlier lines and after the closing delimiter, and test both shapes.

## Notes

- **End-to-end path:** there is no spec, so I used the Approach's 344/348 shape. It splits into the heredoc command and `python3 x.py`. `test_a_cited_heredoc_and_the_line_after_it_count_as_run` judges that shape through `evidence_problems()` and passes.
- **Other shapes:** `&&` before the heredoc and `<<-"E"` split correctly. An unclosed heredoc stays whole.
- **Comment on the opening line:** `cat > x <<'EOF' # probe` also keeps the call whole. From reading the code, a `#` comment already stops all further splitting without a heredoc, so I haven't raised it as a change.
- **checks.md:** the change folder has none, and no `spec.md` or `decisions.md`, so there was nothing to read for them.
- **Suite:** I didn't rerun it. The round's gate record, `build/round-1.gate.md`, is PASS with `Scope: round`.
- **Scratch files:** `probe.py` and `delim.sh` are in `/tmp/sdlc352-behaviour/`. The worktree's status shows only the build's three modified files and the change folder.

## Evidence

$ python3 /tmp/sdlc352-behaviour/probe.py plugins/factory/scripts/evidence.py
$ bash /tmp/sdlc352-behaviour/delim.sh
$ python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py"); ev=importlib.util.module_from_spec(s); s.loader.exec_module(ev); c=open("/tmp/sdlc352-behaviour/delim.sh").read(); print(ev.command_parts(c)); print(ev._part_run([{"command":c,"exit":0,"run":1}], "echo BODY-LINE"))'
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
$ git status --short
