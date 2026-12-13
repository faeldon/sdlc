VERDICT: PASS

The rework made all four changes kept from round 1, and I found nothing Critical or Required.

- **Separator on the heredoc's own line** (both the correctness and behaviour items): `&&`, `;` and `|` on the opening line now split. Commands on earlier lines and after the closing delimiter are parts of their own. Tests cover each separator, including the `_part_exit` results.
- **Delimiter prefix** (both items): a delimiter that runs past what `HEREDOC_RE` reads (`END+1`, `EOF+`, `EOF''`, `E"O"F`) now keeps the call whole, and each is in the test's stays-whole list.

## Notes

- NIT: plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next one, so a delimiter right after it closes nothing. `command_parts()` closes there anyway: for `cat <<EOF` / `foo \` / `EOF` / `echo NEVER` / `EOF` it returns `echo NEVER` as a part, though bash only printed it. It takes a contrived body. Fix: keep the call whole when the delimiter is unquoted and the line before the closing one ends in an odd number of backslashes. {robustness S med}
- NIT: plugins/factory/scripts/evidence.py:678: any `#` comment on the line that opens a heredoc keeps the whole call, as in `cat <<EOF # note`, because the `break` leaves the heredoc pending. This errs on the safe side, but neither the intent's nor the docstring's list of calls that stay whole names it. Skipping to the newline while a heredoc is pending would split it. {robustness S low}

**Done well:** `_heredoc_end()` is small and requires an exact closing line. The new test checks each separator's exit result for both a zero and a non-zero call, and checks that a body line is never a part of its own.

**What I ran:**
- `uv run --group dev pytest -q tests/test_evidence_record.py -k "heredoc or splits or still_open"`: 3 passed.
- A read-only probe comparing `command_parts()` with `bash -c` output on seven heredoc shapes. Both nits come from it.
- I did not run the gate. `build/round-2.gate.md` records it as PASS with `Scope: round`.
