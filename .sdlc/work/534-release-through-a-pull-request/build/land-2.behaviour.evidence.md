# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de2cb584-e58e-4fbd-9f25-bc5556a41ca3
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/534-release-through-a-pull-request | head -60; git log --oneline 21eb7825c3b3a421facbd44232c71983c79ab613..HEAD; git diff --stat 21eb7825c3b3a421facbd44232c71983c79ab613...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     AGENTS.md                                          |  123 +-
     README.md                                          |    4 +-
     docs/CONTRIBUTING.md                               |    7 +-
     docs/FEATURES.md                                   |    1 +
     docs/PROCESS.md                                    |   29 +
     docs/REFERENCE.md                                  |   68 +-
     scripts/closing.py                                 |  769 ++-
     scripts/run_records.py                             |   33 +
     scripts/sdlc.py                                    |  611 +-
     skills/publish/SKILL.md                            |    6 +-
     skills/release/SKILL.md                            |   14 +
     skills/release/pull-request.md                     |   84 +
     skills/status/SKILL.md                             |    7 +-
     tests/test_modules.py                              |   13 +-
     tests/test_proposal_lifecycle.py                   |    1 +
     tests/test_release_lifecycle.py                    |  350 ++
     tests/test_release_pull_request.py                 | 1259 +++++
     tests/test_skills.py                               |   50 +-
     95 files changed, 15616 insertions(+), 359 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; W=.sdlc/work/534-release-through-a-pull-request; cat $W/intent.md $W/checks.md $W/decisions.md $W/build/land-2.md $W/build/land-2.gate.md; ls $W/reviews/land-2
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; W=.sdlc/work/534-release-through-a-pull-request; cat $W/spec.md
Exit: 0
Output:
    Healthy is every test passing, with this change making no edit to `tests/test_release.py`,
    `tests/test_release_units.py`, `tests/test_push.py` or `tests/test_pull_request.py`.

    Then the whole gate, offline:

    ```bash
    ./check.sh
    ```

    Healthy is ruff clean, the formatter with nothing to change, pytest green and
    `claude plugin validate --strict` passing. Ship reruns the `checks.md` section of R22.

    For a person, never a requirement's check:

    - **On GitHub,** in a scratch repo with a protected base and `land = "pr"`: land a change, propose a
      release, merge it with *Rebase and merge*, and run `/sdlc:release` again. The tag on GitHub should
      name the commit the base shows, and `sdlc-release` should be gone. Do it once more with a squash,
      which should be refused with the tag command. The fake `gh` can't show how GitHub words a squash's
      subject or answers under real branch protection.
    - **The skills' cases,** a paid run. Release has none in `evals/` today, and this change adds none.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; W=.sdlc/work/534-release-through-a-pull-request; cat $W/reviews/land-1/behaviour.md $W/build/land-1.md $W/build/patch-1.md $W/build/patch-1.ask.md $W/runs/land-resolution $W/runs/land-step.md $W/runs/land-train.md $W/runs/owed.md; git status --short | head
