I made the one change the review kept. REFERENCE.md's *Starting from the remote's base* paragraph now lists the plugin's own repo among the cases where the base stays where it is. The full gate passed afterwards. This round changed only that paragraph; no code or tests.

- **KEPT docs C1** (`docs/REFERENCE.md:337`): the list of cases where the base is left as it is now ends with "and, in the plugin's own repo, a pull that would change code the running process loads, which it leaves to the printed hand command." That is the reviewer's wording, put after "`new --base` naming another branch". To make it read as one list, I dropped the "and" that had come before `new --base`. I also rewrapped the rest of the paragraph so no line runs past 100 characters.

No new decisions this round. Round 1's `[default]` decision on raising the two skill budgets still stands, unconfirmed. The `PERSON` step from round 1 also stands: running the spec's Verification against a real remote.

- UNTESTABLE: none

## Evidence

- An `awk` check for lines over 100 characters in lines 337–355 of `docs/REFERENCE.md` found none.
- The `checks.md` block, extracted to `/tmp/681check.sh` and run with `sh -e`, exited 0.
- `uv run --group dev pytest -q --static` gave 8 passed, after the reviewer's edit and before the final rewrap.
- `factory.py check 681` passed on the final text. A rerun said "this code already passed an earlier check (2026-12-30T00:57:43Z) … nothing ran". It also warned that the gate mirror's GitHub Actions budget runs out on 2026-12-31.
