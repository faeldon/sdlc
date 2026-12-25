I've fixed the citation: the note check is now quoted in full instead of shortened, and I ran it again (exit 0). Nothing in the tree has changed since the full gate passed.

**What changed** (all in `plugins/factory/scripts/evidence.py`):
- `_wrong()` now takes `(text, run)`, and `_judged()` calls it that way. The unused `role` parameter is gone; `_judged()` keeps its own `role`, which it still reads. The docstring no longer says "`role`'s reply". Nothing else in what it returns changed.
- `EVIDENCE_NOTE`'s middle sentence now reads: "A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran." The opening sentence and "Never edited: `land` refuses a record it didn't write." are unchanged.

**How it's proved.** Both changes are ones only a deliberate revert could undo, so each is a check in `.sdlc/work/578-evidence-note-and-unused-role/checks.md` rather than a suite test. Both checks failed (exit 1) before the edit and pass after it:
- **Signature check:** greps for the new `_wrong` signature and its call, and fails if `_wrong(...role` comes back.
- **Note check:** reads the `EVIDENCE_NOTE` constant with Python's `ast` module, so rewrapping the string can't break it. It checks that the new sentence is there and that the note still ends with the "Never edited" sentence.

Neither needed a broken run, since their checks prove them.

**What I ran:** `tests/test_evidence.py`, `tests/test_evidence_record.py` and `tests/test_modules.py` (323 passed, no test edited). No test pinned the note's wording, so none needed changing. Lint and format on the file are clean.

**Things to know:**
- I wrote no `plan.md`: this is Tier 1 and touches one file.
- The old fixture records in `tests/fixtures/evidence-*-behaviour.evidence.md` keep the old header. That's on purpose: records already written keep theirs.
- No doc restates the note's words, and the only other `EVIDENCE_NOTE` mention, in `tests/test_modules.py`'s list of names, is unaffected since the name is kept.
- Nothing left in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evidence.py
$ python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit(0 if "A builder\x27s or a resolver\x27s reply cites commands in its `## Evidence`, and the script checks each against this record\x27s last run of it; a behaviour reviewer\x27s record is judged alone, by what it ran." in n and n.endswith("Never edited: `land` refuses a record it didn\x27t write.") else 1)'
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_evidence.py tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 578
```
