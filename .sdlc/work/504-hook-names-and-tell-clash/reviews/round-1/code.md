VERDICT: PASS

## Notes

Both outcomes are met, each with a test that would fail without the change. I read the diff and the gate record (`build/round-1.gate.md`, PASS). I ran no tests myself.

- **Hook (`cmd_instruct_hook()`):** a named line now prints `- <id><rank>: <name>`, with each line of its words indented beneath. An unnamed line prints its words as before.
  - `test_the_hook_leads_a_named_line_with_its_name` pins both forms.
  - It also pins the rank order: the ranked, named S2 comes before the unranked S1.
  - A name with empty words prints just the name line, which is fine.
- **Clash check (`cmd_tell()`):** the pattern is now `^\s*(?:- \[[ x]\] )?R<n> \(` with `re.M`, so only an id at a line's start clashes.
  - `test_tell_clashes_only_on_an_id_at_a_lines_start` covers `R2 (` inside a line's text and inside a `CLARIFIED FROM:` line. It also checks that a ticked and an unticked `- [ ] R1 (` line still refuse and leave `decisions.md` unwritten.
  - I agree with the builder's D2 default of making the checkbox optional, as the Approach's pattern wouldn't catch the unreadable-line case. The existing `test_tell_refuses_outside_build` still exercises that case.
  - Where there is a leading `\s*` and `re.M`, `\s` can span newlines. That does no harm, since it still anchors at a line start.
- **Done well:**
  - The change is minimal and reuses the form `status` already prints.
  - The hook's constraints are untouched: it writes nothing and takes no lock.
  - The docstring is updated.