Exit: 0
Output:
    TRAIN: 2 of 4
    STACKED ON: 533-fold-teammate-fixups
    TIP GATE: PASS 94ae7d6532f4 535-checkout-from-remote/build/land-1.gate.md
    GATE: 3 PASS 94ae7d6532f4 535-checkout-from-remote/build/land-1.gate.md
    GATE: 2 FAIL f42d4078748a 534-release-through-a-pull-request/build/land-1.gate.md
    NEXT: handback
    ROUND:
    OWED: supervisor
    BY: verdicts
    AT: 2026-12-22T18:57:45Z
     M .sdlc/work/534-release-through-a-pull-request/build/land-accept.md
     M .sdlc/work/534-release-through-a-pull-request/runs/land-step.md
     M .sdlc/work/534-release-through-a-pull-request/runs/land-times.jsonl
     M .sdlc/work/534-release-through-a-pull-request/runs/machine-use.jsonl
     M .sdlc/work/534-release-through-a-pull-request/runs/machine-waits.jsonl
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-behaviour.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-code.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-docs.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-security.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-test.sessions

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; grep -n 'def test\|^def _\|^class \|fixture' tests/test_release_pull_request.py | head -90
Exit: 0
Output:
    836:def test_the_finishing_run_runs_no_host_command(tmp_path, fake, remote, capsys, moved) -> None:
    854:def test_a_refused_tag_push_never_fails_the_release(tmp_path, fake, remote, capsys) -> None:
    869:def test_a_branch_that_can_t_be_deleted_is_left(tmp_path, fake, remote, capsys, why) -> None:
    898:def test_a_finish_stopped_anywhere_is_finished_once(
    922:def test_a_remake_that_never_went_still_finishes_what_merged(
    945:def _shut(fake) -> int:
    952:def test_a_closed_pull_request_is_proposed_afresh_on_a_yes(
    971:def test_a_closed_pull_request_reopened_is_waited_on_again(tmp_path, fake, remote, capsys) -> None:
    983:def test_a_closed_one_with_the_key_at_local_is_released_here(
    1005:def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
    1018:def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1040:def _all(root: Path) -> tuple:
    1050:def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
    1108:def test_the_plugin_s_own_cases_are_said_here_too(
    1119:def _said(root: Path, capsys, monkeypatch) -> str:
    1129:def test_status_shows_the_release_in_flight(
    1172:def test_a_release_in_flight_is_not_said_due_too(
    1199:def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    1223:def _tagged_here(root: Path, units: bool) -> None:
    1236:def test_publish_pushes_a_tag_the_base_moved_past(

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; grep -n 'defused' -r scripts; grep -n '_tell_release' -A30 scripts/closing.py | head -80; grep -n 'def propose' -A40 scripts/trackers/github.py | head -90; grep -n 'defused\|closing keyword\|release' .sdlc/work/534-release-through-a-pull-request/findings.md | head -40
Exit: 0
Output:
    103:tests/test_release_pull_request.py:617: nothing tests the spec's "Always: tag only a commit the remote's base holds". Neither refusal in `_release_landed()` (`which … doesn't hold`, `isn't on <base>'s own line`, scripts/closing.py:3640-
    105:Evidence: tests/test_release_pull_request.py:617
    122:tests/test_release_pull_request.py:1011: the auto-merge-off wording, both `status`'s and the report's `then`, is never asserted
    124:Evidence: tests/test_release_pull_request.py:1011
    130:## F12. [nit] [correctness] the question's wording for several units, and for finishing when `git.push` leaves release out, is never compared
    132:tests/test_release_pull_request.py:932: the question's wording for several units, and for finishing when `git.push` leaves release out, is never compared
    134:Evidence: tests/test_release_pull_request.py:932
    142:tests/test_release_pull_request.py:833: `--check` on a closed pull request isn't compared with `_all()`, so a fetch or an object written in that state would go unseen
    144:Evidence: tests/test_release_pull_request.py:833
    152:AGENTS.md:83-84: it says a function lives in `closing.py`, `landing.py` or `train.py` "when it is close's, the push's, the lock's, the landing's or the train's, or only code there calls it". `closing.py` now also holds a release's pull-
    159:## F15. [important] [context] it says, with no qualification, that in a repo with units "A tag the remote lacks may have only `Release …` commits after it, another unit's release".
    161:docs/REFERENCE.md:1896: it says, with no qualification, that in a repo with units "A tag the remote lacks may have only `Release …` commits after it, another unit's release". With `[git] land = "pr"`, `publish` now also pushes such a ta
    168:## F16. [nit] [context] the `scripts/closing.py` row says "close, the push and the main lock" and could add a release through a pull request
    170:docs/CONTRIBUTING.md:381: the `scripts/closing.py` row says "close, the push and the main lock" and could add a release through a pull request
    178:## F17. [nit] [context] the docstring's placement rule names only "close's, the push's or the lock's named entries", though it now has release entries too
    180:scripts/closing.py:21: the docstring's placement rule names only "close's, the push's or the lock's named entries", though it now has release entries too
    188:## F18. [nit] [context] the `remote` comment could say it is also where a `land = "pr"` release pushes `sdlc-release`, whatever `[git] push` says
    190:docs/REFERENCE.md:67: the `remote` comment could say it is also where a `land = "pr"` release pushes `sdlc-release`, whatever `[git] push` says
    198:## F19. [nit] [correctness] the new stray-file refusal also catches the release's own leftovers.
    200:scripts/closing.py:446: the new stray-file refusal also catches the release's own leftovers. If `after_bump` creates and stages a new file, and it, `prepare` or the commit then fails, the file is put back as untracked. The next run refu

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k "first_run_proposes or merged_release_is_tagged or open_pull_request_waits or moved_base_with_the_same_plan or another_plan_is_asked_again or another_shape_is_refused or squash_the_person_tagged or change_that_landed_late or status_shows_the_release or closed_pull_request or check_writes_nothing or commit_pushed_over_the_release or one_pull_request_carries or publish_pushes_a_tag or can_t_be_proposed or leased_push or proposed_release_finishes_after or local_release_is_as_it_was or finishing_run_runs_no_host_command"
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 55 deselected in 164.82s (0:02:44)

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py release --help
Exit: 0
Output:
    usage: sdlc.py release [-h] [--check] [--version VERSION] [--unit UNIT]
                           [--metrics] [--approved APPROVED]

    options:
      -h, --help           show this help message and exit
      --check              the plan only, write nothing
      --version VERSION    release as X.Y.Z instead of the computed version
      --unit UNIT          release this one release unit alone, in a repo with
                           [[release.unit]]
      --metrics            each change's measured numbers too, from its Close
                           commit's trailers
      --approved APPROVED  the key `--check` gave with its question, through a
                           pull request

### Call 9

Command:
    grep -n 'def _release_notes\|def release_notes\|def _notes\b\|def _changelog\|def _tags_of\|report\["notes"\]\|r.report\["notes"\]\|notes=' scripts/sdlc.py scripts/closing.py | head -30; sed -n 2805,2840p scripts/closing.py; sed -n 270,282p scripts/trackers/github.py; sed -n 50,66p scripts/trackers/github.py; grep -n 'A release still pushes\|sdlc-release\|A release goes the same way' docs/REFERENCE.md | head; grep -n 'RELEASE_LIFECYCLE' docs/CONTRIBUTING.md
Exit: 0
Output:
    # One already in backticks, which `defused()` leaves alone, or a closing keyword, what stands after
    # it, and the reference right behind (532). Between them it takes white space, a colon, markdown's
    # marks and an HTML tag, and it errs towards a match: that costs a pair of backticks, where a miss
    # closes somebody's issue.
    CLOSING_PAIR_RE = re.compile(
        rf"`{REFERENCE}`"
        r"|((?<![a-z0-9])(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)(?![a-z0-9])"
        rf"(?:\\?[\s:*_~\[(<>]|<[/!a-z][^<>]*>)+)({REFERENCE})",
        re.I,
    )
    # A workflow run's conclusions that make CI red: a clear failure, and a workflow that failed to
    # start. A cancelled, neutral or skipped run, or one awaiting approval, is not one. Core's copy is
    # `CI_FAILED`, pinned by `tests/test_base_ci.py`.
    439:**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
    2000:   and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
    2010:   deletes `sdlc-release` from the remote, and runs none of the host's commands.
    2023:- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    2030:release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    2031:the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    234:| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |

### Call 10

Command:
    sed -n 9473,9520p scripts/sdlc.py; sed -n 3988,4022p scripts/closing.py
Exit: 0
Output:
    def _finish_release(r: _ReleasePr) -> int:
        """Tag the release GitHub has merged: bring the base branch here to the remote's, tag the merged
        commit, never another, with the approved notes, push the tag when `git.push` names release, and
        remove the branch and the record. It runs no host command, and a rerun picks up where a stop
        left it, a tag that names the merged commit taken as made."""
        entry, report, main = r.entry, r.report, r.main
        units, sha = entry["plan"], r.answer["sha"]
        report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
        report["push"] = {k: v for k, v in _push_plan(main, r.cfg, "release").items()
                          if k not in ("branch", "unpushed")}  # fmt: skip
        refusals = _release_landed(r)
        notes = [_notes_of(r, u) for u in units]
        if units[0]["name"]:
            report["units"] = [{**{k: u[k] for k in ("name", "version", "next", "tag")}, "notes": n}
                               for u, n in zip(units, notes, strict=True)]  # fmt: skip
            report["notes"] = "\n\n".join(f"{u['name']} {u['next']}:\n{n}"
                                          for u, n in zip(units, notes, strict=True))  # fmt: skip
        else:
            report.update({k: units[0][k] for k in ("version", "next", "tag")}, notes=notes[0])
        if refusals:

### Call 11

Command:
    awk '/^## Releases/{on=1} on && /^#/{print NR": "$0} on && /sdlc-release/{print NR": "$0} NR>2040{exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{on=1;print NR; next} on && /^##* /{print NR": "$0; exit} on && /A release goes the same way/{print NR": "$0}' docs/REFERENCE.md; ! grep -c 'A release still pushes the base branch' docs/REFERENCE.md; cat .sdlc/work/534-release-through-a-pull-request/build/land-accept.md
Exit: 0
Output:
    - The docs say release lands this way: exit 0, passed
        (no output)

    ## Attempt 4

    Verdict: PASS
    Build: 512a3f6e284a619e

    - The docs say release lands this way: exit 0, passed
        (no output)

    ## Attempt 5

    Verdict: PASS
    Build: 197cfd625a101da3
    By: train

    - The docs say release lands this way: exit 0, passed
        (no output)

