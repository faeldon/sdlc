# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e1f6a63e-dbf8-40fa-940e-4239c8ce9f2b
Task: build

### Call 1

Command:
    ls -la .sdlc/work/558-register-on-github-issues/ && cat .sdlc/work/558-register-on-github-issues/*.md && git log --oneline -5 && git status
Exit: 0
Output:
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## Sensitive path

    R2: this repo's `[review] sensitive` names the new backend, a list line only a revert takes out.

    ```sh
    grep -qF '"scripts/register_github.py",' .sdlc/config.toml
    ```

    ## Issues-mode questions

    R20: each filing skill's WAIT asks in the issues register's words, read from `register.backend`;
    only an edit of the prose could take the wording out.

    ```sh
    ...
    </persisted-output>

### Call 2

Command:
    git log --oneline -5 && git status --short | head -50 && ls -la .sdlc/work/558-register-on-github-issues/runs && cat .sdlc/work/558-register-on-github-issues/intent.md
Exit: 0
Output:
    - A rerun of any step that writes issues files, edits or closes nothing twice.
    - Nothing names a host project; issue text the plugin writes names no agent.
    - A seed's id and a change's number stay two spaces, or the change says plainly what replaces that.

    ## Open questions

    - ~~Is a seed's id its issue number (`#123`), or does it keep the `YYYY-MM-DD-N` id, held on the
      issue as a label or a body line, so every existing reference keeps working?~~ Resolved: it keeps
      its dated id, held in its comment's marker; the seed and its change share the issue number (spec R9, R12).
    - ~~Which reads must work offline from the cache alone, and which refuse until GitHub answers?~~
      Resolved: readers that only show serve the cache and say its age; every write and its plan refuse
      until GitHub answers (spec R10).
    - ~~How is a seed's `After:` held when GitHub's "blocked by" can't be read or set (a plan without
      issue dependencies): a body line too, or the link alone?~~ Resolved: by the entry's own line,
      always; the link is a mirror, skipped and named when it can't be set (spec R5).
    - ~~Does close file a change's held entries as issues before its `Close` commit or after, given the
      commit can no longer hold them?~~ Resolved: after the merge and before the commit locally, and in
      the finish step after `verify` through a pull request (spec R11).
    - ~~Where does the key live, and is it a new `[register]` section or a value of `work.register`?~~
      Resolved: a new `[register] backend` key (spec R1).

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues/.sdlc/work/558-register-on-github-issues && cat plan.md notes.md runs/step.md runs/owed.md runs/held.md runs/builder.sessions runs/session-start.jsonl; ls build reviews 2>&1
Exit: 1
Output:
    NEXT: build
    ROUND: 1
    OWED: supervisor
    BY: check
    AT: 2026-12-25T12:32:26Z
    HELD: 553
    SINCE: 2026-12-24T14:25:32Z
    APPROVES: spec
    RUN: bff1751328187dfed4b0d0ac9b1a365fa9c5ddbba610e8796ed2ab760f530a30
    SEEN: 554
    RELEASED: 2026-12-25T06:51:32Z
    92310f4e-1c83-4753-b903-4442b330df33
    75c8fd45-0cd2-4e64-a071-714972dfbb0a
    e1f6a63e-dbf8-40fa-940e-4239c8ce9f2b
    {"session": "82134399-e97b-4bf8-985e-684bff6711c4", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "92310f4e-1c83-4753-b903-4442b330df33", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "75c8fd45-0cd2-4e64-a071-714972dfbb0a", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "e1f6a63e-dbf8-40fa-940e-4239c8ce9f2b", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
    ls: build: No such file or directory
    ls: reviews: No such file or directory

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues/.sdlc/work/558-register-on-github-issues && date -u && tail -3 runs/machine-use.jsonl && tail -3 runs/machine-waits.jsonl && sed -n '/^- `.s/,$p' plan.md
Exit: 0
Output:
    - R14: `test_notes_go_with_the_entry`, `test_nothing_else_names_the_notes`.
    - R15: `test_triage_on_issues`.
    - R16: `test_intake_skips_seed_issues`.
    - R17: `test_retro_commit_on_issues`.
    - R18: tests in `tests/test_factory_seed.py` and `tests/test_autopilot.py`.
    - R19: `test_a_leftover_file_is_named`.
    - R20: `tests/test_skills.py`'s config reads; checks.md *Issues-mode questions*.
    - R21: `test_issue_text_names_no_agent`.
    - R22: checks.md *The docs name the issues register*.
    - R23: `test_a_stopped_proposal_names_its_leftover`.
    - R24: checks.md *Retag wording gone*. R25: checks.md *Close deletes each nit*.

    ## Rollback

    `git revert` undoes the code. It doesn't undo what a repo with `[register] backend = "issues"`
    wrote on GitHub: the seed issues, their comments and labels, and the closures. Those stay as
    issues people can read. To go back to the file, unset the key on the base branch and move the open
    entries into `.sdlc/work/inbox.md` by hand (`sdlc.py entries` prints them while the key is still
    set). `sdlc-register.json` and `sdlc-register-sends.json` in the git common dir are state and can
    be deleted.

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues && grep -n "owed.md\|OWED" plugins/factory/scripts/*.py | head -30; ls -la .sdlc/work/558-register-on-github-issues/runs/; ls <path-to-clone>/.git/ | head -50
Exit: 0
Output:
    sdlc-factory-command-log-02f4e379737748cab7e21fff38ee562f.txt
    sdlc-factory-command-log-0858ffc2b50e4103936f775035ecaaf6.txt
    sdlc-factory-command-log-21dac46e3899492e8ea3404fcf632723.txt
    sdlc-factory-command-log-c87b92ef0f2f4d61a45904d3130c2984.txt
    sdlc-factory-command-log-ddb970e75cf04a44b3b746fa61217938.txt
    sdlc-factory-command-log-f00a0cb4830041c1bc37e3fc7dbcbd1f.txt
    sdlc-factory-command-log-f9469d64f2c3431382e6cb405e8dcd7b.txt
    sdlc-factory-command-run-02f4e379737748cab7e21fff38ee562f.sh
    sdlc-factory-command-run-0858ffc2b50e4103936f775035ecaaf6.sh
    sdlc-factory-command-run-21dac46e3899492e8ea3404fcf632723.sh
    sdlc-factory-command-run-64fdc01a080a4a6a9a2493dba48fe3c1.sh
    sdlc-factory-command-run-c87b92ef0f2f4d61a45904d3130c2984.sh
    sdlc-factory-command-run-ddb970e75cf04a44b3b746fa61217938.sh
    sdlc-factory-command-run-f00a0cb4830041c1bc37e3fc7dbcbd1f.sh
    sdlc-factory-command-run-f9469d64f2c3431382e6cb405e8dcd7b.sh
    sdlc-factory-command-timeout-02f4e379737748cab7e21fff38ee562f.sh
    sdlc-factory-command-timeout-0858ffc2b50e4103936f775035ecaaf6.sh
    sdlc-factory-command-timeout-21dac46e3899492e8ea3404fcf632723.sh
    sdlc-factory-command-timeout-64fdc01a080a4a6a9a2493dba48fe3c1.sh
    sdlc-factory-command-timeout-c87b92ef0f2f4d61a45904d3130c2984.sh

### Call 6

Command:
    git diff --stat | tail -3 && wc -l scripts/register_github.py tests/test_register_github.py && grep -n "^def test_" tests/test_register_github.py | wc -l && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
     tests/test_train.py                  |   7 +-
     tests/test_windows.py                |   3 +-
     31 files changed, 1198 insertions(+), 183 deletions(-)
         963 scripts/register_github.py
         934 tests/test_register_github.py
        1897 total
          26
    SDLC_CPUS=1

### Call 7

Command:
    grep -n "^def test_" tests/test_register_github.py && grep -n "^## R\|^\*\*R[0-9]" .sdlc/work/558-register-on-github-issues/spec.md | head -40
Exit: 0
Output:
    310:def test_a_refusal_writes_nothing_on_github(tmp_path, gh, capsys) -> None:
    322:def test_an_edit_on_issues_keeps_its_place(tmp_path, gh, capsys) -> None:
    347:def test_a_retag_across_the_nit_line_moves_the_entry(tmp_path, gh, capsys) -> None:
    374:def test_retiring_on_issues(tmp_path, gh, capsys) -> None:
    396:def test_a_claimed_nit_is_still_refused_on_issues(tmp_path, gh, capsys) -> None:
    413:def test_a_stopped_filing_reruns_once(tmp_path, gh, capsys, monkeypatch) -> None:
    442:def test_a_stopped_retirement_reruns_once(tmp_path, gh, capsys, monkeypatch) -> None:
    471:def test_ids_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:
    492:def test_a_teammates_id_at_the_same_moment_renames_mine(tmp_path, gh, capsys, monkeypatch) -> None:
    529:def test_register_cache(tmp_path, gh, capsys, monkeypatch) -> None:
    557:def test_a_leftover_file_is_named(tmp_path, gh, capsys, monkeypatch) -> None:
    653:def test_close_files_on_issues_once(tmp_path, gh, capsys, monkeypatch, land) -> None:
    688:def test_a_seed_issue_becomes_the_change_issue(tmp_path, gh, capsys) -> None:
    720:def test_the_file_register_takes_a_seed_as_any_change(tmp_path, gh, capsys) -> None:
    729:def test_a_dropped_change_leaves_its_seed_open(tmp_path, gh, capsys, monkeypatch) -> None:
    782:def test_notes_go_with_the_entry(tmp_path, gh, capsys, backend) -> None:
    830:def test_triage_on_issues(tmp_path, gh, capsys) -> None:
    880:def test_retro_commit_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:
    920:def test_issue_text_names_no_agent() -> None:
    16:## Requirements

### Call 8

Command:
    sed -n '1,200p' .sdlc/work/558-register-on-github-issues/spec.md
Exit: 0
Output:
      - a fallback to the file when GitHub can't answer;
      - core calling `gh`;
      - a commit of the register with issues on;
      - moving an existing register, triage labels or grilling, or retro reading issue history (2026-12-24-21, -19, -20).

    ## Contracts touched

    - **One register, behind `register_of()`** (*The register*). Kept: the second backend sits behind the same four calls. **This changes the policy:** the register rule says `inbox-commit` "is the only code that commits the register alone, alw
    - **Close's `Close` commit files and retires the register entries in the same commit** (*Closing*). **This changes the policy:** with issues on, they are GitHub writes, made under the same `_main_lock()` and kept from running twice by R8's
    - **Writes made without a WAIT** (*Updates*). **This changes the policy:** `REGISTER_CACHE` is a fifth state write, beside the four caches. It is made by the same read-only readers, lives in the git common dir and dirties no checkout. `REGI
    - **Core never calls `gh`; a tracker never reads `.sdlc/`** (*Trackers*). Kept: the rendering, markers, record and cache are core's (`register_github.py`), and the tracker takes dicts.
    - **`recorded_issues()` is the one reader, one record per issue, the record before the issue is told** (*Intake*). Kept: triage files the seed before marking its intake issue, and verdicts are read by `_verdicts()` alone (R15). Seed holders
    - **Ids from `next_entry_ids()`, never a change number** (*The register*). Kept: seeds keep their dated ids, and a shared issue number is the change's, never the seed's id.
    - **Numbering never falls back** (*Numbering*). Kept: `new --seed` only takes a number GitHub already gave, and refuses rather than claiming locally.
    - **Output checks** (`artifact_gaps()`, `entry_problems()`, `GAP_STEPS`). Kept: they run before the first GitHub write.
    - **Every skill reads `config` and names its keys in `READS_CONFIG`; one WAIT each.** Kept: `register.backend` is added for `idea`, `bug` and `triage`. What their yes approves changes from a commit to issue writes, which is a Tier 2 matter
    - **Nothing public names the agent.** Kept (R21).
    - **The scripts run on Windows.** Every new `subprocess.run` names `encoding="utf-8"`, every write passes `newline="\n"`, and the new module imports no platform-only module at the top.
    - **The board writes nothing.** Kept: it reads the cache only (R10).
    - **Design notes are never in the register** (`test_nothing_else_names_the_notes`). Kept: notes are a comment of their own, never in `read()`'s text.

### Call 9

Command:
    time uv run --group dev pytest -q -p no:xdist tests/test_register_github.py 2>&1 | tail -5
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 66.64s (0:01:06)
    uv run --group dev pytest -q -p no:xdist tests/test_register_github.py 2>&1  37.21s user 23.69s system 91% cpu 1:06.78 total
    tail -5  0.00s user 0.00s system 0% cpu 1:06.78 total

### Call 10

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py accept 558 2>&1 | tail -20
Exit: 0
Output:
        },
        {
          "name": "Close deletes each nit",
          "command": "tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"line, and close takes each out of the register in the change's \\`Close\\` commit\" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'line, and ship deletes e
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
      "base": "10420a6b5a9110b5983a8915b659d5bf8d0af20a",
      "problems": [],
      "warnings": []
    }

### Call 11

Command:
    grep -n "def register_of\|def register_backend\|def register_conflict\|in #{\|leftover\|def _verdicts" scripts/sdlc.py | head -30; grep -n "SEED_LABELS\|def intake" scripts/trackers/github.py | head; grep -n "def _step_register\|\"register\"\|in place of" scripts/closing.py | head; grep -n "def register_text\|def register_on_issues" plugins/factory/scripts/factory.py plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    10748:        "release through a pull request, or the branch a closed one left (`leftover`)",
    11217:def register_backend(root: Path) -> tuple[str, str | None]:
    11223:def register_of(root: Path):
    11234:def leftover_register(root: Path) -> str | None:
    12949:def _verdicts(home: Path, trunk: str | None) -> dict[int, dict]:
    41:SEED_LABELS = ("sdlc:idea", "sdlc:bug", "sdlc:nit", "sdlc:retired")
    783:    def intake(self, limit: int = 200) -> tuple[list[dict] | None, bool, str | None]:
    795:            if names & {ARCHIVE_LABEL, LANDED, TRIAGED, *SEED_LABELS}:
    1013:def _step_register(c: _Close) -> str | None:
    1025:    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    1241:    """What close's steps share, in place of the locals one long function held: the change and
    1485:        report["register"] = {k: planned[k] for k in ("file", "retire", "gone")}
    1488:            report["register"]["on"] = "issues"
    2584:    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    2677:    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    2903:    commit under `sdlc.PROPOSED_REF`, then `entry` in `sdlc.PROPOSALS`, in place of any there, under
    3310:        [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
    4320:        asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
    plugins/factory/scripts/factory.py:11826:def register_on_issues(root: Path) -> bool:
    plugins/factory/scripts/factory.py:11839:def register_text(root: Path) -> str:

### Call 12

Command:
    sed -n 11200,11260p scripts/sdlc.py; sed -n 1005,1040p scripts/closing.py; sed -n 11820,11860p plugins/factory/scripts/factory.py; sed -n 785,800p scripts/trackers/github.py
Exit: 0
Output:
    # review.
    REPORT_KINDS = ("eval", "review")
    SCORE_RE = re.compile(r"^- ([a-z]+): (\d+) of (\d+) caught")

            `limit` were left out, None), or (None, False, why). One waiting on its author for detail
            comes back once the author has replied, flagged `replied`."""
            items, err = self._issues(fields=self.INTAKE_FIELDS, limit=limit + 1)
            if items is None:
                return None, False, err
            more = len(items) > limit
            out = []
            for i in items[:limit]:
                names = self._names(i)
                # A seed's holder is the register's, never intake (558).
                if names & {ARCHIVE_LABEL, LANDED, TRIAGED, *SEED_LABELS}:
                    continue
                waiting = NEEDS_INFO in names
                if waiting and not self._replied(i):
                    continue
                out.append(

### Call 13

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_an_unset_backend_is_the_file" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/558-register-on-github-issues/scripts/register_github.py'> is <module 'sdlc_register_file' from '<home>/
    E        +  where <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/558-register-on-github-issues/scripts/register_github.py'> = <function register_of at 0x10986c4a0>(PosixPath('/private/var/fold
    E        +    where <function register_of at 0x10986c4a0> = sdlc.register_of
    E        +  and   <module 'sdlc_register_file' from '<path-to-clone>/.claude/worktrees/558-register-on-github-issues/scripts/register_file.py'> = sdlc.register_file
    E       AssertionError: assert <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/558-register-on-github-issues/scripts/register_github.py'> is <module 'sdlc_register_file' from '<home>/
    E        +  where <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/558-register-on-github-issues/scripts/register_github.py'> = <function register_of at 0x10986c4a0>(PosixPath('/private/var/fold
    E        +    where <function register_of at 0x10986c4a0> = sdlc.register_of
    E        +  and   <module 'sdlc_register_file' from '<path-to-clone>/.claude/worktrees/558-register-on-github-issues/scripts/register_file.py'> = sdlc.register_file

### Call 14

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_issues_without_the_github_tracker_reads_nothing" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    1 passed in 1.72s

### Call 15

Command:
    sed -n 1,195p tests/test_register_github.py; grep -n "class _Unreadable" -A25 scripts/sdlc.py; grep -n "backend_problem" scripts/*.py
Exit: 0
Output:
    11182-        raise OSError(self.why)
    11183-
    11184-    def write(self, home: Path, plan: dict):
    11185-        return None, self.why
    11186-
    11187-    def files(self, plan: dict) -> dict[str, str]:
    11188-        return {}
    11189-
    11190-
    11191-def base_config(root: Path) -> dict:
    11192-    """The settings the base branch's commit holds (`_config_at()`), over the defaults; the
    11193-    defaults with no base branch, or a config there that won't parse. What decides where the
    11194-    register is, so a change can't switch its own.
    11195-
    11196-    Read once a process (`_BASE_CONFIGS`): the many readers of one command ask git once, and a
    scripts/sdlc.py:505:def backend_problem(cfg: dict) -> str | None:
    scripts/sdlc.py:691:    if why := backend_problem(cfg):
    scripts/sdlc.py:1034:        # can't stand there (`backend_problem()`), or null.
    scripts/sdlc.py:11172:    """The register where `[register] backend` can't stand (`backend_problem()`): every read
    scripts/sdlc.py:11220:    return cfg["register"]["backend"], backend_problem(cfg)

### Call 16

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_issues_without_the_github_tracker_reads_nothing" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    1 passed in 0.63s

### Call 17

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_issues_without_the_github_tracker_reads_nothing" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert [{'id': '2026...s kept', ...}] == []
    E
    E         Left contains 4 more items, first extra item: {'id': '2026-12-01-1', 'date': '2026-12-01', 'status': 'idea', 'title': 'Reopen drafts', ...}
    E         Use -v to get more diff
    1 failed in 0.24s

### Call 18

Command:
    git diff -U0 scripts/sdlc.py | grep -n "_Unreadable(why)\|register_github if" ; sed -n 11223,11232p scripts/sdlc.py
Exit: 0
Output:
    181:+        return _Unreadable(why)
    182:+    return register_github if backend == "issues" else register_file
    def register_of(root: Path):
        """The backend that holds the register of the repo `root` is in, with the four calls
        `scripts/register_file.py`'s docstring gives: the one place one is chosen. The file, unless
        the base branch says `issues` with the GitHub tracker; one that says `issues` without it reads
        nothing and writes nothing (`_Unreadable`)."""
        backend, why = register_backend(root)
        if why:
            return _Unreadable(why)
        return register_github if backend == "issues" else register_file

### Call 19

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_issues_and_file_read_alike" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert [{'id': '2026...drafts', ...}] == [{'id': '2026...s kept', ...}]
    E
    E         At index 0 diff: {'id': '2026-12-01-4', 'date': '2026-12-01', 'status': 'nit', 'title': 'Say how long a draft is kept', 'after': [], 'fields': {'Theme': 'docs', 'Paths': '`docs/drafts.md`', 'Cost': 'S', 'Value': 'low', 'Raised by'
    E         Use -v to get more diff

### Call 20

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour" "tests/test_register_github.py::test_issues_and_file_read_alike" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: assert [{'id': '2026...e docs', ...}] == [{'id': '2026...s kept', ...}]
    E
    E         Left contains one more item: {'id': '2026-12-01-9', 'date': '2026-12-01', 'status': 'nit', 'title': 'Name the drafts folder in the docs', ...}
    E         Use -v to get more diff
    FAILED tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour[stranger]
    1 failed, 6 passed in 1.84s

### Call 21

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_filing_on_issues_commits_nothing" "tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: assert set() == {'priority:hi...theme:drafts'}
    E
    E         Extra items in the right set:
    E         'sdlc:idea'
    E         'theme:drafts'
    E         'priority:high'
    E         Use -v to get more diff
    FAILED tests/test_register_github.py::test_filing_on_issues_commits_nothing

### Call 22

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_an_edit_on_issues_keeps_its_place" "tests/test_register_github.py::test_filing_on_issues_commits_nothing" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: assert '<!-- sdlc:en...hey closed.\n' == '<!-- sdlc:en...m the list.\n'
    E
    E         Skipping 131 identical leading characters in diff, use -v to show
    E         - hey closed, from the list.
    E         + hey closed.
    FAILED tests/test_register_github.py::test_an_edit_on_issues_keeps_its_place

### Call 23

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_an_edit_on_issues_keeps_its_place" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       KeyError: 'Nits: ui'
    FAILED tests/test_register_github.py::test_an_edit_on_issues_keeps_its_place
    1 failed in 0.74s

### Call 24

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_retiring_on_issues" "tests/test_register_github.py::test_an_edit_on_issues_keeps_its_place" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: assert ('OPEN' == 'CLOSED'
    E
    E         - CLOSED
    E         + OPEN)
    FAILED tests/test_register_github.py::test_retiring_on_issues - AssertionErro...
    1 failed, 1 passed in 1.12s

### Call 25

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_stopped_filing_reruns_once" "tests/test_register_github.py::test_a_stopped_retirement_reruns_once" "tests/test_register_github.py::test_retiring_on_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E           AssertionError: (2, {'commit': None, 'entries': [], 'refusals': ['2026-12-01-1 is already in the register: take a new id from `next-entry`'], 'done': []})
    E           assert 1 == 0
    E           AssertionError: (1, {'commit': None, 'entries': [], 'refusals': ["2026-12-01-1 isn't in the register: `entries` prints those that are"], 'done': []})
    E           assert 1 == 0
    FAILED tests/test_register_github.py::test_a_stopped_filing_reruns_once - Ass...
    FAILED tests/test_register_github.py::test_a_stopped_retirement_reruns_once
    2 failed, 1 passed in 2.99s

### Call 26

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_ids_on_issues" "tests/test_register_github.py::test_a_stopped_filing_reruns_once" "tests/test_register_github.py::test_a_stopped_retirement_reruns_once" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: assert ['2026-12-01-5'] == ['2026-12-01-8']
    E
    E         At index 0 diff: '2026-12-01-5' != '2026-12-01-8'
    E         Use -v to get more diff
    FAILED tests/test_register_github.py::test_ids_on_issues - AssertionError: as...
    1 failed, 2 passed in 8.77s

### Call 27

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_register_cache" "tests/test_register_github.py::test_ids_on_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
            """Readers that only show serve the copy for `REGISTER_EVERY` seconds; a failed read keeps it,
    E       AssertionError: served from the copy
    E       assert (4 == 4 and 8 == 4)
    E        +  where 4 = len([{'id': '2026-12-01-1', 'date': '2026-12-01', 'status': 'idea', 'title': 'Reopen drafts', ...}, {'id': '2026-12-01-2',...cs', ...}, {'id': '2026-12-01-4', 'date': '2026-12-01', 'status': 'nit', 'title': 'Say how lo
    E        +    where [{'id': '2026-12-01-1', 'date': '2026-12-01', 'status': 'idea', 'title': 'Reopen drafts', ...}, {'id': '2026-12-01-2',...cs', ...}, {'id': '2026-12-01-4', 'date': '2026-12-01', 'status': 'nit', 'title': 'Say how long a d
    E        +      where <function inbox_entries at 0x10ae7b920> = sdlc.inbox_entries
    E        +  and   8 = <function test_register_cache.<locals>.<lambda> at 0x10b0b1800>()
    FAILED tests/test_register_github.py::test_register_cache - AssertionError: s...

### Call 28

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_board.py::test_the_board_reads_the_register_cache" "tests/test_register_github.py::test_register_cache" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: issue list --state open --label sdlc:idea --json number,url,state,title,body,labels,comments --limit 500
    E         issue list --state open --label sdlc:idea --json number,url,state,title,body,labels,comments --limit 500
    E         issue list --state open --label sdlc:idea --json number,url,state,title,body,labels,comments --limit 500
    E         issue list --state open --label sdlc:idea --json number,url,state,title,body,labels,comments --limit 500
    E         issue list --state open --label sdlc:idea --json number,url,state,title,body,labels,comments --limit 500
    E         issue list --state open --label sdlc:idea --json number,url,state,title,body,labels,comments --limit 500
    E
    E       assert not True

### Call 29

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_close_files_on_issues_once" "tests/test_board.py::test_the_board_reads_the_register_cache" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8; sed -n 990,1012p scripts/closing.py
Exit: 0
Output:
            ]  # fmt: skip
            for args in steps:
                made = subprocess.run(["git", "-C", str(main), *args], capture_output=True,
                                      encoding="utf-8", env=sdlc.git_env())  # fmt: skip
                if made.returncode != 0:
                    return undo(args[0], made.stderr.strip() or made.stdout.strip())
        return None


    def _register_beside(main: Path, branch: str, register, plan: dict):
        """The file register's half of `_close_commit()`: what the commit stages (`files()`, even
        unchanged, so the index holds close's text and nothing another session may have staged
        meanwhile), and close's edits made on the working copy beside another session's: `(staged,
        put_back, why the working copy was left as it was)`."""
        staged = register.files(plan)
        beside = _branch_register_plan(main, branch)
        put_back, why = None, "; ".join(beside["refusals"])
        if not why:
            put_back, why = register.write(main, beside)
        return staged, put_back, why

### Call 30

Command:
    grep -n "register_github\|_register_beside\|register.write" scripts/closing.py | head -30
Exit: 0
Output:
    952:        if register is sdlc.register_github:
    956:            _, why = register.write(main, plan)
    963:            staged, put_back, why = _register_beside(main, branch, register, plan)
    1000:def _register_beside(main: Path, branch: str, register, plan: dict):
    1009:        put_back, why = register.write(main, beside)
    1025:    _, why = register.write(c.main, plan)
    1487:        if sdlc.register_of(main) is sdlc.register_github:
    3311:        [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
    3456:    if sdlc.register_of(c.main) is sdlc.register_github:

### Call 31

Command:
    sed -n 940,970p scripts/closing.py
Exit: 0
Output:
                return "; ".join(plan["refusals"])
            if register is sdlc.register_github:
                # On GitHub issues (558): the writes, made after the merge and before the commit,
                # which then holds no register; a stop here leaves the commit to a rerun, whose
                # landing plan reads what was written as written.
                _, why = register.write(main, plan)
                if why:
                    return f"the register on GitHub issues wasn't all written ({why}): close again"
                if left is not None:
                    left["register_issues"] = plan.get("issues") or []
                staged, put_back = {}, None
            else:
                staged, put_back, why = _register_beside(main, branch, register, plan)
            if why and left is not None:
                left["register_left"] = (
                    f"the register has uncommitted edits close left as they were ({why}); its `Close` "
                    "commit holds close's edits on the committed one"
                )

            def undo(step: str, err: bytes | str) -> str:

### Call 32

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_close_files_on_issues_once" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: assert ('OPEN' == 'CLOSED'
    E
    E         - CLOSED
    E         + OPEN)
    FAILED tests/test_register_github.py::test_close_files_on_issues_once[local]
    1 failed, 1 passed in 27.53s

### Call 33

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_seed_issue_becomes_the_change_issue" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: assert {'sdlc', 'sdl...n', 'tier: 1'} <= {'priority:hi...theme:drafts'}
    E
    E         Extra items in the left set:
    E         'sdlc'
    E         'stage: plan'
    E         'tier: 1'

### Call 34

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_dropped_change_leaves_its_seed_open" "tests/test_register_github.py::test_a_seed_issue_becomes_the_change_issue" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: assert ('OPEN' == 'OPEN'
    E
    E           OPEN and {'sdlc', 'sdl...n', 'tier: 1'} == {'sdlc:bug'}
    E
    E         Extra items in the left set:
    E         'sdlc'

### Call 35

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_notes_go_with_the_entry" "tests/test_register_github.py::test_a_dropped_change_leaves_its_seed_open" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E           IndexError: list index out of range
    FAILED tests/test_register_github.py::test_notes_go_with_the_entry[issues] - ...
    1 failed, 2 passed in 1.88s

### Call 36

Command:
    sed -n 775,830p tests/test_register_github.py
Exit: 0
Output:
        # take-notes reads them where they are kept, into the change that takes the seed.
        capsys.readouterr()
        assert sdlc.cmd_new(root, "pin-drafts", 1, None, worktree=True) == 0
        tree = next((root / ".claude" / "worktrees").glob("*-pin-drafts"))
        folder = tree / ".sdlc" / "work" / tree.name
        intent = folder / "intent.md"
        intent.write_text(
            intent.read_text().replace("idea:", "idea: 2026-12-02-1", 1), encoding="utf-8"
        )
        capsys.readouterr()
        assert sdlc.cmd_take_notes(root, tree.name[:3]) == 0, capsys.readouterr()
        taken = json.loads(capsys.readouterr().out)
        assert taken["notes"] == ["2026-12-02-1"], taken
        assert (tree / sdlc.run_records.CHANGE_NOTES).read_text(encoding="utf-8") == NOTES


    # ---------------------------------------------------------------- R15


    def test_triage_on_issues(tmp_path, gh, capsys) -> None:

### Call 37

Command:
    grep -n " in #\|post_verdict\|register_github.verdicts" scripts/sdlc.py | head; sed -n 12949,12975p scripts/sdlc.py
Exit: 0
Output:
            (_git(home, "log", "--format=%x1e%B", "--grep=^Sdlc-Triaged:", trunk) or "")
            if trunk
            else ""
        )
        for body in reversed(log.split("\x1e")):
            whys = {int(m.group(1)): m.group(2).strip() for ln in body.splitlines()
                    if (m := TRIAGED_RE.match(ln.strip()))}  # fmt: skip
            for name, fields in ((metrics.parse_trailers(body) or {}).get("triaged") or {}).items():
                n = int(str(name).lstrip("#"))
                ref = str(fields.get("ref", "-"))
                out[n] = {"verdict": str(fields.get("verdict")), "ref": ref, "why": whys.get(n, "")}
        if register_of(home) is register_github:
            out.update(register_github.verdicts(home))
        return out


    def recorded_issues(home: Path, committed_only: bool = False) -> dict[int, dict]:
        """Every issue the repo records, by number, each with what it should say on the tracker: its
        `comment`, `marker`, `parent`, and `close` reason when a verdict closed it, and `filed` (the
        entry id, change name or verdict that records it). A verdict outranks a change, and a change

### Call 38

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_triage_on_issues" "tests/test_register_github.py::test_notes_go_with_the_entry" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       KeyError: 11
    FAILED tests/test_register_github.py::test_triage_on_issues - KeyError: 11
    1 failed, 2 passed in 1.88s

### Call 39

Command:
    grep -n "Filed as" scripts/sdlc.py | head
Exit: 0
Output:
    13020:                    comment = f"Filed as {e['id']} ([{e['status']}]) in {held_in(e['id'])}."

### Call 40

Command:
    sed -n 13000,13030p scripts/sdlc.py
Exit: 0
Output:
                    first = issues[0]
                    if k:
                        comment = f"Filed with #{first} as {e['id']}; follow #{first} for progress."
                    elif split:
                        name = split[len("Split from ") :].split(":", 1)[0].strip()
                        comment = (
                            f"Not resolved by {name}; it stays open as {e['id']} in {held_in(e['id'])}."
                        )
                    else:
                        comment = f"Filed as {e['id']} ([{e['status']}]) in {held_in(e['id'])}."
                    out[n] = {
                        "filed": e["id"],
                        "comment": comment,
                        "marker": f"<!-- sdlc:intake:{e['id']} -->",
                        "parent": first if k else None,
                        "close": None,
                    }
        for path in change_dirs(home):
            rec = load_change(path, home)
            if rec["stage"] == "dropped" or not rec.get("closes"):

### Call 41

Command:
    grep -n "def held_in" -A12 scripts/sdlc.py
Exit: 0
Output:
    12990:    def held_in(ident: str) -> str:
    12991-        # Where the entry is: the register file, or, on issues, its holder (558).
    12992-        if not on_issues:
    12993-            return register
    12994-        n = register_github.holder_of(home, ident)
    12995-        return f"#{n}" if n else "the register on GitHub issues"
    12996-
    12997-    if not committed_only:
    12998-        for checkout in dict.fromkeys([home, *(p for p, _ in worktrees(home))]):
    12999-            # Held entries too: a seed split off at ship is its issue's record from then.
    13000-            texts += _register_texts(checkout)
    13001-    out: dict[int, dict] = {}
    13002-    for text in texts:

### Call 42

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_triage_on_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: {'filed': '2026-12-02-1', 'comment': 'Filed as 2026-12-02-1 ([bug]) in the register on GitHub issues.', 'marker': '<!-- sdlc:intake:2026-12-02-1 -->', 'parent': None, ...}
    E       assert 'Filed as 202...itHub issues.' == 'Filed as 202...bug]) in #12.'
    E
    E         - Filed as 2026-12-02-1 ([bug]) in #12.
    E         + Filed as 2026-12-02-1 ([bug]) in the register on GitHub issues.
    FAILED tests/test_register_github.py::test_triage_on_issues - AssertionError:...

### Call 43

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_intake.py::test_intake_skips_seed_issues" "tests/test_register_github.py::test_triage_on_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       assert [1, 2, 3, 4, 5] == [1]
    E
    E         Left contains 4 more items, first extra item: 2
    E         Use -v to get more diff
    FAILED tests/test_intake.py::test_intake_skips_seed_issues - assert [1, 2, 3,...
    1 failed, 1 passed in 1.13s

### Call 44

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_retro_commit_on_issues" "tests/test_intake.py::test_intake_skips_seed_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: {'commit': 'Retrospective 2026-12-02', 'paths': ['.sdlc/DIRECTION.md', '.sdlc/retros/2026-12-02.md', '.sdlc/work/inbox.md'], 'refusals': ["git add failed: fatal: pathspec '.sdlc/work/inbox.md' did not match any files
    E       assert 1 == 0
    FAILED tests/test_register_github.py::test_retro_commit_on_issues - Assertion...
    1 failed, 1 passed in 0.98s

### Call 45

Command:
    git diff -U0 tests/test_factory_seed.py tests/test_autopilot.py | grep "^+def test_\|^@@.*def test_"
Exit: 0
Output:
    @@ -4351,0 +4352,28 @@ def test_autopilot_never_runs_in_pr_mode(tmp_path, capsys, fake_sdlc, no_env, mo
    +def test_autopilot_reads_the_register_through_sdlc_on_issues(tmp_path, monkeypatch) -> None:
    @@ -2499,0 +2503,72 @@ def test_nothing_else_names_the_notes() -> None:
    +def test_the_factory_reads_the_register_through_sdlc_on_issues(tmp_path, monkeypatch) -> None:

### Call 46

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" "tests/test_register_github.py::test_retro_commit_on_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -10
Exit: 0
Output:
    E       AssertionError: assert ['2026-12-01-1'] == ['2026-12-02-1']
    E
    E         At index 0 diff: '2026-12-01-1' != '2026-12-02-1'
    E         Use -v to get more diff
    E       AssertionError: the file's nit isn't read
    E       assert ['2026-12-04-...026-12-04-38'] == ['2026-12-04-38']
    E
    E         At index 0 diff: '2026-12-04-3' != '2026-12-04-38'
    E         Left contains one more item: '2026-12-04-38'
    E         Use -v to get more diff

### Call 47

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_leftover_file_is_named" "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: []
    E       assert False
    E        +  where False = any(<generator object test_a_leftover_file_is_named.<locals>.<genexpr> at 0x10b3f2190>)
    FAILED tests/test_register_github.py::test_a_leftover_file_is_named - Asserti...
    1 failed, 2 passed in 0.72s

### Call 48

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_issue_text_names_no_agent" "tests/test_register_github.py::test_a_leftover_file_is_named" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E           AssertionError: <!-- sdlc:seed:2026-12-01-1 -->
    E             An idea in this repo's register, filed as 2026-12-01-1: Reopen drafts
    E
    E             Its entry is the comment below this one, which the register reads; this text is a summary, rewritten at each change.
    E             Generated with Claude Code
    E

### Call 49

Command:
    git diff scripts/closing.py | grep -n "in place of" ; grep -n "def _release_question" scripts/closing.py
Exit: 0
Output:
    133:         asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
    139:         how = f"in place of `{r.remote_branch[:7]}`, which an earlier release left there, {how}"
    4298:def _release_question(r: _ReleasePr) -> str:

### Call 50

Command:
    git diff scripts/closing.py | sed -n 120,145p
Exit: 0
Output:
         b, base, remote, n = c.branch, c.trunk or c.cfg["git"]["base"], c.remote, _number(c)
         pr = f"#{(c.entry or {}).get('number')}"
         tidy = "archive it to its GitHub issue, remove its worktree and delete its branch"
    +    if sdlc.register_of(c.main) is sdlc.register_github:
    +        # Its entries are GitHub writes, made once merged, never in a commit (558 R11).
    +        tidy = f"file and retire its register entries on GitHub issues, {tidy}"
         named = _named(c.fold) if c.fold else ""
         shipped = " and with what was shipped since" if step == "fold again" else ""
         later = (
    @@ -4260,7 +4319,9 @@ def _release_question(r: _ReleasePr) -> str:
         elif entry.get("number"):
             asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
             how = f"with a lease and update {pr}, into {base}"
    -    elif not entry and r.remote_branch:
    +    elif r.remote_branch and r.remote_branch != entry.get("commit"):
    +        # No pull request yet: a leftover there, the first run's or one stopped before its push
    +        # (558 R23), is what the push replaces.
             how = f"in place of `{r.remote_branch[:7]}`, which an earlier release left there, {how}"
         asked += f"set it in {' and '.join(files)}, " if len(units) == 1 else (
             f"set them in {' and '.join(files)}, ")  # fmt: skip

### Call 51

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_release_pull_request.py::test_a_stopped_proposal_names_its_leftover" "tests/test_register_github.py::test_issue_text_names_no_agent" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: Release 0.5.1: set it in pkg.json, commit "Release 0.5.1" with these notes on a branch of its own, push it to origin as sdlc-release and open a pull request into main, which GitHub merges by rebase once its rules pas
    E       assert 'in place of `2f115c6`, which an earlier release left there' in 'Release 0.5.1: set it in pkg.json, commit "Release 0.5.1" with these notes on a branch of its own, push it to origin ...erged commit v0.5.1, pushes that tag to
    FAILED tests/test_release_pull_request.py::test_a_stopped_proposal_names_its_leftover
    1 failed, 1 passed in 1.77s

### Call 52

Command:
    grep -n "Sdlc-Retired\|TRAIN_GIT_BOUND\|532" .sdlc/work/558-register-on-github-issues/spec.md tests/test_train.py | head; git diff tests/test_train.py
Exit: 0
Output:
    tests/test_train.py:6253:    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    tests/test_train.py:6278:    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    diff --git a/tests/test_train.py b/tests/test_train.py
    index fc40c703..76103367 100644
    --- a/tests/test_train.py
    +++ b/tests/test_train.py
    @@ -6235,8 +6235,11 @@ COMPARED = ("next", "change", "state", "verdict", "refusals")
     # under its own memo (`memo_call`) and the base's `factory.toml` read once a commit (388 R9, its
     # notes.md, `## Measurements`), the bound that plus 10% then. 512 on the base branch before 407,
     # 468 with its cuts to the readings (407's notes.md, `## Bounds`), the bound that plus 10%.
    -# Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416.
    -TRAIN_GIT_BOUND = 515
    +# Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416. 515 on the base branch
    +# before 558, at the bound; 532 with its reading of the base branch's `[register] backend`, one
    +# `show` a command (`base_config()`) and the factory's own where no other reader asked, the bound
    +# that exactly (558's notes.md).
    +TRAIN_GIT_BOUND = 532


     @needs_uv

### Call 53

Command:
    sed -n 235,260p .sdlc/work/558-register-on-github-issues/spec.md
Exit: 0
Output:
    - **Which reads work offline?** Readers that show serve the cache and say how old it is. Every write and its plan refuse until GitHub answers (R10).
    - **How is `After:` held without "blocked by"?** By the entry's own line, always. The link is a mirror, skipped and named when it can't be set (R5).
    - **Does close file before or after its `Close` commit?** After the merge and before the commit when landing locally; in the finish step after `verify` when landing through a pull request. A rerun past the `Close` commit returns early in `_
    - **Where does the key live?** In a new `[register] backend`. `work.register` is a path `config` prints (`scripts/sdlc.py`, `config`'s `work` block), not a host key, and `CONFIG_KEYS` has no `[work]` section.

    Left for the person:
    - **Notes become public.** Today notes "may hold what the public entry can't". On a public repo, a notes comment is as public as the issue. You chose comments; R20 makes the question say so. Is that enough, or should notes stay a local file
    - **Triage verdicts on GitHub (R15)** is the riskiest new piece: `_verdicts()` reads marker comments through the tracker. Without it, a verdict-only triage run still commits on a local base that never lands. Keep it here, or split it out?
    - **Bug retirements lose their `Sdlc-Retired:` trailer** with issues on, since there is no commit, so retro's counts read nothing until 2026-12-24-20 reads issue history. Is that gap acceptable for now?
    - **`/sdlc:idea` now writes notes before `inbox-commit` in both modes (R14).** In file mode the outcome is the same file, but the skill's step order changes. Is that acceptable?
    - **Disagreement, notes against intent:** the notes say issues are "required where `[git] land = "pr"`". The intent makes the key optional, defaulting to the file. I followed the intent and added no requirement or warning.
    - **Not taken from the notes:** alignment or grilling at triage (2026-12-24-19, 2026-12-23-13). The "starts solo, turns on PRs later" case gets only R19's warning; the move itself is 2026-12-24-21.

    Nits:
    - **Taken:** 2026-12-25-1 (cost S, `scripts/closing.py` is edited here; R23). It is off-theme and adds the release test file to an already large change, so drop it if you'd rather keep scope tight.
    - **Taken:** 2026-12-25-3 (cost S, `skills/idea/SKILL.md` Step 4 is edited; R24).
    - **Taken:** 2026-12-25-4 (cost S, `docs/REFERENCE.md` is edited). The sentence is now at about line 1242, not 1230 (R25).
    - **Left:** none.

    Unread: none. The design notes name no image or file I couldn't read.

### Call 54

Command:
    git diff --stat -- scripts plugins | tail -1 && uv run --group dev pytest -q -p no:xdist tests/test_register_github.py "tests/test_board.py::test_the_board_reads_the_register_cache" "tests/test_intake.py::test_intake_skips_seed_issues" "tests/test_release_pull_request.py::test_a_stopped_proposal_names_its_leftover" "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_nothing_else_names_the_notes" tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
     8 files changed, 698 insertions(+), 74 deletions(-)
    ........................................................................ [ 89%]
    ..........................                                               [100%]
    242 passed in 92.20s (0:01:32)

### Call 55

Command:
    ! grep -nE "and False|if False|False and|Generated with|young = False|only = False|resumed = frozenset\(\)|reverse=True\)\]" scripts/register_github.py && ! git diff -U0 -- scripts plugins | grep -nE "^\+.*(and False|if False|False and|why := None|why = None$)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    git grep -n "four writes made\|the four caches" -- AGENTS.md docs README.md plugins/factory/README.md; echo ---; git grep -n "REGISTER_CACHE\|sdlc-register.json" -- AGENTS.md docs plugins/factory/README.md | head; echo ---; git grep -n "\[register\]" -- docs/REFERENCE.md | head -5; echo ---; git grep -n "register_github" -- AGENTS.md docs/CONTRIBUTING.md | head -5
Exit: 0
Output:
    ---
    AGENTS.md:340:`review_rounds_of()`), and the issues register's reading, `sdlc-register.json` (`REGISTER_CACHE`,
    docs/CONTRIBUTING.md:443:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1141:reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
    ---
    docs/REFERENCE.md:62:[register]
    docs/REFERENCE.md:1109:**The register on GitHub issues: `[register] backend`.** Set `backend = "issues"` under
    docs/REFERENCE.md:1110:`[register]` on the base branch, with `archive.target = "github"`, and the register is kept on
    ---
    AGENTS.md:79:`register_github.py` (the register as a file or as GitHub issues) are bound to a live view of
    AGENTS.md:133:`register_github.py` is core's too; `intake()` skips `SEED_LABELS`. The interface: CONTRIBUTING.md,
    docs/CONTRIBUTING.md:442:| `scripts/register_file.py` | the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edi
    docs/CONTRIBUTING.md:443:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/CONTRIBUTING.md:492:whose holder calls `scripts/register_github.py` makes, and nothing else. Core renders every title,

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 558 2>&1 | tail -25
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/558-register-on-github-issues/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 58

Command:
    cat .sdlc/work/558-register-on-github-issues/runs/owed.md; ls .sdlc/work/558-register-on-github-issues/build 2>&1; tail -2 .sdlc/work/558-register-on-github-issues/runs/machine-use.jsonl | cut -c1-200
Exit: 0
Output:
    NEXT: build
    ROUND: 1
    OWED: supervisor
    BY: check
    AT: 2026-12-25T12:49:50Z
    ls: .sdlc/work/558-register-on-github-issues/build: No such file or directory
    {"step": "remote-gate", "kind": "agent", "level": "normal", "share": 1, "weight": 0, "nested": 1, "pool": 18, "admitted": "weight", "since": "2026-12-25T12:43:13Z", "until": "2026-12-25T12:49:49Z", "w
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-25T12:43:13Z", "until": "2026-12-25T12:49:50Z", "wall": 3

### Call 59

Command:
    grep -n "From: check\|CHECK_RECORD\|def cmd_check" plugins/factory/scripts/factory.py | head -8
Exit: 0
Output:
    6710:def cmd_check(root: Path, ident: str) -> int:

### Call 60

Command:
    sed -n 6710,6790p plugins/factory/scripts/factory.py
Exit: 0
Output:
        "check",
        "the base branch's check, in a gate slot, recording nothing",
        arg("id"),
    )
    def cli_check(root: Path, args) -> int:
        return cmd_check(root, args.id)


    def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
        """`cmd_gate()`'s body, under its command's memo (`memo_call`)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if patch and (land or build):
            return emit({"refusals": ["--patch gates a patch round: never with --land or --build"]}, 1)
        if patch and autopilot_running(root):
            return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
        if build and not land:
            why = "--build runs only with --land: the build runs once at a landing train's tip"
            return emit({"refusals": [why]}, 1)

### Call 61

Command:
    cat check.sh | head -40
Exit: 0
Output:
    # `tests/remote_gate.py run` runs the lint, the format check and `pytest --round` there; its 0
    # leaves only the validates to run here, its 75 (the remote couldn't run) runs the `--round` gate
    # here, and any other exit fails the gate. Any other argument is refused before a step runs.
    round=()
    rest=false
    failed=false
    remote=false
    case "$#:${1-}:${2-}" in
      0::) ;;
      1:--round:) round=(--round) ;;
      1:--rest:) rest=true ;;
      1:--failed:) failed=true ;;
      2:--round:--remote) round=(--round); remote=true ;;
      *) echo "usage: ./check.sh [--round [--remote] | --rest | --failed]" >&2; exit 2 ;;
    esac

    # `SDLC_SCRATCH`, this repo's own and optional, names a folder for the suite's temp files (466):
    # `TMPDIR` points there, so pytest's numbered `pytest-of-<user>/pytest-N` folders, one a run, go
    # under it rather than the system's temp folder (docs/CONTRIBUTING.md, *A scratch folder for the
    # suite*). Unset or empty, nothing changes. Set but not a folder that can be written, it is

### Call 62

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 558 > /tmp/558-check.log 2>&1; echo "exit=$?"; grep -E "passed|failed|error|✔|✘" /tmp/558-check.log | tail -8
Exit: 0
Output:
    exit=0
    Remote gate passed: run 51787780975
    ✔ Validation passed
    ✔ Validation passed

## Run 2

Session: e1f6a63e-dbf8-40fa-940e-4239c8ce9f2b
Task: mend
Replaced: bd6d3d89c8f0fb94

### Call 1

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_register_github.py tests/test_modules.py "tests/test_board.py::test_the_board_reads_the_register_cache" "tests/test_intake.py::test_intake_skips_seed_issues" "tests/test_release_pull_request.py::test_a_stopped_proposal_names_its_leftover" "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_nothing_else_names_the_notes"
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 59%]
    ........................................................................ [ 89%]
    ..........................                                               [100%]
    242 passed in 91.09s (0:01:31)

### Call 2

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    484 files already formatted

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 558 > /tmp/558-accept.json && python3 -c "import json; d=json.load(open('/tmp/558-accept.json')); print(d['passed'], [c['name'] for c in d['checks'] if c['passed']])"
Exit: 0
Output:
    True ['Sensitive path', 'Issues-mode questions', 'The docs name the issues register', 'Retag wording gone', 'Close deletes each nit']

### Call 4

Command:
    git grep -n "REGISTER_CACHE\|sdlc-register.json" -- AGENTS.md docs plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md:340:`review_rounds_of()`), and the issues register's reading, `sdlc-register.json` (`REGISTER_CACHE`,
    docs/CONTRIBUTING.md:443:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1141:reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that

### Call 5

Command:
    git grep -n "\[register\]" -- docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md:62:[register]
    docs/REFERENCE.md:1109:**The register on GitHub issues: `[register] backend`.** Set `backend = "issues"` under
    docs/REFERENCE.md:1110:`[register]` on the base branch, with `archive.target = "github"`, and the register is kept on

### Call 6

Command:
    ! git grep -n "four writes made\|the four caches" -- AGENTS.md docs README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    ! grep -nE "and False|if False|False and|Generated with|young = False|only = False|resumed = frozenset\(\)|reverse=True\)\]" scripts/register_github.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 558
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/558-register-on-github-issues/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

