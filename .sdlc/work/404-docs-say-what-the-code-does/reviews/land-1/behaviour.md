VERDICT: PASS

I made the end-to-end comparison by reading the diff against the intent's Outcome. The change is docs, one template note, one agent brief and the guard's wording, so there is no command path beyond the guard's tests. I didn't run the gate. Its record is `build/round-N.gate.md`, which I didn't open.

## Notes
- **REFERENCE.md:** each `check` that means the audit now reads `vet`. A grep of the file for `` `check` `` leaves only mentions of the host's `[commands] check`, `factory.py check` and the step names.
- **Guard wording:** the deny reason in `scripts/guard.py` keeps its earlier text and adds the reword advice for a mention. The new `tests/test_guard.py` assertion pins it. `tests/test_guard.py` and `tests/test_defaults.py` passed, 243 tests.
- **Builder brief:** `plugins/factory/agents/builder.md` carries a copy of the checks template. The diff shows it edited to match the template.
- **Formatting:** the spec-writer bullet's rewrapped first line is slightly uneven. That is cosmetic, so it's no finding.
- **`checks.md`, read but not run**, one expectation per section:
  - **REFERENCE.md names the audit `vet`:** I expect it to pass. No `` `check` reports ``, `never a `check` problem` or `` ^`check`), that print `` text is left, and the `vet` problem phrase is present.
  - **README signals:** I expect it to pass. The README now reads "a person's step, a change at least `[land] behind` commits behind the base branch" after "as it stands", once whitespace is collapsed.
  - **README config block:** I expect it to pass. The first toml fence is at line 918, `mode` is at line 921 and `[light]` is at line 929, so `mode` sits above `[light]`.
  - **Checks template:** I expect it to pass. The phrase "already passed only as stacked in its train" is in the note, and `tr` collapses the `>` and the line breaks.
  - **Spec-writer:** I expect it to pass. The bullet now says "naming the test or check that would fail without it".
  - **Guard bullet:** I expect it to pass. REFERENCE.md says "reword it so the step's name isn't in command position" across a line break, which `tr` collapses.
- **Shell retries:** two of my shell calls were refused with exit 75, because the machine's slots stayed short. I re-ran both, and they ran.

## Evidence
$ uv run --group dev pytest tests/test_guard.py tests/test_defaults.py -q -n 1
$ grep -n '`check`' docs/REFERENCE.md | head -30
$ grep -n '^```toml' plugins/factory/README.md | head -3; grep -n '^\[light\]\|^mode = "auto"' plugins/factory/README.md
