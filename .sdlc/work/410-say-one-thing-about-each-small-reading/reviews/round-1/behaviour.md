VERDICT: PASS

The change does what the spec says. The gate record is green. The named tests pass, and the one `checks.md` section should pass.

## Notes
- **Missing `serves:` line (R1–R3):** `serves_errors()` now returns `[]` when a product doc exists and the line is missing. The empty, mixed, unknown-outcome and no-product-doc checks are unchanged. The 374 `serves`, `product_doc` and metrics tests I ran pass.
- **Tracker refusal (R8):** `scripts/trackers/github.py` now says ``Keep `[archive] target` off "github" until those changes are closed``. The retired `ids = "local"` is gone. The refusal test in `tests/test_archive.py` passes.
- **`COMMAND_RE` (R9):** it now accepts an optional `<command-message>…</command-message>` block before `<command-name>/`. The metrics and guard tests pass.
- **`checks.md`, "Docs read a missing serves: line as no problem":** I expect it to pass. I ran its negated and positive greps by hand, and they all held. The one grep I left out is the `drafts.md` positive, "with none reads as serving no outcome". I read `drafts.md` directly and found it in lines 185–186: "a change with none reads as serving no outcome". The `drafts.md` negative grep wasn't run either, but that file no longer has the "every open change needs" sentence.
- **R4/R5:** I didn't run the factory-seed and retro tests separately. The gate record shows the full `./check.sh` run passing.
- **Environment:** most Bash calls were refused at first because the machine's slots stayed short for about 300 seconds. I couldn't run anything then, so I used Read for the sources.

## Evidence
```
$ cd <path-to-clone>/.claude/worktrees/410-say-one-thing-about-each-small-reading && sh -c '! tr -s "[:space:]" " " < docs/REFERENCE.md | grep -qF "reports a missing line" && ! tr -s "[:space:]" " " < skills/setup/SKILL.md | grep -qF "for a missing \`serves:\` line" && ! grep -qF "owes no \`serves:\` line" scripts/sdlc.py && ! grep -qF "serves: missing" scripts/sdlc.py && ! tr -s "[:space:]" " " < scripts/retro.py | grep -qF "(\`unlinked\`, from before the doc)" && tr -s "[:space:]" " " < docs/REFERENCE.md | grep -qF "with no line reads as serving no outcome" && echo ALLOK'
$ uv run --group dev pytest -q -n 1 tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_metrics.py tests/test_guard.py tests/test_sdlc.py -k "serves or product_doc or refused or command or guard or metrics"
```
