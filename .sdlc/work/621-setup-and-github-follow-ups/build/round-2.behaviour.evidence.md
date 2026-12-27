# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 26d2c57d-9aef-461e-a297-4c0a160b2be9
Task: review

### Call 1

Command:
    ls .sdlc/work/621-setup-and-github-follow-ups .sdlc/work/621-setup-and-github-follow-ups/build; cat .sdlc/work/621-setup-and-github-follow-ups/build/round-*.gate.md | tail -30; grep -n "trunk_refusal\|git.base" scripts/sdlc.py | sed -n 1,5p; grep -n "def cmd_readiness" scripts/sdlc.py
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 91c3fd605225ddce54483f26d1ec6786375251f4
    Changed: abdcac4b3fd049c68ef19973ed3265c79c1835d553481d69d8fffdc4b77b2d60
    Build: fdd3dcdf8175e85e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 463.5s, ended 2026-12-27T02:37:00Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    826:    """The base branch and where it came from: `git.base` as set (`config`); else `main` when the
    831:    the branch can still be made. A `git.base` git would read as an option, or that isn't a branch
    877:# reads `git.base` as resolved.
    882:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    887:        return f"git.base {source.removeprefix(BASE_REFUSED)}; set {TRUNK_KEY} to a branch's name"
    15579:def cmd_readiness(root: Path) -> int:

### Call 2

Command:
    cat .sdlc/work/621-setup-and-github-follow-ups/intent.md; cat .sdlc/work/621-setup-and-github-follow-ups/checks.md; awk 'length>100' docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    **2026-12-27-5.** In `skills/setup/drafts.md`'s Step 2, ask for the base branch when
    `git.base_source` is `unset` or starts with `refused: `, saying the refusal's reason first; Step
    3's `[git] base` line already writes the answer. Check `cmd_readiness()` reports a refused base as
    `missing` (add it if not), and pin both with tests.

    **2026-12-26-50.** In `post_verdict()`, `there()` compares `verdicts(home).get(number)` with this
    call's `verdict`, `ref` and `why`; in `post_notes()`, it compares the entry's notes as
    `view()` parses them with this call's text, keeping whatever the notes reader can give (the text,
    or its digest if the reader keeps only that). Add the stop-and-rerun tests.
    [31m[bat error][0m: '.sdlc/work/621-setup-and-github-follow-ups/checks.md': No such file or directory (os error 2)
    | `skills/`, `agents/` and the factory's `agents/` | when the session starts | `/reload-plugins` in each open session, or restart it |
    | `.claude/settings.json` | when the session starts | `/reload-plugins` for `enabledPlugins`, else a new session |
    | `defaults/`, `templates/`, a config key | never: the host owns its copies | `/sdlc:setup` in each host repo |
    ./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}" --dist worksteal, claude plugin validate --strict
    ./check.sh --round                            # a factory build round's gate: the same, less the slow tests its paths don't touch
    ./check.sh --round --remote                   # this repo's round_remote: that gate on GitHub Actions, the validates here; 75 if it couldn't run
    ./check.sh --remote                           # this repo's land_remote: the whole suite on GitHub Actions, the validates here; 75 if it couldn't run
    ./check.sh --failed --remote                  # this repo's bisect_remote: a red tip's failed tests alone, on GitHub Actions; 75 if it couldn't run
    unless the test stands a reading in or is marked `real_cpu`. That variable is the suite's own switch,
    - **Windows:** a Dev Drive (Settings → System → Storage → Disks & volumes), which Defender scans

### Call 3

Command:
    sed -n 15579,15680p scripts/sdlc.py; grep -n "land_facts" docs/CONTRIBUTING.md | head; git diff HEAD --stat | tail -3; git log --oneline -3
Exit: 0
Output:
        item(
            "context",
            "ok" if context else "missing",
            ", ".join(context)
            if context
            else "no CLAUDE.md or AGENTS.md: sessions start with no context here",
        )
        for key in ("check", "build", "scan"):
            value = cfg["commands"][key]
            item(f"commands.{key}", "ok" if value else "missing", value or "unset")
        # What the scan's findings mean. Off with no scan to explain; with one, worth drafting.
        rel = cfg["docs"]["health"]
        if not cfg["commands"]["scan"]:
    604:- `land_facts(base, since, timeout, enough=2)`: the evidence setup's landing question shows, read
     tests/test_readiness.py       | 67 +++++++++++++++++++++++++++++++++++++++++++
     tests/test_register_github.py | 56 ++++++++++++++++++++++++++++++++++++
     10 files changed, 261 insertions(+), 42 deletions(-)
    9de967e1 Close 618-no-base-read-as-an-option
    e259392b No base branch or spike base reaches git as an option
    74c3d66b Close 617-release-paths-stay-literal

### Call 4

Command:
    sed -n 600,620p docs/CONTRIBUTING.md | awk '{print length": "$0}'; grep -n "def test.*base\|def test.*commit" tests/test_readiness.py | tail -8; SDLC_CPUS=2 uv run --group dev pytest tests/test_readiness.py tests/test_register_github.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    58:   calls it; a tracker without it gives every fact as None.
    0:
    70: `/sdlc:review-pr` needs five more, and refuses a tracker without them:
    0:
    98: - `pull(ref, into=None)`: one pull request by its number or its link: `{repo, number, url, author,
    100:   title, body, state, base, head, draft, auto_merge}`, or `{why}` when it can't be read or no remote
    97:   here is its repo's. With `into`, two ref names, it also fetches the head into the first and the
    54:   base branch into the second, and moves no other ref;
    96: - `review(repo, number, payload)`: post one review under the login, exactly as core rendered it:
    60:   `(url, None)` or `(None, why)`. The one call that reviews;
    418:def test_a_base_branch_setup_must_ask_for_is_missing(spoil, said, tmp_path, capsys) -> None:
    436:def test_a_set_base_branch_that_isn_t_here_is_not_setup_s_to_ask(tmp_path, capsys) -> None:
    447:def test_a_repo_with_no_commits_and_its_base_set_is_complete(tmp_path, capsys) -> None:
    462:def test_setup_asks_for_a_base_branch_unset_or_refused() -> None:
    488:def test_readiness_lists_the_uncommitted_paths_setup_owns(tmp_path: Path, capsys) -> None:
    bringing up nodes...

    ........................................................................ [ 62%]
    ...........................................                              [100%]
    115 passed in 56.22s

