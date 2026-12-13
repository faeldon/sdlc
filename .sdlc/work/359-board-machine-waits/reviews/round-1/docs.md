VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:2111: it says close splits `ready_wait` "as six fields right after it", but the list that follows now names eight (`READY_CAUSES`: checks, asked, train, pool, memory, gate, slot, rest). Change "as six fields" to "as fields", as `scripts/metrics.py`'s docstring now does.
- CHANGE: [context] docs/REFERENCE.md:2127: it says close splits `idle` "as five fields right after `idle=`", but the list now names seven (`IDLE_CAUSES`: decide, asked, pool, memory, gate, slot, rest). Change "as five fields" to "as fields".
- CHANGE: [context] docs/REFERENCE.md:1754: the `pipeline` paragraph lists the records it is read from without `runs/machine-waits.jsonl`. Line 1787 says the report's *Speed* section "shows the gates and the landing", but it now also prints the waits for the machine (`_machine_text()`). Add `runs/machine-waits.jsonl` to the list and add "and the waits for the machine" to the *Speed* sentence. Also add a pointer such as "`machine`, those rows' waits by step and cause (see *Metrics*)" rather than repeating the text at line 2145.

## Notes

- NIT: docs/REFERENCE.md:2118: the edited line "and `wait_rest`, … A moment two of the timed ones share counts" runs well past the file's wrap width; rewrap the paragraph {docs S low}
- NIT: plugins/factory/README.md:699: the `runs/` file tree has no `runs/machine-waits.jsonl` line. It is described under *The gate queue*, and the tree already leaves out `ready-waits.jsonl`, so this is optional {docs S low}

**Done well**
- `plugins/factory/README.md`'s gate-queue bullet matches the code on the ticket's cause, the hold, the reading file, the row's fields and `took: false`. It also says that recording never changes when a step starts.
- `AGENTS.md`'s list of what core reads in the git common dir now names the holds and the reading.
- `docs/REFERENCE.md` states the hand gate's gap (no hold, `cause unknown`), which matches decision D1.
- The band line, card line and park wording quoted in `docs/REFERENCE.md` match the strings in `board.html` and `park_line()`.

**What I read**
- The change folder: `intent.md`, `spec.md`, `plan.md`, `decisions.md` and `notes.md`.
- The diff of the three docs and of the changed scripts and `board.html`. I did not read the test diffs.
- The docs: `AGENTS.md`, plus targeted greps and ranges of `docs/REFERENCE.md` and `plugins/factory/README.md`. For `README.md` and `docs/CONTRIBUTING.md` I only grepped for the affected terms and found nothing this diff makes false.
- Commands: `git status`, `git diff` and `grep`. I did not run the gate or any tests.
