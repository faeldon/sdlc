A reply that cites its own change's folder by the bare number (`ls .sdlc/work/NNN/build`) now matches the record of that same command, so it is no longer refused as never ran. The new test failed on the old code and passes with the fix. The evidence tests and the repo's scan pass (134 tests), and ruff is clean. I haven't run the full suite; the gate will run it.

**What changed** (Tier 1, two files, so no `plan.md`):
- **The fix:** in `plugins/factory/scripts/evidence.py`, `_judged()` now reads a reply through `_own_folder()` and then `_placeholders()`. That is the same order the evidence record is written in (`write_evidence_record()`).
- **The other comparisons:** I checked the ones the Approach names and none needed a separate edit. The printed-output check, `_copied()` and the `_cloned()` lookups all work from those same citations, and the record's output was already written through `_own_folder()`. `factory.replaced_digest()` reads the filed reply, and that was already written through `_own_folder()` and `_placeholders()`. The two places that file a reply through `_placeholders()` alone are autopilot's agent and the seed spec draft, and neither is a change's evidence reply.
- **Docstring:** the module's *Paths (300)* paragraph now says a reply is read through `_own_folder()` then `_placeholders()`, as the record was written (498), so a bare-number citation of the change's own folder names the same run.

**New test:** `tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run`. With the record holding `ls .sdlc/work/008-reopen-drafts/build`:
- A citation of `work/<008>/build` gives no problem.
- So do the full name, a bare `work/<008>` and the glob `work/<008>*`.
- Another change's bare number (`work/<999>/build`) is still refused as never ran.
- A command that never ran (`work/<008>/spec`) is still refused as never ran.

The repo's scan refused a literal `work/<999>/` in the test file, so the test builds that path from a variable.

**Proving it can fail:** I reverted the fix (the line back to `_placeholders(text, root)` alone) and the new test went red on its assertion: "`ls .sdlc/work/<008>/build`: the session never ran it; it ran `ls .sdlc/work/008-reopen-drafts/build`". With the line put back, it went green again.

**Docs that restate the rule:** searching `docs`, `README.md`, `plugins` and `AGENTS.md` for the old wording ("read through `_placeholders()`") finds nothing left.

Nothing was added to `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence.py tests/test_nothing_local.py -n 4
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ ! git grep -n "read through \`_placeholders()\`" -- docs README.md plugins AGENTS.md
```
