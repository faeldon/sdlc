I built both fixes and left them uncommitted for your review. The two new tests went red before the code and after I broke the code on purpose, and are green now.

This is a Tier 1 change whose Approach touches one code file, so there's no `plan.md`. Nothing was added to `notes.md`. The two nits it takes in are already listed on the intent's `Nits taken in:` line, so I wrote no `entries.md`.

**What changed, in `plugins/factory/scripts/factory.py`:**
- **The hook (`cmd_instruct_hook()`):** an instruction with a name now prints as `- <id><rank>: <name>`, with each line of its words indented two spaces beneath. One with no name prints as before. The docstring says so. The hook still writes nothing, opens no lock, always exits 0, and prints nothing in an agent's session.
- **`tell`'s clash check (`cmd_tell()`):** it now matches the next id only at the start of a line, ticked or not, and ignores the id inside a line's text: `re.search(rf"^\s*(?:- \[[ x]\] )?{ident_r} \(", was, re.M)`.
  - This is a little wider than the Approach's pattern, which requires the checkbox. With that pattern, the existing clash case in `test_tell_refuses_outside_build` (`  R2 (person, direction): Two.`) would stop refusing. `tell` would then write a second R2, because `R_LINE_RE` doesn't read that line.
  - It still fits the Outcome's wording: a line that starts with the id refuses. It's a default below.

**Tests added:**
- `tests/test_supervisor.py::test_the_hook_leads_a_named_line_with_its_name` checks that a named, ranked instruction leads with its name and has its words indented beneath. It also checks that an unnamed one prints its words as before and comes after the ranked one.
- `tests/test_factory_decisions.py::test_tell_clashes_only_on_an_id_at_a_lines_start` checks that `R2 (` inside a direction's text or a `CLARIFIED FROM:` line no longer blocks `tell`, which writes R2. It also checks that an indented `- [x] R1 (` or `- [ ] R1 (` line still refuses and leaves `decisions.md` unchanged.

**Red before the code:** the hook test failed because the name-led line was missing. The `tell` test failed with "R2 is in decisions.md already".

**Proving each test can fail:**
- **Hook:** I changed `if line.get("name")` to `if False and …`. The hook test failed its assertion, since the output had no `- S2 #1: Build the newer milestones` line. That first run failed inside `list.index` rather than on an assertion, so I added a membership assert to the test and ran the check again.
- **Clash, in-text half:** I put back the old `\b{ident_r} \(` search. The `tell` test failed on `code == 0` with the old refusal.
- **Clash, refusal half:** I dropped the `\s*` from the pattern. The `tell` test failed on `code == 1`, because `tell` wrote R1 over the indented clash.

I restored the code with Edit after each break and reran the tests, which passed.

**Test runs:** `tests/test_supervisor.py` and `tests/test_factory_decisions.py` in full, 253 passed. The `-k tell` tests in `tests/test_factory_edits.py` and `tests/test_factory_agent.py`, 4 passed. Ruff check and format are clean on the three files. I didn't run the full suite; the gate does that.

**Docs:** `docs/REFERENCE.md`, `plugins/factory/README.md`, `plugins/factory/prompts/orienting.md` and `docs/FEATURES.md` say only that the hook prints "the open lines/instructions", never their format, so they still hold.

- DECISION: [default] The intent's open question: should the hook also print a clarified line's own words and its how-to-check words, as `status` does? Going ahead with the name and its words only, as the Approach says.
  - OPTION: name and words only — the hook stays short after a context summary; the clarified-from and how-to-check words show only in `status`
  - OPTION: as `status`, with clarified-from and how-to-check — the same text in both places; more of the session's context taken
  - WHY: the Approach names only the name and words, and the problem it fixes is the context the hook takes up
- DECISION: [default] Should the clash check also catch a line that starts with the id but has no checkbox (`  R2 (…`)? Going ahead with yes: `^\s*(?:- \[[ x]\] )?R<n> \(`.
  - OPTION: checkbox optional — `test_tell_refuses_outside_build` still passes; `tell` never writes a second R<n> beside a line it can't read
  - OPTION: the Approach's exact pattern, checkbox required — narrower; that existing test's clash case would pass and `tell` would write a duplicate id
  - WHY: the Outcome says a line that starts with the id still refuses, and the check exists for lines `tell` doesn't read

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_supervisor.py tests/test_factory_decisions.py -n 4
$ uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_agent.py -k tell -n 4
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_supervisor.py tests/test_factory_decisions.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_supervisor.py tests/test_factory_decisions.py
```
