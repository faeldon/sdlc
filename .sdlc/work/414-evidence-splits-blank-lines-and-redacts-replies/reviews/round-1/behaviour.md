VERDICT: PASS

The spec has no end-to-end command. I ran the closest paths, which are the change's own tests and `command_parts()` called directly. Both did what the intent says.

- **Blank lines:** a whitespace-only line now ends a part. `cd wt\n\npython3 x` splits into `cd wt` and `python3 x`. A run of several blank lines also works. A blank line inside a heredoc body is kept, and the blank lines after the heredoc's closing line add no part.
- **Redacted replies:** the filed reply now goes through the host's `[evidence] redact` patterns, after `_placeholders()`. The test shows the redacted citation still matches its run. `forbidden_lines()` reports a host match left in a reply that has an evidence record, and `defuse` redacts it. With no pattern set, the reply is filed byte for byte as before.

## Notes
- No `checks.md` exists for this Tier 1 change, so there is nothing to read or expect.
- Gate record `build/round-1.gate.md`: attempts 1 and 2 failed, attempt 3 passed, so `GATE: PASS`. I did not rerun the gate.
- D2 in `decisions.md` says the two failed attempts came from an intermittent `git add -A` exiting 128 in unrelated tests. I did not investigate it. It is outside this change and the final attempt was green.
- Open default D1: redact every filed reply, a Tier 2 spec draft included, but check host patterns only in replies that have an evidence record. It is the builder's call, still unticked, and I find nothing wrong with it. A spec draft could show `<redacted>` at approval.
- I found no CHANGE, DECISION or FINDING.

## Evidence

```
$ uv run --group dev pytest tests/test_evidence_record.py -q -k "blank_line or filed_redacted or no_host_pattern or host_pattern or comment_line" -p no:cacheprovider
$ python3 -I -c "
import importlib.util as u
s=u.spec_from_file_location('e','plugins/factory/scripts/evidence.py');m=u.module_from_spec(s);s.loader.exec_module(m)
print(m.command_parts('cd wt\n\npython3 x'));print(m.command_parts('cd wt\n\n\n  \npython3 x | tail'));print(m.command_parts('cat <<E\na\n\nb\nE\n\n\nls'))"
```
