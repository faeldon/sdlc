# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2010d1f4-b5f9-4836-b878-a81dfd8f9e92
Task: patch

### Call 1

Command:
    grep -n "FAILED\|Error\|^E " .sdlc/work/585-triage-adopts-the-filed-issue/build/land-2.gate.md | head -40; wc -l .sdlc/work/585-triage-adopts-the-filed-issue/build/land-2.gate.md
Exit: 0
Output:
    44:    scripts/register_github.py:650: TypeError
    46:    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    80:    FAILED tests/test_register_github.py::test_triage_on_issues - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    81:    FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    82:    FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    83:    FAILED tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    84:    FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    85:    FAILED tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    86:    FAILED tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    87:    FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    88:    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    89:    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    90:    FAILED tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    91:    FAILED tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    92:    FAILED tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    93:    FAILED tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    94:    FAILED tests/test_register_github.py::test_triage_tells_an_adopted_issue_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    95:    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    96:    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
          98 .sdlc/work/585-triage-adopts-the-filed-issue/build/land-2.gate.md

### Call 2

Command:
    sed -n 1,40p .sdlc/work/585-triage-adopts-the-filed-issue/build/land-2.gate.md; grep -n "def once" -A22 scripts/register_github.py; grep -n "self.once(" scripts/register_github.py
Exit: 0
Output:
    576-        _record(self.home, key, state="done", **(found or {}))
    577-        return sends(self.home)[key], None
    578-
    579-    def holder(self, ident: str, entry: dict) -> tuple[int | None, str | None]:
    580-        """The open issue entry `ident` goes on: its own for an idea or a bug, its theme's for a
    581-        nit, opened when there is none."""
    582-        if sdlc.entry_kind(entry) == "nit":
    583-            theme = sdlc.entry_theme(entry) or NO_THEME
    584-            if self.view["nits"].get(theme):
    585-                return self.view["nits"][theme][0], None
    586-            key = f"open-nits:{theme}:{ident}"
    587-
    595:            held, why = self.once(key, call)
    613:        held, why = self.once(f"open:{ident}", call)
    650:        _, why = self.once(key, landed, call)
    684:        held, why = self.once(key, call)
    709:        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)))
    720:        _, why = self.once(key,
    735:            _, why = self.once(f"block:{number}:{by}",
    741:        _, why = self.once(f"close:{number}",

### Call 3

Command:
    sed -n 579,700p scripts/register_github.py; grep -n "587" scripts/register_github.py | head -20
Exit: 0
Output:
            held, why = self.once(key, call)
            if why:
                return why
            self.view["entries"][ident] = {
                "text": text,
                "issue": number,
                "comment": held.get("comment"),
                "created": None,
            }
            self.done.append({"id": ident, "action": "File", "issue": number,
                              "url": self._url(number) or held.get("url")})  # fmt: skip
            return self.labels(number, entry) if sdlc.entry_kind(entry) != "nit" else None

        def _url(self, number: int) -> str | None:
            return (self.view["issues"].get(number) or {}).get("url")

        def labels(self, number: int, entry: dict) -> str | None:
    45:  `plan()`'s fresh read shows it landed, which each step reads before it writes (587). A caller
    568:        the fresh read already, before it got here (587)."""

### Call 4

Command:
    sed -n 38,50p scripts/register_github.py; sed -n 700,745p scripts/register_github.py
Exit: 0
Output:
        def block(self, ident: str, entry: dict, after: dict[str, dict]) -> None:
            """A "blocked by" link for each `After:` seed whose holder is an idea's or a bug's; one
            that can't be set is named in `unlinked`, never fatal."""
            number = self.view["seeds"].get(ident)
            if number is None:
                return
            for ref in sdlc.refs_in(entry["fields"].get("After", "")):
                target = next((i for i, e in after.items() if sdlc.ref_matches(ref, e)), None)
                by = self.view["seeds"].get(target) if target else None
                if by is None:
                    continue
                _, why = self.once(f"block:{number}:{by}",
                                   lambda by=by: (None, self.tracker.block(number, by)))  # fmt: skip
                if why:
                    self.unlinked.append(f"#{number} blocked by #{by}: {why}")

        def close(self, number: int, reason: str) -> str | None:
            _, why = self.once(f"close:{number}",
                               lambda: (None, self.tracker.close_holder(number, reason)))  # fmt: skip
            return why

### Call 5

Command:
    uv run --group dev ruff check scripts/register_github.py && uv run --group dev ruff format --check scripts/register_github.py && uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_archive.py::test_sync_and_close_keep_the_filed_text tests/test_intake.py::test_intake_never_offers_an_adopted_issue
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    bringing up nodes...
    bringing up nodes...

    .................................................................        [100%]
    65 passed in 126.92s (0:02:06)

### Call 6

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: 1
    E           assert [{'number': 1... 'OPEN', ...}] == [{'number': 1... 'OPEN', ...}]
    1 failed in 3.84s

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once 2>&1 | tail -1; grep -n "landed" scripts/register_github.py | head; grep -n "landed()" docs/*.md plugins/factory/README.md | head
Exit: 0
Output:
    1 passed in 1.40s
    45:  `plan()`'s fresh read shows it landed, which each step reads before it writes (587). A caller
    529:# change's (`CHANGE_LABEL`, below) and a landed change's.
    530:NOT_ADOPTED = (*KIND_LABELS.values(), RETIRED_LABEL, "sdlc", "landed")
    567:        failed). One left `sending` runs again: a step that could find it landed has looked in
    626:        couldn't see it landed; a label with no entry yet is a `problems()` line the rerun ends."""
    642:        # A stopped run's label that landed shows in `plan()`'s fresh read, which this step reads
    797:        return None  # a rerun's: the edit landed, and the entry moved
    1064:    a stopped run's post landed. (its URL or None, why not)."""

### Call 8

Command:
    uv run --group dev ruff check scripts plugins tests
Exit: 0
Output:
    All checks passed!

### Call 9

Command:
    uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    290 files already formatted

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_archive.py tests/test_intake.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ........................................................................ [ 30%]
    ........................................................................ [ 45%]
    ........................................................................ [ 60%]
    ........................................................................ [ 75%]
    ........................................................................ [ 90%]
    ...............................................                          [100%]
    479 passed in 208.31s (0:03:28)

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py accept 585
Exit: 0
Output:
        },
        {
          "name": "contributing-names-the-tracker-calls",
          "command": "j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' \"$j\" | grep -qF -- '- `issue(number)`:' && printf '%s' \"$j\" | grep -qF 'close=None, label=True)`' && printf '%s' \"$j\" | grep -qF '`keep_from`'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "568d2257bdc0d3e8b89403d93970db22b5937185",
      "problems": [],
      "warnings": []
    }

### Call 13

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

