- KEPT: test: C1: scripts/sdlc.py:7357 (tests/test_register_edits.py:303): a malformed `Update` or `Set` line, or a fence before the first entry, is refused with a message naming only `Retire` lines and entries. Name every accepted form and test those shapes
- KEPT: test: C2: tests/test_register_edits.py:275: two `Update <id>` lines for one id are refused only by scripts/sdlc.py:7398, which no test reaches. Add that case, assert each refusal's mend, and give a mend to the messages that have none
- DROPPED: test: C3: tests/test_register_edits.py:314: add round-trip cases copied from the register's history — it shows no defect and no requirement without a test; fenced blocks, multi-line prose and bug key lines are already covered, and the test reviewer's probe found all 153 recent entries pass the read-back check
- KEPT: docs: C4: docs/REFERENCE.md:779: says the template starts the register when the first entry is filed, but close files with `landing=True` and skips it (scripts/register_file.py:85)
- KEPT: docs: C5: docs/REFERENCE.md:1244: still says `/sdlc:idea --themes` commits from the main checkout, a restriction this diff removes
- KEPT: docs: C6: AGENTS.md:280: says the register is read and changed through one interface, but the factory reads the file itself and `drop_entries()` in `train.py` writes it
- KEPT: docs: C7: docs/CONTRIBUTING.md:387: calls `register_file.py` the one code that reads or writes the file, which is false given the factory's scripts
- KEPT: docs: C8: docs/REFERENCE.md:1089: "the code reaches the inbox through one interface" overstates it in the same way; only `sdlc.py` does

## Notes

- **What I ran:** `git status`, `git diff`, `grep`, `sed` and file reads. The first two shell commands exited 75 (no machine slot), and later ones ran. I ran no tests and no gate. C1 and C2 are settled by reading the code.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` (`./check.sh --round`). I saw no test count in the part I read.
- **C2:** `update` is a dict, so the "named by two operations" count can't catch a repeated `Update` line. Only line 7398 does. That gap is why the change is kept; the mend assertions are a small addition alongside it.
- **C6 to C8:** the module docstring of `scripts/register_file.py` (lines 1–2) also says it is "the one code that reads or writes that file". The builder should correct it with C7. The AGENTS.md edit must also stay within the *Architecture* section's 400-line cap.
