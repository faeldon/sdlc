VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:642: A separator on the heredoc's own line keeps the whole call, because `cut()` sets `tangled`. So `cat > x <<'EOF' && python3 x` + body + `EOF`, citing `python3 x`, still reads "never ran". This is the only valid shell way to chain after a heredoc. `cd wt && python3 - <<'EOF' 2>&1 | tail -5` followed by `git status` also stays whole, so neither `cd wt` nor `git status` is a part. The intent says commands before and after a heredoc are parts of their own, and its list of what stays whole has no such case. Fix: when `cut()` runs while a heredoc is pending, remember which part opened it. At the line's end, attach the body through its closing line to that opener's text (the opening-line segment, a newline, then the body). Keep the later same-line parts with their own separators, and start the next part after the closing line with `;`. Add tests for `&&`, `;` and `|` on the opening line, including the `_part_exit` result for each. Also update the two docstrings and the test that expects `cat <<EOF && ls` to stay whole.
- CHANGE: [correctness] plugins/factory/scripts/evidence.py:658: `HEREDOC_RE.match` accepts a prefix of the delimiter. In `cat <<END+1\nfoo\nEND\nrm -rf build\nEND+1` it reads the word as `END`, closes at the body line `END`, and returns `rm -rf build` as a part. That command never ran, which breaks the intent's "Never count a citation as run that no call ran". I confirmed this by calling `command_parts()`. Fix: after the match, `return whole` unless the next character is the command's end, whitespace or one of `;&|<>`, and add this case to the test's stays-whole list. The same check covers `<<EOF''` and `<<E"O"F`.
- PREEXISTING: plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A comment should end at its newline. A comment on the heredoc's opening line also keeps the call whole for the same reason.

## Notes

- **Done well:**
  - The exit rule is left alone.
  - Body lines never match on their own.
  - Unclosed, indented-delimiter and `<<<` cases are refused conservatively.
  - The tests cover both the splitting and the judging through `_judged`.
- **Gate:** the record in `build/round-1.gate.md` is PASS, with `Scope: round`. I did not rerun the gate or the suite.
- **What I ran:**
  - `uv run --group dev pytest -q tests/test_evidence_record.py -k "heredoc or splits_into_its_parts"`: 3 passed.
  - A `uv run --group dev python -B -c` probe that loaded `factory.py` and printed `command_parts()` for the cases above.
