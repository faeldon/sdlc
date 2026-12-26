# Evidence: build/land-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 54d7ba89-c46c-4137-9c5e-47b70f2b89b2
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/conftest.py tests/test_archive.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    git status --short | head -20; git diff --name-only --diff-filter=U; grep -c '<<<<<<<\|>>>>>>>' tests/conftest.py tests/test_archive.py
Exit: 0
Output:
    A  .sdlc/work/590-retro-reads-the-issue-register/build/land-2.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/land-accept.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.amended
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.ask.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.behaviour.evidence.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.done.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.evidence.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.gate.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.snapshot
    A  .sdlc/work/590-retro-reads-the-issue-register/build/round-1.behaviour.evidence.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/round-1.evidence.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/round-1.files
    A  .sdlc/work/590-retro-reads-the-issue-register/build/round-1.gate.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    A  .sdlc/work/590-retro-reads-the-issue-register/build/round-1.panel.md
    tests/conftest.py
    tests/test_archive.py
    tests/conftest.py:0
    tests/test_archive.py:0

### Call 3

Command:
    git status --short | grep -v '^A  .sdlc/work'; git diff tests/conftest.py | head -80; git diff tests/test_archive.py | head -80
Exit: 0
Output:
    +     _commented(gh, 8, (4, "newer", "2026-12-04T00:00:00Z", "2026-12-04T00:00:00Z"))
    +     monkeypatch.setenv("FAKE_GH_PAGE", "2")
    +     found, why = _github(root).register_history("2026-12-01T00:00:00Z")
    +     assert why is None
    +     assert [(c["issue"], c["id"], c["body"]) for c in found] == [
    +         (7, 2, "edited"), (7, 3, "new"), (8, 4, "newer"),
    +     ]  # fmt: skip
    +     assert found[0] == {
    +         "issue": 7, "id": 2, "author": "pat", "association": "MEMBER", "body": "edited",
    +         "created": "2026-11-01T00:00:00Z", "updated": "2026-12-02T00:00:00Z",
    +     }  # fmt: skip
    +     asked = [c for c in gh()["calls"] if c[:1] == ["api"]]
    +     assert len(asked) == 1 and "--paginate" in asked[0]
    +     assert any("since=2026-12-01T00:00:00Z" in a for a in asked[0])
    +     monkeypatch.setenv("FAKE_GH_FAIL", "comments")
    +     assert _github(root).register_history(None) == (None, "boom")
    +
    +
    + def _rendered(root: Path, name: str) -> str:
    +     """The issue body `render_issue()` gives the change `name`, in its worktree."""

### Call 4

Command:
    uv run --quiet --group dev pytest -q -n 2 tests/test_archive.py tests/test_register_github.py tests/test_retro.py 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it
    FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once
    FAILED tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed
    FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - ...
    FAILED tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title
    FAILED tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back
    FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue
    16 failed, 705 passed in 176.42s (0:02:56)

### Call 5

Command:
    uv run --quiet --group dev pytest -q -x tests/test_register_github.py::test_a_change_takes_an_adopted_issue 2>&1 | tail -30
Exit: 0
Output:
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
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 0.53s

### Call 6

Command:
    grep -n "def once" -A12 scripts/register_github.py; grep -n "self.once(" scripts/register_github.py; git diff HEAD --stat -- scripts/register_github.py
Exit: 0
Output:
    576-        the fresh read already, before it got here (587)."""
    577-        held = sends(self.home).get(key) or {}
    578-        if held.get("state") == "done":
    579-            return held, None
    580-        _record(self.home, key, state="sending")
    581-        found, why = call()
    582-        if why:
    583-            return held, why
    584-        _record(self.home, key, state="done", **(found or {}))
    585-        return sends(self.home)[key], None
    603:            held, why = self.once(key, call)
    621:        held, why = self.once(f"open:{ident}", call)
    658:        _, why = self.once(key, landed, call)
    692:        held, why = self.once(key, call)
    717:        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)))
    728:        _, why = self.once(key,
    743:            _, why = self.once(f"block:{number}:{by}",
    749:        _, why = self.once(f"close:{number}",
     scripts/register_github.py | 110 +++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 110 insertions(+)

### Call 7

Command:
    git show 7b17b449056da605d142b1b986fe2903923e2227:scripts/register_github.py | grep -n "def once" -A14; git log --oneline -3 HEAD -- scripts/register_github.py
Exit: 0
Output:
    564:    def once(self, key: str, landed, call) -> tuple[dict, str | None]:
    565-        """Run `call` unless the record says it is `done`, or it was left `sending` and `landed()`
    566-        finds it on GitHub: (what the record holds of it, why it failed)."""
    567-        held = sends(self.home).get(key) or {}
    568-        if held.get("state") == "done":
    569-            return held, None
    570-        if held.get("state") == "sending" and (found := landed()):
    571-            _record(self.home, key, state="done", **found)
    572-            return sends(self.home)[key], None
    573-        _record(self.home, key, state="sending")
    574-        found, why = call()
    575-        if why:
    576-            return held, why
    577-        _record(self.home, key, state="done", **(found or {}))
    578-        return sends(self.home)[key], None
    4f6938a6 Triage on the issue register adopts the filed issue, never copies it
    bb2d2c77 Pin three behaviours no test proves
    5b4e7227 A register on GitHub issues, for repos on the GitHub tracker

### Call 8

Command:
    uv run --quiet --group dev pytest -q -n 2 tests/test_archive.py tests/test_register_github.py tests/test_retro.py 2>&1 | grep FAILED | grep -v "test_register_github.py"; echo; git diff --cached -U0 scripts/register_github.py | grep -n "def once" 
Exit: 0
Output:
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeE...

