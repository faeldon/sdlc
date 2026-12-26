# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3d5ed039-2a4e-4ab7-8965-84ba3f212cd7
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/conftest.py tests/test_archive.py
Exit: 0
Output:
    tests/conftest.py
    tests/test_archive.py
    tests/conftest.py:597:<<<<<<< HEAD
    tests/conftest.py:605:=======
    tests/conftest.py:608:>>>>>>> 88cfa7e8 (Retro reads the issue register's history)
    tests/test_archive.py:3563:<<<<<<< HEAD
    tests/test_archive.py:3589:=======
    tests/test_archive.py:3701:>>>>>>> 88cfa7e8 (Retro reads the issue register's history)

### Call 2

Command:
    grep -c '^<<<<<<<\|^>>>>>>>' tests/conftest.py tests/test_archive.py; uv run --group dev pytest -q tests/test_archive.py -k "keep_the_filed_text or register_history or drop_line or member_s_comment" 2>&1 | tail -5
Exit: 0
Output:
    tests/conftest.py:0
    tests/test_archive.py:0

    scripts/register_github.py:658: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeE...
    1 failed, 3 passed, 201 deselected in 3.82s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "keep_the_filed_text" 2>&1 | grep -B30 TypeError | head -60
Exit: 0
Output:
                if found is None:
                    return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
                if not adoptable(found):
                    return None, None
            else:
                found = None
            labels = labels_of(entry)

            def landed():
                have = (self.view["issues"].get(first) or {}).get("labels") or []
                return {"number": first} if KIND_LABELS[sdlc.entry_kind(entry)] in have else None

            def call():
                return {"number": first}, self.tracker.edit_holder(first, add=labels)

    >       _, why = self.once(key, landed, call)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: _Run.once() takes 3 positional arguments but 4 were given

    scripts/register_github.py:658: TypeError

### Call 4

Command:
    grep -n "def once\|\.once(" scripts/register_github.py | head -20; git log --oneline -3 -- scripts/register_github.py
Exit: 0
Output:
    573:    def once(self, key: str, call) -> tuple[dict, str | None]:
    603:            held, why = self.once(key, call)
    621:        held, why = self.once(f"open:{ident}", call)
    658:        _, why = self.once(key, landed, call)
    692:        held, why = self.once(key, call)
    717:        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)))
    728:        _, why = self.once(key,
    743:            _, why = self.once(f"block:{number}:{by}",
    749:        _, why = self.once(f"close:{number}",
    819:        _, why = run.once(f"move:{ident}:{new}",
    860:        _, why = run.once(
    888:        _, why = run.once(
    915:        _, why = run.once(
    60719a67 Triage on the issue register adopts the filed issue, never copies it
    bb2d2c77 Pin three behaviours no test proves
    5b4e7227 A register on GitHub issues, for repos on the GitHub tracker

